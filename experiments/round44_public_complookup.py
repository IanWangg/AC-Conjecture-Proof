#!/usr/bin/env python3
"""Round 44 (track public): intersect closed Aut-quotient AC components of the programme's candidates with
every public list of balanced presentations (keys from round44_public_lists.py).

For each candidate U the Round 25 engine (experiments/round25_c4_orbit.cpp, compiled as r25orb) builds the
component of U's Aut-orbit in the Aut-quotient AC graph, expanding every orbit of canonical length <= cap
(store = cap + 2).  Every stored orbit O satisfies gamma(K_O) ~AC U for some automorphism gamma.  A public
entry whose Aut-orbit is stored is therefore AC-equivalent, up to an automorphism, to U:
  * a stored entry of an AC-trivial list would make U AC-trivial (Aut-invariance of AC-triviality);
  * a stored entry of an unsolved list identifies U's question with a public open question.
No hit says nothing about AC status.

Usage: python3 -B round44_public_complookup.py ENGINE PUBLIC_KEYS.tsv WORKDIR OUT.json TIMELIMIT SPEC...
SPEC = name:w1,w2:cap
"""
import collections
import json
import os
import re
import subprocess
import sys
import time


def main():
    engine, keyfile, work, out, tl = sys.argv[1:6]
    specs = sys.argv[6:]
    os.makedirs(work, exist_ok=True)
    pub = collections.defaultdict(list)    # key -> [(src, id, status)]
    minlen = {}
    for line in open(keyfile):
        ml, key, src, i, st = line.rstrip('\n').split('\t')
        if key in ('', 'EMPTY') or ml in ('OVERFLOW', '0'):
            continue
        pub[key].append((src, i, st))
        minlen[key] = int(ml)
    res = {}
    for spec in specs:
        name, pres, cap = spec.split(':')
        cap = int(cap)
        store = cap + 2
        ck = os.path.join(work, f'{name}_c{cap}.ckpt')
        t0 = time.time()
        r = subprocess.run([engine, '--source', pres, '--cap', str(cap), '--ref', 'none', '--maxorbits', '30000000',
                            '--timelimit', tl, '--save', ck], capture_output=True, text=True)
        stats = [l for l in r.stdout.splitlines() if l.startswith('orbits stored')]
        bylen = [l for l in r.stdout.splitlines() if l.startswith('orbits by canonical length')]
        lk = os.path.join(work, f'{name}_c{cap}.lookup')
        sel = [k for k in pub if minlen[k] <= store]
        with open(lk, 'w') as f:
            f.write('\n'.join(sel) + '\n')
        r2 = subprocess.run([engine, '--load', ck, '--lookup', lk], capture_output=True, text=True)
        found = []
        for l in r2.stdout.splitlines():
            m = re.match(r'LOOKUP (\S+) FOUND id (\d+) len (\d+) expanded (\d+) frame (\S+)', l)
            if m:
                found.append({'key': m.group(1), 'len': int(m.group(3)), 'frame': m.group(5),
                              'entries': pub[m.group(1)][:20], 'n_entries': len(pub[m.group(1)])})
        summary = [l for l in r2.stdout.splitlines() if l.startswith('lookup:')]
        res[name] = {'source': pres, 'cap': cap, 'store': store, 'engine_stats': stats, 'by_length': bylen,
                     'lookup_keys': len(sel), 'lookup_summary': summary, 'found': found,
                     'seconds': round(time.time() - t0, 1)}
        print(name, cap, stats, summary, 'FOUND', len(found), flush=True)
    json.dump(res, open(out, 'w'), indent=1)


if __name__ == '__main__':
    main()
