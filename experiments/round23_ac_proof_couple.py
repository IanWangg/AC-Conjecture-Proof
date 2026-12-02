"""Construct a common correction as a straight-line program in translated atoms."""

import json, sys
from pathlib import Path
from itertools import product, combinations
from functools import lru_cache
from round23_ac_proof_wings import *
from round19_ac_proof_wirtinger_outer import setup, height_rewrite
from round22_ac_proof_middle import fibre

ROOT = Path(__file__).resolve().parents[1] / "results"


class Series:
    def __init__(self, d):
        self.d = d
        self.zero = (0,) * d
        self.gen = {}
        for i, t in enumerate("uvw"):
            self.gen[t] = (1 << i,) + (0,) * (d - 1)
            self.gen[t.upper()] = self.inv(self.gen[t])

    def mul(self, x, y):
        z = [a ^ b for a, b in zip(x, y)]
        for k, layer in enumerate(x[:-1], 1):
            while layer:
                bit = layer & -layer
                layer -= bit
                i = bit.bit_length() - 1
                for j in range(1, self.d - k + 1):
                    z[k + j - 1] ^= y[j - 1] << (i * 3**j)
        return tuple(z)

    def inv(self, x):
        z = self.zero
        for _ in range((1 << self.d.bit_length()) - 1):
            z = self.mul(z, x)
        return z

    def ev(self, w, gen=None):
        if gen is None:
            gen = self.gen
        z = self.zero
        for t in w:
            z = self.mul(z, gen[t])
        return z


def shifts(G, words, n):
    m = dict(G.gen)
    psi = setup()[0]
    for _ in range(n):
        yield tuple(G.ev(w, m) for w in words)
        m = {t: G.ev(w, m) for t, w in zip("uvw", psi)}
        m.update({t.upper(): G.inv(m[t]) for t in "uvw"})


class Blocks:
    def __init__(self):
        mark = Mark(range(5), range(5))
        self.m = mark.m
        self.iv = mark.iv
        ps = list(permutations(range(5)))
        self.t = [
            ps.index(tuple(p))
            for p in json.loads((ROOT / "round22_ac_proof_periodic.json").read_text())[
                "t"
            ]
        ]
        self.extra = []
        for n in (3, 4, 5):
            # Simultaneous conjugacy orbits suffice for all labelled
            # donor-killing assignments. Include the mixed five-point mark.
            from round22_ac_proof_middle import B, C

            choices = [
                i for i, p in enumerate(ps) if tuple(p[n:]) == tuple(range(n, 5))
            ]
            seen = set()
            for x, y in product(choices, repeat=2):
                if (x, y) in seen:
                    continue

                def ev(w):
                    z = 0
                    m = dict(x=x, y=y, X=self.iv[x], Y=self.iv[y])
                    for t in w:
                        z = self.m[z][m[t]]
                    return z

                if ev(B) or not ev(C):
                    continue
                self.extra.append(dict(x=x, y=y, X=self.iv[x], Y=self.iv[y]))
                for h in choices:
                    seen.add(tuple(self.m[h][self.m[z][self.iv[h]]] for z in (x, y)))
        x = ps.index((0, 1, 3, 4, 2))
        y = ps.index((2, 3, 1, 0, 4))
        self.extra.append(dict(x=x, y=y, X=self.iv[x], Y=self.iv[y]))
        self.zero = (0,) * (18 + len(self.extra))

    def mul(self, x, y):
        return tuple(self.m[i][j] for i, j in zip(x, y))

    def inv(self, x):
        return tuple(self.iv[i] for i in x)

    def ev(self, w):
        terms, h = height_rewrite(w)
        assert h == 0
        v = (0,) * 18
        for i, e in terms:
            g = tuple(self.t[(i + j) % 18] for j in range(18))
            v = self.mul(v, g if e == 1 else self.inv(g))
        for mark in self.extra:
            q = 0
            for t in w:
                q = self.m[q][mark[t]]
            v += (q,)
        return v


