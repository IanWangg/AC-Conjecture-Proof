#!/usr/bin/env python3
"""Round 39, track census: independent checker for the SLP certificates of b^10 = 1 in
    L = < a, b | R0 = a^2, R1 = (b^-1 a b a b a)^5, R2 = (a B a B a b a B a B a b a B)^2 >.

The certificate is a straight-line program of proof nodes P_k:
    'k L g r e'        P_k = g R_r^e g^-1          (g a word in a, A = a^-1, b, B = b^-1; '1' = empty word)
    'k C h j'          P_k = h P_j h^-1
    'k I j'            P_k = P_j^-1
    'k T j1 ... jm'    P_k = P_j1 ... P_jm
with lines 'MODE free|gamma', 'TARGET w', 'ROOT k'.  The checker expands P_ROOT into the product of conjugates
prod_i g_i R_{r_i}^{e_i} g_i^-1 (explicit stack, no recursion), reduces it letter by letter (free reduction in
F(a,b) for MODE free; in Gamma = <a,b | a^2> for MODE gamma) and compares the result with TARGET.
The relators are built here from their definition, not read from the file.  No code is shared with the
generator (experiments/round39_census_bderiv.py).

Usage: python3 -B experiments/round39_census_bcheck.py CERT [--negative]
  --negative : control run; the relator R1 is replaced by (b^-1 a b a b a)^4, which must make the check fail.
"""
import sys


def word(s):
    if s == '1':
        return []
    return [{'a': 1, 'A': -1, 'b': 2, 'B': -2}[c] for c in s]


def main():
    path = sys.argv[1]
    negative = '--negative' in sys.argv
    u = word('Bababa')
    v = word('aBaBabaBaBabaB')
    rel = {0: word('aa'), 1: u * (4 if negative else 5), 2: v * 2}
    nodes = {}
    mode = target = root = None
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            t = line.split()
            if t[0] == 'MODE':
                mode = t[1]
            elif t[0] == 'TARGET':
                target = word(t[1])
            elif t[0] == 'ROOT':
                root = int(t[1])
            else:
                k = int(t[0])
                assert k not in nodes
                kind = t[1]
                if kind == 'L':
                    nodes[k] = ('L', word(t[2]), int(t[3]), int(t[4]))
                    assert nodes[k][2] in (0, 1, 2) and nodes[k][3] in (1, -1)
                elif kind == 'C':
                    j = int(t[3])
                    assert j in nodes
                    nodes[k] = ('C', word(t[2]), j)
                elif kind == 'I':
                    j = int(t[2])
                    assert j in nodes
                    nodes[k] = ('I', j)
                elif kind == 'T':
                    js = [int(x) for x in t[2:]]
                    assert all(j in nodes for j in js)
                    nodes[k] = ('T', js)
                else:
                    raise ValueError(line)
    assert mode in ('free', 'gamma') and target is not None and root in nodes
    gam = mode == 'gamma'
    if gam:
        assert all(n[2] != 0 for n in nodes.values() if n[0] == 'L')

    def inverse(w):
        return [(1 if (gam and abs(x) == 1) else -x) for x in reversed(w)]

    out = []

    def push(x):
        if gam and x == -1:
            x = 1
        if out and (out[-1] == -x or (gam and x == 1 and out[-1] == 1)):
            out.pop()
        else:
            out.append(x)

    nfac = 0
    letters = 0
    # stack entries: (node id, conjugator h as tuple, inverted?)
    stack = [(root, (), False)]
    while stack:
        k, h, iv = stack.pop()
        n = nodes[k]
        if n[0] == 'L':
            g = list(h) + n[1]
            r = rel[n[2]]
            e = -n[3] if iv else n[3]
            seg = g + (r if e > 0 else inverse(r)) + inverse(g)
            for x in seg:
                push(x)
            nfac += 1
            letters += len(seg)
        elif n[0] == 'C':
            stack.append((n[2], h + tuple(n[1]), iv))
        elif n[0] == 'I':
            stack.append((n[1], h, not iv))
        else:
            js = n[1] if iv else list(reversed(n[1]))
            for j in js:
                stack.append((j, h, iv))
    ok = out == target
    print(f"{path}: mode {mode}, {len(nodes)} nodes, {nfac} factors, {letters} letters before reduction; "
          f"reduced product = TARGET: {ok}" + ("   [negative control]" if negative else ""))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
