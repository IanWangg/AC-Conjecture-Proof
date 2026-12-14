#!/usr/bin/env python3
"""Round 38, track uniform: re-run the Round 37 shape classification on the pool enlarged by Round 37's exact-track
certificates (F3 bwl 21 rerun, F3 bwl 22, V20b bwl 25), and extract K-parametrised partner templates per shape.

Pool = Round 37's pool (experiments/round37_uniform_classify.py: Round 36 fthree certificates, torus famsep, coordinator
lines) + certificates/round37_exact_{f3b21,f3b22,v20b25}_sep.txt (MAT / PERM / FTHREE lines).
Distinct case = (W up to rotation/inversion, {u, v} up to rotation/inversion), as in Round 37.

Shape of W: Round 37's definition (frame in which x carries the longest power run; with K = max |x-exponent|, exponents
|e| >= max(2, K-1) written +-K / +-(K-1); canonical over rotations, inversion and sign changes of x, y).
Partner template: the frame map f (sign changes, possibly x <-> y) that puts W into its canonical shape is applied to u
and v; then every x-exponent e with |e| >= 2 and ||e| - K| <= 2 is written as +-(K + c), others literally; the template
of a word is canonical over rotation and inversion of its cyclic syllable sequence; a pair template is the sorted pair.
If several frame maps realise the canonical shape (a symmetry of the shape), the lexicographically least pair template is used.

Usage: python3 experiments/round38_uniform_classify.py [--top N] [--dump SHAPEINDEX ...]
Output: results/round38_uniform_classify.txt (summary) and, with --dump, the case lists of the given shapes.
"""
import re, sys, os
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
_argv = sys.argv[:]
sys.argv = [sys.argv[0]]
src = open(os.path.join(HERE, 'round37_uniform_classify.py')).read()
exec(src.replace("if '--fam2' in sys.argv:", "if False:").split("print('# distinct cases:'")[0])
sys.argv = _argv
n37 = len(cases)
# ---- new sources: Round 37 exact-track certificate files (format of experiments/round36_coord_sepcheck.py)
NEW = {'round37_exact_f3b21_sep.txt': 'F3', 'round37_exact_f3b22_sep.txt': 'F3', 'round37_exact_v20b25_sep.txt': 'V20b'}
newcount = Counter()
for fn, cand in NEW.items():
    for l in open(os.path.join(ROOT, 'certificates', fn)):
        t = l.split('#')[0].split()
        if not t or t[0] not in ('MAT', 'PERM', 'FTHREE'):
            continue
        kind, cls, W, u, v = t[:5]
        sep = {'MAT': lambda: 'MAT:%s%s' % (t[5], t[6]), 'PERM': lambda: 'perm%s' % t[5], 'FTHREE': lambda: 'FTHREE'}[kind]()
        before = len(cases)
        add('exact37_' + fn.split('_')[2], cand, W, u, v, sep)
        if len(cases) > before:
            newcount[fn] += 1


def shape_frames(W):
    """canonical shape (string), K, and the list of frame maps f realising it"""
    best = None
    fr = []
    w0 = cred(W)
    kx = max([abs(e) for g, e in syll(w0) if g == 'x'] or [0])
    ky = max([abs(e) for g, e in syll(w0) if g == 'y'] or [0])
    idx = range(0, 4) if kx >= ky else range(4, 8)
    for fi in idx:
        f = SIGNED[fi]
        w = cred(f(W))
        for v in (w, winv(w)):
            sy = syll(v)
            if not sy:
                continue
            K = max(abs(e) for g, e in sy if g == 'x') if any(g == 'x' for g, e in sy) else 0

            def enc(g, e):
                if g == 'x' and K >= 2 and abs(e) >= max(2, K - 1):
                    return ('+' if e > 0 else '-') + ('K' if abs(e) == K else 'K-1')
                return str(e)
            toks = [g + enc(g, e) for g, e in sy]
            n = len(toks)
            for i in range(n):
                if not toks[i].startswith('x'):
                    continue
                rot = ' '.join(toks[i:] + toks[:i])
                if best is None or rot < best[0]:
                    best = (rot, K)
                    fr = [fi]
                elif rot == best[0] and fi not in fr:
                    fr.append(fi)
    return best[0], best[1], fr


