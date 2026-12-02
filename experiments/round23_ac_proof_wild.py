"""An unbounded opposite-wing test in the inverse automaton of a fixed wing."""

from collections import deque
from functools import lru_cache
from round23_ac_proof_free import P, Q, inv


def fixed(stem, p=P, q=Q, mod=2, control=None):
    # The stable generator on this side is b. End b-powers do not
    # change the subgroup or the abelianization in its barbell basis.
    w = stem.strip("bB")
    if not w:
        return False
    g = [{}]
    far = len(w)

    def walk(i, s):
        total = 0
        for t in s:
            if t not in g[i]:
                j = len(g)
                g[i][t] = j
                g.append({t.swapcase(): i})
            if i == far:
                total += (t == "b") - (t == "B")
            i = g[i][t]
        return i, total

    g[0].update(b=0, B=0)
    v, _ = walk(0, w)
    g[v].update(b=v, B=v)
    start, cp = walk(0, p)
    end, cq = walk(0, q)
    # Each partial map carries the far b-loop winding modulo mod.
    n = len(g)
    initial = tuple(i * mod for i in range(n))
    todo = [(initial, "")]
    seen = set(todo)
    for f, last in todo:
        if last in ("b", "B"):
            back = {val // mod: i for i, val in enumerate(f) if val >= 0}
            remote = [[] for _ in g]
            for i, z in enumerate(f):
                if z < 0:
                    continue
                j = z // mod
                k = 0
                while "a" in g[j]:
                    j = g[j]["a"]
                    k += 1
                    if j not in back:
                        continue
                    l = back[j]
                    delta = z % mod - f[l] % mod
                    remote[i].append((l, k, delta))
                    remote[l].append((i, -k, -delta))
            states = [(start, 0, cp % mod)]
            touched = set(states)
            for i, e, h in states:
                if i == end and any(
                    e == s % mod and (h - cq) % mod == s % mod for s in (1, -1)
                ):
                    return True
                moves = remote[i] + [(g[i][t], 0, 0) for t in "aA" if t in g[i]]
                for j, k, d in moves:
                    state = j, (e + k) % mod, (h + d) % mod
                    if state not in touched:
                        touched.add(state)
                        states.append(state)
        for t in "abAB":
            if last == t.swapcase() or (not last and t.lower() != "b"):
                continue
            new = tuple(
                (
                    -1
                    if z < 0 or t not in g[z // mod]
                    else mod * g[z // mod][t]
                    + (z % mod + (z // mod == far) * ((t == "b") - (t == "B"))) % mod
                )
                for z in f
            )
            if sum(z >= 0 for z in new) < 2:
                continue
            state = new, t
            if state not in seen:
                seen.add(state)
                todo.append(state)
    return False


if __name__ == "__main__":
    import sys, json
    from round23_ac_proof_wings import walks

    stems = {w.strip("bB") for w, _, _ in walks(int(sys.argv[1]))}
    found = sorted(w for w in stems if fixed(w))
    print(json.dumps(dict(total=len(stems), passing=found)))
