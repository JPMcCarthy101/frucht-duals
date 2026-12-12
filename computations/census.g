# GAP 4.12.1 has the perfect catalogue in its core library; later versions
# may require LoadPackage("perfgrp"). Run from the deliverable directory.
if not IsBound(SizesPerfectGroups) then LoadPackage("perfgrp"); fi;
LoadPackage("smallgrp");;
Reset(GlobalMersenneTwister,20261125);;
SetInfoLevel(InfoWarning,0);;
SizeScreen([4096,100000]);;
IsCCTLocal := function(G)
    local Z,x;
    Z:=Centre(G);
    return ForAll(ConjugacyClasses(G),c->
        Representative(c) in Z or IsAbelian(Centralizer(G,Representative(c))));
end;
Print("GAP ",GAPInfo.Version,"; deterministic seed 20261125\n");
orders:=Filtered(SizesPerfectGroups(),n->n>1 and n<7560);;
Assert(0,orders=Filtered([2..7559],n->NumberPerfectGroups(n)>0));
Print("orders=",orders,"\nclasses=",Sum(orders,NumberPerfectGroups),"\n");
PrintTo("census_raw.csv","order,perfgrp_index,catalogue_name,is_perfect,is_CCT,centre_order,simple_quotients,normal_subgroup_orders\n");
for n in Concatenation(orders,[7560]) do
    for k in [1..NumberPerfectGroups(n)] do
        G:=PerfectGroup(IsPermGroup,n,k);;
        Assert(0,Size(G)=n and IsPerfectGroup(G));
        ns:=NormalSubgroups(G);;
        qs:=[];;
        for N in ns do
            if Size(N)<n then
                Q:=FactorGroup(G,N);;
                if IsSimpleGroup(Q) then AddSet(qs,Size(Q)); fi;
            fi;
        od;
        Assert(0,Length(qs)>0);
        cct:=IsCCTLocal(G);;
        AppendTo("census_raw.csv",n,",",k,",\"",Name(G),"\",true,",cct,",",Size(Centre(G)),",\"",qs,"\",\"",List(ns,Size),"\"\n");
        Print([n,k]," ",Name(G)," CCT=",cct," simple quotient orders=",qs,"\n");
    od;
od;
exceptions:=[];; nonabelian:=0;;
for n in [2..31] do
    for k in [1..NumberSmallGroups(n)] do
        G:=SmallGroup(n,k);;
        if not IsAbelian(G) then
            nonabelian:=nonabelian+1;
            if not IsCCTLocal(G) then Add(exceptions,[n,k]); fi;
        fi;
    od;
od;
Print("nonabelian small groups below 32=",nonabelian,"; non-CCT=",exceptions,"\n");
Assert(0,exceptions=[[24,12]]);
Assert(0,IdGroup(SymmetricGroup(4))=[24,12]);
Print("ALL CENSUS CHECKS PASSED\n");
QUIT;
