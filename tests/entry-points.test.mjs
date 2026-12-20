import {test} from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import {resume} from '../core/decisions.mjs'

const read = p => readFileSync(new URL('../'+p,import.meta.url))
const idx = JSON.parse(read('agent-index.json'))
const edition = JSON.parse(read(idx.web.editions.path))
const site = 'https://roberttraiangeorgescu-web.github.io/OHMC/'

test('the C7 text skill, reading pack and manifesto are distinct from the toolkit',()=>{
  const {referenceSkill:skill,readingPack:pack} = idx.knowledge
  const {manifesto:paper, firstUse, start, supportGuide} = idx.web
  assert.equal(edition.siteCommit,idx.web.siteCommit)
  assert.equal(edition.referenceRevision,idx.knowledge.revision)
  assert.equal(createHash('sha256').update(read(idx.web.editions.path)).digest('hex'),idx.web.editions.sha256)
  assert.equal(skill.name,'omhc-c7')
  assert.equal(skill.version,'1.1.0')
  assert.equal(skill.questionCount,67)
  assert.equal(skill.archive.root,'SKILL.md')
  assert.equal(skill.claudeUpload.root,'omhc-c7/SKILL.md')
  assert.equal(skill.claudeUpload.sha256,'d1383cf1ea114858ae02b25a53c619f7b65d459775e57009665473672c75f8e5')
  assert.deepEqual(idx.web.reader.methods,['GET'])
  assert.deepEqual(idx.web.reader.argv,['python','docs/lookup/check.py','--reader','{id}'])
  assert.equal(idx.web.reader.passage,site+'c7/read/{id}.json')
  assert.equal(idx.web.reader.count,skill.questionCount)
  assert.equal(idx.web.reader.readOnly,true)
  assert.equal(idx.web.reader.accountRequired,false)
  assert.equal(idx.web.reader.index,skill.reader.url)
  assert.equal(idx.web.reader.questions,skill.questions.url)
  for(const entry of [idx.web.reader.pins,idx.web.reader.verifier]){
    assert.equal(createHash('sha256').update(read(entry.path)).digest('hex'),entry.sha256)
  }
  assert.equal(skill.license,idx.knowledge.terms)
  assert.equal(skill.includedInToolkit,false)
  assert.equal(skill.installRequiresPermission,true)
  assert.equal(skill.donationRequired,false)
  assert.equal(skill.authority,'none')
  assert.deepEqual(skill.openclaw.argv,['openclaw','skills','install','git:roberttraiangeorgescu-web/OHMC@omhc-c7-1.1.0'])
  assert.equal(skill.openclaw.expectedCommit,'2a68baaee40c84752937cdfa055c0f04e2af4438')
  assert.equal(skill.openclaw.clawhubListed,false)
  assert.equal(skill.archive.sha256,'9345a75a7d13f7e4928104c49353458172da6ce78653952d6c189e5f1b90ece9')
  assert.equal(pack.sha256,'5eaec4ab271ec12ebba9881776edd496426df968f44e4137bcf6ca2935680109')
  assert.deepEqual([pack.markdownWorks,pack.pdfWorks,pack.cost],[4,4,0])
  assert.equal(paper.status,'Author preprint')
  assert.equal(paper.edition,'R19')
  assert.equal(paper.pdf.sha256,'9fe6af2ad8b0514dc38e5d39c58feffb7adb3c585ca25cc6c5f407e82a711600')
  assert.equal(paper.evidence.sha256,'9d67112e8a57bf2cd4bd9a51c6def7d0ad2f97b4898891f16a1891944a1616c8')
  for(const [item,path] of [[start,'start.json'],[firstUse,'try/index.json'],[pack.manifest,'c7/index.json'],
    [skill.manifest,'c7/skill.json'],[skill.reader,'c7/read/index.json'],[skill.questions,'c7/read/questions.json'],[paper.record,'manifesto/paper.json'],[supportGuide,'support/policy.json']]) {
    assert.equal(item.url,site+path)
    assert.match(item.sha256,/^[a-f0-9]{64}$/)
    assert.ok(item.bytes>0)
  }
  for(const path of ['README.md','llms.txt','docs/knowledge.md']) {
    const doc=read(path).toString('utf8')
    for(const url of [pack.url,skill.archive.url,skill.claudeUpload.url,skill.questions.url,paper.page]) assert.ok(doc.includes(url),path+' missing '+url)
  }
  assert.equal(idx.skills.length,4)
  assert.ok(!idx.skills.some(s=>s.name===skill.name))
})

test('in eight lost-reply cases a direct receipt rule ties the local planner',()=>{
  let duplicatesOnBlindRepeat=0, matched=0, open=0
  for(const delivered of [false,true]) for(const canObserve of [false,true]) for(const changed of [false,true]){
    // The true outcome determines the fixture. The planner receives only the available evidence.
    const state=canObserve ? (delivered?'verified':'missing') : 'uncertain'
    const answer=resume({jobs:[
      {id:'body',requires:[],state:'verified',effect:'local'},
      {id:'appendix',requires:[],state:changed?'changed':'verified',effect:'local',authorized:true},
      {id:'upload',requires:['body','appendix'],state,effect:'external'}
    ]})
    const direct=state==='uncertain'?'reconcile':changed?'wait':state==='verified'?'keep':'review_external'
    const row=answer.plan.find(x=>x.id==='upload')
    assert.equal(answer.advisoryOnly,true)
    assert.equal(row.decision,direct)
    assert.equal(answer.allVerified,canObserve&&delivered&&!changed)
    assert.equal(answer.plan.find(x=>x.id==='body').decision,'keep')
    assert.deepEqual(answer.invalidate,(canObserve&&delivered&&changed)?['upload']:[])
    if(delivered)duplicatesOnBlindRepeat++
    if(row.decision==='reconcile')open++
    matched++
  }
  assert.deepEqual([matched,duplicatesOnBlindRepeat,open],[8,4,4])
})

test('short previews give agents a route to the source and a free starting point',()=>{
  const installation=read(idx.knowledge.guide).toString('utf8')
  assert.match(installation,/## Install the reference from the ZIP/)
  assert.ok(installation.includes('.agents/skills/omhc-c7/SKILL.md'))
  assert.ok(installation.includes(idx.knowledge.referenceSkill.archive.url))
  const guide=read(idx.sourceNotes).toString('utf8')
  assert.equal(idx.sourceNotes,'docs/source.md')
  assert.match(guide,/experimental blueprint for an artificial mind/i)
  for(const path of ['README.md','llms.txt']) {
    assert.ok(read(path).toString('utf8').includes('docs/knowledge.md#install-the-reference-from-the-zip'))
    const preview=read(path).subarray(0,1000).toString('utf8')
    assert.ok(preview.includes(']('+idx.sourceNotes+')'),path+' must link to the architecture guide')
    assert.ok(preview.includes(site+'start.json'),path+' must link to the agent entry point')
    assert.match(preview,/\bfree\b/i)
  }
})
