#!/usr/bin/env python3
"""Round 55, track exact (research/round-55-exact.md section 5): per-pair verdicts of Round 53/54's sigma_max = 4 and
sigma_max = 3 pipelines with one more way to close a candidate: SLSEP, a homomorphism G_W -> PSL(2, p) under which u and v have
traces that differ even up to sign (round55_exact_slsep.cpp, checked by round55_exact_slcheck.py), so that v is conjugate neither
to u nor to u^-1 in G_W and is no partner at all, whatever its diagram (Round 48's permsep SEP lines, homomorphisms to S_k with
different cycle types, are read the same way).  Everything else is Round 53's round53_exact_s4cert.py
(mode s4) and Round 51's round51_exact_pipetally.py (mode pipe) unchanged.

usage:
  round55_exact_sepcert.py s4 C3OUT T4TALLY T4CAND [--t3 F ...] [--nf3 F ...] [--nf4 F ...] [--sep F ...] [--cert OUT]
      one S4C line per pair (CERT-S4MAX iff sigma <= 2 EXACT1, every weak C3 candidate T3-DROP, NF-DEAD or SLSEP, and sigma = 4
      S4-NONE or every T4-kept word NF4-DEAD or SLSEP); --cert appends the records of the certified pairs that use SLSEP
  round55_exact_sepcert.py open C3OUT T4TALLY T4CAND [--t3 ...] [--nf3 ...] [--nf4 ...]
      SURV lines of every candidate without a closing verdict (sigma = 3 and sigma = 4) of pairs that are not U3SITE / NO-DR2 /
      SKIP-BUDGET and have DR2 EXACT1 (the words to give to slsep)
  round55_exact_sepcert.py u3 C3OUT T3UOUT [--sep F ...]
      U3SITE pairs: sigma = 3 (tau <= 1) closed iff every weak C3 candidate is T3^U-DROP or separated
  round55_exact_sepcert.py pipe C3OUT T3TALLY OLOUT MINCAPOUT|- [--sep F ...]
      Round 51's pipetally with SEP: a pair whose T3-tileable candidates all die (level A, Lemma 1L' or SLSEP) is CERT-A / CERT-1L
      / CERT-SEP (the weakest tool used)
"""
import sys, os, ast, collections


def words_after(f, key):
    return [x[5:] for x in f if x.startswith(key)]


def opts(a, keys):
    g = {k: [] for k in keys}; cur = None
    for x in a:
        if x in g: cur = x; continue
        g[cur].append(x)
    return g


def read_sep(files, raw=None):
    sep = set()
    for fn in files:
        for ln in open(fn):
            f = ln.split()
            if f and f[0] in ('SLSEP', 'SEP'):          # SEP: Round 48's permsep (S_k), checked by round48_exact_sepcheck.py
                k = (f[2], f[4], f[6]); sep.add(k)
                if raw is not None: raw[('sep',) + k] = ln.rstrip()
    return sep


