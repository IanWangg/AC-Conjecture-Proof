#!/usr/bin/env python3
"""Round 45 (track thick): independent negative check of the component scan with lineage W's code.

For every orbit key (a Whitehead-minimal representative) listed in a round45_thick_test --ckpt orbits file, run
lineage W's planar-link parity relaxation (experiments/planar_link_parity.py, charts K4 / diamond / C4) and pass every
PARITY_OBSTRUCTION certificate to W's separately written verifier (experiments/verify_link_parity.py).  A verified
obstruction excludes every admissible planar embedding of the key's Whitehead graph, i.e. the key's presentation
complex is not thickenable (fixed basis), independently of round45_thick_test.cpp.  PARITY_CONSISTENT and
UNSUPPORTED rows are inconclusive (the relaxation is only necessary).  Neither W module is modified.

Usage: python3 -B round45_thick_parity_audit.py ORBITS.tsv OUT.json [--limit N]
"""
import collections
import hashlib
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from planar_link_parity import decide            # lineage W
from verify_link_parity import verify_certificate  # lineage W, separate verifier


def main():
    fn, out = sys.argv[1], sys.argv[2]
    limit = int(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[3] == '--limit' else 0
    t0 = time.time()
    counts = collections.Counter()
    kinds = collections.Counter()
    ours_vs_w = collections.Counter()
    eqs = 0
    digest = hashlib.sha256()
    inconclusive = []
    n = 0
    for line in open(fn):
        if line.startswith('#'):
            continue
        t = line.rstrip('\n').split('\t')
        if len(t) < 7 or t[4] == 'OVERFLOW':
            continue
        a, b = t[1].split(',')
        ours = 'POS' if int(t[5]) > 0 else 'NEG'
        cert = decide([a, b])
        st = cert['status']
        if st == 'PARITY_OBSTRUCTION':
            rev = verify_certificate(cert)
            assert rev['status'] == 'PASS', (a, b, rev)
            eqs += rev['equations']
            kinds[cert.get('kind', '?')] += 1
            st = 'PARITY_OBSTRUCTION_VERIFIED'
        else:
            if len(inconclusive) < 200:
                inconclusive.append([a, b, st])
        counts[st] += 1
        ours_vs_w[ours + '/' + st] += 1
        digest.update((a + ',' + b + ':' + st + '\n').encode())
        n += 1
        if n % 20000 == 0:
            print('progress', n, dict(counts), round(time.time() - t0, 1), flush=True)
        if limit and n >= limit:
            break
    res = {'orbits_file': os.path.basename(fn), 'keys': n, 'w_status': dict(counts), 'chart_kinds': dict(kinds),
           'ours_vs_w': dict(ours_vs_w), 'verified_xor_equations': eqs, 'result_stream_sha256': digest.hexdigest(),
           'inconclusive_sample': inconclusive[:50], 'seconds': round(time.time() - t0, 1)}
    json.dump(res, open(out, 'w'), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != 'inconclusive_sample'}))


if __name__ == '__main__':
    main()
