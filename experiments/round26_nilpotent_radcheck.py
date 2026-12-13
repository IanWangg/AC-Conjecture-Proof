#!/usr/bin/env python3
"""Round 26 nilpotent: second, independent radicality check for a component (or chart) given its
reduced Groebner basis: after the same linear elimination as round26_nilpotent_decomp.py, compute
rad(J) with primdec.lib's `radical` (an algorithm independent of the minimal-prime list) and test
rad(J) subset J by reduction (and J subset rad(J) as a sanity check). The full Singular output is
kept in <component>.radcheck.sing.out; a run with a Singular error is reported as INVALID.  Unlike the intersection certificate, this does not rely on the
primality of the ideals returned by minAssGTZ.

  python3 -B round26_nilpotent_radcheck.py <component.sing> <gb.txt> [--timeout s]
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
    ap.add_argument('--timeout', type=int, default=3000)
    ap.add_argument('--memkb', type=int, default=2900000)
    ap.add_argument('--radopts', default='', help='extra options for radical, e.g. \'"noFacstd"\'')
    a = ap.parse_args()
    sc = ['LIB "primdec.lib";',
          '< "%s";' % os.path.abspath(a.component),
          'ideal G = %s;' % open(a.gb).read().strip().rstrip(';'),
          'G = std(G);',
          'int i; string keepvars = ""; int nkeep = 0;',
          'ideal LT = std(lead(G));',
          'for (i = 1; i <= nvars(basering); i++) { if (reduce(var(i), LT) != 0) {',
          '  if (nkeep > 0) { keepvars = keepvars + ","; } keepvars = keepvars + varstr(i); nkeep++; } }',
          'ideal Gn; for (i = 1; i <= ncols(G); i++) { if (deg(lead(G[i])) > 1) { Gn = Gn, G[i]; } }',
          'Gn = simplify(Gn, 2);',
          'execute("ring r2 = (" + charstr(r) + "), (" + keepvars + "), dp;");',
          'ideal J = imap(r, Gn); ideal JS = std(J);',
          'int t0 = timer; ideal R = radical(J%s);' % ((", " + a.radopts) if a.radopts else ""),
          'print("@@RADICAL_DONE " + string(timer - t0) + " s, kept " + string(nvars(basering)) + " vars, size(R) = " + string(size(R)));',
          '// sanity: a genuine radical contains J (guards against a vacuous R = 0 after an internal error)',
          'ideal RS = std(R); print("@@J_IN_R " + string(size(reduce(JS, RS)) == 0));',
          'print("@@RADICAL_EQUALS_J " + string(size(reduce(R, JS)) == 0 && size(reduce(JS, RS)) == 0));',
          'quit;']
    path = a.component + ".radcheck.sing"
    open(path, 'w').write("\n".join(sc) + "\n")
    try:
        p = subprocess.run(["Singular", "-q", "--no-warn", path], capture_output=True, text=True, timeout=a.timeout,
                           preexec_fn=limits(a.memkb))
    except subprocess.TimeoutExpired:
        print("TIMEOUT")
        return
    open(path + ".out", 'w').write(p.stdout + p.stderr)   # full Singular output, for inspection of errors
    out = [l for l in p.stdout.splitlines() if l.startswith("@@")]
    err = "? error" in p.stdout + p.stderr
    if err:   # an internal error can leave R = 0, which would make 'rad(J) in J' vacuous: never count it
        out = [l for l in out if not l.startswith("@@RADICAL_EQUALS_J")] + ["@@RADICAL_EQUALS_J INVALID (Singular error; see %s.out)" % path]
    print("%s: %s%s" % (os.path.basename(a.component), " ".join(out) if out else "no result",
                        " [Singular error reported]" if err else ""))


if __name__ == '__main__':
    main()
