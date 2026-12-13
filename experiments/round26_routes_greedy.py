#!/usr/bin/env python3
"""Round 26 (routes): small best-first AC search that emits a certificate in the
coordinator format (experiments/round24_coordinator_acverify.py).

State: pair of cyclically reduced words. Move: r_i <- cycred(r_i * rot(r_j^s)) where
rot(.) ranges over cyclic rotations of r_j^s (= conjugation of r_j^s by a prefix),
followed by cyclic reduction of r_i (= conjugation). Each move is recorded as
explicit coordinator moves: conj j by w, mul i j s, conj j by w^-1, conj i by u.
Stops when the pair is a basis (Nielsen test of the coordinator verifier is applied
afterwards by the verifier itself).

Usage: python3 -B round26_routes_greedy.py r1 r2 CAP BUDGET OUT.json
"""
import heapq
import json
import sys

INV = {"x": "X", "X": "x", "y": "Y", "Y": "y"}


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return "".join(out)


def inv(w):
    return "".join(INV[c] for c in reversed(w))


def cycred_with_conj(w):
    """return (u, v) with v = red(u w u^-1) cyclically reduced"""
    w = red(w)
    k = 0
    while len(w) - 2 * k >= 2 and w[k] == INV[w[len(w) - 1 - k]]:
        k += 1
    u = inv(w[:k])
    v = red(u + w + inv(u))
    return u, v


def canon(t):
    def cr(w):
        if not w:
            return w
        c = [w[i:] + w[:i] for i in range(len(w))]
        wi = inv(w)
        c += [wi[i:] + wi[:i] for i in range(len(wi))]
        return min(c)
    return tuple(sorted((cr(t[0]), cr(t[1]))))


def is_trivial(t):
    return sorted(len(w) for w in t) == [1, 1] and {w.lower() for w in t} == {"x", "y"}


def search(r1, r2, cap, budget):
    start = (cycred_with_conj(r1)[1], cycred_with_conj(r2)[1])
    pre = []
    u0, _ = cycred_with_conj(r1)
    if u0:
        pre.append({"op": "conj", "i": 0, "w": u0})
    u1, _ = cycred_with_conj(r2)
    if u1:
        pre.append({"op": "conj", "i": 1, "w": u1})
    seen = {canon(start): None}
    parent = {}
    heap = [(sum(map(len, start)), 0, start)]
    cnt = 0
    while heap and cnt < budget:
        L, _, t = heapq.heappop(heap)
        cnt += 1
        if is_trivial(t):
            # reconstruct
            path = []
            cur = t
            while canon(cur) in parent:
                prev, mv = parent[canon(cur)]
                path.append(mv)
                cur = prev
            path.reverse()
            return start, pre, path, cnt
        for i in (0, 1):
            j = 1 - i
            for s in (1, -1):
                rj = t[j] if s == 1 else inv(t[j])
                for k in range(len(rj)):
                    w = inv(rj[:k])  # w rj w^-1 = rj[k:]+rj[:k]
                    rot = rj[k:] + rj[:k]
                    new_i = red(t[i] + rot)
                    u, v = cycred_with_conj(new_i)
                    if not v:
                        continue
                    nt = [None, None]
                    nt[i] = v
                    nt[j] = t[j]
                    nt = tuple(nt)
                    if sum(map(len, nt)) > cap:
                        continue
                    c = canon(nt)
                    if c in seen:
                        continue
                    seen[c] = 1
                    mv = (i, j, s, w, u)
                    parent[c] = (t, mv)
                    heapq.heappush(heap, (sum(map(len, nt)), cnt, nt))
    return start, pre, None, cnt


def to_moves(start, pre, path):
    moves = list(pre)
    t = list(start)
    for (i, j, s, w, u) in path:
        # conj r_j by w (if s == -1 we rotate r_j^-1; handle by inverting r_j around)
        if s == -1:
            moves.append({"op": "inv", "i": j})
            t[j] = red(inv(t[j]))
        if w:
            moves.append({"op": "conj", "i": j, "w": w})
            t[j] = red(w + t[j] + inv(w))
        moves.append({"op": "mul", "i": i, "j": j, "side": "R", "sign": 1})
        t[i] = red(t[i] + t[j])
        if w:
            moves.append({"op": "conj", "i": j, "w": inv(w)})
            t[j] = red(inv(w) + t[j] + w)
        if s == -1:
            moves.append({"op": "inv", "i": j})
            t[j] = red(inv(t[j]))
        if u:
            moves.append({"op": "conj", "i": i, "w": u})
            t[i] = red(u + t[i] + inv(u))
    return moves, t


if __name__ == "__main__":
    r1, r2, cap, budget, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    start, pre, path, cnt = search(r1, r2, cap, budget)
    if path is None:
        print(f"no path found within cap {cap}, budget {budget} (expanded {cnt})")
        sys.exit(1)
    moves, final = to_moves(start, pre, path)
    cert = {"start": [r1, r2], "generators": "xy", "moves": moves, "target": "basis", "stable": False,
            "source": "round26_routes_greedy.py best-first search, cap %d" % cap}
    json.dump(cert, open(out, "w"), indent=0)
    print(f"path of {len(path)} substitution moves ({len(moves)} coordinator moves), expanded {cnt}, final {final}")
