#!/usr/bin/env python3
"""Round 38 `stable`: proofs that the orbifold group Gamma(P) is (Z/2)^{*k} (research/round-38-stable.md, section 1).

Gamma(P) = < non-tree edges | untwisted face words u_j, squared twisted face words W_i^2 >  (round-35-stable
Lemma 1.1; k = tw(P)).  By Theorem 1.3' of round-36-orbifold, Gamma(P) = (Z/2)^{*k} iff P meets the cover
criterion (for P in the class of a balanced presentation of the trivial group: the presentation is stably AC-trivial).

The prover keeps a presentation  < alive generators | x_i^2 (i in I), u_j = 1, W_i^2 = 1 >  of Gamma, starting with
I = {} and the face words, and applies only moves that give an isomorphic group:
  E x=U   (Tietze) an untwisted relator u, reduced in H_I = < alive | x_i^2, i in I >, contains the generator x (x not
          in I) exactly once, u ~ x^e V with V free of x; then x = V^{-e} =: U.  Substitute, delete u and x.
  H a:A   a Whitehead automorphism (A, a) of the free group on the alive generators (a in A, a^{-1} not in A) such that
          every involution generator x_i != a^{+-1} has x_i in A <=> x_i^{-1} in A; then x_i is fixed or conjugated, so
          (A, a) induces an automorphism of H_I (its inverse (A - a + a^{-1}, a^{-1}) satisfies the same condition);
          apply it to all relators (reduced and cyclically reduced in H_I).
  A j     (absorb) a twisted relator W is the single letter x_j^{+-1}, j not in I: delete W, add j to I (the relator
          W^2 = x_j^2 is now the involution relation of x_j).
  N j=W   (Tietze, fallback) a new generator x_j with the untwisted relator x_j^{-1} W, where W is (a rotation of) a
          twisted relator; the twisted relator W^2 is replaced by x_j^2, so j joins I.
  R a,tb,X,Y  (Tietze, relator shortening; added after the first cap-5 run) X Y is a cyclic rotation of the untwisted
          relator U[a] or of its inverse, |X| > |Y|; in the first cyclic occurrence of X in the relator t b (t = u:
          U[b], b != a; t = w: the twisted root W[b]) X is replaced by Y^{-1} (X = Y^{-1} in Gamma; for a root W the
          relator W^2 changes by two such substitutions).  A relator that becomes trivial is deleted.
End state: no relator left and every alive generator in I, |I| = k: then Gamma = (Z/2)^{*k}, **FREE (proved)**.
Strategy: eliminate, absorb and shorten (R) greedily; then Whitehead moves that shorten the total length (with a small plateau
search), or that shorten one chosen relator until it can be eliminated or absorbed (depth-first over the choice).
Failure (UNPROVED / TIMEOUT) proves nothing.

Certificates (--cert): "FREECERT k=K tree=... steps=S1;S2;... code=..." re-checked by round38_stable_freecheck.py.

  python3 -B round38_stable_freeproof.py LTFILE [--cert OUT] [--tw K] [--budget SECONDS] [--codes LTFILE] [--quiet]
"""
import argparse
import itertools
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round34_stable_twist import decode, faces  # noqa: E402

DEADLINE = [None]


class Timeout(Exception):
    pass


def tick():
    if DEADLINE[0] is not None and time.time() > DEADLINE[0]:
        raise Timeout()


def inverse(w):
    return [-x for x in reversed(w)]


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


def presentation(code):
    """Gamma(P) from the slot code: generators = non-tree edges (BFS tree from vertex 0), numbered 1.. in edge order."""
    V, partner, perm = decode(code)
    edges = [h for h in range(4 * V) if h < partner[h]]
    eidx = {h: i for i, h in enumerate(edges)}
    par = {0: None}
    tree = set()
    q = [0]
    while q:
        v = q.pop(0)
        for s in range(4):
            h = 4 * v + s
            u = partner[h] // 4
            if u not in par:
                par[u] = v
                tree.add(eidx[min(h, partner[h])])
                q.append(u)
    gen = {}
    for e in range(len(edges)):
        if e not in tree:
            gen[e] = len(gen) + 1
    unt, tw = [], []
    for cyc, t in faces(V, partner, perm):
        w = []
        for (cv, ci, co) in cyc:
            h = 4 * cv + co
            h2 = partner[h]
            e, s = (eidx[h], 1) if h < h2 else (eidx[h2], -1)
            if e in gen:
                w.append(s * gen[e])
        (tw if t else unt).append(w)
    return len(gen), unt, tw, sorted(tree)


