#!/usr/bin/env python3
"""Round 33, track e977: bidirectional breadth-first search inside one frozen family Fam(H, [c]).
States are partner cyclic words p (up to rotation and inversion) with |p| <= LCAP; one step replaces p by
cyc(rot(p^{+-1}) * rot(H^{+-1})) (one AC move with H frozen, as in the r25orb engine).  Two partners found
connected are AC-equivalent with H frozen (so conjugate up to inversion in G_H) -- a positive certificate;
failure within the cap proves nothing.
Usage: python3 round33_e977_frozenbfs.py H LCAP p1 p2 [p3 ...]   (reports which inputs are connected)
"""
import sys
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round28_finiteness_bridgecheck import red, inv, cycred, canon

def neighbours(p, H):
    hs = [H[i:] + H[:i] for i in range(len(H))]
    Hi = inv(H)
    hs += [Hi[i:] + Hi[:i] for i in range(len(Hi))]
    out = set()
    for q in (p, inv(p)):
        for i in range(len(q)):
            r = q[i:] + q[:i]
            for h in hs:
                out.add(canon(cycred(r + h)))
    return out

def main():
    H = cycred(sys.argv[1]); L = int(sys.argv[2]); targets = [canon(cycred(w)) for w in sys.argv[3:]]
    comp = {}            # canon -> component label (index of the input it was reached from)
    frontier = {}
    for k, t in enumerate(targets):
        if t in comp:
            print('input', k, 'equals input', comp[t]); continue
        comp[t] = k; frontier[t] = k
    parent = list(range(len(targets)))
    def find(a):
        while parent[a] != a: a = parent[a]
        return a
    rounds = 0
    while frontier:
        rounds += 1
        nf = {}
        for p, k in frontier.items():
            for q in neighbours(p, H):
                if len(q) > L: continue
                if q in comp:
                    a, b = find(comp[q]), find(k)
                    if a != b:
                        parent[a] = b
                        print('round %d: inputs %s and %s connected (meeting partner length %d)' % (rounds, a, b, len(q)))
                    continue
                comp[q] = k; nf[q] = k
        frontier = nf
        print('round %d: %d states, frontier %d' % (rounds, len(comp), len(frontier)), flush=True)
        if len(comp) > 3000000: print('state budget hit'); break
    groups = {}
    for k in range(len(targets)): groups.setdefault(find(k), []).append(k)
    print('components of the inputs:', list(groups.values()))

if __name__ == '__main__':
    main()
