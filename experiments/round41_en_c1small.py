#!/usr/bin/env python3
"""Round 41, track en: C1 types (4,6,8) / (6,4,8) in the characteristics l = 2, 7, 11 (research/round-41-en.md, section 2.4).

P | l a prime of K = Q(zeta_616), m = 616 / l^v the order of the image z of zeta in F_P (77, 88, 56): zeta^e -> z^(e mod m).
Every characteristic-l local datum (eigenvalues of a, c, s; the Jordan types are then forced by the type and Scott's bound) is the
reduction of a characteristic-0 datum D (Teichmueller lift).  For each characteristic-l datum (class of D's with the same reduction):
 (A) NORM: some lift D has a reduction choice (ta, tc0, sgn) that is valid in characteristic 0 AND valid mod P:
       lambda != 1, Levelt irreducibility (-1/e1 and e2 disjoint), dim K1 + dim K2 + dim L = 2, where (any field)
       dim K1 = [1 in e1], dim K2 = [1 in e2] (companion matrices are regular) and L = ker(lambda' A1 A2 - 1) with
       A1 A2 = -R, R a pseudo-reflection with special eigenvalue delta = prod e2 / prod(-1/e1):
       dim L = 2 if tau = 1, 1 if tau = delta != 1, 0 otherwise (tau = -1/lambda' = -lambda);
     and l does not divide the norm N_j of some invariant eps_j for D's Galois orbit (from round41_en_c1crt.py --summary).
     Then the characteristic-l tuple is the reduction of the MC model of D and eps_j(T_l) = eps_j(T_D) mod P != 0.
 (B) SCOTT: eigenvalues alpha of a, gamma of c, sigma of s (mod P) with alpha*gamma = sigma and
     g(alpha) + g(gamma) + g(sigma) >= 5 (g = geometric multiplicity in characteristic l): no irreducible tuple
     (Scott's bound on V: sum of dim ker(g_i - 1) <= 4 for (a/alpha, c/gamma, (s/sigma)^-1)).
 (B') MC+SCOTT: some lift D and choice with lambda != 1, -1 (mod P), l != 2, and x in e1, y in e2 with x*y = -1 (mod P).  If an
     irreducible T_l existed, MC_lambda(twist T_l) would be irreducible of dimension 3 (Dettweiler-Reiter 2000, Cor. 3.6, any
     field; dim = 8 - dim K1 - dim K2 - dim L = 8 - 1 - 2 - 2), B1bar, B2bar have the characteristic polynomials with roots
     e1, e2 (V^2 modulo K + L), and ker(B1 B2 + 1) = ker(lambda A1 A2 + 1) = ker(sgn*s + 1) has dimension 2 (lambda != -1), on
     the quotient as well; Scott's bound in rank 3 (1 + 1 + 2 > 3) then makes it reducible: contradiction.
 (C) otherwise: open.
The same formulas with m = 616 (characteristic 0) are compared with the rank computations of round41_en_c1norm.cpp classify.
usage: python3 -B experiments/round41_en_c1small.py ORBIT_SUMMARY
"""
import itertools
import math
import sys

NN = 616
UNITS = [t for t in range(1, NN) if math.gcd(t, NN) == 1]


def data(typ):
    out, seen = [], set()
    if typ == 468:
        As = [[88 * i for i in I] for I in itertools.combinations(range(7), 4)]
        Cs = [[56 * j1, 56 * j1, 56 * j2, 56 * j3] for j1 in range(11) for j2, j3 in itertools.combinations([j for j in range(11) if j != j1], 2)]
    else:
        As = [[88 * d, 88 * d, 88 * i2, 88 * i3] for d in range(7) for i2, i3 in itertools.combinations([i for i in range(7) if i != d], 2)]
        Cs = [[56 * j for j in J] for J in itertools.combinations(range(11), 4)]
    for A in As:
        for C in Cs:
            E = (sum(A) + sum(C)) % NN
            m0 = ((-E) % NN) // 4
            for k in range(4):
                mu = (m0 + 154 * k) % NN
                Cm = [(mu + x) % NN for x in C]
                key = (tuple(sorted(A)), tuple(sorted(Cm)))
                if key not in seen:
                    seen.add(key)
                    out.append((A, Cm, key))
    return out


def canon(key):
    A, C = key
    return min((tuple(sorted(x * t % NN for x in A)), tuple(sorted(x * t % NN for x in C))) for t in UNITS)


def choice_list(typ, A, C):
    out = []
    for sgn in (0, 308):
        for k in range(4):
            ta, tc0 = (A[k], C[0]) if typ == 468 else (A[0], C[k])
            tc = (tc0 + sgn) % NN
            lam = (ta + tc) % NN
            e1 = [(lam + x - ta) % NN for x in A if x != ta]
            e1 += [0] * (3 - len(e1))
            e2 = [(lam + (x + sgn) - tc) % NN for x in C if (x + sgn) % NN != tc]
            e2 += [0] * (3 - len(e2))
            out.append((k, sgn, ta, tc0, lam, e1, e2))
    return out


def valid(ch, M):
    k, sgn, ta, tc0, lam, e1, e2 = ch
    if lam % M == 0:
        return False, 'lambda = 1'
    if any((308 - x - y) % M == 0 for x in e1 for y in e2):
        return False, 'reducible rank-3 data'
    k1 = int(any(x % M == 0 for x in e1))
    k2 = int(any(y % M == 0 for y in e2))
    tau = (308 + lam) % M
    delta = (sum(e2) - sum((308 - x) for x in e1)) % M
    dl = 2 if tau == 0 else (1 if tau == delta else 0)
    if k1 + k2 + dl != 2:
        return False, 'MC dimension != 4'
    return True, (k1, k2, dl)


