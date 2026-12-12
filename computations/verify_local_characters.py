"""Verify explicit local-character certificates without a group theory package.

NumPy is used only for exact integer array indexing. The group, its conjugacy
classes, and ALL commuting pairs are independently reconstructed from the
permutations; supplied commuting-pair lists are not trusted.
"""
import json,sys,time
from pathlib import Path
from collections import deque
import numpy as np

ROOT=Path(__file__).resolve().parents[1]

def verify(n):
    start=time.monotonic()
    d=json.loads((ROOT/f'data/models/group_{n}.json').read_text())
    cert=json.loads((ROOT/f'data/characters/local_characters_{n}.json').read_text())
    es=np.array(d['elements'],dtype=np.int32);deg=es.shape[1]
    assert es.shape==(n,d['degree'])
    assert np.all(np.sort(es,axis=1)==np.arange(deg))
    lookup={tuple(a):i for i,a in enumerate(es)};assert len(lookup)==n
    ident=lookup[tuple(range(deg))];assert ident==cert['identity_index']
    def product(a,b):return lookup[tuple(es[b,es[a]])]
    # Recover generators and verify that the supplied list is precisely their group.
    generators=[];seen={ident}
    for candidate in range(n):
        if candidate in seen:continue
        generators.append(candidate)
        queue=deque(seen)
        while queue:
            a=queue.popleft()
            for b in generators:
                c=product(a,b)
                if c not in seen:seen.add(c);queue.append(c)
    assert len(seen)==n
    inverses={g:lookup[tuple(np.argsort(es[g]))] for g in generators}
    conjugacy=[];unused=set(range(n))
    while unused:
        r=min(unused);cl={r};queue=deque([r])
        while queue:
            a=queue.popleft()
            for g in generators:
                b=product(product(inverses[g],a),g)
                if b not in cl:cl.add(b);queue.append(b)
        assert cl<=unused
        unused-=cl;conjugacy.append(cl)
    claimed_reps=set(cert['class_representatives'])
    assert len(claimed_reps)==len(conjugacy)
    assert all(len(cl & claimed_reps)==1 for cl in conjugacy)
    orders=[]
    for a in range(n):
        b=a;k=1
        while b!=ident:b=product(b,a);k+=1;assert k<=n
        orders.append(k)
    assert orders==d['element_orders']
    values=[np.array(w['values'],dtype=np.int64) for w in cert['witnesses']]
    moduli=[w['modulus'] for w in cert['witnesses']]
    for v,m in zip(values,moduli):assert len(v)==n and v[ident]==0 and np.all((0<=v)&(v<m))
    pair_count=0;supplied=set(map(tuple,d['commuting']));reconstructed=set()
    invol=[i for i,o in enumerate(orders) if o==2];ti={a:i for i,a in enumerate(invol)}
    klein=set()
    for a in range(n):
        ab=es[:,es[a]]
        ba=es[a,es]
        commuting=np.flatnonzero(np.all(ab==ba,axis=1))
        for b0 in commuting:
            b=int(b0)
            if b<a:continue
            c=lookup[tuple(ab[b])];reconstructed.add((a,b,c));pair_count+=1
            for v,m in zip(values,moduli):assert (int(v[a])+int(v[b])-int(v[c]))%m==0
            if a!=b and a in ti and b in ti and c in ti:klein.add(tuple(sorted((ti[a],ti[b],ti[c]))))
    assert reconstructed==supplied
    uncovered=[]
    for cl in conjugacy:
        if ident in cl:continue
        r=next(iter(cl & claimed_reps))
        if not any(int(v[r])!=0 for v in values):uncovered.append(cl)
    basis={}
    for line in sorted(klein):
        x=sum(1<<j for j in line)
        while x:
            k=x.bit_length()-1
            if k not in basis:basis[k]=x;break
            x^=basis[k]
    if n in [2520,3420,5616,6072]:
        assert len(basis)==len(invol)
        assert set().union(*uncovered)==set(invol)
        result='K={1} union involutions'
    else:
        assert not uncovered
        result='K={1}'
    print(n,'classes',len(conjugacy),'characters',len(values),'commuting pairs',pair_count,
          'involutions',len(invol),'Klein triples',len(klein),'rank',len(basis),result,
          'seconds',round(time.monotonic()-start,2),flush=True)
    return {'order':n,'classes':len(conjugacy),'characters':len(values),'commuting_pairs':pair_count,
            'involutions':len(invol),'klein_triples':len(klein),'rank':len(basis),'K_size':1+sum(map(len,uncovered))}

if __name__=='__main__':
    ns=list(map(int,sys.argv[1:] or [168,360,660,1092,2448,2520,3420,5616,6048,6072]))
    results=[verify(n) for n in ns]

    print('ALL LOCAL-CHARACTER CERTIFICATES VERIFIED')
