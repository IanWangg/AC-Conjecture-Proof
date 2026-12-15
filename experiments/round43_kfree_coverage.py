#!/usr/bin/env python3
"""Round 43 kfree: coverage check "every K >= 2" for a K-free separation.

Checks that (a) the grid certificate and every point certificate carry exactly the words (W, u, v) of the
question, (b) the point certificates cover exactly K = 2, ..., K0 - 1, (c) the independent point checker's output
(round42_kfree_ivcheck.py) has an OK line for each of these K and no FAIL line, and (d) both grid checkers' outputs
(round42_kfree_pmcheck.py and round43_kfree_ballcheck.py) state the bound "for every K >= K0" with the same K0.
Usage: round43_kfree_coverage.py QUESTIONS.json qi GRID.json POINTS.jsonl IVCHECK.txt PMCHECK.txt BALLCHECK.txt"""
import sys, json, re

qs, qi, grid, pts, iv, pm, bc = sys.argv[1:8]
q = json.load(open(qs))[int(qi)]
words = (q['W'], q['u'], q['v'])
G = json.load(open(grid))
ok = (G['W'], G['u'], G['v']) == words
print('grid words match the question:', ok)
m1 = re.search(r'CERTIFIED: for every K >= (\d+)', open(pm).read())
m2 = re.search(r'INDEPENDENTLY VERIFIED: for every K >= (\d+)', open(bc).read())
K0 = int(m1.group(1)) if m1 else None
ok &= m1 is not None and m2 is not None and int(m2.group(1)) == K0
print('pmcheck K0 = %s, ballcheck K0 = %s' % (m1 and m1.group(1), m2 and m2.group(1)))
Ks = []
for l in open(pts):
    d = json.loads(l)
    ok &= (d['W'], d['u'], d['v']) == words
    Ks.append(d['K'])
need = list(range(2, K0)) if K0 else []
print('point certificates: %d, K = 2..K0-1 exactly: %s' % (len(Ks), sorted(Ks) == need))
ok &= sorted(Ks) == need
txt = open(iv).read()
ivK = sorted(int(k) for k in re.findall(r'^Q\d+ K=(\d+) OK ', txt, re.M))
print('ivcheck OK lines for K = 2..K0-1: %s; FAIL lines: %d' % (ivK == need, txt.count(' FAIL ')))
ok &= ivK == need and ' FAIL ' not in txt
print('COVERAGE OK: every K >= 2 is covered (points for 2 <= K < %s, grid for K >= %s)' % (K0, K0) if ok
      else 'COVERAGE NOT OK')
