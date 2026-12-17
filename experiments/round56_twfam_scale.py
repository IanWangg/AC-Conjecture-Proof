#!/usr/bin/env python3
"""Round 56 twfam: members at scale.  From a base member w of W_t (with third partner t2, or none) build many further
members by INSERTION, w' = cred(w . n), with
        n = g [[u T u^-1, v t v^-1], z t2 z^-1] g^-1   in  N_T  cap  N_t  cap  N3  cap  [F2, F2]
(n = g [u T u^-1, v t v^-1] g^-1 when there is no third partner), u, v, z, g random short words.  Then w' is again a member
with the same partners: w' = w mod N_T (so w' in C5), mod N_t (so phi(w') in C5), mod N3 (so beta(w') in C_P'), and
ab w' = ab w (Lemma K; the keys of every member are re-checked by the Round 53 library, a sample by all three
implementations through round53_twfam_verify.py).
Each member is ranked by its first separating prime for the pairs t2/T, t2/t, t/T, using the SL(2,p) / PSL(2,p) search of
round52_twfam_sep_np.py / round55_twfam_sepfast.py (one (A, B) per trace triple, A = [[0,-1],[1,s]]): the base word is
evaluated ONCE per prime for all pairs, and each member costs only the evaluation of its short insertion
(w'(A,B) is conjugate to w(A,B) n(A,B)).
Output: one line per member  RANK name |w'| first-primes (t2/T, t2/t, t/T) reps-per-prime; MAT lines (same format as
round55_twfam_sepfast.py, checked by experiments/round36_coord_sepcheck.py) for the members listed in --cert.
usage: python3 experiments/round56_twfam_scale.py BASEFILE T2|- N SEED PMAX OUTPREFIX [--frames SPEC ...] [--ins K]
       (BASEFILE: last token of the first non-comment line is the word; T2 = '-' for a member without third partner;
        --ins K: K insertions per member (default 1))"""
import sys, os, time, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import red, cred, inv, apply, ab, member, PHI, C5, C7, in_normal
from round55_twfam_sepfast import pairs, evalw_blocks, evalw_fast, evalw_slow, mulv, primes

T = 'xxxxxyy'; t = 'XYYYXyy'


def comm(a, b): return red(a + b + inv(a) + inv(b))


def rword(rng, lmax):
    L = rng.randint(0, lmax)
    w = ''
    while len(w) < L:
        c = rng.choice('xXyY')
        w = red(w + c)
    return w


def insertion(rng, t2, lmax=3):
    u, v, z, g = (rword(rng, lmax) for _ in range(4))
    a = red(u + T + inv(u)); b = red(v + t + inv(v))
    n = comm(a, b)
    if t2:
        c = red(z + t2 + inv(z))
        n = comm(n, c) if rng.random() < 0.5 else comm(c, n)
    return red(g + n + inv(g))


def keys_ok(w, t2, specs):
    if not (member(w, C5, 'rho5') and member(apply(PHI, w), C5, 'rho5')): return False
    for sp in specs:
        _, X, Y, IX, IY, Pp = sp.split(':')
        c = C5 if Pp == '5' else C7
        if not member(cred(apply((X, Y), w)), c, 'rho5' if Pp == '5' else 'rho7'): return False
    return True


