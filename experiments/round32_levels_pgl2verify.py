#!/usr/bin/env python3
"""Round 32 (levels): explicit verification of every PGL(2) kill in a round32_levels_pgl2batch.py output.

For each line "W c m=M FAST HIT char p eps e [...]" run experiments/round32_levels_pgl2point.py
(explicit matrices A, B over F_p or F_{p^2}, direct check of W c = +-I, c^M = +-I, c^d != +-I for proper
divisors d of M, tr[A,B] != 2).  For characteristic-0 hits (and p = 2, or points not found in F_{p^2}),
the primes 101, 103, ... are tried in turn (both eps).  Output: one RESULT line per case.
Usage: python3 -B round32_levels_pgl2verify.py PGLOUT OUT [MAXTRY]
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PRIMES = [q for q in range(101, 2000) if all(q % r for r in range(2, int(q ** 0.5) + 1))]


def point(W, c, m, p, eps):
    r = subprocess.run([sys.executable, '-B', os.path.join(HERE, 'round32_levels_pgl2point.py'), W, c, str(m), str(p),
                        str(eps)], capture_output=True, text=True, timeout=600)
    line = next((l for l in r.stdout.splitlines() if l.startswith('RESULT')), 'RESULT ERROR ' + r.stderr[-200:])
    return line


def main():
    src, outf = sys.argv[1], sys.argv[2]
    maxtry = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    out = open(outf, 'a')
    for l in open(src):
        if 'FAST HIT' not in l:
            continue
        t = l.split()
        W, c, m = t[0], t[1], int(t[2].split('=')[1])
        i = t.index('char')
        p, eps = int(t[i + 1]), int(t[i + 3])
        res = None
        if p >= 3:
            res = point(W, c, m, p, eps)
            if 'VERIFIED' not in res:
                other = point(W, c, m, p, -eps)
                if 'VERIFIED' in other:
                    res = other
        if res is None or 'VERIFIED' not in res:
            for q in PRIMES[:maxtry]:
                for e in (1, -1):
                    r2 = point(W, c, m, q, e)
                    if 'VERIFIED' in r2:
                        res = r2
                        break
                if res is not None and 'VERIFIED' in res:
                    break
        out.write((res or 'RESULT NOTFOUND W=%s c=%s m=%d' % (W, c, m)) + '\n')
        out.flush()


if __name__ == '__main__':
    main()
