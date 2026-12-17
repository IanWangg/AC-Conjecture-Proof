#!/usr/bin/env python3
"""round55_thick_mob.py -- Round 55, track thick.  Written for this round (research/round-55-thick.md, 2.3 and 3).

Explicit PSL(2,p) MATRIX certificates and their cheap Lean encoding (Moebius action computed by modular arithmetic
instead of permutation tables).

Orbits:
  * the m = 31 tight orbit xYYYYxZyZ,xYzXYxZxZ,xxxzxxzxxzxxz (Round 54: PSL(2,431), left out of Lean).  With
    w = x^2 z the third relator gives x = w^-4, z = w^9; then (v = w^13) the relators become v y^-1 v = y^-4 and
    y^-1 v y^-1 = w^30, whence y^5 = w^-43 is central and the group modulo <y^5> is the triangle group
    <v, y | v^43, y^5, (v y^-1)^2>.  PSL(2,431) (431 = 1 mod 43, = 1 mod 5): V of order 43, Y of order 5,
    tr(V Y^-1) = 0; X = V^3, Z = V^4 (since w = V^10, V^43 = +-I).
  * the two m = 32 orbits with relator x^4YXY (matrices of experiments/round55_thick_x4cert.py, p = 281).
For each orbit the script checks every relator is +-I over F_p, prints permcheck-format QUOT lines (right action on
row vectors, as round55_thick_x4cert.py) with --quot, or the Lean file with --lean (LEFT action on column vectors,
t -> (a t + b)/(c t + d) on P^1(F_p) = Fin (p+1), point p = infinity; then a relator r = g1...gk is sent to
act(M_g1) o ... o act(M_gk) = act(r(M)) = act(+-I) = id).

Usage: python3 -I -B round55_thick_mob.py --quot [--census] > FILE ;  ... --lean [--census] > ThickMob.lean
(--census adds the tight census orbits of Round 54 with a torus relator (CENSUS list), searched by torus_search).
       python3 -I -B round55_thick_mob.py --lean --fromcert CERT.json KEYFILE --ns ThickMob32 > ThickMob32.lean
(--fromcert: matrices recovered from the PSL(2,p) permutation certificates of CERT.json, convention of
round53_thick_fqvar.perm_cycles: point t+1 = [1:t], point p+1 = [0:1], right action; checked to reproduce them).
"""
import sys

sys.path.insert(0, __file__.rsplit('/', 1)[0])
import round55_thick_x4cert as X4  # noqa: E402


def mul(A, B, p):
    return X4.mul(A, B, p)


def mpow(A, e, p):
    R = [[1, 0], [0, 1]]
    for _ in range(e):
        R = mul(R, A, p)
    return R


def is_pm1(R, p):
    return R in ([[1, 0], [0, 1]], [[p - 1, 0], [0, p - 1]])


def m31_matrices():
    p = 431
    lam = [l for l in range(2, p) if pow(l, 43, p) == 1]
    betas = [b for b in range(p) if (b * b + b - 1) % p == 0]
    for l in lam:
        a = (l + pow(l, p - 2, p)) % p
        for b in betas:
            g = a * b % p
            for s in range(1, p):
                if (s * s - g * s + 1) % p:
                    continue
                si = pow(s, p - 2, p)
                V = [[a, 1], [p - 1, 0]]
                Y = [[0, (-s) % p], [si, b]]
                Xm, Zm = mpow(V, 3, p), mpow(V, 4, p)
                M = {'x': Xm, 'X': X4.adj(Xm, p), 'y': Y, 'Y': X4.adj(Y, p), 'z': Zm, 'Z': X4.adj(Zm, p)}
                key = 'xYYYYxZyZ,xYzXYxZxZ,xxxzxxzxxzxxz'
                if all(is_pm1(X4.ev(r, M, p), p) for r in key.split(',')):
                    return key, p, M, 'PSL(2,431) (explicit matrices: V^43 = Y^5 = (V Y^-1)^2 = +-I, x = V^3, y = Y, z = V^4)'
    raise SystemExit('no m31 matrices found')


def x4_matrices():
    p = 281
    c = [c for c in range(p) if (c * c + c - 1) % p == 0][0]
    s = [s for s in range(p) if (s * s + 1) % p == 0][0]
    si = pow(s, p - 2, p)
    out = []
    for key in X4.KEYS:
        for t0 in range(p):
            if X4.peval(X4.PSI, t0, p):
                continue
            Xm = [[c, 1], [p - 1, 0]]
            Y = [[0, (-s) % p], [si, t0]]
            M = {'x': Xm, 'X': X4.adj(Xm, p), 'y': Y, 'Y': X4.adj(Y, p)}
            Z = X4.ev(X4.ZWORD, M, p)
            M['z'], M['Z'] = Z, X4.adj(Z, p)
            if all(is_pm1(X4.ev(r, M, p), p) for r in key.split(',')):
                out.append((key, p, M, 'PSL(2,281) (explicit matrices: tr x = %d, tr y = %d, tr xy = 0, z = %s)'
                            % (c, t0, X4.ZWORD)))
                break
    return out


