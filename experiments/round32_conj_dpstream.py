#!/usr/bin/env python3
"""Round 32, track conj: family-length-1 (Lemma D) candidates from large teleport seed files, streaming version.

Same logic as experiments/round31_family_dpall.py (and round30_bridgelemma_doublepartner.py, whose helper functions
are imported unchanged), but memory-light: pass 1 writes one line "canon(partner) canon(relator) frame" per seed and
signed permutation to a temporary file, the file is sorted externally (GNU sort), and pass 2 scans each partner's
group.  For a partner w carrying at least two torus relators r, t (from the 𝔗₀ families' teleport states) whose
teleport frames F_r, F_t satisfy h = F_t F_r^-1 not in D (mod +-I), and w non-torus, it prints the candidate, and one
representative per orbit of the 8 signed letter permutations acting on (w, {r, t}).  Lemma D(a): (w, r, t) is a
bridge iff t ~ r^{+-1} in G_w.  As in dpall, the first frame met for a (partner, relator) pair is kept (a second,
different frame would be a frame coincidence, which the closed searches test separately).
Output: CAND / REP lines as dpall, plus "QUESTION w r t" lines (input format of round32_conj_sl2sep.cpp).
The set of CAND lines and the number of orbits equal dpall's; the order differs (partners are scanned in sorted
order, not in order of first appearance), so the orbit representatives printed may differ.
Usage: round32_conj_dpstream.py --ref "a,b,c,d;..." [--tmp DIR] SEEDFILE [SEEDFILE ...]
"""
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round30_bridgelemma_doublepartner as dp  # noqa: E402
from round28_finiteness_bridgecheck import classify, canon, cycred  # noqa: E402


def main():
    args = sys.argv[1:]
    i = args.index('--ref')
    ref = [tuple(int(v) for v in g.split(',')) for g in args[i + 1].split(';')]
    args = args[:i] + args[i + 2:]
    tmpdir = None
    if '--tmp' in args:
        j = args.index('--tmp')
        tmpdir = args[j + 1]
        args = args[:j] + args[j + 2:]
    files = args
    D = dp.closure(ref)
    fd, raw = tempfile.mkstemp(suffix='.dp', dir=tmpdir)
    nseeds = nlines = 0
    rcache = {}
    with os.fdopen(fd, 'w') as out:
        for fn in files:
            for line in open(fn):
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                pair, fr = line.split()
                r, s = pair.split(',')
                F = tuple(int(v) for v in fr.split(','))
                nseeds += 1
                for m, M in dp.SPS:
                    pr = ''.join(m[c] for c in r)
                    ps = ''.join(m[c] for c in s)
                    cs = canon(cycred(ps))
                    cr = rcache.get(pr)
                    if cr is None:
                        cr = rcache[pr] = canon(cycred(pr))
                    Fp = dp.mmul(F, dp.minv(M))
                    nlines += 1
                    # the last field is the global ordinal of (seed, signed permutation): sorting on it numerically
                    # reproduces dpall's "first frame met" exactly
                    out.write('%s %s %d,%d,%d,%d %d\n' % (cs, cr, Fp[0], Fp[1], Fp[2], Fp[3], nlines))
    srt = raw + '.sorted'
    env = dict(os.environ, LC_ALL='C')
    # sort by partner, then relator, then ordinal (unique key, so the order is fully determined)
    subprocess.run(['sort', '-S', '600M', '-k1,1', '-k2,2', '-k4,4n', '-o', srt, raw]
                   + (['-T', tmpdir] if tmpdir else []), check=True, env=env)
    os.unlink(raw)
    cache = {}

    def cl(w):
        if w not in cache:
            cache[w] = classify(w)
        return cache[w]

    cands = []
    npart = ndouble = nnt = 0

    def flush(w, rels):
        nonlocal ndouble, nnt
        if len(rels) < 2:
            return
        ndouble += 1
        kind = cl(w)
        if not kind.startswith('other'):
            return
        nnt += 1
        items = sorted(rels.items())
        for a in range(len(items)):
            for b in range(a + 1, len(items)):
                (r0, F0), (t, Ft) = items[a], items[b]
                h = dp.pnorm(dp.mmul(Ft, dp.minv(F0)))
                if h not in D:
                    cands.append((w, kind, r0, t, h))

    cur, rels = None, {}
    # frame coincidences: a (partner, relator) pair met with a second frame F != +-F0 (F0 = first frame);
    # if every ratio F F0^-1 lies in D, the candidate set does not depend on which frame is kept
    ncoinc = ncoinc_out = 0
    coinc_out = []
    with open(srt) as fh:
        for line in fh:
            cs, cr, fr, _ = line.split()
            if cs != cur:
                if cur is not None:
                    flush(cur, rels)
                cur, rels = cs, {}
                npart += 1
            F = tuple(int(v) for v in fr.split(','))
            if cr not in rels:
                rels[cr] = F
            elif dp.pnorm(F) != dp.pnorm(rels[cr]):
                ncoinc += 1
                d = dp.pnorm(dp.mmul(F, dp.minv(rels[cr])))
                if d not in D:
                    ncoinc_out += 1
                    if len(coinc_out) < 20:
                        coinc_out.append((cs, cr, rels[cr], F, d))
    if cur is not None:
        flush(cur, rels)
    os.unlink(srt)
    print(f'# seeds {nseeds} (x8 signed permutations); distinct partners {npart}; '
          f'partners with >= 2 torus relators: {ndouble}, of which non-torus: {nnt}; |D| (mod +-I) = {len(D)}')
    print(f'# frame coincidences (same partner and relator, second frame != +-first): {ncoinc}, '
          f'ratio outside D: {ncoinc_out}')
    for c in coinc_out:
        print('  COINC_OUT partner %s relator %s F0 %s F %s ratio %s' % c)
    print(f'BRIDGE CANDIDATES (pairs of torus relators at a non-torus partner, frame ratio outside D): {len(cands)}')
    for c in cands:
        print('  CAND partner %s (%s) relators %s / %s ratio %s' % c)
    seen = set()
    nrep = 0
    reps = []
    for (w, kind, r, t, h) in cands:
        key = (w, frozenset((r, t)))
        if key in seen:
            continue
        orb = set()
        for m, _ in dp.SPS:
            pw = canon(cycred(''.join(m[ch] for ch in w)))
            pr = canon(cycred(''.join(m[ch] for ch in r)))
            pt = canon(cycred(''.join(m[ch] for ch in t)))
            orb.add((pw, frozenset((pr, pt))))
        seen |= orb
        nrep += 1
        reps.append((w, r, t))
        print('  REP partner %s relators %s / %s orbit_size %d ratio %s' % (w, r, t, len(orb), h))
    print(f'# signed-permutation orbits of candidates: {nrep}')
    for (w, r, t) in reps:
        print('QUESTION %s %s %s' % (w, r, t))


if __name__ == '__main__':
    main()
