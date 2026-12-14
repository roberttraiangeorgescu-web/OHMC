// Four OMHC-inspired computations. All are pure, synchronous functions.
// The caller owns the truth of each report and the authority behind it.
export class InputError extends Error {}

function requireInput(test, message) {
  if (!test) throw new InputError(message)
}
const own = (e, k) => Object.prototype.hasOwnProperty.call(e, k)
const object = value => value !== null && typeof value === 'object' && !Array.isArray(value)
const ident = /^[A-Za-z0-9][A-Za-z0-9_.-]{0,63}$/
const name = v => typeof v === 'string' && ident.test(v)
const cost = v => Number.isSafeInteger(v) && v >= 0
const ID = {type:'string', pattern: ident.source, maxLength:64}
const COUNT = {type:'integer', minimum:0, maximum:Number.MAX_SAFE_INTEGER}
const names = max => ({type:'array', items:ID, uniqueItems:true, maxItems:max})
const record = (properties, required=Object.keys(properties)) => ({
  type:'object', properties, required, additionalProperties:false
})
function keys(o, required, optional=[]) {
  requireInput(object(o) && required.every(k => own(o,k)) &&
    Object.keys(o).every(k => required.includes(k) || optional.includes(k)),
    'Expected only these fields: '+[...required,...optional].join(', '))
}
function dense(xs) {
  // Native callers can pass sparse arrays even though JSON cannot encode holes.
  for(let i=0;i<xs.length;i++) if(!own(xs,i)) return false
  return true
}
function uniqueNames(xs, min, max) {
  return Array.isArray(xs) && xs.length >= min && xs.length <= max && dense(xs) &&
    xs.every(name) && new Set(xs).size === xs.length
}

const jobStates = ['verified','changed','missing','uncertain']
const effects = ['local','external']
const jobKeys = ['id','requires','state','effect']
export const resumeInput = record({
  jobs:{type:'array', minItems:1, maxItems:128, items:record({
    id:ID, requires:names(127), state:{type:'string',enum:jobStates},
    effect:{type:'string',enum:effects},
    authorized:{type:'boolean',description:'Explicitly permitted to recompute locally now. Defaults to false.'}
  },jobKeys)}
})

export function resume(input) {
  keys(input,['jobs'])
  const {jobs} = input
  requireInput(Array.isArray(jobs) && jobs.length >= 1 && jobs.length <= 128,
    'Expected between 1 and 128 jobs.')
  const byId = new Map()
  for (const j of jobs) {
    keys(j,jobKeys,['authorized'])
    requireInput(name(j.id) && !byId.has(j.id), 'Job identifiers must be valid and unique.')
    requireInput(uniqueNames(j.requires,0,127), 'Invalid or duplicate dependencies.')
    requireInput(jobStates.includes(j.state) && effects.includes(j.effect), 'Invalid state or effect.')
    requireInput(!own(j,'authorized') || typeof j.authorized === 'boolean',
      'Authorization must be a boolean.')
    byId.set(j.id,j)
  }
  // Inspect prerequisites first, independent of order. An uncertain external
  // result stays uncertain even if its inputs have subsequently changed.
  const visiting = new Set(), result = new Map(), changedLineage = new Set()
  function classify(id) {
    requireInput(byId.has(id), 'Missing dependency: '+id)
    requireInput(!visiting.has(id), 'Dependency cycle at '+id)
    if (result.has(id)) return result.get(id)
    visiting.add(id)
    const j = byId.get(id)
    const waitsFor = j.requires.filter(parent => classify(parent).decision !== 'keep').sort()
    // A changed input can make an old, previously verified descendant stale.
    // Preserve this fact when the caller later refreshes only the parent.
    if (j.state==='changed' || j.requires.some(parent=>changedLineage.has(parent))) changedLineage.add(id)
    let decision
    if (j.state === 'uncertain') decision = 'reconcile'
    else if (waitsFor.length) decision = 'wait'
    else if (j.state === 'verified') decision = 'keep'
    else if (j.effect === 'external') decision = 'review_external'
    else if (own(j,'authorized') && j.authorized === true) decision = 'recompute_local'
    else decision = 'check_permission'
    const row = {id, decision, waitsFor}
    result.set(id,row)
    visiting.delete(id)
    return row
  }
  const plan = Array.from(byId.keys()).sort().map(classify)
  // A blocked result may still apply, but its original inputs must be matched
  // before the next report can rely on it. Keep such checks separate from known changes.
  const recheck = plan.filter(j=>byId.get(j.id).state==='verified' && j.decision==='wait' && !changedLineage.has(j.id)).map(j=>j.id)
  const invalidate = plan.filter(j=>byId.get(j.id).state==='verified' && changedLineage.has(j.id)).map(j=>j.id)
  return {advisoryOnly:true, allVerified:plan.every(j => j.decision === 'keep'), invalidate, recheck, plan}
}

