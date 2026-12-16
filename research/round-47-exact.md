# Round 47 — track `exact`: a second reading of Theorem S (no gap found; the two sketched steps written out and formalised); U3SITE pairs through strongly reduced conjugates; budget 3 at the counting level; the non-exact non-C(7) classes are free-by-cyclic

No disproof is claimed. Nothing here is a counterexample to AC; no elimination candidate appeared.

Labels: **Lean** (theorem in `lean/ACResearch/Round47/ExactCheck.lean`, or earlier rounds' files as named), **proved** (paper
argument written here), **checked** (a step of Round 46's paper proof re-derived independently here, cell by cell), **external**
(literature), **computed** (reproduction command in §6, second check named), **open**.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Theorem S (σ ≤ 2) read a second time, every step re-derived from the cell bookkeeping of the cut-off sub-diagrams: no gap found.** The two steps Round 46 left at sketch level are written out: (i) *two runs on w*: a complement region meeting w twice cuts off a disc Z whose Gauss–Bonnet count in M's terms is Σ κ_M = 2 + (P − 2J) + G with G ≥ 1 (also with junction corners), positive although Z has no shell; (ii) *mixed levels*: below a block of a ≥ 1 interior level-1 regions the disc component has J = a + 1 junctions and P ≥ 3a + 2 path edges, hence ≥ a + 2 ≥ 3 shells. The empty rung in Case A (the region X is a 2-shell), the pinch, landings at junctions, the layer sides, the level recursion and the bead budget (including D_p = D_q) are re-derived and agree with Round 46 | checked; arithmetic **Lean** (20 theorems, `cutoff_identity`, `two_runs_excluded*`, `star_with_landed_junctions`, `mixed_level_shells`, `empty_rung_disc_identity`, `pinch_identity`, `caseA_budget`, `bead_shared_corner_region`, `level_two_consistency`, …); planar-topology facts external (Lyndon–Schupp V) |
| 2 | Small corrections to Round 46's text, none affecting a conclusion: the mixed-level parametrisation (J_Q is the number of junctions = a + 1, the bound is a + 2 ≥ 3, the "J_Q = 1" clause is vacuous); Σκ = 6χ + 2E₀ (E₀ = copy edges), immaterial because copy edges never lie inside the discs that are counted; the empty-rung exclusion needs the corner-degree argument written in §1.7 | checked |
| 3 | **The C++ enumeration read against the families**: every family of DR₂^full is enumerated as a superset with the bounds of Round 46 §1.9 (each bound re-derived); P_k computed greedily is exact (pos + mp(pos) is non-decreasing because subwords of pieces are pieces); raw layers: a run cannot contain two junctions (the column next to a landed junction has ≥ 2 edges) | checked (code reading, not a formal verification) |
| 4 | **Swap test** (Theorem S applied with a strongly reduced centre u′ ≠ u): on 35 (W, u′) built from the U3SITE balls, the Dehn-reduced ball words of length < 3(n − P₃) equal DR₂^full(u′): ball-only 0, enumeration-only 0 (the line's u, which has a 3-site, is always found) | computed |
| 5 | **Random descent** (independent of balls and diagrams: random relator conjugates of u, random Dehn descent): 402 (W, u) (17 Round 44 double caps, 35 strong centres, 350 closure lines), 646 Dehn-reduced partners of length < 3(n − P₃) found, 238 lines with a partner ≠ u: **0 outside DR₂^full(u)** | computed (own Python word library vs `round46_exact_dr2.cpp`); plus 300 synthetic (W, u), 0 outside (a weak test, §2.3) |
| 6 | **U3SITE pairs:** 57 of the 323 pairs (61 lines) are certified exact at L by Theorem S applied to a strongly reduced Dehn-reduced conjugate u′ of u (found in the ball of u): DR₂^full(u′; L) = {u, one DR₁/brick partner}, the partner joined to u inside cap L (`open42 --mincap`, excess 0). The other 266 pairs (197 (W, u)) have no strongly reduced word in their complete balls of cap max(L, \|u\|) + 2m + 4 (all 197 complete; the 3 balls at the budget belong to the 35 certified (W, u)), and every site flip of a 3-site of such a u Dehn-reduces back to u; on 196 of their 197 (W, u) the complete ball equals DR₂^full(u) computed from u itself (evidence that only the proof is missing) | computed; the 57 pairs exact at L given Theorem S + Proposition E0; the rest evidence only |
| 7 | **Budget 3 at the counting level:** Round 46 §4's list of σ = 3 shapes is incomplete. Besides strips with one defect, layers with three fans, double layers (J, k₁) ∈ {(1,1), (1,2), (2,2), (3,3)} and the triple layer (1, 1, 2, 5), budget 3 admits: a **mixed level with one interior region** (a = 1, a three-shell disc below it), a **bubble** (a disc hanging off v at a cut vertex, exactly three shells — Lemma 0 only excludes it for σ ≤ 2), **pockets** (a region meeting v twice around a three-shell disc), and **bead corners of degree 3** (cost 3). Four levels need σ ≥ 8 | Lean (`two_levels_cases_sigma3`, `three_levels_sigma3`, `four_levels_sigma3`, `mixed_level_sigma3`, `hanging_disc_on_v_sigma3`, `corner_degree_three_sigma3`); the list is a counting-level list, not a classification |
| 8 | σ = 3 lines of V20b bwl 27 (17,600 pairs, 35,252 lines): **not certified**. Ball samples (150 random pairs, centre u; the first 500 lines, centre s; caps L + 2m + 2 ≤ 47; 4 balls at the budget): ball-only 0, and **no Dehn-reduced word of length in [3(n − P₃), L]** (the range Theorem S does not cover) in any ball | computed (evidence only) |
| 9 | **Lemma F** (free-by-cyclic): if φ (the abelianisation) is nonzero on x and y and the φ-path of W has a unique top and a unique bottom vertex, then ker φ is free of rank w + 1 − \|φ(x)\| − \|φ(y)\| (w = width of the path; explicit collapse of the windows of the infinite cyclic cover). **Lemma H**: no interior vertex of a reduced disc diagram over such W attains the maximal or minimal height | proved (standard, cf. Brown 1987); the rank agrees with deg Δ on all 337 rows (computed) |
| 10 | **105 of the 113 non-exact non-C(7) classes of V20b bwl 27 (125 of 133 pairs, 1,542 of 1,550 lines) satisfy Lemma F**, and φ(s) = ±1 on every line, so G_W = F_r ⋊ ℤ and the partner sets are twisted conjugacy classes of F_r; both C(5) classes of the plan qualify (xxxxxxyXXXXYxyy rank 8, xxxxxyyxYXXXXYxyy rank 6) | computed (`round47_exact_brown.py`) + Lemma F |
| 11 | The three C(5) classes with s = xyxyxyxyxY (n 15, 17, 19): complete balls to cap 43 / 47 / 47 (4.8, 11.7 and 4.2 million words) contain the same 554 / 183 / 80 words ≤ 27 as at cap 31–35, all already in the closure's components: no new state, no FAMOPEN, nothing to separate. No finite-state DR for C(6) flat levels was built | computed (evidence only, not a certificate); C(6) DR open |

No elimination candidate: no new end state, no FAMESC, no FAMOPEN case was produced.

## 1. Theorem S: a second reading

### 1.0 What was checked, and how

Round 46 §1 states Theorem S (C(7), 2P₂ < n, not P3; u strongly reduced; v Dehn-reduced, conjugate to u, |v| < 3(n − P₃) ⇒
v ∈ DR₂^full(u)) and proves it on paper, with two steps at sketch level. This section re-derives the proof without using Round 46's
intermediate identities: every Gauss–Bonnet count is redone from the change of each cell's degree / edge numbers when a sub-diagram
is cut out of M (§1.2), and each step is checked against an explicit configuration. The arithmetic of every new count is in Lean
(`ACResearch.Round47.ExactCheck`, §5). What is *not* re-proved: the existence of a reduced annular diagram for conjugate cyclically
reduced words (Lyndon–Schupp V.5.2, external), and the elementary planar facts used throughout (a path through a region from one
boundary component to the same one cuts off a disc; the block decomposition of a planar 2-complex; Euler's formula). These are
standard and are listed where they are used.

### 1.1 Conventions and the curvature identity

W cyclically reduced, not a proper power, n = |W|, R the rotations of W^{±1}, pieces, m, P_k as in Rounds 38–46; C(7) ⇔ P₆ < n.
A reduced annular diagram M has interior edges labelled by pieces (two regions across an edge are not mirror images; for a region
adjacent to itself, as the ring region E of a double layer with boundary w·g·w₁·g⁻¹, the two readings g w₁ g⁻¹ w and
g w₁⁻¹ g⁻¹ w⁻¹ are distinct elements of R, so g is a piece too). Degree-2 vertices are deleted except marked ones. With
κ(x) = 6 − 2d(x) for a vertex and κ(D) = 6 − i(D) − 2e(D) for a region (i interior edges, e boundary edges, both with multiplicity),
Σ_x d = 2E, Σ_D i = 2E_int and Σ_D e = E_bd give

  Σ κ = 6(V − E + F) + 2E₀ = 6χ + 2E₀,

where E₀ is the number of edges with no region on either side (copy edges of a singular diagram). Round 46 writes 6χ; the two agree
on every sub-diagram that is actually counted (beads, cut-off discs, non-singular annuli contain no copy edge).

Every bound below uses four facts: (F1) an interior region has i ≥ 7 (its boundary is a product of i pieces, C(7)); (F2) a region with
one edge, on u, has i ≥ 4 (else its arc is a 3-site of u); (F3) a region with one edge, on v, has i ≥ 3 (i ≤ 2 gives an arc
≥ n − P₂ > n/2 on the Dehn-reduced v), with equality exactly for a *shell* (arc ≥ n − P₃); (F4) a region with e ≥ 2 boundary
edges, none of whose boundary vertices is a degree-2 marked vertex, has i ≥ e (consecutive boundary edges of one region meet at a
vertex of degree 2, which is deleted unless marked).

### 1.2 The cut-off bookkeeping

Let Z ⊂ M be a disc sub-diagram (closure of a union of regions) whose boundary is made of edges of M. For a region D ⊂ Z let s_D
be the number of edges of ∂D that are interior in M and lie on ∂Z, grouped into ρ_D maximal runs (consecutive along ∂Z, separated
only by vertices of Z-degree 2, which are deleted in Z unless marked). Then i_Z(D) = i_M(D) − s_D and e_Z(D) = e_M(D) + ρ_D (+ the
runs split at marked vertices), so κ_Z(D) = κ_M(D) + s_D − 2ρ_D. A vertex x of Z keeps its term unless edges at x leave Z:
d_Z(x) = d_M(x) − (number of edges at x outside Z), κ_Z(x) = κ_M(x) + 2·(that number). This one rule gives every identity below.

### 1.3 Budgets (checked; Lean Round 45 `defect_budget`, Round 46 `bead_budget`, Round 47 `bead_shared_corner_region`)

*Annulus.* χ = 0, E₀ = 0. By (F1)–(F4) and d ≥ 3 at every vertex, every term is ≤ 1 and the terms equal to 1 are the shells. Shell
arcs are disjoint arcs of v of length ≥ n − P₃, so σ := #shells ≤ ⌊|v|/(n − P₃)⌋ ≤ 2 and Σ_{non-shells}(−κ) = σ. Consequences
used below: at most one vertex of degree 4 (defect 2), none of degree ≥ 5; an interior region has i ≤ 8; when σ = 2 and a vertex
of degree 4 exists, every other cell is flat or a shell.

*Bead.* A bead B is a disc with boundary α (on u) and β (on v) meeting at marked corners p, q; Σ_B κ_B = 6. Non-corner cells obey
the annulus bounds (F1)–(F4). For a corner of B-degree d ≥ 3 the term is ≤ 0 and no region holds both boundary edges at it, so its
cost 3 − κ(p) − max(κ(D_p), 0) is ≥ 3. For d = 2 the corner region D_p holds both boundary edges at p; if D_p ≠ D_q and e(D_p) = 2,
cost + defect = i(D_p) − 1 (κ(D_p) = 2 − i); if e(D_p) ≥ 3 then i ≥ e − 1 ≥ 2 and cost + defect ≥ 3. If D_p = D_q = D and B has
more than one region, D holds four boundary edges at the two corners, at least three distinct (a single α-edge and a single β-edge
would make ∂D = αβ⁻¹, i.e. D = B), and i(D) ≥ 1 (D ≠ B): κ(D) ≤ 6 − 1 − 6 = −1 and 6 = 2 + 2 + κ(D) + #shells + (≤ 0) gives
#shells ≥ 3 (Lean `bead_shared_corner_region`). So #shells(B) = Σ(costs) + Σ(defects) with every summand ≥ 0, every bead with
two or more regions has both corners of degree 2 when σ ≤ 2, and a one-region bead is a relator αβ⁻¹ with |α| = |β| = n/2.

### 1.4 Lemma 0 and the shape of M (checked)

M is connected, planar, homotopy equivalent to a circle. Its blocks (maximal 2-connected subcomplexes and bridges) form a tree; by
Mayer–Vietoris exactly one block carries H₁, and it is either a non-singular annulus or a cyclic chain of beads and copy edges. Every
other block hangs off at a cut vertex. A hanging tree would make u or v not cyclically reduced. A hanging disc lies in one
complementary region, so its boundary lies on u or on v; take a leaf block Z (attached at one vertex p). On u: p has Z-degree 2
(term 2) or ≥ 3 (term ≤ 0); the region holding both boundary edges at p has e ≥ 2, i ≥ 1 (a single region would put a relator inside
u), so κ ≤ 1; every other region is ≤ 0 by (F1), (F2), (F4); total ≤ 3 < 6 (Lean Round 46 `hanging_disc_on_u`). On v the same
count with shells gives ≥ 3 shells, impossible for σ ≤ 2 (`hanging_disc_on_v`). So M is a non-singular annulus or a cyclic chain of
beads and copy edges.

### 1.5 The core of a non-singular M (checked)

N = regions with an edge on u. (a) No region meets u in two edges, (b) two regions of N that share an edge are consecutive along u:
otherwise a path through the region(s) cuts off a disc Z bounded by an arc of u and a path γ of G ≥ 1 edges of the region(s). By
§1.2, Z's regions have κ_Z = κ_M − g + 2c (c ≤ 2 merges at the two corners in total), vertices keep their terms except the corners
(≤ 0 after deletion) and, in case (b), the end of the shared edge (≤ +2); no region of Z is a shell (Z avoids v): Σ_Z ≤ −1 + 4 + 2 = 5 < 6.
So the u-edges e₁, …, e_J lie on distinct regions D₁, …, D_J in this order. At the vertex y_j between e_j and e_{j+1}: degree 3 — one
interior edge, the *rung* shared by D_j and D_{j+1} (a second shared edge would again cut off a disc); degree 4 — an *empty rung*
(two interior edges e_L, e_R at y_j, a region X between them; §1.7); degree ≥ 5 is over budget. A column with no inner edge would be
a 2-site of u. The inner boundary of N is the *core word* w = c₁ ⋯ c_J, *junctions* z_j = lower ends of rungs. w cannot touch itself:
the disc it would enclose has only non-shell regions and Gauss–Bonnet 4 + (P − 2J′) > 0 (the identity of §1.8 with G = 0 and one
marked corner of term 2).

### 1.6 Case A — some column reaches v (checked; Lean Round 45 `two_shells_of_gauss_bonnet`, `strip_counting`, `BT.cherry_of_internal`; Round 47 `caseA_budget`)

The complement P = M ∖ N splits into discs Y, each bounded by an arc π of w (P edges, J junctions and k landing points strictly
inside, P = J + k + 1) and an arc of v, with two corners of M-degree 3 + x on v. At a corner of degree 3 the three edges are the
π-edge and two v-edges, so the column on the other side has the second v-edge: the *end column* reaches v there.

*(★).* By §1.2: regions κ_Y = κ_M + s − 2ρ, Σ s = P, Σ ρ = k + 1 (junctions of M-degree 3 are straddled and deleted); the corners
lose one edge each (κ_Y = κ_M + 2 = 2 − 2x); every other vertex keeps its term. Gauss–Bonnet (6):
Σ_Y κ_M(regions) + V = 2 + (P − 2J) + 2x_α + 2x_β, V = the other vertex terms (Lean Round 46 `disc_component_identity`). If ℓ junctions
inside π carry a landing edge of Y (M-degree 4, not straddled), the runs increase by ℓ and those vertices stay with κ_Y = κ_M + 2;
the identity is unchanged with their terms (−2 each) inside V, so #shells ≥ 2 + (P − 2J) + 2x_α + 2x_β + 2ℓ (Lean
`star_with_landed_junctions`, `landed_junction_needs_four`).

*Covering.* A column whose inner edge path lies inside π between two consecutive junctions with a single edge would be a (1,3)
column, a 3-site of u; so P ≥ 2J for J ≥ 1, and J = 0 would need two v-arcs on one column (e = 3, κ ≤ −3). Hence every Y holds
≥ 2 shells.

*Budget.* Two components need 4 shells. With one component: an end column has e = 2 (u and v), two rungs and ≥ 1 π-edge, κ ≤ −1;
both ends on one column (the strip wraps round) gives κ ≤ −2. With σ = #shells ≤ 2 and Σ defects = σ (Lean `caseA_budget`):
exactly two shells, P = 2J, x = 0, ℓ = 0, the end columns (2,3), every other cell flat, every vertex of degree 3.

*The strip.* Flat regions of Y with an edge on v are (1,4); (0,6) is excluded by C(7); (2,2) (two v-arcs) cuts off a pocket that
needs ≥ 3 shells (Round 45 `pocket_needs_three_shells`; the count is §1.4's with shells allowed). So every region of Y has one
v-arc, and the interior edges of Y form a forest whose vertices have degree 3. A vertex with one edge below and two above would
enclose a region without a v-arc (interior, κ ≤ −1): every tree is rooted at one landing point on w with its leaves on v, binary.
A tree with an internal node has a cherry (Lean `BT.cherry_of_internal`), whose region has i = 2: a 2-shell, impossible. So every
tree is one edge from v to w, t = J regions (Lean `strip_one_layer`), each straddling exactly one junction (end regions i = 3,
middle regions i = 4; `strip_region_types`). This is Round 45's staggered strip; with one reaching column it is the wrapped-round
strip (|π| < |w|).

### 1.7 Vertices of degree 4 (checked; Lean Round 46 `empty_rung_*`, `pinch_budget`; Round 47 `empty_rung_disc_identity`, `pinch_identity`)

A vertex of degree 4 uses the whole budget: σ = 2, every other cell is flat or a shell.

*Empty rung y on u.* X (between e_L and e_R) has no edge on u (else a column touching u at an edge and at y: the cut-off disc of §1.5),
is not interior (κ ≤ −1), so X reaches v.
- *Some column reaches v (Case A).* X lies in a disc component Y. Its end columns are flat; a column with two non-empty rungs, an
  edge on v and a π-edge is (2, ≥ 3): so both end columns are the columns D_j, D_{j+1} next to y (one non-empty rung each). Flat with
  e = 2 means i = 2: the rung and e_L, so e_L (and e_R) run from y straight to v, ending at p_L, p_R. Y is the disc bounded by
  e_L e_R and the arc of v from p_L to p_R. If Y had a region R ≠ X with a v-arc at p_L, the edge separating X from R at p_L would
  give p_L degree 4 (over budget); so X holds the v-edges at both corners, a second v-arc of X would make it (2, ≥ 3), and Y = X with
  i(X) = 2: a 2-shell, impossible. (Gauss–Bonnet for Y with y marked gives Σ κ_M + V = 2 exactly, Lean `empty_rung_disc_identity`,
  consistent with this.)
- *No column reaches v.* All complement regions are flat or shells, so none is interior and the complement is one layer on w, whose
  junctions are the J − 1 rung ends and y (straddled by X, s = 2). Columns are (1,4): ℓ = 3 − r landing points (r non-empty rungs),
  Σ ℓ = J + 2 (Round 46 `empty_rung_layer_count`), k = J + 2 regions, two fan shells (one over each column next to y): a *rung layer*.

*Pinch* (w touches v at a non-junction vertex y; at a junction the degree is ≥ 5). Cut at y: a disc Y along all of w with both
corners at y; the two corner copies have κ_Y = 2 each, κ_M(y) = −2, so Σ κ_M + V = 2 + (P − 2J) (Lean `pinch_identity`), P ≥ 2J
(the column through y contributes ≥ 1 edge on each side), and the budget forces the strip equality case: a *wrapped strip*, U = 0.

*Landing at a junction.* In Case A it costs 2 on top of the end columns (or ℓ ≥ 1 in (★): ≥ 4 shells). In Case B every
complement region is flat, hence a layer with J − 1 straddlers and 2 fans; at the landed junction the two edges belong to different
regions and the core word may cancel there (one site, cascades possible): a *raw layer*. A run cannot contain two junctions: the
column next to the landed junction has ≥ 2 edges (a single edge would make it (1,3)).

### 1.8 Case B — the annular complement (the two sketched steps written out; Lean Round 47 `cutoff_identity`, `two_runs_excluded*`, `mixed_level_*`; Round 46 `level_step`, `three_levels_impossible`, `two_levels_cases`)

No column reaches v, w and v are disjoint (no pinch): P is an annulus between w and v. *Level 1* = regions of P with an edge on w.

*Step (i): one run on w (written out).* Suppose a region Q of P meets w in two runs. A path through Q joining them cuts off a disc
Z between Q and an arc π of w, on the side away from v (the other side contains v). Z is bounded by π (P = J + k + 1 edges) and
G ≥ 1 edges of Q. Bookkeeping §1.2: Z's regions κ_Z = κ_M + s − 2ρ − g (Σ s = P, Σ ρ = k + 1, Σ g = G); straddled junctions deleted;
the two corners are landing points of Q's runs (M-degree 3 + z, they lose Q's w-edge): κ_Z = κ_M + 2; all other vertices keep their
terms. Gauss–Bonnet: Σ κ_M + V = 2 + (P − 2J) + G (Lean `cutoff_identity`). Z has no edge on v, so no shell, and the left side is
≤ 0, while covering gives P ≥ 2J: contradiction (Lean `two_runs_excluded`). If a corner is a junction (a landing at a junction, M-degree
4 + z, κ_Z = κ_M + 4), the adjacent column is fully covered and P ≥ 2J + 1 (one junction corner) or P ≥ 2J + 2 (two); the identities
become Σ = (P − 2J) + G resp. P − 2J − 2 + G, again positive (Lean `two_runs_excluded_junction_corner`,
`..._two_junction_corners`). The same argument applies to complement regions in Case A and to level-(i+1) regions on the inner word of
an interior level i (whose regions play the columns, with ≥ 3 bottom edges instead of the covering lemma).

*Runs have s ≤ 2 edges.* The interior vertices of a run are junctions; three edges straddle two junctions and cover the column
between them with one edge: a (1,3) column, a 3-site of u. At level i + 1 the same covers a level-i bottom with one edge, leaving
that interior region with i ≤ 5.

*Step (ii): mixed levels (written out).* Suppose some level-1 regions reach v and some do not. A maximal block of a ≥ 1 consecutive
non-reaching regions Q₁, …, Q_a lies between reaching regions R_L, R_R (possibly R_L = R_R). Each Q is interior (no u-edge, no
v-edge), has one run of s ≤ 2 edges, a single side edge on each side (at the lower end y of a side the third edge goes into a third
region), and b bottom edges: s + 2 + b ≥ 7, so b ≥ 3. The disc Y below the block is bounded by R_L's boundary from v up to y₀
(≥ 1 edge; y₀ on v would be a vertex of degree 4 next to the defect of Q₁), the bottoms of Q₁, …, Q_a, and R_R's boundary down to v
(≥ 1 edge). Its junctions are y₀, …, y_a (degree 3, straddled): J = a + 1, P ≥ 3a + 2. (★) gives ≥ 2 + (3a + 2) − 2(a + 1) = a + 2 ≥ 3
shells (Lean `mixed_level_shells`, `mixed_level_excluded`). So with σ ≤ 2 every level is all-reaching or all-interior.
*Correction of the parametrisation:* Round 46 writes "J_Q non-reaching regions … P ≥ 3(J_Q − 1) + 2 … ≥ J_Q + 1 shells, and J_Q = 1
forces a 2-shell". The Lean lemma `component_below_interior_layer` is right with J_Q = the number of junctions = a + 1; then the bound
is a + 2 ≥ 3 and the J_Q = 1 clause never applies. The conclusion is unchanged.

*Layer.* If all level-1 regions reach v: consecutive ones R_j, R_{j+1} meet at a landing point x_j; their common side runs from x_j
to v in one edge, since otherwise the disc between them below the side's lower end has J = 1 and needs two shells, and the strip
equality gives one region with two interior edges, a 2-shell (Lean `layer_sides_single_edge`, Round 46 `strip_with_one_junction`).
So every layer region is (1, s + 2): fans (s = 1) are shells, straddlers (s = 2) flat; σ = k − J (Round 46
`single_layer_fan_shells`); the core's defect is Σ(ℓ_C − 1) = k − J (`layer_identity`).

*Levels.* If no level-1 region reaches v, all are interior: k_{i+1} = Σ (b − 1) ≥ 3k_i − k_{i−1} (k₀ = J, Σ s = k_{i−1} + k_i;
`level_step`), the last level h is a layer with σ = k_h − k_{h−1} fans. Bookkeeping check: core J − k₁, interior level Σ(6 − i),
fans k₂ − k₁ add up to 0 (Lean `level_two_consistency`). Three levels need σ ≥ 3 (`three_levels_impossible`); two levels leave
(J, k₁) = (1, 1) with k₂ ∈ {2, 3} or (2, 2) with k₂ = 4 (`two_levels_cases`, `one_interior_region`): the *double layers*.

### 1.9 Beads (checked)

In a bead B with σ(B) ≤ 2 both corners have degree 2 (§1.3). N_B (regions with an edge on α) is a ladder from D_p to D_q ((a), (b)
as in §1.5, the cut-off discs avoiding β and the corners). B ∖ N_B consists of discs between the inner word of N_B and β (N_B reaches
β at both corners), each with ≥ 2 shells by (★); an empty rung inside B (the argument of §1.7, the end columns being the columns next
to y or corner regions of cost 0) and a pinch inside B (it splits a component or adds 2) are over budget. Hence every bead with no
shell is a one-layer bead (DR₁'s bead chains), a bead with one shell is impossible, and at most one bead carries a strip, whose end
columns are corner regions with i = 2 (cost 1) or (2,3) columns: the *bead strips*.

### 1.10 Bounds and the program (checked; code reading)

Re-derived: strips — λ = L − 2(n − P₃) ≥ |U| + (t − 2)(n − P₄) (end shells ≥ n − P₃, middles ≥ n − P₄ ≥ 1), |w| ≤ λ + tP₂,
uncovered columns ≤ λ, end columns ≤ λ + m (wrapped ≤ λ + 2m), covered ≤ 2m; layers — ℓ_C ≤ 3 (Σ(ℓ − 1) = σ ≤ 2), columns ≤ 4m,
at most two over 2m, J(n − P₄) + σ(n − P₃) ≤ L, |w| ≤ JP₂ + σm (raw layers: J − 1 straddlers, the same |w| bound); rung layers —
J(n − P₄) ≤ λ, columns ≤ 3m, |w| ≤ JP₂ + 2m; double layers — ≤ 2 columns, |w| ≤ 2P₂. Reading of
`experiments/round46_exact_dr2.cpp` against §1.5–1.9: `cores` enumerates every annular ladder / bead chain with the stated column,
long-column and |w| bounds (a superset for each family, filtered by `sok`/`lok`); `strips` allows 0 or 1 junction per segment (the
diagrams need exactly 1) and prunes only by the final shell ≥ n − P₃; wrapped strips start at a non-junction point and cover w;
`layers` allows runs with at most one junction in the closed segment (normal, fan and raw-layer runs); double layers enumerate rings
of J ≤ 2 regions each straddling one junction with bottoms of any length; rung layers use cores with exactly one empty side.
P_k is computed greedily: this is exact because a suffix of a piece is a piece, so mp(pos + 1) ≥ mp(pos) − 1 and pos + mp(pos) is
non-decreasing (the greedy jump reaches furthest). No omission was found. This is a reading, not a formal verification; §2 adds two
independent computational checks.

### 1.11 Verdict

Every step of Theorem S (σ ≤ 2) was re-derived; the two sketched steps hold with complete counts (§1.8), and no configuration
escaping DR₂^full was found. What remains unformalised: the planar-topology inputs named in §1.0 (external, standard), and the
correctness of the C++ enumeration beyond the reading of §1.10 and the tests of §2. With those caveats, the 700,178 certificates of
Round 46 §2.2 are certificates of exactness at L (Theorem S + Proposition E0). An independent check by the coordinator of this second
reading is still advisable before the label "proved" is upgraded.

## 2. Independent computational checks of Theorem S

### 2.1 Swap test (computed)

Theorem S applies to any strongly reduced centre. For the 232 distinct (W, u) of the 323 U3SITE pairs, the complete ball of u at
cap max(L, |u|) + 2m + 4 (`open42 --ballwords`, budget 400,000; 3 balls at the budget) was scanned with an own Python library
(`experiments/round47_exact_wordlib.py`: pieces, P_k, Dehn-reducedness, k-sites, written independently of the C++) for Dehn-reduced
words without a 3-site: 35 (W, u) have one (u′). With u′ as the centre, `dr2 --full compare` on the same ball words, LM = 3(n − P₃) − 1:
**35/35 lines ball-only 0, enumeration-only 0**; the Dehn-reduced ball words are exactly {u, u′} = DR₂^full(u′) on every line. The
line's own u (which has a 3-site, so Theorem S cannot be applied from it) is produced from u′ on every line (as a ladder or brick
partner).

### 2.2 Random descent (computed)

`experiments/round47_exact_randdesc.py` (own Python library): for (W, u) with u strongly reduced, 2,000 trials of: insert 1–3 random
conjugates g r g⁻¹ (r ∈ R, |g| ≤ 3) at random positions, conjugate by a random word of length ≤ 2, cyclically reduce, then Dehn-descend
choosing the long subword and the relator at random. Every Dehn-reduced result of length < 3(n − P₃) is a partner, and Theorem S says
it lies in DR₂^full(u). Inputs: Round 44's 17 double-cap (W, u) with 2P₂ < n (strip partners exist), the 35 strong centres of §2.1,
and 350 random closure pairs (40 MULTI + 30 EXACT1 from each of V20b bwl 27, E562 bwl 34, F₃ bwl 21, E562 bwl 32, V20b bwl 26).
Result: **402 lines, 646 partner words, 238 lines with a partner other than u, 0 words outside DR₂^full(u; 3(n − P₃) − 1)**
(`dr2 --full info`, step budget 5·10⁷, no budget hit). This test knows nothing of diagrams or balls.

### 2.3 Synthetic relators (computed; a weak test)

`experiments/round47_exact_synth.py 4748 100 3 14 24`: 100 random relators of length 14–24 with C(7), not P3, 2P₂ < n (275 random
words tried), 3 strongly reduced words u each, built as products of 2–6 random pieces of length ≥ 2 (300 (W, u)); random descent
as in §2.2 (seed 4749, 2,000 trials each) against `dr2 --full info`: **300 lines, 306 partner words, 0 outside DR₂^full(u)**. The test
is weak: random words of this kind are almost rigid (294 lines have DR₂^full(u) = {u}, 6 have two words, and random descent found
both on those 6). The closure-derived inputs of §2.2 are the meaningful test.

## 3. Question 2: the U3SITE pairs and budget 3

### 3.1 U3SITE pairs through a strongly reduced conjugate (computed; exact at L given Theorem S)

**Rule.** If u (the Dehn reduction of s) has a 3-site but some Dehn-reduced conjugate u′ is strongly reduced, Theorem S applied to u′
gives: every Dehn-reduced partner of length ≤ L < 3(n − P₃) lies in S = DR₂^full(u′; L) (|u′| is not restricted by the theorem). If
every word of S is joined to u inside cap L, Proposition E0 (Dehn descent from s to u inside cap |s|, from any partner t of length
≤ L to a word of S inside cap |t|) makes the line exact at L.

**Run.** For the 35 (W, u) of §2.1 (51 (closure, W, u, L) rows), `dr2 --full info W u′ L`: S = {u, one other word} on all 51 (the
other word a DR₁ ladder/bead or brick partner); `open42 --mincap` joins it to u at cap ≤ L on all 51 (excess 0). **Certified: 57 of
the 323 U3SITE pairs (61 lines)** — V20b bwl 27 14 pairs / 16 lines, bwl 26 15 / 16, bwl 25 6 / 7, E562 bwl 34 6 / 6, bwl 32 3 / 3,
F₃ bwl 21 11 / 11, V22 bwl 24 2 / 2. The other 266 pairs (271 lines) have no strongly reduced Dehn-reduced word in the complete balls
(their balls have 1 or 2 Dehn-reduced words); they need Theorem S with shells on u (open).

**Site flips (computed).** `experiments/round47_exact_u3flip.py` searches strongly reduced conjugates directly: flip a k-site
(k ≤ 3) of u (replace a = r[:l] by r[l:]⁻¹), cyclically reduce, Dehn-reduce greedily, repeat (depth 3, ≤ 500 words). On the 35
certified (W, u) it finds a strongly reduced u′ for 34 after one flip; on the 197 (W, u) of the 266 open pairs it finds none, and a
depth-6 rerun shows why: **every flip of every 3-site of an open u Dehn-reduces back to u** (orbit size 1 on all 197). So the open
pairs are not reachable by changing the centre; they need Theorem S with shells on u (lead 2).

**The open pairs against DR₂^full(u) (computed; evidence for lead 2).** `dr2 --full compare` on the complete balls of the 197
open (W, u), centred at the u with the 3-site, LM = 3(n − P₃) − 1: 196 compared (one u is longer than LM), **ball-only 0 and
enumeration-only 0 on all 196** (187 balls with the single Dehn-reduced word u, 9 with two). So on these lines the enumeration
DR₂^full(u) is already right without the hypothesis "no 3-site"; a Theorem S with shells on u would certify them if it needs no new
family. Evidence only.

### 3.2 Budget 3 at the counting level (Lean; not a classification)

With σ = 3 the total defect is 3. The counting steps of §1 give (Lean, §5): one disc component (two need 4 shells) with three shells
and one unit of slack (P = 2J + 1, an end column (2,4), a (1,5) region, an interior i = 7 region inside Y, or a corner of degree 4 —
the last needs 2 and is out); layers with three fans; two levels (J, k₁) ∈ {(1,1), (1,2), (2,2), (3,3)}
(`two_levels_cases_sigma3`); three levels only (1, 1, 2, 5) (`three_levels_sigma3`); four levels σ ≥ 8 (`four_levels_sigma3`);
a vertex of degree 4 plus one unit (empty rung, pinch or junction landing with one defect). **Not in Round 46's list:**
- a mixed level with exactly one interior level-1 region over a three-shell disc (`mixed_level_sigma3`: a = 1, P = 5);
- a *bubble*: a disc hanging off v at a cut vertex with exactly three shells, everything else flat (`hanging_disc_on_v_sigma3`) — a
  singular configuration in which v contains a Dehn-reduced subword equal to 1 in G of length ≥ 3(n − P₃);
- a *pocket*: a region with two v-arcs around a three-shell disc;
- a bead corner of degree 3 (cost exactly 3, `corner_degree_three_sigma3`).
So any σ = 3 extension of DR₂^full must include these shapes. The classification of each (the strip with one defect alone has
several sub-shapes, and the dual forest changes when i ∈ {3, 4, 5}) was not done; the 35,252 SKIP-SIGMA lines stay uncertified.

### 3.3 Ball sample of σ = 3 lines (computed; evidence only)

V20b bwl 27 has 17,640 SKIP-SIGMA pairs in Round 46's certify output, 17,600 of them with σ_max = 3 (35,252 lines; these are the
pairs with 3(n − P₃) ≤ L, so partners of length in [3(n − P₃), L] are not covered by Theorem S). Two samples
(`round47_exact_runs.sh s3`, comparison by `experiments/round47_exact_s3cmp.py`, which tests Dehn-reducedness with the own Python
library and takes DR₂^full(u; L) from `dr2 --full info`):
- 150 pairs at random (seed 4703), centre u = the Dehn reduction of s (148 of the 150 u strongly reduced), complete balls of cap
  min(60, L + 2m + 2) (caps 37–47; `open42 --ballwords`, budget 400,000; 1 ball at the budget);
- the first 500 lines in file order, centre s, the same rule for the cap (caps 37–45; 3 balls at the budget).

In every ball: **ball-only 0** (every Dehn-reduced ball word of length ≤ L lies in DR₂^full(u; L)) and **no Dehn-reduced word of
length in [3(n − P₃), L]**, i.e. the range that Theorem S does not cover is empty in every sampled ball. The Dehn-reduced partner set
in the ball is {u} on 643 lines and {u, one DR₂ partner} on 2 lines (one line has |u| = 28 > L and no word ≤ L). Evidence only: a
complete ball at a finite cap is not a certificate (and 4 balls hit the budget). The full list (17,600 balls, ≈ 0.4 s each, about
2 h in two segments) was not run; it would still be evidence, not a certificate — the certificate needs the σ = 3 classification
of §3.2.

## 4. Question 3: non-C(7) — the failing classes are free-by-cyclic; the three C(5) classes with s = xyxyxyxyxY

No finite-state DR for C(6) flat levels was built (time went to Questions 1–2). What was done: a structural reading of the classes
that are not exact at L = 27 (Round 45 §3.1–3.2, `results/round45_exact_nonc7.txt`), and complete balls far beyond the earlier caps
for the three C(5) classes whose short word is s = xyxyxyxyxY.

### 4.1 Free-by-cyclic structure (proved; standard, cf. K. S. Brown, Invent. Math. 90 (1987), §4)

W cyclically reduced, exponent sums (e_x, e_y) with gcd 1, φ: G_W → ℤ the abelianisation, φ(x) = e_y, φ(y) = −e_x. The φ-path of
W is the cyclic sequence of its n prefix heights; w = max − min is its width.

**Lemma F.** If φ(x), φ(y) ≠ 0 and the φ-path of W attains its maximum at exactly one vertex and its minimum at exactly one vertex,
then ker φ is free of rank r = w + 1 − |φ(x)| − |φ(y)|; so G_W ≅ F_r ⋊ ℤ.

*Proof.* Let X̃ be the infinite cyclic cover of the presentation complex belonging to φ: vertices ℤ (heights); for every j an x-edge
{j, j + φ(x)} and a y-edge {j, j + φ(y)}; for every j a 2-cell R_j attached along the lift of W starting at height j, whose corners
have heights j + (path heights), the top at height j + M and the bottom at j + m, each at exactly one corner. Let X̃[a, b] be the full
subcomplex on the heights a, …, b (an edge or a cell belongs iff all its vertices do). Let b − a ≥ w. In X̃[a, b + 1] the vertex
b + 1 has exactly two edges, the x-edge and the y-edge going down from it (for each generator exactly one of its two edges at b + 1
goes down). A cell R_j of X̃[a, b + 1] has j + M ≤ b + 1, and contains the vertex b + 1 only if j + M = b + 1; and R_{b+1−M} does lie in
X̃[a, b + 1] because b + 1 − M + m = b + 1 − w ≥ a. Its corner at b + 1 is its unique top corner; the two letters around the top are an
up-letter and a down-letter, which belong to different generators because W is cyclically reduced (xX, Yy are excluded), so they
are exactly the two edges at b + 1, and each of them occurs on ∂R_{b+1−M} only at that corner. So the x-edge is a free face:
collapse it with R_{b+1−M}, then the vertex b + 1 with its y-edge. Hence X̃[a, b + 1] ↘ X̃[a, b], and symmetrically (unique bottom)
X̃[a − 1, b] ↘ X̃[a, b]. X̃ is the increasing union of the windows, so X̃ ≃ X̃[0, w], which has exactly one cell, with a free face; so
ker φ = π₁(X̃) is free of rank E − 1 − V + 1 with V = w + 1, E = (w + 1 − |φ(x)|) + (w + 1 − |φ(y)|), i.e. r = w + 1 − |φ(x)| − |φ(y)|. □

Second check (computed): H₁(ker φ) = ℤ[t^{±1}]/(Δ), so Δ (Fox calculus) must be monic with constant ±1 and of degree r. On all 337
rows of the survey below that satisfy the hypothesis, deg Δ = w + 1 − |φ(x)| − |φ(y)| and Δ is monic with constant ±1
(`experiments/round47_exact_brown.py`).

**Lemma H (maximum principle; proved).** Under the hypothesis of Lemma F, in a reduced van Kampen diagram D over ⟨x, y | W⟩ (lifted
to X̃, heights on its vertices) no interior vertex attains the maximum or the minimum of the height over D. So every vertex of D has
height in [min_{∂D}, max_{∂D}].

*Proof.* Let p be interior with h(p) = max_D h. Every cell C at p has all its corners at height ≤ h(p), so each of its corners at p is
a top corner; C has one top corner, hence exactly one corner at p, and C maps to R_{h(p)−M}. The corners at p are cyclically ordered;
there are at least two (a single corner would identify the two different edges at its top). Two consecutive cells C, C′ share an
edge e at p; e maps to the x-edge or the y-edge at the top of R_{h(p)−M}, which occurs once on its boundary; so C and C′ are both
attached to e at the same position of W, from opposite sides: a cancelling pair, contradicting reducedness. Same for the minimum. □

Lemma H bounds the heights of disc diagrams, not their area, and does not bound annular diagrams (along an annulus of a word with
φ = 1 the height drifts by 1 per turn): it is a tool for Round 48, not a cap bound.

### 4.2 Survey (computed)

On every row of Round 45's non-C(7) list (345 rows: 133 NONEXACT, 12 INCONCL, 200 MULTIDR; 121 relators): φ(s) = ±1 on all 345
(as it must be: ⟨x, y | W, s⟩ is trivial), and **113 of the 121 relators satisfy Lemma F's hypothesis**. Among the **113 classes that
are not exact at L = 27** (133 pairs, 1,550 lines): **105 classes, 125 pairs, 1,542 lines are free-by-cyclic** (C(2) 1 pair, C(3) 12,
C(4) 19, C(5) 58, C(6) 35); the other 8 classes (8 lines) are not covered (4 with only the maximum unique, 2 with only the minimum
unique, 1 with neither, 1 with φ(x) = 0). The two C(5) classes of the plan: xxxxxxyXXXXYxyy (n 15, φ = (2, −3), w = 12, rank 8,
Δ = t⁸ − t⁷ + t⁶ − t⁵ + t⁴ − t³ + 2t² − 2t + 1, not symmetric, so G_W is not a knot group) and xxxxxyyxYXXXXYxyy (n 17, w = 10, rank 6,
Δ = t⁶ − 2t⁵ + 2t⁴ − t³ + 2t² − 2t + 1); for these two and xxxxxxyXXXXXYYxyxyy (rank 9) Δ has roots off the unit circle (largest
moduli 1.122, 1.322, 1.199; numpy), so the monodromy acts on H₁(F_r) with spectral radius > 1 (exponential growth; whether ψ is
atoroidal, i.e. G_W hyperbolic, was not checked; KBMAG is not installed). For a line (W, s) with φ(s) = 1, choosing t = s gives G_W = F_r ⋊_ψ ⟨s⟩ and the conjugates of s
are the elements f ψ(f)⁻¹ s (f ∈ F_r): partner sets are ψ-twisted conjugacy classes of F_r.

### 4.3 The three C(5) classes with s = xyxyxyxyxY (computed; evidence only)

The relators xxxxxxyXXXXYxyy (n 15, 1,116 closure lines), xxxxxyyxYXXXXYxyy (n 17; its closure lines have long s, |s| 30–32, whose
balls contain xyxyxyxyxY) and xxxxxxyXXXXXYYxyxyy (n 19, 136 lines) share the short word s = xyxyxyxyxY. Complete balls of s
(`open42 --ballwords`, LMAX 27, budget 14,000,000; `round47_exact_runs.sh c5`):

| W | cap: complete ball size | words ≤ 27 |
|---|---|---|
| xxxxxxyXXXXYxyy | 31: 5,252; 35: 49,520; 39: 484,811; **43: 4,784,768** | 554 at every cap (the same set) |
| xxxxxyyxYXXXXYxyy | 27: 183; 31: 1,649; 35: 14,886; 39: 136,341; 43: 1,260,057; **47: 11,676,366** | 183 at every cap |
| xxxxxxyXXXXXYYxyxyy | 27: 79; 31: 630; 35: 5,610; 39: 50,848; 43: 462,435; **47: 4,212,133** | 79 at cap 27, then the same 80 |

(The n 17 class's long-s balls at cap 38–40 had hit Round 46's 100,000 budget; from the short word the balls are complete to cap
47.) So the partner sets ≤ 27 of these three classes are stable from cap 31 to cap 43/47, and they are exactly the sets that the
earlier re-explorations already joined to the closure (`results/round45_exact_capcls.txt`: from xyxyxyxyxY, n 17 at cap 36 — 183
words ≤ 27, all merged, NEW 0 — and n 19 at cap 31 — 80, NEW 0; `results/round46_exact_capcls.txt`: n 15 at cap 35 — 553 merged +
1 NEW): no new state, nothing for phase 2, no FAMOPEN, no separation needed. This is
**not** a certificate: neither Theorem S nor Proposition E0 applies (C(5)), and Lemma F gives no cap bound.

## 5. Lean

`lean/ACResearch/Round47/ExactCheck.lean`, namespace `ACResearch.Round47.ExactCheck` (`nice -n 5 lake env lean
ACResearch/Round47/ExactCheck.lean`: no errors, no warnings; no `sorry`, no `native_decide`). 20 theorems; `#print axioms` (scratch
copy with one `#print axioms` per theorem) gives [propext, Classical.choice, Quot.sound] for every one: `cutoff_identity`,
`two_runs_excluded`, `two_runs_excluded_junction_corner`, `two_runs_excluded_two_junction_corners`, `star_with_landed_junctions`,
`landed_junction_needs_four`, `mixed_level_shells`, `mixed_level_excluded`, `empty_rung_disc_identity`, `pinch_identity`,
`caseA_budget`, `layer_sides_single_edge`, `bead_shared_corner_region`, `level_two_consistency`, `two_levels_cases_sigma3`,
`three_levels_sigma3`, `four_levels_sigma3`, `mixed_level_sigma3`, `hanging_disc_on_v_sigma3`, `corner_degree_three_sigma3`. They are
the arithmetic of the counts of §1 and §3.2; the diagram facts are on paper.

## 6. Files and reproduction

Written this round (all new; nothing of other tracks or earlier rounds was edited):
- `research/round-47-exact.md` — this report.
- `lean/ACResearch/Round47/ExactCheck.lean` — 20 theorems (§5).
- `experiments/round47_exact_wordlib.py` — own word library (pieces, m, P_k, Dehn-reducedness, k-sites, strongly reduced), written
  independently of the C++.
- `experiments/round47_exact_u3scan.py`, `experiments/round47_exact_u3swap.py` — U3SITE pairs: strongly reduced words in balls, swap
  balls, `dr2 info` rows, `--mincap` input, tally (§2.1, §3.1).
- `experiments/round47_exact_randdesc.py`, `experiments/round47_exact_rdcmp.py` — random descent and its comparison (§2.2).
- `experiments/round47_exact_s3cmp.py` — σ = 3 ball sample against DR₂^full (§3.3).
- `experiments/round47_exact_u3flip.py` — site-flip search for strongly reduced conjugates of the U3SITE words (§3.1).
- `experiments/round47_exact_synth.py` — synthetic C(7) relators and strongly reduced words for the random-descent test (§2.3).
- `experiments/round47_exact_brown.py` — Lemma F hypothesis, width, rank, Alexander polynomial, φ(s) (§4.2).
- `experiments/round47_exact_runs.sh` — reproduction, steps `build`, `u3`, `rd`, `s3`, `c5`, `lean`:
  `WD=<scratch dir> bash experiments/round47_exact_runs.sh STEP` (uses the unchanged `experiments/round46_exact_dr2.cpp` and
  `experiments/round42_exact_open.cpp`; inputs `results/round46_exact_full_*.cert.gz`, `results/round44_exact_twolayer.txt`,
  `results/round45_exact_nonc7.txt`). Times on the shared machine: u3 ≈ 2 min, rd ≈ 6 min, s3 ≈ 5 min, c5 ≈ 4 min.
- `results/round47_exact_u3.txt` — U3CERT lines (57 pairs / 61 lines) and per-closure tallies, swap comparison, `dr2 info` rows,
  `--mincap` input/output, strongly reduced words, the 323 pairs, the site-flip scan and the comparison of the 197 open balls with
  DR₂^full(u). The step `u3` was run twice (scratch `u3/`, `rep/`) with identical
  outputs (md5 of the 137.7 MB ball file d94b16a82179366a0a5de314c55aa580 in both).
- `results/round47_exact_checks.txt` — random descent comparisons (402 closure RDCMP lines, 300 synthetic) and the two σ = 3
  samples (650 S3CMP lines).
- `results/round47_exact_c5.txt` — the Lemma F survey (345 BROWN rows, 121 CLASS rows) and the C(5) balls with their word lists.

No certificate file: no elimination candidate, no new FAMOPEN case, no separation.

## 7. Leads for Round 48

1. **Upgrade Theorem S and do σ = 3.** Have the coordinator (or a third reader) check §1 against Round 46 §1; then classify the σ = 3
   shapes of §3.2 *including the four shapes missing from Round 46's list* (mixed level with one interior region, bubble, pocket,
   corner of degree 3), add them to DR₂^full, and certify the 35,252 SKIP-SIGMA lines of V20b bwl 27 (the sample of §3.3 has no
   Dehn-reduced word in [3(n − P₃), L] at all, so the new families may be empty in practice, but that needs the proof).
