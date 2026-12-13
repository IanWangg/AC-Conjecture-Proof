#!/usr/bin/env python3
"""Round 27 / verlinde -- driver for implementation 1 (H-side, minimal lifts).

Usage (compute rules):
  ulimit -v 3000000; OPENBLAS_NUM_THREADS=1 nice -n 10 python3 -B \
      experiments/round27_verlinde_run.py results/round27_verlinde_run.txt \
      results/round27_verlinde_values.json
Runtime about one minute; peak memory well below 1 GB.
"""
import json
import random
import sys
import time

sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np
from round27_verlinde_core import (
    HopfLift, group_algebra, perm_group, sym_truncated, U_sl2_lift, jordan_block,
    jordan_type, all_presentations, exponent_matrix, int_det, parse_word,
    BlockModule, is_negligible, TRIVIAL, CONTROLS)

OUT = []


def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True)
    OUT.append(s)


def matrix_group(gens, q):
    """Closure of 2x2 matrices over F_q, elements as tuples (a,b,c,d)."""
    def mul(A, B):
        a, b, c, d = A
        e, f, g, h = B
        return ((a * e + b * g) % q, (a * f + b * h) % q, (c * e + d * g) % q, (c * f + d * h) % q)
    e = (1, 0, 0, 1)
    elems, seen, fr = [e], {e}, [e]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = mul(x, g)
                if y not in seen:
                    seen.add(y); elems.append(y); nf.append(y)
        fr = nf
    def inv(A):
        for B in elems:
            if mul(A, B) == e:
                return B
    return elems, mul, inv, e


# ---------------------------------------------------------------- Q** moves
def free_reduce(w):
    out = []
    for l in w:
        if out and out[-1][0] == l[0] and out[-1][1] == -l[1]:
            out.pop()
        else:
            out.append(l)
    return out


def inv_word(w):
    return [(i, -s) for (i, s) in reversed(w)]


def random_move(P, rng):
    n, rels = P
    rels = [list(r) for r in rels]
    kind = rng.choice(['inv', 'mult', 'conj', 'aut', 'perm'])
    m = len(rels)
    if kind == 'inv':
        j = rng.randrange(m)
        rels[j] = inv_word(rels[j])
    elif kind == 'mult' and m >= 2:
        i, j = rng.sample(range(m), 2)
        r = rels[j] if rng.random() < 0.5 else inv_word(rels[j])
        rels[i] = free_reduce(rels[i] + r)
    elif kind == 'conj':
        j = rng.randrange(m)
        w = [(rng.randrange(n), rng.choice([1, -1])) for _ in range(rng.randint(1, 3))]
        rels[j] = free_reduce(w + rels[j] + inv_word(w))
    elif kind == 'aut' and n >= 2:
        a, b = rng.sample(range(n), 2)
        s = rng.choice([1, -1])
        # x_a -> x_a x_b^s
        def img(l):
            i, e = l
            if i != a:
                return [l]
            return [(a, 1), (b, s)] if e == 1 else [(b, -s), (a, -1)]
        rels = [free_reduce([y for l in r for y in img(l)]) for r in rels]
    elif kind == 'perm':
        rng.shuffle(rels)
    return (n, rels)


def wstr(w):
    L = 'xyzw'
    return ''.join(L[i] if s == 1 else L[i].upper() for (i, s) in w)


