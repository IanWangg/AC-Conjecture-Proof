#!/usr/bin/env python3
"""Round 48 (track thick): merge non-triviality certificates into one JSON file in the format of
round48_thick_permcheck.py: {"orbits": {key: {"minlen": m, "method": "LOWINDEX"|"QUOT", "detail": "... IMG P1 ; P2 ; P3"}}}.

Inputs: ROWS.tsv (key <tab> minlen ...; the orbits to certify), then any number of
  *.txt  outputs of round48_thick_lowidx (key <tab> LOWINDEX n IMG ... | NONE | BUDGET) or of round48_thick_pslq
         (key <tab> QUOT PSL(2,p) IMG ... | NONE), and
  *.json outputs of round48_thick_gapg.py (method QUOT/LOWINDEX with IMG detail; other methods ignored).
The first certificate found for a key is kept.  Keys of ROWS.tsv without certificate are listed in OUT.missing.txt.

Usage: python3 -I -B round48_thick_li2json.py ROWS.tsv OUT.json IN1 [IN2 ...]
"""
import json
import sys


def main():
    rows, out, ins = sys.argv[1], sys.argv[2], sys.argv[3:]
    minlen = {}
    for line in open(rows):
        f = line.rstrip('\n').split('\t')
        if len(f) >= 2 and f[0]:
            minlen[f[0]] = int(f[1])
    cert = {}
    for fn in ins:
        if fn.endswith('.json'):
            for key, v in json.load(open(fn))['orbits'].items():
                if key in minlen and key not in cert and v.get('method') in ('QUOT', 'LOWINDEX') and 'IMG' in v.get('detail', ''):
                    cert[key] = {'minlen': minlen[key], 'method': v['method'], 'detail': v['detail']}
        else:
            for line in open(fn):
                f = line.rstrip('\n').split('\t')
                if len(f) == 2 and f[0] in minlen and f[0] not in cert and 'IMG' in f[1]:
                    for meth in ('LOWINDEX', 'QUOT'):
                        if f[1].startswith(meth + ' '):
                            cert[f[0]] = {'minlen': minlen[f[0]], 'method': meth, 'detail': f[1][len(meth) + 1:]}
    json.dump({'orbits': cert}, open(out, 'w'), indent=0, sort_keys=True)
    miss = [k for k in minlen if k not in cert]
    with open(out.rsplit('.', 1)[0] + '.missing.txt', 'w') as fh:
        for k in miss:
            fh.write('%s\t%d\n' % (k, minlen[k]))
    print(json.dumps({'rows': len(minlen), 'certified': len(cert), 'missing': len(miss)}))


if __name__ == '__main__':
    main()
