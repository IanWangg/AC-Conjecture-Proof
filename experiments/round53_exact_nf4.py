#!/usr/bin/env python3
"""Round 53, track exact: the escape-free Lemma 1L' / S0 program at sigma = 4 (research/round-53-exact.md sections 1-2).

Round 52's round52_exact_nofold.py (Round 51's round51_exact_onelayer.py with the fold matcher replaced by "no match", Lemma NF) with
the two changes that sigma = 4 needs, both justified in the report:

  (1) Lemma NP4 (iii) (Round 52): no disc hangs off v at sigma = 4, so the hanging-disc applicability condition n - 2m > gmax of
      Round 49's model (round49_exact_gapfilter.Rl.applicable) is dropped; only 2 gmax < n (Theorem G, one-region beads) remains.
  (2) Lemma V / Lemma A at doubled budget b = 2 sigma (per bead 2 s(B)): a vertex of Gamma that the tiling does not make an attachment
      point (the lower end w_k of a degree-3 junction's spoke, or the vertex q_k of a wild junction) becomes one only if its degree
      exceeds the charged degree, which costs >= 4 more (defect >= 2); so an explicit choice of doubled cost c may upgrade at most
      floor((b - c) / 4) such vertices.  Round 50's arc lemma allowed exactly one upgrade, and only when there is no wild junction
      and c <= b - 4: this is the same rule at b = 6 (a wild junction costs 4), but at b = 8 two upgrades (c = 0) and an upgrade
      next to a wild junction (q_k of degree 5, or a second vertex of degree 4) are possible (Lemma V at sigma = 4: two vertices of
      degree 4 or one of degree 5).
Everything else is Round 51's code unchanged: tilings (Theorem G tile list, which by Lemma NP4 is the same at sigma = 4), explicit
choices and costs with Col / corner Col, bead lemmas (per-bead budget, wild corners d = 3 cost 6), Lemma 1L' (r = 0) and Lemma S0
(r = 2, t = 0) with no fold escape (Lemma NF at sigma <= 3, Lemma NF4 of the report at sigma = 4), u-consistency.  Ring lemma I is
applied only to the sigma = 3 shape SSS (never at sigma = 4).

Modes:
  test FILE [sigma [TMAX]]  one line per SURV / W line: NF4-DEAD / NF4-OPEN / NF4-NA W u v sigma s {...} (flushed; resumable by
                      key); sigma <= 3 runs Round 52's program unchanged (prefix NF-); TMAX > 0: per-candidate limit in seconds,
                      a candidate over it is reported TIMEOUT (no verdict)
  controls            Round 46's genuine sigma = 2 partners at sigma = 2 (must equal round52_exact_nofold.py controls: 16 OPEN, 2 NA)
  cover               positive controls at sigma = 4: for each genuine sigma = 2 partner (u, v) of Round 46 the 2-fold cyclic cover of
                      its annular diagram is a reduced annular diagram for (u^2, v^2) with exactly 4 v-shells; run the sigma = 4
                      check on (W, u^2, v^2) (prints applicability, verdict; an applicable cover must stay OPEN)
  regress FILE        sigma = 3: verdicts of this program and of round52_exact_nofold's unchanged run_unit on each candidate
                      (they must agree: at b = 6 the upgrade rule above is Round 50's rule)
"""
import sys, os, itertools, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round52_exact_nofold as NF

OL = NF.load_onelayer()                      # fold matcher off: Lemma NF (sigma <= 3) / Lemma NF4 (sigma = 4)
RG = OL.RG
BD = OL.BD
G = RG.G
FREE = OL.FREE
COLLIKE = OL.COLLIKE
ORIG_RUN_UNIT = OL.run_unit
ORIG_APPLICABLE = G.Rl.applicable


def applicable_np4(self, sigma):
    """Theorem G at sigma <= 4: 2 gmax < n (no one-region bead); Lemma NP (sigma <= 3) / NP4 (sigma = 4): no hanging disc"""
    if sigma > 4: return False
    return 2 * self.gmax < self.n


