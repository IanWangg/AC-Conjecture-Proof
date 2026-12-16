#!/usr/bin/env python3
"""Round 48 (track thick): non-triviality certificates for orbits of balanced presentations on G = 3 or 4 generators.

Input: a TSV whose first two columns are the orbit key (relators separated by commas, letters x y z w, capitals =
inverses) and the minimal length.  For each key GAP looks for a non-trivial finite permutation image of
<generators | relators>, one orbit at a time with its own time limit (a slow orbit does not block the others):
  order A: GQuotients onto AlternatingGroup(5), PSL(2,7), AlternatingGroup(6), PSL(2,8), PSL(2,11);
           then LowIndexSubgroupsFpGroup(G, IDX) and the action on the cosets of a proper subgroup;
           then GQuotients onto PSL(2,13), A7, PSL(2,q) (q = 16..49), PSL(3,3), PSU(3,3), M11, A8.
Every group is GAP's own permutation group (AlternatingGroup, PSL(2,q) as returned by GAP on the projective line,
PSL(3,3), PSU(3,3), MathieuGroup(11)); no image of SL or GL is used.  The images of the generators are printed as
permutations and re-checked without GAP by experiments/round48_thick_permcheck.py.

Usage: python3 -I -B round48_thick_gapg.py IN.tsv OUT.json [IDX] [SECONDS_PER_ORBIT]
(chunks of 20 orbits get max(60, 4 * 20) seconds; rows not finished in a chunk are rerun alone with SECONDS_PER_ORBIT)
"""
import json
import subprocess
import sys

FIRST = ['AlternatingGroup(5)', 'PSL(2,7)', 'AlternatingGroup(6)', 'PSL(2,8)', 'PSL(2,11)']
LATER = ['PSL(2,13)', 'AlternatingGroup(7)', 'PSL(2,16)', 'PSL(2,17)', 'PSL(2,19)', 'PSL(2,23)', 'PSL(2,25)',
         'PSL(2,27)', 'PSL(2,29)', 'PSL(2,31)', 'PSL(3,3)', 'PSU(3,3)', 'MathieuGroup(11)', 'AlternatingGroup(8)',
         'PSL(2,32)', 'PSL(2,37)', 'PSL(2,41)', 'PSL(2,43)', 'PSL(2,47)', 'PSL(2,49)']
GENS = 'xyzw'


def gapword(w):
    if not w:
        return 'One(F)'
    return '*'.join((c if c.islower() else c.lower() + '^-1') for c in w)


def prog_for(keys, idx):
    p = ['SizeScreen([4000, 24]);;']
    for r, key in enumerate(keys):
        p += prog_one(r, key, idx)
    p.append('QUIT;;')
    return '\n'.join(p) + '\n'


def prog_one(r, key, idx):
    ws = key.split(',')
    ng = max(GENS.index(c.lower()) for w in ws for c in w) + 1
    ng = max(ng, len(ws))
    names = ','.join('"%s"' % GENS[i] for i in range(ng))
    p = ['F:=FreeGroup(%s);;' % names]
    p += ['%s:=F.%d;;' % (GENS[i], i + 1) for i in range(ng)]
    p.append('G:=F/[' + ','.join(gapword(w) for w in ws) + '];; ok:=false;;')
    imgs = ', " ; ", '.join('Image(h,G.%d)' % (i + 1) for i in range(ng))
    for grp in FIRST:
        p.append(f'if not ok then q:=GQuotients(G,{grp});; if Length(q)>0 then h:=q[1];; '
                 f'Print("RES {r} QUOT {grp} IMG ", {imgs}, "\\n");; ok:=true;; fi; fi;')
    p.append(f'if not ok then L:=LowIndexSubgroupsFpGroup(G,{idx});; for H in L do if Index(G,H)>1 and not ok then '
             f'h:=FactorCosetAction(G,H);; Print("RES {r} LOWINDEX ", Index(G,H), " IMG ", {imgs}, "\\n");; ok:=true;; fi; od; fi;')
    for grp in LATER:
        p.append(f'if not ok then q:=GQuotients(G,{grp});; if Length(q)>0 then h:=q[1];; '
                 f'Print("RES {r} QUOT {grp} IMG ", {imgs}, "\\n");; ok:=true;; fi; fi;')
    p.append(f'if not ok then Print("RES {r} NONE\\n");; fi;')
    return p


def run_gap(prog, timeout):
    try:
        r = subprocess.run(['gap', '-q', '-o', '2g'], input=prog, capture_output=True, text=True, timeout=timeout)
        return r.stdout
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or '')
        return out + '\nTIMEOUT\n'


def main():
    tsv, out = sys.argv[1], sys.argv[2]
    idx = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    tmo = int(sys.argv[4]) if len(sys.argv) > 4 else 120
    rows = []
    for line in open(tsv):
        if line.startswith('#') or not line.strip():
            continue
        f = line.rstrip('\n').split('\t')
        rows.append((f[0], int(f[1])))
    res = {}
    chunk = 20

    def parse(o, keys):
        got = {}
        for line in o.replace('\\\n', '').splitlines():
            if line.startswith('RES '):
                f = line.split(' ', 3)
                got[int(f[1])] = (f[2], f[3] if len(f) > 3 else '')
        return got
    for c0 in range(0, len(rows), chunk):
        part = rows[c0:c0 + chunk]
        got = parse(run_gap(prog_for([k for k, _ in part], idx), max(60, 4 * len(part))), part)   # a slow row stops the chunk early
        for r, (key, m) in enumerate(part):
            if r not in got:     # the chunk timed out before this row: run it alone
                g1 = parse(run_gap(prog_for([key], idx), tmo), [key])
                got[r] = g1.get(0, ('TIMEOUT', ''))
            res[key] = {'minlen': m, 'method': got[r][0], 'detail': got[r][1]}
        print(f'{c0 + len(part)}/{len(rows)}', file=sys.stderr, flush=True)
    summ = {}
    for v in res.values():
        summ[v['method']] = summ.get(v['method'], 0) + 1
    json.dump({'input': tsv, 'index_bound': idx, 'seconds_per_orbit': tmo, 'tested_orbits': len(rows), 'summary': summ,
               'orbits': res}, open(out, 'w'), indent=1)
    print(json.dumps(summ))


if __name__ == '__main__':
    main()
