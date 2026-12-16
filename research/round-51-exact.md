# Round 51 — track `exact`: bead tilings through the corners; Lemma 1L′ (one layer at full budget, sharper edge counts, aligned fold escapes) proved and checked by an independent program; the open σ = 3 pairs re-examined; joins first on the remaining closure files

**No disproof is claimed.** Everything below is about *exactness* of closure lines (whether every Dehn-reduced partner v of u with
|v| ≤ L lies in u's closure component): a certified pair removes a possible escape route, it never eliminates a candidate. No
Dehn-reduced partner outside the families was found.

Notation as in Rounds 47–50: W is C(7) with P₆ < n, not P3, 2P₂ < n; u is strongly reduced (no 3-site); v a Dehn-reduced partner,
|v| ≤ L; M a reduced annular diagram (outer label v, inner label u) with exactly σ = 3 v-shells; κ(D) = 6 − i(D) − 2e(D),
κ(x) = 6 − 2d(x) (boundary runs counted as single edges, Σκ = 6χ); the non-shell defects sum to σ, i.e. the *doubled budget* is
2σ = 6. Tiles, costs and junctions are those of Round 49's Theorem G (S, B, C, DL, DR, copy segments F; degree-3 / wild / bead
corner / wild corner junctions). An *explicit choice* X of a tiling fixes every shared edge length, every wild-junction side edge,
every B split and every column-like split (c = S₂a′S₁ for a column, c = S₂a′ for DL, c = a′S₁ for DR, pieces listed); c(X) is its
doubled cost (with Round 50's Col penalties) and **r = budget − c(X)** is twice the defect that X does not charge.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Bead lemmas.** Per-bead budget (Lemma BB: the costs charged inside a bead are ≤ 2 s(B)); a wild corner needs all three shells in its bead (d = 3, cost 6); corner Col (+4 for a one-edge DL / DR side at a degree-3 junction with a non-column neighbour); Lemma A on every segment of Γ_B between consecutive column-likes with the per-bead budget. | proved (§1.1); arithmetic Lean (`bead_identity`, `bead_budget_le`, `bead_no_shell_flat`, `wild_corner_*`, `corner_side_penalty`) |
| 2 | **Singular T₃ tilings in the finite check.** Round 50's 52 OPEN-SINGULAR candidates of V20b bwl 27: 45 die at bead level A, the 7 others (single beads DL·S·S·S·DR) die by Lemma 1L′. The new enumerator finds a bead tiling for exactly the 52 of 455 candidates that Round 50's independent singular test marks. | computed (§1.2; `round51_exact_bead.py`; second check §2.5) |
| 3 | **Lemma 1L′ (one layer at full budget).** At r = 0, unless an arc folds onto a v-tile in the aligned way (F1)–(F3): below each sector path the regions are t + 1 flat u-tiles, the down edges single edges g_j to u, ρ_j = w_j g_{j+1} μ_j g_j⁻¹ are relators, and the arcs have **exactly 3, 2, …, 2, 3 edges** (4 if t = 0; 2 each for a closed Γ). Lemma S0: at r = 2 a sector without attachment point is one region with \|Π\| ∈ {4, 5}. | proved (§2.1–2.3; written in full, not yet read by a second person); arithmetic Lean (`pocket_difference`, `pocket_impossible`, `forest_components`, `one_attachment_each`, `sector_layer`, `closed_layer`, `layer_arc_length`, `onelayer_*`, `S0_length`) |
| 4 | **Second program and controls.** `round51_exact_onelayer.py` (independent of Round 50's sector / two-layer DP): on R46's genuine σ = 2 partners 16 / 16 stay open, each through a full-budget choice satisfying all of Lemma 1L′; with Round 50's own escape it agrees with Round 50's DP on all 159 level-C candidates (the only differences are bead tilings, which Round 50 did not treat). | computed (§2.5, 2.6, 2.8) |
| 5 | **Round 50's open and conditional σ = 3 pairs: all 414 candidates die.** V20b bwl 27 (L = 27): the 44 open pairs → 29 level A + 15 Lemma 1L′, the 20 CERT-C pairs → Lemma 1L′: 3,712 of 3,818 pairs (9,458 of 9,665 lines) exact at level A, **3,747 / 9,548 with Lemma 1L′**; left: 70 U3SITE + 1 step-budget pair. V20b bwl 25 / 26 λ₃ = 5 (L = 26): **no open pair**, 360 / 381 and 403 / 424 pairs exact with Lemma 1L′ (343 and 376 at level A), the rest U3SITE. V22 bwl 24: all 1,169 σ_max = 3 pairs exact with Lemma 1L′; E562 bwl 32: 551 / 557 at level A, all 557 with Lemma 1L′. | computed (§2.7); rests on R49's Theorem G and Lemma NP, Round 50's Lemmas V, A, Col, rows 1 and (for CERT-1L) 3 |
| 6 | **Dependence on the new escape.** 41 of these candidates (36 pair occurrences, all CERT-1L) die only with the aligned escape (F1)–(F3); with Round 50's loose escape they keep a fold-escape choice (a bead tiling for the 18 that Round 50 had at level A / C, a non-singular one for the 13 it had left OPEN). No CERT-A verdict depends on the escape. Every Lemma 1L′ kill is an edge-count kill. | computed (§2.7) |
| 7 | **Closure files (joins first + weak C3 + T₃).** V20b bwl 25 / 26 λ₃ = 2 and F₃ bwl 21 λ₃ = 5 complete through T₃ (336 + 353 + 457 pairs certified by T₃; 933 + 1,025 + 8 EXACT1); E562 bwl 34 λ₃ = 7: weak C3 complete (5 EXACT1, 180 with candidates), T₃ partial; E562 bwl 34 λ₃ = 4 / 1: DR₂ step complete (955 / 1,333 EXACT1, 8 / 5 with a further word, 0 / 2 U3SITE), C3 not run. Every further DR₂^full word ≤ L (32 words) was run through `open42g --mincap`; the 31 joined ones were re-found by R36's independent search: **the only non-exact line pair is R49's known F₃ pair** (W = xxxxxxyxyyxYxYXXy, 2 lines, partner in the families). No new non-exact line; no published closure conclusion needs an exception. | computed (§3) |
| 8 | **Lemma 1L′ program on the new T₃ survivors** (V20b bwl 25 / 26 λ₃ = 2, F₃ λ₃ = 5: 1,691 words): all die. Exact at 26 with Lemma 1L′ (at level A): V20b bwl 25 λ₃ = 2 1,453 / 1,462 pairs (1,395), V20b bwl 26 λ₃ = 2 1,582 / 1,591 (1,521), F₃ λ₃ = 5 731 / 761 (709); the rest U3SITE, plus R49's non-exact F₃ pair. 5 + 7 of the CERT-1L pairs rest on the aligned escape. | computed (§3.3) |
| 9 | σ = 4: only the vertex arithmetic (at most two vertices of degree 4 or one of degree 5). T₄ and the filter on R49's 1,069 weak C4 candidates were not done. | Lean (`sigma4_*`); rest open (§4) |

## 1. Bead tilings (Question 1)

### 1.1 Beads, the per-bead budget and the corners

A *singular* σ-shell diagram (Round 47 §1.2–1.4, Round 49 Lemma NP) is a chain of *beads* B (disc subdiagrams between consecutive
points p, q where the outer and inner boundaries meet) and *copy segments* (edges of v that are also edges of u). A bead's
boundary is its v-arc β_B (a subword of v) followed by its u-arc α_B (a subword of u^{±1}). At a corner p of bead-degree 2 one region
(DL at the left end, DR at the right end) contains the first v-edge and the first u-edge: c = S₂a′ (DL), c = a′S₁ (DR), a′ ≠ ∅ its
u-arc, S₂ / S₁ its side (all its interior edges); at a corner of bead-degree d ≥ 3 (*wild corner*) d − 1 regions meet at p.

**Bead identity** (Round 47; Lean `bead_identity`): s(B) = (i_p − 1) + (i_q − 1) + D(B), s(B) the number of v-shells of B, i_p, i_q
the numbers of interior edges of the corner regions, D(B) ≥ 0 the sum of all other non-shell defects inside B.

**Lemma BB (per-bead budget).** *For every bead B and every explicit choice X, the doubled costs that X charges inside B (corner
regions 2(i − 1), B and C tiles, wild junctions 4, wild corners 6, Col penalties) are at most 2 s(B), and r_B := 2 s(B) − c_B(X)
is at least twice the defect inside B that X does not charge. A bead without shells is flat.* — **proved** (the corner terms of the
identity are exactly the corner costs; D(B) ≥ the defect charged to the other tiles and junctions, Theorem G's cost bounds applied
inside B); arithmetic in Lean `bead_budget_le`, `bead_no_shell_flat`. Since Σ_B s(B) = σ, the budget 6 splits bead by bead: a bead
with one shell has budget 2, a bead with two shells 4.

**Wild corners** (Lean `wild_corner_identity`, `wild_corner_degree_three`, `wild_corner_needs_three`): s(B) = 2d − 4 + i_q + D, so at
σ ≤ 3 a wild corner has d = 3, i_q = 1, D = 0 and its bead holds all three shells (cost 6 charged at the corner) — **proved**.

**Corner Col** (Lean `corner_side_penalty`): a DL (DR) whose side is one edge at a degree-3 junction with a non-column-like
neighbour X costs + 4: the edge runs from v to a vertex t on u, X's inner side starts at t with an interior edge, the region between
that edge and u is a third region at t, so d(t) ≥ 4 — **proved** (Round 50's Col argument verbatim).

**Bead arc lemma.** *Inside a bead, Γ_B (the inner boundary of the bead's v-tiles) is a union of open segments between consecutive
column-likes (DL, columns, DR, and wild corners as zero-width columns with a wild junction); Round 50's Lemma A holds on every
segment with the per-bead budget r_B.* — **proved**: Lemma A's proof uses only that a segment is a path of inner-side edges between
two points at which the union of the tiles meets u (a column foot, a bead corner), the degrees of the vertices on it and the
remaining budget; at a DL / DR foot the degrees are those of a column foot (corner Col), and Lemma BB supplies the budget.

### 1.2 The finite check

`experiments/round51_exact_bead.py` enumerates every singular T₃ tiling of v (cyclic sequences of beads and copy segments; a bead =
DL or wild corner, ≥ 2 tiles, DR or wild corner; a copy segment is a cyclic subword of u^{±1}, never two in a row; tile costs
finalised incrementally, pruned by Lemma BB per bead and by the global budget 6), and kills a tiling if some bead has no explicit
choice passing the cost (with Col and corner Col), the bead arc lemma and Lemma S0 (§2.3). Kill reasons: *cost*, *arc*, *edge*.

**Result (computed).** On the 52 OPEN-SINGULAR candidates of V20b bwl 27 (Round 50): **45 BEAD-DEAD, 7 survive** (21 s). All 7
survivors are single beads DL·S·S·S·DR (copy segment of 0–2 letters) made of three equal shells with one-letter inner sides and long
spokes, e.g. W = xxxxyXXXXyxxyyXYXYYxYYYXXY, u = xyxyyyyyy, v = XYXYXYXYYxYXYXYYxYXYXYYxY. They are killed by Lemma 1L′ (§2):
their only surviving explicit choices have full bead budget (r_B = 0) and end arcs of 1 and 5 edges, where Lemma 1L′ demands
3 and 3. With Round 50's (loose) fold escape they survive through a fold that is not aligned with the explicit pieces (the
2-letter arc "xx" inside the 9-letter piece XXXXyxxyy); with the aligned escape of §2.2(F) all 7 die (§2.7).

## 2. Lemma 1L′ — one layer at full budget, in full (Question 2)

### 2.1 Statement

Let X be an explicit choice with r = 0 (annulus: c(X) = 6; bead B: c_B(X) = 2 s(B)). A *sector* is the part of M (of B) below Γ
between two consecutive column-likes C₀, C₁ (all of M below Γ if Γ is closed); its *sector path* Π runs up C₀'s side below its
junction, along the inner sides (with the side edges of wild junctions), down C₁'s side. The *attachment points* a₁ … a_t of Π are
its vertices between two consecutive pieces of one side or one inner side and the lower ends of wild-junction side edges; they cut
Π into the *arcs* w₀ … w_t (a closed Γ into t arcs). Edges are counted in pieces of X.

**Lemma 1L′.** *Assume no fold (F below). Then for every sector:*
1. *the regions below Π are t + 1 regions D₀, …, D_t, each with exactly one run μ_j ≠ ∅ on u and i(D_j) = 4; the down edge g_j at
   a_j is a single edge ending on u; there is no other edge or vertex below Π;*
2. *ρ₀ = w₀ g₁ μ₀, ρ_j = w_j g_{j+1} μ_j g_j⁻¹ (0 < j < t), ρ_t = w_t μ_t g_t⁻¹ (t = 0: ρ₀ = w₀ μ₀) are cyclic permutations of
   W^{±1}, each g_j a piece;*
3. ***edge counts:** |w₀| = |w_t| = 3 and |w_j| = 2 for 0 < j < t; |w₀| = 4 if t = 0; for a closed Γ, t ≥ 1, every arc has 2 edges
   and u_cw = μ_{t−1} ⋯ μ₀;*
4. *u_cw = a′(C₀) M(s_{r−1}) a′(C_{r−1}) ⋯ a′(C₁) M(s₀) (annulus with columns, M(s) = μ_t ⋯ μ₀), and for a bead the u-arc is
   α_B = a′(DR) M(s_k) a′(C_k) ⋯ a′(C₁) M(s₀) a′(DL), a cyclic subword of u^{±1} (all of u with the copy letters if B is the only
   bead).*

*Consequences:* at r = 0 a column-like side has at most one edge below its junction (otherwise its lowest edge is an end arc of one
edge), and a wild corner is impossible (the side edge at the corner is an end arc of one edge).

### 2.2 Proof

**(a) Flatness.** r = 0, so everything X does not charge is flat: every uncharged vertex has degree 3, a charged vertex (wild
junction, Col vertex, wild corner) has exactly the charged degree, every region below Γ has κ = 0. An interior region has κ ≤ −1
(C(7)), so there is none (`full_budget_no_interior` of Round 50). For a bead use r_B (Lemma BB).

**(b) Pocket count (needs no budget).** Let P ⊂ M be a disc bounded by an interior path γ of k ≥ 1 edges and an arc β of u, with
no point of v in P, and suppose the region on the far side of γ is the same along all of γ (for the uses below: a region E with
two runs on u, γ ⊂ ∂E). Every region of P has κ_M ≤ 0 (no shell on u: no 3-site; κ ≤ 0 for e = 2 since i ≥ 2) and every vertex
has κ_M ≤ 0, so S := Σ_P κ_M ≤ 0, while Euler for P gives Σ_P κ_P = 6. The two sums differ only along γ: an interior vertex of γ
has all its further edges inside P (the far side is one region), so its degree is the same in P and M and consecutive γ-edges are
separated inside P by at least one further edge at their common vertex: every γ-edge is its own run in P. Each γ-edge gives +1 to its region, each run −2, each end of γ either
merges with a u-run (m merges) or is a vertex of degree ≥ 3 in P (+2): Σ_P κ_P − S = k − 2(k − m) + 2(2 − m) = 4 − k (Lean
`pocket_difference`), so 6 = S + 4 − k ≤ 3: impossible (Lean `pocket_impossible`). Hence **no region below Γ has two runs on u**
(such a region E and the hole form an annulus; the complementary disc not containing v is a P as above). With (a): every region
below Γ is a *flat u-tile*: e = 1, i = 4. (In the count, an end y of γ that merges has d_M(y) = 3, so κ_M(y) = 0 and y simply
disappears in P; an end that does not merge loses the u-edge outside P: +2. A region of P may meet γ in several edges; each
γ-edge is still its own run.)

**(c) The layer is a forest of single edges.** Let S be the sector (a disc bounded by Π and the sector's u-arc; for a closed Γ the
annulus between Γ and u) and G the graph of the edges of M inside S (not on Π, not on u). A cycle of G would bound a disc in S (or,
closed Γ, separate Γ from u) containing regions with no run on u, i.e. interior regions: none by (a). So G is a forest. Its
vertices on ∂S are the t attachment points (one down edge each) and the vertices z of u between two consecutive runs (one edge
each, degree 3); its other vertices have degree 3 (r = 0; the charged vertices — wild-junction vertices, Col feet, corners — have no
edge in G). A component of G with no attachment leaf has ≥ 2 leaves on u, and the single region along its outer side would have a
run on each side of it: impossible by (b). Let q be the number of regions of S (= number of runs on the u-arc). Euler for S
(V − E + F = 1, resp. 0 for the closed layer; boundary arcs as edges) and the degree sum of G give V_int = q − 1 − t (resp. q − t);
a forest whose c components have only degree-3 inner vertices has V_int = #leaves − 2c = t + q − 1 − 2c (resp. t + q − 2c). So
c = t (Lean `forest_components`), every component has exactly one attachment leaf, and if some component had an inner vertex, the
part of S below its highest inner vertex would be a *wedge* — a disc bounded by k_L ≥ 1 and k_R ≥ 1 edges of the component and a
u-arc, filled with flat u-tiles and degree-3 vertices — for which Round 50's count (E_in = F_w + V_w − 1,
2E_in = 3V_w + (k_L − 1) + (k_R − 1) + (F_w − 1), 4F_w = k_L + k_R + 2E_in) gives k_L + k_R = 0 (Lean Round 50 `wedge_count`,
`wedge_impossible`). Hence **every component is one edge g_j from a_j to u**, V_int = 0 and q = t + 1 (resp. q = t ≥ 1, as
u ≠ ∅) (Lean `sector_layer`, `closed_layer`).

**(d) The regions.** The t edges g_j cut the disc S into t + 1 pieces, each a single region (it contains no further edge): D_j
bounded by w_j, g_{j+1}, μ_j, g_j (D₀ and D_t by one g). A closed layer is cut into t pieces; for t = 1 it is one region on both
sides of g₁ (ρ = w₀ g₁ μ₀ g₁⁻¹, included).

**(e) Identities and edge counts.** Reading ∂D_j from a_j gives 2. (the g's are interior edges, hence pieces; ρ_j is a relator
because D_j is a region). i(D_j) = |w_j| + (number of g's on ∂D_j) = 4 gives 3. (Lean `layer_arc_length`, `onelayer_*`).
Concatenating the u-runs of the sectors and the columns' u-arcs in the order of u gives 4. For a bead, the sectors lie between DL,
the internal columns and DR and their u-runs and the corner u-arcs make up α_B.

**(F) Folds and the aligned escape.** (b)–(e) used that the region below each arc is a region of the layer, not a v-tile. Below an
arc all edges border one region (no down edge in between). If that region is a v-tile Y (a *fold*; Round 50 §1.6: not excluded by
curvature), the arc's edges are edges of Y, consecutive along ∂Y and read by Y in the direction of Π. Y's interior edges are
listed by X: the pieces of S₂ / S₁ (column-like) or of the inner side M (S, B tiles), plus its junction edges. An edge that Y shares
with its neighbour at a degree-3 junction cannot lie on an arc (on the neighbour's boundary it is the junction edge, not a piece
of its inner side or of its side below the junction; an edge has one region on each side). Hence a fold of an arc α onto Y needs:
- (F1, alignment) α's sequence of pieces, or (orientation-permissively) its inverse, equals a run of consecutive explicit pieces of
  a column-like's side (junction edges excluded) or of an S / B tile's inner side, other than α's own pieces;
- (F2, end arcs) if α is the first or last arc of an open sector, Y is a column-like: the region below an end arc contains the
  u-edge at the foot where the arc starts (at r < 4 the foot has no further edge in that angle; a Col foot has its fourth edge above),
  and S / B tiles have no edge on u (Round 50 §1.6 makes the same remark);
- (F3, consistency) every piece of the matched run P is itself an edge of some arc β of the same choice (Y's side pieces below its
  junction and Y's inner-side pieces lie on sector paths), and since those edges are α's edges, the region below β is the tile
  above α: β folds as well, so β must satisfy (F1)–(F2) with some run.
A choice is kept (*fold-escape*) if some arc has a run satisfying (F1)–(F3); otherwise no arc folds and Lemma 1L′ applies. Round
50's escape (any subword of a side word or of a concatenation of inner pieces, all arcs, own occurrence kept for non-columns) is
weaker; it is implemented as `OL_FOLD=loose`. ∎

### 2.3 Lemma S0 (one defect left)

**Lemma S0.** *Let r ≤ 2 and let a sector have no attachment point (t = 0), with no fold. Then the region R below Π has
∂R = Π μ, μ the whole (nonempty) u-arc of the sector, |Π| ∈ {4, 5}, and a′(C₁) μ a′(C₀) is a subword of u_cw (a′(C)μ = u_cw for
an annulus with a single column).* — **proved**: an extra edge at a vertex of Π costs ≥ 4 > r, so all of Π borders one region R;
R contains the u-edges at both feet; by (b) R has one run on u, which therefore is the whole sector u-arc μ; μ = ∅ would make the
feet one vertex of degree ≥ 4 (cost 4 > r); κ(R) = 6 − |Π| − 2, u has no 3-site so |Π| ≥ 4, and 2(|Π| − 4) ≤ r (Lean `S0_length`,
`sector_single_region`, `S0_edges`).

### 2.4 Relation to Round 50

Round 50's Lemma 1L (§1.6) is items 1–2 and 4 of Lemma 1L′; its "no wedge" Euler count and its pocket argument are replaced by the
dual argument (c) and the Euler count (d), which also give the **edge counts** 3., which Round 50's sector DP did not use, and
which make Round 50's two-layer identity for a closed Γ unnecessary (a closed Γ at full budget is one layer with arcs of 2
edges). Round 50's two fold escapes (the arc's word inside a column-like's side word; inside an S / B tile's inner side) are the
two cases of (F1), kept in the sharper aligned form and supplemented by (F2), (F3). Status: **proved** (this section; arithmetic in Lean, file
`lean/ACResearch/Round51/ExactBead.lean`, 29 theorems, axioms propext / Classical.choice / Quot.sound only); the proof is written
out in full here but has not been read by a second person. The Lean file checks the arithmetic steps (pocket difference, forest
component count, one attachment leaf per component, layer and arc lengths, S0 length), not the planar topology.

### 2.5 The independent program

`experiments/round51_exact_onelayer.py` checks Lemma 1L′ (r = 0) and Lemma S0 (r = 2, t = 0) on every explicit choice of every
non-singular and singular T₃ tiling. It shares with Round 50's `round50_exact_ring.py` only the tiling enumerator
(`enum_tilings`), the S / B tile options (`tile_options`), the arc lemma (`build_gamma`, `arcs_ok`) and ring lemma I, and with
`round51_exact_bead.py` the singular enumerator (`enum_singular`) and the bead arc segments. Written independently of Round 50's
sector / two-layer DP: the column-like splits (columns, DL, DR with Col and corner Col), the sector paths with their attachment
points (including sectors without inner tiles, wild junctions, wild corners), the arcs, the aligned fold escape (F1)–(F3), the
one-layer DP for ρ_j = w_j g_{j+1} μ_j g_j⁻¹ with pieces g, the u-consistency (closed Γ: a rotation of u^{±1}; annulus: the
product of item 4; bead: a cyclic subword of u^{±1} of length ≤ |u| − copy − (#beads − 1), all of u with the copy letters for a
single bead), Lemma S0 per sector. A tiling dies if every explicit choice dies, a candidate if every tiling dies. The cross-check
of the enumerators: `enum_singular` finds a singular tiling for exactly the 52 of the 455 V20b bwl 27 candidates that Round 50's
independent singular test (R49's gap filter restricted to bead tilings) marks singular (computed, 1 min 44 s).

**Bugs found and fixed during the round** (every number below is from the fixed program): (1) DR splits were taken on the reversed
(not inverted) side word, so valid DR splits were missed and bead tilings were killed unsoundly — found because the DR of a
surviving bead had 0 splits in the new program and 4 options in the bead program; with the fix the 7 bead survivors of §1.2
reappeared (before the aligned escape); (2) sectors between two column-likes without an inner tile were skipped; (3) Lemma S0
with a single column tested a′μa′ ⊂ u instead of a′μ = u; (4) truncated singular enumerations (> 200,000 tilings) now give
OPEN-LIMIT (never reached).

### 2.6 Positive controls

`round51_exact_onelayer.py controls` runs the check at σ = 2 on Round 46's genuine partners (`results/round46_exact_validate.txt`,
C(7), not P3, 2P₂ < n): **16 / 16 stay open, every one through a full-budget explicit choice that satisfies all of Lemma 1L′**
(15 through the annulus identity of item 4, 1 through the closed one); no fold escape occurs in any control; 2 are not
applicable (2g_max ≥ n).
So the edge counts and identities hold on every genuine diagram tested (computed, 15 s; rerun after every change of the program).

### 2.7 Results on the open σ = 3 pairs

The program was run (aligned escape, final version) on every candidate that Round 50 left at level C, OPEN, or with an untreated
bead tiling: V20b bwl 27 (102 candidates), V20b bwl 25 / 26 λ₃ = 5 (129 / 165) and the 18 of V22 bwl 24 / E562 bwl 32. **All 414
die.** Every candidate that needs more than level A dies through the **edge counts** (item 3 of Lemma 1L′, or |Π| ∈ {4, 5} of
Lemma S0); the identities (item 2) and the u-consistency (item 4) were never the deciding test. Candidate levels (A = Round 50
level A / B for the non-singular tilings and bead level A (§1) for the singular ones; 1L = needs Lemma 1L′ / S0):

| closure (L) | candidates (T₃-tileable) | level A | level 1L | die only with the aligned escape (pairs) |
|---|---|---|---|---|
| V20b bwl 27 (27), λ₃ ∈ {3, 6} | 455 | 397 (353 + 44 bead-A) | 58 | 14 (12) |
| V20b bwl 25 (26), λ₃ = 5 | 1,489 | 1,449 (1,411 + 38) | 40 | 7 (7) |
| V20b bwl 26 (26), λ₃ = 5 | 1,580 | 1,510 (1,467 + 43) | 70 | 20 (17) |
| V22 bwl 24 (28) / E562 bwl 32 (32) | 167 | 150 (149 + 1) | 17 | 0 |

Pair verdicts (pairs / lines; Round 50's CERT-T3 / EXACT1 / U3SITE pairs unchanged):

| closure | Round 50 → Round 51 | CERT-A (exact, level A) | CERT-1L (exact if Lemma 1L′ holds) | open |
|---|---|---|---|---|
| V20b bwl 27, 175 pairs / 594 lines | 44 OPEN → 29 A + 15 1L; 20 CERT-C → 1L | 140 / 504 (+29 / 82) | 35 / 90 | **0** |
| V20b bwl 25 λ₃ = 5, 381 / 740 | 38 OPEN → 27 A + 11 1L; 6 CERT-C → 1L | 126 / 202 (+27 / 32) | 17 / 34 | **0** (21 U3SITE / 24) |
| V20b bwl 26 λ₃ = 5, 424 / 2,115 | 53 OPEN → 32 A + 21 1L; 6 CERT-C → 1L | 140 / 430 (+32 / 54) | 27 / 209 | **0** (21 U3SITE / 25) |
| V22 bwl 24 σ_max = 3 | 7 CERT-C → 1L | — | 7 / 7 | **0** |
| E562 bwl 32 σ_max = 3 | 6 CERT-C → 1L; 1 OPEN (bead) → A | +1 / 1 | 6 / 8 | **0** |

So the 20 + 12 + 7 + 6 = 45 pairs that Round 50 held conditionally on Lemma 1L are now certified through Lemma 1L′ (with the
aligned escape), and of Round 50's 136 open pairs 89 die at level A (the bead lemmas of §1 and Round 50's levels) and 47 through
Lemma 1L′. Consequences (computed; rest on R49's Theorem G and Lemma NP, Round 50's Lemmas V, A, Col, the bead lemmas of §1 and —
for the CERT-1L pairs — Lemma 1L′ with the aligned escape (F1)–(F3)):
- **V20b bwl 27, λ₃ ∈ {3, 6} (L = 27):** at level A 3,712 of the 3,818 pairs (9,458 of 9,665 lines) are exact at 27; with
  Lemma 1L′ 3,747 pairs / 9,548 lines. Left: R49's 70 U3SITE pairs and 1 pair at the DR₂ step budget (117 lines).
- **V20b bwl 25 λ₃ = 5:** 343 / 682 at level A, 360 / 716 with Lemma 1L′, of 381 / 740; left: 21 U3SITE pairs (24 lines).
- **V20b bwl 26 λ₃ = 5:** 376 / 1,881 at level A, 403 / 2,090 with Lemma 1L′, of 424 / 2,115; left: 21 U3SITE pairs (25 lines).
- **V22 bwl 24 σ_max = 3:** all 1,169 pairs (1,186 lines) exact at 28 with Lemma 1L′ (1,162 / 1,179 without).
- **E562 bwl 32 σ_max = 3:** 551 of 557 pairs (962 of 970 lines) at level A, all 557 / 970 with Lemma 1L′.

**Dependence on the aligned escape.** With Round 50's loose escape (`OL_FOLD=loose`) the same program keeps 41 candidates (12 + 7
+ 17 pair occurrences above stay open), each through an explicit choice with a fold escape (verbose runs,
`experiments/round51_exact_onelayer.py one W u v` with `OL_FOLD=loose`, on all 31 distinct ones): the 18 that Round 50 had put at
level A or C keep only bead tilings DL·S·S·S·DR (with or without a copy segment); the 13 that Round 50 had left OPEN keep
non-singular tilings (S·S·S·C, S·S·S·C·C, S·S·C·S, S·C·S·S; one also a bead tiling), consistent with Round 50, which left them
open as well. So these 36 pair occurrences — all of them CERT-1L pairs; no CERT-A verdict depends on the escape — rest on (F1)–(F3) of
§2.2, which are new this round.

### 2.8 Second check against Round 50's sector / two-layer DP

Round 50's level C used its own sector DP and two-layer identity (`round50_exact_ring.py`); the new program does not share that
code (§2.5). On the 159 candidates Round 50 put at level C, the new program **with Round 50's own (loose) escape** kills every
non-singular tiling — the same verdict as Round 50's DP on all 159; the 14 of them it keeps under the loose escape (and 4 level-A
candidates with bead tilings) keep only bead tilings, which Round 50 did not treat (verbose runs above). Conversely 8 candidate
occurrences that Round 50 left OPEN (a non-singular tiling alive) die in the new program even with the loose escape: the edge
counts are sharper than Round 50's DP. So no non-singular tiling killed by Round 50 is kept by the new program with the same
escape, and no disagreement between the two programs was found (computed; the "aligned vs loose" lines of `round51_exact_tally.py`
and the per-candidate lines in `results/round51_exact_onelayer.txt`).

## 3. The remaining closure files (Question 3)

Pipeline as in Round 50 (`round51_exact_runs.sh closures FILE:L`): DR₂^full + weak C3 (R48's `dr3 --full certify3`, 4 resumable
chunks) → T₃ (R49's `tile test`, 4 chunks) → the Lemma 1L′ program on the T₃ survivors (§2); every DR₂^full word ≤ L other than
u joined by `open42g --mincap` (guarded build, `round48_en_guard.py`). Verdicts per pair: EXACT1 (DR₂^full ∩ {≤ L} = {u}, no
weak C3 candidate), CERT-T3 (no candidate has a T₃ tiling), CERT-A / CERT-1L (§2), MULTI (a further DR₂^full word ≤ L; exact at
L only if it is joined at cap L), U3SITE (u has a 3-site: not treated). There is no E562 bwl 34 σ_max = 3 file at λ₃ = 2 (R49's
split has λ₃ ∈ {1, 4, 7} for E562 bwl 34 and λ₃ = 2 for V20b bwl 25 / 26; Round 50 §3.1).

### 3.1 Weak C3 and T₃ (computed)

| closure (L) | pairs / lines | EXACT1 | MULTI (no C3 cand.) | U3SITE | CAND3 | T₃ certifies | T₃ keeps (words) |
|---|---|---|---|---|---|---|---|
| V20b bwl 25 (26), λ₃ = 2 | 1,462 / 2,445 | 933 / 1,454 | 2 / 5 | 9 / 9 | 518 / 977 | 336 / 635 | 182 / 342 (262) |
| V20b bwl 26 (26), λ₃ = 2 | 1,591 / 5,209 | 1,025 / 2,652 | 4 / 8 | 9 / 9 | 553 / 2,540 | 353 / 1,393 | 200 / 1,147 (292) |
| F₃ bwl 21 (26), λ₃ = 5 | 761 / 811 | 8 / 8 | 1 / 1 | 29 / 34 | 723 / 768 | 457 / 482 | 266 / 286 (1,137) |
| E562 bwl 34 (34), λ₃ = 7 | 185 / 443 | 5 / 5 | 0 | 0 | 180 / 438 | 4 / 8 (partial) | not finished |
| E562 bwl 34 (34), λ₃ = 4 | 963 / 2,598 | 955 / 2,590 (DR₂ only) | 8 / 8 (DR₂ only) | 0 | not run | | |
| E562 bwl 34 (34), λ₃ = 1 | 1,340 / 2,664 | 1,333 / 2,653 (DR₂ only) | 5 / 9 (DR₂ only) | 2 / 2 | not run | | |

(F₃ λ₃ = 5 reuses R49's weak C3 output; its T₃ step, 191,221 candidates, was not run before. E562 λ₃ = 7: weak C3 complete, 504,575
candidates; T₃ was stopped after 50,760 of them, all but 120 rejected; only 4 pairs are complete.)

### 3.2 Joins first: every further DR₂^full word ≤ L (computed)

| closure | pairs with a further DR₂^full word ≤ L | words | joined at cap L (`open42g --mincap`) | not joined |
|---|---|---|---|---|
| V20b bwl 25 / 26, λ₃ = 2 | 2 / 4 (5 / 8 lines) | 4 distinct | 4: mincap 13, 17, 25, 26 | 0 |
| F₃ bwl 21, λ₃ = 5 | 10 (17 lines) | 14 | 13: mincap 9 … 21 | **1: W = xxxxxxyxyyxYxYXXy, u = xxxxxxyXyxxxxyxxxxyxxxxy, v = XXyXYXyXYYXXyXYYXXyXYY (2 lines), mincap > 26** |
| E562 bwl 34, λ₃ = 7 | 0 of 185 | — | — | 0 |
| E562 bwl 34, λ₃ = 4 (DR₂ only, complete) | 8 of 963 (8 lines) | 8 distinct | 8: mincap 16 (5) and 29 (3), excess 0 | 0 |
| E562 bwl 34, λ₃ = 1 (DR₂ only, complete) | 5 of 1,340 (9 lines) | 6 | 6: mincap 16 (3), 21, 27 (2), excess 0 | 0 |

Independent check of all 31 joins: R36's bidirectional search `round36_peak_frozen.connect` finds each at cap = mincap, at
distance 1–3 (`experiments/round51_exact_joincheck.py`; computed). E562 bwl 34 λ₃ = 4 (`dr2only --full --noc3`, 4 chunks, about 40 min):
955 pairs EXACT1 at the DR₂ level, 8 with one further DR₂^full word (all joined), no SKIP-BUDGET, no U3SITE; its σ = 3 part
(weak C3, T₃) was not run. E562 bwl 34 λ₃ = 1 (4 chunks, about 5 min): 1,333 pairs EXACT1 at the DR₂ level, 5 with further
DR₂^full words (6 words, all joined), 2 U3SITE; its σ = 3 part was not run. So **joins first is now complete on every closure
file listed by Round 50**, and no DR₂^full word ≤ L is unjoined except in R49's known F₃ pair.

The one non-exact pair is R49's known first non-exact F₃ pair (R49 row 7: cap-26 component of u has 4 words, v joined at cap 27;
the partner v is a DR₁ word, inside the families). **No new non-exact line was found**; so, as in Round 50, no published closure
conclusion needs an exception (R46's published exactness concerns σ_max ≤ 2 lines; these are σ_max = 3 lines). The lines listed
as T₃-open or unprocessed are *not certified*, which is not the same as non-exact.

### 3.3 The Lemma 1L′ program on the new T₃ survivors

`round51_exact_onelayer.py test` on all T₃ survivors of the three complete files (262 + 292 + 1,137 words, 2 + 2.5 + 4 min):
**every one dies** (no OPEN, no OPEN-LIMIT). Per-pair verdicts (`round51_exact_pipetally.py`; pairs / lines):

| closure (L) | EXACT1 | MULTI, joined | CERT-T3 | CERT-A | CERT-1L | U3SITE | non-exact | **exact at level A** | **exact with Lemma 1L′** |
|---|---|---|---|---|---|---|---|---|---|
| V20b bwl 25 (26), λ₃ = 2 (1,462 / 2,445) | 933 / 1,454 | 2 / 5 | 336 / 635 | 124 / 283 | 58 / 59 | 9 / 9 | 0 | 1,395 / 2,377 | 1,453 / 2,436 |
| V20b bwl 26 (26), λ₃ = 2 (1,591 / 5,209) | 1,025 / 2,652 | 4 / 8 | 353 / 1,393 | 139 / 1,079 | 61 / 68 | 9 / 9 | 0 | 1,521 / 5,132 | 1,582 / 5,200 |
| F₃ bwl 21 (26), λ₃ = 5 (761 / 811) | 8 / 8 | 1 / 1 | 457 / 482 | 243 / 256 | 22 / 28 | 29 / 34 | 1 / 2 (R49's) | 709 / 747 | 731 / 775 |

(The non-exact F₃ pair's own σ = 3 candidates die at level A; it is non-exact through its σ ≤ 2 partner.) So on these three files
every line is decided except the U3SITE lines (47 pairs / 52 lines) — computed; rests on weak C3 (R48), R49's T₃ (Theorem G,
Lemma NP, Theorem S′), Round 50's Lemmas V, A, Col, the bead lemmas (§1) and, for CERT-1L, Lemma 1L′ with the aligned escape.
With Round 50's loose escape (`OL_FOLD=loose`, same runs) the program keeps 6 + 6 + 7 of these candidates (5 + 5 + 7 pairs; the
5 V20b pairs occur in both files), all of them CERT-1L pairs: these 5 + 5 + 7 pairs rest on the aligned escape (F1)–(F3) as well
(§2.7); the CERT-A verdicts do not depend on it.

## 4. σ = 4 (Question 3, second part): not done

Not attempted beyond the vertex arithmetic: at σ = 4 the non-shell defects sum to 4, so either at most two vertices have degree 4
(all others 3) or one vertex has degree 5 (Lean `sigma4_vertices`, `sigma4_degree_five`, `sigma4_no_three`; this is Lemma V's
count, not Lemma V itself). What is missing before Round 49's 1,069 weak C4 candidates can be filtered soundly: the T₄ tiling
statement (R49 §5 / Round 50 §4: the case of a pocket region holding a bead corner, and junction vertices of degree 5), and an
enumerator for it; Lemma A itself does not use the budget and carries over. Status: **open**.

## 5. Lean

`lean/ACResearch/Round51/ExactBead.lean` (imports Mathlib.Tactic.Linarith / Ring only; 29 theorems, no `sorry`, no
`native_decide`; `#print axioms` for each: propext, Classical.choice, Quot.sound — `pocket_difference` only propext, Quot.sound):
`bead_identity`, `bead_budget_le`, `bead_no_shell_flat`, `wild_corner_identity`, `wild_corner_degree_three`,
`wild_corner_needs_three`, `corner_side_penalty`, `sector_euler`, `sector_single_region`, `S0_edges`, `flat_utile_edges`,
`onelayer_middle`, `onelayer_end`, `onelayer_single`, `onelayer_closed`, `edge_count_end_side`, `sigma4_vertices`,
`sigma4_degree_five`, `sigma4_no_three`, `pocket_difference`, `pocket_impossible`, `forest_components`,
`forest_components_closed`, `sum_ge_length`, `one_attachment_each`, `sector_layer`, `closed_layer`, `layer_arc_length`,
`S0_length`. They are the arithmetic steps of §1–2 (identities, budgets, Euler and forest counts, edge counts); the planar
topology (which regions and edges exist) is in the written proofs only.
Check: `export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round51/ExactBead.lean` (≈ 6 s).

## 6. Files and reproduction

Written this round (track patterns only; scratch `/tmp/claude-0/s/481689775154/scratchpad/exact51`):
- `experiments/round51_exact_bead.py` — singular (bead) T₃ tilings and bead level A (`test FILE`, `one W u v`).
- `experiments/round51_exact_onelayer.py` — the Lemma 1L′ / S0 program (`test FILE [sigma K NCH]`, `one W u v [sigma]`,
  `controls`; `OL_FOLD=loose` for Round 50's escape).
- `experiments/round51_exact_select.py` — selects Round 50's level C / OPEN / bead candidates from its result files.
- `experiments/round51_exact_tally.py` — candidate levels and pair verdicts for the Round 50 sets (§2.7).
- `experiments/round51_exact_pipetally.py` — pair verdicts of the closure pipeline with mincap flags (§3).
- `experiments/round51_exact_runs.sh` — reproduction: `bead`, `onelayer`, `controls`, `tally`, `closures FILE:L`, `mincap`,
  `dr2`, `lean` (WD = a scratch directory with `bin/` and `split/` as in `experiments/round50_exact_runs.sh`).
- `results/round51_exact_v20b27.txt`, `results/round51_exact_b25.txt`, `results/round51_exact_b26.txt`,
  `results/round51_exact_oth.txt` — §2.7 tallies (candidate levels, pair verdicts, Round 50 → 51 transitions, aligned vs loose).
- `results/round51_exact_onelayer.txt` — per-candidate output of the Lemma 1L′ program (aligned and loose), the verbose checks of
  §2.7 and the positive controls; `results/round51_exact_bead.txt` — the bead program's output.
- `results/round51_exact_closures.txt` — §3: weak C3 / T₃ tallies, per-pair verdicts with line counts, the Lemma 1L′ output on the
  T₃ survivors (aligned; loose-escape counts and kept candidates), the DR₂-only lines of E562 bwl 34 λ₃ = 4 and 1, the mincap
  lines and the independent join check.
- `lean/ACResearch/Round51/ExactBead.lean` — §5.
- `experiments/round51_exact_joincheck.py` — independent re-check of every mincap join with R36's `round36_peak_frozen.connect`.

Compute note: all heavy jobs ran under `nice -n 10` and `ulimit -v 3000000`, at most 85 min each; by mistake two of them ran at the
same time twice — the DR₂ run of E562 λ₃ = 4 alongside the Lemma 1L′ / bead runs from about 13:50 to 14:12 UTC, and the first
λ₃ = 1 DR₂ chunk alongside a loose-escape run for about 1.5 minutes at 14:40; otherwise one at a time.

## 7. Leads for Round 52

1. **Read Lemma 1L′ and the aligned escape independently, or remove the escape.** Every new CERT-1L pair rests on §2.2, and 36
   pair occurrences of Round 50's sets (41 candidates) and 17 closure pair occurrences rest on the aligned escape (F1)–(F3) in
   particular. A proof that
   folds cannot occur at r = 0 (e.g. by counting the curvature of the region below a folded arc, or by Lemma 1L′ applied to the
   fold's own sector) would remove the escape; a Lean model of the sector (planar graph with the forest / Euler step) would
   remove the reliance on the written topology.
2. **Finish E562 bwl 34.** T₃ on λ₃ = 7 (504,575 weak C3 candidates: split into ≥ 8 chunks) and then the Lemma 1L′ program;
   weak C3 + T₃ on λ₃ = 4 and λ₃ = 1 (the DR₂ step is complete on both, §3.2, and found no unjoined word).
3. **σ = 4 and U3SITE.** T₄ (pocket region holding a bead corner, degree-5 junction vertices), then Lemma A + the cost filter
   on R49's 1,069 weak C4 candidates; u-shell flips for the U3SITE pairs, now the largest uncertified class at σ_max = 3
   (V20b bwl 27: 70; bwl 25 / 26: 21 + 21 at λ₃ = 5 and 9 + 9 at λ₃ = 2; F₃ λ₃ = 5: 29).
