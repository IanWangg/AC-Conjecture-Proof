#!/usr/bin/env python3
"""Round 36, track fthree: every FAMOPEN question of the runs file is answered by a certificate.

For each line  FAMOPEN W <W> s1 <s1> tau <seq> -> <u> s2 <v> ...  of the given runs file(s), look for a line
CASE name W' u' v'  in the certificate files with W' = W up to cyclic permutation and inversion and {u', v'} = {u, v}
up to cyclic permutation and inversion of each word (G_W depends only on the cyclic class of W^{+-1}, and the question
"u ~ v^{+-1}" is symmetric in u, v and invariant under these changes).  Also checks that every CASE line carries a
SEP or SL2SEP line (whose validity is checked by round36_fthree_covercheck.g, round31_bridge2_check.py and
round32_conj_sl2check.py).
Usage: python3 round36_fthree_coverage.py RUNS_FILE -- CERT_FILE [CERT_FILE ...]
"""
import sys


def inv(w):
    return w[::-1].swapcase()


def canon(w):
    c = []
    for v in (w, inv(w)):
        c += [v[i:] + v[:i] for i in range(len(v))]
    return min(c) if c else ''


def main():
    k = sys.argv.index('--')
    runs, certs = sys.argv[1:k], sys.argv[k + 1:]
    known = {}
    nocert = []
    for fn in certs:
        cur = None
        names_sep = set()
        cases = []
        for line in open(fn):
            p = line.split()
            if not p:
                continue
            if p[0] == 'CASE' and len(p) == 5:
                cases.append(p[1:])
            elif p[0] in ('SEP', 'SL2SEP') and len(p) > 2:
                names_sep.add(p[1])
        for name, W, u, v in cases:
            if name not in names_sep:
                nocert.append(name)
            key = (canon(W),) + tuple(sorted((canon(u), canon(v))))
            known[key] = name
    n = miss = skipped = 0
    for fn in runs:
        for line in open(fn):
            if not line.startswith('FAMOPEN'):
                continue
            p = line.split()
            if len(p) < 11 or p[5] != 'tau' or p[7] != '->' or p[9] != 's2':
                skipped += 1
                continue
            W, u, v = p[2], p[8], p[10]
            n += 1
            key = (canon(W),) + tuple(sorted((canon(u), canon(v))))
            if key not in known:
                miss += 1
                print('NOT ANSWERED', line.strip())
    print('certificate files %d: cases %d, cases without a SEP/SL2SEP line %d' % (len(certs), len(known), len(nocert)))
    print('FAMOPEN lines %d: answered by a certificate case %d, not answered %d (other-format lines skipped %d)'
          % (n, n - miss, miss, skipped))


if __name__ == '__main__':
    main()
