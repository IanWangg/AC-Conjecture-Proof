#!/usr/bin/env python3
"""Round 27, track newcand: systematic generation of torus-type balanced pairs with a finite
"local" symmetry group, deduplicated up to Aut(F2) and up to one frozen move, with a GAP
triviality test.

Definitions (see research/round-27-newcand.md, Section 1).
  * A cyclic word r is of torus type T(P,Q) (P > Q >= 2, gcd(P,Q) = 1) if r = theta(x^P y^Q)^{+-1}
    up to rotation for some theta in Aut(F2).  Frame Theta = mu(theta).
  * For Q = 2 the hidden reflection rho_r = Theta [[1,-P],[0,-1]] Theta^-1 lies in S^(r,s) for
    every partner s (Round 24 Prop. 5.3, Lean `hidden_mem_stab`).  For P, Q >= 3 there is none
    (Lemma 1.2 of the report: a hidden symmetry acts trivially on Z^2/<ab r>, so it is a reflection
    or a transvection along ab(r); T(P,Q) with P,Q >= 3 has stabiliser {+-I} in Out(F2) on its
    class, and iota is never inner on G_r).
  * The state stabiliser of U = (r, s): automorphisms sigma (mod Inn) with
    sigma({[r]^+-, [s]^+-}) = {[r]^+-, [s]^+-}; its matrix permutes {+-ab r, +-ab s}, so there are
    at most 8 candidates, each tested by lifting and comparing cyclic words.  These are Sigma-moves,
    hence elements of S(U).
  * G_loc(U) = < hidden reflections, state stabiliser >.  Any subgroup of GL2(Z) with more than 12
    elements is infinite (finite subgroups have order <= 12).

Pipeline:
  1. all torus words of every type T(P,Q) with P+Q <= LMAX, of cyclic length <= LMAX, with frames
     (BFS from x^P y^Q with the 7 Whitehead generators, restricted to length <= LMAX; complete by
     peak reduction);
  2. all unordered pairs with total length in [LMIN, LTOT] and det(ab r, ab s) = +-1;
  3. Aut-canonical keys (r25orb --canon-stdin; complete invariant of the Aut-orbit of a state);
  4. for each Aut-class: G_loc, torus keys (type + exact conjugacy class of the transported
     partner in G_{P,Q}, normalised over inversion and iota), merge of classes with a common torus
     key (they are AC-equivalent up to Aut by one frozen move, Lean `frozen_partner`);
  5. GAP coset enumeration over the trivial subgroup (index 1 PROVES triviality).

Usage:
  python3 -B experiments/round27_newcand_enum.py --engine R25ORB --lmax 15 --lmin 15 --ltot 20 \
      --out FILE.jsonl [--only-t2] [--gap gap] [--maxcosets 300000]
"""
import argparse
import json
import os
import subprocess
import sys
import time
from math import gcd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round24_chirality_tools import (cred, inv, canon_cyc, apply, matrix, mmul, minv,  # noqa: E402
                                     torus_type, torus_invariant)
from round24_chirality_t2n_words import lift  # noqa: E402

I2 = ((1, 0), (0, 1))
MI = ((-1, 0), (0, -1))

WH7 = [  # images of x, X, y, Y and the matrix (rows; columns = exponent vectors of images of x, y)
    ({'x': 'xy', 'X': 'YX', 'y': 'y', 'Y': 'Y'}, ((1, 0), (1, 1))),
    ({'x': 'xY', 'X': 'yX', 'y': 'y', 'Y': 'Y'}, ((1, 0), (-1, 1))),
    ({'x': 'x', 'X': 'X', 'y': 'yx', 'Y': 'XY'}, ((1, 1), (0, 1))),
    ({'x': 'x', 'X': 'X', 'y': 'yX', 'Y': 'xY'}, ((1, -1), (0, 1))),
    ({'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'}, ((0, 1), (1, 0))),
    ({'x': 'X', 'X': 'x', 'y': 'y', 'Y': 'Y'}, ((-1, 0), (0, 1))),
    ({'x': 'x', 'X': 'X', 'y': 'Y', 'Y': 'y'}, ((1, 0), (0, -1))),
]
SIGNED_PERMS = [((a, 0), (0, b)) for a in (1, -1) for b in (1, -1)] + \
               [((0, a), (b, 0)) for a in (1, -1) for b in (1, -1)]


