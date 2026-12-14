#!/usr/bin/env python3
"""Round 40, track en: the two frozen families of the bridge B_n, computed independently of the C++ closure, for a range of n
(research/round-40-en.md, section 1).

B_n = (r1, r2), r1 = x^(n-1) y x^(2-n) y^3 x y^3 x y^-1 x^-1 y^-3, r2 = x^n y^2 x^(2-n) y^3 x y^3 x y^-1 x^-1 y^-2 (Round 37).
For W in {r1, r2} frozen and s the other relator, the ball Ball_n(W, s, C) is the connected component of s in the graph on cyclic
words (up to rotation and inversion) of length <= C whose edges are the forward moves z -> cyc(rot_i(z) rot_j(W^{+-1})) (in both
directions).  B-moves (insertion of q W^{+-1} q^-1, Round 38 Lemma 1) need a word of length <= C - |W| in the ball; the script checks
that no such word occurs (min length > C - |W|), so the ball is also the undirected ball of Round 38/39.  Caps: C = L = 2n + 22 and
C = L + 4 = 2n + 26 (the family-test cap of the closures).

Output per n: ball sizes and length profile, the torus words in each ball (Whitehead-minimal level containing a two-syllable word
x^P y^Q, P, Q >= 2) and, for consecutive n, whether sigma_n (x-runs a*n + b -> a*(n+1) + b, -n/2 < b <= n/2; y-runs fixed) maps
Ball_n bijectively onto Ball_(n+1) as sets of canonical words, with the run statistics (a, b) of all words.
usage: python3 -B experiments/round40_en_bnball.py n0 n1 [C-offset ...]   (default offsets 22 26)
"""
import sys
import time
from collections import Counter

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inverse(w):
    return ''.join(INV[c] for c in reversed(w))


def cycred(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    i, j = 0, len(st) - 1
    while i < j and st[i] == INV[st[j]]:
        i += 1
        j -= 1
    return ''.join(st[i:j + 1])


def canon(w):
    wi = inverse(w)
    n = len(w)
    return min(min(w[i:] + w[:i] for i in range(n)), min(wi[i:] + wi[:i] for i in range(n)))


def fwd(u, W, C):
    out = set()
    n, m = len(u), len(W)
    for V0 in (W, inverse(W)):
        for j in range(m):
            V = V0[j:] + V0[:j]
            for i in range(n):
                z = u[i:] + u[:i]
                k1 = 0
                while k1 < min(n, m) and z[n - 1 - k1] == INV[V[k1]]:
                    k1 += 1
                k2 = 0
                while k2 < min(n, m) and V[m - 1 - k2] == INV[z[k2]]:
                    k2 += 1
                if k1 + k2 < min(n, m):
                    if n + m - 2 * (k1 + k2) > C:
                        continue
                    t = cycred(z[k2:n - k1] + V[k1:m - k2])
                else:
                    t = cycred(z + V)
                    if len(t) > C or not t:
                        continue
                out.add(canon(t))
    return out


def ball(W, s, C):
    s0 = canon(cycred(s))
    seen = {s0}
    q = [s0]
    k = 0
    while k < len(q):
        for t in fwd(q[k], W, C):
            if t not in seen:
                seen.add(t)
                q.append(t)
        k += 1
    return seen


def sub(w, img):
    return cycred(''.join(img[c] for c in w))


MOVES = []
for a in 'xXyY':
    b = 'y' if a in 'xX' else 'x'
    B, A = b.upper(), INV[a]
    MOVES.append({a: a, A: A, b: b + a, B: A + B})
    MOVES.append({a: a, A: A, b: A + b, B: B + a})


def wmin(w):
    w = cycred(w)
    while True:
        best = None
        for img in MOVES:
            t = sub(w, img)
            if len(t) < len(w) and (best is None or len(t) < len(best)):
                best = t
        if best is None:
            return w
        w = best


def nsyl(w):
    return sum(1 for i in range(len(w)) if w[i].lower() != w[i - 1].lower())


def torus_type(w, cap=5000):
    m = wmin(w)
    L = len(m)
    seen, q, k = {canon(m)}, [m], 0
    while k < len(q) and len(seen) < cap:
        u = q[k]
        k += 1
        if nsyl(u) == 2:
            P = sum(1 for c in u if c in 'xX')
            return (max(P, L - P), min(P, L - P)) if min(P, L - P) >= 2 else None
        for img in MOVES:
            t = sub(u, img)
            if len(t) == L:
                c = canon(t)
                if c not in seen:
                    seen.add(c)
                    q.append(t)
    return None if k >= len(q) else 'CAP'


def runs(w):
    out, i = [], 0
    while i < len(w):
        j = i
        while j < len(w) and w[j] == w[i]:
            j += 1
        out.append((w[i], j - i))
        i = j
    return out


def sigma(w, n, stat=None):
    out = []
    for ch, L in runs(w):
        if ch in 'yY':
            out.append(ch * L)
            continue
        a, b = divmod(L, n)
        if b > n // 2:
            a, b = a + 1, b - n
        if stat is not None:
            stat[(a, b)] += 1
        out.append(ch * (a * (n + 1) + b))
    return ''.join(out)


def bn(n):
    return ('x' * (n - 1) + 'y' + 'X' * (n - 2) + 'yyyxyyyxYXYYY', 'x' * n + 'yy' + 'X' * (n - 2) + 'yyyxyyyxYXYY')


def main():
    n0, n1 = int(sys.argv[1]), int(sys.argv[2])
    offs = [int(x) for x in sys.argv[3:]] or [22, 26]
    prev = {}
    allok = True
    for n in range(n0, n1 + 1):
        r1, r2 = bn(n)
        cur = {}
        for off in offs:
            C = 2 * n + off
            for name, W, s in (('W=r1', r1, r2), ('W=r2', r2, r1)):
                t0 = time.time()
                Bl = ball(W, s, C)
                mn = min(len(b) for b in Bl)
                tor = sorted((len(b), b, torus_type(b)) for b in Bl if torus_type(b) is not None)
                cur[(name, off)] = Bl
                prof = Counter(len(b) - 2 * n for b in Bl)
                line = (f'n={n} {name} cap 2n+{off}: ball {len(Bl)}, min length {mn} (B-moves impossible: {mn > C - len(W)}), '
                        f'length-2n profile {sorted(prof.items())}, torus words {[(t[2], t[1]) for t in tor]}')
                if (name, off) in prev:
                    st = Counter()
                    img = set(canon(sigma(b, n - 1, st)) for b in prev[(name, off)])
                    unsafe = sum(v for (a, b), v in st.items() if abs(b) > 4 or 2 * abs(b) == n - 1)
                    eq = img == Bl and len(img) == len(prev[(name, off)])
                    allok = allok and eq and unsafe == 0 and mn > C - len(W)
                    line += f'; sigma_{n - 1}(Ball_{n - 1}) == Ball_{n}: {eq} (unsafe runs {unsafe}; (a,b) stats {sorted(st.items())})'
                print(line + f' [{time.time() - t0:.1f}s]', flush=True)
        prev = cur
    print('ALL SIGMA-EQUIVARIANT' if allok else 'NOT ALL EQUIVARIANT')


if __name__ == '__main__':
    main()
