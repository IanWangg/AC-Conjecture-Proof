import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 46, track exact: the counting core of Theorem S in full (research/round-46-exact.md §1)

Round 45 (`ACResearch.Round45.ExactStrip`) formalised the defect budget of a non-singular reduced annular diagram and the counting
steps of the strip classification.  Theorem S in full needs, in addition:

* the **bead budget** (singular diagrams): every bead is a disc (curvature `6`); with its two corners marked, a corner contributes at
  most `3` (corner vertex `+2` at degree 2, corner region `+1` when it is `(2,1)`), so the defects of the other cells plus the corner
  costs add up to the number of shells of the bead (`bead_budget`, `corner_contribution_le`, `corner_cost_table`,
  `corner_degree_two`);
* **no hanging discs** (`hanging_disc_on_u`, `hanging_disc_on_v`);
* the **disc-component identity** `(★)` as arithmetic (`disc_component_identity`), its consequence for components below an
  interior layer (`component_below_interior_layer`) and the case `J = 1` (`strip_with_one_junction`);
* the **empty rung** (`empty_rung_flat_columns`, `empty_rung_layer_count`, `empty_rung_no_strip`);
* the **pinch** (`pinch_budget`): a vertex where the core word touches `v` costs `2`;
* the **level recursion** of an annular complement (`level_step`, `three_levels_impossible`, `two_levels_cases`,
  `single_layer_fan_shells`, `layer_identity`);
* **C(6)**: the same recursion only gives non-decreasing differences, and flat levels of any depth pass every count
  (`level_step_c6`, `c6_flat_levels`) — the defect budget does not bound C(6) diagrams.

These are the arithmetic and counting steps; the diagram facts (Euler's formula for the pieces, which cells exist, the covering
lemma, that interior edges are pieces) are on paper (report §1).  No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round46.ExactS

open Finset

/-! ## 1. The bead budget -/

/-- **Bead budget.**  A bead is a disc diagram: the curvature terms of its cells (vertices and regions, corners marked) add up to
`6`.  Split the cells into the corner part (the two marked corners and the corner regions, contributing `c` in total) and the rest.
If every cell of the rest has `κ ≤ 1` for shells and `κ ≤ 0` otherwise, then the defects of the non-shell cells of the rest plus the
corner deficit `6 - c` add up to at most the number of shells. -/
theorem bead_budget {ι : Type*} (S : Finset ι) (κ : ι → ℤ) (shell : ι → Prop) [DecidablePred shell] (c : ℤ)
    (hsum : c + ∑ x ∈ S, κ x = 6) (hsh : ∀ x ∈ S, shell x → κ x ≤ 1) :
    ∑ x ∈ S.filter (fun x => ¬ shell x), (-κ x) + (6 - c) ≤ ((S.filter shell).card : ℤ) := by
  have h1 : ∑ x ∈ S.filter shell, κ x ≤ ((S.filter shell).card : ℤ) := by
    calc ∑ x ∈ S.filter shell, κ x ≤ ∑ _x ∈ S.filter shell, (1 : ℤ) := by
          apply Finset.sum_le_sum; intro x hx; rw [Finset.mem_filter] at hx; exact hsh x hx.1 hx.2
      _ = ((S.filter shell).card : ℤ) := by simp
  have h2 : ∑ x ∈ S.filter shell, κ x + ∑ x ∈ S.filter (fun x => ¬ shell x), κ x = ∑ x ∈ S, κ x := by
    rw [Finset.sum_filter_add_sum_filter_not]
  have h3 : ∑ x ∈ S.filter (fun x => ¬ shell x), (-κ x) = - ∑ x ∈ S.filter (fun x => ¬ shell x), κ x := by
    rw [Finset.sum_neg_distrib]
  linarith

/-- A marked corner `p` of degree `d ≥ 2` in its bead has term `6 - 2d`; if `d = 2` it lies on one corner region `D_p` with
`e ≥ 2` boundary arcs (its arcs on `u` and `v` meet at `p`) and `i ≥ 1` interior edges unless `D_p` is the whole bead.  So the corner
contribution `κ(p) + max(κ(D_p), 0)` is at most `3`. -/
theorem corner_contribution_le (d e i : ℤ) (hd : 2 ≤ d) (he : 2 ≤ e) (hi : 1 ≤ i) :
    (6 - 2 * d) + max (6 - i - 2 * e) 0 ≤ 3 := by
  rcases le_total (6 - i - 2 * e) 0 with h | h
  · rw [max_eq_right h]; linarith
  · rw [max_eq_left h]; linarith

