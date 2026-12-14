import Mathlib

/-!
# Round 36, track `peak`: stabilisers of relators of balanced presentations of the trivial group

`research/round-36-peak.md` §2.  Let `W` be a relator of a balanced presentation `(r, s)` of the trivial group.
Its abelianisation `v = ab(W)` is a primitive vector (a row of a unimodular matrix).  If `τ ∈ Aut F₂` satisfies
`τ(W) ~ W^{±1}`, then `μ(τ) v = ±v`.  The lemmas below show, for an integer 2 × 2 matrix `M` with `det M = ±1` and an
eigenvector `v ≠ 0` with eigenvalue `ε = ±1`:

* `det M = -1` ⟹ `M` is a reflection: trace 0 and `M * M = 1` (`refl_of_det_neg`);
* `det M = 1` ⟹ `(M - ε)² = 0` (`unipotent_of_det_one`), and if moreover `M` has finite order then `M = ε • 1`
  (`eq_smul_of_finite_order`);
* two reflections with the same eigenvector whose product has finite order agree up to sign
  (`refl_unique_of_finite`).

Consequence (`research/round-36-peak.md`, Lemma S): if `μ(Stab W)` is finite then `μ(Stab W) ⊆ {±1, ±ρ}` for a single
reflection `ρ`.  So the vertex condition `F μ(Stab W) F⁻¹ ⊆ D` (frame rigidity) is automatic when `W` has no
reflection symmetry (because `-1 ∈ D`), and otherwise it is the single condition `F ρ F⁻¹ ∈ D`.

Matrices are written by their entries `a b c d` (`M = !![a, b; c, d]`), eigenvectors by `p q`.
No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round36.PeakStab

/-- An eigenvector equation forces `det (M - ε) = 0`. -/
lemma det_sub_eq_zero {a b c d p q ε : ℤ} (hv : p ≠ 0 ∨ q ≠ 0)
    (h1 : a * p + b * q = ε * p) (h2 : c * p + d * q = ε * q) :
    (a - ε) * (d - ε) - b * c = 0 := by
  have hp : ((a - ε) * (d - ε) - b * c) * p = 0 := by linear_combination (d - ε) * h1 - b * h2
  have hq : ((a - ε) * (d - ε) - b * c) * q = 0 := by linear_combination (a - ε) * h2 - c * h1
  rcases hv with hv | hv
  · exact (mul_eq_zero.mp hp).resolve_right hv
  · exact (mul_eq_zero.mp hq).resolve_right hv

/-- **Determinant `-1`.** An integer matrix of determinant `-1` with an eigenvector of eigenvalue `±1` is a
reflection: its trace is `0` and its square is the identity (entrywise). -/
theorem refl_of_det_neg {a b c d p q ε : ℤ} (hε : ε = 1 ∨ ε = -1) (hdet : a * d - b * c = -1)
    (hv : p ≠ 0 ∨ q ≠ 0) (h1 : a * p + b * q = ε * p) (h2 : c * p + d * q = ε * q) :
    a + d = 0 ∧ a * a + b * c = 1 ∧ a * b + b * d = 0 ∧ c * a + d * c = 0 ∧ c * b + d * d = 1 := by
  have h := det_sub_eq_zero hv h1 h2
  have hε2 : ε * ε = 1 := by rcases hε with rfl | rfl <;> norm_num
  have ht : ε * (a + d) = 0 := by linear_combination -h + hdet + hε2
  have hε0 : ε ≠ 0 := by rcases hε with rfl | rfl <;> norm_num
  have htr : a + d = 0 := (mul_eq_zero.mp ht).resolve_left hε0
  have hd : d = -a := by linarith
  subst hd
  refine ⟨by ring, by linarith, by ring, by ring, by linarith⟩

/-- **Determinant `1`.** An integer matrix of determinant `1` with an eigenvector of eigenvalue `ε = ±1` has trace
`2ε`, and `N = M - ε` satisfies `N² = 0` (entrywise). -/
theorem unipotent_of_det_one {a b c d p q ε : ℤ} (hε : ε = 1 ∨ ε = -1) (hdet : a * d - b * c = 1)
    (hv : p ≠ 0 ∨ q ≠ 0) (h1 : a * p + b * q = ε * p) (h2 : c * p + d * q = ε * q) :
    a + d = 2 * ε ∧
    (a - ε) * (a - ε) + b * c = 0 ∧ (a - ε) * b + b * (d - ε) = 0 ∧
    c * (a - ε) + (d - ε) * c = 0 ∧ c * b + (d - ε) * (d - ε) = 0 := by
  have h := det_sub_eq_zero hv h1 h2
  have hε2 : ε * ε = 1 := by rcases hε with rfl | rfl <;> norm_num
  have ht : ε * (a + d) = 2 := by linear_combination -h + hdet + hε2
  have htr : a + d = 2 * ε := by
    have : ε * ε * (a + d) = 2 * ε := by rw [mul_assoc, ht]; ring
    rw [hε2, one_mul] at this; exact this
  have hd : d = 2 * ε - a := by linarith
  subst hd
  refine ⟨by ring, ?_, by ring, by ring, ?_⟩
  · linear_combination -hdet + hε2
  · linear_combination -hdet + hε2

