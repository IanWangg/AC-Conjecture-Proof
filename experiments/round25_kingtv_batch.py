#!/usr/bin/env python3
"""Round 25 kingtv: batch of CRT components (Proposition A) of King's invariant, optionally with the
weights specialised (a quotient: one-directional separation test), over F_p or Q.

  python3 round25_kingtv_batch.py <colourset> <workdir> <signs1,signs2,...> <wvals1;wvals2;...|none>
          [--char p] [--timeout s] [--out results.json]

For every (sign pattern, weight vector) it runs round25_kingtv_admiss.py (rule 'none') and records
the Groebner basis size and the partition of the test polyhedra by normal form; it flags any run
in which Y7 (AK(3)) and the B^3 spine V2_2_thick have different normal forms.
"""
import argparse
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('colourset')
    ap.add_argument('workdir')
    ap.add_argument('signs')
    ap.add_argument('wvals')
    ap.add_argument('--char', type=int, default=32003)
    ap.add_argument('--timeout', type=int, default=1500)
    ap.add_argument('--out', default=None)
    args = ap.parse_args()
    results = []
    if args.out and os.path.exists(args.out):
        with open(args.out) as fh:
            results = json.load(fh)
    done = {(r["signs"], r["wvals"]) for r in results}
    for signs in args.signs.split(','):
        for wv in args.wvals.split(';'):
            if (signs, wv) in done:
                continue
            js = os.path.join(args.workdir, "batch_%s_%s_%s_c%d.json" % (
                args.colourset, signs.replace('+', 'p').replace('-', 'm'), wv.replace(',', '_'), args.char))
            cmd = [sys.executable, os.path.join(HERE, 'round25_kingtv_admiss.py'), args.colourset, 'none',
                   args.workdir, '--tsign=' + signs, '--char', str(args.char), '--timeout', str(args.timeout),
                   '--json', js]
            if wv != 'none':
                cmd += ['--wvals', wv]
            t0 = time.time()
            p = subprocess.run(cmd, capture_output=True, text=True)
            rec = {"colourset": args.colourset, "signs": signs, "wvals": wv, "char": args.char,
                   "seconds": round(time.time() - t0, 1)}
            if os.path.exists(js) and "TIMEOUT" not in p.stdout:
                with open(js) as fh:
                    d = json.load(fh)
                nf = d["normal_forms"]
                groups = {}
                for nm, v in nf.items():
                    groups.setdefault(v, []).append(nm)
                rec["gb"] = d["gb"]
                rec["n_classes"] = len(groups)
                rec["Y7_equals_B3"] = nf.get("Y7_AK3_FM") == nf.get("V2_2_thick")
                rec["Y5_equals_B3"] = nf.get("Y5_AK2_FM") == nf.get("V2_2_thick")
                acyc = [nm for nm in nf if nm.startswith(("Y", "V1_", "V2_"))]
                rec["all_acyclic_equal"] = len({nf[nm] for nm in acyc}) == 1
                rec["groups"] = sorted(sorted(g) for g in groups.values())
                rec["B3_value"] = nf.get("V2_2_thick")
                os.remove(js)
            else:
                rec["status"] = "timeout or failure: " + (p.stdout[-300:] + p.stderr[-300:]).replace("\n", " ")
            results.append(rec)
            print("%s %s w=%s: %s" % (args.colourset, signs, wv,
                  {k: rec.get(k) for k in ("gb", "n_classes", "Y7_equals_B3", "Y5_equals_B3",
                                           "all_acyclic_equal", "status", "seconds")}), flush=True)
            if args.out:
                with open(args.out, 'w') as fh:
                    json.dump(results, fh, indent=1)


if __name__ == '__main__':
    main()
