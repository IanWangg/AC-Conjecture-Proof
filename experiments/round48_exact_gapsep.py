#!/usr/bin/env python3
"""Round 48 exact: finite-quotient separation by GAP for candidates left UNSEP by round48_exact_permsep.

  gen  UNSEPFILE > sep.g        GAP script: for each UNSEP line (W, u, v), GQuotients(<a, b | W>, H) for H in a fixed list of
                                 simple / almost simple groups (PSL(2,q), PGL(2,q), A7, A8, PSL(3,3), PSU(3,3), M11, S7); the first
                                 epimorphism q with q(u) not conjugate in H to q(v) or q(v)^-1 is printed with the images of the
                                 generators as permutations of [1..LargestMovedPoint(H)] (H is the natural permutation group).
  parse UNSEPFILE GAPOUT CLS    PERM lines (format of experiments/round36_coord_sepcheck.py, 0-based) from the GAP output.
Run GAP as: gap -q -o 2g sep.g < /dev/null > sepg.out.   The PERM lines are then checked by round36_coord_sepcheck.py (which does not
use GAP: it re-evaluates W, u, v on the permutations, checks transitivity and compares cycle types / brute-force conjugacy).
"""
import sys, re

TARGETS = [("PSL(2,7)", "PSL(2,7)"), ("PSL(2,8)", "PSL(2,8)"), ("PSL(2,11)", "PSL(2,11)"), ("PSL(2,13)", "PSL(2,13)"),
           ("PSL(2,16)", "PSL(2,16)"), ("PSL(2,17)", "PSL(2,17)"), ("PSL(2,19)", "PSL(2,19)"), ("PSL(2,23)", "PSL(2,23)"),
           ("PSL(2,25)", "PSL(2,25)"), ("PSL(2,27)", "PSL(2,27)"), ("PSL(2,29)", "PSL(2,29)"), ("PSL(2,31)", "PSL(2,31)"),
           ("PSL(2,32)", "PSL(2,32)"), ("PSL(2,37)", "PSL(2,37)"), ("A7", "AlternatingGroup(7)"), ("A8", "AlternatingGroup(8)"),
           ("PSL(3,3)", "PSL(3,3)"), ("PSU(3,3)", "PSU(3,3)"), ("M11", "MathieuGroup(11)"), ("S7", "SymmetricGroup(7)"),
           ("PGL(2,7)", "PGL(2,7)"), ("PGL(2,9)", "PGL(2,9)"), ("PGL(2,11)", "PGL(2,11)"), ("PGL(2,13)", "PGL(2,13)"),
           ("PSL(2,41)", "PSL(2,41)"), ("PSL(2,43)", "PSL(2,43)"), ("PSL(2,47)", "PSL(2,47)"), ("PSL(2,49)", "PSL(2,49)")]


def rows(fn):
    out = []
    for ln in open(fn):
        f = ln.split()
        if f and f[0] == 'UNSEP':
            out.append((f[2], f[4], f[6]))
    return out


def gw(w):
    m = {'x': 'a', 'X': 'a^-1', 'y': 'b', 'Y': 'b^-1'}
    return '*'.join(m[c] for c in w)


def gen(fn):
    R = rows(fn)
    print('F := FreeGroup("a", "b");; a := F.1;; b := F.2;;')
    print('tn := [' + ','.join('"%s"' % n for n, _ in TARGETS) + '];;')
    print('targets := [' + ','.join(g for _, g in TARGETS) + '];;')
    for i, (W, u, v) in enumerate(R):
        print(f'W := {gw(W)};; u := {gw(u)};; v := {gw(v)};; G := F/[W];; found := false;;')
        print('for t in [1..Length(targets)] do H := targets[t];; if found then break; fi; Q := GQuotients(G, H);; for q in Q do '
              'ga := Image(q, G.1);; gb := Image(q, G.2);; U := MappedWord(u, [a, b], [ga, gb]);; V := MappedWord(v, [a, b], [ga, gb]);; '
              'if not IsConjugate(H, U, V) and not IsConjugate(H, U, V^-1) then found := true; '
              f'Print("SEPG {i} ", tn[t], " ", LargestMovedPoint(H), " ", ListPerm(ga, LargestMovedPoint(H)), " ", '
              'ListPerm(gb, LargestMovedPoint(H)), "\\n"); break; fi; od; od;')
        print(f'if not found then Print("NOSEPG {i}\\n"); fi;')
    print('QUIT;')


def parse(fn, gout, cls):
    R = rows(fn)
    txt = open(gout).read().replace('\n', ' ')
    k = 0
    for m in re.finditer(r'SEPG (\d+) (\S+) (\d+)\s*\[([^\]]*)\]\s*\[([^\]]*)\]', txt):
        i, name, n = int(m.group(1)), m.group(2), int(m.group(3))
        X = [int(z) - 1 for z in m.group(4).replace(' ', '').split(',')]
        Y = [int(z) - 1 for z in m.group(5).replace(' ', '').split(',')]
        assert len(X) == n and len(Y) == n
        W, u, v = R[i]
        print('PERM %s %s %s %s %d %s %s # %s natural action' % (cls, W, u, v, n, ','.join(map(str, X)), ','.join(map(str, Y)), name))
        k += 1
    for m in re.finditer(r'NOSEPG (\d+)', txt):
        print('# not separated:', *R[int(m.group(1))])
    print('# gapsep: %d PERM lines of %d UNSEP lines' % (k, len(R)))


if __name__ == '__main__':
    if sys.argv[1] == 'gen':
        gen(sys.argv[2])
    else:
        parse(sys.argv[2], sys.argv[3], sys.argv[4])
