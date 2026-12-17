#!/usr/bin/env python3
"""Round 56, track exact (research/round-56-exact.md sections 1-2): per-pair verdicts and certificate records.

mode s4  PAIRS T4TALLY T4CAND --tile F... [--sep F...] [--perm F...] [--nf F...] [--nf4 F...] [--cert OUT] [--label NAME] [--thm TAG]
   As experiments/round55_exact_cert.py (CERT-S4MAX: sigma <= 2 DR2 EXACT1; sigma = 3 every word of a complete TILE line closed;
   sigma = 4 S4-NONE or every T4-kept word SLSEP, SEP or NF4-DEAD, in this order of preference), with two changes: a sigma = 3 word is closed preferably by an
   SLSEP line (Lemma SL), then by a SEP line of a permutation action (round48_exact_permsep.cpp / round56_exact_lowidx.g format,
   checked by round48_exact_sepcheck.py), and only then by NF-DEAD (Lemma 1L' / S0, one author); TILE lines may come from
   round56_exact_tgensep (SLSEP lines and the TILE line in one file).  --thm records which tiling theorem makes the TILE list
   complete (G: 2 g_max < n; G=: 2 g_max = n; G^O': g_max < n - m with O tiles, section 4).
mode r49 R48CERT R49FILTER [--sep F...] [--perm F...] [--cert OUT]
   The V20b bwl 27 lambda3 in {3, 6} pairs at L = 27 (Round 48's certify3, sigma_max = 3): sigma <= 2 DR2 EXACT1 (CERT3 line
   "DR2<=L 1"), sigma = 3 weak C3 complete (CERT3 with CAND3, no SKIP-BUDGET); Round 48 separated part of the candidates by S_k /
   GAP quotients, Round 49's T_3 dropped the rest except the KEEP words; the pair is CERT-T3SEP when every KEEP word of the pair has
   an SLSEP or SEP line (no Lemma 1L', S0 or NF verdict is used).  Record: header, the CERT3 counts, one SLSEP / SEP line per KEEP word.
"""
import sys, collections, gzip

def opn(fn): return gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)

def args(a, keys):
    grp = {k: [] for k in keys}; cur = None; pos = []
    for x in a:
        if x in grp: cur = x; continue
        (grp[cur] if cur else pos).append(x)
    return pos, grp

def load_sep(files):
    sep = {}
    for fn in files:
        for ln in opn(fn):
            f = ln.split()
            if f and f[0] == 'SLSEP': sep[(f[2], f[4], f[6])] = ln.rstrip('\n')
    return sep

def load_perm(files):
    perm = {}
    for fn in files:
        for ln in opn(fn):
            f = ln.split()
            if f and f[0] == 'SEP': perm[(f[2], f[4], f[6])] = ln.rstrip('\n')
    return perm

