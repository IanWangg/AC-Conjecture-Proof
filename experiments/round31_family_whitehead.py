#!/usr/bin/env python3
"""Round 31, track `family`: are the one-relator groups G_w of the open Lemma D candidates isomorphic through
automorphisms of F_2?  Whitehead's algorithm for F_2: reduce each cyclic word w to minimal length with the
elementary automorphisms x -> xy, yx, xY, Yx and y -> yx, xy, yX, Xy (these and the signed permutations
generate Aut F_2, and Whitehead's theorem says a non-minimal cyclic word is shortened by one of them), then
list all minimal-length images (closure under the length-preserving moves and the 8 signed permutations,
cyclic words identified with their rotations and inverses).  Two words lie in the same Aut F_2 orbit iff these
minimal sets coincide; then G_w are isomorphic.  (Different orbits do not exclude an isomorphism.)

With arguments W:R:T it also tracks the automorphisms: for every minimal cyclic word c reached from w (by any path
of moves, up to a bound) it records the canonical cyclic forms of the images of r and t.  If two candidates reach a
common c with the same unordered pair {r-image, t-image}, an automorphism of F_2 carries (w; r, t) to (w'; r', t')
up to conjugation and inversion of each word, so the two Lemma D questions "t ~ r^{+-1} in G_w" are equivalent.

usage: python3 -B experiments/round31_family_whitehead.py W1 W2 ...      or      W1:R1:T1 W2:R2:T2 ...
"""
import sys

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inv(s):
    return ''.join(INV[c] for c in reversed(s))


def cred(s):
    out = []
    for c in s:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    s = ''.join(out)
    while len(s) >= 2 and s[0] == INV[s[-1]]:
        s = s[1:-1]
    return s


def canon(s):
    best = None
    for z in (s, inv(s)):
        for i in range(max(1, len(z))):
            r = z[i:] + z[:i]
            if best is None or r < best:
                best = r
    return best or ''


def apply(s, img):
    """img: images of x and y; X, Y map to inverses"""
    m = {'x': img[0], 'y': img[1], 'X': inv(img[0]), 'Y': inv(img[1])}
    return cred(''.join(m[c] for c in s))


ELEM = [('xy', 'y'), ('yx', 'y'), ('xY', 'y'), ('Yx', 'y'), ('x', 'yx'), ('x', 'xy'), ('x', 'yX'), ('x', 'Xy')]
PERM = [(a, b) for a in ('x', 'X') for b in ('y', 'Y')] + [(b, a) for a in ('x', 'X') for b in ('y', 'Y')]


def minimize(w):
    w = cred(w)
    while True:
        for e in ELEM:
            v = apply(w, e)
            if len(v) < len(w):
                w = v
                break
        else:
            return w


def minimal_set(w):
    w = minimize(w)
    L = len(w)
    seen = {canon(w)}
    todo = [canon(w)]
    while todo:
        s = todo.pop()
        for e in ELEM + PERM:
            v = apply(s, e)
            if len(v) == L:
                c = canon(v)
                if c not in seen:
                    seen.add(c)
                    todo.append(c)
            assert len(v) >= L, 'not minimal'
    return L, seen


def compose(a, b):
    """automorphism 'first a, then b': images of x, y under b(a(.)) -- a word u maps to apply(apply(u, a), b)"""
    return (apply(a[0], b), apply(a[1], b))


def tracked(w, r, t, maxpairs=64):
    aut = ('x', 'y')
    w = cred(w)
    while True:
        for e in ELEM:
            v = apply(w, e)
            if len(v) < len(w):
                w, aut = v, compose(aut, e)
                break
        else:
            break
    L = len(w)
    pairs = {}
    todo = [(w, aut)]
    while todo:
        s, a = todo.pop()
        c = canon(s)
        pr = frozenset((canon(apply(r, a)), canon(apply(t, a))))
        P = pairs.setdefault(c, {})
        if pr in P or len(P) >= maxpairs:
            continue
        P[pr] = a
        for e in ELEM + PERM:
            v = apply(s, e)
            if len(v) == L:
                todo.append((v, compose(a, e)))
    return pairs


args = sys.argv[1:]
if args and ':' in args[0]:
    data = []
    for a in args:
        w, r, t = a.split(':')
        P = tracked(w, r, t)
        data.append((w, P))
        print('w=%s: %d minimal words, %d (word, {r-image, t-image}) records' % (w, len(P), sum(len(v) for v in P.values())))
    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            Pi, Pj = data[i][1], data[j][1]
            common = [(c, pr) for c in Pi if c in Pj for pr in Pi[c] if pr in Pj[c]]
            print('%s -> %s : %s' % (data[i][0], data[j][0], 'SAME QUESTION (automorphism found)' if common else 'no match found'))
            if common:
                c, pr = min(common)
                ai, aj = Pi[c][pr], Pj[c][pr]
                print('   certificate: alpha=(x->%s, y->%s) maps w to %s; beta=(x->%s, y->%s) maps w\' to %s; both reduce to the'
                      ' cyclic word %s; images of {r,t} and {r\',t\'}: %s' % (ai[0], ai[1], canon(apply(data[i][0], ai)),
                      aj[0], aj[1], canon(apply(data[j][0], aj)), c, sorted(pr)))
    sys.exit(0)

res = []
for w in args:
    L, S = minimal_set(w)
    res.append((w, L, S))
    print('w=%s |w|=%d minimal length %d, %d minimal cyclic words, smallest %s' % (w, len(w), L, len(S), min(S)))
for i in range(len(res)):
    for j in range(i + 1, len(res)):
        same = res[i][2] == res[j][2]
        print('%s ~Aut %s : %s' % (res[i][0], res[j][0], 'YES' if same else 'no'))
