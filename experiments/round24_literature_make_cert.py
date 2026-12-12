#!/usr/bin/env python3
"""Round 24 (literature track): write the ordinary AC path P -> AK(3) of Shehper et al.
(arXiv:2408.15332v2, Appendix F; 53 h-moves) as an explicit JSON certificate in the
format of round24_literature_verify.py (ops: invert / mul / conj).  The certificate
proves only ORDINARY AC-equivalence of P and AK(3); it is not a stable trivialization.

Usage: python3 round24_literature_make_cert.py OUT.json
"""
import json
import sys

SEQ = [9, 7, 4, 8, 11, 5, 11, 9, 3, 10, 12, 7, 7, 9, 11, 5, 3, 5, 4, 3, 12, 5, 7, 7, 1, 9, 11,
       8, 3, 5, 10, 2, 6, 12, 9, 7, 5, 11, 10, 3, 8, 11, 9, 2, 10, 12, 5, 7, 9, 11, 1, 9, 8]
# h-move definitions (a = generator 1, b = generator 2; relator indices 0, 1)
H = {1: {'op': 'mul', 'i': 1, 'j': 0, 'e': 1, 'side': 'R'},    # r2 <- r2 r1
     2: {'op': 'mul', 'i': 0, 'j': 1, 'e': -1, 'side': 'R'},   # r1 <- r1 r2^-1
     3: {'op': 'mul', 'i': 1, 'j': 0, 'e': -1, 'side': 'R'},   # r2 <- r2 r1^-1
     4: {'op': 'mul', 'i': 0, 'j': 1, 'e': 1, 'side': 'R'},    # r1 <- r1 r2
     5: {'op': 'conj', 'i': 1, 'g': -1},                       # r2 <- a^-1 r2 a
     6: {'op': 'conj', 'i': 0, 'g': -2},                       # r1 <- b^-1 r1 b
     7: {'op': 'conj', 'i': 1, 'g': -2},                       # r2 <- b^-1 r2 b
     8: {'op': 'conj', 'i': 0, 'g': 1},                        # r1 <- a r1 a^-1
     9: {'op': 'conj', 'i': 1, 'g': 1},                        # r2 <- a r2 a^-1
     10: {'op': 'conj', 'i': 0, 'g': 2},                       # r1 <- b r1 b^-1
     11: {'op': 'conj', 'i': 1, 'g': 2},                       # r2 <- b r2 b^-1
     12: {'op': 'conj', 'i': 0, 'g': -1}}                      # r1 <- a^-1 r1 a


def ab(s):
    return [{'a': 1, 'A': -1, 'b': 2, 'B': -2}[c] for c in s]


cert = {'description': 'Ordinary AC path from the length-25 presentation P (MMS02 Theorem 1.4 with '
                       'w = x^-1 y z, after eliminating z) to AK(3) = (x^3 y^-4, x y x y^-1 x^-1 y^-1); '
                       'Shehper et al. arXiv:2408.15332v2 Appendix F. Ordinary AC only; NOT a stable '
                       'trivialization of anything.',
        'generators': 2, 'start': [ab('ABaBAbaBBabAb'), ab('BAbbABabaBBa')],
        'end': [ab('aaaBBBB'), ab('abaBAB')], 'moves': [H[h] for h in SEQ]}
with open(sys.argv[1], 'w') as f:
    json.dump(cert, f, indent=0)
