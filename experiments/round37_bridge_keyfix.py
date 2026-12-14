# Round 37, track bridge.  Correct Round 26/30 key of a torus state (x^P y^2, s): Gbar-necklace and chi normalised JOINTLY
# (rotation, reversal, iota: e -> -e with chi -> -chi).  round36_peak_keys/ekeys normalise the necklace but use |chi|.
# Usage: python3 experiments/round37_bridge_keyfix.py   (prints the keys of s0 and W2 moved to x^7y^2)
import sys
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round36_peak_wh import *
from round36_peak_keys import gbar_necklace, chi
def fullkey(P, s):
    """correct R26/R30 key of the state (x^P y^2, s): necklace and chi normalised jointly over rotation, inversion, iota"""
    seq = gbar_necklace(P, s); c = chi(P, s)
    neg = lambda t: tuple((-e) % P for e in t)
    cands = []
    for t, cc in [(seq, c), (tuple(reversed(seq)), c), (neg(seq), -c), (tuple(reversed(neg(seq))), -c)]:
        for i in range(max(1,len(t))): cands.append((t[i:] + t[:i], cc))
    return min(cands)
if __name__ == '__main__':
    r0='xxxxyXXXy'; s0='xyXYYYXYYYXyxyyy'
    phi=('x','xxxy')
    W2='xxxxyXXXYYYXYYYXYxyyyxyyyxyyy'
    for nm,w in [('s0',s0),('W2',W2)]:
        wn=cred(apply(phi,w)); print(nm, gbar_necklace(7,wn), chi(7,wn), fullkey(7,wn))
