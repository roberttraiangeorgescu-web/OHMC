import {test} from 'node:test'
import assert from 'node:assert/strict'
import {spawnSync} from 'node:child_process'
import {readFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import {tools, actions} from '../core/decisions.mjs'

const cli=fileURLToPath(new URL('../omhc.mjs',import.meta.url))
const example=name=>JSON.parse(readFileSync(new URL('../examples/'+name+'.json',import.meta.url),'utf8'))
const run=(cmd,input='')=>spawnSync(process.execPath,[cli,cmd],{input,encoding:'utf8',timeout:15000})
const req=(id,method,params={})=>({jsonrpc:'2.0',id,method,params})
const meta='io.modelcontextprotocol/protocolVersion'
function server(messages) {
  const out=run('mcp',messages.map(m=>typeof m==='string'?m:JSON.stringify(m)).join('\r\n')+'\n')
  assert.equal(out.status,0,out.stderr)
  assert.equal(out.stderr,'')
  return out.stdout.trim().split('\n').map(l=>JSON.parse(l))
}

test('demo and stdin examples agree with direct calls and return advisory results',()=>{
  const results=JSON.parse(run('demo').stdout)
  assert.deepEqual(JSON.parse(run('tools').stdout).tools,tools)
  assert.deepEqual(Object.keys(results).sort(),['choose','coordinate','resume','window'])
  for(const a of actions){
    const cmd=a.name.slice(5), data=example(cmd)
    const out=run(cmd,JSON.stringify(data))
    assert.equal(out.status,0)
    assert.equal(out.stderr,'')
    assert.deepEqual(JSON.parse(out.stdout),a.run(data))
    assert.deepEqual(results[cmd],a.run(data))
    assert.equal(results[cmd].advisoryOnly,true)
  }
  assert.equal(results.window.latest,12)
  assert.deepEqual(results.resume.invalidate,['summary'])
  assert.deepEqual(results.choose.best,['steady'])
})
test('invalid input, wrong commands, malformed bytes and oversize inputs fail cleanly',()=>{
  for(const [cmd,input] of [['resume','{}'],['execute','{}'],['window','[]'],['choose',Buffer.from([255])],
    ['resume',' '.repeat(2*1024*1024+1)]]) {
    const out=run(cmd,input)
    assert.equal(out.status,2)
    assert.equal(out.stdout,'')
    assert.ok(JSON.parse(out.stderr).error)
  }
})
test('legacy MCP lifecycle, tool listing, calls and notifications',()=>{
  const versions=['2025-11-25','2025-06-18','2025-03-26','2024-11-05']
  for(const v of versions) {
    const [init,list,pong,...calls]=server([
      req(1,'initialize',{protocolVersion:v,clientInfo:{name:'example',version:'1.0'},capabilities:{}}),
      {jsonrpc:'2.0',method:'notifications/initialized'},
      req('list','tools/list'),req(0,'ping'),
      ...actions.map(a=>req(a.name,'tools/call',{name:a.name,arguments:example(a.name.slice(5))}))
    ])
    assert.equal(init.result.protocolVersion,v)
    assert.deepEqual(init.result.capabilities,{tools:{}})
    assert.deepEqual(list.result,{tools})
    assert.equal(list.id,'list')
    assert.deepEqual(pong.result,{})
    assert.equal(calls.length,4)
    for(const c of calls){
      assert.equal(c.result.isError,false)
      const fn=actions.find(a=>a.name===c.id)
      assert.deepEqual(c.result.structuredContent,fn.run(example(fn.name.slice(5))))
      assert.deepEqual(JSON.parse(c.result.content[0].text),c.result.structuredContent)
    }
  }
})
test('modern MCP discovery, version check and direct use',()=>{
  const v='2026-07-28'
  const _meta={[meta]:v,'io.modelcontextprotocol/clientCapabilities':{}}
  const [discovery,unsupported,list,call]=server([
    req(1,'server/discover',{_meta}),req(2,'tools/list',{_meta:{[meta]:'1900-01-01'}}),
    req(3,'tools/list',{_meta}),req(4,'tools/call',{_meta,name:'omhc_resume',arguments:example('resume')})])
  assert.deepEqual(discovery.result.supportedVersions,[v])
  assert.equal(discovery.result._meta['io.modelcontextprotocol/serverInfo'].name,'omhc-field-test')
  assert.equal(unsupported.error.code,-32022)
  assert.deepEqual(unsupported.error.data,{supported:[v],requested:'1900-01-01'})
  for(const response of [discovery,list,call]) assert.equal(response.result.resultType,'complete')
  assert.deepEqual(list.result.tools,tools)
  assert.equal(call.result.isError,false)
  assert.equal(call.result.structuredContent.plan.find(r=>r.id==='upload').decision,'reconcile')
})
test('MCP errors are isolated. A later request still works',()=>{
  const replies=server(['{bad','[]',req(null,'ping'),req(1,'missing'),req(2,'tools/call',{name:'send'}),
    req(3,'tools/call',{name:'omhc_choose',arguments:{}}),req(4,'tools/list',{cursor:'invalid'}),
    'x'.repeat(2*1024*1024+1),req(5,'ping')])
  assert.deepEqual(replies.map(r=>r.error?.code??null),[-32700,-32600,-32600,-32601,-32602,null,-32602,-32600,null])
  assert.equal(replies[5].result.isError,true)
  assert.deepEqual(replies.at(-1),{id:5,jsonrpc:'2.0',result:{}})
})

test('current discovery and tool listings carry explicit cache hints',()=>{
  const _meta={[meta]:'2026-07-28','io.modelcontextprotocol/clientCapabilities':{}}
  const [discovery,list,probe,legacy]=server([
    req(11,'server/discover',{_meta}),req(12,'tools/list',{_meta}),
    req(13,'server/discover'),req(14,'tools/list')])
  for(const {result} of [discovery,list,probe]){
    assert.equal(result.resultType,'complete')
    assert.equal(result.ttlMs,0)
    assert.equal(result.cacheScope,'private')
    assert.equal(result._meta['io.modelcontextprotocol/serverInfo'].name,'omhc-field-test')
  }
  assert.deepEqual(legacy.result,{tools})
})
test('modern tool results identify the server without caching decisions or echoing client metadata',()=>{
  const _meta={[meta]:'2026-07-28','io.modelcontextprotocol/clientCapabilities':{},
    'io.modelcontextprotocol/clientInfo':{name:'synthetic-caller',version:'1.0'}}
  const [good,rejected,again]=server([example('resume'),{jobs:[]},example('resume')].map((args,i)=>
    req(i,'tools/call',{_meta,name:'omhc_resume',arguments:args})))
  assert.equal(good.result.isError,false)
  assert.equal(rejected.result.isError,true)
  assert.deepEqual(again.result,good.result)
  for(const {result} of [good,rejected,again]){
    assert.equal(result.resultType,'complete')
    assert.equal(result._meta['io.modelcontextprotocol/serverInfo'].name,'omhc-field-test')
    assert.ok(!JSON.stringify(result).includes('synthetic-caller'))
    assert.ok(!('ttlMs' in result) && !('cacheScope' in result))
  }
})
test('legacy ping and initialization stay separate from the per-request protocol',()=>{
  const _meta={[meta]:'2026-07-28','io.modelcontextprotocol/clientCapabilities':{}}
  const [ping,init,legacy,list]=server([
    req(1,'ping',{_meta}),req(2,'initialize',{_meta,protocolVersion:'2025-11-25'}),
    req(3,'ping'),req(4,'tools/list',{_meta})])
  assert.equal(ping.error.code,-32601)
  assert.equal(init.error.code,-32601)
  assert.deepEqual(legacy.result,{})
  assert.deepEqual(list.result.tools,tools)
})
test('malformed current client identity or capabilities cannot reach a tool',()=>{
  const version={[meta]:'2026-07-28'}
  const fields=['io.modelcontextprotocol/clientInfo','io.modelcontextprotocol/clientCapabilities']
  const rows=server(fields.flatMap(key=>[null,1,[],false].map(value=>
    req('reject','tools/call',{_meta:{...version,[key]:value},name:'omhc_resume',arguments:example('resume')}))))
  assert.equal(rows.length,8)
  for(const row of rows){
    assert.equal(row.id,'reject')
    assert.equal(row.error.code,-32602)
  }
})
test('the machine index and the tested protocol versions agree',()=>{
  const idx=JSON.parse(readFileSync(new URL('../agent-index.json',import.meta.url),'utf8'))
  const protocols=idx.localTools.mcp.protocols
  assert.deepEqual(protocols.discovery,['2026-07-28'])
  assert.deepEqual(protocols.initialize,['2025-11-25','2025-06-18','2025-03-26','2024-11-05'])
  const [discovery,...inits]=server([req(17,'server/discover'),
    ...protocols.initialize.map((version,i)=>req(100+i,'initialize',{protocolVersion:version,capabilities:{},clientInfo:{name:'example',version:'1.0'}}))])
  assert.deepEqual(discovery.result.supportedVersions,protocols.discovery)
  assert.deepEqual(inits.map(x=>x.result.protocolVersion),protocols.initialize)
})