/-- Powers of a unipotent element: if `K * K = 0` then `(1 + K) ^ n = 1 + n * K`. -/
lemma one_add_pow_of_mul_self_eq_zero {R : Type*} [Ring R] (K : R) (hK : K * K = 0) (n : ℕ) :
    (1 + K) ^ n = 1 + (n : R) * K := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, ih]
    have hc : (n : R) * K * K = 0 := by rw [mul_assoc, hK, mul_zero]
    calc (1 + (n : R) * K) * (1 + K) = 1 + K + (n : R) * K + (n : R) * K * K := by noncomm_ring
      _ = 1 + ((n + 1 : ℕ) : R) * K := by rw [hc]; push_cast; noncomm_ring

/-- Entries of `A - e • 1` for a 2 × 2 integer matrix. -/
lemma sub_smul_one_eq (A : Matrix (Fin 2) (Fin 2) ℤ) (e : ℤ) :
    A - e • (1 : Matrix (Fin 2) (Fin 2) ℤ) = !![A 0 0 - e, A 0 1; A 1 0, A 1 1 - e] := by
  ext i j; fin_cases i <;> fin_cases j <;> rw [Matrix.sub_apply, Matrix.smul_apply] <;> simp

/-- **Finite order.** A 2 × 2 integer matrix `M` with `(M - ε)² = 0` (`ε = ±1`) and `M ^ n = 1` for some `n ≥ 1`
is `ε • 1`.  (A parabolic element has infinite order.) -/
theorem eq_smul_of_finite_order (M : Matrix (Fin 2) (Fin 2) ℤ) {ε : ℤ} (hε : ε = 1 ∨ ε = -1)
    (hN : (M - ε • (1 : Matrix (Fin 2) (Fin 2) ℤ)) * (M - ε • 1) = 0)
    {n : ℕ} (hn : 0 < n) (hpow : M ^ n = 1) : M = ε • 1 := by
  -- write ε M = 1 + K with K = ε M - 1, so K² = (ε(M - ε))² = 0
  set K : Matrix (Fin 2) (Fin 2) ℤ := ε • M - 1 with hKdef
  have hε2 : ε * ε = 1 := by rcases hε with rfl | rfl <;> norm_num
  have hKN : K = ε • (M - ε • 1) := by
    rw [hKdef, smul_sub, smul_smul, hε2, one_smul]
  have hK : K * K = 0 := by
    rw [hKN, Matrix.smul_mul, Matrix.mul_smul, hN, smul_zero, smul_zero]
  have hεM : ε • M = 1 + K := by rw [hKdef]; abel
  -- (ε M)^n = ε^n • 1
  have hpow' : (1 + K) ^ n = ε ^ n • (1 : Matrix (Fin 2) (Fin 2) ℤ) := by
    rw [← hεM, smul_pow, hpow]
  rw [one_add_pow_of_mul_self_eq_zero K hK n, ← nsmul_eq_mul] at hpow'
  -- entrywise: n K = (ε^n - 1) • 1 off the diagonal gives K 0 1 = K 1 0 = 0; then K² = 0 gives K = 0
  have e01 : (n : ℤ) * K 0 1 = 0 := by
    have := congrArg (fun A => A 0 1) hpow'
    simp only [Matrix.add_apply, Matrix.smul_apply] at this
    simpa using this
  have e10 : (n : ℤ) * K 1 0 = 0 := by
    have := congrArg (fun A => A 1 0) hpow'
    simp only [Matrix.add_apply, Matrix.smul_apply] at this
    simpa using this
  have hn0 : (n : ℤ) ≠ 0 := by exact_mod_cast hn.ne'
  have k01 : K 0 1 = 0 := (mul_eq_zero.mp e01).resolve_left hn0
  have k10 : K 1 0 = 0 := (mul_eq_zero.mp e10).resolve_left hn0
  have kk00 : K 0 0 * K 0 0 = 0 := by
    have := congrArg (fun A => A 0 0) hK
    simpa [Matrix.mul_apply, Fin.sum_univ_two, k01, k10] using this
  have kk11 : K 1 1 * K 1 1 = 0 := by
    have := congrArg (fun A => A 1 1) hK
    simpa [Matrix.mul_apply, Fin.sum_univ_two, k01, k10] using this
  have k00 : K 0 0 = 0 := mul_self_eq_zero.mp kk00
  have k11 : K 1 1 = 0 := mul_self_eq_zero.mp kk11
  have hK0 : K = 0 := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [k00, k01, k10, k11]
  have h1 : ε • M = 1 := by rw [hεM, hK0, add_zero]
  calc M = (ε * ε) • M := by rw [hε2, one_smul]
    _ = ε • (ε • M) := by rw [smul_smul]
    _ = ε • 1 := by rw [h1]

