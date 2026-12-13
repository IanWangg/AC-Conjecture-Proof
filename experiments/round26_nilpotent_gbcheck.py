#!/usr/bin/env python3
"""Round 26 nilpotent: sanity check of a stored Groebner basis G for a component file:
(i) std(G) has the same leading ideal size as G (G is already a Groebner basis: Buchberger's
criterion is checked by std), and (ii) every generator of I reduces to 0 modulo G (so <G> contains I;
<G> is contained in I by construction of G from I).

  python3 -B round26_nilpotent_gbcheck.py <component.sing> <gb.txt> [--timeout s]
"""
import argparse
import os
import resource
import subprocess


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(10)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('component')
    ap.add_argument('gb')
    ap.add_argument('--timeout', type=int, default=1800)
    ap.add_argument('--memkb', type=int, default=2900000)
    a = ap.parse_args()
    sc = ['< "%s";' % os.path.abspath(a.component),
          'ideal G0 = %s;' % open(a.gb).read().strip().rstrip(';'),
          'option(redSB); ideal G = std(G0);',
          'print("@@SIZES " + string(size(G0)) + " " + string(size(G)));',
          'print("@@SAME_LEADS " + string(size(reduce(lead(G0), std(lead(G)))) == 0 && size(reduce(lead(G), std(lead(G0)))) == 0));',
          'print("@@I_IN_G " + string(size(reduce(I, G)) == 0));',
          'print("@@G_IN_STD " + string(size(reduce(G0, G)) == 0));',
          'quit;']
    path = a.component + ".gbcheck.sing"
    open(path, 'w').write("\n".join(sc) + "\n")
    try:
        p = subprocess.run(["Singular", "-q", "--no-warn", path], capture_output=True, text=True, timeout=a.timeout,
                           preexec_fn=limits(a.memkb))
    except subprocess.TimeoutExpired:
        print("TIMEOUT")
        return
    out = [l for l in p.stdout.splitlines() if l.startswith("@@")]
    err = "? error" in p.stdout + p.stderr
    print("%s: %s%s" % (os.path.basename(a.component), " ".join(out) if out else "no result",
                        " [Singular error reported]" if err else ""))


if __name__ == '__main__':
    main()
