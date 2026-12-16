#!/usr/bin/env python3
"""Round 52 exact: per-pair tally of the rigorous T_4 filter (research/round-52-exact.md section 3).

The filter is Round 49's tiling model at sigma = 4 with the sigma <= 3 tile list (no pocket tiles P, DL*, DR*) and without the
hanging-disc condition (Lemma NP_4), built by experiments/round52_exact_t4patch.py from experiments/round49_exact_tile.cpp.

usage: round52_exact_t4tally.py CANDOUT DR2FILE SECTION [R49FILE]
  CANDOUT  output of `tile4r cand split/X_s4.txt L 4` (one CAND line per pair: 'cands' weak C4 candidates, 'kept' T_4-tileable
           ones followed by the kept words)
  DR2FILE  a file with one CERT3 line per pair (DR2^full verdict, last field); SECTION selects the lines after the header
           '## SECTION' (Round 49/50 results files) or after '# (k)' when SECTION is '(k)' (results/round49_exact_sigma4_b27.txt)
  R49FILE  optional: results/round49_exact_sigma4_b27.txt, to compare the kept words with Round 49's heuristic T_4 (NEW4: words)
  A SECTION written NAME+exact1 means: the section lists CERT3 lines only for the non-EXACT1 pairs (results/round49_exact_q3b.txt,
  f3_b21_s4); a pair without a CERT3 line is then EXACT1.  In every case the per-verdict pair and line counts are checked against
  the section's '# certify3 pairs:' / '# certify3 lines:' summaries.

Per-pair verdict:  S4-NONE   DR2 EXACT1 (DR2^full words <= L are {u}) and no T_4-tileable weak C4 candidate: no partner other than
                             u with sigma <= 2 and none with sigma = 4 (the sigma = 3 component of these lines is not examined)
                   S4-OPEN   DR2 EXACT1 and some kept word
                   otherwise the DR2 verdict (U3SITE / SKIP-BUDGET / MULTI)
"""
import sys
from collections import Counter, OrderedDict


VERDICTS = ('EXACT1', 'MULTI', 'SKIP-BUDGET', 'U3SITE', 'CAND3')


def cert3(path, section):
    out, cur, summ = OrderedDict(), None, {}
    for line in open(path):
        if line.startswith('## '):
            cur = line[3:].strip()
            continue
        if line.startswith('# ('):
            cur = line[2:line.index(')') + 1]
            continue
        if cur == section and line.startswith('CERT3 W'):
            t = line.split()
            u = t[t.index('u') + 1]
            vs = [x for x in t if x in VERDICTS]  # a MULTI line ends with the partner words, not the verdict
            out[(t[2], u)] = (vs[-1] if vs else t[-1], int(t[t.index('lines') + 1]))
        if cur == section and (line.startswith('# certify3 pairs:') or line.startswith('# certify3 lines:')):
            d = {}
            for item in line.split(':', 1)[1].split(','):
                if ':' in item:
                    k, v = item.split(':')
                    k = k.strip().strip("'")
                    if k in VERDICTS:
                        d[k] = int(v)
            summ[line.split()[2].rstrip(':')] = d
    return out, summ


def r49_new4(path):
    out = {}
    for line in open(path):
        if line.startswith('S4 W'):
            t = line.split()
            out[(t[2], t[t.index('u') + 1])] = set(x[5:] for x in t if x.startswith('NEW4:'))
    return out


def main():
    candout, dr2file, section = sys.argv[1:4]
    r49 = r49_new4(sys.argv[4]) if len(sys.argv) > 4 else None
    omitted_exact1 = section.endswith('+exact1')
    if omitted_exact1:
        section = section[:-len('+exact1')]
    dr2, summ = cert3(dr2file, section)
    bypairs, bylines = Counter(), Counter()
    pairs, lines, cands, kept, nr49 = Counter(), Counter(), Counter(), Counter(), Counter()
    seen = 0
    print('# round52_exact_t4tally.py %s %s %s%s' % (candout, dr2file, section, ' ' + sys.argv[4] if r49 is not None else ''))
    for line in open(candout):
        if not line.startswith('CAND W'):
            continue
        t = line.split()
        W, u = t[2], t[t.index('u') + 1]
        nl = int(t[t.index('lines') + 1])
        nc = int(t[t.index('cands') + 1])
        k = t.index('kept')
        nk = int(t[k + 1])
        words = t[k + 2:]
        assert len(words) == nk, line[:200]
        assert u not in words
        if (W, u) not in dr2:
            if not omitted_exact1:
                sys.exit('no DR2 verdict for W %s u %s' % (W, u))
            v2, nl2 = 'EXACT1', nl
        else:
            v2, nl2 = dr2[(W, u)]
            seen += 1
        assert nl2 == nl, (W, u, nl, nl2)
        bypairs[v2] += 1
        bylines[v2] += nl
        if v2 == 'EXACT1':
            verdict = 'S4-NONE' if nk == 0 else 'S4-OPEN'
        else:
            verdict = v2
        extra = ''
        if r49 is not None:
            old = r49[(W, u)]
            extra = ' r49kept %d common %d' % (len(old), len(old & set(words)))
            nr49[verdict] += len(old)
        pairs[verdict] += 1
        lines[verdict] += nl
        cands[verdict] += nc
        kept[verdict] += nk
        print('T4R W %s u %s lines %d dr2 %s weakC4 %d T4kept %d%s %s' % (W, u, nl, v2, nc, nk, extra, verdict))
    assert seen == len(dr2), (seen, len(dr2))
    assert summ.get('pairs') == dict(bypairs) and summ.get('lines') == dict(bylines), (summ, bypairs, bylines)
    print('# DR2 verdicts match the certify3 summary: pairs %s lines %s' % (dict(sorted(bypairs.items())),
                                                                          dict(sorted(bylines.items()))))
    for v in sorted(pairs):
        print('# %s pairs %d lines %d weakC4 %d T4kept %d%s' % (v, pairs[v], lines[v], cands[v], kept[v],
                                                              ' (Round 49 heuristic T4 kept %d)' % nr49[v] if r49 else ''))
    print('# total pairs %d lines %d weakC4 %d T4kept %d' % (sum(pairs.values()), sum(lines.values()), sum(cands.values()),
                                                           sum(kept.values())))


if __name__ == '__main__':
    main()
