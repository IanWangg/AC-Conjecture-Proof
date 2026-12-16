#!/usr/bin/env python3
"""round53_thick_fqvar.py -- Round 53, track thick.  Written for this round.

SL(2) character varieties of the open doubly-minimal-only orbits, computed modulo primes (Singular, Groebner bases
over F_q, no coefficient growth), and permutation certificates from their F_q-points.

Two-generator mode (a generator g occurs exactly once in some relator r_i; then g = (rest of r_i)^{-e} and
G = <a, b | s, s'>):  for an absolutely irreducible rho: G -> SL(2, K) with traces (X, Y, Z) = (tr a, tr b, tr ab)
we use the normal form of round52_thick_charvar.py: A = [[X, 1], [-1, 0]], B = [[Y - u, 1], [(Y - u)u - 1, u]],
u^2 + (X - Y)u + Z + 2 - XY = 0, and rho(s) = I  iff  tr(rho(s) M) = tr M for M in {I, A, B, AB}.  The ideal is
saturated by kappa = X^2 + Y^2 + Z^2 - XYZ - 4 (irreducible pairs).  One sign choice (+I for both relators) suffices
(round52_thick_charvar.py: sign changes of A, B act on the relator signs through the exponent matrix, invertible
mod 2 because det = +-1).

Three-generator mode (no generator occurs once; "tight" orbits):  A = rho(p1) = [[X, 1], [-1, 0]],
B = rho(p2) = [[Y - u, 1], [(Y - u)u - 1, u]] as above (so <A, B> irreducible, kappa != 0), C = rho(p3) =
[[c1, c2], [c3, c4]] with c1 c4 - c2 c3 = 1, and every relator r gives tr(rho(r) M) = tr M, M in {I, A, B, AB}.
All three ordered pairs (p1, p2) are tried (an irreducible triple has an irreducible pair unless the three pairwise
common eigenlines are distinct; that case is not covered and is reported as such).

Modes:
  --probe KEY Q [--mode 2|3] [--pair p1p2]      Singular script: dim / vdim of the saturated ideal over F_Q and
                                                  the degrees of the factors of the eliminant in Z (or in c1 for 3)
  --points KEY Q [...]                            Singular script printing F_Q-points (POINT lines)
  --cert KEY Q POINTFILE                          build matrices over F_Q from a POINT line, verify every ORIGINAL
                                                  relator (+-I), print key<TAB>QUOT PSL(2,Q) IMG Px ; Py ; Pz
The certificates are re-checked by experiments/round48_thick_permcheck.py (right action on the Q + 1 points of the
projective line, as in round52_thick_torusq.py).
Usage examples:
  python3 -I -B round53_thick_fqvar.py --probe 'xYYY,xxZZZXZZZyy,xzzzxZZZZZZZZZZ' 32003 > p.sing ; Singular -q < p.sing
"""
import sys


def inv(w):
    return w[::-1].swapcase()


def red(w):
    st = []
    for c in w:
        if st and st[-1] == c.swapcase():
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def cyc(w):
    w = red(w)
    i, j = 0, len(w)
    while j - i >= 2 and w[i] == w[j - 1].swapcase():
        i += 1
        j -= 1
    return w[i:j]


def subst(w, g, s):
    si = inv(s)
    return red(''.join(s if c == g else (si if c == g.upper() else c) for c in w))


def reductions(key):
    """all (g, word for g, (a, b), two remaining relators) with g occurring once in some relator"""
    rels = key.split(',')
    out = []
    for i, r in enumerate(rels):
        for g in 'xyz':
            if r.count(g) + r.count(g.upper()) == 1:
                p = r.find(g) if g in r else r.find(g.upper())
                rot = r[p:] + r[:p]
                e = 1 if rot[0] == g else -1
                s = inv(rot[1:]) if e == 1 else rot[1:]
                others = [cyc(subst(q, g, s)) for j, q in enumerate(rels) if j != i]
                a, b = [h for h in 'xyz' if h != g]
                out.append((g, s, (a, b), others))
    out.sort(key=lambda t: sum(len(w) for w in t[3]))
    return out


