#!/usr/bin/env python3
"""Round 31, track `family`: decide family-length-1 candidates (Lemma D of round-30-bridgelemma.md) that the
S_n (n <= 7) search of experiments/round30_bridgelemma_separate.py left open.

A candidate is (w, r, t): a non-torus cyclic word w with two torus relators r, t whose teleport frames differ
by an element outside D.  By Lemma D(a) it is a bridge iff t ~ r^{+-1} in G_w = <x, y | w>.  This script
looks for a finite quotient of G_w in which the images of r and t^{+-1} are not conjugate:

  1. abelian test: r - t and r + t not in Z*ab(w) inside Z^2 (if both fail, the abelianization separates;
     reported as SEPAB, no permutation certificate needed);
  2. GAP: every subgroup H of index <= MAXIDX (LowIndexSubgroupsFpGroup), action of G_w on the cosets of H;
     the candidate is separated if the images R, T of r, t have different cycle types (criterion `cycletype`)
     or if R is conjugate to neither T nor T^-1 inside the image group (criterion `imageconj`).

Certificates are printed as
  SEPARATED w=W r=R t=T in S_n: X=i_0,...  Y=...  crit CRIT
with the permutation convention of round30_bridgelemma_separate.py (GAP's right action: X then Y).  Certificates
of both types are re-checked independently (pure Python, no GAP) by experiments/round31_family_sepcheck.py, which
verifies w(X,Y) = id and then either the cycle types or the conjugacy class of R in the image group <X,Y>;
experiments/round30_bridgelemma_sepcheck.py checks type `cycletype` only.

usage: python3 -B experiments/round31_family_lowindex.py OPENFILE MAXIDX [GAPTIMEOUT_S]   (run it in a scratch directory:
       the GAP input file is written to the current directory and removed afterwards)
       OPENFILE contains lines "OPEN w=W r=R t=T ..." (the output format of separate.py)
"""
import os
import re
import subprocess
import sys
import tempfile


def ab(word):
    return (word.count('x') - word.count('X'), word.count('y') - word.count('Y'))


def in_lattice(v, w):
    """v in Z*w (w != 0)?"""
    if w == (0, 0):
        return v == (0, 0)
    # v = k w  <=>  v x w == 0 and k integer
    if v[0] * w[1] - v[1] * w[0] != 0:
        return False
    if w[0] != 0:
        return v[0] % w[0] == 0
    return v[1] % w[1] == 0


def gapword(word):
    out = []
    for ch in word:
        out.append({'x': 'a', 'X': 'a^-1', 'y': 'b', 'Y': 'b^-1'}[ch])
    return '*'.join(out) if out else 'One(F)'


def main():
    openfile, maxidx = sys.argv[1], int(sys.argv[2])
    tmo = int(sys.argv[3]) if len(sys.argv) > 3 else 3000
    cases = []
    for line in open(openfile):
        m = re.match(r'OPEN w=(\S+) r=(\S+) t=(\S+)', line)
        if m:
            cases.append(m.groups())
    print(f"# {len(cases)} open candidates from {openfile}; MAXIDX={maxidx}")
    gapcases = []
    for (w, r, t) in cases:
        aw, ar, at = ab(w), ab(r), ab(t)
        d1 = (ar[0] - at[0], ar[1] - at[1])
        d2 = (ar[0] + at[0], ar[1] + at[1])
        if not in_lattice(d1, aw) and not in_lattice(d2, aw):
            print(f"SEPAB w={w} r={r} t={t} ab(w)={aw} ab(r)={ar} ab(t)={at}")
        else:
            gapcases.append((w, r, t))
    if not gapcases:
        return
    g = ['SizeScreen([4000, 24]);;', 'F := FreeGroup("a", "b");; a := F.1;; b := F.2;;', 'cases := [']
    g.append(',\n'.join(f'[{gapword(w)}, {gapword(r)}, {gapword(t)}]' for (w, r, t) in gapcases))
    g.append('];;')
    g.append(f'''
for i in [1 .. Length(cases)] do
  G := F / [cases[i][1]];;
  gens := GeneratorsOfGroup(G);;
  rr := MappedWord(cases[i][2], [a, b], gens);;
  tt := MappedWord(cases[i][3], [a, b], gens);;
  L := LowIndexSubgroupsFpGroup(G, {maxidx});;
  SortBy(L, H -> Index(G, H));;
  found := false;;
  for H in L do
    n := Index(G, H);;
    if n > 1 then
      h := FactorCosetAction(G, H);;
      A := Image(h, gens[1]);; B := Image(h, gens[2]);;
      R := Image(h, rr);; T := Image(h, tt);;
      crit := "";;
      if CycleLengths(R, [1 .. n]) <> CycleLengths(T, [1 .. n]) and
         SortedList(CycleLengths(R, [1 .. n])) <> SortedList(CycleLengths(T, [1 .. n])) then
        crit := "cycletype";;
      else
        I := Group(A, B);;
        if not IsConjugate(I, R, T) and not IsConjugate(I, R, T^-1) then
          crit := Concatenation("imageconj order=", String(Size(I)));;
        fi;;
      fi;;
      if crit <> "" then
        Print("GAPSEP ", i, " ", n, " ", ListPerm(A, n), " ", ListPerm(B, n), " ", crit, "\\n");;
        found := true;;
        break;;
      fi;;
    fi;;
  od;;
  if not found then Print("GAPOPEN ", i, " subgroups=", Length(L), "\\n");; fi;;
od;;
QUIT;
''')
    with tempfile.NamedTemporaryFile('w', suffix='.g', delete=False, dir='.') as fh:   # written to the cwd
        fh.write('\n'.join(g))
        path = fh.name
    try:
        res = subprocess.run(['gap', '-q', '-o', '2g', path], stdin=subprocess.DEVNULL, capture_output=True,
                             text=True, timeout=tmo)
        out = res.stdout
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or '')
        print(f"# GAP timeout after {tmo}s; partial output follows")
    nsep = nopen = 0
    for line in out.splitlines():
        m = re.match(r'GAPSEP (\d+) (\d+) \[ ?(.*?) ?\] \[ ?(.*?) ?\] (.*)', line)
        if m:
            i, n = int(m.group(1)), int(m.group(2))
            A = [int(v) - 1 for v in m.group(3).replace(' ', '').split(',')]
            B = [int(v) - 1 for v in m.group(4).replace(' ', '').split(',')]
            w, r, t = gapcases[i - 1]
            print(f"SEPARATED w={w} r={r} t={t} in S_{n}: X={','.join(map(str, A))} "
                  f"Y={','.join(map(str, B))} crit {m.group(5)}")
            nsep += 1
            continue
        m = re.match(r'GAPOPEN (\d+) (.*)', line)
        if m:
            w, r, t = gapcases[int(m.group(1)) - 1]
            print(f"OPEN w={w} r={r} t={t} (no separating quotient of index <= {maxidx}; {m.group(2)})")
            nopen += 1
    print(f"# separated {nsep}, open {nopen}, of {len(gapcases)} sent to GAP")
    os.unlink(path)


if __name__ == '__main__':
    main()
