#!/usr/bin/env python3
"""Round 38, track uniform: K-uniform permutation models for the recurring relator shapes, proved by the locality
lemma (Lemma L) with an exact symbolic window computation.

Frame.  A shape's canonical relator W_K (x carries the runs of length ~K) has exponent sums (a, b) with b = +-1 for the
shapes treated here; the automorphism y -> x^c t with c = -a/b turns it into a word with x-exponent sum 0, so that a
model with x = shift on Z/n and t local can kill it.  Every partner s (a co-relator of a presentation of the trivial
group) then has x-exponent sum +-1.  Words are tokenised over {x, X, t, T, z, Z} with z = x^K (an x-run of length L is
z^m x^(L - mK), m = round(L/K)); the token word is K-free.

Model (right action, words read left to right): Omega_s = Z/(q s) + F, x = shift by 1, z = shift by K = s - d (one block
rotation followed by a shift by -d), t = a permutation tau supported on the window points {j s + o : j < q, o in O}
and on F.  Local model: points (j, a) in Z/q x Z, and F; x: (j, a) -> (j, a+1); z: (j, a) -> (j+1, a-d); t = tau on
(j, o), o in O, and on F, identity elsewhere.

Lemma L (research/round-38-uniform.md section 2.1).  Let u be a token word with z-exponent sum 0 and x-exponent sum
E in {0, +1, -1}, R = max |prefix offset| (x: +-1, z: -+d), w = max O - min O + 1, s >= w + 2R + 1.  Then on the near
region N = {(j, a) : min O - R <= a <= max O + R} + F the finite model acts as the local model; the far points of each
block form one run of length L = s - w - 2R moved by E.  Hence: (E = 0) u acts trivially for all such s iff the local
model fixes N pointwise; (E = +-1) the cycle type of u is {c_i L + delta_i}, computed exactly from the local model on N
plus one symbol per run (function lemmaL_cycles).

Usage:
  python3 round38_uniform_models.py words SHAPE         write the K-free relator and partner templates of a shape
  python3 round38_uniform_models.py search SHAPE q d f O1,O2,.. [s1 s2]   run msearch38 and analyse the models found
  python3 round38_uniform_models.py selftest            compare the symbolic computation with direct evaluation
"""
import sys, os, subprocess, itertools, json
from collections import Counter, defaultdict
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y', 't': 'T', 'T': 't', 'z': 'Z', 'Z': 'z'}


def red(w):
    s = []
    for c in w:
        if s and s[-1] == INV[c]:
            s.pop()
        else:
            s.append(c)
    return ''.join(s)


def cred(w):
    w = red(w)
    while len(w) > 1 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def winv(w):
    return ''.join(INV[c] for c in reversed(w))


def subst(w, c):
    """y -> x^c t (Y -> T x^-c)"""
    xc = ('x' * c) if c >= 0 else ('X' * (-c))
    out = []
    for ch in w:
        if ch == 'y':
            out.append(xc + 't')
        elif ch == 'Y':
            out.append('T' + winv(xc))
        else:
            out.append(ch)
    return red(''.join(out))


def runs(w):
    r = []
    for ch in w:
        g = ch.lower()
        e = 1 if ch == g else -1
        if r and r[-1][0] == g:
            r[-1][1] += e
        else:
            r.append([g, e])
    return [(g, e) for g, e in r if e != 0]


def tokenize(w, K):
    """cyclic word over x,t -> token string over x X t T z Z (z = x^K); rotation chosen with all x-runs whole.
    An x-run of length L becomes z^m x^(L - mK) with m = round(L/K); if the resulting z-exponent sum is not 0, the
    split with z-sum 0 that minimises sum |L - mK| (m within round(L/K) +- 1) is used instead, when there is one."""
    w = cred(w)
    if not any(ch in 'tT' for ch in w):
        raise ValueError('no t letter')
    i = min(j for j, ch in enumerate(w) if ch in 'tT')
    w = w[i:] + w[:i]
    rs = runs(w)

    def rnd(e):
        return int(Fraction(e, K) + Fraction(1, 2)) if e > 0 else -int(Fraction(-e, K) + Fraction(1, 2))
    ms = [rnd(e) if g == 'x' else 0 for g, e in rs]
    if sum(ms) != 0:
        xi = [k for k, (g, e) in enumerate(rs) if g == 'x']
        best = None
        for delta in itertools.product((-1, 0, 1), repeat=len(xi)):
            mm = ms[:]
            for k, dl in zip(xi, delta):
                mm[k] += dl
            if sum(mm) != 0:
                continue
            cost = sum(abs(rs[k][1] - mm[k] * K) for k in xi)
            if best is None or cost < best[0]:
                best = (cost, mm)
        if best is not None:
            ms = best[1]
    out = []
    for (g, e), m in zip(rs, ms):
        if g == 't':
            out.append(('t' if e > 0 else 'T') * abs(e))
        else:
            r = e - m * K
            out.append(('z' if m > 0 else 'Z') * abs(m) + ('x' if r > 0 else 'X') * abs(r))
    return ''.join(out)


