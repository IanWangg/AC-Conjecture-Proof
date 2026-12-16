import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 52, track exact: the counting behind Lemma NF (no fold at `r ≤ 2`) (research/round-52-exact.md §1)

Setting (Rounds 45–51): `W` C(7), not P3, `2P₂ < n`; `u` strongly reduced; `v` Dehn-reduced; `M` a reduced annular diagram (or a
bead of one) for `(u, v)` with exactly `σ ≤ 3` v-shells.  Curvature `κ(x) = 6 - 2 d(x)`, `κ(D) = 6 - i(D) - 2 e(D)` (boundary runs
counted as single edges); defect `= -κ`; shells have `κ = +1`, every other cell `κ ≤ 0`.

A *fold* is an edge `ε` that is not the spoke of a degree-3 junction and has v-tiles `X`, `Y` on both sides.  The arc through
`X`, `ε`, `Y` from `v` to `v` cuts off a disc `Z` (the side without `u`), bounded by an arc `σ_Z` of `v` (the runs of the tiles
`T₁ … T_m` strictly between `Y` and `X`) and the path `π` of `k` edges of `∂X ∪ ∂Y`.  The planar facts (which cells lie in `Z`,
the far-side edges, the forest of interior edges) are proved in the report; this file checks the arithmetic:

* `pocket_vertex_term`, `pocket_formula`, `fold_pocket_sum` — the general pocket identity `Σ_Z κ_M = 6 + k - 2F` (`F` = number
  of far-side edges at the vertices of `π`), so `Σ_Z κ_M = k` for a fold (`F = 3`);
* `fold_k_bounds`, `fold_no_vertex_defect` — `2 ≤ k ≤ 3`, at most one unit of defect in `Z`, every vertex of `Z` of degree 3;
* `fold_euler`, `fold_components` — the forest of interior edges of `Z` has exactly `c = k - 2` components (with any number of
  interior regions);
* `fold_k_two` — `k = 2`: no interior edge, one region, which is a 2-site of `v` (`fold_two_site`);
* `fold_k_three_flat` — `k = 3`: all three shells in `Z`, no other defect, no interior region (one tree);
* `cherries` — a tree all of whose inner vertices have degree 3, with at least two inner vertices, has `n₂ = n₀ + 2 ≥ 2` inner
  vertices adjacent to exactly two leaves (cherries; distinct cherries are disjoint);
* `fold_k_three_cherry` — the final count: two disjoint cherries cannot both contain the single π-leaf `y`;
* `pocket_components`, `pocket_graph_vertices`, `np4_*` — Lemma NP at `σ ≤ 4` (no region with two v-runs, no bead region
  holding both corners, no disc hanging off `v`), which makes the σ = 4 tiling filter T₄ rigorous;
* `nf4_*` — the arithmetic of the sketch that folds are impossible at `σ = 4` as well (report §3.4).
* `simple_*`, `np4_simple_u_vertex` — the paths `π` are simple and meet `u` nowhere (report §1.3, simple paths; §3.1).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round52.ExactFold

/-- One vertex `y` of `π` with `f` far-side edges: if it stays a vertex of `Z` its curvature rises by `2f`; if it disappears
(degree 2 in `Z`, `merged`) its `M`-curvature `6 - 2(2 + f)` is dropped and two runs merge (`+2`); the net change is `2f` either
way. -/
theorem pocket_vertex_term (f : ℤ) : (2 * f - 2) + 2 = 2 * f := by ring

/-- **Pocket identity.**  `k` edges of `π` become boundary edges (`+1` each to their region) forming `k - g` new runs (`-2` each)
after `g` merges; the vertices contribute `2F - 2g` (`pocket_vertex_term`).  The total change is `2F - k`, so with
`Σ_Z κ_Z = 6`: `Σ_Z κ_M = 6 + k - 2F`. -/
theorem pocket_formula (k F g S : ℤ) (hZ : 6 = S + ((k - 2 * (k - g)) + (2 * F - 2 * g))) : S = 6 + k - 2 * F := by
  linarith

