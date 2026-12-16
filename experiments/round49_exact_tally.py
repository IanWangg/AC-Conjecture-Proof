#!/usr/bin/env python3
"""Round 49, track exact: tally the T_3 filter (round49_exact_tile test) over the CERT3 lines of the lambda3 in {3, 6} leftover.
Usage: round49_exact_tally.py CERT3FILE [--mult SPLIT1,SPLIT2] OUT1 [OUT2 ...]   (SPLIT files: "W s lines", for the line counts)
Per pair (CERT3 line: W, u, lines, NEW3:v words) reports CERTIFIED (no candidate has a T_3-tiling: with DR2^full this decides L, by
Theorem G, Lemma NP and Theorem S') or OPEN (some candidate has a T_3-tiling).  Prints the totals, one PAIR line per pair after
'# pairs', and the open pairs as CERT3 lines with only the tileable NEW3 words after '# kept'."""
import sys, gzip
op = lambda f: gzip.open(f, 'rt') if f.endswith('.gz') else open(f)
args = sys.argv[2:]; mult = {}
if args and args[0] == '--mult':
    for fn in args[1].split(','):
        for ln in open(fn):
            f = ln.split()
            if len(f) >= 3 and not f[0].startswith('#'): mult[(f[0], f[1])] = int(f[2])
    args = args[2:]
res = {}
for fn in args:
    for ln in op(fn):
        f = ln.split()
        if not f or f[0] not in ('KEEP', 'DROP', 'HANG', 'LIMIT'): continue
        key = (f[2], f[4], f[6])
        if key in res and res[key] != f[0]: raise SystemExit('conflicting verdicts for %s' % (key,))
        res[key] = f[0]
pairs = lines = words = 0; cp = cl = 0; kp = kl = kw = 0; missing = 0; kept_out = []; pair_out = []
for ln in op(sys.argv[1]):
    if not ln.startswith('CERT3'): continue
    f = ln.split(); W = f[2]; u = f[f.index('u') + 1]; s0 = f[f.index('s') + 1]
    ml = int(f[f.index('lines') + 1]) if 'lines' in f else mult.get((W, s0), 0)
    vs = [t[5:] for t in f if t.startswith('NEW3:')]
    pairs += 1; lines += ml; words += len(vs)
    ks = []
    for v in vs:
        r = res.get((W, u, v))
        if r is None: missing += 1; ks.append(v); continue
        if r != 'DROP': ks.append(v)
    if ks:
        kp += 1; kl += ml; kw += len(ks)
        kept_out.append(' '.join([t for t in f if not t.startswith('NEW3:')] + ['NEW3:' + v for v in ks]))
    else:
        cp += 1; cl += ml
    pair_out.append(f'PAIR W {W} s {s0} u {u} lines {ml} candidates {len(vs)} tileable {len(ks)} ' +
                    ('CERTIFIED' if not ks else 'OPEN'))
print(f'# pairs {pairs} lines {lines} words {words} missing {missing}')
print(f'# certified (all candidates dropped): pairs {cp} lines {cl}')
print(f'# open (some candidate kept): pairs {kp} lines {kl} kept words {kw}')
print('# pairs')
for x in pair_out: print(x)
print('# kept')
for x in kept_out: print(x)
