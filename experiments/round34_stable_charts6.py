#!/usr/bin/env python3
"""Round 34 `stable`: King charts (strict unit, every t-pattern) for rank-6 rings with a dimension-0 function.

For one (ring, p, dims): generates Round 33's chart cache (round33_stable_chart.py gen), then for every t-pattern
in {+,-}^5 writes the staged Singular script with one inverse variable per theta class (--unit each --staged
--tfix=...) and runs Singular with a time limit, recording UNIT_IDEAL / DIM / VDIM / TIMEOUT.  A t-free run
(t_i unknown, t_i^2 = 1) is tried first; the 32 patterns are run only if it does not finish.

  python3 -B round34_stable_charts6.py NAME --p 3 --dims 1,1,1,1,1,1 --triads 111,112,... --dir SCRATCH
          [--tl 300] [--tl-free 600]
"""
import argparse
import itertools
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def run_sing(script, tl):
    t0 = time.time()
    try:
        out = subprocess.run(["Singular", "-q", script], capture_output=True, text=True, timeout=tl).stdout
    except subprocess.TimeoutExpired:
        return "TIMEOUT", time.time() - t0, ""
    if "UNIT_IDEAL" in out:
        res = "UNIT_IDEAL"
    else:
        dim = [ln for ln in out.splitlines() if ln.startswith("DIM ")]
        vd = [ln for ln in out.splitlines() if ln.startswith("VDIM ")]
        res = (dim[-1] if dim else "?") + (" " + vd[-1] if vd else "")
    return res, time.time() - t0, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--p", type=int, required=True)
    ap.add_argument("--dims", required=True)
    ap.add_argument("--triads", required=True)
    ap.add_argument("--dir", required=True)
    ap.add_argument("--tl", type=float, default=300)
    ap.add_argument("--tl-free", type=float, default=600)
    ap.add_argument("--patterns-only", action="store_true")
    ap.add_argument("--no-patterns", action="store_true", help="stop after the t-free run even if it times out")
    a = ap.parse_args()
    os.makedirs(a.dir, exist_ok=True)
    cache = os.path.join(a.dir, "%s_p%d.json" % (a.name, a.p))
    chart = os.path.join(HERE, "round33_stable_chart.py")
    t0 = time.time()
    if not os.path.exists(cache):
        g = subprocess.run([sys.executable, "-B", chart, "gen", cache, "--m", "6", "--p", str(a.p), "--dims", a.dims,
                            "--triads", a.triads], capture_output=True, text=True)
        print(g.stdout.strip(), g.stderr.strip()[-500:], flush=True)
    print("%s p=%d dims=%s cache %.0fs" % (a.name, a.p, a.dims, time.time() - t0), flush=True)
    if not a.patterns_only:
        scr = os.path.join(a.dir, "%s_p%d_free.sing" % (a.name, a.p))
        subprocess.run([sys.executable, "-B", chart, "sing", cache, scr, "--unit", "each", "--staged"],
                       capture_output=True, text=True)
        res, dt, out = run_sing(scr, a.tl_free)
        print("  t-free: %s (%.0fs)" % (res, dt), flush=True)
        if res != "TIMEOUT":
            if "TVALS" in out:
                k = out.index("TVALS")
                print("  " + out[k:k + 300].replace("\n", " | "), flush=True)
            open(scr + ".out", "w").write(out)
            return
        if a.no_patterns:
            print("total %.0fs" % (time.time() - t0))
            return
    for pat in itertools.product("+-", repeat=5):
        tf = ",".join(pat)
        scr = os.path.join(a.dir, "%s_p%d_%s.sing" % (a.name, a.p, "".join("p" if c == "+" else "m" for c in pat)))
        subprocess.run([sys.executable, "-B", chart, "sing", cache, scr, "--unit", "each", "--staged",
                        "--tfix=" + tf], capture_output=True, text=True)
        res, dt, out = run_sing(scr, a.tl)
        print("  t=(%s): %s (%.0fs)" % (tf, res, dt), flush=True)
        if res not in ("UNIT_IDEAL", "TIMEOUT"):
            open(scr + ".out", "w").write(out)
    print("total %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
