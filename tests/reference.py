"""Independent finite reference for rendered test cases. Never give this to a solver."""
from itertools import product
import re

def check(x):
    if not x: raise RuntimeError('validation failed')

def solve(text):
    """Use only the rendered packet. Brute-force timing and policies. Trace ancestors backwards."""
    out={}
    for t in text.splitlines():
        if not re.match('^[PQTR][1-4] ',t): continue
        i,line=t.split(' ',1)
        if i[0]=='P':
            rows=[s.split() for s in line.split(' / ')]
            check(len(rows)==4 and all(len(r)==5 for r in rows))
            for cost in range(1,10):
                fit=[k for k in range(5) if all(r[k]!='X' and int(r[k])<=cost for r in rows)]
                if fit:break
            out[i]='ABCDE'[fit[0]] if fit else '-'
        if i[0]=='Q':
            menus=[s.split('/') for s in line.split()]
            candidates=[]
            for a,b,c,d in product(*menus):
                if a[0]==b[0] and c[0]==d[0] and a[1]==c[1] and b[1]==d[1]:
                    candidates.append(a[0]+c[0]+a[1]+b[1])
            out[i]=min(candidates,default='-')
        if i[0]=='T':
            modes=[[int(n) for n in re.findall('[0-9]+',m)] for m in line.split('/')]
            def fits(n,d,w,l,h,r,t):
                start=n+d
                return all(l<=k<=h for k in range(start,start+w+1)) or all(r<=k<=t for k in range(start,start+w+1))
            end=max(m[-1] for m in modes)
            out[i]=next((str(n) for n in range(end,-1,-1) if all(fits(n,*m) for m in modes)),'-')
        if i[0]=='R':
            parts=line.split()
            pred={s[0]:s[2:].replace('.','') for s in parts[:6]}
            changed=set(parts[6].split('=')[1])
            uncertain=set(parts[7].split('=')[1])
            withheld=set(parts[8].split('=')[1])
            def current(j):return j not in changed|uncertain and all(current(k) for k in pred[j])
            out[i]=''.join(j for j in sorted(changed-uncertain-withheld) if all(current(k) for k in pred[j])) or '-'
    check(len(out)==16)
    return out
