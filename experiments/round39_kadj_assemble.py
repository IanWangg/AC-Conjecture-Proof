#!/usr/bin/env python3
"""Round 39 kadj: assemble (K_adj) certificates.
Inputs: a transport file (round39_kadj_transport.py, lines 'TP m t0' t0 | w t' t | phiinv_x phiinv_y'), and separation files at the
class-representative level (MAT lines 'MAT kadj39 m t0' t0 S p a b' from round39_kadj_sl2sep.c, PERM lines 'PERM kadj39 m t0' t0 n X Y'
from round39_kadj_hardgap.g; GAP's line wrapping is undone).
Mode 'level': for every TP line, a certificate line about the LEVEL WORD pair (w, t', t): the representation of G_m is moved to G_w by
phi_w^-1 (x -> rho(phiinv_x), y -> rho(phiinv_y)), so the line is checked directly against w, t', t by round36_coord_sepcheck.py.
Mode 'class': the separation lines themselves (one per distinct transported pair).  Unseparated pairs are listed as '# OPEN ...'.
Usage: python3 round39_kadj_assemble.py level|class tp.txt sepfile1 [sepfile2 ...] > cert.txt"""
import sys, collections
mode, tpf, sepfiles = sys.argv[1], sys.argv[2], sys.argv[3:]
def read_records(path):
    txt = open(path).read().replace('\\\n', '')
    recs, cur = [], None
    for line in txt.split('\n'):
        if line.startswith(('PERM', 'MAT', 'OPEN', 'UNSEP')):
            if cur: recs.append(cur)
            cur = line
        elif cur is not None and line.strip() and not line.startswith('#'):
            cur += ' ' + line.strip()
    if cur: recs.append(cur)
    return recs
sep = {}
for f in sepfiles:
    for r in read_records(f):
        t = r.split('#')[0].split()
        if t[0] in ('MAT', 'PERM'): sep.setdefault((t[2], t[3], t[4]), t)
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def mat_ev(w, a, b, p):
    def mul(u, v): return ((u[0]*v[0] + u[1]*v[2]) % p, (u[0]*v[1] + u[1]*v[3]) % p, (u[2]*v[0] + u[3]*v[2]) % p, (u[2]*v[1] + u[3]*v[3]) % p)
    def inv(u): return (u[3] % p, (-u[1]) % p, (-u[2]) % p, u[0] % p)
    d = {'x': a, 'X': inv(a), 'y': b, 'Y': inv(b)}; r = (1, 0, 0, 1)
    for c in w: r = mul(r, d[c])
    return r
def perm_ev(w, X, Y):            # right action, words read left to right
    n = len(X); Xi = [0]*n; Yi = [0]*n
    for i in range(n): Xi[X[i]] = i; Yi[Y[i]] = i
    d = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}; r = list(range(n))
    for c in w: g = d[c]; r = [g[r[i]] for i in range(n)]
    return r
stats = collections.Counter(); seen = set()
for line in open(tpf):
    if not line.startswith('TP'): continue
    left, mid, right = line.split('|')
    _, m, a0, b0 = left.split(); w, tq, tb = mid.split(); px, py = right.split()
    s = sep.get((m, a0, b0))
    if s is None:
        if (m, a0, b0) not in seen: print('# OPEN', m, a0, b0, '| level pair', w, tq, tb); stats['open'] += 1
        seen.add((m, a0, b0)); continue
    if mode == 'class':
        if (m, a0, b0) in seen: continue
        seen.add((m, a0, b0)); print(' '.join(s)); stats[s[0]] += 1; continue
    if s[0] == 'MAT':
        p = int(s[6]); a = tuple(int(z) for z in s[7].split(',')); b = tuple(int(z) for z in s[8].split(','))
        a2, b2 = mat_ev(px, a, b, p), mat_ev(py, a, b, p)
        print('MAT kadj39lev %s %s %s %s %d %s %s' % (w, tq, tb, s[5], p, ','.join(map(str, a2)), ','.join(map(str, b2))))
    else:
        n = int(s[5]); X = [int(z) for z in s[6].split(',')]; Y = [int(z) for z in s[7].split(',')]
        X2, Y2 = perm_ev(px, X, Y), perm_ev(py, X, Y)
        print('PERM kadj39lev %s %s %s %d %s %s' % (w, tq, tb, n, ','.join(map(str, X2)), ','.join(map(str, Y2))))
    stats[s[0]] += 1
print('# assemble (%s): %s' % (mode, dict(stats)))
