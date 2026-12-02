"""Independent algebraic evaluation of the compressed exact deletion witnesses."""

import gzip, json
from collections import Counter
from itertools import permutations
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def cert(k):
    return json.loads(
        gzip.decompress(
            (root / "certificates" / f"round23_ac_proof_{k}.json.gz").read_bytes()
        )
    )


def I(w):
    return w[::-1].swapcase()


def R(w):
    z = []
    for t in w:
        if z and z[-1] == t.swapcase():
            z.pop()
        else:
            z.append(t)
    return "".join(z)


def K(a, b):
    return a + b + I(a) + I(b)


def sub(w, m):
    return R("".join(m[t] if t.islower() else I(m[t.lower()]) for t in w))


def xy(w, left):
    return sub(w, dict(a="XXyxx", b="Xyx") if left else dict(a="Xyx", b="y"))


def rewrite(w, donor, top=None):
    # Recover t_i from the height of the suffix, as opposed to the prefix.
    terms = []
    h = 0
    for t in w[::-1]:
        if t.lower() == "y":
            terms.append((-h - int(t == "Y"), t == "y"))
        h += 1 if t in "xY" else -1
    assert h == 0
    if not terms:
        return ""
    lo, hi = min(i for i, _ in terms), max(i for i, _ in terms)
    if donor == "B":
        if top is None:
            top = hi + 1
        assert hi <= top + 1
        d = {top: "v", top + 1: "w"}
        for j in range(top - 1, lo - 1, -1):
            d[j] = sub("Wvwv", dict(v=d[j + 1], w=d[j + 2]))
    else:
        d = {-3: "u", -2: "v", -1: "w"}
        for i in range(0, hi + 1):
            d[i] = sub("wvwvUV", dict(u=d[i - 3], v=d[i - 2], w=d[i - 1]))
        for i in range(-4, lo - 1, -1):
            d[i] = sub("VTwvwv", dict(v=d[i + 1], w=d[i + 2], t=d[i + 3]))
    return R("".join(d[i] if plus else I(d[i]) for i, plus in terms[::-1]))


def fox(w, which):
    x = y = 0
    c = Counter()
    for t in w[::-1]:
        dx = (t == "a") - (t == "A")
        dy = (t == "b") - (t == "B")
        if t.lower() == which:
            c[-x - max(dx, 0), -y - max(dy, 0)] += dx + dy
        x += dx
        y += dy
    return {(i + x, j + y): v for (i, j), v in c.items() if v}


_nodes = {}


def digest(row):
    # Unique identifiers are assigned after exact tuple equality.
    key = tuple(row)
    if key not in _nodes:
        _nodes[key] = len(_nodes)
    return _nodes[key]


def word(w):
    return digest(["w", w])


def mul(*r):
    return word("") if not r else r[0] if len(r) == 1 else digest(["m", *r])


