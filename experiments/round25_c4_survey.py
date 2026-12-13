#!/usr/bin/env python3
"""Round 25, track c4: survey of double-T(2,.) presentations with a finite hidden-reflection group.

A cyclic word r is of type T(2,n) (n odd >= 3) if r = theta(x^2 y^n)^{+-1} up to rotation for some
theta in Aut(F2).  Its hidden reflection (research-th02 Thm 1, Round 24 Prop. 5.3) is
rho_r = mu(theta) [[-1,0],[-n,1]] mu(theta)^-1, which lies in S^(r, s) for EVERY partner s.

For a pair (r, s) of T(2,.)-type words with det(ab r, ab s) = +-1 the group <rho_r, rho_s> is finite
iff tr(rho_r rho_s) in {1, -1} (trace formula, research-th02 Thm 4); it is then dihedral of order
12 or 6.  If moreover <x, y | r, s> is the trivial group, then S^(r, s) contains a dihedral group of
order 12 or 6, and if it has order 12 (or reaches 12 with -I) it is a maximal finite subgroup of
GL2(Z): every such class is a candidate of the C4 type (S^ = GL2(Z) iff one explicit image is
AC-equivalent to the class).

Steps:
  1. all T(2,n)-type cyclic words of length <= LMAX with their frames (BFS upward from the minimal
     level set of x^2 y^n, Whitehead maps and signed permutations, length-non-decreasing; complete
     by Whitehead peak reduction);
  2. all pairs with total length in [LMIN, LTOT], det = +-1 and finite hidden-reflection group;
  3. Aut-canonical keys via `r25orb --canon-stdin` (dedupe up to Aut and Sigma);
  4. triviality of the group by GAP coset enumeration over the trivial subgroup (a terminating
     enumeration with index 1 PROVES triviality; failures are reported as unknown).

Usage: python3 round25_c4_survey.py --engine ./r25orb --lmax 13 --lmin 15 --ltot 18 --out FILE
"""
import argparse
import json
import subprocess
import sys

INVL = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INVL[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INVL[w[-1]]:
        w = w[1:-1]
    return w


def inv(w):
    return ''.join(INVL[c] for c in reversed(w))


def canon_cyc(w):
    """least rotation of w or its inverse (letters ordered x < X < y < Y)"""
    order = {'x': 0, 'X': 1, 'y': 2, 'Y': 3}
    best = None
    for u in (w, inv(w)):
        for k in range(len(u)):
            r = u[k:] + u[:k]
            key = [order[c] for c in r]
            if best is None or key < best[0]:
                best = (key, r)
    return best[1]


WH = [  # Whitehead maps: images of x, y, and matrices (columns = images)
    ({'x': 'xy', 'X': 'YX', 'y': 'y', 'Y': 'Y'}, ((1, 0), (1, 1))),
    ({'x': 'xY', 'X': 'yX', 'y': 'y', 'Y': 'Y'}, ((1, 0), (-1, 1))),
    ({'x': 'x', 'X': 'X', 'y': 'yx', 'Y': 'XY'}, ((1, 1), (0, 1))),
    ({'x': 'x', 'X': 'X', 'y': 'yX', 'Y': 'xY'}, ((1, -1), (0, 1))),
    ({'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'}, ((0, 1), (1, 0))),
    ({'x': 'X', 'X': 'x', 'y': 'y', 'Y': 'Y'}, ((-1, 0), (0, 1))),
    ({'x': 'x', 'X': 'X', 'y': 'Y', 'Y': 'y'}, ((1, 0), (0, -1))),
]


def mmul(p, q):
    return ((p[0][0] * q[0][0] + p[0][1] * q[1][0], p[0][0] * q[0][1] + p[0][1] * q[1][1]),
            (p[1][0] * q[0][0] + p[1][1] * q[1][0], p[1][0] * q[0][1] + p[1][1] * q[1][1]))


def minv(m):
    d = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    return ((d * m[1][1], -d * m[0][1]), (-d * m[1][0], d * m[0][0]))


def ab(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))


def t2n_words(n, lmax):
    """dict canonical cyclic word -> frame matrix Theta (r = theta(x^2 y^n) up to rotation/inversion)"""
    base = 'xx' + 'y' * n
    start = canon_cyc(base)
    seen = {start: ((1, 0), (0, 1))}
    # canon_cyc may invert/rotate: frames act on cyclic words, inversion = composing with nothing
    # (rho is unchanged under r -> r^-1), so the frame of base applies.
    queue = [(base, ((1, 0), (0, 1)))]
    while queue:
        w, M = queue.pop()
        for img, G in WH:
            u = cred(''.join(img[c] for c in w))
            if len(u) > lmax or len(u) < len(w) and False:
                continue
            if len(u) < n + 2:
                raise RuntimeError('length below minimal: %s' % u)
            c = canon_cyc(u)
            if c in seen:
                continue
            seen[c] = mmul(G, M)
            queue.append((u, mmul(G, M)))
    return seen


