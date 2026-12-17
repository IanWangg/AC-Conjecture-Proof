#!/usr/bin/env python3
"""Round 55, track exact: per-pair verdicts and certificates for sigma_max = 4 pairs whose sigma = 3 part is done by the pruning
generator round55_exact_tgen (research/round-55-exact.md section 2).

A pair (W, u) of a sigma_max = 4 closure file at cap L is CERT-S4MAX when
  sigma <= 2 : Round 52's T4 tally says dr2 EXACT1 (DR2^full(u; L) = {u}; Theorem S');
  sigma = 3  : the TILE line of round55_exact_tgen (all T_3-tileable words v != u, |v| <= L, cyclically and Dehn-reduced,
               phi(v) = +-phi(u); by Theorem G (2 g_max < n) and Theorem G= (2 g_max = n) every sigma = 3 partner is among them)
               is complete (no LIMIT, no HANG) and every listed word is NF-DEAD (escape-free Lemma 1L' / S0 program at sigma = 3,
               round55_exact_nfgeq.py = round53_exact_nf4.py with Theorem G's applicability extended to 2 g_max = n) or SLSEP
               (a homomorphism to PSL(2, p) separating v from u and u^-1, round55_exact_slsep.cpp, section 3);
  sigma = 4  : the T4 tally says S4-NONE, or every T4-kept word (Round 49's cand4r line) is NF4-DEAD (Round 53 section 2.3) or SLSEP.
usage: round55_exact_cert.py PAIRS T4TALLY T4CAND --tile F... --nf F... --nf4 F... [--sep F...] [--cert OUT] [--label NAME]
PAIRS: lines "W u lines" (the pairs to tally).  Prints one S4C line per pair and a summary; --cert OUT writes the records:
  ## CERT-S4MAX-TGEN W w u u L l lines k    (header)
  T4R ... (Round 52's tally line)
  CAND ... (Round 49's T4 line with the T4-kept words; S4-OPEN pairs only) + one NF4-DEAD or SLSEP line per T4-kept word
  TILE ... (the round55_exact_tgen line: every T_3-tileable word)
  one NF-DEAD or SLSEP line per TILE word (NF-DEAD preferred)
"""
import sys, collections

a = sys.argv[1:]
pairs_f, t4f, t4c = a[0], a[1], a[2]
grp = {'--tile': [], '--nf': [], '--nf4': [], '--sep': [], '--cert': [], '--label': []}
cur = None
for x in a[3:]:
    if x in grp: cur = x; continue
    grp[cur].append(x)
label = grp['--label'][0] if grp['--label'] else ''
pairs = [tuple(l.split()[:3]) for l in open(pairs_f) if l.strip() and not l.startswith('#')]
t4 = {}
for ln in open(t4f):
    f = ln.split()
    if f and f[0] == 'T4R': t4[(f[2], f[4])] = (f[f.index('dr2') + 1], f[-1], ln.rstrip('\n'))
k4 = {}
for ln in open(t4c):
    f = ln.split()
    if f and f[0] == 'CAND' and 'kept' in f:
        k4[(f[2], f[f.index('u') + 1])] = ([w for w in f[f.index('kept') + 2:]], ln.rstrip('\n'))
nf4 = {}
for fn in grp['--nf4']:
    for ln in open(fn):
        f = ln.split()
        if len(f) >= 7 and f[0].startswith('NF4-'): nf4[(f[2], f[4], f[6])] = (f[0][4:], ln.rstrip('\n'))
tile = {}
for fn in grp['--tile']:
    for ln in open(fn):
        f = ln.split()
        if not f or f[0] != 'TILE': continue
        key = (f[2], f[f.index('u') + 1])
        if 'HANG' in f or 'NONE' in f: tile[key] = (f[-1], [], ln.rstrip('\n')); continue
        st = 'LIMIT' if 'LIMIT' in f else 'OK'
        tile[key] = (st, f[f.index('words') + 2:], ln.rstrip('\n'))