HEAD2 = ['LIB "elim.lib"; LIB "primdec.lib";', 'ring R = %d, (u, X, Y, Z), dp; short = 0;',
         'ideal Q0 = u^2 + (X - Y)*u + Z + 2 - X*Y; Q0 = std(Q0);',
         'matrix A[2][2] = X, 1, -1, 0;', 'matrix Ai[2][2] = 0, -1, 1, X;',
         'matrix B[2][2] = Y - u, 1, (Y - u)*u - 1, u;', 'matrix Bi[2][2] = u, -1, -(Y - u)*u + 1, Y - u;',
         'proc red2(matrix M) { int i; int j; for (i = 1; i <= 2; i++) { for (j = 1; j <= 2; j++) { M[i, j] = reduce(M[i, j], Q0); } } return(M); }',
         'proc tr2(matrix M) { return(reduce(M[1, 1] + M[2, 2], Q0)); }']


def word_block(name, w, lett):
    """Singular lines computing the matrix of word w, with powers collected (binary powering of A, B)"""
    L = ['matrix %s[2][2] = 1, 0, 0, 1;' % name]
    # run-length encode
    runs = []
    for c in w:
        if runs and runs[-1][0] == c:
            runs[-1][1] += 1
        else:
            runs.append([c, 1])
    for c, n in runs:
        L.append('%s = red2(%s * pw(%s, %d));' % (name, name, lett[c], n))
    return L


PW = 'proc pw(matrix M, int n) { matrix P[2][2] = 1, 0, 0, 1; matrix S = M; while (n > 0) { if (n mod 2 == 1) { P = red2(P * S); } S = red2(S * S); n = n div 2; } return(P); }'


def script2(key, q, which=0, task='probe', extra=''):
    reds = reductions(key)
    if not reds:
        return None
    g, gw, (a, b), S = reds[which]
    L = [l % q if '%d' in l else l for l in HEAD2] + [PW]
    lett = {a: 'A', a.upper(): 'Ai', b: 'B', b.upper(): 'Bi'}
    L.append('// reduction: %s = %s ; a = %s, b = %s ; s = %s ; s2 = %s' % (g, gw, a, b, S[0], S[1]))
    for k, s in enumerate(S):
        L += word_block('W%d' % k, s, lett)
        L.append('poly t%d1 = tr2(W%d); poly t%dA = tr2(W%d * A); poly t%dB = tr2(W%d * B); poly t%dC = tr2(W%d * A * B);'
                 % (k, k, k, k, k, k, k, k))
    L.append('ring S = %d, (X, Y, Z), dp; short = 0; option(redSB);' % q)
    for k in range(2):
        for v in ('1', 'A', 'B', 'C'):
            L.append('poly s%d%s = imap(R, t%d%s);' % (k, v, k, v))
    L.append('poly kap = X^2 + Y^2 + Z^2 - X*Y*Z - 4;')
    L.append('ideal I = s01 - 2, s0A - X, s0B - Y, s0C - Z, s11 - 2, s1A - X, s1B - Y, s1C - Z;')
    L.append('I = std(I); def SS = sat(I, kap); if (typeof(SS) == "list") { I = SS[1]; } else { I = SS; } kill SS; I = std(I);')
    L.append('print("DIM " + string(dim(I)) + " VDIM " + string(vdim(I)));')
    L.append(extra)
    if task == 'probe':
        L.append('if (dim(I) == 0) { ideal E = eliminate(I, X*Y); list F = factorize(E[1]); int ii; '
                 'for (ii = 1; ii <= size(F[1]); ii++) { if (deg(F[1][ii]) > 0) { print("FACTORDEG " + string(deg(F[1][ii])) + " MULT " + string(F[2][ii])); } } }')
    elif task == 'points':
        L.append(POINTS3VAR)
    L.append('quit;')
    return '\n'.join(L)


