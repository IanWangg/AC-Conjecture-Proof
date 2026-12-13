# Round 33, track collins: small-period cyclic-cover quotients by GAP.  For each half (data from
# round33_collins_fbc.py gapdata) and p in [PMIN..PMAX]: G_p = < a_0..a_{p-1} | R shifted by j, indices mod p >
# (= the p-fold cyclic cover of G_W with x'^p killed); every epimorphism rho: G_p -> Q gives a periodic sequence
# rho(a_j), i.e. rho o phi^p = rho, hence G_W -> Q wr C_p (Lemma 3.1 of research/round-33-collins.md).
# Prints GQSEP lines when the cycle products of u and t have different cycle types.
SetInfoLevel(InfoWarning,0);
out:=OutputTextFile(OUTFILE,false); SetPrintFormattingStatus(out,false);
for rec_ in DATA do
  W:=rec_[1]; u:=rec_[2]; t:=rec_[3]; R:=rec_[5]; Lu:=rec_[6]; Lt:=rec_[7];
  found:=false;
  for p in [PMIN..PMAX] do
    if found then break; fi;
    F:=FreeGroup(p); g:=GeneratorsOfGroup(F);
    rels:=List([0..p-1], j->Product(R, ie->g[((ie[1]+j) mod p)+1]^ie[2]));
    Gp:=F/rels; gg:=GeneratorsOfGroup(Gp);
    for Qr in GROUPS do
      if found then break; fi;
      Q:=Qr[2]; n:=LargestMovedPoint(Q);
      hs:=GQuotients(Gp,Q);
      for hom in hs do
        im:=List(gg, a->Image(hom,a));
        Pu:=Product([0..p-1], j->Product(Lu, ie->im[((ie[1]+j) mod p)+1]^ie[2]));
        Pt:=Product([0..p-1], j->Product(Lt, ie->im[((ie[1]+j) mod p)+1]^ie[2]));
        if SortedList(CycleLengths(Pu,[1..n]))<>SortedList(CycleLengths(Pt,[1..n])) then
          AppendTo(out,"GQSEP ",W," ",u," ",t," p=",p," Q=",Qr[1]," n=",n," imgs=");
          for a in im do AppendTo(out,JoinStringsWithSeparator(List([1..n],i->String(i^a-1)),","),";"); od;
          AppendTo(out,"\n"); found:=true; break;
        fi;
      od;
    od;
  od;
  if not found then AppendTo(out,"GQNOSEP ",W," ",u," ",t," pmax=",PMAX,"\n"); fi;
od;
CloseStream(out);
QUIT;
