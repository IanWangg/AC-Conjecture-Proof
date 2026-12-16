# sigma = 3 sample: Dehn-reduced ball words of length <= L against DR2^full(u; L) (which Theorem S certifies below 3(n - P3)).
import sys, subprocess, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from round47_exact_wordlib import *
B = os.environ.get('DR2', 'bin/dr2')
tot = collections.Counter(); cache = {}
for ln in open(sys.argv[1]):
    if not ln.startswith('BALLW'): continue
    f = ln.split(); W, u, cap, LM, full = f[1], f[2], int(f[3]), int(f[4]), f[6]
    if W not in cache: cache[W] = Rel(W)
    R = cache[W]; t3 = 3 * (R.n - R.P[3])
    A = {canon(w) for w in f[11:] if len(w) <= LM and R.dehn_reduced(w)}
    out = subprocess.run([B, '--full', '--steps', '50000000', 'info', W, u, str(LM)], capture_output=True, text=True, timeout=900).stdout
    D = set(); strong = None
    for l in out.strip().split('\n'):
        g = l.split()
        if g and g[0] == 'u': strong = g[3]
        if len(g) >= 2 and g[0].isdigit(): D.add(g[1])
    ballonly = sorted(A - D, key=len); enumonly = sorted(D - A, key=len)
    hi = [w for w in A if len(w) >= t3]
    tot['lines'] += 1; tot['strong u'] += (strong == '1'); tot['ball at budget'] += (full == '1')
    tot['ball words >= 3(n-P3)'] += len(hi); tot['lines with ball-only'] += bool(ballonly)
    tot['lines with a ball word >= 3(n-P3)'] += bool(hi)
    print('S3CMP', W, u, 'L', LM, '3(n-P3)', t3, 'cap', cap, 'full', full, 'strong', strong, 'ball', len(A), 'dr2', len(D),
          'ball>=3(n-P3)', len(hi), 'ball-only', len(ballonly), ' '.join(ballonly), '| enum-only', len(enumonly))
    sys.stdout.flush()
print('# s3cmp', dict(tot))
