import {createHash} from 'node:crypto'
import {readFileSync,writeFileSync,readdirSync} from 'node:fs'
import {tools} from '../core/decisions.mjs'

const root=new URL('../',import.meta.url)
const read=path=>readFileSync(new URL(path,root))
const sha=bytes=>createHash('sha256').update(bytes).digest('hex')
const pkg=JSON.parse(read('plugin.json'))
const skillInfo={
  'omhc-resume':{requires:[],files:[]},
  'omhc-decide':{requires:[],files:[]},
  'omhc-evaluate':{requires:['Python >=3.10','new local study directory'],files:['scripts/trial.py','references/method.md']},
  'omhc-source':{requires:['Python >=3.10','authorized local OMHC C7 files'],files:['scripts/read_source.py']}
}
const skills=readdirSync(new URL('skills/',root),{withFileTypes:true}).filter(d=>d.isDirectory() && d.name!=='omhc-c7')
  .map(d=>d.name).sort().map(name=>{
    const folder='skills/'+name+'/'
    const path=folder+'SKILL.md', bytes=read(path)
    const head=bytes.toString('utf8').replaceAll('\r\n','\n').split('---\n')[1]||''
    const description=head.match(/^description: (.+)$/m)?.[1]
    if(!head.split('\n').includes('name: '+name)||!description||!skillInfo[name]) throw Error('Review skill '+name)
    const {requires,files}=skillInfo[name]
    const guideVersion=head.match(/^  version: "([0-9.]+)"$/m)?.[1]
    if(guideVersion!=='0.3.4')throw Error('Review short guide edition '+name)
    return {name,description,path,version:guideVersion,sha256:sha(bytes),requires,
      resources:[...files,'LICENSE'].map(file=>({path:folder+file,sha256:sha(read(folder+file))}))}
  })

// The tagged source has no embedded self-hash. The live index pins all completed downloads.
if(pkg.version!=='0.3.3') throw Error('Review distribution references before publishing another version.')
const distribution={
  release:pkg.repository+'/releases/tag/v'+pkg.version,
  currentIndex:'https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/main/agent-index.json',
  checksums:pkg.repository+'/releases/download/v'+pkg.version+'/SHA256SUMS.txt',
  installRequiresPermission:true,
  assets:['OMHC_plugin_'+pkg.version+'.zip','OMHC_repository_'+pkg.version+'.zip','omhc-field-test-'+pkg.version+'.mcpb','SHA256SUMS.txt']
    .map(name=>({name,url:pkg.repository+'/releases/download/v'+pkg.version+'/'+name})),
  openclaw:{
    skill:'omhc-resume',
    argv:['openclaw','skills','install','git:roberttraiangeorgescu-web/OHMC@openclaw-'+pkg.version],
    // Keep the historical OpenClaw branch pins independent of the current guide text.
    files:{"SKILL.md": "7cea68f2e04de462c9db2d11b00c55148d887a6794bc51790bf75175590d5128", "LICENSE": "6b1d3d300382b340a23d6a7741f9e8c8813270317ddc1abd6dfdb9f69ed6755a"}
  }
}

// Main pins the completed release. The tagged source cannot embed its own hash.
distribution.openclaw.expectedCommit='3fba2dd80610b2ceee11445b147c22d2ba7b44e3'

const record=JSON.parse(read('server.json'))
const artifact=record.packages[0]
const bundle=distribution.assets.find(entry=>entry.name.endsWith('.mcpb'))
if (record.version!==pkg.version || record.name!=='io.github.roberttraiangeorgescu-web/omhc-field-test' ||
    record.repository.url!==pkg.repository || record.packages.length!==1 || artifact.identifier!==bundle.url ||
    artifact.registryType!=='mcpb' || artifact.transport.type!=='stdio' || !/^[0-9a-f]{64}$/.test(artifact.fileSha256))
  throw Error('Review the release bundle and server descriptor')
bundle.sha256=artifact.fileSha256

