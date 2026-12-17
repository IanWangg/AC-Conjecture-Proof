#!/usr/bin/env python3
"""round55_thick_m33sum.py -- Round 55, track thick.  Written for this round.

Summary of the m = 33 enumeration segments and of the chain on the orbits found so far
(research/round-55-thick.md section 2.4), from the files that experiments/round55_thick_runs.sh (section 2.4) writes
into one directory DIR:
  L33s1.err, L33s2.out, L33s2.dmsum.txt   dm52 --dmenum 33 33 (segment 1 stopped by a machine restart; segment 2)
  PRE.merge.out                           dm52 --dmmerge PRE L33s1c.dm.tsv [L33s2c.dm.tsv]   (PRE = L33ab or L33all)
  PRE.filter                              dm52 --dmfilter PRE.dm.tsv PRE.dmorb.tsv   (column 5: PRE_D_OK or CAND)
  *.dtest                                 dm52 --dtest (verdict = token before '|'; D_FAIL lines give dfail33*.tsv)
  PRE.hot, PREcand.hot                    round55_thick_hot.py on all DM readings / on the candidate lists
  dfail33*.p13 / .p61 / .p113             experiments/round48_thick_pslq.cpp (trace search) on the D_FAIL orbits
  permcheck33.out, gapchk33.out           round48_thick_permcheck.py / round54_thick_gapcheck.py on the certificates
Usage: python3 -I -B round55_thick_m33sum.py DIR > results/round55_thick_m33.txt
"""
import glob
import os
import sys
from collections import Counter

D = sys.argv[1]


def path(fn):
    return os.path.join(D, fn)


def lines(fn):
    if not os.path.exists(path(fn)):
        return None
    return [l.rstrip('\n') for l in open(path(fn)) if l.strip()]


def show(title, fn, keep=None):
    ls = lines(fn)
    print('## ' + title + ' (' + fn + ')')
    if ls is None:
        print('  (missing)')
        return
    for l in ls:
        if keep is None or keep(l):
            print('  ' + l)


def reduce_word(w):
    st = []
    for c in w:
        if st and st[-1] == c.swapcase():
            st.pop()
        else:
            st.append(c)
    while len(st) > 1 and st[0] == st[-1].swapcase():
        st = st[1:-1]
    return ''.join(st)


def obviously_trivial(key):
    """Tietze eliminations: while some relator r contains a generator g exactly once, write r ~ g^e w (cyclically),
    put g = w^(-e) into the other relators and drop r.  If at most one generator is left, the group is cyclic, hence
    trivial because det = +-1.  True: trivial group (proved by these substitutions); False: not decided."""
    rels = [reduce_word(r) for r in key.split(',')]
    for _ in range(10):
        rels = [r for r in rels if r]
        gens = set(c.lower() for r in rels for c in r)
        if len(gens) <= 1:
            return True
        sub = None
        for idx, r in enumerate(rels):
            for g in sorted(gens):
                pos = [k for k, c in enumerate(r) if c.lower() == g]
                if len(pos) == 1:
                    k = pos[0]
                    w = r[k + 1:] + r[:k]           # r ~ g^e w  =>  g^e = w^-1
                    winv = w.swapcase()[::-1]
                    img = winv if r[k] == g else w  # g = w^-1 (e = 1) or g = w (e = -1)
                    sub = (idx, g, img)
                    break
            if sub:
                break
        if sub is None:
            return False
        idx, g, img = sub
        rels = [reduce_word(''.join(img if c == g else (img.swapcase()[::-1] if c == g.upper() else c) for c in r))
                for t, r in enumerate(rels) if t != idx]
        if max((len(r) for r in rels), default=0) > 2000:
            return False
    return False


def minlen(k):
    return min(len(r) for r in k.split(','))


