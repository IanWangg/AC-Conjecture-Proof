#!/usr/bin/env python3
"""Round 48 (track thick): GAP pass for the orbits left without certificate by round48_thick_lowidx and
round48_thick_pslq (three generators x, y, z).  One GAP process per orbit with its own time limit.  For each orbit:
  1. Todd-Coxeter on the trivial subgroup (CosetTableFromGensAndRels, at most MAXCOS cosets, silent): index 1 means the
     group is TRIVIAL (reported as TRIVIAL: such an orbit would be a closed 3-manifold with trivial group, i.e. S^3 by
     Perelman); a finite index n > 1 gives the regular permutation representation (reported as LOWINDEX n IMG ...);
  2. GQuotients onto GAP's permutation groups PSL(2,q) (q = 8, 9, 16, 25, 27, 32, 49, 64, as returned by GAP on the
     projective line), PSL(3,3), PSU(3,3), MathieuGroup(11), MathieuGroup(12), AlternatingGroup(7..9), PSL(3,4),
     reported as QUOT group IMG P_x ; P_y ; P_z (re-checked by round48_thick_permcheck.py).
Usage: python3 -I -B round48_thick_gaprest.py IN.tsv OUT.json [SECONDS_PER_ORBIT] [MAXCOS]
"""
import json
import subprocess
import sys

GROUPS = ['PSL(2,8)', 'PSL(2,16)', 'PSL(3,3)', 'MathieuGroup(11)', 'AlternatingGroup(7)', 'AlternatingGroup(8)',
          'PSL(2,25)', 'PSL(2,27)', 'PSU(3,3)', 'PSL(2,32)', 'PSL(3,4)', 'MathieuGroup(12)', 'AlternatingGroup(9)',
          'PSL(2,49)', 'PSL(2,64)']


def gapword(w):
    return '*'.join((c if c.islower() else c.lower() + '^-1') for c in w) if w else 'One(F)'


def prog(key, maxcos):
    ws = key.split(',')
    p = ['SizeScreen([4000, 24]);;', 'F:=FreeGroup("x","y","z");; x:=F.1;; y:=F.2;; z:=F.3;;',
         'rels:=[' + ','.join(gapword(w) for w in ws) + '];; G:=F/rels;; ok:=false;;',
         f'ct:=CosetTableFromGensAndRels([x,y,z], rels, [] : max:={maxcos}, silent:=true);;',
         'if ct<>fail then n:=Length(ct[1]);; if n=1 then Print("RES TRIVIAL coset enumeration index 1\\n");; ok:=true;; '
         'else Print("RES LOWINDEX ", n, " IMG ", PermList(ct[1]), " ; ", PermList(ct[3]), " ; ", PermList(ct[5]), "\\n");; ok:=true;; fi; fi;']
    imgs = 'Image(h,G.1), " ; ", Image(h,G.2), " ; ", Image(h,G.3)'
    for grp in GROUPS:
        p.append(f'if not ok then q:=GQuotients(G,{grp});; if Length(q)>0 then h:=q[1];; '
                 f'Print("RES QUOT {grp} IMG ", {imgs}, "\\n");; ok:=true;; fi; fi;')
    p.append('if not ok then Print("RES NONE\\n");; fi;')
    p.append('QUIT;;')
    return '\n'.join(p) + '\n'


def main():
    tsv, out = sys.argv[1], sys.argv[2]
    tmo = int(sys.argv[3]) if len(sys.argv) > 3 else 60
    maxcos = int(sys.argv[4]) if len(sys.argv) > 4 else 200000
    res = {}
    for line in open(tsv):
        f = line.rstrip('\n').split('\t')
        if not f[0] or f[0].startswith('#'):
            continue
        key, m = f[0], int(f[1])
        try:
            r = subprocess.run(['gap', '-q', '-o', '2g'], input=prog(key, maxcos), capture_output=True, text=True, timeout=tmo)
            o = r.stdout
        except subprocess.TimeoutExpired as e:
            o = (e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or '')) + '\nRES TIMEOUT\n'
        meth, det = 'TIMEOUT', ''
        for ln in o.replace('\\\n', '').splitlines():
            if ln.startswith('RES '):
                g = ln.split(' ', 2)
                meth, det = g[1], (g[2] if len(g) > 2 else '')
                break
        res[key] = {'minlen': m, 'method': meth, 'detail': det}
        print(key, meth, det[:60], file=sys.stderr, flush=True)
    summ = {}
    for v in res.values():
        summ[v['method']] = summ.get(v['method'], 0) + 1
    json.dump({'input': tsv, 'seconds_per_orbit': tmo, 'max_cosets': maxcos, 'summary': summ, 'orbits': res},
              open(out, 'w'), indent=1)
    print(json.dumps(summ))


if __name__ == '__main__':
    main()
