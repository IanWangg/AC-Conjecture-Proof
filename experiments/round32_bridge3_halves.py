#!/usr/bin/env python3
"""Round 32, track bridge3: bookkeeping of family-length-2 candidates (output of round31_bridge2_fl2.cpp).

A candidate line "CAND ... Wd W_d u u t1 t1 F1 .. Wc W_c t2 t2 F2 .. muA .. h .. alpha g1 g2 ..." describes the chain
  (t1, W_d) --[W_d frozen]--> (u, W_d) --[u frozen]--> (u, alpha(t2)),   u = alpha(W_c),
which exists iff
  half 1: u ~ t1^{+-1} in G_{W_d} = <x,y | W_d>,
  half 2: alpha^-1(W_d) ~ t2^{+-1} in G_{W_c}   (equivalently W_d ~ alpha(t2)^{+-1} in G_u).
A candidate is refuted as soon as one half is separated (Lemma D(a) of Round 30).

Modes
  split CANDFILE OUT        write the distinct halves as lines "W u t" (key = canonical cyclic forms), both halves
  status CANDFILE SEPFILE.. per-candidate status from separation files (lines "SEP W u t ..." (permutation
                            certificates, round31_bridge2_check.py format) or "SL2SEP W u t ..." (round32_bridge3_sl2sep)
                            or "NOSEP"/"NOSL2" lines); prints counts and writes the open halves with --open FILE
alpha is the generator sequence of fl2 (0: x->xy, 1: x->xY, 2: y->yx, 3: y->yX, 4: swap, 5: x->X, 6: y->Y),
applied in order (alpha = g_n o ... o g_1 as substitutions).
"""
import sys

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
WS = {0: {'x': 'xy', 'X': 'YX'}, 1: {'x': 'xY', 'X': 'yX'}, 2: {'y': 'yx', 'Y': 'XY'}, 3: {'y': 'yX', 'Y': 'xY'},
      4: {'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'}, 5: {'x': 'X', 'X': 'x'}, 6: {'y': 'Y', 'Y': 'y'}}
GINV = {0: 1, 1: 0, 2: 3, 3: 2, 4: 4, 5: 5, 6: 6}


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def canon(w):
    w = cred(w)
    if not w:
        return w
    v = inv(w)
    return min([w[i:] + w[:i] for i in range(len(w))] + [v[i:] + v[:i] for i in range(len(v))])


def apply(seq, w):
    for g in seq:
        w = red(''.join(WS[g].get(c, c) for c in w))
    return cred(w)


def parse_cand(line):
    f = line.split()
    d = {}
    for key in ('Wd', 'u', 't1', 'F1', 'Wc', 't2', 'F2', 'muA', 'h'):
        d[key] = f[f.index(key) + 1]
    ia = f.index('alpha')
    seq = []
    for v in f[ia + 1:]:
        if v.lstrip('-').isdigit():
            seq.append(int(v))
        else:
            break
    d['alpha'] = seq
    d['ainv'] = [GINV[g] for g in reversed(seq)]
    assert canon(apply(seq, d['Wc'])) == canon(d['u']), 'alpha(W_c) != u'
    d['H1'] = (d['Wd'], d['u'], d['t1'])
    d['H2'] = (d['Wc'], apply(d['ainv'], d['Wd']), d['t2'])
    return d


def key(h):
    return (canon(h[0]), canon(h[1]), canon(h[2]))


def read_cands(fn):
    return [parse_cand(l) for l in open(fn) if l.startswith('CAND')]


def read_seps(files):
    sep, nosep = {}, set()
    for fn in files:
        for l in open(fn):
            f = l.split()
            if len(f) < 4:
                continue
            if f[0] in ('SEP', 'SL2SEP', 'BRSEP'):
                sep.setdefault(key((f[1], f[2], f[3])), f[0])
            elif f[0] in ('NOSEP', 'NOSL2'):
                nosep.add(key((f[1], f[2], f[3])))
    return sep, nosep


def main():
    mode = sys.argv[1]
    if mode == 'split':
        cands = read_cands(sys.argv[2])
        seen = set()
        with open(sys.argv[3], 'w') as out:
            for d in cands:
                for h in (d['H1'], d['H2']):
                    k = key(h)
                    if k not in seen:
                        seen.add(k)
                        out.write('%s %s %s\n' % h)
        print('candidates %d, distinct halves %d' % (len(cands), len(seen)))
    elif mode == 'status':
        args = sys.argv[2:]
        openf = None
        if '--open' in args:
            i = args.index('--open')
            openf = args[i + 1]
            args = args[:i] + args[i + 2:]
        cands = read_cands(args[0])
        sep, nosep = read_seps(args[1:])
        nref = n1 = n2 = 0
        openh = {}
        byh = {}
        for d in cands:
            s1, s2 = key(d['H1']) in sep, key(d['H2']) in sep
            if s1 or s2:
                nref += 1
                n1 += s1
                n2 += s2
            else:
                byh[d['h']] = byh.get(d['h'], 0) + 1
                for h in (d['H1'], d['H2']):
                    openh.setdefault(key(h), h)
        print('candidates %d: refuted %d (half 1 separated %d, half 2 separated %d); open %d; open distinct halves %d'
              % (len(cands), nref, n1, n2, len(cands) - nref, len(openh)))
        print('open candidates by h:', dict(sorted(byh.items())))
        if openf:
            with open(openf, 'w') as out:
                for h in openh.values():
                    out.write('%s %s %s\n' % h)
    else:
        raise SystemExit('unknown mode')


if __name__ == '__main__':
    main()
