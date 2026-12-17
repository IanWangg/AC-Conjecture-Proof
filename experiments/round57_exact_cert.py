#!/usr/bin/env python3
"""Round 57, track exact (research/round-57-exact.md section 1): per-pair verdicts and certificate records for the U3SITE pairs
(V20b bwl 27 at L = 27: 70 pairs; V20b bwl 25 and bwl 26 at lambda3 = 5, L = 26: 21 pairs each, the same 21 (W, u)).

usage: round57_exact_cert.py SWAPIN SWAP6 SWAPW6 CHECK DR2B27 DR2B2526 [--sep F...] [--perm F...] [--cert OUT]

A pair (W, u) of these files is CERT-U3SWAP when
  * CHECK (round57_exact_check.py) says OK: C(7), 2 P2 < n, u Dehn-reduced, sigma_max = 3, tau_max = 1;
  * tau = 0, sigma <= 2: DR2^full with the U3SITE stop removed is EXACT1 (CERT3 line 'DR2<=L 1 ... CAND3 U3IGN'; Round 53 for
    bwl 27 (results/round53_exact_u3.txt), this round for bwl 25 / 26);
  * tau = 1, sigma <= 2: the swapped tiling test (round57_exact_swap.py, SWAP=1 SWAPEXTRA=4, doubled budget 6) DROPs both u and
    u^-1, in the run without Lemma W (SWAP6) -- the run with Lemma W (SWAPW6) is listed too and must agree;
  * sigma = 3, tau <= 1: bwl 27: Round 55 section 5.3 (closed on all 70 pairs); bwl 25 / 26: every weak C3 candidate (NEW3 words of
    the DR2B2526 CERT3 line, CAND3 complete) has an SLSEP line (Lemma SL) or a SEP line (permutation action).
Verdict lines 'U3C CERT|OPEN tag W u lines k ...'; the records (--cert) hold the CHECK line, the CERT3 header (without NEW3 words),
the two swap verdicts per run, and for bwl 25 / 26 one SLSEP / SEP line per weak C3 candidate."""
import sys, collections, gzip

def opn(fn): return gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)

def inv(w): return w[::-1].swapcase()

pos = []; grp = {'--sep': [], '--perm': [], '--cert': []}; cur = None
for x in sys.argv[1:]:
    if x in grp: cur = x; continue
    (grp[cur] if cur else pos).append(x)
swapin, swap6, swapw6, check, dr27, dr2526 = pos[:6]

def swapres(fn):
    r = {}
    for ln in opn(fn):
        f = ln.split()
        if f and f[0] in ('KEEP', 'DROP', 'LIMIT', 'HANG'): r[(f[2], f[4], f[6])] = f[0]
    return r
S6, SW6 = swapres(swap6), swapres(swapw6)
chk = {}
for ln in opn(check):
    f = ln.split()
    if f and f[0] in ('OK', 'FAIL'): chk[(f[1], f[3], f[5])] = (f[0], ln.rstrip('\n'))
def dr2(fn):
    d = {}
    for ln in opn(fn):
        f = ln.split()
        if f and f[0] == 'CERT3':
            W = f[2]; u = f[f.index('u') + 1]
            d[(W, u)] = (' '.join(x for x in f if not x.startswith('NEW3:')), [x[5:] for x in f if x.startswith('NEW3:')],
                         'DR2<=L' in f and f[f.index('DR2<=L') + 1] == '1' and 'CAND3' in f and 'U3IGN' in f and 'SKIP-BUDGET' not in f)
    return d
D27, D2526 = dr2(dr27), dr2(dr2526)
sep = {}; perm = {}
for fn in grp['--sep']:
    for ln in opn(fn):
        f = ln.split()
        if f and f[0] == 'SLSEP': sep[(f[2], f[4], f[6])] = ln.rstrip('\n')
for fn in grp['--perm']:
    for ln in opn(fn):
        f = ln.split()
        if f and f[0] == 'SEP': perm[(f[2], f[4], f[6])] = ln.rstrip('\n')
cert = open(grp['--cert'][0], 'w') if grp['--cert'] else None
if cert:
    cert.write('# Round 57 exact: U3SITE pairs certified exact with the swapped tiling test (research/round-57-exact.md section 1)\n'
               '# record: ## CERT-U3SWAP tag W u L lines; the round57_exact_check.py line; the CERT3 line of DR2^full without the U3SITE stop\n'
               '# (tau = 0, sigma <= 2; NEW3 words omitted); SWAP6 / SWAPW6: the swapped test on u and u^-1 at doubled budget 6 without /\n'
               '# with Lemma W (tau = 1, sigma <= 2); sigma = 3: bwl 27 by Round 55 section 5.3, bwl 25 / 26 one SLSEP / SEP line per weak C3 word\n')
tot = collections.Counter()
for ln in opn(swapin):
    f = ln.split()
    if not f or f[0] != 'CERT3': continue
    tag, W = f[1], f[2]; u = f[f.index('u') + 1]; k = int(f[f.index('lines') + 1]); L = 27 if tag == 'b27' else 26
    why = []
    c = chk.get((tag, W, u), ('MISSING', ''))
    if c[0] != 'OK': why.append('check:' + c[0])
    D = D27 if tag == 'b27' else D2526
    if (W, u) not in D or not D[(W, u)][2]: why.append('dr2')
    s6 = (S6.get((W, u, u), '?'), S6.get((W, u, inv(u)), '?')); w6 = (SW6.get((W, u, u), '?'), SW6.get((W, u, inv(u)), '?'))
    if s6 != ('DROP', 'DROP'): why.append('swap6:%s/%s' % s6)
    if w6 != ('DROP', 'DROP') and s6 == ('DROP', 'DROP'): why.append('swapW6-disagrees')
    s3 = 'R55'
    if tag != 'b27':
        cnt = collections.Counter('SLSEP' if (W, u, v) in sep else 'SEP' if (W, u, v) in perm else 'OPEN' for v in D[(W, u)][1])
        s3 = dict(cnt)
        if 'OPEN' in cnt: why.append('s3:%s' % s3)
    verdict = 'CERT' if not why else 'OPEN'
    tot[(tag, verdict)] += 1; tot[(tag, verdict + '-lines')] += k
    print('U3C %s %s W %s u %s lines %d L %d swap6 %s/%s swapW6 %s/%s s3 %s %s' % (verdict, tag, W, u, k, L, s6[0], s6[1], w6[0], w6[1], s3,
                                                                              ' '.join(why)))
    if cert and verdict == 'CERT':
        cert.write('## CERT-U3SWAP %s W %s u %s L %d lines %d\n%s\n%s\n' % (tag, W, u, L, k, c[1], D[(W, u)][0]))
        cert.write('SWAP6 %s v %s %s v %s\n' % (s6[0], u, s6[1], inv(u)))
        cert.write('SWAPW6 %s v %s %s v %s\n' % (w6[0], u, w6[1], inv(u)))
        if tag == 'b27': cert.write('S3 R55 section 5.3: sigma = 3, tau <= 1 closed on all 70 U3SITE pairs of V20b bwl 27\n')
        else:
            for v in D[(W, u)][1]: cert.write((sep[(W, u, v)] if (W, u, v) in sep else perm[(W, u, v)]) + '\n')
print('# totals %s' % sorted(tot.items()))
