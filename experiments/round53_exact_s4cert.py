#!/usr/bin/env python3
"""Round 53, track exact: tally of the first sigma_max = 4 lines (research/round-53-exact.md section 4).

A pair (W, u) of a sigma_max = 4 file (every Dehn-reduced partner v, |v| <= L, has a reduced annular diagram with sigma <= 4 v-shells,
Round 49) is certified exact here when all four parts are closed:
  sigma <= 2 : DR2^full(u; L) = {u}: Round 50's DR2 status EXACT1 (Theorem S'), as carried in Round 52's T4 tally ("dr2 EXACT1") and
               in the certify3 line ("DR2<=L 1");
  sigma = 3  : every weak C3 candidate of the certify3 line (round53_exact_c3side.py engine, NEW3 words) is DROP under T3 (Round 49
               tile test, sigma 3) or NF-DEAD under the escape-free Lemma 1L'/S0 program at sigma = 3 (Round 52, via
               round53_exact_nf4.py test FILE 3);  a certify3 line with no candidate (EXACT1) closes sigma = 3 directly;
  sigma = 4  : Round 52's T4 tally says S4-NONE (no weak C4 candidate survives T4), or every T4-kept word of an S4-OPEN pair is
               NF4-DEAD under round53_exact_nf4.py test FILE 4 (Lemma NF4 + the sigma = 4 level-A rules).
U3SITE pairs, pairs with no DR2 side entry (NO-DR2) or DR2 status other than EXACT1, and SKIP-BUDGET lines are not certified.

usage: round53_exact_s4cert.py C3OUT T4TALLY T4CAND [--t3 F ...] [--nf3 F ...] [--nf4 F ...] [--cert OUT]
       round53_exact_s4cert.py select T4TALLY OUT C3OUT...   (the CAND3 lines to run T3 on)
       round53_exact_s4cert.py open T4DIR > SURVFILE          (Round 52's T4-kept words of the S4-OPEN pairs)
       round53_exact_s4cert.py allwords C3OUT W > SURVFILE    (all weak C3 candidates of one pair, for the Python cross-check)
prints one S4C line per pair and a summary; --cert OUT appends, for every certified pair, a line-checkable record: the T4R line
(sigma <= 2 and sigma = 4 parts), the CERT3 line (all weak C3 candidates), and one verdict line per candidate (T3 DROP, or the
Lemma 1L' line), and one NF4 line per T4-kept word of an S4-OPEN pair.
"""
import sys, collections


def words_after(f, key):
    return [x[5:] for x in f if x.startswith(key)]


def main():
    a = sys.argv[1:]
    c3f, t4f, t4c = a[0], a[1], a[2]
    groups = {'--t3': [], '--nf3': [], '--nf4': [], '--cert': []}
    cur = None
    for x in a[3:]:
        if x in groups: cur = x; continue
        groups[cur].append(x)
    t3 = {}; raw = {}
    for fn in groups['--t3']:
        for ln in open(fn):
            f = ln.split()
            if len(f) >= 7 and f[0] in ('KEEP', 'DROP', 'HANG', 'LIMIT'): t3[(f[2], f[4], f[6])] = f[0]; raw[('t3',) + (f[2], f[4], f[6])] = ln.rstrip()
    nf3 = {}
    for fn in groups['--nf3']:
        for ln in open(fn):
            f = ln.split()
            if len(f) >= 7 and f[0].startswith('NF-'): nf3[(f[2], f[4], f[6])] = f[0][3:]; raw[('nf3',) + (f[2], f[4], f[6])] = ln.rstrip()
    nf4 = {}
    for fn in groups['--nf4']:
        for ln in open(fn):
            f = ln.split()
            if len(f) >= 7 and f[0].startswith('NF4-'): nf4[(f[2], f[4], f[6])] = f[0][4:]; raw[('nf4',) + (f[2], f[4], f[6])] = ln.rstrip()
    t4 = {}; t4raw = {}
    for ln in open(t4f):
        f = ln.split()
        if f and f[0] == 'T4R': t4[(f[2], f[4])] = (f[f.index('dr2') + 1], f[-1]); t4raw[(f[2], f[4])] = ln.rstrip()
    cert = open(groups['--cert'][0], 'a') if groups['--cert'] else None
    kept4 = collections.defaultdict(list)
    for ln in open(t4c):
        f = ln.split()
        if f and f[0] == 'CAND':
            k = f.index('kept'); kept4[(f[2], f[f.index('u') + 1])] += f[k + 2:]
    tot = collections.Counter(); totl = collections.Counter()
    for ln in open(c3f):
        f = ln.split()
        if not f or f[0] != 'CERT3': continue
        W = f[2]; u = f[f.index('u') + 1]; lines = int(f[f.index('lines') + 1]); L = int(f[f.index('L') + 1])
        dr2, s4 = t4.get((W, u), ('?', '?'))
        why = []
        if 'U3SITE' in f: why.append('U3SITE')
        if 'NO-DR2' in f: why.append('NO-DR2')
        if 'SKIP-BUDGET' in f: why.append('SKIP-BUDGET')
        if dr2 != 'EXACT1' or 'DR2<=L' not in f or f[f.index('DR2<=L') + 1] != '1': why.append('dr2:' + dr2)
        c3 = words_after(f, 'NEW3:')
        if not why and 'EXACT1' not in f and 'CAND3' not in f: why.append('c3?')
        cnt3 = collections.Counter()
        for v in c3:
            if t3.get((W, u, v)) == 'DROP': cnt3['T3-DROP'] += 1
            elif nf3.get((W, u, v)) == 'DEAD': cnt3['1L-DEAD'] += 1
            elif (W, u, v) in nf3: cnt3['1L-' + nf3[(W, u, v)]] += 1
            elif (W, u, v) in t3: cnt3['T3-' + t3[(W, u, v)] + '-untested'] += 1
            else: cnt3['T3-untested'] += 1
        open3 = sum(c for k, c in cnt3.items() if k not in ('T3-DROP', '1L-DEAD'))
        if open3: why.append('s3-open:%d' % open3)
        cnt4 = collections.Counter()
        if s4 == 'S4-NONE': pass
        elif s4 == 'S4-OPEN':
            for v in kept4[(W, u)]:
                cnt4['NF4-' + nf4.get((W, u, v), 'untested')] += 1
            open4 = sum(c for k, c in cnt4.items() if k != 'NF4-DEAD')
            if open4: why.append('s4-open:%d' % open4)
        else: why.append('s4:' + s4)
        st = 'CERT-S4MAX' if not why else 'OPEN'
        tot[st] += 1; totl[st] += lines
        if cert and st == 'CERT-S4MAX':
            print('## CERT-S4MAX W %s u %s L %d lines %d' % (W, u, L, lines), file=cert)
            print(t4raw[(W, u)], file=cert)
            print(ln.rstrip(), file=cert)
            for v in c3:
                k = (W, u, v)
                print(raw[('t3',) + k] if t3.get(k) == 'DROP' else raw[('nf3',) + k], file=cert)
            if s4 == 'S4-OPEN':
                for v in kept4[(W, u)]: print(raw[('nf4', W, u, v)], file=cert)
        print('S4C %s W %s u %s L %d lines %d dr2 %s c3 %d %s s4 %s %s %s' % (st, W, u, L, lines, dr2, len(c3), dict(cnt3), s4,
              dict(cnt4) if cnt4 else '', ' '.join(why)))
    print('# pairs %s lines %s' % (dict(tot), dict(totl)))


