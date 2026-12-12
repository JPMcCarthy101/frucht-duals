# Data and indexing

## Original presentations

For a target group $Q$, take one abstract involution $g_a$ for each nonidentity involution $a$ of $Q$. For distinct commuting involutions $a,b$ put $c=ab$. The single relator $g_a g_b g_c=1$, together with the three squares, makes the generators commute and makes any one the product of the other two. Each unordered triple is included once.

Each file in `presentations/` begins with the number of generators and the number of triples. The next lines are triples of **zero-based** generator indices. The last line is the number of subgroup generators followed by their indices. A last line containing just `0` means the trivial subgroup. All generators implicitly square to the identity.

| Data filename | Index convention and subgroup |
|---|---|
| `A8.txt` | Even involutions in lexicographic order on permutations of 0 through 7. Use all 15 nonidentity elements of the two regular Klein groups on disjoint halves and their products. |
| `G3420.txt`, `G5616.txt`, `G6072.txt` | Involutions in the archived GAP permutation model, in the order of its element list. Trivial subgroup. |
| `G5616_matrix.txt` | Lexicographic row-major determinant-one matrices over the field of three elements, restricted to nonidentity involutions. The scalar centre is trivial. Trivial subgroup. |
| `G6072_matrix_klein.txt`, `G6072_matrix_trivial.txt` | Lexicographically smaller of a determinant-one two-by-two matrix and its negative over the field of 23 elements. Use the first listed Klein triple or the empty subgroup, respectively. |

The historical `trace/psl219_original.g` contains the original **one-based** generator and triple indices of the PSL(2,19) run. The matrix ordering is lexicographic on the canonical representatives modulo sign, followed by restriction to trace zero. The trace checker reconstructs all target triples with this indexing. The compressed file `trace/psl219_trace.txt.gz` records definitions, two-edge triangle deductions and coincidences in that same run. Its record reader is `computations/check_gap_trace.py`. Do not transfer a generator index between files using different models.

## Local characters

The `models/group_N.json` files give explicit permutations as zero-based image lists, the GAP element ordering, orders, class representatives and the exported commuting products. The `characters/local_characters_N.json` files use the same positions. Each witness gives a modulus and one residue per element. The verifier regenerates the group, the orders, the conjugacy classes, and every commuting pair. In the permutation convention used by the local-character checker the product of positions $a,b$ has image list $b[a[i]]$. Reversing the convention on a commuting pair gives the same triple. For the five quotient models used at the minimum, `models/local_models_provenance.json` relates the generator positions to the independent GAP isomorphism checks.

## Perfect groups

`catalogue/census_raw.csv` is the GAP perfect-catalogue export. It records the actual catalogue name and identifier, perfectness, CCT status, centre, orders of nontrivial simple quotients, and normal-subgroup orders. The pair (order, index) is a Perfect Groups Library identifier. Each row of `catalogue/perfect_census.csv` supplements it with the group description, Frucht decision, proof or obstruction, and repository-relative paths. The source of exhaustiveness is the Holt–Plesken catalogue with Hulpke's subsequent work, as cited in Appendix A.

