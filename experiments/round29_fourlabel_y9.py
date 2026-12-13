#!/usr/bin/env python3
"""Round 29 `fourlabel`: reduce TV(Y9) - TV(B^3) (and any other state sums) modulo stored Groebner bases.

round29_fourlabel_dchart.py skips the Y9 state sum by default (it is 27 MB for the full triv4 chart).
For the smaller charts this script loads the original chart file (which contains TV_Y9_AK4_FM),
reads stored bases (<tag>.gb, same ring) and reduces TV_X - TV_V2_2_thick for the requested X.

  python3 -B round29_fourlabel_y9.py <chart.sing> <gb1> [<gb2> ...] [--names TV_Y9_AK4_FM]
"""
import argparse
import os
import resource
import subprocess


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(max(0, 10 - os.nice(0)))
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chart")
    ap.add_argument("gbs", nargs="+")
    ap.add_argument("--names", default="TV_Y9_AK4_FM")
    ap.add_argument("--memkb", type=int, default=2900000)
    ap.add_argument("--timeout", type=int, default=900)
    a = ap.parse_args()
    names = [n for n in a.names.split(",") if n]
    L = ['< "%s";' % os.path.abspath(a.chart), "option(redSB);", "string sG; ideal G;"]
    for g in a.gbs:
        L += ['sG = read("%s");' % os.path.abspath(g), 'execute("G = " + sG + ";");', "G = std(G);"]
        for n in names:
            L.append('print("@@RED %s %s " + string(reduce(%s - TV_V2_2_thick, G) == 0) + " " + string(reduce(%s, G) == 0));'
                     % (os.path.basename(g), n, n, n))
    L.append("quit;")
    script = os.path.join(os.path.dirname(os.path.abspath(a.gbs[0])), "y9_" + os.path.basename(a.chart) + ".run.sing")
    open(script, "w").write("\n".join(L) + "\n")
    pr = subprocess.run(["Singular", "-q", "--no-warn", script], capture_output=True, text=True, timeout=a.timeout,
                        preexec_fn=limits(a.memkb))
    out = pr.stdout + pr.stderr
    for ln in out.split("\n"):
        if ln.startswith("@@RED") or "error" in ln.lower():
            print(ln)


if __name__ == "__main__":
    main()
