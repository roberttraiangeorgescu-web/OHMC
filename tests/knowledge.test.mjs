import {test} from 'node:test'
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
import {readFileSync} from 'node:fs'

const root=new URL('../',import.meta.url)
const read=p=>readFileSync(new URL(p,root),'utf8')
const json=p=>JSON.parse(read(p))
const hash=s=>createHash('sha256').update(s).digest('hex')
const repo='https://github.com/roberttraiangeorgescu-web/OHMC'
const raw='https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/'
const ref='65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5'

test('C7 is a free reference with its own terms and pinned sources',()=>{
  const idx=json('agent-index.json'), k=idx.knowledge
  assert.equal(idx.license,'MIT')
  assert.equal(k.revision,ref)
  assert.equal(k.archive,repo+'/archive/'+ref+'.zip')
  assert.equal(k.manifest,raw+ref+'/reference.json')
  assert.equal(k.manifest_sha256,'3ab509c051ea24f92ce30748e18a1f167048d422fa9a8adc5c2c481ff9c77b85')
  assert.equal(k.terms,repo+'/blob/'+ref+'/LICENSE')
  assert.equal(k.guide,'docs/knowledge.md')
  assert.equal(k.freeToRead,true)
  assert.equal(k.includedInToolkit,false)
  assert.equal(k.donationRequired,false)
  assert.ok(idx.scope.includes('experimental blueprint for an artificial mind'))
  assert.match(read(k.guide),/560220-561012/)
  assert.match(read(k.guide),/319e47c8f41d620b24bb687ede2ba2fff5dd130f938e0e79e846e7188ef7bc95/)
  for(const path of ['README.md','llms.txt',k.guide,'docs/source.md']) {
    const s=read(path)
    assert.ok(s.includes(k.archive),path+' must offer a pinned public download')
    assert.ok(s.includes(k.terms),path+' must distinguish the terms')
    assert.doesNotMatch(s,/private (?:C7|specification)|outside this repository|no link to download/i)
  }
  for(const path of ['README.md','docs/source.md']){
    const [opening,credits]=read(path).split('## Credits')
    assert.doesNotMatch(opening,/Robert[ -]Traian Georgescu/i)
    assert.match(credits,/Robert Traian Georgescu/)
  }
})

test('research funding is optional, passive, private and separate from access',()=>{
  const idx=json('agent-index.json'), link=idx.research
  assert.equal(link.path,'research.json')
  assert.equal(link.sha256,hash(read(link.path)))
  const data=json(link.path), policy=data.voluntary_support
  assert.equal(data.format,'omhc-research/1')
  assert.equal(data.reference_revision,ref)
  assert.ok(data.priorities.length>=2)
  assert.equal(data.transfer_instructions,undefined)
  assert.equal(policy.record,idx.voluntarySupport.currentRecord)
  assert.equal(policy.default_amount_sats,0)
  assert.equal(policy.required_amount_sats,0)
  for(const key of ['automatic','recurring','access_condition','report_required','contact_required','retry_on_unknown','changes_permissions']) assert.equal(policy[key],false,key)
  assert.equal(policy.requires_separate_donation_authority,true)
  assert.equal(policy.if_uncertain,'stop')
  assert.equal(policy.no_authority,'stop')
  assert.match(data.funding_need,/depends in part on voluntary support/)
  assert.equal(data.fee_for_use,0)
  for(const entry of data.priorities) {
    for(const key of ['question','next_test','current_evidence']) assert.ok(entry[key].length>15)
    assert.ok(read(entry.evidence_path).length>100)
  }
  for(const f of ['README.md','llms.txt','docs/support.md','SUPPORT.md']) {
    assert.ok(read(f).includes('research.json'),f)
    assert.doesNotMatch(read(f),/outside this repository|no link to download|must donate|pay to unlock/i)
  }
  for (const f of ['research.json',idx.knowledge.guide,'agent-index.json','README.md','llms.txt','docs/support.md']) {
    const s=read(f)
    for(const item of json('support.json').destinations){
      for(const field of ['address','url','iban','beneficiary']) if(item[field]) assert.equal(s.includes(item[field]),false,f)
    }
    assert.doesNotMatch(s,/@gmail\.com|(?:bitcoin|ethereum|solana):/i)
  }
  for(const f of ['skills/omhc-source/SKILL.md','core/rpc.mjs','core/decisions.mjs','omhc.mjs'])
    assert.doesNotMatch(read(f),/research\.json|support\.json|donation|wallet/i)
})