def mode_s4(a):
    pos, grp = args(a, ['--tile', '--nf', '--nf4', '--sep', '--perm', '--cert', '--label', '--thm'])
    pairs_f, t4f, t4c = pos[:3]
    label = grp['--label'][0] if grp['--label'] else ''; thm = grp['--thm'][0] if grp['--thm'] else 'G'
    pairs = [tuple(l.split()[:3]) for l in open(pairs_f) if l.strip() and not l.startswith('#')]
    t4 = {}
    for ln in open(t4f):
        f = ln.split()
        if f and f[0] == 'T4R': t4[(f[2], f[4])] = (f[f.index('dr2') + 1], f[-1], ln.rstrip('\n'))
    k4 = {}
    for ln in open(t4c):
        f = ln.split()
        if f and f[0] == 'CAND' and 'kept' in f: k4[(f[2], f[f.index('u') + 1])] = (f[f.index('kept') + 2:], ln.rstrip('\n'))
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
            tile[key] = ('LIMIT' if 'LIMIT' in f else 'OK', f[f.index('words') + 2:], ln.rstrip('\n'))
    nf = {}
    for fn in grp['--nf']:
        for ln in open(fn):
            f = ln.split()
            if len(f) >= 7 and f[0].startswith('NF-'):
                k = (f[2], f[4], f[6])
                if k not in nf or nf[k][0] == 'TIMEOUT': nf[k] = (f[0][3:], ln.rstrip('\n'))
    sep = load_sep(grp['--sep']); perm = load_perm(grp['--perm'])
    def v3(W, u, w):
        if (W, u, w) in sep: return 'SLSEP'
        if (W, u, w) in perm: return 'PERMSEP'
        return 'NFDEAD' if nf.get((W, u, w), ('-',))[0] == 'DEAD' else 'OPEN'
    def v4(W, u, w):
        if (W, u, w) in sep: return 'SLSEP'
        if (W, u, w) in perm: return 'PERMSEP'
        return 'NF4DEAD' if nf4.get((W, u, w), ('-',))[0] == 'DEAD' else 'OPEN'
    def line3(W, u, w):
        r = v3(W, u, w)
        return sep[(W, u, w)] if r == 'SLSEP' else perm[(W, u, w)] if r == 'PERMSEP' else nf[(W, u, w)][1]
    cert = open(grp['--cert'][0], 'w') if grp['--cert'] else None
    if cert:
        cert.write('# Round 56 exact: sigma_max = 4 pairs certified with the generator (round56_exact_tgensep) [%s; tiling theorem %s]\n'
                   '# per pair: T4R (sigma <= 2 DR2 EXACT1; sigma = 4 S4-NONE or S4-OPEN), for S4-OPEN the T4 CAND line and one SLSEP, SEP or NF4-DEAD\n'
                   '# line per T4-kept word, the TILE line (every T_3-tileable word) and one SLSEP (preferred), SEP or NF-DEAD line per word\n' % (label, thm))
    tot = collections.Counter()
    for W, u, lines in pairs:
        lines = int(lines); dr2, s4, t4line = t4.get((W, u), ('?', '?', '')); why = []
        if dr2 != 'EXACT1': why.append('dr2:' + dr2)
        s4ok = False; s4info = s4
        if s4 == 'S4-NONE': s4ok = True
        elif s4 == 'S4-OPEN' and (W, u) in k4:
            c = collections.Counter(v4(W, u, w) for w in k4[(W, u)][0]); s4ok = 'OPEN' not in c; s4info = 'S4-OPEN' + str(dict(c))
        if not s4ok: why.append('s4:' + s4info)
        c3 = {}
        if (W, u) not in tile: why.append('s3:no-tgen')
        else:
            st, ws, tl = tile[(W, u)]; c3 = collections.Counter(v3(W, u, w) for w in ws)
            if st != 'OK': why.append('s3:' + st)
            elif 'OPEN' in c3: why.append('s3:' + str(dict(c3)))
        verdict = 'CERT-S4MAX' if not why else 'OPEN'
        tot[verdict] += 1; tot[verdict + '-lines'] += lines
        nw = len(tile[(W, u)][1]) if (W, u) in tile else -1
        print('S4C %s W %s u %s lines %d dr2 %s s4 %s t3words %d %s thm %s %s' % (verdict, W, u, lines, dr2, s4info, nw, dict(c3), thm, ' '.join(why)))
        if cert and verdict == 'CERT-S4MAX':
            L = tile[(W, u)][2].split()[tile[(W, u)][2].split().index('L') + 1]
            cert.write('## CERT-S4MAX-TGEN56 W %s u %s L %s lines %d thm %s\n%s\n' % (W, u, L, lines, thm, t4line))
            if s4 == 'S4-OPEN':
                cert.write(k4[(W, u)][1] + '\n')
                for w in k4[(W, u)][0]:
                    r = v4(W, u, w); cert.write((nf4[(W, u, w)][1] if r == 'NF4DEAD' else sep[(W, u, w)] if r == 'SLSEP' else perm[(W, u, w)]) + '\n')
            cert.write(tile[(W, u)][2] + '\n')
            for w in tile[(W, u)][1]: cert.write(line3(W, u, w) + '\n')
    print('# %s pairs %d: %s' % (label, len(pairs), dict(tot)))

