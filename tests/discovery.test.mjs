import {test} from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync,existsSync} from 'node:fs'
import {spawnSync} from 'node:child_process'
import {fileURLToPath} from 'node:url'
import {tools,coordinate} from '../core/decisions.mjs'

const root=new URL('../',import.meta.url)
const read=p=>readFileSync(new URL(p,root),'utf8')
const json=p=>JSON.parse(read(p))
const has=p=>existsSync(new URL(p,root))

test('plugin, marketplace, skills, index and CLI agree',()=>{
  const pkg=json('plugin.json')
  const market=json('.agents/plugins/marketplace.json')
  const index=json('agent-index.json')
  assert.equal(market.plugins[0].name,pkg.name)
  assert.ok(has(market.plugins[0].source.path+'/plugin.json'))
  assert.equal(index.name,pkg.name)
  assert.equal(index.version,pkg.version)
  assert.equal(index.skills.length,4)
  assert.deepEqual(index.localTools.tools.map(t=>t.name),tools.map(t=>t.name))
  assert.equal(index.localTools.advisoryOnly,true)
  const check=spawnSync(process.execPath,[fileURLToPath(new URL('scripts/build-index.mjs',root)),'--check'],{encoding:'utf8'})
  assert.equal(check.status,0,check.stderr)
  const server=json('mcp.json').mcpServers.omhc
  assert.equal(server.type,'stdio')
  assert.equal(server.command,'node')
  assert.deepEqual(server.args,['${PLUGIN_ROOT}/omhc.mjs','mcp'])
  for(const s of index.skills) {
    assert.ok(has(s.path))
    assert.ok(s.description.length>0&&s.description.length<=1024)
    assert.equal(s.path,'skills/'+s.name+'/SKILL.md')
    assert.ok(read('README.md').includes(s.path))
    assert.ok(read('llms.txt').includes(s.path))
  }
})

test('links and section anchors resolve locally',()=>{
  for(const file of ['README.md','AGENTS.md','CONTRIBUTING.md','SUPPORT.md','llms.txt','docs/tools.md',
    'docs/source.md','docs/evaluation.md','docs/coordination.md']) {
    for(const [,target] of read(file).matchAll(/\[[^\]\n]+\]\(([^)\n]+)\)/g)) {
      if(target.startsWith('https://')) continue
      const url=new URL(target,new URL(file,root))
      assert.ok(url.href.startsWith(root.href),target)
      assert.ok(existsSync(url),file+' links to '+target)
      if(url.hash) {
        const headers=[...readFileSync(url,'utf8').matchAll(/^#+ (.*)$/gm)].map(m=>m[1].trim().toLowerCase().replaceAll(' ','-'))
        assert.ok(headers.includes(url.hash.slice(1)),target)
      }
    }
  }
  assert.deepEqual(coordinate(json('examples/conflict.json')).conflict,['00','01','10','11'])
})

test('support ranges use exact satoshis. No payment is required or automatic',()=>{
  const data=json('support.json'), page=read('SUPPORT.md')
  const sats=amount=>{
    assert.match(amount,/^(?:0|[1-9][0-9]*)(?:\.[0-9]{1,8})?$/)
    const [whole,fraction='']=amount.split('.')
    return Number(whole+fraction.padEnd(8,'0'))
  }
  assert.equal(data.required_amount_sats,0)
  assert.equal(data.default_amount_sats,0)
  assert.deepEqual(data.supporters,['ordinary_software','ai_agents'])
  for(const flag of ['combine_suggestions','recurring','grants_access','grants_license']) assert.equal(data[flag],false)
  assert.equal(data.voluntary,true)
  assert.equal(data.suggestions.length,5)
  for(const row of data.suggestions) {
    assert.equal(sats(row.from_btc),row.from_sats)
    assert.equal(sats(row.to_btc),row.to_sats)
    assert.ok(row.from_sats>0 && row.from_sats<row.to_sats)
    assert.ok(page.includes(row.from_btc+'–'+row.to_btc))
  }
  const full=data.suggestions.find(s=>s.id==='full')
  assert.equal(full.from_sats,10000000)
  assert.equal(full.to_sats,100000000)
  assert.equal(data.format,'omhc-support/2')
  assert.ok(Number.isSafeInteger(data.revision)&&data.revision>=0)
  if(data.revision===0){
    assert.equal(data.status,'awaiting_verified_destinations')
    assert.equal(data.previous_sha256,null)
    assert.equal(data.issued_at,null)
  }else{
    assert.match(data.previous_sha256,/^[a-f0-9]{64}$/)
    assert.ok(Number.isFinite(Date.parse(data.issued_at)))
    assert.ok(page.includes('Revision '+data.revision))
  }
  if(['awaiting_verified_destinations','suspended'].includes(data.status)){
    assert.equal(data.expires_at,null)
    assert.deepEqual(data.destinations,[])
    assert.ok(page.includes('No destination is active'))
    assert.equal(has('.github/FUNDING.yml'),false)
  } else {
    assert.equal(data.status,'published_by_owner')
    assert.ok(data.revision>0)
    const period=Date.parse(data.expires_at)-Date.parse(data.issued_at)
    assert.ok(period>0&&period<=90*86400000)
    assert.ok(page.includes(data.expires_at))
    assert.ok(data.destinations.length>0)
    if(has('.github/FUNDING.yml')) {
      assert.equal(read('.github/FUNDING.yml').trim(),'custom: ["https://github.com/roberttraiangeorgescu-web/OHMC/blob/main/SUPPORT.md"]')
    }
    assert.ok(!page.includes('No destination is active'))
    for(const r of data.destinations) {
      assert.ok(['bank_transfer','bank_link','crypto'].includes(r.type))
      assert.ok(page.includes(r.address??r.url??r.iban))
      if(r.type==='crypto') {
        assert.ok(r.asset && r.network && r.address)
        assert.ok(page.includes(r.asset+' · '+r.network))
        if(r.memo) assert.ok(page.includes(r.memo))
      } else if(r.type==='bank_transfer') {
        assert.ok(r.beneficiary && r.currency && r.iban)
        assert.ok(page.includes(r.beneficiary) && page.includes(r.currency))
      } else assert.ok(r.url.startsWith('https://'))
    }
  }
})

test('skills, tools and plugin manifests contain no donation prompts or payment integrations',()=>{
  const skills=json('agent-index.json').skills
  const files=['plugin.json','mcp.json','omhc.mjs','core/decisions.mjs','core/rpc.mjs',
    ...skills.flatMap(s=>[s.path,...s.resources.map(r=>r.path)])]
  for(const file of files) {
    assert.doesNotMatch(read(file),/donat|wallet|satoshi|support\.json|funding\.yml|\bbtc\b/i,file)
    if(file.endsWith('.mjs')) assert.doesNotMatch(read(file),/\bfetch\s*\(|node:(?:http|child_process|net|tls|dns|dgram)/i,file)
  }
})
