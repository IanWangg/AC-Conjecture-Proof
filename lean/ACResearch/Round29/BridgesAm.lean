import Mathlib.Algebra.Group.Basic
import Mathlib.Algebra.Group.Commute.Basic
import Mathlib.Algebra.Group.Conj
import Mathlib.Tactic.Group
import Mathlib.Data.ZMod.Basic

/-!
# Round 29, track `bridges`: the group-theoretic steps of Theorem A_m

Report: `research/round-29-bridges.md`, §2.

Theorem A_m (`‖gⁿ h^m‖ ≥ (|n|-2)‖g‖` for basis images in `ℤ/P ∗ ℤ/Q`, `|m| ≥ 2`, `|n| ≥ 3`) is proved in the
report by the Bass–Serre case analysis of Round 28's Theorem A.  The tree geometry is not formalised (there is
no Bass–Serre library).  This file checks, in an arbitrary group, the algebraic identities on which the three
new steps rest:

* `reflection_pair_inverts`, `two_reflections` (case (c4), and the general "two consecutive reflection
  centres" argument): if `ψ_j = g^{-j} k^{-1}` and `ψ_{j+1} = g^{-(j+1)} k^{-1}` are both involutions (or
  trivial), then `k² = 1`; so `k = h^m` cannot be hyperbolic.
* `psi2_eq` (case (c4)): `ψ₂ = g^{-2} h^{-m} = (h^m g²)⁻¹`, the inverse of the image of `y^m x²`, to which
  Round 28's Theorem A applies with the roles of `g` and `h` exchanged.
* `psi2'_eq` (case (c5)): `ψ'₂ = h^{-2} g^{-n} = (gⁿ h²)⁻¹`, to which Theorem A applies directly.
* `psi_m'_eq` (case (c5)): `ψ'_m = h^{-m} g^{-n} = (gⁿ h^m)⁻¹ = φ⁻¹`.
* `odd_order_two_zero` (elliptic case (b2), for every `m`): in `ZMod Q` with `Q` odd, `2 z = 0` forces
  `z = 0` (the projection argument: `π(k) = 0` and `k g k⁻¹ = g⁻¹` give `2 π(g) = 0`).
-/

namespace ACResearch.Round29.BridgesAm

variable {G : Type*} [Group G]

