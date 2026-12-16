#!/usr/bin/env python3
"""Round 49, track en (research/round-49-en.md §1.6-1.8, §2.2): checks of the exact f1 slice (experiments/round49_en_f1slice.cpp).

Slice files: one cyclic word per line, the representative with p - q = -1 (exponent sums of x and y), least rotation in the order
x < X < y < Y.  Subcommands:
  cmp SLICE KNOWN...          compare with known f1 words (any orientation): counts of common / new / missing classes
  canon SLICE                 print the words canonical up to rotation AND inversion (order x < X < y < Y), as
                              experiments/round48_en_skeleton.py expects
  descent n SLICE_n SLICE_n-1 delete one x from a maximal x-run and one X from a maximal X-run; keep the results that lie in
                              slice(n-1); report coverage, fibres and the image
  rcbrute BIN                 test RC (Lemma 1.3) of BIN = the compiled enumerator (--rctest mode) against a brute force over all
                              suffixes of <= 7 letters on 3,000 random (rho, last letter)
  rwalk n CAP SECONDS SLICE SEED   random walks in the frozen-move graph of W_E (z -> cyc(rot_i(z) rot_j(W_E^{+-1})), as
                              experiments/round44_en_bball.cpp) with length cap CAP; every visited word of length <= L must lie in
                              the slice (sampling check, independent of the enumerator)
  align n SLICE_n [SLICE_n-1]  the hypothesis of Lemma 2.1 (report §2.2): some clean rotation V' has a letter x whose image is a
                              literal (never cancelled or merged) copy of P+ inside the P+^(n-2) stretch of T(n) = P+^(n-2) J1 P-^(n-3) J2
                              and a letter X likewise inside the P-^(n-3) stretch, both not the first or last letter of V' (property
                              A_n of the report), whose deletion leaves a freely reduced word; with SLICE_n-1, also delete the two letters and test
                              that the result lies in slice(n-1)
  ascent n SLICE_n-1 SLICE_n  the converse of Lemma 2.1 (report §2.2, Lemma 2.2): in every clean rotation W' of a word of slice(n-1),
                              insert x at a letter boundary that no cancellation crosses and that sits at a period boundary of the
                              P+^(n-3) stretch (syllables b | a^3 around it), and X likewise in the P-^(n-4) stretch (a^2 | b); compare
                              the set of results with slice(n)
"""
import sys, random, time, subprocess
from collections import Counter

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
ORD = {'x': 0, 'X': 1, 'y': 2, 'Y': 3}


def inv(w): return ''.join(INV[c] for c in reversed(w))


def pq(w): return sum({'x': 1, 'X': -1}.get(c, 0) for c in w) - sum({'y': 1, 'Y': -1}.get(c, 0) for c in w)


def canon_pq(w):
    """the slice-file form: representative with p - q = -1, least rotation (x < X < y < Y)"""
    if pq(w) != -1: w = inv(w)
    return min((w[i:] + w[:i] for i in range(len(w))), key=lambda r: [ORD[c] for c in r])


def canon_ri(w):
    """least rotation of w or w^-1 in the order x < X < y < Y"""
    tr = str.maketrans('xXyY', '0123'); un = str.maketrans('0123', 'xXyY')
    a, b = w.translate(tr), inv(w).translate(tr)
    return min(min(a[i:] + a[:i] for i in range(len(a))), min(b[i:] + b[:i] for i in range(len(b)))).translate(un)


def key(w):
    ws = [w, inv(w)]
    return min(v[i:] + v[:i] for v in ws for i in range(len(v)))


def cycred(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]: st.pop()
        else: st.append(c)
    i, j = 0, len(st) - 1
    while i < j and st[i] == INV[st[j]]: i += 1; j -= 1
    return ''.join(st[i:j + 1])


def words(f): return [l.split()[0] for l in open(f) if l.strip()]


def cmd_cmp(a):
    A = set(words(a[0])); B = set(canon_pq(w) for f in a[1:] for w in words(f))
    print(f'slice {len(A)} known {len(B)} common {len(A & B)} slice-known {len(A - B)} known-slice {len(B - A)}')
    for w in sorted(A - B, key=len)[:10]: print('  new:', w)
    for w in sorted(B - A, key=len)[:10]: print('  missing:', w)


