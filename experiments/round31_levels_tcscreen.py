#!/usr/bin/env python3
"""Round 31 (levels): GAP coset-enumeration screen for cyclicity of M_m(W,c) = <x,y | W c, c^m>.

M_m is cyclic iff [M_m : <d>] = 1 for any d with det[ev c; ev d] = +-1 (then M_m = Z = <d>).
For each case "W c m" writes a GAP script that enumerates the cosets of <d> with a coset limit
(CosetTableFromGensAndRels ... : max := MAX, silent := true) and prints
   CYCLIC (index 1) / NONCYCLIC index k (k > 1: M_m' is finite and non-trivial) / UNDECIDED.
Usage: python3 -B round31_levels_tcscreen.py CASEFILE MAXCOSETS OUTFILE    (CASEFILE lines: W c m)
"""
import sys, subprocess, os, tempfile


def ev(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))


def pick_d(c):
    a, b = ev(c)
    for d in ('x', 'y', 'xy', 'xY', 'xxy', 'xyy'):
        e = ev(d)
        if abs(a * e[1] - b * e[0]) == 1:
            return d
    raise ValueError(c)


def gapword(w):
    if not w:
        return 'One(F)'
    m = {'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}
    return '*'.join(m[ch] for ch in w)


def main():
    casefile, maxc, outf = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    cases = [l.split()[:3] for l in open(casefile) if l.strip() and not l.startswith('#')]
    lines = ['F:=FreeGroup("x","y");; x:=F.1;; y:=F.2;;',
             'res:=function(W,c,m,d,tag) local ct, rels; rels:=[W*c, c^m];',
             '  ct:=CosetTableFromGensAndRels([x,y], rels, [d] : max:=%d, silent:=true);' % maxc,
             '  if ct=fail then Print(tag," UNDECIDED\\n");',
             '  elif Length(ct[1])=1 then Print(tag," CYCLIC\\n");',
             '  else Print(tag," NONCYCLIC index ",Length(ct[1]),"\\n"); fi; end;;']
    for W, c, m in cases:
        d = pick_d(c)
        lines.append('res(%s, %s, %s, %s, "%s %s %s d=%s");' % (gapword(W), gapword(c), m, gapword(d), W, c, m, d))
    lines.append('QUIT;')
    fd, path = tempfile.mkstemp(suffix='.g')
    with os.fdopen(fd, 'w') as f:
        f.write('\n'.join(lines) + '\n')
    with open(outf, 'w') as out:
        subprocess.run(['gap', '-q', '-o', '2500m', path], stdin=subprocess.DEVNULL, stdout=out, check=False)
    os.unlink(path)


if __name__ == '__main__':
    main()
