#!/usr/bin/env python3
"""Round 32 (levels): batch PGL(2) variety test (experiments/round31_levels_sl2var.py) for many flip
cokernels M_m(W,c) = <x,y | W c, c^m>, with a per-case time limit.

For each case "W c" the integer Groebner basis of the irreducible PSL(2)-representation locus
(rho(Wc) = eps I, f_m(tr c) = 0, tr[A,B] != 2) is computed for eps = +1 and -1 (Singular, ring integer).
Result per eps: NONE (basis {1}: no irreducible PSL(2,K) image with c != 1 for any field K),
CHAR N (basis contains the integer N > 1: points exist exactly in the characteristics p | N, none in
characteristic 0), CHAR0 (no integer in the basis: a characteristic-0 point exists), TIMEOUT.
A point in any characteristic gives a homomorphism M_m -> PSL(2, K) with c of order dividing m and
c != 1, so M_m is NOT cyclic (Round 29 Lemma D1); explicit matrices are checked separately
(experiments/round32_levels_pgl2point.py).
Usage: python3 -B round32_levels_pgl2batch.py CASEFILE m TIMEOUT_S OUT            (integer basis)
       python3 -B round32_levels_pgl2batch.py CASEFILE m TIMEOUT_S OUT fast B     (fast mode)
Fast mode: Groebner bases over Q and over F_p for every prime p <= B (both eps), stopping at the first
characteristic with a point: FAST HIT char p eps e (a point over the algebraic closure of F_p, resp. Q)
or FAST NONE<=B (no point in characteristic 0 or in any characteristic p <= B: a computed bound).
Run inside  nice -n 10 bash -c 'ulimit -v 3000000; ...'.
"""
import os, sys, subprocess, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round31_levels_sl2var import word, trace, fm, padd, const, ptostr


def script(W, c, m, path):
    u = word(W + c)
    f = fm(trace(word(c)), m)
    with open(path, 'w') as fh:
        fh.write('option(redSB);\n')
        for eps in (1, -1):
            fh.write('ring R%s = integer, (T,X,Y,Z), dp;\n' % ('p' if eps > 0 else 'm'))
            fh.write('ideal I = %s, %s, %s, %s, %s, 1-T*(X^2+Y^2+Z^2-X*Y*Z-4);\n' % (
                ptostr(padd(u[0], const(-eps))), ptostr(u[1]), ptostr(u[2]), ptostr(u[3]), ptostr(f)))
            fh.write('ideal G = std(I);\n')
            fh.write('print("EPS %d"); print(G); print("ENDEPS");\n' % eps)
        fh.write('quit;\n')


def primes(B):
    return [q for q in range(2, B + 1) if all(q % r for r in range(2, int(q ** 0.5) + 1))]


def fast_script(W, c, m, B, path):
    u = word(W + c)
    f = fm(trace(word(c)), m)
    with open(path, 'w') as fh:
        fh.write('option(redSB);\n')
        for ch in [0] + primes(B):
            for eps in (1, -1):
                gens = [ptostr(padd(u[0], const(-eps))), ptostr(u[1]), ptostr(u[2]), ptostr(u[3]), ptostr(f),
                        '1-T*(X^2+Y^2+Z^2-X*Y*Z-4)']
                fh.write('ring r = %d, (T,X,Y,Z), dp; ideal I = %s; ideal G = std(I);\n' % (ch, ', '.join(gens)))
                fh.write('if (G[1] != 1) { print("FAST HIT char %d eps %d"); print(G); quit; }\nkill r;\n' % (ch, eps))
        fh.write('print("FAST NONE<=%d"); quit;\n' % B)


def classify(gb):
    gb = [g.strip().rstrip(',') for g in gb if g.strip()]
    if gb == ['1']:
        return 'NONE', gb
    for g in gb:
        if g.lstrip('-').isdigit():
            return 'CHAR %s' % g.lstrip('-'), gb
    return 'CHAR0', gb


def main():
    casefile, m, tmo, outf = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    cases = [l.split()[:2] for l in open(casefile) if l.strip() and not l.startswith('#')]
    fast = len(sys.argv) > 6 and sys.argv[5] == 'fast'
    B = int(sys.argv[6]) if fast else 0
    out = open(outf, 'a')
    for W, c in cases:
        fd, path = tempfile.mkstemp(suffix='.sing')
        os.close(fd)
        if fast:
            fast_script(W, c, m, B, path)
        else:
            script(W, c, m, path)
        t0 = time.time()
        try:
            r = subprocess.run(['Singular', '-q', path], stdin=subprocess.DEVNULL, capture_output=True,
                               text=True, timeout=tmo)
            txt = r.stdout
        except subprocess.TimeoutExpired:
            txt = None
        os.unlink(path)
        dt = time.time() - t0
        if txt is None:
            out.write('%s %s m=%d TIMEOUT(%ds)\n' % (W, c, m, tmo))
            out.flush()
            continue
        if fast:
            lines = [l for l in txt.splitlines() if l.strip()]
            head = next((l for l in lines if l.startswith('FAST')), 'ERROR ' + txt[-200:].replace('\n', ' '))
            rest = ' ; '.join(l.strip().rstrip(',') for l in lines[lines.index(head) + 1:]) if head in lines else ''
            out.write('%s %s m=%d %s [%s] (%.1fs)\n' % (W, c, m, head, rest[:300], dt))
            out.flush()
            continue
        res = {}
        cur, buf = None, []
        for line in txt.splitlines():
            if line.startswith('EPS '):
                cur, buf = int(line.split()[1]), []
            elif line.startswith('ENDEPS'):
                res[cur] = classify(buf)
                cur = None
            elif cur is not None:
                buf.append(line)
        if 1 not in res or -1 not in res:
            out.write('%s %s m=%d ERROR %s\n' % (W, c, m, txt[-200:].replace('\n', ' ')))
        else:
            out.write('%s %s m=%d eps+1: %s [%s] | eps-1: %s [%s] (%.1fs)\n' % (
                W, c, m, res[1][0], ' ; '.join(res[1][1]), res[-1][0], ' ; '.join(res[-1][1]), dt))
        out.flush()


if __name__ == '__main__':
    main()
