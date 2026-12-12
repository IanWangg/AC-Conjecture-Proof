#!/usr/bin/env python3
"""Coordinator's independent strict verifier for Andrews-Curtis certificates (Round 24).

Written separately from every researcher's code, as the second check required
by the Round 24 disproof standard.

Words are strings over single-letter generators; a capital letter is the inverse
of its lower-case letter (x, X = x^-1). A tuple is a list of words.

Certificate format (JSON):
  {
    "start": ["xxxYYYY", "xyxYXY"],
    "generators": "xy",               # optional; letters of the ambient free group
    "moves": [ ... ],                 # see apply_move
    "target": "basis" | ["x", "y"],    # "basis": final tuple must be a free basis
    "stable": false                    # stabilization moves allowed only if true
  }

Moves (each a JSON object):
  {"op": "inv",  "i": k}                         r_k <- r_k^-1
  {"op": "mul",  "i": k, "j": l, "side": "R"|"L", "sign": 1|-1}
                                                 r_k <- r_k r_l^s (R) or r_l^s r_k (L), k != l
  {"op": "conj", "i": k, "w": "word"}            r_k <- w r_k w^-1 (w any word in current generators)
  {"op": "swap", "i": k, "j": l}                 exchange r_k and r_l
  {"op": "stab", "z": "z"}                       add new generator z and relator z   (stable only)
  {"op": "destab", "z": "z"}                     remove relator equal to z and generator z,
                                                 where z occurs in no other relator    (stable only)
  {"op": "subst", "z": "z", "w": "word"}         Tietze-free substitution inside a stabilized pair:
                                                 NOT allowed (rejected) - only listed to be explicit.

Indices k, l are 0-based. Every intermediate word is freely reduced (not cyclically).
"""
import json
import sys


def inv_letter(c):
    return c.lower() if c.isupper() else c.upper()


def reduce_word(w):
    out = []
    for c in w:
        if out and out[-1] == inv_letter(c):
            out.pop()
        else:
            out.append(c)
    return "".join(out)


def inverse(w):
    return "".join(inv_letter(c) for c in reversed(w))


def letters_of(w):
    return {c.lower() for c in w}


class CertificateError(Exception):
    pass


def apply_move(tup, gens, m, stable):
    op = m["op"]
    n = len(tup)
    if op == "inv":
        k = m["i"]
        tup[k] = reduce_word(inverse(tup[k]))
    elif op == "mul":
        k, l = m["i"], m["j"]
        if k == l:
            raise CertificateError("mul with i == j")
        s = m.get("sign", 1)
        other = tup[l] if s == 1 else inverse(tup[l])
        if m.get("side", "R") == "R":
            tup[k] = reduce_word(tup[k] + other)
        else:
            tup[k] = reduce_word(other + tup[k])
    elif op == "conj":
        k, w = m["i"], m["w"]
        if not letters_of(w) <= gens:
            raise CertificateError(f"conjugator {w!r} uses letters outside {sorted(gens)}")
        tup[k] = reduce_word(w + tup[k] + inverse(w))
    elif op == "swap":
        k, l = m["i"], m["j"]
        tup[k], tup[l] = tup[l], tup[k]
    elif op == "stab":
        if not stable:
            raise CertificateError("stabilization in a non-stable certificate")
        z = m["z"]
        if len(z) != 1 or not z.islower() or z in gens:
            raise CertificateError(f"bad new generator {z!r}")
        gens.add(z)
        tup.append(z)
    elif op == "destab":
        if not stable:
            raise CertificateError("destabilization in a non-stable certificate")
        z = m["z"]
        idx = [k for k, r in enumerate(tup) if r == z]
        if not idx:
            raise CertificateError(f"no relator equal to {z!r}")
        k = idx[0]
        for l, r in enumerate(tup):
            if l != k and z in letters_of(r):
                raise CertificateError(f"generator {z!r} still occurs in relator {l}")
        del tup[k]
        gens.discard(z)
    else:
        raise CertificateError(f"unknown or disallowed op {op!r}")
    for r in tup:
        if not letters_of(r) <= gens:
            raise CertificateError("relator uses a letter outside the current generators")
    return tup


def nielsen_reduce(tup):
    """Nielsen-reduce a tuple of free-group words (lengths strictly decrease).

    A tuple of n words is a basis of the free group of rank n on its letters
    iff its Nielsen reduction is a permutation of generators up to inversion.
    """
    t = [reduce_word(w) for w in tup]
    changed = True
    while changed:
        changed = False
        for k in range(len(t)):
            for l in range(len(t)):
                if k == l or not t[k] or not t[l]:
                    continue
                for cand in (t[k] + t[l], t[k] + inverse(t[l]), t[l] + t[k], inverse(t[l]) + t[k]):
                    c = reduce_word(cand)
                    if len(c) < len(t[k]):
                        t[k] = c
                        changed = True
                        break
    return t


def is_basis(tup, gens):
    t = nielsen_reduce(tup)
    if len(t) != len(gens):
        return False
    return all(len(w) == 1 for w in t) and {w.lower() for w in t} == set(gens)


def verify(cert):
    tup = [reduce_word(w) for w in cert["start"]]
    gens = set(cert.get("generators") or "".join(sorted(set().union(*[letters_of(w) for w in tup]))))
    stable = bool(cert.get("stable", False))
    peak = sum(map(len, tup))
    for step, m in enumerate(cert["moves"]):
        try:
            apply_move(tup, gens, m, stable)
        except CertificateError as e:
            raise CertificateError(f"move {step}: {e}") from None
        peak = max(peak, sum(map(len, tup)))
    target = cert.get("target", "basis")
    if target == "basis":
        ok = is_basis(tup, gens)
    else:
        ok = [reduce_word(w) for w in target] == tup
    return {"ok": ok, "final": tup, "moves": len(cert["moves"]), "peak_total_length": peak,
            "generators": "".join(sorted(gens))}


def _selftest():
    # AK(2) is AC-trivial; check the basis detector and move semantics on tiny cases.
    assert reduce_word("xXyYx") == "x"
    assert is_basis(["xy", "y"], {"x", "y"})
    assert not is_basis(["xx", "y"], {"x", "y"})
    cert = {"start": ["xy", "y"], "moves": [{"op": "mul", "i": 0, "j": 1, "side": "R", "sign": -1}],
            "target": ["x", "y"]}
    assert verify(cert)["ok"]
    cert = {"start": ["yxY", "y"], "moves": [{"op": "conj", "i": 0, "w": "Y"}], "target": ["x", "y"]}
    assert verify(cert)["ok"]
    cert = {"start": ["x", "y"], "stable": True,
            "moves": [{"op": "stab", "z": "z"}, {"op": "mul", "i": 0, "j": 2, "side": "R", "sign": 1},
                      {"op": "conj", "i": 0, "w": "z"}],
            "target": ["zxzZ", "y", "z"]}
    assert verify(cert)["ok"]
    print("selftest ok")


if __name__ == "__main__":
    if len(sys.argv) == 1 or sys.argv[1] == "--selftest":
        _selftest()
    else:
        with open(sys.argv[1]) as f:
            print(json.dumps(verify(json.load(f)), indent=1))