def select(tally, out, c3files):
    """CERT3 CAND3 lines of pairs that are S4-NONE with dr2 EXACT1 in Round 52's T4 tally (and DR2<=L 1), sorted by #candidates"""
    ok = set()
    for ln in open(tally):
        f = ln.split()
        if f and f[0] == 'T4R' and f[-1] == 'S4-NONE' and f[f.index('dr2') + 1] == 'EXACT1': ok.add((f[2], f[4]))
    rows = []
    for fn in c3files:
        for ln in open(fn):
            f = ln.split()
            if not f or f[0] != 'CERT3' or 'CAND3' not in f: continue
            if (f[2], f[f.index('u') + 1]) in ok and f[f.index('DR2<=L') + 1] == '1': rows.append((int(f[f.index('new') + 1]), ln))
    rows.sort(key=lambda r: r[0])
    with open(out, 'w') as o:
        for n, ln in rows: o.write(ln)
    print(len(rows), 'pairs', sum(r[0] for r in rows), 'candidates', file=sys.stderr)


def open_words(t4dir):
    """SURV lines of Round 52's T4-kept words of every S4-OPEN pair (all seven sigma_max = 4 files), fewest kept words first"""
    import glob
    pairs = {}
    for tf in sorted(glob.glob(t4dir + '/tally_*.txt')):
        tag = tf.split('tally_')[1][:-4]
        openp = set()
        for ln in open(tf):
            f = ln.split()
            if f and f[0] == 'T4R' and f[-1] == 'S4-OPEN': openp.add((f[2], f[4]))
        for ln in open(t4dir + '/cand4r_%s.out' % tag):
            f = ln.split()
            if not f or f[0] != 'CAND': continue
            W = f[2]; u = f[f.index('u') + 1]
            if (W, u) not in openp: continue
            k = f.index('kept'); ws = f[k + 2:]
            assert len(ws) == int(f[k + 1]), ln[:100]
            pairs.setdefault((W, u), set()).update(ws)
    n = 0
    for (W, u), ws in sorted(pairs.items(), key=lambda kv: (len(kv[1]), kv[0])):
        for v in sorted(ws, key=lambda w: (len(w), w)):
            print('SURV W %s u %s v %s' % (W, u, v)); n += 1
    print('pairs', len(pairs), 'words', n, file=sys.stderr)


def all_words(c3file, W0):
    """SURV lines of all weak C3 candidates (NEW3 words) of the pair(s) with relator W0"""
    for ln in open(c3file):
        f = ln.split()
        if f and f[0] == 'CERT3' and f[2] == W0:
            u = f[f.index('u') + 1]
            for v in words_after(f, 'NEW3:'): print('SURV W %s u %s v %s' % (W0, u, v))


if __name__ == '__main__':
    if sys.argv[1] == 'select': select(sys.argv[2], sys.argv[3], sys.argv[4:])
    elif sys.argv[1] == 'open': open_words(sys.argv[2])
    elif sys.argv[1] == 'allwords': all_words(sys.argv[2], sys.argv[3])
    else: main()
