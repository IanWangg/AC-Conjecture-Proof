#!/usr/bin/env python3
"""Token lifts (z = x^K) of the 18 cases of the eight two-K NOSHAPE shapes (Round 41, Question 3): relator from the
shape, pair from the pair templates; literal x-exponents n are lifted as n = aK + b with a = round(n/K).
Checks that the lift at the case K expands to words freely conjugate to the case's (u, v) up to inversion/swap.
Usage: nslift.py noshape8.json OUT.json"""
import sys, json, re
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def red(w):
    s = []
    for c in w:
        if s and s[-1] == INV[c]: s.pop()
        else: s.append(c)
    return ''.join(s)
def cyc(w):
    w = red(w)
    while len(w) > 1 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w
def inv(w):
    return ''.join(INV[c] for c in reversed(w))
def fconj(a, b):
    a, b = cyc(a), cyc(b)
    return len(a) == len(b) and a in b + b
def parse(tem, K):
    """tokens for a template like 'x+(K) y-1 x-(K-1) y2' or 'x+K-1 y-2 x-K-1'"""
    res = []
    for t in tem.split():
        g, e = t[0], t[1:]
        if g == 'y':
            n = int(e); res.append(('t' if n > 0 else 'T') * abs(n)); continue
        m = re.fullmatch(r'([+-])\((K)([+-]\d+)?\)', e)
        if m:   # x+(K+c) or x-(K+c): sign applies to the whole bracket
            s = 1 if m.group(1) == '+' else -1
            c = int(m.group(3)) if m.group(3) else 0
            a, b = s, s * c
        else:
            m = re.fullmatch(r'([+-])K([+-]\d+)?', e)
            if m:   # shape notation (round39_collapse_lib.shape_word): x+K-1 means K-1, x-K-1 means -(K-1)
                a = 1 if m.group(1) == '+' else -1
                b = a * int(m.group(2)) if m.group(2) else 0
            else:
                n = int(e); a = round(n / K); b = n - a * K
        res.append(('z' if a > 0 else 'Z') * abs(a) + ('x' if b > 0 else 'X') * abs(b))
    return ''.join(res)
def expand(w, K):
    return red(''.join({'z': 'x' * K, 'Z': 'X' * K, 't': 'y', 'T': 'Y', 'x': 'x', 'X': 'X'}[c] for c in w))
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from round39_collapse_lib import load_classification
g, rows = load_classification()
D = json.load(open(sys.argv[1])); out = []
for c in D:
    K = c['K']
    W = parse(c['sh'], K); u = parse(c['pr'][0], K); v = parse(c['pr'][1], K)
    f = g['SIGNED'][c['fi']]
    cW, cu, cv = f(c['W']), f(c['u']), f(c['v'])
    eW = fconj(expand(W, K), cW) or fconj(inv(expand(W, K)), cW)
    pu = [fconj(expand(u, K), w) or fconj(inv(expand(u, K)), w) for w in (cu, cv)]
    pv = [fconj(expand(v, K), w) or fconj(inv(expand(v, K)), w) for w in (cu, cv)]
    out.append(dict(shape=c['shape'], K=K, sh=c['sh'], pr=c['pr'], W=W, u=u, v=v, Wok=eW, u_matches=pu, v_matches=pv,
                    case_u=c['u'], case_v=c['v'], case_W=c['W']))
    print(c['shape'], K, W, u, v, 'W', eW, 'u', pu, 'v', pv)
json.dump(out, open(sys.argv[2], 'w'), indent=1)
