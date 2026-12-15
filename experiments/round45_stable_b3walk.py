#!/usr/bin/env python3
"""Round 45 `stable` (research/round-45-stable.md, section 3): members of B^3's class with tw = 2 and V = 8-VMAX,
reached by random walks of Matveev/King moves (T^{+-1}, N^{+-1}; every move is a 3-deformation, so every class
reached is in B^3's 3-deformation class) from B^3's cap-6 tw = 2 classes (Round 41's list), and the geometry of their
double covers M~(P) compared with the candidates' tw = 2 types (round-44-stable section 2.3-2.5).

By round-44-stable Proposition 2.1, a member Q of B^3's class with O(Q) homeomorphic to O(P) for a tw = 2 member P of
a candidate's class would 3-deform the candidate to a point.  O(P) determines M~(P); so a necessary condition for a
coincidence is vol M~(Q) = vol M~(P).  The program records, for every new tw = 2 class with V >= VMIN met on the walks,
SnapPy's solution type and volume of M~(Q) (numerical; built as in round44_stable_orbcover.py, then simplified and
randomised up to 16 times until a positively oriented solution appears; volume 0 is recorded when no geometric or
negatively-oriented solution is found) and flags every volume
within TOL of a candidate volume (then also the isometry signature is printed for a follow-up check).

  PYTHONPATH=PYLIB python3 -B round45_stable_b3walk.py B3TW2 OUT [--steps N] [--walks W] [--vmin 8] [--vmax 10]
        [--twmax 4] [--seed S] [--timelimit SEC]
  PYTHONPATH=PYLIB python3 -B round45_stable_b3walk.py --lt LTFILE...    (the same data for 'tw V code' lines)
Every recorded line also carries exact invariants of M~: H1 (integral homology) and H1c2 (the integral homology of
its 2-fold cyclic covers), both Smith normal forms computed by SnapPy from the triangulation.  The exact A_5 count of
Gamma(P) is computed afterwards from the codes by round40_stable_a5.cpp (--countonly 1 --tietze 1).
B3TW2: results/round41_stable_q2_b3tw2_counts.txt.gz (lines "count=C tw V code").
"""
import gzip
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round32_stable_moves import canon, unpack, forward_moves, inverse_moves  # noqa: E402
import round44_stable_orbcover as OC  # noqa: E402
import regina  # noqa: E402
import snappy  # noqa: E402

# candidates' tw = 2 volumes (round-44-stable sections 2.3-2.5; numerical)
CAND = {'C4': [14.6996925313, 15.5673143152, 16.6781599123, 16.9127442720, 17.1485149410, 18.0231501031, 20.03327],
        'R107': [17.8207610066, 19.0234848325, 19.3902275320, 19.6670395245, 20.0451709802, 21.1512048930,
                 20.8369856099, 21.4961552706]}


def decode_rows(code):
    c = [int(x) for x in code.split()]
    V = c[0]
    partner, perms = [], []
    for i in range(V):
        for l in range(4):
            b = 13 + (4 * i + l) * 5
            partner.append(4 * c[b] + c[b + 1])
            row = [-1] * 4
            others = [t for t in range(4) if t != l]
            for j, t in enumerate(others):
                row[t] = c[b + 2 + j]
            perms.append(tuple(row))
    return V, partner, perms


def poly_of(code):
    V, partner, perms = decode_rows(code)
    P = unpack((V, tuple(partner), tuple(perms)))
    P.validate()
    return P


def key_of(P):
    flat = []
    for x in canon(P):
        flat.extend(x if isinstance(x, tuple) else (x,))
    return ' '.join(map(str, flat))


RANDOMIZE = 16          # simplify, then up to 16 randomisations until SnapPy finds a positively oriented solution


def geometry(P):
    rows = [[P.partner[h]] + [P.perm[h].get(s, -1) for s in range(4)] for h in range(4 * P.V)]
    T = OC.build(regina, P.V, rows)
    D = regina.Triangulation3(T)
    if not D.isOrientable():
        D.makeDoubleCover()
    if not (D.isValid() and D.countVertices() == 1 and D.isOrientable()):
        return 'badcover', 0.0, None
    M = snappy.Manifold(D.isoSig())
    M.simplify()
    for _ in range(RANDOMIZE):
        if M.solution_type() == 'all tetrahedra positively oriented':
            break
        M.randomize()
    st = M.solution_type()
    vol = float(M.volume()) if st in ('all tetrahedra positively oriented',
                                      'contains negatively oriented tetrahedra') else 0.0
    return st.replace(' ', '_'), vol, M


