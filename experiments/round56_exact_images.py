#!/usr/bin/env python3
"""Round 56, track exact (research/round-56-exact.md section 3): the images of the absolutely irreducible representations
G_W -> SL(2, p) for small primes p.  For each character (a, b, c) in F_p^3 with a^2 + b^2 + c^2 - abc - 4 != 0, a pair (A, B) is
built as in round56_exact_charsep.cpp; if W(A, B) = +-I the order of the image of <A, B> in PSL(2, p) (closure by BFS) and the
traces of u and of each v are printed.  Used to test whether the irreducible representations of an SL(2)-blind relator have
finite image (an exceptional or dihedral subgroup of PSL(2, C)): then tr u, tr v range over a finite set and collisions are forced.
usage: round56_exact_images.py PMAX W u v [v ...]"""
import sys
def ev(w, A, B, p):
    def mul(a, b): return ((a[0]*b[0] + a[1]*b[2]) % p, (a[0]*b[1] + a[1]*b[3]) % p, (a[2]*b[0] + a[3]*b[2]) % p, (a[2]*b[1] + a[3]*b[3]) % p)
    inv = lambda a: (a[3], (-a[1]) % p, (-a[2]) % p, a[0])
    g = {'x': A, 'X': inv(A), 'y': B, 'Y': inv(B)}; r = (1, 0, 0, 1)
    for c in w: r = mul(r, g[c])
    return r
def pairs(W, p):
    inv2 = pow(2, p - 2, p)
    sq = {}
    for r in range(p): sq.setdefault(r * r % p, r)
    for a in range(p):
        for b in range(p):
            for c in range(p):
                if (a*a + b*b + c*c - a*b*c - 4) % p == 0: continue
                A = (0, p - 1, 1, a); B = None
                for d in range(p):
                    s = (c - a * d) % p; t = (1 - (b - d) * d) % p; disc = (s * s - 4 * t) % p
                    if disc in sq:
                        e = (p - s + sq[disc]) * inv2 % p; B = ((b - d) % p, (c - a * d + e) % p, e, d); break
                if B is None: continue
                r = ev(W, A, B, p)
                if r[1] == 0 and r[2] == 0 and r[0] == r[3] and r[0] in (1, p - 1): yield (a, b, c), A, B
def psl_order(A, B, p):
    def mul(a, b): return ((a[0]*b[0] + a[1]*b[2]) % p, (a[0]*b[1] + a[1]*b[3]) % p, (a[2]*b[0] + a[3]*b[2]) % p, (a[2]*b[1] + a[3]*b[3]) % p)
    norm = lambda m: min(m, tuple((-x) % p for x in m))
    seen = {norm((1, 0, 0, 1))}; fr = [(1, 0, 0, 1)]
    while fr:
        nf = []
        for m in fr:
            for g in (A, B):
                q = norm(mul(m, g))
                if q not in seen: seen.add(q); nf.append(q)
        fr = nf
        if len(seen) > 200000: return -1
    return len(seen)
if __name__ == '__main__':
    PMAX = int(sys.argv[1]); W, u = sys.argv[2], sys.argv[3]; vs = sys.argv[4:]
    for p in range(5, PMAX + 1):
        if any(p % q == 0 for q in range(2, int(p ** 0.5) + 1)): continue
        for ch, A, B in pairs(W, p):
            o = psl_order(A, B, p)
            tu = sum(ev(u, A, B, p)[i] for i in (0, 3)) % p
            tvs = [sum(ev(v, A, B, p)[i] for i in (0, 3)) % p for v in vs]
            print('p %d char %s |image in PSL(2,p)| %d tru %d trv %s' % (p, ch, o, tu, tvs))
