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

const index={
  format:'omhc-agent-index/2',repository:pkg.repository,license:'MIT',name:pkg.name,version:pkg.version,
  framework:'Ontodynamic Meta-Hyperstructural Cognition',scope:'Selected local exercises. C7 source files are separate.',
  summary:pkg.description,
  docs:'README.md',plugin:'plugin.json',codexMarketplace:'.agents/plugins/marketplace.json',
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