def main():
    pre = 'L33ab' if os.path.exists(path('L33ab.filter')) else 'L33all'
    print('# Round 55 thick: m = 33, enumeration segments and the chain on the orbits found so far')
    print('# (research/round-55-thick.md section 2.4).  Label: computed.  Commands: experiments/round55_thick_runs.sh.')
    show('segment 1: dm52 --dmenum 33 33 L33s1 --timelimit 4200, last progress lines (stopped by a machine restart)',
         'L33s1.err', keep=lambda l: l.startswith('skeleton 9'))
    show('segment 2: dm52 --dmenum 33 33 L33s2 --from 950', 'L33s2.out')
    show('segment 2 dmsum', 'L33s2.dmsum.txt')
    show('dmmerge', pre + '.merge.out')
    ffn = pre + '.filter' if os.path.exists(path(pre + '.filter')) else 'L33.filter'
    filt = [l.split('\t') for l in (lines(ffn) or []) if not l.startswith('#')]
    c = Counter(f[4] for f in filt if len(f) > 4)
    print('## dmfilter verdicts per orbit: ' + ', '.join('%s %d' % kv for kv in sorted(c.items())))
    dv = {}
    for fn in sorted(glob.glob(path('*.dtest'))):
        for l in open(fn):
            t = l.split('|')[0].split()
            if t and t[0] == '-':
                dv[t[1]] = t[-1]
    cand = [f[0] for f in filt if len(f) > 4 and f[4] == 'CAND']
    print('## dtest verdicts of the %d candidate orbits: %s; not tested: %d' % (
        len(cand), ', '.join('%s %d' % kv for kv in sorted(Counter(dv[k] for k in cand if k in dv).items())),
        sum(1 for k in cand if k not in dv)))
    df = [k for k in cand if dv.get(k) == 'D_FAIL']
    print('## D_FAIL orbits: %d; minimal relator length of the orbit key: %s' % (
        len(df), ', '.join('%d: %d' % kv for kv in sorted(Counter(minlen(k) for k in df).items()))))
    print('##   (a key with a relator of length 2: not S^3 by the Corollary of section 1, modulo HOT)')
    q = {}
    for fn in sorted(glob.glob(path('dfail33*.p*'))):
        for l in open(fn):
            if '\t' not in l:
                continue
            k, r = l.rstrip('\n').split('\t', 1)
            if r.startswith('QUOT') and k not in q:
                q[k] = r.split(' IMG ')[0][5:]
    grp = Counter(q[k] for k in df if k in q)
    print('## PSL(2,p) quotients (pslq --trace, p <= 113): %d / %d D_FAIL orbits' % (sum(grp.values()), len(df)))
    print('  ' + ', '.join('%s %d' % kv for kv in sorted(grp.items(), key=lambda kv: int(kv[0].split(',')[1].rstrip(')')))))
    show('permcheck of certificates/round55_thick_m33_partial.json', 'permcheck33.out')
    gl = [l.split() for l in (lines('gapchk33.out') or []) if not l.startswith('{')]
    same = sum(1 for f in gl if len(f) == 6 and f[1] == f[2] == f[4] == 'true' and f[3] == f[5])
    show('GAP check (round54_thick_gapcheck.py)', 'gapchk33.out', keep=lambda l: l.startswith('{'))
    print('  relators trivial, image non-trivial and transitive, |image| = |PSL(2,p)|: %d / %d' % (same, len(gl)))
    opn = [k for k in df if k not in q]
    print('## open D_FAIL orbits (no certificate yet): %d (minimal relator length of the key: %s)' % (
        len(opn), ', '.join('%d: %d' % kv for kv in sorted(Counter(minlen(k) for k in opn).items()))))
    for k in opn:
        print('  OPEN\t' + k)
    triv = [f for f in filt if len(f) > 4 and obviously_trivial(f[0])]
    print('## orbits whose group is trivial by Tietze substitution (S^3, by Perelman): %d of %d' % (len(triv), len(filt)))
    for f in triv:
        print('  S3\t%s\tdmfilter %s\tdtest %s\tminimal relator length of the key %d' % (
            f[0], f[4], dv.get(f[0], '-'), minlen(f[0])))
    for fn in (pre + '.hot', pre + 'cand.hot'):
        ls = lines(fn) or []
        print('## Criterion H on %s: %s' % (fn, [l for l in ls if l.startswith('# summary')]))
        for l in ls:
            f = l.split('\t')
            if len(f) > 2 and f[2] == 'CUT2':
                print('  CUT2\treading %s\tgroup trivial by substitution: %s' % (f[0], obviously_trivial(f[0])))
    print('## D_FAIL orbits, one per line: key, minimal relator length, quotient or OPEN')
    for k in df:
        print('  %s\t%d\t%s' % (k, minlen(k), q.get(k, 'OPEN')))


if __name__ == '__main__':
    main()
