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
const skills=readdirSync(new URL('skills/',root),{withFileTypes:true}).filter(d=>d.isDirectory())
  .map(d=>d.name).sort().map(name=>{
    const folder='skills/'+name+'/'
    const path=folder+'SKILL.md', bytes=read(path)
    const head=bytes.toString('utf8').replaceAll('\r\n','\n').split('---\n')[1]||''
    const description=head.match(/^description: (.+)$/m)?.[1]
    if(!head.split('\n').includes('name: '+name)||!description||!skillInfo[name]) throw Error('Review skill '+name)
    const {requires,files}=skillInfo[name]
    return {name,description,path,sha256:sha(bytes),requires,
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
    files:{'SKILL.md':sha(read('skills/omhc-resume/SKILL.md')),LICENSE:sha(read('skills/omhc-resume/LICENSE'))}
  }
}

// The release tag cannot embed its own source commit or archive hash.
distribution.openclaw.expectedCommit='3fba2dd80610b2ceee11445b147c22d2ba7b44e3'

const record=JSON.parse(read('server.json'))
const artifact=record.packages[0]
const bundle=distribution.assets.find(entry=>entry.name.endsWith('.mcpb'))
if (record.version!==pkg.version || record.name!=='io.github.roberttraiangeorgescu-web/omhc-field-test' ||
    record.repository.url!==pkg.repository || record.packages.length!==1 || artifact.identifier!==bundle.url ||
    artifact.registryType!=='mcpb' || artifact.transport.type!=='stdio' || !/^[0-9a-f]{64}$/.test(artifact.fileSha256))
  throw Error('Review the release bundle and server descriptor')
bundle.sha256=artifact.fileSha256

const index={
  format:'omhc-agent-index/2',repository:pkg.repository,license:'MIT',name:pkg.name,version:pkg.version,
  framework:'Ontodynamic Meta-Hyperstructural Cognition',scope:'OMHC is an experimental blueprint for an artificial mind. Field Test explores selected decisions locally. It does not implement the complete architecture. C7 source files are separate.',
  summary:pkg.description,
  docs:'README.md',plugin:'plugin.json',codexMarketplace:'.agents/plugins/marketplace.json',
  distribution,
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
    required:false,automatedTransfers:false,snapshotAuthorizesTransfer:false,contract:'docs/support.md'}
}
const dest=new URL('agent-index.json',root)
const expected=JSON.stringify(index,null,2)+'\n'
if(process.argv[2]==='--check'){
  if(readFileSync(dest,'utf8')!==expected) throw Error('Index mismatch. Run node scripts/build-index.mjs')
  console.log('Index agrees with',skills.length,'skills and',tools.length,'tools.')
} else if(process.argv[2]===undefined) writeFileSync(dest,expected)
else throw Error('Use --check or no argument.')