def sums(u, d):
    zs = u.count('z') - u.count('Z')
    e = u.count('x') - u.count('X')
    return zs, e


def best_rotation(u, d):
    """rotation of the cyclic token word (cut only before t-letters) minimising R"""
    cuts = [i for i, ch in enumerate(u) if ch in 'tT'] or [0]
    best = None
    for i in cuts:
        v = u[i:] + u[:i]
        R = prefR(v, d)
        if best is None or R < best[0]:
            best = (R, v)
    return best[1]


def prefR(u, d):
    o = 0
    R = 0
    for ch in u:
        o += {'x': 1, 'X': -1, 'z': -d, 'Z': d}.get(ch, 0)
        R = max(R, abs(o))
    return R


class Model:
    def __init__(self, q, d, O, f, tau, name=''):
        self.q, self.d, self.O, self.f, self.name = q, d, list(O), f, name
        self.supp = [('w', j, o) for j in range(q) for o in self.O] + [('f', i) for i in range(f)]
        assert sorted(tau) == list(range(len(self.supp)))
        self.tau = {self.supp[i]: self.supp[tau[i]] for i in range(len(tau))}
        self.taui = {v: k for k, v in self.tau.items()}
        self.w = max(self.O) - min(self.O) + 1
        self.omin, self.omax = min(self.O), max(self.O)

    # ---- local model (Z/q x Z) + F
    def loc(self, ch, p):
        q, d = self.q, self.d
        if ch in 'tT':
            mp = self.tau if ch == 't' else self.taui
            return mp.get(p, p)
        if p[0] == 'f':
            return p
        _, j, a = p
        if ch == 'x':
            return ('w', j, a + 1)
        if ch == 'X':
            return ('w', j, a - 1)
        if ch == 'z':
            return ('w', (j + 1) % q, a - d)
        if ch == 'Z':
            return ('w', (j - 1) % q, a + d)
        raise ValueError(ch)

    def locword(self, u, p):
        for ch in u:
            p = self.loc(ch, p)
        return p

    # ---- finite model at block length s
    def finite(self, s):
        q, d, f = self.q, self.d, self.f
        n = q * s
        Nn = n + f
        K = s - d
        idx = {}
        for i, pt in enumerate(self.supp):
            idx[pt] = ((pt[1] * s + pt[2]) % n) if pt[0] == 'w' else n + pt[1]
        if len(set(idx.values())) != len(idx):
            return None
        t = list(range(Nn))
        for pt, im in self.tau.items():
            t[idx[pt]] = idx[im]
        ti = [0] * Nn
        for i, a in enumerate(t):
            ti[a] = i
        X = [(i + 1) % n for i in range(n)] + list(range(n, Nn))
        Xi = [(i - 1) % n for i in range(n)] + list(range(n, Nn))
        Zz = [(i + K) % n for i in range(n)] + list(range(n, Nn))
        Zi = [(i - K) % n for i in range(n)] + list(range(n, Nn))
        return {'x': X, 'X': Xi, 'z': Zz, 'Z': Zi, 't': t, 'T': ti}

    def ev(self, u, s, gens=None):
        g = gens or self.finite(s)
        Nn = len(g['x'])
        res = list(range(Nn))
        for ch in u:
            h = g[ch]
            res = [h[a] for a in res]
        return res

    def kills_direct(self, W, s):
        r = self.ev(W, s)
        return r == list(range(len(r)))

    # ---- Lemma L
    def kills_all(self, W):
        """True iff W acts trivially for every s >= w + 2R + 1 (Lemma L: local check on N)"""
        zs, e = sums(W, self.d)
        if zs != 0 or e != 0:
            return False
        R = prefR(W, self.d)
        for p in self.near(R):
            if self.locword(W, p) != p:
                return False
        return True

    def near(self, R):
        pts = [('w', j, a) for j in range(self.q) for a in range(self.omin - R, self.omax + R + 1)]
        return pts + [('f', i) for i in range(self.f)]

    def lemmaL_cycles(self, u):
        """exact cycle type of u for all s >= w + 2R + 1: list of (c, delta) meaning length c*s + delta; and s0"""
        zs, E = sums(u, self.d)
        assert zs == 0 and E in (1, -1), (u, zs, E)
        R = prefR(u, self.d)
        s0 = self.w + 2 * R + 1
        N = self.near(R)
        Nset = set(N)
        nxt = {}
        for p in N:
            im = self.locword(u, p)
            if im in Nset:
                nxt[p] = im
            else:
                _, j, a = im
                if E == 1:
                    assert a == self.omax + R + 1, (u, p, im)
                    nxt[p] = ('r', j)
                else:
                    assert a == self.omin - R - 1, (u, p, im)
                    nxt[p] = ('r', (j - 1) % self.q)
        for j in range(self.q):
            nxt[('r', j)] = ('w', (j + 1) % self.q, self.omin - R) if E == 1 else ('w', j, self.omax + R)
        # permutation check
        assert len(set(nxt.values())) == len(nxt), 'not a permutation'
        seen = set()
        cyc = []
        Lc = -(self.w + 2 * R)      # run length L = s - w - 2R
        for p in nxt:
            if p in seen:
                continue
            nr = nn = 0
            c = p
            while c not in seen:
                seen.add(c)
                if c[0] == 'r':
                    nr += 1
                else:
                    nn += 1
                c = nxt[c]
            cyc.append((nr, nn + nr * Lc))       # length = nr*s + (nn - nr*(w+2R))
        return sorted(cyc), s0


