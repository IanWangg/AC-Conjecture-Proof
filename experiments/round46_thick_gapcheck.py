#!/usr/bin/env python3
"""Round 46 (track thick): non-triviality certificates for the thickenable orbits that do not descend to (x, y).

Input: an OUTPREFIX.orbits.tsv of experiments/round46_thick_heeg.cpp.  For every orbit with descends = 0 (other than
the trivial orbit) GAP looks for a non-trivial finite quotient of G = <x, y | r1, r2>:
  stage 1: LowIndexSubgroupsFpGroup(G, IDX) (a subgroup of index > 1 proves G non-trivial);
  stage 2 (orbits left over): GQuotients(G, H) for H in a list of small perfect groups (non-empty => non-trivial).
For every orbit found non-trivial the script also writes a homomorphism certificate: the images of x and y as
permutations, which experiments/round46_thick_homcheck.py verifies without GAP (relators map to the identity, the
image is non-trivial).

Usage: python3 -I -B round46_thick_gapcheck.py ORBITS.tsv OUT.json [IDX]
"""
import json
import subprocess
import sys


def gapword(w):
    return '*'.join({'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}[c] for c in w) if w else 'One(F)'


def run_gap(prog, timeout):
    try:
        r = subprocess.run(['gap', '-q', '-o', '2g'], input=prog, capture_output=True, text=True, timeout=timeout)
        return r.stdout
    except subprocess.TimeoutExpired as e:
        return (e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or '')) + '\nTIMEOUT\n'


def main():
    tsv, out = sys.argv[1], sys.argv[2]
    idx = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    rows = []
    for line in open(tsv):
        if line.startswith('#'):
            continue
        f = line.rstrip('\n').split('\t')
        key, minlen, desc = f[0], int(f[1]), int(f[6])
        if minlen > 2 and desc == 0:
            rows.append((key, minlen))
    # one GAP session for all rows (stage 1 + stage 2), printing permutation images of x and y
    groups = ['AlternatingGroup(5)', 'PSL(2,7)', 'AlternatingGroup(6)', 'PSL(2,8)', 'PSL(2,11)', 'PSL(2,13)',
              'AlternatingGroup(7)', 'PSL(2,16)', 'PSL(2,17)', 'PSL(2,19)', 'PSL(2,23)', 'PSL(2,25)', 'PSL(2,27)',
              'PSL(2,29)', 'PSL(2,31)', 'PSL(3,3)', 'PSU(3,3)', 'MathieuGroup(11)', 'AlternatingGroup(8)',
              'PSL(2,32)', 'PSL(2,37)', 'PSL(2,41)', 'PSL(2,43)', 'PSL(2,47)', 'PSL(2,49)']
    res = {}
    chunk = 40
    for c0 in range(0, len(rows), chunk):
        part = rows[c0:c0 + chunk]
        prog = ['SizeScreen([4000, 24]);;', 'F:=FreeGroup("x","y");; x:=F.1;; y:=F.2;;',
                'GL1:=[' + ','.join(groups) + '];;',
                'GN:=[' + ','.join('"%s"' % g for g in groups) + '];;']
        for i, (key, m) in enumerate(part):
            w1, w2 = key.split(',')
            prog.append(f'G:=F/[{gapword(w1)},{gapword(w2)}];;')
            prog.append(f'L:=LowIndexSubgroupsFpGroup(G,{idx});; ok:=false;;')
            prog.append('for H in L do if Index(G,H)>1 and not ok then hom:=FactorCosetAction(G,H);; '
                        f'Print("ROW {i} LOWINDEX ", Index(G,H), " IMG ", Image(hom,G.1), " ; ", Image(hom,G.2), "\\n");; ok:=true;; fi; od;;')
            prog.append('if not ok then for j in [1..Length(GL1)] do if not ok then q:=GQuotients(G,GL1[j]);; '
                        'if Length(q)>0 then P:=Image(IsomorphismPermGroup(GL1[j]));; iso:=IsomorphismPermGroup(GL1[j]);; '
                        f'Print("ROW {i} QUOT ", GN[j], " IMG ", Image(iso,Image(q[1],G.1)), " ; ", Image(iso,Image(q[1],G.2)), "\\n");; ok:=true;; fi; fi; od; fi;;')
            prog.append(f'if not ok then Print("ROW {i} NONE\\n");; fi;;')
        prog.append('QUIT;;')
        outp = run_gap('\n'.join(prog) + '\n', 3000)
        for line in outp.replace('\\\n', '').splitlines():
            if line.startswith('ROW '):
                f = line.split(' ', 3)
                i = int(f[1])
                key, m = part[i]
                res[key] = {'minlen': m, 'method': f[2], 'detail': f[3] if len(f) > 3 else ''}
        for key, m in part:
            res.setdefault(key, {'minlen': m, 'method': 'NO_OUTPUT', 'detail': ''})
        print(f'{c0 + len(part)}/{len(rows)} done', file=sys.stderr)
    summ = {}
    for v in res.values():
        summ[v['method']] = summ.get(v['method'], 0) + 1
    json.dump({'input': tsv, 'index_bound': idx, 'non_descending_orbits': len(rows), 'summary': summ, 'orbits': res},
              open(out, 'w'), indent=1)
    print(json.dumps(summ))


if __name__ == '__main__':
    main()
