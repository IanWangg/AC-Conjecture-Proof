import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/-!
# Round 33, track `e977`: the corrected Corollary S (substitution junctions between two `T(2,·)` families)

Report: `research/round-33-e977.md`, Summary row 3.

Setting (Round 32, Lemma S): `H = x^A y x^B y^(-e)`, `t = x^a y⁻¹ x^(-B) y⁻¹` (type `T(2, a+B)`), and one AC move
turns `(H, t)` into `(H, t')` with `t'` cyclically `x^(a+A) y^(-(e+1))`, of type `T(|e+1|, |a+A|)`.
Round 32's Corollary S claimed that such a junction never joins two `T(2,·)` families.  Since `e` is even
(`unimodular_even` in `ACResearch/Round32/Mech2Subst.lean`), `|e+1|` is odd, so `t'` is of type `T(2,·)` exactly
when `|a+A| = 2`.  This file proves the arithmetic of that case:

* `corS_key` : if `(e-1)(a-B) - 2(A+B) = ε` and `a + A = 2σ`, then `(e+1)(a-B) = ε + 4σ`.
* `corS_values` : for `ε, σ ∈ {1, -1}` the product `(e+1)(a-B)` is one of `3, -3, 5, -5`.
* `corS_sum_odd` : in that situation `A + B = 2σ - (a-B)`; with `a - B = ±1` the sum `A + B` is odd.
* `v20b_instance` : `(A,B,e,a) = (5,-6,4,-7)` is unimodular (`det = -1`) with `a + A = -2`, `|a+B| = 13`,
  `e + 1 = 5`: the junction joins `T(2,13)` and `T(2,5)` (V20b's Round-30 hub `X⁶Y⁴x⁵y`).
-/

namespace ACResearch.Round33.E977

/-- Unimodularity plus `a + A = 2σ` forces `(e+1)(a-B) = ε + 4σ`. -/
theorem corS_key (a A B e ε σ : ℤ) (h : (e - 1) * (a - B) - 2 * (A + B) = ε) (hs : a + A = 2 * σ) :
    (e + 1) * (a - B) = ε + 4 * σ := by
  linear_combination h + 2 * hs

/-- With `ε = ±1` and `σ = ±1` the product `(e+1)(a-B)` lies in `{3, -3, 5, -5}`; hence `|e+1| ∈ {1, 3, 5}`. -/
theorem corS_values (a A B e ε σ : ℤ) (h : (e - 1) * (a - B) - 2 * (A + B) = ε) (hs : a + A = 2 * σ)
    (hε : ε = 1 ∨ ε = -1) (hσ : σ = 1 ∨ σ = -1) :
    (e + 1) * (a - B) = 3 ∨ (e + 1) * (a - B) = -3 ∨ (e + 1) * (a - B) = 5 ∨ (e + 1) * (a - B) = -5 := by
  have key := corS_key a A B e ε σ h hs
  rcases hε with rfl | rfl <;> rcases hσ with rfl | rfl
  · right; right; left; linarith
  · right; left; linarith
  · left; linarith
  · right; right; right; linarith

/-- `A + B = 2σ - (a - B)`; so when `a - B = 1` or `a - B = -1`, `A + B` is odd. -/
theorem corS_sum_odd (a A B σ : ℤ) (hs : a + A = 2 * σ) (hd : a - B = 1 ∨ a - B = -1) :
    ∃ k : ℤ, A + B = 2 * k + 1 := by
  rcases hd with hd | hd
  · exact ⟨σ - 1, by linarith⟩
  · exact ⟨σ, by linarith⟩

/-- The instance behind V20b's hub: unimodular, `a + A = -2`, `a + B = -13`, `e + 1 = 5`. -/
theorem v20b_instance :
    ((4 : ℤ) - 1) * ((-7) - (-6)) - 2 * (5 + (-6)) = -1 ∧ (-7 : ℤ) + 5 = -2 ∧ (-7 : ℤ) + (-6) = -13 ∧
      (4 : ℤ) + 1 = 5 := by
  norm_num

end ACResearch.Round33.E977

#print axioms ACResearch.Round33.E977.corS_key
#print axioms ACResearch.Round33.E977.corS_values
#print axioms ACResearch.Round33.E977.corS_sum_odd
#print axioms ACResearch.Round33.E977.v20b_instance
