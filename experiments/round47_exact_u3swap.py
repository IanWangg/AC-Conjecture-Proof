# Round 47, track exact (research/round-47-exact.md sections 2.1 and 3.1): the U3SITE pairs of Round 46 through a strongly reduced
# Dehn-reduced conjugate u' of u (Theorem S applied to u').  Modes (run from a scratch directory with bin/dr2, bin/open42):
#   pairs CERT.gz ...            U3SITE pairs of Round 46's certify outputs -> lines "TAG W s L u lines"
#   ballin U3PAIRS               open42 --ballwords input: "W u CAP 400000 CAP", CAP = min(60, max(L, |u|) + 2m + 4), distinct (W, u)
#   swapball BALLOUT U3SCAN      BALLW lines re-centred on every strongly reduced ball word u' (LM = 3(n - P3) - 1), for dr2 compare
#   info U3PAIRS U3SCAN          runs "dr2 --full info W u' L" for every U3SITE row whose (W, u) has a strong u'; prints INFO blocks
#   mincapin INFOOUT             open42 --mincap input "W u v L 3000000" for every word v != u of DR2^full(u'; L); checks u in it
#   tally U3PAIRS MINCAPIN MINCAPOUT   certified pairs / lines per closure (every v joined to u at cap <= L)
import sys, os, gzip, subprocess, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from round47_exact_wordlib import *
DR2 = os.environ.get('DR2', 'bin/dr2')
mode = sys.argv[1]
if mode == 'pairs':
    for fn in sys.argv[2:]:
        tag = os.path.basename(fn).replace('round46_exact_full_', '').replace('.cert.gz', '')
        for ln in gzip.open(fn, 'rt'):
            if not ln.startswith('CERT2') or 'U3SITE' not in ln: continue
            f = ln.split(); d = {f[i]: f[i + 1] for i in range(1, len(f) - 1)}
            print(tag, d['W'], d['s'], d['L'], d['u'], d['lines'])
elif mode == 'ballin':
    seen = set()
    for t, W, s, L, u, ml in (l.split() for l in open(sys.argv[2])):
        if (W, u) in seen: continue
        seen.add((W, u)); R = Rel(W); cap = min(60, max(int(L), len(u)) + 2 * R.m + 4)
        print(f"{W} {u} {cap} 400000 {cap}")
elif mode == 'swapball':
    scan = {}
    for ln in open(sys.argv[3]):
        f = ln.split(); scan[(f[1], f[2])] = f[13:]
    for ln in open(sys.argv[2]):
        f = ln.split()
        if not f or f[0] != 'BALLW': continue
        for up in scan.get((f[1], f[2]), []):
            R = Rel(f[1]); g = f[:]; g[2] = up; g[4] = str(3 * (R.n - R.P[3]) - 1); print(' '.join(g))
elif mode == 'info':
    scan = {}
    for ln in open(sys.argv[3]):
        f = ln.split(); scan[(f[1], f[2])] = f[13:]
    done = set()
    for t, W, s, L, u, ml in (l.split() for l in open(sys.argv[2])):
        st = scan.get((W, u))
        if not st or (W, u, L) in done: continue
        done.add((W, u, L)); up = st[0]
        print(f"INFO {t} {W} {u} {L} {up}"); sys.stdout.flush()
        print(subprocess.run([DR2, '--full', 'info', W, up, L], capture_output=True, text=True).stdout, end=''); sys.stdout.flush()
elif mode == 'mincapin':
    blocks = []; cur = None
    for ln in open(sys.argv[2]):
        f = ln.split()
        if not f: continue
        if f[0] == 'INFO': cur = {'W': f[2], 'u': f[3], 'L': f[4], 'words': []}; blocks.append(cur)
        elif f[0] == 'u': cur['strong'] = f[3]
        elif f[0].isdigit(): cur['words'].append(f[1])
    c = collections.Counter()
    for b in blocks:
        cu = canon(b['u']); others = [w for w in b['words'] if w != cu]
        c[('strong', b.get('strong'))] += 1; c[('u in DR2(u\')', cu in b['words'])] += 1; c[('others', len(others))] += 1
        for w in others: print(f"{b['W']} {b['u']} {w} {b['L']} 3000000")
    print('# mincapin', dict(c), file=sys.stderr)
elif mode == 'tally':
    need = collections.defaultdict(set)
    for ln in open(sys.argv[3]):
        W, u, v, L, _ = ln.split(); need[(W, u, int(L))].add(v)
    mincap = {}
    for ln in open(sys.argv[4]):
        if not ln.startswith('MINCAP'): continue
        f = ln.split(); mc = f[f.index('mincap') + 1]
        if mc.isdigit(): mincap[(f[2], f[4], f[6])] = int(mc)
    # certified at L: every word v != u of DR2^full(u'; L) joined to u at a cap <= L
    ok = {k for k, vs in need.items() if all(mincap.get((k[0], k[1], v), 10 ** 9) <= k[2] for v in vs)}
    tot = collections.Counter()
    for t, W, s, L, u, ml in (l.split() for l in open(sys.argv[2])):
        k = 'certified' if (W, u, int(L)) in ok else 'open'
        tot[(t, k, 'pairs')] += 1; tot[(t, k, 'lines')] += int(ml)
        if k == 'certified': print('U3CERT', t, 'W', W, 's', s, 'L', L, 'u', u, 'lines', ml)
    for k in sorted(tot): print('#', *k, tot[k])
    print('# total certified pairs', sum(v for k, v in tot.items() if k[1] == 'certified' and k[2] == 'pairs'),
          'lines', sum(v for k, v in tot.items() if k[1] == 'certified' and k[2] == 'lines'))
