import Mathlib

/-!
# Round 43 (`kfree`): the `W = I` criterion of the SU(3) K-free certificates, in Lean

Round 42 (`research/round-42-kfree.md` §1.1) certifies `W(A, C, Y) = I` through 8 real equations
(`Re`/`Im` of `P₀₁, P₀₂, P₁₂` with `P = (W − W*)/2`, and `Im(W₀₀ − W₁₁)`, `Im(W₁₁ − W₂₂)`) together with
`Re tr W > 5/2`, and proves on paper that these force `W = I` for `W ∈ SU(3)`. Every SU(3) point and grid
certificate (Round 42, and the Round 43 replay) rests on this step. Here it is in Lean:

* `W_eq_one_of_skew_scalar`: if `W* W = 1`, `det W = 1`, `W − W* = γ • 1` with `Re γ = 0`, and `Re tr W > 5/2`,
  then `W = 1`;
* `W_eq_one_of_F`: the same from exactly the 8 real equations of the certificates.

Proof (no spectral theory): `W* = W − γ` and `W* W = 1` give `W² = γ W + 1`; Cayley–Hamilton for `3 × 3`
(`cayley_hamilton_three`, checked entrywise) then gives `a • W + b • 1 = 0` with `b = γ − tr W − 1`. If `a = 0`
then `tr W = γ − 1` has real part `−1`, impossible. Otherwise `W = ω • 1`, `ω³ = det W = 1` and `Re ω > 5/6`,
so `ω = 1` (`eq_one_of_cube`).
No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round43.KFreeWI

open Matrix

/-- the second elementary symmetric function of a `3 × 3` matrix (sum of principal `2 × 2` minors) -/
def e2 (W : Matrix (Fin 3) (Fin 3) ℂ) : ℂ :=
  W 0 0 * W 1 1 - W 0 1 * W 1 0 + W 0 0 * W 2 2 - W 0 2 * W 2 0 + W 1 1 * W 2 2 - W 1 2 * W 2 1

/-- Cayley–Hamilton for `3 × 3` matrices, checked entrywise. -/
theorem cayley_hamilton_three (W : Matrix (Fin 3) (Fin 3) ℂ) :
    W * W * W - W.trace • (W * W) + e2 W • W - W.det • (1 : Matrix (Fin 3) (Fin 3) ℂ) = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_three, Matrix.det_fin_three, Matrix.trace_fin_three, e2] <;> ring

/-- A cube root of unity with real part `> 1/2` is `1`. -/
theorem eq_one_of_cube (ω : ℂ) (h3 : ω ^ 3 = 1) (hre : 1 / 2 < ω.re) : ω = 1 := by
  have hr : (ω ^ 3).re = 1 := by rw [h3]; simp
  have hi : (ω ^ 3).im = 0 := by rw [h3]; simp
  have e3 : ω ^ 3 = ω * ω * ω := by ring
  rw [e3] at hr hi
  simp only [Complex.mul_re, Complex.mul_im] at hr hi
  set x := ω.re
  set y := ω.im
  have hy : y = 0 := by
    have : y * (3 * x ^ 2 - y ^ 2) = 0 := by linarith
    rcases mul_eq_zero.1 this with h | h
    · exact h
    · exfalso
      have hy2 : y ^ 2 = 3 * x ^ 2 := by linarith
      have : x ^ 3 = -1 / 8 := by nlinarith
      nlinarith [pow_pos (show (0 : ℝ) < x by linarith) 3]
  have hx : x = 1 := by
    rw [hy] at hr
    have h1 : (x - 1) * (x ^ 2 + x + 1) = 0 := by nlinarith
    rcases mul_eq_zero.1 h1 with h | h
    · linarith
    · nlinarith [sq_nonneg (x + 1 / 2)]
  exact Complex.ext (by simpa using hx) (by simpa using hy)

