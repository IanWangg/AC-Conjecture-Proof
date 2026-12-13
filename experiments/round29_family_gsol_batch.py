#!/usr/bin/env python3
"""Round 29, track `family`: exact T(2,.) junction lists of both source families of F_c = F(4,1,c+1,c),
F_c = (x^4 y X y, y^{c+1} x Y^c x), for a range of c.

For each c the script
  1. runs the Round 26 skeleton engine at a small L_t only to obtain the two source families
     (type, key, frame, standard partner; the FAMREP lines of --edges give the full partner word),
  2. converts them with experiments/round27_twisted_famfile.py,
  3. runs experiments/round28_finiteness_gsol.py, which enumerates EXACTLY (Round 28 Theorem A + Corollary 3.2)
     all Gbar-solutions of each family and their chi-lifts (the T(2,.) partner slopes at every length),
  4. records, per family, the key length L = |cbar|, H0, the Gbar-solution slopes and the partner slopes
     with source reflections, and checks them against the uniform prediction
        A-family  (T(2,5)):    partner slopes {(1,1),(4,1)},   reflections M1=[[-1,0],[-1,1]], [[2,-3],[1,-2]]
        B_c-family (T(2,2c+1)): partner slopes {(c,1),(c+1,1)}, reflections [[1,-3],[0,-1]], [[-2,3],[-1,2]]
     (all in D6 = <[[1,-3],[0,-1]], [[-1,0],[-1,1]], -I>).
  Source families are f0 (relator 1) and f1 (relator 2); further skeleton families at L_t = 30 (only for
  c = 1, 2) are reported with their partner reflections but not compared with the prediction.

usage: python3 -B experiments/round29_family_gsol_batch.py SKEL_BINARY WORKDIR c1 c2 ... > results/...
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REF = "1,-3,0,-1;-1,0,-1,1;-1,0,0,-1"


def fc(c):
    return 'xxxxyXy', 'y' * (c + 1) + 'x' + 'Y' * c + 'x'


def main():
    skel, work = sys.argv[1], sys.argv[2]
    cs = [int(t) for t in sys.argv[3:]]
    os.makedirs(work, exist_ok=True)
    allok = True
    for c in cs:
        r1, r2 = fc(c)
        so = os.path.join(work, f'skel_c{c}.txt')
        eo = os.path.join(work, f'edges_c{c}.txt')
        fo = os.path.join(work, f'F{c}.fam')
        with open(so, 'w') as f:
            subprocess.run([skel, '--source', f'{r1},{r2}', '--Lt', '30', '--ref', 'd6', '--nocache',
                            '--maxfam', '4', '--edges', eo], stdout=f, stderr=subprocess.STDOUT, check=True)
        with open(fo, 'w') as f:
            subprocess.run([sys.executable, '-B', os.path.join(HERE, 'round27_twisted_famfile.py'), f'F{c}', so, eo],
                           stdout=f, stderr=subprocess.DEVNULL, check=True)
        out = subprocess.run([sys.executable, '-B', os.path.join(HERE, 'round28_finiteness_gsol.py'), fo, '--ref', REF],
                             capture_output=True, text=True, check=True).stdout
        fams = {}
        for line in out.splitlines():
            m = re.match(r'FAMILY (\S+) type \((\d+),(\d+)\) \|cbar\|=(\d+) H0=(\d+)', line.strip())
            if m:
                fams[m.group(1)] = dict(P=int(m.group(2)), L=int(m.group(4)), H0=int(m.group(5)), lifts=[], sol='')
                continue
            m = re.match(r'LIFT (\S+) partner slope \((-?\d+),(-?\d+)\) Rsrc=(\[\[.*\]\]) \[(in ref|OUTSIDE ref|outside ref)\]', line.strip())
            if m:
                fams[m.group(1)]['lifts'].append(((int(m.group(2)), int(m.group(3))), m.group(4).replace(' ', ''), m.group(5)))
                continue
            m = re.match(r'summary (\S+): (.*)', line.strip())
            if m:
                fams[m.group(1)]['sol'] = m.group(2)
        # prediction
        n = 2 * c + 1
        ok = True
        extra_ok = True
        for name, d in fams.items():
            slopes = sorted(s for s, _, _ in d['lifts'])
            refl = sorted(r for _, r, _ in d['lifts'])
            inref = all(t == 'in ref' for _, _, t in d['lifts'])
            if '_f0_' in name:     # source family of relator 1 = x^4 y X y
                pred_s = [(1, 1), (4, 1)]
                pred_r = sorted(['[[-1,0],[-1,1]]', '[[2,-3],[1,-2]]'])
                which = 'A'
            elif '_f1_' in name:   # source family of relator 2 = y^{c+1} x Y^c x
                pred_s = sorted([(c, 1), (c + 1, 1)])
                pred_r = sorted(['[[1,-3],[0,-1]]', '[[-2,3],[-1,2]]'])
                which = 'B'
            else:                  # further skeleton family (only for small c): reported, not predicted
                extra_ok = extra_ok and inref
                print(f'c={c} n={n} fam={name} (extra) P={d["P"]} L={d["L"]} H0={d["H0"]} partner_slopes={slopes} '
                      f'reflections={[r for _, r, _ in sorted(d["lifts"])]} all_in_D6={inref}')
                print(f'    {d["sol"]}')
                continue
            good = (slopes == pred_s and refl == pred_r and inref)
            ok = ok and good
            print(f'c={c} n={n} fam={name} ({which}) P={d["P"]} L={d["L"]} H0={d["H0"]} partner_slopes={slopes} '
                  f'reflections={[r for _, r, _ in sorted(d["lifts"])]} all_in_D6={inref} matches_prediction={good}')
            print(f'    {d["sol"]}')
        print(f'c={c} SUMMARY families={len(fams)} source_pattern={"YES" if ok else "NO"} '
              f'extra_families_all_in_D6={"YES" if extra_ok else "NO"}')
        sys.stdout.flush()
        allok = allok and ok
    print(f'ALL c: uniform pattern holds = {allok}')


if __name__ == '__main__':
    main()
