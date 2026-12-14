#!/usr/bin/env node
import {once} from 'node:events'
import {readFile} from 'node:fs/promises'
import {actions,tools,InputError} from './core/decisions.mjs'
import {failure,rpc} from './core/rpc.mjs'

const limit=2*1024*1024
const decoder=new TextDecoder('utf-8',{fatal:true})
// JSON.parse keeps just the last duplicate and rounds numbers. Examine the
// original tokens as well. Numeric metadata outside tool inputs may be decimal.
function parse(bytes, rpcMode=false) {
  try {
    const source=decoder.decode(bytes)
    const value=JSON.parse(source)
    const stack=[]
    const tokens=/"(?:[^"\\]|\\.)*"|-?[0-9][0-9eE+.\-]*|[{}\[\]]/g
    for(const match of source.matchAll(tokens)){
      const token=match[0], parent=stack.at(-1)
      if(token==='}' || token===']'){ stack.pop(); continue }
      if(token==='{' || token==='['){
        if(stack.length>=128) throw new InputError('Too many nested containers.')
        const key=parent?.next
        if(parent) parent.next=undefined
        stack.push({seen:token==='{'?new Set():null,
          params:stack.length===1 && key==='params',
          strict:!rpcMode || Boolean(parent?.strict) || (parent?.params && key==='arguments')})
        continue
      }
      if(!parent) continue
      if(token[0]==='"'){
        let i=match.index+token.length
        while(i<source.length && /\s/.test(source[i]))i++
        if(source[i]===':'){
          const key=JSON.parse(token)
          if(parent.seen.has(key))throw new InputError('Duplicate JSON object key.')
          parent.seen.add(key)
          parent.next=key
          continue
        }
      } else if((parent.strict || (stack.length===1 && parent.next==='id')) && !/^-?(?:0|[1-9]\d*)$/.test(token)){
        throw new InputError('Use plain integer literals in tool inputs and request IDs.')
      }
      parent.next=undefined
    }
    return value
  } catch(e) {
    if(e instanceof InputError) throw e
    throw new InputError('Expected valid UTF-8 JSON.')
  }
}
async function send(value) {
  if(value!==null && !process.stdout.write(JSON.stringify(value)+'\n')) await once(process.stdout,'drain')
}
async function stdio() {
  let chunks=[],count=0
  async function flush() {
    try {
      if(count>limit) await send(failure(null,-32600,'Request exceeds 2 MiB'))
      else if(count>0) await send(rpc(parse(Buffer.concat(chunks),true)))
    } catch(e) {
      if(!(e instanceof InputError)) throw e
      await send(failure(null,-32700,'Parse error'))
    }
    chunks=[]
    count=0
  }
  for await (const bytes of process.stdin) {
    let start=0
    while(start<bytes.length) {
      const i=bytes.indexOf(10,start)
      const end=i===-1?bytes.length:i
      count+=end-start
      if(count<=limit) chunks.push(bytes.subarray(start,end))
      if(i===-1) break
      await flush()
      start=i+1
    }
  }
  if(count) await flush()
}

async function main(args) {
  const cmd=args[0]??'help'
  if(args.length>1) throw new InputError('Only one command is accepted. Pass data on stdin.')
  if(['help','-h','--help'].includes(cmd)) {
    console.log('OMHC Field Test\n  node omhc.mjs demo | tools | mcp\n  node omhc.mjs resume | choose | coordinate | window   (one JSON input via stdin)')
    return
  }
  if(cmd==='mcp') return stdio()
  if(cmd==='tools') return send({tools})
  if(cmd==='demo') {
    const results={}
    for(const action of actions) {
      const key=action.name.slice(5)
      const sample=await readFile(new URL('./examples/'+key+'.json',import.meta.url))
      results[key]=action.run(parse(sample))
    }
    return send(results)
  }
  const action=actions.find(a=>a.name==='omhc_'+cmd)
  if(!action) throw new InputError('Unknown command. Run node omhc.mjs help.')
  let total=0
  const parts=[]
  for await (const bytes of process.stdin) {
    total+=bytes.length
    if(total>limit) throw new InputError('Input exceeds 2 MiB.')
    parts.push(bytes)
  }
  return send(action.run(parse(Buffer.concat(parts))))
}

main(process.argv.slice(2)).catch(e=>{
  const expected=e instanceof InputError
  console.error(JSON.stringify({error:expected?e.message:'Could not complete local operation.'}))
  process.exitCode=expected?2:1
})
