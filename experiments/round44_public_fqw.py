#!/usr/bin/env python3
"""Round 44 (track public): the public classification of acyclic cellular fake surfaces of complexity <= 6
(Fagan-Qiu-Wang, github.com/lucasfagan/Fake-Surfaces, commit f88d44b, 2026-11-16) confronted with the
programme's stable census and Conjecture 4.1 (all-twisted contractible => Gamma not (Z/2)^{*(V+1)}).

Own code; it reads the public CSV tables only (run with python3 -I -B; no downloaded code is executed).

Per row (surface n.k.i) the script
  1. rebuilds the 1-skeleton from data/one_skeleta.csv (edges numbered along the upper triangle of the
     adjacency matrix, non-loop edges oriented from the earlier to the later vertex, a_ii = 2 * #loops),
  2. checks the format: every disk word is a closed edge path, every edge is used exactly 3 times in total,
     there are n + 1 disks, and |det| of the exponent matrix of pi_1 (BFS spanning tree, non-tree edges as
     generators) is 1 (acyclic);
  3. counts rows by (contractible, number of non-trivial T-bundles) -- the T-bundle column is the
     table's (external);
  4. for every all-twisted contractible row (all n + 1 disks with non-trivial T-bundle), runs an independent
     implementation of the programme's non-freeness test (Lemma 1.1 of research/round-37-stable.md, Kurosh):
     Gamma = < non-tree edges | w_1^2, ..., w_{n+1}^2 > (w_i = disk word with tree edges deleted); for a
     transitive rho: Gamma -> S_m with point stabiliser H,  Gamma = (Z/2)^{*(n+1)} would force
     dim H_1(H; F_p) = r + (a if p == 2 else 0),  a = sum_i fix rho(w_i),  r = 1 - m + sum_i c2(rho(w_i)).
     dim H_1(H; F_p) is computed from the m-fold cover of the presentation complex of Gamma
     (one vertex, generators as edges, one cell per relator w_i^2):  dim = (#edges - (m - 1)) - rank_p(d2).
     Stage 1: all 2^(n+1) - 1 homomorphisms onto Z/2 (m = 2), every prime p < 100.
     Stage 2 (rows not certified by stage 1): all transitive rho: Gamma -> S_3 (sign eps, then the Z/3 part
     solves a linear system over F_3), every prime p < 100.  Rows certified by neither stage are FLAGGED
     and written in GAP syntax to OUT_PREFIX.flagged.g for the exact index-4 test (round44_public_fqw_idx4.g).  A row is CERTIFIED with the first rho and p whose
     dimension differs from the prediction; otherwise FLAGGED.

Usage:
  python3 -I -B round44_public_fqw.py REPO_DIR OUT_PREFIX [--complexity 6] [--limit N] [--alltwisted-only] [--gap-all]
Writes OUT_PREFIX.summary.json and OUT_PREFIX.certs.txt, one line per all-twisted contractible row:
  CERT name m=M p=P dim=D pred=E rho=<images of the generators> gens=<non-tree edges>   or   FLAG name ...
"""
import csv
import glob
import gzip
import io
import itertools
import json
import sys
from fractions import Fraction


def skeleton_edges(n, rows):
    A = [[int(c) for c in r] for r in rows]
    assert len(A) == n and all(len(r) == n for r in A)
    edges = []  # (tail, head)
    for i in range(n):
        for j in range(i, n):
            cnt = A[i][j] // 2 if i == j else A[i][j]
            for _ in range(cnt):
                edges.append((i, j))
    assert len(edges) == 2 * n, (n, rows, len(edges))
    return edges


def bfs_tree(n, edges):
    seen = {0}
    tree = set()
    frontier = [0]
    while frontier:
        nxt = []
        for v in frontier:
            for e, (a, b) in enumerate(edges, 1):
                if a == b:
                    continue
                for u, w in ((a, b), (b, a)):
                    if u == v and w not in seen:
                        seen.add(w)
                        tree.add(e)
                        nxt.append(w)
        frontier = nxt
    assert len(seen) == n
    return tree


