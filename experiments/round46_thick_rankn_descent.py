#!/usr/bin/env python3
"""Round 46 (track thick): length-capped AC search in rank n (rank-n analogue of Conjecture M), for presentations
read from Heegaard diagrams of S^3 of genus n >= 3 (e.g. Ochiai's wave-free genus-4 diagram, J. Math. Soc. Japan 31
(1979) 687-691, external).

States: tuples of n cyclically reduced words over the letters a..(lower case; capitals are inverses).  Moves:
  * AC products r_j <- cyc(rot(r_j) * rot(r_k)^{+-1}) (j != k, all rotations);
  * Nielsen transvections g_i -> g_i g_j^{+-1}, g_i -> g_j^{+-1} g_i applied to all relators (cyclic reduction).
Only states of total length <= CAP are kept.  Best-first by total length; success = n single letters (then the
relators form a basis up to inversion, since the group is trivial).  The path of states is printed.

Usage: python3 -I -B round46_thick_rankn_descent.py "w1,w2,...,wn" CAP MAXEXP
"""
import heapq
import json
import sys


def inv_l(c):
    return c.lower() if c.isupper() else c.upper()


def red(w):
    out = []
    for c in w:
        if out and out[-1] == inv_l(c):
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def inv(w):
    return ''.join(inv_l(c) for c in reversed(w))


def split_conj(w):
    w = red(w)
    i = 0
    while len(w) - 2 * i >= 2 and w[i] == inv_l(w[len(w) - 1 - i]):
        i += 1
    return w[:i], w[i:len(w) - i]


def cyc(w):
    return split_conj(w)[1]


def ckey(w):
    c = []
    for v in (w, inv(w)):
        c += [v[i:] + v[:i] for i in range(len(v))]
    return min(c)


def apply(aut, w):
    return red(''.join(aut[c] for c in w))


def main():
    start = sys.argv[1].split(',')
    cap = int(sys.argv[2])
    maxexp = int(sys.argv[3])
    certp = sys.argv[4] if len(sys.argv) > 4 else None
    gens = sorted(set(c.lower() for w in start for c in w))
    n = len(start)
    s0 = tuple(cyc(w) for w in start)

    def key(s):
        return tuple(sorted(ckey(w) for w in s))
    # transvections
    trans = []
    for gi in gens:
        for gj in gens:
            if gi == gj:
                continue
            for e in (gj, gj.upper()):
                for side in ('R', 'L'):
                    img = {}
                    for g in gens:
                        img[g] = g
                    img[gi] = gi + e if side == 'R' else e + gi
                    full = {}
                    for g in gens:
                        full[g] = img[g]
                        full[g.upper()] = inv(img[g])
                    invimg = dict((g, g) for g in gens)
                    invimg[gi] = gi + inv_l(e) if side == 'R' else inv_l(e) + gi
                    finv = {}
                    for g in gens:
                        finv[g] = invimg[g]
                        finv[g.upper()] = inv(invimg[g])
                    trans.append((full, finv, f'{gi}->{img[gi]}'))
    seen = {key(s0): None}
    heap = [(sum(map(len, s0)), 0, s0)]
    parent = {key(s0): (None, None)}
    cnt = 0
    tie = 0
    found = None
    while heap and cnt < maxexp:
        L, _, s = heapq.heappop(heap)
        cnt += 1
        if L == n:
            found = s
            break
        nbrs = []
        for (full, finv, name) in trans:
            t = tuple(cyc(apply(full, w)) for w in s)
            nbrs.append((t, ('aut', name)))
        for j in range(n):
            for k in range(n):
                if j == k:
                    continue
                A, B0 = s[j], s[k]
                for eps in (1, -1):
                    B = B0 if eps == 1 else inv(B0)
                    for a in range(len(A)):
                        for b in range(len(B)):
                            w = cyc(A[a:] + A[:a] + B[b:] + B[:b])
                            if not w:
                                continue
                            t = list(s)
                            t[j] = w
                            nbrs.append((tuple(t), ('mul', j, k, eps, a, b)))
        for t, how in nbrs:
            if any(not w for w in t):
                continue
            Lt = sum(map(len, t))
            if Lt > cap:
                continue
            kt = key(t)
            if kt in seen:
                continue
            seen[kt] = True
            parent[kt] = (s, how)
            tie += 1
            heapq.heappush(heap, (Lt, tie, t))
    res = {'start': list(s0), 'cap': cap, 'expanded': cnt, 'states_seen': len(seen),
           'reached_single_letters': found is not None}
    if found is not None:
        path = []
        cur = found
        while True:
            p, how = parent[key(cur)]
            if p is None:
                break
            path.append((p, how, cur))
            cur = p
        path.reverse()
        res['path_lengths'] = [sum(map(len, s0))] + [sum(map(len, c)) for _, _, c in path]
        res['path'] = [[list(c), str(how)] for _, how, c in path]
    print(json.dumps(res, indent=1))


if __name__ == '__main__':
    main()
