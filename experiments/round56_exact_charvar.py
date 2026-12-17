#!/usr/bin/env python3
"""Round 56, track exact (research/round-56-exact.md section 3): exact test of SL(2)-blindness of a pair (u, v) for G_W = <x, y | W>.
Every absolutely irreducible representation of G_W into SL(2, C) with rho(x), rho(y) != +-I is conjugate to
   A = [[s, 1], [0, 1/s]],  B = [[t, 0], [r, 1/t]],  r != 0
(A has an eigenvector e1, B an eigenvector e2 != e1; scale so that A_12 = 1).  The program writes a Singular script that, for
eps = +1 and -1, forms the ideal I_eps = (s si - 1, t ti - 1, entries of W(A, B) - eps I) saturated by r, reports its dimension and
vector-space dimension, and decides whether f = (tr u)^2 - (tr v)^2 vanishes on V(I_eps) (Rabinowitsch: 1 in I_eps + (1 - z f)).
  BLIND   f vanishes on every irreducible representation: no PSL(2, p) / SL(2, C) representation separates v from u;
  SEPARABLE  f does not vanish at some point: then for infinitely many primes p some rho: G_W -> PSL(2, p) separates
          (a point of V over a number field K reduces to F_p-points for the primes split in K; f != 0 there mod p for all but
          finitely many of them).  rho(x) = +-I or rho(y) = +-I give abelian images and never separate (phi(v) = +-phi(u)).
usage: round56_exact_charvar.py W u v [v ...]  (prints the Singular script)"""
import sys
def mat(w):
    toks = []
    for c in w: toks.append({'x': 'A', 'X': 'Ai', 'y': 'B', 'Y': 'Bi'}[c])
    return toks
W, u = sys.argv[1], sys.argv[2]; vs = sys.argv[3:]
print('LIB "elim.lib"; LIB "primdec.lib"; option(redSB);')
print('ring R = 0, (z, r, s, si, t, ti), dp;')
print('ideal inv = s*si - 1, t*ti - 1; inv = std(inv);')
print('matrix A[2][2] = s, 1, 0, si; matrix Ai[2][2] = si, -1, 0, s; matrix B[2][2] = t, 0, r, ti; matrix Bi[2][2] = ti, 0, -r, t;')
def ev(name, w):   # inline products, reduced modulo s si = 1, t ti = 1 after every step
    print('matrix %s[2][2] = 1, 0, 0, 1;' % name)
    for m in mat(w): print('%s = %s * %s; %s = reduce(%s, inv);' % (name, name, m, name, name))
ev('MW', W); ev('MU', u); print('poly tu = reduce(trace(MU), inv);')
for k, v in enumerate(vs):
    ev('MV%d' % k, v); print('poly tv%d = reduce(trace(MV%d), inv);' % (k, k))
print('int e; for (e = 1; e >= -1; e = e - 2) {')
print('  ideal I = inv, MW[1,1] - e, MW[1,2], MW[2,1], MW[2,2] - e;')
print('  ideal J = sat(I, r); J = std(J);   // Singular 4.3: sat returns the saturated ideal')
print('  print("EPS " + string(e) + " dim " + string(dim(J)) + " vdim " + string(vdim(J)));')
for k, v in enumerate(vs):
    print('  if (dim(J) >= 0) { ideal K%d = J, 1 - z * (tu^2 - tv%d^2); K%d = std(K%d); if (size(K%d) == 1 && K%d[1] == 1) { print("V %s EPS " + string(e) + " BLIND"); } else { print("V %s EPS " + string(e) + " SEPARABLE"); } }' % (k, k, k, k, k, k, v, v))
print('}')
print('quit;')