def wstr(w):
    return ".".join(str(x) for x in w) if w else "1"


class State:
    def __init__(self, alive, U, W, I, log):
        self.alive, self.U, self.W, self.I, self.log = set(alive), [list(u) for u in U], [list(w) for w in W], \
            set(I), list(log)

    def copy(self):
        return State(self.alive, self.U, self.W, self.I, self.log)

    def length(self):
        return sum(len(u) for u in self.U) + sum(len(w) for w in self.W)

    def normalise(self):
        self.U = [hcyc(u, self.I) for u in self.U]
        self.W = [hcyc(w, self.I) for w in self.W]

    def subst(self, x, img):
        def s(w):
            out = []
            for y in w:
                out.extend(img if y == x else inverse(img) if y == -x else [y])
            return out
        self.U = [s(u) for u in self.U]
        self.W = [s(w) for w in self.W]
        self.normalise()

    def simple_moves(self):
        """eliminations (shortest relator first) and absorptions until none applies."""
        while True:
            tick()
            best = None
            for ri, u in enumerate(self.U):
                for x in set(abs(y) for y in u):
                    if x in self.I:
                        continue
                    occ = [i for i, y in enumerate(u) if abs(y) == x]
                    if len(occ) == 1 and (best is None or len(u) < best[0]):
                        best = (len(u), ri, x, occ[0])
            if best is not None:
                _, ri, x, pos = best
                u = self.U[ri]
                rot = u[pos:] + u[:pos]
                e = 1 if rot[0] > 0 else -1
                img = inverse(rot[1:]) if e == 1 else list(rot[1:])
                del self.U[ri]
                self.alive.discard(x)
                self.log.append("E%d=%s" % (x, wstr(img)))
                self.subst(x, img)
                continue
            hit = None
            for wi, w in enumerate(self.W):
                if len(w) == 1 and abs(w[0]) not in self.I:
                    hit = wi
                    break
            if hit is not None:
                j = abs(self.W[hit][0])
                del self.W[hit]
                self.I.add(j)
                self.log.append("A%d" % j)
                self.normalise()
                continue
            if self.shorten():
                continue
            return

    def shorten(self):
        """R: an untwisted relator u, a rotation of u^{+-1} split as X Y with |X| > |Y|, and a relator (untwisted,
        not u itself, or twisted root) containing X as a cyclic subword (first occurrence): replace X by Y^{-1}
        (Tietze: X = Y^{-1} in Gamma).  Applies the largest gain 2|X| - |u|; returns True if a move was made."""
        if not self.U:
            return False
        enc = lambda w: "".join(chr(300 + y) for y in w)  # noqa: E731
        targets = [('u', b, w) for b, w in enumerate(self.U)] + [('w', b, w) for b, w in enumerate(self.W)]
        tenc = [(t, b, len(w), enc(w + w)) for t, b, w in targets if w]
        best = None
        for a, u in enumerate(self.U):
            n = len(u)
            if n < 2:
                continue
            found = False
            for m in range(n, n // 2, -1):
                if best is not None and 2 * m - n <= best[0]:
                    break
                for s in (u, inverse(u)):
                    for rot in range(n):
                        r = s[rot:] + s[:rot]
                        xs = enc(r[:m])
                        for t, b, nt, dd in tenc:
                            if (t == 'u' and b == a) or nt < m:
                                continue
                            p = dd[:nt + m - 1].find(xs)
                            if p >= 0:
                                best = (2 * m - n, a, r[:m], r[m:], t, b)
                                found = True
                                break
                        if found:
                            break
                    if found:
                        break
                if found:
                    break
        if best is None:
            return False
        tick()
        _, a, X, Y, t, b = best
        lst = self.U if t == 'u' else self.W
        w = lst[b]
        nt, m = len(w), len(X)
        dd = enc(w + w)[:nt + m - 1]
        p = dd.find(enc(X))
        new = hcyc(inverse(Y) + [w[(p + m + i) % nt] for i in range(nt - m)], self.I)
        self.log.append("R%d,%s%d,%s,%s" % (a, t, b, wstr(X), wstr(Y)))
        if new:
            lst[b] = new
        else:
            del lst[b]
        return True

    def done(self):
        return not self.U and not self.W and self.alive == self.I


_AUT = {}


def autos(alive, I):
    key = (tuple(sorted(alive)), tuple(sorted(I)))
    if key in _AUT:
        return _AUT[key]
    gens = sorted(alive)
    letters = gens + [-x for x in gens]
    out = []
    for a in letters:
        others = [x for x in letters if x not in (a, -a)]
        for bits in itertools.product((0, 1), repeat=len(others)):
            A = {a} | {x for x, b in zip(others, bits) if b}
            if A == {a}:
                continue
            if any(i != abs(a) and ((i in A) != (-i in A)) for i in I):
                continue
            img = {}
            for i in gens:
                if i == abs(a):
                    img[i] = [i]
                else:
                    img[i] = ([-a] if -i in A else []) + [i] + ([a] if i in A else [])
            out.append(("H%d:%s" % (a, ",".join(str(x) for x in sorted(A))), img))
    if len(_AUT) > 64:
        _AUT.clear()
    _AUT[key] = out
    return out


def apply(img, w, I):
    out = []
    for y in w:
        out.extend(img[y] if y > 0 else inverse(img[-y]))
    return hcyc(out, I)


def apply_state(st, name, img):
    st.U = [apply(img, u, st.I) for u in st.U]
    st.W = [apply(img, w, st.I) for w in st.W]
    st.log.append(name)


def reduce_total(st, plateau=300):
    """greedy on the total length, with a breadth-first plateau search; returns True if the length decreased."""
    auts = autos(st.alive, st.I)
    L = st.length()
    best = None
    for name, img in auts:
        tick()
        nl = sum(len(apply(img, u, st.I)) for u in st.U) + sum(len(apply(img, w, st.I)) for w in st.W)
        if nl < L and (best is None or nl < best[0]):
            best = (nl, name, img)
    if best is not None:
        apply_state(st, best[1], best[2])
        return True
    start = (tuple(map(tuple, st.U)), tuple(map(tuple, st.W)))
    seen = {start: None}
    frontier = [start]
    while frontier and len(seen) < plateau:
        nxt = []
        for s in frontier:
            tick()
            for name, img in auts:
                U2 = tuple(tuple(apply(img, list(u), st.I)) for u in s[0])
                W2 = tuple(tuple(apply(img, list(w), st.I)) for w in s[1])
                nl = sum(map(len, U2)) + sum(map(len, W2))
                if nl < L or (nl == L and (U2, W2) not in seen):
                    seen[(U2, W2)] = (s, name, img)
                    if nl < L:
                        path = []
                        cur = (U2, W2)
                        while seen[cur] is not None:
                            prev, nm, im = seen[cur]
                            path.append((nm, im))
                            cur = prev
                        for nm, im in reversed(path):
                            apply_state(st, nm, im)
                        return True
                    nxt.append((U2, W2))
        frontier = nxt
    return False


def reduce_one(st, which, idx, plateau=200):
    """shorten one relator (which = 'U' or 'W', index idx) as far as possible; moves act on all relators."""
    auts = autos(st.alive, st.I)
    while True:
        tick()
        cur = (st.U if which == 'U' else st.W)[idx]
        L = len(cur)
        if L <= 1:
            return
        best = None
        for name, img in auts:
            nl = len(apply(img, cur, st.I))
            if nl < L and (best is None or nl < best[0]):
                best = (nl, name, img)
        if best is not None:
            apply_state(st, best[1], best[2])
            continue
        start = tuple(cur)
        seen = {start: None}
        frontier = [start]
        found = None
        while frontier and len(seen) < plateau and found is None:
            nxt = []
            for s in frontier:
                tick()
                for name, img in auts:
                    w2 = tuple(apply(img, list(s), st.I))
                    if len(w2) < L:
                        found = (s, name, img)
                        break
                    if len(w2) == L and w2 not in seen:
                        seen[w2] = (s, name, img)
                        nxt.append(w2)
                if found:
                    break
            frontier = nxt
        if found is None:
            return
        s, nm, im = found
        path = [(nm, im)]
        while seen[s] is not None:
            prev, n2, i2 = seen[s]
            path.append((n2, i2))
            s = prev
        for n2, i2 in reversed(path):
            apply_state(st, n2, i2)


def search(st, depth=0):
    st.simple_moves()
    if st.done():
        return st
    # 1. total-length descent
    s1 = st.copy()
    while reduce_total(s1):
        s1.simple_moves()
        if s1.done():
            return s1
    # 2. single-relator reductions, depth first
    rel = [('U', i, len(u)) for i, u in enumerate(st.U)] + [('W', i, len(w)) for i, w in enumerate(st.W)]
    for which, idx, _ in sorted(rel, key=lambda t: (t[2], t[0])):
        s2 = st.copy()
        nU, nW, na = len(s2.U), len(s2.W), len(s2.alive)
        reduce_one(s2, which, idx)
        s2.simple_moves()
        if (len(s2.U), len(s2.W), len(s2.alive)) != (nU, nW, na):  # progress: something eliminated or absorbed
            r = search(s2, depth + 1)
            if r is not None:
                return r
    return None


def introduce_roots(st):
    """N-steps: for every twisted relator W, a new generator j with j = W (Tietze), j an involution (W^2 = j^2)."""
    s = st.copy()
    nxt = max(s.alive | {0}) + 1
    for w in s.W:
        j = nxt
        nxt += 1
        s.log.append("N%d=%s" % (j, wstr(w)))
        s.U.append(hcyc([-j] + list(w), s.I | {j}))
        s.alive.add(j)
        s.I.add(j)
    s.W = []
    s.normalise()
    return s


def prove(code, budget=None):
    g, unt, tw, tree = presentation(code)
    k = len(tw)
    if k == 0:
        return "UNTWISTED", 0, None, tree
    DEADLINE[0] = None if budget is None else time.time() + budget
    try:
        st = State(range(1, g + 1), unt, tw, set(), [])
        st.normalise()
        r = search(st)
        if r is None:
            st.simple_moves()
            r = search(introduce_roots(st))
    except Timeout:
        return "TIMEOUT", k, None, tree
    finally:
        DEADLINE[0] = None
    if r is None:
        return "UNPROVED", k, None, tree
    assert len(r.I) == k, (len(r.I), k)
    return "FREE", k, r, tree


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("--cert", default=None)
    ap.add_argument("--tw", type=int, default=None)
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--budget", type=float, default=None, help="seconds per class (TIMEOUT verdict)")
    ap.add_argument("--codes", default=None, help="only the classes listed in this lt file")
    a = ap.parse_args()
    only = None
    if a.codes:
        only = set(" ".join(ln.split()[2:]) for ln in open(a.codes) if len(ln.split()) > 3)
    cf = open(a.cert, "w") if a.cert else None
    from collections import Counter
    cnt = Counter()
    for ln in open(a.inp):
        p = ln.split()
        if len(p) < 4:
            continue
        tw, V, code = int(p[0]), int(p[1]), " ".join(p[2:])
        if a.tw is not None and tw != a.tw:
            continue
        if only is not None and code not in only:
            continue
        verdict, k, st, tree = prove(code, a.budget)
        assert k == tw, (k, tw)
        cnt[(tw, verdict)] += 1
        if not a.quiet:
            print("%d %d %s steps=%d" % (tw, V, verdict, len(st.log) if st else -1))
            sys.stdout.flush()
        if cf and verdict == "FREE":
            cf.write("FREECERT k=%d tree=%s steps=%s code=%s\n" % (k, ",".join(str(e) for e in tree), ";".join(st.log),
                                                                  code))
    print("summary:", ", ".join("tw=%d %s: %d" % (t, v, c) for (t, v), c in sorted(cnt.items())))
    if cf:
        cf.close()


if __name__ == "__main__":
    main()
