#!/usr/bin/env python3
"""Round 48 `stable` (research/round-48-stable.md, section 2): an independent freeness test that does not use the
boundary surface.  By Round 36's Theorem 1.3' (i) <=> (ii) (pure group theory, round-36-orbifold section 1.2),
Gamma(P) = (Z/2)^{*k} iff pi_1(P~) = ker(w: Gamma -> Z/2) is free, w the orientation character.

Per row ("tw n code" as in Round 47's .lt files): Gamma is presented on ALL 2V edges of the singular graph, with the
face words (twisted ones squared) and one relator e = 1 for each edge of a DFS spanning tree (a presentation built
here, independently of round48_stable_bdry.py).  w(e) = 1 iff the full label bijection of e is an even permutation
(round-47-stable Corollary D'); the program checks w(face) = 1 exactly for the twisted faces.  GAP then computes
K = ker w by Reidemeister-Schreier, simplifies it by Tietze transformations, and prints the numbers of generators and
relators.  "rels=0 gens=k-1" proves K free of rank k-1 (Tietze transformations preserve the group), hence Gamma free.
Any other outcome is inconclusive.

  python3 -B round48_stable_kerfree.py LT OUT [--batch 50]
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round34_stable_twist import decode, faces  # noqa: E402


def sign(p):
    s = 1
    for i in range(4):
        for j in range(i + 1, 4):
            if p[i] > p[j]:
                s = -s
    return s


def build(code):
    V, partner, perm = decode(code)
    edges = [h for h in range(4 * V) if h < partner[h]]
    eidx = {h: i for i, h in enumerate(edges)}
    full = []
    for h in range(4 * V):
        p = list(perm[h])
        p[h % 4] = partner[h] % 4
        assert sorted(p) == [0, 1, 2, 3]
        full.append(p)
    w = [1 if sign(full[h]) == 1 else 0 for h in edges]

    def letter(h):
        h2 = partner[h]
        return eidx[h] + 1 if h < h2 else -(eidx[h2] + 1)
    rels = []
    k = 0
    for cyc, tw in faces(V, partner, perm):
        word = [letter(4 * cv + co) for (cv, ci, co) in cyc]
        par = sum(w[abs(x) - 1] for x in word) % 2
        assert par == (1 if tw else 0), 'orientation character disagrees with twisting'
        if tw:
            k += 1
            word = word + word
        rels.append(word)
    # DFS spanning tree; its edges are set to 1, and w is replaced by the cohomologous cocycle
    # w'(e) = w(e) + c(tail) + c(head) that vanishes on the tree (same values on closed walks)
    seen = {0}
    c = {0: 0}
    stack = [0]
    while stack:
        v = stack.pop()
        for s in range(4):
            h = 4 * v + s
            u = partner[h] // 4
            if u not in seen:
                seen.add(u)
                e = abs(letter(h)) - 1
                c[u] = (c[v] + w[e]) % 2
                rels.append([e + 1])
                stack.append(u)
    assert len(seen) == V
    w2 = [(w[i] + c[h // 4] + c[partner[h] // 4]) % 2 for i, h in enumerate(edges)]
    return V, k, len(edges), rels, w2


def cyc_reduce(w):
    w = list(w)
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    while len(out) >= 2 and out[0] == -out[-1]:
        out = out[1:-1]
    return out


def wh_apply(w, a, A):
    """Whitehead automorphism (A, a): x -> a^-[x^-1 in A] x a^[x in A] for x != a^{+-1}; a fixed"""
    out = []
    for x in w:
        if x == a or x == -a:
            out.append(x)
            continue
        if -x in A:
            out.append(-a)
        out.append(x)
        if x in A:
            out.append(a)
    return cyc_reduce(out)


def wh_min(w, n):
    """Whitehead's algorithm (length reduction to a minimal word of the Aut(F_n)-orbit of the cyclic word w).
    A cyclic word is primitive iff the minimum has length 1 (Whitehead 1936)."""
    w = cyc_reduce(w)
    letters = [x for i in range(1, n + 1) for x in (i, -i)]
    improved = True
    while improved and len(w) > 1:
        improved = False
        for a in letters:
            others = [x for x in letters if x not in (a, -a)]
            for mask in range(1 << len(others)):
                A = {others[j] for j in range(len(others)) if mask >> j & 1}
                w2 = wh_apply(w, a, A)
                if len(w2) < len(w):
                    w = w2
                    improved = True
                    break
            if improved:
                break
    return w


HEAD = r'''
SetInfoLevel(InfoWarning, 0);
KerRow := function(idx, ngen, rels, w)
  local F, gens, G, hom, K, iso, S;
  F := FreeGroup(ngen, "e");
  gens := GeneratorsOfGroup(F);
  rels := List(rels, r -> Product(List(r, x -> gens[AbsInt(x)]^SignInt(x)), One(F)));
  G := F / rels;
  hom := GroupHomomorphismByImages(G, Group((1,2)), GeneratorsOfGroup(G), List(w, b -> (1,2)^b));
  if hom = fail then Print("ROW ", idx, " NOHOM\n"); return; fi;
  K := Kernel(hom);
  iso := IsomorphismFpGroup(K);
  S := SimplifiedFpGroup(Range(iso));
  Print("ROW ", idx, " index=", Index(G, K), " gens=", Length(GeneratorsOfGroup(S)),
        " rels=", Length(RelatorsOfFpGroup(S)), " rellen=", Sum(List(RelatorsOfFpGroup(S), Length)),
        " R=", List(RelatorsOfFpGroup(S), LetterRepAssocWord), "\n");
end;
'''


def main():
    lt, out = sys.argv[1], sys.argv[2]
    batch = int(sys.argv[sys.argv.index('--batch') + 1]) if '--batch' in sys.argv else 50
    rows = [l.split() for l in open(lt) if l.strip()]
    fo = open(out, 'w')
    tally = {}
    for b0 in range(0, len(rows), batch):
        chunk = rows[b0:b0 + batch]
        info = {}
        fn = out + '.%d.g' % os.getpid()
        with open(fn, 'w') as fh:
            fh.write(HEAD)
            for i, p in enumerate(chunk, b0):
                code = ' '.join(p[2:])
                V, k, ne, rels, w = build(code)
                assert k == int(p[0])
                info[i] = k
                fh.write('KerRow(%d, %d, %s, %s);\n' % (i, ne, rels, w))
            fh.write('QUIT;\n')
        txt = subprocess.run(['gap', '-q', '-o', '2g', fn], stdin=subprocess.DEVNULL, capture_output=True,
                             text=True).stdout
        os.unlink(fn)
        got = {}
        txt = txt.replace('\\\n', '')
        cur = None
        for line in txt.split('\n'):
            if line.startswith('ROW '):
                cur = int(line.split()[1])
                got[cur] = line
            elif cur is not None and line.strip():
                got[cur] += ' ' + line.strip()
        for i in range(b0, b0 + len(chunk)):
            line = got.get(i, 'ROW %d MISSING' % i)
            head = line.split(' R=')[0]
            d = dict(x.split('=') for x in head.split()[2:] if '=' in x)
            k = info[i]
            R = eval(line.split(' R=')[1]) if ' R=' in line else None
            note = ''
            if d.get('index') != '2' or R is None:
                v = 'INCONCLUSIVE'
            elif len(R) == 0 and d.get('gens') == str(k - 1):
                v = 'FREE_KER'
            elif len(R) == 1 and d.get('gens') == str(k):
                ng = int(d['gens'])
                m = wh_min(R[0], ng)
                note = ' whmin=%d' % len(m)
                v = 'FREE_KER_PRIM' if len(m) == 1 else 'INCONCLUSIVE'
            else:
                v = 'INCONCLUSIVE'
            tally[v] = tally.get(v, 0) + 1
            fo.write('%d k=%d %s%s %s\n' % (i + 1, k, head.split(' ', 2)[2], note, v))
        fo.flush()
    for v in sorted(tally):
        print('# %s %d' % (v, tally[v]))


if __name__ == '__main__':
    main()
