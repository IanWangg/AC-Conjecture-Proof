#!/usr/bin/env python3
"""Round 55 `stable` (research/round-55-stable.md, section 3.3): independent check of an explicit epimorphism
Gamma(P) ->> PSL(2,7) found by GAP, on the ORIGINAL presentation of Gamma(P) (not GAP's simplified one).

Inputs: a per-class GAP script of experiments/round54_stable_gq.py (it defines Gamma(P) = F / List([...], w) on the
non-tree edges of P, built by Round 48's `structure`, and the H_Sigma generators hs := List([...], w)), and the
output of a GAP run that printed "IMGS [ perm, ... ]": the images of the generators of Gamma(P) as permutations of
{1..8} in GAP's list form (ListPerm(p, 8); "[ 1 .. 8 ]" is the identity).

The check (pure Python, no GAP): (1) every relator of Gamma(P) maps to the identity (right action, as in GAP:
x^(pq) = (x^p)^q); (2) the images generate a group of order 168 (closure by breadth-first search), so the map is
onto a group of order 168 acting on 8 points; (3) the group is perfect (its commutators generate it), transitive on
the 8 points with point stabiliser of order 21; a perfect group of order 168 is non-solvable, and PSL(2,7) is the only
non-solvable group of order 168, so the image is PSL(2,7) (perfectness also excludes AGammaL(1,8), the other
transitive group of degree 8 and order 168); (4) the H_Sigma words generate a subgroup of order < 168 (so P is in
Q_{PSL(2,7)}: a certificate by Theorem D).

  python3 -I -B round55_stable_epicheck.py SCRIPT.g OUTPUT.out
"""
import ast
import re
import sys


def grab_list(text, key):
    i = text.index(key) + len(key)
    depth, j = 0, i
    while True:
        if text[j] == '[':
            depth += 1
        elif text[j] == ']':
            depth -= 1
            if depth == 0:
                return ast.literal_eval(text[i:j + 1])
        j += 1


def parse_perms(s):
    s = re.sub(r'\[\s*1\s*\.\.\s*8\s*\]', '[1,2,3,4,5,6,7,8]', s)
    return [tuple(x - 1 for x in p) for p in ast.literal_eval(s)]


def mul(p, q):          # right action: first p, then q
    return tuple(q[p[x]] for x in range(len(p)))


def inv(p):
    r = [0] * len(p)
    for x, y in enumerate(p):
        r[y] = x
    return tuple(r)


def evalw(word, imgs):
    r = tuple(range(8))
    for a in word:
        p = imgs[abs(a) - 1]
        r = mul(r, p if a > 0 else inv(p))
    return r


def closure(gens):
    e = tuple(range(8))
    seen, todo = {e}, [e]
    while todo:
        x = todo.pop()
        for g in gens:
            y = mul(x, g)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def main():
    script = open(sys.argv[1]).read()
    out = open(sys.argv[2]).read()
    rels = grab_list(script, 'G := F / List(')
    hs = grab_list(script, 'hs := List(')
    m = re.search(r'IMGS (\[.*?\])\s*\n(?=[A-Z])', out, re.S)
    imgs = parse_perms(m.group(1).replace('\n', ' '))
    e = tuple(range(8))
    bad = [i for i, r in enumerate(rels) if evalw(r, imgs) != e]
    G = closure(imgs)
    stab = [x for x in G if x[0] == 0]
    orbit = {x[0] for x in G}
    Gl = list(G)
    comm = {mul(mul(inv(x), inv(y)), mul(x, y)) for x in Gl for y in Gl}
    D = closure(list(comm))
    H = closure([evalw(w, imgs) for w in hs])
    print(f'generators {len(imgs)}, relators {len(rels)}, relators not mapped to 1: {len(bad)}')
    print(f'|<images>| = {len(G)}, orbit of 1: {len(orbit)} points, stabiliser order {len(stab)}')
    print(f'derived subgroup order {len(D)} (perfect: {len(D) == len(G)})')
    print(f'H_Sigma words: {len(hs)}, |<images of H_Sigma>| = {len(H)}')
    ok = not bad and len(G) == 168 and len(D) == 168 and len(orbit) == 8 and len(stab) == 21 and len(H) < 168
    print('ACCEPT: an epimorphism onto a perfect group of order 168 (PSL(2,7) on 8 points) with proper H_Sigma image'
          if ok else 'REJECT')


if __name__ == '__main__':
    main()
