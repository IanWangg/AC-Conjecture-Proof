#!/usr/bin/env python3
"""Round 39, track collapse, question 3: combine the SL(2,p) representations of G_k = <x, y | W2_k> found by
round39_collapse_w2sl2.c (REP lines) into statements about P(m,+) vs P(m+30,+)^{+-1}.

A REP line (p, k0, N, n, s, t, u, sym, nU, U, A, B) is a pair (A, B) in SL(2,p) with ord A = N, ord B = n, and
W2_k(A, B) = I for every k = k0 (mod N).  For those k, P(m,+) and P(m+30,+) have different traces, hence are not
conjugate up to inversion in G_k, for every m whose residue mod n is outside U.

  fixed K1,K2,..   for each k: all reps with k = k0 (mod N); joint unsplit set of m by CRT (modulus, residues)
  cover L          covering system: for each residue r mod L, the reps with N | L and k0 = r (mod N); r is covered
                   when their joint unsplit set of m is empty.  All r covered => every k in Z is covered.
  stats            counts, the symmetry flag, and the identity 2 tr(AB) = tr(A) tr(B)
Usage: python3 experiments/round39_collapse_w2cover.py REPFILE (fixed 3,5,6 | cover L | stats | ktest KMAX) [--cert FILE]
"""
import sys
from math import gcd


def load(fn):
    reps = []
    for line in open(fn):
        if not line.startswith('REP'):
            continue
        f = line.split()
        if not (f[-1].startswith('B=') and len(f) >= 12):
            continue                                   # incomplete line (file still being written)
        p, k0, N, n, s, t, u, sym, nU = map(int, f[1:10])
        rest = f[10:]
        U = [int(x) for x in rest if not x.startswith(('A=', 'B='))]
        A = tuple(map(int, [x for x in rest if x.startswith('A=')][0][2:].split(',')))
        B = tuple(map(int, [x for x in rest if x.startswith('B=')][0][2:].split(',')))
        full = nU <= 8
        reps.append(dict(p=p, k0=k0, N=N, n=n, s=s, t=t, u=u, sym=sym, nU=nU, U=U if full else None, A=A, B=B))
    return reps


def crt(a, m, b, n):
    g = gcd(m, n)
    if (b - a) % g:
        return None
    l = m // g * n
    # solve a + m*x = b (mod n)
    x = ((b - a) // g * pow(m // g, -1, n // g)) % (n // g)
    return (a + m * x) % l, l


def joint(reps):
    """joint unsplit set of m: list of residues mod L.  Reps with U unknown (nU > 8) are skipped."""
    L, S = 1, [0]
    used = []
    for r in sorted(reps, key=lambda r: r['nU']):
        if r['U'] is None or r['nU'] >= r['n']:
            continue
        n, U = r['n'], r['U']
        newS = []
        nl = L // gcd(L, n) * n
        for a in S:
            for b in U:
                c = crt(a, L, b, n)
                if c is not None:
                    newS.append(c[0])
        used.append(r)
        L, S = nl, sorted(set(newS))
        if not S:
            break
    return L, S, used


def applicable(reps, k):
    return [r for r in reps if (k - r['k0']) % r['N'] == 0]


def main():
    fn = sys.argv[1]
    mode = sys.argv[2]
    reps = load(fn)
    cert = None
    if '--cert' in sys.argv:
        cert = sys.argv[sys.argv.index('--cert') + 1]
    if mode == 'stats':
        print('reps', len(reps), 'primes', sorted({r['p'] for r in reps}))
        print('sym = 1:', sum(r['sym'] for r in reps), '   2u = st (mod p):',
              sum((2 * r['u'] - r['s'] * r['t']) % r['p'] == 0 for r in reps))
        odd = [r for r in reps if r['n'] % 2 and r['U'] is not None]
        bad = [r for r in odd if (-33 * pow(2, -1, r['n'])) % r['n'] not in r['U'] and r['nU'] > 0]
        print('odd n reps', len(odd), ' with U != {} and center -33/2 not in U:', len(bad),
              ' odd n with U = {}:', sum(1 for r in odd if r['nU'] == 0))
        ev = [r for r in reps if r['n'] % 2 == 0]
        print('even n reps', len(ev), ' full split (U = {}):', sum(1 for r in ev if r['nU'] == 0))
        return
    if mode == 'fixed':
        ks = [int(x) for x in sys.argv[3].split(',')]
        lines = []
        for k in ks:
            ap = applicable(reps, k)
            L, S, used = joint(ap)
            ev = [r for r in ap if r['n'] % 2 == 0]
            print(f'k={k}: {len(ap)} applicable reps (n even: {len(ev)}, full split: '
                  f'{sum(1 for r in ap if r["nU"] == 0)}); joint unsplit residues of m mod {L}: '
                  f'{S if len(S) <= 6 else str(len(S)) + " residues"}')
            for r in sorted(ap, key=lambda r: (r['nU'], r['p']))[:6]:
                print(f'   p={r["p"]} N={r["N"]} k0={r["k0"]} n={r["n"]} nU={r["nU"]} U={r["U"]} A={r["A"]} B={r["B"]}')
            if not S:
                lines += [(k, r) for r in used]
        if cert:
            write_cert(cert, lines)
        return
    if mode == 'ktest':
        kmax = int(sys.argv[3])
        unc = []
        for k in range(1, kmax + 1):
            L, S, used = joint(applicable(reps, k))
            if S:
                unc.append(k)
        print(f'k in [1,{kmax}]: covered {kmax - len(unc)}, uncovered {len(unc)}: {unc[:40]}')
        return
    if mode == 'cover':
        Lk = int(sys.argv[3])
        sub = [r for r in reps if Lk % r['N'] == 0]
        unc = []
        chosen = {}
        for res in range(Lk):
            ap = [r for r in sub if (res - r['k0']) % r['N'] == 0]
            L, S, used = joint(ap)
            if S:
                unc.append(res)
            else:
                chosen[res] = used
        print(f'covering modulo {Lk}: reps with N | {Lk}: {len(sub)}; residues of k covered {Lk - len(unc)} / {Lk}; '
              f'uncovered: {unc[:60]}{" ..." if len(unc) > 60 else ""}')
        if cert and not unc:
            lines = []
            for res, used in chosen.items():
                for r in used:
                    lines.append((res, r))
            write_cert(cert, lines, Lk)
        return


def write_cert(fn, lines, Lk=None):
    seen = set()
    with open(fn, 'w') as f:
        f.write('# Round 39 collapse: SL(2,p) reps of G_k = <x,y | x^k y x^-1 y^-3 x y x^-k y^2>.  Line: k-residue '
                'p k0 N n A B U; W2_k(A,B) = I for k = k0 mod N and tr(B^m Q) != tr(B^(m+30) Q) for m mod n not in U,\n'
                '# Q = A^-k B A^k B A^-1 (P(m,+) = x^k y x^-1 y^m x^-k y ~ y^m Q).\n')
        if Lk:
            f.write(f'# covering modulus for k: {Lk}\n')
        for res, r in lines:
            key = (res, r['p'], r['k0'], r['N'], r['A'], r['B'])
            if key in seen:
                continue
            seen.add(key)
            f.write(f'W2REP {res} {r["p"]} {r["k0"]} {r["N"]} {r["n"]} A={",".join(map(str, r["A"]))} '
                    f'B={",".join(map(str, r["B"]))} U={",".join(map(str, r["U"])) if r["U"] else "-"}\n')
    print('wrote', len(seen), 'lines to', fn)


if __name__ == '__main__':
    main()
