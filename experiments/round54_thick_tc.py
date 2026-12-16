#!/usr/bin/env python3
"""round54_thick_tc.py -- Round 54, track thick.  Written for this round.

Todd-Coxeter coset enumeration (GAP, CosetTableFromGensAndRels over the trivial subgroup, option max := MAXC,
silent) on the balanced presentations <x, y, z | r1, r2, r3> read from stdin (first tab field containing a comma).
Prints  key<TAB>ORDER n  (the enumeration closed: |G| = n; n = 1 proves G trivial)  or  key<TAB>FAIL (table limit).

Usage: python3 -I -B round54_thick_tc.py MAXC SCRATCH_DIR [TIMEOUT] < keys
"""
import os
import subprocess
import sys


def main():
    maxc, scratch = int(sys.argv[1]), sys.argv[2]
    to = float(sys.argv[3]) if len(sys.argv) > 3 else 3000
    keys = []
    for line in sys.stdin:
        if line.strip() and not line.startswith('#'):
            keys.append(next(f for f in line.rstrip('\n').split('\t') if ',' in f))
    L = ['F := FreeGroup("x", "y", "z");',
         'W := function(s) local w, c, i;',
         '  w := One(F);',
         '  for c in s do',
         '    i := Position("xyz", LowercaseChar(c));',
         '    if c in "XYZ" then w := w * GeneratorsOfGroup(F)[i]^-1; else w := w * GeneratorsOfGroup(F)[i]; fi;',
         '  od;',
         '  return w;',
         'end;',
         'TC := function(key, rels) local t;',
         '  t := CosetTableFromGensAndRels(GeneratorsOfGroup(F), List(rels, W), [] : max := %d, silent := true);' % maxc,
         '  if t = fail then Print(key, "\\tFAIL\\n"); else Print(key, "\\tORDER ", Length(t[1]), "\\n"); fi;',
         'end;']
    for k in keys:
        L.append('TC("%s", [%s]);' % (k, ', '.join('"%s"' % r for r in k.split(','))))
    L.append('QUIT;')
    g = os.path.join(scratch, 'round54_thick_tc_%d.g' % os.getpid())
    open(g, 'w').write('\n'.join(L) + '\n')
    try:
        out = subprocess.run(['gap', '-q', '-o', '2g', g], stdin=subprocess.DEVNULL, capture_output=True, text=True,
                             timeout=to).stdout
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b'').decode() if isinstance(e.stdout, bytes) else (e.stdout or '')
        print('# GAP timeout', file=sys.stderr)
    for line in out.splitlines():
        if '\t' in line:
            print(line)


if __name__ == '__main__':
    main()
