# Round 46 — track `exact`: Theorem S in full (paper proof: beads, empty rungs, pinches, double layers); C++ DR₂ and full certification of the Theorem S lines; the non-C(7) lines of V20b bwl 27 at cap + 8

No disproof is claimed. Nothing here is a counterexample to AC; no elimination candidate appeared.

Labels: **Lean** (theorem in `lean/ACResearch/Round46/ExactS.lean` or Round 45's `ExactStrip.lean`), **proved** (paper proof
written here, not independently checked), **sketch** (counting done, geometric reduction outlined), **external** (literature),
**computed** (reproduction command in §6, with the independent check named), **open**.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Theorem S in full** (§1): C(7), 2P₂ < n, u strongly reduced, v Dehn-reduced conjugate to u with \|v\| < 3(n − P₃) ⇒ v ∈ DR₂^full(u) = DR₁ ∪ strips ∪ wrapped strips ∪ layers ∪ raw layers ∪ rung layers ∪ double layers ∪ bead strips. New: singular diagrams (Lemma 0, bead budget: one-layer beads plus at most one bead strip), empty rungs (only in rung layers), pinches (wrapped strips), landings at junctions (raw layers) | proved on paper (two reduction steps at sketch level, §1.8), counting in Lean (27 theorems); **not independently checked** |
| 2 | **Correction to Round 45:** the annular complement need not be one layer — two-level configurations with (J, k₁) = (1, 1) (one interior region of 7 or 8 pieces) or (2, 2) (two of 7 pieces) pass every count; ≥ 3 levels need σ ≥ 3 | Lean `two_levels_cases`, `one_interior_region`, `three_levels_impossible`; proved |
| 3 | Round 45's length-budgeted DR₂ missed a partner inside Theorem S's range (a **wrapped strip**, W = xxxxxyxxyxxyXXXYxyyyyXyyXy, \|v\| = 25); DR₂^full contains all 18 known 2P₂ < n partners (17 strips, 1 wrapped strip) | computed (`pairs`) |
| 4 | C++ DR₂ (`experiments/round46_exact_dr2.cpp`): identical statuses and partner sets to Round 45's Python on its 5 samples and on the complete V22 bwl 24 and F₃ bwl 21 closures; all 25 Python time-outs resolved; `--full` adds no partner there. Against brute-force balls on 217 lines (whole σ ≤ 2 range): **0 ball-only words** | computed (second implementation = Round 45's Python; independent check = `open42` balls) |
| 5 | **Every Theorem S line of V20b bwl 27 L 27 decided:** 385,083 pairs / 453,552 lines in range — 384,272 EXACT1, 680 MULTI (682 partners, all DR₁, all joined inside cap ≤ 27), 131 pairs (138 lines) whose Dehn reduction has a 3-site; no budget hit. Same for **E562 bwl 34** (93,183 pairs: 92,410 + 762 certified, 11 with a 3-site) and **E562 bwl 32** (23,652: 23,595 + 53, 4), V20b bwl 26 and 25, F₃ bwl 21, V22 bwl 24: 700,178 pairs certified in all, 323 with a 3-site left | computed; exactness at L = Theorem S (row 1) + Proposition E0 |
| 6 | No partner of length ≤ L from any family beyond DR₁ on any line of these closures | computed |
| 7 | Non-C(7) V20b bwl 27, cap + 8 (ball budget 20,000): 268 new words ≤ 27, **no end state outside D, FAMESC 0**, 2 new FAMOPEN separated in GL(2,7) (certificate, both checkers OK); 1,380 balls at the budget (two classes). With ball budget 100,000 (`--capbudget`): 120 balls at the budget (one class), the same 268 new words, the same FAM set, no event. | computed |
| 8 | C(6): the level count gives k_{i+1} ≥ 2k_i − k_{i−1} only; flat levels of any depth pass every count, so the defect budget cannot bound C(6) diagrams | Lean `level_step_c6`, `c6_flat_levels` |
| 9 | Three of Round 45's six 2P₂ ≥ n misses are **bead strips** (W = xxxxxxxxxxyXXyyXYYXYXXXyy, u = XYXXXyy; W = xxxxxxxxxxxyyyyXYYYXYXYYYYY, u = XXXXXXXXXXy and XXXXXXXXXXyy); two hit the step budget, one has a 3-site | computed |

No elimination candidate: no end state outside D, no FAMESC, no unseparated new FAMOPEN case.

## 1. Theorem S in full

### 1.1 Setting and statement

W cyclically reduced, not a proper power, n = |W|, R = rotations of W^{±1}; pieces, m, P_k as in Rounds 38–45 (P_k = longest
product of k pieces inside an element of R). Hypotheses throughout: **C(7)** (P₆ < n), **2P₂ < n**, not P3 (2P₃ ≥ n). u is
*strongly reduced* (Dehn-reduced, no 3-site), v is Dehn-reduced, conjugate to u, **|v| < 3(n − P₃)**. M is a reduced annular
diagram for (u, v) (outer label u, inner label v) with degree-2 vertices deleted except marked corners (external: Lyndon–Schupp V.5;
interior edges are pieces because M is reduced and W is not a proper power). For a cell, κ = 6 − 2d (vertex of degree d),
κ = 6 − i − 2e (region with i interior edges and e boundary edges); Σ κ = 6χ (0 for an annulus, 6 for a disc) — the identity holds
with e counted in boundary *edges*, so a marked degree-2 vertex splits an arc (checked: V − E + F = χ, Σ i = 2E_int, Σ e = E_bd).

