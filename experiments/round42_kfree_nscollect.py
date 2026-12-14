#!/usr/bin/env python3
"""Collect the outputs of round42_kfree_nsrun.sh (work directory WORK) into REPO/certificates/round42_kfree_ns* and print
a per-family coverage table.  Usage: round42_kfree_nscollect.py WORK REPO
A family counts as separated for every K >= 2 only if (a) its pmcheck output names exactly the family's (W, u, v) and
says CERTIFIED for every K >= K0, (b) its point file passed round42_kfree_ivcheck.py (ALL OK) and every point line has
the family's (W, u, v), and (c) every K in [2, K0) has a point or a PERM line that passed round36_coord_sepcheck.py."""
import json, re, os, shutil, sys
S = sys.argv[1]   # work directory of round42_kfree_nsrun.sh
R = sys.argv[2]   # repository root
Q = json.load(open(os.path.join(S, 'nsQ.json')))
def expand(w, K):
    return ''.join({'z': 'x' * K, 'Z': 'X' * K, 't': 'y', 'T': 'Y', 'x': 'x', 'X': 'X'}[c] for c in w)
rows = []; pts_out = []; perm_out = []
for i in range(len(Q)):
    pm = os.path.join(S, 'pm_%d.txt' % i)
    if not os.path.exists(pm):
        rows.append((i, None, 'no certified grid (grid failed or not attempted; see the run log)')); continue
    txt = open(pm).read()
    m = re.search(r'CERTIFIED: for every K >= (\d+)', txt)
    if not m:
        rows.append((i, None, 'grid not certified')); continue
    qline = 'question %d: W = %s, u = %s, v = %s ' % (i, Q[i]['W'], Q[i]['u'], Q[i]['v'])
    assert txt.startswith(qline), (i, txt.split('\n')[0])
    K0 = int(m.group(1))
    shutil.copy(os.path.join(S, 'gr_%d.json' % i), os.path.join(R, 'certificates/round42_kfree_ns%d_grid.json' % i))
    ptsK = set(); ivok = False
    pf = os.path.join(S, 'pts_%d.jsonl' % i); ivf = os.path.join(S, 'iv_%d.txt' % i)
    if os.path.exists(pf) and os.path.exists(ivf) and open(ivf).read().strip().split('\n')[-1].startswith('ALL OK'):
        ivok = True
        for l in open(pf):
            r = json.loads(l)
            assert (r['W'], r['u'], r['v']) == (Q[i]['W'], Q[i]['u'], Q[i]['v'])
            ptsK.add(r['K']); pts_out.append(l if l.endswith('\n') else l + '\n')
    permK = set()
    pp = os.path.join(S, 'perm_%d.txt' % i); pc = os.path.join(S, 'permcheck_%d.txt' % i)
    if os.path.exists(pp) and os.path.exists(pc) and 'ALL OK' in open(pc).read():
        for l in open(pp):
            if l.startswith('PERM'):
                f = l.split(); K = int(f[1].split('_K')[1])
                assert (f[2], f[3], f[4]) == (expand(Q[i]['W'], K), expand(Q[i]['u'], K), expand(Q[i]['v'], K))
                permK.add(K); perm_out.append(l)
    unc = [K for K in range(2, K0) if K not in ptsK and K not in permK]
    rows.append((i, K0, sorted(ptsK), sorted(permK), 'ivcheck ALL OK' if ivok else 'points not checked', unc))
with open(os.path.join(R, 'certificates/round42_kfree_ns_points.jsonl'), 'w') as f:
    f.writelines(pts_out)
with open(os.path.join(R, 'certificates/round42_kfree_ns_perm.txt'), 'w') as f:
    f.write('# Round 42 kfree: PERM lines for NOSHAPE family questions (certificates/round42_kfree_ns_questions.json) at small K\n')
    f.write('# without an SU(3) point certificate; GAP LowIndexSubgroupsFpGroup coset actions (experiments/round42_kfree_permsearch.py).\n')
    f.write('# Check: python3 experiments/round36_coord_sepcheck.py certificates/round42_kfree_ns_perm.txt\n')
    f.writelines(perm_out)
for r in rows:
    i = r[0]
    if r[1] is None:
        print('family %d (shape %d, case K = %d): %s -> uniform status OPEN' % (i, Q[i]['shape'], Q[i]['K'], r[2])); continue
    i, K0, pK, cK, st, unc = r
    print('family %d (shape %d, case K = %d): grid for every K >= %d; SU(3) points at %d values of K in [2, %d) (%s); PERM at K = %s; '
          'uncovered K >= 2: %s -> %s' % (i, Q[i]['shape'], Q[i]['K'], K0, len(pK), K0, st, cK or '-', unc or 'none',
          'SEPARATED FOR EVERY K >= 2' if (not unc and st.startswith('ivcheck')) else 'not complete'))
