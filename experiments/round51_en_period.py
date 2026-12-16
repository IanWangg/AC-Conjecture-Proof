#!/usr/bin/env python3
"""Round 51 en §1.5/§1.7 (research/round-51-en.md): the periodic regime of the left-to-right reduction of phi(V^N).
For every word V of a slice file: the literal flags of copy 3 of V^5 (the c-literal criterion of round51_en_clit.py) equal the
flags of every copy k = 3..N-2 of V^N (N = 11), and the per-copy loss of copies 3..N-2 (weight of the copy's syllables minus the
weight they leave on the final stack, merged entries attributed to their creator copy) is constant; the cyclic loss
Lambda_cyc = w(V) - K is printed for comparison.
Second part (Lemma 1.14 as proved, copies 2..N): the runs of copies 2..N (operation kind and height relative to the stack size
at the start of the copy) are identical, the weight increment of every copy >= 2 is the cyclic weight K of phi(V), the deepest
pre-existing entry that is ever on top during a copy k+1 >= 2 lies at depth E with weight(top E entries) <= Lambda/2 + 2, and the
flags of copies 2..N-1 of V^N equal the copy-3 flags of V^5.
Third part (Lemma 1.16): for every c-literal letter of V, the rotation V' of V that starts right after it has a clean linear
reduction -- N(phi(V')) is cyclically reduced (its end syllables lie in different factors) of weight K, and the linear literal
flags of V' are the c-literal flags, rotated.
usage: round51_en_period.py SLICE [SLICE ...]"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round51_en_clit import literal_flags, IMGS, wt, cyc_weight, LW

def main():
    N = 11
    for fn in sys.argv[1:]:
        t0 = time.time()
        A = [l.split()[0] for l in open(fn) if l.strip()]
        bad_flags = 0; bad_period = 0
        for V in A:
            m = len(V)
            f5, _ = literal_flags(V * 5)
            fN, _ = literal_flags(V * N)
            ref = f5[2 * m:3 * m]
            if any(fN[k * m:(k + 1) * m] != ref for k in range(2, N - 2)): bad_flags += 1
            # per-copy depth profile periodicity: stack size after each copy grows by a constant in the middle
            st = []; sizes = []
            for k in range(N):
                for c in V:
                    for s in IMGS[c]:
                        if st and ((st[-1] == 5) == (s == 5)):
                            if s == 5: st.pop()
                            else:
                                e = (st[-1] + s) % 5; st.pop()
                                if e: st.append(e)
                        else: st.append(s)
                sizes.append(sum(wt(s) for s in st))
            d = [sizes[k + 1] - sizes[k] for k in range(2, N - 2)]
            if len(set(d)) != 1: bad_period += 1
        print(f"{os.path.basename(fn)}: words {len(A)}; copy-3 flags of V^5 != copy-k flags of V^{N} (some 3 <= k <= {N-2}): {bad_flags}; "
              f"weight increment per copy not constant on copies 3..{N-2}: {bad_period}  [{time.time()-t0:.0f} s]", flush=True)
        strong(fn, A, N)
        cleanrot(fn, A)


def run_copies(V, N):
    """left-to-right reduction of phi(V^N); per copy: list of (kind, height relative to the size at the start of the copy),
    the stack weight after the copy, and the deepest pre-existing entry that is on top during the copy (depth from the top
    of the stack at the start of the copy, and the weight of the top E entries)"""
    st = []; runs = []; wts = []; exam = []
    for k in range(N):
        h0 = len(st); top0 = list(st); ops = []; low = h0
        for c in V:
            for s in IMGS[c]:
                if st:
                    low = min(low, len(st))
                if st and ((st[-1] == 5) == (s == 5)):
                    if s == 5:
                        st.pop(); ops.append(('c', len(st) - h0))
                    else:
                        e = (st[-1] + s) % 5; st.pop()
                        if e:
                            st.append(e); ops.append(('m', len(st) - h0))
                        else:
                            ops.append(('c', len(st) - h0))
                else:
                    st.append(s); ops.append(('p', len(st) - h0))
        if st:
            low = min(low, len(st))
        E = h0 - low + 1 if h0 else 0          # depth of the deepest entry of the old stack that was on top
        exam.append((E, sum(wt(t) for t in top0[len(top0) - E:]) if E else 0))
        runs.append(ops); wts.append(sum(wt(t) for t in st))
    return runs, wts, exam


def strong(fn, A, N):
    t0 = time.time()
    bad_run = bad_inc = bad_exam = bad_flag2 = 0; maxE = 0; maxEw = 0; maxratio = 0.0
    for V in A:
        m = len(V)
        runs, wts, exam = run_copies(V, N)
        K = cyc_weight(literal_flags(V)[1])
        lam = sum(LW[c] for c in V) - K
        if any(runs[k] != runs[1] for k in range(2, N)): bad_run += 1
        if any(wts[k] - wts[k - 1] != K for k in range(1, N)): bad_inc += 1
        for k in range(1, N):
            E, Ew = exam[k]
            maxE = max(maxE, E); maxEw = max(maxEw, Ew)
            if Ew > lam / 2 + 2: bad_exam += 1
        f5, _ = literal_flags(V * 5)
        fN, _ = literal_flags(V * N)
        ref = f5[2 * m:3 * m]
        if any(fN[k * m:(k + 1) * m] != ref for k in range(1, N - 1)): bad_flag2 += 1
    print(f"  strong (copies 2..{N}): runs not identical: {bad_run}; increment != K: {bad_inc}; "
          f"weight(top E) > Lambda/2 + 2: {bad_exam}; copy-k flags (2 <= k <= {N-1}) != c-literal flags: {bad_flag2}; "
          f"max E {maxE}, max weight(top E) {maxEw}  [{time.time()-t0:.0f} s]", flush=True)

def cleanrot(fn, A):
    t0 = time.time()
    rots = bad_shape = bad_flags = 0
    for V in A:
        m = len(V)
        f5, st1 = literal_flags(V * 5)
        cl = f5[2 * m:3 * m]
        K = cyc_weight(literal_flags(V)[1])
        for j in range(m):
            if not cl[j]: continue
            rots += 1
            R = V[j + 1:] + V[:j + 1]
            fl, st = literal_flags(R)
            if not (st and (st[0] == 5) != (st[-1] == 5) and sum(wt(t) for t in st) == K): bad_shape += 1
            if fl != cl[j + 1:] + cl[:j + 1]: bad_flags += 1
    print(f"  clean rotations after a c-literal letter: {rots}; N(phi(V')) not cyclically reduced of weight K: {bad_shape}; "
          f"linear flags != rotated c-literal flags: {bad_flags}  [{time.time()-t0:.0f} s]", flush=True)


if __name__ == '__main__':
    main()
