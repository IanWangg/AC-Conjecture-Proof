import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 51, track exact: the counting behind bead tilings, Lemma S0 and Lemma 1L′ (research/round-51-exact.md §1–§2)

Setting (Rounds 45–50): `W` C(7), not P3, `2P₂ < n`; `u` strongly reduced; `v` Dehn-reduced; `M` a reduced annular diagram for
`(u, v)` with exactly three v-shells.  Curvature `κ(x) = 6 - 2 d(x)` for a vertex and `κ(D) = 6 - i(D) - 2 e(D)` for a region; the
defect of a cell is `-κ`.  A *bead* is a disc of `M` with boundary `α β⁻¹` (`α ⊂ u`, `β ⊂ v`) and corners `p, q`; `Σ_B κ_B = 6`.
The diagram facts (which faces lie around which vertex) are proved on paper in the report; this file checks the arithmetic:

* `bead_identity`, `bead_budget_le`, `bead_no_shell_flat` — the per-bead budget (BB): the doubled tile costs of a bead are at most
  twice its number of shells (Round 47's bead identity, both corners of degree 2);
* `wild_corner_identity`, `wild_corner_degree_three`, `wild_corner_needs_three` — a wild corner (bead-degree `≥ 3`) at `σ ≤ 3`;
* `corner_side_penalty` — the corner analogue of Lemma Col;
* `sector_euler`, `sector_single_region`, `S0_edges` — Lemma S0 (one arc, remaining budget `< 4`);
* `flat_utile_edges`, `onelayer_middle`, `onelayer_end`, `onelayer_single`, `onelayer_closed` — the edge counts of Lemma 1L′;
* `edge_count_end_side` — at full budget a column-like side has at most one edge below its junction;
* `sigma4_vertices` — the vertex lemma at `σ = 4` (at most two vertices of degree 4, or one of degree 5).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round51.ExactBead

/-- **Bead identity** (Round 47 §1.3, both corners of bead-degree 2): `6 = κ(p) + κ(q) + s + κ(D_p) + κ(D_q) - D` with
`κ(p) = κ(q) = 2`, `κ(D_p) = 2 - i_p`, `κ(D_q) = 2 - i_q` gives `s = (i_p - 1) + (i_q - 1) + D`. -/
theorem bead_identity (s ip iq D : ℤ) (h : 6 = 2 + 2 + s + (2 - ip) + (2 - iq) - D) :
    s = (ip - 1) + (iq - 1) + D := by
  omega

/-- **Per-bead budget (BB).**  Every doubled tile cost of a bead is at most twice the defect it stands for, so the doubled costs
of a bead sum to at most `2 s(B)`. -/
theorem bead_budget_le (s ip iq D tileCost : ℤ) (hs : s = (ip - 1) + (iq - 1) + D) (_hD : 0 ≤ D)
    (hcost : tileCost ≤ 2 * (ip - 1) + 2 * (iq - 1) + 2 * D) : tileCost ≤ 2 * s := by
  omega

/-- A bead without shells is flat: both corner regions have `i = 1` and every other cell has defect `0`. -/
theorem bead_no_shell_flat (ip iq D : ℤ) (hip : 1 ≤ ip) (hiq : 1 ≤ iq) (hD : 0 ≤ D)
    (hs : 0 = (ip - 1) + (iq - 1) + D) : ip = 1 ∧ iq = 1 ∧ D = 0 := by
  omega

/-- **Wild corner.**  A corner `p` of bead-degree `d ≥ 3` (no region holds both boundary edges at `p`) and a corner `q` of
bead-degree 2: `6 = (6 - 2d) + 2 + s + (2 - i_q) - D`, i.e. `s = 2d - 4 + i_q + D`. -/
theorem wild_corner_identity (s d iq D : ℤ) (h : 6 = (6 - 2 * d) + 2 + s + (2 - iq) - D) :
    s = 2 * d - 4 + iq + D := by
  omega

/-- At `σ ≤ 3` a wild corner has bead-degree exactly 3, the other corner region has `i_q = 1` and the bead is otherwise flat. -/
theorem wild_corner_degree_three (s d iq D : ℤ) (hd : 3 ≤ d) (hiq : 1 ≤ iq) (hD : 0 ≤ D) (hs : s ≤ 3)
    (h : s = 2 * d - 4 + iq + D) : d = 3 ∧ iq = 1 ∧ D = 0 ∧ s = 3 := by
  omega

/-- A wild corner needs all three shells in its bead (doubled cost 6 = `2 s(B)`). -/
theorem wild_corner_needs_three (s d iq D : ℤ) (hd : 3 ≤ d) (hiq : 1 ≤ iq) (hD : 0 ≤ D)
    (h : s = 2 * d - 4 + iq + D) : 3 ≤ s := by
  omega

/-- **Corner side (Col for DL / DR).**  A corner region with `i = 1` whose neighbour at a degree-3 junction is not a column: the
lower end of its single side edge has the four edges (side, the neighbour's first inner edge, two `α`-edges), defect `≥ 2`. -/
theorem corner_side_penalty (d : ℤ) (hd : 4 ≤ d) : 4 ≤ 2 * (2 * d - 6) := by
  omega

/-- **Lemma S0, the Euler count of a sector disc.**  `Z` is the disc below a sector path `Π` (`P` edges, a single arc, one region
`R` below it), bounded by `Π` and an `α`-arc; the two ends of `Π` lose `o₀, o₁ ≥ 1` edges outside `Z`.  With `κ_Z(R) = κ_M(R) + P - 2`
and `κ_Z(x) = κ_M(x) + 2 o(x)` at the ends, `Σ_Z κ_Z = 6` gives the total `M`-defect of `Z` (ends included):
`D_Z = P - 4 + 2 (o₀ - 1) + 2 (o₁ - 1)`. -/
theorem sector_euler (P o0 o1 DZ : ℤ) (h : 6 = -DZ + (P - 2) + 2 * o0 + 2 * o1) :
    DZ = P - 4 + 2 * (o0 - 1) + 2 * (o1 - 1) := by
  omega

/-- **Lemma S0.**  If `Z = {R}` with `∂R = Π μ` (one `α`-run), then `R` has `i = P`, `e = 1` and defect `P - 4`; with the remaining
doubled budget `r < 4` (no extra edge at the ends) the defect is `≤ 1`, so `P ∈ {4, 5}`. -/
theorem sector_single_region (P r : ℤ) (hR : 0 ≤ P - 4) (hr : r < 4) (hbud : 2 * (P - 4) ≤ r) : P = 4 ∨ P = 5 := by
  omega

/-- In Lemma S0 a closed `Π` (`μ` empty) would make `R` interior with `i = P ≤ 5 < 7`: impossible under C(7). -/
theorem S0_edges (P : ℤ) (hP : P ≤ 5) (hC7 : 7 ≤ P) : False := by
  omega

/-- **Lemma 1L′, flat u-tiles.**  At full budget a region below `Γ` is a u-tile with one `α`-run and `i = 4`; its interior edges are
its arc (`a` edges) and its down-edges (`g ∈ {0, 1, 2}` single edges). -/
theorem flat_utile_edges (i e a g : ℤ) (he : e = 1) (hflat : 6 - i - 2 * e = 0) (hi : i = a + g) : a = 4 - g := by
  omega

/-- A middle arc (two down-edges) has exactly 2 edges. -/
theorem onelayer_middle (a : ℤ) (h : a + 2 = 4) : a = 2 := by omega

/-- An end arc of a sector (one down-edge) has exactly 3 edges. -/
theorem onelayer_end (a : ℤ) (h : a + 1 = 4) : a = 3 := by omega

/-- A sector with a single arc (`t = 0`) has exactly 4 edges. -/
theorem onelayer_single (a : ℤ) (h : a + 0 = 4) : a = 4 := by omega

/-- A closed `Γ` with `t ≥ 1` attachment points has exactly `2t` edges (every arc has two down-edges, counted with the region on
both sides of the single down-edge when `t = 1`). -/
theorem onelayer_closed (t a : ℤ) (_ht : 1 ≤ t) (h : a + 2 = 4) : t * a = 2 * t := by
  have : a = 2 := by omega
  subst this; ring

/-- At full budget the end arc of a sector consists of the column-like side below its junction (`k` edges, each internal vertex an
attachment point, so the end arc is the lowest side edge alone when `k ≥ 2`): `1 = 3` is impossible, so `k ≤ 1`. -/
theorem edge_count_end_side (k a : ℤ) (_hk : 2 ≤ k) (ha : a = 1) (hend : a + 1 = 4) : False := by
  omega

/-- **Vertex lemma at `σ = 4`.**  The non-shell defects sum to 4: a vertex of degree `d` has defect `2d - 6`, so either all
vertices have degree `≤ 4` with at most two of degree 4, or one vertex has degree 5 and all others degree 3. -/
theorem sigma4_vertices (d1 d2 rest : ℤ) (h1 : 4 ≤ d1) (h2 : 4 ≤ d2) (hrest : 0 ≤ rest)
    (htot : (2 * d1 - 6) + (2 * d2 - 6) + rest = 4) : d1 = 4 ∧ d2 = 4 ∧ rest = 0 := by
  omega

theorem sigma4_degree_five (d rest : ℤ) (hd : 5 ≤ d) (hrest : 0 ≤ rest) (htot : (2 * d - 6) + rest = 4) :
    d = 5 ∧ rest = 0 := by
  omega

theorem sigma4_no_three (d1 d2 d3 rest : ℤ) (h1 : 4 ≤ d1) (h2 : 4 ≤ d2) (h3 : 4 ≤ d3) (hrest : 0 ≤ rest)
    (htot : (2 * d1 - 6) + (2 * d2 - 6) + (2 * d3 - 6) + rest = 4) : False := by
  omega

/-! ### Counts in the proof of Lemma 1L' (report section 2.2)

`pocket_*`: a disc `P` cut off by an interior path `γ` of `k ≥ 1` edges (the cut) and an arc of `u`, all of whose regions and
vertices are flat or negatively curved in `M` (`S ≤ 0`).  Euler for `P` gives `Σ_P κ_P = 6`; the difference `Σ_P κ_P − Σ_P κ_M`
comes only from the cut: each cut edge `+1` to its region, `−2` per cut run (every cut edge is its own run: `2m − k` for `m`
merges with `u`-runs at the two ends) and `+2` per end vertex that is not merged (`2(2 − m)`), in all `4 − k`. -/
theorem pocket_difference (k m : ℤ) : (k - 2 * (k - m)) + 2 * (2 - m) = 4 - k := by ring

theorem pocket_impossible (k S : ℤ) (hk : 1 ≤ k) (hS : S ≤ 0) (hP : 6 = S + (4 - k)) : False := by omega

/-- The layer below `Π` is a forest whose inner vertices have degree 3: `V_int = #leaves − 2c` for `c` components.  With the
Euler value `V_int = q − 1 − t` (open sector, `t` attachment leaves, `q − 1` leaves on `u`) this forces `c = t`; the same holds
for the closed layer (`V_int = q − t`, `t + q` leaves). -/
theorem forest_components (Vi q t c : ℤ) (heuler : Vi = q - 1 - t) (hforest : Vi = (t + (q - 1)) - 2 * c) : c = t := by
  omega

theorem forest_components_closed (Vi q t c : ℤ) (heuler : Vi = q - t) (hforest : Vi = (t + q) - 2 * c) : c = t := by
  omega

theorem sum_ge_length : ∀ (l : List ℕ), (∀ x ∈ l, 1 ≤ x) → l.length ≤ l.sum
  | [], _ => by simp
  | (y :: l), h => by
    have hy : 1 ≤ y := h y (by simp)
    have ih := sum_ge_length l (fun z hz => h z (by simp [hz]))
    simp only [List.sum_cons, List.length_cons]
    omega

/-- Every component has at least one attachment leaf and the `c = t` components have `t` attachment leaves in all (the list of
the components' attachment-leaf numbers has sum = length), so each component has exactly one. -/
theorem one_attachment_each : ∀ (l : List ℕ), (∀ x ∈ l, 1 ≤ x) → l.sum = l.length → ∀ x ∈ l, x = 1
  | [], _, _, x, hx => by simp at hx
  | (y :: l), hpos, hsum, x, hx => by
    have hy : 1 ≤ y := hpos y (by simp)
    have hl : ∀ z ∈ l, 1 ≤ z := fun z hz => hpos z (by simp [hz])
    have hge := sum_ge_length l hl
    simp only [List.sum_cons, List.length_cons] at hsum
    have hy1 : y = 1 := by omega
    have hl2 : l.sum = l.length := by omega
    rcases List.mem_cons.mp hx with h | h
    · rw [h]; exact hy1
    · exact one_attachment_each l hl hl2 x h

/-- Open sector at full budget: Euler `V − E + F = 1` with the boundary arcs as edges (`t` attachment points and `q − 1` vertices
`z` on `u` are the only boundary vertices, each with one interior edge), interior vertices of degree 3, and `t ≥ q − 1`
(the upper ends of the edges `h_z` are distinct attachment points): no interior vertex, `t = q − 1`. -/
theorem sector_layer (Vi Ei q t : ℤ) (hV : 0 ≤ Vi) (heuler : Vi - Ei + q = 1) (hdeg : 2 * Ei = 3 * Vi + t + (q - 1))
    (hinj : q - 1 ≤ t) : Vi = 0 ∧ t = q - 1 := by omega

/-- Closed `Γ` (annulus between `Γ` and `u`): `V − E + F = 0`, `q` vertices `z` on `u`, `t ≥ q`: no interior vertex, `t = q`. -/
theorem closed_layer (Vi Ei q t : ℤ) (hV : 0 ≤ Vi) (heuler : Vi - Ei + q = 0) (hdeg : 2 * Ei = 3 * Vi + t + q)
    (hinj : q ≤ t) : Vi = 0 ∧ t = q := by omega

/-- A flat region (`κ = 0`) with one run on `u`, `i = 4`: the arc lengths of Lemma 1L' (`g` = number of down edges on its
boundary, 0, 1 or 2). -/
theorem layer_arc_length (w g : ℤ) (hg : 0 ≤ g ∧ g ≤ 2) (h : w + g = 4) : (g = 2 ∧ w = 2) ∨ (g = 1 ∧ w = 3) ∨ (g = 0 ∧ w = 4) := by
  omega

/-- Lemma S0: the region below a sector path with no attachment point, `∂R = Π μ`, `i = |Π|`, `e = 1`; `u` has no 3-site
(`|Π| ≥ 4`) and the remaining doubled budget `r ≤ 2` bounds the doubled defect `2(|Π| − 4)`. -/
theorem S0_length (P r : ℤ) (h3 : 4 ≤ P) (hr : r ≤ 2) (hdef : 2 * (P - 4) ≤ r) : P = 4 ∨ P = 5 := by omega

end ACResearch.Round51.ExactBead

#print axioms ACResearch.Round51.ExactBead.bead_identity
#print axioms ACResearch.Round51.ExactBead.bead_budget_le
#print axioms ACResearch.Round51.ExactBead.bead_no_shell_flat
#print axioms ACResearch.Round51.ExactBead.wild_corner_identity
#print axioms ACResearch.Round51.ExactBead.wild_corner_degree_three
#print axioms ACResearch.Round51.ExactBead.wild_corner_needs_three
#print axioms ACResearch.Round51.ExactBead.corner_side_penalty
#print axioms ACResearch.Round51.ExactBead.sector_euler
#print axioms ACResearch.Round51.ExactBead.sector_single_region
#print axioms ACResearch.Round51.ExactBead.S0_edges
#print axioms ACResearch.Round51.ExactBead.flat_utile_edges
#print axioms ACResearch.Round51.ExactBead.onelayer_middle
#print axioms ACResearch.Round51.ExactBead.onelayer_end
#print axioms ACResearch.Round51.ExactBead.onelayer_single
#print axioms ACResearch.Round51.ExactBead.onelayer_closed
#print axioms ACResearch.Round51.ExactBead.edge_count_end_side
#print axioms ACResearch.Round51.ExactBead.sigma4_vertices
#print axioms ACResearch.Round51.ExactBead.sigma4_degree_five
#print axioms ACResearch.Round51.ExactBead.sigma4_no_three
#print axioms ACResearch.Round51.ExactBead.pocket_difference
#print axioms ACResearch.Round51.ExactBead.pocket_impossible
#print axioms ACResearch.Round51.ExactBead.forest_components
#print axioms ACResearch.Round51.ExactBead.forest_components_closed
#print axioms ACResearch.Round51.ExactBead.sum_ge_length
#print axioms ACResearch.Round51.ExactBead.one_attachment_each
#print axioms ACResearch.Round51.ExactBead.sector_layer
#print axioms ACResearch.Round51.ExactBead.closed_layer
#print axioms ACResearch.Round51.ExactBead.layer_arc_length
#print axioms ACResearch.Round51.ExactBead.S0_length
