#!/usr/bin/env python3
"""Round 34, track twisted: status of the two open lists from the METASEP certificates.

Usage:
  python3 experiments/round34_twisted_status.py \
      results/round34_coord_open1.txt results/round33_coord_open_fl2.txt \
      results/round33_collins_status.txt certificates/round34_twisted_meta_sep.txt

A half (W, u, t) is refuted ("NO": u is not conjugate to t^{+-1} in <x,y|W>) iff a METASEP line with the same
(W, u, t) exists; W is compared up to cyclic permutation and inversion (same group), u and t up to cyclic
permutation and inversion (the question u ~ t^{+-1} is invariant under both).  The certificates themselves are
validated separately by experiments/round34_twisted_metacheck.py and experiments/round34_twisted_metacheck.g.

FL1-open list (results/round34_coord_open1.txt): one YES half eliminates its candidate; a NO refutes the half.
FL2 list (results/round33_coord_open_fl2.txt): a candidate needs BOTH halves YES; one NO half refutes it.
The Round 33 statuses (results/round33_collins_status.txt) are carried forward for the 30 refuted candidates.
"""
import sys
from collections import Counter, OrderedDict


def inv(w):
    return w[::-1].swapcase()


def canon(w):
    """canonical representative of w up to cyclic permutation and inversion"""
    c = [w[i:] + w[:i] for i in range(len(w))] + [inv(w)[i:] + inv(w)[:i] for i in range(len(w))]
    return min(c) if c else ''


def key(W, u, t):
    return (canon(W), canon(u), canon(t))


def main():
    open1, fl2, st33, certf = sys.argv[1:5]
    certs = {}
    for line in open(certf):
        if line.startswith('METASEP'):
            f = line.split()
            certs[key(f[1], f[2], f[3])] = ' '.join(f[4:])
    print('# Round 34 twisted: status of the FL1-open halves and of the 63 FL2 candidates (computed).')
    print('# Reproduce: python3 experiments/round34_twisted_status.py %s %s %s %s' % (open1, fl2, st33, certf))
    print('# certificates read: %d distinct halves' % len(certs))
    # ---------- FL1-open halves ----------
    print('#')
    print('# === Part 1: FL1-open halves (%s) ===' % open1)
    print('# Lines: OPEN1 family W u t R status [certificate data]')
    tot = Counter(); ref = Counter()
    for line in open(open1):
        if not line.startswith('OPEN1HALF'):
            continue
        f = [z.strip() for z in line.split('|')]
        fam = f[0].split()[1]; W = f[1].split()[1]; u = f[2].split()[1]; t = f[3].split()[1]; R = f[4].split()[1]
        k = key(W, u, t)
        tot[fam] += 1
        if k in certs:
            ref[fam] += 1
            print('OPEN1 %s %s %s %s R=%s NO %s' % (fam, W, u, t, R, certs[k]))
        else:
            print('OPEN1 %s %s %s %s R=%s open' % (fam, W, u, t, R))
    for fam in sorted(tot):
        print('# FL1-open family %s: halves %d, refuted (NO) %d, YES/eliminated 0, open %d'
              % (fam, tot[fam], ref[fam], tot[fam] - ref[fam]))
    print('# FL1-open total: halves %d, refuted %d, open %d' % (sum(tot.values()), sum(ref.values()),
                                                               sum(tot.values()) - sum(ref.values())))
    # ---------- FL2 candidates ----------
    print('#')
    print('# === Part 2: the 63 FL2 candidates (%s; Round 33 status %s) ===' % (fl2, st33))
    print('# Lines: line N family status33 -> status34 H1 <NO|open> H2 <NO|open>  ("line N" = line number in %s)' % fl2)
    lines = open(fl2).read().split('\n')
    s33 = OrderedDict()
    for line in open(st33):
        if line.startswith('line '):
            f = line.split()
            s33[int(f[1])] = (f[2], f[3])
    fin = Counter(); famtot = Counter()
    for n, (fam, s) in s33.items():
        L = lines[n - 1]
        assert L.startswith('OPENCAND'), (n, L[:40])
        parts = [z.strip() for z in L.split('|')]
        h1 = parts[1].split(); h2 = parts[2].split()
        assert h1[0] == 'H1' and h2[0] == 'H2' and parts[0].split()[1] == fam
        r1 = key(h1[1], h1[2], h1[3]) in certs
        r2 = key(h2[1], h2[2], h2[3]) in certs
        famtot[fam] += 1
        if s == 'refuted':
            new = 'refuted(R33)'
        elif r1 or r2:
            new = 'refuted(R34)'
        else:
            new = 'open'
        fin[(fam, new)] += 1
        print('line %d %s %s -> %s H1 %s H2 %s' % (n, fam, s, new, 'NO' if r1 else 'open', 'NO' if r2 else 'open'))
    for fam in sorted(famtot):
        a = fin[(fam, 'refuted(R33)')]; b = fin[(fam, 'refuted(R34)')]; c = fin[(fam, 'open')]
        print('# FL2 family %s: candidates %d, refuted %d (Round 33: %d, Round 34: %d), eliminated 0, open %d'
              % (fam, famtot[fam], a + b, a, b, c))
    A = sum(v for (f, s), v in fin.items() if s == 'refuted(R33)')
    B = sum(v for (f, s), v in fin.items() if s == 'refuted(R34)')
    C = sum(v for (f, s), v in fin.items() if s == 'open')
    print('# FL2 total: candidates %d, refuted %d (Round 33: %d, Round 34: %d), eliminated 0, open %d'
          % (sum(famtot.values()), A + B, A, B, C))


if __name__ == '__main__':
    main()