def cmd_canon(a):
    for w in words(a[0]): print(canon_ri(w))


def runs(w):
    m = len(w); k = 0
    while w[k] == w[k - 1]: k += 1
    out = []; i = 0
    while i < m:
        c = w[(k + i) % m]; j = i
        while j < m and w[(k + j) % m] == c: j += 1
        out.append(((k + i) % m, c, j - i)); i = j
    return out


def cmd_descent(a):
    n = int(a[0]); A = words(a[1]); B = set(key(w) for w in words(a[2]))
    ok = 0; fib = Counter(); img = Counter(); none = []
    for V in A:
        m = len(V); rs = runs(V); outs = set()
        for (i, c, l) in rs:
            if c != 'x': continue
            for (i2, c2, l2) in rs:
                if c2 != 'X': continue
                W = cycred(''.join(V[p] for p in range(m) if p != i and p != i2))
                if W and key(W) in B: outs.add(key(W))
        ok += bool(outs); fib[len(outs)] += 1
        if not outs: none.append(V)
        for o in outs: img[o] += 1
    print(f'n={n}: slice(n) {len(A)}; words with a (x-run, X-run) deletion landing in slice(n-1): {ok}; without: {len(none)}; '
          f'number of distinct images per word: {sorted(fib.items())}')
    print(f'image: {len(img)} of the {len(B)} words of slice(n-1); not hit: {sorted((w for w in B if w not in img), key=len)[:4]}')
    for V in none[:6]: print('  no descent:', V)


IMG = {0: [3, 5, 2, 5, 3, 5], 1: [5, 2, 5, 3, 5, 2], 2: [5, 2], 3: [3, 5]}
LW = [9, 9, 3, 3]


def swt(s): return 1 if s == 5 else min(s, 5 - s)


def push(st, img):
    st = list(st)
    for s in img:
        if st and ((st[-1] == 5) == (s == 5)):
            if s == 5: st.pop()
            else:
                e = (st[-1] + s) % 5; st.pop()
                if e: st.append(e)
        else: st.append(s)
    return st


def cmd_rcbrute(a):
    binp = a[0]; ws = []

    def gen(w, st, tot):
        if w:
            loss = tot - sum(swt(s) for s in st); f = sum(1 for c in w if c >= 2)
            ws.append((w[0], tuple(st), loss + 6 * f))
        if len(w) == 7: return
        for l in range(4):
            if w and (w[-1] ^ 1) == l: continue
            gen(w + [l], push(st, IMG[l]), tot + LW[l])
    gen([], [], 0)
    random.seed(49); cases = []
    while len(cases) < 3000:
        fl, N, c = random.choice(ws)
        if not N: continue
        k = random.randint(1, min(14, len(N)))
        cases.append((random.choice([l for l in range(4) if (l ^ 1) != fl]), N[:k]))
    inp = ''.join(f"{l} {len(r)} {' '.join(map(str, r))}\n" for l, r in cases)
    out = subprocess.run([binp, '--rctest', '100'], input=inp, capture_output=True, text=True).stdout.split()
    bad = exact = 0
    for (l, rho), v in zip(cases, out):
        v = int(v); best = min(c for fl, N, c in ws if (fl ^ 1) != l and N[:len(rho)] == rho)
        bad += v > best; exact += v == best
        if v > best: print('RC too large', l, rho, v, best)
    print(f'suffix words {len(ws)}; cases {len(cases)}: RC > brute-force value in {bad} cases (must be 0); equal in {exact}')


