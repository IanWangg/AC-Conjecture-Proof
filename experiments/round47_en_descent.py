#!/usr/bin/env python3
"""Round 47, track en (research/round-47-en.md, section 1.3): the pair forest of an f0-slice word and the descent map n -> n - 1.

For a cyclic word s in frame I (R_n frozen) whose residue sequence reduces to the key K0 (Round 46, Prop. 4.1), the free-product
reduction of nu(s) in Z/P * Z/2 cancels the y-letters in non-crossing pairs; 11 survive.  For a pair pi = (y_i ... y_j) of type
(s_i, s_j) the inner x-power M_pi = (sum of the x-runs inside) + (sum of adj over the pairs inside), adj(++) = -1, adj(--) = +1,
adj(mixed) = 0, satisfies M = -h (++), +h (--), 0 (mixed) mod P, and the pair word equals x^(M + adj) in G (h = n - 1, P = 2n - 1).
For a stretch between consecutive survivors, D = (runs) + (adj of pairs inside) is the exponent of the merged level-0 word.
The node sum S of a node (pair or stretch) is the sum of its own (direct) x-runs.  Lemma 1.4: for |s| <= 2h + 24 and
h >= h0 every M, D, S is "special", alpha*h + beta with |beta| small.  Descent: replace h by h - 1 in every node sum
(shrink the largest direct run of the sign of alpha by |alpha|); the image is a word at n - 1 at the same level, with the same chi,
of length |s| - sum |alpha_S|.

This program checks all of that on the computed slices: for every word of slice_n (file from round47_en_f0slice.cpp) it
builds the forest, checks the congruences and specialness, applies the descent, and tests the image with an independent key
test at n - 1 (and membership in slice_{n-1} if that file is given).
usage: python3 -B round47_en_descent.py n slice_n.txt [slice_{n-1}.txt]
       python3 -B round47_en_descent.py n --words w1,w2,...   (any words, e.g. level-4 realizations with chi != -1)
"""
import sys
from collections import Counter

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def inv(s): return ''.join(INV[c] for c in reversed(s))
def canon(w):
    best = None
    for u in (w, inv(w)):
        for i in range(len(u)):
            r = u[i:] + u[:i]
            if best is None or r < best: best = r
    return best
def chi(s): return 2 * (s.count('x') - s.count('X')) - (s.count('y') - s.count('Y'))

def key_ok(s, n):
    """independent key test: cyclic normal form of nu(s) in Z/P * Z/2 equals K0 (chi -1) or K0^-1 (chi +1)"""
    P = 2 * n - 1
    img = {'x': [('a', 1)], 'X': [('a', -1)], 'y': [('a', n - 1), ('b', 1)], 'Y': [('b', 1), ('a', 1 - n)]}
    def nf(w):
        st = []
        for c in w:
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
        i = 0
        while st[i][0] != 'b': i += 1
        st = st[i:] + st[:i]
        return tuple(st[(k + 1) % len(st)][1] if st[(k + 1) % len(st)][0] == 'a' else 0 for k in range(len(st)) if st[k][0] == 'b')
    K0 = nf('xyXYYYXYYYXyxyyy'); K0i = tuple((-e) % P for e in reversed(K0))
    r = nf(s); rots = lambda t: {t[i:] + t[:i] for i in range(len(t))}
    c = chi(s)
    return (c == -1 and r in rots(K0)) or (c == 1 and r in rots(K0i))

def parse(s):
    """rotate so that s starts with a y-letter; return signs sg[j] and runs d[j] (run after y_j)"""
    i = next(k for k, c in enumerate(s) if c in 'yY')
    s = s[i:] + s[:i]
    sg, d = [], []
    for c in s:
        if c in 'yY': sg.append(1 if c == 'y' else -1); d.append(0)
        else: d[-1] += 1 if c == 'x' else -1
    return sg, d

def forest(sg, d, n):
    """free-product reduction: returns pairs (i, j) (forward arc i -> j), survivors, with residue bookkeeping"""
    P = 2 * n - 1; h = n - 1; N = len(sg)
    off = lambda a, b: h if a > 0 and b > 0 else (-h if a < 0 and b < 0 else 0)
    res = [(d[j] + off(sg[j], sg[(j + 1) % N])) % P for j in range(N)]
    nxt = list(range(1, N)) + [0]; prv = [N - 1] + list(range(N - 1))
    alive = set(range(N)); pairs = []
    changed = True
    while changed and len(alive) > 11:
        changed = False
        for b in list(alive):
            if b not in alive: continue
            if res[b] % P == 0 and len(alive) > 2:
                c = nxt[b]; p = prv[b]; cn = nxt[c]
                pairs.append((b, c))
                res[p] = (res[p] + res[c]) % P
                nxt[p] = cn; prv[cn] = p
                alive.discard(b); alive.discard(c)
                changed = True
    return pairs, sorted(alive), res

def special(v, h):
    a = round(v / h); return a, v - a * h