**Theorem S (full; proved on paper, counting in Lean).** Under these hypotheses, for every L with |v| ≤ L < 3(n − P₃),
v ∈ DR₂^full(u; L), where

  DR₂^full(u; L) = DR₁(u) ∪ Strips ∪ WrapStrips ∪ Layers ∪ RawLayers ∪ RungLayers ∪ DoubleLayers ∪ BeadStrips

(each family defined in §1.4–1.7 and cut by the length bounds of §1.9, which depend on L; DR₁ = Round 41's ladders, one-layer bead
chains and brick walls). DR₂^full(u; L) is finite and is what `round46_exact_dr2.cpp --full` enumerates.

Compared with Round 45's sketch, new here: the singular case (Lemma 0, the bead budget, bead strips), empty rungs (rung layers —
and their exclusion in all other configurations), pinches (wrapped strips), junction landings (raw layers), and a **correction**:
Round 45's claim that the annular complement is one layer is false at the counting level — two-level configurations with one or two
interior regions survive the budget (double layers), and the enumeration now includes them.

### 1.2 Budgets (proved; Lean)

*Annulus (Round 45, Lean `defect_budget`, `sigma_le_two`).* Every term is ≤ 1, exactly the shells — regions with one arc on v and
i = 3, arc ≥ n − P₃ — have +1, so Σ_{non-shells}(−κ) = σ := #shells ≤ ⌊|v|/(n − P₃)⌋ ≤ 2.

*Bead (new; Lean `bead_budget`, `corner_contribution_le`, `corner_degree_two`, `corner_cost_table`, `corner_region_three_arcs`).*
A bead B is a disc diagram whose boundary is an arc α ⊂ u followed by an arc β ⊂ v, with two marked corners p, q. Σ_B κ = 6. The
non-corner cells obey the annulus bounds (a region with e = 2 that is not a corner region has its two boundary edges separated by
interior edges on both sides, i ≥ 2, κ ≤ 0; e ≥ 3: κ ≤ −3). For a corner p of B-degree d with corner region D_p (the region holding
both boundary edges at p when d = 2) put cost(p) = 3 − κ(p) − max(κ(D_p), 0). Then

  #shells(B) = Σ_{other non-shell cells} (−κ) + cost(p) + cost(q) + Σ_{corner regions} max(−κ, 0),

every summand ≥ 0 (`corner_contribution_le`). A corner of degree ≥ 3 costs ≥ 3 (`corner_degree_two`), so with σ ≤ 2 all corners
have degree 2; a corner region with e = 2 and i interior edges costs exactly i − 1 (`corner_cost_table`; i ∈ {1, 2, 3} allowed), one
with e ≥ 3 costs ≥ 3 (`corner_region_three_arcs`). If a multi-region bead had D_p = D_q =: D, the corner part is 2 + 2 + κ(D)
with e(D) ≥ 3 (D is not the whole bead) and i(D) ≥ 1, so κ(D) ≤ −1 and the bead has ≥ 2 − κ(D) ≥ 3 shells: impossible. A
single-region bead costs 0 (2 + 2 + 2 = 6).

### 1.3 The shape of M (proved; Lean `hanging_disc_on_u`, `hanging_disc_on_v`)

**Lemma 0.** M has no disc hanging off u or off v at a cut vertex. *Proof.* Such a disc Z (boundary inside u, say) has Σ_Z κ = 6; the
attachment vertex gives ≤ 2, the region whose two boundary edges meet there ≤ 1 (i ≥ 1, e ≥ 2; a single region would make u contain
a relator), every other region ≤ 0 (arc on u with i ≤ 3 is a 3-site; interior ≤ −1; e ≥ 2 ≤ 0), vertices ≤ 0: 6 ≤ 3. Off v the
same count needs ≥ 3 shells. ∎

So M is either a **non-singular annulus** or a **cyclic chain of beads** joined at contact vertices and along *copy arcs* (edges on
both u and v). (If M has no region, u = v.)

### 1.4 The core of a non-singular M (proved; (a), (b) Round 45; (c) new; Lean `empty_rung_*`, `pinch_budget`)

N = regions with an edge on u. (a) no region meets u twice; (b) non-consecutive regions of N share no edge (Round 45 §1.3: the cut-off
disc counts to ≤ 5 < 6). So N is a ladder D₁ … D_J along u, consecutive columns sharing one rung, the core w = c₁ ⋯ c_J its inner
word, junctions z_j the lower ends of the rungs. Vertex terms on u: degree 3 at a rung, or **degree 4 at an empty rung** (two
interior edges below a vertex y of u, no rung): defect 2, so σ = 2 and *every other non-shell cell is flat*.

