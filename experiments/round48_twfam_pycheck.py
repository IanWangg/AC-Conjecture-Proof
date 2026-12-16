#!/usr/bin/env python3
"""Round 48 twfam: independent Python re-check of round48_twfam_fastcert.c orbit certificates
(research/round-48-twfam.md, section 2).

For a sample of the 'G m n s ...' lines of a fastcert output file (all orbits with a hit whose ||g|| <= MAXELL, plus
NSAMPLE random others with ||g|| <= MAXELL), everything is recomputed with the Round 46/47 Python code, not the C code:
  * the basis (gam_u, dlt_u) by R46's Stern-Brocot prim_basis, g = rho(gam_u), h = rho(dlt_u), cyclic reduction
    g = t g~ t^-1 (R47 conj_reduce), w' = w(BX, BY) with (BX, BY) = R46 inverse_aut of prim_basis(ab w);
  * Lemma G* thresholds in both directions by R47's lemma_gstar (one margin per connector, M searched from
    |c|/ell + 2 upwards, i.e. a different rule from the C program, so the windows differ);
  * every k of the Python window [-k0-, k0+] (k = 0..9 for elliptic g): either a finite quotient from the header of
    the C file separates (cycle type of pi(W_k) != cycle type of pi(rho(c5)); the permutations are re-checked here:
    a^5 = b^2 = 1, target cycle types recomputed), or W_k is evaluated exactly and tested for a hit (R47 is_hit);
  * beyond the window the Lemma G* formula is >= 2 ell (#twisted blocks) > 34 (asserted at the thresholds);
  * the hit set (k, eps) is compared with the C file's 'H' lines for the orbit.
usage: python3 round48_twfam_pycheck.py TAG FILE NSAMPLE SEED [MAXELL [NHIT]]  (NHIT: random subsample of the hit orbits)
"""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred, ab
from round46_twfam_gbar import mul, ginv, gpow, rho, evalw, tlen, prim_basis, inverse_aut, check_inverse
from round46_twfam_orbitdrv import word
from round47_twfam_effc5 import is_hit, lemma_gstar, conj_reduce, TARGET, RC5

sys.setrecursionlimit(10000)


def pimg(g, a, b, cache=None):
    """image of the Gbar element g (syllables: 0 = b, e = a^e) under x -> a, y -> b (right action)"""
    d = len(a)
    apow = [list(range(d))]
    for e in range(1, 5):
        apow.append([a[i] for i in apow[-1]])
    p = list(range(d))
    for s in g:
        q = b if s == 0 else apow[s]
        p = [q[i] for i in p]
    return p


