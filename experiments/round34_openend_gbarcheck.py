#!/usr/bin/env python3
"""Round 34, track openend: independent check of the HUBSEP lines of round34_openend_open.cpp.
A HUBSEP line "HUBSEP W s t R ... Gbar=Z/P*Z/Q syllable lengths a vs b" claims: W = x^P y^Q literally, and the cyclic
syllable lengths of s and t in Gbar = <x,y | x^P, y^Q> = Z/P * Z/Q are a and b with a != b.  Since x^P is central
in G_W = <x,y | x^P y^Q>, Gbar is a quotient of G_W; conjugate elements of a free product (and an element and its
inverse) have equal cyclic syllable length, so a != b proves that s is not conjugate to t^{+-1} in G_W.
This script recomputes a and b from the words (own code) and checks W, a, b and a != b.
Usage: python3 round34_openend_gbarcheck.py FILE [FILE ...]"""
import sys, re

def syllables(w):
    out = []  # list of [letter, exponent]
    for c in w:
        l, e = c.lower(), (1 if c.islower() else -1)
        if out and out[-1][0] == l:
            out[-1][1] += e
        else:
            out.append([l, e])
    return out

def cyc_len(w, P, Q):
    mod = {'x': P, 'y': Q}
    s = [[l, e % mod[l]] for l, e in syllables(w)]
    changed = True
    while changed:
        changed = False
        t = []
        for l, e in s:
            if e % mod[l] == 0:
                changed = True
                continue
            if t and t[-1][0] == l:
                t[-1][1] = (t[-1][1] + e) % mod[l]
                changed = True
                if t[-1][1] == 0:
                    t.pop()
            else:
                t.append([l, e])
        s = t
        if len(s) >= 2 and s[0][0] == s[-1][0]:
            s[0][1] = (s[0][1] + s[-1][1]) % mod[s[0][0]]
            s.pop()
            changed = True
    return len(s)

ok = bad = 0
for fn in sys.argv[1:]:
    for line in open(fn):
        if not line.startswith('HUBSEP'):
            continue
        p = line.split()
        W, s, t = p[1], p[2], p[3]
        m = re.search(r'Gbar=Z/(\d+)\*Z/(\d+) syllable lengths (\d+) vs (\d+)', line)
        P, Q, a, b = map(int, m.groups())
        good = (W == 'x' * P + 'y' * Q) and cyc_len(s, P, Q) == a and cyc_len(t, P, Q) == b and a != b
        if good:
            ok += 1
        else:
            bad += 1
            print('FAIL', line.strip()[:200])
print('HUBSEP lines checked: %d confirmed, %d failed' % (ok, bad))
