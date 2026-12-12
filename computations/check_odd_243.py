"""Enumerate the trivial-subgroup cosets of the five homogeneous rows at p=3.

Requires SymPy 1.14. This is supplementary to the all-prime proof.
"""
from itertools import combinations
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup

def main():
    free, *letters = free_group("a,b,c,d,u,v,r,s,w")
    a,b,c,d,u,v,r,s,w = letters
    rows = [(a,c,u), (b,d,v), (a,d,r), (b,c,s), (u,v,w)]
    relators = [generator**3 for generator in letters]
    for row in rows:
        x,y,z = row
        relators.append(x*y*z**-1)
        for left,right in combinations(row, 2):
            relators.append(left*right*left**-1*right**-1)
    group = FpGroup(free, relators)
    cosets = group.coset_enumeration([], strategy="relator_based")
    assert cosets.is_complete()
    cosets.compress()
    assert len(cosets.table) == 243
    print("Five original rows, 9 generators, 29 relators, trivial subgroup: 243 cosets.")

if __name__ == "__main__":
    main()

