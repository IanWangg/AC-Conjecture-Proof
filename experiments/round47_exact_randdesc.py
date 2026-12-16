# Independent test of Theorem S by random conjugation + random Dehn descent (no balls, no diagrams):
# for (W, u) with u strongly reduced, build random conjugates z = u with relator conjugates g r g^-1 inserted, cyclically reduce,
# then Dehn-descend with random choices of the long subword; every Dehn-reduced result v with |v| < 3(n - P3) must lie in
# DR2^full(u) (Theorem S).  Output: the set of such v per (W, u), to be compared with bin/dr2 --full info W u LM.
import sys, random
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from round47_exact_wordlib import *
def long_subwords(R, z):
    N = len(z); zz = z * 3; out = []
    for p in range(N):
        k = 0; lim = min(N, R.n)
        while k < lim and R.pref.get(zz[p:p + k + 1], 0) >= 1: k += 1
        for l in range(R.n // 2 + 1, k + 1): out.append((p, l))
    return out
def descend(R, z, rng, maxsteps=200):
    z = cyc_red(z)
    for _ in range(maxsteps):
        if not z: return z
        cands = long_subwords(R, z)
        if not cands: return z
        p, l = rng.choice(cands); N = len(z); zz = z * 2; a = zz[p:p + l]
        rs = [r for r in R.R if r.startswith(a)]; r = rng.choice(rs)
        z2 = cyc_red(inv(r[l:]) + zz[p + l:p + N])
        if len(z2) >= len(z): return None
        z = z2
    return None
def main():
    seed, trials = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
    for ln in open(sys.argv[1]):
        W, u = ln.split()[:2]; R = Rel(W); LM = 3 * (R.n - R.P[3]) - 1
        if not R.strongly_reduced(u): print('SKIPNOTSTRONG', W, u); continue
        found = {}
        for t in range(trials):
            z = u
            for _ in range(rng.randint(1, 3)):
                i = rng.randrange(len(z) + 1); r = rng.choice(R.R)
                g = ''.join(rng.choice('xXyY') for _ in range(rng.randint(0, 3)))
                z = free_red(z[:i] + g + r + inv(g) + z[i:])
            # random cyclic conjugation by a short word
            h = ''.join(rng.choice('xXyY') for _ in range(rng.randint(0, 2)))
            z = cyc_red(h + z + inv(h))
            v = descend(R, z, rng)
            if v is None or not v or len(v) > LM: continue
            if not R.dehn_reduced(v): continue
            c = canon(v); found[c] = found.get(c, 0) + 1
        print('RD', W, u, LM, len(found), ' '.join(f'{c}:{k}' for c, k in sorted(found.items(), key=lambda x: (len(x[0]), x[0]))))
        sys.stdout.flush()
main()