def pinv(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return r


def ctype(p):
    seen, ct = [False] * len(p), []
    for i in range(len(p)):
        if not seen[i]:
            l, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            ct.append(l)
    return tuple(sorted(ct))


def read_reps(fn):
    reps = []
    for ln in open(fn):
        if ln.startswith('# Q'):
            t = ln.split()
            a = [int(v) for v in t[4][2:].split(',')]
            b = [int(v) for v in t[5][2:].split(',')]
            d = len(a)
            ap = list(range(d))
            for _ in range(5):
                ap = [a[i] for i in ap]
            assert ap == list(range(d)) and [b[b[i]] for i in range(d)] == list(range(d)), 'not an action of Z/5*Z/2'
            reps.append((a, b, ctype(pimg(RC5, a, b))))
    return reps


def main():
    tag, fn, nsample, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    maxell = int(sys.argv[5]) if len(sys.argv) > 5 else 120
    w = cred(word(tag)) if tag in ('m344', 'm504') else tag
    gam, dlt = prim_basis(ab(w))
    BX, BY = inverse_aut((gam, dlt))
    assert check_inverse((gam, dlt), (BX, BY))
    wp = red(''.join({'x': BX, 'y': BY, 'X': inv_(BX), 'Y': inv_(BY)}[c] for c in w))
    assert red(''.join({'x': gam, 'y': dlt, 'X': inv_(gam), 'Y': inv_(dlt)}[c] for c in wp)) == red(w)
    reps = read_reps(fn)
    rows, hitsC = [], {}
    for ln in open(fn):
        if ln.startswith('G '):
            rows.append(ln.split())
        elif ln.startswith('H '):
            t = ln.split()
            hitsC.setdefault((int(t[1]), int(t[2]), int(t[3])), set()).add((int(t[4]), int(t[6])))
    assert all(r[4] in ('LOX', 'ELL') for r in rows) and not any('NOCERT' in r for r in rows), 'uncertified rows'

    def ell_of(r):
        return int(r[10]) if r[4] == 'LOX' else 0
    cand = [r for r in rows if ell_of(r) <= maxell]
    hitrows = [r for r in cand if int(r[-1]) > 0]
    others = [r for r in cand if int(r[-1]) == 0]
    rnd = random.Random(seed)
    nhit = int(sys.argv[6]) if len(sys.argv) > 6 else len(hitrows)
    hitrows = rnd.sample(hitrows, min(nhit, len(hitrows)))
    sample = hitrows + rnd.sample(others, min(nsample, len(others)))
    bad = nlox = nell = nsep = ndir = 0
    for r in sample:
        m, n, s = int(r[1]), int(r[2]), int(r[3])
        gu, du = prim_basis((m, n))
        g0, h0 = rho(gu), rho(du)
        gt, t = conj_reduce(g0)
        hc = mul(ginv(t), gpow(h0, s), t)
        items = []
        for ch in wp:
            items += {'x': [('g', 1, 0)], 'X': [('g', -1, 0)], 'y': [('c', hc), ('g', 0, 1)],
                      'Y': [('g', 0, -1), ('c', ginv(hc))]}[ch]
        if tlen(g0) == 0:
            nell += 1
            ks = range(10)
            if r[4] != 'ELL':
                bad += 1
                print('ELL/LOX MISMATCH', ' '.join(r))
                continue
        else:
            nlox += 1
            rp, rm = lemma_gstar(items, gt, 1), lemma_gstar(items, gt, -1)
            if rp is None or rm is None:
                print('NOCERT (Python)', ' '.join(r))
                bad += 1
                continue
            (k0p, fp, slope), (k0m, fm, _) = rp, rm
            ntw = sum(1 for it in items if it[0] == 'g' and it[2] != 0)
            assert fp(k0p) > TARGET and fm(-k0m) > TARGET and slope > 0
            ks = range(-k0m, k0p + 1)
        # quotient images of gt, hc
        pre = []
        EMAX = 40
        for (a, b, ct) in reps:
            pg = pimg(gt, a, b)
            pgi = pinv(pg)
            pw = {0: list(range(len(pg)))}
            for e in range(1, EMAX + 1):
                pw[e] = [pg[i] for i in pw[e - 1]]
                pw[-e] = [pgi[i] for i in pw[-e + 1]]
            ph = pimg(hc, a, b)
            phi = pinv(ph)
            pre.append((pw, ph, phi, ct))
        found = set()
        for k in ks:
            sep = False
            for (pw, ph, phi, ct) in pre:
                X = pw[0]
                for it in items:
                    if it[0] == 'g':
                        q = pw[it[1] + k * it[2]]
                    else:
                        q = ph if it[1] == hc else phi
                    X = [q[i] for i in X]
                if ctype(X) != ct:
                    sep = True
                    break
            if sep:
                nsep += 1
                continue
            ndir += 1
            Wk = evalw(wp, gt, mul(hc, gpow(gt, k)))
            if tlen(Wk) == TARGET and is_hit(Wk):
                found.add(k)
        cset = {k for (k, e) in hitsC.get((m, n, s), set())}
        if found != cset or int(r[-1]) != len(found):
            bad += 1
            print('HIT MISMATCH', ' '.join(r), sorted(found), sorted(cset))
    print(f"# pycheck {tag} {os.path.basename(fn)}: {len(rows)} G lines; re-checked in Python (||g|| <= {maxell}): "
          f"{len(hitrows)} orbits with hits + {len(sample) - len(hitrows)} random others ({nlox} loxodromic, {nell} "
          f"elliptic); window k-values separated by a quotient {nsep}, evaluated directly {ndir}; mismatches {bad}")


def inv_(u):
    return ''.join(c.swapcase() for c in reversed(u))


if __name__ == '__main__':
    main()