def ctype(p):
    seen = [False] * len(p)
    c = []
    for i in range(len(p)):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            c.append(l)
    return tuple(sorted(c))


def eval_cyc(cyc, s):
    return tuple(sorted(c * s + dl for c, dl in cyc))


def sep_from(cu, cv, s0):
    """least s1 >= s0 such that the affine cycle types differ for every s >= s1 (None if equal as polynomials)"""
    if sorted(cu) == sorted(cv):
        return None
    B = 2 * max([abs(dl) for c, dl in cu + cv] + [1]) + 1
    last_eq = None
    for s in range(s0, max(B, s0) + 1):
        if eval_cyc(cu, s) == eval_cyc(cv, s):
            last_eq = s
    return s0 if last_eq is None else last_eq + 1


# ------------------------------------------------------------------ shapes
SHAPES = {
    # index in round38 classification: (canonical relator in shape frame as a function of K, substitution c)
    0: (lambda K: 'x' * K + 'YXYxy' + 'X' * (K - 1) + 'yy', -1),
    1: (lambda K: 'x' * K + 'YXyXY' + 'X' * (K - 1) + 'yy', 1),
    8: (lambda K: 'x' * K + 'Yxyyy' + 'XY' + 'X' * K + 'YY', 0),
    15: (lambda K: 'x' * K + 'YxYYXyyyy' + 'X' * K + 'YY', 0),
    # shape 2: exponent sums (1 - K, -1); K-dependent frame y = x^(1-K) t (= x z^-1 t in tokens)
    2: (lambda K: 'x' * K + 'Y' + 'X' * (K - 1) + 'y' + 'X' + 'YY' + 'X' * (K - 1) + 'y', lambda K: 1 - K),
    4: (lambda K: 'x' * K + 'YXyyyxY' + 'X' * K + 'YY', 0),
}