def cmd_rwalk(a):
    n, CAP, secs, slf = int(a[0]), int(a[1]), float(a[2]), a[3]
    random.seed(int(a[4]) if len(a) > 4 else 1)
    L = 2 * n + 22; S = set(key(w) for w in words(slf))
    WE = 'xyXYYYXYYYXyxyyy'; F = [WE, inv(WE)]; R = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
    pool = [R] + random.sample(sorted(S), 200)
    t0 = time.time(); steps = 0; seen = set(); outside = set(); maxlen = 0; cur = R
    while time.time() - t0 < secs:
        f = random.choice(F); i = random.randrange(len(cur)); j = random.randrange(len(f))
        nz = cycred(cur[i:] + cur[:i] + f[j:] + f[:j]); steps += 1
        if not nz or len(nz) > CAP:
            if random.random() < 0.01: cur = random.choice(pool)
            continue
        cur = nz; maxlen = max(maxlen, len(nz))
        if len(nz) <= L:
            k = key(nz); seen.add(k)
            if k not in S: outside.add(k)
        if random.random() < 0.001: cur = random.choice(pool)
    print(f'n={n}: {steps} frozen moves (cap {CAP}, max length visited {maxlen}); distinct words of length <= L visited {len(seen)}, '
          f'of them outside the exact slice: {len(outside)}')
    for w in list(outside)[:5]: print('  OUTSIDE', w)


def red_track(word):
    """reduction of phi(word) keeping the origin (letter index, syllable index) of each surviving syllable; -1 = merged"""
    st = []
    for i, c in enumerate(word):
        for k, x in enumerate(IMG['xXyY'.index(c)]):
            if st and ((st[-1][0] == 5) == (x == 5)):
                if x == 5: st.pop()
                else:
                    e = (st[-1][0] + x) % 5; st.pop()
                    if e: st.append((e, -1, -1))
            else: st.append((x, i, k))
    return st


def cmd_align(a):
    n = int(a[0]); A = words(a[1]); B = set(key(w) for w in words(a[2])) if len(a) > 2 else None
    Pp, Pm, J1, J2 = IMG[0], IMG[1], [3, 5, 4, 5, 3, 5, 2], [5, 2, 5, 3, 5, 4, 5, 3, 5]
    T = Pp * (n - 2) + J1 + Pm * (n - 3) + J2; LT = len(T)
    Tc = []   # check T against the direct reduction of phi(R_n)
    for x in sum((IMG['xXyY'.index(c)] for c in 'x' * n + 'y' + 'X' * (n - 1) + 'y'), []): Tc = push(Tc, [x])
    while len(Tc) >= 2 and ((Tc[0] == 5) == (Tc[-1] == 5)):
        if Tc[0] == 5: Tc = Tc[1:-1]
        else:
            e = (Tc[0] + Tc[-1]) % 5; Tc = Tc[1:-1]
            if e: Tc = [e] + Tc
    assert any(Tc[r:] + Tc[:r] == T for r in range(LT)), 'T(n) = P+^(n-2) J1 P-^(n-3) J2 fails'
    rot, mid = {}, {}
    for p in range(LT):
        R = T[p:] + T[:p]; rot.setdefault(tuple(R), p)
        if R[0] != 5: mid.setdefault(tuple(R[1:]), p)
    sp, sm = (0, 6 * (n - 2)), (6 * (n - 2) + 7, 6 * (n - 2) + 7 + 6 * (n - 3))
    inside = lambda t, s: s[0] <= t and t + 6 <= s[1]
    res = Counter(); bad = []
    for V in A:
        m = len(V); ok = False; landed = None
        for r in range(m):
            W = V[r:] + V[:r]; st = red_track(W); syl = tuple(x for x, _, _ in st)
            if syl in rot: p = rot[syl]
            elif len(syl) == LT + 1 and syl[0] != 5 and syl[-1] != 5 and syl[1:-1] in mid and (syl[0] + syl[-1]) % 5 == T[mid[syl[1:-1]]]:
                p = mid[syl[1:-1]]
            else: continue
            xs, Xs = [], []
            for k in range(len(st) - 5):
                i = st[k][1]
                if i >= 0 and st[k][2] == 0 and all(st[k + t][1] == i and st[k + t][2] == t for t in range(6)):
                    tp = (p + k) % LT
                    if 0 < i < m - 1 and W[i] == 'x' and inside(tp, sp): xs.append(i)   # interior letters only
                    if 0 < i < m - 1 and W[i] == 'X' and inside(tp, sm): Xs.append(i)
            for i in xs:
                for j in Xs:
                    Z = ''.join(W[q] for q in range(m) if q not in (i, j))
                    if any(Z[q + 1] == INV[Z[q]] for q in range(len(Z) - 1)): continue   # deletion must leave a reduced word
                    ok = True
                    if B is not None: landed = key(Z) in B
                    break
                if ok: break
            if ok: break
        res[(ok, landed)] += 1
        if not ok: bad.append(V)
    print(f'n={n}: slice {len(A)}; (hypothesis of Lemma 2.1 holds, deletion lands in slice(n-1)): {sorted(res.items(), key=str)}')
    for V in bad[:5]: print('  hypothesis fails:', V)


