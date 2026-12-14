import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.Group.Int
import Mathlib.Tactic.Linarith

/-!
# Round 42, track exact: when the ladder peeling bound `2m` is strict (research/round-42-exact.md §3)

Theorem 3 (Round 40) peels a ladder `u = a₁⋯aₙ → v = c₁⋯cₙ` (sides `f_i`, `|f_i| ≤ m`) column by column from a start `k`
chosen by the cycle lemma; the intermediate words have length `|u| + Σ_{i<j} x(k+1+i) + |f_k| + |f_{k+j}|` with
`x_i = |c_i| - |a_i|`, so the excess is at most `2m`.  Here:

* `strict_cycle_lemma` — for an `n`-periodic integer sequence with sum `S ≥ 0`, the *first* maximiser `k` of the prefix sums
  has every proper partial sum `≤ S`, with equality only if `S = 0` and `k + j` (`< n`) is another maximiser;
* `strict_cycle_pos` — if `S > 0`, every proper partial sum from that start is `≤ S - 1`;
* `strict_cycle_unique` — if `S = 0` and the maximiser of the prefix sums is unique, every proper partial sum is `≤ -1`;
* `ladder_excess_strict` — hence, if `|v| > |u|` (or `|u| = |v|` with a unique maximiser), some peeling order keeps every
  intermediate word within `max(|u|, |v|) + 2m - 1`.

The diagrammatic part (that the peeling stages are words of the undirected ball with these lengths) is Theorem 3's proof
(on paper).  The examples of the report (excess exactly `2m`, `|u| = |v|`, two maximisers) show the exceptional case occurs.
No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round42.ExactLadder

open Finset

lemma sum_range_period (n : ℕ) (x : ℕ → ℤ) (hper : ∀ i, x (i + n) = x i) (r : ℕ) :
    (∑ i ∈ range (n + r), x i) = (∑ i ∈ range n, x i) + ∑ i ∈ range r, x i := by
  rw [Finset.sum_range_add]
  congr 1
  refine Finset.sum_congr rfl ?_
  intro i _
  rw [Nat.add_comm n i, hper]

/-- The strict cycle lemma: start at the first maximiser of the prefix sums. -/
theorem strict_cycle_lemma (n : ℕ) (hn : 0 < n) (x : ℕ → ℤ) (hper : ∀ i, x (i + n) = x i)
    (hS : 0 ≤ ∑ i ∈ range n, x i) :
    ∃ k < n, ∀ j, 0 < j → j < n →
      (∑ i ∈ range j, x (k + i)) ≤ ∑ i ∈ range n, x i ∧
      ((∑ i ∈ range j, x (k + i)) = ∑ i ∈ range n, x i →
        (∑ i ∈ range n, x i) = 0 ∧ k + j < n ∧
        (∑ i ∈ range (k + j), x i) = ∑ i ∈ range k, x i) := by
  set Q : ℕ → ℤ := fun j => ∑ i ∈ range j, x i with hQ
  have hne : (range n).Nonempty := ⟨0, Finset.mem_range.mpr hn⟩
  obtain ⟨k1, hk1, hmax1⟩ := Finset.exists_max_image (range n) Q hne
  -- the first maximiser
  set T := (range n).filter (fun t => Q t = Q k1) with hT
  have hTne : T.Nonempty := ⟨k1, Finset.mem_filter.mpr ⟨hk1, rfl⟩⟩
  set k := T.min' hTne with hk
  have hkT : k ∈ T := Finset.min'_mem T hTne
  have hkn : k < n := Finset.mem_range.mp (Finset.mem_filter.mp hkT).1
  have hQk : Q k = Q k1 := (Finset.mem_filter.mp hkT).2
  have hmax : ∀ t < n, Q t ≤ Q k := by
    intro t ht; rw [hQk]; exact hmax1 t (Finset.mem_range.mpr ht)
  have hfirst : ∀ t < k, Q t < Q k := by
    intro t htk
    have htn : t < n := lt_trans htk hkn
    rcases lt_or_eq_of_le (hmax t htn) with h | h
    · exact h
    · exfalso
      have htT : t ∈ T := Finset.mem_filter.mpr ⟨Finset.mem_range.mpr htn, by rw [h, hQk]⟩
      have := Finset.min'_le T t htT
      rw [← hk] at this
      omega
  refine ⟨k, hkn, ?_⟩
  intro j hj0 hjn
  have hsplit : Q (k + j) = Q k + ∑ i ∈ range j, x (k + i) := by
    simp only [hQ]; rw [Finset.sum_range_add]
  by_cases hlt : k + j < n
  · have h1 : Q (k + j) ≤ Q k := hmax (k + j) hlt
    have h3 : (∑ i ∈ range j, x (k + i)) ≤ 0 := by linarith
    refine ⟨le_trans h3 hS, ?_⟩
    intro heq
    have hS0 : (∑ i ∈ range n, x i) = 0 := by linarith
    refine ⟨hS0, hlt, ?_⟩
    have : Q (k + j) = Q k := by linarith
    simpa [hQ] using this
  · obtain ⟨r, hr⟩ : ∃ r, k + j = n + r := ⟨k + j - n, by omega⟩
    have hrk : r < k := by omega
    have hrlt : Q r < Q k := hfirst r hrk
    have hwrap : Q (k + j) = Q n + Q r := by
      simp only [hQ]; rw [hr]; exact sum_range_period n x hper r
    have hlt2 : (∑ i ∈ range j, x (k + i)) < ∑ i ∈ range n, x i := by
      have : Q n = ∑ i ∈ range n, x i := rfl
      linarith
    exact ⟨le_of_lt hlt2, fun heq => absurd heq (ne_of_lt hlt2)⟩

