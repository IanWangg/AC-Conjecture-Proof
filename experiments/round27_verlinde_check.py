#!/usr/bin/env python3
"""Round 27 / verlinde -- implementation 2 (independent check).  Standalone:
imports nothing from round27_verlinde_core.

Differences from implementation 1:
  * U(sl_2) arithmetic by generic rewriting of words (y x -> x y + [y,x]),
    not by closed formulas;
  * BIG lifts (no Jordan form, no removal of projective summands); for p = 5 the
    product of U(L_3) is lifted differently: mu(a (x) b) = pi(a b), with a b
    computed in U(sl_2) and pi dropping the sym-components of degrees 3, 4;
  * negligibility of maps H -> H tested by the DEFINITION (Etingof-Ostrik):
    f negligible iff tr(f psi) = 0 for all psi in End_{Z/p}(H);
  * O-side evaluation: r_j^*(delta) in O^{(x)n} by the pullback recursion,
    Z = int^{(x)n}(r_1^*(delta) ... r_n^*(delta)), float64 BLAS with exact
    reduction mod p;
  * predictions: brute-force Hom counts, det(E)^{N1} (Cor. A'), twisted Fox
    determinants (Cor. A'').
Compares everything with results/round27_verlinde_values.json (implementation 1).

Usage: ulimit -v 3000000; OPENBLAS_NUM_THREADS=1 nice -n 10 python3 -B \
   experiments/round27_verlinde_check.py results/round27_verlinde_values.json \
   results/round27_verlinde_check.txt
"""
import itertools
import json
import math
import sys
import time
import numpy as np

LOG = []


def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True)
    LOG.append(s)

# ------------------------------------------------------------ linear algebra


def gauss_nullspace(A, p):
    """Basis (rows) of {x : A x = 0} over F_p, A given as int array."""
    A = np.array(A, dtype=np.int64) % p
    m, n = A.shape
    where = [-1] * n
    row = 0
    for col in range(n):
        if row == m:
            break
        piv = None
        for r in range(row, m):
            if A[r, col]:
                piv = r
                break
        if piv is None:
            continue
        A[[row, piv]] = A[[piv, row]]
        A[row] = (A[row] * pow(int(A[row, col]), p - 2, p)) % p
        others = np.nonzero(A[:, col])[0]
        others = others[others != row]
        if len(others):
            A[others] = (A[others] - np.outer(A[others, col], A[row])) % p
        where[col] = row
        row += 1
    free = [c for c in range(n) if where[c] == -1]
    basis = []
    for f in free:
        v = np.zeros(n, dtype=np.int64)
        v[f] = 1
        for c in range(n):
            if where[c] != -1:
                v[c] = (-A[where[c], f]) % p
        basis.append(v)
    return np.array(basis, dtype=np.int64).reshape(len(basis), n)


def solve_unique(M, rhs, p):
    """Solve M x = rhs for invertible M (columns basis) over F_p."""
    n = M.shape[0]
    A = np.hstack([np.array(M, dtype=np.int64) % p, np.array(rhs, dtype=np.int64).reshape(n, -1) % p])
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r, col])
        A[[col, piv]] = A[[piv, col]]
        A[col] = (A[col] * pow(int(A[col, col]), p - 2, p)) % p
        oth = np.nonzero(A[:, col])[0]
        oth = oth[oth != col]
        if len(oth):
            A[oth] = (A[oth] - np.outer(A[oth, col], A[col])) % p
    return A[:, n:]

# ------------------------------------------------------------ U(sl_2) by rewriting
# letters: 0 = f, 1 = h, 2 = e ; normal order = nondecreasing
BR = {(1, 0): {(0,): -2},        # [h,f] = -2f
      (2, 0): {(1,): 1},         # [e,f] = h
      (2, 1): {(2,): -2}}        # [e,h] = -2e