def det_int(M):
    M = [[Fraction(x) for x in r] for r in M]
    n = len(M)
    d = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return 0
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            if f:
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return int(d)


def rank_mod(rows, ncols, p):
    M = [[x % p for x in r] for r in rows]
    rank = 0
    for col in range(ncols):
        piv = next((i for i in range(rank, len(M)) if M[i][col]), None)
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][col], p - 2, p)
        M[rank] = [(x * inv) % p for x in M[rank]]
        for i in range(len(M)):
            if i != rank and M[i][col]:
                c = M[i][col]
                M[i] = [(a - c * b) % p for a, b in zip(M[i], M[rank])]
        rank += 1
    return rank


# permutations of {0..m-1} as tuples; composition: (f*g)(i) = g(f(i)) (right action: apply f then g)
def pmul(f, g):
    return tuple(g[f[i]] for i in range(len(f)))


def pinv(f):
    r = [0] * len(f)
    for i, v in enumerate(f):
        r[v] = i
    return tuple(r)


def word_image(word, img, m):
    """word: list of (gen index, +-1); img: list of permutations; right action."""
    cur = tuple(range(m))
    for g, s in word:
        cur = pmul(cur, img[g] if s > 0 else pinv(img[g]))
    return cur


def cover_dim(rels, img, m, ngen, p):
    """dim H_1 of the m-fold cover of the presentation complex <gens | rels> given by img (transitive)."""
    rows = []
    for w in rels:
        for s in range(m):
            row = [0] * (ngen * m)
            t = s
            for g, e in w:
                if e > 0:
                    row[g * m + t] += 1
                    t = img[g][t]
                else:
                    t = pinv(img[g])[t]
                    row[g * m + t] -= 1
            assert t == s
            rows.append(row)
    return ngen * m - (m - 1) - rank_mod(rows, ngen * m, p)


def prediction(faces, img, m, p):
    a = r = 0
    for w in faces:
        h = word_image(w, img, m)
        fix = sum(1 for i in range(m) if h[i] == i)
        c2 = sum(1 for i in range(m) if h[i] != i and h[h[i]] == i) // 2
        assert all(h[h[i]] == i for i in range(m))
        a += fix
        r += c2
    r += 1 - m
    return r + (a if p == 2 else 0)


def transitive(img, m):
    seen = {0}
    stack = [0]
    while stack:
        v = stack.pop()
        for f in img:
            for u in (f[v], pinv(f)[v]):
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
    return len(seen) == m


PRIMES = [p for p in range(2, 100) if all(p % q for q in range(2, p))]


def affine_word(word, eps, ngen):
    """rho(g): i -> (-1)^eps_g i + t_g on Z/3 (right action).  Returns (sign, coefficient vector of the
    translation part as a linear form in t)."""
    a = 1
    b = [0] * ngen
    for g, s in word:
        sg = -1 if eps[g] else 1
        if s > 0:      # x -> sg*x + t_g, applied after the current map
            b = [(sg * v) % 3 for v in b]
            b[g] = (b[g] + 1) % 3
        else:          # inverse: x -> sg*(x - t_g) = sg*x - sg*t_g
            b = [(sg * v) % 3 for v in b]
            b[g] = (b[g] - sg) % 3
        a *= sg
    return a, b