def arcs_ok_k(C, closed, segs, nup):
    """Round 50's arc lemma with up to nup upgraded vertices ('N' marks) in total; adding attachment points only shortens arcs"""
    sub = C.sub
    if closed:
        w, m = segs[0]; L = len(w)
        A = [p for p in range(L) if m[p] == 'A']
        Ns = [p for p in range(L) if m[p] == 'N']

        def cyc_arcs(points):
            pts = sorted(points)
            if not pts: return False
            for x, y in zip(pts, pts[1:] + [pts[0] + L]):
                arc = (w + w)[x:y]
                if not arc or arc not in sub: return False
            return True
        for j in range(0, min(nup, len(Ns)) + 1):
            for comb in itertools.combinations(Ns, j):
                if cyc_arcs(A + list(comb)): return 'arcs A%d+up%d' % (len(A), j)
        return None

    def need(w, m):
        """least number of upgrades making every arc of the open segment a relator subword (None if > nup)"""
        L = len(w); pts = [p for p in range(L + 1) if m[p] == 'A' or p == 0 or p == L]
        Ns = [p for p in range(1, L) if m[p] == 'N']

        def ok(points):
            pts2 = sorted(set(points))
            for x, y in zip(pts2, pts2[1:]):
                if w[x:y] not in sub: return False
            return True
        for j in range(0, min(nup, len(Ns)) + 1):
            for comb in itertools.combinations(Ns, j):
                if ok(pts + list(comb)): return j
        return None
    tot = 0
    for w, m in segs:
        j = need(w, m)
        if j is None: return None
        tot += j
        if tot > nup: return None
    return 'open arcs %d up%d' % (len(segs), tot)


