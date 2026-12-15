import ACResearch.Round42.KFreeTrace
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

/-!
# Round 43, track `kfree`: the Poincaré–Miranda step of the K-free separation proofs (Lean, modulo PM₂)

Report: `research/round-43-kfree.md` §3.  Round 42 (`research/round-42-kfree.md` §1.2) separates Q8, Q9, Q107 and
17 NOSHAPE families for all large `K` by a continuous branch `θ ↦ (φ(θ), Y(θ))` of the K-free surface over a
rectangle `R` together with a Poincaré–Miranda argument.  This file proves that step in Lean:

* `PoincareMiranda2` is the **explicitly stated topological lemma** (the two-dimensional Poincaré–Miranda theorem on
  a closed rectangle; it is equivalent to Brouwer's fixed point theorem in dimension 2 and is not in Mathlib).  It is
  a hypothesis of the theorems below, never an axiom.
* `pm_lattice` (Round 42 §1.2): if `φ` is continuous on `R = [a₁,b₁] × [a₂,b₂]`, `lo_j`/`hi_j` bound `φ_j` on the
  faces `θ_j = a_j` / `θ_j = b_j`, and `K w_j ≥ 2π + hi_j − lo_j`, then `K θ − φ(θ) ∈ 2πℤ²` for some `θ ∈ R`.
* `U_lattice`: then `diag(e^{iφ}) = diag(e^{iθ})^K` in `U(3)` (the torus element `C = A^K`).
* `kfree_sep`, `kfree_sep_ge`: the whole deduction "certified branch ⇒ `¬ QC` in `G_K` for every `K ≥ K0`", via
  Round 42's `KFreeTrace.not_QC_tokens`.  The remaining inputs are exactly the computed data: the continuous `φ`,
  the matrices `Y(θ)`, the pointwise identities `W = 1` and trace separations on `R`, and the face bounds.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round43.KFreePM

open ACResearch.Round24.Chirality ACResearch.Round38.UniformLocal ACResearch.Round39.CollapseIds
open ACResearch.Round42.KFreeTrace
open Real

/-- the closed rectangle `[a₁,b₁] × [a₂,b₂]` -/
def Rect (a₁ b₁ a₂ b₂ : ℝ) : Set (ℝ × ℝ) := Set.Icc a₁ b₁ ×ˢ Set.Icc a₂ b₂

/-- **The two-dimensional Poincaré–Miranda theorem** (stated, not proved: the topological lemma on which the
K-free separations rest).  A continuous `f` on a rectangle with `f₁ ≤ 0` on the left face, `f₁ ≥ 0` on the right
face, `f₂ ≤ 0` on the bottom face and `f₂ ≥ 0` on the top face has a zero in the rectangle. -/
def PoincareMiranda2 : Prop :=
  ∀ (a₁ b₁ a₂ b₂ : ℝ) (f : ℝ × ℝ → ℝ × ℝ), a₁ ≤ b₁ → a₂ ≤ b₂ → ContinuousOn f (Rect a₁ b₁ a₂ b₂) →
    (∀ t ∈ Set.Icc a₂ b₂, (f (a₁, t)).1 ≤ 0) → (∀ t ∈ Set.Icc a₂ b₂, 0 ≤ (f (b₁, t)).1) →
    (∀ s ∈ Set.Icc a₁ b₁, (f (s, a₂)).2 ≤ 0) → (∀ s ∈ Set.Icc a₁ b₁, 0 ≤ (f (s, b₂)).2) →
    ∃ p ∈ Rect a₁ b₁ a₂ b₂, f p = 0

/-- an integer multiple of `2π` in every window of length `2π` -/
theorem exists_int_window (L R : ℝ) (h : L + 2 * π ≤ R) :
    ∃ m : ℤ, L ≤ 2 * π * m ∧ 2 * π * m ≤ R := by
  have hp : 0 < 2 * π := by positivity
  refine ⟨⌈L / (2 * π)⌉, ?_, ?_⟩
  · have h1 := Int.le_ceil (L / (2 * π))
    have e : L = 2 * π * (L / (2 * π)) := by field_simp
    calc L = 2 * π * (L / (2 * π)) := e
      _ ≤ 2 * π * (⌈L / (2 * π)⌉ : ℝ) := mul_le_mul_of_nonneg_left h1 hp.le
  · have h1 := Int.ceil_lt_add_one (L / (2 * π))
    have e : 2 * π * (L / (2 * π) + 1) = L + 2 * π := by field_simp
    calc 2 * π * (⌈L / (2 * π)⌉ : ℝ) ≤ 2 * π * (L / (2 * π) + 1) := mul_le_mul_of_nonneg_left h1.le hp.le
      _ = L + 2 * π := e
      _ ≤ R := h

/-- **Round 42 §1.2, the Poincaré–Miranda lemma** (modulo `PoincareMiranda2`). -/
theorem pm_lattice (hPM : PoincareMiranda2) {a₁ b₁ a₂ b₂ : ℝ} (h₁ : a₁ ≤ b₁) (h₂ : a₂ ≤ b₂)
    (φ : ℝ × ℝ → ℝ × ℝ) (hφ : ContinuousOn φ (Rect a₁ b₁ a₂ b₂)) {lo₁ hi₁ lo₂ hi₂ : ℝ}
    (hlo₁ : ∀ t ∈ Set.Icc a₂ b₂, lo₁ ≤ (φ (a₁, t)).1) (hhi₁ : ∀ t ∈ Set.Icc a₂ b₂, (φ (b₁, t)).1 ≤ hi₁)
    (hlo₂ : ∀ s ∈ Set.Icc a₁ b₁, lo₂ ≤ (φ (s, a₂)).2) (hhi₂ : ∀ s ∈ Set.Icc a₁ b₁, (φ (s, b₂)).2 ≤ hi₂)
    (K : ℝ) (hK₁ : 2 * π + hi₁ - lo₁ ≤ K * (b₁ - a₁)) (hK₂ : 2 * π + hi₂ - lo₂ ≤ K * (b₂ - a₂)) :
    ∃ p ∈ Rect a₁ b₁ a₂ b₂, ∃ m₁ m₂ : ℤ,
      K * p.1 - (φ p).1 = 2 * π * m₁ ∧ K * p.2 - (φ p).2 = 2 * π * m₂ := by
  rw [mul_sub] at hK₁ hK₂
  obtain ⟨m₁, hm₁, hm₁'⟩ := exists_int_window (K * a₁ - lo₁) (K * b₁ - hi₁) (by linarith)
  obtain ⟨m₂, hm₂, hm₂'⟩ := exists_int_window (K * a₂ - lo₂) (K * b₂ - hi₂) (by linarith)
  set f : ℝ × ℝ → ℝ × ℝ :=
    fun p => (K * p.1 - (φ p).1 - 2 * π * m₁, K * p.2 - (φ p).2 - 2 * π * m₂) with hfdef
  have hf : ContinuousOn f (Rect a₁ b₁ a₂ b₂) := by
    have c1 : ContinuousOn (fun p : ℝ × ℝ => K * p.1 - (φ p).1 - 2 * π * m₁) (Rect a₁ b₁ a₂ b₂) :=
      ((continuousOn_const.mul continuous_fst.continuousOn).sub
        (continuous_fst.comp_continuousOn hφ)).sub continuousOn_const
    have c2 : ContinuousOn (fun p : ℝ × ℝ => K * p.2 - (φ p).2 - 2 * π * m₂) (Rect a₁ b₁ a₂ b₂) :=
      ((continuousOn_const.mul continuous_snd.continuousOn).sub
        (continuous_snd.comp_continuousOn hφ)).sub continuousOn_const
    exact c1.prodMk c2
  obtain ⟨p, hp, hfp⟩ := hPM a₁ b₁ a₂ b₂ f h₁ h₂ hf
    (fun t ht => by simp only [hfdef]; linarith [hlo₁ t ht])
    (fun t ht => by simp only [hfdef]; linarith [hhi₁ t ht])
    (fun s hs => by simp only [hfdef]; linarith [hlo₂ s hs])
    (fun s hs => by simp only [hfdef]; linarith [hhi₂ s hs])
  refine ⟨p, hp, m₁, m₂, ?_, ?_⟩
  · have := congrArg Prod.fst hfp
    simp only [hfdef, Prod.fst_zero] at this
    linarith
  · have := congrArg Prod.snd hfp
    simp only [hfdef, Prod.snd_zero] at this
    linarith

/-! ### The diagonal torus of `SU(3)` -/

/-- `e^{ia}` -/
noncomputable def ei (a : ℝ) : ℂ := Complex.exp (a * Complex.I)

theorem ei_mul_star (a : ℝ) : ei a * star (ei a) = 1 := by
  unfold ei
  rw [Complex.star_def, ← Complex.exp_conj, ← Complex.exp_add, map_mul, Complex.conj_ofReal, Complex.conj_I,
    show (a : ℂ) * Complex.I + a * -Complex.I = 0 by ring, Complex.exp_zero]

theorem ei_natmul (n : ℕ) (a : ℝ) : ei (n * a) = ei a ^ n := by
  unfold ei
  rw [← Complex.exp_natCast_mul]
  congr 1
  push_cast
  ring

theorem ei_shift (a : ℝ) (m : ℤ) : ei (a + 2 * π * m) = ei a := by
  unfold ei
  rw [show ((a + 2 * π * m : ℝ) : ℂ) * Complex.I = a * Complex.I + m * (2 * π * Complex.I) by push_cast; ring,
    Complex.exp_add, Complex.exp_int_mul_two_pi_mul_I, mul_one]

/-- the diagonal of `diag(e^{iθ₁}, e^{iθ₂}, e^{-i(θ₁+θ₂)})` -/
noncomputable def dvec (θ : ℝ × ℝ) : Fin 3 → ℂ := ![ei θ.1, ei θ.2, ei (-(θ.1 + θ.2))]

theorem dvec_mem (θ : ℝ × ℝ) : Matrix.diagonal (dvec θ) ∈ Matrix.unitaryGroup (Fin 3) ℂ := by
  rw [Matrix.mem_unitaryGroup_iff, Matrix.star_eq_conjTranspose, Matrix.diagonal_conjTranspose,
    Matrix.diagonal_mul_diagonal, ← Matrix.diagonal_one]
  congr 1
  funext i
  fin_cases i <;> simp [dvec] <;> exact ei_mul_star _

/-- the torus element `diag(e^{iθ₁}, e^{iθ₂}, e^{-i(θ₁+θ₂)}) ∈ U(3)` -/
noncomputable def U (θ : ℝ × ℝ) : Matrix.unitaryGroup (Fin 3) ℂ := ⟨Matrix.diagonal (dvec θ), dvec_mem θ⟩

theorem dvec_pow (θ : ℝ × ℝ) (K : ℕ) : dvec θ ^ K = dvec ((K : ℝ) * θ.1, (K : ℝ) * θ.2) := by
  funext i
  fin_cases i
  · simp [dvec, ei_natmul]
  · simp [dvec, ei_natmul]
  · simp only [dvec, Pi.pow_apply]
    simp only [Fin.reduceFinMk, Matrix.cons_val]
    rw [← ei_natmul]
    congr 1
    ring

/-- `Kθ − φ ∈ 2πℤ²` ⟹ `diag(e^{iφ}) = diag(e^{iθ})^K` (the relation `C = A^K` of the K-free surface). -/
theorem dvec_lattice (θ φ : ℝ × ℝ) (K : ℕ) (m₁ m₂ : ℤ)
    (h₁ : K * θ.1 - φ.1 = 2 * π * m₁) (h₂ : K * θ.2 - φ.2 = 2 * π * m₂) :
    dvec φ = dvec θ ^ K := by
  rw [dvec_pow]
  have e₁ : (K : ℝ) * θ.1 = φ.1 + 2 * π * m₁ := by linarith
  have e₂ : (K : ℝ) * θ.2 = φ.2 + 2 * π * m₂ := by linarith
  funext i
  fin_cases i
  · show ei φ.1 = ei ((K : ℝ) * θ.1)
    rw [e₁, ei_shift]
  · show ei φ.2 = ei ((K : ℝ) * θ.2)
    rw [e₂, ei_shift]
  · show ei (-(φ.1 + φ.2)) = ei (-((K : ℝ) * θ.1 + (K : ℝ) * θ.2))
    rw [e₁, e₂, show -(φ.1 + 2 * π * m₁ + (φ.2 + 2 * π * m₂)) = -(φ.1 + φ.2) + 2 * π * ((-m₁ - m₂ : ℤ) : ℝ) by
      push_cast; ring, ei_shift]

theorem U_lattice (θ φ : ℝ × ℝ) (K : ℕ) (m₁ m₂ : ℤ)
    (h₁ : K * θ.1 - φ.1 = 2 * π * m₁) (h₂ : K * θ.2 - φ.2 = 2 * π * m₂) : U φ = U θ ^ K := by
  apply Subtype.ext
  rw [SubmonoidClass.coe_pow]
  simp only [U]
  rw [Matrix.diagonal_pow, dvec_lattice θ φ K m₁ m₂ h₁ h₂]

/-! ### Token words evaluated in a group -/

/-- a letter with `x ↦ a`, `z ↦ c`, `t = y ↦ y` -/
def evL {G : Type*} [Group G] (a c y : G) : Ltr → G
  | .x => a
  | .X => a⁻¹
  | .z => c
  | .Z => c⁻¹
  | .t => y
  | .T => y⁻¹

/-- a token word with `x ↦ a`, `z ↦ c`, `y ↦ y` -/
def ev {G : Type*} [Group G] (a c y : G) : List Ltr → G
  | [] => 1
  | l :: w => evL a c y l * ev a c y w

/-- the homomorphism `x ↦ a`, `y ↦ y` on `toF2 K w` is the evaluation with `z ↦ a^K` -/
theorem lift_toF2 {G : Type*} [Group G] (a y : G) (K : ℕ) (w : List Ltr) :
    FreeGroup.lift (![a, y] : Fin 2 → G) (toF2 K w) = ev a (a ^ K) y w := by
  induction w with
  | nil => simp [toF2, ev]
  | cons l w ih =>
    cases l <;> simp [toF2, ltrF2, ev, evL, ih, gx, gy]

/-- **Round 42 item 1, the deduction, in Lean modulo `PoincareMiranda2`.**  Suppose that on the rectangle `R` there
are a continuous `φ : R → ℝ²` and unitary `Y(θ)` such that, with `x ↦ A = U θ`, `z ↦ C = U (φ θ)`, `y ↦ Y θ`, the
relator evaluates to `1` and the traces of `u` and `v` are separated (`tr u ∉ {tr v, conj tr v}`) at every `θ ∈ R`,
and that the face bounds hold.  Then for every `K` with `K w_j ≥ 2π + hi_j − lo_j`, `u` is conjugate neither to
`v` nor to `v⁻¹` in `G_K = ⟨x, y | W_K⟩`. -/
theorem kfree_sep (hPM : PoincareMiranda2) (Wt ut vt : List Ltr) {a₁ b₁ a₂ b₂ : ℝ} (h₁ : a₁ ≤ b₁) (h₂ : a₂ ≤ b₂)
    (φ : ℝ × ℝ → ℝ × ℝ) (hφ : ContinuousOn φ (Rect a₁ b₁ a₂ b₂))
    (Y : ℝ × ℝ → Matrix.unitaryGroup (Fin 3) ℂ)
    (hW : ∀ θ ∈ Rect a₁ b₁ a₂ b₂, ev (U θ) (U (φ θ)) (Y θ) Wt = 1)
    (hs₁ : ∀ θ ∈ Rect a₁ b₁ a₂ b₂, utr (ev (U θ) (U (φ θ)) (Y θ) ut) ≠ utr (ev (U θ) (U (φ θ)) (Y θ) vt))
    (hs₂ : ∀ θ ∈ Rect a₁ b₁ a₂ b₂,
      utr (ev (U θ) (U (φ θ)) (Y θ) ut) ≠ star (utr (ev (U θ) (U (φ θ)) (Y θ) vt)))
    {lo₁ hi₁ lo₂ hi₂ : ℝ}
    (hlo₁ : ∀ t ∈ Set.Icc a₂ b₂, lo₁ ≤ (φ (a₁, t)).1) (hhi₁ : ∀ t ∈ Set.Icc a₂ b₂, (φ (b₁, t)).1 ≤ hi₁)
    (hlo₂ : ∀ s ∈ Set.Icc a₁ b₁, lo₂ ≤ (φ (s, a₂)).2) (hhi₂ : ∀ s ∈ Set.Icc a₁ b₁, (φ (s, b₂)).2 ≤ hi₂)
    (K : ℕ) (hK₁ : 2 * π + hi₁ - lo₁ ≤ K * (b₁ - a₁)) (hK₂ : 2 * π + hi₂ - lo₂ ≤ K * (b₂ - a₂)) :
    ¬ QC (toF2 K Wt) (toF2 K ut) (toF2 K vt) := by
  obtain ⟨p, hp, m₁, m₂, e₁, e₂⟩ := pm_lattice hPM h₁ h₂ φ hφ hlo₁ hhi₁ hlo₂ hhi₂ (K : ℝ) hK₁ hK₂
  have hU : U (φ p) = U p ^ K := U_lattice p (φ p) K m₁ m₂ e₁ e₂
  have hρ : ∀ w, FreeGroup.lift (![U p, Y p] : Fin 2 → Matrix.unitaryGroup (Fin 3) ℂ) (toF2 K w)
      = ev (U p) (U (φ p)) (Y p) w := by
    intro w
    rw [hU]
    exact lift_toF2 _ _ K w
  apply not_QC_tokens K (FreeGroup.lift (![U p, Y p] : Fin 2 → Matrix.unitaryGroup (Fin 3) ℂ)) Wt ut vt
  · rw [hρ]; exact hW p hp
  · rw [hρ, hρ]; exact hs₁ p hp
  · rw [hρ, hρ]; exact hs₂ p hp

/-- The same for every `K ≥ K0`, where `K0` satisfies the two inequalities (`K0 = max_j ⌈(2π + hi_j − lo_j)/w_j⌉`
in the certificates). -/
theorem kfree_sep_ge (hPM : PoincareMiranda2) (Wt ut vt : List Ltr) {a₁ b₁ a₂ b₂ : ℝ} (h₁ : a₁ ≤ b₁)
    (h₂ : a₂ ≤ b₂) (φ : ℝ × ℝ → ℝ × ℝ) (hφ : ContinuousOn φ (Rect a₁ b₁ a₂ b₂))
    (Y : ℝ × ℝ → Matrix.unitaryGroup (Fin 3) ℂ)
    (hW : ∀ θ ∈ Rect a₁ b₁ a₂ b₂, ev (U θ) (U (φ θ)) (Y θ) Wt = 1)
    (hs₁ : ∀ θ ∈ Rect a₁ b₁ a₂ b₂, utr (ev (U θ) (U (φ θ)) (Y θ) ut) ≠ utr (ev (U θ) (U (φ θ)) (Y θ) vt))
    (hs₂ : ∀ θ ∈ Rect a₁ b₁ a₂ b₂,
      utr (ev (U θ) (U (φ θ)) (Y θ) ut) ≠ star (utr (ev (U θ) (U (φ θ)) (Y θ) vt)))
    {lo₁ hi₁ lo₂ hi₂ : ℝ}
    (hlo₁ : ∀ t ∈ Set.Icc a₂ b₂, lo₁ ≤ (φ (a₁, t)).1) (hhi₁ : ∀ t ∈ Set.Icc a₂ b₂, (φ (b₁, t)).1 ≤ hi₁)
    (hlo₂ : ∀ s ∈ Set.Icc a₁ b₁, lo₂ ≤ (φ (s, a₂)).2) (hhi₂ : ∀ s ∈ Set.Icc a₁ b₁, (φ (s, b₂)).2 ≤ hi₂)
    (K0 : ℕ) (hK₁ : 2 * π + hi₁ - lo₁ ≤ K0 * (b₁ - a₁)) (hK₂ : 2 * π + hi₂ - lo₂ ≤ K0 * (b₂ - a₂)) :
    ∀ K : ℕ, K0 ≤ K → ¬ QC (toF2 K Wt) (toF2 K ut) (toF2 K vt) := by
  intro K hK
  have hKr : (K0 : ℝ) ≤ K := by exact_mod_cast hK
  refine kfree_sep hPM Wt ut vt h₁ h₂ φ hφ Y hW hs₁ hs₂ hlo₁ hhi₁ hlo₂ hhi₂ K ?_ ?_
  · exact hK₁.trans (mul_le_mul_of_nonneg_right hKr (by linarith))
  · exact hK₂.trans (mul_le_mul_of_nonneg_right hKr (by linarith))

end ACResearch.Round43.KFreePM

#print axioms ACResearch.Round43.KFreePM.exists_int_window
#print axioms ACResearch.Round43.KFreePM.pm_lattice
#print axioms ACResearch.Round43.KFreePM.dvec_lattice
#print axioms ACResearch.Round43.KFreePM.U_lattice
#print axioms ACResearch.Round43.KFreePM.lift_toF2
#print axioms ACResearch.Round43.KFreePM.kfree_sep
#print axioms ACResearch.Round43.KFreePM.kfree_sep_ge