def kernel_mod3(rows, n):
    """basis of {t in F_3^n : row . t = 0 for all rows}"""
    M = [r[:] for r in rows]
    piv_cols = []
    rank = 0
    for col in range(n):
        piv = next((i for i in range(rank, len(M)) if M[i][col] % 3), None)
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = 1 if M[rank][col] % 3 == 1 else 2
        M[rank] = [(x * inv) % 3 for x in M[rank]]
        for i in range(len(M)):
            if i != rank and M[i][col] % 3:
                c = M[i][col]
                M[i] = [(x - c * y) % 3 for x, y in zip(M[i], M[rank])]
        piv_cols.append(col)
        rank += 1
    free = [c for c in range(n) if c not in piv_cols]
    basis = []
    for f in free:
        v = [0] * n
        v[f] = 1
        for i, pc in enumerate(piv_cols):
            v[pc] = (-M[i][f]) % 3
        basis.append(v)
    return basis


def int_diag(rows, ncols):
    """Diagonal entries of a diagonal form U*A*V (U, V unimodular over Z) of the integer matrix A.
    rank over F_p = number of entries not divisible by p.
    Unit pivots first: a +-1 entry clears its column by row operations; its row can then be cleared by column
    operations that touch no other row, so the row and the column are deleted (diagonal entry 1)."""
    M = [r[:] for r in rows if any(r)]
    diag = []
    while True:
        piv = None
        for i, r in enumerate(M):
            for j, v in enumerate(r):
                if v == 1 or v == -1:
                    piv = (i, j, v)
                    break
            if piv:
                break
        if piv is None:
            break
        i, j, v = piv
        pr = M[i]
        newM = []
        for k, r in enumerate(M):
            if k == i:
                continue
            c = r[j]
            if c:
                f = c * v
                r = [a - f * b for a, b in zip(r, pr)]
            if any(r):
                newM.append(r)
        M = newM
        diag.append(1)
    while M:
        best = None
        for i, r in enumerate(M):
            for j, v in enumerate(r):
                if v and (best is None or abs(v) < best[0]):
                    best = (abs(v), i, j)
        if best is None:
            break
        _, i, j = best
        piv = M[i][j]
        done = True
        for k in range(len(M)):
            if k != i and M[k][j]:
                q = M[k][j] // piv
                if q:
                    M[k] = [a - q * b for a, b in zip(M[k], M[i])]
                if M[k][j]:
                    done = False
        for c in range(ncols):
            if c != j and M[i][c]:
                q = M[i][c] // piv
                if q:
                    for k in range(len(M)):
                        M[k][c] -= q * M[k][j]
                if M[i][c]:
                    done = False
        if done:
            diag.append(abs(piv))
            del M[i]
            M = [r for r in M if any(r)]
    return diag


def cover_rows(rels, img, m, ngen):
    rows = []
    for w in rels:
        for s in range(m):
            row = [0] * (ngen * m)
            t = s
            for g, e in w:
                if e > 0:
                    row[g * m + t] += 1
                    t = img[g][t]
                else:
                    t = pinv(img[g])[t]
                    row[g * m + t] -= 1
            assert t == s
            rows.append(row)
    return rows


def check_hom(faces, rels, img, m, ngen):
    """First prime p < 100 with dim H_1(cover;F_p) != Lemma 1.1 prediction, or None."""
    dg = int_diag(cover_rows(rels, img, m, ngen), ngen * m)
    e_odd = prediction(faces, img, m, 3)
    e_two = e_odd + sum(1 for w in faces for i, v in enumerate(word_image(w, img, m)) if v == i)
    for p in PRIMES:
        d = ngen * m - (m - 1) - sum(1 for x in dg if x % p)
        e = e_two if p == 2 else e_odd
        if d != e:
            return p, d, e
    return None