/-- With the budget `σ ≤ 2`, a corner of degree `≥ 3` is impossible: its contribution is at most `0` (no corner region), so its
cost `3 - contribution` is at least `3`. -/
theorem corner_degree_two (d σ cost : ℤ) (hd : 3 ≤ d) (hcost : cost = 3 - (6 - 2 * d)) (hbud : cost ≤ σ) (hσ : σ ≤ 2) : False := by
  omega

/-- Cost of a corner region with `e = 2` (its `u`- and `v`-arcs adjacent at the degree-2 corner) and `i` interior edges: the
deficit `1 - max(κ, 0)` plus the defect `max(-κ, 0)` equals `i - 1` (with `κ = 2 - i`).  So with `σ ≤ 2` only `i ∈ {1, 2, 3}`
occur, at cost `0, 1, 2`. -/
theorem corner_cost_table (i : ℤ) :
    (1 - max (2 - i) 0) + max (i - 2) 0 = i - 1 := by
  rcases le_total (2 - i) 0 with h | h
  · rw [max_eq_right h, max_eq_left (by linarith : (0:ℤ) ≤ i - 2)]; ring
  · rw [max_eq_left h, max_eq_right (by linarith : i - 2 ≤ 0)]; ring

/-- A corner region with `e ≥ 3` boundary arcs (one adjacency at the corner, the third arc separated by interior edges on both
sides, so `i ≥ 2`) has `κ = 6 - i - 2e ≤ -2`; with the deficit `1` its cost is at least `3`. -/
theorem corner_region_three_arcs (e i : ℤ) (he : 3 ≤ e) (hi : 2 ≤ i) : 3 ≤ 1 + (-(6 - i - 2 * e)) := by linarith

/-! ## 2. No hanging discs -/

/-- A disc hanging off `u` at a cut vertex: total `6`; the marked attachment vertex gives at most `2`, the region at it whose two
arcs meet there at most `1`, every other region at most `0` (a region with one arc on `u` and `i ≤ 3` would be a 3-site of `u`;
interior regions `≤ -1`; regions with `≥ 2` separated arcs `≤ 0`).  Contradiction. -/
theorem hanging_disc_on_u (vterm creg rest : ℤ) (hv : vterm ≤ 2) (hc : creg ≤ 1) (hrest : rest ≤ 0)
    (hsum : vterm + creg + rest = 6) : False := by
  omega

/-- A disc hanging off `v`: the same count, but regions with one arc on `v` and three interior edges (shells) give `+1`; so the
hanging disc has at least three shells, hence `|v| ≥ 3 (n - P₃)` (shell arcs are disjoint, of length `≥ n - P₃`). -/
theorem hanging_disc_on_v (vterm creg shells other : ℤ) (hv : vterm ≤ 2) (hc : creg ≤ 1) (hother : other ≤ 0)
    (hsum : vterm + creg + shells + other = 6) : 3 ≤ shells := by
  omega

/-! ## 3. Disc components of `P = M ∖ N` -/

/-- **The identity `(★)`.**  A disc component `Y` attached along a path `π` of the core word with `J` junctions and `k` landing
points inside (so `P = J + k + 1` edges and `k + 1` runs) and two marked corners on `v` of `M`-degree `3 + xα`, `3 + xβ`: Euler's
formula for `Y` (total `6`), rewritten with `M`'s terms (`κ_Y(D) = κ_M(D) + s_D - 2ρ_D`, `Σ s_D = P`, `Σ ρ_D = k + 1`,
`κ_Y(corner) = κ_M(corner) + 2 = 2 - 2x`), gives `Σ κ_M + (interior vertex terms) = 2 + (P - 2J) + 2xα + 2xβ`. -/
theorem disc_component_identity (SκM V J k xα xβ : ℤ)
    (hGB : 6 = (SκM + ((J + k + 1) - 2 * (k + 1))) + V + (2 - 2 * xα) + (2 - 2 * xβ)) :
    SκM + V = 2 + ((J + k + 1) - 2 * J) + 2 * xα + 2 * xβ := by
  linarith

