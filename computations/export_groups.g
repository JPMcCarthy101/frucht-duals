# Exact permutation models and every commuting product. No random searches.
if not IsBound(SizesPerfectGroups) then LoadPackage("perfgrp"); fi;
Reset(GlobalMersenneTwister,20261125);;
SizeScreen([4096,100000]);;
for n in [168,360,660,1092,2448,2520,3420,5616,6048,6072] do
    G:=PerfectGroup(IsPermGroup,n,1);;
    Assert(0,Size(G)=n and IsSimpleGroup(G));
    es:=Elements(G);; deg:=LargestMovedPoint(G);;
    f:=Concatenation("group_",String(n),".json");;
    PrintTo(f,"{\"order\":",n,",\"degree\":",deg,",\"elements\":",List(es,g->List([1..deg],i->i^g-1)),",\"element_orders\":",List(es,Order),",\"class_representatives\":",List(ConjugacyClasses(G),c->Position(es,Representative(c))-1),",\"commuting\":[");
    first:=true;;ct:=0;;
    for i in [1..n] do
        for h in Elements(Centralizer(G,es[i])) do
            j:=Position(es,h);;
            if i<=j then
                if not first then AppendTo(f,","); fi;
                AppendTo(f,[i-1,j-1,Position(es,es[i]*h)-1]);
                first:=false;ct:=ct+1;
            fi;
        od;
    od;
    AppendTo(f,"]}\n");
    Print("exported ",n," degree ",deg," commuting pairs ",ct,"\n");
od;
QUIT;