def ab(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))


def torus_words(P, Q, lmax):
    """canonical cyclic word -> frame matrix Theta (word = theta(x^P y^Q)^{+-1} up to rotation)"""
    base = 'x' * P + 'y' * Q
    seen = {canon_cyc(base): I2}
    stack = [(base, I2)]
    while stack:
        w, M = stack.pop()
        for img, G in WH7:
            u = cred(''.join(img[c] for c in w))
            if len(u) > lmax:
                continue
            c = canon_cyc(u)
            if c in seen:
                continue
            GM = mmul(G, M)
            seen[c] = GM
            stack.append((u, GM))
    return seen


def hidden(P, Theta):
    beta = ((1, -P), (0, -1))
    return mmul(mmul(Theta, beta), minv(Theta))


def closure(gens, limit=24):
    seen = {I2}
    fr = [I2]
    while fr:
        nx = []
        for g in fr:
            for h in gens:
                p = mmul(g, h)
                if p not in seen:
                    seen.add(p)
                    nx.append(p)
                    if len(seen) > limit:
                        return None   # infinite (finite subgroups of GL2(Z) have order <= 12)
        fr = nx
    return seen


def state_stabiliser(r, s):
    """matrices of automorphisms (mod Inn) mapping {[r]^+-, [s]^+-} to itself"""
    cr, cs = canon_cyc(r), canon_cyc(s)
    B = ((ab(r)[0], ab(s)[0]), (ab(r)[1], ab(s)[1]))
    Bi = minv(B)
    out = []
    for Pm in SIGNED_PERMS:
        M = mmul(mmul(B, Pm), Bi)
        sig = lift(M)
        assert matrix(sig) == M
        ir, is_ = canon_cyc(cred(apply(sig, r))), canon_cyc(cred(apply(sig, s)))
        if Pm[0][1] == 0:
            ok = (ir == cr and is_ == cs)
        else:
            ok = (ir == cs and is_ == cr)
        if ok:
            out.append(M)
    return out


def tkey(r, s):
    """(torus key of relator r with partner s, mu(thinv)) or (None, None) if r is not torus.
    thinv is an automorphism with thinv(r) a rotation of (x^P y^Q)^{+-1}."""
    t = torus_type(r)
    if t is None:
        return None, None
    P, Q, thinv = t
    return (P, Q, repr(torus_invariant(cred(apply(thinv, s)), P, Q))), matrix(thinv)


class UF:
    def __init__(self):
        self.p = {}

    def find(self, a):
        self.p.setdefault(a, a)
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]
            a = self.p[a]
        return a

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.p[max(a, b)] = min(a, b)


