import {test} from 'node:test'
import assert from 'node:assert/strict'
import {spawnSync} from 'node:child_process'
import {readFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import {resume,choose,coordinate,launchWindow,InputError} from '../core/decisions.mjs'
const root=new URL('../',import.meta.url)
const read=f=>readFileSync(new URL(f,root),'utf8')
function stream(...requests) {
  const x=spawnSync(process.execPath,['omhc.mjs','mcp'],{
    cwd:fileURLToPath(root),input:requests.join('\n')+'\n',encoding:'utf8',timeout:15000})
  assert.equal(x.status,0,x.stderr)
  assert.equal(x.stderr,'')
  return x.stdout.trim().split('\n').filter(Boolean).map(line=>JSON.parse(line))
}
const ping='{"jsonrpc":"2.0","id":"after","method":"ping"}'
const tool=(id,value)=>'{"jsonrpc":"2.0","method":"tools/call","params":{"name":"omhc_choose","arguments":{"options":["x"],"worlds":[{"id":"w","costs":['+value+']}]}},"id":'+id+'}'
test('valid JSON with ambiguous tool numbers returns the original request ID and no decision',()=>{
  const results=stream(tool('"task-5"','1.0000000000000001'),tool('0','1e-500'),tool('9','1.0'),ping)
  assert.deepEqual(results.map(x=>x.id),['task-5',0,9,'after'])
  for(const entry of results.slice(0,3)){
    assert.equal(entry.error.code,-32602)
    assert.equal(entry.result,undefined)
  }
  assert.deepEqual(results.at(-1).result,{})
})
test('key collisions keep a known ID but ambiguous request IDs and malformed syntax do not',()=>{
  const repeated=tool('77','1').replace('"options":','"opt\\u0069ons":["z"],"options":')
  const doubled=repeated.replace('"id":77','"id":77,"\\u0069d":88')
  const [a,b,c,d,e]=stream(repeated,doubled,tool('1.0000000000000001','1'),'{bad',ping)
  assert.deepEqual([a.id,a.error.code],[77,-32602])
  for(const r of [b,c])assert.deepEqual([r.id,r.error.code],[null,-32600])
  assert.deepEqual([d.id,d.error.code],[null,-32700])
  assert.equal(e.id,'after')
})
test('notifications with bad arguments stay silent. A bad version type cannot be echoed as version data',()=>{
  const v='io.modelcontextprotocol/protocolVersion'
  const bad=JSON.stringify({jsonrpc:'2.0',id:10,method:'server/discover',params:{_meta:{[v]:{arbitrary:true}}}})
  const out=stream(tool('5','1.1').replace(',"id":5',''),bad,ping)
  assert.deepEqual(out.map(r=>r.id),[10,'after'])
  assert.equal(out[0].error.code,-32602)
  assert.equal(out[0].error.data,undefined)
})
test('contradictory response and request envelopes cannot produce a plan',()=>{
  const [a,b,c]=stream(...['result','error'].map(k=>tool('14','1').replace('{"jsonrpc"', '{"'+k+'":{},"jsonrpc"')),ping)
  assert.equal(a.error.code,-32600)
  assert.equal(b.error.code,-32600)
  assert.equal(c.id,'after')
})
test('blocked prior results stay visible for rechecking across missing or uncertain inputs',()=>{
  const job=(id,state,requires=[])=>({id,state,requires,effect:'local'})
  for(const state of ['missing','uncertain']){
    const jobs=[job('input',state),job('output','verified',['input']),job('log','verified',['output']),
      job('unrelated','verified'),job('v2','changed'),job('stale','verified',['v2','log'])]
    const first=resume({jobs})
    assert.deepEqual(first.recheck,['log','output'])
    assert.deepEqual(first.invalidate,['stale'])
    assert.deepEqual(resume({jobs:jobs.slice().reverse()}).recheck,first.recheck)
    const next=jobs.map(j=>({...j,state:j.id==='input'?'verified':first.recheck.includes(j.id)?'uncertain':j.state}))
    assert.equal(resume({jobs:next}).plan.find(j=>j.id==='output').decision,'reconcile')
    assert.deepEqual(resume({jobs:[job('ready','verified')]}).recheck,[])
  }
})
test('programmatic input arrays reject empty slots rather than silently skipping facts',()=>{
  const holes=Array(1)
  for(const [fn,data] of [
    [resume,{jobs:[{id:'one',state:'verified',effect:'local',requires:holes}]}],
    [choose,{options:['a'],worlds:[{id:'one',costs:holes}]}],
    [choose,{options:holes,worlds:[{id:'one',costs:[2]}]}],
    [coordinate,{cases:[{id:'one',observed:Array(2),allowed:['00']}]}],
    [launchWindow,{modes:[{id:'one',duration:1,delay:0,windows:Array(1)}]}]
  ])assert.throws(()=>fn(data),InputError)
})
test('current manifests, source guide, skills, study and server agree on the edition',()=>{
  const pkg=JSON.parse(read('plugin.json'))
  const rev=pkg.version
  const idx=JSON.parse(read('agent-index.json'))
  assert.ok(read('docs/source.md').includes('Field Test '+rev+' '))
  assert.ok(read('skills/omhc-evaluate/scripts/trial.py').includes("VERSION = '"+rev+"'"))
  assert.equal(rev,'0.3.3')
  for(const s of idx.skills) {
    assert.equal(s.version,'0.3.4')
    assert.ok(read(s.path).includes('version: "'+s.version+'"'))
    assert.equal(read(s.path),read('plugins/omhc-field-test/'+s.path))
  }
  const [discovery]=stream('{"jsonrpc":"2.0","method":"server/discover","id":9}')
  assert.equal(discovery.result._meta['io.modelcontextprotocol/serverInfo'].version,rev)
})

test('release links, direct skill files and optional completed hashes identify the same release',()=>{
  const idx=JSON.parse(read('agent-index.json'))
  const d=idx.distribution
  const root=idx.repository+'/releases/'
  assert.equal(d.release,root+'tag/v'+idx.version)
  const base=root+'download/v'+idx.version+'/'
  assert.equal(d.checksums,base+'SHA256SUMS.txt')
  assert.deepEqual(d.assets.map(a=>a.name).sort(),[
    'OMHC_plugin_'+idx.version+'.zip','OMHC_repository_'+idx.version+'.zip',
    'omhc-field-test-'+idx.version+'.mcpb','SHA256SUMS.txt'
  ].sort())
  const record=JSON.parse(read(idx.mcpDescriptor))
  const artifact=d.assets.find(a=>a.name.endsWith('.mcpb'))
  assert.equal(record.version,idx.version)
  assert.equal(record.packages.length,1)
  assert.equal(record.packages[0].identifier,artifact.url)
  assert.match(artifact.sha256,/^[a-f0-9]{64}$/)
  assert.equal(record.packages[0].fileSha256,artifact.sha256)
  for(const name of ['citation','security','evidence','mcpDescriptor']) {
    assert.ok(read(idx[name]).trim())
    assert.ok(read('llms.txt').includes('('+idx[name]+')'))
  }
  assert.match(d.openclaw.expectedCommit,/^[a-f0-9]{40}$/)
  assert.ok(read('README.md').includes(idx.repository+'/commit/'+d.openclaw.expectedCommit+')'))
  assert.equal(d.openclaw.argv.at(-1),'git:roberttraiangeorgescu-web/OHMC@openclaw-'+idx.version)
  const skill=idx.skills.find(s=>s.name==='omhc-resume')
  assert.equal(d.openclaw.expectedCommit,'3fba2dd80610b2ceee11445b147c22d2ba7b44e3')
  assert.equal(d.openclaw.files['SKILL.md'],'7cea68f2e04de462c9db2d11b00c55148d887a6794bc51790bf75175590d5128')
  assert.notEqual(d.openclaw.files['SKILL.md'],skill.sha256)
  assert.equal(d.openclaw.files.LICENSE,skill.resources.find(r=>r.path.endsWith('/LICENSE')).sha256)
  for(const a of d.assets){
    assert.equal(a.url,base+a.name)
    assert.ok(read('README.md').includes(a.url))
    if(d.sourceCommit) assert.match(a.sha256,/^[a-f0-9]{64}$/)
  }
  if(d.sourceCommit){
    for(const commit of [d.sourceCommit,d.openclaw.expectedCommit]) assert.match(commit,/^[a-f0-9]{40}$/)
  }
})
