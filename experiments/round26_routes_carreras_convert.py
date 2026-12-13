#!/usr/bin/env python3
"""Round 26 (routes): convert J. Carreras's public AC-equivalence certificates
(arXiv:2607.23611, https://github.com/joe-carr-data/ac-certificates, commit d347fc4)
into the coordinator certificate format of experiments/round24_coordinator_acverify.py.

Carreras format: generators 1..n (inverse = negative), moves
  ["invert",i] | ["conj",i,g] (g a signed generator) | ["mul",i,j,s] (r_i <- r_i r_j^s)
  | ["cycle",i,k] (rotate r_i left by k, then free reduction).
His certificates end at a tuple "reached" that equals "target" only up to cyclic
rotation, inversion and order of relators. This converter appends explicit
normalising moves (inv / conj / swap) so that the converted certificate ends at the
target tuple *exactly*; the coordinator verifier then checks it with target = that tuple.

The conversion is deliberately independent of Carreras's verifier: "cycle" is
re-expressed as a conjugation by the inverse of the current prefix (a^-1 (a b) a = b a).

Usage: python3 -B round26_routes_carreras_convert.py CARRERAS_CERT.json OUT.json
"""
import json
import sys

LET = {1: "x", -1: "X", 2: "y", -2: "Y", 3: "z", -3: "Z"}
INV = {"x": "X", "X": "x", "y": "Y", "Y": "y", "z": "Z", "Z": "z"}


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


def word(lst):
    return "".join(LET[a] for a in lst)


def convert(c):
    tup = [red(word(r)) for r in c["initial"]]
    start = list(tup)
    moves = []
    for mv in c["moves"]:
        op = mv[0]
        if op == "invert":
            i = mv[1]
            moves.append({"op": "inv", "i": i})
            tup[i] = red(inv(tup[i]))
        elif op == "conj":
            i, g = mv[1], mv[2]
            moves.append({"op": "conj", "i": i, "w": LET[g]})
            tup[i] = red(LET[g] + tup[i] + inv(LET[g]))
        elif op == "mul":
            i, j, s = mv[1], mv[2], mv[3]
            moves.append({"op": "mul", "i": i, "j": j, "side": "R", "sign": s})
            tup[i] = red(tup[i] + (tup[j] if s == 1 else inv(tup[j])))
        elif op == "cycle":
            i, k = mv[1], mv[2]
            if not tup[i]:
                raise ValueError("cycle on empty word")
            k %= len(tup[i])
            a = tup[i][:k]
            moves.append({"op": "conj", "i": i, "w": inv(a)})
            tup[i] = red(inv(a) + tup[i] + a)
        else:
            raise ValueError(f"unknown op {op}")
    reached = [red(word(r)) for r in c["reached"]]
    if tup != reached:
        raise ValueError(f"replayed endpoint {tup} differs from recorded 'reached' {reached}")
    target = [red(word(r)) for r in c["target"]]
    # normalise: for each target slot find a relator equal to it up to rotation/inversion
    def rotation_word(src, dst):
        # find w with red(w src w^-1) == dst, src and dst cyclically reduced
        for k in range(len(src)):
            if src[k:] + src[:k] == dst:
                return inv(src[:k])
        return None
    n = len(tup)
    for slot in range(n):
        done = False
        for i in range(slot, n):
            for do_inv in (False, True):
                s = red(inv(tup[i])) if do_inv else tup[i]
                if len(s) != len(target[slot]):
                    continue
                w = rotation_word(s, target[slot])
                if w is None:
                    continue
                if do_inv:
                    moves.append({"op": "inv", "i": i}); tup[i] = s
                if w:
                    moves.append({"op": "conj", "i": i, "w": w}); tup[i] = red(w + tup[i] + inv(w))
                if i != slot:
                    moves.append({"op": "swap", "i": i, "j": slot}); tup[i], tup[slot] = tup[slot], tup[i]
                done = True
                break
            if done:
                break
        if not done:
            raise ValueError(f"cannot normalise slot {slot}: {tup} vs {target}")
    assert tup == target
    return {"start": start, "generators": "xy" if n == 2 else "xyz", "moves": moves,
            "target": target, "stable": False,
            "source": "Carreras arXiv:2607.23611, ac-certificates d347fc4 (converted by round26_routes_carreras_convert.py)"}


if __name__ == "__main__":
    c = json.load(open(sys.argv[1]))
    out = convert(c)
    json.dump(out, open(sys.argv[2], "w"), indent=0)
    print(f"{sys.argv[1]}: {len(c['moves'])} source moves -> {len(out['moves'])} coordinator moves; "
          f"start {out['start']} target {out['target']}")
