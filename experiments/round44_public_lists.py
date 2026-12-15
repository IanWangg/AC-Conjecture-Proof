#!/usr/bin/env python3
"""Round 44 (track public): Aut-level keys of every public list of balanced 2-generator presentations.

Reads downloaded public data (run with python3 -I -B; nothing downloaded is executed) and writes one
TSV line per list entry:  minlen <TAB> key1,key2 <TAB> source <TAB> id <TAB> status
where key1,key2 is the canonical key of the Aut(F2)-orbit of the presentation (cyclic words, relator
inversion and order, all automorphisms), computed by the Round 25 engine
`experiments/round25_c4_orbit.cpp --canon-stdin` (Whitehead-minimal pair, minimal key over the minimal set).
Equal keys <=> the two presentations differ by automorphisms, inversions, cyclic permutations and
the order of the relators, each an AC move or an automorphism; AC-triviality is Aut-invariant.

Sources (paths are given on the command line):
  ACSX  data/ of github.com/Math-AI-Caltech/ACSolverX (1190MS.txt, AC19.txt, AC19_extended.txt, AC1M.txt.gz):
        one presentation per line, Python list of 2L ints (1=x,-1=X,2=y,-2=Y,0=pad), first half r1.
  ACS   github.com/shehper/AC-Solver: ac_solver/search/miller_schupp/data/{all,greedy_solved,bfs_solved}_presentations.txt
        and barcode_analysis/5_steps_neibourhoods/unsolved_miller_schupp_presentations.txt (same int format).
  SAIR  github.com/SAIRcompetition/Andrews-Curtis competition/problems/ac.jsonl ("<x, y | w1 = 1; w2 = 1>")
        with the status of each challenge from the public snapshot api.sair.foundation/api/acc/discoveries/snapshot?problem=ac.

Usage:
  python3 -I -B round44_public_lists.py ENGINE ACSX_DATA ACS_REPO SAIR_AC_JSONL SAIR_SNAPSHOT_JSON OUT.tsv
"""
import ast
import gzip
import json
import os
import re
import subprocess
import sys

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
D = {1: 'x', -1: 'X', 2: 'y', -2: 'Y'}


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def cyc_red(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def from_ints(lst):
    n = len(lst) // 2
    w1 = ''.join(D[v] for v in lst[:n] if v)
    w2 = ''.join(D[v] for v in lst[n:] if v)
    return cyc_red(w1), cyc_red(w2)


def int_file(path):
    op = gzip.open if path.endswith('.gz') else open
    with op(path, 'rt') as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if line:
                yield i, from_ints(ast.literal_eval(line))


def parse_sair(desc):
    m = re.search(r'<\s*x\s*,\s*y\s*\|(.*)>', desc)
    rels = []
    for part in m.group(1).split(';'):
        part = part.strip()
        assert part.endswith('= 1'), part
        toks = part[:-3].split()
        w = ''
        for t in toks:
            if t == 'x': w += 'x'
            elif t == 'x^-1': w += 'X'
            elif t == 'y': w += 'y'
            elif t == 'y^-1': w += 'Y'
            else: raise ValueError(t)
        rels.append(cyc_red(w))
    assert len(rels) == 2
    return rels[0], rels[1]


def main():
    engine, acsx, acs, sair, snap, out = sys.argv[1:7]
    entries = []   # (w1, w2, source, id, status)
    for name, status in [('1190MS.txt', 'MS-benchmark'), ('AC19.txt', 'AC-trivial'),
                         ('AC19_extended.txt', 'AC-trivial'), ('AC1M.txt.gz', 'AC-trivial')]:
        for i, (a, b) in int_file(os.path.join(acsx, name)):
            entries.append((a, b, 'ACSX/' + name, str(i), status))
    base = os.path.join(acs, 'ac_solver/search/miller_schupp/data')
    for name, status in [('all_presentations.txt', 'MS-benchmark'), ('greedy_solved_presentations.txt', 'AC-trivial'),
                         ('bfs_solved_presentations.txt', 'AC-trivial')]:
        for i, (a, b) in int_file(os.path.join(base, name)):
            entries.append((a, b, 'ACS/' + name, str(i), status))
    for i, (a, b) in int_file(os.path.join(acs, 'barcode_analysis/5_steps_neibourhoods/unsolved_miller_schupp_presentations.txt')):
        entries.append((a, b, 'ACS/unsolved_miller_schupp_presentations.txt', str(i), 'unsolved(2024)'))
    st = {}
    sj = json.load(open(snap))
    for it in sj['data']['items']:
        st[it['challengeId']] = it['status']
    with open(sair) as f:
        for line in f:
            d = json.loads(line)
            a, b = parse_sair(d['description'])
            entries.append((a, b, 'SAIR/ac.jsonl', d['challenge_id'], 'SAIR-' + st.get(d['challenge_id'], '?')))
    uniq = {}
    for a, b, *_ in entries:
        if a and b:
            uniq.setdefault(f'{a},{b}', None)
    keys = list(uniq)
    # pairs go to the engine through a pipe (no temporary file)
    res = subprocess.run([engine, '--canon-stdin'], input='\n'.join(keys) + '\n', capture_output=True, text=True, check=True)
    lines = res.stdout.splitlines()
    assert len(lines) == len(keys), (len(lines), len(keys))
    for k, l in zip(keys, lines):
        p = l.split()
        uniq[k] = ('OVERFLOW', '') if p[0] == 'OVERFLOW' else (p[0], p[1] + ',' + p[2])
    with open(out, 'w') as f:
        for a, b, src, i, status in entries:
            if not (a and b):
                f.write(f'0\tEMPTY\t{src}\t{i}\t{status}\n')
                continue
            ml, key = uniq[f'{a},{b}']
            f.write(f'{ml}\t{key}\t{src}\t{i}\t{status}\n')
    print(len(entries), 'entries,', len(keys), 'distinct raw pairs')


if __name__ == '__main__':
    main()
