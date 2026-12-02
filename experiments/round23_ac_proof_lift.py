"""Exact full-Fox wings, with independently specified middle deletion images."""

import json, sys
from itertools import product
from functools import lru_cache
from collections import Counter
from round23_ac_proof_free import P, Q
from round22_ac_proof_middle import a, b, c, red, inv, power, comm, conj, fibre
from round19_ac_proof_wirtinger_outer import height_rewrite
from round23_ac_proof_wings import expand
from pathlib import Path


def xy(w, left):
    return expand(w, a, b) if left else expand(w, b, c)


def liftxy(w, left, donor):
    """A representative in the derived subgroup of the wing for a kernel word."""
    y = conj(donor, "b") if left else "b"
    r = red(conj(donor, "a") + "B")
    m = dict(x=donor, y=y, X=inv(donor), Y=inv(y))
    z = red("".join(m[t] for t in w))
    p = z.count("a") - z.count("A")
    z = red(z + power(r, -p))
    assert all(z.count(t) == z.count(t.upper()) for t in "ab")
    return z


def lamp(i):
    return conj(power("x", i), "xy")


def brewrite(w, top=None):
    terms, h = height_rewrite(w)
    assert h == 0
    if not terms:
        return "", 0 if top is None else top
    if top is None:
        top = max(i for i, _ in terms) + 1
    tab = {top: "v", top + 1: "w"}
    for i in range(top - 1, min(i for i, _ in terms) - 1, -1):
        v, w = tab[i + 1], tab[i + 2]
        tab[i] = red(inv(w) + v + w + v)
    return red("".join(power(tab[i], s) for i, s in terms)), top


class Programs:
    def __init__(self):
        self.rows = []
        self.ids = {}

    def node(self, *r):
        if r not in self.ids:
            self.ids[r] = len(self.rows)
            self.rows.append(r)
        return self.ids[r]

    def word(self, w):
        return self.node("w", w)

    def inv(self, i):
        r = self.rows[i]
        if r[0] == "i":
            return r[1]
        return self.node("i", i)

    def mul(self, *ids):
        if not ids:
            return self.word("")
        if len(ids) == 1:
            return ids[0]
        return self.node("m", *ids)

    def sub(self, w, marks):
        return self.mul(
            *(marks[t] if t.islower() else self.inv(marks[t.lower()]) for t in w)
        )

    def compact(self, ends):
        used = set()
        todo = list(ends)
        while todo:
            i = todo.pop()
            if i in used:
                continue
            used.add(i)
            r = self.rows[i]
            if r[0] not in ("w", "r"):
                todo.extend(r[1:])
        order = sorted(used)
        pos = {i: j for j, i in enumerate(order)}
        return [
            r if r[0] in ("w", "r") else [r[0], *(pos[j] for j in r[1:])]
            for r in (self.rows[i] for i in order)
        ], [pos[i] for i in ends]


def abc(w):
    from fractions import Fraction

    f = fibre(w)
    terms, h = height_rewrite(w)
    assert not h
    return (
        *[f.count(i) - f.count(i.upper()) for i in "uvw"],
        sum(s * Fraction(1, 2) ** i for i, s in terms),
    )


def alexbase():
    from fractions import Fraction

    D = comm("a", "b")
    x = conj("B", inv(D))
    y = red(conj("bA", inv(D)) + conj("bAA", inv(D)) + "bA")
    dx = comm("a", D)
    dy = conj("b", comm("b", D))
    tx = abc(xy("Ab", 1))[:3] + abc(xy("BAAbab", 1))[3:]
    ferr = tuple(a - b for a, b in zip(tx, abc(xy(x, 1))))
    # Four translations span the rational module. Shift the window until
    # the dyadic denominator clears, choosing the shortest integral words.
    opts = []
    for k in range(-4, 5):
        shifts = [power("b", -j) for j in range(k, k + 4)]
        cols = [abc(xy(conj(t, dx), 1)) for t in shifts]
        rows = [[Fraction(c[i]) for c in cols] + [Fraction(ferr[i])] for i in range(4)]
        for i in range(4):
            j = next(j for j in range(i, 4) if rows[j][i])
            rows[i], rows[j] = rows[j], rows[i]
            v = rows[i][i]
            rows[i] = [z / v for z in rows[i]]
            for j in range(4):
                if j != i:
                    v = rows[j][i]
                    rows[j] = [a - v * b for a, b in zip(rows[j], rows[i])]
        coef = [r[-1] for r in rows]
        if all(n.denominator == 1 for n in coef):
            ww = [
                red(
                    "".join(power(conj(t, d), int(n)) for t, n in zip(shifts, coef)) + w
                )
                for w, d in [(x, dx), (y, dy)]
            ]
            opts.append((sum(map(len, ww)), ww))
    return min(opts)[1]


