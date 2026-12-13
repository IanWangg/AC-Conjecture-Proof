#!/usr/bin/env python3
"""Round 27 (track newcand): generate a Lean proof that S^(V) is infinite for the W-family classes
V21 = (xxxYXyXY, xyyyyyxYYYYYY) and V23 = (xxxYXyXY, xyyyyyyxYYYYYYY) (order-12 subgroups in
lean/ACResearch/Round27/NewcandSurvey.lean).  Copy-modify of experiments/round27_newcand_r48_leangen.py
(itself a copy-modify of the Round 26 U17 generator).  Here the T(2,3) relator is the FIRST relator.

Structure (no sorry, no native_decide; all computations by `decide`):
  1. theta : MulAut F2 with theta(V) = (r_hat, s_hat), r_hat a conjugate of (x^3 y^2)^{+-1}.
  2. Path A (frozen moves of the T(2,3) relator, theta-coordinates) checked by the Round 24 verified
     checker (LeanCert.check): (r_hat, s_hat) ~AC (r_hat, v), v the twisted T(2,n) partner
     v_n = xyxyxy.A(XYXY.A)^(m-1).Xyxyxy.B(xyxy.B)^(m-2) (A = XYYXYXYY, B = xyyxyxyy, n = 2m+1)
     found by the Round 26 skeleton at L_t = 150.
  3. The hidden reflection thetaV * betaN n * thetaV^-1 of v lies in stab (r_hat, v)
     (Round 24 `hidden_mem_stab2`), hence H = theta^-1 * (...) * theta lies in stab V.
  4. matOf H = (-1, -13, 0, 1), not in the order-12 group GV; with g0 = h1*h2*h1 (the hidden
     reflections of V, copied from NewcandSurvey.lean) of matrix (-1, -3, 0, 1), sigma1 = H * g0 has
     matrix (1, -10, 0, 1) and matOf (sigma1^k) = (1, -10k, 0, 1): the set of matrices is infinite.
Usage: python3 -B experiments/round27_newcand_wesc_leangen.py V21|V23 OUT.lean
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round26_families_cert as C  # noqa: E402

red, inv, apply, compose = C.red, C.inv, C.apply, C.compose

CLASSES = {'V21': (['xxxYXyXY', 'xyyyyyxYYYYYY'], 5), 'V23': (['xxxYXyXY', 'xyyyyyyxYYYYYYY'], 6)}
MH_EXPECTED = ((-1, -13), (0, 1))
SURVEY = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lean', 'ACResearch', 'Round27',
                      'NewcandSurvey.lean')


def partner(m):
    A, B = 'XYYXYXYY', 'xyyxyxyy'
    return 'xyxyxy' + A + ('XYXY' + A) * (m - 1) + 'Xyxyxy' + B + ('xyxy' + B) * (m - 2)


def lw(w):
    """Lean list literal for LeanCert words"""
    m = {'x': 'a', 'X': 'A', 'y': 'b', 'Y': 'B'}
    return '[' + ', '.join(m[c] for c in w) + ']'


def fg(w):
    """F2 element FreeGroup.mk [...]"""
    return 'FreeGroup.mk ' + lw(w)


def lean_moves(moves):
    out = []
    for m in moves:
        if m['op'] == 'inv':
            out.append('.inv %d' % m['i'])
        elif m['op'] == 'conj':
            out.append('.conj %d %s' % (m['i'], lw(m['w'])))
        elif m['op'] == 'mul':
            i, j = m['i'], m['j']
            if m['sign'] == 1:
                out.append('.mul %d %d' % (i, j))
            else:
                out += ['.inv %d' % j, '.mul %d %d' % (i, j), '.inv %d' % j]
    return out


def survey_block(name):
    s = open(SURVEY).read()
    a = s.index('/-- `%s = (' % name)
    b = s.index('/-- `ι : x ↦ x⁻¹', a)
    c = s.index('def G%s : List M2Z :=' % name)
    d = s.index('\n\n', c)
    return s[a:b].rstrip() + '\n\n' + s[c:d].rstrip() + '\n'


def main():
    NAME, outp = sys.argv[1], sys.argv[2]
    U, mpar = CLASSES[NAME]
    NV = 2 * mpar + 1
    V40 = partner(mpar)
    t, o = 0, 1
    P, Q, th, thi = C.torus_type_seq(U[t])
    assert (P, Q) == (3, 2)
    R = 'x' * P + 'y' * Q
    nfo = C.TorusNF(P, Q)
    r_hat, s_hat = red(apply(th, U[t])), red(apply(th, U[o]))
    v = None
    for vv in (V40, C.iota(V40)):
        res = C.explicit_conjugacy(nfo, s_hat, vv)
        if res:
            v = vv
            break
    assert v is not None
    eps, g, N = res
    movesA = []
    if eps == -1:
        movesA.append(C.mv_inv(o))
    if g:
        movesA.append(C.mv_conj(o, g))
    movesA += C.multiply_by_witness(o, t, r_hat, None, N, R)
    state0 = [r_hat, s_hat]
    st = C.apply_moves(state0, movesA)
    assert st == [r_hat, v]
    n, _, phi, phii = C.torus_type_seq(v)
    assert n == NV
    Rn = 'x' * n + 'yy'
    beta = ('x', 'Y' + 'X' * n)
    vphi = red(apply(phi, v))
    dl, d = C.conj_witness(vphi, Rn)
    D = red(inv(apply(phii, d)))
    assert red(apply(phii, Rn)) == red(D + (v if dl == 1 else inv(v)) + inv(D))
    vbeta = red(apply(beta, vphi))
    hv = red(apply(phii, vbeta))
    h = compose(phii, compose(beta, phi))
    assert hv == red(apply(h, v))
    eta, c2 = C.conj_witness(hv, v)
    assert eta == -1
    lm = lean_moves(movesA)
    H = compose(thi, compose(h, th))
    MH = C.matrix(H)
    assert MH == MH_EXPECTED, MH
    print('partner variant: %s; path A: %d LeanCert moves; |r_hat|=%d |s_hat|=%d |v|=%d |vphi|=%d |vbeta|=%d |hv|=%d |c2|=%d |D|=%d'
          % ('v' if v == V40 else 'iota(v)', len(lm), len(r_hat), len(s_hat), len(v), len(vphi), len(vbeta), len(hv), len(c2), len(D)))
    rel1, rel2 = 'rel%s₁' % NAME, 'rel%s₂' % NAME
    h1n = 'thetaV%s_1 * betaN 3 * thetaV%s_1⁻¹' % (NAME[1:], NAME[1:])
    h2n = 'thetaV%s_2 * betaN %d * thetaV%s_2⁻¹' % (NAME[1:], NV, NAME[1:])

    L = []
    w = L.append
    w('import ACResearch.Round24.LeanCert')
    w('import ACResearch.Round24.Chirality')
    w('import Mathlib.Data.Set.Finite.Basic')
    w('')
    w('set_option maxRecDepth 200000')
    w('')
    w('/-!')
    w('# Round 27, track `newcand`: `Ŝ(%s)` is infinite' % NAME)
    w('')
    w('Generated by `python3 -B experiments/round27_newcand_wesc_leangen.py %s` (copy-modify of the R48' % NAME)
    w('generator, itself a copy-modify of the Round 26 generator for U₁₇).')
    w('')
    w('`%s = (%s, %s)` has an order-12 subgroup `G%s ⊆ Ŝ(%s)` (`NewcandSurvey.lean`; the hidden' % (NAME, U[0], U[1], NAME, NAME))
    w('reflections and `G%s` are copied here verbatim).  The Round 26 torus skeleton at partner length 150' % NAME)
    w('finds that the frozen family of the T(2,3)-relator `%s` contains a twisted partner `v`' % U[0])
    w('(%d letters, in coordinates where the relator is `x³y²`) that is itself a T(2,%d) word; its hidden' % (len(v), NV))
    w('reflection is not in `G%s`.  Here:' % NAME)
    w('')
    w('* `theta` maps `%s` to `(rHat, sHat)` (`act_theta`), `rHat` a conjugate of `(x³y²)^{±1}`;' % NAME)
    w('* `check1`…: the verified checker of Round 24 (`LeanCert.check`, kernel evaluation by')
    w('  `decide`) accepts %d moves `(rHat, sHat) → (rHat, v)` in chunks (path A: frozen moves of' % len(lm))
    w('  `rHat`);')
    w('* `hidden_v` : the hidden reflection of `v` lies in `stab (rHat, v)` (`hidden_mem_stab₂`);')
    w('* `H_mem_stab`, `matOf_H : matOf H = (-1, -13, 0, 1)`, `escape` (not in `G%s`);' % NAME)
    w('* `stab%s_matrices_infinite` : with `g0 = h₁ * h₂ * h₁` (matrix `(-1, -3, 0, 1)`),' % NAME)
    w('  `σ₁ = H * g0` has matrix `(1, -10, 0, 1)`, so `{matOf σ | σ ∈ stab %s}` (that is, `Ŝ(%s)`) is infinite.' % (NAME, NAME))
    w('')
    w('No `sorry`, no `native_decide`.')
    w('-/')
    w('')
    w('namespace ACResearch.Round27.Newcand%s' % NAME)
    w('')
    w('open ACResearch.Round24.Chirality')
    w('')
    w('/-! ### Transfer from the tuple-based `ACEquiv` (LeanMoves) to the pair-based one (Chirality) -/')
    w('')
    w('theorem fin2_cases (k : Fin 2) : k = 0 ∨ k = 1 :=')
    w('  (Fin.forall_fin_two (p := fun k : Fin 2 => k = 0 ∨ k = 1)).mpr ⟨Or.inl rfl, Or.inr rfl⟩ k')
    w('')
    w('theorem chir_of_step {G : Type*} [Group G] {r s : Fin 2 → G}')
    w('    (h : ACResearch.Round24.ACStep r s) :')
    w('    ACResearch.Round24.Chirality.ACEquiv (r 0, r 1) (s 0, s 1) := by')
    w('  have n01 : (0 : Fin 2) ≠ 1 := by decide')
    w('  have n10 : (1 : Fin 2) ≠ 0 := by decide')
    w('  cases h with')
    w('  | inv i =>')
    w('    rcases fin2_cases i with rfl | rfl')
    w('    · simp only [Function.update_self, Function.update_of_ne n10]')
    w('      exact ACEquiv.step (ACStep.inv₁ (r 0) (r 1))')
    w('    · simp only [Function.update_self, Function.update_of_ne n01]')
    w('      exact ACEquiv.step (ACStep.inv₂ (r 0) (r 1))')
    w('  | mulRight i j hij =>')
    w('    rcases fin2_cases i with rfl | rfl <;> rcases fin2_cases j with rfl | rfl')
    w('    · exact absurd rfl hij')
    w('    · simp only [Function.update_self, Function.update_of_ne n10]')
    w('      exact ACEquiv.step (ACStep.mul₁ (r 0) (r 1))')
    w('    · simp only [Function.update_self, Function.update_of_ne n01]')
    w('      exact ACEquiv.step (ACStep.mul₂ (r 0) (r 1))')
    w('    · exact absurd rfl hij')
    w('  | mulLeft i j hij =>')
    w('    rcases fin2_cases i with rfl | rfl <;> rcases fin2_cases j with rfl | rfl')
    w('    · exact absurd rfl hij')
    w('    · simp only [Function.update_self, Function.update_of_ne n10]')
    w('      have h1 := ACEquiv.step (ACStep.mul₁ (r 0) (r 1))')
    w('      have h2 := ACEquiv.step (ACStep.conj₁ (r 0 * r 1) (r 1) (r 1))')
    w('      have e : r 1 * (r 0 * r 1) * (r 1)⁻¹ = r 1 * r 0 := by group')
    w('      rw [e] at h2')
    w('      exact h1.trans h2')
    w('    · simp only [Function.update_self, Function.update_of_ne n01]')
    w('      have h1 := ACEquiv.step (ACStep.mul₂ (r 0) (r 1))')
    w('      have h2 := ACEquiv.step (ACStep.conj₂ (r 0) (r 1 * r 0) (r 0))')
    w('      have e : r 0 * (r 1 * r 0) * (r 0)⁻¹ = r 0 * r 1 := by group')
    w('      rw [e] at h2')
    w('      exact h1.trans h2')
    w('    · exact absurd rfl hij')
    w('  | conj i g =>')
    w('    rcases fin2_cases i with rfl | rfl')
    w('    · simp only [Function.update_self, Function.update_of_ne n10]')
    w('      exact ACEquiv.step (ACStep.conj₁ (r 0) (r 1) g)')
    w('    · simp only [Function.update_self, Function.update_of_ne n01]')
    w('      exact ACEquiv.step (ACStep.conj₂ (r 0) (r 1) g)')
    w('')
    w('theorem chir_of_acequiv {G : Type*} [Group G] {r s : Fin 2 → G}')
    w('    (h : ACResearch.Round24.ACEquiv r s) :')
    w('    ACResearch.Round24.Chirality.ACEquiv (r 0, r 1) (s 0, s 1) := by')
    w('  induction h with')
    w('  | refl => exact ACEquiv.refl _')
    w('  | tail _ hst ih => exact ih.trans (chir_of_step hst)')
    w('')
    w('/-! ### The class and its order-12 group (copied from `NewcandSurvey.lean`) -/')
    w('')
    for line in survey_block(NAME).split('\n'):
        w(line)
    w('/-! ### Words -/')
    w('')
    w('abbrev a : Fin 2 × Bool := (0, true)')
    w('abbrev A : Fin 2 × Bool := (0, false)')
    w('abbrev b : Fin 2 × Bool := (1, true)')
    w('abbrev B : Fin 2 × Bool := (1, false)')
    w('')
    w('/-- `θ(%s)` (a conjugate of `(x³y²)^{±1}`) -/' % U[0])
    w('def rHatW : List (Fin 2 × Bool) := %s' % lw(r_hat))
    w('/-- `θ(%s)` -/' % U[1])
    w('def sHatW : List (Fin 2 × Bool) := %s' % lw(s_hat))
    w('/-- the twisted T(2,%d) partner found by the skeleton -/' % NV)
    w('def vW : List (Fin 2 × Bool) := %s' % lw(v))
    w('')
    w('/-- `θ : x ↦ %s, y ↦ %s` (inverse `x ↦ %s, y ↦ %s`) -/' % (th[0], th[1], thi[0], thi[1]))
    w('def theta : MulAut F2 :=')
    w('  autOf (%s) (%s) (%s) (%s)' % (fg(th[0]), fg(th[1]), fg(thi[0]), fg(thi[1])))
    w('    (by decide) (by decide) (by decide) (by decide)')
    w('')
    w('theorem theta_r : theta %s = FreeGroup.mk rHatW := by decide' % rel1)
    w('theorem theta_s : theta %s = FreeGroup.mk sHatW := by decide' % rel2)
    w('')
    w('theorem act_theta : act theta (%s, %s) = (FreeGroup.mk rHatW, FreeGroup.mk sHatW) := by' % (rel1, rel2))
    w('  simp only [act, theta_r, theta_s]')
    w('')
    w('/-! ### Path A: frozen moves of `rHat` (verified checker, kernel evaluation) -/')
    w('')
    CH = 100
    chunks = [lm[k:k + CH] for k in range(0, len(lm), CH)]
    states = [list(state0)]
    stl = list(state0)
    for chk in chunks:
        for mv in chk:
            parts = mv.split(' ', 2)
            op, i1 = parts[0], int(parts[1])
            if op == '.inv':
                stl[i1] = red(inv(stl[i1]))
            elif op == '.mul':
                stl[i1] = red(stl[i1] + stl[int(parts[2])])
            else:
                gw = ''.join({'a': 'x', 'A': 'X', 'b': 'y', 'B': 'Y'}[c.strip()] for c in parts[2].strip('[]').split(',') if c.strip())
                stl[i1] = red(gw + stl[i1] + inv(gw))
        states.append(list(stl))
    assert states[-1] == [r_hat, v]
    w('/-- intermediate states of path A (checkpoints every %d moves) -/' % CH)
    for k, stt in enumerate(states):
        if k == 0:
            w('def st0 : Fin 2 → ACResearch.Round24.Cert.Word := ![rHatW, sHatW]')
        elif k == len(states) - 1:
            w('def st%d : Fin 2 → ACResearch.Round24.Cert.Word := ![rHatW, vW]' % k)
        else:
            w('def st%d : Fin 2 → ACResearch.Round24.Cert.Word := ![%s, %s]' % (k, lw(stt[0]), lw(stt[1])))
    w('')
    for k, chk in enumerate(chunks):
        w('def mv%d : List ACResearch.Round24.Cert.Move := [' % (k + 1))
        for q in range(0, len(chk), 6):
            w('  ' + ', '.join(chk[q:q + 6]) + (',' if q + 6 < len(chk) else ''))
        w(']')
        w('')
        w('theorem check%d : ACResearch.Round24.Cert.check st%d st%d mv%d = true := by decide' % (k + 1, k, k + 1, k + 1))
        w('')
    w('theorem pathA_tuple : ACResearch.Round24.ACEquiv (ACResearch.Round24.Cert.decode st0)')
    w('    (ACResearch.Round24.Cert.decode st%d) :=' % len(chunks))
    expr = 'ACResearch.Round24.Cert.check_sound check1'
    for k in range(2, len(chunks) + 1):
        expr = '(%s).trans (ACResearch.Round24.Cert.check_sound check%d)' % (expr, k)
    w('  ' + expr)
    w('')
    w('theorem pathA : ACEquiv (FreeGroup.mk rHatW, FreeGroup.mk sHatW) (FreeGroup.mk rHatW, FreeGroup.mk vW) :=')
    w('  chir_of_acequiv pathA_tuple')
    w('')
    w('/-! ### The hidden reflection of `v` -/')
    w('')
    w('/-- `θ_v : x ↦ %s, y ↦ %s` with `θ_v(x^%d y²)` conjugate to `v^{±1}` -/' % (phii[0], phii[1], NV))
    w('def thetaV : MulAut F2 :=')
    w('  autOf (%s) (%s) (%s) (%s)' % (fg(phii[0]), fg(phii[1]), fg(phi[0]), fg(phi[1])))
    w('    (by decide) (by decide) (by decide) (by decide)')
    w('')
    kD = fg(D)
    w('theorem thetaV_rel : thetaV (gx ^ %d * gy ^ 2) = (%s) * (FreeGroup.mk vW)%s * (%s)⁻¹ := by decide'
      % (NV, kD, '' if dl == 1 else '⁻¹', kD))
    w('')
    w('theorem thetaV_inv_v : thetaV⁻¹ (FreeGroup.mk vW) = %s := by decide' % fg(vphi))
    w('theorem beta_vphi : betaN %d (%s) = %s := by decide' % (NV, fg(vphi), fg(vbeta)))
    w('theorem thetaV_vbeta : thetaV (%s) = (%s) * (FreeGroup.mk vW)⁻¹ * (%s)⁻¹ := by decide'
      % (fg(vbeta), fg(c2), fg(c2)))
    w('')
    w('theorem hidden_v_acts : (thetaV * betaN %d * thetaV⁻¹) (FreeGroup.mk vW) =' % NV)
    w('    (%s) * (FreeGroup.mk vW)⁻¹ * (%s)⁻¹ := by' % (fg(c2), fg(c2)))
    w('  rw [MulAut.mul_apply, MulAut.mul_apply, thetaV_inv_v, beta_vphi, thetaV_vbeta]')
    w('')
    w('theorem hidden_v : thetaV * betaN %d * thetaV⁻¹ ∈ stab (FreeGroup.mk rHatW, FreeGroup.mk vW) :=' % NV)
    w('  hidden_mem_stab₂ thetaV %d (FreeGroup.mk vW) (%s) (%s) (FreeGroup.mk rHatW)' % (NV, kD, fg(c2)))
    w('    (%s thetaV_rel) (Or.inr hidden_v_acts)' % ('Or.inl' if dl == 1 else 'Or.inr'))
    w('')
    w('/-! ### Transport to `%s` -/' % NAME)
    w('')
    w('/-- the element of `S(%s)` -/' % NAME)
    w('def H : MulAut F2 := theta⁻¹ * (thetaV * betaN %d * thetaV⁻¹) * theta' % NV)
    w('')
    w('theorem H_mem_stab : H ∈ stab (%s, %s) := by' % (rel1, rel2))
    w('  have h1 : thetaV * betaN %d * thetaV⁻¹ ∈ stab (FreeGroup.mk rHatW, FreeGroup.mk sHatW) := by' % NV)
    w('    rw [stab_eq_of_equiv pathA]')
    w('    exact hidden_v')
    w('  rw [← act_theta] at h1')
    w('  exact (mem_stab_act _ theta _).1 h1')
    w('')
    w('theorem matOf_theta_inv : matOf theta⁻¹ = %s := by decide' % str(tuple(x for row in C.matrix(thi) for x in row)))
    w('theorem matOf_theta : matOf theta = %s := by decide' % str(tuple(x for row in C.matrix(th) for x in row)))
    w('theorem matOf_thetaV : matOf thetaV = %s := by decide' % str(tuple(x for row in C.matrix(phii) for x in row)))
    w('theorem matOf_thetaV_inv : matOf thetaV⁻¹ = %s := by decide' % str(tuple(x for row in C.matrix(phi) for x in row)))
    w('theorem matOf_betaNV : matOf (betaN %d) = (1, -%d, 0, -1) := by decide' % (NV, NV))
    w('')
    w('theorem matOf_H : matOf H = (-1, -13, 0, 1) := by')
    w('  simp only [H, matOf_mul, matOf_theta_inv, matOf_theta, matOf_thetaV, matOf_thetaV_inv, matOf_betaNV]')
    w('  decide')
    w('')
    w('theorem matOf_H_not_mem : ((-1, -13, 0, 1) : M2Z) ∉ G%s := by decide' % NAME)
    w('')
    w('/-- `μ(H) ∉ G%s`: an element of `Ŝ(%s)` outside the order-12 group of `NewcandSurvey.lean`. -/' % (NAME, NAME))
    w('theorem escape : ∃ σ ∈ stab (%s, %s), matOf σ = (-1, -13, 0, 1) ∧ matOf σ ∉ G%s :=' % (rel1, rel2, NAME))
    w('  ⟨H, H_mem_stab, matOf_H, by rw [matOf_H]; exact matOf_H_not_mem⟩')
    w('')
    w('/-! ### `Ŝ(%s)` is infinite -/' % NAME)
    w('')
    w('/-- `h₁ * h₂ * h₁` (hidden reflections of %s), matrix `(-1, -3, 0, 1)` -/' % NAME)
    w('def g0 : MulAut F2 := (%s) * (%s) * (%s)' % (h1n, h2n, h1n))
    w('')
    w('theorem g0_mem : g0 ∈ stab (%s, %s) :=' % (rel1, rel2))
    w('  Subgroup.mul_mem _ (Subgroup.mul_mem _ hidden%s_1_mem_stab hidden%s_2_mem_stab) hidden%s_1_mem_stab' % (NAME, NAME, NAME))
    w('')
    w('theorem matOf_g0 : matOf g0 = (-1, -3, 0, 1) := by')
    w('  rw [g0, matOf_mul, matOf_mul, matOf_h%s_1, matOf_h%s_2]' % (NAME, NAME))
    w('  decide')
    w('')
    w('def sigma1 : MulAut F2 := H * g0')
    w('')
    w('theorem sigma1_mem : sigma1 ∈ stab (%s, %s) :=' % (rel1, rel2))
    w('  Subgroup.mul_mem _ H_mem_stab g0_mem')
    w('')
    w('theorem matOf_sigma1 : matOf sigma1 = (1, -10, 0, 1) := by')
    w('  rw [sigma1, matOf_mul, matOf_H, matOf_g0]')
    w('  decide')
    w('')
    w('theorem unip_pow (σ : MulAut F2) (c : ℤ) (h : matOf σ = (1, c, 0, 1)) (k : ℕ) :')
    w('    matOf (σ ^ k) = (1, c * (k : ℤ), 0, 1) := by')
    w('  induction k with')
    w('  | zero => simpa using matOf_one')
    w('  | succ k ih =>')
    w('    rw [pow_succ, matOf_mul, ih, h]')
    w('    simp only [mm, Prod.mk.injEq]')
    w('    push_cast')
    w('    refine ⟨?_, ?_, ?_, ?_⟩ <;> first | trivial | ring')
    w('')
    w('theorem unip_inj (c : ℤ) (hc : c ≠ 0) :')
    w('    Function.Injective (fun k : ℕ => ((1, c * (k : ℤ), 0, 1) : M2Z)) := by')
    w('  intro k l hkl')
    w('  simp only [Prod.mk.injEq] at hkl')
    w('  have h2 := hkl.2.1')
    w('  have : (k : ℤ) = l := mul_left_cancel₀ hc h2')
    w('  exact_mod_cast this')
    w('')
    w('/-- **`Ŝ(%s)` is infinite.** -/' % NAME)
    w('theorem stab%s_matrices_infinite :' % NAME)
    w('    Set.Infinite {m : M2Z | ∃ σ ∈ stab (%s, %s), matOf σ = m} := by' % (rel1, rel2))
    w('  refine Set.infinite_of_injective_forall_mem (unip_inj (-10) (by decide)) ?_')
    w('  intro k')
    w('  exact ⟨sigma1 ^ k, Subgroup.pow_mem _ sigma1_mem k, unip_pow sigma1 (-10) matOf_sigma1 k⟩')
    w('')
    w('end ACResearch.Round27.Newcand%s' % NAME)
    w('')
    w('#print axioms ACResearch.Round27.Newcand%s.escape' % NAME)
    w('#print axioms ACResearch.Round27.Newcand%s.stab%s_matrices_infinite' % (NAME, NAME))
    open(outp, 'w').write('\n'.join(L) + '\n')
    print('wrote', outp, 'lines', len(L))


if __name__ == '__main__':
    main()