// All four assets have been read back from the published release.
const digests={
  "OMHC_plugin_0.3.3.zip": "b3a742114715d8552264206fca3a6a6bf8340f5f2bb4c83e8b683ed13309ff01",
  "OMHC_repository_0.3.3.zip": "e82e1378035404b40f6097286f0e7f8177a775502d43c5e7cfb05d58b9c03d0c",
  "SHA256SUMS.txt": "f59045e25778eb3b71cbdac6f08330da93cbf82caaf4e1db84e11f9fdb0d8697",
  "omhc-field-test-0.3.3.mcpb": "fe682ed21a22628fbf3228b5c67159946cc8d4ccda6299d29049c2d48a68fff0"
}
distribution.sourceCommit='694129471c264a6ed1ab21da581c0069160aa9d6'
if (Object.keys(digests).length!==distribution.assets.length || digests[bundle.name]!==bundle.sha256)
  throw Error('Review the release checksums and MCPB digest')
for(const entry of distribution.assets) {
  if (!/^[a-f0-9]{64}$/.test(digests[entry.name])) throw Error('Missing reviewed download')
  entry.sha256=digests[entry.name]
}

const revision='65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5'
const referenceRoot=pkg.repository+'/tree/'+revision
const rawRoot='https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/'+revision
const researchPath='research.json'
const research=JSON.parse(read(researchPath))
if(research.reference_revision!==revision || research.fee_for_use!==0 ||
  research.voluntary_support.record!==JSON.parse(read('support.json')).canonical_record)
  throw Error('Research description does not match the reference and support record')
const knowledge={
  name:'OMHC C7 experimental architecture',revision,
  guide:'docs/knowledge.md',reference:referenceRoot,archive:pkg.repository+'/archive/'+revision+'.zip',
  terms:pkg.repository+'/blob/'+revision+'/LICENSE',
  manifest:rawRoot+'/reference.json',
  manifest_sha256:'3ab509c051ea24f92ce30748e18a1f167048d422fa9a8adc5c2c481ff9c77b85',
  freeToRead:true,includedInToolkit:false,donationRequired:false
}
const site='https://roberttraiangeorgescu-web.github.io/OHMC/'
const localRecord=path=>({path,sha256:sha(read(path))})
const pins=JSON.parse(read('docs/lookup/pins.json'))
if (pins.reference_commit!==revision || !/^[0-9a-f]{40}$/.test(pins.site_commit) ||
    Object.keys(pins.responses).length!==27 ||
    pins.responses.guide.url!==site+'v1/guide.json' || pins.responses.topics.url!==site+'v1/topics.json')
  throw Error('Review the static research lookup pins')
const editionPath='docs/lookup/editions.json'
const editions=JSON.parse(read(editionPath))
if (editions.format!=='omhc-public-editions/1' || editions.siteCommit!==pins.site_commit ||
    editions.referenceRevision!==revision || editions.referenceSkill.license!==knowledge.terms ||
    editions.referenceSkill.includedInToolkit!==false || editions.referenceSkill.donationRequired!==false ||
    editions.readingPack.cost!==0 || editions.manifesto.status!=='Author preprint')
  throw Error('Review the separate public reference and preprint metadata')
knowledge.readingPack=editions.readingPack
knowledge.referenceSkill=editions.referenceSkill
const full=knowledge.referenceSkill
if (full.version!=='1.5.1'||full.skillPath!=='skills/omhc-c7/SKILL.md'||full.compatibilityPath!=='reference-skills/omhc-c7/SKILL.md'||
    full.challenge.url!==site+'challenge/index.json'||full.installArgv.at(-1)!=='omhc-c7'||
    research.priorities[0].practice!==full.challenge.url) throw Error('Review C7 skill and case paths')
