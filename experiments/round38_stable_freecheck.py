#!/usr/bin/env python3
"""Round 38 `stable`: independent checker for the freeness certificates of round38_stable_freeproof.py.

A line reads   FREECERT k=K tree=e,e,... steps=S1;S2;... final=... code=c_0 c_1 ...
The checker does not use the prover's presentation code.  It decodes the code and traces the faces with Round 25's
`Poly` (round25_kingtv_core: faces, twisted), takes the spanning tree given in the certificate (it checks that it is
a spanning tree of the singular graph), numbers the non-tree edges 1, 2, ... in edge order (edges = pairs h < h'),
writes the untwisted face words and the twisted face words W_i, and replays the steps on the presentation < alive | x_i^2 (i in I), untwisted words, squared twisted words >
(words reduced and cyclically reduced in H_I = < alive | x_i^2, i in I >, starting with I = {}):
  E<x>=<U>   Tietze elimination: x alive, x not in I; U uses only alive generators other than x; some current
             untwisted relator contains x exactly once and becomes trivial when x is replaced by U (so it is
             x^e V with V free of x and x = V^{-e}); that relator is deleted, x dies and is replaced by U everywhere.
  H<a>:<A>   a Whitehead automorphism (A, a) of the free group on the alive generators (a in A, a^{-1} not in A)
             such that every i in I with x_i != a^{+-1} has x_i in A <=> x_i^{-1} in A (it fixes or conjugates the
             involution generators, so it induces an automorphism of H_I); applied to all relators.
  A<j>       absorb: some twisted relator is the single letter x_j^{+-1} (j alive, not in I); it is deleted and j
             joins I.
  N<j>=<W>   a new generator x_j (j not alive) and the untwisted relator x_j^{-1} W, where W is a cyclic
             rotation of a current twisted relator or of its inverse; that twisted relator is deleted and j joins I
             (Tietze: x_j = W, and W^2 = 1 becomes x_j^2 = 1).
  R<a>,<t><b>,<X>,<Y>  X Y (exact concatenation) is a cyclic rotation of the current untwisted relator U[a] or of
             its inverse; the target is U[b] (t = u, b != a) or the twisted root W[b] (t = w); X occurs in the
             target as a cyclic subword; at its first occurrence X is replaced by Y^{-1} and the result is reduced
             in H_I; a trivial result is deleted (Tietze: X = Y^{-1} in Gamma).
Accept iff every step is valid and at the end no relator remains and the alive generators are exactly I, |I| = k:
then Gamma(P) = (Z/2)^{*k}.

  python3 -B round38_stable_freecheck.py CERTFILE[.gz] ... [--negctl]
  --negctl: drop the first step of every certificate; every line must then be rejected.
"""
import gzip
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import Poly  # noqa: E402


def decode(code):
    c = [int(x) for x in code.split()]
    V = c[0]
    partner = [-1] * (4 * V)
    perm = [dict() for _ in range(4 * V)]
    for i in range(V):
        for l in range(4):
            b = 13 + (4 * i + l) * 5
            partner[4 * i + l] = 4 * c[b] + c[b + 1]
            others = [t for t in range(4) if t != l]
            for j, t in enumerate(others):
                perm[4 * i + l][t] = c[b + 2 + j]
    P = Poly(V, partner, perm)
    P.validate()
    return P


def hred(w, I):
    out = []
    for x in w:
        if abs(x) in I:
            x = abs(x)
        if out and (out[-1] == -x or (x > 0 and x in I and out[-1] == x)):
            out.pop()
        else:
            out.append(x)
    return out


def hcyc(w, I):
    w = hred(w, I)
    while len(w) >= 2 and (w[0] == -w[-1] or (w[0] in I and w[0] == w[-1])):
        w = w[1:-1]
    return w


def inv(w):
    return [-x for x in reversed(w)]


def subst(w, x, U):
    out = []
    for y in w:
        out.extend(U if y == x else inv(U) if y == -x else [y])
    return out


def parse_word(s):
    return [] if s == "1" else [int(t) for t in s.split(".")]


