import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-!
# Round 43, track exact: which stages of the brick-wall peeling can exceed `2m` (research/round-43-exact.md §3)

Theorem 3 (Round 40, research/round-40-exact.md §1.2) peels a brick wall with outer bricks `O_k` (arcs `a_k` on `u`) and inner bricks
`I_k` (arcs `c_k` on `v`) in the order `O₁, O₂, I₁, O₃, I₂, …`; the stage lengths are

* `S1 = |u| + n - 2|a₁|`, `S2 ≤ |u| - |a₁| - |a₂| + 2 P₃`, `S6 = |v| + n - 2|c_n|`,
* `S3_j = |u| + D'_j + n - 2|a₁| + 2|t_n|` with `D'_j ≤ max(0, |v| - |u|)` (weighted cycle lemma),

where `n = |W|`, every arc has length `≥ n - P₄` (four interior edges, each a piece) and every side `t_k` is a piece (`≤ m`).
Here, with `P₄ ≤ P₃ + m` (a product of four pieces is a product of three and one more) and P3 (`2 P₃ < n`):

* `brick_term_lt` — `2 P₄ - n < 2m`, i.e. the brick term `d = 2P₄ - n` of `E* = max(2m, 2m + d)` is at most `2m - 1`;
* `stage_S1_lt`, `stage_S2_lt`, `stage_S6_lt` — the stages `S1`, `S2`, `S6` stay within `max(|u|, |v|) + 2m - 1`;
* `stage_S3_le` — `S3_j ≤ max(|u|, |v|) + 2m + d`, and `stage_S3_le_two_m` — `S3_j ≤ max(|u|, |v|) + 2m` as soon as the start brick
  satisfies `n + 2|t_n| ≤ 2|a₁| + 2m` (e.g. `|a₁| ≥ n/2`, or `|t_n| + P₄ ≤ m + n/2`).

So a brick wall can only need a cap above `max(|u|, |v|) + 2m` through the stages `S3`–`S5` of a start brick with a short arc and a long
side.  Second route (Proposition B of the report): the outer layer is an annular ladder `u ↔ M` (sides `s_k`) and the inner layer one
`M ↔ v` (sides `t_k`), so by Theorem 3's ladder count the cap `max(|u|, |v|, |M|) + 2m` suffices:

* `brick_lengths` — the boundary lengths of the bricks give `|u| + |M| + 2S = k n` and `|v| + |M| + 2T = k n`
  (`S = Σ|s_k|`, `T = Σ|t_k|`), hence `two_ladder_le_two_m` — the excess is `≤ 2m` whenever `2|M| + 2 min(S, T) ≤ k n`;
* `middle_minus_outer_le` — per outer brick `|h_{k-1} g_k| - |a_k| = 2|h_{k-1} g_k| + |s_{k-1}| + |s_k| - n ≤ P₂ + P₄ - n`, so
  `|M| - |u| ≤ k (P₂ + P₄ - n)`; `brick_excess_two_m` — hence if `P₂ + P₄ ≤ n` the middle curve is not longer than `u` and the
  two-ladder route joins `u` to `v` within `max(|u|, |v|) + 2m` (Corollary B1 of the report: `E*` can be replaced by `2m`);
* `two_ladder_small_d` — if moreover the outer bricks' interior edges have total length `≤ P₄` each and `2P₄ - n ≤ 2`, this always
  holds (`S ≥ k`), so brick walls of classes with `2P₄ - n ≤ 2` have excess `≤ 2m`.

Theorem 3′ (second section below, report §3.1): splitting the five boundary edges `a, s, g, h, s'` of an outer brick as two triples
`(s, g, h)`, `(g, h, s')` of consecutive pieces gives `|gh| - |a| ≤ 2P₃ - n ≤ -1` (`column_shortens`), so under P3 every brick wall
has excess `≤ 2m - 1` (`outer_stage_le`, `middle_lt_outer`, `inner_stage_le`), with no condition on `P₂ + P₄`.
The diagram part (that these are the stage lengths) is on paper.  No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round43.ExactBrick