def normal_form(elt, p):
    """elt: dict word(tuple) -> coeff.  Returns normal-ordered dict."""
    out = {}
    todo = dict(elt)
    while todo:
        w, c = todo.popitem()
        c %= p
        if not c:
            continue
        k = next((i for i in range(len(w) - 1) if w[i] > w[i + 1]), None)
        if k is None:
            out[w] = (out.get(w, 0) + c) % p
            continue
        sw = w[:k] + (w[k + 1], w[k]) + w[k + 2:]
        todo[sw] = (todo.get(sw, 0) + c) % p
        for bw, bc in BR[(w[k], w[k + 1])].items():
            nw = w[:k] + bw + w[k + 2:]
            todo[nw] = (todo.get(nw, 0) + c * bc) % p
    return {w: c for w, c in out.items() if c}


def mult(a, b, p):
    prod = {}
    for w1, c1 in a.items():
        for w2, c2 in b.items():
            prod[w1 + w2] = (prod.get(w1 + w2, 0) + c1 * c2) % p
    return normal_form(prod, p)


def monos(deg):
    """Monomials e^i h^j f^l of degree deg as letter multisets (tuples of letters)."""
    out = []
    for i in range(deg, -1, -1):
        for j in range(deg - i, -1, -1):
            l = deg - i - j
            out.append((i, j, l))
    return out


def symm(m, p):
    i, j, l = m
    letters = (2,) * i + (1,) * j + (0,) * l
    k = len(letters)
    acc = {}
    for perm in itertools.permutations(range(k)):
        w = tuple(letters[q] for q in perm)
        acc[w] = (acc.get(w, 0) + 1) % p
    nf = normal_form(acc, p)
    inv = pow(math.factorial(k) % p, p - 2, p)
    return {w: (c * inv) % p for w, c in nf.items() if (c * inv) % p}


def pbw_vec(elt, index):
    v = np.zeros(len(index), dtype=np.int64)
    for w, c in elt.items():
        v[index[w]] = c
    return v


def U_big_lift(p, variant):
    """Big lift of U(L_3) on sum_{k<=p-3} sym(S^k sl_2).  variant 'direct'
    (needs 2(p-3) < p) or 'iterated'."""
    top = p - 3
    maxdeg = 2 * top if variant == 'direct' else top + 1
    assert maxdeg < p
    basis_all = [m for k in range(maxdeg + 1) for m in monos(k)]
    nH = sum(1 for m in basis_all if sum(m) <= top)
    # PBW normal words of degree <= maxdeg
    words = [w for k in range(maxdeg + 1) for w in itertools.combinations_with_replacement(range(3), k)]
    index = {w: i for i, w in enumerate(words)}
    syms = [symm(m, p) for m in basis_all]
    Msym = np.array([pbw_vec(s, index) for s in syms], dtype=np.int64).T  # columns
    to_sym = lambda elt: solve_unique(Msym, pbw_vec(elt, index), p)[:, 0]
    gens = {'e': {(2,): 1}, 'h': {(1,): 1}, 'f': {(0,): 1}}
    mu = np.zeros((nH, nH, nH), dtype=np.int64)
    if variant == 'direct':
        for a in range(nH):
            for b in range(nH):
                c = to_sym(mult(syms[a], syms[b], p))
                mu[:, a, b] = c[:nH]
    else:
        L = {}
        for y in 'ehf':
            M = np.zeros((nH, nH), dtype=np.int64)
            for b in range(nH):
                M[:, b] = to_sym(mult(gens[y], syms[b], p))[:nH]
            L[y] = M
        for a in range(nH):
            i, j, l = basis_all[a]
            letters = 'e' * i + 'h' * j + 'f' * l
            k = len(letters)
            acc = np.zeros((nH, nH), dtype=np.int64)
            for perm in itertools.permutations(range(k)):
                T = np.eye(nH, dtype=np.int64)
                for q in perm:
                    T = (T @ L[letters[q]]) % p
                acc = (acc + T) % p
            mu[:, a, :] = (acc * pow(math.factorial(k) % p, p - 2, p)) % p
    return mu, basis_all[:nH]


def poly_action(p, gl, basis):
    """Matrix of the substitution x_j -> sum_l gl[l,j] x_l on the monomial basis."""
    nv = gl.shape[0]
    pos = {m: i for i, m in enumerate(basis)}
    A = np.zeros((len(basis), len(basis)), dtype=np.int64)
    for col, m in enumerate(basis):
        poly = {tuple([0] * nv): 1}
        for j, e in enumerate(m):
            for _ in range(e):
                new = {}
                for mm, c in poly.items():
                    for l in range(nv):
                        if gl[l, j] % p:
                            m2 = list(mm); m2[l] += 1; m2 = tuple(m2)
                            new[m2] = (new.get(m2, 0) + c * int(gl[l, j])) % p
                poly = new
        for mm, c in poly.items():
            if c % p:
                A[pos[mm], col] = (A[pos[mm], col] + c) % p
    return A


