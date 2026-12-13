#!/usr/bin/env python3
"""Round 31, track `family`: frozen-relator search for a family-length-1 bridge (Lemma D of
round-30-bridgelemma.md).  Given a cyclic word w and words r, t, explore the cyclic words s with
s ~ r^{+-1} in G_w = <x, y | w> that are reachable from r by the moves
    s  ->  cyclic reduction of  s' * w'      (s' a rotation of s, w' a rotation of w or of w^-1),
keeping |s| <= CAP; s is identified with its rotations and its inverse (canonical form).  Every visited s is
conjugate to r^{+-1} in G_w.  If t (or t^-1) is reached, the BFS parent chain gives an explicit chain of
AC moves (r, w) -> (t, w) with w fixed, i.e. a family-length-1 bridge.  If not reached, nothing is proved
(the search is bounded): it is a computed bound only.

usage: python3 -B experiments/round31_family_frozenbfs.py W R T CAP [MAXNODES]
"""
import sys
from collections import deque

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inv(s):
    return ''.join(INV[c] for c in reversed(s))


def freered(s):
    out = []
    for c in s:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def cycred(s):
    s = freered(s)
    i, j = 0, len(s)
    while j - i >= 2 and s[i] == INV[s[j - 1]]:
        i += 1
        j -= 1
    return s[i:j]


def canon(s):
    if not s:
        return s
    best = None
    for z in (s, inv(s)):
        for k in range(len(z)):
            c = z[k:] + z[:k]
            if best is None or c < best:
                best = c
    return best


def main():
    w, r, t = sys.argv[1], sys.argv[2], sys.argv[3]
    cap = int(sys.argv[4])
    maxnodes = int(sys.argv[5]) if len(sys.argv) > 5 else 3000000
    wrots = []
    for z in (w, inv(w)):
        for k in range(len(z)):
            wrots.append(z[k:] + z[:k])
    start, goal = canon(cycred(r)), canon(cycred(t))
    parent = {start: None}
    dq = deque([start])
    bylen = {}
    found = False
    while dq:
        s = dq.popleft()
        bylen[len(s)] = bylen.get(len(s), 0) + 1
        if s == goal:
            found = True
            break
        n = len(s)
        for k in range(n):
            sr = s[k:] + s[:k]
            for wr in wrots:
                # every product of a conjugate of s and a conjugate of w^{+-1} is realised by a rotation pair
                # whose whole cancellation happens at the junction sr|wr; so require that junction to cancel
                # at least (n + |w| - cap)/2 letters
                m = 0
                while m < n and m < len(wr) and sr[n - 1 - m] == INV[wr[m]]:
                    m += 1
                if n + len(wr) - 2 * m > cap:
                    continue
                u = cycred(sr + wr)
                if len(u) > cap or not u:
                    continue
                cu = canon(u)
                if cu not in parent:
                    parent[cu] = (s, k, wr)
                    dq.append(cu)
        if len(parent) > maxnodes:
            print(f"# node budget {maxnodes} reached")
            break
    print(f"# w={w} r={r} t={t} cap={cap}: visited {sum(bylen.values())}, stored {len(parent)}; "
          f"by length {sorted(bylen.items())}")
    if found:
        chain = []
        s = goal
        while parent[s] is not None:
            chain.append((s, parent[s]))
            s = parent[s][0]
        print(f"FOUND t ~ r^(+-1) in G_w: chain of {len(chain)} relator multiplications")
        for (s, (p, k, wr)) in reversed(chain):
            print(f"  {p} (rotate {k}) * {wr} -> {s}")
    else:
        print("NOT FOUND within the cap (no conclusion)")


if __name__ == '__main__':
    main()