def red_lows(word):
    """reduction of phi(word): final stack, stack heights h[i] after the first i letters, and low[j] = lowest stack index
    removed or modified while pushing letter j"""
    st = []; h = [0]; low = []
    for c in word:
        lo = len(st)
        for x in IMG['xXyY'.index(c)]:
            if st and ((st[-1] == 5) == (x == 5)):
                lo = min(lo, len(st) - 1)
                if x == 5: st.pop()
                else:
                    e = (st[-1] + x) % 5; st.pop()
                    if e: st.append(e)
            else: st.append(x)
        low.append(lo); h.append(len(st))
    return st, h, low


def cmd_ascent(a):
    n = int(a[0]); A = words(a[1]); B = set(key(w) for w in words(a[2])); m1 = n - 1
    Pp, Pm, J1, J2 = IMG[0], IMG[1], [3, 5, 4, 5, 3, 5, 2], [5, 2, 5, 3, 5, 4, 5, 3, 5]
    T = Pp * (m1 - 2) + J1 + Pm * (m1 - 3) + J2; LT = len(T)
    rot, mid = {}, {}
    for p in range(LT):
        R = T[p:] + T[:p]; rot.setdefault(tuple(R), p)
        if R[0] != 5: mid.setdefault(tuple(R[1:]), p)
    xpos = set(6 * k for k in range(m1 - 2)) | {6 * (m1 - 2)}
    base = 6 * (m1 - 2) + 7; Xpos = set(base + 6 * k for k in range(m1 - 3)) | {base + 6 * (m1 - 3)}
    img = set(); bad = []; nins = 0
    for W in A:
        m = len(W); pairs = set()
        for r in range(m):
            V = W[r:] + W[:r]; st, h, low = red_lows(V); syl = tuple(st)
            if syl in rot: p = rot[syl]
            elif len(syl) == LT + 1 and syl[0] != 5 and syl[-1] != 5 and syl[1:-1] in mid and (syl[0] + syl[-1]) % 5 == T[mid[syl[1:-1]]]:
                p = mid[syl[1:-1]]
            else: continue
            suf = [10 ** 9] * (m + 1)
            for j in range(m - 1, -1, -1): suf[j] = min(suf[j + 1], low[j])
            xb, Xb = [], []
            for i in range(1, m):          # boundary before letter i
                k = h[i]
                if suf[i] < k or k == 0 or k >= len(st): continue
                t = (p + k) % LT
                if t in xpos and st[k - 1] == 5 and st[k] == 3: xb.append(i)
                if t in Xpos and st[k - 1] == 2 and st[k] == 5: Xb.append(i)
            for i in xb:
                for j in Xb:
                    if i != j: pairs.add(((r + i) % m, (r + j) % m))   # cyclic boundaries of W
        for i, j in pairs:
            U = ''.join((('x' if q == i else '') + ('X' if q == j else '') + W[q]) for q in range(m))
            Z = cycred(U); nins += 1; kz = key(Z); img.add(kz)
            if kz not in B: bad.append((W, Z))
    print(f'n={n}: insertions (distinct cyclic boundary pairs) {nins} from {len(A)} words of slice(n-1); distinct results {len(img)}; outside slice(n) {len(bad)} '
          f'(must be 0); slice(n) {len(B)}, reached {len(B & img)}, not reached {len(B - img)}')
    for W, Z in bad[:3]: print('  OUTSIDE', W, '->', Z)
    for w in sorted(B - img, key=len)[:5]: print('  not reached:', w)


if __name__ == '__main__':
    {'cmp': cmd_cmp, 'canon': cmd_canon, 'descent': cmd_descent, 'rcbrute': cmd_rcbrute, 'rwalk': cmd_rwalk, 'align': cmd_align, 'ascent': cmd_ascent}[sys.argv[1]](sys.argv[2:])