def load_cases(shape_index):
    """cases of the given shape from the round38 classification, as (K, W, u, v) in the canonical shape frame"""
    import importlib.util
    spec = importlib.util.spec_from_file_location('r38c', os.path.join(HERE, 'round38_uniform_classify.py'))
    argv = sys.argv
    sys.argv = [argv[0]]
    src = open(os.path.join(HERE, 'round38_uniform_classify.py')).read().replace('\nmain()\n', '\n')
    g = {'__file__': os.path.join(HERE, 'round38_uniform_classify.py'), '__name__': 'r38c'}
    exec(compile(src, 'round38_uniform_classify.py', 'exec'), g)
    sys.argv = argv
    fam = defaultdict(list)
    for k, d in g['cases'].items():
        sh, K, pr, fi = g['pair_template'](d)
        d['K'] = K
        d['fi'] = fi
        fam[sh].append(d)
    rows = sorted(fam.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    sh, lst = rows[shape_index]
    out = []
    for d in lst:
        f = g['SIGNED'][d['fi']]
        out.append((d['K'], g['cred'](f(d['W'])), g['cred'](f(d['u'])), g['cred'](f(d['v'])), sorted(d['cand'])))
    return sh, out


def frame_words(shape_index):
    """K-free token words: relator and partner templates; list of cases as pairs of template names"""
    sh, cs = load_cases(shape_index)
    relf, c = SHAPES[shape_index]
    rel_tok = {}
    temps = {}
    cases = []
    bad = 0
    for K, W, u, v, cand in cs:
        # check W is a rotation/inverse of the canonical relator at this K (same group)
        Wc = relf(K)
        ok = any(cred(ww) == cred(Wc[i:] + Wc[:i]) for ww in (W, winv(W)) for i in range(len(Wc)))
        if not ok:
            bad += 1
            continue
        cK = c(K) if callable(c) else c
        Wt = tokenize(subst(Wc, cK), K)
        rel_tok.setdefault(Wt, 0)
        rel_tok[Wt] += 1
        names = []
        for p in (u, v):
            pt = tokenize(subst(p, cK), K)
            # canonical over rotation (cuts before t) and inversion
            cands = []
            for ww in (pt, winv(pt)):
                cuts = [i for i, ch in enumerate(ww) if ch in 'tT']
                cands += [ww[i:] + ww[:i] for i in cuts]
            key = min(cands)
            temps.setdefault(key, set()).add(K)
            names.append(key)
        cases.append((K, names[0], names[1], cand))
    return sh, rel_tok, temps, cases, bad


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'selftest'
    if cmd == 'words':
        si = int(sys.argv[2])
        sh, rel_tok, temps, cases, bad = frame_words(si)
        print('# shape %d: %s; relator token words %s; cases %d (bad frame %d); partner templates %d' %
              (si, sh, rel_tok, len(cases), bad, len(temps)))
        for t, Ks in sorted(temps.items(), key=lambda kv: (len(kv[0]), kv[0])):
            zs, e = sums(t, 0)
            print('TEMPLATE %-60s K=%s zsum=%d e=%d' % (t, ','.join(map(str, sorted(Ks))), zs, e))
        return
    if cmd == 'selftest':
        selftest()
        return
    if cmd == 'search':
        si = int(sys.argv[2])
        q, d, f = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
        O = [int(a) for a in sys.argv[6].split(',')]
        search(si, q, d, f, O, sys.argv[7:])
        return


def search(si, q, d, f, O, extra):
    sh, rel_tok, temps, cases, bad = frame_words(si)
    W = list(rel_tok)[0]
    assert len(rel_tok) == 1, rel_tok
    W = best_rotation(W, d)
    names = sorted(t for t in temps if sums(t, d) == (0, 1) or sums(t, d) == (0, -1))
    skipped = [t for t in temps if t not in names]
    tw = {t: best_rotation(t, d) for t in names}
    Rmax = max([prefR(W, d)] + [prefR(tw[t], d) for t in names])
    w = max(O) - min(O) + 1
    s1 = w + 2 * Rmax + 1
    s2 = s1 + 1
    if extra:
        s1, s2 = int(extra[0]), int(extra[1])
    inp = '%d %d %d %d %d\n%d %s\nREL %s\n%d\n' % (q, d, f, s1, s2, len(O), ' '.join(map(str, O)), W, len(names))
    inp += ''.join('P%d %s\n' % (i, tw[t]) for i, t in enumerate(names))
    exe = os.path.join('/tmp/claude-0/s/481689775154/scratchpad/uniform38', 'msearch38')
    out = subprocess.run([exe], input=inp, capture_output=True, text=True).stdout
    sols = [list(map(int, l.split()[1:])) for l in out.splitlines() if l.startswith('SOL')]
    print('# shape %d q=%d d=%d f=%d O=%s: relator %s (R=%d), %d partner templates (%d skipped: zsum != 0 or |e| != 1), '
          'search at s=%d,%d: %d solutions' % (si, q, d, f, O, W, prefR(W, d), len(names), len(skipped), s1, s2, len(sols)))
    pairs = Counter((min(a, b), max(a, b)) for K, a, b, c in cases if a in tw and b in tw)
    results = []
    for tau in sols:
        M = Model(q, d, O, f, tau)
        if not M.kills_all(W):
            continue
        cl = {}
        for t in names:
            cyc, s0 = M.lemmaL_cycles(tw[t])
            cl[t] = (cyc, s0)
        sep = {}
        for (a, b), n in pairs.items():
            r = sep_from(cl[a][0], cl[b][0], max(cl[a][1], cl[b][1]))
            if r is not None:
                sep[(a, b)] = r
        results.append((tau, sep))
    results.sort(key=lambda r: -len(r[1]))
    tot = sum(pairs.values())
    print('# observed pair templates: %d (cases %d)' % (len(pairs), tot))
    for tau, sep in results[:5]:
        print('MODEL tau=%s separates %d pair templates (%d cases)' % (tau, len(sep), sum(pairs[p] for p in sep)))
    # greedy cover
    chosen = []
    covered = set()
    while True:
        best = max(results, key=lambda r: len(set(r[1]) - covered), default=None)
        if best is None or not (set(best[1]) - covered):
            break
        chosen.append(best)
        covered |= set(best[1])
    print('# greedy cover: %d models cover %d / %d pair templates (%d / %d cases)' %
          (len(chosen), len(covered), len(pairs), sum(pairs[p] for p in covered), tot))
    for tau, sep in chosen:
        print('COVER tau=%s new=%d' % (tau, len(sep)))
    json.dump({'shape': si, 'q': q, 'd': d, 'f': f, 'O': O, 'W': W, 'models': [c[0] for c in chosen],
               'uncovered': [list(p) for p in pairs if p not in covered]},
              open('/tmp/claude-0/s/481689775154/scratchpad/uniform38/cover_%d_%d_%d_%d_%s.json' % (si, q, d, f, '_'.join(map(str, O))), 'w'))


def selftest():
    """symbolic Lemma L cycle types against direct evaluation (W2_k models of Round 37: B and A)"""
    # Model B (Round 37): n = 4k, y = (0,k)(2k,3k)(k+1,2k+1,3k+1): q = 4, d = 0, O = {0, 1}
    supp = [(j, o) for j in range(4) for o in (0, 1)]
    cyc = {(0, 0): (1, 0), (1, 0): (0, 0), (2, 0): (3, 0), (3, 0): (2, 0), (1, 1): (2, 1), (2, 1): (3, 1), (3, 1): (1, 1),
           (0, 1): (0, 1)}
    tau = [supp.index(cyc[p]) for p in supp]
    MB = Model(4, 0, [0, 1], 0, tau, 'B')
    W2 = 'ztXTTTxtZtt'      # W2_k = x^k y x^-1 y^-3 x y x^-k y^2 with t = y
    assert MB.kills_all(W2)
    words = {'Tp': 'zxtZt', 'Tm': 'zxTZT', 'Q': 'ztXTXtttxTZT', 'Qp': 'zTXtXTTTxtZt'}
    for m, e in [(2, 1), (-5, 1), (-8, 1), (5, 1), (-2, -1)]:
        words['P%d%s' % (m, 'p' if e > 0 else 'm')] = 'z' + ('t' if e > 0 else 'T') + 'X' + ('t' * m if m > 0 else 'T' * (-m)) + 'Z' + ('t' if e > 0 else 'T')
    bad = 0
    for nm, u in words.items():
        u = best_rotation(u, 0)
        cy, s0 = MB.lemmaL_cycles(u)
        for s in range(s0, s0 + 25):
            if eval_cyc(cy, s) != ctype(MB.ev(u, s)):
                bad += 1
    # Model A: n = k-1 (q = 1, d = -1), points a, b; y = (0, 2, 1, a, b)
    suppA = [('w', 0, 0), ('w', 0, 1), ('w', 0, 2), ('f', 0), ('f', 1)]
    imA = {('w', 0, 0): ('w', 0, 2), ('w', 0, 2): ('w', 0, 1), ('w', 0, 1): ('f', 0), ('f', 0): ('f', 1), ('f', 1): ('w', 0, 0)}
    MA = Model(1, -1, [0, 1, 2], 2, [suppA.index(imA[p]) for p in suppA], 'A')
    assert MA.kills_all(W2)
    for nm, u in words.items():
        u = best_rotation(u, -1)
        cy, s0 = MA.lemmaL_cycles(u)
        for s in range(s0, s0 + 25):
            if eval_cyc(cy, s) != ctype(MA.ev(u, s)):
                bad += 1
        print(nm, 'A:', cy, 's0=%d' % s0, ' B:', MB.lemmaL_cycles(best_rotation(u, 0))[0])
    print('selftest mismatches:', bad)


if __name__ == '__main__':
    main()
