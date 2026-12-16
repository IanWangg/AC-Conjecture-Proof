# Round 51 twfam: the common quotient Q1 = <x, y | T, c5> of every G_w (w in W_t; research/round-51-twfam.md section 6).
# usage: gap -q -o 2g experiments/round51_twfam_q1.g < /dev/null
F := FreeGroup("a","b");; a := F.1;; b := F.2;;
wordOf := function(s) local w, c; w := One(F); for c in s do if c = 'x' then w := w*a; elif c = 'X' then w := w*a^-1; elif c = 'y' then w := w*b; else w := w*b^-1; fi; od; return w; end;;
T := wordOf("xxxxxyy");; t := wordOf("XYYYXyy");; c := wordOf("YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx");;
Q1 := F / [T, c];;
Print("Q1 abelian invariants: ", AbelianInvariants(Q1), "\n");
L := LowIndexSubgroupsFpGroup(Q1, 12);;
Print("Q1: subgroups of index <= 12: ", Length(L), " with indices ", List(L, H -> Index(Q1, H)), "\n");
QUIT;
