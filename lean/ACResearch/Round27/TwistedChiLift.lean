import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Positivity
import Mathlib.Data.Int.GCD

/-!
# Round 27, track `twisted`: arithmetic steps of the exact χ-lift theorem

Report: `research/round-27-twisted.md`, Theorem 4.1(a) and Theorem 4.6 (§4.5).

Notation: a torus family of type `(P, Q)`, `χ(v) = Q v₁ - P v₂`, `ρ₀ = (P, Q)`.
`Γ₀' = ⟨A, B⟩` (with `S = diag(1,-1)` if `Q = 2`), `A = [[1,P],[0,1]]`, `B = [[1,0],[Q,1]]`.

What is formalised here (the integer arithmetic only):

* `chi_congr` (Theorem 4.1(a)): a congruence matrix `[[1+Pi, Pj],[Qk, 1+Ql]]` changes `χ` by
  `PQ·((i-k) v₁ + (j-l) v₂)`.  In particular `χ mod PQ` is invariant.
* `chi_A`, `chi_B`, `chi_S`: the generators of `Γ₀'` are congruence matrices (`S` only for
  `Q = 2`), with the corresponding `χ` changes.
* `prim_ne_zero`: a primitive vector `(P a, Q b)` with `P, Q ≥ 2` has `a ≠ 0` and `b ≠ 0`.
* `step4_interior` (Theorem 4.6, step 4): a nonzero orbit point `z₀ = (P a, Q b)` with
  `|z₀|² ≤ P² + 4` forces `Q = 2` and `a, b = ±1`, i.e. `z₀ = (±P, ±2) ∈ ±{ρ₀, Sρ₀}`.
* `boundary_only_P3` (Theorem 4.6, case (b)): `χ(1, ±1) = 2 ∓ P` is `≡ ±1 (mod 2P)` only for
  `P = 3`.  So the boundary case of the proof occurs only for type `(3, 2)`.
* `caseb_P3` (Theorem 4.6, case (b), `P = 3`): the primitive `z = (3a, 2b)` with `|z|² ≤ 25`
  and `|det((1,1), z)| = 1` are exactly `±(3,2) = ±ρ₀` and `±(3,4) = ±τρ₀`.

Not formalised: the ping-pong Lemma 4.5 and the angle estimates of Theorem 4.6.
-/

namespace Round27.TwistedChiLift

/-- `χ(v) = Q v₁ - P v₂ = det(v, (P, Q))`. -/
def chi (P Q v₁ v₂ : ℤ) : ℤ := Q * v₁ - P * v₂

/-- Theorem 4.1(a): the congruence matrix `[[1+Pi, Pj],[Qk, 1+Ql]]` changes `χ` by the
explicit multiple `PQ·δ` of `PQ`, with `δ = (i-k) v₁ + (j-l) v₂`. -/
theorem chi_congr (P Q i j k l v₁ v₂ : ℤ) :
    chi P Q ((1 + P * i) * v₁ + P * j * v₂) (Q * k * v₁ + (1 + Q * l) * v₂)
      = chi P Q v₁ v₂ + P * Q * ((i - k) * v₁ + (j - l) * v₂) := by
  unfold chi; ring

/-- `A = [[1,P],[0,1]]` (`y ↦ y x^P`) changes `χ` by `PQ·v₂`. -/
theorem chi_A (P Q v₁ v₂ : ℤ) :
    chi P Q (v₁ + P * v₂) v₂ = chi P Q v₁ v₂ + P * Q * v₂ := by
  unfold chi; ring

/-- `B = [[1,0],[Q,1]]` (`x ↦ x y^Q`) changes `χ` by `-PQ·v₁`. -/
theorem chi_B (P Q v₁ v₂ : ℤ) :
    chi P Q v₁ (Q * v₁ + v₂) = chi P Q v₁ v₂ - P * Q * v₁ := by
  unfold chi; ring

/-- For `Q = 2`, `S = diag(1,-1)` (`y ↦ y⁻¹`) changes `χ` by `2P·v₂`. -/
theorem chi_S (P v₁ v₂ : ℤ) :
    chi P 2 v₁ (-v₂) = chi P 2 v₁ v₂ + P * 2 * v₂ := by
  unfold chi; ring

/-- A primitive vector `(P a, Q b)` with `P, Q ≥ 2` has both `a ≠ 0` and `b ≠ 0`. -/
theorem prim_ne_zero (P Q a b : ℤ) (hP : 2 ≤ P) (hQ : 2 ≤ Q)
    (h : Int.gcd (P * a) (Q * b) = 1) : a ≠ 0 ∧ b ≠ 0 := by
  constructor
  · rintro rfl
    rw [mul_zero, Int.gcd_zero_left, Int.natAbs_mul] at h
    have hQ1 : Q.natAbs = 1 := Nat.eq_one_of_mul_eq_one_right h
    have : (Q.natAbs : ℤ) = Q := Int.natAbs_of_nonneg (by linarith)
    rw [hQ1] at this
    omega
  · rintro rfl
    rw [mul_zero, Int.gcd_zero_right, Int.natAbs_mul] at h
    have hP1 : P.natAbs = 1 := Nat.eq_one_of_mul_eq_one_right h
    have : (P.natAbs : ℤ) = P := Int.natAbs_of_nonneg (by linarith)
    rw [hP1] at this
    omega

private theorem sq_eq_one {a : ℤ} (h : a ^ 2 = 1) : a = 1 ∨ a = -1 := by
  have h' : (a - 1) * (a + 1) = 0 := by ring_nf; linarith
  rcases mul_eq_zero.mp h' with h1 | h1
  · left; linarith
  · right; linarith