def mode_r49(a):
    pos, grp = args(a, ['--sep', '--perm', '--cert'])
    r48, r49 = pos[:2]
    hdr = {}
    for ln in opn(r48):
        f = ln.split()
        if f and f[0] == 'CERT3':
            W = f[2]; u = f[f.index('u') + 1]
            keep = ' '.join(x for x in f if not x.startswith('NEW3:'))
            dr2 = f[f.index('DR2<=L') + 1] if 'DR2<=L' in f else 'U3SITE'
            hdr[(W, u)] = (int(f[f.index('lines') + 1]), keep, dr2, 'CAND3' in f, 'SKIP-BUDGET' in f)
    keep = collections.defaultdict(list)
    for ln in opn(r49):
        f = ln.split()
        if f and f[0] == 'KEEP': keep[(f[2], f[4])].append(f[6])
    sep = load_sep(grp['--sep']); perm = load_perm(grp['--perm'])
    cert = open(grp['--cert'][0], 'w') if grp['--cert'] else None
    if cert:
        cert.write('# Round 56 exact: V20b bwl 27, L = 27, lambda3 in {3, 6}: the pairs with Round 49 T_3 KEEP words, certified by separation\n'
                   '# record: ## CERT-T3SEP56 header, the Round 48 CERT3 line without its NEW3 words, one SLSEP or SEP line per KEEP word\n')
    tot = collections.Counter()
    for key in sorted(keep):
        W, u = key; lines, h, dr2, cand3, skip = hdr[key]; ws = keep[key]
        st = ['SLSEP' if (W, u, w) in sep else 'PERMSEP' if (W, u, w) in perm else 'OPEN' for w in ws]
        c = collections.Counter(st); ok = dr2 == '1' and cand3 and not skip and 'OPEN' not in c
        verdict = 'CERT-T3SEP' if ok else 'OPEN'
        tot[verdict] += 1; tot[verdict + '-lines'] += lines; tot['words'] += len(ws)
        for s in st: tot['w-' + s] += 1
        print('R49C %s W %s u %s lines %d keep %d %s' % (verdict, W, u, lines, len(ws), dict(c)))
        if cert and ok:
            cert.write('## CERT-T3SEP56 W %s u %s L 27 lines %d keep %d\n%s\n' % (W, u, lines, len(ws), h))
            for w, s in zip(ws, st): cert.write((sep[(W, u, w)] if s == 'SLSEP' else perm[(W, u, w)]) + '\n')
    print('# r49 pairs %d: %s' % (len(keep), dict(tot)))


def mode_r50(a):
    """mode r50 R50FILE LABEL L|auto --sep F... [--perm F...] [--cert OUT]: Round 50's pipeline files (round50_exact_b25lam5.txt.gz,
    b26lam5, others): every T_3-kept word of a pair is listed once on a RING-* line; the pair (PAIR line, verdict not U3SITE) is
    CERT-T3SEP when every RING word of the pair has an SLSEP or SEP line (no ring / Lemma 1L' / bead verdict is used).
    Record: ## CERT-T3SEP56 header, Round 50's PAIR line, one SLSEP / SEP line per RING word."""
    pos, grp = args(a, ['--sep', '--perm', '--cert'])
    fn, label, L = pos[:3]
    sep = load_sep(grp['--sep']); perm = load_perm(grp['--perm'])
    ring = collections.defaultdict(list); pv = {}; pline = {}
    for ln in opn(fn):
        f = ln.split()
        if not f: continue
        if f[0].startswith('RING-'): ring[(f[2], f[4])].append(f[6])
        if f[0] == 'PAIR' and len(f) > 2 and f[1] != 'W' and 'W' in f:
            i = f.index('W'); pv[(f[i + 1], f[f.index('u') + 1])] = (f[1], int(f[f.index('lines') + 1]), f[2]); pline[(f[i + 1], f[f.index('u') + 1])] = ln.rstrip('\n')
    cert = open(grp['--cert'][0], 'a') if grp['--cert'] else None
    tot = collections.Counter()
    for key in sorted(ring):
        W, u = key; ws = ring[key]; r50v, lines, plab = pv.get(key, ('?', 0, '?'))
        Lp = L if L != 'auto' else '28' if plab.startswith('v22_b24') else '32' if plab.startswith('e562_b32') else '?'
        st = ['SLSEP' if (W, u, w) in sep else 'PERMSEP' if (W, u, w) in perm else 'OPEN' for w in ws]
        c = collections.Counter(st); ok = 'OPEN' not in c and r50v not in ('?', 'U3SITE') and Lp != '?'
        verdict = 'CERT-T3SEP' if ok else 'OPEN'
        tot[verdict] += 1; tot[verdict + '-lines'] += lines; tot['words'] += len(ws)
        print('R50C %s %s W %s u %s lines %d r50 %s keep %d %s' % (verdict, label, W, u, lines, r50v, len(ws), dict(c)))
        if cert and ok:
            cert.write('## CERT-T3SEP56 %s W %s u %s L %s lines %d r50verdict %s keep %d\n' % (plab if L == 'auto' else label, W, u, Lp, lines, r50v, len(ws)))
            cert.write(pline[key] + '\n')
            for w, s in zip(ws, st): cert.write((sep[(W, u, w)] if s == 'SLSEP' else perm[(W, u, w)]) + '\n')
    print('# r50 %s pairs %d: %s' % (label, len(ring), dict(tot)))


