#!/usr/bin/env python3
"""Round 44, track en: the T(2, 2n-1) torus layer of the E(n) closure, uniformly in n (research/round-44-en.md, section 1.6).

For every T(2, 2n-1) end state (W, t) of the closure (t a word x^a y^e x^b y^e of a symbolic component, round44_en_famsym), the
closure re-enters the torus family: node (x^P y^2, nu(W)) with nu(t) = x^P y^2 and frame F mu(nu)^-1, and the family is decided
exactly by its Lemma K key (Round 36): the cyclic normal form of nu(W) in Gbar = Z/P * Z/2 and chi = 2 e_x - P e_y.  Here, for
all n >= N0 at once:
  * nu = (x -> X if needed) o (y -> x^-b y) o pi (pi a signed letter permutation and the orientation that bring t to
    x^a y x^b y), applied to the symbolic W: y-runs of W are constants, so nu(W) is again a run list with lengths a*n + c;
  * mu(nu) as a matrix with entries in Z[n] (sympy); the end-state reflection R_U(t) = F mu(nu)^-1 B0 mu(nu) F^-1,
    B0 = [[1, -P], [0, -1]], must be a constant matrix in D (F = the component frame's D-coset representative from the
    closure signature; membership in D is invariant under F -> dF);
  * the key: syllables of nu(W) in Gbar with x-exponents reduced modulo P = 2n - 1 by region-uniform comparisons, merged
    cyclically, necklace in tuple order, chi symbolic; keys compared as symbolic tuples (equal tuples = equal for every n);
  * Lemma E lower bound for the members of the family: sum over x-syllables of min(r, P - r) plus the number of y-syllables;
    if it exceeds L = 2n + 22 uniformly, no member of length <= L exists (the closure's exact enumeration then holds only the
    start word);
  * frames: for all end states with the same key, g = F2' F1'^-1 (F' = F mu(nu)^-1) must be a constant matrix in D (else a
    torus-key coincidence outside D, an escape).
usage: python3 -B experiments/round44_en_torussym.py SIGDIR n0 N0
       python3 -B experiments/round44_en_torussym.py t25 SIGDIR n0 N0 n1,n2,...   (the T(2,5) layer: frames, reflections, and
       the Lemma E lower bound of the re-entry families at the listed n, concretely)
"""
import sys
import time
from collections import Counter, defaultdict
import sympy as sp

sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
import round44_en_famsym as F

B = F.B
INVL = B.INVL
nn = sp.Symbol('n')
REFC = "-2,1,-3,1;-2,1,-3,2;-1,0,-3,1;-1,0,0,-1;-1,1,-3,2;-1,1,0,1;1,-1,0,-1;1,-1,3,-2;1,0,0,1;1,0,3,-1;2,-1,3,-2;2,-1,3,-1"


def pnorm(M):
    for v in (M[0, 0], M[0, 1], M[1, 0], M[1, 1]):
        v = sp.expand(v)
        if v != 0:
            # sign of the leading entry must be constant: v is constant here or we use its sign at large n
            s = sp.sign(sp.limit(v, nn, sp.oo)) if v.free_symbols else sp.sign(v)
            return M if s > 0 else -M
    return M


DREF = [sp.Matrix(2, 2, [int(x) for x in m.split(',')]) for m in REFC.split(';')]
DSET = set(tuple(pnorm(m)) for m in DREF)


def in_D(M):
    M = M.applyfunc(sp.expand)
    if any(v.free_symbols for v in M):
        return None                      # depends on n: not a constant element
    return tuple(pnorm(M)) in DSET


def lsym(l):
    return l[0] * nn + l[1] * sp.Symbol('k') + l[2]


SPS = []
for sw in (0, 1):
    for ex in (0, 1):
        for ey in (0, 1):
            ix = 'y' if sw else 'x'
            iy = 'x' if sw else 'y'
            if ex:
                ix = INVL[ix]
            if ey:
                iy = INVL[iy]
            SPS.append({'x': ix, 'X': INVL[ix], 'y': iy, 'Y': INVL[iy]})


