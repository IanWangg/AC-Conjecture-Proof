#!/usr/bin/env python3
"""Round 38, track uniform: the shape-0 model S0 (x^K y^-1 x^-1 y^-1 x y x^-(K-1) y^2, 504 pooled cases) and its Lean data.

Frame: y = x^-1 t.  Model S0 (q = 2 blocks, d = 0, block length s = K, one extra point o):
x = shift on Z/2K fixing o, t = the 3-cycle (1, K+1, o) (right action), i.e. local points (0,1) -> (1,1) -> o -> (0,1).
For every partner template (K-free word over x X t T z Z, z = x^K) the class is computed exactly by Lemma L
(experiments/round38_uniform_models.py: lemmaL_cycles): class A = cycle type (1, 2K) (a fixed point), class B = (K, K+1).
Outputs: results/round38_uniform_shape0.txt (templates, classes, per-case check, direct check for 3 <= K <= KMAX) and,
with --lean FILE, the data block for lean/ACResearch/Round38/UniformShape0.lean.
Usage: python3 experiments/round38_uniform_shape0.py [KMAX] [--lean FILE]
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[:]
sys.argv = [argv[0]]
src = open(os.path.join(HERE, 'round38_uniform_models.py')).read().split("if __name__")[0]
g = {'__file__': os.path.join(HERE, 'round38_uniform_models.py'), '__name__': 'm'}
exec(src, g)
sys.argv = argv
Model, prefR, sums, frame_words, ctype, eval_cyc = g['Model'], g['prefR'], g['sums'], g['frame_words'], g['ctype'], g['eval_cyc']
KMAX = int(argv[1]) if len(argv) > 1 and argv[1].isdigit() else 40
S0 = Model(2, 0, [1], 1, [1, 2, 0], 'S0')      # support (0,1), (1,1), o ; sigma: 0 -> 1 -> 2 -> 0
W0L = 'zTTxtZtXt'                              # psi(W_K) for psi: y -> x^-1 t, exactly (no rotation)
assert S0.kills_all(W0L)
sh, rel_tok, temps, cases, bad = frame_words(0)
names = sorted(temps, key=lambda t: (len(t), t))
info = {}
for t in names:
    zs, e = sums(t, 0)
    cyc, s0 = S0.lemmaL_cycles(t)
    R = prefR(t, 0)
    near = S0.near(R)
    fixed = [p for p in near if S0.locword(t, p) == p]
    # band needed: offsets at t-steps along near trajectories, and of the images
    M = R
    for p in near:
        c = p
        for ch in t:
            if ch in 'tT' and c[0] == 'w':
                M = max(M, abs(c[2] - 1))
            c = S0.loc(ch, c)
        if c[0] == 'w':
            M = max(M, abs(c[2] - 1))
    cls = 'A' if sorted(cyc) == [(0, 1), (2, 0)] else ('B' if sorted(cyc) == [(1, 0), (1, 1)] else 'other')
    info[t] = dict(cyc=cyc, s0=s0, R=R, M=M, fixed=fixed, cls=cls, e=e)
out = []
out.append('# Round 38, track uniform: python3 experiments/round38_uniform_shape0.py %d' % KMAX)
out.append('# shape 0: %s; frame y = x^-1 t; relator psi(W_K) = %s (tokens, z = x^K)' % (sh, W0L))
out.append('# model S0: q = 2, d = 0, s = K, extra point o, t = (1, K+1, o); Lemma L: W killed for every K >= %d' % (2 * 1 + 1))
out.append('# %d partner templates; classes by Lemma L (cycle type as c*s + delta, s = K):' % len(names))
for t in names:
    d = info[t]
    out.append('TEMPLATE %-34s class=%s cycles=%s R=%d M=%d e=%+d K-range: all K >= %d (Lemma L)' %
               (t, d['cls'], d['cyc'], d['R'], d['M'], d['e'], d['s0']))
pairs = {}
for K, a, b, cand in cases:
    pairs.setdefault((min(a, b), max(a, b)), []).append(K)
sepd = sum(1 for (a, b) in pairs if {info[a]['cls'], info[b]['cls']} == {'A', 'B'})
out.append('# observed pair templates: %d (cases %d); one partner in class A and one in class B: %d' %
           (len(pairs), len(cases), sepd))
# direct check (independent of Lemma L): for every K in [3, KMAX], W killed and classes as predicted
bad = 0
for K in range(3, KMAX + 1):
    gens = S0.finite(K)
    if gens is None:
        continue
    if not S0.kills_direct(W0L, K):
        bad += 1
        out.append('DIRECT K=%d relator NOT killed' % K)
    for t in names:
        ct = ctype(S0.ev(t, K, gens))
        want = (1, 2 * K) if info[t]['cls'] == 'A' else (K, K + 1)
        if ct != want:
            bad += 1
            out.append('DIRECT K=%d %s cycle type %s (class %s predicted %s)' % (K, t, ct, info[t]['cls'], want))
out.append('# direct check 3 <= K <= %d: %d deviations (a deviation at K below the Lemma L bound only means that K needs '
           'its own certificate)' % (KMAX, bad))
open(os.path.join(os.path.dirname(HERE), 'results', 'round38_uniform_shape0.txt'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out[-3:]))
print('max R', max(d['R'] for d in info.values()), 'max M', max(d['M'] for d in info.values()),
      'classes', {c: sum(1 for d in info.values() if d['cls'] == c) for c in 'AB'} )
if '--lean' in argv:
    fn = argv[argv.index('--lean') + 1]
    L = {'x': '.x', 'X': '.X', 'z': '.z', 'Z': '.Z', 't': '.t', 'T': '.T'}
    def ll(w):
        return '[' + ', '.join(L[c] for c in w) + ']'
    def lp(p):
        return '.inl (%d, %d)' % (p[1], p[2]) if p[0] == 'w' else '.inr %d' % p[1]
    A = [t for t in names if info[t]['cls'] == 'A']
    B = [t for t in names if info[t]['cls'] != 'A']       # class B and the one 'other' template (no fixed point)
    lines = []
    lines.append('/-- the %d class-A partner templates of shape 0 (frame `y = x⁻¹ t`, tokens with `z = x^K`), each with a '
                 'local fixed point -/' % len(A))
    lines.append('def A0 : Fin %d → List Ltr × LP 2 1 := ![' % len(A))
    lines.append(',\n'.join('  (%s, %s)' % (ll(t), lp(info[t]['fixed'][0])) for t in A) + ']')
    lines.append('')
    lines.append('/-- the %d partner templates of shape 0 without a fixed point (class B, and the template '
                 '`TTxtZtxTXXzzTxZZtz` of type (K-2, K+3)) -/' % len(B))
    lines.append('def B0 : Fin %d → List Ltr := ![' % len(B))
    lines.append(',\n'.join('  ' + ll(t) for t in B) + ']')
    open(fn, 'w').write('\n'.join(lines) + '\n')
    obs = sum(1 for (a, b) in pairs if (a in A) != (b in A))
    print('lean data written to', fn, '; A =', len(A), 'B =', len(B), '; observed pairs with one A and one non-A:', obs)
