#!/usr/bin/env python3
"""Replay only justified elementary steps from the instrumented GAP run.

This is not a Todd--Coxeter search. Every D/C record must display two already
known edges and a defining Klein triple. Coincidences then propagate by the
rule: equal rows have equal entries in every generator column.
"""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import product
import gzip, hashlib, json, re, sys

ROOT = Path(__file__).resolve().parent.parent
presentation_text = (ROOT/'data'/'trace'/'psl219_original.g').read_text()
triples = {tuple(t) for t in json.loads(re.search(r'triples:=(\[.*?\]);',presentation_text,re.S).group(1))}
assert len(triples) == 285

class EqualRows:
    def __init__(self):
        self.parent=[0,1]
        self.entries=[{},{}]
        self.definition=[None, None]
        self.merges=0
    def find(self,x):
        while self.parent[x]!=x:
            self.parent[x]=self.parent[self.parent[x]]
            x=self.parent[x]
        return x
    def get(self,x,a):
        v=self.entries[self.find(x)].get(a)
        return None if v is None else self.find(v)
    def impose(self,x,a,y):
        x,y=self.find(x),self.find(y)
        pending=[]
        for u,v in ((x,y),(y,x)):
            old=self.entries[u].get(a)
            if old is None:self.entries[u][a]=v
            else:pending.append((old,v))
        while pending:
            p,q=map(self.find,pending.pop())
            if p==q:continue
            p,q=sorted((p,q))
            self.parent[q]=p
            self.merges+=1
            oldrow=self.entries[q]
            self.entries[q]={}
            for b,v in oldrow.items():
                if b in self.entries[p]:pending.append((self.entries[p][b],v))
                else:self.entries[p][b]=v
    def define(self,p,a,q):
        assert q==len(self.parent), 'This replay expects the observed run with no row-slot reuse'
        self.parent.append(q)
        self.entries.append({})
        self.definition.append((p,a))
        self.impose(p,a,q)

trace = Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'data'/'trace'/'psl219_trace.txt.gz'
stream = gzip.open(trace,'rt') if trace.suffix=='.gz' else trace.open()
rows=EqualRows();counts=Counter();examples=defaultdict(list);bursts=Counter()
active=peak=1;summary=None;hist=[];first_coincidence=None
with stream:
    assert next(stream).strip()=='GAP_4_12_1_TC_TRACE_1'
    for lineno,line in enumerate(stream,2):
        f=line.split();tag=f[0];v=list(map(int,f[1:]));counts[tag]+=1
        if len(examples[tag])<12:examples[tag].append(v)
        if tag=='F':
            p,a,q,call,reported_active=v
            assert call==counts['F'] and 1<=a<=171
            rows.define(p,a,q)
            active+=1;peak=max(peak,active)
            assert active==reported_active
        elif tag in ('D','C'):
            p,a,q,x,m,y,old,call=v
            assert tuple(sorted((a,x,y))) in triples
            assert rows.get(p,x)==rows.find(m), (lineno,'first witness edge')
            assert rows.get(m,y)==rows.find(q), (lineno,'second witness edge')
            if tag=='C':
                assert rows.get(p,a)==rows.find(old)
                if first_coincidence is None:first_coincidence={'line':lineno,'record':v,'rows_defined':counts['F']+1}
            else:assert old==0
            rows.impose(p,a,q)
        elif tag=='M':
            p,q,call=v
            assert rows.find(p)==rows.find(q)
            active-=1;bursts[call]+=1
        elif tag=='P':
            source,other,column,p,q,call=v
            assert rows.find(source)==rows.find(other)
            assert rows.find(p)==rows.find(q), (lineno,'propagated coincidence')
            active-=1;bursts[call]+=1
        elif tag=='SUMMARY':summary=v
        elif tag=='H':hist.append(v)
        else:raise AssertionError((lineno,tag))
assert summary is not None
assert summary==[counts['F']+1,active,peak,counts['M'],counts['P'],counts['D'],sum(h[3] for h in hist),0]
assert len(hist)==285 and {tuple(h[:3]) for h in hist}==triples
assert sum(h[4] for h in hist)==counts['D']
assert sum(h[5] for h in hist)==counts['C']==counts['M']
roots=[i for i in range(1,len(rows.parent)) if rows.find(i)==i]
assert len(roots)==active==3420
assert rows.merges==counts['M']+counts['P']==18860
assert counts['F']+1==22280
for r in roots:
    for a in range(1,172):
        s=rows.get(r,a)
        assert s is not None and rows.get(s,a)==r
    for a,b,c in triples:
        assert rows.get(rows.get(rows.get(r,a),b),c)==r

# Separate concrete-group check; NEVER used to justify a merge above.
def canon(A):
    A=tuple(x%19 for x in A)
    return min(A,tuple(-x%19 for x in A))
def mul(A,B):
    a,b,c,d=A;e,f,g,h=B
    return canon((a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h))
G=sorted({canon(A) for A in product(range(19),repeat=4) if (A[0]*A[3]-A[1]*A[2])%19==1})
I=[A for A in G if (A[0]+A[3])%19==0]
assert (len(G),len(I))==(3420,171)
index={a:i+1 for i,a in enumerate(I)}
assert all(mul(a,a)==canon((1,0,0,1)) for a in I)
matrix_triples=set()
for i,a in enumerate(I,1):
    for j in range(i+1,len(I)+1):
        k=index.get(mul(a,I[j-1]),0)
        if j<k:matrix_triples.add((i,j,k))
assert matrix_triples==triples
images=[None,canon((1,0,0,1))]
for p,a in rows.definition[2:]:images.append(mul(images[p],I[a-1]))
assert all(images[i]==images[rows.find(i)] for i in range(1,len(images)))
assert {images[r] for r in roots}==set(G)
assert all(images[rows.get(r,a)]==mul(images[r],I[a-1]) for r in roots for a in range(1,172))
result={'status':'COMPLETE elementary replay: upper bound 3420; separate matrix lower bound 3420',
        'historical_rows':len(rows.parent)-1,'surviving_rows':len(roots),
        'maximum_active_rows':peak,'primary_coincidences':counts['M'],
        'propagated_coincidences':counts['P'],'total_identifications':rows.merges,
        'triangle_deductions':counts['D'],'triangle_scans':sum(h[3] for h in hist),
        'first_coincidence':first_coincidence,'largest_deletion_burst':max(bursts.values()),
        'deletion_bursts':sorted(bursts.items()),'examples':dict(examples),
        'triangle_statistics':hist,
        'input_presentation_sha256':hashlib.sha256(presentation_text.encode()).hexdigest()}

print(json.dumps({k:v for k,v in result.items() if k not in ['examples','triangle_statistics','deletion_bursts']},indent=2))