/-- For a fold the far-side edges are `Y`'s v-edge at `p`, `X`'s v-edge at `q` and `ε` at `z` (`F = 3`): `Σ_Z κ_M = k`.
(For Lemma NP's pocket and for the pocket of Lemma 1L′ (b), `F = 2`: `Σ κ_M = 2 + k`.) -/
theorem fold_pocket_sum (k S : ℤ) (h : S = 6 + k - 2 * 3) : S = k := by linarith

/-- `Σ_Z κ_M = s_Z - D_Z` (`s_Z` shells in `Z`, `D_Z ≥ 0` the defect of all other cells of `Z`, charged or not), `s_Z ≤ 3`,
and `π` has at least one edge on `X` and one on `Y`: `2 ≤ k ≤ 3` and `D_Z ≤ 1`. -/
theorem fold_k_bounds (k s D : ℤ) (hk : 2 ≤ k) (hs : s ≤ 3) (hD : 0 ≤ D) (h : s - D = k) :
    k ≤ 3 ∧ D ≤ 1 ∧ s ≥ 2 := by
  omega

/-- A vertex of degree `d ≥ 4` has defect `2d - 6 ≥ 2 > 1`: every vertex of `Z` (including `p`, `q`, `z` and the vertices of
`π`) has degree 3, so every junction in `σ_Z ∪ {p, q}` is a degree-3 junction. -/
theorem fold_no_vertex_defect (d D : ℤ) (hd : 4 ≤ d) (hD : 2 * d - 6 ≤ D) (hD1 : D ≤ 1) : False := by
  omega

/-- **Euler and degrees in `Z`.**  `m` v-tiles and `nI` interior regions; the boundary of `Z` is a cycle; the interior edges
have `3 Vi` ends at the inner vertices (degree 3) and one end at each of the `m - 1` junction vertices of `σ_Z` and at each of
the `k - 2` vertices of `π` other than `p`, `q`, `z`. -/
theorem fold_euler (Vi Ei m nI k : ℤ) (heuler : Vi - Ei + (m + nI) = 1) (hdeg : 2 * Ei = 3 * Vi + (m - 1) + (k - 2)) :
    Vi = m + 2 * nI - k + 1 ∧ Ei = 2 * m + 3 * nI - k := by
  omega

/-- **Components.**  The graph `G` of interior edges has `Vi + (m - 1) + (k - 2)` vertices and `Ei` edges; its bounded faces are
exactly the interior regions (a cycle of `G` bounds a disc whose regions miss `∂Z`), so `Ei - V + c = nI`: `c = k - 2`. -/
theorem fold_components (Vi Ei m nI k c : ℤ) (heuler : Vi - Ei + (m + nI) = 1)
    (_hdeg : 2 * Ei = 3 * Vi + (m - 1) + (k - 2)) (hcyc : Ei - (Vi + (m - 1) + (k - 2)) + c = nI) : c = k - 2 := by
  omega

/-- **`k = 2`.**  `c = 0`, so `G` has no vertex: `m = 1` and `nI = 0`; the single region `T₁` is bounded by its v-run and the two
edges of `π`. -/
theorem fold_k_two (Vi Ei m nI : ℤ) (hm : 1 ≤ m) (hnI : 0 ≤ nI) (_hVi : 0 ≤ Vi)
    (heuler : Vi - Ei + (m + nI) = 1) (hdeg : 2 * Ei = 3 * Vi + (m - 1) + (2 - 2))
    (hnoV : Vi + (m - 1) + (2 - 2) = 0) : m = 1 ∧ nI = 0 ∧ Vi = 0 ∧ Ei = 0 := by
  omega

/-- A region of `v` with one run and `i ≤ 2` interior edges is a 2-site: its run has length `ℓ ≥ n - P₂`; with `2 P₂ < n` this is
more than half a relator, so `v` is not Dehn-reduced. -/
theorem fold_two_site (n P2 l : ℤ) (hP : 2 * P2 < n) (hl : n - P2 ≤ l) (hDehn : 2 * l ≤ n) : False := by
  omega

/-- **`k = 3`.**  `s_Z - D_Z = 3` with `s_Z ≤ 3`: all three shells lie in `Z` and every other cell of `Z` is flat; in particular
there is no interior region (an interior region has defect `≥ 1`), so `G` is one tree (`c = 1`) with `m` leaves. -/
theorem fold_k_three_flat (s D nI : ℤ) (hs : s ≤ 3) (hD : 0 ≤ D) (hnI : 0 ≤ nI) (hDI : nI ≤ D) (h : s - D = 3) :
    s = 3 ∧ D = 0 ∧ nI = 0 := by
  omega

/-- **Cherries.**  Let the inner vertices of a tree (all of degree 3, at least two of them) be split by the number `ℓ ∈ {0,1,2}`
of leaves adjacent to them (`ℓ = 3` only for the star).  They span a tree with `n₀ + n₁ + n₂` vertices in which `x` has degree
`3 - ℓ_x`; the handshake identity `3 n₀ + 2 n₁ + n₂ = 2 (n₀ + n₁ + n₂ - 1)` gives `n₂ = n₀ + 2`. -/
theorem cherries (n0 n1 n2 : ℤ) (h0 : 0 ≤ n0)
    (hhand : 3 * n0 + 2 * n1 + n2 = 2 * (n0 + n1 + n2 - 1)) : n2 = n0 + 2 ∧ 2 ≤ n2 := by
  omega

/-- **The `k = 3` contradiction.**  Each cherry is a pair of cyclically consecutive leaves at tree distance 2, i.e. a gap whose
region has `i = 2 +` (edges of `π` in the gap).  A middle gap has no `π`-edge, so a cherry there is a 2-site; the only gaps with
`π`-edges are the two gaps at the single `π`-leaf `y`.  Distinct cherries are disjoint, so at most one of them contains `y`;
with `n₂ ≥ 2` cherries one of them is a middle gap.  (Counted: cherries containing `y` ≤ 1 < 2 ≤ cherries.) -/
theorem fold_k_three_cherry (n2 withY middle : ℤ) (hn2 : 2 ≤ n2) (hsplit : n2 = withY + middle) (hY : withY ≤ 1)
    (hmid : middle = 0) : False := by
  omega

/-- The star (three leaves, `m = 3`): the gap between the two junction leaves is a middle gap of tree distance 2. -/
theorem fold_star (pathMiddle i : ℤ) (h : pathMiddle = 2) (hi : i = pathMiddle + 0) (h3 : 3 ≤ i) : False := by
  omega

/-- `m = 2` (the tree is one edge from `j₁` to `y`): the two gaps have tree distance 1 and `1` resp. `2` edges of `π`, so one of
the two regions has `i = 2`. -/
theorem fold_two_leaves (a b : ℤ) (ha : a = 1 + 1) (_hb : b = 1 + 2) (h3 : 3 ≤ a) : False := by
  omega

/-! ## Lemma NP₄ (Lemma NP at `σ ≤ 4`; research/round-52-exact.md §3.1)

The same pocket count with `h` switch vertices on `π` (`h = 1` for a fold, `h = 0` for the pocket of a region with two v-runs). -/

/-- **Components with `h` switches.**  The `k - 1` inner vertices of `π` are leaves of `G` except the `h` switch vertices (degree
2 in `Z`): `c = k - 1 - h`. -/
theorem pocket_components (Vi Ei m nI k h c : ℤ) (heuler : Vi - Ei + (m + nI) = 1)
    (_hdeg : 2 * Ei = 3 * Vi + (m - 1) + (k - 1 - h)) (hcyc : Ei - (Vi + (m - 1) + (k - 1 - h)) + c = nI) :
    c = k - 1 - h := by
  omega

/-- The vertex count of `G` does not depend on `k`: `V(G) = 2 (m + nI - 1)`, so `c = 0` (no vertex) forces one region. -/
theorem pocket_graph_vertices (Vi Ei m nI k h : ℤ) (heuler : Vi - Ei + (m + nI) = 1)
    (hdeg : 2 * Ei = 3 * Vi + (m - 1) + (k - 1 - h)) :
    Vi + (m - 1) + (k - 1 - h) = 2 * (m + nI - 1) := by
  omega

/-- **NP₄ (i), the bound.**  A region with two v-runs, chosen innermost, cuts off a pocket with `F = 2`, so
`Σ_Z κ_M = 2 + k = s_Z - D_Z` with `s_Z ≤ σ ≤ 4`: `k ≤ 2` and `D_Z ≤ 1` (every vertex of `Z` has degree 3). -/
theorem np4_pocket_bounds (k s D : ℤ) (hk : 1 ≤ k) (hs : s ≤ 4) (hD : 0 ≤ D) (h : s - D = 2 + k) : k ≤ 2 ∧ D ≤ 1 := by
  omega

/-- **NP₄ (i), `k = 1`.**  `c = 0`: one region with `i = 1`, a 1-site of `v` (excluded as a 2-site is). -/
theorem np4_k_one (m nI : ℤ) (hm : 1 ≤ m) (hnI : 0 ≤ nI) (hV : 2 * (m + nI - 1) = 0) : m = 1 ∧ nI = 0 := by
  omega

/-- **NP₄ (i), `k = 2`.**  `s_Z - D_Z = 4`: four shells in `Z`, no other defect, no interior region; `G` is one tree whose
leaves are the `m - 1` junction spokes and the single inner vertex `y` of `π`; the cherry count (`cherries`,
`fold_k_three_cherry`, `fold_star`) applies verbatim, the two gaps at `y` holding one `π`-edge each. -/
theorem np4_k_two_flat (s D nI : ℤ) (hs : s ≤ 4) (hD : 0 ≤ D) (hnI : 0 ≤ nI) (hDI : nI ≤ D) (h : s - D = 4) :
    s = 4 ∧ D = 0 ∧ nI = 0 := by
  omega

/-- `m = 2` in the `k = 2` pocket (the tree is one edge from the spoke to `y`): the gap regions have `i = 1 + 1`. -/
theorem np4_two_leaves (a : ℤ) (ha : a = 1 + 1) (h3 : 3 ≤ a) : False := by
  omega

/-- **NP₄ (ii).**  A bead region holding both corners with `i ≥ 1` interior edges forming `j ≥ 1` interior paths has
`e = j + 2` runs, so `κ = 2 - i - 2j`; the bead identity `s(B) = 2 + Σ defects` gives `s(B) ≥ i + 2j`; with `s(B) ≤ 4`:
`j = 1` and `i ≤ 2` (one path, cutting off one disc, on `u` (no v-shell: `s(B) = 0`) or on `v` (a region with two v-runs)). -/
theorem np4_corner (i j s D' : ℤ) (hj : 1 ≤ j) (hij : j ≤ i) (hD' : 0 ≤ D') (hs : s ≤ 4)
    (hB : s = 2 + ((i + 2 * j) - 2) + D') : j = 1 ∧ i ≤ 2 := by
  omega

/-- The `u`-side case of `np4_corner`: the cut-off disc and the corner region contain no v-shell, against `s(B) ≥ 2 + i ≥ 3`. -/
theorem np4_corner_u_side (i s : ℤ) (hi : 1 ≤ i) (hs0 : s = 0) (hB : 2 + i ≤ s) : False := by
  omega

/-- **NP₄ (iii).**  A disc `H` hanging off `v` at `c` with `d_H(c) ≥ 3`: all its cells have `κ ≤ 0` except the shells (no region
with two v-runs by (i)), so `6 = Σ_H κ_H ≤ s_H ≤ 4`: impossible.  (If `d_H(c) = 2`, the region at `c` has two v-runs.) -/
theorem np4_hanging (sH DH : ℤ) (hs : sH ≤ 4) (hD : 0 ≤ DH) (h : sH - DH = 6) : False := by
  omega

/-! ## No folds at `σ = 4` (research/round-52-exact.md §3.4, sketch): the arithmetic -/

/-- At `σ ≤ 4` the fold pocket has `2 ≤ k ≤ 4` and `D_Z ≤ 4 - k ≤ 2`. -/
theorem nf4_k_bounds (k s D : ℤ) (_hk : 2 ≤ k) (hs : s ≤ 4) (hD : 0 ≤ D) (h : s - D = k) : k ≤ 4 ∧ D ≤ 4 - k := by
  omega

/-- A wild junction in the pocket (on `σ_Z` or at an end of `π`) has defect `≥ 2` and puts a region without a run (a v-pinch is
excluded), of defect `≥ 1`, into `Z`: `D_Z ≥ 3 > 2`. -/
theorem nf4_no_wild (D dw dr : ℤ) (hw : 2 ≤ dw) (hr : 1 ≤ dr) (hD : dw + dr ≤ D) (hD2 : D ≤ 2) : False := by
  omega

/-- `k = 3`, one interior region: `s_Z - D_Z = 3` with `D_Z ≥ 1` forces four shells and `D_Z = 1`, i.e. the interior region has
`i = 7` exactly. -/
theorem nf4_k_three_interior (s D i : ℤ) (hs : s ≤ 4) (h : s - D = 3) (hDi : 6 - i ≤ -1) (hD : D = i - 6 ∨ i - 6 < D)
    (_hD1 : D ≤ 1) : s = 4 ∧ D = 1 ∧ i = 7 := by
  omega

/-- The unicyclic case: seven cycle gaps, at most two of them next to the subtree holding `y`; the others lie between single-leaf
subtrees and are shells (`i = 1 + 1 + 1 = 3`): at least `5 > 4` shells. -/
theorem nf4_unicyclic (gaps nearY shells : ℤ) (hg : gaps = 7) (hy : nearY ≤ 2) (hsh : gaps - nearY ≤ shells) (hs : shells ≤ 4) :
    False := by
  omega

/-- `k = 4`, two single-edge trees: the gaps at the two `π`-leaves hold `a`, `b` edges of `π` with `a + b + c = 4`, `c ≥ 1` the
edges between the two leaves, and the switch in exactly one of the three segments; a gap without the switch has one `π`-edge,
so `i = 1 + 1 = 2` there. -/
theorem nf4_two_edges (ia ib : ℤ) (h : ia = 2 ∨ ib = 2) (ha : 3 ≤ ia) (hb : 3 ≤ ib) : False := by
  omega

/-! ### The paths `π` are simple and avoid `u` (report §1.3, paragraph on simple paths) -/

/-- An inner vertex `w` of `π` on `u` in the annulus: defect `2 d − 6` of `w` and, when `d = 4`, the far-side region `R` with
`e ≥ 2` runs and `i ≥ 4` interior edges (defect `i + 2 e − 6`); together more than the total non-shell defect `σ ≤ 3`. -/
theorem simple_u_vertex (d i e σ : ℤ) (_hd : 4 ≤ d) (hσ : σ ≤ 3)
    (hcase : 5 ≤ d ∨ (d = 4 ∧ 4 ≤ i ∧ 2 ≤ e))
    (htot5 : 5 ≤ d → 2 * d - 6 ≤ σ) (htot4 : d = 4 → (2 * d - 6) + (i + 2 * e - 6) ≤ σ) : False := by
  rcases hcase with h | ⟨h4, hi, he⟩
  · have := htot5 h; omega
  · have := htot4 h4; omega

/-- The same in a bead: the non-shell defect of `B` is `s(B) − 2 ≤ 1`, a vertex of degree `≥ 4` has defect `≥ 2`. -/
theorem simple_u_vertex_bead (d s D : ℤ) (hd : 4 ≤ d) (hs : s ≤ 3) (hD : D = s - 2) (hw : 2 * d - 6 ≤ D) : False := by
  omega

/-- The v-pinch path of (i): `def(w) + def(P) + def(x) ≥ 2 + 1 + 2 = 5 > 3`. -/
theorem simple_u_vertex_pinch (dw dP dx σ : ℤ) (hw : 2 ≤ dw) (hP : 1 ≤ dP) (hx : 2 ≤ dx) (hσ : σ ≤ 3)
    (htot : dw + dP + dx ≤ σ) : False := by
  omega

/-- `π` passing twice through `w`: the closed part through `z` bounds `Z″` with far-side edges `ε` and `d(w) − d_{Z″}(w)`; the
pocket identity gives `Σ = κ(w) + k″ − 2 + 2 d_{Z″}(w)`, while every other cell of `Z″` has `κ ≤ 0`. -/
theorem simple_closed_subpath (kw k2 dZ dw S rest : ℤ) (hk : 1 ≤ k2) (hdZ : 2 ≤ dZ) (hkw : kw = 6 - 2 * dw)
    (hS : S = 6 + k2 - 2 * (1 + (dw - dZ))) (hsplit : S = kw + rest) (hrest : rest ≤ 0) : False := by
  omega

/-- `NP₄` (i) with `π` meeting `u`: `def(w) ≥ 2` and `D` with a third run has defect `≥ 3`: `5 > 4`. -/
theorem np4_simple_u_vertex (dw dD σ : ℤ) (hw : 2 ≤ dw) (hD : 3 ≤ dD) (hσ : σ ≤ 4) (htot : dw + dD ≤ σ) : False := by
  omega

end ACResearch.Round52.ExactFold

#print axioms ACResearch.Round52.ExactFold.pocket_formula
#print axioms ACResearch.Round52.ExactFold.fold_pocket_sum
#print axioms ACResearch.Round52.ExactFold.fold_k_bounds
#print axioms ACResearch.Round52.ExactFold.fold_no_vertex_defect
#print axioms ACResearch.Round52.ExactFold.fold_euler
#print axioms ACResearch.Round52.ExactFold.fold_components
#print axioms ACResearch.Round52.ExactFold.fold_k_two
#print axioms ACResearch.Round52.ExactFold.fold_two_site
#print axioms ACResearch.Round52.ExactFold.fold_k_three_flat
#print axioms ACResearch.Round52.ExactFold.cherries
#print axioms ACResearch.Round52.ExactFold.fold_k_three_cherry
#print axioms ACResearch.Round52.ExactFold.fold_star
#print axioms ACResearch.Round52.ExactFold.fold_two_leaves
#print axioms ACResearch.Round52.ExactFold.pocket_vertex_term
#print axioms ACResearch.Round52.ExactFold.pocket_components
#print axioms ACResearch.Round52.ExactFold.pocket_graph_vertices
#print axioms ACResearch.Round52.ExactFold.np4_pocket_bounds
#print axioms ACResearch.Round52.ExactFold.np4_k_one
#print axioms ACResearch.Round52.ExactFold.np4_k_two_flat
#print axioms ACResearch.Round52.ExactFold.np4_two_leaves
#print axioms ACResearch.Round52.ExactFold.np4_corner
#print axioms ACResearch.Round52.ExactFold.np4_corner_u_side
#print axioms ACResearch.Round52.ExactFold.np4_hanging
#print axioms ACResearch.Round52.ExactFold.nf4_k_bounds
#print axioms ACResearch.Round52.ExactFold.nf4_no_wild
#print axioms ACResearch.Round52.ExactFold.nf4_k_three_interior
#print axioms ACResearch.Round52.ExactFold.nf4_unicyclic
#print axioms ACResearch.Round52.ExactFold.nf4_two_edges
#print axioms ACResearch.Round52.ExactFold.simple_u_vertex
#print axioms ACResearch.Round52.ExactFold.simple_u_vertex_bead
#print axioms ACResearch.Round52.ExactFold.simple_u_vertex_pinch
#print axioms ACResearch.Round52.ExactFold.simple_closed_subpath
#print axioms ACResearch.Round52.ExactFold.np4_simple_u_vertex
