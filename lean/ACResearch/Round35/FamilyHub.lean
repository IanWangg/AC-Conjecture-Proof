import ACResearch.Round24.Chirality
import Mathlib

set_option maxHeartbeats 1000000

/-!
# Round 35, track `family`: one separation lemma for the hub `H_k = x^{k+1} y x^{-k} y^{-4}`, for every `k ≥ 1`

Report: `research/round-35-family.md` §1.

The hub `H_k` occurs in V22, V20b and F₃ (k = 6, 5, 3) with the family partner `s = x y⁻¹ x y⁻⁶` and the three
Lemma-S partners `t₁ = x^k y⁻¹ x^{1-k} y⁻¹`, `t₂ = x^{k+2} y⁻¹ x^{-k-1} y⁻¹`, `t₃ = x² y⁻⁵`.

* `hub_sep` : for every `k ≥ 1` and every `g : F₂`, neither `g s g⁻¹ t⁻¹` nor `g s g⁻¹ t` lies in `⟨⟨H_k⟩⟩`, for
  `t ∈ {t₁, t₂, t₃}`; i.e. `s` is not conjugate to `t^{±1}` in `G_k = ⟨x, y ∣ H_k⟩`.
* `hub_not_conj` : the same statement as `¬ IsConj` in the quotient group `F₂ ⧸ ⟨⟨H_k⟩⟩`.

Proof: an explicit representation `ρ : F₂ → SL(2, ℂ)`, `x ↦ diag(l, l⁻¹)`, `y ↦ [[p, 1], [p(t-p)-1, t-p]]` with
`l = exp(2πi/(2k+1))`, `t = φ` (golden ratio), `p = t/(1-l)`.  The algebraic part (`rho_hub`, the trace formulas
`tr_s`, `tr_t1`, `tr_t2`, `tr_t3`) holds over any field for `l^{2k+1} = 1`, `p(1-l) = t`, `t² = t+1`;
`tr ρ(s) = -(t²(w+1)² - 2)` and `tr ρ(tᵢ) = -(w² - 2)` with `w = l + l⁻¹`.  For `w = 2cos(2π/(2k+1))` these differ
(`trace_ne`).  No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round35.FamilyHub

open ACResearch.Round24.Chirality Matrix

/-- the hub relator `H_k = x^{k+1} y x^{-k} y^{-4}` -/
def hub (k : ℕ) : F2 := gx ^ (k + 1) * gy * (gx ^ k)⁻¹ * (gy ^ 4)⁻¹
/-- the family partner `s = x y⁻¹ x y⁻⁶` -/
def sW : F2 := gx * gy⁻¹ * gx * (gy ^ 6)⁻¹
/-- `t₁ = x^k y⁻¹ x^{1-k} y⁻¹` (written for `k ≥ 1`) -/
def t1 (k : ℕ) : F2 := gx ^ k * gy⁻¹ * (gx ^ (k - 1))⁻¹ * gy⁻¹
/-- `t₂ = x^{k+2} y⁻¹ x^{-k-1} y⁻¹` -/
def t2 (k : ℕ) : F2 := gx ^ (k + 2) * gy⁻¹ * (gx ^ (k + 1))⁻¹ * gy⁻¹
/-- `t₃ = x² y⁻⁵` -/
def t3 : F2 := gx ^ 2 * (gy ^ 5)⁻¹

section Alg

variable {K : Type*} [Field K]

/-- `ρ(x)` as a matrix -/
def Xm (l : K) : Matrix (Fin 2) (Fin 2) K := !![l, 0; 0, l⁻¹]
/-- `ρ(y)` as a matrix (trace `t`, determinant `1`) -/
def Ym (p t : K) : Matrix (Fin 2) (Fin 2) K := !![p, 1; p * (t - p) - 1, t - p]

theorem Xm_det (l : K) (hl : l ≠ 0) : (Xm l).det = 1 := by
  simp [Xm, det_fin_two_of, hl]

theorem Ym_det (p t : K) : (Ym p t).det = 1 := by
  simp [Ym, det_fin_two_of]

def XS (l : K) (hl : l ≠ 0) : SpecialLinearGroup (Fin 2) K := ⟨Xm l, Xm_det l hl⟩
def YS (p t : K) : SpecialLinearGroup (Fin 2) K := ⟨Ym p t, Ym_det p t⟩

