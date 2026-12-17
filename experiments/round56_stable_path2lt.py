#!/usr/bin/env python3
"""Round 56 `stable` (research/round-56-stable.md, section 3): turn a move path (Round 33 slot format, as written by
round56_stable_pathx.cpp) into class-list lines 'tw V code', one per step: the code is Round 35's canonical code
(`mm35 canon` on each step), tw is recomputed from it by round56_stable_gamma.build.  Used to compare the ends of a
path with the class lists by canonical code.

  python3 -B round56_stable_path2lt.py PATHFILE MM35BINARY OUT.lt
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round56_stable_gamma as G  # noqa: E402


def main():
    path, mm, out = sys.argv[1], sys.argv[2], sys.argv[3]
    lines = open(path).read().split('\n')
    i, res = 0, []
    tmp = out + '.tmp'
    while i < len(lines):
        if not lines[i].strip():
            i += 1
            continue
        name, V = lines[i].split()
        V = int(V)
        open(tmp, 'w').write('\n'.join(lines[i:i + 1 + 4 * V]) + '\n')
        code = subprocess.run([mm, 'canon', tmp, name], capture_output=True, text=True).stdout.strip()
        B = G.build(code)
        res.append('%d %d %s\n' % (B['tw'], V, code))
        print(name, 'tw', B['tw'], 'V', V)
        i += 1 + 4 * V
    os.remove(tmp)
    open(out, 'w').writelines(res)


if __name__ == '__main__':
    main()
