#!/usr/bin/env python3
"""Round 49, track exact: write a copy of experiments/round48_exact_dr3.cpp with the extra flag --noc3 (certify3 computes DR2^full
only and skips the weak C3 step), used for the Question 3 runs (research/round-49-exact.md section 4).  Every substitution is
checked (exactly one match).  usage: python3 round49_exact_noc3.py round48_exact_dr3.cpp OUT.cpp"""
import sys
src = open(sys.argv[1]).read()
subs = [
    ("static bool C3F = false;", "static bool NOC3 = false;   // Round 49: certify3 without C3 (DR2^full only)\nstatic bool C3F = false;"),
    ('    else if (o == "--maxsig") MAXSIG = atoi(argv[++a]);',
     '    else if (o == "--maxsig") MAXSIG = atoi(argv[++a]);\n    else if (o == "--noc3") NOC3 = true;'),
    ("C3_GAPLESS_REJECTED = 0; if (C3F) c3cands_f(", "C3_GAPLESS_REJECTED = 0; if (NOC3) {} else if (C3F) c3cands_f("),
]
for a, b in subs:
    if src.count(a) != 1: raise SystemExit('pattern count %d for %r' % (src.count(a), a))
    src = src.replace(a, b)
open(sys.argv[2], 'w').write(src)
