"""Round 53 twfam: exact existence criterion for W_t members with a given third partner (t2, frame beta, P').

Criterion (proved in research/round-53-twfam.md, Section 4): assume Q_{T,t} = Q_{T,t2} = 1.  Put
  Gbar_5 = <a, b | a^5, b^2>,  rho5phi: x -> b a^2, y -> a  (kills N_t),  r1 = rho5phi(t2),  H = <<r1>>,
  Gt = Gbar_5 / [Gbar_5, H] = <a, b | a^5, b^2, [a, r1], [b, r1]>,
  D = rho5phi(beta^-1(c_P')),  C = rho5(c5) (rho5: x -> a, y -> b).
A member w with ab w = eps3 ab(beta^-1 c_P') + k ab(t2) in {+-(7,3), +-(3,1)} exists iff
  D^eps3 r1^k is conjugate to C^e2 in Gt, where e2 = det(ab phi(w), (5,2)) (det(ab c5,(5,2)) = 1).
Gt is a central extension of Gbar_5/H by the cyclic group <r1>; <r1> meets [Gt,Gt] in a quotient of the Schur
multiplier M(Gbar_5/H), so when Gbar_5/H is finite with M = 0, Gt embeds in (Gbar_5/H) x Gt^ab and the criterion
is: D^eps3 ~ C^e2 in Gbar_5/H (the abelian part holds automatically for the four types; printed as a check).
This driver writes one GAP file per (t2, frame) into a scratch directory and runs it with a timeout.
Usage: python3 round53_twfam_central.py SCRATCHDIR TIMEOUT t2:X:Y:IX:IY:P' ...
"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round53_twfam_lib as L

def gapword(w, m):
    out = []
    for c in w:
        if m == 'rho5phi':
            out.append({'x': 'b*a^2', 'X': 'a^-2*b', 'y': 'a', 'Y': 'a^-1'}[c])
        else:
            out.append({'x': 'a', 'X': 'a^-1', 'y': 'b', 'Y': 'b'}[c])
    return '*'.join(out) if out else 'One(Fab)'

def gapfile(t2, X, Y, IX, IY, Pp):
    assert L.apply((X, Y), IX) == 'x' and L.apply((X, Y), IY) == 'y', 'bad inverse frame'
    c = L.C5 if Pp == 5 else L.C7
    d2 = L.red(L.apply((IX, IY), c))
    assert L.red(L.apply((X, Y), d2)) == L.red(c)
    abd, abt = list(L.ab(d2)), list(L.ab(t2))
    return f'''Fab := FreeGroup("a", "b");; a := Fab.1;; b := Fab.2;;
C := {gapword(L.C5, 'rho5')};;
r1 := {gapword(t2, 'rho5phi')};;
D := {gapword(d2, 'rho5phi')};;
abd := {abd};; abt := {abt};;
K1 := Fab / [a^5, b^2, r1];;
Print("t2 = {t2} frame ({X}, {Y}) P' = {Pp}: |d2| = {len(d2)}, ab d2 = ", abd, ", ab t2 = ", abt, "\\n");
Print("   |Gbar5/H| = ", Size(K1), "\\n");
iso := IsomorphismPermGroup(K1);; P := Image(iso);;
Print("   Gbar5/H: StructureDescription ", StructureDescription(P), ", Schur multiplier ", AbelianInvariantsMultiplier(P), "\\n");
hom := GroupHomomorphismByImagesNC(Fab, P, [a, b], List(GeneratorsOfGroup(K1), g -> Image(iso, g)));;
for eps3 in [1, -1] do for k in [-8..8] do
  abw := eps3*abd + k*abt;;
  if abw in [[7,3],[-7,-3],[3,1],[-3,-1]] then
    mphi := [2*abw[1]+abw[2], abw[1]];;
    e2 := 2*mphi[1] - 5*mphi[2];;
    Print("   ab w = ", abw, " (eps3 = ", eps3, ", k = ", k, ", e2 = ", e2, "): ab phi(w) - e2 ab(phi(phi^-1 c5)) = 0 mod (5,2): ",
          (mphi - e2*[-2,-1]) mod 5 = [0, 0] or ((mphi[1] - e2*(-2)) mod 5 = 0 and (mphi[2] - e2*(-1)) mod 2 = 0),
          "; D^eps3 ~ C^e2 in Gbar5/H: ", IsConjugate(P, Image(hom, D^eps3), Image(hom, C^e2)), "\\n");
  fi;
od; od;
QUIT;
'''

if __name__ == '__main__':
    sd, to = sys.argv[1], int(sys.argv[2])
    os.makedirs(sd, exist_ok=True)
    for i, spec in enumerate(sys.argv[3:]):
        t2, X, Y, IX, IY, Pp = spec.split(':')
        fn = os.path.join(sd, f'central_{i}.g')
        open(fn, 'w').write(gapfile(t2, X, Y, IX, IY, int(Pp)))
        try:
            r = subprocess.run(['gap', '-q', '-o', '2g', fn], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=to)
            print(r.stdout.strip(), flush=True)
        except subprocess.TimeoutExpired as e:
            out = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or '')
            print(out.strip())
            print(f'   TIMEOUT after {to}s (Gbar5/H not enumerated: probably infinite)', flush=True)
