#!/usr/bin/env python3
"""Round 51 (track thick): GAP pass for D_FAIL orbits left without certificate by pslq / lowidx / m3s-transport
(research/round-51-thick.md section 2.4).  Adapted from experiments/round48_thick_gaprest.py (Round 48) with another
list of target groups: `pslq` searches PSL(2, p) with p > 13 only when some generator occurs exactly once in a relator,
so this pass adds PSL(2, p) for 17 <= p <= 37 as well as prime-power and other small simple groups.
One GAP process per orbit with its own time limit:
  1. Todd-Coxeter on the trivial subgroup (at most MAXCOS cosets, silent): index 1 = TRIVIAL group (reported; such an
     orbit would be S^3 -- a D3 counterexample); index n > 1 = LOWINDEX n with the regular representation;
  2. GQuotients onto the permutation groups below (GAP's PSL(2,q) etc. act on the projective line / natural sets), in
     order of size; the first epimorphism found is reported as QUOT group IMG P_x ; P_y ; P_z.
Every certificate is re-checked without GAP by experiments/round48_thick_permcheck.py (the images must satisfy the
relators and be non-trivial; the name of the group is not used by the check).
Usage: python3 -I -B round51_thick_gapq.py IN.tsv OUT.json [SECONDS_PER_ORBIT] [MAXCOS] [GROUPS]   (IN: key<TAB>m)
  GROUPS (optional): GAP group expressions separated by '|' replacing the default list, e.g.
  'PSL(2,41)|PSL(2,43)|PSL(2,47)' (the second pass of research/round-51-thick.md section 2.4).
"""
import json
import subprocess
import sys

GROUPS = ['PSL(2,8)', 'AlternatingGroup(7)', 'PSL(2,16)', 'PSL(2,17)', 'PSL(2,19)', 'PSL(3,3)', 'PSU(3,3)',
          'PSL(2,23)', 'PSL(2,25)', 'MathieuGroup(11)', 'PSL(2,27)', 'PSL(2,29)', 'PSL(2,31)', 'AlternatingGroup(8)',
          'PSL(3,4)', 'PSU(4,2)', 'PSL(2,32)', 'PSL(2,37)']


def gapword(w):
    return '*'.join((c if c.islower() else c.lower() + '^-1') for c in w) if w else 'One(F)'


def prog(key, maxcos, groups):
    ws = key.split(',')
    p = ['SizeScreen([4000, 24]);;', 'F:=FreeGroup("x","y","z");; x:=F.1;; y:=F.2;; z:=F.3;;',
         'rels:=[' + ','.join(gapword(w) for w in ws) + '];; G:=F/rels;; ok:=false;;',
         f'ct:=CosetTableFromGensAndRels([x,y,z], rels, [] : max:={maxcos}, silent:=true);;',
         'if ct<>fail then n:=Length(ct[1]);; if n=1 then Print("RES TRIVIAL coset enumeration index 1\\n");; ok:=true;; '
         'else Print("RES LOWINDEX ", n, " IMG ", PermList(ct[1]), " ; ", PermList(ct[3]), " ; ", PermList(ct[5]), "\\n");; ok:=true;; fi; fi;']
    imgs = 'Image(h,G.1), " ; ", Image(h,G.2), " ; ", Image(h,G.3)'
    for grp in groups:
        p.append(f'if not ok then q:=GQuotients(G,{grp});; if Length(q)>0 then h:=q[1];; '
                 f'Print("RES QUOT {grp} IMG ", {imgs}, "\\n");; ok:=true;; fi; fi;')
    p.append('if not ok then Print("RES NONE\\n");; fi;')
    p.append('QUIT;;')
    return '\n'.join(p) + '\n'


def main():
    tsv, out = sys.argv[1], sys.argv[2]
    tmo = int(sys.argv[3]) if len(sys.argv) > 3 else 60
    maxcos = int(sys.argv[4]) if len(sys.argv) > 4 else 50000
    groups = sys.argv[5].split('|') if len(sys.argv) > 5 else GROUPS
    res = {}
    for line in open(tsv):
        f = line.rstrip('\n').split('\t')
        if not f[0] or f[0].startswith('#'):
            continue
        key, m = f[0], int(f[1])
        try:
            r = subprocess.run(['gap', '-q', '-o', '2g'], input=prog(key, maxcos, groups), capture_output=True, text=True,
                               timeout=tmo)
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
        json.dump({'input': tsv, 'seconds_per_orbit': tmo, 'max_cosets': maxcos, 'groups': groups, 'orbits': res},
                  open(out, 'w'), indent=1)
    summ = {}
    for v in res.values():
        summ[v['method']] = summ.get(v['method'], 0) + 1
    json.dump({'input': tsv, 'seconds_per_orbit': tmo, 'max_cosets': maxcos, 'groups': groups, 'summary': summ,
               'orbits': res}, open(out, 'w'), indent=1)
    print(json.dumps(summ))


if __name__ == '__main__':
    main()
