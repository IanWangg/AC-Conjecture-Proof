#!/usr/bin/env python3
"""Round 53 en §1 (research/round-53-en.md): independent line checker for the PSL(2, p) separation certificates of
round53_en_pslsep.cpp (and of the PSL(2, p^2) / SL(2, p) lines written by the same format).
A block 'W s homs ...' followed by lines '  t psl p a11,a12,a21,a22 b11,b12,b21,b22' certifies that
  * p is prime, A = [[a11,a12],[a21,a22]], B = [[b11,b12],[b21,b22]] lie in SL(2, p);
  * W(A, B) = +-I, so x -> A, y -> B induces a homomorphism G_W = <x, y | W> -> PSL(2, p);
  * tr t(A, B) is neither tr s(A, B) nor -tr s(A, B)  (lines '  t pslc p A B': exactly one of t(A, B), s(A, B) is +-I).
Conjugate elements of PSL(2, p) have SL(2, p) lifts with equal traces up to sign, and tr g^{-1} = tr g in SL(2, p), so then
t is conjugate to neither s nor s^{-1} in G_W: (W, t) is not in Fam(W, [s]).
This checker evaluates words with the TRANSPOSED convention (w(A, B) computed as the transpose of reverse(w)(A^T, B^T)),
i.e. it multiplies right to left with transposed generators; traces and the property '= +-I' are invariant under this.
usage: round53_en_pslcheck.py CERTFILE [CERTFILE ...]    (exit 1 on any failure)"""
import sys, gzip

def isprime(p):
    if p < 2: return False
    i = 2
    while i * i <= p:
        if p % i == 0: return False
        i += 1
    return True

def mat_mul(m, n, p):
    return ((m[0] * n[0] + m[1] * n[2]) % p, (m[0] * n[1] + m[1] * n[3]) % p,
            (m[2] * n[0] + m[3] * n[2]) % p, (m[2] * n[1] + m[3] * n[3]) % p)

def transpose(m): return (m[0], m[2], m[1], m[3])

def inverse(m, p): return (m[3] % p, (-m[1]) % p, (-m[2]) % p, m[0] % p)   # det 1

def ev_transposed(w, A, B, p):
    """w(A, B) as the transpose of rev(w)(A^T, B^T): product over reversed word of transposed images."""
    At, Bt = transpose(A), transpose(B)
    img = {'x': At, 'X': inverse(At, p), 'y': Bt, 'Y': inverse(Bt, p)}
    r = (1, 0, 0, 1)
    for c in reversed(w):
        r = mat_mul(r, img[c], p)
    return transpose(r)

def tr(m, p): return (m[0] + m[3]) % p

ok = bad = opn = 0
for fn in sys.argv[1:]:
    W = s = None
    for line in (gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)):
        f = line.split()
        if not f or line.startswith('#'): continue
        if not line.startswith(' '):
            W, s = f[0], f[1]; continue
        if f[1] == 'OPEN': opn += 1; continue
        if f[1] not in ('psl', 'pslc'):
            continue
        t, p = f[0], int(f[2])
        A = tuple(int(v) % p for v in f[3].split(',')); B = tuple(int(v) % p for v in f[4].split(','))
        good = isprime(p) and len(A) == 4 and len(B) == 4
        good = good and (A[0] * A[3] - A[1] * A[2]) % p == 1 and (B[0] * B[3] - B[1] * B[2]) % p == 1
        if good:
            Wm = ev_transposed(W, A, B, p)
            good = Wm in ((1, 0, 0, 1), (p - 1, 0, 0, p - 1))
        if good:
            Sm = ev_transposed(s, A, B, p); Tm = ev_transposed(t, A, B, p)
            if f[1] == 'psl':
                ts = tr(Sm, p); tt = tr(Tm, p)
                good = tt != ts and tt != (-ts) % p
            else:   # 'pslc': exactly one of t(A, B), s(A, B) is +-I (a conjugate of s^{+-1} is +-I iff s is)
                cen = lambda m: m in ((1, 0, 0, 1), (p - 1, 0, 0, p - 1))
                good = cen(Sm) != cen(Tm)
        if good: ok += 1
        else:
            bad += 1; print('FAILED:', W, s, line.strip())
print(f'certificates verified {ok}, failed {bad}, open lines {opn}')
sys.exit(1 if bad else 0)