def s4(a, mode):
    c3f, t4f, t4c = a[0], a[1], a[2]
    g = opts(a[3:], ['--t3', '--nf3', '--nf4', '--sep', '--cert'])
    t3 = {}; raw = {}
    for fn in g['--t3']:
        for ln in open(fn):
            f = ln.split()
            if len(f) >= 7 and f[0] in ('KEEP', 'DROP', 'HANG', 'LIMIT'): t3[(f[2], f[4], f[6])] = f[0]; raw[('t3', f[2], f[4], f[6])] = ln.rstrip()
    nf3 = {}
    for fn in g['--nf3']:
        for ln in open(fn):
            f = ln.split()
            if len(f) >= 7 and f[0].startswith('NF-'): nf3[(f[2], f[4], f[6])] = f[0][3:]; raw[('nf3', f[2], f[4], f[6])] = ln.rstrip()
    nf4 = {}
    for fn in g['--nf4']:
        for ln in open(fn):
            f = ln.split()
            if len(f) >= 7 and f[0].startswith('NF4-'): nf4[(f[2], f[4], f[6])] = f[0][4:]; raw[('nf4', f[2], f[4], f[6])] = ln.rstrip()
    sep = read_sep(g['--sep'], raw)
    t4 = {}; t4raw = {}
    for ln in open(t4f):
        f = ln.split()
        if f and f[0] == 'T4R': t4[(f[2], f[4])] = (f[f.index('dr2') + 1], f[-1]); t4raw[(f[2], f[4])] = ln.rstrip()
    cert = open(g['--cert'][0], 'a') if g['--cert'] else None
    kept4 = collections.defaultdict(list)
    for ln in open(t4c):
        f = ln.split()
        if f and f[0] == 'CAND':
            k = f.index('kept'); kept4[(f[2], f[f.index('u') + 1])] += f[k + 2:]
    tot = collections.Counter(); totl = collections.Counter(); totsep = collections.Counter()
    for ln in open(c3f):
        f = ln.split()
        if not f or f[0] != 'CERT3': continue
        W = f[2]; u = f[f.index('u') + 1]; lines = int(f[f.index('lines') + 1]); L = int(f[f.index('L') + 1])
        dr2, s4v = t4.get((W, u), ('?', '?'))
        why = []
        if 'U3SITE' in f: why.append('U3SITE')
        if 'NO-DR2' in f: why.append('NO-DR2')
        if 'SKIP-BUDGET' in f: why.append('SKIP-BUDGET')
        if dr2 != 'EXACT1' or 'DR2<=L' not in f or f[f.index('DR2<=L') + 1] != '1': why.append('dr2:' + dr2)
        c3 = words_after(f, 'NEW3:')
        if not why and 'EXACT1' not in f and 'CAND3' not in f: why.append('c3?')
        cnt3 = collections.Counter(); openw = []
        for v in c3:
            k = (W, u, v)
            if t3.get(k) == 'DROP': cnt3['T3-DROP'] += 1
            elif nf3.get(k) == 'DEAD': cnt3['1L-DEAD'] += 1
            elif k in sep: cnt3['SLSEP'] += 1
            else:
                openw.append(v)
                if k in nf3: cnt3['1L-' + nf3[k]] += 1
                elif k in t3: cnt3['T3-' + t3[k] + '-untested'] += 1
                else: cnt3['T3-untested'] += 1
        open3 = sum(c for kk, c in cnt3.items() if kk not in ('T3-DROP', '1L-DEAD', 'SLSEP'))
        if open3: why.append('s3-open:%d' % open3)
        cnt4 = collections.Counter(); open4w = []
        if s4v == 'S4-NONE': pass
        elif s4v == 'S4-OPEN':
            for v in kept4[(W, u)]:
                k = (W, u, v)
                if nf4.get(k) == 'DEAD': cnt4['NF4-DEAD'] += 1
                elif k in sep: cnt4['SLSEP'] += 1
                else: cnt4['NF4-' + nf4.get(k, 'untested')] += 1; open4w.append(v)
            open4 = sum(c for kk, c in cnt4.items() if kk not in ('NF4-DEAD', 'SLSEP'))
            if open4: why.append('s4-open:%d' % open4)
        else: why.append('s4:' + s4v)
        if mode == 'open':
            hard = [w for w in why if not (w.startswith('s3-open') or w.startswith('s4-open'))]
            if not hard:
                for v in openw + open4w: print('SURV W %s u %s v %s' % (W, u, v))
            continue
        st = 'CERT-S4MAX' if not why else 'OPEN'
        used = cnt3['SLSEP'] + cnt4['SLSEP']
        tot[st] += 1; totl[st] += lines
        if st == 'CERT-S4MAX' and used: totsep['pairs'] += 1; totsep['lines'] += lines
        if cert and st == 'CERT-S4MAX' and used:
            print('## CERT-S4MAX-SEP W %s u %s L %d lines %d' % (W, u, L, lines), file=cert)
            print(t4raw[(W, u)], file=cert)
            print(ln.rstrip(), file=cert)
            for v in c3:
                k = (W, u, v)
                print(raw[('t3',) + k] if t3.get(k) == 'DROP' else raw[('nf3',) + k] if nf3.get(k) == 'DEAD' else raw[('sep',) + k], file=cert)
            if s4v == 'S4-OPEN':
                for v in kept4[(W, u)]:
                    k = (W, u, v)
                    print(raw[('nf4',) + k] if nf4.get(k) == 'DEAD' else raw[('sep',) + k], file=cert)
        print('S4C %s W %s u %s L %d lines %d dr2 %s c3 %d %s s4 %s %s %s' % (st, W, u, L, lines, dr2, len(c3), dict(cnt3), s4v,
              dict(cnt4) if cnt4 else '', ' '.join(why)))
    if mode != 'open':
        print('# pairs %s lines %s ; certified using SLSEP: %s' % (dict(tot), dict(totl), dict(totsep)))


