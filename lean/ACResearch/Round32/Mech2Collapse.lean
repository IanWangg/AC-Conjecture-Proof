import Mathlib.Tactic.Group
import Mathlib.Algebra.Group.Conj
import Mathlib.Algebra.Order.Ring.Abs

/-!
# Round 32, track `mech2`: Round 31's Prop A (general hubs) and Prop B (arithmetic) in Lean

Report: `research/round-32-mech2.md`, Section 5.5. Round 31 reference: `research/round-31-hubs.md`,
Prop A (Section 2.1) and Prop B. Round 31's Lean `collapse` (in `ACResearch/Round31/HubsGk.lean`) is the
case `β = 1`.

Generalised hub `W(β, c) = x^k y^β x^(1-k) y^c`, `u = y^(-c) x⁻¹`.

* `collapse_general` (Prop A, the identity): in any group in which `W(β, c) = 1`,
  `W(nβ, b) = u^(n-1) y^(b-c)`, for **all integers** `k, β, c, b, n`.
  Applied in `F₂ / ⟨⟨W(β,c)⟩⟩` this says that `W(nβ,b)` and the torus relator `u^(n-1) y^(b-c)`
  differ by a product of conjugates of `W(β,c)^{±1}`, i.e. the two states are AC-equivalent.
* `collapse_det` : the abelianised determinant of `(W(β,c), u^N y^M)` is `M + βN`.
* `propB_arith`, `propB_types` (Prop B, the arithmetic): if `e(1-n₂) + β₁(n₁-1) = ±1` (unimodularity at
  both ends) and both products have absolute value at least 2, then `|e| p₂ - |β₁| p₁ = ±1`, where
  `pᵢ = |nᵢ - 1|`.
-/

namespace Round32Mech2

/-- Prop A (identity). If `x^k y^β x^(1-k) y^c = 1` then `x^k y^(nβ) x^(1-k) y^b = (y^(-c) x⁻¹)^(n-1) y^(b-c)`. -/
theorem collapse_general {G : Type*} [Group G] (x y : G) (k β c b n : ℤ)
    (hW : x ^ k * y ^ β * x ^ (1 - k) * y ^ c = 1) :
    x ^ k * y ^ (n * β) * x ^ (1 - k) * y ^ b = (y ^ (-c) * x⁻¹) ^ (n - 1) * y ^ (b - c) := by
  have h1 : y ^ β = x ^ (-k) * (y ^ (-c) * x⁻¹) * (x ^ (-k))⁻¹ := by
    calc y ^ β = x ^ (-k) * (x ^ k * y ^ β * x ^ (1 - k) * y ^ c) * (y ^ (-c) * x ^ (k - 1)) := by
          group
      _ = x ^ (-k) * 1 * (y ^ (-c) * x ^ (k - 1)) := by rw [hW]
      _ = x ^ (-k) * (y ^ (-c) * x⁻¹) * (x ^ (-k))⁻¹ := by group
  have h2 : y ^ (n * β) = x ^ (-k) * (y ^ (-c) * x⁻¹) ^ n * (x ^ (-k))⁻¹ := by
    rw [show n * β = β * n from mul_comm n β, zpow_mul, h1, conj_zpow]
  have h3 : (y ^ (-c) * x⁻¹) ^ n = (y ^ (-c) * x⁻¹) ^ (n - 1) * (y ^ (-c) * x⁻¹) := by
    rw [← zpow_add_one, sub_add_cancel]
  rw [h2, h3]
  generalize (y ^ (-c) * x⁻¹) ^ (n - 1) = A
  group

/-- The abelianised determinant of `(W(β,c), u^N y^M)`: `ab W(β,c) = (1, β + c)`, `ab (u^N y^M) = (-N, -cN + M)`. -/
theorem collapse_det (β c N M : ℤ) : 1 * (-c * N + M) - (β + c) * (-N) = M + β * N := by
  ring

/-- Prop B (arithmetic core). -/
theorem propB_arith (X Y : ℤ) (h : X + Y = 1 ∨ X + Y = -1) (hX : 2 ≤ |X|) (hY : 2 ≤ |Y|) :
    |X| - |Y| = 1 ∨ |X| - |Y| = -1 := by
  rcases le_or_gt 0 X with hx | hx <;> rcases le_or_gt 0 Y with hy | hy
  · have e1 := abs_of_nonneg hx; have e2 := abs_of_nonneg hy; omega
  · have e1 := abs_of_nonneg hx; have e2 := abs_of_neg hy; omega
  · have e1 := abs_of_neg hx; have e2 := abs_of_nonneg hy; omega
  · have e1 := abs_of_neg hx; have e2 := abs_of_neg hy; omega

/-- Prop B (types of the two torus ends): `|e| p₂ - |β₁| p₁ = ±1` with `pᵢ = |nᵢ - 1|`. -/
theorem propB_types (β₁ e n₁ n₂ : ℤ)
    (hu : e * (1 - n₂) + β₁ * (n₁ - 1) = 1 ∨ e * (1 - n₂) + β₁ * (n₁ - 1) = -1)
    (h1 : 2 ≤ |e| * |n₂ - 1|) (h2 : 2 ≤ |β₁| * |n₁ - 1|) :
    |e| * |n₂ - 1| - |β₁| * |n₁ - 1| = 1 ∨ |e| * |n₂ - 1| - |β₁| * |n₁ - 1| = -1 := by
  have hX : |e * (1 - n₂)| = |e| * |n₂ - 1| := by rw [abs_mul, abs_sub_comm]
  have hY : |β₁ * (n₁ - 1)| = |β₁| * |n₁ - 1| := abs_mul _ _
  have key := propB_arith (e * (1 - n₂)) (β₁ * (n₁ - 1)) hu (by rw [hX]; exact h1) (by rw [hY]; exact h2)
  rw [hX, hY] at key
  exact key

#print axioms collapse_general
#print axioms collapse_det
#print axioms propB_arith
#print axioms propB_types

end Round32Mech2
