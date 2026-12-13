#!/usr/bin/env python3
"""Round 26 (routes): convert Carreras's AC-*trivialization* certificates (those with
keys generators/initial/moves only, e.g. certs/cert_u066.json, cert_u102.json,
cert_twohump_u066.json, cert_twohump_u102.json of
https://github.com/joe-carr-data/ac-certificates, commit d347fc4) into the coordinator
format with target "basis" (experiments/round24_coordinator_acverify.py checks the
final pair by Nielsen reduction).

Move semantics are those of experiments/round26_routes_carreras_convert.py
(invert / conj by a signed generator / mul i j s = r_i <- r_i r_j^s / cycle i k =
conjugation by the inverse of the current length-k prefix).

Usage: python3 -B round26_routes_carreras_trivial.py CARRERAS_CERT.json OUT.json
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


def main():
    c = json.load(open(sys.argv[1]))
    tup = [red("".join(LET[a] for a in r)) for r in c["initial"]]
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
            k %= len(tup[i])
            a = tup[i][:k]
            moves.append({"op": "conj", "i": i, "w": inv(a)})
            tup[i] = red(inv(a) + tup[i] + a)
        else:
            raise ValueError(f"unknown op {op}")
    gens = "xyz"[: c["generators"]]
    out = {"start": start, "generators": gens, "moves": moves, "target": "basis",
           "stable": False}
    json.dump(out, open(sys.argv[2], "w"), indent=0)
    print(f"{sys.argv[1]}: start {start} -> replayed end {tup}; {len(moves)} coordinator moves")


if __name__ == "__main__":
    main()
