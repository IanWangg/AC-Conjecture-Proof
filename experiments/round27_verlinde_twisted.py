#!/usr/bin/env python3
"""Round 27 / verlinde -- random test of Corollary A'' (twisted Fox formula) on
balanced presentations whose TWISTED terms are non-zero.

Z_H(P) (implementation 1, minimal lifts) is compared with
  S(L_3) # k[Z/2] in Ver_7 :  sum_{phi in Hom(pi_1 P, Z/2)} det(Fox(P)^phi)^4
  Lambda(L_4 (x) k^2) # k[Z/3] in Ver_5 : sum_{phi in Hom(pi_1 P, Z/3)} det(Fox(P)^{rho phi})
Usage: ulimit -v 3000000; nice -n 10 python3 -B experiments/round27_verlinde_twisted.py \
          results/round27_verlinde_twisted.txt
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np
from round27_verlinde_core import sym_truncated, jordan_block, exponent_matrix

sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round27_verlinde_check import fox_matrix, det_mod   # Fox calculus of implementation 2


def build():
    out = {}
    p = 7
    mats = [np.eye(3, dtype=np.int64), (-np.eye(3, dtype=np.int64)) % p]
    H, bl = sym_truncated(p, jordan_block(3), p - 3, 'S(L3)#Z2', extra_group=mats)
    Hm = H.jordanized(bl).minimal(); Hm.find_integrals()
    out['S(L_3) # k[Z/2] in Ver_7'] = Hm
    p = 5
    R = np.array([[0, -1], [1, -1]], dtype=np.int64) % p
    Rs = [np.eye(2, dtype=np.int64), R, (R @ R) % p]
    gv = np.kron(jordan_block(4), np.eye(2, dtype=np.int64))
    big = [np.kron(np.eye(4, dtype=np.int64), M) for M in Rs]
    H, bl = sym_truncated(p, gv, 2, 'odd', extra_group=big)
    Hm = H.jordanized(bl).minimal(); Hm.find_integrals()
    out['Lambda(L_4 (x) k^2) # k[Z/3] in Ver_5'] = Hm
    return out, Rs


def prediction(name, P, Rs):
    n, rels = P
    E = exponent_matrix(P)
    tot, twisted_nonzero = 0, 0
    if name.startswith('S(L_3)'):
        p, q, dim, power = 7, 2, 1, 4
        rho = lambda a, inverse=False: np.array([[(-1) ** a]], dtype=np.int64)
    else:
        p, q, dim, power = 5, 3, 2, 1
        rho = lambda a, inverse=False: Rs[(-a) % 3] if inverse else Rs[a % 3]
    for phi in itertools.product(range(q), repeat=n):
        if any(sum(int(E[j, i]) * phi[i] for i in range(n)) % q for j in range(len(rels))):
            continue
        c = pow(det_mod(fox_matrix(rels, n, rho, phi, p, dim), p), power, p)
        tot += c
        if any(phi) and c % p:
            twisted_nonzero += 1
    return tot % p, twisted_nonzero


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else None
    lines = []
    algs, Rs = build()
    rng = random.Random(2727)
    L = 'xyXY'
    n_tests, agree, sharp = 0, 0, 0
    for name, H in algs.items():
        cnt = 0
        tried = 0
        while cnt < 30 and tried < 400:
            tried += 1
            rels = []
            for _ in range(2):
                ln = rng.randint(2, 9)
                w = []
                while len(w) < ln:
                    c = rng.choice(L)
                    l = ('xy'.index(c.lower()), 1 if c.islower() else -1)
                    if w and w[-1][0] == l[0] and w[-1][1] == -l[1]:
                        continue
                    w.append(l)
                rels.append(w)
            P = (2, rels)
            pred, tw = prediction(name, P, Rs)
            if tw == 0:
                continue          # keep only presentations with non-zero twisted terms
            cnt += 1
            z = H.Z(P)
            n_tests += 1
            sharp += 1
            ok = (z == pred)
            agree += ok
            s = '%-40s %-30s Z=%d  prediction=%d  (%d non-zero twisted terms) %s' % (
                name, ' '.join(''.join('xyXY'[i + (2 if e < 0 else 0)] for i, e in r) for r in rels),
                z, pred, tw, 'OK' if ok else 'MISMATCH')
            print(s, flush=True)
            lines.append(s)
    s = ('# random search: %d presentations with a non-zero twisted term found (expected 0: by Fox\'s '
         'fundamental formula sum_i (dr/dx_i)^phi (phi(x_i)-1) = 0 the twisted Jacobian is singular '
         'whenever phi moves V)' % n_tests)
    print(s)
    lines.append(s)
    # Part B: non-trivial kernel K of G(k) -> GL(V):  S(L_3) # k[Z/4], generator acting by -1
    from round27_verlinde_core import all_presentations, int_det, TRIVIAL, CONTROLS
    p = 5
    I3 = np.eye(3, dtype=np.int64)
    mats = [I3, (-I3) % p, I3.copy(), (-I3) % p]
    # distinguish group elements: append a Z/4 label through a 4x4 block (acts trivially on variables)
    # sym_truncated identifies group elements by their matrices, so use 4x4 block-diagonal matrices
    # (3 variables + 1 dummy variable that never appears: degree bound handled by top)
    lines.append('\n## S(L_3) # k[Z/4] in Ver_5 (generator acts by -1 on L_3; kernel K = Z/2)')
    gv = np.zeros((4, 4), dtype=np.int64); gv[:3, :3] = jordan_block(3); gv[3, 3] = 1
    C = np.array([[0, 1], [-1, 0]], dtype=np.int64) % p      # order-4 rotation on 2 dummy vars
    gens4 = []
    for k in range(4):
        M = np.zeros((5, 5), dtype=np.int64)
        M[:3, :3] = ((-1) ** k * I3) % p
        M[3:, 3:] = np.linalg.matrix_power(C, k) % p
        gens4.append(M)
    gv5 = np.zeros((5, 5), dtype=np.int64); gv5[:3, :3] = jordan_block(3); gv5[3, 3] = gv5[4, 4] = 1
    # truncation: monomials of degree <= 2 in 5 variables; dummy variables are killed below
    H, bl = sym_truncated(p, gv5, 2, 'S(L3)#Z4', extra_group=gens4)
    # quotient by the dummy variables: restrict to monomials not involving variables 3,4
    from round27_verlinde_core import monomials, HopfLift
    basis = [m for k in range(3) for m in monomials(5, k)]
    G = 4
    keep = [a * G + i for a, m in enumerate(basis) if m[3] == 0 and m[4] == 0 for i in range(G)]
    keep = np.array(keep)
    ix2, ix3 = np.ix_(keep, keep), np.ix_(keep, keep, keep)
    Hq = HopfLift(p, H.g[ix2], H.mu[ix3], H.eta[keep], H.Delta[ix3], H.eps[keep], H.S[ix2], 'S(L3)#Z4')
    blocks = []
    pos = {k: j for j, k in enumerate(keep)}
    for b in bl:
        bb = [pos[k] for k in b if k in pos]
        if bb:
            blocks.append(np.array(bb))
    Hm = Hq.jordanized(blocks).minimal()
    dL, dR, ok = Hm.find_integrals()
    ax = Hm.check_axioms(full=True)
    bad = [k for k, v in ax.items() if not v and k != 'commutative']
    lines.append('  minimal lift dim %d, chains %s, integrals %s, axioms: %s' % (
        Hm.d, Hm.sizes, (dL, dR, ok), 'ALL HOLD' if not bad else 'FAIL %s' % bad))
    PRES = all_presentations()
    nmis = 0
    for k in list(TRIVIAL) + list(CONTROLS):
        P = PRES[k]
        n, rels = P
        E = exponent_matrix(P)
        homs = sum(1 for phi in itertools.product(range(2), repeat=n)
                   if not any(sum(int(E[j, i]) * phi[i] for i in range(n)) % 2 for j in range(len(rels))))
        pred = homs * pow(int_det(E), 2, p) % p
        z = Hm.Z(P)
        nmis += (z != pred)
        lines.append('  %-10s Z=%d   #Hom(pi_1,Z/2)*det(E)^2 = %d*%d = %d mod 5  %s' % (
            k, z, homs, pow(int_det(E), 2, p), pred, 'OK' if z == pred else 'MISMATCH'))
    lines.append('  closed form Z = #Hom(pi_1 P, K) det(E)^{N_1}: %s' % ('matches all' if nmis == 0 else '%d MISMATCHES' % nmis))
    print('\n'.join(lines[-30:]))
    if out:
        open(out, 'w').write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
