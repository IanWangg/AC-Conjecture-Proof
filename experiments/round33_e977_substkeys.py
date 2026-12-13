#!/usr/bin/env python3
"""Round 33 e977: run Round 32's key test S (experiments/round32_mech2_subst_keys.py, unchanged) on other classes.
Usage: python3 experiments/round33_e977_substkeys.py NAME R1 R2 [RANGE]
(the base torus relators R1, R2 must both be T(2,m) relators)."""
import sys
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
import round32_mech2_subst_keys as K
name, r1, r2 = sys.argv[1], sys.argv[2], sys.argv[3]
K.CANDS = {name: (r1, r2)}
sys.argv = [sys.argv[0]] + sys.argv[4:]
K.main()
