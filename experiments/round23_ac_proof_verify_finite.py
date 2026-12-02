"""Direct path matrices for all Magnus coefficients and literal point actions."""

import json, gzip
from itertools import product, permutations
from pathlib import Path
from round23_ac_proof_verify_exact import I, R, K, xy, rewrite, fox

root = Path(__file__).resolve().parents[1]


def evaluate(w, marks, unit, mul):
    value = unit
    for c in reversed(w):
        value = mul(marks[c], value)
    return value


class Paths:
    def __init__(self, d):
        self.d = d
        self.n = d + 1
        patterns = list(product("uvw", repeat=d))
        self.one = [
            [(1 << len(patterns)) - 1 if i == j else 0 for j in range(d + 1)]
            for i in range(d + 1)
        ]
        self.marks = {}
        for t in "uvw":
            g = [r[:] for r in self.one]
            for i in range(d):
                g[i][i + 1] = sum(1 << k for k, m in enumerate(patterns) if m[i] == t)
            self.marks[t] = g
            self.marks[t.upper()] = self.inv(g)

    def mul(self, a, b):
        z = [r[:] for r in self.one]
        for i in range(self.n):
            for j in range(i + 1, self.n):
                v = a[i][j] ^ b[i][j]
                for k in range(i + 1, j):
                    v ^= a[i][k] & b[k][j]
                z[i][j] = v
        return z

    def inv(self, a):
        z = [r[:] for r in self.one]
        for i in range(self.d, -1, -1):
            for j in range(i + 1, self.n):
                v = a[i][j]
                for k in range(i + 1, j):
                    v ^= a[i][k] & z[k][j]
                z[i][j] = v
        return z

    def ev(self, w):
        return evaluate(w, self.marks, self.one, self.mul)


class Perm:
    def __init__(self, x, y):
        self.one = tuple(range(len(x)))
        self.marks = dict(x=x, y=y, X=self.inv(x), Y=self.inv(y))

    def mul(self, p, q):
        return tuple(p[i] for i in q)

    def inv(self, p):
        q = [0] * len(p)
        for i, j in enumerate(p):
            q[j] = i
        return tuple(q)

    def ev(self, w):
        return evaluate(w, self.marks, self.one, self.mul)


def program(ops, word, G, ev):
    v = []
    atom = K(word, "Xyx")
    for action, *a in ops:
        if action == "D":
            g = ev("XYx" * a[0] + atom + "Xyx" * a[0])
        elif action == "I":
            g = G.inv(v[a[0]])
        elif action == "M":
            g = G.mul(v[a[0]], v[a[1]])
        elif action == "K":
            i, j = a
            g = G.mul(G.mul(v[i], v[j]), G.mul(G.inv(v[i]), G.inv(v[j])))
        else:
            raise ValueError(action)
        v.append(g)
    return v[-1]


B = "XXYxyXyxYY"
C = "XXYYxyXyyxYY"


def check():
    docs = json.loads((root / "results/round23_ac_proof_finite.json").read_text())
    lamps = json.loads((root / "results/round22_ac_proof_periodic.json").read_text())[
        "t"
    ]
    x = tuple(5 * ((j - 1) % 18) + k for j in range(18) for k in range(5))
    y = tuple(5 * ((j + 1) % 18) + lamps[j][k] for j in range(18) for k in range(5))
    finite = [
        Perm(x, y),
        Perm((0, 1, 3, 2), (1, 2, 0, 3)),
        Perm((0, 1, 3, 4, 2), (2, 3, 1, 0, 4)),
    ]
    assert finite[0].ev(B) == finite[0].one and finite[0].ev(C) != finite[0].one
    paths = Paths(6)
    ans = []
    from collections import Counter

    reps = []
    counts = []
    for n in (3, 4, 5):
        ps = list(permutations(range(n)))
        seen = set()
        count = 0
        for a, b in product(ps, repeat=2):
            if (a, b) in seen:
                continue
            p = Perm(a, b)
            orb = {tuple(p.mul(p.mul(h, z), p.inv(h)) for z in (a, b)) for h in ps}
            seen.update(orb)
            if p.ev(B) == p.one and p.ev(C) != p.one:
                reps.append(p)
                count += len(orb)
        counts.append(count)
    for d in docs:
        ops = json.loads(
            gzip.decompress((root / "certificates" / d["certificate"]).read_bytes())
        )
        s, x, y = d["row"]
        words = xy(x, 1), xy(y, 0)
        acc = Counter(fox(x, "a"))
        for (i, j), c in fox(y, "b").items():
            acc[i, j - 1] += c
        assert {k: v for k, v in acc.items() if v} == {(-2, 0): s}
        for g in finite + reps:
            l, r = [program(ops, w, g, g.ev) for w in words]
            assert g.mul(l, g.ev(C)) == g.mul(g.ev(B), r)
        from functools import lru_cache

        @lru_cache(None)
        def ev(w):
            return paths.ev(rewrite(w, "C"))

        l, r = [program(ops, w, paths, ev) for w in words]
        assert l == paths.mul(ev(B), r)
        # Check the lower-degree outer coordinates using separate coefficient
        # extraction in the free fibre, retaining signed inverses mod 3.
        w = rewrite(R(I(words[0]) + words[1]), "C")
        (q, bits), qt = d["coordinate"]
        comm = [K(i, j) for i, j in [("u", "v"), ("u", "w"), ("v", "w")]]
        basis = json.loads(
            (root / "results/round21_ac_proof_wirtinger_even.json").read_text()
        )["weight_three_words"]
        odd = json.loads(
            (root / "results/round20_ac_proof_wirtinger_small_powers.json").read_text()
        )["third_power_conditions"]
        assert (
            q in ([1, 0, 1], [1, 1, 1]) and sum(bits[i] for i in (2, 3, 5, 6)) % 2 == 0
        )
        assert all(
            qt not in v
            for v in odd[
                "rejected_second_degree_commutator_coordinates_by_alpha_over_3"
            ].values()
        )
        for prime, n, rep in [
            (2, 3, "Uvw" + "".join(t * k for t, k in zip(comm + basis, q + bits))),
            (3, 2, "uuvw" + "".join(t * k for t, k in zip(comm, qt))),
        ]:
            for k in range(1, n + 1):
                for pattern in product("uvw", repeat=k):
                    v = [1] + [0] * k
                    for t in I(w) + rep:
                        for j in (range(k, 0, -1) if t.islower() else range(1, k + 1)):
                            if pattern[j - 1] == t.lower():
                                v[j] = (
                                    v[j] + (1 if t.islower() else -1) * v[j - 1]
                                ) % prime
                    assert v[k] == 0
        ans.append(
            dict(
                nodes=len(ops),
                B_periodic_points=90,
                C_degree=6,
                small_B_labelled=counts,
                mixed=[4, 5],
            )
        )
    return ans


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
