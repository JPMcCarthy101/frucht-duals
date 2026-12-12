# Catalogue proof in the precise minimum range; tested with GAP 4.12.1.
# Recent GAP installations may require the separate PerfGrp package.
if not IsBound(NumberPerfectGroups) then LoadPackage("perfgrp"); fi;
counts := List([2..3420],NumberPerfectGroups);;
Assert(0,Sum(counts{[1..3418]})=30 and counts[3419]=1);
Print("order,index,catalogue name,simple quotient orders\n");
for n in [2..3420] do
    for k in [1..NumberPerfectGroups(n)] do
        G := PerfectGroup(IsPermGroup,n,k);;
        Assert(0,Size(G)=n and IsPerfectGroup(G));
        quotients := [];;
        for N in NormalSubgroups(G) do
            if Size(N)<n then
                Q := FactorGroup(G,N);;
                if IsSimpleGroup(Q) then AddSet(quotients,Size(Q)); fi;
            fi;
        od;
        Print(n,",",k,",",Name(G),",",quotients,"\n");
    od;
od;
Print("CENSUS VERIFIED: 30 nontrivial perfect groups below 3420, one at 3420\n");
QUIT;
