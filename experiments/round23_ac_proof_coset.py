"""Voltage-carrying Todd--Coxeter table for the common quotient of the deletions."""

import sys, json
from round23_ac_proof_lift import Programs, P, Q, conj, red


def section(prog, track=True):
    e = prog.word("")
    b = prog.word("b")

    def m(*v):
        return prog.mul(*(i for i in v if i != e)) if track else e

    def I(i):
        return prog.inv(i) if track and i != e else e

    par = []
    size = []
    pot = []
    rep = []
    edges = []

    def new(t):
        i = len(par)
        par.append(i)
        size.append(1)
        pot.append(e)
        rep.append(t)
        edges.append({})
        return i

    new("")

    def root(i):
        if i != par[i]:
            j, h = root(par[i])
            pot[i] = m(pot[i], h)
            par[i] = j
        return par[i], pot[i]

    def link(i, t, j, h):
        edges[i][t] = (j, h)
        edges[j][t.swapcase()] = (i, I(h))

    def step(v, t):
        i, h = root(v)
        res = edges[i].get(t)
        if res is None:
            return None
        j, w = res
        j, p = root(j)
        return j, m(h, w, p)

    def merge(i, j, h):
        # h represents rep[i] / rep[j].
        stack = [(i, j, h)]
        while stack:
            i, j, h = stack.pop()
            i, p = root(i)
            j, q = root(j)
            h = m(I(p), h, q)
            if i == j:
                continue
            if size[i] > size[j]:
                i, j, h = j, i, I(h)
            par[i] = j
            pot[i] = h
            size[j] += size[i]
            for t, (k, v) in edges[i].items():
                k, l = root(k)
                v = m(I(h), v, l)
                z = step(j, t)
                if z is None:
                    edges[j][t] = (k, v)
                else:
                    u, w = z
                    stack.append((k, u, m(I(v), w)))
            edges[i] = {}

    link(0, "b", 0, b)
    rels = [red(conj(g, "a") + "B") for g in (P, Q)]

    # HLT scans both ends before defining a new coset.
    def scan(i, w, W):
        lo = 0
        hi = len(w)
        j = i
        l = r = e
        while lo < hi:
            v = step(i, w[lo])
            if v is None:
                break
            i, h = v
            l = m(l, h)
            lo += 1
        while lo < hi:
            v = step(j, w[hi - 1].swapcase())
            if v is None:
                break
            j, h = v
            r = m(r, h)
            hi -= 1
        while lo + 1 < hi:
            t = w[lo]
            k = new(rep[i] + t)
            link(i, t, k, e)
            i = k
            lo += 1
        h = m(I(l), W, r)
        if lo == hi:
            merge(i, j, h)
        else:
            link(i, w[lo], j, h)

    i = 0
    while i < len(par):
        if root(i)[0] == i:
            for k, w in enumerate(rels):
                j, _ = root(i)
                h = prog.node("r", k, rep[j])
                scan(j, w, h)
            j, _ = root(i)
            for t in "abAB":
                if step(j, t) is None:
                    link(j, t, new(rep[j] + t), e)
        i += 1
        if len(par) > 3000000:
            raise ValueError("coset budget exhausted")
    assert len({root(i)[0] for i in range(len(par))}) == 1
    i, h = root(0)
    j, v = step(i, "a")
    assert i == j
    return m(h, v, I(h)), len(par)


if __name__ == "__main__":
    p = Programs()
    a, n = section(p)
    rows, ends = p.compact([a])
    print(json.dumps(dict(cosets=n, program=rows, ends=ends)))
