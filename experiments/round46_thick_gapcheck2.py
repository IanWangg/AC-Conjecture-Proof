#!/usr/bin/env python3
"""Round 46 (track thick): extended non-triviality search for the orbits left as NONE by round46_thick_gapcheck.py.

For each orbit (one GAP process per orbit, time limit per orbit) GAP tries, in this order, stopping at the first
success:
  stage A: GQuotients(G, PSL(2,q)) for the prime powers q = 53 .. QMAX that are not in the first list
           (GAP's PSL(2,q), a permutation group; PSL(2,q) itself, not an image of SL or GL);
  stage B: LowIndexSubgroupsFpGroup(G, IDX) and the coset action of a proper subgroup.
Output (same format as round46_thick_gapcheck.py, checked by round46_thick_homcheck.py): the permutation images of
x and y.

Usage: python3 -I -B round46_thick_gapcheck2.py GAPCHECK.json OUT.json [QMAX] [IDX] [SECONDS_PER_ORBIT] [QLIST]
  QLIST (optional, e.g. 169,239): try exactly these q in stage A instead of the range 53..QMAX.
  Orbits taken from GAPCHECK.json: those with method NONE, NO_OUTPUT or TIMEOUT.
"""
import json
import subprocess
import sys


def gapword(w):
    return '*'.join({'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}[c] for c in w) if w else 'One(F)'


def prime_powers(lo, hi):
    out = []
    for q in range(lo, hi + 1):
        n, p = q, None
        for d in range(2, q + 1):
            if n % d == 0:
                p = d
                break
        while n % p == 0:
            n //= p
        if n == 1:
            out.append(q)
    return out


def run_gap(prog, timeout):
    try:
        r = subprocess.run(['gap', '-q', '-o', '2g'], input=prog, capture_output=True, text=True, timeout=timeout)
        return r.stdout
    except subprocess.TimeoutExpired as e:
        return (e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or '')) + '\nTIMEOUT\n'


def main():
    src, out = sys.argv[1], sys.argv[2]
    qmax = int(sys.argv[3]) if len(sys.argv) > 3 else 160
    idx = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    secs = int(sys.argv[5]) if len(sys.argv) > 5 else 300
    first = {7, 8, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37, 41, 43, 47, 49}
    qs = [q for q in prime_powers(53, qmax) if q not in first]
    if len(sys.argv) > 6 and sys.argv[6]:
        qs = [int(t) for t in sys.argv[6].split(',')]
    d = json.load(open(src))
    todo = [(k, v['minlen']) for k, v in d['orbits'].items() if v['method'] in ('NONE', 'NO_OUTPUT', 'TIMEOUT')]
    res = {}
    for key, m in todo:
        w1, w2 = key.split(',')
        prog = ['SizeScreen([4000, 24]);;', 'F:=FreeGroup("x","y");; x:=F.1;; y:=F.2;;',
                f'G:=F/[{gapword(w1)},{gapword(w2)}];;', 'ok:=false;;']
        for q in qs:
            prog.append(f'if not ok then q:=GQuotients(G,PSL(2,{q}));; if Length(q)>0 then '
                        'Print("QUOT PSL(2,' + str(q) + ') IMG ", Image(q[1],G.1), " ; ", Image(q[1],G.2), "\\n");; '
                        'ok:=true;; fi; fi;;')
        prog.append(f'if not ok then L:=LowIndexSubgroupsFpGroup(G,{idx});; for H in L do if Index(G,H)>1 and not ok '
                    'then hom:=FactorCosetAction(G,H);; Print("LOWINDEX ", Index(G,H), " IMG ", Image(hom,G.1), " ; ", '
                    'Image(hom,G.2), "\\n");; ok:=true;; fi; od; fi;;')
        prog.append('if not ok then Print("NONE\\n");; fi;;')
        prog.append('QUIT;;')
        outp = run_gap('\n'.join(prog) + '\n', secs)
        got = None
        for line in outp.replace('\\\n', '').splitlines():
            if line.startswith('QUOT ') or line.startswith('LOWINDEX ') or line.strip() == 'NONE':
                f = line.split(' ', 1)
                got = {'minlen': m, 'method': f[0], 'detail': f[1] if len(f) > 1 else ''}
        if got is None:
            got = {'minlen': m, 'method': 'TIMEOUT' if 'TIMEOUT' in outp else 'NO_OUTPUT', 'detail': ''}
        res[key] = got
        print(key, got['method'], got['detail'][:40], file=sys.stderr, flush=True)
    summ = {}
    for v in res.values():
        summ[v['method']] = summ.get(v['method'], 0) + 1
    json.dump({'input': src, 'qmax': qmax, 'index_bound': idx, 'orbits_tried': len(todo), 'summary': summ,
               'orbits': res}, open(out, 'w'), indent=1)
    print(json.dumps(summ))


if __name__ == '__main__':
    main()
