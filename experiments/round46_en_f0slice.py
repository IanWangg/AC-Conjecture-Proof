#!/usr/bin/env python3
"""Round 46, track en: the exact slice of the base torus family f0 = Fam(R_n, [W_E]) below a cap C, in the frame where R_n is
literally frozen (research/round-46-en.md, section 4).
E(n) = (R_n, W_E), R_n = x^n y x^(1-n) y, W_E = xyXYYYXYYYXyxyyy, P = 2n - 1.  nu = (x -> x, y -> x^(n-1) y) is an automorphism with
nu(R_n) = x^P y^2, and Gbar = <a, b | a^P, b^2> = Z/P * Z/2.  By Lemma K / Theorem T (Round 30) a cyclic word s is a member of f0
(i.e. {R_n, s} is reached from E(n) by moves with R_n frozen) iff the cyclic normal form of nu(s) in Gbar equals that of
nu(W_E)^(+-1) up to rotation, with the matching chi = 2 e_x - e_y.  Write s cyclically as prod_j y^(s_j) x^(d_j); the a-exponent
between consecutive b's is r_j = d_j + off(s_j, s_(j+1)) mod P, off(+,+) = n - 1, off(-,-) = 1 - n, off(+,-) = off(-,+) = 0.
A residue sequence reduces to the key K0 (11 residues) by deleting zeros and merging neighbours, so every member's sequence is
obtained from K0 by inverse "splits" e -> (u, 0, v), u + v = e.  The program enumerates all split sequences whose length lower
bound (N + min over cyclic sign patterns of sum dist(r_j - off), monotone under merges) is <= C, then all sign patterns and
exponents d_j with |s| <= C, and tests every candidate with an independent direct normal-form computation (nf_cyc).
Output: the slice (all members with |s| <= C, up to rotation and inversion), its length distribution, and the comparison with the
undirected frozen ball B(R_n; W_E; C) of experiments/round44_en_bball.cpp; the words outside the ball go to slice_n<n>_C<C>.txt
(in the current directory).
The split levels are processed one at a time (a split raises the number of residues by 2, so levels are disjoint); the runs
n = 9, 10, 11 of research/round-46-en.md section 4 used a variant that kept all levels in memory (same splits, bound and word
enumeration; both give 1,544 words at (n, C) = (9, 36) and 19,274 at (9, 40)).
usage: python3 -B round46_en_f0slice.py n C [BBALL]
"""
import sys, subprocess, time
from collections import Counter
n, C = int(sys.argv[1]), int(sys.argv[2])
bball = sys.argv[3] if len(sys.argv) > 3 else None
P = 2 * n - 1
WE = 'xyXYYYXYYYXyxyyy'
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def inv(s): return ''.join(INV[c] for c in reversed(s))
def canon(w):
    best = None
    for u in (w, inv(w)):
        for i in range(len(u)):
            r = u[i:] + u[:i]
            if best is None or r < best: best = r
    return best
# ---- independent check: cyclic normal form of nu(s) in Z/P * Z/2 and chi
def nf_cyc(s):
    img = {'x': [('a', 1)], 'X': [('a', -1)], 'y': [('a', n - 1), ('b', 1)], 'Y': [('b', 1), ('a', 1 - n)]}
    st = []
    for c in s:
        for g, e in img[c]:
            m = P if g == 'a' else 2
            if st and st[-1][0] == g:
                e2 = (st[-1][1] + e) % m; st.pop()
                if e2: st.append((g, e2))
            else:
                e %= m
                if e: st.append((g, e))
    while len(st) > 1 and st[0][0] == st[-1][0]:
        g = st[0][0]; m = P if g == 'a' else 2
        e = (st[0][1] + st[-1][1]) % m; st.pop(); st.pop(0)
        if e: st.insert(0, (g, e))
    return st
def residues(st):   # cyclic list of a-exponents between b's (0 where two b's are adjacent cannot occur in a reduced form)
    if not st: return ()
    i = 0
    while st[i][0] != 'b': i += 1
    st = st[i:] + st[:i]
    out = []
    for k in range(len(st)):
        if st[k][0] == 'b':
            nxt = st[(k + 1) % len(st)]
            out.append(nxt[1] if nxt[0] == 'a' else 0)
    return tuple(out)
def chi(s): return 2 * (s.count('x') - s.count('X')) - (s.count('y') - s.count('Y'))
def rotset(t): return {t[i:] + t[:i] for i in range(len(t))}
K0 = residues(nf_cyc(WE)); assert len(K0) == 11 and chi(WE) == -1
K0i = tuple((-e) % P for e in reversed(K0))
TGT = {r: -1 for r in rotset(K0)}
for r in rotset(K0i): TGT.setdefault(r, None); TGT[r] = 1 if TGT[r] is None else 0   # 0 = both (not expected)
def in_slice(s):
    r = residues(nf_cyc(s))
    return r in TGT and (TGT[r] == chi(s) or TGT[r] == 0)