def gap_indices(pairs, gap, maxcosets, chunk=200):
    def gw(w):
        return '*'.join({'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}[c] for c in w)
    res = []
    for i in range(0, len(pairs), chunk):
        part = pairs[i:i + chunk]
        lines = ['F := FreeGroup("x","y");; x := F.1;; y := F.2;;']
        for (a, b) in part:
            lines.append('G := F/[%s, %s];;' % (gw(a), gw(b)))
            lines.append('r := CallFuncList(function() local t; t := CosetTableFromGensAndRels('
                         'FreeGeneratorsOfFpGroup(G), RelatorsOfFpGroup(G), [] : max := %d, silent := true); '
                         'if t = fail then return -1; fi; return Length(t[1]); end, []);;' % maxcosets)
            lines.append('Print("IDX ", r, "\\n");')
        lines.append('QUIT;')
        out = subprocess.run([gap, '-q', '-b', '-o', '2g'], input='\n'.join(lines) + '\n',
                             capture_output=True, text=True).stdout
        idx = [int(l.split()[1]) for l in out.splitlines() if l.startswith('IDX ')]
        assert len(idx) == len(part), out[-2000:]
        res += idx
    return res


KNOWN = {  # earlier candidates and controls (name: pair)
    'C4': ('xxxxyXy', 'xyyyxYY'), 'C3': ('xxyXy', 'xyyyyyxYY'), 'R48': ('xxxyXXy', 'xyXYYYXy'),
    'R107': ('xxxxyXy', 'xyyyyxYYY'), 'R137': ('xxxyXXy', 'xyyyyyxYY'), 'R325': ('xxyXYXy', 'xyXyyXYYY'),
    'U17': ('xxxyXYXy', 'xyyyyxYYY'), 'U18a': ('xxxyXXy', 'xyyyyyyxYYY'), 'U18b': ('xxxyy', 'xyyyyyyxYYYYY'),
    'U18c': ('xxyXy', 'xyyyyyyyxYYYY'), 'AK3': ('xxxYYYY', 'xyxYXY'),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--engine', required=True)
    ap.add_argument('--lmax', type=int, default=15)
    ap.add_argument('--lmin', type=int, default=15)
    ap.add_argument('--ltot', type=int, default=20)
    ap.add_argument('--only-t2', action='store_true', help='only pairs with at least one T(2,n) relator')
    ap.add_argument('--out', required=True)
    ap.add_argument('--gap', default='gap')
    ap.add_argument('--maxcosets', type=int, default=300000)
    ap.add_argument('--nogap', action='store_true')
    ap.add_argument('--finite-only', action='store_true', help='drop classes whose local group is infinite')
    a = ap.parse_args()
    t0 = time.time()
    words = {}
    types = []
    for P in range(3, a.lmax):
        for Q in range(2, P):
            if gcd(P, Q) != 1 or P + Q > a.lmax:
                continue
            ws = torus_words(P, Q, a.lmax)
            types.append((P, Q, len(ws)))
            for w, Th in ws.items():
                assert w not in words
                words[w] = (P, Q, Th)
    print('torus types:', len(types), ' words:', len(words), ' (%.1fs)' % (time.time() - t0), file=sys.stderr)
    for P, Q, n in types:
        print('  T(%d,%d): %d' % (P, Q, n), file=sys.stderr)
    wl = sorted(words, key=lambda w: (len(w), w))
    pairs = []
    for i, r in enumerate(wl):
        ar = ab(r)
        for s in wl[i + 1:]:
            L = len(r) + len(s)
            if L > a.ltot:
                break
            if L < a.lmin:
                continue
            if a.only_t2 and words[r][1] != 2 and words[s][1] != 2:
                continue
            as_ = ab(s)
            if abs(ar[0] * as_[1] - ar[1] * as_[0]) != 1:
                continue
            pairs.append((r, s))
    print('pairs with det +-1:', len(pairs), ' (%.1fs)' % (time.time() - t0), file=sys.stderr)
    inp = ''.join('%s,%s\n' % p for p in pairs)
    res = subprocess.run([a.engine, '--canon-stdin'], input=inp, capture_output=True, text=True).stdout.splitlines()
    assert len(res) == len(pairs)
    classes = {}
    for p, line in zip(pairs, res):
        f = line.split()
        assert f[0] != 'OVERFLOW', line
        classes.setdefault((f[1], f[2]), []).append(p)
    print('Aut-classes:', len(classes), ' (%.1fs)' % (time.time() - t0), file=sys.stderr)
    # known candidates' canonical keys and torus keys
    kin = ''.join('%s,%s\n' % v for v in KNOWN.values())
    kres = subprocess.run([a.engine, '--canon-stdin'], input=kin, capture_output=True, text=True).stdout.splitlines()
    known_canon = {}
    known_tkeys = {}
    for (nm, (r, s)), line in zip(KNOWN.items(), kres):
        f = line.split()
        known_canon[(f[1], f[2])] = nm
        for k in (tkey(r, s)[0], tkey(s, r)[0]):
            if k is not None:
                known_tkeys.setdefault(k, nm)
    recs = []
    keys = sorted(classes, key=lambda k: (len(k[0]) + len(k[1]), k))
    for k in keys:
        r, s = classes[k][0]
        tr_, ts_ = words[r], words[s]
        gens, hid = [], []
        for (P, Q, Th) in (tr_, ts_):
            if Q == 2:
                h = hidden(P, Th)
                gens.append(h)
                hid.append(h)
            else:
                hid.append(None)
        st = state_stabiliser(r, s)
        G = closure(gens + st)
        trace = None
        if hid[0] is not None and hid[1] is not None:
            Pm = mmul(hid[0], hid[1])
            trace = Pm[0][0] + Pm[1][1]
        (k1, m1), (k2, m2) = tkey(r, s), tkey(s, r)
        recs.append({'canon': list(k), 'length': len(k[0]) + len(k[1]), 'example': [r, s],
                     'types': [[tr_[0], tr_[1]], [ts_[0], ts_[1]]],
                     'hidden': hid, 'trace': trace, 'state_stab': st,
                     'iota_state': MI in st, 'G_loc_order': (len(G) if G is not None else 0),
                     'G_loc': sorted(G) if G is not None else None,
                     'tkeys': [k1, k2], 'tmats': [m1, m2], 'n_members': len(classes[k]),
                     'known': known_canon.get(k) or known_tkeys.get(k1) or known_tkeys.get(k2)})
    print('local groups and torus keys done (%.1fs)' % (time.time() - t0), file=sys.stderr)
    # merge classes sharing a torus key (one frozen move up to Aut); frames as in the skeleton engine
    uf = UF()
    owner = {}
    for ci, rec in enumerate(recs):
        for kk in rec['tkeys']:
            if kk is not None:
                kk = tuple(kk)
                if kk in owner:
                    uf.union(ci, owner[kk])
                else:
                    owner[kk] = ci
    comp = {}
    for ci in range(len(recs)):
        comp.setdefault(uf.find(ci), []).append(ci)
    for root, members in comp.items():
        # BFS: class frame Phi_c (gamma_c(U_c) ~AC U_root), key frame Phi_k = Phi_c mu(thinv_c)^-1
        Phi = {root: I2}
        Kf = {}
        gens = [MI]
        queue = [root]
        while queue:
            c = queue.pop()
            rc = recs[c]
            if rc['G_loc'] is not None:
                gens += [mmul(mmul(Phi[c], g), minv(Phi[c])) for g in rc['G_loc']]
            else:
                gens.append(None)
            for kk, mm_ in zip(rc['tkeys'], rc['tmats']):
                if kk is None:
                    continue
                kk = tuple(kk)
                fk = mmul(Phi[c], minv(mm_))
                if kk in Kf:
                    gens.append(mmul(fk, minv(Kf[kk])))
                    continue
                Kf[kk] = fk
                for c2 in members:
                    rc2 = recs[c2]
                    for kk2, mm2 in zip(rc2['tkeys'], rc2['tmats']):
                        if kk2 is not None and tuple(kk2) == kk:
                            f2 = mmul(fk, mm2)
                            if c2 in Phi:
                                gens.append(mmul(f2, minv(Phi[c2])))
                            else:
                                Phi[c2] = f2
                                queue.append(c2)
        Gc = None if any(g is None for g in gens) else closure(gens)
        for c in members:
            recs[c]['merge_root'] = root
            recs[c]['merge_size'] = len(members)
            recs[c]['merged_group_order'] = (len(Gc) if Gc is not None else 0)
            recs[c]['frame_to_root'] = Phi[c]
        recs[root]['merged_group'] = sorted(Gc) if Gc is not None else None
    roots = sorted(comp)
    print('merged (frozen-move) classes:', len(roots), ' (%.1fs)' % (time.time() - t0), file=sys.stderr)
    if a.finite_only:
        keep = [r for r in roots if recs[r]['merged_group_order'] > 0]
        print('merged classes with finite certified group:', len(keep), file=sys.stderr)
        keepset = set(keep)
        recs = [rec for rec in recs if rec['merge_root'] in keepset]
        idx_of = {}
        roots = keep
    if not a.nogap:
        byroot = {}
        for rec in recs:
            byroot.setdefault(rec['merge_root'], rec)
        rlist = sorted(byroot)
        idx = gap_indices([byroot[r]['example'] for r in rlist], a.gap, a.maxcosets)
        ix_of = dict(zip(rlist, idx))
        for rec in recs:
            rec['cosets_trivial_subgroup'] = ix_of[rec['merge_root']]
            rec['trivial_group'] = ix_of[rec['merge_root']] == 1
        print('GAP done (%.1fs)' % (time.time() - t0), file=sys.stderr)
    with open(a.out, 'w') as f:
        for rec in recs:
            f.write(json.dumps(rec) + '\n')
    # summary by merged class
    if not a.nogap:
        from collections import Counter
        cnt = Counter()
        seen = set()
        for rec in recs:
            if rec['merge_root'] in seen:
                continue
            seen.add(rec['merge_root'])
            cnt[(rec['trivial_group'], rec['merged_group_order'])] += 1
        print('merged classes by (trivial, |certified group|):', dict(cnt), file=sys.stderr)


if __name__ == '__main__':
    main()