def run_unit_k(C, tl, ab, budget, base, u, bead_info, stats):
    """Round 51's run_unit (round51_exact_onelayer.py) with the upgrade rule of change (2); otherwise identical"""
    K = len(tl); T = C.T
    per = []
    for k in range(K):
        t = tl[k]
        if t[1] == 'WC': per.append([('WC',)]); continue
        kp = (k - 1) % K; kn = (k + 1) % K
        linear = bead_info is not None
        hasL = not (linear and k == 0); hasR = not (linear and k == K - 1)
        bL = ab[kp][1] if hasL else 0; aR = ab[k][0] if hasR else 0
        wL = ab[kp][2] if hasL else False; wR = ab[k][2] if hasR else False
        penL = hasL and (not wL) and tl[kp][1] not in COLLIKE
        penR = hasR and (not wR) and tl[kn][1] not in COLLIKE
        if t[1] in ('C', 'DL', 'DR'):
            o = OL.collike_splits(C, t, 0 if wL else bL, 0 if wR else aR, penL, penR, budget)
            if not o: return False
            per.append([('COL', x) for x in o])
        else:
            o = RG.tile_options(C, t, bL, aR, penL, penR)
            if not o: return False
            per.append([('T', x) for x in o])
    mins = [min((x[1][3] if x[0] == 'COL' else (x[1][0] if x[0] == 'T' else 0)) for x in p) for p in per]
    if sum(mins) + base > budget: stats['cost'] += 1; return False
    for combo in itertools.product(*per):
        cost = base + sum((x[1][3] if x[0] == 'COL' else (x[1][0] if x[0] == 'T' else 0)) for x in combo)
        if cost > budget: continue
        sel = {}; colsel = {}
        for k, x in enumerate(combo):
            if x[0] == 'T': sel[k] = x[1]
            elif x[0] == 'COL': colsel[k] = x[1]; sel[k] = (x[1][3], None, None)
            else: sel[k] = (0, None, None)
        nwild = sum(1 for k in range(K if bead_info is None else K - 1) if ab[k][2])
        nup = max(0, (budget - cost) // 4)                      # change (2): upgrades of 'N' vertices, >= 4 each
        if bead_info is None:
            tl2 = [(t[0], 'C' if t[1] in COLLIKE else t[1], t[2], t[3]) for t in tl]
            sel2 = [sel[k] for k in range(K)]
            closed, segs = RG.build_gamma(C, tl2, ab, sel2)
            wit = arcs_ok_k(C, closed, segs, nup)
        else:
            closed, segs = BD.build_gamma_lin(C, tl, ab, [sel[k] for k in range(K)])
            wit = arcs_ok_k(C, False, segs, nup) if segs else 'no segment'
        if not wit: stats['arc'] += 1; continue
        if closed and bead_info is None and [t[1] for t in tl] == ['S', 'S', 'S'] and nwild == 0:
            w, m = segs[0]
            if not (RG.ring_IA(C, w, m, u) or RG.ring_IB(C, w, m, u)): stats['ringI'] += 1; continue
        st, why = OL.check_choice(C, tl, ab, sel, colsel, u, budget, cost, bead_info)
        stats[why] += 1
        if st == 'alive': return True
    return False


def install(new=True):
    OL.run_unit = run_unit_k if new else ORIG_RUN_UNIT
    G.Rl.applicable = applicable_np4 if new else ORIG_APPLICABLE


def parse(ln):
    f = ln.split()
    if not f or f[0] not in ('SURV', 'W'): return None
    if f[0] == 'SURV': return f[2], f[4], f[6]
    return f[1], f[3], f[5]


def main():
    mode = sys.argv[1]
    if mode == 'test':
        fn = sys.argv[2]; sig = int(sys.argv[3]) if len(sys.argv) > 3 else 4
        tmax = int(sys.argv[4]) if len(sys.argv) > 4 else 0        # per-candidate time limit in s (0 = none): TIMEOUT = no verdict
        install(sig >= 4)                     # sigma <= 3: Round 52's program exactly (round52_exact_nofold), prefix NF-
        pre = 'NF4' if sig >= 4 else 'NF'
        import signal

        class Tmo(Exception): pass

        def alarm(*a): raise Tmo()
        signal.signal(signal.SIGALRM, alarm)
        for ln in open(fn):
            p = parse(ln)
            if not p: continue
            W, u, v = p
            try:
                if tmax: signal.alarm(tmax)
                st, info = OL.analyse(W, u, v, sig)
                signal.alarm(0)
            except Tmo:
                st, info = 'TIMEOUT', {'tmax': tmax}
            print('%s-%s W %s u %s v %s sigma %d %s' % (pre, st, W, u, v, sig, info), flush=True)
    elif mode in ('controls', 'cover'):
        install(True)
        tot = collections.Counter()
        fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results', 'round46_exact_validate.txt')
        for ln in open(fn):
            if not ln.startswith('PAIR'): continue
            f = ln.split()
            if '2P2<n' not in f[1]: continue
            W = f[f.index('W') + 1]; u = f[f.index('u') + 1]; v = f[f.index('v') + 1]; R = OL.Rel(W)
            if not (R.c7() and not R.p3()): continue
            if mode == 'controls':
                st, info = OL.analyse(W, u, v, 2)
                tot[st] += 1
                print('NF4CTRL', st, W, u, v, info, flush=True)
            else:
                st, info = OL.analyse(W, u + u, v + v, 4)
                tot[st] += 1
                print('NF4COVER', st, W, u + u, v + v, 'gmax', len(v + v) - 4 * (R.n - R.P[3]), 'n', R.n, info, flush=True)
        print('# %s (no fold escape, sigma-general upgrade rule)' % mode, dict(tot))
    elif mode == 'regress':
        fn = sys.argv[2]; sig = int(sys.argv[3]) if len(sys.argv) > 3 else 3
        agree = dis = 0
        for ln in open(fn):
            p = parse(ln)
            if not p: continue
            W, u, v = p
            install(False); a = OL.analyse(W, u, v, sig)[0]
            install(True); b = OL.analyse(W, u, v, sig)[0]
            if a == b: agree += 1
            else: dis += 1
            print('REGRESS', a, b, W, u, v, flush=True)
        print('# regress sigma %d: agree %d disagree %d' % (sig, agree, dis))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
