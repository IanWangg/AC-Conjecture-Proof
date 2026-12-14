#!/usr/bin/env python3
"""Round 39, track collapse: K-uniform permutation models (U1 family and other local permutations) in the forced frame of
every multi-K shape, applied to the collapse components.

Frame.  The relator W of a shape (H word, canonical frame, t = y) has exponent sums (a0 + a1 K, b).  If b != 0 and
b | a0, b | a1, the substitution y = x^c t with c = -(a0 + a1 K)/b (tokens x^c0 z^c1) gives a relator with z-sum 0 and
x-sum 0; Lemma L models (q blocks, shift defect d, window offsets O, f extra points, t local) can then kill it for
every K.  This is the only frame in which a model of this kind can kill W (far points move by the exponent sums).

Models.  `U1`: q = 2, d = 0, f = 1, t = a 3-cycle (o, (0, a), (1, b)) -- the degree-(2K+1) family of Round 37's U1,
Round 36's Lemma R and Round 38's S0 (x = shift on Z/2K plus a fixed point).  `local`: every permutation of the support
for a list of small geometries (q <= 4, |O| <= 3, f <= 2, support <= 8), found by msearch38.
For every killing model, Lemma L gives the exact cycle type of each template for all large K (Model.lemmaL_cycles);
the invariant must be constant on each collapse component (a check of the identities); two components are separated
for every K >= K0 when their affine cycle types differ.

Usage: python3 experiments/round39_collapse_models.py IDS.json [--geos FILE] [--shapes i,j] > results/round39_collapse_models.txt
"""
import sys, os, json, subprocess, itertools
from collections import defaultdict, Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round39_collapse_lib import hnorm, hinv, hfmt, hparse, hcyc, hkey, hmul

argv = sys.argv[:]
sys.argv = [argv[0]]
src = open(os.path.join(HERE, 'round38_uniform_models.py')).read().split("if __name__")[0]
G = {'__file__': os.path.join(HERE, 'round38_uniform_models.py'), '__name__': 'm'}
exec(src, G)
sys.argv = argv
Model, best_rotation, sums, sep_from, prefR, eval_cyc = (G[k] for k in (
    'Model', 'best_rotation', 'sums', 'sep_from', 'prefR', 'eval_cyc'))
SMAX = int(argv[argv.index('--smax') + 1]) if '--smax' in argv else 7
MSEARCH = '/tmp/claude-0/s/481689775154/scratchpad/collapse39/msearch38'


def expsums(w):
    a0 = sum(s[1] for s in w if s[0] == 'x')
    a1 = sum(s[2] for s in w if s[0] == 'x')
    b = sum(s[1] for s in w if s[0] == 't')
    return a0, a1, b


