"""Build the exact triangle presentations, separately from their enumerator."""
from itertools import permutations
from pathlib import Path
import json,sys

def write_case(path, inv, product, subgroup):
    lookup={x:i for i,x in enumerate(inv)}
    triples=[]
    for i,a in enumerate(inv):
        for j in range(i+1,len(inv)):
            k=lookup.get(product(a,inv[j]),-1)
            if k>j: triples.append((i,j,k))
    sub=[lookup[t] for t in subgroup]
    rows=[(len(inv),len(triples)),*triples,(len(sub),*sub)]
    path.write_text(''.join(' '.join(map(str,row))+'\n' for row in rows))
    print(path.name,len(inv),len(triples),len(sub))

def a8(out):
    e=tuple(range(8))
    def mul(a,b): return tuple(a[i] for i in b)
    def even(a):return sum(x>y for i,x in enumerate(a) for y in a[i+1:])%2==0
    inv=[x for x in permutations(e) if x!=e and even(x) and mul(x,x)==e]
    # The even Klein subgroup on each half of four letters, direct product.
    E=[x for x in inv if set(x[:4])==set(range(4)) and
       all(sum(x[i]!=i for i in h) in (0,4) for h in (range(4),range(4,8)))]
    assert len(E)==15
    write_case(out/'A8.txt',inv,mul,E)

def main():
    directory=Path(sys.argv[1])
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    for n in (3420,5616,6072):
        data=json.loads((directory/f'group_{n}.json').read_text())
        inv=[tuple(x) for x,o in zip(data['elements'],data['element_orders']) if o==2]
        write_case(out/f'G{n}.txt',inv,lambda a,b:tuple(a[i] for i in b),[])
    a8(out)

if __name__=="__main__":main()