# ---- costs
def dist(v): v %= P; return min(v, P - v)
OFF = {(1, 1): n - 1, (-1, -1): 1 - n, (1, -1): 0, (-1, 1): 0}
def dchoices(r, sg, sg2, budget):
    """all d with d = r - off (mod P), |d| <= budget, d != 0 if the signs differ"""
    base = (r - OFF[(sg, sg2)]) % P
    out = []
    for d in (base - 2 * P, base - P, base, base + P, base + 2 * P):
        if abs(d) <= budget and not (d == 0 and sg != sg2): out.append(d)
    return out
def lb(r):
    r %= P
    return min(dist(r - (n - 1)), dist(r + (n - 1)), dist(r) if r else P)
def cbound(rho):
    """c'(rho) = N + min over cyclic sign patterns of sum_j dist(r_j - off(s_j, s_{j+1})); monotone under merges
    (research/round-46-en.md section 4), a lower bound for the length of every word with residue sequence rho."""
    N = len(rho); best = None
    for s1 in (1, -1):
        dp = {s1: 0}
        for j in range(N - 1):
            nd = {}
            for s, c in dp.items():
                for t in (1, -1):
                    v = c + dist(rho[j] - OFF[(s, t)])
                    if v < nd.get(t, 10 ** 9): nd[t] = v
            dp = nd
        for s, c in dp.items():
            v = c + dist(rho[N - 1] - OFF[(s, s1)])
            if best is None or v < best: best = v
    return N + best
def canon_rot(t): return min(t[i:] + t[:i] for i in range(len(t)))
# ---- residue sequences reducing to K0 (splits), pruned by N + sum lb <= C
LB = [lb(r) for r in range(P)]
PAIRS = [sorted((LB[u] + LB[(e - u) % P], u) for u in range(P)) for e in range(P)]
# ---- words
found = set()
def words_for(rho):
    N = len(rho); budget0 = C - N
    lbs = [lb(e) for e in rho]
    suf = [0] * (N + 1)
    for j in range(N - 1, -1, -1): suf[j] = suf[j + 1] + lbs[j]
    res = []
    for s1 in (1, -1):
        sig = [s1] + [0] * (N - 1); ds = [0] * N
        def rec(j, used):
            if used + suf[j] > budget0: return
            if j == N - 1:
                for d in dchoices(rho[j], sig[j], s1, budget0 - used):
                    ds[j] = d; res.append((tuple(sig), tuple(ds)))
                return
            for s2 in (1, -1):
                for d in dchoices(rho[j], sig[j], s2, budget0 - used - suf[j + 1]):
                    sig[j + 1] = s2; ds[j] = d
                    rec(j + 1, used + abs(d))
        rec(0, 0)
    return res
t0 = time.time()
cur = {canon_rot(K0)}; sizes = []
while cur:
    sizes.append(len(cur))
    for rho in cur:
        for sig, ds in words_for(rho):
            s = ''.join(('y' if sg > 0 else 'Y') + (('x' * d) if d > 0 else ('X' * (-d))) for sg, d in zip(sig, ds))
            if chi(s) not in (-1, 1): continue
            if not in_slice(s): continue
            found.add(canon(s))
    nxt = set()   # splits raise the length by 2, so levels are disjoint: deduplicate within the next level only
    for rho in cur:
        N = len(rho) + 2
        base_lb = sum(LB[e] for e in rho)
        for i in range(len(rho)):
            e = rho[i]
            thr = C - N - (base_lb - LB[e]) - LB[0]
            for cst, u in PAIRS[e]:
                if cst > thr: break
                v = (e - u) % P
                cand = rho[:i] + (u, 0, v) + rho[i + 1:]
                if cbound(cand) > C: continue
                nxt.add(canon_rot(cand))
    cur = nxt
    print('  level %d done: %d sequences, slice so far %d (%.1fs)' % (len(sizes) - 1, sizes[-1], len(found), time.time() - t0), flush=True)
print('[cbound, by level] n=%d P=%d C=%d: residue sequences by number of splits: %s' % (n, P, C, sizes))
print('slice: %d cyclic words (up to inversion) of length <= %d; by length %s (%.1fs)' % (len(found), C, sorted(Counter(len(w) for w in found).items()), time.time() - t0), flush=True)
ifound = {canon(w.translate(str.maketrans('xXyY', 'XxYy'))) for w in found}
print('iota-image of the slice: %d words, overlap with the slice %d' % (len(ifound), len(ifound & found)))
if bball:
    Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
    ws = subprocess.run([bball, '--words'], input='%s %s %d\n' % (Rn, WE, C), capture_output=True, text=True).stdout.split()[4:]
    B = set(ws)
    print('ball B(R_n; W_E; %d): %d words; ball in slice: %s; slice minus ball: %d %s' % (C, len(B), B <= found, len(found - B),
          sorted(Counter(len(w) for w in found - B).items())))
    bad = [w for w in B if not in_slice(w)]
    print('ball words failing the key test: %d' % len(bad))
    open('slice_n%d_C%d.txt' % (n, C), 'w').write('\n'.join(sorted(found - B)) + '\n')
