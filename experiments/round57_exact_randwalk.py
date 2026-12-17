# Round 57, track exact (research/round-57-exact.md section 1.7): random walk partner search on the U3SITE pairs (heuristic;
# independent of tiles, shells and diagrams).  Input lines: tag W u [k] L=..   Arguments: file seed restarts steps slack.
# A state is a cyclically reduced word z conjugate to u; a move picks a random rotation q of z and a random rotation r of W^{+-1}
# (with probability 0.9 one with r[0] = q[0]), a random k <= lcp(q, r), and replaces the prefix r[:k] of q by r[k:]^-1
# (a relator substitution, so z stays conjugate to u); the move is refused if the cyclic reduction is longer than L + slack.
# Every visited Dehn-reduced z with |z| <= L is a partner of u.  Output per pair:
#   RW tag W u L slack visits NEWCLASSES=<number of classes != canon(u)> [class:count ...]
# canon (least rotation of z or z^-1) from Round 47's word library.  On a pair certified exact by section 1 the only class of
# length <= L is canon(u), so NEWCLASSES > 0 there would contradict the certification.
import sys, random, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round47_exact_wordlib import inv, cyc_red, canon, Rel


def main():
    fn, seed, restarts, steps, slack = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    rng = random.Random(seed); tot_new = 0; npairs = 0
    for ln in open(fn):
        f = ln.split()
        if not f or f[0].startswith('#'): continue
        tag, W, u = f[0], f[1], f[2]
        L = int([x for x in f if x.startswith('L=')][0][2:]); cap = L + slack
        R = Rel(W); n = R.n; byfirst = {c: [r for r in R.R if r[0] == c] for c in 'xXyY'}
        cu = canon(cyc_red(u)); found = {}; seen_dr = {}
        for _ in range(restarts):
            z = cyc_red(u)
            for _ in range(steps):
                N = len(z); p = rng.randrange(N); q = z[p:] + z[:p]
                r = rng.choice(byfirst[q[0]]) if rng.random() < 0.9 and byfirst[q[0]] else rng.choice(R.R)
                k = 0
                while k < min(N, n) and q[k] == r[k]: k += 1
                k = rng.randint(0, k)
                z2 = cyc_red(inv(r[k:]) + q[k:])
                if not z2 or len(z2) > cap: continue
                z = z2
                if len(z) <= L:
                    c = canon(z)
                    if c not in seen_dr: seen_dr[c] = R.dehn_reduced(z)
                    if seen_dr[c]: found[c] = found.get(c, 0) + 1
        new = sorted(c for c in found if c != cu)
        tot_new += len(new); npairs += 1
        print('RW', tag, W, u, L, slack, restarts * steps, 'NEWCLASSES=%d' % len(new),
              ' '.join('%s:%d' % (c, k) for c, k in sorted(found.items(), key=lambda x: (len(x[0]), x[0]))))
        sys.stdout.flush()
    print('# pairs %d, classes != canon(u) in total: %d' % (npairs, tot_new))


main()
