#!/usr/bin/env python3
"""Round 41, track en: exact norms of the C1 invariants of types (4,6,8) / (6,4,8) by CRT (research/round-41-en.md, section 2).

Input: the output of `c1norm TYPE norms NPRIMES OUT` (experiments/round41_en_c1norm.cpp): for every Galois orbit O of local data
(under (Z/616)^x) and every prime p = 1 (mod 616), the product over the members D of O of eps_j(D) mod p, i.e. the norm
N_j(O) = N_{K^S/Q}(eps_j(D)) mod p (K = Q(zeta_616), S = stabiliser of D, [K^S : Q] = |O|).
Rigorous size bound: B1, B2 (6x6) have max-row-sum norm <= 9 in every embedding (companion matrices of cubics with roots of
unity have row sums <= 4, so |lambda' A1| + |lambda'(A2 - I)| <= 4 + 5), hence |eps_{X,h}| <= 6 * 2 * 9^(19 + |h|) and
|N_j(O)| <= (12 * 9^(19+|h|))^|O|.  The script checks prod p > 2 * bound, recovers N_j(O) exactly (symmetric residue), and
reports per orbit: whether some N_j != 0 (char 0 excluded), gcd_j N_j and its factorisation (characteristics not excluded).
Stability check: the recovered integers are unchanged when the last 10 primes are dropped.
usage: python3 -B experiments/round41_en_c1crt.py [--modcheck=L:O1,O2,...] [--summary=OUT] NORMFILE [NORMFILE ...]   (files named ...norms468... / ...norms648...)
"""
import math
import sys

HLEN = [0, 1, 1, 2, 0, 1, 1, 2]  # |h| for h in (1, a, c, ac), X = a then X = c
NAMES = ['[g2,a]', '[g2,a]a', '[g2,a]c', '[g2,a]ac', '[g2,c]', '[g2,c]a', '[g2,c]c', '[g2,c]ac']


def crt(res, mods):
    x, m = 0, 1
    for r, p in zip(res, mods):
        t = ((r - x) * pow(m, -1, p)) % p
        x += m * t
        m *= p
    return x, m


def sym(x, m):
    return x - m if x > m // 2 else x


def smallfactors(n, lim=10 ** 6):
    n = abs(n)
    out = []
    d = 2
    while d * d <= n and d < lim:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1 if d == 2 else 2
    return out, n


def main():
    args = sys.argv[1:]
    summary = None
    modcheck = None
    if args and args[0].startswith('--modcheck='):
        l_, orbs = args[0].split('=', 1)[1].split(':')
        modcheck = (int(l_), set(map(int, orbs.split(','))))
        args = args[1:]
    if args and args[0].startswith('--summary='):
        summary = open(args[0].split('=', 1)[1], 'w')
        summary.write('# type orbit size rep(8 exponents) gcd_of_norms then per invariant: N mod 2, N mod 7, N mod 11\n')
        args = args[1:]
    for fn in args:
        orbits, primes, data = {}, [], {}
        cur = None
        for line in open(fn):
            if line.startswith('#'):
                head = line.strip()
                continue
            f = line.split()
            if f[0] == 'O':
                orbits[int(f[1])] = (int(f[2]), tuple(map(int, f[3:11])))
            elif f[0] == 'P':
                cur = int(f[1])
                primes.append(cur)
            elif f[0] == 'PARTIAL':
                raise SystemExit('partial orbit ' + line)
            else:
                o = int(f[0])
                data.setdefault(o, []).append(list(map(int, f[1:])))
        print(f'{fn}: {head}; primes {len(primes)}; orbits with a valid construction {len(data)} of {len(orbits)}')
        logM = sum(math.log2(p) for p in primes)
        bad_orbits, zero_any, gcd_hist = [], 0, {}
        maxbits = 0
        for o, rows in sorted(data.items()):
            size = orbits[o][0]
            assert len(rows) == len(primes)
            Ns = []
            for j in range(8):
                bound_bits = size * (math.log2(12) + (19 + HLEN[j]) * math.log2(9))
                assert logM > bound_bits + 1, (o, j, logM, bound_bits)
                res = [r[j] for r in rows]
                x, m = crt(res, primes)
                N = sym(x, m)
                x2, m2 = crt(res[:-10], primes[:-10])
                assert sym(x2, m2) == N, 'unstable'
                assert abs(N).bit_length() <= bound_bits + 1
                maxbits = max(maxbits, abs(N).bit_length())
                Ns.append(N)
            if all(N == 0 for N in Ns):
                zero_any += 1
            g = 0
            for N in Ns:
                g = math.gcd(g, N)
            gcd_hist[g] = gcd_hist.get(g, 0) + 1
            if modcheck is not None and o in modcheck[1]:
                print(f'  MODCHECK orbit {o} l = {modcheck[0]}: N_j mod l =', [N % modcheck[0] for N in Ns])
            if summary is not None:
                summary.write(f'{fn.split("norms")[-1][:3]} {o} {size} {" ".join(map(str, orbits[o][1]))} {g} '
                              + ' '.join(str(N % 2) + ',' + str(N % 7) + ',' + str(N % 11) for N in Ns) + '\n')
            if g != 1:
                bad_orbits.append((o, size, orbits[o][1], g, smallfactors(g), [abs(N).bit_length() for N in Ns]))
        print(f'  largest |N| has {maxbits} bits; orbits with all 8 norms zero: {zero_any}')
        print(f'  gcd of the 8 norms per orbit: ' + ', '.join(f'{g}: {c}' for g, c in sorted(gcd_hist.items())))
        for b in bad_orbits:
            print('  orbit', b[0], 'size', b[1], 'rep', b[2], 'gcd', b[3], 'factors', b[4], 'bits', b[5])


if __name__ == '__main__':
    main()
