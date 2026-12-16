#!/usr/bin/env python3
"""Round 47, track exact, Question 3 (research/round-47-exact.md section 4): structure of G_W = <x, y | W> for the frozen
relators W of the non-exact / inconclusive non-C(7) classes of V20b bwl 27 (results/round45_exact_nonc7.txt).

For each W (cyclically reduced, exponent sums (ex, ey) with gcd 1) let phi: G_W -> Z, phi(x) = ey, phi(y) = -ex (the abelianisation).
  * Brown's criterion (K. S. Brown, Invent. Math. 90 (1987), section 4; external): if phi(x), phi(y) are both nonzero, then
    ker(phi) is finitely generated iff the phi-path of the cyclic word W attains its maximum at exactly one vertex and its minimum
    at exactly one vertex.  Then (Magnus-Moldavanskii, external) G_W is an HNN extension of a finitely generated free group
    with both associated subgroups equal to the base, i.e. G_W = F_r x| Z (free-by-cyclic), and r = deg Delta because
    H_1(ker phi) = Z[t, 1/t]/(Delta) (Fox calculus; Delta must then be monic with constant term +-1).
  * Delta(t) = phi(dW/dx) * (t - 1) / (t^{phi(y)} - 1), normalised (Fox calculus).
  * phi(s) for the line's s (always +-1 here: <x, y | W, s> is trivial).
Verdicts: fg-kernel (unique max and unique min: Lemma F applies), Sigma+only (only the min is unique), Sigma-only (only the max
is unique), neither, phi-vanishes-on-a-generator (Lemma F's hypothesis fails; not analysed).
Output: one line per row of the input with the verdict; a summary; one CLASS line per relator W.
Usage: python3 round47_exact_brown.py results/round45_exact_nonc7.txt
"""
import sys, math, collections
import sympy as sp

t = sp.symbols('t')
STEP = None


def phi_of(W):
    ex = sum((c == 'x') - (c == 'X') for c in W)
    ey = sum((c == 'y') - (c == 'Y') for c in W)
    g = math.gcd(ex, ey)
    return ex, ey, g, {'x': ey, 'X': -ey, 'y': -ex, 'Y': ex}


def brown(W):
    ex, ey, g, st = phi_of(W)
    if g != 1:
        return dict(ex=ex, ey=ey, verdict='H1-not-Z')
    vals = [0]
    for c in W[:-1]:
        vals.append(vals[-1] + st[c])
    assert vals[-1] + st[W[-1]] == 0
    mx, mn = max(vals), min(vals)
    nmax, nmin = vals.count(mx), vals.count(mn)
    if st['x'] == 0 or st['y'] == 0:
        verdict = 'phi-vanishes-on-a-generator'
    else:
        verdict = 'fg-kernel' if (nmax == 1 and nmin == 1) else ('Sigma+only' if nmin == 1 else ('Sigma-only' if nmax == 1 else 'neither'))
    # Alexander polynomial
    img = {c: t ** st[c] for c in 'xXyY'}
    pre = sp.Integer(1); dx = sp.Integer(0)
    for c in W:
        if c == 'x': dx += pre
        elif c == 'X': dx -= pre * img['X']
        pre = pre * img[c]
    D = sp.cancel(sp.together(dx * (t - 1) / (t ** st['y'] - 1)))
    num, den = sp.fraction(D)
    P = sp.Poly(sp.expand(num), t)
    # strip powers of t (units)
    coeffs = P.all_coeffs()
    while coeffs and coeffs[-1] == 0:
        coeffs.pop()
    deg = len(coeffs) - 1
    return dict(ex=ex, ey=ey, phix=st['x'], phiy=st['y'], width=mx - mn, nmax=nmax, nmin=nmin, verdict=verdict,
                deg=deg, lead=coeffs[0], const=coeffs[-1], coeffs=coeffs)


def phi_word(W, s):
    st = phi_of(W)[3]
    return sum(st[c] for c in s)


def main():
    seen = {}
    rows = []
    for ln in open(sys.argv[1]):
        if ln.startswith('#'):
            continue
        f = ln.split()
        kind, cl, W, s = f[0], f[1], f[f.index('W') + 1], f[f.index('s') + 1]
        lines = int(f[f.index('lines') + 1]) if 'lines' in f else 1
        rows.append((kind, cl, W, s, lines))
    per = collections.defaultdict(lambda: collections.Counter())
    for kind, cl, W, s, lines in rows:
        if W not in seen:
            seen[W] = brown(W)
        b = seen[W]
        ps = phi_word(W, s)
        print(f"BROWN {kind} {cl} W {W} s {s} lines {lines} phi(x,y) {b.get('phix')} {b.get('phiy')} width {b.get('width')} "
              f"max# {b.get('nmax')} min# {b.get('nmin')} {b['verdict']} deg {b.get('deg')} lead {b.get('lead')} const {b.get('const')} "
              f"phi(s) {ps}")
        per[(kind, b['verdict'], b.get('lead') in (1, -1) and b.get('const') in (1, -1))][cl] += 1
    print('# summary (row type, Brown verdict, Delta monic with unit constant): rows per C(k)')
    for k in sorted(per):
        print('#', k, dict(sorted(per[k].items())))
    print('# classes W:', len(seen), ' fg-kernel:', sum(1 for b in seen.values() if b['verdict'] == 'fg-kernel'))
    for W, b in sorted(seen.items(), key=lambda kv: (len(kv[0]), kv[0])):
        print(f"CLASS {W} n {len(W)} {b['verdict']} deg {b.get('deg')} Delta {b.get('coeffs')}")


if __name__ == '__main__':
    main()