/-- If `S > 0`, the first-maximiser start keeps every proper partial sum `≤ S - 1`. -/
theorem strict_cycle_pos (n : ℕ) (hn : 0 < n) (x : ℕ → ℤ) (hper : ∀ i, x (i + n) = x i)
    (hS : 0 < ∑ i ∈ range n, x i) :
    ∃ k < n, ∀ j, 0 < j → j < n → (∑ i ∈ range j, x (k + i)) ≤ (∑ i ∈ range n, x i) - 1 := by
  obtain ⟨k, hkn, h⟩ := strict_cycle_lemma n hn x hper (le_of_lt hS)
  refine ⟨k, hkn, ?_⟩
  intro j hj0 hjn
  obtain ⟨hle, heq⟩ := h j hj0 hjn
  rcases lt_or_eq_of_le hle with hlt | he
  · linarith
  · exfalso
    have := (heq he).1
    linarith

/-- If `S = 0` and the prefix sums have a unique maximiser, every proper partial sum from it is `≤ -1`. -/
theorem strict_cycle_unique (n : ℕ) (hn : 0 < n) (x : ℕ → ℤ) (hper : ∀ i, x (i + n) = x i)
    (hS : (∑ i ∈ range n, x i) = 0)
    (huniq : ∀ s < n, ∀ t < n, (∀ q < n, (∑ i ∈ range q, x i) ≤ ∑ i ∈ range s, x i) →
      (∀ q < n, (∑ i ∈ range q, x i) ≤ ∑ i ∈ range t, x i) → s = t) :
    ∃ k < n, ∀ j, 0 < j → j < n → (∑ i ∈ range j, x (k + i)) ≤ -1 := by
  obtain ⟨k, hkn, h⟩ := strict_cycle_lemma n hn x hper (le_of_eq hS.symm)
  refine ⟨k, hkn, ?_⟩
  intro j hj0 hjn
  obtain ⟨hle, heq⟩ := h j hj0 hjn
  rcases lt_or_eq_of_le hle with hlt | he
  · rw [hS] at hlt; omega
  · exfalso
    obtain ⟨_, hlt, hQ⟩ := heq he
    -- k and k + j are both maximisers
    have hkmax : ∀ q < n, (∑ i ∈ range q, x i) ≤ ∑ i ∈ range k, x i := by
      intro q hq
      -- partial sums from k are ≤ S = 0, so Q q ≤ Q k for q ≥ k; for q < k use the wrap-around
      by_cases hqk : k ≤ q
      · obtain ⟨d, rfl⟩ : ∃ d, q = k + d := ⟨q - k, by omega⟩
        rcases Nat.eq_zero_or_pos d with hd | hd
        · subst hd; simp
        · have := (h d hd (by omega)).1
          rw [Finset.sum_range_add]; rw [hS] at this; linarith
      · -- q < k: the partial sum from k of length n - k + q wraps to S + Q q - Q k ≤ S
        have hd : 0 < n - k + q ∨ n - k + q = 0 := by omega
        rcases hd with hd | hd
        · by_cases hlen : n - k + q < n
          · have h1 := (h (n - k + q) hd hlen).1
            have hsplit : (∑ i ∈ range (k + (n - k + q)), x i) =
                (∑ i ∈ range k, x i) + ∑ i ∈ range (n - k + q), x (k + i) := by rw [Finset.sum_range_add]
            have hkk : k + (n - k + q) = n + q := by omega
            rw [hkk, sum_range_period n x hper q, hS] at hsplit
            rw [hS] at h1
            linarith
          · omega
        · omega
    have hjmax : ∀ q < n, (∑ i ∈ range q, x i) ≤ ∑ i ∈ range (k + j), x i := by
      intro q hq; rw [hQ]; exact hkmax q hq
    have := huniq k hkn (k + j) hlt hkmax hjmax
    omega

/-- The ladder corollary: with sides of length `≤ m` and `|v| > |u|`, some peeling start keeps every intermediate
length `|u| + Σ_{i<j} x(k+i) + f k + f (k+j)` within `|v| + 2m - 1` (here `x` is indexed from the first peeled column). -/
theorem ladder_excess_strict (n : ℕ) (hn : 0 < n) (x f : ℕ → ℤ) (U m : ℤ) (hper : ∀ i, x (i + n) = x i)
    (hf : ∀ i, f i ≤ m) (hS : 0 < ∑ i ∈ range n, x i) :
    ∃ k < n, ∀ j, 0 < j → j < n →
      U + (∑ i ∈ range j, x (k + i)) + f k + f (k + j) ≤ (U + ∑ i ∈ range n, x i) + 2 * m - 1 := by
  obtain ⟨k, hkn, h⟩ := strict_cycle_pos n hn x hper hS
  refine ⟨k, hkn, ?_⟩
  intro j hj0 hjn
  have h1 := h j hj0 hjn
  have h2 := hf k
  have h3 := hf (k + j)
  linarith

end ACResearch.Round42.ExactLadder

#print axioms ACResearch.Round42.ExactLadder.strict_cycle_lemma
#print axioms ACResearch.Round42.ExactLadder.strict_cycle_pos
#print axioms ACResearch.Round42.ExactLadder.strict_cycle_unique
#print axioms ACResearch.Round42.ExactLadder.ladder_excess_strict
