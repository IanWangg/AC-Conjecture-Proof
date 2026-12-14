#!/usr/bin/env python3
"""Round 39, track collapse: shared library.

* Pool and shapes: the Round 38 classification (experiments/round38_uniform_classify.py) of the 3,022 pooled
  cross-family cases into relator shapes; the multi-K shapes (93) with their cases in the canonical shape frame.
* The K-uniform group H = <x, z | [x, z]> * <t>: a word of F2 = <x, y> whose x-runs are written x^(a + bK) is the image
  of a word of H under z -> x^K, t -> y.  An identity in H holds in F2 for every K (and conversely for all large K).
  Elements of H are syllable tuples: ('x', a, b) = x^a z^b, ('t', c) = t^c.
* Tokenisation of a cyclic F2 word at a given K into a cyclic H word (template), with the classification's
  convention: an x-run of length |L| >= max(2, K - 1) is K-related, L = m K + r with m = round(L / K) != 0.
"""
import os, sys, itertools
from collections import defaultdict
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


# ---------------------------------------------------------------- F2 words (strings over x X y Y)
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


def ckey(w):
    """canonical key of a cyclic word up to rotation and inversion"""
    w = cred(w)
    if not w:
        return ''
    best = None
    for v in (w, winv(w)):
        vv = v + v
        n = len(v)
        m = min(vv[i:i + n] for i in range(n))
        if best is None or m < best:
            best = m
    return best


def cyc_strip(w):
    """w reduced -> (e, w0) with w = e w0 e^-1 and w0 cyclically reduced"""
    w = red(w)
    i = 0
    n = len(w)
    while n - 2 * i > 1 and w[i] == INV[w[n - 1 - i]]:
        i += 1
    return w[:i], w[i:n - i]


# ---------------------------------------------------------------- the group H = Z^2 * Z
def hnorm(syl):
    """reduce a list of syllables (merging, dropping trivial ones)"""
    out = []
    for s in syl:
        if s[0] == 'x':
            if s[1] == 0 and s[2] == 0:
                continue
        elif s[1] == 0:
            continue
        if out and out[-1][0] == s[0]:
            p = out.pop()
            if s[0] == 'x':
                m = ('x', p[1] + s[1], p[2] + s[2])
                if m[1] or m[2]:
                    out.append(m)
            else:
                m = ('t', p[1] + s[1])
                if m[1]:
                    out.append(m)
        else:
            out.append(tuple(s))
    return out


def hmul(*ws):
    r = []
    for w in ws:
        r = hnorm(r + list(w))
    return r


def hinv(w):
    return [('x', -s[1], -s[2]) if s[0] == 'x' else ('t', -s[1]) for s in reversed(w)]


def hcyc(w):
    """cyclic reduction: (e, w0) with w = e w0 e^-1, w0 cyclically reduced (first and last syllable of different type)"""
    w = hnorm(w)
    e = []
    while len(w) >= 2 and w[0][0] == w[-1][0]:
        a, b = w[0], w[-1]
        if a[0] == 'x':
            m = ('x', a[1] + b[1], a[2] + b[2])
            # w = a .. b = a (..) b ; conjugate by a: a^-1 w a = (..) b a
            e.append(a)
            w = hnorm(w[1:-1] + ([m] if (m[1] or m[2]) else []))
        else:
            m = ('t', a[1] + b[1])
            e.append(a)
            w = hnorm(w[1:-1] + ([m] if m[1] else []))
    return e, w


def hkey(w):
    """canonical key of a cyclic H word up to rotation (at syllable boundaries; cyclically reduced words have an even
    number of syllables, alternating) and inversion"""
    _, w = hcyc(w)
    if not w:
        return ()
    best = None
    for v in (w, hinv(w)):
        v = [tuple(s) for s in v]
        _, v = hcyc(v)
        n = len(v)
        for i in range(n):
            r = tuple(v[i:] + v[:i])
            if best is None or r < best:
                best = r
    return best


def hfmt(w):
    """compact token string: x^a z^b -> 'z'*b + 'x'*a (capitals for negative), t^c -> 't'*c"""
    out = []
    for s in w:
        if s[0] == 'x':
            a, b = s[1], s[2]
            out.append(('z' * b if b > 0 else 'Z' * (-b)) + ('x' * a if a > 0 else 'X' * (-a)))
        else:
            c = s[1]
            out.append('t' * c if c > 0 else 'T' * (-c))
    return ''.join(out)


def hparse(tok):
    """token string over x X z Z t T -> H word"""
    syl = []
    for ch in tok:
        if ch in 'xX':
            syl.append(('x', 1 if ch == 'x' else -1, 0))
        elif ch in 'zZ':
            syl.append(('x', 0, 1 if ch == 'z' else -1))
        else:
            syl.append(('t', 1 if ch == 't' else -1))
    return hnorm(syl)


def hinst(w, K):
    """instantiate an H word at K: string over x X y Y"""
    out = []
    for s in w:
        if s[0] == 'x':
            L = s[1] + s[2] * K
            out.append('x' * L if L > 0 else 'X' * (-L))
        else:
            out.append('y' * s[1] if s[1] > 0 else 'Y' * (-s[1]))
    return ''.join(out)


