#!/usr/bin/env python3
"""Round 51 en, report §1.5 (remark after Lemma 1.8) and §1.7 (hypothesis E+), plus the alignment check of Lemma 1.9(c).
(a) For every word V of a slice file, compare the left-to-right literal flags of copy 3 of V^5 (the criterion of
    round51_en_clit.py = forward notion of Lemma 1.8) with the right-to-left flags (left-to-right flags of the inverse word).
    They differ on many words (x y x: the second x is left-to-right literal only), so the c-literal notion used in the report is
    the forward one, not "both boundary edges crossed exactly once".
(b) E+(n): V has an x-run containing >= 2 c-literal x and an X-run containing >= 2 c-literal X (forward notion).
(c) with --align N1 N2: the syllable images of x and X occur in the cyclic syllable word T(n) only at period-aligned positions
    of the stretch P+^(n-2), resp. P-^(n-3), for N1 <= n <= N2.
usage: round51_en_bidir.py SLICE [SLICE ...] | round51_en_bidir.py --align N1 N2"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round51_en_clit import literal_flags, runs_of, INV, IMGS


def flags_lr(V):
    m = len(V); lit, _ = literal_flags(V * 5)
    return [lit[2 * m + j] for j in range(m)]


def flags_rl(V):
    m = len(V); Vi = ''.join(INV[c] for c in reversed(V))
    f = flags_lr(Vi)
    return [f[m - 1 - j] for j in range(m)]


def T(n):
    Pp, Pm = [3, 5, 2, 5, 3, 5], [5, 2, 5, 3, 5, 2]
    J1, J2 = [3, 5, 4, 5, 3, 5, 2], [5, 2, 5, 3, 5, 4, 5, 3, 5]
    return Pp * (n - 2) + J1 + Pm * (n - 3) + J2, 6 * (n - 2), 6 * (n - 2) + 7


def align(N1, N2):
    ok = True
    for n in range(N1, N2 + 1):
        t, lenp, base = T(n); L = len(t)
        for c, good in (('x', {6 * k for k in range(n - 2)}), ('X', {base + 6 * k for k in range(n - 3)})):
            im = list(IMGS[c]); occ = {p for p in range(L) if all(t[(p + i) % L] == im[i] for i in range(6))}
            if occ != good: ok = False; print(f"n={n} letter {c}: occurrences {sorted(occ - good)} not aligned / {sorted(good - occ)} missing")
    print(f"alignment check n={N1}..{N2}: {'all occurrences of the x- and X-images in T(n) are period-aligned stretch positions' if ok else 'FAILED'}")


def main():
    if sys.argv[1] == '--align':
        align(int(sys.argv[2]), int(sys.argv[3])); return
    for fn in sys.argv[1:]:
        t0 = time.time()
        A = [l.split()[0] for l in open(fn) if l.strip()]
        diff = 0; eplus = 0; dist = {}
        for V in A:
            a, b = flags_lr(V), flags_rl(V)
            if a != b: diff += 1
            rs, rid = runs_of(V)
            cnt = {}
            for j, c in enumerate(V):
                if a[j]: cnt[rid[j]] = cnt.get(rid[j], 0) + 1
            bx = max([cnt[r] for r in cnt if rs[r][1] == 'x'] or [0])
            bX = max([cnt[r] for r in cnt if rs[r][1] == 'X'] or [0])
            if bx >= 2 and bX >= 2: eplus += 1
            k = (min(bx, 3), min(bX, 3)); dist[k] = dist.get(k, 0) + 1
        print(f"{os.path.basename(fn)}: words {len(A)}; words with forward flags != backward flags: {diff}; E+ holds: {eplus}; "
              f"(max c-literal x in one run, same for X), capped at 3: {sorted(dist.items())}  [{time.time()-t0:.0f} s]", flush=True)


if __name__ == '__main__':
    main()
