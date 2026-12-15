import ACResearch.Round43.KFreePM
import ACResearch.Round43.KFreeWI

/-!
# Round 43 (`kfree`): the K-free deduction with the `W = I` criterion built in

`KFreePM.kfree_sep_ge` assumes `W(A, C, Y) = 1` at every point of the rectangle. The SU(3) certificates do not
check `W = 1` directly: they check the 8 real equations `F = 0` of Round 42 §1.1 and `Re tr W > 5/2`, with
`Y ∈ SU(3)`. `kfree_sep_F` takes exactly these as hypotheses (via `KFreeWI.W_eq_one_of_F`), so that the remaining
inputs of a large-`K` separation are: the topological lemma `PoincareMiranda2` (hypothesis), a continuous `φ`, and
pointwise facts on the rectangle that the grid certificates enclose (`det Y = 1`, `F = 0`, `Re tr W > 5/2`, the two
trace separations) plus the face bounds.
No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round43.KFreeChain

open ACResearch.Round24.Chirality ACResearch.Round38.UniformLocal ACResearch.Round39.CollapseIds
open ACResearch.Round42.KFreeTrace ACResearch.Round43.KFreePM ACResearch.Round43.KFreeWI
open Real

/-- the 8 real equations of the certificates and `Re tr W > 5/2` -/
def Fzero (M : Matrix (Fin 3) (Fin 3) ℂ) : Prop :=
  (M - star M) 0 1 = 0 ∧ (M - star M) 0 2 = 0 ∧ (M - star M) 1 2 = 0 ∧
    (M 0 0).im = (M 1 1).im ∧ (M 1 1).im = (M 2 2).im ∧ 5 / 2 < M.trace.re