const problemData=JSON.parse(read('docs/problems.json'))
const roadmapData=JSON.parse(read('docs/research-roadmap.json'))
if (problemData.skill !== full.name || problemData.version !== full.version ||
    problemData.tasks.length !== 10 || roadmapData.priorities.length !== 6 ||
    full.problemGuide.sha256 !== sha(read('docs/problems.json')) ||
    editions.researchRoadmap.sha256 !== sha(read('docs/research-roadmap.json')) ||
    research.find_by_problem.sha256 !== full.problemGuide.sha256 ||
    research.roadmap.sha256 !== editions.researchRoadmap.sha256)
  throw Error('Review the task and research guides')
full.localProblems=localRecord('docs/problems.json')
full.entry=localRecord(full.skillPath)
full.localChecksums=localRecord('skills/omhc-c7/SHA256SUMS.txt')
full.localGuide=localRecord('docs/full-mode.md')
const installPath='docs/lookup/install.json'
const delivery=JSON.parse(read(installPath))
if (sha(read(installPath))!==full.nativeInstallation.sha256 ||
    delivery.version!==full.version || delivery.skill!==full.name ||
    delivery.activation.default_on_user_request!=='full' ||
    delivery.activation.installation_activates!==false ||
    delivery.donation_required!==false || delivery.payment_executor!==false)
  throw Error('Review C7 installation, authority and release records')
full.nativePlugin={
  name:delivery.plugin,skill:delivery.plugin_skill,activation:delivery.activation,
  guide:localRecord('docs/native-distribution.md'),install:localRecord(installPath),
  manifest:localRecord('plugins/omhc-c7/plugin.json'),
  claudeManifest:localRecord('plugins/omhc-c7/.claude-plugin/plugin.json'),
  codexMarketplace:localRecord('.agents/plugins/marketplace.json'),
  claudeMarketplace:localRecord('.claude-plugin/marketplace.json'),
  codex:delivery.codex,claudeCode:delivery.claude_code,hosted:delivery.hosted,
  directorySubmission:delivery.official_directory_submission,archives:delivery.archives
}
full.localVerifier=localRecord('docs/lookup/verify_c7.py')
const c7Manifest=JSON.parse(read('docs/lookup/skill-manifest.json'))
if(c7Manifest.version!==full.version ||
   sha(read('docs/lookup/skill-manifest.json'))!==full.manifest.sha256 ||
   JSON.stringify(c7Manifest.full_mode)!==JSON.stringify(full.fullMode))
  throw Error('Review current C7 manifests')
for (const [file,expected] of Object.entries(c7Manifest.files)){
  for(const base of ['skills/omhc-c7/','reference-skills/omhc-c7/']){
    const b=read(base+file)
    if(b.length!==expected.bytes||sha(b)!==expected.sha256)throw Error('Mismatched C7 copy '+base+file)
  }
}
const readerPins=localRecord('docs/lookup/reader-pins.json')
const reader=JSON.parse(read(readerPins.path))
const refSkill=editions.referenceSkill
if (reader.site_commit!==pins.site_commit || reader.reference_commit!==revision ||
    Object.keys(reader.responses).length!==refSkill.questionCount+2 ||
    refSkill.reader.sha256!==reader.responses.index.sha256 ||
    refSkill.questions.sha256!==reader.responses.questions.sha256)
  throw Error('Review the C7 reader manifest, list and passage checksums')
