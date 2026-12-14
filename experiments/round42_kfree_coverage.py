#!/usr/bin/env python3
"""Round 42, track kfree: coverage check for Q8, Q9, Q107 (every K >= 2).

Reads the question data (Q.json from experiments/round40_kfree_questions.py), the replay output of the grid
certificates (experiments/round42_kfree_pmcheck.py, one 'question ...' line and one 'CERTIFIED: for every K >= K0'
line per certificate), the point certificates (certificates/round42_kfree_points.jsonl, checked by
experiments/round42_kfree_ivcheck.py and experiments/round42_kfree_pointcheck.py) and the PERM lines
(certificates/round42_kfree_perm.txt, checked by experiments/round36_coord_sepcheck.py).  It checks that the words
in every certificate are the question's words (token words, or their K-expansion for PERM lines) and that every
K >= 2 is covered.  It does not re-run the certificates: run the three checkers first.
Usage: round42_kfree_coverage.py Q.json PMCHECK_OUTPUT POINTS.jsonl PERM.txt IVCHECK_OUTPUT"""
import sys, json, re

def expand(w, K):
    return ''.join({'z': 'x' * K, 'Z': 'X' * K, 't': 'y', 'T': 'Y', 'x': 'x', 'X': 'X'}[c] for c in w)

def main():
    Q = json.load(open(sys.argv[1]))
    qd = {i: (Q[i]['W'], Q[i]['u'], Q[i]['v']) for i in (8, 9, 107)}
    K0 = {}
    cur = None
    for l in open(sys.argv[2]):
        m = re.match(r'question (\d+): W = (\w+), u = (\w+), v = (\w+)', l)
        if m:
            cur = int(m.group(1))
            assert (m.group(2), m.group(3), m.group(4)) == qd[cur], ('grid words differ from the question', cur)
        m = re.match(r'CERTIFIED: for every K >= (\d+),', l)
        if m:
            K0[cur] = int(m.group(1))
    ivok = any(l.startswith('ALL OK') for l in open(sys.argv[5]))
    assert ivok, 'interval check output does not say ALL OK'
    pts = {i: set() for i in qd}
    for l in open(sys.argv[3]):
        r = json.loads(l)
        assert (r['W'], r['u'], r['v']) == qd[r['qi']], ('point words differ', r['qi'], r['K'])
        pts[r['qi']].add(r['K'])
    perm = {i: set() for i in qd}
    for l in open(sys.argv[4]):
        if not l.startswith('PERM'):
            continue
        f = l.split()
        W, u, v = f[2], f[3], f[4]
        for i, (tw, tu, tv) in qd.items():
            for K in range(2, 200):
                if (expand(tw, K), expand(tu, K), expand(tv, K)) == (W, u, v):
                    perm[i].add(K)
    allok = True
    for i in (8, 9, 107):
        k0 = K0.get(i)
        miss = [K for K in range(2, k0) if K not in pts[i] and K not in perm[i]] if k0 else ['no grid']
        print('Q%d: grid for every K >= %s; SU(3) point certificates at K = %s; PERM at K = %s; uncovered K >= 2: %s'
              % (i, k0, sorted(K for K in pts[i] if k0 and K < k0) or '-', sorted(perm[i]) or '-', miss or 'none'))
        allok = allok and k0 is not None and not miss
    print('COVERED: every K >= 2 for Q8, Q9, Q107' if allok else 'NOT COVERED')

main()