def hidden(n, Theta):
    B = ((-1, 0), (-n, 1))
    return mmul(mmul(Theta, B), minv(Theta))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--engine', default='./r25orb')
    ap.add_argument('--lmax', type=int, default=13)
    ap.add_argument('--lmin', type=int, default=15)
    ap.add_argument('--ltot', type=int, default=18)
    ap.add_argument('--out', default='survey.jsonl')
    ap.add_argument('--gap', default='gap')
    ap.add_argument('--maxcosets', type=int, default=200000)
    a = ap.parse_args()
    words = {}
    for n in range(3, a.lmax - 1, 2):
        ws = t2n_words(n, a.lmax)
        for w, Th in ws.items():
            words.setdefault(w, (n, Th, hidden(n, Th)))
        print('T(2,%d): %d cyclic words of length <= %d' % (n, len(ws), a.lmax), file=sys.stderr)
    wl = sorted(words, key=lambda w: (len(w), w))
    print('total T(2,n)-type words:', len(wl), file=sys.stderr)
    pairs = []
    for i, r in enumerate(wl):
        nr, Tr, Rr = words[r]
        ar = ab(r)
        for s in wl[i + 1:]:
            L = len(r) + len(s)
            if L > a.ltot:
                break
            if L < a.lmin:
                continue
            as_ = ab(s)
            if abs(ar[0] * as_[1] - ar[1] * as_[0]) != 1:
                continue
            ns, Ts, Rs = words[s]
            P = mmul(Rr, Rs)
            tr = P[0][0] + P[1][1]
            if tr not in (1, -1):
                continue
            pairs.append((r, s, nr, ns, tr, Rr, Rs))
    print('pairs with det +-1 and finite hidden group:', len(pairs), file=sys.stderr)
    # Aut-canonical keys
    inp = ''.join('%s,%s\n' % (p[0], p[1]) for p in pairs)
    res = subprocess.run([a.engine, '--canon-stdin'], input=inp, capture_output=True, text=True).stdout.splitlines()
    assert len(res) == len(pairs)
    classes = {}
    for p, line in zip(pairs, res):
        f = line.split()
        key = (f[1], f[2])
        classes.setdefault(key, []).append(p)
    print('Aut-classes:', len(classes), file=sys.stderr)
    # GAP triviality
    keys = sorted(classes, key=lambda k: (len(k[0]) + len(k[1]), k))
    gap_in = ['F := FreeGroup("x","y");; x := F.1;; y := F.2;;']
    def gw(w):
        return '*'.join({'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}[c] for c in w)
    for k in keys:
        gap_in.append('G := F/[%s, %s];;' % (gw(k[0]), gw(k[1])))
        gap_in.append('r := CallFuncList(function() local t; t := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(G), RelatorsOfFpGroup(G), [] : max := %d, silent := true); if t = fail then return -1; fi; return Length(t[1]); end, []);;' % a.maxcosets)
        gap_in.append('Print("IDX ", r, "\\n");')
    gap_in.append('QUIT;')
    out = subprocess.run([a.gap, '-q', '-b'], input='\n'.join(gap_in) + '\n', capture_output=True, text=True).stdout
    idx = [int(l.split()[1]) for l in out.splitlines() if l.startswith('IDX ')]
    assert len(idx) == len(keys), (len(idx), len(keys), out[-2000:])
    with open(a.out, 'w') as f:
        for k, ix in zip(keys, idx):
            p = classes[k][0]
            rec = {'key': list(k), 'length': len(k[0]) + len(k[1]), 'example': [p[0], p[1]], 'types': [p[2], p[3]],
                   'trace': p[4], 'hidden': [p[5], p[6]], 'cosets_trivial_subgroup': ix,
                   'trivial_group': ix == 1, 'n_members': len(classes[k])}
            f.write(json.dumps(rec) + '\n')
    ntriv = sum(1 for ix in idx if ix == 1)
    print('classes with trivial group (coset enumeration index 1): %d; unknown/nontrivial: %d' % (ntriv, len(idx) - ntriv), file=sys.stderr)


if __name__ == '__main__':
    main()