def test_row(faces, ngen, stage2=True):
    """Loop order: for each homomorphism (index 2, then transitive index 3), one exact integer
    diagonalisation of the cover's boundary matrix, then every prime p < 100.  The SET of rows certified
    by stage 1 (resp. stages 1+2) does not depend on the loop order."""
    rels = [w + w for w in faces]
    T = ((0, 1), (1, 0))
    for bits in range(1, 2 ** ngen):
        img = [T[(bits >> g) & 1] for g in range(ngen)]
        res = check_hom(faces, rels, img, 2, ngen)
        if res:
            return ('CERT', 2, res[0], res[1], res[2], img)
    if not stage2:
        return ('FLAG',)
    def perm(t, eps):
        return tuple(((-i if eps else i) + t) % 3 for i in range(3))
    for eps_bits in range(1, 2 ** ngen):
        eps = [(eps_bits >> g) & 1 for g in range(ngen)]
        rows = []
        for w in faces:
            a, b = affine_word(w, eps, ngen)
            if a == 1:
                rows.append(b)
        basis = kernel_mod3(rows, ngen)
        for coef in itertools.product(range(3), repeat=len(basis)):
            t = [sum(c * v[g] for c, v in zip(coef, basis)) % 3 for g in range(ngen)]
            img = [perm(t[g], eps[g]) for g in range(ngen)]
            if transitive(img, 3):
                assert all(pmul(word_image(w, img, 3), word_image(w, img, 3)) == (0, 1, 2) for w in faces)
                res = check_hom(faces, rels, img, 3, ngen)
                if res:
                    return ('CERT', 3, res[0], res[1], res[2], img)
    return ('FLAG',)


def rank_mod2(rows):
    """rank over F_2 of an integer matrix (rows as lists), by XOR elimination on bitmasks."""
    basis = {}
    rank = 0
    for r in rows:
        v = 0
        for j, x in enumerate(r):
            if x & 1:
                v |= 1 << j
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                rank += 1
                break
    return rank


def check_hom2_fast(faces, rels, bits, ngen):
    """Index-2 test for phi = bits (same certificate condition as check_hom with m = 2).
    p odd: H_1(cover;F_p) = H_1(Gamma;F_p) + H_1(Gamma;F_p^phi) = 0 + (ngen - 1 - rank_p B), where B has one row
    (d w_i / d g evaluated at the sign character phi) per face with phi(w_i) = +1 (Fox calculus; the relator w^2
    contributes (1 + phi(w)) dw/dg).  Prediction (Lemma 1.1): r = t - 1 (t = number of faces with phi(w) = -1),
    plus a = 2 (ngen - t)... at p = 2.  p = 2 uses the full cover matrix (rank over F_2 by bitmasks)."""
    sig = [-1 if (bits >> g) & 1 else 1 for g in range(ngen)]
    B = []
    t = 0
    for w in faces:
        par = 0
        row = [0] * ngen
        pre = 1
        for g, e in w:
            if e > 0:
                row[g] += pre
            else:
                row[g] -= pre * sig[g]
            pre *= sig[g]
        if pre == 1:
            B.append(row)
        else:
            t += 1
    s_even = len(faces) - t
    e_odd = t - 1
    e_two = t - 1 + 2 * s_even
    dg = int_diag(B, ngen)
    T = ((0, 1), (1, 0))
    img = [T[(bits >> g) & 1] for g in range(ngen)]
    d2 = 2 * ngen - 1 - rank_mod2(cover_rows(rels, img, 2, ngen))
    if d2 != e_two:
        return 2, d2, e_two
    for p in PRIMES[1:]:
        d = ngen - 1 - sum(1 for x in dg if x % p)
        if d != e_odd:
            return p, d, e_odd
    return None


