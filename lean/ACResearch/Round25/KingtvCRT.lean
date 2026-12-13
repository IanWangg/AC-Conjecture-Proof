/-
Round 25, track `kingtv`: the algebraic core of Proposition A (CRT splitting of King's ring).

If `t ^ 2 - 1 ∈ I` and `2` is a unit, then `R ⧸ I ≃+* (R ⧸ (I ⊔ (t - 1))) × (R ⧸ (I ⊔ (t + 1)))`.
Applied to the twist variables `t(x)` of King's ring `R_F` (char ≠ 2) this splits
`R_F ⧸ I_F^AC` into the components `t(x) = ±1`, so equality of cosets can be tested
componentwise.  (The identification `R ⧸ (I ⊔ (t - e)) ≃ R' ⧸ I|_{t=e}` for polynomial rings is
the standard evaluation isomorphism and is not formalised here.)

No `sorry`, no `native_decide`.
-/
import Mathlib

namespace ACResearch.Round25.KingtvCRT

open Ideal

variable {R : Type*} [CommRing R]

/-- `I ⊔ (t-1)` and `I ⊔ (t+1)` are comaximal when `2` is a unit. -/
theorem sup_eq_top (h2 : IsUnit (2 : R)) (I : Ideal R) (t : R) :
    (I ⊔ span {t - 1}) ⊔ (I ⊔ span {t + 1}) = ⊤ := by
  apply Ideal.eq_top_of_isUnit_mem _ _ h2
  have h1 : t - 1 ∈ (I ⊔ span {t - 1}) ⊔ (I ⊔ span {t + 1}) :=
    Ideal.mem_sup_left (Ideal.mem_sup_right (Ideal.mem_span_singleton_self _))
  have h3 : t + 1 ∈ (I ⊔ span {t - 1}) ⊔ (I ⊔ span {t + 1}) :=
    Ideal.mem_sup_right (Ideal.mem_sup_right (Ideal.mem_span_singleton_self _))
  have : (2 : R) = (t + 1) - (t - 1) := by ring
  rw [this]
  exact Ideal.sub_mem _ h3 h1

/-- The product of the two ideals lies in `I` when `t^2 - 1 ∈ I`. -/
theorem mul_le (I : Ideal R) (t : R) (ht : t ^ 2 - 1 ∈ I) :
    (I ⊔ span {t - 1}) * (I ⊔ span {t + 1}) ≤ I := by
  rw [Ideal.mul_le]
  intro r hr s hs
  obtain ⟨i, hi, x, hx, rfl⟩ := Submodule.mem_sup.mp hr
  obtain ⟨j, hj, y, hy, rfl⟩ := Submodule.mem_sup.mp hs
  obtain ⟨a, rfl⟩ := Ideal.mem_span_singleton'.mp hx
  obtain ⟨b, rfl⟩ := Ideal.mem_span_singleton'.mp hy
  have e : (i + a * (t - 1)) * (j + b * (t + 1))
      = i * (j + b * (t + 1)) + j * (a * (t - 1)) + (a * b) * (t ^ 2 - 1) := by ring
  rw [e]
  refine Ideal.add_mem _ (Ideal.add_mem _ ?_ ?_) ?_
  · exact Ideal.mul_mem_right _ _ hi
  · exact Ideal.mul_mem_right _ _ hj
  · exact Ideal.mul_mem_left _ _ ht

/-- `I` is the intersection of the two components. -/
theorem inf_eq (h2 : IsUnit (2 : R)) (I : Ideal R) (t : R) (ht : t ^ 2 - 1 ∈ I) :
    (I ⊔ span {t - 1}) ⊓ (I ⊔ span {t + 1}) = I := by
  apply le_antisymm
  · rw [← Ideal.mul_eq_inf_of_isCoprime ((Ideal.isCoprime_iff_sup_eq).mpr (sup_eq_top h2 I t))]
    exact mul_le I t ht
  · exact le_inf le_sup_left le_sup_left

/-- CRT splitting: `R ⧸ I ≃+* (R ⧸ (I ⊔ (t-1))) × (R ⧸ (I ⊔ (t+1)))`. -/
noncomputable def splitting (h2 : IsUnit (2 : R)) (I : Ideal R) (t : R) (ht : t ^ 2 - 1 ∈ I) :
    R ⧸ I ≃+* (R ⧸ (I ⊔ span {t - 1})) × (R ⧸ (I ⊔ span {t + 1})) :=
  (Ideal.quotEquivOfEq (inf_eq h2 I t ht).symm).trans
    (Ideal.quotientInfEquivQuotientProd _ _
      ((Ideal.isCoprime_iff_sup_eq).mpr (sup_eq_top h2 I t)))

/-- Consequence used in the report: two elements are congruent mod `I` iff they are congruent
modulo both components. -/
theorem congr_iff (h2 : IsUnit (2 : R)) (I : Ideal R) (t : R) (ht : t ^ 2 - 1 ∈ I) (p q : R) :
    p - q ∈ I ↔ (p - q ∈ I ⊔ span {t - 1} ∧ p - q ∈ I ⊔ span {t + 1}) := by
  constructor
  · intro h
    exact ⟨Ideal.mem_sup_left h, Ideal.mem_sup_left h⟩
  · rintro ⟨h1, h3⟩
    rw [← inf_eq h2 I t ht]
    exact ⟨h1, h3⟩

#print axioms splitting
#print axioms congr_iff

end ACResearch.Round25.KingtvCRT