def letter_vec(c):
    return {'x': (1, 0), 'X': (-1, 0), 'y': (0, 1), 'Y': (0, -1)}[c]


def sp_matrix(pm):
    vx, vy = letter_vec(pm['x']), letter_vec(pm['y'])
    return sp.Matrix([[vx[0], vy[0]], [vx[1], vy[1]]])


def normal_torus(t):
    """find a signed permutation pm and an orientation with pm(t) = x^a y x^b y (cyclically, a, b signed symbolic);
    returns (pm, a, b) with a, b length triples (signed)"""
    for pm in SPS:
        for w in (list(t), B.inv_runs(list(t))):
            u = [(pm[c], l) for c, l in w]
            for r in range(len(u)):
                v = u[r:] + u[:r]
                if len(v) != 4:
                    continue
                if v[1] == ('y', (0, 0, 1)) and v[3] == ('y', (0, 0, 1)) and v[0][0] in 'xX' and v[2][0] in 'xX':
                    a = v[0][1] if v[0][0] == 'x' else tuple(-z for z in v[0][1])
                    b = v[2][1] if v[2][0] == 'x' else tuple(-z for z in v[2][1])
                    return pm, a, b
    return None


def apply_nu(W, pm, b, flip):
    """nu(W) for nu = (x -> X if flip) o (y -> x^-b y) o pm; returns the reduced cyclic run list"""
    u = [(pm[c], l) for c, l in W]
    out = []
    mb = tuple(-z for z in b)          # exponent -b of x
    for c, l in u:
        if c in 'yY':
            if l[0] != 0 or l[1] != 0:
                raise B.NonUniform('y-run of W not constant')
            for _ in range(l[2]):
                if c == 'y':          # y -> x^-b y
                    out.append(('x', mb))
                    out.append(('y', (0, 0, 1)))
                else:                 # Y -> Y x^b
                    out.append(('Y', (0, 0, 1)))
                    out.append(('x', b))
        else:
            out.append((c, l))
    # signed x-lengths: turn ('x', negative) into ('X', positive) when uniformly negative
    fixed = []
    for c, l in out:
        if c in 'xX' and l != (0, 0, 0):
            s = B.cmp_len(l, (0, 0, 0))
            if s < 0:
                c, l = INVL[c], tuple(-z for z in l)
        if l != (0, 0, 0):
            fixed.append((c, l))
    r = B.norm_runs(fixed)
    if flip:
        r = [({'x': 'X', 'X': 'x'}.get(c, c), l) for c, l in r]
    return r