/-- Under P3, the brick term `2 P₄ - n` of Theorem 3 is smaller than `2m`. -/
theorem brick_term_lt (n m P3 P4 : ℕ) (hP3 : 2 * P3 < n) (h43 : P4 ≤ P3 + m) :
    2 * P4 < n + 2 * m := by
  omega

/-- Stage S1 (after the first outer brick): `|u| + n - 2|a₁| < |u| + 2m`. -/
theorem stage_S1_lt (n m P3 P4 U a1 : ℕ) (hP3 : 2 * P3 < n) (h43 : P4 ≤ P3 + m) (ha : n ≤ a1 + P4) :
    U + n < U + 2 * m + 2 * a1 := by
  omega

/-- Stage S2 (after two outer bricks): `|u| - |a₁| - |a₂| + 2P₃ < |u| + 2m` when both arcs are `≥ n - P₄`. -/
theorem stage_S2_lt (n m P3 P4 U a1 a2 : ℕ) (hP3 : 2 * P3 < n) (h43 : P4 ≤ P3 + m)
    (ha1 : n ≤ a1 + P4) (ha2 : n ≤ a2 + P4) :
    U + 2 * P3 < U + 2 * m + a1 + a2 := by
  omega

/-- Stage S6 (before the last inner brick): `|v| + n - 2|c_n| < |v| + 2m`. -/
theorem stage_S6_lt (n m P3 P4 V cn : ℕ) (hP3 : 2 * P3 < n) (h43 : P4 ≤ P3 + m) (hc : n ≤ cn + P4) :
    V + n < V + 2 * m + 2 * cn := by
  omega

/-- Stage S3_j: `|u| + D' + n - 2|a₁| + 2|t_n| ≤ max(|u|, |v|) + 2m + (2P₄ - n)` (integers; `D' ≤ max(0, |v| - |u|)`). -/
theorem stage_S3_le (n m P4 U V a1 tn D : ℤ) (ha : n ≤ a1 + P4) (ht : tn ≤ m) (hD : D ≤ max 0 (V - U)) :
    U + D + n - 2 * a1 + 2 * tn ≤ max U V + 2 * m + (2 * P4 - n) := by
  have h1 : U + D ≤ max U V := by
    rcases le_total U V with h | h
    · have : max 0 (V - U) = V - U := max_eq_right (by linarith)
      rw [max_eq_right h]; linarith
    · have : max 0 (V - U) = 0 := max_eq_left (by linarith)
      rw [max_eq_left h]; linarith
  linarith

/-- Stage S3_j stays within `max(|u|, |v|) + 2m` when the start brick has `n + 2|t_n| ≤ 2|a₁| + 2m`. -/
theorem stage_S3_le_two_m (n m U V a1 tn D : ℤ) (hstart : n + 2 * tn ≤ 2 * a1 + 2 * m) (hD : D ≤ max 0 (V - U)) :
    U + D + n - 2 * a1 + 2 * tn ≤ max U V + 2 * m := by
  have h1 : U + D ≤ max U V := by
    rcases le_total U V with h | h
    · have : max 0 (V - U) = V - U := max_eq_right (by linarith)
      rw [max_eq_right h]; linarith
    · have : max 0 (V - U) = 0 := max_eq_left (by linarith)
      rw [max_eq_left h]; linarith
  linarith

/-- Two ladders: joining `u` to `M` and `M` to `v`, each within `max(ends) + 2m`, joins `u` to `v` within `max(|u|, |v|, |M|) + 2m`;
this is `≤ max(|u|, |v|) + 2m` iff `|M| ≤ max(|u|, |v|)`. -/
theorem two_ladder_le_two_m (U V Mm m : ℤ) (h : Mm ≤ max U V) :
    max (max U Mm + 2 * m) (max Mm V + 2 * m) ≤ max U V + 2 * m := by
  have h1 : max U Mm ≤ max U V := max_le (le_max_left _ _) h
  have h2 : max Mm V ≤ max U V := max_le h (le_max_right _ _)
  exact max_le (by linarith) (by linarith)

