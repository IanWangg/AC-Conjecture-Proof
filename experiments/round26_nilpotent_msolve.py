#!/usr/bin/env python3
"""Round 26 nilpotent: convert a component file (round26_nilpotent_gen.py output) into msolve input
(grevlex, same variable order as Singular's dp), run msolve -g 2 (reduced Groebner basis over F_p),
and convert the result back into a Singular ideal file.

  python3 -B round26_nilpotent_msolve.py <component.sing> <char p> <out_gb.txt> [--msolve path]
         [--timeout s] [--memkb k]

The output file contains the reduced Groebner basis as a comma-separated Singular ideal (same
format as Singular's write(":w", G)), so it can be used by round26_nilpotent_decomp.py.
"""
import argparse
import os
import re
import resource
import subprocess
import sys
import time

DEFAULT_MSOLVE = "/tmp/claude-0/s/481689775154/scratchpad/nilpotent/ext/msolve-src/msolve"


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(10)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('component')
    ap.add_argument('char', type=int)
    ap.add_argument('out')
    ap.add_argument('--msolve', default=DEFAULT_MSOLVE)
    ap.add_argument('--timeout', type=int, default=5400)
    ap.add_argument('--memkb', type=int, default=2900000)
    ap.add_argument('--verbose', type=int, default=1)
    a = ap.parse_args()
    txt = open(a.component).read()
    vars_ = re.search(r'ring r = \d+, \((.*?)\)', txt).group(1).split(',')
    gens = re.search(r'ideal I = (.*?);\n', txt, re.S).group(1).replace('\n', '')
    base = a.out + ".ms"
    with open(base, 'w') as fh:
        fh.write(",".join(vars_) + "\n%d\n" % a.char)
        fh.write(gens.replace(',', ',\n') + "\n")
    t0 = time.time()
    cmd = [a.msolve, "-f", base, "-o", base + ".out", "-g", "2", "-t", "1", "-v", str(a.verbose)]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=a.timeout, preexec_fn=limits(a.memkb))
    except subprocess.TimeoutExpired:
        print("TIMEOUT after %d s" % a.timeout)
        return 1
    print("msolve exit %d, %.1f s" % (p.returncode, time.time() - t0))
    if p.returncode != 0:
        print(p.stdout[-2000:], p.stderr[-2000:])
        return 1
    out = open(base + ".out").read()
    # msolve prints the basis as a list [g1, g2, ...]: (possibly after a comment line)
    body = out[out.index('['):out.rindex(']') + 1].strip()[1:-1]
    polys = [s.strip().replace('\n', '') for s in body.split(',') if s.strip()]
    with open(a.out, 'w') as fh:
        fh.write(",".join(polys) + "\n")
    print("Groebner basis: %d elements -> %s" % (len(polys), a.out))
    if a.verbose:
        print(p.stdout[-1500:])
    return 0


if __name__ == '__main__':
    sys.exit(main())
