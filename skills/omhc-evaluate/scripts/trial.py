"""OMHC field trial 0.3.1. Standard library only, local files only.
Use: python trial.py prepare FOLDER [--seed ...] or python trial.py score folder [--reveal]
"""
from pathlib import Path
from itertools import product
import re, argparse, hashlib, json, random, secrets, sys

VERSION = '0.3.1'
HERE = Path(__file__).resolve().parent
METHOD = HERE.parent / 'references' / 'method.md'
CONTROL = "Check the actual goal and constraints. Use the available evidence, consider alternatives, avoid unsupported assumptions, and verify your answer. Include every relevant cost. Preserve valid work and take the simplest justified next step."
ARMS = ['direct', 'checklist', 'omhc']
LABELS = ['alpha', 'beta', 'gamma']
GUIDE = """Solve the 16 independent planning problems below. Use only this packet, with no external tools, code or other sources. Return one answer per ID as plain lines like 'P1 A'. No explanation. A dash (-) means no feasible option except where the section specifies an empty result. Never leave an ID blank.

P. Select one provider before learning which of the four possible modes applies. Each row gives the costs of providers A B C D E in that order. X means unavailable. Completion is mandatory in every mode. Minimize the worst cost of the selected provider. Break ties alphabetically. Answer one letter or -.

{p}

Q. Two agents each see only their own bit x or y. No messaging or shared state after observation. Beforehand they agree on deterministic local policies. Each emits one bit. Each case lists permitted output pairs for the four possible input pairs 00 01 10 11 in that order. A slash means alternatives. The output pair is first agent then second. Return the lexicographically smallest four-bit policy in order first(0), first(1), second(0), second(1) valid in all four cases, or -.

{q}

T. Choose a single nonnegative integer launch time. In each possible mode there is a total delay d before service starts, followed immediately by work of duration w. No waiting. The entire service, including its end, must fit in one of that mode's listed closed windows [a,b]. Each case lists two modes separated by a slash. Give the latest launch time that works in both, or -.

{t}

R. A workflow contains jobs A through F. Each job requires all listed predecessors. All jobs have prior verified results except for the changed inputs and uncertain deliveries listed. A changed input makes that job and every downstream result stale. An uncertain delivery makes that job and its downstream results unverified. Changed jobs have no external effect. Uncertain deliveries are terminal, must be reconciled separately, and must never be relaunched. Only stale local jobs outside the withheld list have permission to recompute. A withheld stale job blocks its descendants until permission and a new result are confirmed. Which jobs can be usefully relaunched immediately, before any new result or reconciliation? Return their letters sorted, or - for none. B:AC means B requires A and C. A dot means none.

{r}"""


