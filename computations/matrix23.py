"""Build PSL(2,23) from its determinant-one matrices, independent of catalogue files."""
from itertools import product
from collections import deque, Counter
from pathlib import Path
import sys

def matrix_input(path):
    p=23
    def normal(A): return min(A,tuple(-v%p for v in A))
    def mul(X,Y):
        a,b,c,d=X; e,f,g,h=Y
        return normal(((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p))
    one=(1,0,0,1)
    group=sorted({normal(A) for A in product(range(p),repeat=4)
                  if (A[0]*A[3]-A[1]*A[2])%p==1})
    invol=[g for g in group if g!=one and mul(g,g)==one]
    index={x:i for i,x in enumerate(invol)}
    # Two distinct involutions commute iff their product is an involution.
    triples=[(i,j,index[v]) for i,a in enumerate(invol) for j in range(i+1,len(invol))
             if (v:=mul(a,invol[j])) in index and j<index[v]]
    assert (len(group),len(invol),len(triples))==(6072,253,506)
    # Certify generation independently of simplicity, with a small subset.
    gens=[];seen={one}
    for a in invol:
        if a in seen:continue
        gens.append(a);q=deque(seen)
        while q:
            g=q.popleft()
            for h in gens:
                gh=mul(g,h)
                if gh not in seen:seen.add(gh);q.append(gh)
    assert seen==set(group)
    basis={}
    for row in triples:
        mask=sum(1<<j for j in row)
        while mask:
            k=mask.bit_length()-1
            if k not in basis:basis[k]=mask;break
            mask^=basis[k]
    assert len(basis)==len(invol)
    # One Klein group, including the identity, has order exactly four in
    # the universal group: the lower bound is witnessed by evaluation.
    a,b,c=triples[0]
    for name,sub in [('G6072_matrix_trivial',()),('G6072_matrix_klein',(a,b,c))]:
        rows=[(len(invol),len(triples)),*triples,(len(sub),*sub)]
        (path/(name+'.txt')).write_text(''.join(' '.join(map(str,row))+'\n' for row in rows))
    print("SL(2,23)/{+I,-I}: 6072 elements, 253 involutions, 506 triples, rank 253.")
    print("Involution generators found for target:",len(gens))

if __name__=="__main__":matrix_input(Path(sys.argv[1]))