# F_q-points of a zero-dimensional ideal I in ring S = (X, Y, Z): successive elimination and linear factors
POINTS3VAR = r'''
proc linroots(poly f) { list F = factorize(f); list R; int i; for (i = 1; i <= size(F[1]); i++) { if (deg(F[1][i]) == 1) { poly g = F[1][i]; number c1 = leadcoef(g); poly h = g - lead(g); number c0 = number(jet(h, 0)); R = insert(R, -c0 / c1); kill g; kill c1; kill h; kill c0; } } return(R); }
if (dim(I) == 0) {
  ideal EZ = std(eliminate(I, X*Y)); list RZ = linroots(EZ[1]); int iz; int iy; int ix; int npt = 0;
  for (iz = 1; iz <= size(RZ); iz++) {
    ideal J = std(subst(I, Z, RZ[iz])); ideal EY = std(eliminate(J, X)); list RY = linroots(EY[1]);
    for (iy = 1; iy <= size(RY); iy++) {
      ideal K = std(subst(J, Y, RY[iy])); list RX = linroots(K[1]);
      for (ix = 1; ix <= size(RX); ix++) { print("POINT " + string(RX[ix]) + " " + string(RY[iy]) + " " + string(RZ[iz])); npt++; }
      kill K; kill RX;
    }
    kill J; kill EY; kill RY;
  }
  print("NPOINTS " + string(npt));
}
'''


def mat_mul(M, N, q):
    return ((M[0] * N[0] + M[1] * N[2]) % q, (M[0] * N[1] + M[1] * N[3]) % q,
            (M[2] * N[0] + M[3] * N[2]) % q, (M[2] * N[1] + M[3] * N[3]) % q)


def mat_inv(M, q):
    return (M[3] % q, (-M[1]) % q, (-M[2]) % q, M[0] % q)


def eval_word(w, mats, q):
    M = (1, 0, 0, 1)
    for c in w:
        M = mat_mul(M, mats[c], q)
    return M


def is_pm_I(M, q):
    return M[1] % q == 0 and M[2] % q == 0 and M[0] % q == M[3] % q and M[0] % q in (1, q - 1)


def perm_cycles(M, q):
    """permutation of the q + 1 points [1:t] (t + 1) and [0:1] (q + 1) under p -> p M (row vector), as in
    round52_thick_torusq.py"""
    def img(pt):
        s_, t_ = pt
        u_, v_ = (s_ * M[0] + t_ * M[2]) % q, (s_ * M[1] + t_ * M[3]) % q
        if u_ != 0:
            return (1, v_ * pow(u_, q - 2, q) % q)
        return (0, 1)

    def num(pt):
        return pt[1] + 1 if pt[0] == 1 else q + 1
    pts = [(1, t) for t in range(q)] + [(0, 1)]
    perm = {num(pt): num(img(pt)) for pt in pts}
    seen, cyc_ = set(), []
    for i in range(1, q + 2):
        if i in seen or perm[i] == i:
            seen.add(i)
            continue
        c = [i]
        seen.add(i)
        j = perm[i]
        while j != i:
            c.append(j)
            seen.add(j)
            j = perm[j]
        cyc_.append('(' + ','.join(map(str, c)) + ')')
    return ''.join(cyc_) if cyc_ else '()'