def sym_coalgebra(p, basis):
    pos = {m: i for i, m in enumerate(basis)}
    d = len(basis)
    De = np.zeros((d, d, d), dtype=np.int64)
    for a, m in enumerate(basis):
        for beta in itertools.product(*[range(x + 1) for x in m]):
            c = 1
            for x, y in zip(m, beta):
                c *= math.comb(x, y)
            gamma = tuple(x - y for x, y in zip(m, beta))
            De[a, pos[beta], pos[gamma]] = (De[a, pos[beta], pos[gamma]] + c) % p
    eps = np.array([1 if sum(m) == 0 else 0 for m in basis], dtype=np.int64)
    S = np.diag([(-1) ** sum(m) % p for m in basis]).astype(np.int64)
    return De, eps, S


def sym_algebra(p, basis, top):
    pos = {m: i for i, m in enumerate(basis)}
    d = len(basis)
    mu = np.zeros((d, d, d), dtype=np.int64)
    for a, ma in enumerate(basis):
        for b, mb in enumerate(basis):
            m = tuple(x + y for x, y in zip(ma, mb))
            if sum(m) <= top:
                mu[pos[m], a, b] = 1
    return mu

# ------------------------------------------------------------ integrals (trace criterion)


def commutant(g, p):
    """Basis of End_{Z/p}(H) = {psi : psi g = g psi} (list of matrices)."""
    d = g.shape[0]
    I = np.eye(d, dtype=np.int64)
    # vec(psi g - g psi) = (g^T (x) I - I (x) g) vec(psi)  (column-major vec)
    A = (np.kron(g.T, I) - np.kron(I, g)) % p
    N = gauss_nullspace(A, p)
    return [v.reshape(d, d, order='F') for v in N]


def integrals_by_trace(mu, De, eps, eta, g, p):
    d = g.shape[0]
    End = commutant(g, p)
    inv_vecs = gauss_nullspace((g - np.eye(d, dtype=np.int64)) % p, p)       # g v = v
    inv_funs = gauss_nullspace((g.T - np.eye(d, dtype=np.int64)) % p, p)     # f g = f
    rows = []
    for v in inv_vecs:
        phiL = (np.einsum('xab,b->xa', mu, v) - np.outer(v, eps)) % p
        phiR = (np.einsum('xab,a->xb', mu, v) - np.outer(v, eps)) % p
        rows.append([int(np.trace(phiL @ q)) % p for q in End] + [int(np.trace(phiR @ q)) % p for q in End])
    solL = gauss_nullspace(np.array(rows, dtype=np.int64).T, p)
    rows = []
    for f in inv_funs:
        phi1 = (np.einsum('abc,c->ba', De, f) - np.outer(eta, f)) % p
        phi2 = (np.einsum('abc,b->ca', De, f) - np.outer(eta, f)) % p
        rows.append([int(np.trace(phi1 @ q)) % p for q in End] + [int(np.trace(phi2 @ q)) % p for q in End])
    solR = gauss_nullspace(np.array(rows, dtype=np.int64).T, p)
    for cl in solL:
        Lam = (cl @ inv_vecs) % p
        for cr in solR:
            lam = (cr @ inv_funs) % p
            val = int(lam @ Lam) % p
            if val:
                return Lam, (lam * pow(val, p - 2, p)) % p, len(End)
    raise RuntimeError("no normalized integral pair")

# ------------------------------------------------------------ O-side evaluator (float64, exact mod p)