private theorem one_le_sq {a : ℤ} (ha : a ≠ 0) : 1 ≤ a ^ 2 := by
  rcases lt_or_gt_of_ne ha with h | h <;> nlinarith

/-- Theorem 4.6, step 4 (interior case).  An orbit point `z₀ = (P a, Q b)` with `a, b ≠ 0`
(e.g. primitive, by `prim_ne_zero`) and `|z₀|² ≤ P² + 4` has `Q = 2` and `a, b = ±1`. -/
theorem step4_interior (P Q a b : ℤ) (hP : 3 ≤ P) (hQ : 2 ≤ Q) (ha : a ≠ 0) (hb : b ≠ 0)
    (hn : (P * a) ^ 2 + (Q * b) ^ 2 ≤ P ^ 2 + 4) :
    Q = 2 ∧ (a = 1 ∨ a = -1) ∧ (b = 1 ∨ b = -1) := by
  have ha2 := one_le_sq ha
  have hb2 := one_le_sq hb
  have hPa : P ^ 2 ≤ (P * a) ^ 2 := by
    have : P ^ 2 * 1 ≤ P ^ 2 * a ^ 2 := mul_le_mul_of_nonneg_left ha2 (by positivity)
    nlinarith
  have hQ2 : 4 ≤ Q ^ 2 := by nlinarith
  have hQb : Q ^ 2 ≤ (Q * b) ^ 2 := by
    have : Q ^ 2 * 1 ≤ Q ^ 2 * b ^ 2 := mul_le_mul_of_nonneg_left hb2 (by positivity)
    nlinarith
  -- hence (P a)² = P² and (Q b)² = Q² = 4
  have e1 : (P * a) ^ 2 = P ^ 2 := by linarith
  have e2 : (Q * b) ^ 2 = 4 := by linarith
  have eQ : Q ^ 2 = 4 := by linarith
  have hP2 : 0 < P ^ 2 := by positivity
  have ea : a ^ 2 = 1 := by
    have : P ^ 2 * a ^ 2 = P ^ 2 * 1 := by rw [← mul_pow]; linarith
    exact mul_left_cancel₀ (ne_of_gt hP2) this
  have eb : b ^ 2 = 1 := by
    have : Q ^ 2 * b ^ 2 = Q ^ 2 * 1 := by rw [← mul_pow]; linarith
    exact mul_left_cancel₀ (by positivity) this
  refine ⟨?_, sq_eq_one ea, sq_eq_one eb⟩
  have : (Q - 2) * (Q + 2) = 0 := by ring_nf; linarith
  rcases mul_eq_zero.mp this with h | h
  · linarith
  · linarith

/-- Theorem 4.6, case (b).  For `P ≥ 3`, `χ(1, ±1) = 2 ∓ P` (type `(P, 2)`) is congruent to
`±1` modulo `2P` only if `P = 3`. -/
theorem boundary_only_P3 (P m : ℤ) (hP : 3 ≤ P)
    (h : 2 - P = 1 + 2 * P * m ∨ 2 - P = -1 + 2 * P * m ∨
         2 + P = 1 + 2 * P * m ∨ 2 + P = -1 + 2 * P * m) : P = 3 := by
  by_cases hm : m ≤ -1
  · -- m ≤ -1: every right-hand side is ≤ 1 - 2P < 2 - P
    rcases h with h | h | h | h <;> nlinarith
  by_cases hm0 : m ≤ 0
  · have : m = 0 := by omega
    subst this
    rcases h with h | h | h | h <;> omega
  by_cases hm1 : m ≤ 1
  · have : m = 1 := by omega
    subst this
    rcases h with h | h | h | h <;> omega
  · -- m ≥ 2: every right-hand side is ≥ 4P - 1 > 2 + P
    have hm2 : 2 ≤ m := by omega
    rcases h with h | h | h | h <;> nlinarith

/-- Theorem 4.6, case (b), `P = 3`: the primitive `z = (3a, 2b)` with `|z|² ≤ 25` and
`|det((1,1), z)| = 1` are exactly `±(3,2)` and `±(3,4)`. -/
theorem caseb_P3 (a b : ℤ) (hprim : Int.gcd (3 * a) (2 * b) = 1)
    (hn : (3 * a) ^ 2 + (2 * b) ^ 2 ≤ 25)
    (hdet : 2 * b - 3 * a = 1 ∨ 2 * b - 3 * a = -1) :
    (a = 1 ∧ b = 1) ∨ (a = 1 ∧ b = 2) ∨ (a = -1 ∧ b = -1) ∨ (a = -1 ∧ b = -2) := by
  have hab := prim_ne_zero 3 2 a b (by norm_num) (by norm_num) hprim
  have ha1 : -1 ≤ a := by nlinarith [sq_nonneg b]
  have ha2 : a ≤ 1 := by nlinarith [sq_nonneg b]
  have hb1 : -2 ≤ b := by nlinarith [sq_nonneg a]
  have hb2 : b ≤ 2 := by nlinarith [sq_nonneg a]
  interval_cases a <;> interval_cases b <;> simp_all

end Round27.TwistedChiLift

#print axioms Round27.TwistedChiLift.chi_congr
#print axioms Round27.TwistedChiLift.prim_ne_zero
#print axioms Round27.TwistedChiLift.step4_interior
#print axioms Round27.TwistedChiLift.boundary_only_P3
#print axioms Round27.TwistedChiLift.caseb_P3
