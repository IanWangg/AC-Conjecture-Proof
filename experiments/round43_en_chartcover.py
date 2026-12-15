#!/usr/bin/env python3
"""Round 43, track en (research/round-43-en.md, section 1.1): brute-force check of Lemma 1.2 over F_q, q prime.
usage: python3 -B experiments/round43_en_chartcover.py q   (q = 3: 4,032 matrices, seconds)"""
# brute-force check of Lemma 1.2 over F_q (q prime): every U in F_q^{4x2} of rank 2 with non-zero rows is, up to
# U -> T U g (T diagonal invertible, g in GL_2), one of the 12 chart forms (A1 with x in F_q)
import itertools, sys
q = int(sys.argv[1])
F = range(q)
def proj(v):                      # normalised representative of the line through v != 0
    for c in v:
        if c % q:
            inv = pow(c, -1, q)
            return tuple(x * inv % q for x in v)
    return None
GL2 = [g for g in itertools.product(F, repeat=4) if (g[0] * g[3] - g[1] * g[2]) % q]
def mul(u, g):                    # row vector u times g = [[g0, g1], [g2, g3]]
    return ((u[0] * g[0] + u[1] * g[2]) % q, (u[0] * g[1] + u[1] * g[3]) % q)
e1, e2, s = (1, 0), (0, 1), (1, 1)
forms = set()
for x in F:
    forms.add((e1, e2, s, proj((1, x))))                     # A1
forms.add((e1, e2, s, e2))                                    # A2
for i, j in ((0, 1), (0, 2), (1, 2)):
    k = 3 - i - j
    for u4 in (s, e1, e2):                                    # B_ij g / p / s
        r = [None] * 4; r[i] = r[j] = e1; r[k] = e2; r[3] = u4
        forms.add(tuple(r))
forms.add((e1, e1, e1, e2))                                   # C
cnt = bad = 0
for U in itertools.product(itertools.product(F, repeat=2), repeat=4):
    if any(proj(u) is None for u in U):
        continue
    if len({proj(u) for u in U}) < 2:                         # rank 1
        continue
    cnt += 1
    if not any(tuple(proj(mul(u, g)) for u in U) in forms for g in GL2):
        bad += 1
print('q = %d: %d matrices U (rank 2, non-zero rows), %d not equivalent to a chart form; %d chart forms' % (q, cnt, bad, len(forms)))
