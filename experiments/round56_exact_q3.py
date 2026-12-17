#!/usr/bin/env python3
"""Round 56, track exact (research/round-56-exact.md section 3): the words that PSL(2, p) does not separate.
For each line "W u v" of the input files:
  REV    v is (cyclically, up to inversion) the reverse of u: canon(v) == canon(u^R).  Then tr v = tr u on all of SL(2) (Fricke),
         so no representation into SL(2) / PSL(2) of any group separates v from u (u^R = nu(u)^-1, nu: x -> x^-1, y -> y^-1).
  F2EQ   tr v(A, B) = +- tr u(A, B) at NPTS random pairs A, B in SL(2, F_q), q = 2^61 - 1 (no relation imposed): then (Schwartz-Zippel,
         error < NPTS-fold product of deg/q) tr v = +- tr u identically on SL(2, C)^2, i.e. v and u are trace-equivalent in F_2 (Horowitz),
         and Lemma SL can never separate them, for any W.
  otherwise the trace functions differ on SL(2)^2; a failure of Lemma SL is then a property of the character variety of G_W.
usage: round56_exact_q3.py FILE... [--npts N]"""
import sys, random
Q = (1 << 61) - 1
def cinv(c): return {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}[c]
def winv(w): return ''.join(cinv(c) for c in reversed(w))
def canon(w):
    best = w; iv = winv(w); N = len(w)
    for i in range(N):
        for s in (w[i:] + w[:i], iv[i:] + iv[:i]):
            if s < best: best = s
    return best
def mul(a, b, q=Q):
    return ((a[0]*b[0] + a[1]*b[2]) % q, (a[0]*b[1] + a[1]*b[3]) % q, (a[2]*b[0] + a[3]*b[2]) % q, (a[2]*b[1] + a[3]*b[3]) % q)
def inv(a, q=Q): return (a[3], (-a[1]) % q, (-a[2]) % q, a[0])
def ev(w, A, B, q=Q):
    Ai, Bi = inv(A, q), inv(B, q); r = (1, 0, 0, 1)
    for c in w: r = mul(r, {'x': A, 'X': Ai, 'y': B, 'Y': Bi}[c], q)
    return r
def rand_sl2(rng, q=Q):
    while True:
        a, b, c = rng.randrange(q), rng.randrange(q), rng.randrange(q)
        if a: return (a, b, c, (1 + b * c) * pow(a, q - 2, q) % q)
def tr(m, q=Q): return (m[0] + m[3]) % q
def classify(W, u, v, npts=12, seed=1):
    rev = canon(v) == canon(u[::-1])
    rng = random.Random(seed); f2 = True
    for _ in range(npts):
        A, B = rand_sl2(rng), rand_sl2(rng)
        tu, tv = tr(ev(u, A, B)), tr(ev(v, A, B))
        if tu != tv and tu != (-tv) % Q: f2 = False; break
    return rev, f2
if __name__ == '__main__':
    args = sys.argv[1:]; npts = 12
    if '--npts' in args: i = args.index('--npts'); npts = int(args[i + 1]); del args[i:i + 2]
    tot = {'REV': 0, 'F2EQ': 0, 'DIFF': 0}
    for fn in args:
        for l in open(fn):
            t = l.split()
            if len(t) < 3 or t[0].startswith('#'): continue
            W, u, v = t[:3]
            rev, f2 = classify(W, u, v, npts)
            tag = 'REV' if rev else ('F2EQ' if f2 else 'DIFF')
            tot[tag] += 1
            print('Q3', tag, 'W', W, 'u', u, 'v', v, 'len', len(v))
    print('# q3 tally', tot)
