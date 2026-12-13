#!/usr/bin/env python3
"""Round 29, track `bridges`: anatomy of the certified bridge escapes (E59, E120, E334).

For a coordinator-format certificate (ops inv / mul / conj / swap) this script
  * replays it (word arithmetic and Whitehead classification imported from
    experiments/round28_finiteness_bridgecheck.py, which checks final == target == h(start));
  * classifies every relator: 'prim', 'pow k', 'T(p,q)' or 'other L' (L = Whitehead-minimal length; exact);
  * computes for every state the Aut-minimal total length of the PAIR (simultaneous Whitehead descent over
    the 8 Whitehead automorphisms of rank 2; by Whitehead's peak-reduction theorem for tuples of cyclic words,
    greedy descent of the total length reaches the minimum), i.e. the canonical length used by the Round 25
    orbit engine;
  * splits the path into FAMILY RUNS: maximal runs of states in which one relator stays fixed as a cyclic word
    up to inversion (the frozen-family graph of Round 26: a run is a walk inside one family Fam(r, .), and
    consecutive runs share the state at which the fixed relator changes);
  * reports, for every non-torus segment (states with no prim/pow/torus relator), the families it runs
    through (fixed relator class, minimal form, minimal length), the canonical lengths met, and the entry and
    exit torus families with their frames' comparison data.

Usage: python3 round29_bridges_anatomy.py CERT.json [...]
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_bridgecheck import (red, cycred, classify, apply_move, canon, WH,  # noqa: E402
                                           subst, minimal_set, mk)


def pair_min(a, b):
    """Aut-minimal total length of the pair of cyclic words (a, b), by greedy Whitehead descent."""
    a, b = cycred(a), cycred(b)
    while True:
        best = (a, b)
        bl = len(a) + len(b)
        for m in WH:
            na, nb = cycred(subst(a, m)), cycred(subst(b, m))
            if len(na) + len(nb) < bl:
                best, bl = (na, nb), len(na) + len(nb)
        if best == (a, b):
            return len(a) + len(b), a, b
        a, b = best


def is_tor(cl):
    return cl == 'prim' or cl.startswith('pow') or cl.startswith('T(')


def main():
    for fn in sys.argv[1:]:
        c = json.load(open(fn))
        t = [red(w) for w in c['start']]
        states = [tuple(t)]
        for m in c['moves']:
            apply_move(t, m)
            states.append(tuple(t))
        h = c.get('automorphism')
        ok_h = None
        if h:
            ok_h = [subst(w, mk(h['x'], h['y'])) for w in c['start']] == [red(w) for w in c['target']]
        print(f'CERT {fn}: {len(c["moves"])} moves, {len(states)} states, target == h(start): {ok_h}, '
              f'matrix {h.get("matrix") if h else None}')
        cache = {}

        def cls(w):
            k = canon(cycred(w))
            if k not in cache:
                L, S, ov = minimal_set(w)
                mf = min(S) if S else ''
                cache[k] = (classify(w), L, mf)
            return cache[k]

        info = []
        for i, s in enumerate(states):
            c0, c1 = cls(s[0]), cls(s[1])
            cl, a, b = pair_min(s[0], s[1])
            tor = is_tor(c0[0]) or is_tor(c1[0])
            info.append(dict(i=i, c=(c0, c1), canon=cl, tor=tor, tot=len(s[0]) + len(s[1])))
        # family runs: which relator stays fixed between consecutive states
        keys = [tuple(canon(cycred(w)) for w in s) for s in states]
        runs = []   # (fixed index j, class key, first state, last state)
        i = 0
        while i < len(states) - 1:
            # relator j fixed from state i to i+1 (exactly one relator changes per AC move; swaps aside)
            if keys[i][0] == keys[i + 1][0] and keys[i][1] == keys[i + 1][1]:
                i += 1
                continue
            j = 0 if keys[i][0] == keys[i + 1][0] else (1 if keys[i][1] == keys[i + 1][1] else None)
            if j is None:   # swap
                i += 1
                continue
            k = i
            while k < len(states) - 1 and keys[k + 1][j] == keys[i][j]:
                k += 1
            runs.append((j, keys[i][j], i, k))
            i = k
        # merge consecutive runs with the same fixed class
        merged = []
        for r in runs:
            if merged and merged[-1][1] == r[1]:
                merged[-1] = (merged[-1][0], r[1], merged[-1][2], r[3])
            else:
                merged.append(r)
        print('  family path (fixed relator class: Whitehead type, minimal length, minimal form; state range; '
              'canonical pair lengths min..max):')
        for (j, key, a, b) in merged:
            cl = cache[key]
            cans = [info[x]['canon'] for x in range(a, b + 1)]
            print(f'    states {a:4d}..{b:4d}  {cl[0]:10s} minlen {cl[1]:3d}  minform {cl[2][:40]:40s} '
                  f'canon {min(cans)}..{max(cans)}')
        # non-torus segments
        segs = []
        cur = None
        for d in info:
            if not d['tor']:
                if cur is None:
                    cur = [d['i'], d['i']]
                else:
                    cur[1] = d['i']
            elif cur is not None:
                segs.append(cur)
                cur = None
        if cur:
            segs.append(cur)
        for (a, b) in segs:
            rels = {}
            for x in range(a, b + 1):
                for cc in info[x]['c']:
                    rels[cc[2]] = cc
            cans = [info[x]['canon'] for x in range(a, b + 1)]
            pre, post = info[a - 1], info[b + 1]
            print(f'  NON-TORUS segment states {a}..{b} ({b - a + 1} states): canonical pair length '
                  f'{min(cans)}..{max(cans)}, raw total length {min(info[x]["tot"] for x in range(a, b + 1))}..'
                  f'{max(info[x]["tot"] for x in range(a, b + 1))}')
            print(f'     entered from state {a - 1}: {pre["c"][0][0]} / {pre["c"][1][0]} (canon {pre["canon"]}); '
                  f'left into state {b + 1}: {post["c"][0][0]} / {post["c"][1][0]} (canon {post["canon"]})')
            print('     non-torus relator classes met (minimal length, minimal form): ' +
                  ', '.join(f'{v[1]}:{v[2]}' for k, v in sorted(rels.items(), key=lambda kv: kv[1][1])
                            if not is_tor(v[0])))
        nt = [d['canon'] for d in info if not d['tor']]
        print(f'  SUMMARY {os.path.basename(fn)}: non-torus states {len(nt)}, their canonical pair lengths '
              f'{min(nt) if nt else "-"}..{max(nt) if nt else "-"}; torus types met '
              f'{sorted(set(cc[0] for d in info for cc in d["c"] if cc[0].startswith("T(")))}; '
              f'minimal Whitehead length of non-torus relators met '
              f'{min((cc[1] for d in info for cc in d["c"] if not is_tor(cc[0])), default="-")}')
        print()


if __name__ == '__main__':
    main()
