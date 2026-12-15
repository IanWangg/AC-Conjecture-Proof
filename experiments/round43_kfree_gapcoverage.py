#!/usr/bin/env python3
"""Round 43 kfree: coverage of the small-K gaps of Round 39's model separations.

Round 39 (results/round39_collapse_models.txt) separates 103 collapse questions for every K >= K0 (K0 <= 8 here) by
local permutation models.  This script checks that every pair (question, K) with 2 <= K < K0 is covered by
  * an SU(3) point certificate (round42_kfree_pointsolve.py) whose words are the question's and which the
    independent checker round42_kfree_ivcheck.py reports OK, or
  * a PERM line whose words are the question's token words expanded at that K (z -> x^K, Z -> X^K, t -> y,
    T -> Y), checked by the coordinator checker experiments/round36_coord_sepcheck.py (its output must end in
    ALL OK and report every PERM line OK).
Usage: round43_kfree_gapcoverage.py QUESTIONS.json POINTS.jsonl IVCHECK.txt PERM.txt SEPCHECK.txt"""
import sys, json, re

qf, pf, ivf, permf, sepf = sys.argv[1:6]
Q = json.load(open(qf))
iv = open(ivf).read()
ivok = {(int(a), int(b)) for a, b in re.findall(r'^Q(\d+) K=(\d+) OK ', iv, re.M)}
nfail = len(re.findall(r' FAIL ', iv))
recs = {}   # (qi, K) -> words of the point certificate; ivcheck labels its lines by the same (qi, K)
for l in open(pf):
    d = json.loads(l)
    key = (int(d['qi']), int(d['K']))
    assert key not in recs, 'duplicate point certificate %s' % (key,)
    recs[key] = (d['W'], d['u'], d['v'])


def expand(w, K):
    return ''.join({'z': 'x' * K, 'Z': 'X' * K, 't': 'y', 'T': 'Y', 'x': 'x', 'X': 'X'}[c] for c in w)


perm = set()
for l in open(permf):
    if l.startswith('PERM '):
        f = l.split()
        perm.add((f[2], f[3], f[4]))
sep = open(sepf).read()
sep_ok = sep.strip().endswith('ALL OK')
nperm_ok = int(re.search(r'(\d+) PERM OK', sep).group(1)) if re.search(r'(\d+) PERM OK', sep) else 0
print('PERM lines: %d; sepcheck: %d PERM OK, ends with ALL OK: %s' % (len(perm), nperm_ok, sep_ok))
print('ivcheck: %d OK lines, %d FAIL' % (len(ivok), nfail))
tot = by_pt = by_perm = 0
missing = []
for i, q in enumerate(Q):
    words = (q['W'], q['u'], q['v'])
    for K in range(2, q['K0_round39']):
        tot += 1
        if recs.get((i, K)) == words and (i, K) in ivok:
            by_pt += 1
        elif (expand(q['W'], K), expand(q['u'], K), expand(q['v'], K)) in perm and sep_ok:
            by_perm += 1
        else:
            missing.append((i, q['shape'], q['a'], q['b'], K))
print('pairs (question, K) with 2 <= K < K0: %d; SU(3) points: %d; PERM: %d; missing: %d %s' % (
    tot, by_pt, by_perm, len(missing), missing[:20]))
ok = not missing and nfail == 0 and sep_ok and nperm_ok == len(perm)
print('GAP COVERAGE OK: all %d questions are covered for 2 <= K < K0 (Round 39 models cover K >= K0)' % len(Q) if ok
      else 'GAP COVERAGE NOT OK')
