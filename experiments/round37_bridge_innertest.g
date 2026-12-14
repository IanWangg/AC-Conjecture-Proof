# Round 37, track bridge.  Is tau = (x -> XYYY, y -> y) [resp. tau1 = (x -> X, y -> xxxy)] inner on the image of G_{W2} [G_{W1}]
# in its transitive coset actions of small index?  (If tau were inner on G_W, it would be inner on every such image.)
# Usage: gap -q -o 2g experiments/round37_bridge_innertest.g < /dev/null
F := FreeGroup("a","b");; a := F.1;; b := F.2;;
Wd := function(s) local w, c; w := One(F);
  for c in s do if c='x' then w:=w*a; elif c='X' then w:=w*a^-1; elif c='y' then w:=w*b; elif c='Y' then w:=w*b^-1; fi; od;
  return w; end;;
W2 := Wd("xxxxyXXXYYYXYYYXYxyyyxyyyxyyy");; G := F/[W2];;
W1 := Wd("xxxyxxxyxxYYYXyyyXYXXXYXXXYXy");; G1 := F/[W1];;
test := function(G, tx, ty, name, maxidx)
  local H, hom, Q, pa, pb, ta, tb, nin, nact, ks, k, ok, C, kk;
  nin := 0; nact := 0; ks := [-40..40];
  for H in LowIndexSubgroupsFpGroup(G, maxidx) do
    if Index(G,H) = 1 then continue; fi;
    nact := nact + 1;
    hom := FactorCosetAction(G, H);; Q := Image(hom);;
    pa := Image(hom, G.1);; pb := Image(hom, G.2);;
    ta := MappedWord(Wd(tx), [a,b], [pa,pb]);; tb := MappedWord(Wd(ty), [a,b], [pa,pb]);;
    # is tau inner on Q: exists g in Q with pa^g = ta, pb^g = tb ?
    C := RepresentativeAction(Q, [pa,pb], [ta,tb], OnTuples);
    if C <> fail then nin := nin + 1; fi;
    # conjugators of the form y^k: k with pb^-k * pa * pb^k = ta (GAP: g^h = h^-1 g h)
    ks := Filtered(ks, k -> pa^(pb^k) = ta and pb^(pb^k) = tb);
  od;
  Print(name, ": coset actions of index <= ", maxidx, ": ", nact, "; tau inner on the image in ", nin, "; surviving k (y^k conjugator, |k| <= 40): ", ks, "\n");
end;;
test(G, "XYYY", "y", "W2", 10);
test(G1, "X", "xxxy", "W1", 8);
QUIT;