def test_row_fast(faces, ngen, stage2=True):
    """Same certificate condition as test_row (index 2 via check_hom2_fast, index 3 via check_hom); the set of
    certified rows and the first certifying homomorphism of stage 1 are the same; the reported prime can differ
    (p = 2 is tried first here)."""
    rels = [w + w for w in faces]
    T = ((0, 1), (1, 0))
    for bits in range(1, 2 ** ngen):
        res = check_hom2_fast(faces, rels, bits, ngen)
        if res:
            img = [T[(bits >> g) & 1] for g in range(ngen)]
            return ('CERT', 2, res[0], res[1], res[2], img)
    if not stage2:
        return ('FLAG',)
    def perm(t, eps):
        return tuple(((-i if eps else i) + t) % 3 for i in range(3))
    def homs3():
        # every transitive rho: Gamma -> S_3 (affine maps i -> +-i + t of Z/3); transitive <=> no common fixed point
        for eps_bits in range(1, 2 ** ngen):
            eps = [(eps_bits >> g) & 1 for g in range(ngen)]
            rows = []
            for w in faces:
                a, b = affine_word(w, eps, ngen)
                if a == 1:
                    rows.append(b)
            basis = kernel_mod3(rows, ngen)
            for coef in itertools.product(range(3), repeat=len(basis)):
                t = [sum(c * v[g] for c, v in zip(coef, basis)) % 3 for g in range(ngen)]
                if any(all(((-i if eps[g] else i) + t[g]) % 3 == i for g in range(ngen)) for i in range(3)):
                    continue
                yield [perm(t[g], eps[g]) for g in range(ngen)]
    # pass 1: p = 2 only (rank over F_2 by bitmasks); pass 2: every prime (exact diagonal form).
    for img in homs3():
        d2 = 3 * ngen - 2 - rank_mod2(cover_rows(rels, img, 3, ngen))
        e2 = prediction(faces, img, 3, 2)
        if d2 != e2:
            assert transitive(img, 3)
            assert all(pmul(word_image(w, img, 3), word_image(w, img, 3)) == (0, 1, 2) for w in faces)
            return ('CERT', 3, 2, d2, e2, img)
    for img in homs3():
        res = check_hom(faces, rels, img, 3, ngen)
        if res:
            assert transitive(img, 3)
            assert all(pmul(word_image(w, img, 3), word_image(w, img, 3)) == (0, 1, 2) for w in faces)
            return ('CERT', 3, res[0], res[1], res[2], img)
    return ('FLAG',)


