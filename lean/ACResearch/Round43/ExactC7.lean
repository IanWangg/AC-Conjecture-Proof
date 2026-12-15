import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 43, track exact: the counting core of Proposition A (research/round-43-exact.md §2.1)

Proposition A bounds the number of interior regions of a reduced, non-singular annular diagram over a C(7) relator by the curvature of
its *shells* (boundary regions with one boundary edge and at most three interior edges).  The topology gives the curvature identity
`Σ_v (6 - 2 d(v)) + Σ_D (6 - i(D) - 2 e(D)) = 6 χ` (`χ = 0` for the annulus) from `V - E + F = χ`, `Σ d(v) = 2E`,
`Σ (i(D) + e(D)) = 2E - E∂` and `Σ e(D) = E∂`; the small cancellation hypotheses give the signs of the terms.  Here:

* `curvature_identity` — the identity, from the three counting equations (any `χ`);
* `region_term_nonpos` — a region with `e ≥ 2` boundary edges and `i ≥ e` interior edges (non-singular diagram) has term `≤ 0`;
  `interior_term_le` — an interior region (`e = 0`) with `i ≥ 7` (C(7)) has term `≤ -1`; `shell_term` — a region with `e = 1` has
  term `4 - i`;
* `interior_le_shells` — if the terms sum to `0`, vertex terms are `≤ 0`, interior regions have term `≤ -1`, other non-shell regions
  `≤ 0` and shells `≤ c D`, then the number of interior regions is at most `Σ_{shells} c D`.

The diagram part (that a reduced non-singular annular diagram over a C(7) relator satisfies these hypotheses) is on paper.
No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round43.ExactC7

open Finset

/-- The curvature identity: `Σ_v (6 - 2 d) + Σ_D (6 - i - 2 e) = 6 (V - E + F)`. -/
theorem curvature_identity {α β : Type*} (Vs : Finset α) (Fs : Finset β) (d : α → ℤ) (i e : β → ℤ) (E Ebd : ℤ)
    (hd : ∑ v ∈ Vs, d v = 2 * E) (hie : ∑ D ∈ Fs, (i D + e D) = 2 * E - Ebd) (he : ∑ D ∈ Fs, e D = Ebd) :
    (∑ v ∈ Vs, (6 - 2 * d v)) + (∑ D ∈ Fs, (6 - i D - 2 * e D))
      = 6 * ((Vs.card : ℤ) - E + (Fs.card : ℤ)) := by
  have h1 : (∑ v ∈ Vs, (6 - 2 * d v)) = 6 * (Vs.card : ℤ) - 2 * ∑ v ∈ Vs, d v := by
    rw [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, Finset.mul_sum]
    ring
  have h2 : (∑ D ∈ Fs, (6 - i D - 2 * e D)) = 6 * (Fs.card : ℤ) - (∑ D ∈ Fs, (i D + e D)) - ∑ D ∈ Fs, e D := by
    have : ∀ D ∈ Fs, (6 - i D - 2 * e D) = 6 - (i D + e D) - e D := by intro D _; ring
    rw [Finset.sum_congr rfl this, Finset.sum_sub_distrib, Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul]
    ring
  rw [h1, h2, hd, hie, he]
  ring

/-- A region with `e ≥ 2` boundary edges, each followed by at least one interior edge (`i ≥ e`), has term `6 - i - 2e ≤ 0`. -/
theorem region_term_nonpos (i e : ℤ) (he : 2 ≤ e) (hi : e ≤ i) : 6 - i - 2 * e ≤ 0 := by
  linarith

/-- An interior region of a C(7) diagram (`e = 0`, at least 7 interior edges) has term `≤ -1`. -/
theorem interior_term_le (i : ℤ) (hi : 7 ≤ i) : 6 - i - 2 * 0 ≤ -1 := by
  linarith

/-- A region with one boundary edge has term `4 - i`: positive exactly for shells (`i ≤ 3`). -/
theorem shell_term (i : ℤ) : 6 - i - 2 * 1 = 4 - i := by
  ring

/-- Counting: interior regions are paid for by the shells. -/
theorem interior_le_shells {α β : Type*} (Vs : Finset α) (Fs : Finset β) (kv : α → ℤ) (kf : β → ℤ) (c : β → ℤ)
    (interior shell : β → Prop) [DecidablePred interior] [DecidablePred shell]
    (htot : (∑ v ∈ Vs, kv v) + (∑ D ∈ Fs, kf D) = 0)
    (hv : ∀ v ∈ Vs, kv v ≤ 0)
    (hint : ∀ D ∈ Fs, interior D → kf D ≤ -1)
    (hother : ∀ D ∈ Fs, ¬ interior D → ¬ shell D → kf D ≤ 0)
    (hshell : ∀ D ∈ Fs, shell D → kf D ≤ c D)
    (hdisj : ∀ D ∈ Fs, interior D → ¬ shell D) :
    ((Fs.filter interior).card : ℤ) ≤ ∑ D ∈ Fs.filter shell, c D := by
  -- bound every region term by g D := (if shell then c D else 0) - (if interior then 1 else 0)
  have hvs : (∑ v ∈ Vs, kv v) ≤ 0 := Finset.sum_nonpos hv
  have hbound : ∀ D ∈ Fs, kf D ≤ (if shell D then c D else 0) - (if interior D then 1 else 0) := by
    intro D hD
    by_cases hI : interior D
    · have hS : ¬ shell D := hdisj D hD hI
      simp only [hI, hS, ite_true, ite_false]
      linarith [hint D hD hI]
    · by_cases hS : shell D
      · simp only [hI, hS, ite_true, ite_false]
        linarith [hshell D hD hS]
      · simp only [hI, hS, ite_false]
        linarith [hother D hD hI hS]
  have hsum : (∑ D ∈ Fs, kf D) ≤ ∑ D ∈ Fs, ((if shell D then c D else 0) - (if interior D then 1 else 0)) :=
    Finset.sum_le_sum hbound
  rw [Finset.sum_sub_distrib, ← Finset.sum_filter, ← Finset.sum_filter] at hsum
  have hcard : (∑ D ∈ Fs.filter interior, (1 : ℤ)) = ((Fs.filter interior).card : ℤ) := by
    rw [Finset.sum_const, nsmul_eq_mul, mul_one]
  rw [hcard] at hsum
  linarith

end ACResearch.Round43.ExactC7

#print axioms ACResearch.Round43.ExactC7.curvature_identity
#print axioms ACResearch.Round43.ExactC7.region_term_nonpos
#print axioms ACResearch.Round43.ExactC7.interior_term_le
#print axioms ACResearch.Round43.ExactC7.shell_term
#print axioms ACResearch.Round43.ExactC7.interior_le_shells
