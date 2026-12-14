#!/usr/bin/env python3
"""Round 37, track uniform: pool the separated cross-family cases of Rounds 35-36 and classify them by relator shape.

Sources (all separated): certificates/round36_fthree_{f3,f3b20,f3re,f3b21,v20c,r35}_famsep.txt (CASE/SEP lines),
results/round36_torus_famsep.txt (CASES blocks + 'SEPARATED by' lines), results/round36_coord_torus_undecided.txt
(MAT/PERM/FTHREE lines) and, separately, the synthetic W2_k cases of results/round36_fthree_fam2.txt.
Distinct case = (W up to rotation/inversion, {u, v} up to rotation/inversion).
Shape of W (frame: x carries the longest power run): cyclic syllable sequence x^a1 y^b1 ... ; with K = max|a_i|, exponents |a_i| >= max(2, K-1) are written
+-K / +-(K-1); canonical over rotations, inversion and the sign changes of x, y.
Usage: python3 experiments/round37_uniform_classify.py [--fam2]
"""
import re, sys, os
from collections import Counter, defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def red(w):
    s = []
    for c in w:
        if s and s[-1] == INV[c]: s.pop()
        else: s.append(c)
    return ''.join(s)
def cred(w):
    w = red(w)
    while len(w) > 1 and w[0] == INV[w[-1]]: w = w[1:-1]
    return w
def winv(w): return ''.join(INV[c] for c in reversed(w))
def ckey(w):
    w = cred(w)
    cands = []
    for v in (w, winv(w)):
        cands += [v[i:] + v[:i] for i in range(len(v))]
    return min(cands) if cands else ''
SIGNED = []
for sw in (False, True):
    for sx in (1, -1):
        for sy in (1, -1):
            def f(w, sw=sw, sx=sx, sy=sy):
                out = []
                for c in w:
                    g = c.lower(); e = 1 if c == g else -1
                    if sw: g = 'y' if g == 'x' else 'x'
                    e *= sx if g == 'x' else sy
                    out.append(g if e > 0 else g.upper())
                return ''.join(out)
            SIGNED.append(f)
def syll(w):
    s = []
    for c in w:
        g = c.lower(); e = 1 if c == g else -1
        if s and s[-1][0] == g: s[-1][1] += e
        else: s.append([g, e])
    if len(s) > 1 and s[0][0] == s[-1][0]:
        s[0][1] += s[-1][1]; s.pop()
    return [tuple(t) for t in s if t[1] != 0]
def shape(W):
    best = None
    w0 = cred(W)
    kx = max([abs(e) for g, e in syll(w0) if g == 'x'] or [0]); ky = max([abs(e) for g, e in syll(w0) if g == 'y'] or [0])
    frames = SIGNED[:4] if kx >= ky else SIGNED[4:]     # x carries the longest power run (no swap unless y does)
    for f in frames:
        w = cred(f(W))
        for v in (w, winv(w)):
            sy = syll(v)
            if not sy: continue
            K = max(abs(e) for g, e in sy if g == 'x') if any(g == 'x' for g, e in sy) else 0
            def enc(g, e):
                if g == 'x' and K >= 2 and abs(e) >= max(2, K - 1):
                    return ('+' if e > 0 else '-') + ('K' if abs(e) == K else 'K-1')
                return str(e)
            toks = [g + enc(g, e) for g, e in sy]
            n = len(toks)
            for i in range(n):
                if not toks[i].startswith('x'): continue
                rot = ' '.join(toks[i:] + toks[:i])
                cand = (rot, K)
                if best is None or cand[0] < best[0]: best = cand
    return best
cases = {}   # key -> dict
def add(src, cand, W, u, v, sep):
    k = (ckey(W), tuple(sorted((ckey(u), ckey(v)))))
    d = cases.setdefault(k, {'W': W, 'u': u, 'v': v, 'src': set(), 'cand': set(), 'sep': set()})
    d['src'].add(src); d['cand'].add(cand); d['sep'].add(sep)