def solve(row, d, hard=False):
    s, x, y = row
    X, Z = expand(x, a, b), expand(y, b, c)
    words = [comm(w, b) for w in (X, Z)]
    G = Series(d)
    F = Blocks()
    gmul, ginv = G.mul, G.inv

    def bracket(x, y):
        return gmul(gmul(x, y), gmul(ginv(x), ginv(y)))

    def pair(u, v, op):
        return tuple(op(a, b) for a, b in zip(u, v))

    slp = []
    data = []

    def add(op, val):
        slp.append(op)
        data.append(val)
        return len(data) - 1

    def atom(i, v):
        return add(["D", i], v)

    def op(action, i, j):
        return add(
            [action, i, j], pair(data[i], data[j], bracket if action == "K" else gmul)
        )

    atoms = [atom(i, v) for i, v in enumerate(shifts(G, [fibre(w) for w in words], 9))]
    current = atoms[0] if s == 1 else add(["I", 0], tuple(map(ginv, data[0])))
    target = G.ev(fibre(B))
    prev = atoms
    ranks = []
    if hard:
        # Sift on the first unequal coefficient. After the diagonal is
        # reached, sift the second component. Each pivot is an actual word.
        piv = {}
        basis = []

        def key(v):
            l, r = v
            for side, layers in enumerate(([a ^ b for a, b in zip(l, r)], r)):
                for level, bits in enumerate(layers):
                    if bits:
                        return side, level, (bits & -bits).bit_length() - 1

        def inverse(i):
            return add(["I", i], tuple(map(ginv, data[i])))

        def sift(i):
            while (k := key(data[i])) in piv:
                i = op("M", piv[k], i)
            if k is not None:
                piv[k] = inverse(i)
                basis.append(i)

        def attempt():
            nonlocal current
            # Remove successful pivots from target by left-dividing; keep
            # the right component as part of the ambient diagonal coset.
            u, v = ginv(data[current][0]), data[current][1]
            t = gmul(gmul(u, target), v)
            z = t, G.zero
            path = []
            while (k := key(z)) is not None and not k[0]:
                if k not in piv:
                    return False
                h = piv[k]
                path.append(h)
                z = pair(data[h], z, gmul)
            for h in path:
                current = op("M", current, inverse(h))
            return True

        for i, j in combinations(atoms, 2):
            sift(op("K", i, j))
        for ix, i in enumerate(basis):
            if attempt():
                break
            for j in atoms:
                sift(op("K", i, j))
            sift(op("M", i, i))
            if ix > 600:
                break
        if not attempt():
            return dict(fail_sift=True, pivots=len(piv))
    for weight in ([] if hard else range(1, d + 1)):

        def residual():
            l, r = data[current]
            return gmul(gmul(ginv(l), target), r)

        if weight >= 2:
            piv = {}
            span = {}
            new = []
            for i, j in product(prev, atoms):
                v = pair(data[i], data[j], bracket)
                l, r = v
                k = l[weight - 1] | (r[weight - 1] << (3**weight))
                while k.bit_length() in span:
                    k ^= span[k.bit_length()]
                if not k:
                    continue
                span[k.bit_length()] = k
                idx = add(["K", i, j], v)
                new.append(idx)
                k = l[weight - 1] ^ r[weight - 1]
                mask = 1 << (len(new) - 1)
                while k.bit_length() in piv:
                    h, m = piv[k.bit_length()]
                    k ^= h
                    mask ^= m
                if k:
                    piv[k.bit_length()] = k, mask
            prev = new
            k = residual()[weight - 1]
            mask = 0
            while k.bit_length() in piv:
                h, m = piv[k.bit_length()]
                k ^= h
                mask ^= m
            if not k:
                for j, idx in enumerate(new):
                    if mask >> j & 1:
                        current = op("M", current, idx)
            ranks.append(len(piv))
        if any(residual()[:weight]):
            return dict(fail_C=weight, ranks=ranks)

    # Pure B corrections. Every evaluated weight-two commutator raised to
    # this 2-power vanishes through d. Act on the residual block by block.
    def bp(u, v):
        return F.mul(F.mul(u, v), F.mul(F.inv(u), F.inv(v)))

    bd = []

    def val(line):
        t, *args = line
        if t == "D":
            i = args[0]
            return tuple(F.ev(inv(b) * i + w + b * i) for w in words)
        if t == "I":
            return tuple(map(F.inv, bd[args[0]]))
        return pair(bd[args[0]], bd[args[1]], bp if t == "K" else F.mul)

    needed = set(atoms)
    todo = [current]
    while todo:
        i = todo.pop()
        if i in needed:
            continue
        needed.add(i)
        if slp[i][0] != "D":
            todo.extend(slp[i][1:])
    for i, line in enumerate(slp):
        bd.append(val(line) if i in needed else None)

    def emit(line):
        z = val(line)
        bd.append(z)
        slp.append(line)
        return len(bd) - 1

    def trim(out):
        used = set()
        todo = [out]
        while todo:
            i = todo.pop()
            if i in used:
                continue
            used.add(i)
            if slp[i][0] != "D":
                todo.extend(slp[i][1:])
        order = sorted(used)
        ix = {i: j for j, i in enumerate(order)}
        return [
            slp[i] if slp[i][0] == "D" else [slp[i][0], *(ix[j] for j in slp[i][1:])]
            for i in order
        ]

    # Solve for the pair of correction values via recursive isolation of
    # simple factors. A commutator retains support only on the intersection.
    import random

    rng = random.Random(23)
    pool = []
    for i, j in combinations(atoms, 2):
        z = emit(["K", i, j])
        for _ in range((d // 2).bit_length()):
            z = emit(["M", z, z])
        pool.append(z)

    def flat(z):
        return sum(bd[z], ())

    col = [tuple(flat(z)[i] for z in pool) for i in range(2 * len(F.zero))]
    # Equal kernels in this A5 marking are related by an S5 automorphism.
    groups = []
    rep = []
    for i, v in enumerate(col):
        for g, k in enumerate(rep):
            if any(
                all(F.m[h][u] == F.m[t][h] for u, t in zip(col[k], v))
                for h in range(120)
            ):
                break
        else:
            g = len(rep)
            rep.append(i)
            groups.append([])
        groups[g].append(i)

    def support(z):
        return frozenset(i for i in rep if flat(z)[i])

    isolates = {}
    for k in rep:
        if not any(col[k]):
            continue
        avail = [z for z in pool if flat(z)[k]]
        z = min(avail, key=lambda i: len(support(i)))
        for _ in range(2000):
            if len(support(z)) == 1:
                break
            u = rng.choice(avail)
            if rng.randrange(2):
                u = emit(["K", u, rng.choice(pool)])
            h = emit(["K", z, u])
            if flat(h)[k] and len(support(h)) <= len(support(z)):
                z = h
        if len(support(z)) != 1:
            return dict(fail_isolation=True, ranks=ranks)
        isolates[k] = [z] + [emit(["K", z, u]) for u in pool]
    # Match B by solving the residual coordinates on each linked class.
    # Choose left correction identity first, right correction R^-1 L C.
    l, r = bd[current]
    Cval = F.ev(C)
    want = F.zero + F.mul(F.inv(r), F.mul(F.inv(F.ev(B)), F.mul(l, Cval)))
    for k, inds in zip(rep, groups):
        if all(want[i] == 0 for i in inds):
            continue
        seen = {0: []}
        queue = [0]
        for v in queue:
            for z in isolates.get(k, []):
                t = F.m[v][flat(z)[k]]
                if t not in seen:
                    seen[t] = seen[v] + [z]
                    queue.append(t)
        if want[k] not in seen:
            return dict(fail_B=True, ranks=ranks)
        for z in seen[want[k]]:
            current = emit(["M", current, z])
    l, r = bd[current]
    if F.mul(l, Cval) != F.mul(F.ev(B), r):
        return dict(fail_link=True, ranks=ranks)
    return dict(row=row, degree=d, ranks=ranks, classes=groups, program=trim(current))


if __name__ == "__main__":
    src, d, idx = sys.argv[1:]
    row = json.loads(Path(src).read_text())["survivors"][int(idx)]
    print(json.dumps(solve(row, abs(int(d)), int(d) < 0)))
