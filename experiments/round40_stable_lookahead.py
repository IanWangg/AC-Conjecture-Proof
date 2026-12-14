#!/usr/bin/env python3
"""Round 40 `stable`: how far does the lookahead of the Round 38 prover push the residual? (research/round-40-stable.md §5)

Runs round38_stable_freeproof.prove() unchanged (greedy eliminations/absorptions, total-length Whitehead descent with
a plateau search, depth-first single-relator reductions, then the root-introduction fallback) and records the least
residual of every state the search passes through: res = 0 if the state is done (Gamma free, proved), else the total
relator length (untwisted relators + twisted roots, reduced in H_I) + the number of alive generators that are not
involutions -- the same quantity as Round 39's greedy residual (round39_stable_resid.cpp, residual_of), but minimised
over the whole lookahead search instead of read off at the end of the greedy phase.  The states are recorded after
each call of State.simple_moves (the search calls it after every descent step and every single-relator reduction).

A residual reached by the search proves nothing about non-freeness; a FREE verdict is a proof (the prover's
certificate, re-checkable with round38_stable_freecheck.py via the prover's own --cert option).

  python3 -B round40_stable_lookahead.py LTFILE [--budget SECONDS] [--core 1]
Output per line: "tw V verdict best_residual=R start_residual=R0 secs=S".
With --core 1, for every class that is not proved free, one more line describes the state of least residual (its
"core"): "core shape=(g,i,U-lengths,W-lengths) canon=HASH gens=.. inv=.. U=.. W=..", where g = alive generators,
i = involutions among them, U = untwisted relators, W = twisted roots (W^2 = 1), words as dot-separated signed
generator numbers; canon is a hash of a canonical form up to renaming generators, inverting non-involutions,
cyclically permuting and inverting relators (exhaustive over renamings, for at most 7 alive generators).
"""
import argparse
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round38_stable_freeproof as FP  # noqa: E402

BEST = [None]
FIRST = [None]
CORE = [None]
_orig_simple = FP.State.simple_moves


def _residual(st):
    return 0 if st.done() else st.length() + len(st.alive - st.I)


def _tracked_simple(self):
    r = _orig_simple(self)
    res = _residual(self)
    if FIRST[0] is None:
        FIRST[0] = res
    if BEST[0] is None or res < BEST[0]:
        BEST[0] = res
        CORE[0] = (sorted(self.alive), sorted(self.I), [list(u) for u in self.U], [list(w) for w in self.W])
    return r


def _cyc_min(w, inv_ok):
    """least cyclic rotation of w, also over the inverse word if inv_ok."""
    cands = [w]
    if inv_ok:
        cands.append([-x for x in reversed(w)])
    best = None
    for c in cands:
        for i in range(max(1, len(c))):
            r = tuple(c[i:] + c[:i])
            if best is None or r < best:
                best = r
    return best


def canonical(core):
    """canonical form of a core up to renaming generators, inverting non-involutions and cyclic permutation /
    inversion of relators (involution letters are written positively, so x^-1 = x for x in I)."""
    import itertools
    gens, inv, U, W = core
    if len(gens) > 7:
        return None
    best = None
    signs_for = [g for g in gens if g not in inv]
    for perm in itertools.permutations(range(1, len(gens) + 1)):
        ren = dict(zip(gens, perm))
        for sg in itertools.product((1, -1), repeat=len(signs_for)):
            sgn = dict(zip(signs_for, sg))

            def m(x):
                g = abs(x)
                if g in inv:
                    return ren[g]
                return (1 if x > 0 else -1) * sgn[g] * ren[g]
            UU = sorted(_cyc_min([m(x) for x in u], True) for u in U)
            WW = sorted(_cyc_min([m(x) for x in w], True) for w in W)
            key = (tuple(sorted(ren[g] for g in inv)), tuple(UU), tuple(WW))
            if best is None or key < best:
                best = key
    return best


FP.State.simple_moves = _tracked_simple


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ltfile")
    ap.add_argument("--budget", type=float, default=10.0)
    ap.add_argument("--core", default="0")
    a = ap.parse_args()
    for line in open(a.ltfile):
        t = line.split()
        if len(t) < 3:
            continue
        tw, V = int(t[0]), int(t[1])
        code = " ".join(t[2:])
        BEST[0] = None
        FIRST[0] = None
        CORE[0] = None
        t0 = time.time()
        verdict, k, st, tree = FP.prove(code, a.budget)
        best = 0 if verdict == "FREE" else BEST[0]
        print("%d %d %s best_residual=%s start_residual=%s secs=%.1f" % (tw, V, verdict, best, FIRST[0],
                                                                           time.time() - t0), flush=True)
        if a.core not in ("0", "") and verdict != "FREE" and CORE[0] is not None:
            import hashlib
            gens, inv, U, W = CORE[0]
            shape = (len(gens), len(inv), tuple(sorted(len(u) for u in U)), tuple(sorted(len(w) for w in W)))
            cf = canonical(CORE[0])
            h = hashlib.sha1(repr(cf).encode()).hexdigest()[:12] if cf is not None else "-"
            print("core shape=%s canon=%s gens=%s inv=%s U=%s W=%s" % (
                str(shape).replace(" ", ""), h, ",".join(map(str, gens)), ",".join(map(str, inv)) or "-",
                ";".join(FP.wstr(u) for u in U) or "-", ";".join(FP.wstr(w) for w in W) or "-"), flush=True)


if __name__ == "__main__":
    main()