/-- **The `W = I` criterion.** -/
theorem W_eq_one_of_skew_scalar (W : Matrix (Fin 3) (Fin 3) ℂ) (hU : star W * W = 1)
    (hdet : W.det = 1) (γ : ℂ) (hγ : γ.re = 0) (hF : W - star W = γ • (1 : Matrix (Fin 3) (Fin 3) ℂ))
    (htr : 5 / 2 < W.trace.re) : W = 1 := by
  have hstar : star W = W - γ • (1 : Matrix (Fin 3) (Fin 3) ℂ) := by
    rw [← hF]; abel
  -- W² = γ W + 1
  have hsq : W * W = γ • W + 1 := by
    have h := hU
    rw [hstar, sub_mul, smul_mul_assoc, one_mul] at h
    rw [← h]; abel
  -- W³ = (γ² + 1) W + γ
  have hcube : W * W * W = (γ ^ 2 + 1) • W + γ • (1 : Matrix (Fin 3) (Fin 3) ℂ) := by
    rw [hsq, add_mul, smul_mul_assoc, hsq, one_mul, smul_add, add_smul, one_smul, smul_smul]
    rw [sq]
    abel
  have hCH := cayley_hamilton_three W
  rw [hcube, hsq, hdet] at hCH
  set e1 := W.trace
  set a : ℂ := γ ^ 2 + 1 - e1 * γ + e2 W
  set b : ℂ := γ - e1 - 1
  have hab : a • W + b • (1 : Matrix (Fin 3) (Fin 3) ℂ) = 0 := by
    rw [← hCH]
    simp only [a, b, smul_add, sub_smul, add_smul, smul_smul, one_smul]
    abel
  by_cases ha : a = 0
  · exfalso
    rw [ha, zero_smul, zero_add] at hab
    have hb : b = 0 := by
      have := congrFun (congrFun hab 0) 0
      simpa using this
    have he1 : e1 = γ - 1 := by
      have : γ - e1 - 1 = 0 := hb
      linear_combination -this
    have : e1.re = -1 := by rw [he1]; simp [hγ]
    linarith
  · -- W is scalar
    set ω : ℂ := -b / a
    have hW : W = ω • (1 : Matrix (Fin 3) (Fin 3) ℂ) := by
      have h1 : a • W = -(b • (1 : Matrix (Fin 3) (Fin 3) ℂ)) := eq_neg_of_add_eq_zero_left hab
      have h2 : W = a⁻¹ • (a • W) := by rw [smul_smul, inv_mul_cancel₀ ha, one_smul]
      rw [h2, h1, smul_neg, smul_smul, ← neg_smul]
      congr 1
      simp only [ω]
      field_simp
    have hω3 : ω ^ 3 = 1 := by
      have := hdet
      rw [hW, Matrix.det_smul, Matrix.det_one, mul_one] at this
      simpa using this
    have hωre : 1 / 2 < ω.re := by
      have : (W.trace).re = 3 * ω.re := by
        rw [hW, Matrix.trace_smul, Matrix.trace_one]
        simp
        ring
      linarith
    rw [hW, eq_one_of_cube ω hω3 hωre, one_smul]

/-- **The `W = I` criterion from the 8 real equations of the certificates**: if `W ∈ SU(3)`,
`P = W − W*` has `Re`/`Im` of `P₀₁, P₀₂, P₁₂` equal to `0`, `Im W₀₀ = Im W₁₁ = Im W₂₂`, and `Re tr W > 5/2`, then
`W = 1`. (The certificates use `P/2`; the factor does not matter.) -/
theorem W_eq_one_of_F (W : Matrix (Fin 3) (Fin 3) ℂ) (hU : star W * W = 1) (hdet : W.det = 1)
    (h01 : (W - star W) 0 1 = 0) (h02 : (W - star W) 0 2 = 0) (h12 : (W - star W) 1 2 = 0)
    (hd1 : (W 0 0).im = (W 1 1).im) (hd2 : (W 1 1).im = (W 2 2).im)
    (htr : 5 / 2 < W.trace.re) : W = 1 := by
  set γ : ℂ := W 0 0 - star (W 0 0)
  have hγ : γ.re = 0 := by simp [γ]
  have hskew : ∀ i j, (W - star W) i j = -star ((W - star W) j i) := by
    intro i j
    simp [Matrix.sub_apply, Matrix.star_apply]
  have hdiag : ∀ k, W k k - star (W k k) = γ := by
    intro k
    have e : ∀ z : ℂ, z - star z = ((2 * z.im : ℝ) : ℂ) * Complex.I := by
      intro z
      apply Complex.ext <;> simp [Complex.conj_re, Complex.conj_im]
      ring
    fin_cases k
    · rfl
    · simp only [γ]; rw [e, e, hd1]; rfl
    · simp only [γ]; rw [e, e, hd1, hd2]; rfl
  have hF : W - star W = γ • (1 : Matrix (Fin 3) (Fin 3) ℂ) := by
    ext i j
    fin_cases i <;> fin_cases j
    · simpa [Matrix.sub_apply, Matrix.star_apply] using hdiag 0
    · simpa using h01
    · simpa using h02
    · have h := hskew 1 0; rw [h01] at h; simpa using h
    · simpa [Matrix.sub_apply, Matrix.star_apply] using hdiag 1
    · simpa using h12
    · have h := hskew 2 0; rw [h02] at h; simpa using h
    · have h := hskew 2 1; rw [h12] at h; simpa using h
    · simpa [Matrix.sub_apply, Matrix.star_apply] using hdiag 2
  exact W_eq_one_of_skew_scalar W hU hdet γ hγ hF htr

end ACResearch.Round43.KFreeWI

#print axioms ACResearch.Round43.KFreeWI.cayley_hamilton_three
#print axioms ACResearch.Round43.KFreeWI.eq_one_of_cube
#print axioms ACResearch.Round43.KFreeWI.W_eq_one_of_skew_scalar
#print axioms ACResearch.Round43.KFreeWI.W_eq_one_of_F
