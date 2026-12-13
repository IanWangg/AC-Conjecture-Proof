#!/usr/bin/env python3
"""Round 29 (levels): independent Todd-Coxeter coset enumeration (HLT strategy with Holt's coincidence
routine; Handbook of Computational Group Theory, Sec. 5.1-5.2), written from scratch, no GAP.
Prints the index of the subgroup <subgens> in <x,y | rels>, or FAIL if more than MAX cosets are defined.
Usage: python3 -B experiments/round29_levels_tc.py MAX "rel1,rel2,..." "sub1,sub2,..."
  words in x, y, X = x^-1, Y = y^-1.
"""
import sys

CODE = {'x': 0, 'X': 1, 'y': 2, 'Y': 3}


def word(w):
    st = []
    for ch in w:
        g = CODE[ch]
        if st and st[-1] == g ^ 1:
            st.pop()
        else:
            st.append(g)
    return st


def enumerate_cosets(rels, subs, maxc):
    table = [[-1] * 4]
    par = [0]

    def rep(c):
        r = c
        while par[r] != r:
            r = par[r]
        while par[c] != r:
            par[c], c = r, par[c]
        return r

    def define(c, g):
        if len(table) >= maxc:
            raise OverflowError
        n = len(table)
        table.append([-1] * 4)
        par.append(n)
        table[c][g] = n
        table[n][g ^ 1] = c

    def coincidence(a, b):
        queue = []

        def merge(u, v):
            u, v = rep(u), rep(v)
            if u == v:
                return
            if u > v:
                u, v = v, u
            par[v] = u
            queue.append(v)

        merge(a, b)
        i = 0
        while i < len(queue):
            e = queue[i]
            i += 1
            for g in range(4):
                f = table[e][g]
                if f < 0:
                    continue
                if table[f][g ^ 1] == e:
                    table[f][g ^ 1] = -1
                e1, f1 = rep(e), rep(f)
                if table[e1][g] >= 0:
                    merge(f1, table[e1][g])
                elif table[f1][g ^ 1] >= 0:
                    merge(e1, table[f1][g ^ 1])
                else:
                    table[e1][g] = f1
                    table[f1][g ^ 1] = e1

    def scan_and_fill(c, w):
        f, b, i, j = c, c, 0, len(w) - 1
        while True:
            while i <= j and table[f][w[i]] >= 0:
                f = table[f][w[i]]
                i += 1
            if i > j:
                if f != c:
                    coincidence(f, c)
                return
            while j >= i and table[b][w[j] ^ 1] >= 0:
                b = table[b][w[j] ^ 1]
                j -= 1
            if j < i:
                coincidence(f, b)
                return
            if i == j:
                table[f][w[i]] = b
                table[b][w[i] ^ 1] = f
                return
            define(f, w[i])

    for s in subs:
        scan_and_fill(0, s)
    c = 0
    while c < len(table):
        if par[c] == c:
            for r in rels:
                scan_and_fill(c, r)
                if par[c] != c:
                    break
            if par[c] == c:
                for g in range(4):
                    if table[c][g] < 0:
                        define(c, g)
        c += 1
    live = [k for k in range(len(table)) if par[k] == k]
    # final consistency check of the coset table: complete, and every relator / subgroup generator closes
    for k in live:
        assert all(table[k][g] >= 0 and par[table[k][g]] == table[k][g] for g in range(4))
        for r in rels:
            t = k
            for g in r:
                t = table[t][g]
            assert t == k
    for s in subs:
        t = 0
        for g in s:
            t = table[t][g]
        assert t == 0
    return len(live), len(table)


def main():
    maxc = int(sys.argv[1])
    rels = [word(w) for w in sys.argv[2].split(',') if w]
    subs = [word(w) for w in sys.argv[3].split(',') if w]
    try:
        idx, tot = enumerate_cosets(rels, subs, maxc)
        print('index', idx, '(cosets defined: %d; table complete and all relators checked)' % tot)
    except OverflowError:
        print('FAIL (more than %d cosets)' % maxc)


if __name__ == '__main__':
    main()
