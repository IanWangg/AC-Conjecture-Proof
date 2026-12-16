#!/usr/bin/env python3
"""Round 48 exact: GAP quotients for the pairs whose NEW3 words are not all separated by S_k (k <= 8).

  gen LEFTFILE MAXLEFT OUT > script.g   GAP script: for each CERT3-format line of LEFTFILE (round48_exact_homcert.py left) with at most
                                        MAXLEFT words, run GQuotients(<a, b | W>, H) over a list of groups H of degree >= 9 in their
                                        natural permutation action (degree <= 8 is covered by the exhaustive S_k search) and record every
                                        epimorphism that separates some still unseparated word v from u by cycle type (line-checkable;
                                        no conjugacy test in H is used).  Results are appended to OUT (GPAIR / GHOM / GDONE lines).
  hom GAPOUT CERT3 SEPFILE...           HOM lines (format of round48_exact_homcert.py) for the pairs all of whose remaining words are
                                        separated by GAP: the S_k homomorphisms of the SEP lines for the other NEW3 words of the pair
                                        plus the GAP homomorphisms (0-based images on 0..d-1).
Run GAP as: gap -q -o 2g script.g < /dev/null.
"""
import sys, re, gzip

TARGETS = [("PSL(2,8)", "PSL(2,8)"), ("PGL(2,9)", "PGL(2,9)"), ("PSL(2,11)", "PSL(2,11)"), ("PGL(2,11)", "PGL(2,11)"),
           ("PSL(3,3)", "PSL(3,3)"), ("PSL(2,13)", "PSL(2,13)"), ("PSL(2,16)", "PSL(2,16)"), ("PSL(2,17)", "PSL(2,17)"),
           ("PSL(2,19)", "PSL(2,19)"), ("PSL(2,23)", "PSL(2,23)"), ("PSL(2,25)", "PSL(2,25)"), ("PSL(2,27)", "PSL(2,27)"),
           ("PSL(2,29)", "PSL(2,29)"), ("PSL(2,31)", "PSL(2,31)")]


def opn(fn):
    return gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)


def gw(w):
    m = {'x': 'a', 'X': 'a^-1', 'y': 'b', 'Y': 'b^-1'}
    return '*'.join(m[c] for c in w)


def gen(fn, maxleft, out):
    R = []
    for ln in opn(fn):
        f = ln.split()
        if f and f[0] == 'CERT3':
            vs = [t[5:] for t in f if t.startswith('NEW3:')]
            if len(vs) <= maxleft:
                R.append((f[2], f[f.index('u') + 1], vs))
    print('SizeScreen([4000, 25]);;')
    print('F := FreeGroup("a", "b");; a := F.1;; b := F.2;; out := "%s";;' % out)
    print('tn := [' + ','.join('"%s"' % n for n, _ in TARGETS) + '];;')
    print('targets := [' + ','.join(g for _, g in TARGETS) + '];;')
    for i, (W, u, vs) in enumerate(R):
        print(f'AppendTo(out, "GPAIR {i} {W} {u} {",".join(vs)}\\n");')
        print(f'W := {gw(W)};; u := {gw(u)};; vs := [{", ".join(gw(v) for v in vs)}];; G := F/[W];; left := [1..Length(vs)];;')
        print('for t in [1..Length(targets)] do if Length(left) = 0 then break; fi; H := targets[t];; d := LargestMovedPoint(H);; '
              'Q := GQuotients(G, H);; for q in Q do ga := Image(q, G.1);; gb := Image(q, G.2);; '
              'cu := CycleStructurePerm(MappedWord(u, [a, b], [ga, gb]));; '
              's := Filtered(left, j -> CycleStructurePerm(MappedWord(vs[j], [a, b], [ga, gb])) <> cu);; '
              f'if Length(s) > 0 then AppendTo(out, "GHOM {i} ", tn[t], " ", d, " ", ListPerm(ga, d), " ", ListPerm(gb, d), " ", s, "\\n"); '
              'left := Difference(left, s);; fi; if Length(left) = 0 then break; fi; od; od;')
        print(f'AppendTo(out, "GDONE {i} ", Length(left), "\\n");')
    print('QUIT;')


def hom(gout, cert, seps):
    txt = open(gout).read().replace('\n', ' ')
    pairs = {int(m.group(1)): (m.group(2), m.group(3), m.group(4).split(',')) for m in re.finditer(r'GPAIR (\d+) (\S+) (\S+) (\S+)', txt)}
    done = {int(m.group(1)) for m in re.finditer(r'GDONE (\d+) 0\b', txt)}
    ghom = {}
    for m in re.finditer(r'GHOM (\d+) (\S+) (\d+)\s*\[([^\]]*)\]\s*\[([^\]]*)\]\s*\[([^\]]*)\]', txt):
        i, d = int(m.group(1)), int(m.group(3))
        X = [int(z) - 1 for z in m.group(4).replace(' ', '').split(',')]
        Y = [int(z) - 1 for z in m.group(5).replace(' ', '').split(',')]
        assert len(X) == d and len(Y) == d
        ghom.setdefault(i, []).append((d, ','.join(map(str, X)), ','.join(map(str, Y)), m.group(2)))
    want = {(pairs[i][0], pairs[i][1]): i for i in done}
    sep = {}
    for fn in seps:
        for ln in opn(fn):
            f = ln.split()
            if f and f[0] == 'SEP' and (f[2], f[4]) in want:
                k = int(f[8]); ix, iy = f.index('X'), f.index('Y')
                sep[(f[2], f[4], f[6])] = (k, ','.join(f[ix + 1:ix + 1 + k]), ','.join(f[iy + 1:iy + 1 + k]))
    n = 0
    for ln in opn(cert):
        if not (ln.startswith('CERT3') and ' CAND3' in ln):
            continue
        f = ln.split(); W, u = f[2], f[f.index('u') + 1]
        if (W, u) not in want:
            continue
        i = want[(W, u)]; left = set(pairs[i][2])
        new = [t[5:] for t in f if t.startswith('NEW3:')]
        hs = set()
        ok = True
        for v in new:
            if v in left:
                continue
            if (W, u, v) not in sep:
                ok = False
                break
            hs.add(sep[(W, u, v)])
        if not ok:
            print('# missing SEP line for', W, u)
            continue
        for k, X, Y in sorted(hs):
            print('HOM', W, u, k, X, Y)
        for d, X, Y, name in ghom.get(i, []):
            print('HOM', W, u, d, X, Y, '#', name)
        n += 1
    print('# gaphom: %d pairs completed by GAP quotients' % n)


if __name__ == '__main__':
    if sys.argv[1] == 'gen':
        gen(sys.argv[2], int(sys.argv[3]), sys.argv[4])
    else:
        hom(sys.argv[2], sys.argv[3], sys.argv[4:])