def is_prime(p):
    return p > 1 and all(p % d for d in range(2, int(p ** 0.5) + 1))


def torus_search(key, n, roles, W, pmax=700):
    """least prime p with a PSL(2,p) representation: roles[0] of order n (tr c), roles[0]*roles[1] of order 2
    (tr 0), roles[2] = W; Y = [[u, v], [v - c u, t - u]] (tr t, det 1, tr XY = 0), u = first value with a root v."""
    for p in range(7, pmax + 1):
        if not is_prime(p):
            continue
        sq = {}
        for a in range(p):
            sq.setdefault(a * a % p, a)
        inv2 = pow(2, p - 2, p)
        for c in range(p):
            Xm = [[c, 1], [p - 1, 0]]
            if c in (2, p - 2) or not is_pm1(mpow(Xm, n, p), p):
                continue
            for t in range(p):
                Y = None
                for u in range(p):
                    disc = (c * c * u * u + 4 * u * (t - u) - 4) % p
                    if disc in sq:
                        v = (c * u + sq[disc]) * inv2 % p
                        Y = [[u, v], [(v - c * u) % p, (t - u) % p]]
                        break
                M = {roles[0]: Xm, roles[0].upper(): X4.adj(Xm, p), roles[1]: Y, roles[1].upper(): X4.adj(Y, p)}
                Z = X4.ev(W, M, p)
                M[roles[2]], M[roles[2].upper()] = Z, X4.adj(Z, p)
                if all(is_pm1(X4.ev(r, M, p), p) for r in key.split(',')):
                    return (key, p, M, 'PSL(2,%d) (explicit matrices: %s of order %d (tr %d), %s%s of order 2, tr %s = %d, '
                            '%s = %s)' % (p, roles[0], n, c, roles[0], roles[1], roles[1], t, roles[2], W))
    return None


CENSUS = [("xxxxYXY,xYYxZZZZy,xYYYxzzzzzzzy", 5, "xyz", "yxYYxyxYYxyxYYYx"),
          ("xxxxYXY,xYYxZZZZy,xYYYxzzzzzzzzzy", 5, "xyz", "XyyyXYXyyXYXyyXY"),
          ("xYYZZxz,xxxxxxZXZ,xyyyyyyyyyZxz", 7, "xzy", "XZXzXZXzzXZXzzXZXzzXZXzz")]


def solve_null(rows, p):
    """a non-zero vector of the null space of the matrix rows (list of lists) mod prime p, or None"""
    m = [r[:] for r in rows]
    ncol = len(m[0])
    piv, r = [], 0
    for col in range(ncol):
        pr = next((i for i in range(r, len(m)) if m[i][col] % p), None)
        if pr is None:
            continue
        m[r], m[pr] = m[pr], m[r]
        iv = pow(m[r][col], p - 2, p)
        m[r] = [x * iv % p for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][col] % p:
                f = m[i][col]
                m[i] = [(x - f * y) % p for x, y in zip(m[i], m[r])]
        piv.append(col)
        r += 1
    free = [c for c in range(ncol) if c not in piv]
    if not free:
        return None
    v = [0] * ncol
    v[free[0]] = 1
    for i, col in enumerate(piv):
        v[col] = (-m[i][free[0]]) % p
    return v


def matrix_from_perm(img, p):
    """img: 0-based list of length p+1 (index t <-> [1:t], index p <-> [0:1]) of a right action v -> vM;
    returns M = [[a,b],[c,d]] (up to a scalar) or None"""
    rows = []
    for t in list(range(min(p, 12))):
        s = img[t]
        if s < p:   # b + t d - s a - s t c = 0
            rows.append([(-s) % p, 1, (-s * t) % p, t % p])
        else:       # a + t c = 0
            rows.append([1, 0, t % p, 0])
    s = img[p]
    rows.append([0, 0, (-s) % p, 1] if s < p else [0, 0, 1, 0])
    v = solve_null(rows, p)
    if v is None:
        return None
    M = [[v[0], v[1]], [v[2], v[3]]]
    return M if right_perm(M, p) == img and (v[0] * v[3] - v[1] * v[2]) % p else None


