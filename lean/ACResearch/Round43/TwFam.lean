/-
Round 43, track `twfam` (research/round-43-twfam.md §1): **μ(Σ) = Γ = ⟨T_P, L₂, R_P⟩**, the arithmetic core.

Matrices are quadruples `⟨a, b, c, d⟩ = [[a, b], [c, d]]`; the columns `(a, c)`, `(b, d)` are the abelianizations of
`ψ(x)`, `ψ(y)` (so `μ(ψ)` acts on column vectors from the left).  `Γ` acts by left multiplication with
`T = [[1, P], [0, 1]]`, `L = [[1, 0], [2, 1]]`, `S = diag(1, -1) = R_P T_P` and their inverses (`Reach P M N`: `N` is
obtained from `M` by such left multiplications; `Reach P 1 N` means `N ∈ Γ`, see `gamma_moves`).

* `reduce`: every integer matrix can be moved by `Γ` (acting on the left) to one whose first column lies on an axis or in
  the fundamental region `F = {(m, n) : n ≠ 0, |n| ≤ |m|, 2|m| ≤ P|n|}` (Euclid with the moves `z ↦ z + kP` and
  `1/z ↦ 1/z + 2k` on slopes).
* `mu_sigma_sub_gamma` (**Theorem 1**, abstract form): let `EA`, `EB` be predicates on vectors that are invariant under
  the three moves (in the application: `EA v` iff the primitive element `γ_v` with abelianization `v` maps to a conjugate
  of `a = x̄` in `Ḡ = ℤ/P ∗ ℤ/2`, `EB v` iff it maps to a conjugate of `b = ȳ`; invariance is `Γ ⊆ μ(Σ)`), that fail
  on `F` (in the application: Christoffel words, research report §1.2), and that hold on the axes only at `(1, 0)`
  resp. `(0, ±1)`.  Then every matrix `M` with `det M = ±1`, `EA` on its first column and `EB` on its second column is
  in `Γ`.  With `EA`, `EB` as above, `μ(Σ) ⊆ Γ`, hence `μ(Σ) = Γ`.
* `gamma_moves`: the three moves are left multiplication by `T_P`, `L₂` and `R_P T_P` (the matrices of Round 42).

No sorry, no native_decide.
-/
import Mathlib.Tactic
import Mathlib.LinearAlgebra.Matrix.Notation

namespace ACResearch.Round43.TwFam

/-- An integer `2 × 2` matrix `[[a, b], [c, d]]`. -/
@[ext] structure Q where
  a : ℤ
  b : ℤ
  c : ℤ
  d : ℤ

/-- `N` is obtained from `M` by left multiplications with `T^{±1}`, `L^{±1}`, `S`. -/
inductive Reach (P : ℤ) : Q → Q → Prop
  | refl (M : Q) : Reach P M M
  | T {M N : Q} : Reach P M N → Reach P M ⟨N.a + P * N.c, N.b + P * N.d, N.c, N.d⟩
  | Ti {M N : Q} : Reach P M N → Reach P M ⟨N.a - P * N.c, N.b - P * N.d, N.c, N.d⟩
  | L {M N : Q} : Reach P M N → Reach P M ⟨N.a, N.b, N.c + 2 * N.a, N.d + 2 * N.b⟩
  | Li {M N : Q} : Reach P M N → Reach P M ⟨N.a, N.b, N.c - 2 * N.a, N.d - 2 * N.b⟩
  | S {M N : Q} : Reach P M N → Reach P M ⟨N.a, N.b, -N.c, -N.d⟩

/-- The fundamental region of `Γ` on primitive vectors (slopes `1 ≤ |m/n| ≤ P/2`). -/
def InF (P m n : ℤ) : Prop := n ≠ 0 ∧ |n| ≤ |m| ∧ 2 * |m| ≤ P * |n|

