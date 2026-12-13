#!/usr/bin/env python3
"""Round 32, track mech2: independent (GAP) check that a certified escape matrix is a hidden reflection.

Claim checked: for the T(2,n) relator t that occurs in state i of an escape certificate, there is an
automorphism psi of F(x,y) with psi(x^n y^2) conjugate to t^{+-1}, and the matrix of
rho = psi o beta_n o psi^{-1}  (beta_n: x -> x, y -> y^-1 x^-n; Round24 Chirality.lean, hidden_mem_stab)
equals  sign * h, where h is the certificate's automorphism matrix (columns = exponent vectors of the
images of x and y).  Python only proposes psi and psi^{-1} (as products of Whitehead/permutation
generators); GAP checks, in the free group, that psi o psi^{-1} = psi^{-1} o psi = id, that psi(x^n y^2)
is conjugate to t or t^{-1}, that rho(t) is conjugate to t^{+-1}, and computes the matrix of rho itself.

Usage: python3 round32_mech2_reflverify.py CERT.json STATE_INDEX RELATOR_INDEX(0|1) [gap]
"""
import sys, json, subprocess, tempfile, os
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round28_finiteness_bridgecheck import red, cycred, canon, subst, mk, inv, WH, PERM, classify, apply_move

def compose(m1, m2):            # first m1, then m2
    return mk(subst(m1['x'], m2), subst(m1['y'], m2))
IDM = mk('x', 'y')
GENS = WH + PERM
def _inv_gen(g):
    for h in GENS:
        if subst(subst('x', g), h) == 'x' and subst(subst('y', g), h) == 'y':
            return h
    for h1 in GENS:
        for h2 in GENS:
            h = compose(h1, h2)
            if subst(subst('x', g), h) == 'x' and subst(subst('y', g), h) == 'y':
                return h
    raise ValueError
GINV = [_inv_gen(g) for g in GENS]

def minimise_with_inverse(w):
    w = cycred(w); m, mi = IDM, IDM
    while True:
        best = None
        for g, gi in zip(GENS[:8], GINV[:8]):
            nw = cycred(subst(w, g))
            if len(nw) < len(w) and (best is None or len(nw) < len(best[0])):
                best = (nw, g, gi)
        if best is None:
            return w, m, mi
        w = best[0]; m = compose(m, best[1]); mi = compose(best[2], mi)

def level_find(start, target_key, cap=200000):
    start = cycred(start); L = len(start)
    seen = {canon(start): (start, IDM, IDM)}; todo = [canon(start)]
    while todo:
        k = todo.pop(); t, m, mi = seen[k]
        if k == target_key:
            return m, mi
        for g, gi in zip(GENS, GINV):
            nt = cycred(subst(t, g))
            if len(nt) != L: continue
            kk = canon(nt)
            if kk not in seen:
                seen[kk] = (nt, compose(m, g), compose(gi, mi)); todo.append(kk)
                if len(seen) > cap: raise RuntimeError('overflow')
    return None

def gapword(w):
    if not w: return 'One(F)'
    return '*'.join({'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}[c] for c in w)

def main():
    fn, si, ri = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    gap = sys.argv[4] if len(sys.argv) > 4 else 'gap'
    c = json.load(open(fn))
    t = list(c['start'])
    for k, mv in enumerate(c['moves']):
        if k == si: break
        apply_move(t, mv)
    rel = cycred(t[ri]); cl = classify(rel)
    assert cl.startswith('T(2,'), cl
    n = int(cl[4:-1])
    h = c['automorphism']['matrix']
    w1, m, mi = minimise_with_inverse(rel)          # w1 = m(rel)
    s = 'x' * n + 'yy'
    lam, lami = level_find(s, canon(w1))           # lam(s) ~ w1^{+-1}
    psi = compose(lam, mi); psii = compose(m, lami)  # psi = m^{-1} o lam
    g = f'''F := FreeGroup("a","b");; x := F.1;; y := F.2;;
cyc := function(w) local l; l := LetterRepAssocWord(w);
  while Length(l) >= 2 and l[1] = -l[Length(l)] do l := l{{[2..Length(l)-1]}}; od; return l; end;;
rots := function(l) return List([0..Length(l)-1], i -> Concatenation(l{{[i+1..Length(l)]}}, l{{[1..i]}})); end;;
conjpm := function(u, v) local lu, lv; lu := cyc(u); lv := cyc(v);
  return lu in rots(lv) or lu in rots(cyc(v^-1)); end;;
psi := GroupHomomorphismByImagesNC(F, F, [x, y], [{gapword(psi['x'])}, {gapword(psi['y'])}]);;
psii := GroupHomomorphismByImagesNC(F, F, [x, y], [{gapword(psii['x'])}, {gapword(psii['y'])}]);;
beta := GroupHomomorphismByImagesNC(F, F, [x, y], [x, y^-1*x^-{n}]);;
ok1 := ForAll([x, y], g -> Image(psii, Image(psi, g)) = g and Image(psi, Image(psii, g)) = g);;
t := {gapword(rel)};;
ok2 := conjpm(Image(psi, x^{n}*y^2), t);;
rho := g -> Image(psi, Image(beta, Image(psii, g)));;
ok3 := conjpm(rho(t), t);;
ev := w -> [ExponentSumWord(w, x), ExponentSumWord(w, y)];;
M := TransposedMat([ev(rho(x)), ev(rho(y))]);;
Print("RESULT ", ok1, " ", ok2, " ", ok3, " ", M, "\\n");
QUIT;
'''
    with tempfile.NamedTemporaryFile('w', suffix='.g', delete=False) as f:
        f.write(g); gfn = f.name
    out = subprocess.run([gap, '-q', '-o', '2g', gfn], stdin=subprocess.DEVNULL, capture_output=True, text=True).stdout
    os.unlink(gfn)
    line = [l for l in out.splitlines() if l.startswith('RESULT')]
    print(f'cert {os.path.basename(fn)} state {si} relator {ri}: {rel} ({cl}, length {len(rel)})')
    print('  certificate h =', h)
    print('  GAP:', line[0] if line else out)
    if line:
        toks = line[0].replace('RESULT', '').strip()
        M = json.loads(toks.split(' ', 3)[3].replace(' ', ''))
        sign = '+h' if M == h else ('-h' if M == [[-a for a in r] for r in h] else 'neither')
        print('  psi automorphism / psi(x^n y^2)~t / rho(t)~t:', toks.split(' ')[:3], ' matrix of rho =', M, '=', sign)

if __name__ == '__main__':
    main()
