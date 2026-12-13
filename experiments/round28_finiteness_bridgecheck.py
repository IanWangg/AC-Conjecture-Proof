#!/usr/bin/env python3
"""Round 28, track finiteness: classify the states of an AC certificate as torus / non-torus.

Independent of the C++ engines and of round25_c4_chain2cert.py:
  * replays a coordinator-format certificate (ops inv / mul / conj / swap) with its own word
    arithmetic, checks final == target and target == h(start) for the stated automorphism h;
  * for every intermediate pair, classifies each relator by Whitehead's algorithm in F(x,y):
    greedy length reduction by the type-2 Whitehead automorphisms, then the full set of
    minimal-length cyclic words (BFS over length-preserving Whitehead moves and the 8 signed
    letter permutations, cyclic words taken up to rotation and inversion).  A relator is
      'prim'      if its minimal length is 1 (primitive element),
      'pow k'     if a minimal form is x^k, k >= 2 (proper power of a primitive),
      'T(p,q)'    if a minimal form is x^p y^q with 2 <= p < q coprime  (torus relator),
      'other L'   otherwise (L = minimal length).
    (Whitehead: two cyclic words are Aut-equivalent iff their minimal-form sets coincide, so the
    test 'x^p y^q is among the minimal forms' is exact.)
  * a state is 'torus' if one of its relators is prim/pow/torus, else 'NON-TORUS'.

Usage: python3 round28_finiteness_bridgecheck.py CERT.json [CERT2.json ...]
"""
import json
import re
import sys
from math import gcd

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def cycred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def subst(w, m):
    return red(''.join(m[c] for c in w))


def mk(xw, yw):
    return {'x': xw, 'X': inv(xw), 'y': yw, 'Y': inv(yw)}


WH = [mk('x', 'yx'), mk('x', 'yX'), mk('x', 'xy'), mk('x', 'Xy'),
      mk('xy', 'y'), mk('xY', 'y'), mk('yx', 'y'), mk('Yx', 'y')]
PERM = [mk(a, b) for a, b in [('x', 'y'), ('X', 'y'), ('x', 'Y'), ('X', 'Y'),
                              ('y', 'x'), ('Y', 'x'), ('y', 'X'), ('Y', 'X')]]


def canon(w):
    """cyclic word up to rotation and inversion"""
    if not w:
        return ''
    best = None
    for v in (w, inv(w)):
        for i in range(len(v)):
            r = v[i:] + v[:i]
            if best is None or r < best:
                best = r
    return best


def minimise(w):
    w = cycred(w)
    while True:
        best = w
        for m in WH:
            v = cycred(subst(w, m))
            if len(v) < len(best):
                best = v
        if len(best) == len(w):
            return w
        w = best


def minimal_set(w, cap=20000):
    w = minimise(w)
    L = len(w)
    start = canon(w)
    seen = {start}
    todo = [start]
    while todo:
        u = todo.pop()
        for m in WH + PERM:
            v = cycred(subst(u, m))
            if len(v) == L:
                c = canon(v)
                if c not in seen:
                    seen.add(c)
                    todo.append(c)
                    if len(seen) > cap:
                        return L, seen, True
    return L, seen, False


def classify(w):
    L, S, overflow = minimal_set(w)
    if L == 0:
        return 'trivial'
    if L == 1:
        return 'prim'
    for c in S:
        # all letters the same: power of a primitive
        if len(set(c)) == 1:
            return 'pow %d' % L
        # cyclic word x^(+-p) y^(+-q): exactly two maximal runs of one letter each,
        # on different generators
        runs = [len(m.group(0)) for m in re.finditer(r'(.)\1*', c)]
        letters = [m.group(1) for m in re.finditer(r'(.)\1*', c)]
        if len(runs) == 3 and letters[0] == letters[2]:
            runs = [runs[0] + runs[2], runs[1]]
            letters = letters[:2]
        if len(runs) == 2 and letters[0].lower() != letters[1].lower():
            p, q = runs
            if p >= 2 and q >= 2 and gcd(p, q) == 1:
                return 'T(%d,%d)' % (min(p, q), max(p, q))
            if min(p, q) == 1:
                return 'prim?'  # cannot happen at minimal length > 1
    return 'other %d%s' % (L, ' (overflow)' if overflow else '')


def apply_move(t, m):
    op = m['op']
    if op == 'inv':
        t[m['i']] = red(inv(t[m['i']]))
    elif op == 'mul':
        k, l = m['i'], m['j']
        o = t[l] if m.get('sign', 1) == 1 else inv(t[l])
        t[k] = red(t[k] + o) if m.get('side', 'R') == 'R' else red(o + t[k])
    elif op == 'conj':
        t[m['i']] = red(m['w'] + t[m['i']] + inv(m['w']))
    elif op == 'swap':
        k, l = m['i'], m['j']
        t[k], t[l] = t[l], t[k]
    else:
        raise ValueError('unsupported op ' + op)


def main():
    for fn in sys.argv[1:]:
        c = json.load(open(fn))
        t = [red(w) for w in c['start']]
        states = [tuple(t)]
        for m in c['moves']:
            apply_move(t, m)
            states.append(tuple(t))
        tgt = c['target']
        ok_final = (tgt == 'basis') or ([red(w) for w in tgt] == list(t))
        h = c.get('automorphism')
        ok_h = None
        if h:
            hm = mk(h['x'], h['y'])
            ok_h = [subst(w, hm) for w in c['start']] == [red(w) for w in tgt]
        print('CERT %s moves %d final==target %s target==h(start) %s matrix %s' % (
            fn, len(c['moves']), ok_final, ok_h, h.get('matrix') if h else None))
        cache = {}
        nontorus = 0
        types = {}
        segs = []
        prev = None
        for i, s in enumerate(states):
            cl = []
            for w in s:
                cw = canon(cycred(w))
                if cw not in cache:
                    cache[cw] = classify(w)
                cl.append(cache[cw])
            tor = any(x == 'prim' or x.startswith('pow') or x.startswith('T(') for x in cl)
            kind = 'torus' if tor else 'NON-TORUS'
            if not tor:
                nontorus += 1
            for x in cl:
                if x.startswith('T('):
                    types[x] = types.get(x, 0) + 1
            label = kind + ':' + ','.join(sorted(set(x for x in cl if x.startswith('T(') or x == 'prim' or x.startswith('pow')))) if tor else kind
            if label != prev:
                segs.append([label, i, i])
                prev = label
            else:
                segs[-1][2] = i
        print('  states %d, non-torus states %d, torus relator occurrences %s' % (
            len(states), nontorus, dict(sorted(types.items()))))
        for lab, a, b in segs:
            print('  states %4d..%4d  %s' % (a, b, lab))


if __name__ == '__main__':
    main()