def check():
    data = json.loads((root / "results/round23_ac_proof_exact.json").read_text())
    section = cert("section")
    wings = cert("wings")
    expr = []
    anti = {}

    def invert(t):
        if t in anti:
            return anti[t]
        k = digest(["i", t])
        anti.setdefault(k, t)
        return k

    def subst(w, m):
        return mul(*(m[t] if t.islower() else invert(m[t.lower()]) for t in w))

    rels = [R(t + "a" + I(t) + "B") for t in ("AbaBB", "AAbaaBB")]
    free = []
    total = []
    for t, *a in section["program"]:
        if t == "w":
            z = a[0]
            assert set(z) <= set("bB")
            v = z.count("b") - z.count("B")
            k = word(z)
        elif t == "r":
            n, g = a
            assert n in (0, 1)
            z = R(g + rels[n] + I(g))
            v = 0
            k = word(z if n == 0 else "")
        elif t == "i":
            z = I(free[a[0]])
            v = -total[a[0]]
            k = invert(expr[a[0]])
        else:
            assert t == "m"
            z = R("".join(free[i] for i in a))
            v = sum(total[i] for i in a)
            k = mul(*(expr[i] for i in a))
        free.append(z)
        total.append(v)
        expr.append(k)
    (i,) = section["ends"]
    assert free[i] == "a" and total[i] == 1
    sigma = dict(a=expr[i], b=word("b"))
    actual = []
    lens = []
    for t, *a in wings["program"]:
        if t == "w":
            k = word(a[0])
            length = len(a[0])
        elif t == "i":
            k = invert(actual[a[0]])
            length = lens[a[0]]
        else:
            k = mul(*(actual[j] for j in a))
            length = sum(lens[j] for j in a)
        actual.append(k)
        lens.append(length)
    found = []
    for j, (row, patch) in enumerate(zip(data["records"], data["mixed_corrections"])):
        side = row["left"]
        base = row["base"]
        bword = row["B_word"]
        blue = dict(zip("vw", row["B_lifts"]))
        pieces = dict(zip("vw", row["C_parts"]))
        section_words = dict(zip("uvw", row["C_sections"]))
        # Verify that the exported ordinary SLP has the indicated formula.
        cm = {t: subst(w, sigma) for t, w in section_words.items()}
        pc = {t: subst(w, cm) for t, w in pieces.items()}
        raw = mul(
            word(base),
            subst(bword, {t: word(w) for t, w in blue.items()}),
            subst(I(bword), pc),
            subst(row["C_tail"], cm),
        )
        assert mul(raw, word(patch)) == actual[wings["ends"][j]]
        # Every section word is in F'. Its B-specialization a=b vanishes.
        for t, w in section_words.items():
            assert R(w.replace("a", "b").replace("A", "B")) == "" and all(
                w.count(l) == w.count(l.upper()) for l in "ab"
            )
            assert rewrite(xy(w, side), "C") == t
        for t, w in blue.items():
            assert all(w.count(l) == w.count(l.upper()) for l in "ab")
            assert rewrite(xy(w, side), "C") == pieces[t]
        # Both appended words are in F'' before taking any deletion.
        assert all(bword.count(t) == bword.count(t.upper()) for t in "vw")
        correction = R(sub(I(bword), pieces) + row["C_tail"])
        assert all(correction.count(t) == correction.count(t.upper()) for t in "uvw")
        assert (
            not fox(patch, "a")
            and not fox(patch, "b")
            and not any(patch.count(t) - patch.count(t.upper()) for t in "ab")
        )
        tail = xy(patch, side)
        assert rewrite(tail, "B") == rewrite(tail, "C") == ""
        # Evaluate the two images. Stage selection is independent of the
        # generator's far pair and the residuals are freely reduced here.
        residual = R(
            xy(base, side) + xy(sub(bword, blue), side) + I(xy(row["B_target"], True))
        )
        assert rewrite(residual, "B") == ""
        cr = R(rewrite(xy(base, side), "C") + sub(bword, pieces) + correction)
        assert cr == rewrite(xy(row["C_target"], True), "C")
        found.append(len(correction))
    X, Y = [r["base"] for r in data["records"]]
    z = Counter(fox(X, "a"))
    for (i, j), v in fox(Y, "b").items():
        z[i, j - 1] += v
    assert {key: v for key, v in z.items() if v} == {(-2, 0): 1}
    b = "Xyx"
    B = "XXYxyXyxYY"
    C = "XXYYxyXyyxYY"
    for donor in ("B", "C"):
        l, r = [K(xy(d[donor + "_target"], True), b) for d in data["records"]]
        assert rewrite(R(l + C + I(r) + I(B)), donor) == ""
        assert rewrite(B if donor == "C" else C, donor) != ""
    mixed = []
    for x, y in [((0, 1, 3, 2), (1, 2, 0, 3)), ((0, 1, 3, 4, 2), (2, 3, 1, 0, 4))]:
        identity = tuple(range(len(x)))

        def prod(a, b):
            return tuple(a[k] for k in b)

        def invp(a):
            return tuple(a.index(k) for k in identity)

        def ev(w):
            g = identity
            maps = dict(x=x, y=y, X=invp(x), Y=invp(y))
            for c in reversed(w):
                g = prod(maps[c], g)
            return g

        vals = []
        for j, side in enumerate((True, False)):
            v = []
            for t, *a in wings["program"]:
                if t == "w":
                    g = ev(xy(a[0], side))
                elif t == "i":
                    g = invp(v[a[0]])
                else:
                    g = identity
                    for i in reversed(a):
                        g = prod(v[i], g)
                v.append(g)
            g = v[wings["ends"][j]]
            h = ev(b)
            vals.append(prod(prod(g, h), prod(invp(g), invp(h))))
        assert prod(vals[0], ev(C)) == prod(ev(B), vals[1])
        mixed.append(len(x))
    return dict(
        section_free_value=free[section["ends"][0]],
        section_B_exponent=total[section["ends"][0]],
        exact_deletions=["B", "C"],
        mixed_degrees=mixed,
        C_correction_lengths=found,
        full_Alexander_nonzero=[[-2, 0, 1]],
        literal_lengths=[lens[i] for i in wings["ends"]],
    )


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
