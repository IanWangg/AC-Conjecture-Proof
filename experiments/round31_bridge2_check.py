#!/usr/bin/env python3
"""Round 31, track bridge2: independent checks (written separately from round31_bridge2_fl2.cpp and the GAP scripts).

1. Separation certificates: lines "SEP W u t n X_0..X_{n-1} Y_0..Y_{n-1}" (0-based images; letters act on points
   left to right, i -> X[i] for the letter x).  Checks that W(X, Y) = id and that u(X, Y) and t(X, Y) have different
   cycle types.  Then u is not conjugate to t^{+-1} in G_W = <x, y | W> (conjugate or inverse elements have equal
   cycle types), so the corresponding half of a family-length-2 chain does not exist (Lemma D(a)).
2. Verified chains: "CAND ... VERIFIED ... PATH1 s0 ... PATH2 ... AT2 a" lines of fl2.  Checks that every step of
   PATH1 (W_d frozen) and PATH2 (u frozen) is an elementary AC move s -> cyc(rot(s) rot(w)^{+-1}) up to rotation and
   inversion, that PATH1 joins t1 and u, that PATH2 joins W_d and alpha(t2) (alpha recomputed from the generator
   sequence), and recomputes h = F1 mu(alpha) F2^-1.
Usage: round31_bridge2_check.py sep FILE...  |  round31_bridge2_check.py chains FILE...
"""
import sys

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def canon(w):
    w = cred(w)
    if not w:
        return w
    cands = [w[i:] + w[:i] for i in range(len(w))]
    v = inv(w)
    cands += [v[i:] + v[:i] for i in range(len(v))]
    return min(cands)


def perm_eval(w, X, Y):
    n = len(X)
    Xi = [0] * n
    Yi = [0] * n
    for i in range(n):
        Xi[X[i]] = i
        Yi[Y[i]] = i
    P = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}
    out = []
    for i in range(n):
        p = i
        for c in w:
            p = P[c][p]
        out.append(p)
    return out


def cycle_type(p):
    n = len(p)
    seen = [False] * n
    t = []
    for i in range(n):
        if not seen[i]:
            c, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                c += 1
            t.append(c)
    return tuple(sorted(t))


def check_sep(files):
    ok = bad = 0
    for fn in files:
        for line in open(fn):
            f = line.split()
            if not f or f[0] != 'SEP':
                continue
            W, u, t, n = f[1], f[2], f[3], int(f[4])
            X = [int(v) for v in f[5:5 + n]]
            Y = [int(v) for v in f[5 + n:5 + 2 * n]]
            good = (len(Y) == n and sorted(X) == list(range(n)) and sorted(Y) == list(range(n))
                    and perm_eval(W, X, Y) == list(range(n))
                    and cycle_type(perm_eval(u, X, Y)) != cycle_type(perm_eval(t, X, Y)))
            ok += good
            bad += not good
            if not good:
                print('FAIL', line.strip()[:120])
    print(f'separation certificates: {ok} valid, {bad} invalid')
    return bad == 0


WS = {0: {'x': 'xy', 'X': 'YX'}, 1: {'x': 'xY', 'X': 'yX'}, 2: {'y': 'yx', 'Y': 'XY'}, 3: {'y': 'yX', 'Y': 'xY'},
      4: {'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'}, 5: {'x': 'X', 'X': 'x'}, 6: {'y': 'Y', 'Y': 'y'}}
MAT = {0: (1, 0, 1, 1), 1: (1, 0, -1, 1), 2: (1, 1, 0, 1), 3: (1, -1, 0, 1), 4: (0, 1, 1, 0), 5: (-1, 0, 0, 1), 6: (1, 0, 0, -1)}


def mm(p, q):
    return (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])


def minv(m):
    d = m[0] * m[3] - m[1] * m[2]
    return (d * m[3], -d * m[1], -d * m[2], d * m[0])


def pn(m):
    f = next(v for v in m if v != 0)
    return m if f > 0 else tuple(-v for v in m)


def apply(seq, w):
    for g in seq:
        w = red(''.join(WS[g].get(c, c) for c in w))
    return cred(w)


def is_move(s, s2, w):
    """s2 = cyc(rot(s) rot(w^e)) up to rotation/inversion?"""
    target = canon(s2)
    for we in (w, inv(w)):
        for i in range(len(s)):
            for j in range(len(we)):
                if canon(s[i:] + s[:i] + we[j:] + we[:j]) == target:
                    return True
    return False


def check_path(path, w, a, b):
    if canon(path[0]) != canon(a) and canon(path[0]) != canon(b):
        return False
    ends = {canon(path[0]), canon(path[-1])}
    if ends != {canon(a), canon(b)} and not (canon(a) == canon(b) and len(path) == 1):
        return False
    return all(is_move(path[k], path[k + 1], w) for k in range(len(path) - 1))


def check_chains(files):
    ok = bad = 0
    for fn in files:
        for line in open(fn):
            if 'VERIFIED' not in line or not line.startswith('CAND'):
                continue
            f = line.split()
            d = {}
            for key in ('Wd', 'u', 't1', 'F1', 'Wc', 't2', 'F2', 'muA', 'h'):
                d[key] = f[f.index(key) + 1]
            ia = f.index('alpha')
            iv = f.index('VERIFIED')
            seq = [int(v) for v in f[ia + 1:iv]]
            p1 = f[f.index('PATH1') + 1:f.index('PATH2')]
            p2 = f[f.index('PATH2') + 1:f.index('AT2')]
            at2 = apply(seq, d['t2'])
            A = (1, 0, 0, 1)
            for g in seq:
                A = mm(MAT[g], A)
            F1 = tuple(int(v) for v in d['F1'].split(','))
            F2 = tuple(int(v) for v in d['F2'].split(','))
            h = pn(mm(mm(F1, A), minv(F2)))
            good = (canon(apply(seq, d['Wc'])) == canon(d['u'])
                    and check_path(p1, d['Wd'], d['t1'], d['u'])
                    and check_path(p2, d['u'], d['Wd'], at2)
                    and ','.join(map(str, A)) == d['muA'] and ','.join(map(str, h)) == d['h'])
            ok += good
            bad += not good
            print(('OK  ' if good else 'FAIL') + f" Wd {d['Wd']} u {d['u']} h {d['h']} path lengths {len(p1) - 1}+{len(p2) - 1}")
    print(f'verified chains: {ok} re-checked, {bad} failed')
    return bad == 0


if __name__ == '__main__':
    mode, files = sys.argv[1], sys.argv[2:]
    good = check_sep(files) if mode == 'sep' else check_chains(files)
    sys.exit(0 if good else 1)