def pipe(a):
    c3, t3, olf, mcf = a[0], a[1], a[2], a[3]
    g = opts(a[4:], ['--sep'])
    sep = read_sep(g['--sep'])
    if mcf == '-' or not os.path.exists(mcf): mcf = None
    st = {}; lines = {}; multi = {}; L = {}
    for ln in open(c3):
        if not ln.startswith('CERT3'): continue
        f = ln.split(); W = f[2]; u = f[f.index('u') + 1]
        toks = [t for t in f if t in ('EXACT1', 'CAND3', 'U3SITE', 'SKIP-BUDGET', 'MULTI')]
        st[(W, u)] = toks[-1] if toks else f[-1]
        lines[(W, u)] = int(f[f.index('lines') + 1]); L[(W, u)] = int(f[f.index('L') + 1])
        if 'DR2<=L' in f and int(f[f.index('DR2<=L') + 1]) > 1:
            multi[(W, u)] = [t.split('[')[0] for t in f if '[' in t]
    t3v = {}; t3n = {}
    for ln in open(t3):
        if ln.startswith('PAIR'):
            f = ln.split(); t3v[(f[2], f[6])] = f[-1]; t3n[(f[2], f[6])] = int(f[f.index('tileable') + 1])
    lev = {}
    for ln in open(olf):
        f = ln.split()
        if not f or not f[0].startswith('OL-'): continue
        W, u, v = f[2], f[4], f[6]
        info = ast.literal_eval(ln[ln.index('{'):].strip())
        keys = set(info.get('stats', {}).keys())
        if f[0] == 'OL-DEAD': lev[(W, u, v)] = 'A' if keys <= {'arc', 'cost', 'ringI'} else '1L'
        else: lev[(W, u, v)] = 'OPEN'
    for k in sep:                                   # SLSEP closes a word that the Lemma 1L' program left OPEN / TIMEOUT or never ran
        if (k[0], k[1]) in st and lev.get(k) not in ('A', '1L'): lev[k] = 'SEP'
    mc = {}
    if mcf:
        for ln in open(mcf):
            f = ln.split()
            if f and f[0] == 'MINCAP':
                m = f[f.index('mincap') + 1]
                mc[(f[2], f[4], f[6])] = int(m) if m.isdigit() else 10 ** 9
    bypair = collections.defaultdict(list)
    for (W, u, v), x in lev.items(): bypair[(W, u)].append(x)
    rank = {'A': 0, '1L': 1, 'SEP': 2, 'OPEN': 3}
    out = collections.Counter(); outl = collections.Counter(); rows = []
    for p, s in sorted(st.items()):
        if s == 'CAND3':
            if t3v.get(p) == 'CERTIFIED': vd = 'CERT-T3'
            elif 'OPEN' in bypair.get(p, []): vd = 'OPEN'
            elif len(bypair.get(p, [])) < t3n.get(p, 1): vd = 'T3-OPEN-NOT-RUN'
            else: vd = {'A': 'CERT-A', '1L': 'CERT-1L', 'SEP': 'CERT-SEP'}[max(bypair[p], key=lambda x: rank[x])]
        else: vd = s
        flag = ''
        if p in multi:
            ms = [mc.get((p[0], p[1], w)) for w in multi[p]]
            flag = ' MULTI mincap ' + ','.join(str(m) if m is not None and m < 10 ** 9 else ('>L' if m else '?') for m in ms)
            if any(m is None or m > L[p] for m in ms): flag += ' (sigma-3 part %s)' % vd; vd = 'NON-EXACT'
            elif vd == 'MULTI': vd = 'EXACT-JOINED'
        out[vd] += 1; outl[vd] += lines[p]
        rows.append('PAIR %s W %s u %s lines %d%s' % (vd, p[0], p[1], lines[p], flag))
    print('# Round 55 exact pipeline tally (Round 51 pipetally + SLSEP): %s ; %s ; %s ; sep %s' % (c3, t3, olf, ' '.join(g['--sep'])))
    print('# pairs %s' % dict(sorted(out.items())))
    print('# lines %s' % dict(sorted(outl.items())))
    print('# candidates (T_3-tileable) %s' % dict(sorted(collections.Counter(lev.values()).items())))
    for r in rows: print(r)


def u3(a):
    """U3SITE pairs (Round 54 section 4): sigma = 3 with tau <= 1 is closed iff every weak C3 candidate (R53's --ignore-u3 certify3
    line; weak C3 does not use u's reducedness, R52 section 5 (a)) is T3^U-DROP (Round 54's engine, U3TILE=1) or separated"""
    c3f, t3f = a[0], a[1]
    g = opts(a[2:], ['--sep'])
    drop = set(); keep = set()
    for ln in open(t3f):
        f = ln.split()
        if len(f) >= 7 and f[0] == 'DROP': drop.add((f[2], f[4], f[6]))
        if len(f) >= 7 and f[0] == 'KEEP': keep.add((f[2], f[4], f[6]))
    sep = read_sep(g['--sep'])
    tot = collections.Counter(); totl = collections.Counter()
    for ln in open(c3f):
        f = ln.split()
        if not f or f[0] != 'CERT3': continue
        W = f[2]; u = f[f.index('u') + 1]; lines = int(f[f.index('lines') + 1])
        c = collections.Counter()
        for x in f:
            if x.startswith('NEW3:'):
                k = (W, u, x[5:])
                c['T3U-DROP' if k in drop else 'SLSEP' if k in sep else 'T3U-KEEP' if k in keep else 'untested'] += 1
        st = 'S3-CLOSED' if set(c) <= {'T3U-DROP', 'SLSEP'} else 'S3-OPEN'
        tot[st] += 1; totl[st] += lines
        print('U3C %s W %s u %s lines %d %s' % (st, W, u, lines, dict(c)))
    print('# U3SITE pairs, sigma = 3 (tau <= 1): pairs %s lines %s' % (dict(tot), dict(totl)))


if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    m = sys.argv[1]
    if m in ('s4', 'open'): s4(sys.argv[2:], m)
    elif m == 'pipe': pipe(sys.argv[2:])
    elif m == 'u3': u3(sys.argv[2:])
    else: sys.exit(__doc__)