theorem XS_coe (l : K) (hl : l ≠ 0) :
    ((XS l hl : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K) = Xm l := rfl
theorem YS_coe (p t : K) :
    ((YS p t : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K) = Ym p t := rfl

/-- the representation `x ↦ diag(l, l⁻¹)`, `y ↦ [[p,1],[p(t-p)-1, t-p]]` -/
def rho (l p t : K) (hl : l ≠ 0) : F2 →* SpecialLinearGroup (Fin 2) K :=
  FreeGroup.lift (fun i => if i = 0 then XS l hl else YS p t)

theorem rho_x (l p t : K) (hl : l ≠ 0) : rho l p t hl gx = XS l hl := by
  simp [rho, gx]

theorem rho_y (l p t : K) (hl : l ≠ 0) : rho l p t hl gy = YS p t := by
  simp [rho, gy]

theorem Xm_pow (l : K) (j : ℕ) : Xm l ^ j = !![l ^ j, 0; 0, l⁻¹ ^ j] := by
  induction j with
  | zero => simp [Matrix.one_fin_two]
  | succ j ih =>
    rw [pow_succ, ih]
    simp [Xm, pow_succ]

theorem XS_pow_coe (l : K) (hl : l ≠ 0) (j : ℕ) :
    ((XS l hl ^ j : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K) =
      !![l ^ j, 0; 0, l⁻¹ ^ j] := by
  rw [Matrix.SpecialLinearGroup.coe_pow, XS_coe]
  exact Xm_pow l j

theorem XS_pow_inv_coe (l : K) (hl : l ≠ 0) (j : ℕ) :
    (((XS l hl ^ j)⁻¹ : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K) =
      !![l⁻¹ ^ j, 0; 0, l ^ j] := by
  rw [Matrix.SpecialLinearGroup.coe_inv, XS_pow_coe, adjugate_fin_two_of]
  simp

theorem YS_inv_coe (p t : K) :
    (((YS p t)⁻¹ : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K) =
      !![t - p, -1; -(p * (t - p) - 1), p] := by
  rw [Matrix.SpecialLinearGroup.coe_inv, YS_coe, Ym, adjugate_fin_two_of]

/-- Cayley–Hamilton for `Y` (trace `t`, determinant `1`) -/
theorem Ym_sq (p t : K) : Ym p t * Ym p t = t • Ym p t - 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Ym, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

theorem Ym_four (p t : K) (ht : t ^ 2 = t + 1) : Ym p t ^ 4 = Ym p t - t • 1 := by
  have h2 := Ym_sq p t
  have e : Ym p t ^ 4 = (Ym p t * Ym p t) * (Ym p t * Ym p t) := by
    simp only [pow_succ, pow_zero, one_mul, mul_assoc]
  rw [e, h2]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [Ym, Matrix.mul_apply, Fin.sum_univ_two, Matrix.sub_apply, Matrix.one_apply]
  · linear_combination ((t + 1) * p - 1) * ht
  · linear_combination (t + 1) * ht
  · linear_combination ((t + 1) * (p * (t - p) - 1)) * ht
  · linear_combination ((t + 1) * (t - p) - 1) * ht

theorem Ym_five (p t : K) (ht : t ^ 2 = t + 1) : Ym p t ^ 5 = -1 := by
  rw [pow_succ, Ym_four p t ht, sub_mul, Ym_sq p t]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [Ym, Matrix.sub_apply]

theorem YS_four (p t : K) (ht : t ^ 2 = t + 1) :
    ((YS p t ^ 4 : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K) = Ym p t - t • 1 := by
  rw [Matrix.SpecialLinearGroup.coe_pow, YS_coe]; exact Ym_four p t ht

theorem YS5_inv_coe (p t : K) (ht : t ^ 2 = t + 1) :
    (((YS p t ^ 5)⁻¹ : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K) = -1 := by
  rw [Matrix.SpecialLinearGroup.coe_inv, Matrix.SpecialLinearGroup.coe_pow, YS_coe, Ym_five p t ht]
  ext i j; fin_cases i <;> fin_cases j <;> simp [adjugate_fin_two]

theorem YS6_inv_coe (p t : K) (ht : t ^ 2 = t + 1) :
    (((YS p t ^ 6)⁻¹ : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K) =
      !![-(t - p), 1; p * (t - p) - 1, -p] := by
  rw [Matrix.SpecialLinearGroup.coe_inv, Matrix.SpecialLinearGroup.coe_pow, YS_coe, pow_succ,
    Ym_five p t ht]
  ext i j; fin_cases i <;> fin_cases j <;> simp [adjugate_fin_two, Ym]

/-- **the relator**: `ρ(H_k) = 1` when `l^{2k+1} = 1`, `p(1-l) = t`, `t² = t+1` -/
theorem rho_hub (k : ℕ) (l p t : K) (hl : l ≠ 0) (hk : l ^ (2 * k + 1) = 1) (hp : p * (1 - l) = t)
    (ht : t ^ 2 = t + 1) : rho l p t hl (hub k) = 1 := by
  have key : XS l hl ^ (k + 1) * YS p t * (XS l hl ^ k)⁻¹ = YS p t ^ 4 := by
    apply Subtype.ext
    show (((XS l hl ^ (k + 1) * YS p t * (XS l hl ^ k)⁻¹ : SpecialLinearGroup (Fin 2) K)) :
      Matrix (Fin 2) (Fin 2) K) = ((YS p t ^ 4 : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K)
    rw [Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul, XS_pow_coe, XS_pow_inv_coe,
      YS_four p t ht, YS_coe]
    have hc : (l ^ k) ^ 2 * l = 1 := by rw [← hk]; ring
    have hlk : l ^ k ≠ 0 := pow_ne_zero _ hl
    simp only [pow_succ, inv_pow]
    generalize l ^ k = c at hc hlk
    subst hp
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Ym, Matrix.mul_apply, Fin.sum_univ_two, Matrix.sub_apply]
    · field_simp
      ring
    · linear_combination hc
    · field_simp
      linear_combination (1 + p ^ 2 * l) * hc
    · field_simp
      ring
  simp only [hub, map_mul, map_inv, map_pow, rho_x, rho_y]
  rw [key, mul_inv_cancel]

/-- trace is a class function on `SL(2)` -/
theorem trace_conj (g h : SpecialLinearGroup (Fin 2) K) :
    ((g * h * g⁻¹ : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K).trace =
      ((h : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K).trace := by
  rw [Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.trace_mul_comm,
    ← Matrix.mul_assoc, ← Matrix.SpecialLinearGroup.coe_mul, inv_mul_cancel,
    Matrix.SpecialLinearGroup.coe_one, Matrix.one_mul]

/-- `tr(h⁻¹) = tr(h)` in `SL(2)` -/
theorem trace_inv (h : SpecialLinearGroup (Fin 2) K) :
    ((h⁻¹ : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K).trace =
      ((h : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K).trace := by
  rw [Matrix.SpecialLinearGroup.coe_inv, adjugate_fin_two, trace_fin_two_of, trace_fin_two]
  ring

theorem tr_s (l p t : K) (hl : l ≠ 0) (hp : p * (1 - l) = t) (ht : t ^ 2 = t + 1) :
    ((rho l p t hl sW : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K).trace =
      -((t * (l + l⁻¹ + 1)) ^ 2 - 2) := by
  simp only [sW, map_mul, map_inv, map_pow, rho_x, rho_y]
  rw [Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul,
    Matrix.SpecialLinearGroup.coe_mul, YS6_inv_coe p t ht, YS_inv_coe, XS_coe]
  simp only [Xm, Matrix.mul_fin_two, trace_fin_two_of]
  subst hp
  field_simp
  ring

theorem tr_t1 (k : ℕ) (hk1 : 1 ≤ k) (l p t : K) (hl : l ≠ 0) (hk : l ^ (2 * k + 1) = 1)
    (hp : p * (1 - l) = t) :
    ((rho l p t hl (t1 k) : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K).trace =
      -((l + l⁻¹) ^ 2 - 2) := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  simp only [t1, map_mul, map_inv, map_pow, rho_x, rho_y, Nat.add_sub_cancel]
  rw [Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul,
    Matrix.SpecialLinearGroup.coe_mul, XS_pow_coe, XS_pow_inv_coe, YS_inv_coe]
  have hb : (l ^ j) ^ 2 * l ^ 3 = 1 := by rw [← hk]; ring
  have hlj : l ^ j ≠ 0 := pow_ne_zero _ hl
  simp only [pow_succ, inv_pow]
  generalize l ^ j = b at hb hlj
  simp only [Matrix.mul_fin_two, trace_fin_two_of]
  subst hp
  field_simp
  linear_combination (-(b ^ 2 - l) * (l * p ^ 2 + 1)) * hb

theorem tr_t2 (k : ℕ) (l p t : K) (hl : l ≠ 0) (hk : l ^ (2 * k + 1) = 1) (hp : p * (1 - l) = t) :
    ((rho l p t hl (t2 k) : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K).trace =
      -((l + l⁻¹) ^ 2 - 2) := by
  simp only [t2, map_mul, map_inv, map_pow, rho_x, rho_y]
  rw [Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul,
    Matrix.SpecialLinearGroup.coe_mul, XS_pow_coe, XS_pow_inv_coe, YS_inv_coe]
  have hb : (l ^ k) ^ 2 * l = 1 := by rw [← hk]; ring
  have hlk : l ^ k ≠ 0 := pow_ne_zero _ hl
  simp only [pow_succ, inv_pow]
  generalize l ^ k = b at hb hlk
  simp only [Matrix.mul_fin_two, trace_fin_two_of]
  subst hp
  field_simp
  linear_combination (-(b ^ 2 * l ^ 5 - 1) * (l * p ^ 2 + 1)) * hb

theorem tr_t3 (l p t : K) (hl : l ≠ 0) (ht : t ^ 2 = t + 1) :
    ((rho l p t hl t3 : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K).trace =
      -((l + l⁻¹) ^ 2 - 2) := by
  simp only [t3, map_mul, map_inv, map_pow, rho_x, rho_y]
  rw [Matrix.SpecialLinearGroup.coe_mul, XS_pow_coe, YS5_inv_coe p t ht]
  simp [trace_fin_two]
  field_simp
  ring

/-- separation by traces: if `tr ρ(u) ≠ tr ρ(v)` then `u` is conjugate to neither `v` nor `v⁻¹` modulo `⟨⟨H_k⟩⟩` -/
theorem sep_of_trace (k : ℕ) (l p t : K) (hl : l ≠ 0) (hk : l ^ (2 * k + 1) = 1) (hp : p * (1 - l) = t)
    (ht : t ^ 2 = t + 1) (u v : F2)
    (htr : ((rho l p t hl u : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K).trace ≠
      ((rho l p t hl v : SpecialLinearGroup (Fin 2) K) : Matrix (Fin 2) (Fin 2) K).trace) (g : F2) :
    g * u * g⁻¹ * v⁻¹ ∉ Subgroup.normalClosure {hub k} ∧
      g * u * g⁻¹ * v ∉ Subgroup.normalClosure {hub k} := by
  have hle : Subgroup.normalClosure {hub k} ≤ (rho l p t hl).ker := by
    apply Subgroup.normalClosure_le_normal
    intro x hx
    rw [Set.mem_singleton_iff] at hx
    subst hx
    exact rho_hub k l p t hl hk hp ht
  constructor
  · intro h
    have h1 := hle h
    rw [MonoidHom.mem_ker, map_mul, map_inv, mul_inv_eq_one] at h1
    apply htr
    rw [← h1, map_mul, map_mul, map_inv, trace_conj]
  · intro h
    have h1 := hle h
    rw [MonoidHom.mem_ker, map_mul, mul_eq_one_iff_eq_inv] at h1
    apply htr
    rw [← trace_inv (rho l p t hl v), ← h1, map_mul, map_mul, map_inv, trace_conj]

end Alg

section Cplx

/-- `θ_k = 2π/(2k+1)` -/
noncomputable def thk (k : ℕ) : ℝ := 2 * Real.pi / (2 * k + 1)
/-- `l = exp(2πi/(2k+1))` -/
noncomputable def lC (k : ℕ) : ℂ := Complex.exp (↑(thk k) * Complex.I)
/-- `p = φ/(1-l)` -/
noncomputable def pC (k : ℕ) : ℂ := (Real.goldenRatio : ℂ) / (1 - lC k)

theorem thk_pos (k : ℕ) : 0 < thk k := by unfold thk; positivity

theorem thk_lt (k : ℕ) (hk : 1 ≤ k) : thk k < 2 * Real.pi := by
  unfold thk
  rw [div_lt_iff₀ (by positivity)]
  have : (1 : ℝ) ≤ k := by exact_mod_cast hk
  nlinarith [Real.pi_pos]

theorem lC_ne_zero (k : ℕ) : lC k ≠ 0 := Complex.exp_ne_zero _

theorem lC_pow (k : ℕ) : lC k ^ (2 * k + 1) = 1 := by
  unfold lC
  rw [← Complex.exp_natCast_mul]
  have h : ((2 * k + 1 : ℕ) : ℂ) * (↑(thk k) * Complex.I) = 2 * Real.pi * Complex.I := by
    unfold thk
    push_cast
    have h0 : (2 * (k : ℂ) + 1) ≠ 0 := by
      have : (2 * (k : ℂ) + 1) = ((2 * k + 1 : ℕ) : ℂ) := by push_cast; ring
      rw [this]; exact Nat.cast_ne_zero.mpr (by omega)
    field_simp
  rw [h, Complex.exp_two_pi_mul_I]

theorem lC_w (k : ℕ) : lC k + (lC k)⁻¹ = ((2 * Real.cos (thk k) : ℝ) : ℂ) := by
  unfold lC
  rw [← Complex.exp_neg, ← neg_mul, Complex.exp_mul_I, Complex.exp_mul_I, Complex.cos_neg,
    Complex.sin_neg]
  push_cast
  ring

theorem lC_ne_one (k : ℕ) (hk : 1 ≤ k) : lC k ≠ 1 := by
  intro h
  have hw := lC_w k
  rw [h, inv_one] at hw
  have h2 : ((2 * Real.cos (thk k) : ℝ) : ℂ) = ((2 : ℝ) : ℂ) := by rw [← hw]; norm_num
  have h3 : 2 * Real.cos (thk k) = 2 := Complex.ofReal_injective h2
  have hc : Real.cos (thk k) = 1 := by linarith
  rw [Real.cos_eq_one_iff_of_lt_of_lt (by linarith [thk_pos k, Real.pi_pos]) (thk_lt k hk)] at hc
  exact (thk_pos k).ne' hc

/-- the real inequality `φ²(w+1)² ≠ w²` for `w = 2cos(2π/(2k+1))`, `k ≥ 1` -/
theorem real_ne (k : ℕ) (hk : 1 ≤ k) :
    (Real.goldenRatio * (2 * Real.cos (thk k) + 1)) ^ 2 ≠ (2 * Real.cos (thk k)) ^ 2 := by
  rcases Nat.lt_or_ge k 2 with h | h
  · have hk1 : k = 1 := by omega
    subst hk1
    have e : thk 1 = Real.pi - Real.pi / 3 := by unfold thk; push_cast; ring
    rw [e, Real.cos_pi_sub, Real.cos_pi_div_three]
    norm_num
  · have hpos : 0 < Real.cos (thk k) := by
      apply Real.cos_pos_of_mem_Ioo
      constructor
      · linarith [thk_pos k, Real.pi_pos]
      · unfold thk
        rw [div_lt_iff₀ (by positivity)]
        have : (2 : ℝ) ≤ k := by exact_mod_cast h
        nlinarith [Real.pi_pos]
    have hφ := Real.one_lt_goldenRatio
    have h1 : 0 < Real.goldenRatio * (2 * Real.cos (thk k) + 1) - 2 * Real.cos (thk k) := by nlinarith
    have h2 : 0 < Real.goldenRatio * (2 * Real.cos (thk k) + 1) + 2 * Real.cos (thk k) := by nlinarith
    intro heq
    nlinarith [mul_pos h1 h2]

theorem trace_ne (k : ℕ) (hk : 1 ≤ k) (a : ℂ) (ha : a = -((lC k + (lC k)⁻¹) ^ 2 - 2)) :
    -(((Real.goldenRatio : ℂ) * (lC k + (lC k)⁻¹ + 1)) ^ 2 - 2) ≠ a := by
  rw [ha, lC_w]
  intro h
  apply real_ne k hk
  have h3 : (((Real.goldenRatio * (2 * Real.cos (thk k) + 1)) ^ 2 : ℝ) : ℂ) =
      (((2 * Real.cos (thk k)) ^ 2 : ℝ) : ℂ) := by
    push_cast
    push_cast at h
    linear_combination -h
  exact_mod_cast h3

/-- **Lemma H (hub separation), every `k ≥ 1`.**  In `G_k = ⟨x, y ∣ x^{k+1} y x^{-k} y^{-4}⟩` the family partner
`s = x y⁻¹ x y⁻⁶` is conjugate to none of `t₁^{±1}, t₂^{±1}, t₃^{±1}`, where `t₁ = x^k y⁻¹ x^{1-k} y⁻¹`,
`t₂ = x^{k+2} y⁻¹ x^{-k-1} y⁻¹`, `t₃ = x² y⁻⁵`. -/
theorem hub_sep (k : ℕ) (hk : 1 ≤ k) (g : F2) :
    (g * sW * g⁻¹ * (t1 k)⁻¹ ∉ Subgroup.normalClosure {hub k} ∧
      g * sW * g⁻¹ * t1 k ∉ Subgroup.normalClosure {hub k}) ∧
    (g * sW * g⁻¹ * (t2 k)⁻¹ ∉ Subgroup.normalClosure {hub k} ∧
      g * sW * g⁻¹ * t2 k ∉ Subgroup.normalClosure {hub k}) ∧
    (g * sW * g⁻¹ * t3⁻¹ ∉ Subgroup.normalClosure {hub k} ∧
      g * sW * g⁻¹ * t3 ∉ Subgroup.normalClosure {hub k}) := by
  have hl := lC_ne_zero k
  have hkp := lC_pow k
  have hp : pC k * (1 - lC k) = (Real.goldenRatio : ℂ) :=
    div_mul_cancel₀ _ (sub_ne_zero.mpr (lC_ne_one k hk).symm)
  have ht : (Real.goldenRatio : ℂ) ^ 2 = Real.goldenRatio + 1 := by
    exact_mod_cast Real.goldenRatio_sq
  have hs := tr_s (lC k) (pC k) _ hl hp ht
  refine ⟨sep_of_trace k _ _ _ hl hkp hp ht _ _ ?_ g, sep_of_trace k _ _ _ hl hkp hp ht _ _ ?_ g,
    sep_of_trace k _ _ _ hl hkp hp ht _ _ ?_ g⟩
  · rw [hs]; exact trace_ne k hk _ (tr_t1 k hk _ _ _ hl hkp hp)
  · rw [hs]; exact trace_ne k hk _ (tr_t2 k _ _ _ hl hkp hp)
  · rw [hs]; exact trace_ne k hk _ (tr_t3 _ _ _ hl ht)

/-- **Lemma H**, stated as non-conjugacy in the one-relator group `G_k = F₂ ⧸ ⟨⟨H_k⟩⟩`:
for `t ∈ {t₁, t₂, t₃}`, the class of `s` is conjugate to neither the class of `t` nor that of `t⁻¹`. -/
theorem hub_not_conj (k : ℕ) (hk : 1 ≤ k) (t : F2) (ht : t = t1 k ∨ t = t2 k ∨ t = t3) :
    ¬ IsConj (QuotientGroup.mk sW : F2 ⧸ Subgroup.normalClosure ({hub k} : Set F2))
        (QuotientGroup.mk t) ∧
    ¬ IsConj (QuotientGroup.mk sW : F2 ⧸ Subgroup.normalClosure ({hub k} : Set F2))
        (QuotientGroup.mk t⁻¹) := by
  have key : ∀ g : F2, g * sW * g⁻¹ * t⁻¹ ∉ Subgroup.normalClosure {hub k} ∧
      g * sW * g⁻¹ * t ∉ Subgroup.normalClosure {hub k} := by
    intro g
    rcases ht with rfl | rfl | rfl
    · exact (hub_sep k hk g).1
    · exact (hub_sep k hk g).2.1
    · exact (hub_sep k hk g).2.2
  constructor
  · intro hc
    rw [isConj_iff] at hc
    obtain ⟨c, hc⟩ := hc
    obtain ⟨g, rfl⟩ := QuotientGroup.mk_surjective c
    apply (key g).1
    rw [← QuotientGroup.eq_one_iff]
    simp only [QuotientGroup.mk_mul, QuotientGroup.mk_inv] at hc ⊢
    rw [hc, mul_inv_cancel]
  · intro hc
    rw [isConj_iff] at hc
    obtain ⟨c, hc⟩ := hc
    obtain ⟨g, rfl⟩ := QuotientGroup.mk_surjective c
    apply (key g).2
    rw [← QuotientGroup.eq_one_iff]
    simp only [QuotientGroup.mk_mul, QuotientGroup.mk_inv] at hc ⊢
    rw [hc, inv_mul_cancel]

end Cplx

#print axioms rho_hub
#print axioms sep_of_trace
#print axioms hub_sep
#print axioms hub_not_conj

end ACResearch.Round35.FamilyHub
