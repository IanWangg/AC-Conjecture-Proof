#!/usr/bin/env python3
"""Round 48, track en (research/round-48-en.md §4): weights in Q = Z/5 * Z/2 for f1 (Fam(W_E, [R_n])).
phi = nu followed by F2 -> Q (x -> a, y -> b), nu(x) = XXYxyxxyxxxyxxyxx, nu(y) = XXYXXYXyxx (Round 45 §2.1; nu(W_E) is conjugate to (x^5y^2)^-1);
up to conjugation phi(x) ~ a^3 b a^2 b a^3 b (weight 9) and phi(y) ~ a^2 b (weight 3) (Round 47 §2), a^5 = b^2 = 1.  Weight of a reduced word: sum over syllables
a^i of min(i, 5 - i), plus the number of b's.  The script (1) checks phi(W_E) = 1, (2) computes the cyclically reduced weight
K(n) of phi(R_n) and checks K(n) = 18n - 23 for n = 2..200, (3) prints the loss table of two-letter and three-letter words
(loss = sum of letter weights - weight of the reduced image), (4) checks the budget identity used in §4:
for every cyclic word R' with e x-letters, f y-letters and K(R') = K(n), the loss is C = 9e + 3f - K(n), so |R'| <= 2n + 22
forces 6f + C <= 221 (Lean ACResearch.Round48.EnPack.f1_letter_count), and verifies it on R_n itself."""
import itertools
def red(word):  # word: list of ('a', i) / ('b', 1); returns reduced syllable list
    st = []
    for g, e in word:
        m = 5 if g == 'a' else 2
        e %= m
        if e == 0: continue
        if st and st[-1][0] == g:
            e2 = (st[-1][1] + e) % m; st.pop()
            if e2: st.append((g, e2))
        else: st.append((g, e))
    return st
def cycred(st):
    st = list(st)
    while len(st) >= 2 and st[0][0] == st[-1][0]:
        g = st[0][0]; m = 5 if g == 'a' else 2
        e2 = (st[0][1] + st[-1][1]) % m; st = st[1:-1]
        if e2: st = [(g, e2)] + st
    return st
def wt(st): return sum(min(e, 5 - e) if g == 'a' else 1 for g, e in st)
# nu in Aut F2 with nu(W_E) ~ (x^5 y^2)^-1 (Round 45 §2.1, found by Round 44's BFS); in the new frame a = x (order 5), b = y (order 2)
NU = {'x': 'XXYxyxxyxxxyxxyxx', 'y': 'XXYXXYXyxx'}
def letters_to_syl(w): return [('a', 1) if c == 'x' else ('a', -1) if c == 'X' else ('b', 1) for c in w]
IMG = {c: red(letters_to_syl(NU[c])) for c in 'xy'}
def img(c):
    if c in IMG: return IMG[c]
    return [(g, -e) for g, e in reversed(IMG[c.lower()])]
