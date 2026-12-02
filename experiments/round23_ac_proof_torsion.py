"""Opposite canonical generators when the fixed wing collapses modulo a^2."""

import json
from itertools import product


def inv(w):
    return w[::-1].translate(str.maketrans("abB", "aBb"))


def red(w):
    z = []
    for c in w.replace("A", "a"):
        if z and inv(c) == z[-1]:
            z.pop()
        else:
            z.append(c)
    return "".join(z)


def canonical(w):
    i = 0
    while 2 * i + 1 < len(w) and w[i] == inv(w[-i - 1]):
        i += 1
    return w[:i], w[i : len(w) - i]


def generators(n):
    def visit(w):
        if w and w[-1] != "a" and abs(w.count("b") - w.count("B")) == 1:
            yield w
        if len(w) < n:
            for c in ("bB" if not w else "abB"):
                if w and w[-1] == inv(c):
                    continue
                yield from visit(w + c)

    yield from visit("")


def parse(target, v):
    s, d = canonical(v)
    i = 0
    tag = ""
    while i < len(target):
        if target[i] == "a":
            tag += "a"
            i += 1
            continue
        for c, core in [("b", d), ("B", inv(d))]:
            if not target.startswith(s + core, i):
                continue
            j = i + len(s)
            k = 0
            while target.startswith(core, j):
                j += len(core)
                k += 1
                if target.startswith(inv(s), j):
                    end = j + len(s)
                    if end == len(target) or target[end] == "a":
                        break
            else:
                continue
            i = end
            tag += c * k
            break
        else:
            return None
    return tag


def check(p, q):
    target = red(inv(red(p)) + red(q))
    rows = []
    for v in generators(len(target)):
        t = parse(target, v)
        if t is None:
            continue
        assert t.count("a") % 2 == 0 and t.count("b") == t.count("B")
        assert red("".join({"a": "a", "b": v, "B": inv(v)}[c] for c in t)) == target
        rows.append([v, t])
    return dict(target=target, projected_words=rows)


def main():
    ans = [check("AbaBB", "AAbaaBB"), check("aaBAb", "aaBBAbb")]
    for v, t in [
        ("bab", "baBa"),
        ("baBAb".replace("A", "a"), "babaB".replace("a", "a")),
    ]:
        if red(v) != v:
            continue
        w = red("".join({"a": "a", "b": v, "B": inv(v)}[c] for c in t))
        assert parse(w, v) == t
    return ans


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