/-- Brick lengths: if `|u| + |M| + 2S = k n`, `|v| + |M| + 2T = k n` and `2|M| + 2 min(S, T) ≤ k n`, then `|M| ≤ max(|u|, |v|)`. -/
theorem brick_lengths (U V Mm S T k n : ℤ) (hu : U + Mm + 2 * S = k * n) (hv : V + Mm + 2 * T = k * n)
    (h : 2 * Mm + 2 * min S T ≤ k * n) : Mm ≤ max U V := by
  rcases le_total S T with hst | hst
  · rw [min_eq_left hst] at h
    have : Mm ≤ U := by linarith
    exact le_trans this (le_max_left _ _)
  · rw [min_eq_right hst] at h
    have : Mm ≤ V := by linarith
    exact le_trans this (le_max_right _ _)

/-- With `|M| + 2S ≤ k P₄` (the interior edges of the outer bricks: every `h_{k-1} g_k` once and every side twice), `S ≥ k`
(nonempty sides) and `2 P₄ - n ≤ 2`, the hypothesis `2|M| + 2 min(S, T) ≤ k n` of `brick_lengths` holds (for any `T`). -/
theorem two_ladder_small_d (Mm S T k n P4 : ℤ) (hk : 0 ≤ k) (hS : Mm + 2 * S ≤ k * P4)
    (hSk : k ≤ S) (hd : 2 * P4 - n ≤ 2) : 2 * Mm + 2 * min S T ≤ k * n := by
  have hmin : min S T ≤ S := min_le_left _ _
  have hmin2 : min S T ≤ T := min_le_right _ _
  have hmax : 2 * Mm + 2 * min S T ≤ 2 * (Mm + 2 * S) - 2 * k := by
    rcases le_total S T with h | h
    · rw [min_eq_left h]; linarith
    · rw [min_eq_right h]; linarith
  have : k * (2 * P4) ≤ k * (n + 2) := by
    apply mul_le_mul_of_nonneg_left _ hk; linarith
  nlinarith

open Finset in
/-- Middle curve against outer word: with `a_i = n - (s_i + x_i + s_{i+1})` (brick boundary length `n`), `x_i = |h_{i-1} g_i| ≤ P₂`
and `s_i + x_i + s_{i+1} ≤ P₄`, the sum of `x_i - a_i` over `k` bricks is at most `k (P₂ + P₄ - n)`. -/
theorem middle_minus_outer_le (k : ℕ) (n P2 P4 : ℤ) (x a s : ℕ → ℤ)
    (ha : ∀ i, a i = n - (s i + x i + s (i + 1))) (h4 : ∀ i, s i + x i + s (i + 1) ≤ P4) (h2 : ∀ i, x i ≤ P2) :
    (∑ i ∈ range k, x i) - (∑ i ∈ range k, a i) ≤ (k : ℤ) * (P2 + P4 - n) := by
  rw [← Finset.sum_sub_distrib]
  have hterm : ∀ i ∈ range k, x i - a i ≤ P2 + P4 - n := by
    intro i _
    rw [ha i]
    have := h4 i
    have := h2 i
    linarith
  calc (∑ i ∈ range k, (x i - a i)) ≤ ∑ _i ∈ range k, (P2 + P4 - n) := Finset.sum_le_sum hterm
    _ = (k : ℤ) * (P2 + P4 - n) := by rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]

