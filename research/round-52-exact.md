# Round 52 — track `exact`: Lemma 1L′ refereed; no folds at r ≤ 2 (Lemma NF), so the fold escape goes; Lemma NP at σ = 4 and a rigorous T₄ on all seven σ_max = 4 files; E562 bwl 34 continued

**No disproof is claimed.** Everything below is about *exactness* of closure lines (whether every Dehn-reduced partner v of u with
|v| ≤ L lies in u's closure component): a certified pair removes a possible escape route, it never eliminates a candidate. No
Dehn-reduced partner outside the families was found.

Notation as in Rounds 47–51 (R51 §0): W is C(7) with P₆ < n, not P3, 2P₂ < n (P_k = longest product of k pieces); u strongly
reduced (no 3-site) except on U3SITE pairs; v a Dehn-reduced partner, |v| ≤ L; M a reduced annular diagram (outer label v, inner
label u) with σ v-shells; κ(D) = 6 − i(D) − 2e(D), κ(x) = 6 − 2d(x), boundary runs counted as single edges, Σκ = 6χ. A *v-tile*
is a region with a run on v; a *shell* is a v-tile with i = 3 (κ = +1). Tiles, junctions, explicit choices X, the doubled cost
c(X) and **r = 2σ − c(X)** (twice the defect X does not charge) are those of R49 Theorem G and R50–R51.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Second reading of Lemma 1L′ (R51 §2.1–2.3).** Steps (a)–(e), item 4 and Lemma S0 are correct as written, with two clarifications (§1.1). The aligned escape (F1)–(F3) has a **gap**: its match set omits the wild-junction side edges of S / B tiles, so a fold onto such an edge (a wild junction whose P-region is a v-tile) would not have been escaped. The gap is moot by row 2. | proved (second reading, this author) |
| 2 | **Lemma NF (no folds).** If σ ≤ 3 and r ≤ 2, no edge other than the spoke of a degree-3 junction has v-tiles on both sides; no v-tile touches v outside its run. So no arc of Γ ever has a v-tile below it, in the annulus or in a bead: **Lemma 1L′ and Lemma S0 hold with no escape at all.** Proof: a new pocket identity Σ_Z κ = 6 + k − 2F, a forest count c = k − 1 − h and a cherry count (§1.2–1.4); the paths π are shown to be simple and to avoid u, with R47–R51's convention on region boundaries assumed in one degenerate case. A first draft had a wrong step (two shared edges of X, Y), corrected in §1.3. | **proved** (paper, one author); arithmetic **Lean** `Round52.ExactFold` (`fold_*`, `cherries`, `pocket_*`); cherry step also **computed** (2,077,770 tree configurations, m ≤ 13, 0 counterexamples) |
| 3 | Consequence: every verdict that rested on (F1)–(F3) (R51: 36 pair occurrences / 41 candidates of R50's sets, 17 closure pair occurrences) now rests on Lemma NF. R51's program with the escape **removed** kills all 44 distinct candidates that only the escape could keep, and keeps all 16 applicable positive controls open. | computed (`round52_exact_nofold.py test / controls`) + row 2 |
| 4 | **Lemma NP₄.** Lemma NP holds at σ = 4: no region with two v-runs, no v-pinch, no bead region holding both corners, no disc hanging off v (§3.1). So the σ = 4 tiling filter needs no pocket tiles (P, DL*, DR*) and no hanging-disc condition: **T₄ is rigorous** given R49's Theorem G (R49's model at budget 8 with the σ ≤ 3 tile list, condition 2 g_max < n). | proved (paper, one author); arithmetic **Lean** (`np4_*`) |
| 5 | **Rigorous T₄ on R49's 1,069 weak C4 candidates (V20b bwl 27):** 308 kept (R49's heuristic T₄: 319; per pair the new kept set is contained in the old). **22 EXACT1 pairs / 314 lines now have, rigorously, no σ = 4 partner** (R49: 9 / 84 rigorous, 13 more "if T₄ is sound"); with R49's S_k separations 25 pairs / 317 lines; 2 EXACT1 pairs / 142 lines keep 29 unseparated words. | computed, two implementations (patched C++ and Python filters of R49 agree on every kept word and on every candidate of the S4-NONE pairs, §3.2) |
| 6 | **Rigorous T₄ on all seven σ_max = 4 files** (354 pairs / 1,723 lines, 6,847 weak C4 candidates, 783 kept): **258 pairs / 1,224 lines have no σ ≤ 2 partner but u and no σ = 4 partner** (table §3.3). The σ = 3 component of these lines (λ₃ = L − 3(n − P₃) ≥ n − P₃ free letters) is still not enumerated, so no σ_max = 4 line is certified yet. | computed |
| 7 | **E562 bwl 34** (§4): T₃ on λ₃ = 7 complete (504,575 candidates, 1,085 T₃-tileable); **λ₃ = 1 complete: 1,338 of 1,340 pairs (2,662 of 2,664 lines) exact at L = 34**, the other 2 U3SITE; λ₃ = 7: **136 of 185 pairs (297 of 443 lines) exact**, none open, 49 pairs / 146 lines not finished (666 T₃ survivors not reached by the Lemma 1L′ program; the 419 reached all die); λ₃ = 4 (σ = 3 part) not reached. | computed (T₃ second check 300 / 300; Lemma 1L′ without escape) |
| 8 | **U3SITE:** on all 178 U3SITE pairs of the closure files, u has at most one u-shell (177 pairs; two for one pair), so a u-shell adds at most 2 to the doubled budget; peeling the u-shell (R50's plan) gives words that are never Dehn-reduced (118 / 118 flips at V20b bwl 27), so it does not reduce to the existing pipeline. Split: diagrams without a u-shell should be covered by the existing pipeline with the U3SITE flag ignored (to be checked against Theorem S′); for the one-u-shell diagrams a budget-2σ + 2 method is proposed (§5), not implemented. | computed (facts); split heuristic; method open |

## 1. Lemma 1L′: second reading, and Lemma NF

### 1.1 Second reading of R51 §2.2

I read R51 §2.1–2.3 line by line against R49 §1 and R50 §1.6.

- (a) Flatness: correct (at r = 0 every uncharged cell is flat; interior regions have κ ≤ −1 by C(7)).
- (b) Pocket count: correct; the computation Σ_P κ_P − S = 4 − k is the case F = 2 of the identity of §1.2 below
  (Σ_Z κ_M = 6 + k − 2F with the inner boundary u in place of v). The hypothesis "the far side of γ is one region" is what makes
  F = 2; it holds in both uses.
- (c) Forest: correct. *Clarification 1:* the wedge below the highest inner vertex w of a component must be taken between the
  leftmost and the rightmost descending paths from w, so that along each side the far side is a single region (then the wedge is a
  pocket with F = 3 in the sense of §1.2, Σ κ = k_L + k_R > 0 against flatness — the same contradiction as R50's `wedge_count`).
  *Clarification 2:* the sector path Π is a simple path at r ≤ 2 (a vertex where Π returns to itself has degree ≥ 4 and is not
  charged by X; Col feet occur only at sector ends), which (c)–(d) use tacitly.
- (d), (e), item 4 and Lemma S0: correct as written (S0: κ(R) = 4 − |Π| and 2(|Π| − 4) ≤ r).
- (F): the claim "an edge that Y shares with its neighbour at a degree-3 junction cannot lie on an arc" is correct, and so are
  (F2) and (F3) as necessary conditions. **Gap in (F1):** the explicit pieces of Y that (F1) matches are the pieces of a
  column-like's sides and of an S / B tile's inner side M; the side edges A_k, B_{k+1} of a *wild* junction of an S / B tile are not
  in the match set, although they are edges of Y and lie on sector paths. A fold of an arc onto such a side edge means that the
  region on the far side of a wild-junction side edge — the P-region of that junction — is a v-tile. The aligned escape would not
  keep such a choice. By Lemma NF this configuration does not exist (it is a v-pinch, §1.3 (i)), so no verdict changes.

### 1.2 The pocket identity and the forest count

Let Z ⊂ M be a closed disc whose boundary is an arc σ_Z of v (possibly a single vertex) followed by a path π of k ≥ 1 edges
that are interior edges of M (or a closed path π of interior edges, σ_Z = ∅). For a vertex y of π let f(y) be the number of
edges at y that are neither in Z nor on π (*far-side edges*), F = Σ_y f(y).

**Pocket identity.** Σ_Z κ_M = 6 + k − 2F (sum over the regions and vertices of M in Z, boundary included).

*Proof.* Σ_Z κ_Z = 6 (Euler, Z as a disc diagram). The cells of Z are the same in Z and in M; only their counts along π change.
Each π-edge becomes a boundary edge (+1 to its region); the k π-edges form k − g boundary runs of Z, where g is the number of
vertices of π of degree 2 in Z (two consecutive π-edges, or a π-edge and a v-edge at an end, merge into one run), each new run
−2. A vertex y of π with d_Z(y) ≥ 3 gains 2f(y); a vertex with d_Z(y) = 2 disappears from Z, i.e. its M-curvature
6 − 2(2 + f(y)) is dropped: +2f(y) − 2. In total Σ_Z κ_Z − Σ_Z κ_M = (k − 2(k − g)) + (2F − 2g) = 2F − k. ∎ (Lean
`pocket_vertex_term`, `pocket_formula`.)

Uses: a region D with two v-runs, π ⊂ ∂D cutting off Z on the side away from u: F = 2 (the v-edges of D at the two ends), so
Σ_Z κ = 2 + k (R49 `pocket_shells`, R51 (b) with u for v). A *fold pocket* (below): F = 3, so Σ_Z κ = k (`fold_pocket_sum`).

**Forest count.** Suppose every vertex inside Z (not on ∂Z) has degree 3, every junction vertex on σ_Z has exactly one edge
into Z, the two ends of π have none, and the inner vertices of π have exactly one edge into Z except h *switch* vertices, which
have none (all this holds if every vertex of Z has degree 3 in M and the far side of π has edges only at the ends and at the
switches); suppose further that every region of Z with a run on σ_Z has exactly one run there (m such regions T₁ … T_m, in order
along σ_Z) and the other n_I regions of Z are interior regions. Let G be the graph of the edges of M inside Z (not on ∂Z). Its vertices are the inner vertices
of Z (degree 3), the m − 1 junction vertices on σ_Z (one *spoke* each) and the k − 1 − h non-switch inner vertices of π (one
edge each); its bounded faces are exactly the interior regions. Euler for Z and the degree sum give

  |V(G)| = 2(m + n_I − 1)  and  c(G) = k − 1 − h   (Lean `pocket_graph_vertices`, `pocket_components`, `fold_components`).

In particular c(G) = 0 forces m = 1, n_I = 0: Z is one region T₁ whose interior edges are exactly the k edges of π.

**Gaps.** If G is a single tree with all inner vertices of degree 3, its leaves (the spokes and the π-leaves) lie on ∂Z in a cyclic
order, and every region of Z sits in the *gap* between two cyclically consecutive leaves: i(region) = (length of the tree path
between the two leaves) + (number of π-edges in the gap). A *cherry* (two leaves adjacent to one inner vertex) is a gap of tree
distance 2. A tree with ≥ 4 leaves and all inner vertices of degree 3 has n₂ = n₀ + 2 ≥ 2 cherries, pairwise disjoint (n_j = inner
vertices adjacent to j leaves; Lean `cherries`).

### 1.3 Lemma NF

**Lemma NF.** Let σ(M) ≤ 3 and let X be an explicit choice with r ≤ 2 (annulus or bead). Then
(i) no v-tile touches v at a vertex outside its run (*no v-pinch*);
(ii) no edge ε has v-tiles on both sides unless ε is the spoke of a degree-3 junction;
hence (iii) no arc of a sector path has a v-tile below it (*no fold*), and Lemma 1L′ (r = 0) and Lemma S0 (r = 2, t = 0) hold
as stated in R51 §2.1, §2.3 without any escape.

*What is used:* R49's Theorem G structure and Lemma NP (i) (no region with two v-runs), v Dehn-reduced with 2P₂ < n (a v-tile with
i ≤ 2 is a 2-site, longer than n/2), C(7) (interior regions κ ≤ −1), σ ≤ 3; r ≤ 2 only to exclude uncharged vertices of degree
≥ 4 on π. In a bead B the pocket lies in B on the side away from α_B, and σ is replaced by s(B) ≤ σ.

*Convention.* As in R47–R51, a region's boundary does not pass twice through an inner vertex. Below, this is only needed on the
paths π. There it follows from r ≤ 2 when the two passages use four distinct edges: the vertex has degree ≥ 4 and is not charged
by X (not on v, not a column foot, not a bead corner), so its defect 2 would be uncharged, i.e. r ≥ 4 (r counts *twice* the
uncharged defect). It also follows, by the pocket identity, when the closed part of the boundary between the two passages is
inessential (as for Z″ in (4) below). What the convention adds is the remaining case: two passages sharing an edge, the region
lying on both sides of that edge and wrapping around u — for a v-tile this is case "X = Y" of (ii) for that edge, so it could be
removed by taking the configuration with the smallest pocket; this is not written out, and the convention is assumed here as in
R47–R51.

*The paths π are simple and avoid ∂M except at their ends* (added after a second pass over the proof; needed for the far-side
counts below). Let π ⊂ ∂X ∪ ∂Y be one of the paths below (in (i): π ⊂ ∂P, Y = X = P). (1) Its inner vertices are not on v: that
is a v-pinch, excluded by (i) (whose own π is treated by (2)–(4)). (2) They are not on u (resp. on α_B): such a vertex w has
the outside of M on the far side of π, so d(w) ≥ 4 (two π-edges, two u-edges), defect ≥ 2. In a bead the non-shell defect of B
is s(B) − 2 ≤ 1 (bead identity): impossible. In the annulus the non-shell cells have total defect exactly σ ≤ 3 (u strongly
reduced: every u-tile has i ≥ 4; a region with a v-run and a u-run has i ≥ 2 since u ∩ v = ∅); if d(w) ≥ 5 the defect of w is
already ≥ 4, and if d(w) = 4 the far-side region R ∈ {X, Y} at w passes twice through w with a run on u, so e(R) ≥ 2 and
i(R) ≥ 4 (π-edges on both sides of w, ε, and the edges from ε back to R's v-run), defect ≥ 2: total ≥ 4 > σ. In (i) the count is
def(w) + def(P) + def(x) ≥ 2 + 1 + 2. (3) X and Y pass at most once through each vertex of π (the convention, at an inner vertex of
M; except along ε itself at its end s when X = Y). (4) π passes at most once through each vertex: if X and Y met at a vertex w ≠ z of π, the closed part π″ of π
through z (k″ edges) would bound a disc Z″ of inner cells whose far-side edges are ε at z and the d(w) − d_{Z″}(w) edges at w
outside Z″, and the pocket identity of §1.2 would give Σ_{Z″} κ_M = κ(w) + k″ − 2 + 2 d_{Z″}(w) > κ(w), although every cell of
Z″ other than w has κ ≤ 0. So π is simple and every far-side edge counted below is accounted for.

*Proof of (i).* Let the v-tile P touch v at a vertex x outside its run (x is then a junction of degree ≥ 4, P a region in its
inward wedge), and take such a configuration whose pocket is innermost. P's boundary from the end of its run to x cuts off a
disc Z on the side away from u, bounded by σ_Z ⊂ v and π ⊂ ∂P with k ≥ 1 edges. Far-side edges: 1 at the run end,
d_M(x) − d_Z(x) at x, none at the inner vertices of π (the far side is P). The pocket identity, with x's own curvature
6 − 2d_M(x) taken out, gives Σ_{Z∖x} κ_M = k − 2 + 2d_Z(x) ≥ k + 2. Every region of Z has κ ≤ 1 (one run: i ≥ 3; no run: κ ≤ −1;
two runs: Lemma NP) and the shells of Z number s_Z ≤ σ ≤ 3. So d_Z(x) = 2, k = 1, and the other cells of Z have total defect ≤ 0:
all vertices have degree 3, no interior region. The forest count (h = 0, the end x of π has degree 2 in Z) gives c = k − 1 = 0:
Z is one region with i = 1, a 1-site of v — impossible. ∎

*Proof of (ii).* Let ε have the v-tiles X and Y on its two sides, not a degree-3 spoke.
- *Ends of ε.* If ε has an end on v, that end is a junction of degree ≥ 4 and one of X, Y lies in its inward wedge and touches v
  there outside its run: excluded by (i). So both ends of ε are inner vertices.
- *X = Y.* Then a loop γ inside X ∪ ε crosses ε once. If γ is inessential, the disc it bounds is bounded by a closed path of
  ∂X with one far-side edge (ε), so its cells (all inner: κ ≤ 0) sum to 6 + k − 2 > 0: impossible. If γ is essential, the part
  of M between X and v (outside X's run) is a disc bounded by σ_Z and a path of ∂X that passes the end of ε once: a fold pocket
  as below (F = 3, h = 1).
- *X ≠ Y, the fold pocket.* The band X ∪ ε ∪ Y joins v to v and cuts off a disc Z on the side away from u:
  σ_Z is the part of v between the runs of Y and X, π runs from Y's run along ∂Y to the end z of ε, then along ∂X to X's run. Its k edges include at
  least one of ∂Y and one of ∂X (z ∉ v), so k ≥ 2. Another edge shared by X and Y can neither lie on π nor inside Z (its Z-side
  would be X or Y, which lie outside Z), nor end at an inner vertex of π other than z (X, Y pass once through it). (The first
  version of this proof first reduced to "the shared edge nearest to v" by a disc between two shared edges with F = 2; that disc
  argument fails when X ∪ Y is a ring around u, and is not needed.) By the paragraph on simple paths, π is simple, its inner
  vertices are inner vertices of M, and X, Y pass once through each. So the far-side edges are
  exactly X's and Y's v-edges at the ends of π and ε at z: F = 3, Σ_Z κ_M = k (`fold_pocket_sum`). (If X or Y came back to its
  own run end b, each extra far-side edge at b would lower Σ_Z κ_M by 2 and raise the defect of b by 2, so s_Z ≥ k + D_Z with
  D_Z now the defect of the other cells, and the bounds below are unchanged; in particular d_Z(b) = 2.) With Σ_Z κ_M = s_Z − D_Z
  (D_Z ≥ 0 the defect of all non-shell cells of Z, charged or not) and s_Z ≤ 3: **2 ≤ k ≤ 3 and D_Z ≤ 1** (`fold_k_bounds`). A
  vertex of degree ≥ 4 has defect ≥ 2, so every vertex of Z — the ends of π and z included — has degree 3 (`fold_no_vertex_defect`);
  in particular every junction on σ_Z is a degree-3 junction, z is the only switch (h = 1) and c(G) = k − 2.
  - k = 2: c = 0, so Z is one region T₁ with i(T₁) = 2: a 2-site of v (`fold_k_two`, `fold_two_site`). Impossible.
  - k = 3: s_Z = 3, D_Z = 0, no interior region (`fold_k_three_flat`); G is one tree whose leaves are the m − 1 spokes and the one
    non-switch inner vertex y of π. The π-edges lie in the two gaps at y (one and two edges, the switch z being a merged vertex);
    every other gap (*middle* gap) has none. m = 1 is impossible (y would be the only vertex of G, but it has an edge in Z); m = 2:
    G is the single edge spoke–y, and the gap with one π-edge has i = 1 + 1 = 2 (`fold_two_leaves`); m = 3: G is a star, its
    middle gap has i = 2 (`fold_star`); m ≥ 4: there are ≥ 2 disjoint cherries, at most one contains y, so a middle gap has
    tree distance 2 and its region i = 2 (`cherries`, `fold_k_three_cherry`). Every case gives a 2-site of v. ∎
- *X, Y adjacent on v at j, pocket on the side of j (σ_Z = {j}).* If j has degree 3, X and Y share its spoke ε′ ≠ ε, and the
  disc between ε′ and ε is bounded by a closed path of interior edges with F = 2 (ε′ and ε): its cells, all inner, sum to
  2 + k > 0. (If that closed path were essential, the pocket of ε would be on the other side, with σ_Z the long arc of v — the
  fold pocket above.) If j has degree ≥ 4, Z contains no run of v, hence no shell, and j's defect ≥ 2: Σ_Z κ ≤ −2 < k. Both
  impossible.

*Proof of (iii).* By R51 (F), a fold is an arc edge ε (an edge of a sector path: a piece of a column-like side below its junction,
of an inner side, or a wild-junction side edge) whose lower side is a v-tile Y, the upper side being the v-tile X whose side or
inner side contains ε. ε is not a degree-3 spoke (R51 (F)). This contradicts (ii) at r ≤ 2. R51's program consults the escape only
for r < 4, i.e. r ∈ {0, 2}, which Lemma NF covers. ∎

The tree step was also checked by brute force with an independent enumeration (ordered binary trees → plane trivalent trees
with an explicit rotation system, gap paths by walking the faces; every π-leaf position and both splits (1, 2), (2, 1) of the
three π-edges; the sum of the gap paths checked against 2(2m − 3)): `round52_exact_nofold.py pocket 13` — 2,077,770
configurations, m = 2 … 13, **0 without a region of i ≤ 2** (8 s; computed).

### 1.4 Checks of the consequence

- **No-escape program.** `experiments/round52_exact_nofold.py` loads R51's `round51_exact_onelayer.py` unchanged and replaces its
  fold matcher by "no match" (Lemma NF); everything else (tilings, explicit choices, Col, arc lemma, ring lemma I, one-layer DP,
  S0, u-consistency) is R51's. This is the escape-free form of Lemma 1L′ that §1.3 justifies.
- **Positive controls** (`controls`, R46's genuine σ = 2 partners): **16 OPEN, 2 NA** — the same as R51's run with the escape;
  no genuine partner is lost.
- **The escape-dependent candidates.** The 44 distinct (W, u, v) that R51's loose-escape run kept open (31 distinct of R50's sets
  = R51's 41 candidate occurrences, 6 of V20b bwl 25 / 26 λ₃ = 2, 7 of F₃ λ₃ = 5; `results/round51_exact_onelayer.txt`,
  `results/round51_exact_closures.txt`): **44 NF-DEAD** (kill statistics edges / arc / cost). R51's aligned-escape run already
  killed them; the point is that the verdicts now hold without any escape, so the 36 + 17 CERT-1L pair occurrences rest on
  Lemma 1L′ + Lemma NF only.
- Output: `results/round52_exact_nofold.txt`.

## 2. Status of the lemmas behind the exact verdicts (after this round)

| ingredient | used for | status |
|---|---|---|
| R48 weak C3 / weak C4; R46 Theorem S′ (DR₂^full) | candidate sets, σ ≤ 2 | proved (earlier rounds) |
| R49 Theorem G (tiles, costs), Lemma NP (σ ≤ 3) | T₃ | proved (R49); Lemma NP re-proved and extended to σ = 4 here (§3.1) |
| Lemma NP₄ | T₄ | **new**, proved (paper, one author), §3.1 |
| R50 Lemmas V, A, Col; ring lemma I | level A | proved (R50), unchanged |
| R51 bead lemmas, Lemma S0 | level A / 1L′ | proved (R51); S0 re-read here (§1.1) |
| R51 Lemma 1L′ (a)–(e) | CERT-1L | proved (R51), **second reading done** (§1.1) |
| R51 aligned escape (F1)–(F3) | CERT-1L (36 + 17 pair occurrences) | **no longer used**: gap found (§1.1), made moot by Lemma NF |
| Lemma NF | CERT-1L without escape | **new**, proved (paper, one author), §1.3 |

The planar-topology steps of all these lemmas are in written proofs only; Lean checks their arithmetic (R49–R52 Lean files).

## 3. σ = 4: Lemma NP₄ and a rigorous T₄

### 3.1 Lemma NP₄

**Lemma NP₄.** Let σ(M) ≤ 4 and 2 g_max < n. Then (i) no region of M has two v-runs, and no v-tile touches v outside its run;
(ii) no bead region holds both corners (beads with ≥ 2 regions); (iii) no disc hangs off v.

*Proof* (with the convention of §1.3 on region boundaries, which R49's proof of Lemma NP also uses). (i) Take a region D with
two v-runs whose pocket Z (side away from u, resp. from α_B) is innermost, so no region of Z has two v-runs. (π ⊂ ∂D avoids u
as in §1.3 (2): a vertex w ∈ u on π has defect ≥ 2 and, if d(w) = 4, D gets a third run, e(D) ≥ 3, i(D) ≥ 3 (one interior
path between consecutive runs; if the two v-runs meet at a vertex, that vertex adds defect ≥ 2 instead), defect ≥ 3; total
≥ 5 > σ, resp. > s(B) − 2 in a bead. The same count, with def(x) ≥ 2, covers the v-pinch below.) Every region of Z has κ ≤ 1 and F = 2, so 2 + k = Σ_Z κ_M = s_Z − D_Z ≤ 4: **k ≤ 2 and D_Z ≤ 1**
(`np4_pocket_bounds`), every vertex of Z has degree 3, h = 0 and c = k − 1. k = 1: c = 0, Z is one region with i = 1, a 1-site
(`np4_k_one`). k = 2: s_Z = 4, D_Z = 0, n_I = 0 (`np4_k_two_flat`); G is one tree with leaves the m − 1 spokes and the inner
vertex y of π, the two gaps at y hold one π-edge each, the middle gaps none; m = 2 gives a gap with i = 1 + 1 (`np4_two_leaves`),
m = 3 a middle gap of the star with i = 2, m ≥ 4 a middle cherry (two disjoint cherries, at most one contains y): a 2-site in every
case. The v-pinch: as in Lemma NF (i), Σ_{Z∖x} κ = k − 2 + 2d_Z(x) ≤ 4 forces d_Z(x) = 2 and k ≤ 2, and the same two cases
apply. (ii) Let R hold both corners of a bead B with i ≥ 1 interior edges forming j ≥ 1 interior paths (i = 0 is the one-region
bead, which has n/2 > g_max non-shell letters: R49 `one_region_bead`). R has e = j + 2 runs in B, κ_B(R) = 2 − i − 2j, and the
bead identity (two corners of κ = 2: s(B) = 2 + Σ defects) gives s(B) ≥ i + 2j; s(B) ≤ 4 forces j = 1, i ≤ 2 (`np4_corner`).
The single path cuts off one disc, whose boundary arc contains no corner: on v it makes R a region with two v-runs (excluded by
(i)); on u the disc and R contain no v-shell, so s(B) = 0 < 2 + i (`np4_corner_u_side`). (iii) Let H hang off v at c. If
d_H(c) ≥ 3, every cell of H has κ ≤ 0 except the shells (no two-run regions by (i)), so 6 = Σ_H κ_H ≤ s_H ≤ 4 (`np4_hanging`).
If d_H(c) = 2, the region of H at c has two v-runs in M (H has ≥ 2 regions, since v contains no relator): excluded by (i). ∎

R49 (§3) modelled the σ = 4 case with pocket tiles P and corner tiles DL*, DR* (a corner region with a second v-edge) and imposed
the hanging-disc condition n − 2m > g_max. By Lemma NP₄ none of these occur at σ = 4: the tiles of Theorem G at σ = 4 are those
at σ ≤ 3 (S, B, C, DL, DR, F; degree-3 / wild junctions, bead corners, wild corners with d = 3 and cost 6), with doubled budget 8.
Lemma V at σ = 4 (R51 `sigma4_*`: at most two vertices of degree 4 or one of degree 5) is consistent with the filter's accounting
(each wild junction costs 4 of the budget 8, a relaxation for a junction of degree 5). The rest of Theorem G is σ-generic.

### 3.2 The filter

`experiments/round52_exact_t4patch.py` writes a copy of R49's `round49_exact_tile.cpp` with exactly two changes: pocket tiles off
at every σ (`pockets() { return false; }`) and the hanging-disc applicability condition removed; the T_σ code is otherwise
unchanged (it is the code of R49's T₃ with σ = 4 and budget 8). Run: `tile4r cand split/X_s4.txt L 4` (weak C4 enumeration and
T₄ per pair; 1 s – 5 min per file). Tally against the DR₂^full verdicts of R49 / R50 (`round52_exact_t4tally.py`, which checks
the per-verdict pair and line counts against each file's certify3 summary).

Checks (computed):
- *Second implementation.* `round52_exact_t4py.py` applies the same two changes to R49's separately written Python filter
  (`round49_exact_gapfilter.py`, by source substitution). With a listing build (`round52_exact_t4patch.py … --list`, which also
  prints the rejected candidates; its CAND lines are byte-identical to the plain build's on the six files it was run on) the
  Python filter agrees with the C++ filter on **all 783 kept words** (783 KEEP), on **all 336 rejected candidates of the S4-NONE
  pairs** outside E562 bwl 34 (336 DROP; the 20 of E562 bwl 34 were not listed) and on a random sample of 500 of the 1,785 rejected
  candidates of those six files (500 DROP). On the 11 words that only R49's heuristic T₄ keeps, the patched Python filter drops all
  11 and R49's unchanged Python filter keeps all 11, as in C++.
- *Against R49.* On V20b bwl 27 the weak C4 counts per pair equal R49's (1,069 in total), and for every pair the rigorous kept set
  is a subset of R49's heuristic kept set (equal on the EXACT1 and SKIP-BUDGET pairs; 229 vs 240 on the U3SITE pairs). Removing
  tiles can only lose tilings; removing the hanging-disc condition only makes the filter applicable to more pairs (it applied to
  all of them).

### 3.3 Results (computed)

Per closure (pairs / lines; "kept" = T₄-tileable weak C4 candidates; S4-NONE = DR₂ EXACT1 and no kept candidate: no partner with
σ ≤ 2 except u and none with σ = 4; S4-OPEN = EXACT1 with kept candidates):

| closure (L) | σ_max = 4 pairs / lines | weak C4 | T₄ kept | **S4-NONE** | S4-OPEN (kept) | SKIP-BUDGET (kept) | U3SITE (kept) | MULTI (kept) |
|---|---|---|---|---|---|---|---|---|
| V20b bwl 27 (27) | 40 / 572 | 1,069 | 308 | **22 / 314** | 5 / 145 (56) | 7 / 51 (23) | 6 / 62 (229) | — |
| V20b bwl 25 (26) | 31 / 180 | 19 | 18 | **22 / 119** | 0 | 3 / 23 (0) | 6 / 38 (18) | — |
| V20b bwl 26 (26) | 32 / 456 | 19 | 18 | **22 / 362** | 0 | 4 / 40 (0) | 6 / 54 (18) | — |
| V22 bwl 24 (28) | 127 / 131 | 1,045 | 282 | **108 / 111** | 2 / 2 (20) | 8 / 9 (33) | 9 / 9 (229) | — |
| F₃ bwl 21 (26) | 56 / 105 | 240 | 18 | **40 / 80** | 4 / 12 (4) | 1 / 1 (0) | 10 / 11 (13) | 1 / 1 (1) |
| E562 bwl 32 (32) | 13 / 58 | 40 | 3 | **12 / 57** | 1 / 1 (3) | — | — | — |
| E562 bwl 34 (34) | 55 / 221 | 4,415 | 136 | **32 / 181** | 21 / 37 (126) | 2 / 3 (10) | — | — |
| **total** | 354 / 1,723 | 6,847 | 783 | **258 / 1,224** | 33 / 197 | 25 / 127 | 37 / 174 | 1 / 1 |

On V20b bwl 27 the 5 S4-OPEN pairs keep exactly R49's 56 words; R49's S_k (k ≤ 8) separations
(`certificates/round49_exact_sep_k8.txt`) clear 3 of these pairs / 3 lines, leaving 2 pairs / 142 lines with 29 unseparated
words. The SKIP-BUDGET pairs of V20b bwl 25 / 26 have no weak C4 candidate at all (no σ = 4 partner; their DR₂ step is
undecided). **No σ_max = 4 line is certified**: the σ = 3 component of these lines (λ₃ = L − 3(n − P₃) ≥ n − P₃ free letters, 9 at V20b
bwl 27) is not enumerated (R49 §3: too slow for weak C3), so S4-NONE removes the σ ≤ 2 and σ = 4 parts only. Output:
`results/round52_exact_t4.txt`.

### 3.4 No folds at σ = 4 either (sketch)

The proof of Lemma NF goes through at σ = 4 (r ≤ 2), with NP₄ (i) in place of NP (i); written here as a sketch (one author, not
yet checked by a program; arithmetic in Lean, `nf4_*`). The fold pocket has k = s_Z − D_Z ≤ 4. Inner vertices and vertices of π have degree 3 (r ≤ 2); a wild
junction on σ_Z or at an end of π puts a region touching v only at that vertex into Z (a v-pinch is excluded, so that region has
no run and κ ≤ −1), so it costs ≥ 3: it cannot occur since D_Z ≤ 4 − k ≤ 2. The forest count c = k − 1 − h does not use the
degrees. k = 2: c = 0, one region with i = 2. k = 3 (D_Z ≤ 1): n_I = 0 is the cherry argument of §1.3; n_I = 1 forces one
interior region with i = 7, so G is unicyclic with seven subtrees on the cycle, all but the one holding y single leaves (another
subtree with two leaves contains a middle cherry), and the five cycle gaps away from y are shells (i = 1 + 1 + 1): 5 > 4 = s_Z.
k = 4 (D_Z = 0, two trees A, B): the region between A and B has two boundary segments and at most one v-run (NP₄), so one segment
lies in π: A and B hold one π-leaf each; a tree with ≥ 3 leaves has a middle cherry or a middle star gap (i = 2), and if both
trees are single edges, the two gaps at the π-leaves have i = 1 + (π-edges), which is 2 for the gap not containing the switch.
One case is **not** covered by this sketch: the simple-path step §1.3 (2) gives only total defect ≥ 4 = σ for a fold pocket whose
path π meets u at a vertex of degree 4 (the far-side region then being a column with e = 2, i = 4), so at σ = 4 that
configuration (everything else flat) needs its own argument. With that gap, Lemma 1L′ would need no escape at σ = 4 either;
what is also missing before the Lemma 1L′ program can run on the 783 T₄ survivors is a
check that the other level-A ingredients (R50's Lemmas V, A, Col, the arc and ring lemmas, R51's bead lemmas) hold at budget 8.

## 4. E562 bwl 34 (L = 34)

Pipeline as in R51 §3 (weak C3 → T₃ → Lemma 1L′ program), with Lemma 1L′ now run **without escape** (`round52_exact_nofold.py`).
T₃ on λ₃ = 7 is resumed from R51's 50,760 verdicts in segments of ≤ 60 min (`round52_exact_t3resume.py rem` lists the candidates
without a verdict; the engine flushes one verdict per candidate, so a segment cut by `timeout` loses at most one).

**T₃ on λ₃ = 7 is complete** (computed): all 504,575 weak C3 candidates have a verdict (R51 50,760 + segment 1 286,690, 15:30–16:30
UTC + segment 2 167,125, 16:31–17:00; no LIMIT / HANG); **1,085 are T₃-tileable** (120 + 575 + 390), 503,490 are not. Per pair: of
the 180 CAND3 pairs / 438 lines, 41 / 80 are CERT-T3, 139 / 358 keep candidates. Per-candidate verdicts:
`results/round52_exact_e562b34_t3lam7.txt.gz`. Second check: R49's separately written Python filter (`round49_exact_gapfilter.py`, run
through `round52_exact_t4py.py`, whose two changes do not act at σ = 3) on a random sample of 100 KEEP and 200 DROP verdicts of
segment 1: **300 / 300 agree** (`t4py/lam7_xcheck*` in the scratch; listed in the results file).

**λ₃ = 1 is complete** (computed; DR₂^full + weak C3 by R48's `dr3 --full certify3`, 4 chunks, 5 min; T₃; Lemma 1L′ without
escape): 87 CAND3 pairs with 96 candidates, 67 of them T₃-tileable, **all 67 die at level A** (NF-DEAD).

| E562 bwl 34 (L = 34) | pairs / lines | EXACT1 | MULTI, joined | CERT-T3 | CERT-A | CERT-1L | U3SITE | open | **exact** |
|---|---|---|---|---|---|---|---|---|---|
| λ₃ = 1 | 1,340 / 2,664 | 1,246 / 2,341 | 5 / 9 | 21 / 36 | 66 / 276 | 0 | 2 / 2 | 0 | **1,338 / 2,662** |
| λ₃ = 7 | 185 / 443 | 5 / 5 | 0 | 41 / 80 | 87 / 209 | 3 / 3 | 0 | 0 (49 / 146 not reached) | **136 / 297** |
| λ₃ = 4 | 963 / 2,598 | σ = 3 part not run (R51: DR₂ step only, 955 EXACT1 at the DR₂ level, 8 MULTI joined) | | | | | | | |

(MULTI joins: R51's `open42g --mincap` results for the same DR₂^full words, `mc/` in the scratch; pair verdicts by
`round51_exact_pipetally.py`, with this round's no-escape verdicts in place of R51's.) On λ₃ = 7 the Lemma 1L′ program was run on **419 of the 1,085 T₃ survivors** (49 in file order, then the others by increasing
pair size until the end of the round): **all 419 die** — 413 at level A, 6 (in the 3 CERT-1L pairs) only through Lemma 1L′, now
without escape. The other 666 survivors (49 pairs / 146 lines; listed in `results/round52_exact_e562b34.txt`) were not reached:
those pairs are *not certified*. The program runs at 0.1–1 survivor per second here (up to 4 min for one candidate with 32
tilings), so the remainder needs an estimated 1–2 hours or more (the largest pairs are left).

No Dehn-reduced partner outside u's component was found; the open and unprocessed lines are *not certified*, which is not the same
as non-exact. λ₃ = 4 (weak C3 after a DR₂ step of about 40 min in R51) was not reached.

## 5. U3SITE pairs: what a u-shell can do, and a proposed method

On a U3SITE pair u has a 3-site, so M may contain *u-shells* (regions with one run on u and i = 3, κ = +1), and the v-side budget
2σ no longer bounds the non-shell defect. Two computed facts (`round52_exact_u3.py`, `results/round52_exact_u3.txt`):

- **At most one u-shell.** Distinct u-shells have disjoint u-runs, each a 3-site occurrence in the cyclic word u. Over all **178**
  distinct U3SITE pairs listed in the R48–R51 result files (V20b bwl 27: 70; V20b bwl 25 / 26, F₃ bwl 21, V22 bwl 24, E562, all
  σ_max), u has 1–8 3-site occurrences, and the largest number of pairwise disjoint ones is **1 for 177 pairs and 2 for one**
  (W = xxxxxyxYYYxyxxyy, u = xxxxxYYXXYXyXXYXyyy). So τ ≤ 1 (τ ≤ 2 once): the non-shell defect is at most σ + 1, i.e. the
  doubled budget rises from 2σ to at most 2σ + 2 (2σ + 4 for the one pair).
- **Peeling does not lead back to the existing pipeline.** Removing the u-shell D (u-run s, interior path c, sc ∈ R) leaves a
  minimal annular diagram for (u′, v) with u′ = u with s replaced by c⁻¹. For the 70 V20b bwl 27 pairs all 118 such flips are
  longer than u and **none is Dehn-reduced** (since 2P₃ ≥ n, a 3-site is shorter than its complement, and c⁻¹ is more than half a
  relator); Dehn reduction of u′ returns u. So "flip the u-shell, then run the strongly-reduced pipeline on u′" (R50's plan) does
  not apply as such.

*A split of the problem (observation, not yet checked against every derivation).* In a diagram without a u-shell every u-region
has i ≥ 4 (u is Dehn-reduced), and that is the way strong reducedness of u enters Lemma NF / NP₄ (§1.3 (2), §3.1) and, as far as
I can see, R49's Theorem G and R51's lemmas; if R46's Theorem S′ also uses it only this way, the existing pipeline run on a
U3SITE pair with the U3SITE flag ignored (R48's `certify3` currently stops there) decides every partner that has a diagram
without a u-shell, and what remains is diagrams with **exactly one** u-shell (τ ≤ 1), whose u-run is one of the listed 3-site
occurrences. (R48's other route — a strongly reduced Dehn-reduced conjugate in u's complete ball — worked for 2 of 15 pairs at
λ₃ = 0 and for none of the 70 at λ₃ ∈ {3, 6}: R48 row 6–7.)

*Proposed method for the one-u-shell diagrams (not implemented).* Keep u and absorb the u-shell into the budget. (a) σ = 3: weak C3 does not use u's
reducedness, so its candidates stand; filter them with T₃ at doubled budget 8 (σ + τ ≤ 4) and with the three tile conditions that
use "u has no 3-site" relaxed — the column condition "S₁ t S₂ is not a product of ≤ 3 pieces" and the DL / DR conditions "t S,
S t not ≤ 3 pieces" (R49 Theorem G) — wherever the u-arc a′ is one of the (1–8) known 3-site occurrences; Lemma 1L′ / NF at
r ≤ 2 then need the u-shell as an extra tile below Γ (one more sector type). (b) σ ≤ 2: Theorem S′ / DR₂^full is derived without
u-shells; with τ ≤ 1 the families must be re-derived with one u-shell (one extra +1 on the u-side) — this is the real open step.
(c) The λ₃ budget and the joins-first step are unchanged.

## 6. Lean

`lean/ACResearch/Round52/ExactFold.lean` (imports Mathlib.Tactic.Linarith / Ring only; 33 theorems, no `sorry`, no
`native_decide`; `#print axioms` for each: propext, Classical.choice, Quot.sound — `pocket_vertex_term` only propext):
`pocket_vertex_term`, `pocket_formula`, `fold_pocket_sum`, `fold_k_bounds`, `fold_no_vertex_defect`, `fold_euler`,
`fold_components`, `fold_k_two`, `fold_two_site`, `fold_k_three_flat`, `cherries`, `fold_k_three_cherry`, `fold_star`,
`fold_two_leaves`, `pocket_components`, `pocket_graph_vertices`, `np4_pocket_bounds`, `np4_k_one`, `np4_k_two_flat`,
`np4_two_leaves`, `np4_corner`, `np4_corner_u_side`, `np4_hanging`, `nf4_k_bounds`, `nf4_no_wild`, `nf4_k_three_interior`,
`nf4_unicyclic`, `nf4_two_edges`, and for the simple-path paragraph of §1.3 `simple_u_vertex`, `simple_u_vertex_bead`,
`simple_u_vertex_pinch`, `simple_closed_subpath`, `np4_simple_u_vertex`. They are the arithmetic steps of §1.2–1.3 and §3.1, §3.4 (pocket
identity, bounds, Euler / forest counts, cherry count); the planar topology (which cells lie in the pocket, the far-side edges,
the gap structure) is in the written proofs only.
Check: `export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round52/ExactFold.lean` (≈ 5 s).

## 7. Files and reproduction

Written this round (track patterns only; scratch `/tmp/claude-0/s/481689775154/scratchpad/exact52`):
- `experiments/round52_exact_nofold.py` — Lemma 1L′ / S0 without fold escape (`test FILE`, `controls`) and the independent
  brute-force check of the tree / cherry step (`pocket MMAX`).
- `experiments/round52_exact_t4patch.py` — writes the rigorous T₄ (`tile4r`) from R49's `round49_exact_tile.cpp` (two changes;
  `--list` adds the rejected candidates to the output, for the cross-check only).
- `experiments/round52_exact_t4py.py` — the same two changes applied to R49's Python filter (second implementation).
- `experiments/round52_exact_t4tally.py` — per-pair σ = 4 verdicts against the DR₂^full results of R49 / R50 (with count checks).
- `experiments/round52_exact_t3resume.py` — resumable T₃ segments (`rem`: candidates without a verdict; `merge`: one verdict per
  candidate).
- `experiments/round52_exact_runs.sh` — reproduction: `build`, `nofold`, `t4`, `e562`, `e562tally`, `u3`, `lean` (WD = scratch with
  `split/` as in R51).
- `results/round52_exact_nofold.txt` — §1.3–1.4 (brute force, controls, the 44 candidates and their verdicts).
- `results/round52_exact_t4.txt` — §3 (per-pair tallies, raw filter output, the Python cross-check).
- `results/round52_exact_e562b34.txt` — §4 (certify3 summaries, T₃ tallies, per-pair verdicts, every T₃ survivor with its
  Lemma 1L′ verdict, the 300-word second check of T₃); `results/round52_exact_e562b34_t3lam7.txt.gz` — the 504,575 per-candidate
  T₃ verdicts of λ₃ = 7 (1.5 MB).
- `experiments/round52_exact_u3.py`, `results/round52_exact_u3.txt` — §5 (3-site occurrences, u-shell bound, flips).
- `lean/ACResearch/Round52/ExactFold.lean` — §6.

Compute note: heavy jobs ran under `nice -n 10` and `ulimit -v 3000000`, each segment ≤ 60 min (T₃) or ≤ 85 min (C3 chunks). By
mistake the T₄ batch (15:57–16:02 UTC, about 5 min) ran alongside the first T₃ segment of E562 λ₃ = 7, and the short Python
cross-checks of §3.2 (about 2 min in total) ran alongside a later T₃ segment; otherwise one heavy job at a time (a few
seconds of merging / tallying / gzip ran beside the long jobs). Order of the E562 jobs: T₃ λ₃ = 7 segments 1–2 (15:30–17:00),
Lemma 1L′ on the first 49 λ₃ = 7 survivors, then λ₃ = 1 (17:03–17:09), then Lemma 1L′ on the other λ₃ = 7 survivors (sorted by
pair size, smallest pairs first, so that a cut-off leaves whole pairs decided).

## 8. Leads for Round 53

1. **σ = 4 through Lemma 1L′, and the σ = 3 component of the σ_max = 4 lines.** §3.4 removes the fold escape at σ = 4 as well
   (sketch: write it out, close the case "π meets u at a degree-4 vertex" that is tight at σ = 4, and have it read). Check R50's level-A lemmas at budget 8, then run the escape-free Lemma 1L′ program
   on the 783 T₄ survivors (R51's program takes σ as a parameter, `round52_exact_nofold.py test FILE 4`, but its σ = 4 use is
   untested and needs that check first): the 33 S4-OPEN pairs (197 lines) are the targets. The σ = 3
   part of the σ_max = 4 lines (λ₃ ≥ n − P₃ free letters) still needs a candidate generator that finishes; the Lemma 1L′ edge
   counts (arcs of 2–4 edges) are a natural pruning rule for a tiling-driven generator.
2. **Finish E562 bwl 34.** λ₃ = 1 is done (1,338 / 1,340 pairs exact, all candidates dead at level A) and T₃ on λ₃ = 7 is done;
   what is left is λ₃ = 4 — weak C3 (its DR₂ step alone took 40 min in R51), T₃ and Lemma 1L′; judging by λ₃ = 1 (96 candidates)
   and λ₃ = 7 (504,575), expect between the two — and the λ₃ = 7 survivors listed in §4 as not reached, if any. The scratch
   files are resumable (`round52_exact_runs.sh e562` skips every candidate with a verdict).
3. **U3SITE with τ ≤ 1.** Check the split of §5 against Theorem S′ (does the σ ≤ 2 theory use strong reducedness of u only
   through "every u-region has i ≥ 4"?); if so, run the existing pipeline on the 178 U3SITE pairs with the flag ignored. Then implement §5's budget-2σ + 2 filter for the σ = 3 part (T₃ at doubled budget 8 with the u-3-site tile
   conditions relaxed at the known site positions) and re-derive the σ ≤ 2 families with one u-shell; 177 of the 178 U3SITE pairs
   have at most one u-shell, so this is one extra tile, not a new theory.
4. **A second reader for Lemma NF and NP₄** (one author so far), and a Lean model of the pocket (planar graph with the far-side
   count) to replace the written topology.