def sqrt_mod(n, q):
    n %= q
    if n == 0:
        return 0
    if pow(n, (q - 1) // 2, q) != 1:
        return None
    for r in range(q):
        if r * r % q == n:
            return r
    return None


def rational_B(X, Y, Z, q):
    """an F_q-rational B with tr B = Y, det B = 1, tr(AB) = Z for A = [[X, 1], [-1, 0]] (a point on a conic)"""
    for b1 in range(q):
        b4 = (Y - b1) % q
        # b3 = Z - X b1 + b2 ; b1 b4 - b2 b3 = 1  ->  b2^2 + (Z - X b1) b2 + (1 - b1 b4) = 0
        p_ = (Z - X * b1) % q
        c_ = (1 - b1 * b4) % q
        D = (p_ * p_ - 4 * c_) % q
        r = sqrt_mod(D, q)
        if r is None:
            continue
        b2 = ((-p_ + r) * pow(2, q - 2, q)) % q
        b3 = (Z - X * b1 + b2) % q
        B = (b1, b2, b3, b4)
        assert (b1 * b4 - b2 * b3) % q == 1
        return B
    return None


def cert2(key, q, X, Y, Z, which=0):
    g, gw, (a, b), S = reductions(key)[which]
    A = (X % q, 1, q - 1, 0)
    B = rational_B(X, Y, Z, q)
    if B is None:
        return None, 'no rational B'
    mats = {a: A, a.upper(): mat_inv(A, q), b: B, b.upper(): mat_inv(B, q)}
    G = eval_word(gw, mats, q)
    mats[g], mats[g.upper()] = G, mat_inv(G, q)
    for r in key.split(','):
        if not is_pm_I(eval_word(r, mats, q), q):
            return None, 'relator %s fails' % r
    kap = (X * X + Y * Y + Z * Z - X * Y * Z - 4) % q
    if kap == 0:
        return None, 'reducible'
    return 'QUOT PSL(2,%d) IMG %s' % (q, ' ; '.join(perm_cycles(mats[h], q) for h in 'xyz')), 'ok'


def primes_between(lo, hi):
    out = []
    for n in range(max(lo, 5), hi + 1):
        if all(n % d for d in range(2, int(n ** 0.5) + 1)):
            out.append(n)
    return out


def run_singular(text, timeout):
    import subprocess
    try:
        r = subprocess.run(['Singular', '-q'], input=text, capture_output=True, text=True, timeout=timeout)
        return r.stdout
    except subprocess.TimeoutExpired:
        return 'TIMEOUT'


def scan2(key, qlo, qhi, timeout, which=None, log=sys.stderr, tlim=1e9):
    """first prime q in [qlo, qhi] with an F_q-point giving a verified certificate (two-generator mode)"""
    import time
    t0 = time.time()
    nred = len(reductions(key))
    whs = range(nred) if which is None else [which]
    for q in primes_between(qlo, qhi):
        if time.time() - t0 > tlim:
            print('# time limit at q=%d' % q, file=log)
            break
        for wh in whs:
            out = run_singular(script2(key, q, wh, task='points'), timeout)
            pts = [l for l in out.splitlines() if l.startswith('POINT')]
            dim = [l for l in out.splitlines() if l.startswith('DIM')]
            print('# q=%d red=%d %s points %d%s' % (q, wh, dim[0] if dim else '?', len(pts), ' TIMEOUT' if out == 'TIMEOUT' else ''), file=log)
            log.flush()
            for l in pts:
                X, Y, Z = [int(t) for t in l.split()[1:4]]
                c, why = cert2(key, q, X, Y, Z, wh)
                if c:
                    return c
                print('#   point %d %d %d: %s' % (X, Y, Z, why), file=log)
            if pts or out == 'TIMEOUT':
                break
            break   # one reduction per prime is enough (the variety is the same group's)
    return None


# ---------------------------------------------------------------- three-generator mode (tight orbits)
PTSN = r"""
proc linroots(poly f) { list F = factorize(f); list R; int i; for (i = 1; i <= size(F[1]); i++) { if (deg(F[1][i]) == 1) { poly g = F[1][i]; number c1 = leadcoef(g); poly h = g - lead(g); number c0 = number(jet(h, 0)); R = insert(R, -c0 / c1); kill g; kill c1; kill h; kill c0; } } return(R); }
proc pts(ideal I, int k) {
  list out; int i; int t; int j;
  if (k == 0) { out[1] = ""; return(out); }
  ideal E;
  if (k > 1) { poly ev = 1; for (j = 1; j < k; j++) { ev = ev * var(j); } E = std(eliminate(I, ev)); kill ev; } else { E = std(I); }
  if (deg(E[1]) <= 0) { return(out); }
  list R = linroots(E[1]);
  for (i = 1; i <= size(R); i++) {
    ideal J = std(subst(I, var(k), R[i]));
    if (deg(J[1]) != 0) { list sub = pts(J, k - 1); for (t = 1; t <= size(sub); t++) { out = insert(out, sub[t] + " " + string(R[i])); } kill sub; }
    kill J;
  }
  return(out);
}
"""


def script3(key, q, pair, task='probe', slice_seed=0, maxslices=6):
    """pair = 'xy' etc.: A = rho(pair[0]), B = rho(pair[1]), C = rho(third); entries of rho(r) = I"""
    p1, p2 = pair[0], pair[1]
    p3 = [h for h in 'xyz' if h not in pair][0]
    L = ['LIB "elim.lib"; LIB "primdec.lib";',
         'ring R = %d, (c1, c2, c3, c4, u, X, Y), dp; short = 0; option(redSB);' % q,
         'matrix A[2][2] = X, 1, -1, 0;', 'matrix Ai[2][2] = 0, -1, 1, X;',
         'matrix B[2][2] = Y - u, 1, (Y - u)*u - 1, u;', 'matrix Bi[2][2] = u, -1, -(Y - u)*u + 1, Y - u;',
         'matrix C[2][2] = c1, c2, c3, c4;', 'matrix Ci[2][2] = c4, -c2, -c3, c1;',
         'ideal D0 = std(ideal(c1*c4 - c2*c3 - 1));',
         'proc red2(matrix M) { int i; int j; for (i = 1; i <= 2; i++) { for (j = 1; j <= 2; j++) { M[i, j] = reduce(M[i, j], D0); } } return(M); }',
         PW]
    lett = {p1: 'A', p1.upper(): 'Ai', p2: 'B', p2.upper(): 'Bi', p3: 'C', p3.upper(): 'Ci'}
    L.append('// three-generator mode: A = %s, B = %s, C = %s' % (p1, p2, p3))
    L.append('ideal I = c1*c4 - c2*c3 - 1;')
    for k, r in enumerate(key.split(',')):
        L += word_block('W%d' % k, r, lett)
        L.append('I = I + ideal(W%d[1,1] - 1, W%d[1,2], W%d[2,1], W%d[2,2] - 1);' % (k, k, k, k))
    L.append('poly Zt = X*Y - X*u + Y*u - u^2 - 2; poly kap = X^2 + Y^2 + Zt^2 - X*Y*Zt - 4;')
    L.append('I = std(I); def SS = sat(I, kap); if (typeof(SS) == "list") { I = SS[1]; } else { I = SS; } kill SS; I = std(I);')
    L.append('print("DIM " + string(dim(I)) + " VDIM " + string(vdim(I)));')
    if task == 'points':
        L.append(PTSN)
        # positive-dimensional: slice with random hyperplanes var = value
        L.append('int sl = 0; system("random", %d);' % (slice_seed + 12345))
        L.append('while (dim(I) > 0 && sl < %d) { I = std(I + ideal(var(random(1, 7)) - random(0, %d))); sl++; }' % (maxslices, q - 1))
        L.append('print("SLICED " + string(sl) + " DIM " + string(dim(I)));')
        L.append('if (dim(I) == 0) { list P = pts(I, 7); int ip; for (ip = 1; ip <= size(P); ip++) { print("POINT3" + P[ip]); } print("NPOINTS " + string(size(P))); }')
    L.append('quit;')
    return '\n'.join(L)


def cert3(key, q, pair, vals):
    """vals = (c1, c2, c3, c4, u, X, Y) over F_q"""
    c1, c2, c3, c4, u, X, Y = [v % q for v in vals]
    p1, p2 = pair[0], pair[1]
    p3 = [h for h in 'xyz' if h not in pair][0]
    A = (X, 1, q - 1, 0)
    B = ((Y - u) % q, 1, ((Y - u) * u - 1) % q, u)
    C = (c1, c2, c3, c4)
    if (c1 * c4 - c2 * c3) % q != 1:
        return None, 'det C'
    mats = {p1: A, p1.upper(): mat_inv(A, q), p2: B, p2.upper(): mat_inv(B, q), p3: C, p3.upper(): mat_inv(C, q)}
    for r in key.split(','):
        if not is_pm_I(eval_word(r, mats, q), q):
            return None, 'relator %s fails' % r
    perms = [perm_cycles(mats[h], q) for h in 'xyz']
    if all(p_ == '()' for p_ in perms):
        return None, 'trivial image'
    return 'QUOT PSL(2,%d) IMG %s' % (q, ' ; '.join(perms)), 'ok'


def scan3(key, qlo, qhi, timeout, pairs=('xy', 'xz', 'yz'), log=sys.stderr, slices=1, tlim=1e9):
    import time
    t0 = time.time()
    for q in primes_between(qlo, qhi):
        if time.time() - t0 > tlim:
            print('# time limit at q=%d' % q, file=log)
            break
        for pair in pairs:
            for sd in range(slices):
                out = run_singular(script3(key, q, pair, task='points', slice_seed=sd), timeout)
                pts = [l for l in out.splitlines() if l.startswith('POINT3')]
                info = [l for l in out.splitlines() if l.startswith('DIM') or l.startswith('SLICED')]
                print('# q=%d pair=%s %s points %d%s' % (q, pair, ' | '.join(info), len(pts), ' TIMEOUT' if out == 'TIMEOUT' else ''), file=log)
                log.flush()
                for l in pts:
                    vals = [int(t) for t in l.split()[1:8]]
                    c, why = cert3(key, q, pair, vals)
                    if c:
                        return c
                    print('#   point %s: %s' % (vals, why), file=log)
                if 'SLICED 0' in ' '.join(info) or out == 'TIMEOUT':
                    break
    return None


def main():
    mode = sys.argv[1]
    if mode == '--classify':
        # --classify Q TIMEOUT < keys : dimension of the irreducible SL(2) character variety over F_Q
        # (two-generator reduction if one exists, else all three generator pairs); EMPTY = no irreducible point
        q, to = int(sys.argv[2]), float(sys.argv[3])
        for line in sys.stdin:
            if not line.strip() or line.startswith('#'):
                continue
            key = next(f for f in line.rstrip('\n').split('\t') if ',' in f)
            res = []
            if reductions(key):
                out = run_singular(script2(key, q, 0, task='none'), to)
                d = [l for l in out.splitlines() if l.startswith('DIM')]
                res.append('red2 ' + (d[0] if d else ('TIMEOUT' if out == 'TIMEOUT' else 'ERR')))
            else:
                for pair in ('xy', 'xz', 'yz'):
                    out = run_singular(script3(key, q, pair, task='probe'), to)
                    d = [l for l in out.splitlines() if l.startswith('DIM')]
                    res.append(pair + ' ' + (d[0] if d else ('TIMEOUT' if out == 'TIMEOUT' else 'ERR')))
            empty = all(r.split()[1:3] == ['DIM', '-1'] for r in res)
            verdict = 'EMPTY' if empty else ('TIMEOUT' if any('TIMEOUT' in r for r in res) else 'NONEMPTY')
            print('%s\t%s\t%s' % (key, verdict, ' | '.join(res)))
            sys.stdout.flush()
        return
    if mode == '--scan3':
        # --scan3 QLO QHI TIMEOUT [PAIRS] < keys
        qlo, qhi, to = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
        pairs = sys.argv[5].split(',') if len(sys.argv) > 5 else ['xy', 'xz', 'yz']
        tl = float(sys.argv[6]) if len(sys.argv) > 6 else 1e9
        for line in sys.stdin:
            if not line.strip() or line.startswith('#'):
                continue
            key = next(f for f in line.rstrip('\n').split('\t') if ',' in f)
            c = scan3(key, qlo, qhi, to, pairs, tlim=tl)
            print('%s\t%s' % (key, c if c else 'NONE q<=%d' % qhi))
            sys.stdout.flush()
        return
    if mode == '--probe3':
        print(script3(sys.argv[2], int(sys.argv[3]), sys.argv[4], task='probe'))
        return
    if mode == '--scan':
        # --scan QLO QHI TIMEOUT < keys : key<TAB>certificate or NONE
        qlo, qhi, to = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
        tl = float(sys.argv[5]) if len(sys.argv) > 5 else 1e9
        for line in sys.stdin:
            if not line.strip() or line.startswith('#'):
                continue
            key = next(f for f in line.rstrip('\n').split('\t') if ',' in f)
            if not reductions(key):
                print('%s\tNONE tight' % key)
                continue
            c = scan2(key, qlo, qhi, to, tlim=tl)
            print('%s\t%s' % (key, c if c else 'NONE q<=%d' % qhi))
            sys.stdout.flush()
        return
    if mode in ('--probe', '--points'):
        key, q = sys.argv[2], int(sys.argv[3])
        which = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        s = script2(key, q, which, task=mode[2:])
        if s is None:
            print('// no generator occurs exactly once in a relator')
            sys.exit(1)
        print(s)
    elif mode == '--cert':
        key, q = sys.argv[2], int(sys.argv[3])
        which = int(sys.argv[5]) if len(sys.argv) > 5 else 0
        done = False
        for line in open(sys.argv[4]):
            if line.startswith('POINT'):
                X, Y, Z = [int(t) for t in line.split()[1:4]]
                c, why = cert2(key, q, X, Y, Z, which)
                if c:
                    print('%s\t%s' % (key, c))
                    done = True
                    break
                else:
                    print('# point %d %d %d: %s' % (X, Y, Z, why), file=sys.stderr)
        if not done:
            print('%s\tNONE q=%d' % (key, q))


if __name__ == '__main__':
    main()