def frame(W):
    a0, a1, b = expsums(W)
    if b == 0 or a0 % b or a1 % b:
        return None
    return (-a0 // b, -a1 // b)


def subst(w, c):
    """y -> x^c0 z^c1 t on an H word (t-syllables are y-powers)"""
    X = ('x', c[0], c[1])
    out = []
    for s in w:
        if s[0] == 'x':
            out.append(s)
        else:
            e = s[1]
            for _ in range(abs(e)):
                out += [X, ('t', 1)] if e > 0 else [('t', -1), ('x', -c[0], -c[1])]
    return hnorm(out)


def cyc_tok(w):
    """cyclic token string of an H word, cyclically reduced"""
    _, w0 = hcyc(w)
    return hfmt(w0)


def run_msearch(q, d, f, O, W, names, tw):
    Rmax = max([prefR(W, d)] + [prefR(tw[t], d) for t in names])
    w = max(O) - min(O) + 1
    s1 = w + 2 * Rmax + 1
    inp = '%d %d %d %d %d\n%d %s\nREL %s\n%d\n' % (q, d, f, s1, s1 + 1, len(O), ' '.join(map(str, O)), W, 0)
    r = subprocess.run([MSEARCH], input=inp, capture_output=True, text=True)
    return [list(map(int, l.split()[1:])) for l in r.stdout.splitlines() if l.startswith('SOL')]


def geometries(kind):
    if kind == 'U1':
        # q = 2, d = 0, f = 1, window offsets {a} in block 0 and {b} in block 1 -> O = {a, b} on both blocks
        return [(2, 0, 1, [0]), (2, 0, 1, [0, 1]), (2, 0, 1, [-1, 0]), (2, 0, 1, [0, 2]), (2, 0, 1, [-1, 0, 1])]
    gs = geometries('U1')
    for q in (1, 2, 3, 4):
        for d in (-1, 0, 1):
            for O in ([0], [0, 1], [0, 1, 2], [-1, 0, 1]):
                for f in (0, 1, 2):
                    S = q * len(O) + f
                    if S < 2 or S > SMAX:
                        continue
                    gs.append((q, d, f, O))
    return gs


JOUT = []


def main():
    data = json.load(open(argv[1]))
    only = None
    if '--shapes' in argv:
        only = set(int(a) for a in argv[argv.index('--shapes') + 1].split(','))
    kind = 'local' if '--local' in argv else 'U1'
    print('# Round 39, track collapse: python3 experiments/round39_collapse_models.py %s' % ' '.join(argv[1:]))
    tot = Counter()
    summary = []
    for S in data['shapes']:
        si = S['shape']
        if only is not None and si not in only:
            continue
        W = hparse(S['W'])
        c = frame(W)
        temps = S['templates']
        comps = defaultdict(list)
        for t, d in temps.items():
            comps[d['comp']].append(t)
        qs = [(a, b, n) for a, b, n in S['questions']]
        if c is None:
            print('SHAPE %d %s: no frame (exponent sums %s)' % (si, S['sh'], expsums(W)))
            tot['noframe'] += 1
            summary.append((si, len(qs), 0, 'noframe'))
            continue
        Wt = cyc_tok(subst(W, c))
        tw = {}
        bad = []
        for t, d in temps.items():
            u = cyc_tok(subst(hparse(d['h']), c))
            zs, e = sums(u, 0)
            if zs != 0 or abs(e) != 1:
                bad.append(t)
            tw[t] = u
        names = sorted(t for t in temps if t not in bad)
        sepq = {}
        inconsistent = []
        models = []
        for (q, d, f, O) in geometries(kind):
            Wd = best_rotation(Wt, d)
            twd = {t: best_rotation(tw[t], d) for t in names}
            try:
                sols = run_msearch(q, d, f, O, Wd, names, twd)
            except Exception as ex:
                continue
            for tau in sols:
                M = Model(q, d, O, f, tau)
                if not M.kills_all(Wd):
                    continue
                cl = {}
                for t in names:
                    cl[t] = M.lemmaL_cycles(twd[t])
                # consistency: constant on components
                for cc, mem in comps.items():
                    tys = set(tuple(cl[t][0]) for t in mem if t in cl)
                    if len(tys) > 1:
                        inconsistent.append((cc, (q, d, f, tuple(O), tuple(tau))))
                newsep = []
                for a, b, n in qs:
                    if (a, b) in sepq:
                        continue
                    ra = [t for t in comps[a] if t in cl]
                    rb = [t for t in comps[b] if t in cl]
                    if not ra or not rb:
                        continue
                    r = sep_from(cl[ra[0]][0], cl[rb[0]][0], max(cl[ra[0]][1], cl[rb[0]][1]))
                    if r is not None:
                        fixa = any(c_ == 0 and dl == 1 for c_, dl in cl[ra[0]][0])
                        fixb = any(c_ == 0 and dl == 1 for c_, dl in cl[rb[0]][0])
                        newsep.append((a, b))
                        sepq[(a, b)] = ((q, d, f, tuple(O), tuple(tau)), r - d, fixa != fixb, cl[ra[0]][0], cl[rb[0]][0])
                if newsep:
                    models.append(((q, d, f, tuple(O), tuple(tau)), newsep))
        ncase = sum(n for a, b, n in qs)
        nsep = sum(n for a, b, n in qs if (a, b) in sepq)
        tot['shapes'] += 1
        tot['questions'] += len(qs)
        tot['sepquestions'] += len(sepq)
        tot['cases'] += ncase
        tot['sepcases'] += nsep
        tot['fixsep'] += sum(1 for v in sepq.values() if v[2])
        summary.append((si, len(qs), len(sepq), 'ok'))
        print('SHAPE %d %s  frame y = x^%d z^%d t  relator %s  templates %d (bad %d)  questions %d, separated %d '
              '(cases %d/%d)%s' % (si, S['sh'], c[0], c[1], Wt, len(temps), len(bad), len(qs), len(sepq), nsep, ncase,
                                   '  INCONSISTENT %s' % inconsistent[:3] if inconsistent else ''))
        for (a, b), (geo, K0, fx, ca, cb) in sorted(sepq.items()):
            print('  SEP %s vs %s  K >= %d  model q=%d d=%d f=%d O=%s tau=%s  types %s | %s%s' % (
                a, b, K0, geo[0], geo[1], geo[2], list(geo[3]), list(geo[4]), ca, cb, '  (fixed point)' if fx else ''))
        for (a, b), (geo, K0, fx, ca, cb) in sorted(sepq.items()):
            JOUT.append({'shape': si, 'frame': list(c), 'a': a, 'b': b, 'q': geo[0], 'd': geo[1], 'f': geo[2],
                         'O': list(geo[3]), 'tau': list(geo[4]), 'K0': K0, 'fix': fx,
                         'fixa': any(c_ == 0 and dl == 1 for c_, dl in ca), 'types': [ca, cb]})
        for a, b, n in qs:
            if (a, b) not in sepq:
                print('  OPEN %s vs %s  (%d cases)  reps %s | %s' % (a, b, n, tw.get(comps[a][0]), tw.get(comps[b][0])))
        sys.stdout.flush()
    print('# TOTAL', dict(tot))
    if '--json' in argv:
        json.dump(JOUT, open(argv[argv.index('--json') + 1], 'w'), indent=0)


if __name__ == '__main__':
    main()