2. **U3SITE pairs with shells on u.** 266 of the 323 pairs have no strongly reduced conjugate in their complete balls. A version of
   Theorem S with a defect budget shared between u and v (σ_u + σ_v ≤ 4 with |u|, |v| < 3(n − P₃)) would cover them; the counting
   identities of §1 (Lean `cutoff_identity`, `caseA_budget`) carry over with both boundaries contributing shells. On 196 of the 197
   open (W, u) the complete ball already equals DR₂^full(u) (§3.1), so the existing enumeration may suffice once the proof exists;
   every site flip of these u returns to u, so changing the centre does not help.
3. **Non-C(7) through the free-by-cyclic structure.** 105 of the 113 non-exact classes (1,542 of 1,550 lines) satisfy Lemma F, so
   G_W = F_r ⋊_ψ ℤ with φ(s) = ±1 and partner sets are ψ-twisted conjugacy classes. Compute ψ explicitly (the collapse of Lemma F
   gives a basis of F_r and the action of the deck shift), and look for a twisted-conjugacy normal form (train-track / Brinkmann-style,
   or Bogopolski–Martino–Maslakova–Ventura) that yields a cap bound; Lemma H (height window for disc diagrams) is the first ingredient.
   Start with xxxxxxyXXXXYxyy (rank 8; 1,116 lines; partner set 554 words, stable to cap 43).
