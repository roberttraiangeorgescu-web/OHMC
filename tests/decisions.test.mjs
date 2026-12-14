import {test} from 'node:test'
import assert from 'node:assert/strict'
import {resume,choose,coordinate,launchWindow,InputError} from '../core/decisions.mjs'

const job=(id,state='verified',requires=[],effect='local',authorized=false)=>({id,state,requires,effect,authorized})
const invalid=(fn,values)=>{for(const bad of values) assert.throws(()=>fn(bad),InputError)}

test('recovery keeps independent results while preserving the consequences of changed inputs',()=>{
  const jobs=[job('a','changed',[],'local',true),job('b','verified',['a']),job('c','verified',['b']),
    job('d','uncertain',['a'],'external',true),job('e','missing',['d'],'external',true),job('f')]
  const copy=structuredClone(jobs)
  const out=resume({jobs})
  assert.deepEqual(jobs,copy)
  assert.deepEqual(out,resume({jobs:jobs.slice().reverse()}))
  assert.equal(out.allVerified,false)
  assert.deepEqual(out.invalidate,['b','c'])
  assert.deepEqual(out.plan.map(x=>x.decision),['recompute_local','wait','wait','reconcile','wait','keep'])
  assert.deepEqual(out.plan[3].waitsFor,['a'])
  const after=jobs.map(j=>({...j,state:j.id==='a'?'verified':out.invalidate.includes(j.id)?'changed':j.state}))
  assert.equal(resume({jobs:after}).plan[1].decision,'check_permission')
})

test('no state or flag authorizes an external retry',()=>{
  for(const state of ['verified','changed','missing','uncertain']) for(const authorized of [true,false]) {
    const out=resume({jobs:[job('a',state,[],'external',authorized)]})
    assert.equal(out.plan[0].decision,state==='verified'?'keep':state==='uncertain'?'reconcile':'review_external')
    assert.equal(out.allVerified,state==='verified')
  }
  assert.equal(resume({jobs:[{id:'a',requires:[],state:'missing',effect:'local'}]}).plan[0].decision,'check_permission')
})
test('cycles, absent parents, duplicate inputs, ignored fields and string permissions fail',()=>{
  invalid(resume,[{},null,{jobs:[]},{jobs:[job('a'),job('a')]},{jobs:[job('a','verified',['a'])]},
    {jobs:[job('a','verified',['b']),job('b','missing',['a'])]},{jobs:[job('a','verified',['b'])]},
    {jobs:[job('a'),job('b','verified',['a','a'])]},{jobs:[job('bad name')]},{jobs:[job('a','done')]},
    {jobs:[job('a','missing',[],'local','false')]},{jobs:[job('a')],execute:true},
    {jobs:Array.from({length:129},(_,i)=>job(String(i)))}])
  const jobs=Array.from({length:128},(_,i)=>job(String(i),'verified',i<127?[String(i+1)]:[]))
  assert.equal(resume({jobs}).allVerified,true)
})

test('2,048 three-job graphs match independent reachability and dependency checks',()=>{
  const states=['verified','missing','changed','uncertain']
  for(let n=0;n<2048;n++) {
    const req=[[],n&1?[0]:[],[...(n&2?[0]:[]),...(n&4?[1]:[])]]
    const jobs=req.map((pred,i)=>job(String(i),states[(n>>(3+2*i))&3],pred.map(String),
      n&512?'external':'local',!!(n&1024)))
    const out=resume({jobs})
    const bad=new Set(jobs.filter(j=>j.state!=='verified').map(j=>j.id))
    const changed=new Set(jobs.filter(j=>j.state==='changed').map(j=>j.id))
    for(const group of [bad,changed]) for(let round=0;round<3;round++) {
      for(const j of jobs) if(j.requires.some(x=>group.has(x))) group.add(j.id)
    }
    assert.deepEqual(out.invalidate,jobs.filter(j=>changed.has(j.id)&&j.state==='verified').map(j=>j.id))
    assert.deepEqual(out.recheck,jobs.filter(j=>bad.has(j.id)&&!changed.has(j.id)&&j.state==='verified').map(j=>j.id))
    for(const row of out.plan) {
      const j=jobs[Number(row.id)]
      const blocked=j.requires.filter(id=>bad.has(id))
      assert.deepEqual(row.waitsFor,blocked)
      assert.equal(row.decision,j.state==='uncertain'?'reconcile':blocked.length?'wait':
        !bad.has(j.id)?'keep':j.effect==='external'?'review_external':j.authorized?'recompute_local':'check_permission')
    }
  }
})

test('coverage in each world can coexist with no common option',()=>{
  const input={options:['a','b'],worlds:[{id:'x',costs:[0,null]},{id:'y',costs:[null,0]}]}
  assert.equal(choose(input).status,'no_common_option')
  assert.deepEqual(choose(input).uncovered,[])
  assert.deepEqual(choose({...input,worlds:[{id:'z',costs:[null,1]}],budget:0}).uncovered,['z'])
  assert.deepEqual(choose({options:['a','b'],worlds:[{id:'x',costs:[0,0]}],budget:0}).best,['a','b'])
  invalid(choose,[{...input,budget:-1},{...input,budget:1.5},{...input,options:['a','a']},
    {...input,worlds:[input.worlds[0],input.worlds[0]]},{...input,worlds:[{id:'x',costs:[1]}]},
    {...input,worlds:[{id:'x',costs:[null,2**53]}]},{...input,worlds:[]}])
})

