#!/usr/bin/env python3
"""Round 29, track `family`: compare the second engine's output (results/round29_family_gbar_check.txt, r27gbar
--exactlift) with the uniform prediction of report §3.2-3.3, modulo +-I:
  A-family  (f0): partner slopes (1,1),(4,1), reflections R_B = [[-1,0],[-1,1]], R_A R_B R_A = [[2,-3],[1,-2]];
  B_c-family (f1): partner slopes (c,1),(c+1,1), reflections R_A = [[1,-3],[0,-1]], R_B R_A R_B = -R_A R_B R_A.
usage: python3 -B experiments/round29_family_gbar_compare.py results/round29_family_gbar_check.txt
"""
import re
import sys


def pm(r):
    nums = tuple(int(t) for t in re.findall(r'-?\d+', r))
    return min(nums, tuple(-t for t in nums))


def main():
    txt = open(sys.argv[1]).read()
    allok = True
    for b in re.split(r'^=== ', txt, flags=re.M)[1:]:
        c = int(re.match(r'c=(\d+)', b).group(1))
        fams, cur = {}, None
        for line in b.splitlines():
            m = re.search(r'summary (F\d+_f(\d)_\S+):', line)
            if m:
                cur = m.group(2)
                fams[cur] = []
            m = re.search(r'EXACTLIFT u=\((-?\d+),(-?\d+)\) .*?Rsrc=(\[\[.*?\]\]) \[(in ref|outside ref|OUTSIDE ref)\]', line)
            if m:
                fams[cur].append(((int(m.group(1)), int(m.group(2))), m.group(3), m.group(4)))
        A, B = sorted(fams.get('0', [])), sorted(fams.get('1', []))
        okA = ([s for s, _, _ in A] == [(1, 1), (4, 1)]
               and sorted(pm(r) for _, r, _ in A) == sorted([pm('[[-1,0],[-1,1]]'), pm('[[2,-3],[1,-2]]')])
               and all(t == 'in ref' for *_, t in A))
        okB = ([s for s, _, _ in B] == sorted([(c, 1), (c + 1, 1)])
               and sorted(pm(r) for _, r, _ in B) == sorted([pm('[[1,-3],[0,-1]]'), pm('[[2,-3],[1,-2]]')])
               and all(t == 'in ref' for *_, t in B))
        allok = allok and okA and okB
        print(f'c={c}: A partners {[s for s, _, _ in A]} ok={okA}; B partners {[s for s, _, _ in B]} ok={okB}')
    print('second engine agrees with the prediction (mod +-I) for all c:', allok)


if __name__ == '__main__':
    main()
