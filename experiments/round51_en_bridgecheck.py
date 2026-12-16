#!/usr/bin/env python3
"""Round 51 en, Lemma 1.5 (research/round-51-en.md): independent second check of the minimal bridge costs.

A bridge for s (x or X) is a non-empty word B with s B s freely reduced such that the left-to-right reduction of phi(B), started
on a base entry equal to the last syllable of phi(s), never touches the base, ends with exactly P^j (P = phi(s), j >= 0), and
leaves no letter s of B literal (all six syllables pushed and never merged or cancelled).  Cost = loss + 6 * #y-letters
= 9|B| - 9j.  This is a fresh Python implementation (not a port of round51_en_bridge.cpp): plain depth-first search over B
with two admissible bounds only -- (1) junk: entries above the longest prefix of the stack matching P^infinity must be removed,
at cost >= 2 * weight (the first mismatching a-syllable is not counted: it may be corrected by a merge); (2) an intact letter s
must be destroyed, which first removes every entry above it (>= 2 * weight above it) and then touches it (>= 1).  No dominance,
no return-cost tables.  The search is exhaustive for the given budget: it reports the number of nodes and whether the length cap
was ever reached (if not, the cap played no role).
usage: round51_en_bridgecheck.py x|X BUDGET [CAP]"""
import sys, time

IMGS = {'x': (3, 5, 2, 5, 3, 5), 'X': (5, 2, 5, 3, 5, 2), 'y': (5, 2), 'Y': (3, 5)}
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def wt(t):
    return 1 if t == 5 else min(t, 5 - t)


def main():
    s = sys.argv[1]; budget = int(sys.argv[2]); cap = int(sys.argv[3]) if len(sys.argv) > 3 else 63
    P = IMGS[s]; base = P[-1]; L = len(P)
    best = {}; wit = {}
    stats = {'nodes': 0, 'caphit': 0}
    # stack entries: [syllable, owner letter index or -1]; touched[i]: letter i had a syllable merged/cancelled
    stack = []; touched = []; letters = []

    def bound(loss, f):
        # matched prefix of P^infinity
        m = 0
        while m < len(stack) and stack[m][0] == P[m % L]:
            m += 1
        junk = 0
        if m < len(stack):
            first = stack[m][0]
            corr = (first != 5) and (P[m % L] != 5)        # a-syllable where P^inf has an a-syllable: may be merged
            junk = sum(wt(e[0]) for e in stack[m + (1 if corr else 0):])
        # lowest intact letter s
        intact = 0
        pos = {}
        for idx, e in enumerate(stack):
            o = e[1]
            if o >= 0 and letters[o] == s and not touched[o]:
                pos.setdefault(o, []).append(idx)
        low = None
        for o, ps in pos.items():
            if len(ps) == L and (low is None or ps[-1] < low):
                low = ps[-1]
        if low is not None:
            intact = 2 * sum(wt(e[0]) for e in stack[low + 1:]) + 1
        return loss + 6 * f + max(2 * junk, intact)

    def push_letter(c, loss):
        """apply letter c (index len(letters)-1 already appended); returns (ok, newloss, undo log)"""
        j = len(letters) - 1
        log = []
        for t in IMGS[c]:
            if stack:
                top = stack[-1]
                if (top[0] == 5) == (t == 5):
                    touched[j] = True
                    o = top[1]
                    log.append(('pop', top, o, touched[o] if o >= 0 else None))
                    stack.pop()
                    if o >= 0: touched[o] = True
                    if t == 5:
                        loss += 2
                    else:
                        e = (top[0] + t) % 5
                        loss += wt(top[0]) + wt(t) - (wt(e) if e else 0)
                        if e:
                            stack.append([e, -1]); log.append(('push', None, None, None))
                    continue
            else:
                if (base == 5) == (t == 5):
                    return False, loss, log           # would touch the base
            stack.append([t, j]); log.append(('push', None, None, None))
        return True, loss, log

    def undo(log):
        for kind, top, o, tv in reversed(log):
            if kind == 'push':
                stack.pop()
            else:
                stack.append(top)
                if o is not None and o >= 0: touched[o] = tv

    def dfs(loss, f):
        stats['nodes'] += 1
        n = len(letters)
        if n >= 1 and letters[-1] != INV[s] and len(stack) % L == 0 and all(stack[i][0] == P[i % L] for i in range(len(stack))):
            if not any(letters[i] == s and not touched[i] for i in range(n)):
                jj = len(stack) // L; cost = loss + 6 * f
                if cost <= budget and cost < best.get(jj, 10 ** 9):
                    best[jj] = cost; wit[jj] = ''.join(letters)
        if n >= cap:
            stats['caphit'] += 1
            return
        for c in 'xXyY':
            if n == 0 and c == INV[s]: continue
            if n > 0 and c == INV[letters[-1]]: continue
            letters.append(c); touched.append(False)
            ok, nl, log = push_letter(c, loss)
            nf = f + (1 if c in 'yY' else 0)
            if ok and bound(nl, nf) <= budget:
                dfs(nl, nf)
            undo(log)
            letters.pop(); touched.pop()

    t0 = time.time()
    sys.setrecursionlimit(10000)
    dfs(0, 0)
    print(f"# bridgecheck s = {s}, budget {budget}, cap {cap}: nodes {stats['nodes']}, nodes at the cap {stats['caphit']}, "
          f"{time.time() - t0:.0f} s")
    for jj in sorted(best):
        print(f"j={jj}: min cost {best[jj]}, witness {wit[jj]}")
    if not best:
        print("no bridge of cost <= budget")


if __name__ == '__main__':
    main()
