import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.Group.Int
import Mathlib.Tactic.Linarith

/-!
# Round 40, track exact: the arithmetic of Theorem 3 (research/round-40-exact.md §1.2)

* `cycle_lemma` — for an `n`-periodic integer sequence `x` (`n > 0`) there is a start `k < n` such that every partial sum
  `x k + … + x (k + j - 1)`, `j ≤ n`, is at most `max 0 (x 0 + … + x (n - 1))`.  This is the relabelling step of the
  brick-wall count (applied to `x_i = |c_i| - |a_{i+1}| + φ(i+1) - φ(i)`).
* `estar_collapse` — under P3 (`2 P₃ < |W|`) the seven-term excess `E*` equals `max (2m) (2P₄ + 2m - |W|)`.
* `estar_le_four_m` — under P3, with `P₄ ≤ P₃ + m`, that value is `≤ 4m - 1`.
* `estar_le_eold` — with `P₄ ≤ 4m` it is `≤ E = max (2m) (max (10m - |W|) (16m - 2|W|))`.

The diagrammatic part of Theorem 3 (Steps 1–5) is proved on paper only.  No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round40.ExactCaps

open Finset

/-- Partial sums over a periodic sequence wrap around. -/
lemma sum_range_period (n : ℕ) (x : ℕ → ℤ) (hper : ∀ i, x (i + n) = x i) (r : ℕ) :
    (∑ i ∈ range (n + r), x i) = (∑ i ∈ range n, x i) + ∑ i ∈ range r, x i := by
  rw [Finset.sum_range_add]
  congr 1
  refine Finset.sum_congr rfl ?_
  intro i _
  rw [Nat.add_comm n i, hper]

/-- The cycle lemma (relabelling step of Theorem 3). -/
theorem cycle_lemma (n : ℕ) (hn : 0 < n) (x : ℕ → ℤ) (hper : ∀ i, x (i + n) = x i) :
    ∃ k < n, ∀ j ≤ n, (∑ i ∈ range j, x (k + i)) ≤ max 0 (∑ i ∈ range n, x i) := by
  set S : ℕ → ℤ := fun j => ∑ i ∈ range j, x i with hS
  have hne : (range n).Nonempty := ⟨0, Finset.mem_range.mpr hn⟩
  obtain ⟨k, hk, hmax⟩ := Finset.exists_max_image (range n) S hne
  have hkn : k < n := Finset.mem_range.mp hk
  refine ⟨k, hkn, ?_⟩
  intro j hj
  have hsplit : (∑ i ∈ range (k + j), x i) = S k + ∑ i ∈ range j, x (k + i) := by
    rw [Finset.sum_range_add]
  by_cases hlt : k + j < n
  · have h1 : S (k + j) ≤ S k := hmax (k + j) (Finset.mem_range.mpr hlt)
    have h2 : S (k + j) = S k + ∑ i ∈ range j, x (k + i) := hsplit
    have h3 : (∑ i ∈ range j, x (k + i)) ≤ 0 := by linarith
    exact le_trans h3 (le_max_left _ _)
  · obtain ⟨r, hr⟩ : ∃ r, k + j = n + r := ⟨k + j - n, by omega⟩
    have hrk : r < n := by omega
    have hrle : S r ≤ S k := hmax r (Finset.mem_range.mpr hrk)
    have hwrap : S (k + j) = S n + S r := by
      simp only [hS]
      rw [hr]
      exact sum_range_period n x hper r
    have h2 : S (k + j) = S k + ∑ i ∈ range j, x (k + i) := hsplit
    have h3 : (∑ i ∈ range j, x (k + i)) ≤ S n := by linarith
    exact le_trans h3 (le_max_right _ _)

/-- Under P3 the seven-term excess of Theorem 3 collapses to two terms. -/
theorem estar_collapse (n m P2 P3 P4 : ℤ) (hm : 0 ≤ m) (hP2 : P2 ≤ P3) (hP2m : P2 ≤ 2 * m) (hP3 : 2 * P3 < n) :
    max (2 * m) (max P2 (max (2 * P4 - n) (max (2 * P4 + 2 * P3 - 2 * n) (max (2 * P4 + 2 * m - n)
      (max (2 * P4 + 2 * P3 + 2 * m - 2 * n) (2 * P4 + 2 * P2 + 2 * m - 2 * n))))))
      = max (2 * m) (2 * P4 + 2 * m - n) := by
  simp only [max_def]
  split_ifs <;> omega

/-- Under P3 (and `P₄ ≤ P₃ + m`), `E* ≤ 4m - 1`. -/
theorem estar_le_four_m (n m P3 P4 : ℤ) (hm : 1 ≤ m) (hP4 : P4 ≤ P3 + m) (hP3 : 2 * P3 < n) :
    max (2 * m) (2 * P4 + 2 * m - n) ≤ 4 * m - 1 := by
  simp only [max_def]
  split_ifs <;> omega

/-- With `P₄ ≤ 4m`, `E*` is at most the excess `E(W)` of Theorems 1′ and 2. -/
theorem estar_le_eold (n m P4 : ℤ) (hP4 : P4 ≤ 4 * m) :
    max (2 * m) (2 * P4 + 2 * m - n) ≤ max (2 * m) (max (10 * m - n) (16 * m - 2 * n)) := by
  simp only [max_def]
  split_ifs <;> omega

end ACResearch.Round40.ExactCaps

#print axioms ACResearch.Round40.ExactCaps.cycle_lemma
#print axioms ACResearch.Round40.ExactCaps.estar_collapse
#print axioms ACResearch.Round40.ExactCaps.estar_le_four_m
#print axioms ACResearch.Round40.ExactCaps.estar_le_eold