def exact_inv(M):
    """Exact invariants of M~ (integer Smith normal forms; no numerics): H_1(M~) and the H_1 of its 2-fold cyclic
    covers (sorted)."""
    h1 = str(M.homology()).replace(' ', '')
    c2 = sorted(str(C.homology()).replace(' ', '') for C in M.covers(2, cover_type='cyclic'))
    return h1, '[' + ';'.join(c2) + ']'


def lt_mode(fn):
    """--lt FILE: the same data for every 'tw V code' line of FILE (candidates' and B^3's type samples)."""
    for i, l in enumerate(open(fn)):
        f = l.split()
        if not f:
            continue
        P = poly_of(' '.join(f[2:]))
        st, vol, M = geometry(P)
        h1, c2 = exact_inv(M) if M is not None else ('-', '-')
        print("%s:%d V=%d tw=%d sol=%s vol=%.8f H1=%s H1c2=%s" % (os.path.basename(fn), i + 1, P.V,
                                                                 sum(P.twisted()), st, vol, h1, c2))


def main():
    if sys.argv[1] == '--lt':
        for fn in sys.argv[2:]:
            lt_mode(fn)
        return
    src, outfn = sys.argv[1], sys.argv[2]
    arg = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
    steps, walks = arg('--steps', 400), arg('--walks', 20)
    vmin, vmax, twmax = arg('--vmin', 8), arg('--vmax', 10), arg('--twmax', 4)
    seed, tlim, tol = arg('--seed', 45), arg('--timelimit', 1800.0), arg('--tol', 1e-4)
    rng = random.Random(seed)
    roots = [l.split() for l in gzip.open(src, 'rt') if l.strip()]
    roots = [' '.join(f[3:]) for f in roots if f[1] == '2']
    out = open(outfn, 'w')
    seen = set()
    t0 = time.time()
    nrec = 0
    vols = {}
    flagged = 0
    for w in range(walks):
        if time.time() - t0 > tlim:
            break
        P = poly_of(rng.choice(roots))
        for s in range(steps):
            if time.time() - t0 > tlim:
                break
            V = P.V
            up = V < vmin or (V < vmax and rng.random() < 0.5)
            kind = 'N' if rng.random() < 0.6 else 'T'
            try:
                cand = forward_moves(P, kind) if up else inverse_moves(P, kind + 'inv')
            except Exception:  # noqa: BLE001
                cand = []
            cand = [Q for _, Q in cand if Q.V <= vmax and sum(Q.twisted()) <= twmax]
            if not cand:
                continue
            P = rng.choice(cand)
            if P.V >= vmin and sum(P.twisted()) == 2:
                k = key_of(P)
                if k in seen:
                    continue
                seen.add(k)
                st, vol, M = geometry(P)
                h1, c2 = exact_inv(M) if M is not None else ('-', '-')
                nrec += 1
                hit = [(c, x) for c, xs in CAND.items() for x in xs if abs(vol - x) < tol]
                line = "V=%d tw=2 sol=%s vol=%.8f H1=%s H1c2=%s walk=%d step=%d" % (P.V, st, vol, h1, c2, w, s)
                if hit:
                    flagged += 1
                    try:
                        line += " MATCH=%s isosig=%s" % (hit, M.isometry_signature())
                    except Exception as ex:  # noqa: BLE001
                        line += " MATCH=%s isosig=ERR(%s)" % (hit, type(ex).__name__)
                out.write(line + " code=" + k + "\n")
                out.flush()
                vb = round(vol, 4)
                vols[(P.V, st.startswith('all_tetrahedra_positively') or st.startswith('contains_neg'), vb)] = \
                    vols.get((P.V, st.startswith('all_tetrahedra_positively') or st.startswith('contains_neg'), vb), 0) + 1
    out.close()
    print("# recorded %d distinct tw = 2 classes with V in [%d, %d] (%.0f s); volume matches with candidates: %d"
          % (nrec, vmin, vmax, time.time() - t0, flagged))
    byV = {}
    for (V, geo, vb), c in vols.items():
        byV.setdefault(V, []).append((vb, geo, c))
    for V in sorted(byV):
        xs = sorted(byV[V])
        geo = [x for x in xs if x[1] and x[0] > 0.5]
        print("# V=%d: %d classes; %d volume values (geometric/negative-tet solutions with vol > 0.5): max %.4f; "
              "values >= 14: %s" % (V, sum(c for _, _, c in xs), len(geo), max([x[0] for x in geo] or [0]),
                                    [x[0] for x in geo if x[0] >= 14]))


if __name__ == '__main__':
    main()
