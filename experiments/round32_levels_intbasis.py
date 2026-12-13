#!/usr/bin/env python3
"""Round 32 (levels): integer Groebner basis of the PGL(2) trace variety of M_m(W,c) = <x,y | Wc, c^m>, split by a
factor g of f_m(tr c) (round31_levels_sl2var conventions: X = tr x, Y = tr y, Z = tr xy; rho(Wc) = eps*I is encoded
by the four trace equations of round31_levels_sl2var.word; T*kappa = 1 forces a non-abelian image).
Basis {1}: no PGL(2, K) image with tr c a root of g for ANY field K.  Basis {N, ...}: points only in char p | N.

Usage: python3 -B round32_levels_intbasis.py W c m eps "g(X,Y,Z) as Singular text, with C standing for tr c" TIMEOUT
"""
import os, sys, subprocess, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round31_levels_sl2var import word, trace, padd, const, ptostr

W, c, m, eps, g, tmo = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], int(sys.argv[6])
u = word(W + c)
C = '(' + ptostr(trace(word(c))) + ')'
fd, path = tempfile.mkstemp(suffix='.sing'); os.close(fd)
with open(path, 'w') as fh:
    fh.write('option(redSB);\nring r = integer, (T,X,Y,Z), dp;\n')
    fh.write('ideal I = %s, %s, %s, %s, %s, 1-T*(X^2+Y^2+Z^2-X*Y*Z-4);\n' % (
        ptostr(padd(u[0], const(-eps))), ptostr(u[1]), ptostr(u[2]), ptostr(u[3]), g.replace('C', C)))
    fh.write('ideal G = std(I); print(G); quit;\n')
t0 = time.time()
try:
    r = subprocess.run(['Singular', '-q', path], capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=tmo)
    res = ' ; '.join(l.strip().rstrip(',') for l in r.stdout.splitlines() if l.strip())[:400] or ('ERR ' + r.stderr[-200:])
except subprocess.TimeoutExpired:
    res = 'TIMEOUT(%ds)' % tmo
os.unlink(path)
print('INTBASIS W=%s c=%s m=%d eps=%d g=%s : %s (%.0fs)' % (W, c, m, eps, g, res, time.time() - t0), flush=True)