def main():
    repo, outp = sys.argv[1], sys.argv[2]
    comp = 6
    limit = None
    if '--complexity' in sys.argv:
        comp = int(sys.argv[sys.argv.index('--complexity') + 1])
    if '--limit' in sys.argv:
        limit = int(sys.argv[sys.argv.index('--limit') + 1])
    # --alltwisted-only: rows that are not all-twisted contractible are only counted from the CSV columns
    # (no rebuild / format check); needed for complexity 6 (2.97M rows).
    fast = '--alltwisted-only' in sys.argv
    tester = test_row_fast if '--fast-test' in sys.argv else test_row
    done = set()
    only = None
    if '--only' in sys.argv:   # test (and with --gap-all, write) only the listed surface names
        only = set(open(sys.argv[sys.argv.index('--only') + 1]).read().split())
    if '--skip-done' in sys.argv:
        for line in open(sys.argv[sys.argv.index('--skip-done') + 1]):
            if line.startswith('CERT ') or line.startswith('FLAG '):
                done.add(line.split()[1])
    # --gap-all: also write EVERY all-twisted contractible row to OUT_PREFIX.alltwisted.g (independent GAP check).
    gapall = open(outp + '.alltwisted.g', 'w') if '--gap-all' in sys.argv else None
    if gapall:
        gapall.write('ALLTW := [];\n')
    skel = {}
    with open(f'{repo}/data/one_skeleta.csv') as f:
        for row in csv.DictReader(f):
            skel[(int(row['complexity']), int(row['skeleton']))] = row['adjacency_matrix'].split()
    if comp <= 4:
        files = [f'{repo}/data/complexity_{comp}.csv']
    elif comp == 5:
        files = [f'{repo}/data/complexity_5.csv.gz']
    else:
        files = sorted(glob.glob(f'{repo}/data/complexity_6/skeleton_*.csv.gz'))
    counts = {}
    nrows = 0
    ncert = {2: 0, 3: 0}
    flags = []
    out = open(outp + '.certs.txt', 'w')
    gapf = open(outp + '.flagged.g', 'w')
    gapf.write('FLAGGED := [];\n')
    for fn in files:
        op = gzip.open if fn.endswith('.gz') else open
        with op(fn, 'rt') as fh:
            for row in csv.DictReader(fh):
                nrows += 1
                name = row['surface']
                n, k, _ = map(int, name.split('.'))
                assert n == comp
                if only is not None and name not in only:
                    continue
                if fast and not (row['contractible'] == 'Y' and int(row['nontrivial_bundles']) == n + 1):
                    key = (row['contractible'], int(row['nontrivial_bundles']))
                    counts[key] = counts.get(key, 0) + 1
                    continue
                edges = skeleton_edges(n, skel[(n, k)])
                disks = []
                j = 1
                while f'disk_{j}' in row and row[f'disk_{j}']:
                    disks.append([int(x) for x in row[f'disk_{j}'].split()])
                    j += 1
                assert len(disks) == n + 1, name
                use = [0] * (2 * n + 1)
                for d in disks:
                    for idx, e in enumerate(d):
                        use[abs(e)] += 1
                        a, b = edges[abs(e) - 1]
                        head = b if e > 0 else a
                        e2 = d[(idx + 1) % len(d)]
                        a2, b2 = edges[abs(e2) - 1]
                        tail2 = a2 if e2 > 0 else b2
                        assert head == tail2, (name, d)
                assert all(u == 3 for u in use[1:]), name
                tree = bfs_tree(n, edges)
                gens = [e for e in range(1, 2 * n + 1) if e not in tree]
                gi = {e: i for i, e in enumerate(gens)}
                faces = [[(gi[abs(e)], 1 if e > 0 else -1) for e in d if abs(e) not in tree] for d in disks]
                M = [[sum(s for g, s in w if g == c) for c in range(len(gens))] for w in faces]
                assert abs(det_int(M)) == 1, name
                tw = int(row['nontrivial_bundles'])
                assert tw == sum(1 for j in range(1, n + 2) if row[f'trivial_{j}'] == 'N')
                key = (row['contractible'], tw)
                counts[key] = counts.get(key, 0) + 1
                if row['contractible'] == 'Y' and tw == n + 1:
                    if limit is not None and sum(ncert.values()) + len(flags) >= limit:
                        continue
                    if gapall:
                        gapall.write(f'Add(ALLTW, ["{name}", {len(gens)}, [{", ".join("[" + ", ".join(f"[{g + 1},{s}]" for g, s in w) + "]" for w in faces)}]]);\n')
                    if name in done:
                        continue
                    res = tester(faces, len(gens))
                    if res[0] == 'CERT':
                        _, m, p, d, e, img = res
                        ncert[m] += 1
                        out.write(f"CERT {name} m={m} p={p} dim={d} pred={e} rho={';'.join(''.join(map(str, f)) for f in img)} "
                                  f"gens={','.join(map(str, gens))}\n")
                    else:
                        flags.append(name)
                        out.write(f"FLAG {name} gens={','.join(map(str, gens))}\n")
                        gw = lambda w: '*'.join(f'f.{g + 1}^{s}' for g, s in w) if w else 'One(f)'
                        gapf.write(f'Add(FLAGGED, ["{name}", {len(gens)}, [{", ".join("[" + ", ".join(f"[{g + 1},{s}]" for g, s in w) + "]" for w in faces)}]]);\n')
        print(fn.split('/')[-1], nrows, ncert, len(flags), flush=True)
    out.close()
    gapf.close()
    if gapall:
        gapall.close()
    summ = {'complexity': comp, 'rows': nrows,
            'counts_by_contractible_and_twisted': {f'{a}{b}': c for (a, b), c in sorted(counts.items())},
            'alltwisted_contractible_certified': ncert, 'flagged': flags}
    json.dump(summ, open(outp + '.summary.json', 'w'), indent=1)
    print(json.dumps(summ)[:2000])


if __name__ == '__main__':
    main()