(c) **Empty rungs occur only in rung layers.** Let y be an empty rung between D_j and D_{j+1}; X the region between the two interior
edges e_L, e_R at y. X has no edge on u (a), is not interior (κ ≤ −1 is over budget), so X reaches v. Columns are flat: a column
without an edge on v has e = 1 and i = r + ℓ + 1 = 4, where r ∈ {1, 2} is its number of non-empty rungs and ℓ the number of landing
points inside c_j, so ℓ = 3 − r (`empty_rung_flat_columns`); a column with an edge on v (e = 2) is flat only if i = 2.
- If some column reaches v, the complement P = M ∖ N splits into discs and X lies in a disc component Y. An end column of Y (a column
  reaching v and bordering Y) with two non-empty rungs has i ≥ 3 (`empty_rung_no_strip`), so both end columns are the two columns
  next to y, π_Y = e_L e_R, J_Y = 1, and by `strip_with_one_junction` / `two_shell_excluded` Y = X is a 2-shell: impossible.
- So no column reaches v and P is annular. No region of P is interior (over budget), none meets v twice (pocket, Round 45 Lean
  `pocket_needs_three_shells`), and each meets w in one run of s ≤ 2 edges (s = 1 shell, s = 2 flat; a run over a whole column would
  make a 3-site or 2-site of u). Junctions have degree 3 (a landing there costs 2 more), so each of the J junctions (counting y,
  straddled by X) lies inside one 2-edge run; Σ_c ℓ_c = J + 2 (`empty_rung_layer_count`, from Σ r = 2(J − 1)); hence k = J + 2
  regions, **exactly two fan shells, one over each column next to y**. This is a *rung layer*: v = the cyclic product of the J
  straddler bottoms (≥ n − P₄ each) and the two fan bottoms (≥ n − P₃), so J(n − P₄) ≤ L − 2(n − P₃) =: λ (`empty_rung_length`),
  the two columns next to y have three edges (≤ 3m), the others two (≤ 2m).

(d) **Pinch.** If w touches v at a vertex y but no column has an edge on v, y has degree ≥ 4 (defect ≥ 2, `pinch_budget`; ≥ 5 at a
junction, impossible), so σ = 2 and all else is flat; cutting at y turns P into a disc attached along all of w, and §1.5's strip
lemma applies with U = 0: a **wrapped strip** (π = w read from y to y, t = J regions, both ends at y). Two pinches, or a pinch with a
disc component (it splits the component into two, each needing two shells), are over budget.

(e) **Junction landing.** If an interior edge of P lands at a junction z_j, z_j has degree 4: σ = 2, all else flat, P annular and one
layer with J − 1 straddlers and 2 fans (count as in (c)). This is the only way the core word can fail to be cyclically reduced (at a
junction straddled by one region the word is a subword of a relator), and it fails at ≤ 1 site: **raw layers** (layers over cores
with one cancellation site; cascades allowed).

### 1.5 Disc components: strips (Round 45, completed; Lean)

If some column reaches v (and there is no empty rung, pinch or landing at a junction), the components Y of P are discs attached along
arcs π_Y of w. Gauss–Bonnet for Y in M's terms is (★) (Lean `disc_component_identity`):
Σ_{Y} κ_M + Σ_{interior vertices} κ_M = 2 + (P_Y − 2J_Y) + 2x_α + 2x_β, P_Y = J_Y + k + 1 edges of π_Y (k landing points).
Covering (a fully covered column has ≥ 2 segments: else a 3-site): P_Y ≥ 2J_Y, so each Y has ≥ 2 shells (Round 45 Lean
`two_shells_of_gauss_bonnet`); J_Y = 0 needs ≥ 3 (`component_without_junction`). With σ ≤ 2: one component, equality everywhere,
the strip lemma of Round 45 (dual forest of binary trees, no cherry since 2P₂ < n, t = J_Y regions, ends 3-shells, middles (1,4)); and
J_Y = 1 would give t = 1, a 2-shell (`strip_with_one_junction`, `two_shell_excluded`), so t ≥ 2. The defects outside Y are the two
end columns ((2,3), κ = −1 each; or one column with κ = −2 when both ends of π lie on the same column — the strip "wraps round",
|π| < |w|). **Strips** = Round 45's staggered strips; the enumeration is unchanged except for keying cores by (w, junction set).

### 1.6 The annular complement: levels (sketch for the mixed case; counting in Lean)

If no column reaches v (and no empty rung or pinch), P is an annulus between w and v. Level 1 = regions of P meeting w; each meets w
in one run of s ∈ {1, 2} edges (a run of ≥ 3 edges straddles two junctions and covers a column: 3-site), Σ s = J + k₁. *Mixed levels* (some level-1 regions reach v, some
not) are over budget: below a maximal block of J_Q non-reaching (interior, i ≥ 7, so ≥ 3 bottom edges each) level-1 regions the disc
component attached along their bottoms has P ≥ 3(J_Q − 1) + 2 and needs ≥ J_Q + 1 shells (`component_below_interior_layer`), and J_Q = 1
forces a 2-shell (`strip_with_one_junction`) — **sketch**: the reduction to (★) is as in §1.5 but was not written cell by cell.
So either every level-1 region reaches v — a **layer** (straddlers s = 2 flat, fan shells s = 1; σ = k − J, `single_layer_fan_shells`;
the core is flat, `layer_identity`) — or none does. In the second case all level-1 regions are interior: with k_i regions at level i (k₀ = J),
`level_step` gives k_{i+1} ≥ 3k_i − k_{i−1} (i ≥ 7, s ≤ 2 at every level: a run covering a whole bottom edge-path of a level-i region
leaves it i ≤ 5), and σ ≥ k_h − k_{h−1} for the last level h. Three or more levels: σ ≥ 3 (`three_levels_impossible`). Two levels:
2k₁ − J ≤ 2, so (`two_levels_cases`, `one_interior_region`)