nf = {}
for fn in grp['--nf']:
    for ln in open(fn):
        f = ln.split()
        if len(f) >= 7 and f[0].startswith('NF-'):
            k = (f[2], f[4], f[6])
            if k not in nf or nf[k][0] == 'TIMEOUT': nf[k] = (f[0][3:], ln.rstrip('\n'))
sep = {}
for fn in grp['--sep']:
    for ln in open(fn):
        f = ln.split()
        if f and f[0] == 'SLSEP': sep[(f[2], f[4], f[6])] = ln.rstrip('\n')


def v3(W, u, w):      # sigma = 3 verdict of one TILE word: NF-DEAD first, then SLSEP, else the NF status
    r = nf.get((W, u, w), ('untested',))[0]
    return r if r == 'DEAD' or (W, u, w) not in sep else 'SEP'


def v4(W, u, w):
    r = nf4.get((W, u, w), ('none',))[0]
    return r if r == 'DEAD' or (W, u, w) not in sep else 'SEP'


cert = open(grp['--cert'][0], 'w') if grp['--cert'] else None
if cert:
    cert.write('# Round 55 exact: sigma_max = 4 pairs certified with the pruning T_3 generator (research/round-55-exact.md section 2)%s\n'
               '# per pair: T4R (sigma <= 2 DR2 EXACT1; sigma = 4 S4-NONE or S4-OPEN), for S4-OPEN the T4 CAND line and one NF4-DEAD\n'
               '# line per T4-kept word (Round 53) or SLSEP line, the TILE line (every T_3-tileable word, round55_exact_tgen) and one NF-DEAD or SLSEP line per word\n'
               % ((' [' + label + ']') if label else ''))
tot = collections.Counter()
for W, u, lines in pairs:
    lines = int(lines)
    dr2, s4, t4line = t4.get((W, u), ('?', '?', ''))
    why = []
    if dr2 != 'EXACT1': why.append('dr2:' + dr2)
    s4ok = False; s4info = s4
    if s4 == 'S4-NONE': s4ok = True
    elif s4 == 'S4-OPEN' and (W, u) in k4:
        ws = k4[(W, u)][0]; c = collections.Counter(v4(W, u, w) for w in ws)
        s4ok = set(c) <= {'DEAD', 'SEP'}; s4info = 'S4-OPEN' + str(dict(c))
    if not s4ok: why.append('s4:' + s4info)
    if (W, u) not in tile: why.append('s3:no-tgen'); c3 = {}
    else:
        st, ws, tl = tile[(W, u)]
        c3 = collections.Counter(v3(W, u, w) for w in ws)
        if st != 'OK': why.append('s3:' + st)
        elif set(c3) - {'DEAD', 'SEP'}: why.append('s3:' + str(dict(c3)))
    verdict = 'CERT-S4MAX' if not why else 'OPEN'
    tot[verdict] += 1; tot[verdict + '-lines'] += lines
    nw = len(tile[(W, u)][1]) if (W, u) in tile else -1
    print('S4C %s W %s u %s lines %d dr2 %s s4 %s t3words %d %s %s' % (verdict, W, u, lines, dr2, s4info, nw, dict(c3), ' '.join(why)))
    if cert and verdict == 'CERT-S4MAX':
        L = tile[(W, u)][2].split()[tile[(W, u)][2].split().index('L') + 1]
        cert.write('## CERT-S4MAX-TGEN W %s u %s L %s lines %d\n%s\n' % (W, u, L, lines, t4line))
        if s4 == 'S4-OPEN':
            cert.write(k4[(W, u)][1] + '\n')
            for w in k4[(W, u)][0]: cert.write((nf4[(W, u, w)][1] if v4(W, u, w) == 'DEAD' else sep[(W, u, w)]) + '\n')
        cert.write(tile[(W, u)][2] + '\n')
        for w in tile[(W, u)][1]: cert.write((nf[(W, u, w)][1] if v3(W, u, w) == 'DEAD' else sep[(W, u, w)]) + '\n')
print('# %s pairs %d: %s' % (label, len(pairs), dict(tot)))