def Z_oside(mu, De, eps, eta, S, Lam, lam, P, p):
    n, rels = P
    d = mu.shape[0]
    f = lambda X: np.mod(X, p)
    muf, Def, Sf = mu.astype(float), De.astype(float), S.astype(float)
    Deps = f(np.einsum('cab,b->ca', Def, eps.astype(float)))   # m_O(. (x) 1) restricted
    R = []
    for w in rels:
        # U[x, c_1..c_n] = u^*(e^x) ; empty word: eps_O(e^x) 1_{O^n} = eta[x] prod eps[c_k]
        U = eta.astype(float)
        for _ in range(n):
            U = np.multiply.outer(U, eps.astype(float))
        for (i, s) in w:
            Sm = np.eye(d) if s == 1 else Sf
            Up = U
            for k in range(n):
                if k != i:
                    Up = np.moveaxis(f(np.tensordot(Up, Deps, axes=([1 + k], [1]))), -1, 1 + k)
            # slot i:  sum_{a_i} Up[a, .., a_i, ..] Delta[c_i, a_i, b']
            V = f(np.tensordot(Up, Def, axes=([1 + i], [1])))            # (a, rest.., c_i, b')
            V = f(np.tensordot(V, Sm, axes=([V.ndim - 1], [1])))          # (a, rest.., c_i, b)
            # Unew[x, ..] = sum_{a,b} mu[x,a,b] V[a, .., b]
            Unew = f(np.tensordot(muf, V, axes=([1, 2], [0, V.ndim - 1])))  # (x, rest.., c_i)
            U = np.moveaxis(Unew, -1, 1 + i)
        R.append(f(np.tensordot(lam.astype(float), U, axes=([0], [0]))))   # r^*(delta)
    # int^{(x)n}(R_1 ... R_n): product in O^{(x)n} (slotwise m_O = Delta^T), then Lam
    B = f(np.einsum('c,cab->ab', Lam.astype(float), Def))                # int(m_O(a (x) b))
    if n == 1:
        val = (R[0] * Lam).sum()
    elif n == 2:
        # sum F[a1,a2] G[b1,b2] B[a1,b1] B[a2,b2]
        val = (f(B.T @ R[0]) * f(R[1] @ B.T)).sum() if False else (R[0] * f(f(B @ R[1]) @ B.T)).sum()
    else:
        raise NotImplementedError
    return int(round(val)) % p

# ------------------------------------------------------------ predictions


def parse(s):
    L = 'xyzw'
    return [(L.index(c.lower()), 1 if c.islower() else -1) for c in s]


def exp_matrix(rels, n):
    E = np.zeros((len(rels), n), dtype=np.int64)
    for j, w in enumerate(rels):
        for i, s in w:
            E[j, i] += s
    return E


def idet(M):
    M = [list(map(int, r)) for r in M]
    n = len(M)
    if n == 1:
        return M[0][0]
    return sum((-1) ** c * M[0][c] * idet([r[:c] + r[c + 1:] for r in M[1:]]) for c in range(n))


def det_mod(M, p):
    M = np.array(M, dtype=np.int64) % p
    n = M.shape[0]
    det = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r, c]), None)
        if piv is None:
            return 0
        if piv != c:
            M[[c, piv]] = M[[piv, c]]
            det = -det
        det = det * int(M[c, c]) % p
        inv = pow(int(M[c, c]), p - 2, p)
        for r in range(c + 1, n):
            if M[r, c]:
                M[r] = (M[r] - M[r, c] * inv * M[c]) % p
    return det % p


def hom_count(rels, n, elems, mul, inv, e):
    cnt = 0
    for tup in itertools.product(elems, repeat=n):
        ok = True
        for w in rels:
            x = e
            for i, s in w:
                x = mul(x, tup[i] if s == 1 else inv(tup[i]))
            if x != e:
                ok = False
                break
        cnt += ok
    return cnt


def fox_matrix(rels, n, rho, phi, p, dim):
    """Left Fox derivatives evaluated through phi (gen -> group element) and rho
    (element -> dim x dim matrix).  Returns (m*dim) x (n*dim) matrix mod p."""
    M = np.zeros((len(rels) * dim, n * dim), dtype=np.int64)
    I = np.eye(dim, dtype=np.int64)
    for j, w in enumerate(rels):
        pref = I.copy()
        for (i, s) in w:
            gi = rho(phi[i]) if s == 1 else rho(phi[i], inverse=True)
            if s == 1:
                M[j * dim:(j + 1) * dim, i * dim:(i + 1) * dim] += pref
                pref = (pref @ gi) % p
            else:
                pref = (pref @ gi) % p
                M[j * dim:(j + 1) * dim, i * dim:(i + 1) * dim] -= pref
    return M % p