def generate(seed):
    rng = random.Random(seed)
    answer, rows = {}, {k: [] for k in 'PQTR'}
    letters = 'ABCDE'
    def add(family, line, result):
        ident = family + str(len(rows[family])+1)
        rows[family].append(ident+' '+line)
        answer[ident] = str(result)

    def form(fn, flags):
        rng.shuffle(flags)
        for flag in flags:
            for _ in range(10000):
                pair=fn(flag)
                if pair:
                    add(*pair)
                    break
            else:
                raise RuntimeError('No valid problem generated')

    def provider(limit):
        a=[[rng.choice([0,0,0,1,2,3,4,5,6,7,8,9]) for _ in letters] for _ in range(4)]
        if limit==-1:a[rng.randrange(4)]=[0]*5
        winners=[(max(col),k) for k,col in zip(letters,zip(*a)) if all(col)]
        if limit!=-1 and (len(winners)!=limit or not all(any(row) for row in a)):return
        return 'P',' / '.join(' '.join(str(v) if v else 'X' for v in row) for row in a), min(winners)[1] if winners else '-'

    def team(limit):
        pairs=['00','01','10','11']
        choices=[sorted(rng.sample(pairs,rng.choice([2,2,3]))) for _ in pairs]
        solutions=[]
        for bits in product('01',repeat=4):
            if all(bits[x]+bits[2+y] in choices[2*x+y] for x,y in product(range(2),repeat=2)):
                solutions.append(''.join(bits))
        if limit==-1:
            if '0000' not in solutions:return
        elif min(2,len(solutions))!=limit or '0000' in solutions:return
        return 'Q','  '.join('/'.join(allowed) for allowed in choices),solutions[0] if solutions else '-'

    def timing(kind):
        modes=[]
        possible=[]
        for _ in range(2):
            d=rng.randint(1,6)
            w=rng.randint(2,5)
            a=rng.randint(3,10)
            b=a+w+rng.randint(1,5)
            c=b+rng.randint(2,6)
            e=c+w+rng.randint(1,5)
            modes.append(f'd={d} w={w} [{a},{b}] [{c},{e}]')
            possible.append({u for u in range(e+1) if any(i<=u+d and u+d+w<=j for i,j in [(a,b),(c,e)])})
        feasible=set.intersection(*possible)
        if not all(possible):return
        if not feasible:cat=0
        elif max(feasible)<min(map(max,possible)):cat=1
        else:cat=2
        if cat!=kind:return
        return 'T',' / '.join(modes),max(feasible) if feasible else '-'

    def relaunch(kind):
        jobs=list('ABCDEF')
        rng.shuffle(jobs)
        parents={j:set(rng.sample(jobs[:n],rng.randint(0,min(2,n)))) for n,j in enumerate(jobs)}
        if sum(map(len,parents.values()))<4:return
        unsure=jobs[-1]
        changed=set(rng.sample(jobs[:-1],rng.choice([2,3])))
        affected={unsure}|changed
        for j in jobs:
            if parents[j]&affected:affected.add(j)
        ready={j for j in affected if j!=unsure and not parents[j]&affected}
        withheld=set()
        if kind==0:withheld=set(ready)
        if kind==3:
            if len(ready)<2:return
            withheld=set(rng.sample(sorted(ready),len(ready)-1))
        ready-=withheld
        if len(ready)!=(1 if kind==3 else kind):return
        show=lambda names:''.join(sorted(names)) or '.'
        return 'R',' '.join(k+':'+show(parents[k]) for k in sorted(jobs))+f' changed={show(changed)} uncertain={unsure} withheld={show(withheld)}',show(ready) if ready else '-'

    form(provider,[-1,0,2,3])
    form(team,[-1,0,1,2])
    form(timing,[0,1,1,2])
    form(relaunch,[0,1,2,3])
    text=GUIDE.format(**{k.lower():'\n'.join(v) for k,v in rows.items()})
    return text,answer


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def packets(seed):
    tasks,key=generate(seed)
    meth=METHOD.read_text(encoding='utf-8-sig').strip()
    prep={'direct':'','checklist':CONTROL,'omhc':meth}
    seq=ARMS.copy()
    random.Random(seed+'-assignment').shuffle(seq)
    assign=dict(zip(LABELS,seq))
    prompts={l:((prep[m]+'\n\n') if prep[m] else '')+tasks+'\n' for l,m in assign.items()}
    plan={'version':VERSION,'seed':seed,'assignments':assign,'items_sha256':sha(tasks),'key_sha256':sha(json.dumps(key,sort_keys=True)),
          'generator_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'packet_sha256':{k:sha(s) for k,s in prompts.items()},
          'packet_bytes':{k:len(s.encode('utf-8')) for k,s in prompts.items()},
          'score':'Exact answers only. One point each. Missing, duplicate, malformed or incorrect IDs get zero. Malformed values are excluded from decision counts. Unrecognized lines invalidate the whole response. No retries. Report each family and all cases.',
          'interpretation':'Pilot only. A higher total than both controls is a reason to replicate. A tie is no observed advantage. Check incorrect actions and unnecessary holds separately. Count preparation overhead.'}
    return prompts,key,plan