- (J, k₁) = (1, 1): one column, one interior region E with s = 2, i(E) = 5 + k₂ ∈ {7, 8}, k₂ ∈ {2, 3}, σ = k₂ − 1;
- (J, k₁) = (2, 2): two columns, two interior regions with i = 7, k₂ = 4, σ = 2 (two straddlers, two fans below).

These are **double layers**: a core with ≤ 2 columns (|w| ≤ 2P₂: E's runs are ≤ 2 pieces), a ring of J interior regions each
straddling one junction (bottoms of any length ≤ n − 1), and a layer on the ring's inner word. They need P₇ ≥ n (or P₈ ≥ n). Round 45's
`lens_needs_three_shells` bounded the wrong side (it assumed ≤ 2 *lower* segments; the covering lemma bounds the *upper* run), so its
"P is one layer" does not follow. In the computations of §2 no double layer produced a word of length ≤ L.

### 1.7 Singular M: beads (proved; Lean bead budget)

Each bead B (Lemma 0) carries the corner-cost budget of §1.2. Within B, N_B (regions with an edge on α) is a ladder from D_p to D_q
((a), (b) hold in B: the cut-off disc avoids β and the corners); an empty rung in B is impossible (the argument of §1.4 (c) — its X
lies in a disc component of B ∖ N_B whose two end columns must be the ones next to y, a 2-shell); B ∖ N_B consists of discs, each with
≥ 2 shells by (★). So with σ ≤ 2: **every bead but at most one is a one-layer bead** (B ∖ N_B = ∅: DR₁'s bead chains), and at most one
bead holds a strip (exactly 2 shells; its end columns are corner regions with i = 2 (cost 1) or columns (2,3); the remaining budget
is 0). A bead with one shell is impossible. **Bead strips** = strips over singular cores (≥ 1 empty side at the corners, copy arcs
allowed), with the strip bounds of §1.9 (the uncovered part — copy arcs, other beads, uncovered columns — lies on v).

### 1.8 What is not covered (open)

σ ≥ 3 (|v| ≥ 3(n − P₃)); 2P₂ ≥ n (2-shells); u with a 3-site; non-C(7) classes. Also the reduction steps marked *sketch* (§1.6 mixed
levels; the "two runs on w" exclusion, which is Round 45's (a)-count with (★)'s bookkeeping on w) and an independent check of the
whole paper proof.

### 1.9 Bounds and the certification rule

λ = L − 2(n − P₃) (Round 45 Lean `strip_length_budget`); strips: t ≤ 2 + ⌊λ/max(1, n − P₄)⌋, |w| ≤ λ + tP₂ (`strip_core_length`),
columns ≤ min(n − 1, λ + 2m), ≤ 2 columns over max(λ, 2m); wrapped strips: U = 0 (`wrapped_strip_length`); layers (incl. raw):
columns ≤ 4m, ≤ 2 over 2m, |w| ≤ max_{σ≤2} ⌊(L − σ(n − P₃))/max(1, n − P₄)⌋P₂ + σm; rung layers: J ≤ ⌊λ/max(1, n − P₄)⌋, columns
≤ 3m, |w| ≤ JP₂ + 2m; double layers: ≤ 2 columns, |w| ≤ 2P₂; bead strips: as strips. These are the bounds in
`experiments/round46_exact_dr2.cpp` (`DR2`).

**Certification rule (now unconditional modulo the paper proof).** For a closure line (W, s) at cap L with W as in §1.1,
⌊L/(n − P₃)⌋ ≤ 2 and u = Dehn reduction of s strongly reduced: if DR₂^full(u) ∩ {≤ L} = {u}, then u is the only Dehn-reduced
partner of length ≤ L (Theorem S), and Theorem DR (a) of Round 41 with the Dehn descent s → u inside cap |s| (Proposition E0) makes
the cap-L component of s contain every partner of length ≤ L: **exact at L**. MULTI lines are exact at L once every further word is
joined to u inside cap L (`open42 --mincap`).

## 2. DR₂ in C++ and the certification of the Theorem S lines

### 2.1 The program and its validation (computed)

`experiments/round46_exact_dr2.cpp` (`bin/dr2`): a port of Round 45's `round45_exact_dr2.py` (`cores`, `strips`, `layers`, DR₁ by
the ladder search `GL`) with the length budget of §1.9 inside the core search, cores keyed by (core word, junction set) and no cap
on their number (the Python kept one junction set per word and stopped at 200,000 cores), a deterministic step budget per (W, u)
(default 2·10⁸; status SKIP-BUDGET) instead of wall-clock time-outs, and the families of §1: `--sing` (bead strips; rung layers),
`--wrap` (wrapped strips), `--dbl` (double layers), `--raw` (raw layers); `--full` = all four. Validation:

- *Against the Python, same families (no flag)*, on Round 45's five 3,000-line samples (V22 bwl 24, F₃ bwl 21, E562 bwl 32,
  V20b bwl 25, V20b bwl 27): per-pair status and MULTI partner set identical wherever the Python finished; the Python's 8 time-outs
  there all finish (7 EXACT1; E562 bwl 32, W = xxxxyXyyyXyyyXyXYxYYYxYYYXXXYY, u = xxxxyXyyyXyyxYYYxYYYxYXXXXy: MULTI with the two DR₁
  partners XXXXyxxxyyyXyyyXyxYYYxYYYxY, XXXYxxxyyyXyyyXyyXYxYYYxYYY). Complete closures V22 bwl 24 (10.5 s) and F₃ bwl 21 (36 s):
  EXACT1 4,319 / 24,417 and MULTI 2 / 204 exactly as the Python, U3SITE 3 / 79, and the Python's 13 / 4 time-outs EXACT1.
