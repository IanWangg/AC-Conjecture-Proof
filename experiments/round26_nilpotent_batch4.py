#!/usr/bin/env python3
"""Round 26 nilpotent: all 2^4 CRT sign components of King's ideal for four colours (trivial
involution) under a fusion-rule ansatz (a QUOTIENT of King's ring: a difference would separate,
equality is a one-directional statement), weights as variables.  For each sign pattern: generate
(round26_nilpotent_gen.py), reduced Groebner basis (msolve over F_p, or Singular std over Q with
--char 0), then round26_nilpotent_decomp.py (linear elimination, minimal primes, radicality
certificate, prime-by-prime state-sum test).

  python3 -B round26_nilpotent_batch4.py <rule> <workdir> [--char p] [--signs ++++,+++-,...] [--json out]
"""
import argparse
import itertools
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('rule')
    ap.add_argument('workdir')
    ap.add_argument('--char', type=int, default=32003)
    ap.add_argument('--signs', default=None)
    ap.add_argument('--json', default=None)
    ap.add_argument('--timeout', type=int, default=1800)
    a = ap.parse_args()
    os.makedirs(a.workdir, exist_ok=True)
    signs = a.signs.split(',') if a.signs else ["".join(s) for s in itertools.product("+-", repeat=4)]
    res = json.load(open(a.json)) if a.json and os.path.exists(a.json) else {}
    for sg in signs:
        key = "%s_%s_c%d" % (a.rule, sg, a.char)
        if key in res:
            continue
        tag = sg.replace('+', 'p').replace('-', 'm')
        comp = os.path.join(a.workdir, "triv4_%s_%s_c%d.sing" % (a.rule, tag, a.char))
        gb = comp + ".gb.txt"
        subprocess.run([sys.executable, "-B", os.path.join(HERE, "round26_nilpotent_gen.py"), "--rule", a.rule,
                        "--char", str(a.char), "--polys", "core", "--", "triv4", sg, comp], check=True,
                       capture_output=True)
        if a.char > 0:
            p = subprocess.run([sys.executable, "-B", os.path.join(HERE, "round26_nilpotent_msolve.py"), comp,
                                str(a.char), gb, "--verbose", "0", "--timeout", str(a.timeout)],
                               capture_output=True, text=True)
            gbinfo = p.stdout.strip().replace("\n", " ")
        else:
            sc = '< "%s"; option(redSB); ideal G = std(I); write(":w %s", G); quit;\n' % (comp, gb)
            open(comp + ".std.sing", 'w').write(sc)
            p = subprocess.run(["Singular", "-q", "--no-warn", comp + ".std.sing"], capture_output=True, text=True,
                               timeout=a.timeout)
            gbinfo = "Singular std over Q"
        rec = {"rule": a.rule, "signs": sg, "char": a.char, "gb": gbinfo}
        if os.path.exists(gb):
            js = comp + ".decomp.json"
            p = subprocess.run([sys.executable, "-B", os.path.join(HERE, "round26_nilpotent_decomp.py"), comp, gb,
                                "--skipchar", "--json", js, "--timeout", str(a.timeout)], capture_output=True, text=True)
            if os.path.exists(js):
                d = json.load(open(js))
                rec.update({k: d.get(k) for k in ("kept_variables", "reduced_ring_ideal", "minAssGTZ", "radical",
                                                   "J_in_every_prime", "intersection_of_primes_in_J", "full_quotient")})
                rec["primes"] = [{"dim": P["dim"], "weight_locus": P["weight_locus"], "ref_in_prime": P["ref_in_prime"],
                                  "separated": sorted(n for n, v in P["difference_in_prime"].items() if not v)}
                                 for P in d["primes"]]
                os.remove(js)
            else:
                rec["decomp"] = "failed: " + (p.stdout[-300:] + p.stderr[-300:])
        res[key] = rec
        fq = rec.get("full_quotient") or {}
        print("%s %s: %s | radical %s | primes %s | Y7=B3 %s Y9=B3 %s Y5=B3 %s | separated: %s" % (
            a.rule, sg, rec["gb"][:60], rec.get("radical"), len(rec.get("primes", [])), fq.get("Y7_AK3_FM"),
            fq.get("Y9_AK4_FM"), fq.get("Y5_AK2_FM"), sorted(k for k, v in fq.items() if not v)), flush=True)
        if a.json:
            json.dump(res, open(a.json, 'w'), indent=1)


if __name__ == '__main__':
    main()
