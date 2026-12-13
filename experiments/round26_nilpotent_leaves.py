#!/usr/bin/env python3
"""Round 26 nilpotent: analyse the leaves of a CRT splitting tree (round26_nilpotent_split.py).

By the Chinese remainder theorem the component ring is the PRODUCT of the leaf rings, so
  * the component is reduced  iff  every leaf ideal is radical,
  * TV(X) - TV(B3) vanishes in the component  iff  it vanishes in every leaf.
For every leaf that is not the unit ideal this runs round26_nilpotent_decomp.py (linear elimination,
minimal primes, radicality certificate by intersection, prime-by-prime state-sum test) and also
records the normal forms of the differences modulo the leaf basis.

  python3 -B round26_nilpotent_leaves.py <component.sing> <treedir> [--json out] [--timeout s]
"""
import argparse
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('component')
    ap.add_argument('treedir')
    ap.add_argument('--json', default=None)
    ap.add_argument('--timeout', type=int, default=1800)
    a = ap.parse_args()
    tree = json.load(open(os.path.join(a.treedir, "tree.json")))
    out = {"component": a.component, "leaves": []}
    allrad = True
    alleq = {}
    unresolved = [n["tag"] for n in tree["nodes"] if "unresolved" in n]
    for n in tree["nodes"]:
        if "leaf" not in n:
            continue
        L = n["leaf"]
        rec = {"tag": n["tag"], "subs": n["subs"], "extra": n["extra"], "gb_size": L.get("gb_size"),
               "dim": L.get("dim")}
        if L.get("dim") == -1 or L.get("unit_ideal"):
            rec["unit_ideal"] = True
            out["leaves"].append(rec)
            continue
        js = os.path.join(a.treedir, "dec_%s.json" % n["tag"])
        p = subprocess.run([sys.executable, "-B", os.path.join(HERE, "round26_nilpotent_decomp.py"), a.component,
                            L["leaf_file"], "--skipchar", "--json", js, "--timeout", str(a.timeout)],
                           capture_output=True, text=True)
        if not os.path.exists(js):
            rec["decomp"] = "failed: " + (p.stdout[-300:] + p.stderr[-300:])
            allrad = False
            out["leaves"].append(rec)
            print(n["tag"], "DECOMP FAILED", flush=True)
            continue
        d = json.load(open(js))
        rec.update({k: d.get(k) for k in ("kept_variables", "reduced_ring_ideal", "minAssGTZ", "radical",
                                           "full_quotient")})
        rec["primes"] = [{"dim": P["dim"], "weight_locus": P["weight_locus"], "ref_in_prime": P["ref_in_prime"],
                          "separated": sorted(k for k, v in P["difference_in_prime"].items() if not v)}
                         for P in d["primes"]]
        allrad &= bool(d.get("radical"))
        for k, v in (d.get("full_quotient") or {}).items():
            alleq[k] = alleq.get(k, True) and v
        out["leaves"].append(rec)
        print("%-40s GB %4s dim %2s radical %-5s primes %2d  nonzero differences: %s" % (
            n["tag"], rec["gb_size"], rec["dim"], rec["radical"], len(rec["primes"]),
            sorted(k for k, v in (d.get("full_quotient") or {}).items() if not v)), flush=True)
    out["all_leaves_radical"] = allrad
    out["unresolved_nodes"] = unresolved
    out["difference_vanishes_in_component"] = alleq
    print("ALL LEAVES RADICAL:", allrad, "| unresolved nodes:", unresolved)
    print("differences vanishing in the whole component:", sorted(k for k, v in alleq.items() if v))
    print("differences NOT vanishing:", sorted(k for k, v in alleq.items() if not v))
    if a.json:
        json.dump(out, open(a.json, 'w'), indent=1)


if __name__ == '__main__':
    main()
