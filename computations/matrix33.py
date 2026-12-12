"""Write the original square and Klein relations using matrices for PSL(3,3)."""
from itertools import product
from pathlib import Path
import sys
from triangle_inputs import write_case

def determinant(m):
    a,b,c,d,e,f,g,h,i=m
    return (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)) % 3

def multiply(a,b):
    return tuple(sum(a[3*i+k]*b[3*k+j] for k in range(3)) % 3
                 for i in range(3) for j in range(3))

if __name__ == "__main__":
    destination=Path(sys.argv[1])
    destination.mkdir(parents=True,exist_ok=True)
    identity=(1,0,0,0,1,0,0,0,1)
    group=[m for m in product(range(3),repeat=9) if determinant(m)==1]
    involutions=[m for m in group if m!=identity and multiply(m,m)==identity]
    assert len(group)==5616 and len(involutions)==117
    # Involutions generate a nontrivial normal subgroup of the simple target.
    # SL(3,3) has trivial scalar centre. No sign quotient is taken here.
    outfile=destination/'G5616_matrix.txt'
    write_case(outfile,involutions,multiply,[])
    header,*body=outfile.read_text().splitlines()
    assert header=='117 234'
    pivots={}
    for triple in body[:-1]:
        row=sum(1<<int(i) for i in triple.split())
        while row:
            pivot=row.bit_length()-1
            if pivot not in pivots:
                pivots[pivot]=row
                break
            row ^= pivots[pivot]
    assert len(pivots)==117
    print('SL(3,3): 5616 elements, 117 involutions and binary rank 117.')

