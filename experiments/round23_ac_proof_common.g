F:=FreeGroup("a","b");;a:=F.1;;b:=F.2;;
P:=a^-1*b*a*b^-2;;Q:=a^-2*b*a^2*b^-2;;
G:=F/[P*a/P/b,Q*a/Q/b];;
Print(SimplifiedFpGroup(G),"\n");
SetInfoLevel(InfoFpGroup,2);
Print(CosetTableFromGensAndRels(GeneratorsOfGroup(F),RelatorsOfFpGroup(G),[b]:max:=2000000),"\n");QUIT;