def from_cert(fn, keys):
    import json
    import re
    cert = json.load(open(fn))['orbits']
    out = []
    for key in keys:
        d = cert[key]['detail']
        m = re.match(r'PSL\(2,(\d+)\)', d)
        if not m:
            print('# %s: not PSL(2,p), skipped' % key, file=sys.stderr)
            continue
        p = int(m.group(1))
        parts = [t.strip() for t in d.split('IMG', 1)[1].split(';')]
        M = {}
        for g, txt in zip('xyz', parts):
            img = list(range(p + 1))
            for body in re.findall(r'\(([^()]*)\)', txt):
                pts = [int(t) - 1 for t in body.split(',') if t.strip()]
                for i, a in enumerate(pts):
                    img[a] = pts[(i + 1) % len(pts)]
            A = matrix_from_perm(img, p)
            if A is None:
                break
            M[g], M[g.upper()] = A, X4.adj(A, p)
        if len(M) < 6 or not all(is_scalar(X4.ev(r, M, p), p) for r in key.split(',')):
            print('# %s: matrix recovery failed' % key, file=sys.stderr)
            continue
        out.append((key, p, M, 'PSL(2,%d) (matrices recovered from the permutation certificate of %s)'
                    % (p, fn.rsplit('/', 1)[-1])))
    return out


def is_scalar(R, p):
    return R[0][1] % p == 0 and R[1][0] % p == 0 and (R[0][0] - R[1][1]) % p == 0 and R[0][0] % p


def right_perm(A, p):
    img = []
    for i in range(p + 1):
        v = (1, i) if i < p else (0, 1)
        w0 = (v[0] * A[0][0] + v[1] * A[1][0]) % p
        w1 = (v[0] * A[0][1] + v[1] * A[1][1]) % p
        img.append((w1 * pow(w0, p - 2, p)) % p if w0 else p)
    return img


def left_act(A, p, i):
    a, b, c, d = A[0][0], A[0][1], A[1][0], A[1][1]
    if i < p:
        den = (c * i + d) % p
        return p if den == 0 else (a * i + b) * pow(den, p - 2, p) % p
    return p if c % p == 0 else a * pow(c, p - 2, p) % p