def gbar_key(runs, P):
    """Lemma K key of a cyclic run list in Gbar = Z/P * Z/2 (P a length triple), symbolic; plus the Lemma E lower bound"""
    # signed x-sums between y's and y-parities
    segs = []        # list of [type, value]; x: value triple (signed sum); y: int parity
    for c, l in runs:
        if c in 'xX':
            v = l if c == 'x' else tuple(-z for z in l)
            if segs and segs[-1][0] == 'x':
                segs[-1][1] = B.add(segs[-1][1], v)
            else:
                segs.append(['x', v])
        else:
            if l[0] != 0 or l[1] != 0:
                raise B.NonUniform('y-run not constant in nu(W)')
            v = l[2] % 2
            if segs and segs[-1][0] == 'y':
                segs[-1][1] = (segs[-1][1] + v) % 2
            else:
                segs.append(['y', v])

    def redx(v):
        # v mod P in [0, P): v - q P for the integer q making it uniform
        for q in range(-40, 41):
            r = B.subl(v, (q * P[0], q * P[1], q * P[2]))
            try:
                if B.cmp_len(r, (0, 0, 0)) >= 0 and B.cmp_len(r, P) < 0:
                    return r
            except B.NonUniform:
                continue
        raise B.NonUniform(('mod P', v))
    segs = [[t, (redx(v) if t == 'x' else v)] for t, v in segs]
    # cyclic merging of zero syllables
    changed = True
    while changed and len(segs) > 1:
        changed = False
        # merge the cyclic ends
        if segs[0][0] == segs[-1][0] and len(segs) > 1:
            t = segs[0][0]
            if t == 'x':
                segs[0][1] = redx(B.add(segs[0][1], segs[-1][1]))
            else:
                segs[0][1] = (segs[0][1] + segs[-1][1]) % 2
            segs.pop()
            changed = True
            continue
        for i, (t, v) in enumerate(segs):
            if (t == 'x' and v == (0, 0, 0)) or (t == 'y' and v == 0):
                del segs[i]
                # merge the neighbours i-1 and i (now adjacent)
                if len(segs) >= 2:
                    j = i % len(segs)
                    h = (i - 1) % len(segs)
                    if segs[h][0] == segs[j][0] and h != j:
                        if segs[h][0] == 'x':
                            segs[h][1] = redx(B.add(segs[h][1], segs[j][1]))
                        else:
                            segs[h][1] = (segs[h][1] + segs[j][1]) % 2
                        del segs[j]
                changed = True
                break
    syl = [(t, v if t == 'x' else (0, 0, v)) for t, v in segs]
    # Lemma E lower bound on member lengths
    lb = (0, 0, 0)
    for t, v in syl:
        if t == 'x':
            lb = B.add(lb, B.lmin(v, B.subl(P, v)))
        else:
            lb = B.add(lb, (0, 0, 1))
    return syl, lb


def neck(syl):
    best = None
    for i in range(len(syl)):
        r = tuple(syl[i:] + syl[:i])
        if best is None or r < best:
            best = r
    return best


def inv_syl(syl, P):
    out = []
    for t, v in reversed(syl):
        out.append((t, B.subl(P, v) if t == 'x' else v))
    return out


def main():
    sigdir, n0, N0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    F.setup(N0, 0)
    t0 = time.time()
    comps = []
    for ln in open('%s/sig_en%d_und.txt' % (sigdir, n0)):
        if ln.startswith('C '):
            f = ln.split()
            comps.append((int(f[1]), f[2], f[3], f[9]))
    st = Counter()
    keys = defaultdict(list)
    lbs = set()
    for idx, Wc, minw, coset in comps:
        Wr = F.parse_any(Wc, n0)
        if len(Wr) <= 2:
            continue
        Fm = sp.Matrix(2, 2, [int(x) for x in coset.split(',')])
        ball = F.sym_ball(Wr, F.parse_any(minw, n0), (2, 0, 22))
        for t in ball:
            r, info = F.torus_test(t)
            if r != 'torus' or info[0] != 'x^P y^2 with P':
                continue
            st['T(2,2n-1) end states'] += 1
            nt = normal_torus(t)
            if nt is None:
                st['NOT NORMALISED'] += 1
                continue
            pm, a, b = nt
            d = B.subl(a, b)
            flip = B.cmp_len(d, (0, 0, 0)) < 0
            P = tuple(-z for z in d) if flip else d
            Mpi = sp_matrix(pm)
            Mnu1 = sp.Matrix([[1, -lsym(b)], [0, 1]])
            Mflip = sp.Matrix([[-1, 0], [0, 1]]) if flip else sp.eye(2)
            Mnu = Mflip * Mnu1 * Mpi
            # check: nu(t) = x^P y^2 symbolically
            nut = apply_nu(list(t), pm, b, flip)
            if not (len(nut) == 2 and set(c for c, l in nut) == {'x', 'y'} or len(nut) == 2 and set(c for c, l in nut) <= {'x', 'X', 'y', 'Y'}):
                st['nu(t) NOT 2-syllable'] += 1
            B0 = sp.Matrix([[1, -lsym(P)], [0, -1]])
            R = Fm * Mnu.inv() * B0 * Mnu * Fm.inv()
            ok = in_D(R)
            st['reflection in D (constant)' if ok else 'REFLECTION NOT CONSTANT/IN D'] += 1
            nuW = apply_nu(Wr, pm, b, flip)
            syl, lb = gbar_key(nuW, P)
            ex = (0, 0, 0)
            ey = 0
            for c, l in nuW:
                if c == 'x':
                    ex = B.add(ex, l)
                elif c == 'X':
                    ex = B.subl(ex, l)
                elif c == 'y':
                    ey += l[2]
                else:
                    ey -= l[2]
            chi = B.subl((2 * ex[0], 2 * ex[1], 2 * ex[2]), (ey * P[0], ey * P[1], ey * P[2]))
            k1 = (neck(syl), chi)
            k2 = (neck(inv_syl(syl, P)), tuple(-z for z in chi))
            key = (P, min(k1, k2))
            Fp = Fm * Mnu.inv()
            keys[key].append((idx, Fp))
            try:
                lbs.add(B.cmp_len(lb, (2, 0, 22)) > 0)
            except B.NonUniform:
                lbs.add('nonuniform')
    print('# T(2,2n-1) layer, n >= %d: %s; distinct symbolic keys %d; Lemma E lower bound > L: %s; %.1fs' % (
        N0, dict(st), len(keys), lbs, time.time() - t0), flush=True)
    for key, lst in keys.items():
        F1 = lst[0][1]
        bad = 0
        for idx, Fp in lst:
            g = Fp * F1.inv()
            okg = in_D(g)
            if not okg:
                bad += 1
        P, (nk, chi) = key
        print('KEY P=%s chi=%s syllables %d (first: %s): end states %d, frames g = F\' F1\'^-1 not a constant in D: %d' % (
            P, chi, len(nk), nk[:4], len(lst), bad), flush=True)


