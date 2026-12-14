#!/usr/bin/env python3
"""Round 40, track en: independent checker for the SLP certificates written by experiments/round40_en_rsproof.py.
The relators are read from the 'REL r word' lines of the certificate; node lines 'k L g r e' = g R_r^e g^-1,
'k C h j' = h P_j h^-1, 'k I j' = P_j^-1, 'k T j1 j2 ...' = P_j1 P_j2 ...; the value of ROOT must freely reduce to TARGET.
A certificate therefore proves TARGET = 1 in <a, b | R0, R1, ...>.  usage: python3 -B experiments/round40_en_bcheck.py CERT
"""
import sys

INV = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}


def red(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def word(s):
    return '' if s == '1' else s


def main():
    rels, val, target, root = {}, {}, None, None
    for ln in open(sys.argv[1]):
        t = ln.split()
        if not t or t[0].startswith('#'):
            continue
        if t[0] == 'REL':
            rels[int(t[1])] = word(t[2])
        elif t[0] == 'TARGET':
            target = word(t[1])
        elif t[0] == 'ROOT':
            root = int(t[1])
        elif t[0] == 'MODE':
            assert t[1] == 'free'
        else:
            k, kind = int(t[0]), t[1]
            assert k not in val
            if kind == 'L':
                g, r, e = word(t[2]), int(t[3]), int(t[4])
                R = rels[r] if e == 1 else inv(rels[r])
                assert e in (1, -1)
                val[k] = red(g + R + inv(g))
            elif kind == 'C':
                h = word(t[2])
                val[k] = red(h + val[int(t[3])] + inv(h))
            elif kind == 'I':
                val[k] = inv(val[int(t[2])])
            elif kind == 'T':
                val[k] = red(''.join(val[int(j)] for j in t[2:]))
            else:
                raise SystemExit('bad line ' + ln)
    ok = red(val[root]) == red(target)
    print(f'{len(rels)} relators, {len(val)} nodes; ROOT value == TARGET: {ok}')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
