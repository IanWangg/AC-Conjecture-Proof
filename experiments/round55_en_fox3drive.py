#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §1.6): driver for the Fox level-3 test (round55_en_foxlevel3.py) over many pairs.
For every pair 'W s t' of PAIRS it takes the transitive actions of G_W recorded as ACT lines in LI (output of a GAP
LowIndexSubgroupsFpGroup run, as in round55_en_lowidx.py / fox/*/li8.g), sorts them by group order, and runs the
level-3 test (numpy implementation round55_en_fox3np.py) for primes in PRIMES on each base of order <= MAXM, stopping at the first base and prime that separate
(t conjugate to neither s nor s^-1 in Q = G/K'K^l).  It writes the bases of the pair to OUTDIR/bases_<i>.txt (in the
sorted order, so that 'base b' refers to the b-th record of that file) and prints one line per pair:
    DRIVE i W s t  base b |M| n l l rankS r  K       (separated: certificate by round55_en_fox3cert.py)
    DRIVE i W s t  none  (bases tried, time)      (not separated by these bases and primes)
usage: round55_en_fox3drive.py PAIRS LI PRIMES MAXM OUTDIR [seconds per pair]"""
import sys, os, re, signal, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round55_en_foxlevel3 as F
import round55_en_fox3np as NP

class Timeout(Exception): pass
def alarm(sig, frm): raise Timeout()

pairs = [(p[0], p[1], t) for p in (ln.split() for ln in open(sys.argv[1]) if ln.strip()) for t in p[2:]]   # 'W s t1 t2 ...'
txt = open(sys.argv[2]).read().replace('\\\n', '').replace('\n', ' ')
primes = [int(p) for p in sys.argv[3].split(',')]
F.MAXM = int(sys.argv[4]); outdir = sys.argv[5]
limit = int(sys.argv[6]) if len(sys.argv) > 6 else 120
recs = {}
for r in re.split(r'(?=\bACT )', txt):
    if not r.startswith('ACT '): continue
    r = r.split('END')[0].strip()
    m = re.search(r"\border\s+(\d+)", r)
    recs.setdefault(r.split()[1], []).append((int(m.group(1)) if m else 10**9, r))
signal.signal(signal.SIGALRM, alarm)
for i, (W, s, t) in enumerate(pairs):
    rs = sorted(recs.get(W, []), key=lambda p: p[0])
    open(os.path.join(outdir, 'bases_%d.txt' % i), 'w').write(''.join(r + '\n' for _, r in rs))
    found = None; tried = 0; t0 = time.time()
    signal.alarm(limit)
    try:
        for b, (order, r) in enumerate(rs):
            if order > F.MAXM: break
            xs, ys = re.search(r'\bx\s*\[([^\]]*)\]\s*y\s*\[([^\]]*)\]', r).groups()
            gx = tuple(int(v) for v in xs.split(',')); gy = tuple(int(v) for v in ys.split(','))
            tried += 1
            for l in primes:
                res = NP.run([W], s, [t], gx, gy, l, F.MAXM)      # numpy implementation (same criterion)
                if res is None: break
                n, rankS, st = res
                if st in ('K', 'M'): found = (b, n, l, rankS, st); break
            if found: break
    except Timeout:
        pass
    signal.alarm(0)
    if found:
        print('DRIVE', i, W, s, t, ' base %d |M| %d l %d rankS %d  %s' % found, flush=True)
    else:
        print('DRIVE', i, W, s, t, ' none  (%d bases tried, %.0f s)' % (tried, time.time() - t0), flush=True)