export const chooseInput = record({
  options:{...names(64),minItems:1},
  worlds:{type:'array',minItems:1,maxItems:64,items:record({
    id:ID, costs:{type:'array',minItems:1,maxItems:64,items:{anyOf:[COUNT,{type:'null'}]},
      description:'One cost per option, in order. null means unavailable or unsupported.'}
  })},
  budget:{...COUNT,description:'Maximum permitted cost in the same integer unit in every world.'}
},['options','worlds'])

export function choose(input) {
  keys(input,['options','worlds'],['budget'])
  const {options,worlds} = input
  const budget = own(input,'budget') ? input.budget : Number.MAX_SAFE_INTEGER
  requireInput(uniqueNames(options,1,64), 'Expected 1 to 64 distinct option names.')
  requireInput(cost(budget), 'Budget must be a nonnegative safe integer.')
  requireInput(Array.isArray(worlds) && worlds.length && worlds.length<=64, 'Expected 1 to 64 worlds.')
  const ids = new Set()
  for (const w of worlds) {
    keys(w,['id','costs'])
    requireInput(name(w.id) && !ids.has(w.id),'World identifiers must be valid and unique.')
    ids.add(w.id)
    requireInput(Array.isArray(w.costs) && w.costs.length===options.length && dense(w.costs) &&
      w.costs.every(c => c===null || cost(c)), 'Each world needs one integer cost or null per option.')
  }
  const available = c => c!==null && c<=budget
  const uncovered = worlds.filter(w => !w.costs.some(available)).map(w => w.id)
  const analysis = options.map((option,i) => {
    const excludedBy = worlds.filter(w => !available(w.costs[i])).map(w => w.id)
    const worstCost = excludedBy.length ? null : Math.max(...worlds.map(w => w.costs[i]))
    return {option,worstCost,excludedBy}
  })
  const common = analysis.filter(a => a.worstCost!==null)
  const best = common.length ? Math.min(...common.map(a => a.worstCost)) : null
  return {
    advisoryOnly:true,
    status:common.length ? 'common_option' : uncovered.length ? 'uncovered_world' : 'no_common_option',
    best:common.filter(a => a.worstCost===best).map(a => a.option),
    worstCost:best, uncovered, analysis
  }
}

const pair = item => ({type:'array',minItems:2,maxItems:2,items:item})
const binPairs = ['00','01','10','11']
export const coordinateInput = record({
  cases:{type:'array',minItems:1,maxItems:64,items:record({
    id:ID, observed:{...pair(ID),description:'Signals for the first and second actor.'},
    allowed:{type:'array',maxItems:4,uniqueItems:true,
      items:{type:'string',enum:binPairs},description:'Permitted output pairs, first actor then second.'}
  })}
})

// Disallowing a pair (x=a, y=b) adds x=a -> y!=b and y=b -> x!=a.
// Satisfiability is the usual two-SAT strongly connected components test.
// Signal names are private to each actor, even if they happen to coincide.
function satisfiable(graphSize, cases, fixed=[]) {
  const size=graphSize*2
  const forward=Array.from({length:size},()=>[])
  const reverse=Array.from({length:size},()=>[])
  const imply=(a,b)=>{forward[a].push(b); reverse[b].push(a)}
  for(const {forbidden} of cases) for(const [x,y] of forbidden) {
    imply(x,y^1)
    imply(y,x^1)
  }
  for(const x of fixed) imply(x^1,x)
  const seen=new Set(), order=[]
  function visit(v) {
    if(seen.has(v)) return
    seen.add(v)
    for(const w of forward[v]) visit(w)
    order.push(v)
  }
  for(let v=0;v<size;v++) visit(v)
  const label=Array(size).fill(-1)
  function mark(v,c) {
    if(label[v]!==-1) return
    label[v]=c
    for(const w of reverse[v]) mark(w,c)
  }
  for(const v of order.reverse()) mark(v,v)
  for(let v=0;v<size;v+=2) if(label[v]===label[v+1]) return false
  return true
}