if __name__ == '__main__' and not (len(sys.argv) > 1 and sys.argv[1] == 't25'):
    main()


# ---------------------------------------------------------------- the T(2,5) layer (constant torus words)
CINV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def cfree(s):
    st = []
    for c in s:
        if st and st[-1] == CINV[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def ccyc(s):
    s = cfree(s)
    i, j = 0, len(s)
    while j - i >= 2 and s[i] == CINV[s[j - 1]]:
        i += 1
        j -= 1
    return s[i:j]


def csubst(img, s):
    """apply the endomorphism x -> img['x'], y -> img['y'] to the word s"""
    out = []
    for c in s:
        if c == 'x':
            out.append(img['x'])
        elif c == 'X':
            out.append(''.join(CINV[d] for d in reversed(img['x'])))
        elif c == 'y':
            out.append(img['y'])
        else:
            out.append(''.join(CINV[d] for d in reversed(img['y'])))
    return cfree(''.join(out))


def ccanon(w):
    wi = ''.join(CINV[c] for c in reversed(w))
    n = len(w)
    return min(min(w[i:] + w[:i] for i in range(n)), min(wi[i:] + wi[:i] for i in range(n)))


ELEM = []      # elementary automorphisms as images of x, y
for a in 'xXyY':
    b = 'y' if a in 'xX' else 'x'
    A = CINV[a]
    for kind in (0, 1):
        img = {'x': 'x', 'y': 'y'}
        img[b] = (b + a) if kind == 0 else (A + b)
        ELEM.append(img)
for pm in SPS:
    ELEM.append({'x': pm['x'], 'y': pm['y']})


def compose(f, g):
    """f o g (apply g first): images of x, y"""
    return {'x': csubst(f, g['x']), 'y': csubst(f, g['y'])}


def find_nu(t, P=5):
    """an automorphism nu (images of x, y) with nu(t) = (x^P y^2)^{+-1} as cyclic words; BFS over elementary maps, words of length
    <= |t|"""
    target = {ccanon('x' * P + 'yy')}
    start = ({'x': 'x', 'y': 'y'}, ccyc(t))
    seen = {ccanon(start[1])}
    q = [start]
    for f, w in q:
        if ccanon(w) in target:
            return f
        for e in ELEM:
            w2 = ccyc(csubst(e, w))
            if len(w2) > len(t):
                continue
            k = ccanon(w2)
            if k not in seen:
                seen.add(k)
                q.append((compose(e, f), w2))
    return None


def mu(img):
    def ab(s):
        return (s.count('x') - s.count('X'), s.count('y') - s.count('Y'))
    ax, ay = ab(img['x']), ab(img['y'])
    return sp.Matrix([[ax[0], ay[0]], [ax[1], ay[1]]])


def gbar_bound_conc(s, P, Q):
    """Lemma E lower bound for the family of (x^P y^Q, s): cyclic normal form of s in Z/P * Z/Q, sum of min(r, m - r)"""
    syl = []
    for c in s:
        t = 0 if c in 'xX' else 1
        e = 1 if c in 'xy' else -1
        m = P if t == 0 else Q
        if syl and syl[-1][0] == t:
            r = (syl[-1][1] + e) % m
            if r == 0:
                syl.pop()
            else:
                syl[-1][1] = r
        else:
            syl.append([t, e % m])
    while len(syl) >= 2 and syl[0][0] == syl[-1][0]:
        m = P if syl[0][0] == 0 else Q
        r = (syl[0][1] + syl[-1][1]) % m
        syl.pop()
        if r == 0:
            syl.pop(0)
        else:
            syl[0][1] = r
    return sum(min(r, (P if t == 0 else Q) - r) for t, r in syl), len(syl)


def main5():
    sigdir, n0, N0 = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    nlist = [int(x) for x in sys.argv[5].split(',')]
    F.setup(N0, 0)
    t0 = time.time()
    comps = []
    for ln in open('%s/sig_en%d_und.txt' % (sigdir, n0)):
        if ln.startswith('C '):
            f = ln.split()
            comps.append((int(f[1]), f[2], f[3], f[9]))
    st = Counter()
    frames = []
    minmargin = {}
    for idx, Wc, minw, coset in comps:
        Wr = F.parse_any(Wc, n0)
        if len(Wr) <= 2:
            continue
        Fm = sp.Matrix(2, 2, [int(x) for x in coset.split(',')])
        ball = F.sym_ball(Wr, F.parse_any(minw, n0), (2, 0, 22))
        for t in ball:
            r, info = F.torus_test(t)
            if r != 'torus' or info[0] != 'constant':
                continue
            st['T(2,5) end states'] += 1
            tc = ''.join(c * l[2] for c, l in t)
            nu = find_nu(tc, 5)
            if nu is None:
                st['NU NOT FOUND'] += 1
                continue
            M = mu(nu)
            B0 = sp.Matrix([[1, -5], [0, -1]])
            R = Fm * M.inv() * B0 * M * Fm.inv()
            st['reflection in D' if in_D(R) else 'REFLECTION NOT IN D'] += 1
            frames.append(Fm * M.inv())
            for n in nlist:
                Wn = B.spec(Wr, n)
                s = ccyc(csubst(nu, Wn))
                lb, nsyl = gbar_bound_conc(s, 5, 2)
                mg = lb - (2 * n + 22)
                minmargin[n] = min(minmargin.get(n, 10 ** 9), mg)
    F1 = frames[0]
    bad = sum(1 for Fp in frames if not in_D(Fp * F1.inv()))
    print('# T(2,5) layer: %s; frames F mu(nu)^-1 pairwise D-equivalent: %s (%d not); %.1fs' % (dict(st), bad == 0, bad, time.time() - t0))
    print('# Lemma E lower bound minus L (min over the end states) by n: %s' % sorted(minmargin.items()))


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 't25':
    main5()
