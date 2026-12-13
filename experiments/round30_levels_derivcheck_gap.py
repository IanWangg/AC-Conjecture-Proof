#!/usr/bin/env python3
"""Independent check of round30-derivation-v1 certificates with GAP's free group arithmetic:
writes a GAP script computing prod g r^e g^-1 in FreeGroup(x,y) and comparing with c."""
import json, sys, subprocess, tempfile, os
def gapword(w):
    if not w: return 'One(F)'
    m = {'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}
    return '*'.join(m[ch] for ch in w)
for fn in sys.argv[1:]:
    d = json.load(open(fn))
    lines = ['F:=FreeGroup("x","y");; x:=F.1;; y:=F.2;;',
             'r:=[%s];;' % ','.join(gapword(r) for r in d['relators']), 'p:=One(F);;']
    for g, j, e in d['atoms']:
        lines.append('p:=p*(%s)*r[%d]^(%d)*(%s)^-1;;' % (gapword(g), j + 1, e, gapword(g)))
    lines.append('Print("%s ", p = %s, "\\n");' % (d['orbit'], gapword(d['c'])))
    if 'gamma_derivation' in d:
        gd = d['gamma_derivation']
        lines.append('rg:=[%s];; q:=One(F);;' % ','.join(gapword(r) for r in gd['relators']))
        for g, j, e in gd['atoms']:
            lines.append('q:=q*(%s)*rg[%d]^(%d)*(%s)^-1;;' % (gapword(g), j + 1, e, gapword(g)))
        lines.append('cm:=function(a,b) return a*b*a^-1*b^-1; end;; B:=x;; C:=y;;')
        lines.append('Print("  gamma ", q = cm(cm(B,C),cm(C,cm(B,C))), "\\n");')
    with tempfile.NamedTemporaryFile('w', suffix='.g', delete=False) as f:
        f.write('\n'.join(lines) + '\nQUIT;\n'); name = f.name
    out = subprocess.run(['gap', '-q', '-o', '1g', name], stdin=subprocess.DEVNULL, capture_output=True, text=True)
    print(out.stdout.strip(), out.stderr.strip()[:200])
    os.unlink(name)
