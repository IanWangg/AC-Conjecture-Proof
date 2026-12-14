import ACResearch.Round38.UniformLocal

/-!
# Round 38, track uniform: the W2_k partner families collapse (Lean)

Report: `research/round-38-uniform.md` §5.

In `G_k = ⟨x, y | W2_k⟩`, `W2_k = x^k y x⁻¹ y⁻³ x y x^{-k} y²`, Round 37 met the partners
`T^± = x^{k+1} y^{±1} x^{-k} y^{±1}`, `P(m, ε) = x^k y^ε x⁻¹ y^m x^{-k} y^ε`,
`Q = x^k y x⁻¹ y⁻¹ x⁻¹ y³ x y⁻¹ x^{-k} y⁻¹` and `Q′ = x^k y⁻¹ x⁻¹ y x⁻¹ y⁻³ x y x^{-k} y`.
They are not independent: modulo `W2_k`, for every `k` and every `m ∈ ℤ`,
* `P(m, +)` is conjugate to `P(m + 3, −)` (conjugator `y⁻²`; the free-group identity
  `P(m,+) = W2_k · y⁻² P(m+3,−) y²`, `P_identity`);
* `Q = P(0, +)` and `Q′ = P(0, −)` (up to a conjugate of `W2_k^{∓1}`);
* `T⁻ = y P(0,+)⁻¹ y⁻¹` and `T⁺ = y⁻¹ P(0,−)⁻¹ y` already in `F₂`.
So every partner of these shapes is conjugate in `G_k` to `P(a, +)^{±1}` for one `a ∈ ℤ`
(`T⁺ ↦ P(−3,+)⁻¹`, `T⁻ ↦ P(0,+)⁻¹`, `Q ↦ P(0,+)`, `Q′ ↦ P(−3,+)`, `P(m,−) ↦ P(m−3,+)`).

These are conjugacies, not separations.  None of the 61 real `W2_k` cases of Round 37 pairs two partners with the
same `a` (computed, `research/round-38-uniform.md` §5), consistent with their separations.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round38.UniformW2Conj

open ACResearch.Round24.Chirality ACResearch.Round38.UniformLocal

/-- `P(m, ε) = x^k y^ε x⁻¹ y^m x^{-k} y^ε` -/
def P (k : ℕ) (m e : ℤ) : F2 := gx ^ k * gy ^ e * gx⁻¹ * gy ^ m * (gx ^ k)⁻¹ * gy ^ e

/-- `Q = x^k y x⁻¹ y⁻¹ x⁻¹ y³ x y⁻¹ x^{-k} y⁻¹` -/
def Q (k : ℕ) : F2 := gx ^ k * gy * gx⁻¹ * gy⁻¹ * gx⁻¹ * gy ^ 3 * gx * gy⁻¹ * (gx ^ k)⁻¹ * gy⁻¹

/-- `Q′ = x^k y⁻¹ x⁻¹ y x⁻¹ y⁻³ x y x^{-k} y` -/
def Qp (k : ℕ) : F2 := gx ^ k * gy⁻¹ * gx⁻¹ * gy * gx⁻¹ * (gy ^ 3)⁻¹ * gx * gy * (gx ^ k)⁻¹ * gy

/-- `a` and `b` are conjugate modulo `W2_k` -/
def ConjMod (k : ℕ) (a b : F2) : Prop :=
  ∃ g : F2, g * a * g⁻¹ * b⁻¹ ∈ Subgroup.normalClosure ({W2 k} : Set F2)

theorem W2_mem (k : ℕ) : W2 k ∈ Subgroup.normalClosure ({W2 k} : Set F2) :=
  Subgroup.subset_normalClosure (Set.mem_singleton _)

/-- the free-group identity behind the collapse: `P(m,+) = W2_k · y⁻² P(m+3,−) y²` -/
theorem P_identity (k : ℕ) (m : ℤ) :
    P k m 1 = W2 k * (gy ^ (-2 : ℤ) * P k (m + 3) (-1) * gy ^ (2 : ℤ)) := by
  simp only [P, W2]
  group

