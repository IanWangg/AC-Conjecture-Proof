#!/usr/bin/env python3
"""Round 45 (track thick): independent check of thickenability witnesses.

A witness is a list of four cyclic dart orders (at x, X, y, Y) in lineage W's dart numbering for the words
(dart 2*(offset+i) at vertex inv(w[i]), dart 2*(offset+i)+1 at vertex w[i+1]).  It certifies an orientable
thickening of the presentation complex iff (a) each order is a permutation of the darts at its vertex, (b) the
order at X (resp. Y) is the reverse of the sheet-paired order at x (resp. y), (c) the ribbon graph has total
genus 0 (report section 1, (iii); Quintanilha 2017 Prop. 2.14).

Two independent evaluations are made:
  1. lineage W's analyse_orders (experiments/thickening_rotations.py, imported unchanged);
  2. a self-contained re-implementation below (no code shared with W or with round45_thick_test.cpp).
Input lines (any of):
  PLANAR_COMPATIBLE <stage> w1 w2 <json> ...            (round45_thick_test --tsv output)
  <id> w1,w2 len .. rep r1,r2 ... witness <json>         (round45_thick_test --ckpt positives file)
  <name> <pair> minlen .. rep r1,r2 ... <json>           (round45_thick_test --orbit-stdin output)
Usage: python3 -B round45_thick_witness_check.py FILE [FILE...]
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import thickening_rotations as W   # lineage W's evaluator

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
VID = {'x': 0, 'X': 1, 'y': 2, 'Y': 3}


def own_check(words, orders):
    """Independent evaluation: returns total genus of the compatible ribbon graph or raises."""
    vertex, sheet, ends = {}, {}, []
    off = 0
    for w in words:
        n = len(w)
        for i in range(n):
            a, b = w[i], w[(i + 1) % n]
            assert INV[a] != b, 'not cyclically reduced'
            vertex[2 * (off + i)] = VID[INV[a]]
            vertex[2 * (off + i) + 1] = VID[b]
            ends.append((VID[INV[a]], VID[b]))
        for i in range(n):
            before = 2 * (off + (i - 1) % n) + 1
            after = 2 * (off + i)
            sheet[before] = after
            sheet[after] = before
        off += n
    ndarts = 2 * off
    # (a) permutations of the darts at each vertex
    for v in range(4):
        assert sorted(orders[v]) == sorted(d for d in range(ndarts) if vertex[d] == v), 'order is not a permutation of the darts at vertex %d' % v
    # (b) compatibility: order at v^1 is a rotation of the reversed sheet image of the order at v
    for v in (0, 2):
        if not orders[v]:
            continue
        exp = [sheet[d] for d in reversed(orders[v])]
        act = list(orders[v + 1])
        assert len(exp) == len(act)
        k = act.index(exp[0])
        assert act[k:] + act[:k] == exp, 'orders at %d and %d are not opposite under the sheet pairing' % (v, v + 1)
    # (c) faces of the ribbon graph: rotation sigma, edge involution d <-> d^1
    nxt = {}
    for v in range(4):
        o = orders[v]
        for j, d in enumerate(o):
            nxt[d] = o[(j + 1) % len(o)]
    seen, faces = set(), 0
    for d in range(ndarts):
        if d in seen:
            continue
        faces += 1
        a = d
        while a not in seen:
            seen.add(a)
            a = nxt[a ^ 1]
    # components of the graph on the non-empty vertices
    parent = list(range(4))

    def f(a):
        while parent[a] != a:
            a = parent[a]
        return a
    for a, b in ends:
        parent[f(a)] = f(b)
    used = [v for v in range(4) if orders[v]]
    comps = len({f(v) for v in used})
    twice = 2 * comps - len(used) + len(ends) - faces
    assert twice >= 0 and twice % 2 == 0
    return twice // 2


def parse(line):
    line = line.strip()
    if not line or line.startswith('#'):
        return None
    js = line[line.index('[['):]
    depth, end = 0, None
    for i, c in enumerate(js):
        if c == '[':
            depth += 1
        elif c == ']':
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    orders = json.loads(js[:end])
    toks = line.split()
    if toks[0] == 'PLANAR_COMPATIBLE':
        words = [toks[2], toks[3]]
    else:
        m = re.search(r' rep (\S+),(\S+) ', line)
        words = [m.group(1), m.group(2)]
    return words, orders


def main():
    n = ok = 0
    for fn in sys.argv[1:]:
        for line in open(fn):
            p = parse(line)
            if p is None or 'WITNESS_FAILED' in line:
                if p is None and 'WITNESS_FAILED' in line:
                    print('FAIL (no witness):', line.strip()[:120])
                    n += 1
                continue
            words, orders = p
            n += 1
            gw = W.analyse_orders(words, orders)['total_genus']   # lineage W's evaluator (asserts compatibility)
            go = own_check(words, orders)
            if gw == 0 and go == 0:
                ok += 1
            else:
                print('FAIL', words, 'W genus', gw, 'own genus', go)
    print('witnesses checked: %d, valid: %d, invalid: %d' % (n, ok, n - ok))
    return 0 if n == ok else 1


if __name__ == '__main__':
    sys.exit(main())