open Finset in
/-- Corollary B1 (arithmetic core): if `P₂ + P₄ ≤ n`, then `|M| ≤ |u|`, and the two ladders `u ↔ M ↔ v` (each within its
larger end `+ 2m`) stay within `max(|u|, |v|) + 2m`. -/
theorem brick_excess_two_m (k : ℕ) (n P2 P4 m V : ℤ) (x a s : ℕ → ℤ)
    (ha : ∀ i, a i = n - (s i + x i + s (i + 1))) (h4 : ∀ i, s i + x i + s (i + 1) ≤ P4) (h2 : ∀ i, x i ≤ P2)
    (hP : P2 + P4 ≤ n) :
    let U := ∑ i ∈ range k, a i
    let Mm := ∑ i ∈ range k, x i
    max (max U Mm + 2 * m) (max Mm V + 2 * m) ≤ max U V + 2 * m := by
  intro U Mm
  have h := middle_minus_outer_le k n P2 P4 x a s ha h4 h2
  have hk : (k : ℤ) * (P2 + P4 - n) ≤ 0 := by
    have : (0 : ℤ) ≤ k := by exact_mod_cast Nat.zero_le k
    nlinarith
  have hM : Mm ≤ max U V := le_trans (by linarith) (le_max_left U V)
  exact two_ladder_le_two_m U V Mm m hM

end ACResearch.Round43.ExactBrick

#print axioms ACResearch.Round43.ExactBrick.brick_term_lt
#print axioms ACResearch.Round43.ExactBrick.stage_S1_lt
#print axioms ACResearch.Round43.ExactBrick.stage_S2_lt
#print axioms ACResearch.Round43.ExactBrick.stage_S6_lt
#print axioms ACResearch.Round43.ExactBrick.stage_S3_le
#print axioms ACResearch.Round43.ExactBrick.stage_S3_le_two_m
#print axioms ACResearch.Round43.ExactBrick.two_ladder_le_two_m
#print axioms ACResearch.Round43.ExactBrick.brick_lengths
#print axioms ACResearch.Round43.ExactBrick.two_ladder_small_d
#print axioms ACResearch.Round43.ExactBrick.middle_minus_outer_le
#print axioms ACResearch.Round43.ExactBrick.brick_excess_two_m

/-! ## Theorem 3′: brick walls need at most `2m - 1` under P3

Outer bricks `i < k` (0-based): arc `a i` on `u`, bottom `x i = |h_{i-1} g_i|` on the middle curve `M`, sides `s i` (left) and
`s (i+1)` (right), with `a i + s i + x i + s (i+1) = n` (the brick's boundary) and the two triples of consecutive interior edges
`s_{i-1} h_{i-1} g_i`, `h_{i-1} g_i s_i` of length `≤ P₃`.  Under P3 (`2 P₃ < n`) every column shortens: `x i - a i ≤ 2P₃ - n ≤ -1`.
Peeling the outer bricks in the order `0, 1, …` gives the stage words `(bottoms of 0..j-1) s_j (arcs j..k-1) s_0` of length
`U + Σ_{i<j} (x i - a i) + s j + s 0`; peeling the inner bricks from `M` symmetrically. -/

namespace ACResearch.Round43.ExactBrick

open Finset

/-- Under P3 every outer column is shorter on `M` than on `u`. -/
theorem column_shortens (n P3 a x sl sr : ℤ) (hP3 : 2 * P3 < n) (hlen : a + sl + x + sr = n)
    (hL : sl + x ≤ P3) (hR : x + sr ≤ P3) : x - a ≤ -1 := by
  linarith

/-- The outer stages: `U + Σ_{i<j} (x i - a i) + s j + s 0 ≤ U - j + 2m`. -/
theorem outer_stage_le (n m P3 U : ℤ) (a x s : ℕ → ℤ) (hP3 : 2 * P3 < n)
    (hlen : ∀ i, a i + s i + x i + s (i + 1) = n) (hL : ∀ i, s i + x i ≤ P3) (hR : ∀ i, x i + s (i + 1) ≤ P3)
    (hm : ∀ i, s i ≤ m) (j : ℕ) :
    U + (∑ i ∈ range j, (x i - a i)) + s j + s 0 ≤ U - (j : ℤ) + 2 * m := by
  have hcol : ∀ i ∈ range j, x i - a i ≤ -1 := fun i _ => column_shortens n P3 (a i) (x i) (s i) (s (i + 1)) hP3
    (hlen i) (hL i) (hR i)
  have hsum : (∑ i ∈ range j, (x i - a i)) ≤ ∑ _i ∈ range j, (-1 : ℤ) := Finset.sum_le_sum hcol
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hsum
  have h1 := hm j
  have h2 := hm 0
  linarith

/-- The middle curve is shorter than `u` (by at least the number `k ≥ 1` of bricks). -/
theorem middle_lt_outer (n P3 : ℤ) (a x s : ℕ → ℤ) (hP3 : 2 * P3 < n)
    (hlen : ∀ i, a i + s i + x i + s (i + 1) = n) (hL : ∀ i, s i + x i ≤ P3) (hR : ∀ i, x i + s (i + 1) ≤ P3)
    (k : ℕ) (hk : 1 ≤ k) : (∑ i ∈ range k, x i) < ∑ i ∈ range k, a i := by
  have hcol : ∀ i ∈ range k, x i - a i ≤ -1 := fun i _ => column_shortens n P3 (a i) (x i) (s i) (s (i + 1)) hP3
    (hlen i) (hL i) (hR i)
  have hsum : (∑ i ∈ range k, (x i - a i)) ≤ ∑ _i ∈ range k, (-1 : ℤ) := Finset.sum_le_sum hcol
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, Finset.sum_sub_distrib] at hsum
  have : (1 : ℤ) ≤ (k : ℤ) := by exact_mod_cast hk
  linarith