theorem reach_trans {P : ℤ} {A B C : Q} (h₁ : Reach P A B) (h₂ : Reach P B C) : Reach P A C := by
  induction h₂ with
  | refl => exact h₁
  | T _ ih => exact Reach.T ih
  | Ti _ ih => exact Reach.Ti ih
  | L _ ih => exact Reach.L ih
  | Li _ ih => exact Reach.Li ih
  | S _ ih => exact Reach.S ih

theorem reach_congr {P : ℤ} {M N N' : Q} (h : Reach P M N) (e : N = N') : Reach P M N' := e ▸ h

/-- `T^k` for every integer `k`. -/
theorem reach_Tpow (P : ℤ) (M : Q) (k : ℤ) :
    Reach P M ⟨M.a + k * P * M.c, M.b + k * P * M.d, M.c, M.d⟩ := by
  induction k using Int.induction_on with
  | zero => exact reach_congr (Reach.refl M) (by ext <;> simp)
  | succ i ih => exact reach_congr (Reach.T ih) (by ext <;> simp <;> ring)
  | pred i ih => exact reach_congr (Reach.Ti ih) (by ext <;> simp <;> ring)

/-- `L^k` for every integer `k`. -/
theorem reach_Lpow (P : ℤ) (M : Q) (k : ℤ) :
    Reach P M ⟨M.a, M.b, M.c + k * 2 * M.a, M.d + k * 2 * M.b⟩ := by
  induction k using Int.induction_on with
  | zero => exact reach_congr (Reach.refl M) (by ext <;> simp)
  | succ i ih => exact reach_congr (Reach.L ih) (by ext <;> simp <;> ring)
  | pred i ih => exact reach_congr (Reach.Li ih) (by ext <;> simp <;> ring)

/-- Division with a symmetric remainder: `2 |m - k q| ≤ |q|`. -/
theorem exists_small_rem (m q : ℤ) (hq : q ≠ 0) : ∃ k : ℤ, 2 * |m - k * q| ≤ |q| := by
  have h1 : m % q + q * (m / q) = m := Int.emod_add_mul_ediv m q
  have h0 : 0 ≤ m % q := Int.emod_nonneg m hq
  have hl : m % q < |q| := Int.emod_lt_abs m hq
  by_cases h2 : 2 * (m % q) ≤ |q|
  · refine ⟨m / q, ?_⟩
    have e : m - m / q * q = m % q := by linarith [h1, mul_comm q (m / q)]
    rw [e, abs_of_nonneg h0]; exact h2
  · push Not at h2
    rcases lt_or_gt_of_ne hq with hneg | hpos
    · refine ⟨m / q - 1, ?_⟩
      have e : m - (m / q - 1) * q = m % q + q := by linarith [h1, mul_comm q (m / q)]
      rw [e]
      rw [abs_of_neg hneg] at hl h2 ⊢
      rw [abs_of_neg (by linarith)]
      linarith
    · refine ⟨m / q + 1, ?_⟩
      have e : m - (m / q + 1) * q = m % q - q := by linarith [h1, mul_comm q (m / q)]
      rw [e]
      rw [abs_of_pos hpos] at hl h2 ⊢
      rw [abs_of_neg (by linarith)]
      linarith

