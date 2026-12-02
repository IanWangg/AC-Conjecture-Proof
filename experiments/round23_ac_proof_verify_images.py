"""Recognize cosets of <b,X> by parsing free-product normal forms."""

import json
import sys
from functools import lru_cache
from pathlib import Path
from round23_ac_proof_verify_square import maps, normal, inverse, reachable


def tokens(w, order):
    return tuple(
        c
        for axis, k in normal(w, order)
        for c in ([k] if axis else ["a" if k > 0 else "A"] * abs(k))
    )


def graph(X, P, Q, order):
    @lru_cache(None)
    def nonempty_powers(limit):
        values = {
            tokens(t * k, order) for t in (X, inverse(X)) for k in range(1, limit + 1)
        }
        values.discard(())
        return values

    @lru_cache(None)
    def contains(w):
        z = tokens(w, order)
        # Each nonidentity power of stripped X starts and ends in the
        # a factor. In a reduced <b,X> expression the b separators survive.
        # A hyperbolic power increases cyclic syllable length by at least
        # one per copy. An elliptic finite core has order at most six.
        limit = len(z) + order
        choices = nonempty_powers(limit)
        reachable_pos = {0}
        for i in range(len(z)):
            if i not in reachable_pos:
                continue
            if isinstance(z[i], int):
                reachable_pos.add(i + 1)
                continue
            for c in choices:
                j = i + len(c)
                if z[i:j] == c and (j == len(z) or isinstance(z[j], int)):
                    reachable_pos.add(j)
        return len(z) in reachable_pos

    reps = []

    def find(w, add=False):
        for i, v in enumerate(reps):
            if contains(w + inverse(v)):
                return i
        if add:
            reps.append(w)
            return len(reps) - 1
        return -1

    for w in (X, P, Q):
        for i in range(len(w) + 1):
            find(w[:i], True)
    for w in list(reps):
        for i in range(1, order):
            find(w + "b" * i, True)
    letters = ["a", "A", *["b" * k for k in range(1, order)]]
    return [tuple(find(w + t) for w in reps) for t in letters], find(P), find(Q)


def test(X, o, order=6):
    from math import gcd

    H, p, q = graph(X, *[("AbaBB", "AAbaaBB"), ("aaBAb", "aaBBAbb")][o], order)
    A = X.count("a") - X.count("A")
    ss, dd = maps(H, True), maps(H, False)

    @lru_cache(None)
    def ok(s, j, C, mod):
        return reachable(H, p, q, s, j, C, mod, A)

    def near(actions, base):
        todo = [base]
        seen = set(todo)
        for i in todo:
            if actions[i] >= 0:
                return True
            for r in H[:2]:
                if r[i] >= 0 and r[i] not in seen:
                    todo.append(r[i])
                    seen.add(r[i])
        return False

    ss = [pair for pair in ss if near(pair[0][0], p) and near(pair[0][0], q)]
    rows = []
    for C in (1 - A, -1 - A):
        assert C % order
        out = []
        for (j, k, l, phase, c, flux, kind), jw in dd:
            if c != C % order or kind == 1:
                continue
            mod = order // gcd(order, c) if kind == 2 else 6
            for (s, _, end, ph, _, f, _), sw in ss:
                if not sw and (k < 2 or l < 2):
                    continue
                if sw and (
                    end >= 2
                    and (k >= 2 or l >= 2)
                    or end < 2
                    and (k == 1 - end or l == end)
                ):
                    continue
                if ((2 * f if phase else 0) + (-flux if ph else flux)) % order not in (
                    1,
                    order - 1,
                ):
                    continue
                if ok(s, j, C, mod):
                    out.append([sw, jw])
        rows.append(dict(charge=C, passing=sorted(out)))
    return dict(orientation=o, vertices=len(H[0]), rows=rows)


if __name__ == "__main__":
    print(
        json.dumps(
            test(
                sys.argv[2],
                int(sys.argv[1]),
                int(sys.argv[3]) if len(sys.argv) > 3 else 6,
            ),
            indent=2,
        )
    )
