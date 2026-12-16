#!/usr/bin/env python3
"""Round 52, track exact: second implementation of the rigorous T_4 (research/round-52-exact.md section 3.2).

Loads Round 49's separately written Python filter (experiments/round49_exact_gapfilter.py) and applies the same two changes as
round52_exact_t4patch.py does to the C++ filter, by source substitution (each must match exactly once):
  - no pocket tiles at any sigma (Lemma NP_4):            'POCK = sigma >= 4'  ->  'POCK = False'
  - no hanging-disc applicability condition (NP_4 (iii)):  the line 'if sigma >= 4 and self.n - (sigma - 2) * self.m <= self.gmax: return False'
                                                           is removed (the condition 2 gmax < n stays)
usage: round52_exact_t4py.py [--r49] CANDOUT [MAXWORDS]
  CANDOUT  output of `tile4r cand ...` or `round49_exact_tile cand ...` (CAND lines with the kept words), or a file of
           'WORD W <W> u <u> v <v>' lines; every listed word is filtered at sigma = 4 and printed KEEP / DROP / HANG.
  --r49    run Round 49's unchanged (heuristic) filter instead, for comparison.
"""
import sys, os, types

E = os.path.dirname(os.path.abspath(__file__))


def load(r49):
    src = open(os.path.join(E, 'round49_exact_gapfilter.py')).read()
    if not r49:
        a = 'POCK = sigma >= 4'
        b = '        if sigma >= 4 and self.n - (sigma - 2) * self.m <= self.gmax: return False\n'
        assert src.count(a) == 1 and src.count(b) == 1
        src = src.replace(a, 'POCK = False').replace(b, '')
    mod = types.ModuleType('gapfilter_t4')
    mod.__file__ = os.path.join(E, 'round49_exact_gapfilter.py')
    src = src.replace("if __name__ == '__main__':", "if False:")
    exec(compile(src, mod.__file__, 'exec'), mod.__dict__)
    return mod


def words(fn):
    for ln in open(fn):
        f = ln.split()
        if not f:
            continue
        if f[0] == 'CAND':
            W, u = f[2], f[f.index('u') + 1]
            k = f.index('kept')
            for v in f[k + 2:]:
                yield W, u, v
        elif f[0] == 'WORD':
            yield f[2], f[4], f[6]


def main():
    args = sys.argv[1:]
    r49 = args and args[0] == '--r49'
    if r49:
        args = args[1:]
    G = load(r49)
    maxw = int(args[1]) if len(args) > 1 else 10 ** 9
    cache = {}
    cnt = {'KEEP': 0, 'DROP': 0, 'HANG': 0}
    for i, (W, u, v) in enumerate(words(args[0])):
        if i >= maxw:
            break
        key = (W, len(v))
        if key not in cache:
            RR = G.Rel(W)
            cache[key] = G.Rl(W, len(v) - 4 * (RR.n - RR.P[3]))
        T = cache[key]
        if not T.applicable(4):
            verdict = 'HANG'
        else:
            verdict = 'KEEP' if G.tiling(T, v, u, 4) else 'DROP'
        cnt[verdict] += 1
        print(verdict, 'W', W, 'u', u, 'v', v)
        sys.stdout.flush()
        if len(cache) > 50:
            cache = {}
    print('# %s sigma 4 %s' % ('Round 49 heuristic T_4' if r49 else 'rigorous T_4 (Python, Round 49 gapfilter patched)', cnt))


if __name__ == '__main__':
    main()
