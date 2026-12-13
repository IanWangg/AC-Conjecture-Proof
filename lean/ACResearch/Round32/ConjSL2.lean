/-
Round 32 (track conj): the SL₂ trace criterion for non-conjugacy, used by the certificate files
`ConjU18a.lean` and `ConjF3SL2.lean`.

If ρ : G →* SL(2, R) is a homomorphism (R commutative) and tr ρ(u) ≠ tr ρ(t), then u is conjugate neither to t
nor to t⁻¹ in G: the trace is a class function, and tr A⁻¹ = tr A for A ∈ SL(2, R) (A⁻¹ = adj A).
-/
import Mathlib.GroupTheory.PresentedGroup
import Mathlib.LinearAlgebra.Matrix.SpecialLinearGroup
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Group.Conj

namespace ACResearch.Round32.ConjSL2

open Matrix

variable {R : Type*} [CommRing R]

/-- The trace is invariant under conjugation in SL(2, R). -/
theorem trace_conj (g a : SpecialLinearGroup (Fin 2) R) :
    trace ((g * a * g⁻¹ : SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) =
      trace (a : Matrix (Fin 2) (Fin 2) R) := by
  rw [SpecialLinearGroup.coe_mul, SpecialLinearGroup.coe_mul, trace_mul_comm, ← Matrix.mul_assoc,
    ← SpecialLinearGroup.coe_mul, inv_mul_cancel, SpecialLinearGroup.coe_one, Matrix.one_mul]

/-- tr A⁻¹ = tr A in SL(2, R). -/
theorem trace_inv (a : SpecialLinearGroup (Fin 2) R) :
    trace ((a⁻¹ : SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) =
      trace (a : Matrix (Fin 2) (Fin 2) R) := by
  rw [SpecialLinearGroup.coe_inv, adjugate_fin_two, trace_fin_two, trace_fin_two]
  simp [add_comm]

/-- The trace criterion: different traces under a homomorphism to SL(2, R) exclude u ~ t and u ~ t⁻¹. -/
theorem not_isConj_of_trace {G : Type*} [Group G] (ρ : G →* SpecialLinearGroup (Fin 2) R) {u t : G}
    (h : trace ((ρ u : SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) ≠
      trace ((ρ t : SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R)) :
    ¬ IsConj u t ∧ ¬ IsConj u t⁻¹ := by
  constructor
  · intro hc
    obtain ⟨c, hc⟩ := isConj_iff.mp (ρ.map_isConj hc)
    apply h
    rw [← hc, trace_conj]
  · intro hc
    obtain ⟨c, hc⟩ := isConj_iff.mp (ρ.map_isConj hc)
    apply h
    rw [_root_.map_inv] at hc
    rw [← trace_inv (ρ t), ← hc, trace_conj]

end ACResearch.Round32.ConjSL2

#print axioms ACResearch.Round32.ConjSL2.not_isConj_of_trace