def analyse(s, n, check=True):
    """returns (level, nodes) where nodes = list of (kind, sum S, list of direct run indices, type); raises on violations"""
    P = 2 * n - 1; h = n - 1
    sg, d = parse(s); N = len(sg)
    pairs, surv, _ = forest(sg, d, n)
    if len(surv) != 11: raise ValueError('reduction does not end with 11 survivors')
    def arc(i, j):   # b-indices strictly inside the forward arc i -> j, and run indices i .. j-1
        bs, runs = [], []
        k = i
        while True:
            runs.append(k); k = (k + 1) % N
            if k == j: break
            bs.append(k)
        return bs, runs
    adj = {}
    for (i, j) in pairs: adj[(i, j)] = -1 if sg[i] > 0 and sg[j] > 0 else (1 if sg[i] < 0 and sg[j] < 0 else 0)
    pair_of = {}
    for (i, j) in pairs: pair_of[i] = (i, j); pair_of[j] = (i, j)
    nodes = []
    def node(i, j, kind):
        bs, runs = arc(i, j)
        inner = {pair_of[b] for b in bs}
        X = sum(d[r] for r in runs) + sum(adj[p] for p in inner)
        # direct runs: runs not inside any inner pair's arc
        covered = set()
        for (a, b) in inner:
            covered |= set(arc(a, b)[1])
        direct = [r for r in runs if r not in covered]
        S = sum(d[r] for r in direct)
        children = [p for p in inner if not any(p != q and set(arc(*p)[1]) <= set(arc(*q)[1]) for q in inner)]
        return X, S, direct, children
    for (i, j) in pairs:
        M, S, direct, ch = node(i, j, 'pair')
        tgt = {(1, 1): -h, (-1, -1): h}.get((sg[i], sg[j]), 0)
        if (M - tgt) % P: raise ValueError('pair congruence fails')
        nodes.append(('pair', (sg[i], sg[j]), M, S, direct, len(ch)))
    for t in range(11):
        a, b = surv[t], surv[(t + 1) % 11]
        D, S, direct, ch = node(a, b, 'stretch')
        nodes.append(('stretch', (sg[a], sg[b]), D, S, direct, len(ch)))
    return (N - 11) // 2, nodes, sg, d

def descend(s, n):
    """the descent map: returns (s', sum |alpha_S|, max |beta| seen)"""
    h = n - 1
    lev, nodes, sg, d = analyse(s, n)
    d2 = list(d); tot = 0; mb = 0
    for kind, typ, X, S, direct, nch in nodes:
        a, b = special(S, h); aX, bX = special(X, h); mb = max(mb, abs(b), abs(bX))
        if a == 0: continue
        cand = [r for r in direct if (d2[r] > 0) == (a > 0) and d2[r] != 0]
        r = max(cand, key=lambda q: abs(d2[q]))
        if abs(d2[r]) <= abs(a): raise ValueError('no large run')
        d2[r] -= a; tot += abs(a)
    s2 = ''.join(('y' if g > 0 else 'Y') + ('x' * e if e > 0 else 'X' * (-e)) for g, e in zip(sg, d2))
    return s2, tot, mb, lev, max(nch for *_, nch in nodes)

if __name__ == '__main__':
    n = int(sys.argv[1])
    if sys.argv[2] == '--words':
        words = sys.argv[3].split(','); prev = None
    else:
        words = open(sys.argv[2]).read().split()
        prev = set(open(sys.argv[3]).read().split()) if len(sys.argv) > 3 else None
    st = Counter(); maxb = 0; maxch = 0; bad = []; img = Counter()
    for w in words:
        if w.count('y') + w.count('Y') == 11 and len(w) < 2 * n:   # W_E and the length-19 word: level 0 without long runs
            st['level0 short (skipped)'] += 1; continue
        try:
            s2, tot, mb, lev, mc = descend(w, n)
        except ValueError as e:
            bad.append((w, str(e))); continue
        maxb = max(maxb, mb); maxch = max(maxch, mc)
        okk = key_ok(s2, n - 1)
        inprev = (canon(s2) in prev) if prev is not None else None
        img[canon(s2)] += 1
        st[('level', lev, 'drop', tot, 'chi', chi(w), 'key ok at n-1', okk, 'in slice n-1', inprev)] += 1
    for k, v in sorted(st.items(), key=str): print(' ', k, v)
    print('n=%d: words %d, violations %d, max |beta| %d, max children per node %d' % (n, len(words), len(bad), maxb, maxch))
    for w, e in bad[:5]: print('  VIOLATION', w, e)
    if prev is not None:
        print('n=%d: images %d distinct, slice(n-1) %d words (%d of them short level 0, fixed), images = slice(n-1) minus the short words: %s; '
              'fibre sizes %s' % (n, len(img), len(prev), sum(1 for w in prev if len(w) < 2 * (n - 1)),
                                  set(img) == {w for w in prev if len(w) >= 2 * (n - 1)}, sorted(Counter(img.values()).items())))
