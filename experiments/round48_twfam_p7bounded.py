#!/usr/bin/env python3
"""Round 48 twfam: bounded search for torus partners of type T(2,5) AND T(2,7) of the two known members of W_t
(research/round-48-twfam.md, section 3.3).  R38's torus_list(P2, L) lists every T(2,P2) torus word t with |t| <= L
together with an automorphism phi with phi(t) ~ T_{P2}; t is a partner of w (with that transporter) iff phi(w) lies in
C_{P2} (R38 fullkey).  Only t with |det(ab t, ab w)| = 1 can be partners.  This is the R40 witness test
(round40_twcase_wpartners.py) applied to the members.  Computed and BOUNDED (|t| <= L, one transporter per t): it
is a consistency check of section 2 for P2 = 5 and the only evidence offered for P2 = 7.
usage: python3 round48_twfam_p7bounded.py L
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import cred, apply, ab, mat, mmul, minv
from round38_twinf_partners import torus_list, fullkey, KEY, TH, dleft
from round46_twfam_orbitdrv import word

L = int(sys.argv[1])
TLS = {P2: torus_list(P2, L) for P2 in (5, 7)}
for tag in ('m344', 'm504'):
    w = cred(word(tag))
    aw = ab(w)
    for P2 in (5, 7):
        n = 0
        found = []
        for t, phi in TLS[P2].items():
            at = ab(t)
            if abs(at[0] * aw[1] - at[1] * aw[0]) != 1:
                continue
            n += 1
            if fullkey(P2, cred(apply(phi, w))) == KEY[P2]:
                F = mmul(mmul(minv(mat(TH[P2])), mat(phi)), mat(TH[5]))
                found.append((t, len(t), dleft(F)))
        print(f'# {tag} type T(2,{P2}): {len(TLS[P2])} torus words of length <= {L}, {n} with |det(ab t, ab w)| = 1, '
              f'partners {len(found)}: {found}')
