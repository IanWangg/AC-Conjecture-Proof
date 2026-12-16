import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 50, track exact: the counting behind the ring / arc lemma (research/round-50-exact.md §1)

Setting (Rounds 45–49): `W` C(7), not P3, `2P₂ < n`; `u` strongly reduced (no 3-site, so every region with one boundary run on `u`
has `i ≥ 4` interior edges); `v` a Dehn-reduced partner; `M` a reduced annular diagram for `(u, v)` with exactly three
*v-shells* and no singular (bead) part.  Curvature `κ(x) = 6 - 2 d(x)` for an interior vertex and `κ(D) = 6 - i(D) - 2 e(D)` for a
region.  Round 49 (Theorem G) shows that every vertex and every non-shell region has defect `-κ ≥ 0` and that the non-shell defects
sum to exactly `3` (doubled: `6`, the tiling budget).  The diagram facts (which region lies below which edge, which vertex has an
edge going down) are on paper in §1 of the report; this file checks the arithmetic used there:

* `vertex_degree_le_four`, `at_most_one_degree_four` — the vertex lemma (V);
* `ringI_interior`, `ringI_Q_flat`, `ringI_touch` — Ring Lemma, Case I (all three junctions of degree 3);
* `ringII` — Ring Lemma, Case II (one wild junction);
* `column_side_penalty`, `flat_column_between_noncolumns`, `column_cost_budget` — the column-side lemma (Col);
* `full_budget_no_interior`, `full_budget_u_tile_flat`, `full_budget_no_degree_four`, `wedge_is_two_site`, `wedge_count`,
  `wedge_impossible` — the one-layer facts used by the two-layer / sector checks when the tiling uses the whole budget.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round50.ExactRing

/-- **Vertex lemma (V), degree bound.**  A vertex of degree `d ≥ 3` has defect `2d - 6`; all other defects are `≥ 0` and the total is
`3`.  So `d ≤ 4`. -/
theorem vertex_degree_le_four (d rest : ℤ) (_hd : 3 ≤ d) (hrest : 0 ≤ rest) (htot : (2 * d - 6) + rest = 3) : d ≤ 4 := by
  omega

/-- **Vertex lemma (V), uniqueness.**  Two vertices of degree `≥ 4` have defect `≥ 2 + 2 > 3`. -/
theorem at_most_one_degree_four (d₁ d₂ rest : ℤ) (h₁ : 4 ≤ d₁) (h₂ : 4 ≤ d₂) (hrest : 0 ≤ rest)
    (htot : (2 * d₁ - 6) + (2 * d₂ - 6) + rest = 3) : False := by
  omega

/-- **Ring Lemma, Case I.A.**  All three junctions have degree 3; the spoke end `w_j` is the degree-4 vertex (defect 2); the region
`R` below the ring lies on both sides of the fourth edge `f` and below the closed path `K` (`k ≥ 1` edges) at the lower end of `f`,
so `i(R) = 3 + 2 + k`.  If `R` is interior, C(7) gives `i(R) ≥ 7`; the budget forces `i(R) = 7`, `k = 2` and everything else flat. -/
theorem ringI_interior (k i rest : ℤ) (_hk : 1 ≤ k) (hi : i = 5 + k) (hC7 : 7 ≤ i) (hrest : 0 ≤ rest)
    (htot : 2 + (i - 6) + rest = 3) : k = 2 ∧ i = 7 ∧ rest = 0 := by
  omega

/-- **Ring Lemma, Case I.A, the region `Q` below `K`.**  `Q` is flat, touches `u` (an interior region would have defect `≥ 1`), and
its interior edges are `k₁, k₂` and the edge `g` (traversed twice): `i(Q) ≥ 4`; flatness gives `i(Q) = 4`, `e(Q) = 1`. -/
theorem ringI_Q_flat (i e : ℤ) (hi : 4 ≤ i) (he : 1 ≤ e) (hflat : 6 - i - 2 * e = 0) : i = 4 ∧ e = 1 := by
  omega

/-- **Ring Lemma, Case I.B.**  `R` touches `u` (`e ≥ 1`) with `i(R) ≥ 5` (three middles and `f` twice); with the degree-4 vertex the
budget forces `i(R) = 5`, `e(R) = 1` and everything else flat: `ρ_R = Γ_j f u′ f⁻¹`. -/
theorem ringI_touch (i e rest : ℤ) (hi : 5 ≤ i) (he : 1 ≤ e) (hrest : 0 ≤ rest)
    (htot : 2 + (i + 2 * e - 6) + rest = 3) : i = 5 ∧ e = 1 ∧ rest = 0 := by
  omega

/-- **Ring Lemma, Case II.**  One wild junction (its vertex on `v` has degree 4: defect 2).  The region `R` below the three middles
has `i(R) ≥ 5` and is interior (`i ≥ 7`, defect `≥ 1`) or touches `u` (defect `i + 2e - 6 ≥ 1`); the wild region `P` (below
`A₃⁻¹ B₁⁻¹`) has `i(P) ≥ 4`.  If `P` were interior (`i(P) ≥ 7`) the defects would exceed 3; so `P` touches `u`, is flat with
`i(P) = 4`, `e(P) = 1`, and `R` has defect exactly 1. -/
theorem ringII (dR iP eP rest : ℤ) (hdR : 1 ≤ dR) (hiP : 4 ≤ iP) (heP : 1 ≤ eP) (hrest : 0 ≤ rest)
    (htot : 2 + dR + (iP + 2 * eP - 6) + rest = 3) : dR = 1 ∧ iP = 4 ∧ eP = 1 ∧ rest = 0 := by
  omega

