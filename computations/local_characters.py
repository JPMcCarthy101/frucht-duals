"""Exact compatible local characters, using elimination over Z/p^k.

Output consists of explicit functions, not numerical ranks or heuristic NOs.
The verifier checks every commuting pair and conjugacy-class coverage.
"""
import json, math, random, sys, time
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:n//=p
        p+=1
    if n>1:yield n

def prime_power_part(n,p):
    q=1
    while n%p==0:q*=p;n//=p
    return q

def mul(x,y):
    return tuple(y[a] for a in x)  # GAP right-action convention

def power(x,n):
    out=tuple(range(len(x)))
    while n:
        if n&1:out=mul(out,x)
        x=mul(x,x);n//=2
    return out

class KernelSampler:
    """Exact elimination. The random choices only select verified witnesses."""
    def __init__(self, rows, variables, p, q):
        self.q=q;self.p=p;self.variables=list(variables)
        self.pivots={}; pending=[]
        def reduce(row):
            row={j:c%q for j,c in row.items() if c%q}
            while True:
                hit=next((j for j in row if j in self.pivots),None)
                if hit is None:break
                c=row.pop(hit)
                for j,b in self.pivots[hit].items():
                    v=(row.get(j,0)-c*b)%q
                    if v:row[j]=v
                    else:row.pop(j,None)
            return row
        for row in rows:
            row=reduce(row)
            unit=next((j for j in sorted(row) if row[j]%p),None)
            if unit is None:
                if row:pending.append(row)
            else:
                inv=pow(row.pop(unit),-1,q)
                self.pivots[unit]={j:c*inv%q for j,c in row.items()}
        remaining=[j for j in self.variables if j not in self.pivots]
        pending=[reduce(r) for r in pending]
        assert all(c%p==0 for r in pending for c in r.values())
        self.remaining=remaining
        self.child=None
        if q>p and remaining:
            self.child=KernelSampler([{j:c//p for j,c in r.items()} for r in pending],remaining,p,q//p)
        else:assert not any(pending)

    def sample(self,rng):
        q=self.q;p=self.p
        if self.child:
            values=self.child.sample(rng)
            for j in self.remaining:values[j]+=q//p*rng.randrange(p)
        else:values={j:rng.randrange(q) for j in self.remaining}
        for j,row in reversed(list(self.pivots.items())):
            values[j]=-sum(c*values[k] for k,c in row.items())%q
        return values

def main(n):
    start=time.monotonic()
    d=json.loads((ROOT/f'data/models/group_{n}.json').read_text())
    elements=list(map(tuple,d['elements']));lookup={g:i for i,g in enumerate(elements)}
    orders=d['element_orders'];reps=d['class_representatives']
    identity=lookup[tuple(range(d['degree']))]
    rng=random.Random(20261125)
    witnesses=[];detected=set()
    for p in factors(n):
        q=max(prime_power_part(o,p) for o in orders)
        inds=[i for i,o in enumerate(orders) if o>1 and prime_power_part(o,p)==o]
        indset=set(inds)
        rows=[{i:orders[i]%q} for i in inds if orders[i]%q]
        for a,b,c in d['commuting']:
            if a in indset and b in indset:
                r={}
                for j,v in [(a,1),(b,1),(c,-1)]:
                    if j!=identity:r[j]=(r.get(j,0)+v)%q
                rows.append({j:v for j,v in r.items() if v})
        print(n,'p',p,'modulus',q,'variables',len(inds),'rows',len(rows),flush=True)
        sampler=KernelSampler(rows,inds,p,q)
        parts=[]
        for i,g in enumerate(elements):
            r=prime_power_part(orders[i],p)
            exponent=0 if r==1 else orders[i]//r*pow(orders[i]//r,-1,r)
            parts.append(lookup[power(g,exponent)])
        newtotal=set()
        # Each saved witness is verified, so success does not rely on randomness.
        for iteration in range(30):
            val=sampler.sample(rng);val[identity]=0
            arr=[val[i] for i in parts]
            assert all((arr[a]+arr[b]-arr[c])%q==0 for a,b,c in d['commuting'])
            new={i for i in reps if arr[i] and i not in detected}
            if new:
                witnesses.append({'modulus':q,'values':arr,'detects':sorted(new)})
                detected.update(new);newtotal.update(new)
        print('detected class orders',[(i,orders[i]) for i in sorted(newtotal)],'elapsed',round(time.monotonic()-start,2),flush=True)
    out={'order':n,'seed':20261125,'identity_index':identity,'class_representatives':reps,
         'witnesses':witnesses,'undetected_representatives':[i for i in reps if i!=identity and i not in detected]}
    (Path.cwd()/f'local_characters_{n}.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print('RESULT',n,'undetected',[(i,orders[i]) for i in out['undetected_representatives']],flush=True)

if __name__=='__main__':
    for n in map(int,sys.argv[1:] or [168,360,660,1092,2448,2520,3420,5616,6048,6072]):main(n)