export function coordinate(input) {
  keys(input,['cases'])
  const {cases}=input
  requireInput(Array.isArray(cases) && cases.length>=1 && cases.length<=64,'Expected 1 to 64 cases.')
  const ids=new Set()
  for (const c of cases) {
    keys(c,['id','observed','allowed'])
    requireInput(name(c.id) && !ids.has(c.id),'Case identifiers must be valid and unique.')
    ids.add(c.id)
    requireInput(Array.isArray(c.observed) && c.observed.length===2 && dense(c.observed) && c.observed.every(name),
      'Each case needs exactly two signals.')
    requireInput(uniqueNames(c.allowed,0,4) && c.allowed.every(p=>binPairs.includes(p)),
      'Allowed pairs must be unique strings from 00, 01, 10, 11.')
  }
  const signals=[0,1].map(i=>[...new Set(cases.map(s=>s.observed[i]))].sort())
  const n=signals[0].length+signals[1].length
  const encoded=cases.map(c=>{
    const a=signals[0].indexOf(c.observed[0])
    const b=signals[0].length+signals[1].indexOf(c.observed[1])
    const forbidden=binPairs.filter(p=>!c.allowed.includes(p)).map(p=>[2*a+Number(p[0]),2*b+Number(p[1])])
    return {id:c.id,forbidden}
  }).sort((a,b)=>a.id<b.id ? -1 : a.id>b.id ? 1 : 0)
  if(!satisfiable(n,encoded)) {
    // Deletion leaves an inclusion-minimal conflicting subset, not necessarily
    // the smallest possible conflict in the whole input.
    let conflict=encoded
    for(const c of encoded) {
      const remaining=conflict.filter(s=>s!==c)
      if(!satisfiable(n,remaining)) conflict=remaining
    }
    return {advisoryOnly:true,status:'no_local_policy',policy:null,conflict:conflict.map(c=>c.id)}
  }
  const fixed=[]
  for(let i=0;i<n;i++) {
    fixed.push(satisfiable(n,encoded,[...fixed,2*i]) ? 2*i : 2*i+1)
  }
  const policy=signals.map((list,actor)=>list.map((signal,i)=>({
    signal,output:fixed[i+(actor===1 ? signals[0].length : 0)]%2
  })))
  return {advisoryOnly:true,status:'policy_found',policy,conflict:[]}
}

export const windowInput = record({
  modes:{type:'array',minItems:1,maxItems:64,items:record({
    id:ID, delay:COUNT, duration:{...COUNT,minimum:1},
    windows:{type:'array',maxItems:64,items:pair(COUNT),
      description:'Closed service windows. The entire job must fit in one window.'}
  })}
})

function mergeIntervals(list) {
  const result=[]
  for(const [lo,hi] of list.sort((a,b)=>a[0]-b[0])) {
    const prev=result.at(-1)
    if(prev && lo-1<=prev[1]) prev[1]=Math.max(hi,prev[1])
    else result.push([lo,hi])
  }
  return result
}
function intersect(a,b) {
  const out=[]
  let i=0,j=0
  while(i<a.length && j<b.length) {
    const lo=Math.max(a[i][0],b[j][0]), hi=Math.min(a[i][1],b[j][1])
    if(lo<=hi) out.push([lo,hi])
    if(a[i][1]<b[j][1]) i++
    else j++
  }
  return out
}

export function launchWindow(input) {
  keys(input,['modes'])
  const {modes}=input
  requireInput(Array.isArray(modes) && modes.length>=1 && modes.length<=64,'Expected 1 to 64 modes.')
  let feasible=[[0,Number.MAX_SAFE_INTEGER]]
  const ids=new Set(), byMode=[]
  for (const m of modes) {
    keys(m,['id','delay','duration','windows'])
    requireInput(name(m.id) && !ids.has(m.id),'Mode identifiers must be valid and unique.')
    ids.add(m.id)
    requireInput(cost(m.delay) && cost(m.duration) && m.duration>0,'Expected integer delay and positive duration.')
    requireInput(Array.isArray(m.windows) && m.windows.length<=64,'Expected up to 64 windows per mode.')
    const list=[]
    for(const pair of m.windows) {
      requireInput(Array.isArray(pair) && pair.length===2 && dense(pair) && pair.every(cost) && pair[0]<=pair[1],
        'Expected closed windows [start,end] with nonnegative integers and start <= end.')
      const [a,b]=pair
      if(b<m.duration || b-m.duration<m.delay) continue
      const lo=Math.max(0,a-m.delay), hi=b-m.duration-m.delay
      if(lo<=hi) list.push([lo,hi])
    }
    const starts=mergeIntervals(list)
    byMode.push({id:m.id,starts})
    feasible=intersect(feasible,starts)
  }
  return {advisoryOnly:true,status:feasible.length?'feasible':'no_common_start',
    earliest:feasible[0]?.[0]??null,latest:feasible.at(-1)?.[1]??null,feasible,byMode}
}

export const actions = [
  {name:'omhc_coordinate',description:'Can two actors choose binary actions using only their own observations? Return a consistent deterministic policy or a conflicting set of cases. No messages are sent.', inputSchema:coordinateInput, run:coordinate},
  {name:'omhc_window',description:'Find every integer launch time that works in all scenarios despite delays and interrupted service windows. No scheduling or booking.', inputSchema:windowInput, run:launchWindow},
  {name:'omhc_resume',description:'Review a task after a timeout, retry, changed input or handoff. Preserve verified work, isolate uncertain effects and flag dependent results for rechecking. Returns a plan only. No actions are run.', inputSchema:resumeInput, run:resume},
  {name:'omhc_choose',description:'Choose one option before knowing which scenario applies. Check coverage and a hard budget in every scenario. Minimize worst-case cost and return all ties.',inputSchema:chooseInput,run:choose}
]
export const tools = actions.map(({run,...tool}) => ({
  ...tool,annotations:{readOnlyHint:true,destructiveHint:false,idempotentHint:true,openWorldHint:false}
}))
