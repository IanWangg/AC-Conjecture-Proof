#!/usr/bin/env python3
"""Round 40 `stable` (research/round-40-stable.md section 5): |Hom(G, A5)| for a "core" presentation printed by
round40_stable_lookahead.py --core 1, by direct enumeration (independent of the C++ A5 code round40_stable_a5.cpp).

G = < gens | U, W^2 >: gens comma-separated generator numbers, U and W ';'-separated words of dot-separated signed
generator numbers ('-' for none); an involution generator x of a core (its inv= list) is passed as a twisted root
'x' in W. Prints the number of homomorphisms G -> A5 and of transitive ones (on 5 points).

  python3 -B round40_stable_corecount.py 7,12,13 "12.7.-12.-13.7.13.-7.-13.-7.13.7" "-13.-13.7.13.-12;-13.12.13.7"
  -> count 1816 transitive 1680        (R107's floor core; C4's: 11,13,14 "13.-11.14.-13.-14.-11.13.11"
                                          "13.14.-13.-13.11;13.-11.-13.14" -> count 2056 transitive 1920)
"""
import sys, itertools
def perm_mul(p, q):  # first p then q
    return tuple(q[p[i]] for i in range(5))
def perm_inv(p):
    r = [0]*5
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
def parity(p):
    s = 0
    for i in range(5):
        for j in range(i+1, 5):
            if p[i] > p[j]: s ^= 1
    return s
A5 = [p for p in itertools.permutations(range(5)) if parity(p) == 0]
ID = tuple(range(5))
def parse(ws): return [[int(x) for x in w.split('.')] for w in ws.split(';')] if ws not in ('-', '') else []
gens = [int(x) for x in sys.argv[1].split(',')]
U = parse(sys.argv[2]); W = parse(sys.argv[3])
rels = U + [w + w for w in W]
cnt = 0; trans = 0
for imgs in itertools.product(A5, repeat=len(gens)):
    m = {}
    for g, p in zip(gens, imgs):
        m[g] = p; m[-g] = perm_inv(p)
    ok = True
    for r in rels:
        x = ID
        for y in r: x = perm_mul(x, m[y])
        if x != ID: ok = False; break
    if ok:
        cnt += 1
        # transitive?
        seen = {0}; st = [0]
        while st:
            i = st.pop()
            for g in gens:
                for j in (m[g][i], m[-g][i]):
                    if j not in seen: seen.add(j); st.append(j)
        trans += len(seen) == 5
print("count", cnt, "transitive", trans)
