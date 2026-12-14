#!/usr/bin/env python3
"""Round 40, track kfree: finite permutation separations (GAP LowIndexSubgroupsFpGroup) of questions at given K.

Writes a GAP script for the pairs (question, K), runs GAP, and prints PERM lines in the format of
experiments/round36_coord_sepcheck.py (letters x, y with y = t, the canonical frame; 0-based images).
Usage: python3 experiments/round40_kfree_permsep.py QUESTIONS.json q:K,q:K,... [--index 9] > OUT.txt
"""
import sys, json, re, subprocess, tempfile, os


def expand(w, K):
    m = {'x': 'x', 'X': 'X', 'z': 'x' * K, 'Z': 'X' * K, 't': 'y', 'T': 'Y'}
    return ''.join(m[c] for c in w)


def gapw(w):
    return '*'.join({'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}[c] for c in w)


HEAD = '''F := FreeGroup("x","y");; x := F.1;; y := F.2;;
SepTest := function(tag, Wr, u, v, W, us, vs, maxidx) local G, L, H, hom, img, U, V, n;
  G := F / [Wr];
  L := LowIndexSubgroupsFpGroup(G, maxidx);
  for H in L do
    hom := FactorCosetAction(G, H); img := Image(hom);
    U := Image(hom, ElementOfFpGroup(FamilyObj(One(G)), u)); V := Image(hom, ElementOfFpGroup(FamilyObj(One(G)), v));
    if not IsConjugate(img, U, V) and not IsConjugate(img, U, V^-1) then
      n := Index(G, H);
      Print("PERMLINE ", tag, " ", W, " ", us, " ", vs, " ", n, " ", ListPerm(Image(hom, G.1), n), " ", ListPerm(Image(hom, G.2), n), "\\n");
      return true;
    fi;
  od;
  Print("NONE ", tag, "\\n");
  return false;
end;;
'''


def main():
    qs = json.load(open(sys.argv[1]))
    pairs = [tuple(map(int, t.split(':'))) for t in sys.argv[2].split(',')]
    idx = int(sys.argv[sys.argv.index('--index') + 1]) if '--index' in sys.argv else 9
    body = []
    for q, K in pairs:
        Q = qs[q]
        W, u, v = expand(Q['W'], K), expand(Q['u'], K), expand(Q['v'], K)
        body.append(f'SepTest("Q{q}_K{K}", {gapw(W)}, {gapw(u)}, {gapw(v)}, "{W}", "{u}", "{v}", {idx});')
    with tempfile.NamedTemporaryFile('w', suffix='.g', delete=False) as f:
        f.write(HEAD + '\n'.join(body) + '\nQUIT;\n')
        name = f.name
    out = subprocess.run(['gap', '-q', '-o', '1g', name], stdin=subprocess.DEVNULL, capture_output=True, text=True).stdout
    os.unlink(name)
    out = out.replace('\\\n', '')
    for m in re.finditer(r'PERMLINE (\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\d+)\s*\[([^\]]*)\]\s*\[([^\]]*)\]', out):
        tag, W, u, v, n, xs, ys = m.groups()
        X = [int(t) - 1 for t in xs.split(',')]; Y = [int(t) - 1 for t in ys.split(',')]
        q, K = tag.split('_')
        print(f"PERM R40{tag} {W} {u} {v} {n} {','.join(map(str, X))} {','.join(map(str, Y))}   # {q} {K}, GAP LowIndexSubgroupsFpGroup coset action")
    for m in re.finditer(r'NONE (\S+)', out):
        print(f'# NONE {m.group(1)} up to index {idx}')


if __name__ == '__main__':
    main()