def scott(typ, A, C, M, l):
    """Scott's lemma mod P: alpha*gamma = sigma with geometric multiplicities summing to >= 5"""
    da = A[0] % M if typ == 648 else None
    dc = C[0] % M if typ == 468 else None
    sig = [0] if l == 2 else [0, 308 % M]
    for x in set(v % M for v in A):
        ga = 2 if (typ == 648 and x == da) else 1
        for y in set(v % M for v in C):
            gc = 2 if (typ == 468 and y == dc) else 1
            for s in sig:
                if (x + y - s) % M == 0 and ga + gc + 2 >= 5:
                    return True
    return False


def mcscott(typ, members, M):
    for A, C, key in members:
        if typ == 468:
            d = next(x for x in C if C.count(x) == 2)
            A2, C2 = A, [d, d] + [x for x in C if x != d]
        else:
            d = next(x for x in A if A.count(x) == 2)
            A2, C2 = [d, d] + [x for x in A if x != d], C
        for ch in choice_list(typ, A2, C2):
            k, sgn, ta, tc0, lam, e1, e2 = ch
            if lam % M == 0 or (lam - 308) % M == 0:
                continue
            if any((x + y - 308) % M == 0 for x in e1 for y in e2):
                return True
    return False


def main():
    summ = {}
    for line in open(sys.argv[1]):
        if line.startswith('#'):
            continue
        f = line.split()
        typ, rep, g = int(f[0]), tuple(map(int, f[3:11])), int(f[11])
        mods = [tuple(map(int, x.split(','))) for x in f[12:20]]
        key = (tuple(sorted(rep[:4])), tuple(sorted(rep[4:])))
        summ[(typ, canon(key))] = (g, mods)
    for typ in (468, 648):
        D = data(typ)
        # characteristic 0: signatures of the 8 choices (compare with round41_en_c1norm.cpp classify)
        sig0 = {}
        nondeg = 0
        orbit_of = {}
        for A, C, key in D:
            if typ == 468:
                d = next(x for x in C if C.count(x) == 2)
                C2 = [d, d] + [x for x in C if x != d]
                A2 = A
            else:
                d = next(x for x in A if A.count(x) == 2)
                A2 = [d, d] + [x for x in A if x != d]
                C2 = C
            chs = choice_list(typ, A2, C2)
            vs = [valid(ch, NN) for ch in chs]
            s = '|'.join('ok' if v[0] else v[1] for v in vs)
            if any(v[0] for v in vs):
                nondeg += 1
            else:
                sig0[s] = sig0.get(s, 0) + 1
            orbit_of[key] = canon(key)
        print(f'type {typ}: distinct data {len(D)}, with a valid choice (char 0, formulas) {nondeg}; signatures of the others:')
        for s, c in sorted(sig0.items()):
            print(f'   {c:6d}  {s}')
        for l, M in ((2, 77), (7, 88), (11, 56)):
            classes = {}
            for A, C, key in D:
                rk = (tuple(sorted(x % M for x in A)), tuple(sorted(x % M for x in C)))
                classes.setdefault(rk, []).append((A, C, key))
            stat = {'norm': 0, 'scott': 0, 'mcscott': 0, 'open': 0}
            opens = []
            for rk, members in classes.items():
                done = False
                for A, C, key in members:
                    if typ == 468:
                        d = next(x for x in C if C.count(x) == 2)
                        A2, C2 = A, [d, d] + [x for x in C if x != d]
                    else:
                        d = next(x for x in A if A.count(x) == 2)
                        A2, C2 = [d, d] + [x for x in A if x != d], C
                    info = summ.get((typ, orbit_of[key]))
                    if info is None:
                        continue  # degenerate orbit in characteristic 0
                    g, mods = info
                    li = {2: 0, 7: 1, 11: 2}[l]
                    if all(mo[li] == 0 for mo in mods):
                        continue  # l divides every norm of this orbit
                    for ch in choice_list(typ, A2, C2):
                        v0, vl = valid(ch, NN), valid(ch, M)
                        if v0[0] and vl[0]:
                            done = True
                            break
                    if done:
                        break
                if done:
                    stat['norm'] += 1
                    continue
                A, C, key = members[0]
                if typ == 468:
                    d = next(x for x in C if C.count(x) == 2)
                    A2, C2 = A, [d, d] + [x for x in C if x != d]
                else:
                    d = next(x for x in A if A.count(x) == 2)
                    A2, C2 = [d, d] + [x for x in A if x != d], C
                if scott(typ, A2, C2, M, l):
                    stat['scott'] += 1
                elif l != 2 and mcscott(typ, members, M):
                    stat['mcscott'] += 1
                else:
                    stat['open'] += 1
                    opens.append(rk)
            print(f'  characteristic {l} (z of order {M}): local data {len(classes)}: excluded by a norm {stat["norm"]}, '
                  f'reducible by Scott {stat["scott"]}, by MC + Scott in rank 3 {stat["mcscott"]}, open {stat["open"]}')
            for rk in opens[:10]:
                print('     open:', rk)


if __name__ == '__main__':
    main()