test('768 small cost and budget combinations match an independent threshold search',()=>{
  for(let n=0;n<256;n++) for(let budget=0;budget<=2;budget++) {
    const c=Array.from({length:4},(_,i)=>[null,0,1,2][(n>>(i*2))&3])
    const options=['a','b']
    const worlds=[{id:'x',costs:c.slice(0,2)},{id:'y',costs:c.slice(2)}]
    const out=choose({options,worlds,budget})
    let picks=[],bound=null
    for(let b=0;b<=budget;b++) {
      picks=options.filter((_,k)=>worlds.every(w=>Number.isInteger(w.costs[k]) && w.costs[k]<=b))
      if(picks.length){bound=b;break}
    }
    assert.deepEqual(out.best,picks)
    assert.equal(out.worstCost,bound)
    assert.equal(out.status,picks.length?'common_option':worlds.some(w=>w.costs.every(x=>x===null||x>budget))?'uncovered_world':'no_common_option')
  }
})

test('time windows preserve gaps, clipping, boundaries and non-stitching',()=>{
  const m={id:'a',delay:2,duration:3,windows:[[13,18],[1,5],[4,9]]}
  assert.deepEqual(launchWindow({modes:[m]}).feasible,[[0,0],[2,4],[11,13]])
  assert.deepEqual(launchWindow({modes:[{...m,windows:[[3,5],[5,7]]}]}).feasible,[])
  const big=Number.MAX_SAFE_INTEGER
  assert.equal(launchWindow({modes:[{...m,delay:0,windows:[[0,big]]}]}).latest,big-3)
  assert.equal(launchWindow({modes:[{...m,delay:big,windows:[[0,big]]}]}).earliest,null)
  invalid(launchWindow,[{}, {modes:[]},{modes:[m,m]},{modes:[{...m,duration:0}]},
    {modes:[{...m,windows:[[10,9]]}]},{modes:[{...m,windows:[[1.2,9]]}]},{modes:[{...m,delay:-1}]}])
})
test('4,096 pairs of service schedules agree with integer time simulation',()=>{
  const sample=(n,id)=>({id,delay:n%4,duration:1+((n>>2)%4),windows:[[0,2+(n>>4)],[5+(n>>4),11]]})
  for(let i=0;i<64;i++) for(let j=0;j<64;j++) {
    const modes=[sample(i,'a'),sample(j,'b')]
    const expected=[]
    for(let t=0;t<=11;t++) if(modes.every(m=>m.windows.some(([l,h])=>t+m.delay>=l && t+m.delay+m.duration<=h))) expected.push(t)
    const out=launchWindow({modes})
    assert.deepEqual(out.feasible.flatMap(([l,h])=>Array.from({length:h-l+1},(_,k)=>k+l)),expected)
    assert.equal(out.earliest,expected[0]??null)
    assert.equal(out.latest,expected.at(-1)??null)
  }
})

const pairs=['00','01','10','11']
const policies=Array.from({length:16},(_,n)=>n.toString(2).padStart(4,'0'))
const brute=cases=>policies.find(bits=>cases.every(c=>c.allowed.includes(
  bits[Number(c.observed[0])]+bits[2+Number(c.observed[1])])))
test('all 65,536 two-bit coordination tables match direct policy search, including conflict witnesses',()=>{
  for(let n=0;n<65536;n++) {
    const cases=pairs.map((id,i)=>({id,observed:[...id],allowed:pairs.filter((_,k)=>n&(1<<(i*4+k)))}))
    const out=coordinate({cases})
    const best=brute(cases)
    if(best===undefined) {
      assert.equal(out.policy,null)
      const core=cases.filter(c=>out.conflict.includes(c.id))
      assert.equal(brute(core),undefined)
      for(const c of core) assert.ok(brute(core.filter(t=>t!==c)))
    } else {
      assert.equal(out.policy.flat().map(x=>x.output).join(''),best)
      assert.deepEqual(out.conflict,[])
    }
  }
})

test('policies use actor-specific signals and duplicate cases must agree',()=>{
  const c={id:'one',observed:['shared','shared'],allowed:['10']}
  assert.deepEqual(coordinate({cases:[c]}).policy.flat().map(p=>p.output),[1,0])
  assert.equal(coordinate({cases:[c,{...c,id:'two',allowed:['01']}]}).status,'no_local_policy')
  invalid(coordinate,[{}, {cases:[]},{cases:[c,c]},{cases:[{...c,allowed:['10','10']}]},
    {cases:[{...c,observed:['one']}]},{cases:[{...c,allowed:['22']}]}])
})
