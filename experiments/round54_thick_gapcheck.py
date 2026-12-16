#!/usr/bin/env python3
"""round54_thick_gapcheck.py -- Round 54, track thick.  Written for this round.

Independent GAP check of permutation certificates (JSON format of experiments/round48_thick_permcheck.py).
For every orbit: the permutations P_x, P_y, P_z (GAP cycle notation; GAP multiplies left to right, which is the
right action used by permcheck) are built in GAP, every relator is evaluated as the product of the P's and compared
with (), and GAP reports whether some generator is non-trivial, the order of the image group, whether it is
transitive, and |PSL(2, q)| for the q named in the detail.

Usage: python3 -I -B round54_thick_gapcheck.py CERT.json SCRATCH_DIR
Prints one line per orbit (key, relators_ok, nontrivial, |image|, transitive, |PSL(2,q)|) and a JSON summary.
"""
import json
import os
import re
import subprocess
import sys


def main():
    cert = json.load(open(sys.argv[1]))['orbits']
    scratch = sys.argv[2]
    gfile = os.path.join(scratch, 'round54_thick_gapcheck.g')
    L = ['CheckRel := function(gens, w)',
         '  local p, c, i;',
         '  p := ();',
         '  for c in w do',
         '    i := Position("xyz", LowercaseChar(c));',
         '    if c in "XYZ" then p := p * gens[i]^-1; else p := p * gens[i]; fi;',
         '  od;',
         '  return p = ();',
         'end;',
         'Report := function(key, rels, gens, q)',
         '  local G, n;',
         '  G := Group(gens);',
         '  n := LargestMovedPoint(gens);',
         '  Print(key, " ", ForAll(rels, w -> CheckRel(gens, w)), " ", ForAny(gens, g -> g <> ()), " ",',
         '        Size(G), " ", IsTransitive(G, [1 .. n]), " ", q * (q^2 - 1) / 2, "\\n");',
         'end;']
    for key, v in sorted(cert.items()):
        img = v['detail'].split('IMG', 1)[1]
        parts = [t.strip() for t in img.split(';')]
        m = re.search(r'PSL\(2,(\d+)\)', v['detail'])
        q = int(m.group(1)) if m else 0
        rels = ', '.join('"%s"' % r for r in key.split(','))
        L.append('Report("%s", [%s], [%s], %d);' % (key, rels, ', '.join(parts), q))
    L.append('QUIT;')
    open(gfile, 'w').write('\n'.join(L) + '\n')
    out = subprocess.run(['gap', '-q', '-o', '2g', gfile], stdin=subprocess.DEVNULL, capture_output=True,
                         text=True, timeout=3000).stdout
    tot = ok = 0
    for line in out.splitlines():
        f = line.split()
        if len(f) != 6:
            continue
        print(line)
        tot += 1
        if f[1] == 'true' and f[2] == 'true':
            ok += 1
    print(json.dumps({'orbits': tot, 'relators_trivial_and_image_nontrivial': ok}))


if __name__ == '__main__':
    main()