theorem det_U (θ : ℝ × ℝ) :
    ((U θ : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ).det = 1 := by
  show (Matrix.diagonal (dvec θ)).det = 1
  rw [Matrix.det_diagonal, Fin.prod_univ_three]
  simp only [dvec, ei, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons]
  rw [← Complex.exp_add, ← Complex.exp_add]
  convert Complex.exp_zero using 2
  push_cast
  ring

theorem det_inv_of (g : Matrix.unitaryGroup (Fin 3) ℂ)
    (hg : ((g : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ).det = 1) :
    ((g⁻¹ : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ).det = 1 := by
  have h : ((g⁻¹ * g : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ).det = 1 := by
    rw [inv_mul_cancel]; simp
  rw [Submonoid.coe_mul, Matrix.det_mul, hg, mul_one] at h
  exact h

theorem det_ev (a c y : Matrix.unitaryGroup (Fin 3) ℂ)
    (ha : ((a : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ).det = 1)
    (hc : ((c : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ).det = 1)
    (hy : ((y : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ).det = 1) (w : List Ltr) :
    ((KFreePM.ev a c y w : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ).det = 1 := by
  induction w with
  | nil => simp [KFreePM.ev]
  | cons l w ih =>
    have hl : ((evL a c y l : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ).det = 1 := by
      cases l
      · exact ha
      · exact det_inv_of a ha
      · exact hc
      · exact det_inv_of c hc
      · exact hy
      · exact det_inv_of y hy
    show ((evL a c y l * KFreePM.ev a c y w : Matrix.unitaryGroup (Fin 3) ℂ) :
      Matrix (Fin 3) (Fin 3) ℂ).det = 1
    rw [Submonoid.coe_mul, Matrix.det_mul, hl, ih, mul_one]

/-- An element of `U(3)` with `det = 1`, `F = 0` and `Re tr > 5/2` is `1`. -/
theorem eq_one_of_Fzero (g : Matrix.unitaryGroup (Fin 3) ℂ)
    (hdet : ((g : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ).det = 1)
    (hF : Fzero (g : Matrix (Fin 3) (Fin 3) ℂ)) : g = 1 := by
  obtain ⟨h01, h02, h12, hd1, hd2, htr⟩ := hF
  have hU : star (g : Matrix (Fin 3) (Fin 3) ℂ) * (g : Matrix (Fin 3) (Fin 3) ℂ) = 1 :=
    Unitary.star_mul_self_of_mem g.2
  exact Subtype.ext (W_eq_one_of_F _ hU hdet h01 h02 h12 hd1 hd2 htr)

/-- **The K-free deduction from the certified quantities.** For every `K ≥ K0`, `u` is conjugate neither to
`v` nor to `v⁻¹` in `G_K`, given `PoincareMiranda2`, a continuous `φ` on the rectangle, `Y(θ) ∈ SU(3)`, the
certificate equations `F = 0` and `Re tr W > 5/2`, the trace separations at every point, and the face bounds
with `K0 w_j ≥ 2π + hi_j − lo_j`. -/
theorem kfree_sep_F (hPM : PoincareMiranda2) (Wt ut vt : List Ltr) {a₁ b₁ a₂ b₂ : ℝ} (h₁ : a₁ ≤ b₁)
    (h₂ : a₂ ≤ b₂) (φ : ℝ × ℝ → ℝ × ℝ) (hφ : ContinuousOn φ (Rect a₁ b₁ a₂ b₂))
    (Y : ℝ × ℝ → Matrix.unitaryGroup (Fin 3) ℂ)
    (hY : ∀ θ ∈ Rect a₁ b₁ a₂ b₂,
      ((Y θ : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ).det = 1)
    (hF : ∀ θ ∈ Rect a₁ b₁ a₂ b₂,
      Fzero ((KFreePM.ev (U θ) (U (φ θ)) (Y θ) Wt : Matrix.unitaryGroup (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ))
    (hs₁ : ∀ θ ∈ Rect a₁ b₁ a₂ b₂, utr (KFreePM.ev (U θ) (U (φ θ)) (Y θ) ut) ≠ utr (KFreePM.ev (U θ) (U (φ θ)) (Y θ) vt))
    (hs₂ : ∀ θ ∈ Rect a₁ b₁ a₂ b₂,
      utr (KFreePM.ev (U θ) (U (φ θ)) (Y θ) ut) ≠ star (utr (KFreePM.ev (U θ) (U (φ θ)) (Y θ) vt)))
    {lo₁ hi₁ lo₂ hi₂ : ℝ}
    (hlo₁ : ∀ t ∈ Set.Icc a₂ b₂, lo₁ ≤ (φ (a₁, t)).1) (hhi₁ : ∀ t ∈ Set.Icc a₂ b₂, (φ (b₁, t)).1 ≤ hi₁)
    (hlo₂ : ∀ s ∈ Set.Icc a₁ b₁, lo₂ ≤ (φ (s, a₂)).2) (hhi₂ : ∀ s ∈ Set.Icc a₁ b₁, (φ (s, b₂)).2 ≤ hi₂)
    (K0 : ℕ) (hK₁ : 2 * π + hi₁ - lo₁ ≤ K0 * (b₁ - a₁)) (hK₂ : 2 * π + hi₂ - lo₂ ≤ K0 * (b₂ - a₂)) :
    ∀ K : ℕ, K0 ≤ K → ¬ QC (toF2 K Wt) (toF2 K ut) (toF2 K vt) := by
  have hW : ∀ θ ∈ Rect a₁ b₁ a₂ b₂, KFreePM.ev (U θ) (U (φ θ)) (Y θ) Wt = 1 := by
    intro θ hθ
    exact eq_one_of_Fzero _ (det_ev _ _ _ (det_U θ) (det_U (φ θ)) (hY θ hθ) Wt) (hF θ hθ)
  exact kfree_sep_ge hPM Wt ut vt h₁ h₂ φ hφ Y hW hs₁ hs₂ hlo₁ hhi₁ hlo₂ hhi₂ K0 hK₁ hK₂

end ACResearch.Round43.KFreeChain

#print axioms ACResearch.Round43.KFreeChain.det_U
#print axioms ACResearch.Round43.KFreeChain.det_ev
#print axioms ACResearch.Round43.KFreeChain.eq_one_of_Fzero
#print axioms ACResearch.Round43.KFreeChain.kfree_sep_F
