#!/usr/bin/env python3
"""Round 42, track exact: is the one-layer (ladder / bead / brick-wall) enumeration of Round 41 complete beyond P3?  For C(7) classes that
are not P3 (P_6 < |W| <= 2 P_3), the Dehn-reduced words of a large undirected ball of s (all of them are partners of s: sound) are
compared with the words enumerated by round41_exact_dr.Rel.DR from the Dehn reduction u of s (also sound: every enumerated word is
conjugate to u).  A ball word that is not enumerated shows that the one-layer enumeration is incomplete for that class.
modes:  pick SIG N SEED L > lines   (N random component lines of the signature with a C(7), non-P3, non-proper-power class; line format
                                     "W s CAP BUDGET L" for open42 --ballwords with CAP = max(L, |s|) + 2m)
        compare BALLFILE L          (ball words vs enumeration)"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round41_exact_dr import Rel, canon, cyc_reduce
from collections import Counter
def Pk(R, k):
    n = R.n; best = 0
    for r in R.R:
        rr = r + r + r
        for start in range(n):
            pos = start
            for _ in range(k):
                j = pos
                while j < start + n and R.pref.get(rr[pos:j + 1], 0) >= 2: j += 1
                if j == pos: break
                pos = j
            best = max(best, pos - start)
    return best
def three_sites(R, z):
    """cyclic subwords a of z that are complements (in an element of R) of a product of <= 3 nonempty pieces: (length, |W| - length)"""
    n = R.n; N = len(z); zz = z + z; out = []
    for p in range(N):
        for r in R.byfirst[zz[p]]:
            la = 0
            while la < min(N, n) and r[la] == zz[p + la]: la += 1
            for l in range(1, la + 1):
                b = r[l:]; rr = b; pos = 0; k = 0
                while pos < len(b) and k < 3:
                    j = pos
                    while j < len(b) and R.pref.get(b[pos:j + 1], 0) >= 2: j += 1
                    if j == pos: break
                    pos = j; k += 1
                if pos >= len(b) and len(b) > 0: out.append((l, len(b)))
    return out
mode = sys.argv[1]
if mode == 'pick':
    sig, N, seed, L = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    rng = random.Random(seed); lines = []
    for ln in open(sig):
        if ln.startswith('C '): f = ln.split(); lines.append((f[2], f[3]))
    rng.shuffle(lines); cache = {}; cnt = Counter(); out = 0
    for W, s in lines:
        if out >= N: break
        if W not in cache:
            R = Rel(W); c7 = Pk(R, 6) < R.n; cache[W] = (R, c7)
        R, c7 = cache[W]
        cnt['lines'] += 1
        if R.pp or R.p3 or not c7: continue
        cap = max(L, len(s)) + 2 * R.m
        if cap > 60: cnt['cap > 60'] += 1; continue
        print(W, s, cap, 400000, L); out += 1
    print('# pick:', dict(cnt), file=sys.stderr)
elif mode == 'compare':
    L = int(sys.argv[3]); tot = Counter()
    for ln in open(sys.argv[2]):
        if not ln.startswith('BALLW '): continue
        f = ln.split(); W, s, cap, full, words = f[1], f[2], int(f[3]), f[6] == '1', f[11:]
        R = Rel(W); tot['lines'] += 1
        A = {canon(w) for w in words if len(w) <= L and R.is_dehn_reduced(w)}
        u, shapes, nM = R.DR(s, L); B = set(shapes)
        onlyA, onlyB = A - B, B - A
        u3 = three_sites(R, u); lng = [x for x in u3 if x[1] > x[0]]
        tot['u 3-reduced' if not u3 else 'u not 3-reduced'] += 1
        if lng: tot['u has a lengthening 3-reduction'] += 1
        tot['ball-only lines' if onlyA else 'ball subset of enumeration'] += 1
        if onlyB: tot['enumerated not in ball'] += 1
        if full: tot['ball at budget'] += 1
        print('C7TEST W %s s %s cap %d full %d m %d P3 %d n %d: Dehn-reduced<=L ball %d enumerated %d ball-only %d enum-only %d; u %s 3-sites %s%s'
              % (W, s, cap, int(full), R.m, R.P3, R.n, len(A), len(B), len(onlyA), len(onlyB), u, u3[:4], (' BALL-ONLY ' + ' '.join(sorted(onlyA)[:5])) if onlyA else ''))
    print('# c7test:', dict(tot))
