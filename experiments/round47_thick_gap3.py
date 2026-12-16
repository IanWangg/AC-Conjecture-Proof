#!/usr/bin/env python3
"""Round 47 (track thick): non-triviality certificates for genus-3 orbits (three relators on x, y, z) that are not
shown AC-trivial inside their own length.

Input: an OUTPREFIX.orbits.tsv of experiments/round47_thick_g3x.cpp (--enum).  Rows with wave = 0 and monotone != 1
are tested.  For G = <x, y, z | r1, r2, r3> GAP looks for a non-trivial finite permutation image:
  stage 1: LowIndexSubgroupsFpGroup(G, IDX) and the action on the cosets of a proper subgroup (FactorCosetAction);
  stage 2: GQuotients(G, H) for H in a fixed list of perfect groups.  Each H in the list is GAP's own permutation
           group (AlternatingGroup(n), PSL(2,q) as returned by GAP, PSL(3,3), PSU(3,3), MathieuGroup(11)); no image
           of SL or GL is used.
The images of x, y, z are printed as permutations; experiments/round47_thick_permcheck.py re-checks them without GAP.
(A non-trivial image proves G != 1; for a homology-sphere group without an A5 quotient this means G is infinite.)

Usage: python3 -I -B round47_thick_gap3.py ORBITS.tsv OUT.json [IDX] [TIMEOUT_PER_CHUNK]
"""
import json
import subprocess
import sys

GROUPS = ['AlternatingGroup(5)', 'PSL(2,7)', 'AlternatingGroup(6)', 'PSL(2,8)', 'PSL(2,11)', 'PSL(2,13)',
          'AlternatingGroup(7)', 'PSL(2,16)', 'PSL(2,17)', 'PSL(2,19)', 'PSL(2,23)', 'PSL(2,25)', 'PSL(2,27)',
          'PSL(2,29)', 'PSL(2,31)', 'PSL(3,3)', 'PSU(3,3)', 'MathieuGroup(11)', 'AlternatingGroup(8)',
          'PSL(2,32)', 'PSL(2,37)', 'PSL(2,41)', 'PSL(2,43)', 'PSL(2,47)', 'PSL(2,49)']


def gapword(w):
    m = {'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1', 'z': 'z', 'Z': 'z^-1'}
    return '*'.join(m[c] for c in w) if w else 'One(F)'


def run_gap(prog, timeout):
    try:
        r = subprocess.run(['gap', '-q', '-o', '2g'], input=prog, capture_output=True, text=True, timeout=timeout)
        return r.stdout
    except subprocess.TimeoutExpired as e:
        return (e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or '')) + '\nTIMEOUT\n'


def main():
    tsv, out = sys.argv[1], sys.argv[2]
    idx = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    tmo = int(sys.argv[4]) if len(sys.argv) > 4 else 1800
    rows = []
    for line in open(tsv):
        if line.startswith('#'):
            continue
        f = line.rstrip('\n').split('\t')
        key, minlen, wave, mono = f[0], int(f[1]), int(f[4]), int(f[6])
        if wave == 0 and mono != 1:
            rows.append((key, minlen, mono))
    res = {}
    chunk = 30
    for c0 in range(0, len(rows), chunk):
        part = rows[c0:c0 + chunk]
        prog = ['SizeScreen([4000, 24]);;', 'F:=FreeGroup("x","y","z");; x:=F.1;; y:=F.2;; z:=F.3;;',
                'GL1:=[' + ','.join(GROUPS) + '];;', 'GN:=[' + ','.join('"%s"' % g for g in GROUPS) + '];;']
        for i, (key, m, mono) in enumerate(part):
            ws = key.split(',')
            prog.append('G:=F/[' + ','.join(gapword(w) for w in ws) + '];;')
            prog.append(f'L:=LowIndexSubgroupsFpGroup(G,{idx});; ok:=false;;')
            prog.append('for H in L do if Index(G,H)>1 and not ok then hom:=FactorCosetAction(G,H);; '
                        f'Print("ROW {i} LOWINDEX ", Index(G,H), " IMG ", Image(hom,G.1), " ; ", Image(hom,G.2), " ; ", Image(hom,G.3), "\\n");; ok:=true;; fi; od;;')
            prog.append('if not ok then for j in [1..Length(GL1)] do if not ok then q:=GQuotients(G,GL1[j]);; '
                        'if Length(q)>0 then '
                        f'Print("ROW {i} QUOT ", GN[j], " IMG ", Image(q[1],G.1), " ; ", Image(q[1],G.2), " ; ", Image(q[1],G.3), "\\n");; ok:=true;; fi; fi; od; fi;;')
            prog.append(f'if not ok then Print("ROW {i} NONE\\n");; fi;;')
        prog.append('QUIT;;')
        outp = run_gap('\n'.join(prog) + '\n', tmo)
        for line in outp.replace('\\\n', '').splitlines():
            if line.startswith('ROW '):
                f = line.split(' ', 3)
                i = int(f[1])
                key, m, mono = part[i]
                res[key] = {'minlen': m, 'monotone': mono, 'method': f[2], 'detail': f[3] if len(f) > 3 else ''}
        for key, m, mono in part:
            res.setdefault(key, {'minlen': m, 'monotone': mono, 'method': 'NO_OUTPUT', 'detail': ''})
        print(f'{c0 + len(part)}/{len(rows)} done', file=sys.stderr)
    summ = {}
    for v in res.values():
        summ[v['method']] = summ.get(v['method'], 0) + 1
    json.dump({'input': tsv, 'index_bound': idx, 'tested_orbits': len(rows), 'summary': summ, 'orbits': res},
              open(out, 'w'), indent=1)
    print(json.dumps(summ))


if __name__ == '__main__':
    main()
