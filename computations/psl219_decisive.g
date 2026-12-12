# Self-contained decisive calculation; tested with GAP 4.12.1.
# No external package or precomputed presentation is used.
# All entries are residues 0,...,18; a tuple represents a matrix modulo +/-I.
SetInfoLevel(InfoFpGroup,2);;
Canon19 := a -> Minimum(a,List(a,x->(-x) mod 19));;
Mul19 := function(a,b)
    return Canon19(List([a[1]*b[1]+a[2]*b[3],a[1]*b[2]+a[2]*b[4],
                        a[3]*b[1]+a[4]*b[3],a[3]*b[2]+a[4]*b[4]],
                       x->x mod 19));
end;;
one := [1,0,0,1];;
matrices := Set(List(Filtered(Cartesian([0..18],[0..18],[0..18],[0..18]),
                a->(a[1]*a[4]-a[2]*a[3]) mod 19=1),Canon19));;
Assert(0,Length(matrices)=3420);
involutions := Filtered(matrices,a->a<>one and Mul19(a,a)=one);;
Assert(0,Length(involutions)=171);
triples := [];;
for i in [1..170] do
    for j in [i+1..171] do
        c := Mul19(involutions[i],involutions[j]);;
        k := Position(involutions,c);;
        if k<>fail and Mul19(involutions[j],involutions[i])=c then
            AddSet(triples,Set([i,j,k]));
        fi;
    od;
od;
Assert(0,Length(triples)=285);
# Lower bound: explicitly check that the target involutions generate all matrices.
seen := List(matrices,x->false);;
seen[Position(matrices,one)] := true;; queue := [one];; cursor := 1;;
while cursor<=Length(queue) and Length(queue)<3420 do
    for t in involutions do
        c := Mul19(queue[cursor],t);; k := PositionSorted(matrices,c);;
        Assert(0,matrices[k]=c);
        if not seen[k] then seen[k]:=true; Add(queue,c); fi;
    od;
    cursor := cursor+1;
od;
Assert(0,Length(queue)=3420);
Print("Target order 3420; 171 involutions generate the target; 285 triples\n");
# Perfectness: abelianisation is F_2^171 modulo the incidence rows.
M := NullMat(285,171,GF(2));;
for i in [1..285] do
    for j in triples[i] do M[i][j]:=One(GF(2)); od;
od;
Assert(0,RankMat(M)=171);
Print("Binary incidence rank 171: presented group is perfect\n");
# Original presentation: only squares and one product for each Klein triple.
F := FreeGroup(171);; f := GeneratorsOfGroup(F);;
rels := Concatenation(List(f,x->x^2),
            List(triples,t->f[t[1]]*f[t[2]]*f[t[3]]));;
Assert(0,Length(rels)=456);
# Upper bound: the empty subgroup list denotes the TRIVIAL subgroup.
table := GAPTCENUM.CosetTableFromGensAndRels(f,rels,[]:
                                  max:=250000,silent:=true);;
Assert(0,table<>fail);
Assert(0,Length(table[1])=3420);
Print("Completed original-presentation enumeration over the trivial subgroup: 3420\n");
Print("ISOMORPHISM ESTABLISHED: U2(PSL(2,19)) = PSL(2,19)\n");
QUIT;