def main():
    ns = 'ThickMob'
    if '--ns' in sys.argv:
        ns = sys.argv[sys.argv.index('--ns') + 1]
    if '--fromcert' in sys.argv:
        i = sys.argv.index('--fromcert')
        data = from_cert(sys.argv[i + 1], [k for k in open(sys.argv[i + 2]).read().split() if k])
    else:
        data = [m31_matrices()] + x4_matrices()
    if '--census' in sys.argv and '--fromcert' not in sys.argv:
        for key, n, roles, W in CENSUS:
            d = torus_search(key, n, roles, W)
            print('# census %s: %s' % (key, 'PSL(2,%d)' % d[1] if d else 'NONE up to p = 700'), file=sys.stderr)
            if d:
                data.append(d)
    if sys.argv[1] == '--quot':
        for key, p, M, desc in data:
            P = [right_perm(M[g], p) for g in 'xyz']
            print('%s\tQUOT %s IMG %s ; %s ; %s' % (key, desc, X4.cycles(P[0]), X4.cycles(P[1]), X4.cycles(P[2])))
        return
    L = ['import Mathlib', '', '/-!',
         '# Round 55, track thick: PSL(2, p) certificates with an arithmetic (Moebius) kernel encoding',
         '',
         'Generated by `experiments/round55_thick_mob.py --lean` (research/round-55-thick.md §2.3, §3).  For each orbit',
         'key r₁,r₂,r₃ the presented group ⟨x, y, z | r₁, r₂, r₃⟩ (`PresentedGroup` over `Fin 3`) is mapped to the',
         'permutations of `Fin (p + 1)` = P¹(F_p) given by explicit matrices of SL(2, F_p) acting by Moebius maps',
         '`t ↦ (a t + b) / (c t + d)` (point `p` is ∞; inverses mod p by Fermat, `u ^ (p - 2) % p`).  The kernel',
         'evaluates these maps by `Nat` arithmetic, so no permutation tables are needed.  Every relator is checked',
         'pointwise by `decide +kernel`; a generator moving a point is not 1, so the group is non-trivial.',
         'Orbits: the m = 31 tight orbit with the PSL(2,431) certificate that Round 54 left out of Lean, and the two',
         'm = 32 D_FAIL orbits with relator x⁴YXY (PSL(2,281), new in Round 55).',
         '',
         'No `sorry`, no `native_decide`.', '-/', '',
         'set_option maxRecDepth 200000', '',
         'namespace ACResearch.Round55.%s' % ns, '',
         '/-- Moebius map of the matrix `(a b; c d)` on P¹(F_p) = {0, …, p - 1, ∞ = p} (left action on column vectors). -/',
         'def mob (p a b c d i : ℕ) : ℕ :=',
         '  if i < p then',
         '    if (c * i + d) % p = 0 then p else (a * i + b) * ((c * i + d) % p) ^ (p - 2) % p',
         '  else',
         '    if c % p = 0 then p else a * (c % p) ^ (p - 2) % p',
         '',
         '/-- the same map on `Fin (p + 1)` -/',
         'def mobF (p a b c d : ℕ) (i : Fin (p + 1)) : Fin (p + 1) :=',
         '  ⟨mob p a b c d i.val % (p + 1), Nat.mod_lt _ (Nat.succ_pos p)⟩', '',
         'abbrev gx : FreeGroup (Fin 3) := FreeGroup.of 0',
         'abbrev gy : FreeGroup (Fin 3) := FreeGroup.of 1',
         'abbrev gz : FreeGroup (Fin 3) := FreeGroup.of 2', '']
    names = []
    for idx, (key, p, M, desc) in enumerate(data):
        nm = 'o%d' % (idx + 1)
        names.append(nm)
        L.append('/-! ### `%s` = %s: %s -/' % (nm, key, desc))
        L.append('namespace %s' % nm)
        for g in 'xyz':
            A = M[g]
            a, b, c, d = A[0][0], A[0][1], A[1][0], A[1][1]
            L.append('def p%s : Equiv.Perm (Fin %d) where' % (g, p + 1))
            L.append('  toFun := mobF %d %d %d %d %d' % (p, a, b, c, d))
            L.append('  invFun := mobF %d %d %d %d %d' % (p, d, (-b) % p, (-c) % p, a))
            L.append('  left_inv := by decide +kernel')
            L.append('  right_inv := by decide +kernel')
        L.append('def f : Fin 3 → Equiv.Perm (Fin %d) := ![px, py, pz]' % (p + 1))
        for ri, r in enumerate(key.split(',')):
            lets = [{'x': 'gx', 'y': 'gy', 'z': 'gz'}[ch.lower()] + ('' if ch.islower() else '⁻¹') for ch in r]
            L.append('/-- relator %s -/' % r)
            L.append('def r%d : FreeGroup (Fin 3) := %s' % (ri + 1, ' * '.join(lets)))
        L.append('def rels : Set (FreeGroup (Fin 3)) := {r1, r2, r3}')
        for ri, r in enumerate(key.split(',')):
            L.append('theorem lift_r%d : FreeGroup.lift f r%d = 1 := by' % (ri + 1, ri + 1))
            L.append('  simp only [r%d, map_mul, %sFreeGroup.lift_apply_of]' % (ri + 1, 'map_inv, ' if any(ch.isupper() for ch in r) else ''))
            L.append('  ext i')
            L.append('  revert i')
            L.append('  decide +kernel')
        L.append('theorem rels_ok : ∀ r ∈ rels, FreeGroup.lift f r = 1 := by')
        L.append('  intro r hr')
        L.append('  simp only [rels, Set.mem_insert_iff, Set.mem_singleton_iff] at hr')
        L.append('  rcases hr with h | h | h <;> subst h')
        L.append('  · exact lift_r1')
        L.append('  · exact lift_r2')
        L.append('  · exact lift_r3')
        A = M['x']
        pt = next(i for i in range(p + 1) if left_act(A, p, i) != i)
        L.append('theorem gen_ne_one : (PresentedGroup.of (rels := rels) (0 : Fin 3)) ≠ 1 := by')
        L.append('  intro h')
        L.append('  have h1 := congrArg (PresentedGroup.toGroup rels_ok) h')
        L.append('  rw [PresentedGroup.toGroup.of, map_one] at h1')
        L.append('  have h2 := congrArg (fun q : Equiv.Perm (Fin %d) => q %d) h1' % (p + 1, pt))
        L.append('  revert h2')
        L.append('  decide +kernel')
        L.append('/-- **the group of the orbit `%s` is non-trivial** -/' % key)
        L.append('theorem nontrivial : Nontrivial (PresentedGroup rels) :=')
        L.append('  ⟨⟨_, 1, gen_ne_one⟩⟩')
        L.append('end %s' % nm)
        L.append('')
    L.append('end ACResearch.Round55.%s' % ns)
    L.append('')
    for nm in names:
        L.append('#print axioms ACResearch.Round55.%s.%s.nontrivial' % (ns, nm))
    print('\n'.join(L))


if __name__ == '__main__':
    main()