def nu_word(w):
    out = []
    for c in w:
        t = NU[c.lower()]
        out.append(t if c.islower() else ''.join({'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}[d] for d in reversed(t)))
    return ''.join(out)
def phi(w): return red([s for c in w for s in img(c)])
def inv(st): return [(g, -e) for g, e in reversed(st)]
# common conjugator h = a^2 b a^2: h phi(x) h^-1 = a^3 b a^2 b a^3 b and h phi(y) h^-1 = b a^2 are both reduced of weight 9 and 3
H = [('a', 2), ('b', 1), ('a', 2)]
IMG2 = {c: red(H + IMG[c] + inv(H)) for c in 'xy'}
def img2(c): return IMG2[c] if c in IMG2 else inv(IMG2[c.lower()])
def phi2(w): return red([s for c in w for s in img2(c)])
LW = {'x': 9, 'X': 9, 'y': 3, 'Y': 3}
WE = 'xyXYYYXYYYXyxyyy'
print('images: phi(x) =', IMG['x'], ' cyclic weight', wt(cycred(IMG['x'])), '; phi(y) =', IMG['y'], ' cyclic weight', wt(cycred(IMG['y'])))
print('phi(W_E) reduced:', phi(WE), '(trivial)' if not phi(WE) else '(NOT trivial)')
from collections import Counter
def cyc_canon(w):
    n = len(w); return min(w[i:] + w[:i] for i in range(n))
nw = nu_word(WE)
def free_red(w):
    st = []
    for c in w:
        if st and st[-1] != c and st[-1].lower() == c.lower(): st.pop()
        else: st.append(c)
    s2 = ''.join(st)
    while len(s2) >= 2 and s2[0] != s2[-1] and s2[0].lower() == s2[-1].lower(): s2 = s2[1:-1]
    return s2
print('nu(W_E) freely and cyclically reduced:', free_red(nw))
bad = 0
for n in range(2, 201):
    R = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
    K = wt(cycred(phi(R)))
    if K != 18 * n - 23: bad += 1; print('K mismatch at n =', n, K)
    if n in (9, 20):
        e, f = 2 * n - 1, 2; C = 9 * e + 3 * f - K
        print(f'n={n}: K(R_n) = {K} = 18n-23; R_n has e={e}, f={f}, loss C={C}; 6f+C = {6*f+C} <= 221; |R_n| = {e+f} <= L = {2*n+22}')
print('K(n) = 18n - 23 for n = 2..200:', 'yes' if bad == 0 else f'NO ({bad} mismatches)')
print('conjugated frame h = a^2 b a^2: phi\'(x) =', IMG2['x'], 'weight', wt(IMG2['x']), '; phi\'(y) =', IMG2['y'], 'weight', wt(IMG2['y']))
ok = all(wt(cycred(phi2('x' * n + 'y' + 'X' * (n - 1) + 'y'))) == 18 * n - 23 for n in range(2, 201)) and not phi2(WE)
print('in the conjugated frame: phi\'(W_E) = 1 and K(R_n) = 18n - 23 for n = 2..200:', ok)
print('hence (weights subadditive, cyclic weight <= linear weight) K(w) <= 9e + 3f for every cyclic word w, i.e. C >= 0')
mx = -1
for L in range(1, 9):
    for w in itertools.product('xXyY', repeat=L):
        w = ''.join(w)
        if L > 1 and any(w[i].lower() == w[(i + 1) % L].lower() and w[i] != w[(i + 1) % L] for i in range(L)): continue
        mx = max(mx, wt(cycred(phi(w))) - sum(LW[c] for c in w))
print('check on all cyclically reduced words of length <= 8: max of K(w) - (9e + 3f) =', mx)
phi = phi2   # loss tables below in the conjugated frame (linear weights 9 and 3)
print('two-letter losses (freely reduced pairs):')
for a, b in itertools.product('xXyY', repeat=2):
    if a.lower() == b.lower() and a != b: continue
    print(f'  {a}{b}: {LW[a] + LW[b] - wt(phi(a + b))}', end='')
print()
print('three-letter words with loss different from the sum of their two junction losses:')
for w in itertools.product('xXyY', repeat=3):
    w = ''.join(w)
    if any(w[i].lower() == w[i + 1].lower() and w[i] != w[i + 1] for i in range(2)): continue
    l3 = sum(LW[c] for c in w) - wt(phi(w))
    l2 = (LW[w[0]] + LW[w[1]] - wt(phi(w[:2]))) + (LW[w[1]] + LW[w[2]] - wt(phi(w[1:])))
    if l3 != l2: print(f'  {w}: loss {l3}, sum of junction losses {l2}')

# (5) Lemma 4.3 (research/round-48-en.md §4.1): V is an f1-partner of R_n (V ~ R_n^{+-1} in G = <x,y | W_E>) iff
# phi(V) is conjugate in Q to phi(R_n)^eps and p(V) - q(V) = -eps (p, q = exponent sums of x, y).  Numerical check of the
# "only if" direction on random partners V = cyclic reduction of R_n^eps * prod g_i W_E^{+-1} g_i^-1 (the "if" direction is the proof).
import random
def is_rot(a, b):
    if len(a) != len(b): return False
    if not a: return True
    return any(a[i:] + a[:i] == b for i in range(len(a)))
def inv_word(w): return ''.join({'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}[c] for c in reversed(w))
def pq(w): return sum(1 if c == 'x' else -1 if c == 'X' else 0 for c in w) - sum(1 if c == 'y' else -1 if c == 'Y' else 0 for c in w)
random.seed(48)
okc = 0; tot = 0
for n in (9, 10, 11, 12, 20):
    R = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
    N = cycred(phi(R))
    for t in range(400):
        eps = random.choice((1, -1))
        V = R if eps == 1 else inv_word(R)
        for k in range(random.randint(1, 3)):
            g = ''.join(random.choice('xXyY') for _ in range(random.randint(0, 6)))
            Wt = WE if random.random() < 0.5 else inv_word(WE)
            V = V + g + Wt + inv_word(g)
        V = free_red(V)
        img_c = cycred(phi(V))
        ok = is_rot(img_c, N if eps == 1 else cycred(red(inv(N)))) and pq(V) == -eps
        tot += 1; okc += ok
        if not ok: print('MISMATCH', n, eps, V)
print(f'Lemma 4.3 check: {okc} of {tot} random partners V of R_n^eps (n = 9..12, 20) have phi(V) ~ phi(R_n)^eps in Q and p - q = -eps')
# (6) nu is an automorphism of F2: greedy Nielsen reduction of (nu(x), nu(y)) ends at a basis {x^+-1, y^+-1}
u, v = NU['x'], NU['y']; steps = 0
while True:
    best = None
    for a, b, which in ((u, v, 0), (v, u, 1)):
        for cand in (free_red_lin := (lambda w: (lambda st: ''.join(st))(__import__('functools').reduce(lambda st, c: st[:-1] if st and st[-1] != c and st[-1].lower() == c.lower() else st + [c], w, []))))(a + b), free_red_lin(a + inv_word(b)), free_red_lin(b + a), free_red_lin(inv_word(b) + a):
            if len(cand) < len(a) and (best is None or len(cand) - len(a) < best[0]): best = (len(cand) - len(a), which, cand)
    if best is None: break
    if best[1] == 0: u = best[2]
    else: v = best[2]
    steps += 1
print(f'Nielsen reduction of (nu(x), nu(y)): {steps} steps to ({u}, {v}):', 'a basis, so nu is an automorphism' if sorted((u.lower(), v.lower())) == ['x', 'y'] else 'NOT a basis')
