#!/usr/bin/env python3
"""Round 27 (track newcand): Aut-level lookup of candidate presentations in public lists.

Copy-modify of experiments/round26_routes_public_lists.py: instead of matching modulo the 8 signed
letter permutations only, every list entry is reduced to the canonical key of its Aut(F2)-orbit
(cyclic words, relator inversion and order, all automorphisms) by the Round 25 orbit engine
(`round25_c4_orbit.cpp --canon-stdin`: Whitehead-minimal pair, minimal key over the minimal set).
Two presentations with the same key are equivalent under Aut(F2) and the moves inversion / cyclic
permutation / swapping relators (each an AC move or an automorphism); hence a match of a candidate
with an AC-trivial list member proves the candidate AC-trivial, and a match with any member shows the
two questions coincide.  No match says nothing about AC status.

Usage (run with python3 -I -B, it reads downloaded data):
  python3 -I -B experiments/round27_newcand_publookup.py ENGINE ACSOLVERX_DATA_DIR SAIR_AC_JSONL OUT.json \
      NAME=w1,w2 [NAME=w1,w2 ...]
Entries with a relator longer than 150 letters after cyclic reduction are skipped (engine scratch
limit 160) and counted; entries whose Whitehead-minimal length exceeds the engine key limit (58)
are reported by the engine as OVERFLOW and counted (they cannot match a candidate of minimal length
<= 58).
"""
import ast
import gzip
import json
import os
import re
import subprocess
import sys
import tempfile

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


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
    d = {1: 'x', -1: 'X', 2: 'y', -2: 'Y'}
    lst = list(lst)
    n = len(lst) // 2
    return [''.join(d[v] for v in lst[:n] if v != 0), ''.join(d[v] for v in lst[n:] if v != 0)]


def parse_desc(d):
    m = re.search(r'<\s*x\s*,\s*y\s*\|(.*)>', d)
    rels = []
    for part in m.group(1).split(';'):
        part = re.sub(r'=\s*1\s*\.?$', '', part.strip()).strip()
        tok = {'x': 'x', 'y': 'y', 'x^-1': 'X', 'y^-1': 'Y'}
        rels.append(''.join(tok[t] for t in part.split()))
    return rels


def canon_batch(engine, pairs):
    """pairs: list of (w1, w2) -> list of key strings 'k1,k2' or None (overflow)"""
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as f:
        for a, b in pairs:
            f.write(a + ',' + b + '\n')
        name = f.name
    try:
        with open(name) as fin:
            p = subprocess.run([engine, '--canon-stdin'], stdin=fin, capture_output=True, text=True)
    finally:
        os.unlink(name)
    lines = [l for l in p.stdout.split('\n') if l.strip()]
    assert len(lines) == len(pairs), (len(lines), len(pairs), p.stderr[-500:])
    out = []
    for l in lines:
        if l.startswith('OVERFLOW'):
            out.append(None)
        else:
            t = l.split()
            out.append((int(t[0]), t[1] + ',' + t[2]))
    return out


def main():
    engine, datadir, sair_jsonl, outp = sys.argv[1:5]
    cands = {}
    for arg in sys.argv[5:]:
        k, v = arg.split('=')
        cands[k] = [red(w) for w in v.split(',')]
    ck = canon_batch(engine, [tuple(v) for v in cands.values()])
    keys = {}
    for (k, v), c in zip(cands.items(), ck):
        keys[k] = c
    by_key = {}
    for k, c in keys.items():
        by_key.setdefault(c[1], []).append(k)
    result = {'engine': engine, 'candidates': {k: {'input': cands[k], 'minlen': keys[k][0], 'key': keys[k][1]} for k in cands},
              'lists': {}}
    print('candidate keys:', {k: keys[k] for k in cands}, flush=True)
    for name in ['1190MS.txt', 'AC19.txt', 'AC19_extended.txt', 'AC1M.txt.gz', 'SAIR_ac.jsonl']:
        entries = []
        if name == 'SAIR_ac.jsonl':
            for l in open(sair_jsonl):
                if l.strip():
                    p = json.loads(l)
                    entries.append((p['challenge_id'], parse_desc(p['description'])))
        else:
            path = datadir.rstrip('/') + '/' + name
            opener = (lambda q: gzip.open(q, 'rt')) if name.endswith('.gz') else open
            with opener(path) as f:
                n = 0
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    n += 1
                    entries.append((n, from_ints(ast.literal_eval(line))))
        skipped = 0
        batch, ids = [], []
        for i, rels in entries:
            a, b = cyc_red(rels[0]), cyc_red(rels[1])
            if len(a) > 150 or len(b) > 150 or not a or not b:
                skipped += 1
                continue
            batch.append((a, b))
            ids.append((i, a + '/' + b))
        hits = {}
        overflow = 0
        minlen_hist = {}
        CH = 200000
        for s in range(0, len(batch), CH):
            res = canon_batch(engine, batch[s:s + CH])
            for (i, txt), r in zip(ids[s:s + CH], res):
                if r is None:
                    overflow += 1
                    continue
                minlen_hist[r[0]] = minlen_hist.get(r[0], 0) + 1
                for k in by_key.get(r[1], []):
                    hits.setdefault(k, []).append([i, txt])
        result['lists'][name] = {'count': len(entries), 'skipped_long': skipped, 'overflow': overflow,
                                 'hits': {k: v[:10] for k, v in hits.items()},
                                 'hit_counts': {k: len(v) for k, v in hits.items()},
                                 'minlen_histogram': dict(sorted(minlen_hist.items()))}
        print(name, len(entries), 'skipped', skipped, 'overflow', overflow, 'hits', {k: len(v) for k, v in hits.items()}, flush=True)
    json.dump(result, open(outp, 'w'), indent=1)
    print('wrote', outp)


if __name__ == '__main__':
    main()
