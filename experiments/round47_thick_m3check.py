#!/usr/bin/env python3
"""Round 47 (track thick): independent check of the two-conjugate descent ("Theorem M3 to m = 18") claimed from
round47_thick_g3x.cpp --twostep.  Written for this round; shares no code with the C++ program.

Search space: triples of cyclically reduced words.  Moves:
  (W) a Whitehead automorphism (A, a) of F(x, y, z) applied to all three words, allowed only if the total cyclic length
      does not increase;
  (P) r_i <- cyc(rot(r_i) rot(r_j)^{+-1})                         (one cyclic conjugate of another relator),
  (Q) r_i <- cyc(rot(cyc(rot(r_i) rot(r_j)^{+-1})) rot(r_l)^{+-1})  (two; j, l != i, j = l allowed),
      both allowed only if the total length strictly decreases.
Best-first by total length, visited = triples up to the 48 signed permutations of the generators, rotation and
inversion of each word and order of the words.  Success = total length 3.  A path found is a descent in which no move
increases the length and every AC move strictly decreases it.

Usage: python3 -I -B round47_thick_m3check.py TRIPLES.txt [MAXNODES]   (lines "[name] w1,w2,w3")
"""
import heapq
import itertools
import sys

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y', 'z': 'Z', 'Z': 'z'}
LET = 'xXyYzZ'


def red(w):
    o = []
    for c in w:
        if o and o[-1] == INV[c]:
            o.pop()
        else:
            o.append(c)
    return ''.join(o)


def cyc(w):
    w = red(w)
    i, j = 0, len(w)
    while j - i >= 2 and w[i] == INV[w[j - 1]]:
        i += 1
        j -= 1
    return w[i:j]


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def rots(w):
    return [w[i:] + w[:i] for i in range(len(w))]


def whitehead_autos():
    """all Whitehead automorphisms (A, a) of the second kind, as images of x, y, z"""
    out = []
    for a in LET:
        others = [c for c in LET if c not in (a, INV[a])]
        for k in range(1, len(others) + 1):
            for S in itertools.combinations(others, k):
                A = set(S) | {a}
                img = []
                for g in 'xyz':
                    if g in (a, INV[a]):
                        img.append(g)
                        continue
                    G = INV[g]
                    if g in A and G in A:
                        img.append(red(INV[a] + g + a))
                    elif g in A:
                        img.append(red(g + a))
                    elif G in A:
                        img.append(red(INV[a] + g))
                    else:
                        img.append(g)
                out.append(tuple(img))
    return out


WH = whitehead_autos()


def apply(img, w):
    m = {'x': img[0], 'y': img[1], 'z': img[2]}
    for g in 'xyz':
        m[INV[g]] = inv(m[g])
    return cyc(''.join(m[c] for c in w))


SIGNED = []
for perm in itertools.permutations('xyz'):
    for sg in itertools.product((0, 1), repeat=3):
        mp = {}
        for g, h, s in zip('xyz', perm, sg):
            mp[g] = h if s == 0 else INV[h]
            mp[INV[g]] = INV[mp[g]]
        SIGNED.append(mp)


def ckey(w):
    return min(rots(w) + rots(inv(w))) if w else ''


def key(T):
    best = None
    for mp in SIGNED:
        k = tuple(sorted(ckey(''.join(mp[c] for c in w)) for w in T))
        if best is None or k < best:
            best = k
    return best


def moves(T):
    L = sum(map(len, T))
    for img in WH:
        N = tuple(apply(img, w) for w in T)
        if all(N) and sum(map(len, N)) <= L:
            yield N, 'W'
    for i in range(3):
        A = T[i]
        for j in range(3):
            if j == i:
                continue
            for B in (T[j], inv(T[j])):
                for a in rots(A):
                    for b in rots(B):
                        w = cyc(a + b)
                        if not w:
                            continue
                        if len(w) < len(A):
                            N = list(T)
                            N[i] = w
                            yield tuple(N), 'P'
                        for l in range(3):
                            if l == i:
                                continue
                            for C in (T[l], inv(T[l])):
                                if len(w) - len(C) >= len(A):
                                    continue
                                for a2 in rots(w):
                                    for c in rots(C):
                                        v = cyc(a2 + c)
                                        if v and len(v) < len(A):
                                            N = list(T)
                                            N[i] = v
                                            yield tuple(N), 'Q'


def descend(T0, maxnodes):
    T0 = tuple(cyc(w) for w in T0)
    seen = {key(T0)}
    heap = [(sum(map(len, T0)), 0, T0, [])]
    cnt = 1
    while heap and cnt < maxnodes:
        L, _, T, path = heapq.heappop(heap)
        if L == 3:
            return path, cnt
        for N, kind in moves(T):
            k = key(N)
            if k in seen:
                continue
            seen.add(k)
            cnt += 1
            heapq.heappush(heap, (sum(map(len, N)), cnt, N, path + [kind + ':' + ','.join(N)]))
    return None, cnt


def main():
    maxnodes = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    ok = tot = 0
    for line in open(sys.argv[1]):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        name, tr = ('-', line) if ' ' not in line else line.split(' ', 1)
        T = tr.split(',')
        path, n = descend(T, maxnodes)
        tot += 1
        ok += path is not None
        aq = sum(1 for p in path if p[0] in 'PQ') if path else 0
        print(name, tr, 'DESCENDS' if path else 'NOT_FOUND', 'nodes', n, 'ac_steps', aq,
              ' > '.join(p for p in path) if path else '', flush=True)
    print('triples', tot, 'descend', ok)


if __name__ == '__main__':
    main()