/-- **Reduction.**  Every matrix is `Γ`-equivalent (left action) to one whose first column lies on an axis or in `F`. -/
theorem reduce (P : ℤ) (hP : 0 < P) :
    ∀ (n : ℕ) (M : Q), (|M.a| + |M.c|).toNat ≤ n →
      ∃ M₀ : Q, Reach P M₀ M ∧ (M₀.a = 0 ∨ M₀.c = 0 ∨ InF P M₀.a M₀.c) := by
  intro n
  induction n with
  | zero =>
    intro M hM
    refine ⟨M, Reach.refl M, Or.inl ?_⟩
    have h1 := abs_nonneg M.a
    have h2 := abs_nonneg M.c
    have : |M.a| + |M.c| ≤ 0 := by omega
    exact abs_eq_zero.mp (by linarith)
  | succ n ih =>
    intro M hM
    by_cases ha : M.a = 0
    · exact ⟨M, Reach.refl M, Or.inl ha⟩
    by_cases hc : M.c = 0
    · exact ⟨M, Reach.refl M, Or.inr (Or.inl hc)⟩
    have hca : 0 < |M.c| := abs_pos.mpr hc
    have haa : 0 < |M.a| := abs_pos.mpr ha
    by_cases h1 : P * |M.c| < 2 * |M.a|
    · -- `T^{-k}` shortens the first entry
      have hq : P * M.c ≠ 0 := mul_ne_zero (ne_of_gt hP) hc
      obtain ⟨k, hk⟩ := exists_small_rem M.a (P * M.c) hq
      rw [abs_mul, abs_of_pos hP] at hk
      set M' : Q := ⟨M.a - k * (P * M.c), M.b - k * (P * M.d), M.c, M.d⟩ with hM'
      have hr : Reach P M' M := reach_congr (reach_Tpow P M' k) (by ext <;> simp [M'] <;> ring)
      have hlt : |M'.a| + |M'.c| < |M.a| + |M.c| := by simp only [M']; linarith
      have hm : (|M'.a| + |M'.c|).toNat ≤ n := by
        have := abs_nonneg M'.a; have := abs_nonneg M'.c; omega
      obtain ⟨M₀, h0, hM0⟩ := ih M' hm
      exact ⟨M₀, reach_trans h0 hr, hM0⟩
    by_cases h2 : |M.a| < |M.c|
    · -- `L^{-k}` shortens the second entry of the first column
      have hq : 2 * M.a ≠ 0 := mul_ne_zero two_ne_zero ha
      obtain ⟨k, hk⟩ := exists_small_rem M.c (2 * M.a) hq
      rw [abs_mul, abs_two] at hk
      set M' : Q := ⟨M.a, M.b, M.c - k * (2 * M.a), M.d - k * (2 * M.b)⟩ with hM'
      have hr : Reach P M' M := reach_congr (reach_Lpow P M' k) (by ext <;> simp [M'] <;> ring)
      have hlt : |M'.a| + |M'.c| < |M.a| + |M.c| := by simp only [M']; linarith
      have hm : (|M'.a| + |M'.c|).toNat ≤ n := by
        have := abs_nonneg M'.a; have := abs_nonneg M'.c; omega
      obtain ⟨M₀, h0, hM0⟩ := ih M' hm
      exact ⟨M₀, reach_trans h0 hr, hM0⟩
    · push Not at h1 h2
      exact ⟨M, Reach.refl M, Or.inr (Or.inr ⟨hc, h2, h1⟩)⟩

/-- A predicate on vectors invariant under the column action of `T`, `L`, `S`. -/
structure GInv (P : ℤ) (E : ℤ → ℤ → Prop) : Prop where
  T : ∀ m n, E (m + P * n) n ↔ E m n
  L : ∀ m n, E m (n + 2 * m) ↔ E m n
  S : ∀ m n, E m (-n) ↔ E m n

theorem GInv.Ti {P : ℤ} {E : ℤ → ℤ → Prop} (h : GInv P E) (m n : ℤ) : E (m - P * n) n ↔ E m n := by
  have := h.T (m - P * n) n
  rw [sub_add_cancel] at this
  exact this.symm

theorem GInv.Li {P : ℤ} {E : ℤ → ℤ → Prop} (h : GInv P E) (m n : ℤ) : E m (n - 2 * m) ↔ E m n := by
  have := h.L m (n - 2 * m)
  rw [sub_add_cancel] at this
  exact this.symm

theorem GInv.Tpow {P : ℤ} {E : ℤ → ℤ → Prop} (h : GInv P E) (m n k : ℤ) : E (m + k * P * n) n ↔ E m n := by
  induction k using Int.induction_on with
  | zero => simp
  | succ i ih =>
    have e : m + (↑i + 1) * P * n = (m + ↑i * P * n) + P * n := by ring
    rw [e, h.T]; exact ih
  | pred i ih =>
    have e : m + (-↑i - 1) * P * n = (m + -↑i * P * n) - P * n := by ring
    rw [e, h.Ti]; exact ih

/-- Invariant predicates are constant along `Reach`, column by column. -/
theorem GInv.reach {P : ℤ} {E : ℤ → ℤ → Prop} (h : GInv P E) {M N : Q} (hr : Reach P M N) :
    (E M.a M.c ↔ E N.a N.c) ∧ (E M.b M.d ↔ E N.b N.d) := by
  induction hr with
  | refl => exact ⟨Iff.rfl, Iff.rfl⟩
  | T _ ih => exact ⟨ih.1.trans (h.T _ _).symm, ih.2.trans (h.T _ _).symm⟩
  | Ti _ ih => exact ⟨ih.1.trans (h.Ti _ _).symm, ih.2.trans (h.Ti _ _).symm⟩
  | L _ ih =>
    refine ⟨ih.1.trans ?_, ih.2.trans ?_⟩
    · simp only; rw [add_comm _ (2 * _)]; exact ⟨fun h' => by rw [add_comm]; exact (h.L _ _).mpr h',
        fun h' => (h.L _ _).mp (by rw [add_comm] at h'; exact h')⟩
    · simp only; rw [add_comm _ (2 * _)]; exact ⟨fun h' => by rw [add_comm]; exact (h.L _ _).mpr h',
        fun h' => (h.L _ _).mp (by rw [add_comm] at h'; exact h')⟩
  | Li _ ih => exact ⟨ih.1.trans (h.Li _ _).symm, ih.2.trans (h.Li _ _).symm⟩
  | S _ ih => exact ⟨ih.1.trans (h.S _ _).symm, ih.2.trans (h.S _ _).symm⟩

/-- The determinant changes at most by a sign along `Reach`. -/
theorem reach_det {P : ℤ} {M N : Q} (hr : Reach P M N) :
    N.a * N.d - N.b * N.c = M.a * M.d - M.b * M.c ∨ N.a * N.d - N.b * N.c = -(M.a * M.d - M.b * M.c) := by
  induction hr with
  | refl => exact Or.inl rfl
  | T _ ih => simp only; rcases ih with h | h <;> [left; right] <;> linear_combination h
  | Ti _ ih => simp only; rcases ih with h | h <;> [left; right] <;> linear_combination h
  | L _ ih => simp only; rcases ih with h | h <;> [left; right] <;> linear_combination h
  | Li _ ih => simp only; rcases ih with h | h <;> [left; right] <;> linear_combination h
  | S _ ih => simp only; rcases ih with h | h <;> [right; left] <;> linear_combination -h

/-- **Theorem 1 (abstract form): `μ(Σ) ⊆ Γ`.** -/
theorem mu_sigma_sub_gamma (P : ℤ) (hP : 3 ≤ P) (EA EB : ℤ → ℤ → Prop) (hA : GInv P EA) (hB : GInv P EB)
    (hFA : ∀ m n, InF P m n → ¬ EA m n) (hFB : ∀ m n, InF P m n → ¬ EB m n)
    (hA0 : ∀ m n, (m = 0 ∨ n = 0) → EA m n → m = 1 ∧ n = 0)
    (M : Q) (hdet : M.a * M.d - M.b * M.c = 1 ∨ M.a * M.d - M.b * M.c = -1)
    (hMA : EA M.a M.c) (hMB : EB M.b M.d) : Reach P ⟨1, 0, 0, 1⟩ M := by
  have hP0 : 0 < P := by linarith
  obtain ⟨M₀, hr, hM₀⟩ := reduce P hP0 _ M le_rfl
  have hA₀ : EA M₀.a M₀.c := ((hA.reach hr).1).mpr hMA
  have hB₀ : EB M₀.b M₀.d := ((hB.reach hr).2).mpr hMB
  have hax : M₀.a = 0 ∨ M₀.c = 0 := by
    rcases hM₀ with h | h | h
    · exact Or.inl h
    · exact Or.inr h
    · exact absurd hA₀ (hFA _ _ h)
  obtain ⟨h1, h0⟩ := hA0 _ _ hax hA₀
  have hd : M₀.d = 1 ∨ M₀.d = -1 := by
    have := reach_det hr
    rw [h1, h0] at this
    rcases hdet with h | h <;> rcases this with h' | h' <;> [left; right; right; left] <;> linarith
  -- the second column of `M₀` is `(b, ±1)`; `EB` forces `P ∣ b`
  have hPb : ∃ j : ℤ, M₀.b = j * P := by
    obtain ⟨k, hk⟩ := exists_small_rem M₀.b (P * M₀.d) (mul_ne_zero (by linarith) (by rcases hd with h | h <;> omega))
    have hd1 : |M₀.d| = 1 := by rcases hd with h | h <;> simp [h]
    rw [abs_mul, abs_of_pos hP0, hd1, mul_one] at hk
    by_cases hr0 : M₀.b - k * (P * M₀.d) = 0
    · refine ⟨k * M₀.d, ?_⟩; linarith
    · exfalso
      have hEB : EB (M₀.b - k * (P * M₀.d)) M₀.d := by
        have := hB.Tpow (M₀.b - k * (P * M₀.d)) M₀.d k
        have e : M₀.b - k * (P * M₀.d) + k * P * M₀.d = M₀.b := by ring
        rw [e] at this
        exact this.mp hB₀
      refine hFB _ _ ⟨by rcases hd with h | h <;> omega, ?_, by rw [hd1]; linarith⟩ hEB
      rw [hd1]; exact Int.one_le_abs hr0
  obtain ⟨j, hj⟩ := hPb
  have hI : Reach P ⟨1, 0, 0, 1⟩ M₀ := by
    rcases hd with hd | hd
    · exact reach_congr (reach_Tpow P ⟨1, 0, 0, 1⟩ j) (by ext <;> simp [h1, h0, hd, hj])
    · exact reach_congr (reach_trans (Reach.S (Reach.refl _)) (reach_Tpow P ⟨1, 0, 0, -1⟩ (-j)))
        (by ext <;> simp [h1, h0, hd, hj])
  exact reach_trans hI hr

/-- The moves are left multiplication by `T_P = [[1, P], [0, 1]]`, `L₂ = [[1, 0], [2, 1]]` and
`R_P T_P = diag(1, -1)` with `R_P = [[1, -P], [0, -1]]` (the matrices of Round 42). -/
theorem gamma_moves (P a b c d : ℤ) :
    !![1, P; 0, 1] * !![a, b; c, d] = !![a + P * c, b + P * d; c, d] ∧
    !![1, 0; 2, 1] * !![a, b; c, d] = !![a, b; c + 2 * a, d + 2 * b] ∧
    (!![1, -P; 0, -1] * !![1, P; 0, 1] : Matrix (Fin 2) (Fin 2) ℤ) * !![a, b; c, d] = !![a, b; -c, -d] := by
  refine ⟨?_, ?_, ?_⟩ <;> ext i j <;> fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> ring

end ACResearch.Round43.TwFam

#print axioms ACResearch.Round43.TwFam.reach_trans
#print axioms ACResearch.Round43.TwFam.reach_Tpow
#print axioms ACResearch.Round43.TwFam.reach_Lpow
#print axioms ACResearch.Round43.TwFam.exists_small_rem
#print axioms ACResearch.Round43.TwFam.reduce
#print axioms ACResearch.Round43.TwFam.GInv.Tpow
#print axioms ACResearch.Round43.TwFam.GInv.reach
#print axioms ACResearch.Round43.TwFam.reach_det
#print axioms ACResearch.Round43.TwFam.mu_sigma_sub_gamma
#print axioms ACResearch.Round43.TwFam.gamma_moves
