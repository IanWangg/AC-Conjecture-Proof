#!/usr/bin/env python3
"""Round 45 (track thick): validate the polynomial tester round45_thick_test.cpp against lineage W's exhaustive
paired-rotation tester (experiments/thickening_rotations.cpp) on
  (A) every pair of cyclically reduced words with total length <= NMAX, up to rotation, inversion, interchange of
      the words and the 8 signed letter permutations (all pairs, not only presentations of the trivial group);
  (B) RANDOM pairs with total length in [NMAX+1, RMAX] (seeded), kept only when W's enumeration finishes within
      its budget (cases with INCOMPLETE are dropped, never counted as agreement).
Every positive of the new tester carries a rotation witness, re-checked by round45_thick_witness_check.py.

Usage: python3 -B round45_thick_validate.py NEWBIN WBIN WORKDIR NMAX RMAX NRANDOM SEED BUDGET OUT.json
"""
import json
import os
import random
import subprocess
import sys

L = 'xXyY'
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
PERMS = []
for sw in (0, 1):
    for ex in (0, 1):
        for ey in (0, 1):
            ix = ('y' if sw else 'x')
            iy = ('x' if sw else 'y')
            if ex:
                ix = INV[ix]
            if ey:
                iy = INV[iy]
            PERMS.append({'x': ix, 'X': INV[ix], 'y': iy, 'Y': INV[iy]})


def cyc_words(n):
    out = []

    def rec(w):
        if len(w) == n:
            if INV[w[-1]] != w[0]:
                out.append(w)
            return
        for c in L:
            if w and INV[w[-1]] == c:
                continue
            rec(w + c)
    rec('')
    return out


def canon_cyc(w):
    iw = ''.join(INV[c] for c in reversed(w))
    return min(min(w[i:] + w[:i] for i in range(len(w))), min(iw[i:] + iw[:i] for i in range(len(iw))))


def key(a, b):
    best = None
    for p in PERMS:
        aa = canon_cyc(''.join(p[c] for c in a))
        bb = canon_cyc(''.join(p[c] for c in b))
        k = tuple(sorted([aa, bb], key=lambda s: (len(s), s)))
        if best is None or k < best:
            best = k
    return best


def rand_word(rng, n):
    while True:
        w = ''
        for _ in range(n):
            choices = [c for c in L if not (w and INV[w[-1]] == c)]
            w += rng.choice(choices)
        if INV[w[-1]] != w[0]:
            return w


def main():
    newbin, wbin, work, nmax, rmax, nrand, seed, budget, out = sys.argv[1:10]
    nmax, rmax, nrand, seed, budget = int(nmax), int(rmax), int(nrand), int(seed), int(budget)
    os.makedirs(work, exist_ok=True)
    pairs = set()
    words_by_len = {n: cyc_words(n) for n in range(1, nmax)}
    for tot in range(2, nmax + 1):
        for a in range(1, tot // 2 + 1):
            b = tot - a
            for w1 in words_by_len[a]:
                for w2 in words_by_len[b]:
                    pairs.add(key(w1, w2))
    exh = sorted(pairs)
    rng = random.Random(seed)
    rnd = set()
    while len(rnd) < nrand:
        tot = rng.randint(nmax + 1, rmax)
        a = rng.randint(1, tot - 1)
        k = key(rand_word(rng, a), rand_word(rng, tot - a))
        if k not in pairs:
            rnd.add(k)
    rnd = sorted(rnd)
    allp = [('exh', p) for p in exh] + [('rnd', p) for p in rnd]
    tsv = os.path.join(work, 'val.tsv')
    with open(tsv, 'w') as f:
        for _, (a, b) in allp:
            f.write(a + '\t' + b + '\n')
    wout = os.path.join(work, 'val_w.jsonl')
    subprocess.run([wbin, '--batch', tsv, wout, str(budget)], check=True, capture_output=True)
    wres = [json.loads(l) for l in open(wout)]
    r = subprocess.run([newbin, '--tsv'], stdin=open(tsv), capture_output=True, text=True, check=True)
    nres = r.stdout.splitlines()
    with open(os.path.join(work, 'val_new.txt'), 'w') as f:
        f.write(r.stdout)
    assert len(wres) == len(nres) == len(allp)
    stats = {'exh': {'pairs': 0, 'agree_pos': 0, 'agree_neg': 0, 'disagree': 0, 'w_incomplete': 0},
             'rnd': {'pairs': 0, 'agree_pos': 0, 'agree_neg': 0, 'disagree': 0, 'w_incomplete': 0}}
    disagreements = []
    for (kind, (a, b)), wr, nr in zip(allp, wres, nres):
        s = stats[kind]
        s['pairs'] += 1
        nst = nr.split()[0]
        if wr['status'] == 'INCOMPLETE':
            s['w_incomplete'] += 1
            continue
        if wr['status'] == nst:
            s['agree_pos' if nst == 'PLANAR_COMPATIBLE' else 'agree_neg'] += 1
        else:
            s['disagree'] += 1
            disagreements.append([a, b, wr['status'], nst])
    res = {'nmax': nmax, 'rmax': rmax, 'nrandom': nrand, 'seed': seed, 'w_budget': budget, 'stats': stats,
           'disagreements': disagreements[:50]}
    json.dump(res, open(out, 'w'), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == '__main__':
    main()