- *`--full` on the same samples*: statuses identical to the run without flags (no partner from a new family).
- *Round 44's 18 CAPCLOSED pairs with 2P₂ < n* (`pairs`): all 18 in DR₂^full — 17 `strip2` and **one `wrapstrip`**: W =
  xxxxxyxxyxxyXXXYxyyyyXyyXy (n 26, m 6, P₂ 11, P₃ 14, P₄ 19), u = XXXYxYYxYYXyyXyxxxxxy, v = YYxYYYYXyxxxxxyXXXYxyyyyX
  (|v| = 25 < 3(n − P₃) = 36). Round 45's Python with its budget L = 25 does **not** produce this v (its `pairs` run, without the
  length budget, found it only through a "strip" whose output word needed free cancellation, core xxyXXXYxYYXyxxx, columns 8 and 7,
  i.e. not as a reduced strip diagram); so the
  L-budgeted Round 45 enumeration used for its conditional certificates had a gap inside Theorem S's range, which the wrapped-strip
  family of §1.4 (d) closes. (Round 45's conditional EXACT1 certificates are superseded by §2.2, which uses `--full`.)
- *Round 45's 6 misses with 2P₂ ≥ n* (outside Theorem S; `pairs val/miss6.txt`, `--full --steps 2·10⁷`): W = xxxxxxxxxxyXXyyXYYXYXXXyy,
  u = XYXXXyy, v = xyXXyyXYYXYXYXXXXXXXyxyyxYYxxY (30 letters) **is found, as a bead strip** (`beadstrip2`: a strip over a singular
  core); u = YxyXyXYxxxxxyxxxxyX (has a 3-site) is not found, as expected; the other four hit the step budget. Rerun with
  `--steps 2·10⁸`: W = xxxxxxxxxxxyyyyXYYYXYXYYYYY with u = XXXXXXXXXXy (|v| 32) and u = XXXXXXXXXXyy (|v| 33) are also **bead
  strips** (1.1·10⁸ and 1.6·10⁸ steps); W = xxxxxxxxxxxyyyXYXXYYYYYYY (m = 10 > n/3) still hits the budget for both u. So three of
  the six misses are singular diagrams, not 2-shell configurations as Round 45 thought.
- *Independent check against balls* (`compare`, Round 45's ball files): `bin/dr2 --full --steps 5·10⁷ compare` on
  Round 45's two ball files (`open42 --ballwords`, cap min(60, LM + 2m + 2), budget 400,000; LM = max(|u|, 3(n − P₃) − 1), i.e. the
  whole σ ≤ 2 range): 200 random lines (V22, F₃, E562 bwl 32, V20b bwl 25 and 27; 4 s) and the 17 double-cap (W, u) of Round 44
  (19 s, including the two Round 45 time-outs, W = xxxxxxxxxxyxxyxyyXXyXXXXY). **Ball-only words: 0 on all 217 lines** — every
  Dehn-reduced word of length ≤ LM that the brute-force ball reaches is in DR₂^full. Enumeration-only: 1 word on 1 line (the
  n = 25 class, whose ball stopped at the budget, so it is not a discrepancy); |DR₂| = 3 on 9 double-cap lines, 2 on 1, 1 on 7. This
  is the independent check of the enumeration (the balls know nothing of Theorem S); it is a check on samples, not a proof.

### 2.2 Certification of every Theorem S line (computed; proof: Theorem S + Proposition E0)

`experiments/round46_exact_runs.sh certall` (`bin/dr2 --full certify LINES L`, every line of the closure; statuses per distinct
(W, s); "in range" = C(7) ∖ P3, 2P₂ < n, ⌊L/(n − P₃)⌋ ≤ 2):

| closure (L) | C(7) ∖ P3 pairs / lines, 2P₂ < n | σ_max ≥ 3 (outside) | in range | u with a 3-site | step budget | EXACT1 | MULTI (partners; all joined ≤ L) | time |
|---|---|---|---|---|---|---|---|---|
| V20b bwl 27 (27) | 402,723 / 489,376 | 17,640 / 35,824 | **385,083 / 453,552** | 131 / 138 | 0 | 384,272 / 452,707 | 680 / 707 (682) | 1,302 s |
| E562 bwl 34 (34) | 95,726 / 111,739 | 2,543 / 5,926 | **93,183 / 105,813** | 11 / 11 | 0 | 92,410 / 105,005 | 762 / 797 (776) | 926 s |
| E562 bwl 32 (32) | 24,222 / 27,176 | 570 / 1,028 | **23,652 / 26,148** | 4 / 4 | 0 | 23,595 / 26,089 | 53 / 55 (60) | 173 s |
| F₃ bwl 21 (26) | 29,485 / 29,890 | 4,781 / 5,005 | 24,704 / 24,885 | 79 / 84 | 0 | 24,421 / 24,595 | 204 / 206 (204) | 158 s |
| V22 bwl 24 (28) | 5,633 / 5,680 | 1,296 / 1,317 | 4,337 / 4,363 | 3 / 3 | 0 | 4,332 / 4,358 | 2 / 2 (2) | 36 s |
| V20b bwl 26 (26) | 104,994 / 146,183 | 2,047 / 7,780 | 102,947 / 138,403 | 55 / 58 | 0 | 102,478 / 137,928 | 414 / 417 (414) | 376 s |
| V20b bwl 25 (26) | 68,469 / 80,962 | 1,874 / 3,365 | 66,595 / 77,597 | 40 / 43 | 0 | 66,492 / 77,491 | 63 / 63 (63) | 280 s |
(pairs / lines; a line is a closure line, a pair a distinct (W, s). The in-range counts equal Round 45's σ census for every closure
— V20b bwl 27: 385,083 pairs, 453,552 lines; E562 bwl 34: 93,183 / 105,813; E562 bwl 32 26,148 lines; F₃ 24,704 / 24,885; V22
4,337 / 4,363; V20b bwl 26 138,403 and bwl 25 77,597 lines — an independent count by a different program.)

No pair hit the step budget (largest step count 3.8·10⁶ of 2·10⁸). Every MULTI partner is a DR₁ partner (ladder or
one-layer bead chain); **no strip, wrapped strip, layer, rung layer, raw layer, double layer or bead strip produced a word of length
≤ L on any line**. `open42 --mincap` (`mincap`) joins the MULTI partners to u: all **2,201** partner words of the seven closures (682 + 776 + 60 + 204 + 2 + 414 + 63) are joined
inside cap ≤ L (mincap − max(|u|, |v|) = 0 for 1,831 of them, 1: 179, 2: 83, 3: 51, 4: 46, 5: 5, 6: 2, 7: 4; largest mincap 31),
4 s in all.

So, **modulo the paper proof of Theorem S** (§1; not independently checked), every in-range pair of these closures whose Dehn reduction
is strongly reduced is exact at L (EXACT1 directly by Proposition E0, MULTI after the joins). What is left in range is the pairs whose
Dehn reduction has a 3-site (U3SITE); outside the range the σ_max ≥ 3 lines (SKIP-SIGMA) and the 2P₂ ≥ n lines. In lines:
V20b bwl 27 453,414 of 453,552 in-range lines (99.97 %; 91.6 % of all 495,049 C(7) ∖ P3 lines of the closure), E562 bwl 34
105,802 of 105,813, E562 bwl 32 26,144 of 26,148, F₃ bwl 21 24,801 of 24,885, V22 bwl 24 4,360 of 4,363, V20b bwl 26 138,345
of 138,403, V20b bwl 25 77,554 of 77,597 — 700,178 pairs in all; 323 in-range pairs have a Dehn reduction with a 3-site. Round 45's conditional
certificates are superseded: they used the length-budgeted Python enumeration, which misses wrapped strips (§2.1).

## 3. The non-C(7) lines of V20b bwl 27: cap + 8

### 3.1 Cap + 8, ball budget 20,000 (computed)

`cap8`: Round 43's end checkpoint of V20b bwl 27 L 27 (`ck2.bin`, read only) resumed with `--capcls` for Round 45's 112 non-torus
failing classes at Round 45's cap + 4 (94 classes at 35, 11 at 36, 2 at 37, 3 at 38, 2 at 40); 118 s, exit 0. All 112 classes found;
2,915 components re-explored; **268 new words ≤ 27** joined their components (cap + 4: 250); 466,891 words met in other components;
classes 1,327,998, nodes 2,369,669; T(2,P) end states 1,561,801, **reflection in D for all, outside D 0**; T(m,n) end states 0;
frame coincidences outside D 0; HUBESC 0, HUBOPEN 3 (Round 42's node, Lemma H). **1,380 of the 2,915 re-explorations hit the
20,000 ball budget** (1,260 in class xxxxxxyXXXXYxyy — C(5), n 15, s = xyxyxyxyxY, 1,116 closure lines — and 120 in
xxxxxyyxYXXXXYxyy; at cap + 4 none did), so this extension is incomplete. Phase 2 (`p2`, family test cap 31, 133 s): **FAMESC 0**,
FAMOPEN 2,483 = Round 45's 2,481 + 2 new, 0 gone. The two new cases (class xxxxxyxxYYXXXXXYxyXXyXXy, g = 3,2,−4,−3) are separated
in GL(2,7) (K = G in the checker's notation: the image of the group in GL(2,7)); certificate
`certificates/round46_exact_v20b27cap8_sep.txt` (2 MAT lines): `round36_coord_sepcheck.py` 2 MAT OK, ALL OK;
`round42_exact_sepcheck2.py` 2 OK (GL invariants). Signature md5 032f8596909f4efed7e9ad1ee7c34122, class dump
6b99f382e20be392eef8d13a804a45e1 (scratch, 522 MB and 45 MB, not committed; regenerable by `cap8`).

### 3.2 Cap + 8, ball budget 100,000 for the re-explorations (computed)

`experiments/round46_exact_capbudget.sh` builds `open46` = Round 43's program with `--capbudget N`, a separate ball budget for the
`--capcls` re-explorations (not part of the checkpoint signature, so the 20,000-budget checkpoint can be resumed). Same resume and
classes with `--capbudget 100000` (`cap8b`): 1,280 s, exit 0. 2,915 re-explorations, **120 at the 100,000 budget** (all in class
xxxxxyyxYXXXXYxyy at cap 40; the 1,260 balls of xxxxxxyXXXXYxyy at cap 35 are complete with 49,520 words each); **the same 268 new
words ≤ 27** as with budget 20,000 (the larger balls add none); 742,460 words met in other components; T(2,P) end states 1,561,801,
**outside D 0**; T(m,n) 0; frame coincidences outside D 0; HUBESC 0, HUBOPEN 3. Phase 2 (102 s): **FAMESC 0**, FAMOPEN 2,483 —
the same set as with budget 20,000 (0 lines differ), i.e. Round 45's 2,481 plus the two cases separated in §3.1. Signature md5
136ba613e2e3eb1d51bd24f0daae9d85, class dump fb039d3224bde87adeb0eefb5bd8c1c9 (scratch, not committed). So at cap + 8 the
extension is complete except for the 120 balls of one class (the C(5) class xxxxxyyxYXXXXYxyy, n 17) and has no event; the 113 classes are
still not certified exact (a larger cap could add partners).

### 3.3 Cap + 12

Not run (time); `c12/caps.txt` is prepared by adding 4 to every cap of §3.1.

### 3.4 A C(6) replacement for the defect budget (open; Lean shows why the C(7) argument stops)

In C(6) an interior region needs only i ≥ 6, so interior regions can be flat. The level count of §1.6 becomes
k_{i+1} ≥ 2k_i − k_{i−1} (Lean `level_step_c6`): the differences d_i = k_i − k_{i−1} do not decrease but need not grow, and constant
level sizes k_i = J with every interior region of type (s, b) = (2, 2) pass every count with zero shells, at any depth
(`c6_flat_levels`). So the shell budget σ ≤ ⌊|v|/(n − P₃)⌋ still holds in C(6), but it bounds nothing: a C(6) annulus can carry
arbitrarily many flat interior layers (C(6) "brick walls" of any thickness), and no finite list of attachments follows from
curvature. Lengths do not force growth either: in a flat level every interior region has a top and a bottom of two pieces each, so
both lie in [n − P₄, P₂], and n − P₄ ≤ P₂ always holds when P₆ ≥ n (P₆ ≤ P₂ + P₄). What does survive (heuristic, not proved): the
level sizes k_i do not decrease and the last level touches v, so k_i ≤ L/(n − P₄) and every level word has length ≤ (L/(n − P₄))·P₂ —
the flat levels walk in a **finite** graph of cyclic words, and the set of words reachable at the bottom is computable by a closure
even though the depth is unbounded. Whether the rest of the C(7) argument (strips without interior regions, the budget on non-flat
cells) has a C(6) analogue that makes this a finite DR set is open; it is lead 3 of §7.

## 4. Answers to the decisive questions

1. **Theorem S in full.** Written (§1): Lemma 0 and the bead budget settle the singular case (one-layer beads plus at most one bead
   strip); empty rungs occur only in rung layers; pinches give wrapped strips; landings at junctions give raw layers; the annular
   complement is a layer or a **double layer** (one or two interior regions, P₇ ≥ n needed) — correcting Round 45's "one layer". Every
   counting step is in Lean (27 theorems, `ExactS.lean`, plus Round 45's 16); the geometric steps are on paper, two of them (mixed
   levels; two runs on w) at sketch level; no independent check yet. Status: **proved on paper, not independently checked**.
2. **DR₂ at scale.** C++ port validated against the Python (identical where both finish) and on all 18 known 2P₂ < n partners
   (one needs the new wrapped-strip family). Full-Theorem-S certification: every in-range pair of V20b bwl 27 (385,083), E562 bwl 34 (93,183), E562
   bwl 32 (23,652), V20b bwl 26 and 25, F₃ bwl 21 and V22 bwl 24 is decided; all are exact at L except the 323 pairs whose Dehn
   reduction has a 3-site, modulo Theorem S; every MULTI partner is a DR₁ partner joined inside cap L. σ = 3: not classified (budget-3
   configurations at the counting level: one disc component with three shells — a strip with one defect, P = 2J + 1 or one (1,5),
   (2,3) or i = 7 cell inside —, a layer with three fans, double layers (J, k₁) ∈ {(1,1), (1,2), (2,2), (3,3)}, the triple layer
   (J, k₁, k₂, k₃) = (1, 1, 2, 5), and the σ = 2 shapes plus one defect; open). 2P₂ ≥ n: three of Round 45's six misses are
   bead strips; 2-shell strip ends are already allowed by the strip search (segments without a junction), the rest is open.
3. **Non-C(7).** Cap + 8: no event (FAMESC 0, no end state outside D, 2 new FAMOPEN separated in GL(2,7)); with the 100,000 ball budget only one class (120 balls) stays
   incomplete, the larger balls add no word ≤ 27 and no FAM line. Cap + 12 not run. No
   C(6) budget: curvature does not bound C(6) depth (§3.4, Lean).

## 5. Lean

`lean/ACResearch/Round46/ExactS.lean`, namespace `ACResearch.Round46.ExactS` (`nice -n 5 lake env lean
ACResearch/Round46/ExactS.lean`: no errors, no warnings, no `sorry`, no `native_decide`). 27 theorems; `#print axioms` (scratch
copy with one `#print axioms` per theorem) gives [propext, Classical.choice, Quot.sound] for every one: `bead_budget`,
`corner_contribution_le`, `corner_degree_two`, `corner_cost_table`, `corner_region_three_arcs`, `hanging_disc_on_u`,
`hanging_disc_on_v`, `disc_component_identity`, `component_below_interior_layer`, `component_without_junction`,
`strip_with_one_junction`, `two_shell_excluded`, `empty_rung_flat_columns`, `empty_rung_layer_count`, `empty_rung_no_strip`,
`pinch_budget`, `single_layer_fan_shells`, `layer_identity`, `level_step`, `three_levels_impossible`, `two_levels_cases`,
`one_interior_region`, `level_step_c6`, `c6_flat_levels`, `empty_rung_length`, `wrapped_strip_length`, `strip_core_length`.
They are the arithmetic and counting steps of §1; Euler's formula for the pieces of a diagram, the existence of the cells used and
the covering lemma are on paper.

## 6. Files and reproduction

- `experiments/round46_exact_dr2.cpp` — DR₂^full (modes `certify`, `info`, `pairs`, `compare`; flags in the header comment).
- `experiments/round46_exact_capbudget.sh` — builds `open46` (Round 43's open-set program with `--capbudget`).
- `experiments/round46_exact_runs.sh` — every run (steps `build`, `validate`, `pairs`, `compare`, `certall`, `mincap`, `cap8`,
  `cap8b`, `p2`, `sep`, `lean`), from a scratch directory (`WD=…`).
- `results/round46_exact_certify.txt` (§2.2: per-closure summaries, every MULTI / U3SITE line, every MINCAP line),
  `results/round46_exact_full_TAG.cert.gz` (§2.2: the complete `certify` output of each closure, one CERT2 line per pair),
  `results/round46_exact_validate.txt` (§2.1), `results/round46_exact_capcls.txt` (§3: summaries, re-explorations with new words,
  new FAM lines).
- `certificates/round46_exact_v20b27cap8_sep.txt` — 2 MAT lines (GL(2,7)); checks: `python3 experiments/round36_coord_sepcheck.py
  FILE`, `python3 experiments/round42_exact_sepcheck2.py FILE`.
- `lean/ACResearch/Round46/ExactS.lean`.

Not committed (scratch `exact46/`, regenerable by the runs script): the two extended signatures (522 MB each) and class dumps
(45 MB; md5 in §3), the segment logs (64 and 101 MB). Inputs read: Round 44's line files (`exact44/q2`), Round 45's E562 bwl 34
lines, samples, Python certificates and ball files (`exact45`), Round 43's checkpoint (`exact43/runs/ck2.bin`), all read only.

## 7. Leads for Round 47

1. **Check Theorem S independently and write out the two sketch steps** (§1.6 mixed levels, the "two runs on w" exclusion). Every
   other step is either Lean arithmetic or a short paper argument listed in §1; a second reader should re-derive (★) for beads and
   the empty-rung exclusion. Once checked, the certificates of §2.2 (700,178 pairs) are proofs of exactness at L.
2. **σ = 3 and the 3-site pairs.** The budget-3 configurations are listed in §4 (strips with one defect, layers with three fans,
   double layers with (J, k₁) up to (3, 3), the triple layer (1, 1, 2, 5)); adding them to `round46_exact_dr2.cpp` certifies the
   35,252 SKIP-SIGMA lines of V20b bwl 27 that have σ_max = 3. The 323 U3SITE pairs need Theorem S with shells on u (heuristic: a 3-site of u
   is an arc ≥ n − P₃ on u: the budget counts it like a shell, so σ_u + σ_v ≤ 2 should give the same families mirrored).
3. **Non-C(7): a finite-state DR for C(6).** Curvature cannot bound the depth of a C(6) diagram (§3.4, Lean) and lengths cannot
   either (n − P₄ ≤ P₂), but flat C(6) levels live in a finite graph of words of length ≤ (L/(n − P₄))·P₂; computing the closure of
   that graph (plus the bounded non-flat part) would give a finite DR set and E0-certificates for C(6) classes — most of the 113
   non-exact classes of V20b bwl 27 are C(6) or C(5). The C(5) classes xxxxxxyXXXXYxyy (1,116 closure lines; complete balls of 49,520
   words at cap 35, no new word) and xxxxxyyxYXXXXYxyy (balls over 100,000 at cap 40) are the ones to attack directly.