def runs_cyc(w):
    """syllables (g, e) of a cyclically reduced word rotated to start with a y-letter (x-runs whole)"""
    w = cred(w)
    if 'y' not in w and 'Y' not in w:
        return [('x', len(w) if w[:1] == 'x' else -len(w))] if w else []
    i = min(j for j, ch in enumerate(w) if ch in 'yY')
    # rotate back so that no x-run is cut: start right after the last x-run ending before position i
    w = w[i:] + w[:i]
    # w starts with y; its last letters may be x (the x-run before the first y) -> whole
    r = []
    for ch in w:
        g = ch.lower()
        e = 1 if ch == g else -1
        if r and r[-1][0] == g:
            r[-1][1] += e
        else:
            r.append([g, e])
    return [(g, e) for g, e in r if e != 0]


def kround(L, K):
    """K-related split of an x-run length L: m = round(L/K) (ties towards 0)"""
    q = Fraction(L, K)
    m = int(q)  # towards 0
    fr = q - m
    if fr > Fraction(1, 2):
        m += 1
    elif fr < -Fraction(1, 2):
        m -= 1
    return m


def tokenize_cyc(w, K, zsum=None):
    """cyclic F2 word at K -> cyclic H word (list of syllables).  Runs with |L| >= max(2, K-1) are K-related (the
    classification's convention: L = mK + r, m = round(L/K) != 0), others literal.  If zsum is given and the z-exponent
    sum differs from it, the split (each m within +-1 of the default, literal runs allowed to become K-related) with
    the required z-sum minimising sum |r| is used instead (when there is one)."""
    rs = runs_cyc(w)
    ms = []
    for g, e in rs:
        if g == 'y':
            ms.append(None)
        elif abs(e) >= max(2, K - 1) and K >= 2:
            m = kround(e, K)
            if m == 0:
                m = 1 if e > 0 else -1
            ms.append(m)
        else:
            ms.append(0)
    if zsum is not None and sum(m for m in ms if m is not None) != zsum:
        xi = [k for k, m in enumerate(ms) if m is not None]
        best = None
        if len(xi) <= 12:
            for delta in itertools.product((-1, 0, 1), repeat=len(xi)):
                mm = ms[:]
                for k, dl in zip(xi, delta):
                    mm[k] += dl
                if sum(mm[k] for k in xi) != zsum:
                    continue
                cost = sum(abs(rs[k][1] - mm[k] * K) for k in xi)
                if best is None or cost < best[0]:
                    best = (cost, mm)
        if best is not None:
            ms = best[1]
    syl = []
    for (g, e), m in zip(rs, ms):
        if g == 'y':
            syl.append(('t', e))
        else:
            syl.append(('x', e - m * K, m))
    return hnorm(syl)


def partner_zsum(W_h, w, K):
    """the z-sum a K-uniform partner family through w (at K) must have: with W of exponent sums (a0 + a1 K, b) and w of
    y-sum ey, det = (a0 + a1 K) ey - b (e0 + e1 K) = +-1 for all K forces e1 = a1 ey / b (None if b = 0 or not integral)"""
    a1 = sum(s[2] for s in W_h if s[0] == 'x')
    b = sum(s[1] for s in W_h if s[0] == 't')
    ey = sum(1 if c == 'y' else -1 if c == 'Y' else 0 for c in w)
    if b == 0 or (a1 * ey) % b:
        return None
    return a1 * ey // b


# ---------------------------------------------------------------- shapes
def shape_word(sh, K):
    out = []
    for tok in sh.split():
        g, e = tok[0], tok[1:]
        if e == '+K':
            n = K
        elif e == '-K':
            n = -K
        elif e == '+K-1':
            n = K - 1
        elif e == '-K-1':
            n = -(K - 1)
        else:
            n = int(e)
        out.append(g * n if n > 0 else g.upper() * (-n))
    return ''.join(out)


def shape_H(sh):
    """the relator of a shape as an H word (x^K -> z, x^(K-1) -> z x^-1)"""
    syl = []
    for tok in sh.split():
        g, e = tok[0], tok[1:]
        if g == 'y':
            syl.append(('t', int(e)))
            continue
        if e == '+K':
            syl.append(('x', 0, 1))
        elif e == '-K':
            syl.append(('x', 0, -1))
        elif e == '+K-1':
            syl.append(('x', -1, 1))
        elif e == '-K-1':
            syl.append(('x', 1, -1))
        else:
            syl.append(('x', int(e), 0))
    return hnorm(syl)


_CL = None


def load_classification():
    """(globals of the classify module, rows) with rows = [(shape string, [case dicts])] sorted as in Round 38"""
    global _CL
    if _CL is not None:
        return _CL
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
        d['pair'] = pr
        fam[sh].append(d)
    rows = sorted(fam.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    _CL = (g, rows)
    return _CL


def shapes(multi_only=True):
    """list of dicts: index, sh, Ks, cases [(K, W, u, v, cands, srcs)] in the canonical shape frame"""
    g, rows = load_classification()
    out = []
    for i, (sh, lst) in enumerate(rows):
        Ks = sorted(set(d['K'] for d in lst))
        if multi_only and len(Ks) < 2:
            continue
        cs = []
        for d in lst:
            f = g['SIGNED'][d['fi']]
            cs.append((d['K'], cred(f(d['W'])), cred(f(d['u'])), cred(f(d['v'])), sorted(d['cand']), sorted(d['src'])))
        out.append({'index': i, 'sh': sh, 'Ks': Ks, 'cases': cs})
    return out


def check_shape_word(sh, K, W):
    Wc = shape_word(sh, K)
    return ckey(W) == ckey(Wc)
