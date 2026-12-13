#!/usr/bin/env python3
"""Round 25, track `crossed`: reduction of Barmak's pair (one stabilization) to a relative pair.

Notation ([u,v] = u v u^-1 v^-1, capitals are inverses):
  c = [x,y],  q = y^-1 c y,  p = (x y^-1) c^-1 (x y^-1)^-1,  e = q p,  a = p q,
  r1 = a^2 c,  r2 = [x, e]          (Barmak's exotic presentation B2 = <x,y | r1, r2>)
  s1 = z^-2 q c q^-1,  s2 = [x, z^-1] = x z^-1 x^-1 z,  w = z e.

Claims checked here:
  (A) B1 v z = (c, 1, z)  ~Q  (s1, s2, z)          certificate A (coordinator format, stable)
  (B) (r1, r2, w)  ~Q  (s1, s2, w)                 certificate B (coordinator format)
      and (r1, r2, w) is the image of B2 v z = (r1, r2, z) under the automorphism z -> z e
      (r1, r2 do not involve z), so  B2 v z ~Q* (s1, s2, z e).
  Hence  B1 v z ~Q* B2 v z  <=>  (s1, s2, z) ~Q* (s1, s2, z e).
  (C) Relative obstruction: in H = F(x,y,z)/<<s1,s2>>, z e is NOT conjugate to z^{+-1};
      witnessed by explicit homomorphisms H -> S5 (cycle types of the images of z and z e differ).
      Therefore the pair cannot be connected by moves that only touch the third relator
      (conjugation, inversion, multiplication by consequences of s1, s2).

Usage:  python3 experiments/round25_crossed_relative.py OUTPREFIX
Writes OUTPREFIX_certA.json, OUTPREFIX_certB.json, OUTPREFIX_summary.json; runs the coordinator
checker experiments/round24_coordinator_acverify.py on both certificates. Exit 0 iff all checks pass.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKER = os.path.join(HERE, "round24_coordinator_acverify.py")


def inv_letter(ch):
    return ch.lower() if ch.isupper() else ch.upper()


def red(w):
    out = []
    for ch in w:
        if out and out[-1] == inv_letter(ch):
            out.pop()
        else:
            out.append(ch)
    return "".join(out)


def inv(w):
    return "".join(inv_letter(ch) for ch in reversed(w))


def mul(*ws):
    return red("".join(ws))


def conj(g, w):
    return mul(g, w, inv(g))


def comm(u, v):
    return mul(u, v, inv(u), inv(v))


# ---------------------------------------------------------------- words
c = comm("x", "y")
q = conj("Y", c)
p = conj("xY", inv(c))
e = mul(q, p)
a = mul(p, q)
r1 = mul(a, a, c)
r2 = comm("x", e)
s1 = mul("ZZ", conj(q, c))
s2 = mul("x", "Z", "X", "z")
w = mul("z", e)


class Tup:
    def __init__(self, words, gens, stable):
        self.start = list(words)
        self.t = list(words)
        self.gens = gens
        self.stable = stable
        self.moves = []

    def op(self, m):
        self.moves.append(m)
        k = m.get("i")
        if m["op"] == "stab":
            self.t.append(m["z"])
        elif m["op"] == "conj":
            self.t[k] = conj(m["w"], self.t[k])
        elif m["op"] == "mul":
            other = self.t[m["j"]] if m["sign"] == 1 else inv(self.t[m["j"]])
            self.t[k] = mul(self.t[k], other) if m["side"] == "R" else mul(other, self.t[k])
        else:
            raise ValueError(m)

    def left_mul_conj(self, i, j, g, sign):
        """r_i <- (g r_j^sign g^-1) r_i, implemented by conj/mul/conj on r_j."""
        if g:
            self.op({"op": "conj", "i": j, "w": g})
        self.op({"op": "mul", "i": i, "j": j, "side": "L", "sign": sign})
        if g:
            self.op({"op": "conj", "i": j, "w": inv(g)})

    def cert(self, comment):
        return {"start": self.start, "generators": self.gens, "stable": self.stable,
                "moves": self.moves, "target": self.t, "comment": comment}


def run_checker(path):
    res = subprocess.run([sys.executable, "-I", CHECKER, path], capture_output=True, text=True,
                         timeout=600)
    try:
        d = json.loads(res.stdout)
    except Exception:
        return {"ok": False, "raw": res.stdout[:500] + res.stderr[:500]}
    return {k: d[k] for k in ("ok", "moves", "peak_total_length", "generators") if k in d}


# ------------------------------------------------- permutations (images i -> p[i-1])
def pmul(p1, p2):
    """first p1 then p2 (left-to-right action, GAP convention)."""
    return [p2[p1[i] - 1] for i in range(len(p1))]


def pinv(p1):
    out = [0] * len(p1)
    for i, j in enumerate(p1):
        out[j - 1] = i + 1
    return out


def peval(word, imgs):
    n = len(next(iter(imgs.values())))
    out = list(range(1, n + 1))
    for ch in word:
        g = imgs[ch.lower()]
        out = pmul(out, g if ch.islower() else pinv(g))
    return out


def cycle_type(p1):
    seen, ct = set(), []
    for i in range(1, len(p1) + 1):
        if i in seen:
            continue
        L, j = 0, i
        while j not in seen:
            seen.add(j)
            j = p1[j - 1]
            L += 1
        ct.append(L)
    return sorted(ct, reverse=True)


def main():
    out = sys.argv[1]
    summary = {"words": {"c": c, "q": q, "p": p, "e": e, "r1": r1, "r2": r2, "s1": s1, "s2": s2,
                         "w=ze": w}}
    ok_all = True

    # consistency with the E3 certificate's starting presentation (Barmak's B2)
    e3 = os.path.join(os.path.dirname(HERE), "results", "round25_crossed_barmak_e3_cert.json")
    if os.path.exists(e3):
        st = json.load(open(e3))["start"]
        same = (st == [r1, r2])
        summary["matches_B2_of_E3_certificate"] = same
        ok_all &= same

    # ---------------- certificate A: B1 v z -> (s1, s2, z)
    A = Tup([c, ""], "xy", True)
    A.op({"op": "stab", "z": "z"})
    # row 1: 1 -> (x z^-1 x^-1) z
    A.op({"op": "mul", "i": 1, "j": 2, "side": "R", "sign": 1})        # z
    A.left_mul_conj(1, 2, "x", -1)                                       # x z^-1 x^-1 z
    # row 0: c -> q c q^-1 -> z^-1 z^-1 q c q^-1
    A.op({"op": "conj", "i": 0, "w": q})
    A.left_mul_conj(0, 2, "", -1)
    A.left_mul_conj(0, 2, "", -1)
    okA = (A.t == [s1, s2, "z"])
    pa = out + "_certA.json"
    json.dump(A.cert("Round 25 crossed: B1 v z = (c,1,z) ~Q (s1,s2,z)."), open(pa, "w"), indent=1)
    vA = run_checker(pa)
    summary["certA"] = {"final_is_(s1,s2,z)": okA, "checker": vA}
    ok_all &= okA and vA.get("ok") is True

    # ---------------- certificate B: (r1, r2, w) -> (s1, s2, w), w = z e
    B = Tup([r1, r2, w], "xyz", False)
    # row 0: r1 -> q r1 q^-1 -> (e w^-1 e^-1)(e^2 w^-1 e^-2) q r1 q^-1 = s1
    B.op({"op": "conj", "i": 0, "w": q})
    B.left_mul_conj(0, 2, mul(e, e), -1)
    B.left_mul_conj(0, 2, e, -1)
    # row 1: r2 -> (xe w^-1 (xe)^-1)(x e x^-1 w x e^-1 x^-1) r2 = s2
    B.left_mul_conj(1, 2, mul("x", e, "X"), 1)
    B.left_mul_conj(1, 2, mul("x", e), -1)
    okB = (B.t == [s1, s2, w])
    pb = out + "_certB.json"
    json.dump(B.cert("Round 25 crossed: (r1,r2,ze) ~Q (s1,s2,ze); (r1,r2,ze) is the image of "
                     "B2 v z under the automorphism z -> z e."), open(pb, "w"), indent=1)
    vB = run_checker(pb)
    summary["certB"] = {"final_is_(s1,s2,ze)": okB, "checker": vB,
                        "r1_r2_free_of_z": ("z" not in r1.lower() and "z" not in r2.lower())}
    ok_all &= okB and vB.get("ok") is True and summary["certB"]["r1_r2_free_of_z"]

    # ---------------- (C) non-conjugacy witnesses in S5
    witnesses = [
        {"x": [1, 2, 5, 3, 4], "y": [1, 3, 5, 2, 4], "z": [2, 1, 5, 3, 4]},
        {"x": [2, 5, 1, 3, 4], "y": [1, 3, 4, 2, 5], "z": [4, 3, 5, 2, 1]},
    ]
    wit_out = []
    for imgs in witnesses:
        ident = [1, 2, 3, 4, 5]
        rel_ok = peval(s1, imgs) == ident and peval(s2, imgs) == ident
        ct_z = cycle_type(peval("z", imgs))
        ct_ze = cycle_type(peval(w, imgs))
        nonconj = ct_z != ct_ze          # z and z^-1 have the same cycle type
        wit_out.append({"images": imgs, "s1_s2_trivial": rel_ok, "cycle_type_z": ct_z,
                        "cycle_type_ze": ct_ze, "not_conjugate_up_to_inverse": nonconj,
                        "e_image": peval(e, imgs)})
        ok_all &= rel_ok and nonconj
    summary["relative_obstruction_S5"] = wit_out
    summary["all_ok"] = bool(ok_all)
    json.dump(summary, open(out + "_summary.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k != "words"}, indent=1))
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
