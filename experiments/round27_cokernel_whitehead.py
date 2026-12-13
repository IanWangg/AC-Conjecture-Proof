"""Round 27 / cokernel: classify census coordinates of AK(3) up to the full Aut(F2) (Whitehead).

The census (experiments/round27_cokernel_coord_census.py) lists the relators of AK(3)'s free
cyclic-AC component up to rotation, inversion and the 8 signed letter permutations only.  Two
relators in the same Aut(F2)-orbit have isomorphic one-relator cokernels, and (AK(3)'s class being
Aut-closed, Lean CokernelAutCert) give the same family of no-go theorems up to relabelling.  This
script computes, for every relator with a chosen Alexander-polynomial type, a canonical
representative of its Aut(F2)-orbit:

  1. Whitehead descent: apply the 8 type-2 Whitehead automorphisms of F2 modulo inner ones
     (b -> b a, b -> a^-1 b, for a in {x, X, y, Y} and b the other generator) while some of them
     shortens the cyclic word.  By Whitehead's peak-reduction theorem the result has minimal
     length in the Aut-orbit (external: Lyndon-Schupp, Combinatorial Group Theory, I.4).
  2. Level set: breadth-first search over the length-preserving type-2 moves from the minimal
     word, modulo rotation / inversion / signed letter permutations (canon of the census script).
     The orbit's minimal words form one connected level set (Whitehead), so the least canonical
     word in it is an invariant of the Aut-orbit.

Usage:
  python3 -B experiments/round27_cokernel_whitehead.py QUEUE.bin CAP [unit|deg1|all-small]
     unit      : relators with Alexander polynomial 1        (default)
     deg1      : relators with Alexander polynomial of degree 1
     all-small : every relator of length <= 13 (sanity check on the whole census)
  python3 -B experiments/round27_cokernel_whitehead.py --selftest
"""
import os
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round27_cokernel_coord_census import read_queue, canon, alexander, brown_fibered, ev  # noqa: E402

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def freered(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def cycred(w):
    w = freered(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def apply(phi, w):
    """phi: images of x and y (strings); returns the cyclically reduced image of w."""
    img = {'x': phi[0], 'y': phi[1], 'X': inv(phi[0]), 'Y': inv(phi[1])}
    return cycred(''.join(img[c] for c in w))


def whitehead_moves():
    mv = []
    for a in 'xXyY':
        A = INV[a]
        if a in 'xX':   # b = y
            mv.append(('x', 'y' + a))      # y -> y a
            mv.append(('x', A + 'y'))      # y -> a^-1 y
        else:           # b = x
            mv.append(('x' + a, 'y'))
            mv.append((A + 'x', 'y'))
    return mv


MOVES = whitehead_moves()


def minimize(w):
    w = cycred(w)
    while True:
        best = None
        for phi in MOVES:
            u = apply(phi, w)
            if len(u) < len(w) and (best is None or len(u) < len(best)):
                best = u
        if best is None:
            return w
        w = best


def orbit_rep(w, cache=None):
    m = canon(minimize(w))
    if cache is not None and m in cache:
        return cache[m]
    seen = {m}
    todo = [m]
    while todo:
        u = todo.pop()
        for phi in MOVES:
            v = apply(phi, u)
            if len(v) == len(u):
                cv = canon(v)
                if cv not in seen:
                    seen.add(cv)
                    todo.append(cv)
    rep = min(seen, key=lambda s: (len(s), s))
    if cache is not None:
        for s in seen:
            cache[s] = rep
    return rep


def selftest():
    # x^3 y^-4 and its images; the BG relator in two frames; a primitive element
    assert orbit_rep('xxxYYYY') == orbit_rep(apply(('xy', 'y'), 'xxxYYYY'))
    s0 = 'YXyXYxyxx'
    sBG = 'yXYxxyxYX'
    assert orbit_rep(s0) == orbit_rep(sBG)
    assert orbit_rep('xyxYXY') == orbit_rep(apply(('x', 'yX'), apply(('xy', 'y'), 'xyxYXY')))
    assert orbit_rep('xyxYXY') != orbit_rep('xxxYYYY')
    assert len(minimize(apply(('xyx', 'yx'), 'x'))) == 1
    print('selftest ok')


def main():
    if sys.argv[1:] == ['--selftest']:
        selftest()
        return
    selftest()
    path, cap = sys.argv[1], int(sys.argv[2])
    mode = sys.argv[3] if len(sys.argv) > 3 else 'unit'
    rel = set()
    for A, B in read_queue(path, cap):
        rel.add(canon(A))
        rel.add(canon(B))
    print('distinct relators (census canon): %d' % len(rel))
    if mode == 'unit':
        sel = [s for s in rel if alexander(s) == (1,)]
    elif mode == 'deg1':
        sel = [s for s in rel if len(alexander(s)) == 2]
    elif mode == 'all-small':
        sel = [s for s in rel if len(s) <= 13]
    else:
        raise SystemExit('unknown mode ' + mode)
    print('selected (%s): %d' % (mode, len(sel)))
    cache = {}
    classes = defaultdict(list)
    for s in sorted(sel, key=lambda w: (len(w), w)):
        classes[orbit_rep(s, cache)].append(s)
    print('Aut(F2)-orbits among them: %d' % len(classes))
    print('%-28s %5s %-8s %-28s %s' % ('minimal representative', 'count', 'fibered', 'Alexander', 'shortest census word'))
    for rep, mem in sorted(classes.items(), key=lambda kv: (len(kv[0]), kv[0])):
        D = alexander(rep)
        print('%-28s %5d %-8s %-28s %s' % (rep, len(mem), brown_fibered(rep),
                                            ' '.join('%+d' % c for c in D), mem[0]))


if __name__ == '__main__':
    main()
