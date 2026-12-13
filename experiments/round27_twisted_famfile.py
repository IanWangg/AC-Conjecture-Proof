#!/usr/bin/env python3
"""Round 27, track twisted: convert skeleton outputs (FAM / FAMREP lines of experiments/round26_families_skeleton.cpp)
and census SEEDFAM lines into FAMILY lines for experiments/round27_twisted_slopes.cpp and
experiments/round27_twisted_tsearch.cpp.

usage: python3 -B experiments/round27_twisted_famfile.py PREFIX FILE [FILE ...] > out.fam
  FAMILY <PREFIX>_f<i>_T<Q><P> <P> <Q> <rep> <a,b,c,d> <key>
Families whose representative partner is abbreviated in the FAM line and has no FAMREP line are reported on stderr.
"""
import re, sys

def main():
    prefix = sys.argv[1]
    fams = {}      # id -> dict
    seeds = []
    for path in sys.argv[2:]:
        for line in open(path):
            m = re.match(r'FAM (\d+) T\((\d+),(\d+)\) key (\S+) frame \[\[(-?\d+),(-?\d+)\],\[(-?\d+),(-?\d+)\]\].* rep (\S+)(?: letters)?\s*$', line)
            if m:
                i = int(m.group(1)); Q, P = int(m.group(2)), int(m.group(3))
                d = fams.setdefault(i, {})
                d.update(P=P, Q=Q, key=m.group(4), frame=','.join(m.group(k) for k in range(5, 9)))
                rep = m.group(9)
                if re.fullmatch(r'[xXyY]+', rep): d.setdefault('rep', rep)
                continue
            m = re.match(r'FAMREP (\d+) (\d+) (\d+) ([xXyY]+) (-?\d+),(-?\d+),(-?\d+),(-?\d+)', line)
            if m:
                i = int(m.group(1)); d = fams.setdefault(i, {})
                d.update(P=int(m.group(2)), Q=int(m.group(3)), frame=','.join(m.group(k) for k in range(5, 9)))
                d['rep'] = m.group(4)
                continue
            m = re.match(r'SEEDFAM (\d+) (\d+) ([xXyY]+) (-?\d+),(-?\d+),(-?\d+),(-?\d+)', line)
            if m:
                seeds.append(dict(P=int(m.group(1)), Q=int(m.group(2)), rep=m.group(3), frame=','.join(m.group(k) for k in range(4, 8))))
    nout = 0
    for i in sorted(fams):
        d = fams[i]
        if 'rep' not in d:
            print(f'# family {i} T({d.get("Q")},{d.get("P")}): representative partner not available', file=sys.stderr); continue
        print(f'FAMILY {prefix}_f{i}_T{d["Q"]}_{d["P"]} {d["P"]} {d["Q"]} {d["rep"]} {d["frame"]} {d.get("key", "")}'.rstrip())
        nout += 1
    for j, s in enumerate(seeds):
        print(f'FAMILY {prefix}_seed{j}_T{s["Q"]}_{s["P"]} {s["P"]} {s["Q"]} {s["rep"]} {s["frame"]}')
        nout += 1
    print(f'# {nout} families written', file=sys.stderr)

if __name__ == '__main__':
    main()
