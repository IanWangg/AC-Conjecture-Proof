#!/usr/bin/env python3
"""Round 37, track bridge (research/round-37-bridge.md, section 3): W-determinacy of Theorem-T frames on the exact torus
slices of E562's two base families ("skeleton-based seeding", no conjugacy decision in any G_W is used).

Input: slice files written by experiments/round37_bridge_open.cpp (--torusfam with DUMPSLICE/DUMPWL): every partner s of
T = x^P y^2 in the normalised base family theta_i(f_i) with |s| <= L (Lemma E, exact), one per line "word WL" (or "word T").
Every such state (T, s) is theta_i(state of f_i), so its frame (left D-coset, literal E562 frame, convention
frame(psi S) = frame(S) mu(psi)^-1) is D mu(theta_i)^-1.  For a non-torus partner s, let phi be an automorphism with
phi(s) ~ m^{+-1}, m the canonical Whitehead-minimal representative of the Aut-class of s.  The state phi(T, s) has frozen
word m and frame D mu(theta_i)^-1 mu(phi)^-1, defined up to the right action of mu(Stab m).  The script groups the
partners by m and reports every class whose partners carry two different double cosets D F mu(Stab m)  ((TW)-violation).

Usage: python3 round37_bridge_twcheck.py WLMAX SLICE0 a,b,c,d [SLICE1 a,b,c,d ...] [--classes SIGFILE [--crossM a,b,c,d]]
   --classes: list the classes not present in a closure signature file; --crossM M: compare frames with that file's
   component frames (program frame = M . literal frame; M = 1,-1,-3,2 for the Round 35 E562 runs).
   a,b,c,d = mu(theta_i) (normaliser of the base torus relator, theta_i(t_i) ~ x^P y^2).
"""
import sys, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round36_peak_wh import red, cred, inv, ccanon, apply, mat, mmul, minv, pnorm, WH, WHM, wmin, level, stab

def gen(gens):
    G = {(1, 0, 0, 1)}; fr = [(1, 0, 0, 1)]
    while fr:
        nf = []
        for g in fr:
            for h in gens:
                p = mmul(h, g)
                if p not in G: G.add(p); nf.append(p)
        fr = nf
    return G
D = gen([(1, -1, 0, -1), (-2, 1, -3, 2), (-1, 0, 0, -1)])      # E562's D in the literal frame (order 12)
assert len(D) == 12

_canon = {}
def canon(s):
    """canonical minimal representative m of the Aut-class of s and a matrix Mphi = mu(phi) with phi(s) ~ m^{+-1};
    also mu(Stab m) (None if large)."""
    m1, phi1 = wmin(s)
    k1 = ccanon(m1)
    if k1 not in _canon:
        seen, edges = level(m1)
        best = min(seen)                       # seen: ccanon -> (word, M) with M = mu(path) : m1 -> word
        Mc = seen[best][1]
        St = stab(seen[best][0])
        _canon[k1] = (best, Mc, St, len(m1))
    best, Mc, St, wl = _canon[k1]
    return best, mmul(Mc, mat(phi1)), St, wl

def dcanon(F, St):
    """canonical representative of the double coset D F mu(Stab)"""
    S = St if St else [(1, 0, 0, 1)]
    return min(pnorm(mmul(mmul(d, F), s)) for d in D for s in S)

args = sys.argv[1:]
gridfile = None
if '--classes' in args:
    i = args.index('--classes'); gridfile = args[i + 1]; args = args[:i] + args[i + 2:]
if '--crossM' in args:
    i = args.index('--crossM'); args = args[:i] + args[i + 2:]
WLMAX = int(args[0]); pairs = [(args[i], tuple(int(t) for t in args[i + 1].split(','))) for i in range(1, len(args), 2)]
bycls = collections.defaultdict(lambda: collections.defaultdict(list))
wlof = {}; nwords = collections.Counter(); ntor = 0
for fn, th in pairs:
    for line in open(fn):
        w, tag = line.split()
        if tag == 'T': ntor += 1; continue
        if int(tag) > WLMAX: continue
        m, Mphi, St, wl = canon(w)
        assert wl == int(tag), (w, wl, tag)
        F = mmul(minv(th), minv(Mphi))           # frame of phi(T, s): D mu(theta)^-1 mu(phi)^-1
        bycls[m][dcanon(F, St)].append((fn, w)); wlof[m] = wl; nwords[fn] += 1
viol = [m for m in bycls if len(bycls[m]) > 1]
print('# words used:', dict(nwords), 'torus words skipped:', ntor, 'WL <=', WLMAX)
print('# classes:', len(bycls), ' by WL:', dict(sorted(collections.Counter(wlof.values()).items())))
both = [m for m in bycls if len({fn for dc in bycls[m] for fn, w in bycls[m][dc]}) > 1]
print('# classes met in both slices:', len(both))
print('# classes with two or more double cosets D F mu(Stab m)  [(TW)-violations]:', len(viol))
for m in viol[:20]:
    print('VIOL', m, 'WL', wlof[m], {str(k): len(v) for k, v in bycls[m].items()}, [v[0] for v in bycls[m].values()])
symm = [m for m in bycls if _canon.get(ccanon(m)) and _canon[ccanon(m)][2] and len(_canon[ccanon(m)][2]) > 2]
print('# classes with a reflection symmetry (|mu Stab| > 2):', len(symm), [(m, wlof[m]) for m in symm[:10]])
if gridfile:
    grid = set()
    for line in open(gridfile):
        if line.startswith('C '):
            Wp = line.split()[2]; m1, phi1 = wmin(Wp)
            if len(m1) <= WLMAX: grid.add(canon(Wp)[0])
    new = sorted((wlof[m], m) for m in bycls if m not in grid)
    print('# grid classes of WL <= %d: %d; slice classes also in the grid: %d' % (WLMAX, len(grid), sum(1 for m in bycls if m in grid)))
    print('# classes not in the grid file %s: %d; by WL: %s' % (gridfile, len(new), dict(sorted(collections.Counter(w for w, m in new).items()))))
    for w, m in new[:10]: print('NEW', w, m)

# ---- cross-check against an independent closure signature file (Round 35 program, program frame = M . literal frame)
if gridfile and '--crossM' in sys.argv:
    Mprog = tuple(int(t) for t in sys.argv[sys.argv.index('--crossM') + 1].split(','))
    Mi = minv(Mprog); agree = disagree = 0; examples = []
    for line in open(gridfile):
        if not line.startswith('C '): continue
        p = line.split(); Wp = p[2]; co = tuple(int(t) for t in p[p.index('coset') + 1].split(','))
        k = ccanon(Wp)
        m1, phi1 = wmin(Wp)
        if len(m1) != len(cred(Wp)) or len(m1) > WLMAX: continue
        if ccanon(m1) not in _canon: continue          # class not met in the slices
        best, Mc, St, wl = _canon[ccanon(m1)]
        if best not in bycls: continue
        # phi(Wp) ~ best with mu(phi) = Mc mu(phi1); state (Wp, s) has literal frame Mi.co; moved to best: frame Mi.co.mu(phi)^-1
        F = mmul(mmul(Mi, co), minv(mmul(Mc, mat(phi1))))
        dc = dcanon(F, St)
        if dc in bycls[best]: agree += 1
        else:
            disagree += 1
            if len(examples) < 5: examples.append((Wp, dc, list(bycls[best].keys())))
    print('# cross-check with %s: components of classes met in the slices: frame double coset agrees %d, disagrees %d' % (gridfile, agree, disagree))
    for e in examples: print('XDIS', e)
