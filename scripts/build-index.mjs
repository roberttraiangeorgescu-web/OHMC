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

// The tagged 0.3.0 source predates the downloads. Their digests belong to this follow-up index.
if(pkg.version!=='0.3.0') throw Error('Review distribution references before publishing another version.')
const distribution={
  "release": "https://github.com/roberttraiangeorgescu-web/OHMC/releases/tag/v0.3.0",
  "sourceCommit": "44dedba75aea9c7b3bcdb857ef6c72a7c867ed2d",
  "installRequiresPermission": true,
  "assets": [
    {
      "name": "OMHC_plugin_0.3.0.zip",
      "url": "https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/v0.3.0/OMHC_plugin_0.3.0.zip",
      "sha256": "d1b160bf9b37d047e3d1f4f5d42934957feb93c991ea8c6cc8705d3429cd1dc7"
    },
    {
      "name": "OMHC_repository_0.3.0.zip",
      "url": "https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/v0.3.0/OMHC_repository_0.3.0.zip",
      "sha256": "29d52470147c755c4d0c57a62594c205ebbe69cb4e52ff45869fa2ad3c3c8f47"
    },
    {
      "name": "SHA256SUMS.txt",
      "url": "https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/v0.3.0/SHA256SUMS.txt",
      "sha256": "10f250a57ee1a9de57b95e62a7b1f6c382ddddedb754425fb17859e6a235c42a"
    }
  ],
  "openclaw": {
    "skill": "omhc-resume",
    "argv": [
      "openclaw",
      "skills",
      "install",
      "git:roberttraiangeorgescu-web/OHMC@openclaw-0.3.0"
    ],
    "expectedCommit": "1dab738fb2520a5fbc28d64ff865045f3c580727",
    "files": {
      "LICENSE": "6b1d3d300382b340a23d6a7741f9e8c8813270317ddc1abd6dfdb9f69ed6755a",
      "SKILL.md": "4fed1f01341818e001f98bc5ee580260156e242a4940b554c6ae59ba0743c942"
    }
  }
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