def mode_upg(a):
    """mode upg CERTFILE... --sep F... [--perm F...] [--cert OUT]: the CERT-S4MAX records of Rounds 53-55
    (certificates/round5{3,4,5}_exact_s4max.txt.gz) whose words are closed by Lemma 1L' / S0 / NF / NF_4 (one-author lemmas;
    lines NF-DEAD, NF4-DEAD, OL-DEAD); a record is LEMMA-FREE when every such word has an SLSEP (Lemma SL) or SEP (permutation
    action) line; the supplement record (## UPG56 + the original header + one SLSEP / SEP line per replaced word) then replaces the
    lemma lines of the original record."""
    pos, grp = args(a, ['--sep', '--perm', '--cert'])
    sep = load_sep(grp['--sep']); perm = load_perm(grp['--perm'])
    cert = open(grp['--cert'][0], 'w') if grp['--cert'] else None
    if cert:
        cert.write('# Round 56 exact: separation supplements for the CERT-S4MAX records of Rounds 53-55; per LEMMA-FREE record: ## UPG56,\n'
                   '# the original header, one SLSEP or SEP line for each NF-DEAD / NF4-DEAD / OL-DEAD line of the original record\n')
    tot = collections.Counter()
    for fn in pos:
        recs = []; cur = None
        for ln in opn(fn):
            if ln.startswith('## '): cur = [ln.rstrip('\n'), []]; recs.append(cur); continue
            f = ln.split()
            if cur and f and f[0] in ('NF-DEAD', 'NF4-DEAD', 'OL-DEAD') and len(f) >= 7: cur[1].append((f[2], f[4], f[6]))
        for hdr, ws in recs:
            h = hdr.split(); lines = int(h[h.index('lines') + 1])
            st = ['SLSEP' if w in sep else 'PERMSEP' if w in perm else 'OPEN' for w in ws]
            c = collections.Counter(st); v = 'LEMMA-FREE' if 'OPEN' not in c else 'PARTIAL'
            tot[v] += 1; tot[v + '-lines'] += lines; tot['lemma-words'] += len(ws)
            for x in st: tot['w-' + x] += 1
            print('UPG %s %s lemma-words %d %s' % (v, hdr[3:], len(ws), dict(c)))
            if cert and v == 'LEMMA-FREE' and ws:
                cert.write('## UPG56 %s\n' % hdr[3:])
                for w, x in zip(ws, st): cert.write((sep[w] if x == 'SLSEP' else perm[w]) + '\n')
    print('# upg records: %s' % dict(tot))

MODES = {'s4': mode_s4, 'r49': mode_r49, 'r50': mode_r50, 'upg': mode_upg}

if __name__ == '__main__':
    MODES[sys.argv[1]](sys.argv[2:])