def perm_closure(gens):
    n = len(gens[0])
    e = tuple(range(n))
    el, seen, fr = [e], {e}, [e]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = tuple(g[x[i]] for i in range(n))
                if y not in seen:
                    seen.add(y); el.append(y); nf.append(y)
        fr = nf
    mul = lambda a, b: tuple(a[b[i]] for i in range(n))
    inv = lambda a: tuple(sorted(range(n), key=lambda i: a[i]))
    return el, mul, inv, e


def mat_closure(gens, q):
    mul = lambda A, B: ((A[0] * B[0] + A[1] * B[2]) % q, (A[0] * B[1] + A[1] * B[3]) % q,
                        (A[2] * B[0] + A[3] * B[2]) % q, (A[2] * B[1] + A[3] * B[3]) % q)
    e = (1, 0, 0, 1)
    el, seen, fr = [e], {e}, [e]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = mul(x, g)
                if y not in seen:
                    seen.add(y); el.append(y); nf.append(y)
        fr = nf
    inv = lambda A: next(B for B in el if mul(A, B) == e)
    return el, mul, inv, e

# ------------------------------------------------------------ main


def main():
    t0 = time.time()
    vals1 = json.load(open(sys.argv[1]))
    out = sys.argv[2] if len(sys.argv) > 2 else None
    V1 = vals1['values']
    PR = {k: parse_list for k, parse_list in vals1['presentations'].items()}
    names = list(PR)
    pres = {k: (max(i for w in PR[k] for (i, s) in parse(w)) + 1 if k not in ('free_x',) else 2,
                [parse(w) for w in PR[k]]) for k in names}
    for k in names:
        pres[k] = (len(PR[k]), pres[k][1])   # balanced: n = number of relators
    log('# Round 27 verlinde -- implementation 2 (independent check)')
    total, agree = 0, 0

    def compare(label, key, mine):
        nonlocal total, agree
        bad = [k for k in names if V1[key][k] != mine[k]]
        total += len(names)
        agree += len(names) - len(bad)
        log('  %-58s vs impl.1 [%s]: %s' % (label, key, 'AGREE on all %d' % len(names) if not bad
                                             else 'DISAGREE on %s' % bad))

    # 1. Hom counts
    log('\n## 1. Group algebras: brute-force Hom counts vs Z_{kG} (implementation 1)')
    groups = {'kS3 (Vec, mod 1000003)': perm_closure([(1, 0, 2), (1, 2, 0)]),
              'kA4 (Vec, mod 1000003)': perm_closure([(1, 2, 0, 3), (0, 2, 3, 1)]),
              'kSL(2,3) (Vec, mod 1000003)': mat_closure([(1, 1, 0, 1), (1, 0, 1, 1)], 3)}
    for key, (el, mul, inv, e) in groups.items():
        mine = {k: hom_count(pres[k][1], pres[k][0], el, mul, inv, e) % 1000003 for k in names}
        log('  %s: |G| = %d; Hom counts %s' % (key, len(el), ', '.join('%s=%d' % (k, mine[k]) for k in names)))
        compare('brute-force #Hom(pi_1(P), G)', key, mine)

    # 2. Ver_p algebras with big lifts
    log('\n## 2. Ver_p Hopf algebras, big lifts, trace-criterion integrals, O-side evaluation')
    for p in [5, 7]:
        top = p - 3
        basis = [m for k in range(top + 1) for m in monos(k)]
        ad = np.array([[1, -2, -1], [0, 1, 1], [0, 0, 1]], dtype=np.int64) % p   # Ad(u) on (e,h,f)
        g = poly_action(p, ad, basis)
        De, eps, S = sym_coalgebra(p, basis)
        eta = eps.copy()
        # projectivity of the dropped pieces: rank t^{p-1} = dim/p
        for k in range(top + 1, (2 * top if p == 5 else top + 1) + 1):
            bk = monos(k)
            gk = poly_action(p, ad, bk)
            t = (gk - np.eye(len(bk), dtype=np.int64)) % p
            tp = np.linalg.matrix_power(t.astype(object), p - 1)
            tp = np.array(tp, dtype=np.int64) % p
            r = len(bk) - len(gauss_nullspace(tp, p))
            log('  p=%d: S^%d(J_3) dim %d, rank t^{p-1} = %d -> %s' % (p, k, len(bk), r,
                'projective' if r * p == len(bk) else 'NOT projective'))
        variants = [('S(L_3) in Ver_%d' % p, sym_algebra(p, basis, top), 'det')]
        if p == 5:
            muU, _ = U_big_lift(p, 'direct')
            variants.append(('U(sl(L_2)) = U(L_3) in Ver_%d' % p, muU, 'det'))
        else:
            muU, _ = U_big_lift(p, 'iterated')
            variants.append(('U(sl(L_2)) = U(L_3) in Ver_%d' % p, muU, 'det'))
        for key, mu, kind in variants:
            t = time.time()
            assert ((np.einsum('yx,xab->yab', g, mu) - np.einsum('xcd,ca,db->xab', mu, g, g)) % p == 0).all()
            Lam, lam, dimEnd = integrals_by_trace(mu, De, eps, eta, g, p)
            mine = {k: Z_oside(mu, De, eps, eta, S, Lam, lam, pres[k], p) for k in names}
            pred = {k: pow(idet(exp_matrix(pres[k][1], pres[k][0])), top, p) for k in names}
            log('  %s: big lift dim %d, dim End_{Z/p}(H) = %d, (%.1fs)' % (key, len(basis), dimEnd, time.time() - t))
            log('    values: ' + ', '.join('%s=%d' % (k, mine[k]) for k in names))
            compare('O-side big lift', key, mine)
            badp = [k for k in names if pred[k] != mine[k]]
            log('    Cor. A\' prediction det(E)^%d: %s' % (top, 'matches all' if not badp else 'MISMATCH %s' % badp))

    # 3. twisted predictions (Cor. A'')
    log('\n## 3. Twisted Fox-determinant predictions (Corollary A\'\') vs implementation 1')
    for p in [5, 7]:
        key = 'S(L_3) # k[Z/2] in Ver_%d' % p
        mine = {}
        for k in names:
            n, rels = pres[k]
            E = exp_matrix(rels, n)
            tot = 0
            for phi in itertools.product([0, 1], repeat=n):
                if any(sum(E[j, i] * phi[i] for i in range(n)) % 2 for j in range(len(rels))):
                    continue
                rho = lambda a, inverse=False: np.array([[(-1) ** a]], dtype=np.int64)
                M = fox_matrix(rels, n, rho, phi, p, 1)
                tot += pow(det_mod(M, p), p - 3, p)
            mine[k] = tot % p
        log('  %s: sum over Hom(pi_1, Z/2) of det(Fox^sign)^%d: %s' % (key, p - 3, ', '.join('%s=%d' % (k, mine[k]) for k in names)))
        compare('twisted Fox prediction', key, mine)
    p = 5
    key = 'Lambda(L_4 (x) k^2) # k[Z/3] in Ver_5 (supergroup)'
    R = np.array([[0, -1], [1, -1]], dtype=np.int64) % p
    Rp = [np.eye(2, dtype=np.int64), R, (R @ R) % p]
    mine = {}
    for k in names:
        n, rels = pres[k]
        E = exp_matrix(rels, n)
        tot = 0
        for phi in itertools.product([0, 1, 2], repeat=n):
            if any(sum(E[j, i] * phi[i] for i in range(n)) % 3 for j in range(len(rels))):
                continue
            rho = lambda a, inverse=False: Rp[(-a) % 3] if inverse else Rp[a % 3]
            M = fox_matrix(rels, n, rho, phi, p, 2)
            tot += det_mod(M, p)
        mine[k] = tot % p
    log('  %s: sum over Hom(pi_1, Z/3) of det(Fox^rho) (2n x 2n): %s' % (key, ', '.join('%s=%d' % (k, mine[k]) for k in names)))
    compare('twisted Fox prediction', key, mine)

    log('\n# summary: %d of %d compared values agree; total time %.1fs' % (agree, total, time.time() - t0))
    if out:
        open(out, 'w').write('\n'.join(LOG) + '\n')


if __name__ == '__main__':
    main()