def main():
    a = sys.argv[1:]
    base_file, t2, N, seed, pmax, outp = a[0], a[1], int(a[2]), int(a[3]), int(a[4]), a[5]
    t2 = '' if t2 == '-' else t2
    specs = a[a.index('--frames') + 1:] if '--frames' in a else []
    specs = [s for s in specs if not s.startswith('--')]
    K = int(a[a.index('--ins') + 1]) if '--ins' in a else 1
    certn = int(a[a.index('--cert') + 1]) if '--cert' in a else 5
    w = None
    for ln in open(base_file):
        if ln.strip() and not ln.startswith('#'):
            w = cred(ln.split()[-1]); break
    rng = random.Random(seed)
    ins = []
    for i in range(N):
        n = ''
        for _ in range(K): n = red(n + insertion(rng, t2))
        ins.append(n)
    # membership of every insertion member (library keys) -- the insertions lie in N_T cap N_t cap N3 cap [F,F]
    t0 = time.time()
    bad = 0
    for n in ins:
        assert in_normal(n, 5) and in_normal(apply(PHI, n), 5), 'insertion not in N_T cap N_t'
        for sp in specs:
            _, X, Y, IX, IY, Pp = sp.split(':')
            assert in_normal(cred(apply((X, Y), n)), int(Pp)), 'insertion not in N3'
    base_ok = keys_ok(w, t2, specs)
    sample = [0, N - 1] if N > 1 else [0]
    samp_ok = all(keys_ok(cred(w + ins[i]), t2, specs) for i in sample)
    log = open(outp + '.log', 'w')
    def out(s):
        print(s, flush=True); log.write(s + '\n'); log.flush()
    out(f'# base {base_file}: |w| = {len(w)}, ab = {ab(w)}, t2 = {t2 or "-"}, frames {len(specs)}; keys of base {base_ok}; '
        f'every insertion lies in N_T cap N_t' + (' cap N3' if t2 else '') + f' (checked); sample members keys {samp_ok} '
        f'({time.time() - t0:.1f}s)')
    prs = ([(t2, T), (t2, t)] if t2 else []) + [(t, T)]
    first = [dict() for _ in range(N)]
    reps = [[] for _ in range(N)]
    cert = open(outp + '.mat', 'w')
    certset = set(range(min(certn, N)))
    active = list(range(N))
    for p in primes(3, pmax):
        if not active: break
        t1 = time.time()
        A, B = pairs(p)
        Wm = evalw_blocks(w, A, B, p, k=6 if len(A) < 20000 else 5)
        trs = {}
        for wd in set(x for pr in prs for x in pr):
            q = evalw_slow(wd, A, B, p).T
            trs[wd] = (q[0] + q[3]) % p
        still = []
        for i in active:
            M = mulv(Wm, evalw_fast(ins[i], A, B, p), p).T if ins[i] else Wm.T
            isI = (M[0] == 1) & (M[1] == 0) & (M[2] == 0) & (M[3] == 1)
            ismI = (M[0] == p - 1) & (M[1] == 0) & (M[2] == 0) & (M[3] == p - 1)
            idx = np.nonzero(isI | ismI)[0]
            reps[i].append((p, len(idx)))
            for (u, v) in prs:
                if (u, v) in first[i]: continue
                tu, tv = trs[u][idx], trs[v][idx]
                sepS = isI[idx] & (tu != tv)
                sepP = (tu != tv) & (tu != (p - tv) % p)
                hit = np.nonzero(sepS | sepP)[0]
                if len(hit):
                    k = hit[0]; j = idx[k]
                    kind = 'S' if sepS[k] else 'P'
                    first[i][(u, v)] = (p, kind)
                    if i in certset:
                        cert.write(f'MAT {outp.split("/")[-1]}_{i} {cred(w + ins[i])} {u} {v} {kind} {p} '
                                   f'{",".join(map(str, A[j]))} {",".join(map(str, B[j]))}  # tr u = {tu[k]}, tr v = {tv[k]}\n')
            if len(first[i]) < len(prs): still.append(i)
        out(f'# p = {p}: {len(A)} pairs; {len(active)} members tested, {len(active) - len(still)} fully separated now, '
            f'{len(still)} remain ({time.time() - t1:.1f}s)')
        active = still
    cert.close()
    # ranking
    def key(i):
        return tuple(-(first[i].get(pr, (10 ** 6, ''))[0]) for pr in prs)
    order = sorted(range(N), key=lambda i: (min(key(i)), key(i)))
    for i in order:
        fp = ' '.join(f'{first[i][pr][0]}{first[i][pr][1]}' if pr in first[i] else 'none' for pr in prs)
        out(f'RANK {i} |w| = {len(cred(w + ins[i]))} first ({"/".join(u + "|" + v for (u, v) in prs)}) = {fp} '
            f'reps {",".join(f"{p}:{n}" for (p, n) in reps[i])}')
    with open(outp + '.ins', 'w') as f:
        for i, n in enumerate(ins): f.write(f'INS {i} {n}\n')
    log.close()


if __name__ == '__main__':
    main()
