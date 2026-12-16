#!/usr/bin/env python3
"""Round 50 en §1.4 (experiments/round50_en_threshold.py): the threshold of Theorem 1.6 from the minimal-cost tables of the
local search (round50_en_xfree, MODE 1, budget 221).  Usage: round50_en_threshold.py RESULTS_FILE
(reads the tables after the headers '## round50_en_xfree x 221 90 10 1' and '## round50_en_xfree X 221 90 10 1').
c(l) = minimal cost of a segment whose reduction is a P^inf-factor of length exactly l without a good literal stretch letter;
cbar(l) = min_{l' >= l} c(l') (cost of a piece of length >= l; lengths beyond the table cost > 221).
Contiguous case: A fails only if cbar(|M|) <= 215.  Split case: only if cbar(l1) + cbar(l2) <= 215 with l1 + l2 >= |M| - 1."""
import sys
def table(f, header):
    lines = open(f).read().split('\n')
    i = lines.index(header)
    for line in lines[i + 1:]:
        if line.startswith('min cost by length:'):
            d = {}
            for tok in line.split(':', 1)[1].split():
                a, b = tok.split(':'); d[int(a)] = int(b)
            return d
INF = 10 ** 9
def analyse(c, Mlen, name, BUD=215):
    Lmax = max(c)
    cbar = {l: min([c[k] for k in c if k >= l], default=INF) for l in range(0, Lmax + 2)}
    Lc = max(l for l in cbar if cbar[l] <= BUD)
    Ls = max(l1 + l2 for l1 in cbar for l2 in cbar if cbar[l1] + cbar[l2] <= BUD)
    nmin = None
    for n in range(5, 200):
        M = Mlen(n)
        if M > Lc and M - 1 > Ls:
            if nmin is None: nmin = n
        else:
            nmin = None
    print(f'{name}: table up to length {Lmax}; cbar = {[cbar[l] for l in range(Lmax + 2)]}')
    print(f'   contiguous bound {Lc}; split bound {Ls}; a good literal letter exists for all n >= {nmin}')
    return nmin
f = sys.argv[1]
a = analyse(table(f, '## round50_en_xfree x 221 90 10 1'), lambda n: 6 * (n - 2) + 5, 'x / P+ (|M+| = 6(n-2)+5)')
b = analyse(table(f, '## round50_en_xfree X 221 90 10 1'), lambda n: 6 * (n - 3) + 9, 'X / P- (|M-| = 6(n-3)+9)')
print('A_n holds for every n >=', max(a, b), '(Theorem 1.6; uses Lemma 1.1, n >= 8)')