/-- **Uniqueness of the reflection.** Let `M`, `M'` be integer matrices of determinant `-1` with a common eigenvector
`v ≠ 0` (eigenvalues `ε, ε' = ±1`), and suppose `M * M'` has finite order.  Then `M' = M` or `M' = -M`.
Hence a finite group of matrices fixing the line `ℚ v` contains at most one reflection up to sign. -/
theorem refl_unique_of_finite (M M' : Matrix (Fin 2) (Fin 2) ℤ) (v : Fin 2 → ℤ) (hv : v ≠ 0) {ε ε' : ℤ}
    (hε : ε = 1 ∨ ε = -1) (hε' : ε' = 1 ∨ ε' = -1) (hdet : M.det = -1) (hdet' : M'.det = -1)
    (hMv : M.mulVec v = ε • v) (hM'v : M'.mulVec v = ε' • v) {n : ℕ} (hn : 0 < n) (hpow : (M * M') ^ n = 1) :
    M' = M ∨ M' = -M := by
  have hv' : v 0 ≠ 0 ∨ v 1 ≠ 0 := by
    by_contra h; push Not at h; apply hv; ext i; fin_cases i <;> simp [h.1, h.2]
  have hMv0 := congrFun hMv 0; have hMv1 := congrFun hMv 1
  have hM'v0 := congrFun hM'v 0; have hM'v1 := congrFun hM'v 1
  simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] at hMv0 hMv1 hM'v0 hM'v1
  rw [Matrix.det_fin_two] at hdet hdet'
  -- M is a reflection: M * M = 1
  obtain ⟨_, r1, r2, r3, r4⟩ := refl_of_det_neg hε hdet hv' hMv0 hMv1
  have hMM : M * M = 1 := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> linarith
  -- P = M * M' has determinant 1 and eigenvalue ε ε'
  set P := M * M' with hP
  have hεε : ε * ε' = 1 ∨ ε * ε' = -1 := by
    rcases hε with rfl | rfl <;> rcases hε' with rfl | rfl <;> norm_num
  have hPdet : P 0 0 * P 1 1 - P 0 1 * P 1 0 = 1 := by
    have := Matrix.det_mul M M'
    rw [Matrix.det_fin_two, Matrix.det_fin_two, Matrix.det_fin_two] at this
    rw [this]; nlinarith [hdet, hdet']
  have hPv : P.mulVec v = (ε * ε') • v := by
    rw [hP, ← Matrix.mulVec_mulVec, hM'v, Matrix.mulVec_smul, hMv, smul_smul, mul_comm]
  have hPv0 := congrFun hPv 0; have hPv1 := congrFun hPv 1
  simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] at hPv0 hPv1
  obtain ⟨_, u1, u2, u3, u4⟩ := unipotent_of_det_one hεε hPdet hv' hPv0 hPv1
  have hN : (P - (ε * ε') • (1 : Matrix (Fin 2) (Fin 2) ℤ)) * (P - (ε * ε') • 1) = 0 := by
    rw [sub_smul_one_eq, Matrix.mul_fin_two]
    ext i j; fin_cases i <;> fin_cases j <;> simp
    · linear_combination u1
    · linear_combination u2
    · linear_combination u3
    · linear_combination u4
  have hPe := eq_smul_of_finite_order P hεε hN hn hpow
  -- M' = M * (M * M') = (ε ε') • M
  have hM' : M' = (ε * ε') • M := by
    calc M' = (M * M) * M' := by rw [hMM, one_mul]
      _ = M * P := by rw [hP, Matrix.mul_assoc]
      _ = M * ((ε * ε') • 1) := by rw [hPe]
      _ = (ε * ε') • M := by rw [Matrix.mul_smul, Matrix.mul_one]
  rcases hεε with h | h
  · left; rw [hM', h, one_smul]
  · right; rw [hM', h, neg_one_smul]

end ACResearch.Round36.PeakStab

#print axioms ACResearch.Round36.PeakStab.refl_of_det_neg
#print axioms ACResearch.Round36.PeakStab.unipotent_of_det_one
#print axioms ACResearch.Round36.PeakStab.eq_smul_of_finite_order
#print axioms ACResearch.Round36.PeakStab.refl_unique_of_finite
