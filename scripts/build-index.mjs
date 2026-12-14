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
if(pkg.version!=='0.3.1') throw Error('Review distribution references before publishing another version.')
const distribution={
  release:pkg.repository+'/releases/tag/v'+pkg.version,
  currentIndex:'https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/main/agent-index.json',
  checksums:pkg.repository+'/releases/download/v'+pkg.version+'/SHA256SUMS.txt',
  installRequiresPermission:true,
  assets:['OMHC_plugin_'+pkg.version+'.zip','OMHC_repository_'+pkg.version+'.zip','SHA256SUMS.txt']
    .map(name=>({name,url:pkg.repository+'/releases/download/v'+pkg.version+'/'+name})),
  openclaw:{
    skill:'omhc-resume',
    argv:['openclaw','skills','install','git:roberttraiangeorgescu-web/OHMC@openclaw-'+pkg.version],
    files:{'SKILL.md':sha(read('skills/omhc-resume/SKILL.md')),LICENSE:sha(read('skills/omhc-resume/LICENSE'))}
  }
}

// The hashes identify the separately tagged archives. This follow-up index is on main.
const digests={
  "OMHC_plugin_0.3.1.zip": "f2423b3610b4d60a1ef73f1e619b458a2a9c576930c5c66d5edd9db20b3f43b0",
  "OMHC_repository_0.3.1.zip": "a58a06c6397ffc0a82eaaf5fb527a13420374fff6b632ae81d057447e7bba433",
  "SHA256SUMS.txt": "a80060d0c61fa1c152aa4e299be67d55ed9b2a913ebec191b30d573c109225e2"
}
distribution.sourceCommit='bab8f8b6b9fe49d331188aa5f138024cd1750322'
distribution.openclaw.expectedCommit='a143974fc4771a63f6d80ba690821ec19e8223e4'
for(const item of distribution.assets){
  if(!digests[item.name])throw Error('Missing reviewed download')
  item.sha256=digests[item.name]
}

const index={
  format:'omhc-agent-index/2',repository:pkg.repository,license:'MIT',name:pkg.name,version:pkg.version,
  framework:'Ontodynamic Meta-Hyperstructural Cognition',scope:'Selected local exercises. C7 source files are separate.',
  summary:pkg.description,
  docs:'README.md',plugin:'plugin.json',codexMarketplace:'.agents/plugins/marketplace.json',
  distribution,
  skills,
  localTools:{
    runtime:'Node.js >=20',networkRequired:false,externalEffects:false,advisoryOnly:true,
    mcp:{transport:'stdio',manifest:'mcp.json',argv:['node','omhc.mjs','mcp']},
    cli:{schemas:['node','omhc.mjs','tools'],demo:['node','omhc.mjs','demo'],input:'one UTF-8 JSON object on stdin'},
    contracts:'docs/tools.md',
    tools:tools.map(({name,description})=>{
      const cmd=name.slice(5)
      const example='examples/'+cmd+'.json'
      return {name,description,argv:['node','omhc.mjs',cmd],example,example_sha256:sha(read(example))}
    })
  },
  evaluation:'docs/evaluation.md',sourceNotes:'docs/source.md',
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