def prepare():
    records = []
    for left, base, bt, ct in zip(
        [True, False], alexbase(), ["BAAbab", "BAAbbb"], ["Ab", "AAbb"]
    ):
        blue = red(inv(xy(base, left)) + xy(bt, True))
        word, top = brewrite(blue)
        assert all(word.count(t) == word.count(t.upper()) for t in "vw")
        blue_lifts = [liftxy(lamp(top + j), left, P) for j in (0, 1)]
        cparts = [fibre(xy(w, left)) for w in blue_lifts]
        # C error of base * B-correction, kept in three blocks.
        ctail = fibre(red(inv(xy(base, left)) + xy(ct, True)))
        cdict = dict(zip("vw", cparts))
        cexp = Counter()
        for t in inv(word):
            p = cdict[t.lower()]
            for i in "uvw":
                cexp[i] += (1 if t.islower() else -1) * (
                    p.count(i) - p.count(i.upper())
                )
        assert all(
            cexp[i] + ctail.count(i) - ctail.count(i.upper()) == 0 for i in "uvw"
        )
        records.append(
            dict(
                left=left,
                base=base,
                B_stage=top,
                B_word=word,
                B_lifts=blue_lifts,
                C_parts=cparts,
                C_tail=ctail,
                C_sections=[liftxy(lamp(i), left, Q) for i in range(-3, 0)],
                B_target=bt,
                C_target=ct,
            )
        )
    return records


def expanded_program(records, section, five=None):
    """Compile typed instructions to an ordinary straight-line group word."""
    p = Programs()
    v = []
    r = red(conj(P, "a") + "B")
    for op, *args in section["program"]:
        if op == "r":
            k, g = args
            z = p.word(conj(g, r) if k == 0 else "")
        elif op == "w":
            z = p.word(args[0])
        elif op == "i":
            z = p.inv(v[args[0]])
        else:
            z = p.mul(*(v[i] for i in args))
        v.append(z)
    sigma = {"a": v[section["ends"][0]], "b": p.word("b")}
    ends = []
    for j, d in enumerate(records):
        f = {k: p.sub(w, sigma) for k, w in zip("uvw", d["C_sections"])}
        parts = {t: p.sub(w, f) for t, w in zip("vw", d["C_parts"])}
        blue = dict(zip("vw", map(p.word, d["B_lifts"])))
        z = p.mul(
            p.word(d["base"]),
            p.sub(d["B_word"], blue),
            p.sub(inv(d["B_word"]), parts),
            p.sub(d["C_tail"], f),
        )
        ends.append(p.mul(z, p.word(five[j])) if five else z)
    return p.compact(ends)


def mixed(records, section):
    from round23_ac_proof_wings import Mark
    from round22_ac_proof_middle import B, C

    mark = Mark((0, 1, 3, 4, 2), (2, 3, 1, 0, 4))
    ops, ends = expanded_program(records, section)
    images = []
    patches = []
    for left in (True, False):

        def ev(w):
            return mark.ev(xy(w, left))

        v = []
        for t, *args in ops:
            if t == "w":
                g = ev(args[0])
            elif t == "i":
                g = mark.iv[v[args[0]]]
            else:
                g = 0
                for i in args:
                    g = mark.m[g][v[i]]
            v.append(g)
        images.append(v[ends[0 if left else 1]])
        rp, rq = [red(conj(t, "a") + "B") for t in (P, Q)]
        gens = []
        for i, j in product("ab", repeat=2):
            z = comm(comm(i, rp), comm(j, rq))
            for t in ("", "a", "b", "A", "B"):
                gens.append(conj(t, z))
        paths = {0: ""}
        queue = [0]
        for i in queue:
            for word in gens:
                j = mark.m[i][ev(word)]
                if j not in paths:
                    paths[j] = red(paths[i] + word)
                    queue.append(j)
        patches.append(paths)

    def atom(i):
        return mark.m[mark.m[i][mark.b]][mark.m[mark.iv[i]][mark.iv[mark.b]]]

    choices = []
    for l, lw in patches[0].items():
        for r, rw in patches[1].items():
            L, R = [atom(mark.m[i][g]) for i, g in zip(images, (l, r))]
            if mark.m[L][mark.C] == mark.m[mark.B][R]:
                choices.append((len(lw) + len(rw), lw, rw))
    if not choices:
        raise ValueError("mixed correction not found")
    return list(min(choices)[1:])
