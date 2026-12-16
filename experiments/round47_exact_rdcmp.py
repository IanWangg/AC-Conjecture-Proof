# Compare the random-descent partner sets (RD lines) with DR2^full(u; LM) from bin/dr2 --full info (run here, one call per line).
import sys, subprocess, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from round47_exact_wordlib import *
B = os.environ.get('DR2', 'bin/dr2')
tot = collections.Counter()
for ln in open(sys.argv[1]):
    f = ln.split()
    if not f or f[0] != 'RD': continue
    W, u, LM = f[1], f[2], int(f[3]); found = [x.split(':')[0] for x in f[5:]]
    try:
        out = subprocess.run([B, '--full', '--steps', sys.argv[2] if len(sys.argv) > 2 else '50000000', 'info', W, u, str(LM)],
                             capture_output=True, text=True, timeout=600).stdout
    except subprocess.TimeoutExpired:
        tot['timeout'] += 1; print('RDCMP', W, u, 'TIMEOUT'); continue
    lines = out.strip().split('\n'); dr = set()
    for l in lines[2:]:
        g = l.split()
        if len(g) >= 2 and g[0].isdigit(): dr.add(g[1])
    if 'BudgetHit' in out or len(lines) < 2: tot['budget/err'] += 1
    miss = [w for w in found if w not in dr]
    tot['lines'] += 1; tot['found words'] += len(found); tot['nontrivial lines'] += (len(found) > 1)
    if miss: tot['RD-ONLY lines'] += 1
    print('RDCMP', W, u, 'LM', LM, 'rd', len(found), 'dr2', len(dr), 'rd-only', len(miss), ' '.join(miss)); sys.stdout.flush()
print('# rdcmp', dict(tot))
