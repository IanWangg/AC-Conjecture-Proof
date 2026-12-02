"""Coset normal forms and excursions for the projected square in Z * C6."""

import json
from collections import deque
from functools import lru_cache
from math import gcd


def normal(w, order=6):
    stack = []
    for t in w:
        if t == "a" or t == "A":
            x, k = 0, 1 if t == "a" else -1
        else:
            x, k = 1, 1 if t == "b" else -1
        if stack and stack[-1][0] == x:
            k += stack.pop()[1]
        if x:
            k %= order
        if k:
            stack.append((x, k))
    return stack


def inverse(w):
    return w[::-1].swapcase()


def cosets(P, Q):
    reps = []

    def lookup(w, add=False):
        for i, v in enumerate(reps):
            if all(x or k % 2 == 0 for x, k in normal(w + inverse(v))):
                return i
        if add:
            reps.append(w)
            return len(reps) - 1
        return -1

    for w in ("aa", P, Q):
        for end in range(len(w) + 1):
            lookup(w[:end], True)
    for w in list(reps):
        for i in range(1, 6):
            lookup(w + "b" * i, True)
    letters = ["a", "A", *["b" * k for k in range(1, 6)]]
    return [tuple(lookup(w + t) for w in reps) for t in letters], lookup(P), lookup(Q)


def maps(H, stem):
    order = len(H) - 1
    # Prepend a syllable. Domain and range are numbered independently of
    # the direct graph builder. A single B syllable may have order 2, 3, 6.
    start = (tuple(range(len(H[0]))), -1, -1, 0, 0, 0, 0)
    seen = {start: ""}
    queue = [start]
    output = [(start, "")] if stem else []
    for key in queue:
        action, first, last, phase, charge, flux, kinds = key
        for k, row in enumerate(H):
            if first >= 2 and k >= 2 or 0 <= first < 2 and k == 1 - first:
                continue
            tail = last if last >= 0 else k
            f = tuple(action[j] if j >= 0 else -1 for j in row)
            if max(f) < 0:
                continue
            b = k - 1 if k >= 2 else 0
            z = (
                f,
                k,
                tail,
                phase ^ (k < 2),
                (charge + b) % order,
                (b + (-flux if k < 2 else flux)) % order,
                kinds | (1 if k < 2 else 2),
            )
            if z in seen:
                continue
            w = ("a" if k == 0 else "A" if k == 1 else chr(48 + b)) + seen[key]
            seen[z] = w
            queue.append(z)
            if (
                stem
                and k >= 2
                or not stem
                and (
                    z[-1] == 2
                    or not (
                        k < 2
                        and tail == 1 - k
                        or k >= 2
                        and tail >= 2
                        and (k + tail - 2) % order == 0
                    )
                )
            ):
                output.append((z, w))
    return output


def reachable(H, P, Q, s, j, C, modulus, A=2):
    n = len(s)
    back = {v: k for k, v in enumerate(s) if v >= 0}
    edges = [[] for _ in range(n)]
    for i in range(n):
        for k in (0, 1):
            if H[k][i] >= 0:
                edges[i].append((H[k][i], 1 if k == 0 else -1, 0))
        v = s[i]
        seen = set()
        steps = 0
        while v >= 0 and (v, steps % modulus) not in seen:
            seen.add((v, steps % modulus))
            if v in back and steps:
                edges[i].append((back[v], 0, steps))
                edges[back[v]].append((i, 0, -steps))
            v = j[v]
            steps += 1
    start = (P, 0, 0, 0)
    target = (Q, 0, 0, (-A - C) % modulus)
    queue = deque([start])
    visited = {start}
    while queue:
        i, u, t, c = queue.popleft()
        if (i, u, t, c) == target:
            return True
        for k, v, w in edges[i]:
            z = (k, (u + v) % modulus, (t + w) % modulus, (c + u * w) % modulus)
            if z not in visited:
                visited.add(z)
                queue.append(z)
    return False


def test(o):
    H, p, q = cosets(*[("AbaBB", "AAbaaBB"), ("aaBAb", "aaBBAbb")][o])
    ss, dd = maps(H, True), maps(H, False)

    @lru_cache(None)
    def decide(s, j, C, mod):
        return reachable(H, p, q, s, j, C, mod)

    hits = []
    for C in (-1, -3):
        keep = []
        for (j, k, l, phase, c, flux, kind), jw in dd:
            if c != C % 6 or kind == 1:
                continue
            modulus = 6 // gcd(6, c) if kind == 2 else 6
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
                if ((2 * f if phase else 0) + (-flux if ph else flux)) % 6 not in (
                    1,
                    5,
                ):
                    continue
                if decide(s, j, C, modulus):
                    keep.append([sw, jw])
        hits.append(dict(charge=C, passing=sorted(keep)))
    return dict(orientation=o, vertices=len(H[0]), rows=hits)


def controls():
    left = "aabAAB"
    for y, stem, core in [("baBaB", "b", "aBa"), ("baBAB", "ba", "B"), ("B", "", "B")]:
        Q = inverse(left) + y + "a" + inverse(y) + "A"
        H, p, q = cosets("", Q)

        def read(w):
            out = list(range(len(H[0])))
            for t in w:
                row = H["aAb".index(t) if t != "B" else 6]
                out = [row[i] if i >= 0 else -1 for i in out]
            return tuple(out)

        assert reachable(H, p, q, read(stem), read(core), -1, 6)
    return 3


if __name__ == "__main__":
    print(
        json.dumps(dict(controls=controls(), orientations=[test(0), test(1)]), indent=2)
    )