/-- If `a² = 1` and `(g⁻¹ a)² = 1` then conjugation by `a` inverts `g`. -/
theorem reflection_pair_inverts (g a : G) (ha : a * a = 1) (hb : (g⁻¹ * a) * (g⁻¹ * a) = 1) :
    a * g * a⁻¹ = g⁻¹ := by
  have ha' : a⁻¹ = a := by
    have := congrArg (fun t => a⁻¹ * t) ha
    simpa [mul_assoc] using this.symm
  -- from g⁻¹ a g⁻¹ a = 1:  a g⁻¹ a = g
  have h1 : a * g⁻¹ * a = g := by
    have := congrArg (fun t => g * t) hb
    simp only [mul_one] at this
    calc a * g⁻¹ * a = g * ((g⁻¹ * a) * (g⁻¹ * a)) := by group
      _ = g := this
  -- invert: a⁻¹ g a⁻¹ = g⁻¹, and a⁻¹ = a
  have h2 : (a * g⁻¹ * a)⁻¹ = g⁻¹ := by rw [h1]
  calc a * g * a⁻¹ = a * g * a := by rw [ha']
    _ = (a⁻¹ * g⁻¹ * a⁻¹)⁻¹ := by group
    _ = (a * g⁻¹ * a)⁻¹ := by rw [ha']
    _ = g⁻¹ := h2

/-- **Two consecutive reflections.** If `ψ_j = (g^j)⁻¹ k⁻¹` and `ψ_{j+1} = (g^(j+1))⁻¹ k⁻¹` both square to
`1`, then `k² = 1`.  (Used in case (c4): `k = h^m` with `h` hyperbolic is not of finite order.) -/
theorem two_reflections (g k : G) (j : ℕ)
    (ha : ((g ^ j)⁻¹ * k⁻¹) * ((g ^ j)⁻¹ * k⁻¹) = 1)
    (hb : ((g ^ (j + 1))⁻¹ * k⁻¹) * ((g ^ (j + 1))⁻¹ * k⁻¹) = 1) :
    k * k = 1 := by
  set a := (g ^ j)⁻¹ * k⁻¹ with hadef
  have hb' : (g⁻¹ * a) * (g⁻¹ * a) = 1 := by
    have e : (g ^ (j + 1))⁻¹ * k⁻¹ = g⁻¹ * a := by
      rw [hadef, pow_succ']; group
    rw [← e]; exact hb
  have hconj : a * g * a⁻¹ = g⁻¹ := reflection_pair_inverts g a ha hb'
  have hconjj : a * g ^ j * a⁻¹ = (g ^ j)⁻¹ := by
    have := conj_pow (a := a) (b := g) (i := j)
    rw [← this, hconj, inv_pow]
  -- k⁻¹ = g^j a
  have hk : k⁻¹ = g ^ j * a := by rw [hadef]; group
  have ha' : a⁻¹ = a := by
    have := congrArg (fun t => a⁻¹ * t) ha
    simpa [mul_assoc] using this.symm
  have hkk : k⁻¹ * k⁻¹ = 1 := by
    calc k⁻¹ * k⁻¹ = g ^ j * (a * g ^ j * a⁻¹) * (a * a) := by rw [hk]; group
      _ = 1 := by rw [hconjj, ha]; group
  have := congrArg (fun t => (t)⁻¹) hkk
  simpa [mul_inv_rev] using this

/-- Case (c4): `ψ₂ = g^{-2} h^{-m}` is the inverse of `h^m g²`. -/
theorem psi2_eq (g h : G) (m : ℕ) : (g ^ 2)⁻¹ * (h ^ m)⁻¹ = (h ^ m * g ^ 2)⁻¹ := by
  rw [mul_inv_rev]

/-- Case (c5): `ψ'₂ = h^{-2} g^{-n}` is the inverse of `gⁿ h²`. -/
theorem psi2'_eq (g h : G) (n : ℤ) : (h ^ 2)⁻¹ * (g ^ n)⁻¹ = (g ^ n * h ^ 2)⁻¹ := by
  rw [mul_inv_rev]

/-- Case (c5): `ψ'_m = h^{-m} g^{-n}` is `φ⁻¹` for `φ = gⁿ h^m`. -/
theorem psi_m'_eq (g h : G) (n : ℤ) (m : ℕ) : (h ^ m)⁻¹ * (g ^ n)⁻¹ = (g ^ n * h ^ m)⁻¹ := by
  rw [mul_inv_rev]

/-- An involution `ψ` that is the inverse of `w` forces `w² = 1`. -/
theorem sq_of_inv_sq (w : G) (h : w⁻¹ * w⁻¹ = 1) : w * w = 1 := by
  have := congrArg (fun t => t⁻¹) h
  simpa [mul_inv_rev] using this

/-- Elliptic case (b2), any `m`: in `ZMod Q`, `Q` odd, `2 z = 0` forces `z = 0`. -/
theorem odd_order_two_zero (Q : ℕ) (hQ : Odd Q) (z : ZMod Q) (h : 2 * z = 0) : z = 0 := by
  obtain ⟨k, hk⟩ := hQ
  have h2 : (2 : ZMod Q) * ((k : ZMod Q) + 1) = 1 := by
    have e : ((2 * (k + 1) : ℕ) : ZMod Q) = ((Q + 1 : ℕ) : ZMod Q) := by
      rw [show 2 * (k + 1) = Q + 1 by omega]
    push_cast at e
    rw [e, ZMod.natCast_self, zero_add]
  calc z = ((k : ZMod Q) + 1) * (2 * z) := by
          rw [← mul_assoc, mul_comm ((k : ZMod Q) + 1) 2, h2, one_mul]
    _ = 0 := by rw [h, mul_zero]

end ACResearch.Round29.BridgesAm

#print axioms ACResearch.Round29.BridgesAm.two_reflections
#print axioms ACResearch.Round29.BridgesAm.reflection_pair_inverts
#print axioms ACResearch.Round29.BridgesAm.psi2_eq
#print axioms ACResearch.Round29.BridgesAm.psi2'_eq
#print axioms ACResearch.Round29.BridgesAm.psi_m'_eq
#print axioms ACResearch.Round29.BridgesAm.sq_of_inv_sq
#print axioms ACResearch.Round29.BridgesAm.odd_order_two_zero