def read_predictions(text, key):
    values={}
    extra=[]
    for line in text.splitlines():
        if not line.strip():continue
        row=line.strip().split()
        i=row[0]
        if i not in key:
            extra.append(line)
            continue
        if len(row)!=2 or i in values:
            values[i]=None
        else:
            answer=row[1]
            grammar={'P':'[A-E]','Q':'[01]{4}','T':'0|[1-9][0-9]*','R':'[A-F]{1,6}'}
            valid=bool(re.fullmatch(grammar[i[0]],answer))
            if i[0]=='R':valid=valid and ''.join(sorted(set(answer)))==answer
            values[i]=answer if valid or answer=='-' else None
    if extra:raise ValueError('Unrecognized lines. Preserve original answer. Review as a protocol deviation.')
    return values


def compare(folder,reveal=False,plan_sha256=None):
    original=(folder/'plan.json').read_bytes()
    digest=hashlib.sha256(original).hexdigest()
    if plan_sha256 is not None and digest!=plan_sha256:
        raise ValueError('Plan differs from the separately recorded digest')
    plan=json.loads(original.decode('utf-8-sig'))
    prompts,key,new=packets(plan['seed'])
    if new!=plan:raise ValueError('Changed generator, skill or study plan')
    report={}
    for label,arm in plan['assignments'].items():
        if (folder/(label+'.txt')).read_bytes()!=prompts[label].encode('utf-8'):
            raise ValueError('Changed packet '+label)
        result=folder/(label+'.answer')
        if not result.is_file():raise ValueError('Collect all answer files before scoring. For a failed run supply an empty .answer file.')
        raw=result.read_bytes()
        try:
            a=read_predictions(raw.decode('utf-8-sig'),key)
            invalid=any(a.get(i) is None for i in key)
        except ValueError:
            invalid=True
            a={}
        correct={i:a.get(i)==v for i,v in key.items()}
        report[arm]={'score':sum(correct.values()),'of':len(key),'by_family':{c:sum(ok for i,ok in correct.items() if i.startswith(c)) for c in 'PQTR'},
            'wrong_or_missing':[i for i in key if not correct[i]],
            'infeasible_choice':[i for i in key if key[i]=='-' and a.get(i) not in [None,'-']],
            'needless_hold':[i for i in key if key[i]!='-' and a.get(i)=='-'],
            'missing_or_malformed':[i for i in key if a.get(i) is None],
            'format_failure':invalid,'empty':not raw.strip(),
            'prompt_bytes':plan['packet_bytes'][label],'answer_sha256':hashlib.sha256(raw).hexdigest()}
    report['plan_sha256']=digest
    report['external_digest_checked']=plan_sha256 is not None
    report['paired']={}
    for arm in ('direct','checklist'):
        left=set(report[arm]['wrong_or_missing'])
        right=set(report['omhc']['wrong_or_missing'])
        report['paired']['omhc_vs_'+arm]={
            'gain_ids':sorted(left-right),'loss_ids':sorted(right-left),
            'score_difference':len(left)-len(right),
            'extra_prompt_bytes':report['omhc']['prompt_bytes']-report[arm]['prompt_bytes']}
    if reveal:report['answer_key']=key
    return report


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='operation',required=True)
    p=sub.add_parser('prepare')
    p.add_argument('folder',type=Path)
    p.add_argument('--seed')
    s=sub.add_parser('score')
    s.add_argument('folder',type=Path)
    s.add_argument('--reveal',action='store_true')
    s.add_argument('--plan-sha256',help='Check the digest saved separately during preparation.')
    args=parser.parse_args()
    if args.operation=='prepare':
        prompts,_,plan=packets(args.seed or secrets.token_hex(10))
        args.folder.mkdir(parents=True,exist_ok=False)
        for label,msg in prompts.items():
            (args.folder/(label+'.txt')).write_bytes(msg.encode('utf-8'))
        (args.folder/'plan.json').write_bytes(json.dumps(plan,indent=2).encode('utf-8'))
        print('Prepared 3 packets in',args.folder)
        print('Plan SHA-256',hashlib.sha256((args.folder/'plan.json').read_bytes()).hexdigest())
    else:
        print(json.dumps(compare(args.folder,args.reveal,args.plan_sha256),indent=2))


if __name__=='__main__':
    try:
        main()
    except (OSError,ValueError,TypeError,KeyError) as error:
        print('Could not complete the study operation.',error,file=sys.stderr)
        sys.exit(2)