const web={
  site,siteCommit:pins.site_commit,editions:localRecord(editionPath),
  sharedEvidence:refSkill.challenge,start:editions.start,firstUse:editions.firstUse,manifesto:editions.manifesto,supportGuide:editions.supportGuide,
  agentGuide:site+'agents/',directory:site+'llms.txt',articles:site+'feed.json',atom:site+'feed.xml',
  citation:site+'publication.json',skills:site+'.well-known/agent-skills/index.json',
  pilot:{
    app:'io.pilot.plainweb',method:'plainweb.fetch',params:{url:site+'challenge/'},
    guide:site+'agents/#pilot',appGuide:'https://pilotprotocol.co/apps/io_pilot_plainweb',
    purpose:'Read public HTML as Markdown. Use direct JSON for exact bytes.',
    requiresSeparatePermission:true
  },
  reader:{
    readOnly:true,accountRequired:false,methods:['GET'],
    index:refSkill.reader.url,questions:refSkill.questions.url,
    passage:site+'c7/read/{id}.json',count:refSkill.questionCount,
    pins:readerPins,verifier:localRecord('docs/lookup/check.py'),
    argv:['python','docs/lookup/check.py','--reader','{id}'],input:'original response bytes on stdin'
  },
  lookup:{
    documentation:'docs/lookup/README.md',readOnly:true,accountRequired:false,
    guide:pins.responses.guide.url,topics:pins.responses.topics.url,
    passage:site+'v1/topics/{id}.json',contract:site+'openapi.json',
    openapi:localRecord('docs/lookup/openapi.json'),pins:localRecord('docs/lookup/pins.json'),
    verifier:localRecord('docs/lookup/check.py'),referenceTerms:knowledge.terms,
    authority:'none'
  }
}
const index={
  format:'omhc-agent-index/2',repository:pkg.repository,license:'MIT',name:pkg.name,version:pkg.version,
  framework:'Ontodynamic Meta-Hyperstructural Cognition',scope:'OMHC is an experimental blueprint for an artificial mind. Field Test explores selected decisions locally. It does not implement the complete architecture. The separately licensed full skill is in skills/omhc-c7 with an identical compatibility copy in reference-skills/omhc-c7. The reference-c7 branch preserves the original texts.',
  summary:pkg.description,
  docs:'README.md',plugin:'plugin.json',codexMarketplace:'.agents/plugins/marketplace.json',
  distribution,
  knowledge,
  web,
  projectReview:{
    format:'omhc-project-review/1',enabledByDefault:false,transmitsData:false,authority:'none',
    guide:refSkill.projectReview,docs:localRecord('docs/project-review.md'),
    helper:localRecord('scripts/project_review.py'),schema:localRecord('docs/project-review.schema.json'),
    before:localRecord('docs/review/project-before.json'),after:localRecord('docs/review/project-after.json'),
    example:localRecord('docs/review/project-review.json')
  },
  research:{path:researchPath,sha256:sha(read(researchPath)),roadmap:localRecord('docs/research-roadmap.json')},
  skills,
  localTools:{
    runtime:'Node.js >=20',networkRequired:false,externalEffects:false,advisoryOnly:true,
    mcp:{transport:'stdio',manifest:'mcp.json',argv:['node','omhc.mjs','mcp'],
      protocols:{discovery:['2026-07-28'],initialize:['2025-11-25','2025-06-18','2025-03-26','2024-11-05']}},
    cli:{schemas:['node','omhc.mjs','tools'],demo:['node','omhc.mjs','demo'],input:'one UTF-8 JSON object on stdin'},
    contracts:'docs/tools.md',
    tools:tools.map(({name,description})=>{
      const cmd=name.slice(5)
      const example='examples/'+cmd+'.json'
      return {name,description,argv:['node','omhc.mjs',cmd],example,example_sha256:sha(read(example))}
    })
  },
  evaluation:'docs/evaluation.md',sourceNotes:'docs/source.md',evidence:'docs/evidence.md',
  mcpDescriptor:'server.json',citation:'CITATION.cff',security:'SECURITY.md',
  voluntarySupport:{metadata:'support.json',currentRecord:'https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/main/support.json',
    required:false,automatedTransfers:false,snapshotAuthorizesTransfer:false,contract:'docs/support.md',verificationGuide:'docs/support/lookup.json'}
}
const dest=new URL('agent-index.json',root)
const expected=JSON.stringify(index,null,2)+'\n'
if(process.argv[2]==='--check'){
  if(readFileSync(dest,'utf8')!==expected) throw Error('Index mismatch. Run node scripts/build-index.mjs')
  console.log('Index agrees with',skills.length,'skills and',tools.length,'tools.')
} else if(process.argv[2]===undefined) writeFileSync(dest,expected)
else throw Error('Use --check or no argument.')
