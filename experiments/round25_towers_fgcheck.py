#!/usr/bin/env python3
"""Round 25 (towers track): independent second implementation of the exact finite-group AC
distances computed by round25_towers_fgbfs.cpp (shares no code with it).

Group elements are tuples (2x2 matrices mod N, optionally modulo +-I, or permutations given as
images of 1..d), the group is enumerated by closure, and two breadth-first searches are run over all
pairs from the target (a,b):
  d  : research-e's 15 instructions (two inversions, swap, four multiplications u_i <- u_i u_j^{+-1},
       eight conjugations by a^{+-1}, b^{+-1});
  d* : the seven Nielsen instructions plus conjugation of one coordinate by an arbitrary element.
Usage:
  python3 round25_towers_fgcheck.py mat N proj a11 a12 a21 a22 b11 b12 b21 b22 < presentations.txt
  python3 round25_towers_fgcheck.py perm FILE < presentations.txt
Output: "CHECK name d d*" lines (inf if unreachable) and the two eccentricities.
"""
import sys
from collections import deque


def main():
    kind = sys.argv[1]
    if kind == 'mat':
        N = int(sys.argv[2]); proj = int(sys.argv[3])
        ga = tuple(int(v) % N for v in sys.argv[4:8]); gb = tuple(int(v) % N for v in sys.argv[8:12])

        def norm(m):
            if not proj:
                return m
            n2 = tuple((-v) % N for v in m)
            return min(m, n2)

        def mul(A, B):
            return norm(((A[0] * B[0] + A[1] * B[2]) % N, (A[0] * B[1] + A[1] * B[3]) % N,
                         (A[2] * B[0] + A[3] * B[2]) % N, (A[2] * B[1] + A[3] * B[3]) % N))
        one = norm((1, 0, 0, 1))
        ga, gb = norm(ga), norm(gb)
    else:
        txt = open(sys.argv[2]).read().replace('\\\n', '')
        vals = [int(t) - 1 for t in txt.split()]
        d = len(vals) // 2
        ga, gb = tuple(vals[:d]), tuple(vals[d:])

        def mul(A, B):  # first A then B
            return tuple(B[A[i]] for i in range(len(A)))
        one = tuple(range(d))
    # enumerate
    elems = [one]
    index = {one: 0}
    i = 0
    while i < len(elems):
        for g in (ga, gb):
            p = mul(elems[i], g)
            if p not in index:
                index[p] = len(elems)
                elems.append(p)
        i += 1
    G = len(elems)
    e = 0
    A, B = index[ga], index[gb]
    # multiplication by index (dictionary-based; products computed on demand with memo rows)
    memo = {}

    def m(i, j):
        k = i * G + j
        r = memo.get(k)
        if r is None:
            r = index[mul(elems[i], elems[j])]
            memo[k] = r
        return r
    inv = [0] * G
    for i in range(G):
        # inverse by powering: x^(order-1)
        x, prev = i, e
        while x != e:
            prev = x
            x = m(x, i)
        inv[i] = prev if i != e else e
    gens = [A, inv[A], B, inv[B]]
    conj = [[m(m(inv[g], u), g) for u in range(G)] for g in gens]
    # classes
    cls = [-1] * G
    members = []
    for u in range(G):
        if cls[u] < 0:
            c = len(members); cls[u] = c; members.append([u]); st = [u]
            while st:
                v = st.pop()
                for t in conj:
                    w = t[v]
                    if cls[w] < 0:
                        cls[w] = c; members[c].append(w); st.append(w)

    def bfs(arbitrary):
        dist = {(A, B): 0}
        q = deque([(A, B)])
        while q:
            u, v = q.popleft()
            dd = dist[(u, v)] + 1
            nb = [(inv[u], v), (u, inv[v]), (v, u), (m(u, v), v), (m(u, inv[v]), v), (u, m(v, u)), (u, m(v, inv[u]))]
            if arbitrary:
                nb += [(c, v) for c in members[cls[u]]] + [(u, c) for c in members[cls[v]]]
            else:
                nb += [(t[u], v) for t in conj] + [(u, t[v]) for t in conj]
            for s in nb:
                if s not in dist:
                    dist[s] = dd
                    q.append(s)
        return dist
    d1 = bfs(False)
    d2 = bfs(True)
    print('CHECKGROUP order', G, 'component', len(d1), len(d2), 'ecc', max(d1.values()), max(d2.values()))
    for line in sys.stdin:
        parts = line.split()
        if len(parts) != 3:
            continue
        name, w0, w1 = parts

        def img(w):
            cur = e
            for ch in w:
                cur = m(cur, gens['xXyY'.index(ch)])
            return cur
        s = (img(w0), img(w1))
        print('CHECK', name, d1.get(s, 'inf'), d2.get(s, 'inf'))


if __name__ == '__main__':
    main()
