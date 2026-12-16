import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 47, track exact: counting steps of the independent check of Theorem S (research/round-47-exact.md §1)

Round 46 (`ACResearch.Round46.ExactS`) formalised the counting core of Theorem S, with two reduction steps left at sketch level
(mixed levels; the exclusion of a complement region with two runs on the core word `w`).  The second reading in
research/round-47-exact.md re-derives every local Gauss–Bonnet identity from the cell-by-cell bookkeeping of the cut-off disc (the
degree and edge changes of each cell when a sub-diagram is cut out of `M`).  This file contains the arithmetic of those
re-derivations:

* `cutoff_identity`, `two_runs_excluded`, `two_runs_excluded_junction_corner`, `two_runs_excluded_two_junction_corners`:
  a complement region `Q` meeting `w` in two runs cuts off a disc `Z` between `w` and `Q`; Gauss–Bonnet for `Z` in `M`'s terms gives
  `Σ κ_M = 2 + (P - 2J) + G` with `G ≥ 1` edges of `Q` on `∂Z` (corners at landing points), and the variants with one or two corners
  at junctions; with `P ≥ 2J` (covering lemma) the right side is positive, but `Z` has no shell: contradiction (the sketched step);
* `star_with_landed_junctions`: `(★)` when `ℓ` junctions inside `π` carry a landing edge: `#shells ≥ 2 + (P - 2J) + 2xα + 2xβ + 2ℓ`;
* `mixed_level_shells`, `mixed_level_excluded`: below a block of `a ≥ 1` interior level-1 regions flanked by regions reaching `v`
  the disc component has `J = a + 1` junctions and `P ≥ 3a + 2` path edges, hence at least `a + 2 ≥ 3` shells (the other sketched
  step, with the parametrisation made explicit; Round 46's `component_below_interior_layer` with `J = a + 1`);
* `empty_rung_disc_identity`: the disc under an empty rung `y` (attaching path `e_L e_R` through `y`) has region-plus-vertex sum
  exactly `2`, so it holds both shells, and its end-corner analysis forces it to be one region, a 2-shell;
* `pinch_identity`: a pinch vertex `y` of degree 4 (both corners of the cut disc) gives `Σ κ_M + V = 2 + (P - 2J)`;
* `caseA_budget`: one disc component with two shells, two end columns of defect `≥ 1` each and the budget `σ = 2` force every
  slack to vanish;
* `bead_shared_corner_region`: a bead whose two corner angles lie in one region `D` with `e(D) ≥ 3`, `i(D) ≥ 1` has `≥ 3` shells;
* `level_two_consistency`: the defect of the core (`k₁ - J`) plus that of the interior level (`Σ (i - 6)`) equals the number
  `k₂ - k₁` of fan shells (an independent check of the level bookkeeping);
* `layer_sides_single_edge`: a disc component between two consecutive layer regions has `J = 1` and is excluded;
* σ = 3 (Round 46 §4, completed at the counting level): `two_levels_cases_sigma3`, `three_levels_sigma3`, `four_levels_sigma3`,
  `mixed_level_sigma3` (one interior region, a new budget-3 shape), `hanging_disc_on_v_sigma3` (a "bubble": a disc hanging off `v`
  with exactly three shells, a new budget-3 shape), `corner_degree_three_sigma3` (a bead corner of degree 3 with three shells).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round47.ExactCheck

open Finset

/-! ## 1. The two-runs exclusion (Round 46 §1.6 sketch, written out) -/

/-- **Cut-off disc identity.**  A region `Q` of the complement meets `w` in two runs; the disc `Z` between `w` and `Q` is bounded
by an arc `π` of `w` (`P = J + k + 1` edges: `J` junctions and `k` landing points strictly inside) and a path of `G` edges of `Q`.
Cell by cell: a region `D ⊂ Z` has `κ_Z = κ_M + s_D - 2ρ_D - g_D` (`s_D` path edges in `ρ_D` runs, `g_D` edges on `Q`), so
`Σ κ_Z(regions) = SκM + P - 2(k+1) - G`; junctions of `M`-degree 3 are straddled (deleted in `Z`); the two corners (landing points,
`M`-degree `3 + z`) have `κ_Z = κ_M + 2`; all other vertices keep their term.  With `V` the sum of the `M`-terms of all vertices of
`Z` except the straddled junctions, Gauss–Bonnet (`= 6`) gives `SκM + V = 2 + (P - 2J) + G`. -/
theorem cutoff_identity (SκM V P J k G : ℤ) (hP : P = J + k + 1)
    (hGB : 6 = (SκM + P - 2 * (k + 1) - G) + 4 + V) :
    SκM + V = 2 + (P - 2 * J) + G := by
  subst hP; linarith

/-- With the covering lemma (`P ≥ 2J`; for `J = 0` simply `P ≥ 1 ≥ 0`) and `G ≥ 1`, the identity is positive; but `Z` has no
edge on `v`, so no shell: every region and vertex term is `≤ 0`.  Contradiction: no complement region meets `w` in two runs. -/
theorem two_runs_excluded (SκM V P J G : ℤ) (hcov : 2 * J ≤ P) (hG : 1 ≤ G)
    (hid : SκM + V = 2 + (P - 2 * J) + G) (hS : SκM ≤ 0) (hV : V ≤ 0) : False := by
  linarith

/-- The same when one corner of `Z` is a junction (a landing at a junction: `M`-degree `4 + z`, `κ_Z = κ_M + 4`); then the first
part of `π` is a whole column, `P ≥ 2J + 1` with `J` the junctions strictly inside, and the identity reads
`SκM + V = (P - 2J) + G`. -/
theorem two_runs_excluded_junction_corner (SκM V P J k G : ℤ) (hP : P = J + k + 1) (hcov : 2 * J + 1 ≤ P) (hG : 1 ≤ G)
    (hGB : 6 = (SκM + P - 2 * (k + 1) - G) + 6 + V) (hS : SκM ≤ 0) (hV : V ≤ 0) : False := by
  subst hP; linarith

/-- Both corners at junctions: `κ_Z = κ_M + 4` at each, `P ≥ 2(J + 1)`; the identity reads `SκM + V = P - 2J - 2 + G`. -/
theorem two_runs_excluded_two_junction_corners (SκM V P J k G : ℤ) (hP : P = J + k + 1) (hcov : 2 * (J + 1) ≤ P)
    (hG : 1 ≤ G) (hGB : 6 = (SκM + P - 2 * (k + 1) - G) + 8 + V) (hS : SκM ≤ 0) (hV : V ≤ 0) : False := by
  subst hP; linarith

/-! ## 2. `(★)` with landed junctions, and the mixed level (Round 46 §1.6 sketch, written out) -/

/-- `(★)` for a disc component `Y` attached along `π` (`P = J + k + 1` edges) with `ℓ` of its `J` inner junctions carrying a
landing edge of `Y` (`M`-degree 4, not straddled: `ρ` counts `k + 1 + ℓ` runs, and the landed junction keeps its vertex with
`κ_Y = κ_M + 2`), corners of `M`-degree `3 + xα`, `3 + xβ` (`κ_Y = κ_M + 2`).  With `SκM` the region terms and `V` the `M`-terms of
all vertices of `Y` except corners and straddled junctions (landed junctions included, `-2` each), Gauss–Bonnet gives the identity,
and hence `#shells ≥ 2 + (P - 2J) + 2xα + 2xβ + 2ℓ` when `V ≤ -2ℓ`. -/
theorem star_with_landed_junctions (SκM V P J k ℓ xα xβ : ℤ) (hP : P = J + k + 1)
    (hGB : 6 = (SκM + P - 2 * (k + 1 + ℓ)) + (2 - 2 * xα) + (2 - 2 * xβ) + (V + 2 * ℓ)) :
    SκM + V = 2 + (P - 2 * J) + 2 * xα + 2 * xβ := by
  subst hP; linarith

/-- Consequence: with the landed junctions' own terms `-2` each inside `V` and all other vertex terms `≤ 0`, the region sum, hence
the number of shells, is at least `2 + (P - 2J) + 2xα + 2xβ + 2ℓ`; with `P ≥ 2J` and `ℓ ≥ 1` at least four shells. -/
theorem landed_junction_needs_four (shells SκM V P J ℓ xα xβ : ℤ) (hcov : 2 * J ≤ P) (hx : 0 ≤ xα ∧ 0 ≤ xβ) (hℓ : 1 ≤ ℓ)
    (hV : V ≤ -2 * ℓ) (hid : SκM + V = 2 + (P - 2 * J) + 2 * xα + 2 * xβ) (hsh : SκM ≤ shells) : 4 ≤ shells := by
  linarith

/-- **Mixed level.**  A maximal block of `a ≥ 1` consecutive level-1 regions that do not reach `v` (interior, `i ≥ 7`, one run of
`s ≤ 2` edges on `w`, two single-edge sides, hence `≥ 3` bottom edges) between level-1 regions `R_L`, `R_R` that reach `v`: the
disc component below is attached along `(R_L's lower boundary, ≥ 1 edge) + (the a bottoms, ≥ 3 each) + (R_R's, ≥ 1)`, with the
`a + 1` lower ends of the sides as junctions.  `(★)` with `P ≥ 3a + 2`, `J = a + 1` gives at least `a + 2` shells. -/
theorem mixed_level_shells (a P J shells : ℤ) (hJ : J = a + 1) (hP : 3 * a + 2 ≤ P)
    (hstar : 2 + (P - 2 * J) ≤ shells) : a + 2 ≤ shells := by
  subst hJ; linarith

/-- So a mixed level needs at least three shells (`a ≥ 1`): excluded when `σ ≤ 2`. -/
theorem mixed_level_excluded (a P J shells : ℤ) (ha : 1 ≤ a) (hJ : J = a + 1) (hP : 3 * a + 2 ≤ P)
    (hstar : 2 + (P - 2 * J) ≤ shells) (hσ : shells ≤ 2) : False := by
  have := mixed_level_shells a P J shells hJ hP hstar; linarith

/-! ## 3. Empty rung, pinch, the budget of a strip -/

/-- **Empty rung, some column reaching `v`.**  The disc `Y` under the empty rung `y` is attached along `e_L e_R` through `y`
(`M`-degree 4, kept in `Y` as a marked vertex of degree 2: `κ_Y(y) = κ_M(y) + 4 = 2`); the region `X` at `y` has
`κ_Y(X) = κ_M(X) - 2` (`e_L`, `e_R` become two boundary arcs: `i` drops by 2, `e` grows by 2); the corners `p_L`, `p_R` on `v`
have `κ_Y = κ_M + 2`; every other cell keeps its term (`SκM` = the other regions, `V` = the other vertices with the corners).  Gauss–Bonnet: the regions of `Y` plus the vertices other than `y` sum to exactly `2`. -/
theorem empty_rung_disc_identity (SκM κX V κy : ℤ) (hy : κy = -2)
    (hGB : 6 = SκM + (κX - 2) + (κy + 4) + 4 + V) : SκM + κX + V = 2 := by
  subst hy; linarith

/-- **Pinch.**  `P` cut at the pinch vertex `y` (`M`-degree 4, both corners of the cut disc, `κ_Y = 2` each, so the two corner
terms are `κ_M(y) + 6`): with `P = J + k + 1` path edges the identity is `SκM + V = 2 + (P - 2J)` (`V` without `y`). -/
theorem pinch_identity (SκM V P J k κy : ℤ) (hP : P = J + k + 1) (hy : κy = -2)
    (hGB : 6 = (SκM + P - 2 * (k + 1)) + (κy + 6) + V) : SκM + V = 2 + (P - 2 * J) := by
  subst hP; subst hy; linarith

/-- **Case A budget.**  One disc component with `S ≥ 2 + slack` shells (`slack ≥ 0` collects `P - 2J`, the corner and the
internal defects), two end columns of defect `≥ 1` each (or one wrapped column of defect `≥ 2`), all defects together equal to the
number of shells (`defect_budget`), and `σ ≤ 2`: then `S = 2`, `slack = 0`, and the end columns have defect exactly `1` each. -/
theorem caseA_budget (S slack dL dR rest : ℤ) (hS : 2 + slack ≤ S) (hslack : 0 ≤ slack) (hL : 1 ≤ dL) (hR : 1 ≤ dR)
    (hrest : 0 ≤ rest) (hbud : dL + dR + slack + rest = S) (hσ : S ≤ 2) :
    S = 2 ∧ slack = 0 ∧ dL = 1 ∧ dR = 1 ∧ rest = 0 := by
  refine ⟨by linarith, by linarith, by linarith, by linarith, by linarith⟩

/-- Between two consecutive regions of a layer the disc component (if any) has one junction (the lower end of their common side)
and two path edges at least; with two shells the strip count gives one region with two interior edges, a 2-shell. -/
theorem layer_sides_single_edge (J P t : ℤ) (hJ : J = 1) (hP : P = 2 * J) (ht : t = J) : t = 1 ∧ P = 2 := by
  omega

/-! ## 4. Beads and levels -/

/-- A bead with both corner angles in one region `D` (`e(D) ≥ 3` boundary arcs, `i(D) ≥ 1`): the corners give `2 + 2`, `D` gives
`κ(D) ≤ -1`, all other non-shell cells `≤ 0`: at least three shells. -/
theorem bead_shared_corner_region (κD e i shells other : ℤ) (he : 3 ≤ e) (hi : 1 ≤ i) (hκ : κD = 6 - i - 2 * e)
    (hother : other ≤ 0) (hsum : 2 + 2 + κD + shells + other = 6) : 3 ≤ shells := by
  subst hκ; linarith

/-- **Level bookkeeping (two levels).**  Core columns with `ℓ_C` landing points (`Σ ℓ = k₁`) have total curvature `J - k₁`;
level-1 interior regions with `s` top edges (`Σ s = J + k₁`), two sides and `b` bottom edges (`Σ (b - 1) = k₂`) have total
curvature `Σ (6 - (s + 2 + b))`; the level-2 layer has `k₂ - k₁` shells (`+1`) and flat straddlers.  The total is `0`, as the annulus
identity requires: an independent consistency check of `level_step` and `single_layer_fan_shells`. -/
theorem level_two_consistency (J k1 k2 Ss Sb : ℤ) (hs : Ss = J + k1) (hb : Sb - k1 = k2) :
    (J - k1) + (6 * k1 - (Ss + 2 * k1 + Sb)) + (k2 - k1) = 0 := by
  subst hs; linarith

/-! ## 5. Budget 3 (Round 46 §4 at the counting level, completed) -/

/-- Two levels with `σ = 3`: `2k₁ - J ≤ 3`, `1 ≤ J ≤ k₁`: `(J, k₁) ∈ {(1,1), (1,2), (2,2), (3,3)}`. -/
theorem two_levels_cases_sigma3 (J k1 k2 : ℤ) (hJ : 1 ≤ J) (h1 : J ≤ k1) (h2 : 3 * k1 - J ≤ k2) (hσ : k2 - k1 ≤ 3) :
    (J = 1 ∧ k1 = 1) ∨ (J = 1 ∧ k1 = 2) ∨ (J = 2 ∧ k1 = 2) ∨ (J = 3 ∧ k1 = 3) := by
  omega

/-- Three levels with `σ = 3`: only `(J, k₁, k₂, k₃) = (1, 1, 2, 5)`. -/
theorem three_levels_sigma3 (J k1 k2 k3 : ℤ) (hJ : 1 ≤ J) (h1 : J ≤ k1) (h2 : 3 * k1 - J ≤ k2) (h3 : 3 * k2 - k1 ≤ k3)
    (hσ : k3 - k2 ≤ 3) : J = 1 ∧ k1 = 1 ∧ k2 = 2 ∧ k3 = 5 := by
  have h4 : 3 * k2 - k1 - k2 ≤ 3 := by linarith
  have h5 : 2 * (3 * k1 - J) - k1 ≤ 3 := by linarith
  omega

/-- Four levels need at least `σ ≥ 8`; so with `σ ≤ 3` at most three levels. -/
theorem four_levels_sigma3 (J k1 k2 k3 k4 : ℤ) (hJ : 1 ≤ J) (h1 : J ≤ k1) (h2 : 3 * k1 - J ≤ k2) (h3 : 3 * k2 - k1 ≤ k3)
    (h4 : 3 * k3 - k2 ≤ k4) : 8 ≤ k4 - k3 := by
  nlinarith

/-- A mixed level with `σ = 3`: `a + 2 ≤ 3` leaves exactly one interior level-1 region (`a = 1`), with a disc component of exactly
three shells below it (`P = 5`, `J = 2`): a budget-3 shape that is not "a σ = 2 shape plus one defect". -/
theorem mixed_level_sigma3 (a P J shells : ℤ) (ha : 1 ≤ a) (hJ : J = a + 1) (hP : 3 * a + 2 ≤ P)
    (hstar : 2 + (P - 2 * J) ≤ shells) (hσ : shells ≤ 3) : a = 1 ∧ P = 5 ∧ shells = 3 := by
  subst hJ; omega

/-- A disc hanging off `v` (a "bubble") exists at `σ = 3`: the count `vterm + creg + shells + other = 6` with `vterm ≤ 2`,
`creg ≤ 1`, `other ≤ 0` and three shells forces equality everywhere (attachment vertex of degree 2 in the disc, its corner region
with `κ = 1`, every other cell flat). -/
theorem hanging_disc_on_v_sigma3 (vterm creg shells other : ℤ) (hv : vterm ≤ 2) (hc : creg ≤ 1) (hother : other ≤ 0)
    (hsum : vterm + creg + shells + other = 6) (hσ : shells ≤ 3) :
    shells = 3 ∧ vterm = 2 ∧ creg = 1 ∧ other = 0 := by
  omega

/-- A bead corner of degree 3 costs `3 - (6 - 2·3) = 3`: possible at `σ = 3`, and then it is the bead's only cost. -/
theorem corner_degree_three_sigma3 (cost rest σ : ℤ) (hcost : cost = 3 - (6 - 2 * 3)) (hrest : 0 ≤ rest)
    (hbud : cost + rest = σ) (hσ : σ ≤ 3) : σ = 3 ∧ rest = 0 := by
  omega

end ACResearch.Round47.ExactCheck