/-- The inner stages (peeling the inner bricks from `M`, whose columns all lengthen: `c i - y i ≥ 1`): with `k = j + r` bricks,
`M + Σ_{i<j} (c i - y i) + t j + t 0 ≤ V - r + 2m`, where `V = Σ_{i<k} c i` and `M = Σ_{i<k} y i`. -/
theorem inner_stage_le (n m P3 : ℤ) (c y t : ℕ → ℤ) (hP3 : 2 * P3 < n)
    (hlen : ∀ i, c i + t i + y i + t (i + 1) = n) (hL : ∀ i, t i + y i ≤ P3) (hR : ∀ i, y i + t (i + 1) ≤ P3)
    (hm : ∀ i, t i ≤ m) (j r : ℕ) :
    (∑ i ∈ range (j + r), y i) + (∑ i ∈ range j, (c i - y i)) + t j + t 0
      ≤ (∑ i ∈ range (j + r), c i) - (r : ℤ) + 2 * m := by
  have hcol : ∀ i, 1 ≤ c i - y i := fun i => by
    have := column_shortens n P3 (c i) (y i) (t i) (t (i + 1)) hP3 (hlen i) (hL i) (hR i)
    linarith
  have hsplit : (∑ i ∈ range (j + r), (c i - y i)) = (∑ i ∈ range j, (c i - y i)) + ∑ i ∈ range r, (c (j + i) - y (j + i)) :=
    Finset.sum_range_add _ j r
  have htail : ∑ _i ∈ range r, (1 : ℤ) ≤ ∑ i ∈ range r, (c (j + i) - y (j + i)) :=
    Finset.sum_le_sum (fun i _ => hcol (j + i))
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one] at htail
  rw [Finset.sum_sub_distrib] at hsplit
  have h1 := hm j
  have h2 := hm 0
  linarith

end ACResearch.Round43.ExactBrick

#print axioms ACResearch.Round43.ExactBrick.column_shortens
#print axioms ACResearch.Round43.ExactBrick.outer_stage_le
#print axioms ACResearch.Round43.ExactBrick.middle_lt_outer
#print axioms ACResearch.Round43.ExactBrick.inner_stage_le