# ---------------------------------------------------------------- main
def main():
    out_txt = sys.argv[1] if len(sys.argv) > 1 else None
    out_json = sys.argv[2] if len(sys.argv) > 2 else None
    t0 = time.time()
    PRES = all_presentations()
    names = list(TRIVIAL) + list(CONTROLS)
    values = {}
    log('# Round 27 verlinde -- implementation 1 (H-side, minimal lifts in Rep(Z/p))')
    log('# presentations (n generators, relators); E = exponent matrix')
    for k in names:
        n, rels = PRES[k]
        log('  %-10s n=%d rels=%s det(E)=%d' % (k, n, [wstr(r) for r in rels],
                                                 int_det(exponent_matrix(PRES[k]))))

    # ---- 1. MN check: S^{p-i+1}(J_i) projective (degree < p, so a summand of J_i^{(x)k})
    log('\n## 1. Symmetric powers S^{p-i+1}(J_i) in Rep(Z/p): Jordan types')
    for p in [5, 7]:
        for i in range(2, p):
            Hs, bl = sym_truncated(p, jordan_block(i), p - i + 1, 'S')
            idx = bl[-1]
            jt = jordan_type(Hs.g[np.ix_(idx, idx)], p)
            log('  p=%d  S^%d(J_%d): %s  -> %s' % (p, p - i + 1, i, jt,
                'projective, so S^N(L_%d)=0 in Ver_%d for N>%d' % (i, p, p - i)
                if all(a == p for a in jt) else 'NOT projective'))
    # odd example truncation: S^3(J_4 (x) k^2) at p=5
    gv = np.kron(jordan_block(4), np.eye(2, dtype=np.int64))
    Hs, bl = sym_truncated(5, gv, 3, 'S')
    jt = jordan_type(Hs.g[np.ix_(bl[-1], bl[-1])], 5)
    log('  p=5  S^3(J_4 (x) k^2): %s -> %s' % (jt, 'projective' if all(a == 5 for a in jt) else 'NOT projective'))

    # ---- 2. Hopf algebras
    log('\n## 2. Hopf algebras: construction, axioms modulo negligibles, integrals')
    algebras = []

    # group algebras in Vec (trivial Z/p action), large prime modulus
    q = 1000003
    el, mul, inv, e = perm_group([(1, 0, 2), (1, 2, 0)])
    algebras.append(('kS3 (Vec, mod 1000003)', group_algebra(el, mul, inv, e, q, 'kS3'), None))
    el, mul, inv, e = perm_group([(1, 2, 0, 3), (0, 2, 3, 1)])
    algebras.append(('kA4 (Vec, mod 1000003)', group_algebra(el, mul, inv, e, q, 'kA4'), None))
    el, mul, inv, e = matrix_group([(1, 1, 0, 1), (1, 0, 1, 1)], 3)
    algebras.append(('kSL(2,3) (Vec, mod 1000003)', group_algebra(el, mul, inv, e, q, 'kSL23'), None))

    def build_sym(p, i, extra=None, label=None):
        gv = jordan_block(i)
        if extra == 'Z2':
            mats = [np.eye(i, dtype=np.int64), (-np.eye(i, dtype=np.int64)) % p]
            H, bl = sym_truncated(p, gv, p - i, label, extra_group=mats)
        else:
            H, bl = sym_truncated(p, gv, p - i, label)
        J = H.jordanized(bl)
        return J.minimal(), J

    for p in [5, 7]:
        Hm, J = build_sym(p, 3, label='S(L_3) in Ver_%d' % p)
        algebras.append(('S(L_3) in Ver_%d' % p, Hm, ('det', p - 3)))
        H, bl, _ = U_sl2_lift(p)
        J = H.jordanized(bl)
        algebras.append(('U(sl(L_2)) = U(L_3) in Ver_%d' % p, J.minimal(), ('det', p - 3)))
        Hm, J = build_sym(p, 3, extra='Z2', label='S(L_3) # k[Z/2] in Ver_%d' % p)
        algebras.append(('S(L_3) # k[Z/2] in Ver_%d' % p, Hm, ('fox_sign', p - 3)))
    Hm, J = build_sym(7, 5, label='S(L_5) in Ver_7')
    algebras.append(('S(L_5) in Ver_7', Hm, ('det', 2)))
    # odd (super) example: Lambda(L_4 (x) k^2) # k[Z/3] in Ver_5
    p = 5
    R = np.array([[0, -1], [1, -1]], dtype=np.int64) % p
    mats = [np.eye(2, dtype=np.int64), R, (R @ R) % p]
    gv = np.kron(jordan_block(4), np.eye(2, dtype=np.int64))
    big = [np.kron(np.eye(4, dtype=np.int64), M) for M in mats]
    H, bl = sym_truncated(p, gv, 2, 'odd', extra_group=big)
    J = H.jordanized(bl)
    algebras.append(('Lambda(L_4 (x) k^2) # k[Z/3] in Ver_5 (supergroup)', J.minimal(), ('fox_rho', 2)))

    # non-unimodular example: S(L_2) in Ver_5 (top object L_4 is odd)
    Hs, bl = sym_truncated(5, jordan_block(2), 3, 'S(L_2)')
    Jn = Hs.jordanized(bl).minimal()
    dL, dR, ok = Jn.find_integrals()
    log('  S(L_2) in Ver_5 (minimal lift sizes %s): integral/cointegral pairing found: %s '
        '(expected: no, Int = L_4 is not the unit)' % (Jn.sizes, ok))

    results = {}
    for name, H, pred in algebras:
        t = time.time()
        if H.Lam is None:
            dL, dR, ok = H.find_integrals()
        else:
            dL, dR, ok = 1, 1, True
        ax = H.check_axioms(full=True)
        log('\n### %s' % name)
        log('  lift dim %d, Jordan chain sizes %s, equivariant: %s' % (H.d, H.sizes, H.check_equivariance()))
        log('  integrals: dim Int (mod negligibles) = %s, dim cointegrals = %s, normalized: %s' % (dL, dR, ok))
        bad = [k for k, v in ax.items() if not v and k != 'commutative']
        log('  axioms mod negligibles: %s' % ('ALL HOLD' if not bad else 'FAIL: %s' % bad))
        log('  commutative in Ver_p: %s' % ax['commutative'])
        vals = {}
        for k in names:
            vals[k] = H.Z(PRES[k])
        values[name] = vals
        log('  Z values: ' + ', '.join('%s=%d' % (k, vals[k]) for k in names))
        triv = [vals[k] for k in TRIVIAL]
        log('  all balanced trivial-group presentations give 1: %s' % all(v == 1 for v in triv))
        if pred and pred[0] == 'det':
            N1 = pred[1]
            mism = [k for k in names if vals[k] != pow(int_det(exponent_matrix(PRES[k])), N1, H.p)]
            log('  Corollary A\' prediction det(E)^%d: %s' % (N1, 'matches all' if not mism else 'MISMATCH %s' % mism))
        log('  (%.2fs)' % (time.time() - t))
        results[name] = H

    # ---- 3. negative controls for the negligibility test
    log('\n## 3. Negative controls (the test must be able to say "not negligible")')
    U7 = results['U(sl(L_2)) = U(L_3) in Ver_7']
    M = U7.modules(1)
    I = np.eye(U7.d, dtype=np.int64)
    tH = (U7.g - I) % 7
    log('  id_H negligible? %s (expect False)' % is_negligible(I, M[1], M[1]))
    log('  t = g-1 on H negligible? %s (expect True)' % is_negligible(tH, M[1], M[1]))
    pert = U7.Delta.copy()
    v = np.zeros(U7.d, dtype=np.int64)
    # pick an index in the L_3 chain (size 3) of degree 1
    off = 0
    for a in U7.sizes:
        if a == 3:
            break
        off += a
    for x in range(off, off + 3):
        for c in range(U7.d):
            pert[x, x, c] = (pert[x, x, c] + U7.Lam[c]) % 7
            pert[x, c, x] = (pert[x, c, x] - U7.Lam[c]) % 7
    Hp = HopfLift(7, U7.g, U7.mu, U7.eta, pert, U7.eps, U7.S, 'perturbed', U7.Lam, U7.lam, U7.sizes)
    log('  perturbed Delta (+ x(x)Lam - Lam(x)x on L_3) cocommutative? %s (expect False)'
        % Hp.check_axioms(full=False)['cocommutative'])
    mu2 = U7.mu.copy()
    mu2[:, :, :] = (mu2 + np.einsum('x,a,b->xab', U7.eta, U7.eps, U7.eps)) % 7
    Hq = HopfLift(7, U7.g, mu2, U7.eta, U7.Delta, U7.eps, U7.S, 'perturbed2', U7.Lam, U7.lam, U7.sizes)
    log('  perturbed mu (+ eps(x)eps 1): unit axiom holds? %s (expect False)' % Hq.check_axioms(full=False)['unit'])

    # ---- 4. random Q** moves
    log('\n## 4. Invariance under random Q**-moves (inverse, product, arbitrary conjugation, Aut(F_n), permutation)')
    rng = random.Random(27)
    testH = ['U(sl(L_2)) = U(L_3) in Ver_7', 'S(L_3) # k[Z/2] in Ver_7', 'kS3 (Vec, mod 1000003)',
             'Lambda(L_4 (x) k^2) # k[Z/3] in Ver_5 (supergroup)', 'U(sl(L_2)) = U(L_3) in Ver_5']
    bases = ['Q8', 'SL23', 'Z2*Z3', 'AK3', 'braid33']
    total, fails = 0, 0
    for hn in testH:
        H = results[hn]
        for b in bases:
            P = PRES[b]
            v0 = values[hn][b]
            for trial in range(4):
                Q = P
                for _ in range(rng.randint(3, 6)):
                    Q = random_move(Q, rng)
                    if sum(len(r) for r in Q[1]) > 44:
                        break
                v = H.Z(Q)
                total += 1
                if v != v0:
                    fails += 1
                    log('  FAIL %s %s -> %s : %d vs %d' % (hn, b, [wstr(r) for r in Q[1]], v, v0))
            log('  %-52s %-8s base value %d: 4 random move sequences checked' % (hn, b, v0))
    log('  total %d checks, %d failures' % (total, fails))

    # ---- 5. stabilization (n = 3)
    log('\n## 5. Stabilization: (r1, r2) -> (r1 z, r2, z) and Aut moves with z (n = 3)')
    for hn in ['U(sl(L_2)) = U(L_3) in Ver_7', 'S(L_3) # k[Z/2] in Ver_5', 'kS3 (Vec, mod 1000003)']:
        H = results[hn]
        for b in ['AK3', 'Q8', 'Z2*Z3']:
            n, rels = PRES[b]
            z = [(2, 1)]
            P3 = (3, [free_reduce(rels[0] + z), rels[1], z])
            P3b = (3, [free_reduce([(2, 1)] + rels[1] + [(2, -1)]), [(2, 1), (0, 1)], free_reduce(rels[0])])
            v3, v3b = H.Z(P3), H.Z(P3b)
            log('  %-40s %-6s Z(P)=%d  Z(r1 z, r2, z)=%d  Z(z r2 Z, z x, r1)=%d' % (hn, b, values[hn][b], v3, v3b))
    log('\n# total time %.1fs' % (time.time() - t0))
    if out_txt:
        with open(out_txt, 'w') as f:
            f.write('\n'.join(OUT) + '\n')
    if out_json:
        with open(out_json, 'w') as f:
            json.dump({'values': values,
                       'presentations': {k: [wstr(r) for r in PRES[k][1]] for k in names}},
                      f, indent=1, sort_keys=True)


if __name__ == '__main__':
    main()