/-- Below an interior layer (regions with `i ≥ 7`, tops of `≤ 2` edges, two sides, so bottoms of `≥ 3` edges) the attaching path of
a disc component with `J ≥ 1` junctions has `P ≥ 3 (J - 1) + 2` edges; with `(★)` the component holds at least `J + 1` shells. -/
theorem component_below_interior_layer (S P J : ℤ) (hP : 3 * (J - 1) + 2 ≤ P) (hstar : 2 + (P - 2 * J) ≤ S) :
    J + 1 ≤ S := by
  linarith

/-- A disc component with `J = 0` junctions in its attaching path (`P ≥ 1` edges) holds at least three shells. -/
theorem component_without_junction (S P : ℤ) (hP : 1 ≤ P) (hstar : 2 + (P - 2 * 0) ≤ S) : 3 ≤ S := by
  linarith

/-- The equality case with `J = 1`: the strip count `t = J + ι` with no internal tree vertex (`ι = 0`, the cherry lemma) gives a
single region, whose interior edges are the `P = 2J = 2` edges of its attaching path: a 2-shell, impossible when `2 P₂ < n` (its
arc on `v` would be longer than `n/2`). -/
theorem strip_with_one_junction (t J ι P k : ℤ) (hJ : J = 1) (hι : ι = 0) (ht : t = J + ι) (hP : P = 2 * J)
    (hPk : P = J + k + 1) : t = 1 ∧ k = 0 ∧ P = 2 := by
  omega

/-- The single region of `strip_with_one_junction` has its `P = 2` path edges as its interior edges: `i = 2`, a 2-shell,
excluded by `2 P₂ < n` (all shells have `i ≥ 3`). -/
theorem two_shell_excluded (i P : ℤ) (hi : i = P) (hP : P = 2) (hshell3 : 3 ≤ i) : False := by
  omega

/-! ## 4. The empty rung -/

/-- With an empty rung (a vertex of degree 4 on `u`, defect `2 = σ`) every other non-shell cell is flat.  A core column with `r`
rungs (`r = 1` next to the empty rung, `r = 2` otherwise), no arc on `v` and `ℓ` landing points inside its inner edge has
`i = r + ℓ + 1` and `e = 1`; flat means `i = 4`. -/
theorem empty_rung_flat_columns (r ℓ : ℤ) (hflat : 6 - (r + ℓ + 1) - 2 * 1 = 0) : ℓ = 3 - r := by
  linarith

/-- Consequently the layer under a core with `J` columns and one empty rung has `k = Σ ℓ_C = J + 2` regions: the `J - 1`
non-empty rungs give `Σ r_C = 2 (J - 1)` rung incidences, and `ℓ_C = 3 - r_C`.  With `single_layer_fan_shells` the layer has
`k - J = 2` fan shells (over the two columns next to the empty rung). -/
theorem empty_rung_layer_count {ι : Type*} (C : Finset ι) (r ℓ : ι → ℤ) (hflat : ∀ c ∈ C, ℓ c = 3 - r c)
    (hr : ∑ c ∈ C, r c = 2 * ((C.card : ℤ) - 1)) :
    ∑ c ∈ C, ℓ c = (C.card : ℤ) + 2 := by
  have : ∑ c ∈ C, ℓ c = ∑ c ∈ C, (3 - r c) := Finset.sum_congr rfl hflat
  rw [this, Finset.sum_sub_distrib, hr]; simp; ring

/-- If some core column reached `v` next to an empty rung, the disc component containing the region at the empty rung would have
both end columns flat only if they are the two columns next to the empty rung (a column with two rungs, an arc on `v` and an edge on
the component has `i ≥ 3`, `e = 2`, `κ ≤ -1`), i.e. `J = 1` junction in its attaching path: impossible by
`strip_with_one_junction`.  The arithmetic: a non-adjacent end column costs at least `1`, more than the budget left. -/
theorem empty_rung_no_strip (rungs edges : ℤ) (hr : rungs = 2) (he : 1 ≤ edges) : 6 - (rungs + edges) - 2 * 2 ≤ -1 := by
  linarith