/-- `P` interior is impossible in Case II: defect `≥ 2 + 1 + 1`. -/
theorem ringII_P_not_interior (dR iP rest : ℤ) (hdR : 1 ≤ dR) (hiP : 7 ≤ iP) (hrest : 0 ≤ rest)
    (htot : 2 + dR + (iP - 6) + rest = 3) : False := by
  omega

/-- **Column-side lemma (Col).**  The lower end `t` of a one-edge column side at a degree-3 junction with a non-column neighbour has
the four edges (side, the neighbour's last inner edge, the column's `u`-arc, the next `u`-edge): degree `≥ 4`, doubled defect `≥ 4`. -/
theorem column_side_penalty (d : ℤ) (hd : 4 ≤ d) : 4 ≤ 2 * (2 * d - 6) := by
  omega

/-- A flat column (`i₁ = i₂ = 1`) between two non-columns at degree-3 junctions pays two penalties: `8 > 6`.  (The two lower ends are
distinct vertices: they are the two ends of the column's `u`-arc, which is nonempty.) -/
theorem flat_column_between_noncolumns (cost : ℤ) (h : cost = 2 * (1 + 1 - 2) + 4 + 4) : 6 < cost := by
  omega

/-- Doubled column cost `2(i₁ + i₂ - 2)` plus penalties, within the budget 6. -/
theorem column_cost_budget (i₁ i₂ pen : ℤ) (_h₁ : 1 ≤ i₁) (_h₂ : 1 ≤ i₂) (hpen : 0 ≤ pen)
    (hb : 2 * (i₁ + i₂ - 2) + pen ≤ 6) : i₁ + i₂ ≤ 5 := by
  omega

/-- **One-layer facts at full budget.**  If the tiling already uses the whole doubled budget 6, the rest of the diagram has defect 0.
An interior region (C(7): `i ≥ 7`) would have doubled defect `2(i - 6) ≥ 2`. -/
theorem full_budget_no_interior (tilingCost rest i : ℤ) (hfull : tilingCost = 6) (htot : tilingCost + rest = 6)
    (hC7 : 7 ≤ i) (hrest : 2 * (i - 6) ≤ rest) : False := by
  omega

/-- At full budget a region with one boundary run on `u` and `i ≥ 4` interior edges is flat: `i = 4`. -/
theorem full_budget_u_tile_flat (i : ℤ) (hi : 4 ≤ i) (hflat : 2 * (i - 4) ≤ 0) : i = 4 := by
  omega

/-- At full budget no vertex outside the tiling's own accounting has degree `≥ 4`. -/
theorem full_budget_no_degree_four (tilingCost rest d : ℤ) (hfull : tilingCost = 6) (htot : tilingCost + rest = 6)
    (hd : 4 ≤ d) (hrest : 2 * (2 * d - 6) ≤ rest) : False := by
  omega

/-- A region wedged between two consecutive regions below `Γ`, meeting them at a degree-3 vertex, has two interior edges and one run
on `u`: `κ = 6 - 2 - 2 = 2 > 0`, a 2-site of `u`, impossible for strongly reduced `u` (`i ≥ 4`). -/
theorem wedge_is_two_site (i : ℤ) (hstrong : 4 ≤ i) (hwedge : i = 2) : False := by
  omega

/-- **No wedge (Lemma 1L).**  A wedge below an attachment point: a disc with `F` flat regions (each `i = 4`, one run on `u`), `V`
interior vertices (degree 3), bounded by `k_L` edges of `D_{j-1}`, `k_R` edges of `D_j` and a `u`-arc.  Euler gives `E = F + V - 1`
interior edges; counting interior-edge ends at vertices gives `2E = 3V + (k_L - 1) + (k_R - 1) + (F - 1)`; counting the regions'
interior edge sides gives `4F = k_L + k_R + 2E`.  Then `k_L + k_R = 0`. -/
theorem wedge_count (F V E kL kR : ℤ) (hE : E = F + V - 1) (hends : 2 * E = 3 * V + (kL - 1) + (kR - 1) + (F - 1))
    (hsides : 4 * F = kL + kR + 2 * E) : kL + kR = 0 := by
  linarith

/-- Hence no wedge exists (`k_L, k_R ≥ 1`). -/
theorem wedge_impossible (F V E kL kR : ℤ) (hL : 1 ≤ kL) (hR : 1 ≤ kR) (hE : E = F + V - 1)
    (hends : 2 * E = 3 * V + (kL - 1) + (kR - 1) + (F - 1)) (hsides : 4 * F = kL + kR + 2 * E) : False := by
  have := wedge_count F V E kL kR hE hends hsides
  linarith

end ACResearch.Round50.ExactRing

#print axioms ACResearch.Round50.ExactRing.vertex_degree_le_four
#print axioms ACResearch.Round50.ExactRing.at_most_one_degree_four
#print axioms ACResearch.Round50.ExactRing.ringI_interior
#print axioms ACResearch.Round50.ExactRing.ringI_Q_flat
#print axioms ACResearch.Round50.ExactRing.ringI_touch
#print axioms ACResearch.Round50.ExactRing.ringII
#print axioms ACResearch.Round50.ExactRing.ringII_P_not_interior
#print axioms ACResearch.Round50.ExactRing.column_side_penalty
#print axioms ACResearch.Round50.ExactRing.flat_column_between_noncolumns
#print axioms ACResearch.Round50.ExactRing.column_cost_budget
#print axioms ACResearch.Round50.ExactRing.full_budget_no_interior
#print axioms ACResearch.Round50.ExactRing.full_budget_u_tile_flat
#print axioms ACResearch.Round50.ExactRing.full_budget_no_degree_four
#print axioms ACResearch.Round50.ExactRing.wedge_is_two_site
#print axioms ACResearch.Round50.ExactRing.wedge_count
#print axioms ACResearch.Round50.ExactRing.wedge_impossible
