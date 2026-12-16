# Round 48, track thick: GAP attempt for the last uncertified orbit U = (xYYZyZ, xxxxxxY, yzzzzzzyZ) (research/round-48-thick.md 4.2).
# Run: gap -q -o 2g experiments/round48_thick_gap_U.g < /dev/null   (it got through q = 49, 121, 125 and was stopped in q = 169;
# U was then certified by: round48_thick_pslq 401 7 --trace --pmin 212, image in PSL(2,239)).
SizeScreen([4000,24]);;
# orbit (xYYZyZ, xxxxxxY, yzzzzzzyZ): y = x^6 eliminated (Tietze), 2-generator presentation on x, z
F:=FreeGroup("x","z");; x:=F.1;; z:=F.2;;
rels:=[x^-11*z^-1*x^6*z^-1, x^6*z^6*x^6*z^-1];; G:=F/rels;; ok:=false;;
for q in [49,121,125,169,223,227,229,233,239,241,243,251,256,257,263,269,271,277,281,283,289] do
  if not ok then
    Q:=PSL(2,q);; h:=GQuotients(G,Q);;
    if Length(h)>0 then Print("RES QUOT PSL(2,",q,") IMG ", Image(h[1],G.1), " ; ", Image(h[1],G.1)^6, " ; ", Image(h[1],G.2), "\n");; ok:=true;; fi;
    Print("tried ", q, "\n");
  fi;
od;
if not ok then L:=LowIndexSubgroupsFpGroup(G,16);; Print("lowindex16 ", Length(L), "\n");; fi;
QUIT;;