/-- **Pinch.**  A vertex where the core word touches `v` without an arc of a core region there has degree `≥ 4` (two edges of
the core word, two of `v`): defect `≥ 2`. With `σ ≤ 2` it is the only defect besides the two end columns' zero cost, and the
complement is a wrapped strip. -/
theorem pinch_budget (d : ℤ) (hd : 4 ≤ d) : 2 ≤ -(6 - 2 * d) := by linarith

/-! ## 5. The annular complement: levels -/

/-- Annular complement, one level: `k` regions on the core word with `J` junctions (`Σ s = J + k` top edges, `s ≤ 2`), each with
two sides and an arc on `v`: the shells are the `k - J` regions with `s = 1` (fan shells), and the core's defect is `k - J`. -/
theorem single_layer_fan_shells (k J ones twos : ℤ) (hsplit : k = ones + twos) (htop : ones + 2 * twos = J + k) :
    ones = k - J := by
  linarith

/-- The layer identity: core columns with `e = 1`, two rungs and `ℓ_C + 1` edges on the core word have `κ = 1 - ℓ_C`, so the
core's total curvature is `J - k` when the `ℓ_C` add up to `k`. -/
theorem layer_identity {ι : Type*} (C : Finset ι) (ℓ : ι → ℤ) (k : ℤ) (hk : ∑ c ∈ C, ℓ c = k) :
    ∑ c ∈ C, (6 - (2 + (ℓ c + 1)) - 2 * 1) = (C.card : ℤ) - k := by
  have : ∑ c ∈ C, (6 - (2 + (ℓ c + 1)) - 2 * 1) = ∑ c ∈ C, (1 - ℓ c) := by
    apply Finset.sum_congr rfl; intro c _; ring
  rw [this, Finset.sum_sub_distrib, hk]; simp

/-- One level of interior regions (`i ≥ 7`; `s` top edges, two sides, `b` bottom edges, `s + 2 + b ≥ 7`, `s ≤ 2`): the next level
has `k_{i+1} = Σ (b - 1) ≥ Σ (4 - s) = 4 k_i - (k_i + k_{i-1})` regions. -/
theorem level_step {ι : Type*} (L : Finset ι) (s b : ι → ℤ) (kprev knext : ℤ)
    (hint : ∀ D ∈ L, 7 ≤ s D + 2 + b D) (htop : ∑ D ∈ L, s D = (L.card : ℤ) + kprev)
    (hnext : knext = ∑ D ∈ L, (b D - 1)) :
    3 * (L.card : ℤ) - kprev ≤ knext := by
  have h1 : ∑ D ∈ L, (4 - s D) ≤ ∑ D ∈ L, (b D - 1) := by
    apply Finset.sum_le_sum; intro D hD; have := hint D hD; linarith
  have h2 : ∑ D ∈ L, (4 - s D) = 4 * (L.card : ℤ) - ∑ D ∈ L, s D := by
    rw [Finset.sum_sub_distrib]; simp; ring
  rw [h2, htop] at h1; rw [hnext]; linarith

/-- Three or more levels (two interior levels) force at least three shells: with `d_i = k_i - k_{i-1}`, `d₁ ≥ 0` (covering lemma
at the core), `d_{i+1} ≥ d_i + k_i` (`level_step`), `k₁ ≥ J ≥ 1`, the last level has `σ = d₃ ≥ 3`. -/
theorem three_levels_impossible (J k1 k2 k3 : ℤ) (hJ : 1 ≤ J) (h1 : J ≤ k1) (h2 : 3 * k1 - J ≤ k2) (h3 : 3 * k2 - k1 ≤ k3) :
    3 ≤ k3 - k2 := by
  nlinarith

/-- Two levels (one interior level): `σ = k₂ - k₁ ≥ 2 k₁ - J`; with `σ ≤ 2` and `1 ≤ J ≤ k₁` only `(J, k₁) = (1, 1)` (one interior
region, `σ ∈ {1, 2}`) and `(J, k₁) = (2, 2)` (two interior regions with `i = 7`, `k₂ = 4`, `σ = 2`) remain. -/
theorem two_levels_cases (J k1 k2 : ℤ) (hJ : 1 ≤ J) (h1 : J ≤ k1) (h2 : 3 * k1 - J ≤ k2) (hσ : k2 - k1 ≤ 2) :
    (J = 1 ∧ k1 = 1) ∨ (J = 2 ∧ k1 = 2 ∧ k2 = 4) := by
  omega

