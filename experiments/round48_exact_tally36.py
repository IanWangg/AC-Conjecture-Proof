#!/usr/bin/env python3
"""Round 48 exact: tally of certify3 output (CERT3 lines) against separation files (SEP / UNSEP lines of round48_exact_permsep, or
PERM lines in the format of round36_coord_sepcheck.py) and optional mincap output (MINCAP lines of open42 --mincap).
A pair is certified exact at L when u is strongly reduced, every NEW3 candidate is separated (SEP / PERM line for (W, u, v)) and every
further DR2^full word ("others") is joined to u at a cap <= L (MINCAP line).  Prints per-status pairs / lines and, with --mcin, the
mincap input for the others of the pairs whose candidates are all separated.
--homok FILE...: HOM certificate files (round48_exact_homcert.py format, checked separately by its check mode); every NEW3 word of
a pair listed there counts as separated.
Usage: python3 round48_exact_tally36.py CERT3FILE... [--sep FILE...] [--mincap FILE...] [--homok FILE...] [--mcin OUT] [--left OUT]
"""
import sys, collections
args = sys.argv[1:]
certs, seps, mcs, homok, mcin, left = [], [], [], [], None, None
mode = 'cert'
i = 0
while i < len(args):
    a = args[i]
    if a in ('--sep', '--mincap', '--homok'):
        mode = a
    elif a == '--mcin':
        mcin = args[i + 1]; i += 1
    elif a == '--left':
        left = args[i + 1]; i += 1
    elif mode == 'cert':
        certs.append(a)
    elif mode == '--sep':
        seps.append(a)
    elif mode == '--homok':
        homok.append(a)
    else:
        mcs.append(a)
    i += 1
sep = set()
for fn in seps:
    for ln in open(fn):
        f = ln.split()
        if f and f[0] == 'SEP':
            sep.add((f[2], f[4], f[6]))
        elif f and f[0] == 'PERM':
            sep.add((f[2], f[3], f[4]))
hpairs = set()
for fn in homok:
    for ln in open(fn):
        f = ln.split()
        if f and f[0] == 'HOM':
            hpairs.add((f[1], f[2]))
joined = {}
for fn in mcs:
    for ln in open(fn):
        f = ln.split()
        if f and f[0] == 'MINCAP':
            mc = f[f.index('mincap') + 1]
            joined[(f[2], f[4], f[6])] = int(mc) if mc.isdigit() else 10 ** 9
c = collections.Counter()
mco = open(mcin, 'w') if mcin else None
lo = open(left, 'w') if left else None
for fn in certs:
    for ln in open(fn):
        if not ln.startswith('CERT3'):
            continue
        f = ln.split(); W = f[2]; u = f[f.index('u') + 1]; L = int(f[f.index('L') + 1]); nl = int(f[f.index('lines') + 1])
        lam = f[f.index('lam3') + 1] if 'lam3' in f else '-'
        st = next(t for t in ('EXACT1', 'MULTI', 'CAND3', 'U3SITE', 'SKIP-BUDGET') if t in f)
        new = [t[5:] for t in f if t.startswith('NEW3:')]
        others = [t.split('[')[0] for t in f[f.index(st) + 1:] if not t.startswith('NEW3:')] if st in ('MULTI', 'CAND3') else []
        if st in ('U3SITE', 'SKIP-BUDGET'):
            res = st
        else:
            nsep = len(new) if (W, u) in hpairs else sum((W, u, v) in sep for v in new)
            if nsep < len(new):
                res = 'candidates left'
                if lo:
                    lo.write(ln)
            elif not others:
                res = 'exact'
            else:
                if mco:
                    for o in others:
                        mco.write(f'{W} {u} {o} {L} 3000000\n')
                js = [joined.get((W, u, o)) for o in others]
                res = 'exact' if all(j is not None and j <= L for j in js) else 'others not joined' if all(j is not None for j in js) else 'others: mincap missing'
        c[(lam, st, res, 'pairs')] += 1
        c[(lam, st, res, 'lines')] += nl
        c[('all', res, 'pairs')] += 1
        c[('all', res, 'lines')] += nl
for k, v in sorted(c.items(), key=lambda kv: tuple(map(str, kv[0]))):
    print('#', *k, v)