def tmpl(w, K):
    """K-template of a cyclic word: canonical over rotation and inversion"""
    w = cred(w)
    best = None
    for v in (w, winv(w)):
        sy = syll(v)
        toks = []
        for g, e in sy:
            if g == 'x' and abs(e) >= 2 and abs(abs(e) - K) <= 2 and K >= 3:
                c = abs(e) - K
                toks.append('x%s(K%s)' % ('+' if e > 0 else '-', '' if c == 0 else ('%+d' % c)))
            else:
                toks.append('%s%d' % (g, e))
        n = len(toks)
        for i in range(n):
            r = ' '.join(toks[i:] + toks[:i])
            if best is None or r < best:
                best = r
    return best or '1'


def pair_template(d):
    sh, K, frs = shape_frames(d['W'])
    best = None
    for fi in frs:
        f = SIGNED[fi]
        pu, pv = tmpl(f(d['u']), K), tmpl(f(d['v']), K)
        pr = tuple(sorted((pu, pv)))
        if best is None or pr < best[0]:
            best = (pr, fi)
    return sh, K, best[0], best[1]


def main():
    top = 12
    if '--top' in sys.argv:
        top = int(sys.argv[sys.argv.index('--top') + 1])
    dump = []
    if '--dump' in sys.argv:
        dump = [int(a) for a in sys.argv[sys.argv.index('--dump') + 1:] if a.isdigit()]
    print('# Round 38, track uniform: python3 experiments/round38_uniform_classify.py %s' % ' '.join(sys.argv[1:]))
    print('# Round 37 pool: %d distinct cases; new from Round 37 exact certificates: %s; total %d' %
          (n37, dict(newcount), len(cases)))
    print('# by source (a case may have several):', dict(Counter(s for d in cases.values() for s in d['src'])))
    fam = defaultdict(list)
    for k, d in cases.items():
        sh, K, pr, fi = pair_template(d)
        d['K'] = K
        d['pair'] = pr
        d['fi'] = fi
        fam[sh].append(d)
    rows = sorted(fam.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    multi = [(sh, l) for sh, l in rows if len(set(d['K'] for d in l)) >= 2]
    print('# relator shapes: %d; with >= 2 values of K: %d covering %d cases' %
          (len(rows), len(multi), sum(len(l) for s, l in multi)))
    print('# top shapes (index, cases, K values, candidates, new cases from R37 exact, shape):')
    for i, (sh, lst) in enumerate(rows[:top]):
        Ks = sorted(set(d['K'] for d in lst))
        cands = sorted(set(c for d in lst for c in d['cand']))
        nnew = sum(1 for d in lst if all(s.startswith('exact37') for s in d['src']))
        print('SHAPE %2d %4d K=%-10s cands=%-24s new=%-4d %s' % (i, len(lst), ','.join(map(str, Ks)), ','.join(cands), nnew, sh))
    print('# multi-K shapes (cases, K values, candidates, shape):')
    for sh, lst in multi[:25]:
        Ks = sorted(set(d['K'] for d in lst))
        cands = sorted(set(c for d in lst for c in d['cand']))
        print('MULTIK %4d K=%-10s cands=%-24s %s' % (len(lst), ','.join(map(str, Ks)), ','.join(cands), sh))
    for i in dump:
        sh, lst = rows[i]
        print('\n# DUMP shape %d: %s  (%d cases)' % (i, sh, len(lst)))
        pc = defaultdict(list)
        for d in lst:
            pc[d['pair']].append(d)
        allp = Counter()
        for pr, l in pc.items():
            allp[pr[0]] += 1
            allp[pr[1]] += 1
        print('# partner templates (template: number of distinct pair templates it occurs in):')
        for t, c in sorted(allp.items(), key=lambda kv: -kv[1]):
            print('PARTNER %3d  %s' % (c, t))
        print('# pair templates (cases, K values):')
        for pr, l in sorted(pc.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            Ks = sorted(set(d['K'] for d in l))
            print('PAIR %3d K=%-8s %s  |  %s' % (len(l), ','.join(map(str, Ks)), pr[0], pr[1]))
        for d in sorted(lst, key=lambda d: (d['K'], d['pair'])):
            f = SIGNED[d['fi']]
            print('CASE K=%d W=%s u=%s v=%s fW=%s fu=%s fv=%s src=%s' % (
                d['K'], d['W'], d['u'], d['v'], cred(f(d['W'])), cred(f(d['u'])), cred(f(d['v'])), ','.join(sorted(d['src']))))


main()
