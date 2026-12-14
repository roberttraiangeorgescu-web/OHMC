// Materialize just the versioned plugin, never the surrounding owner checkout.
import {readFileSync,writeFileSync,mkdirSync,readdirSync,lstatSync,existsSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import {resolve,dirname,join} from 'node:path'
const root=fileURLToPath(new URL('../',import.meta.url))
const relative='plugins/omhc-field-test'
const folder=join(root,relative)
const write=process.argv[2]==='--write'
if(process.argv.length!==3||!['--check','--write'].includes(process.argv[2]))throw Error('Use --check or --write')
const allowed=[
 'LICENSE','plugin.json','mcp.json','omhc.mjs','core/decisions.mjs','core/rpc.mjs',
 ...['choose','conflict','coordinate','resume','window'].map(k=>'examples/'+k+'.json'),
 ...['omhc-resume','omhc-decide','omhc-source','omhc-evaluate'].flatMap(s=>['SKILL.md','LICENSE'].map(n=>'skills/'+s+'/'+n)),
 'skills/omhc-source/scripts/read_source.py','skills/omhc-evaluate/scripts/trial.py','skills/omhc-evaluate/references/method.md'
].sort()
function guard(path){
  let p=root
  for(const name of path.split('/')){
    p=join(p,name)
    if(existsSync(p)&&lstatSync(p).isSymbolicLink())throw Error('Refusing symlink '+path)
  }
}
function inventory(folder,prefix=''){
  return readdirSync(folder,{withFileTypes:true}).flatMap(f=>{
    if(f.isSymbolicLink()||(!f.isDirectory()&&!f.isFile()))throw Error('Unexpected non-file')
    return f.isDirectory()?inventory(join(folder,f.name),prefix+f.name+'/'):[prefix+f.name]
  })
}
guard(relative)
const market=JSON.parse(readFileSync(join(root,'.agents/plugins/marketplace.json'),'utf8'))
if(resolve(root,market.plugins[0].source.path)!==folder)throw Error('Unexpected local plugin root')
if(existsSync(folder) && inventory(folder).some(f=>!allowed.includes(f)))throw Error('Plugin contains unexpected files. Start with a clean copy.')
for(const path of allowed){
  guard(path)
  const data=readFileSync(join(root,path))
  const out=join(folder,path)
  if(write){
    mkdirSync(dirname(out),{recursive:true})
    writeFileSync(out,data)
  }
  if(!readFileSync(out).equals(data))throw Error('Stale plugin file '+path)
}
if(JSON.stringify(inventory(folder).sort())!==JSON.stringify(allowed))throw Error('Plugin inventory mismatch')
console.log('Verified isolated plugin, '+allowed.length+' exact files.')
