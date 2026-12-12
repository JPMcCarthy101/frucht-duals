"""Independent right-coset upper bound for an involution/triangle presentation.

A directed edge (i,g,j) asserts H w_i g = H w_j for representative words.
Propagate inverse edges and triangles with a queue. When the same successor
has two labels, identify the labels and transfer the discarded row. Matrix
elements, target equality, expected orders and saved coset tables are absent.
"""
from array import array
from collections import deque
from pathlib import Path
import sys

def upper_bound(filename, cap=200000):
    data=iter(Path(filename).read_text().splitlines())
    width,num_triples=map(int,next(data).split())
    relators=[tuple(map(int,next(data).split())) for _ in range(num_triples)]
    count,*subgroup=map(int,next(data).split())
    assert count==len(subgroup) and next(data,None) is None
    around=[[] for _ in range(width)]
    for a,b,c in relators:
        assert len({a,b,c})==3 and min(a,b,c)>=0 and max(a,b,c)<width
        for g,h,k in ((a,b,c),(b,c,a),(c,a,b)):
            around[g].append((h,k))
    parent=[]; rows=[]
    def add_label():
        i=len(rows)
        if i>=cap:raise RuntimeError("row cap reached; no bound")
        rows.append(array("i",[-1])*width);parent.append(i)
        return i
    def rep(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]];i=parent[i]
        return i
    add_label()
    work=deque((0,g,0) for g in subgroup)
    def propagate():
        while work:
            i,g,j=work.popleft()
            i,j=rep(i),rep(j)
            old=rows[i][g]
            if old!=-1:
                k=rep(old)
                if k!=j:
                    keep,lose=sorted((j,k))
                    parent[lose]=keep
                    work.extend((keep,h,v) for h,v in enumerate(rows[lose]) if v!=-1)
                    rows[lose]=None
                continue
            rows[i][g]=j
            work.append((j,g,i))  # g is an involution
            for h,k in around[g]:
                # For a triangle g,h,k, each two letters multiply to the third.
                if rows[i][h]!=-1:work.append((j,k,rows[i][h]))
                if rows[i][k]!=-1:work.append((j,h,rows[i][k]))
    propagate()
    u=0
    while u<len(rows):
        for g in range(width):
            if parent[u]!=u:break
            if rows[u][g]==-1:
                v=add_label()  # choose w_v = w_u g, imposing no equality
                work.append((u,g,v));propagate()
        u+=1
    survivors=[i for i in range(len(rows)) if parent[i]==i]
    for i in survivors:
        row=rows[i]
        assert -1 not in row
        for g,j in enumerate(row):
            assert rep(rows[rep(j)][g])==i
        for a,b,c in relators:
            assert rep(rows[rep(row[a])][b])==rep(row[c])
    print("Presentation:",width,"involutions,",len(relators),"triangles")
    print("Subgroup generator indices:",subgroup)
    print("Historical labels:",len(rows))
    print("Complete coset upper bound:",len(survivors))
    return len(survivors)

if __name__=="__main__":
    upper_bound(*sys.argv[1:2])

