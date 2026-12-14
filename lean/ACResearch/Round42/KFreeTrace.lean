import ACResearch.Round39.CollapseIds
import Mathlib.LinearAlgebra.UnitaryGroup

/-!
# Round 42, track `kfree`: the trace obstruction behind the SU(3) separation certificates

Report: `research/round-42-kfree.md` §2.  The separation certificates of this round (Q8, Q9, Q107 for every `K ≥ 2`)
exhibit, for each `K`, a homomorphism `ρ : F₂ → U(3)` with `ρ(W_K) = 1` and
`tr ρ(u) ∉ {tr ρ(v), conj (tr ρ(v))}`.  This file proves, for every group `G` and every class function `χ` with
`χ(g⁻¹) = conj χ(g)`, that such data rule out `QC W u v` (`u` conjugate to `v` or `v⁻¹` modulo `W`), and specialises
it to `χ = trace` on the unitary group `U(3)`.  Only the existence of `ρ` is left to the (computed) certificates.
-/

namespace ACResearch.Round42.KFreeTrace

open ACResearch.Round24.Chirality ACResearch.Round38.UniformLocal ACResearch.Round39.CollapseIds

/-- A class function `χ` with `χ(g⁻¹) = star (χ g)` turns `QC` into an equality of values. -/
theorem QC_classfn {G : Type*} [Group G] (ρ : F2 →* G) (χ : G → ℂ)
    (hχ : ∀ g h : G, χ (g * h * g⁻¹) = χ h) (hinv : ∀ g : G, χ g⁻¹ = star (χ g))
    {W a b : F2} (hW : ρ W = 1) (h : QC W a b) :
    χ (ρ a) = χ (ρ b) ∨ χ (ρ a) = star (χ (ρ b)) := by
  have hk : NC W ≤ ρ.ker := by
    apply Subgroup.normalClosure_le_normal
    intro w hw
    rw [Set.mem_singleton_iff] at hw
    rw [SetLike.mem_coe, MonoidHom.mem_ker, hw, hW]
  obtain ⟨g, hg | hg⟩ := h
  · have h1 := hk hg
    rw [MonoidHom.mem_ker, map_mul, map_mul, map_mul, map_inv, map_inv] at h1
    have e : ρ g * ρ a * (ρ g)⁻¹ = ρ b := mul_inv_eq_one.mp h1
    left
    rw [← e, hχ]
  · have h1 := hk hg
    rw [MonoidHom.mem_ker, map_mul, map_mul, map_mul, map_inv] at h1
    have e : ρ g * ρ a * (ρ g)⁻¹ = (ρ b)⁻¹ := eq_inv_of_mul_eq_one_left h1
    right
    rw [← hinv, ← e, hχ]

/-- the trace of a unitary `3 × 3` matrix -/
noncomputable def utr (U : Matrix.unitaryGroup (Fin 3) ℂ) : ℂ := Matrix.trace (U : Matrix (Fin 3) (Fin 3) ℂ)

theorem utr_conj (g h : Matrix.unitaryGroup (Fin 3) ℂ) : utr (g * h * g⁻¹) = utr h := by
  unfold utr
  have e1 : ((g * h * g⁻¹ : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ)
      = (g : Matrix (Fin 3) (Fin 3) ℂ) * (h : Matrix (Fin 3) (Fin 3) ℂ)
        * ((g⁻¹ : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ) := rfl
  have e2 : ((g⁻¹ : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ) * (g : Matrix (Fin 3) (Fin 3) ℂ) = 1 := by
    have : ((g⁻¹ * g : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ)
        = ((g⁻¹ : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ) * (g : Matrix (Fin 3) (Fin 3) ℂ) := rfl
    rw [← this, inv_mul_cancel]
    rfl
  rw [e1, Matrix.trace_mul_comm, ← Matrix.mul_assoc, e2, Matrix.one_mul]

theorem utr_inv (g : Matrix.unitaryGroup (Fin 3) ℂ) : utr g⁻¹ = star (utr g) := by
  unfold utr
  have e : ((g⁻¹ : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ)
      = star (g : Matrix (Fin 3) (Fin 3) ℂ) := rfl
  rw [e, Matrix.star_eq_conjTranspose, Matrix.trace_conjTranspose]

/-- **Trace obstruction.**  If `ρ : F₂ → U(3)` kills `W` and `tr ρ(a)` is neither `tr ρ(b)` nor its complex
conjugate, then `a` is conjugate neither to `b` nor to `b⁻¹` modulo `W`. -/
theorem not_QC_of_trace (ρ : F2 →* Matrix.unitaryGroup (Fin 3) ℂ) {W a b : F2} (hW : ρ W = 1)
    (h1 : utr (ρ a) ≠ utr (ρ b)) (h2 : utr (ρ a) ≠ star (utr (ρ b))) : ¬ QC W a b := by
  intro h
  rcases QC_classfn ρ utr utr_conj utr_inv hW h with e | e
  · exact h1 e
  · exact h2 e

/-- The form used by the certificates: `W_K`, `u`, `v` token words (`toF2 K`), `x ↦ A`, `y ↦ Y` unitary. -/
theorem not_QC_tokens (K : ℕ) (ρ : F2 →* Matrix.unitaryGroup (Fin 3) ℂ) (Wt ut vt : List Ltr)
    (hW : ρ (toF2 K Wt) = 1)
    (h1 : utr (ρ (toF2 K ut)) ≠ utr (ρ (toF2 K vt)))
    (h2 : utr (ρ (toF2 K ut)) ≠ star (utr (ρ (toF2 K vt)))) :
    ¬ QC (toF2 K Wt) (toF2 K ut) (toF2 K vt) :=
  not_QC_of_trace ρ hW h1 h2

end ACResearch.Round42.KFreeTrace

#print axioms ACResearch.Round42.KFreeTrace.QC_classfn
#print axioms ACResearch.Round42.KFreeTrace.not_QC_of_trace
#print axioms ACResearch.Round42.KFreeTrace.not_QC_tokens