/-- In the case `(J, k₁) = (1, 1)` the interior region has `s = 2`, its two sides are one edge counted twice, and its bottom is the
closed inner word with one junction and `k₂` landing points (`b = k₂ + 1` edges): `i = 5 + k₂ ≥ 7` and `σ = k₂ - 1 ≤ 2` leave
`k₂ ∈ {2, 3}`, `i ∈ {7, 8}`. -/
theorem one_interior_region (k2 i : ℤ) (hi : i = 2 + 2 + (k2 + 1)) (h7 : 7 ≤ i) (hσ : k2 - 1 ≤ 2) :
    (k2 = 2 ∧ i = 7) ∨ (k2 = 3 ∧ i = 8) := by
  omega

/-! ## 6. C(6): the level recursion gives no bound -/

/-- In C(6) an interior region needs only `i ≥ 6`: the same count gives `k_{i+1} ≥ 2 k_i - k_{i-1}`, i.e. the differences
`d_i = k_i - k_{i-1}` do not decrease but need not grow. -/
theorem level_step_c6 {ι : Type*} (L : Finset ι) (s b : ι → ℤ) (kprev knext : ℤ)
    (hint : ∀ D ∈ L, 6 ≤ s D + 2 + b D) (htop : ∑ D ∈ L, s D = (L.card : ℤ) + kprev)
    (hnext : knext = ∑ D ∈ L, (b D - 1)) :
    2 * (L.card : ℤ) - kprev ≤ knext := by
  have h1 : ∑ D ∈ L, (3 - s D) ≤ ∑ D ∈ L, (b D - 1) := by
    apply Finset.sum_le_sum; intro D hD; have := hint D hD; linarith
  have h2 : ∑ D ∈ L, (3 - s D) = 3 * (L.card : ℤ) - ∑ D ∈ L, s D := by
    rw [Finset.sum_sub_distrib]; simp; ring
  rw [h2, htop] at h1; rw [hnext]; linarith

/-- Consequently the C(6) analogue of `three_levels_impossible` fails: for every depth `h` the constant level sizes `k_i = J`
(every interior region `(s, b) = (2, 2)`, `i = 6`, flat) satisfy the recursion with `k_h - k_{h-1} = 0` fan shells.  Curvature alone
does not bound the depth of a C(6) annular complement (report §3.4). -/
theorem c6_flat_levels (J : ℤ) (h : ℕ) (k : ℕ → ℤ) (hk : ∀ i, k i = J) :
    (∀ i, 1 ≤ i → i < h → 2 * k i - k (i - 1) ≤ k (i + 1)) ∧ k h - k (h - 1) = 0 := by
  refine ⟨fun i _ _ => by rw [hk, hk, hk]; linarith, by rw [hk, hk]; ring⟩

/-! ## 7. Length budgets of the new shapes -/

/-- Empty-rung layers: `J` straddlers with bottoms `≥ n - P₄` and two fan shells with bottoms `≥ n - P₃` inside `|v| ≤ L` give
`J (n - P₄) ≤ L - 2 (n - P₃)`. -/
theorem empty_rung_length (J a b L V : ℤ) (hv : V ≤ L) (hsum : J * b + 2 * a ≤ V) : J * b ≤ L - 2 * a := by
  linarith

/-- Wrapped strips: no uncovered part; two end shells (`≥ n - P₃`) and `t - 2` middle regions (`≥ n - P₄ ≥ 1`) give
`(t - 2) (n - P₄) ≤ L - 2 (n - P₃)`, the strip budget with `U = 0`. -/
theorem wrapped_strip_length (t a b L V : ℤ) (hv : V ≤ L) (hsum : 2 * a + (t - 2) * b ≤ V) : (t - 2) * b ≤ L - 2 * a := by
  linarith

/-- Strip cores: `|w| = U + Σ |π_s| ≤ λ + t P₂` (each `π_s` is at most two pieces). -/
theorem strip_core_length (U lam t P2 W : ℤ) (hU : U ≤ lam) (hpi : W - U ≤ t * P2) : W ≤ lam + t * P2 := by
  linarith

end ACResearch.Round46.ExactS