/-- **`P(m, +) ~ P(m + 3, −)` modulo `W2_k`**, for every `k` and every `m ∈ ℤ` (conjugator `y⁻²`). -/
theorem P_conj (k : ℕ) (m : ℤ) : ConjMod k (P k (m + 3) (-1)) (P k m 1) := by
  refine ⟨gy ^ (-2 : ℤ), ?_⟩
  have h : gy ^ (-2 : ℤ) * P k (m + 3) (-1) * (gy ^ (-2 : ℤ))⁻¹ * (P k m 1)⁻¹ = (W2 k)⁻¹ := by
    rw [P_identity k m]
    group
  rw [h]
  exact Subgroup.inv_mem _ (W2_mem k)

/-- `Q · P(0,+)⁻¹ = c W2_k⁻¹ c⁻¹` with `c = x^k y x⁻¹ x^{-k} y²` -/
theorem Q_identity (k : ℕ) :
    Q k * (P k 0 1)⁻¹ = (gx ^ k * gy * gx⁻¹ * (gx ^ k)⁻¹ * gy ^ 2) * (W2 k)⁻¹ *
      (gx ^ k * gy * gx⁻¹ * (gx ^ k)⁻¹ * gy ^ 2)⁻¹ := by
  simp only [Q, P, W2]
  group

/-- `Q′ · P(0,−)⁻¹ = c W2_k c⁻¹` with `c = x^k y⁻¹ x⁻¹ x^{-k}` -/
theorem Qp_identity (k : ℕ) :
    Qp k * (P k 0 (-1))⁻¹ = (gx ^ k * gy⁻¹ * gx⁻¹ * (gx ^ k)⁻¹) * W2 k *
      (gx ^ k * gy⁻¹ * gx⁻¹ * (gx ^ k)⁻¹)⁻¹ := by
  simp only [Qp, P, W2, pow_two]
  group

/-- **`Q ~ P(0, +)` modulo `W2_k`** (in fact equal in `G_k`) -/
theorem Q_conj (k : ℕ) : ConjMod k (Q k) (P k 0 1) := by
  refine ⟨1, ?_⟩
  rw [one_mul, inv_one, mul_one, Q_identity]
  exact Subgroup.normalClosure_normal.conj_mem _ (Subgroup.inv_mem _ (W2_mem k)) _

/-- **`Q′ ~ P(0, −)` modulo `W2_k`** (in fact equal in `G_k`) -/
theorem Qp_conj (k : ℕ) : ConjMod k (Qp k) (P k 0 (-1)) := by
  refine ⟨1, ?_⟩
  rw [one_mul, inv_one, mul_one, Qp_identity]
  exact Subgroup.normalClosure_normal.conj_mem _ (W2_mem k) _

/-- `T⁻ = y P(0,+)⁻¹ y⁻¹` in `F₂` -/
theorem Tm_identity (k : ℕ) : Tm k = gy * (P k 0 1)⁻¹ * gy⁻¹ := by
  simp only [Tm, P]
  group

/-- `T⁺ = y⁻¹ P(0,−)⁻¹ y` in `F₂` -/
theorem Tp_identity (k : ℕ) : Tp k = gy⁻¹ * (P k 0 (-1))⁻¹ * gy := by
  simp only [Tp, P]
  group

/-- **`T⁻ ~ P(0,+)⁻¹`** (already in `F₂`) -/
theorem Tm_conj (k : ℕ) : ConjMod k (Tm k) (P k 0 1)⁻¹ := by
  refine ⟨gy⁻¹, ?_⟩
  have h : gy⁻¹ * Tm k * gy⁻¹⁻¹ * ((P k 0 1)⁻¹)⁻¹ = 1 := by
    rw [Tm_identity]
    group
  rw [h]
  exact Subgroup.one_mem _

/-- **`T⁺ ~ P(0,−)⁻¹`** (already in `F₂`) -/
theorem Tp_conj (k : ℕ) : ConjMod k (Tp k) (P k 0 (-1))⁻¹ := by
  refine ⟨gy, ?_⟩
  have h : gy * Tp k * gy⁻¹ * ((P k 0 (-1))⁻¹)⁻¹ = 1 := by
    rw [Tp_identity]
    group
  rw [h]
  exact Subgroup.one_mem _

end ACResearch.Round38.UniformW2Conj

#print axioms ACResearch.Round38.UniformW2Conj.P_conj
#print axioms ACResearch.Round38.UniformW2Conj.Q_conj
#print axioms ACResearch.Round38.UniformW2Conj.Qp_conj
#print axioms ACResearch.Round38.UniformW2Conj.Tm_conj
#print axioms ACResearch.Round38.UniformW2Conj.Tp_conj