def check(line, negctl=False):
    head, code = line.split(" code=")
    kv = dict(t.split("=", 1) for t in head.split()[1:])
    k = int(kv["k"])
    tree = [int(t) for t in kv["tree"].split(",")] if kv["tree"] else []
    steps = kv["steps"].split(";") if kv["steps"] else []
    if negctl:
        if not steps:
            return False, "empty"
        steps = steps[1:]  # drop the first step (an elimination): the replay must fail
    P = decode(code.strip())
    V = P.V
    edges = sorted(h for h in range(4 * V) if h < P.partner[h])
    eidx = {h: i for i, h in enumerate(edges)}
    # tree check
    if len(tree) != V - 1:
        return False, "tree size"
    par = list(range(V))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for e in tree:
        h = edges[e]
        a, b = find(h // 4), find(P.partner[h] // 4)
        if a == b:
            return False, "tree has a cycle"
        par[a] = b
    gen = {}
    for e in range(len(edges)):
        if e not in tree:
            gen[e] = len(gen) + 1
    tw = P.twisted()
    if sum(tw) != k:
        return False, "k mismatch"
    U, W = [], []
    for cyc, t in zip(P.faces(), tw):
        w = []
        for (cv, si, so) in cyc:
            h = 4 * cv + so
            h2 = P.partner[h]
            e, s = (eidx[h], 1) if h < h2 else (eidx[h2], -1)
            if e in gen:
                w.append(s * gen[e])
        (W if t else U).append(w)
    I = set()
    alive = set(gen.values())
    U = [hcyc(r, I) for r in U]
    W = [hcyc(r, I) for r in W]
    for st in steps:
        tag = st[0]
        if tag == "E":
            x, Us = st[1:].split("=")
            x, Uw = int(x), parse_word(Us)
            if x not in alive or x in I:
                return False, "E: x not an alive free generator"
            if any(abs(y) == x for y in Uw) or any(abs(y) not in alive for y in Uw):
                return False, "E: bad image"
            hit = None
            for i, r in enumerate(U):
                if sum(1 for y in r if abs(y) == x) == 1 and hcyc(subst(r, x, Uw), I) == []:
                    hit = i
                    break
            if hit is None:
                return False, "E: no relator for the elimination"
            del U[hit]
            alive.discard(x)
            U = [hcyc(subst(r, x, Uw), I) for r in U]
            W = [hcyc(subst(r, x, Uw), I) for r in W]
        elif tag == "H":
            a, As = st[1:].split(":")
            a = int(a)
            A = set(int(t) for t in As.split(","))
            letters = alive | set(-i for i in alive)
            if a not in A or -a in A or not A <= letters:
                return False, "H: bad Whitehead pair"
            for i in I:
                if i != abs(a) and ((i in A) != (-i in A)):
                    return False, "H: automorphism does not preserve the involutions"
            img = {}
            for i in alive:
                if i == abs(a):
                    img[i] = [i]
                else:
                    img[i] = ([-a] if -i in A else []) + [i] + ([a] if i in A else [])
            app = lambda w: hcyc([z for y in w for z in (img[y] if y > 0 else inv(img[-y]))], I)  # noqa: E731
            U = [app(r) for r in U]
            W = [app(r) for r in W]
        elif tag == "A":
            j = int(st[1:])
            if j in I or j not in alive:
                return False, "A: bad generator"
            hit = None
            for i, w in enumerate(W):
                if len(w) == 1 and abs(w[0]) == j:
                    hit = i
                    break
            if hit is None:
                return False, "A: no single-letter twisted relator"
            del W[hit]
            I.add(j)
            U = [hcyc(r, I) for r in U]
            W = [hcyc(r, I) for r in W]
        elif tag == "N":
            j, Ws = st[1:].split("=")
            j, Ww = int(j), parse_word(Ws)
            if j in alive or j in gen.values() and False:
                return False, "N: generator exists"
            if j in alive or any(abs(y) not in alive for y in Ww):
                return False, "N: bad word"
            # Ww must be a cyclic rotation of a current twisted relator or of its inverse
            hit = None
            for i, w in enumerate(W):
                for cand in (w, inv(w)):
                    if len(cand) == len(Ww) and any(cand[t:] + cand[:t] == Ww for t in range(max(1, len(cand)))):
                        hit = i
                if hit is not None:
                    break
            if hit is None:
                return False, "N: not a twisted relator"
            del W[hit]
            alive.add(j)
            I.add(j)
            U.append(hcyc([-j] + Ww, I))
            U = [hcyc(r, I) for r in U]
            W = [hcyc(r, I) for r in W]
        elif tag == "R":
            fa, fb, Xs, Ys = st[1:].split(",")
            a, t, b = int(fa), fb[0], int(fb[1:])
            X, Y = parse_word(Xs), parse_word(Ys)
            if not (0 <= a < len(U)) or t not in "uw" or not (0 <= b < len(U if t == "u" else W)) or \
                    (t == "u" and b == a) or not X:
                return False, "R: bad indices"
            u = U[a]
            if not any(cand[i:] + cand[:i] == X + Y for cand in (u, inv(u)) for i in range(len(cand))):
                return False, "R: X Y is not a rotation of the untwisted relator or of its inverse"
            lst = U if t == "u" else W
            w = lst[b]
            nt, m = len(w), len(X)
            p = next((q for q in range(nt) if m <= nt and all(w[(q + i) % nt] == X[i] for i in range(m))), None)
            if p is None:
                return False, "R: X is not a cyclic subword of the target"
            new = hcyc(inv(Y) + [w[(p + m + i) % nt] for i in range(nt - m)], I)
            if new:
                lst[b] = new
            else:
                del lst[b]
        else:
            return False, "unknown step"
    if not U and not W and alive == I and len(I) == k:
        return True, "free"
    return False, "end state not free: I=%s alive=%s U=%s W=%s" % (sorted(I), sorted(alive), U, W)


def main():
    files = [x for x in sys.argv[1:] if not x.startswith("--")]
    neg = "--negctl" in sys.argv
    tot = ok = 0
    for fn in files:
        for line in (gzip.open(fn, "rt") if fn.endswith(".gz") else open(fn)):
            if not line.startswith("FREECERT"):
                continue
            tot += 1
            good, msg = check(line.rstrip("\n"), neg)
            ok += good
            if not good and not neg:
                print("REJECTED:", msg, "|", line[:100])
    print("%s: %d freeness certificates, %d accepted%s" % (",".join(os.path.basename(f) for f in files), tot, ok,
                                                          " (NEGATIVE CONTROL)" if neg else ""))


if __name__ == "__main__":
    main()
