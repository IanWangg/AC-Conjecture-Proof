#!/usr/bin/env python3
"""Round 48, track en (research/round-48-en.md §4.1, Lemma 4.3): exact f1 membership test.
V is an f1-partner of R_n (V ~ R_n^eps in G = <x, y | W_E>) iff phi(V) is conjugate in Q = Z/5 * Z/2 to phi(R_n)^eps and
p(V) - q(V) = -eps (p, q = exponent sums of x, y), with phi: x -> a^3 b a^2 b a^3 b, y -> b a^2 (the frame of
experiments/round48_en_f1weights.py).  usage: python3 round48_en_f1test.py n WORDFILE  (one cyclic word per line, first field)
Prints the number of words passing, and as a control the number of single-letter mutants (each letter replaced by each other
letter, kept if freely and cyclically reduced) that pass."""
import sys
A = [('a', 3), ('b', 1), ('a', 2), ('b', 1), ('a', 3), ('b', 1)]
B = [('b', 1), ('a', 2)]
def inv(st): return [(g, -e) for g, e in reversed(st)]
IMG = {'x': A, 'X': inv(A), 'y': B, 'Y': inv(B)}
def red(word):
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
def phi(w): return red([s for c in w for s in IMG[c]])
def is_rot(a, b):
    if len(a) != len(b): return False
    if not a: return True
    d = a + a
    return any(d[i:i + len(b)] == b for i in range(len(a)))
def pq(w): return sum({'x': 1, 'X': -1}.get(c, 0) for c in w) - sum({'y': 1, 'Y': -1}.get(c, 0) for c in w)
def cyc_reduced(w):
    L = len(w)
    return L > 0 and all(not (w[i] != w[(i + 1) % L] and w[i].lower() == w[(i + 1) % L].lower()) for i in range(L))
def make_test(n):
    R = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
    N = cycred(phi(R)); Ni = cycred(red(inv(N)))
    def test(V):
        I = cycred(phi(V)); d = pq(V)
        return (d == -1 and is_rot(I, N)) or (d == 1 and is_rot(I, Ni))
    return test, R
if __name__ == '__main__':
    n = int(sys.argv[1]); words = [l.split()[0] for l in open(sys.argv[2]) if l.strip()]
    test, R = make_test(n)
    assert test(R) and test(''.join({'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}[c] for c in reversed(R)))
    ok = sum(1 for w in words if test(w))
    print(f'n = {n}: {ok} of {len(words)} words pass the f1 membership test (Lemma 4.3)')
    mut = 0; mpass = 0
    for w in words:
        for i in range(len(w)):
            for c in 'xXyY':
                if c == w[i]: continue
                v = w[:i] + c + w[i + 1:]
                if not cyc_reduced(v): continue
                mut += 1; mpass += test(v)
    print(f'control: {mpass} of {mut} single-letter mutants pass (a mutant changes p - q or the image)')
