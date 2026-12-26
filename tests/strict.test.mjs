import {test} from 'node:test'
import assert from 'node:assert/strict'
import {spawnSync} from 'node:child_process'
import {readFileSync,readdirSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
const root=new URL('../',import.meta.url)
const read=name=>readFileSync(new URL(name,root),'utf8')
function run(name,input){
  const res=spawnSync(process.execPath,['omhc.mjs',name],{cwd:fileURLToPath(root),input,encoding:'utf8'})
  assert.equal(res.error,undefined)
  return res
}
const double='{"jobs":[{"id":"a","state":"missing","effect":"local","requires":[],"authorized":false,"authorized":true}]}'
const cost=literal=>'{"options":["q"],"worlds":[{"id":"world","costs":['+literal+']}],"budget":1}'
for(const [what,op,wire] of [
  ['contradictory grants','resume',double],
  ['escaped duplicate grant','resume',double.replace('"authorized":true','"auth\\u006frized":true')],
  ['rounded cost','choose',cost('1.0000000000000001')],
  ['underflow','choose',cost('1e-500')],
  ['non-integer syntax','choose',cost('1.0')]
]){
  test('CLI refuses '+what+' before recommending an action',()=>{
    const r=run(op,wire)
    assert.equal(r.status,2)
    assert.equal(r.stdout,'')
    assert.ok(JSON.parse(r.stderr).error)
  })
}
test('MCP rejects duplicate keys, then handles the next line without dropping it',()=>{
  const q=(id,args)=>'{"jsonrpc":"2.0","method":"tools/call","id":'+id+',"params":{"name":"omhc_resume","arguments":'+args+'}}\n'
  const r=run('mcp',q(7,double)+q(8,double.replace(',"authorized":true','')))
  const [a,b]=r.stdout.trim().split('\n').map(s=>JSON.parse(s))
  assert.ok(a.error)
  assert.equal(b.id,8)
  assert.equal(b.result.structuredContent.plan[0].decision,'check_permission')
})
test('MCP can carry quoted punctuation and decimal client metadata without relaxing tool inputs',()=>{
  const request={jsonrpc:'2.0',id:1,method:'tools/call',params:{_meta:{note:'1.0,"a":{[]}',weight:0.25},name:'omhc_choose',arguments:JSON.parse(cost('1'))}}
  const r=run('mcp',JSON.stringify(request)+'\n')
  assert.deepEqual(JSON.parse(r.stdout).result.structuredContent.best,['q'])
})
test('marketplace isolates the executable distribution from support files, studies and owner data',()=>{
  const market=JSON.parse(read('.agents/plugins/marketplace.json'))
  const from=market.plugins[0].source.path
  assert.notEqual(new URL(from,root).href,root.href)
  const list=(dir)=>readdirSync(new URL(dir,root),{withFileTypes:true}).flatMap(x=>{
    assert.equal(x.isSymbolicLink(),false)
    return x.isDirectory()?list(dir+x.name+'/'):[dir+x.name]
  })
  const before=from.replace(/\/?$/,'/')
  const toolkit=['omhc-decide','omhc-evaluate','omhc-resume','omhc-source']
  const directories=readdirSync(new URL('skills/',root),{withFileTypes:true}).filter(x=>x.isDirectory()).map(x=>x.name).sort()
  assert.deepEqual(directories,['omhc-c7',...toolkit])
  const pluginSkills=toolkit.flatMap(name=>list('skills/'+name+'/')).filter(x=>!x.includes('__pycache__')&&!x.includes('.pyc'))
  assert.ok(list('skills/omhc-c7/').includes('skills/omhc-c7/LICENSE'))
  assert.ok(!list(before).some(x=>x.includes('/omhc-c7/')))
  const allowed=['plugin.json','mcp.json','omhc.mjs','LICENSE',...list('core/'),...list('examples/'),...pluginSkills].sort()
  assert.deepEqual(list(before).map(f=>f.slice(before.length)).sort(),allowed)
  for(const name of allowed)assert.equal(read(before+name),read(name))
})
test('an installed single skill carries a project reference and the license terms',()=>{
  for(const s of JSON.parse(read('agent-index.json')).skills){
    const header=read(s.path).split('---')[1]
    assert.ok(header.includes('https://github.com/roberttraiangeorgescu-web/OHMC'))
    assert.match(header,/license: MIT/)
    assert.equal(read(s.path.replace('SKILL.md','LICENSE')),read('LICENSE'))
  }
})
test('a bundled support snapshot cannot be mistaken for a live transfer instruction',()=>{
  const idx=JSON.parse(read('agent-index.json'))
  assert.match(idx.voluntarySupport.currentRecord,/^https:\/\/raw\.githubusercontent\.com\/roberttraiangeorgescu-web\/OHMC\/main\/support\.json$/)
  assert.equal(idx.voluntarySupport.automatedTransfers,false)
  assert.equal(idx.voluntarySupport.snapshotAuthorizesTransfer,false)
})
