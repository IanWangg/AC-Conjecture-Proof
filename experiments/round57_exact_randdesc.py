# Round 57, track exact (research/round-57-exact.md section 1.7): random descent on the U3SITE pairs (a heuristic partner search,
# independent of tiles, shells and diagrams).  Input lines: tag W u [k] L=..  (u3/u3_b27.txt etc. with an L field).
# For each pair: random conjugates z of u (1-4 relator conjugates g r g^-1 inserted at random places, |g| <= 4, then a random
# cyclic conjugation by a word of length <= 2), then Round 47's random Dehn descent (a random subword of length > n/2 of a
# relator rotation replaced by the shorter complement, until Dehn-reduced; round47_exact_randdesc.descend logic, copied).
# Every Dehn-reduced result v with |v| <= L is a partner of u.  Output per pair:
#   RD tag W u L trials hits classes NEWCLASSES=<number of classes != canon(u)> [class:count ...]
# (canon = least rotation of v or v^-1, Round 47's word library).  On a pair certified exact by section 1 the only class of
# length <= L is canon(u), so NEWCLASSES > 0 there would contradict the certification.
import sys, random, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round47_exact_wordlib import inv, free_red, cyc_red, canon, Rel


def long_subwords(R, z):
    N = len(z); zz = z * 3; out = []
    for p in range(N):
        k = 0; lim = min(N, R.n)
        while k < lim and R.pref.get(zz[p:p + k + 1], 0) >= 1: k += 1
        for l in range(R.n // 2 + 1, k + 1): out.append((p, l))
    return out


def descend(R, z, rng, maxsteps=400):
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
    fn, seed, trials = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed); tot_new = 0; npairs = 0
    for ln in open(fn):
        f = ln.split()
        if not f or f[0].startswith('#'): continue
        tag, W, u = f[0], f[1], f[2]
        L = int([x for x in f if x.startswith('L=')][0][2:])
        R = Rel(W); cu = canon(cyc_red(u)); found = {}; hits = 0
        for t in range(trials):
            z = u
            for _ in range(rng.randint(1, 4)):
                i = rng.randrange(len(z) + 1); r = rng.choice(R.R)
                g = ''.join(rng.choice('xXyY') for _ in range(rng.randint(0, 4)))
                z = free_red(z[:i] + g + r + inv(g) + z[i:])
            h = ''.join(rng.choice('xXyY') for _ in range(rng.randint(0, 2)))
            z = cyc_red(h + z + inv(h))
            v = descend(R, z, rng)
            if v is None or not v or len(v) > L or not R.dehn_reduced(v): continue
            hits += 1; c = canon(v); found[c] = found.get(c, 0) + 1
        new = sorted(c for c in found if c != cu)
        tot_new += len(new); npairs += 1
        print('RD', tag, W, u, L, trials, hits, 'NEWCLASSES=%d' % len(new),
              ' '.join('%s:%d' % (c, k) for c, k in sorted(found.items(), key=lambda x: (len(x[0]), x[0]))))
        sys.stdout.flush()
    print('# pairs %d, classes != canon(u) in total: %d' % (npairs, tot_new))


main()