FT = {'f3': 'F3', 'f3b20': 'F3', 'f3re': 'F3', 'f3b21': 'F3', 'v20c': 'V20c', 'r35': 'r35'}
for f, cand in FT.items():
    path = os.path.join(ROOT, 'certificates', 'round36_fthree_%s_famsep.txt' % f)
    cl = {}; sp = {}
    for l in open(path):
        t = l.split()
        if not t: continue
        if t[0] == 'CASE': cl[t[1]] = t[2:5]
        elif t[0] == 'SEP': sp[t[1]] = '%s%s' % (t[2], t[3]) if t[2] == 'perm' else 'cover%s/l%s' % (t[3], t[4])
        elif t[0] == 'SL2SEP': sp[t[1]] = 'SL2'
    for n, (W, u, v) in cl.items():
        c = cand
        if f == 'r35':
            c = 'r35'
        add('fthree_' + f, c, W, u, v, sp.get(n, '?'))
# torus famsep: CASES blocks and SEPARATED lines
tf = open(os.path.join(ROOT, 'results', 'round36_torus_famsep.txt')).read()
tcases = {}
for m in re.finditer(r'\["([^"]+)", "([^"]+)", "([^"]+)", "([^"]+)"\]', tf):
    tcases[m.group(1)] = (m.group(2), m.group(3), m.group(4))
for m in re.finditer(r'^\s+(\S+): SEPARATED by (.+?) \(', tf, re.M):
    n = m.group(1)
    if n in tcases:
        W, u, v = tcases[n]
        cand = n.split('_')[1] if n.startswith('run_') else '?'
        add('torus', cand.upper(), W, u, v, 'GAP:' + m.group(2).replace(' ', ''))
for l in open(os.path.join(ROOT, 'results', 'round36_coord_torus_undecided.txt')):
    t = l.split('#')[0].split()
    if not t or t[0] not in ('MAT', 'PERM', 'FTHREE'): continue
    kind, cls, W, u, v = t[:5]
    sep = {'MAT': lambda: 'MAT:%s%s' % (t[5], t[6]), 'PERM': lambda: 'perm%s' % t[5], 'FTHREE': lambda: 'FTHREE'}[kind]()
    add('coord', cls, W, u, v, sep)
if '--fam2' in sys.argv:
    cl = {}; sp = {}
    for l in open(os.path.join(ROOT, 'results', 'round36_fthree_fam2.txt')):
        t = l.split()
        if not t: continue
        if t[0] == 'CASE': cl[t[1]] = t[2:5]
        elif t[0] == 'SEP': sp[t[1]] = '%s%s' % (t[2], t[3])
    for n, (W, u, v) in cl.items(): add('fam2', 'W2synthetic', W, u, v, sp[n])
print('# distinct cases:', len(cases))
print('# by source:', Counter(s for d in cases.values() for s in d['src']))
# separator statistics (first separator recorded per case)
def sepclass(s):
    s = sorted(s)[0]
    m = re.match(r'(perm|cover)(\d+)', s)
    if m: return '%s deg<=%s' % (m.group(1), '7' if int(m.group(2)) <= 7 else m.group(2))
    return re.sub(r'\d+$', '', s) if s.startswith('MAT') else s.split('(')[0]
print('# separators:', Counter(sepclass(d['sep']) for d in cases.values()).most_common())
fam = defaultdict(list)
for k, d in cases.items():
    sh = shape(d['W'])
    fam[sh[0]].append((sh[1], d))
rows = sorted(fam.items(), key=lambda kv: -len(kv[1]))
print('# relator shapes: %d distinct; top 30 (cases, distinct K, candidates):' % len(rows))
for sh, lst in rows[:30]:
    Ks = sorted(set(K for K, d in lst)); cands = sorted(set(c for K, d in lst for c in d['cand']))
    print('SHAPE %4d  K=%-12s cands=%-28s %s' % (len(lst), ','.join(map(str, Ks)), ','.join(cands), sh))
multiK = [(sh, lst) for sh, lst in rows if len(set(K for K, d in lst)) >= 2]
print('# shapes met with >= 2 distinct K (parametrised families across bounds/candidates): %d, covering %d cases' %
      (len(multiK), sum(len(l) for s, l in multiK)))
for sh, lst in multiK[:40]:
    Ks = sorted(set(K for K, d in lst)); cands = sorted(set(c for K, d in lst for c in d['cand']))
    print('MULTIK %4d  K=%-12s cands=%-28s %s' % (len(lst), ','.join(map(str, Ks)), ','.join(cands), sh))
