#!/usr/bin/env python3
"""Round 51 track thick: PSL(2,q) search for the open D_FAIL orbit t16 (research/round-51-thick.md section 2.4).

    t16 = < x, y, z | xYYxYYY, xxxZXzXZ, xyzXZXzyzXZXz >        (m = 28; capitals are inverses)

Tietze reduction (proved by hand, section 2.4).  Put a = x y^-2.  Relator 1, x y^-2 x y^-3, becomes a^2 y^-1, so
y = a^2 and x = a^5.  Put u = z x z^-1.  Relator 2, x^3 z^-1 x^-1 z x^-1 z^-1, says x^3 = z x z^-1 x z = u x z, so
z = x^-1 u^-1 x^3, and then u = z x z^-1 becomes the braid relation x u x = u x u.  So homomorphisms G -> H are the
pairs (A, U) in H with  X U X = U X U  (X = A^5)  and relator 3 trivial at x = A^5, y = A^2, z = X^-1 U^-1 X^3.

Search in PSL(2,q), q prime (exhaustive for non-trivial images, given the reduction): a non-trivial image of the
perfect group G is not solvable, so A is not +-I, X = A^5 is not +-I and <X, U> is irreducible (a common line of
X, U is an eigenline of X, hence fixed by A).  Then P = XUX satisfies P X P^-1 = +-U and P U P^-1 = +-X, so P^2 is
central, P^2 = -I (P = +-I would make U = +-X^-2 and the image cyclic), tr P = 0, and with the lift tr U = tr X = s
this gives tr(XU) = 1 when s != 0, and tr(XU) = +-1 when s = 0 (then X, U are involutions with (XU)^3 = 1).
A is conjugate to the companion matrix [[0,-1],[1,t]]; U = [[al, be], [ga, s - al]] with det 1 and tr(XU) = c is a
quadratic in be for each al.  tr(XU) = S4(t) tr(AU) - S3(t) s fixes tr(AU), so for an irreducible character all
solutions are conjugate under the centralizer of A and testing a few solutions per (t, c) decides the pair.
Every reported image is re-checked on the ORIGINAL three relators here and by round48_thick_permcheck.py.

Usage: python3 -I -B experiments/round51_thick_t16.py QMIN QMAX [--all]
Output (stdout): "key<TAB>QUOT PSL(2,q) IMG P_x ; P_y ; P_z" for the first q found (all q with --all); stderr: progress.
"""
import sys

KEY = 'xYYxYYY,xxxZXzXZ,xyzXZXzyzXZXz'


def mul(a, b, q):
    return ((a[0] * b[0] + a[1] * b[2]) % q, (a[0] * b[1] + a[1] * b[3]) % q,
            (a[2] * b[0] + a[3] * b[2]) % q, (a[2] * b[1] + a[3] * b[3]) % q)


def inv(a, q):
    return (a[3], (-a[1]) % q, (-a[2]) % q, a[0])


def pw(a, n, q):
    if n < 0:
        a, n = inv(a, q), -n
    r = (1, 0, 0, 1)
    while n:
        if n & 1:
            r = mul(r, a, q)
        a = mul(a, a, q)
        n >>= 1
    return r


def pm_i(a, q):
    return a[1] == 0 and a[2] == 0 and a[0] == a[3] and a[0] in (1, q - 1)


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def word(w, im, q):
    m = (1, 0, 0, 1)
    for ch in w:
        g = im[ch.lower()]
        m = mul(m, g if ch.islower() else inv(g, q), q)
    return m


def perm(m, q):
    n = q + 1
    img = []
    for i in range(1, n + 1):
        u, v = (i - 1, 1) if i <= q else (1, 0)
        nu, nv = (u * m[0] + v * m[2]) % q, (u * m[1] + v * m[3]) % q
        img.append(nu * pow(nv, q - 2, q) % q + 1 if nv else q + 1)
    seen, cyc = [False] * (n + 1), []
    for i in range(1, n + 1):
        if not seen[i] and img[i - 1] != i:
            c, j = [], i
            while not seen[j]:
                seen[j] = True
                c.append(j)
                j = img[j - 1]
            cyc.append('(' + ','.join(map(str, c)) + ')')
    return ''.join(cyc) if cyc else '()'


def search_q(q, rels):
    sq = {}
    for v in range(q):
        sq.setdefault(v * v % q, v)
    inv2 = pow(2, q - 2, q)
    tested = 0
    for t in range(q):
        A = (0, q - 1, 1, t)
        X = pw(A, 5, q)
        if X[1] == 0:                     # X scalar (X = f A + g I with f = 0)
            continue
        s = (X[0] + X[3]) % q
        Xi = inv(X, q)
        X3 = pw(X, 3, q)
        for c in ((1,) if s else (1, q - 1)):
            found = 0
            for al in range(q):
                K = (c - X[3] * s - (X[0] - X[3]) * al) % q
                D = (K * K - 4 * X[2] * X[1] * (al * (s - al) - 1)) % q
                if D not in sq:
                    continue
                r = sq[D]
                for be in {(K + r) * inv2 * pow(X[2], q - 2, q) % q, (K - r) * inv2 * pow(X[2], q - 2, q) % q}:
                    ga = (K - X[2] * be) * pow(X[1], q - 2, q) % q
                    U = (al, be, ga, (s - al) % q)
                    if (al * (s - al) - be * ga) % q != 1:
                        continue
                    kappa = (t * t + s * s + ((A[0] * U[0] + A[1] * U[2] + A[2] * U[1] + A[3] * U[3]) % q) ** 2
                             - t * s * ((A[0] * U[0] + A[1] * U[2] + A[2] * U[1] + A[3] * U[3]) % q) - 2) % q
                    if kappa == 2:                # reducible character: solvable image, skip
                        continue
                    found += 1
                    tested += 1
                    im = {'x': X, 'y': pw(A, 2, q), 'z': mul(mul(Xi, inv(U, q), q), X3, q)}
                    if all(pm_i(word(w, im, q), q) for w in rels) and not all(pm_i(im[g], q) for g in 'xyz'):
                        return im, tested
                if found >= 3:
                    break
    return None, tested


def main():
    qmin, qmax = int(sys.argv[1]), int(sys.argv[2])
    every = '--all' in sys.argv[3:]
    rels = KEY.split(',')
    for q in range(max(qmin, 3), qmax + 1):
        if not is_prime(q):
            continue
        im, tested = search_q(q, rels)
        print('# q=%d irreducible candidates tested %d: %s' % (q, tested, 'FOUND' if im else 'none'), file=sys.stderr)
        if im:
            print(KEY + '\tQUOT PSL(2,%d) IMG ' % q + ' ; '.join(perm(im[g], q) for g in 'xyz'))
            sys.stdout.flush()
            if not every:
                return


if __name__ == '__main__':
    main()
