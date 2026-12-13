#!/usr/bin/env python3
"""Round 27, track newcand: Lean certificates of the order-4 subgroups {+-I, +-rho} of S^(U) for the
T(2,n) + T(p,q) (p, q >= 3) survivors of the Round 27 filter (lean/ACResearch/Round27/NewcandOrder4.lean).
Copy-modify of experiments/round27_newcand_leangen.py (itself a copy of round25_c4_leangen.py): only
relators of type T(2,n) contribute a hidden reflection; iota (matrix -I) is always added
(research/round-27-newcand.md Lemma 1.1: iota(r) ~ r^-1 for every torus relator).

For every class U = (a, b) given on the command line (NAME=a,b) this computes, for each of
the two T(2,n)-type relators r (partner s):
  * a frame theta with theta(x^n y^2) = k r^e k^-1 (Nielsen inverse of the frame returned by
    round24_chirality_tools.torus_type),
  * the hidden reflection h = theta beta_n theta^-1 (beta_n: x -> x, y -> y^-1 x^-n) and g, e2
    with h(r) = g r^e2 g^-1,
and, if requested (suffix :iota), conjugators g1, g2 with iota(r_i) = g_i r_i^-1 g_i^-1 for
iota: x -> x^-1, y -> y^-1.  It then closes the generated matrix group (must be finite), finds
a word in the generators for every element, and prints a Lean file that proves, with the
Round 24 framework (hidden_mem_stab, hidden_mem_stab2, mem_stab_of_inv_both, le_mu_of_words,
matOf), that every matrix of the group is mu of an element of stab U.  Every word identity is
re-checked here by free reduction and again in Lean by `decide` (kernel evaluation).

    python3 -B experiments/round27_newcand_leangen4.py R63=xxxYXXY,xyxYYYxYYY:iota ... > FILE.lean
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round24_chirality_tools import torus_type, red, inv, apply, compose, matrix  # noqa: E402
from round24_chirality_leangen import nielsen_inverse, is_inverse, find_conj, L  # noqa: E402


def mm(p, q):
    (a, b), (c, d) = p
    (e, f), (g, h) = q
    return ((a * e + b * g, a * f + b * h), (c * e + d * g, c * f + d * h))


def quad(m):
    return '(%d, %d, %d, %d)' % (m[0][0], m[0][1], m[1][0], m[1][1])


def hidden_data(r, s, idx):
    P, Q, thinv = torus_type(r)
    assert Q == 2, (r, P, Q)
    thinv = (red(thinv[0]), red(thinv[1]))
    th = nielsen_inverse(thinv)
    assert is_inverse(th, thinv)
    e, k = find_conj(red(apply(th, 'x' * P + 'yy')), r)
    h = compose(th, compose(('x', 'Y' + 'X' * P), thinv))
    h = (red(h[0]), red(h[1]))
    e2, g = find_conj(red(apply(h, r)), r)
    # independent re-checks by free reduction
    assert red(apply(th, 'x' * P + 'yy')) == red(k + (r if e == 1 else inv(r)) + inv(k))
    assert red(apply(h, r)) == red(g + (r if e2 == 1 else inv(r)) + inv(g))
    return dict(idx=idx, r=r, P=P, theta=th, theta_inv=thinv, k=k, e=e, h=h, g=g, e2=e2,
                matrix=matrix(h))


def closure(gens):
    """BFS closure of a finite matrix group; returns {matrix: shortest word (list of gen idx)}"""
    I = ((1, 0), (0, 1))
    words = {I: []}
    frontier = [I]
    while frontier:
        nxt = []
        for m in frontier:
            for gi, g in enumerate(gens):
                p = mm(m, g)
                if p not in words:
                    words[p] = words[m] + [gi]
                    nxt.append(p)
                    if len(words) > 48:
                        raise ValueError('group is not finite of order <= 12')
        frontier = nxt
    return words


def lean_class(nm, a, b, want_iota):
    out = ['/-- `%s = (%s, %s)` -/' % (nm, a, b), 'def rel%s₁ : F2 := %s' % (nm, L(a)),
           'def rel%s₂ : F2 := %s' % (nm, L(b)), '']
    rows = []
    for (r_, s_, i_) in ((a, b, 1), (b, a, 2)):
        tt = torus_type(r_)
        assert tt is not None, ('not a torus relator', r_)
        if tt[1] == 2:
            rows.append(hidden_data(r_, s_, i_))
    assert rows, 'no T(2,n) relator'
    sel, selm, mats, proofs, matproofs = [], [], [], [], []
    for d in rows:
        tn = 'theta%s_%d' % (nm, d['idx'])
        th, ti = d['theta'], d['theta_inv']
        hname = '%s * betaN %d * %s⁻¹' % (tn, d['P'], tn)
        out += ['/-- frame of the T(2,%d)-relator `%s` of %s: `θ(x^%d y²)` is conjugate to it -/'
                % (d['P'], d['r'], nm, d['P']),
                'def %s : MulAut F2 :=' % tn,
                '  autOf %s %s %s %s' % (L(th[0]), L(th[1]), L(ti[0]), L(ti[1])),
                '    (by decide) (by decide) (by decide) (by decide)', '',
                'set_option maxRecDepth 8192 in',
                '/-- the hidden reflection of `%s` (matrix `%s`) lies in `S(%s)` -/'
                % (d['r'], [list(m) for m in d['matrix']], nm),
                'theorem hidden%s_%d_mem_stab : %s ∈ stab (rel%s₁, rel%s₂) := by'
                % (nm, d['idx'], hname, nm, nm),
                '  apply %s %s %d _ %s %s' % ('hidden_mem_stab' if d['idx'] == 1 else 'hidden_mem_stab₂',
                                             tn, d['P'], L(d['k']), L(d['g'])),
                '  · exact %s (by decide)' % ('Or.inl' if d['e'] == 1 else 'Or.inr'),
                '  · exact %s (by decide)' % ('Or.inl' if d['e2'] == 1 else 'Or.inr'), '',
                'set_option maxRecDepth 8192 in',
                'theorem matOf_h%s_%d : matOf (%s) = %s := by decide' % (nm, d['idx'], hname, quad(d['matrix'])),
                '']
        sel.append(hname)
        selm.append(quad(d['matrix']))
        mats.append(d['matrix'])
        proofs.append('hidden%s_%d_mem_stab' % (nm, d['idx']))
        matproofs.append('matOf_h%s_%d' % (nm, d['idx']))
    if want_iota:
        e1, g1 = find_conj(red(apply(('X', 'Y'), a)), a)
        e2, g2 = find_conj(red(apply(('X', 'Y'), b)), b)
        assert e1 == -1 and e2 == -1, 'iota does not invert both relators'
        out += ['/-- `ι : x ↦ x⁻¹, y ↦ y⁻¹` (matrix `-I`) lies in `S(%s)` -/' % nm,
                'theorem iota_mem_stab_%s : iotaAut ∈ stab (rel%s₁, rel%s₂) := by' % (nm, nm, nm),
                '  apply mem_stab_of_inv_both iotaAut %s %s' % (L(g1), L(g2)),
                '  · decide', '  · decide', '']
        sel.append('iotaAut')
        selm.append('mI')
        mats.append(((-1, 0), (0, -1)))
        proofs.append('iota_mem_stab_%s' % nm)
        matproofs.append('matOf_iota')
    words = closure(mats)
    elems = sorted(words, key=lambda m: (len(words[m]), m))
    out += ['/-- the group generated by the hidden reflections%s of %s (order %d) -/'
            % (' and ι' if want_iota else '', nm, len(elems)),
            'def G%s : List M2Z :=' % nm,
            '  [' + ', '.join(quad(m) for m in elems) + ']', '',
            'theorem G%s_length : G%s.length = %d := by decide' % (nm, nm, len(elems)),
            'theorem G%s_nodup : G%s.Nodup := by decide' % (nm, nm),
            'theorem G%s_closed : ∀ p ∈ G%s, ∀ q ∈ G%s, mm p q ∈ G%s := by decide' % (nm, nm, nm, nm), '',
            'def sel%s : ℕ → MulAut F2' % nm]
    n = len(sel)
    for i in range(n - 1):
        out.append('  | %d => %s' % (i, sel[i]))
    out += ['  | _ => %s' % sel[n - 1], '', 'def selm%s : ℕ → M2Z' % nm]
    for i in range(n - 1):
        out.append('  | %d => %s' % (i, selm[i]))
    out += ['  | _ => %s' % selm[n - 1], '',
            'def words%s : List (List ℕ) :=' % nm,
            '  [' + ', '.join('[' + ', '.join(str(i) for i in words[m]) + ']' for m in elems) + ']', '',
            '/-- every matrix of `G%s` is `μ` of an element of `S(%s)` -/' % (nm, nm),
            'theorem G%s_le_mu_stab : ∀ m ∈ G%s, ∃ σ ∈ stab (rel%s₁, rel%s₂), matOf σ = m := by'
            % (nm, nm, nm, nm),
            '  refine le_mu_of_words sel%s selm%s ?_ ?_ G%s words%s (by decide)' % (nm, nm, nm, nm),
            '  · intro n', '    match n with']
    for i in range(n - 1):
        out.append('    | %d => exact %s' % (i, proofs[i]))
    out += ['    | _ + %d => exact %s' % (n - 1, proofs[n - 1]), '  · intro n', '    match n with']
    for i in range(n - 1):
        out.append('    | %d => exact %s' % (i, matproofs[i]))
    out += ['    | _ + %d => exact %s' % (n - 1, matproofs[n - 1]), '']
    summary = dict(name=nm, pair=(a, b), types=[d['P'] for d in rows],
                   reflections=[d['matrix'] for d in rows], iota=want_iota, order=len(elems))
    return '\n'.join(out), summary


HEADER = '''import ACResearch.Round24.Chirality

/-!
# Round 27, track newcand: order-4 subgroups `{±I, ±ρ}` of `Ŝ(U)` for T(2,n)+T(p,q) survivors

Generated by `python3 -B experiments/round27_newcand_leangen4.py %s`.

For each class `U = (r₁, r₂)` (balanced presentations of the trivial group that survive the
Round 27 filter, `research/round-27-newcand.md` §3) one relator is of torus type T(2,n) and the other of
type T(p,q) with p, q ≥ 3.  The hidden reflection `θ β_n θ⁻¹` of the T(2,n) relator lies in `S(U)`
(Round 24 `hidden_mem_stab`, `hidden_mem_stab₂`) and `ι : x ↦ x⁻¹, y ↦ y⁻¹` lies in `S(U)`
(`mem_stab_of_inv_both`).  `G…_le_mu_stab` proves that every matrix of the listed 4-element group
`G…` (closure checked by `decide`) is `μ` of an element of `S(U)`.  No `sorry`, no `native_decide`:
every `decide` is checked by the kernel.
-/

namespace ACResearch.Round27.NewcandOrder4

open ACResearch.Round24.Chirality
'''


def main(argv):
    specs = [a for a in argv if '=' in a]
    parts, summaries = [], []
    for sp in specs:
        nm, rest = sp.split('=', 1)
        want_iota = rest.endswith(':iota')
        if want_iota:
            rest = rest[:-5]
        a, b = rest.split(',')
        txt, summ = lean_class(nm, a, b, want_iota)
        parts.append(txt)
        summaries.append(summ)
    if '--summary' in argv:
        for s in summaries:
            print(s)
        return
    print(HEADER % ' '.join(specs))
    print('\n'.join(parts))
    print('end ACResearch.Round27.NewcandOrder4')


if __name__ == '__main__':
    main(sys.argv[1:])
