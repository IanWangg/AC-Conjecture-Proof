# Round 45 — track `exact`: DR₂ = DR₁ ∪ strips ∪ layers for C(7) ∖ P3 with 2P₂ < n and at most two shells (Theorem S, proof sketch); the non-C(7) lines of V20b bwl 27: 133 non-exact pairs, re-explored at cap + 4, no event

**No disproof is claimed.** Nothing here is an elimination candidate: every end state met is in D, FAMESC is empty, and the 49 new
FAMOPEN cases are separated by finite quotients (two checkers). All searches and caps are finite; they are evidence, not proofs.

Labels: **Lean** (theorem name, `#print axioms` in §5), **proved**, **proof sketch** (argument given, not fully written or
independently checked), **computed** (reproduction command; second check named), **conjectured**, **open**.

## 0. Results

| # | Result | Label |
|---|--------|-------|
| 1 | **Defect budget.** For a reduced annular diagram M between u strongly reduced and v Dehn-reduced over a C(7) relator with 2P₂ < n, every term of the curvature identity is ≤ 1, the terms equal to 1 are exactly the shells (all 3-shells on v, arcs ≥ n − P₃), so the *defects* of all other cells (−κ) add up to exactly σ = #shells, and σ ≤ ⌊\|v\|/(n − P₃)⌋. For \|v\| < 3(n − P₃): σ ≤ 2, total defect ≤ 2, every vertex has degree ≤ 4. (§1.2) | proved; Lean `defect_budget`, `defect_each_le`, `sigma_le_two` |
| 2 | **Theorem S (σ ≤ 2 classification).** Same hypotheses, M non-singular, σ ≤ 2: the regions touching u form a ladder N on u (core, inner word w, J junctions), and M ∖ N is empty (v = w ∈ DR₁), one *staggered strip* on an arc of w (t ≥ 2 regions, ends 3-shells, middles flat (1,4), each straddling exactly one junction; the Round 44 double cap is t = 2), or one annular *layer* on w (straddlers and ≤ 2 fan shells; brick walls are layers without fan shells). Hence every Dehn-reduced partner v of u with \|v\| < 3(n − P₃) and a non-singular diagram lies in DR₂(u) := DR₁(u) ∪ Strips(Cores(u)) ∪ Layers(Cores(u)), a finite enumeration with explicit column and length bounds. (§1.3–1.6) | **proof sketch** (the defect budget and core-lemma parts (a), (b) proved; empty rungs (c) enumerated, not excluded; (★), the strip and layer classification sketched); counting steps Lean (`two_shells_of_gauss_bonnet`, `equality_of_two_shells`, `BT.cherry_of_internal`, `strip_counting`, `strip_one_layer`, `strip_region_types`, `lens_needs_three_shells`, `pocket_needs_three_shells`, `strip_length_budget`) |
| 3 | **Strips of every length are curvature-neutral** (as are fans of 3-shells on one column): the curvature identity alone gives no finite depth; finiteness of DR₂ comes from \|v\| ≤ L (uncovered part of w ≤ L − 2(n − P₃), t ≤ 2 + (L − 2(n − P₃))/max(1, n − P₄)). (§1.4) | proved; Lean `strip_balance`, `strip_length_budget` |
| 4 | **Round 44's partners:** all 18 CAPCLOSED pairs with 2P₂ < n (double caps) are in DR₂ (shape strip2; none in DR₁; 7 of them even have \|v\| ≥ 3(n − P₃)); also 17/17 CAPCLOSED and 59/65 TWOLAYER pairs with 2P₂ ≥ n (outside Theorem S). The 6 misses all have 2P₂ ≥ n. (§2.1) | computed |
| 5 | **Ball validation** of DR₂ on 200 random C(7) ∖ P3 lines with 2P₂ < n (40 each from V22 bwl 24, F₃ bwl 21, E562 bwl 32, V20b bwl 25, V20b bwl 27), whole range \|v\| ≤ 3(n − P₃) − 1, balls of cap LM + 2m + 2: 200 random lines: the balls' Dehn-reduced words of length < 3(n − P₃) are {u} = DR₂ on all 200 (59 balls at budget); the 17 double-cap (W, u) of Round 44: 15 complete, ball set = DR₂ on all 15 (8 with partners outside DR₁, all strips), 2 time-outs. **No ball-only word.** (§2.2) | computed (C++ balls vs Python enumeration) |
| 6 | **Certificates (conditional on Theorem S, on the singular case and on empty rungs):** on 3,000-line random samples of all seven closures of Question 2 (V22 bwl 24, F₃ bwl 21, E562 bwl 32 and 34, V20b bwl 25, 26 and 27), **6,323 of the 6,338 C(7) ∖ P3 pairs with 2P₂ < n and σ_max ≤ 2 (99.8 %)** have DR₂(u) ∩ {≤ L} = {u} (6,309) or every other such word joined to u inside cap L (14, all ladder/bead partners, `open42 --mincap`: least caps 9–28, excess 0 except one 1 and one 7); 11 time-outs, 4 with a 3-site; 788 further pairs have σ_max ≥ 3 (outside). E562 bwl 34 alone: 573 of 573. **Complete closures:** every line of V22 bwl 24 (4,321 of 4,337 pairs, 4,334 of 4,363 lines in range) and of F₃ bwl 21 (24,621 of 24,704 pairs, 24,797 of 24,885 lines; 204 MULTI, all joined at caps 9–25). No sampled pair has a strip or layer partner ≤ L. A rerun with cores allowing empty rungs and copy segments (`DR2SING=1`) keeps the status of all 284 EXACT1 pairs it finished (49 time-outs at 8 s, no new partner). (§2.3) | conditional (computed enumeration + proof sketch) |
| 7 | **σ census:** C(7) ∖ P3 lines with 2P₂ < n and σ_max = ⌊L/(n − P₃)⌋ ≤ 2 (Theorem S range): V20b bwl 27 453,552 of 495,049 (385,083 pairs); V20b bwl 26 138,403; V20b bwl 25 77,597; F₃ bwl 21 24,885; E562 bwl 32 26,148; E562 bwl 34 105,813 of 113,853 (93,183 pairs); V22 bwl 24 4,363. σ_max ≥ 3 or 2P₂ ≥ n: the rest (§2.4). | computed |
| 8 | **Non-C(7) lines of V20b bwl 27 L 27:** 198,970 lines, 115,659 distinct pairs (C(6) 91,829, C(5) 20,833, C(4) 2,873, C(3) 121, C(2) 3). **No proof covers them** (no area bound, no complete enumeration; Proposition E0's hypothesis is not checkable). Large balls (cap max(27, \|s\|) vs + 4, 115,353 pairs with cap + 4 ≤ 60): 114,860 pairs (196,754 lines) gain nothing ≤ 27; **133 pairs (1,550 lines, 113 classes) are not exact at L = 27** (the bigger ball finds partners ≤ 27 outside the component); 12 inconclusive (small ball at budget). First failures: W = xxxxxxxxxyyxxyy (C(3), n 15), W = xxxxxxyXXXXYxyy (C(5), n 15; 1,116 lines). (§3.1–3.2) | computed (bounded; not a certificate) |
| 9 | **The 112 non-torus non-exact classes re-explored at cap + 4** (`--capcls`, resumed from Round 43's end checkpoint): 2,915 components re-explored, 250 new words ≤ 27, 3,159 new nodes, 188 new classes; T(2,P) end states 1,561,801 all with reflection in D (**outside D 0**), frame / torus-key coincidences outside D 0, COINCIDENCE / ESCAPE / HUBESC 0; phase 2: **FAMESC 0**, FAMOPEN 2,481 = Round 43's 2,432 + 49 new, and **all 49 new cases separated** (GL(2,5) 38, GL(2,7) 4, SL(2,5) 3, PSL(2,17) 2, PSL(2,11) 1, PSL(2,19) 1; `round36_coord_sepcheck.py` ALL OK, `round42_exact_sepcheck2.py` 49 OK). **No elimination candidate.** (§3.3) | computed (C++ BFS + two certificate checkers) |

## 1. Theorem S

### 1.1 Setting

W cyclically reduced, not a proper power, n = \|W\|, R = rotations of W^{±1}, pieces, m, P_k (longest product of k pieces in an
element of R). C(7): P₆ < n. Throughout: **2P₂ < n** and not P3 (2P₃ ≥ n). u is *strongly reduced* (Dehn-reduced, no 3-site), v is
Dehn-reduced and conjugate to u. M is a reduced annular diagram with boundary labels u (outer) and v (inner), **non-singular**, with
degree-2 vertices deleted; interior edges are pieces. Round 43's Proposition A: Σ_vertices (6 − 2d) + Σ_regions (6 − i − 2e) = 0,
e = number of boundary arcs, i = number of interior edges.

### 1.2 Shells and the defect budget (proved; Lean `defect_budget`, `defect_each_le`, `sigma_le_two`)

Terms: a vertex has 6 − 2d ≤ 0 (−2 for degree 4). A region with e = 0 has i ≥ 7 (C(7)): ≤ −1. A region with e = 1 and its arc on u
has i ≥ 4 (an arc of a region with i ≤ 3 is a 3-site): ≤ 0. A region with e = 1 and its arc δ on v: i ≤ 2 would give
\|δ\| ≥ n − P₂ > n/2, impossible as v is Dehn-reduced; so κ ≤ 1 with equality iff i = 3 — a **shell**, \|δ\| ≥ n − P₃. A region with
e = 2 has i ≥ 2 (its two arcs are separated by interior paths): ≤ 0; e ≥ 3: ≤ −3. So every term is ≤ 1, exactly the σ shells have
+1, and

  Σ_{cells other than shells} (−κ) = σ ≤ ⌊\|v\|/(n − P₃)⌋   (shell arcs are disjoint arcs of v).

For \|v\| < 3(n − P₃): σ ≤ 2, so the *total defect* is ≤ 2: at most one vertex of degree 4 (and then nothing else), no vertex of
degree ≥ 5, interior regions with i ∈ {7, 8} only, (1, i) on u with i ≤ 6, (2, i) with i ≤ 4. σ = 0 is Round 43's flat case (ladder
or brick wall, DR₁).

### 1.3 The core ((a), (b) proved; (c) an open case covered by the enumeration)

N := the regions with an edge on u. *Claim: N is an annular ladder on u* — regions D₁, …, D_J in cyclic order along u, each meeting u
in one arc a_j (\|a_j\| ≤ n/2 as u is Dehn-reduced), consecutive ones sharing one rung (a nonempty piece) from a degree-3 vertex of u
— except at one possible vertex of degree 4, an *empty rung* (c).

(a) *No region meets u in two arcs* and (b) *no two regions of N that are not consecutive along u share an edge* (proved, given
Proposition A for discs: total 6). Otherwise the region(s) cut off a disc Z ⊂ M bounded by an arc β ⊂ u and a path γ of interior
edges of the region(s) (the side away from v). For a region X of Z let g_X = number of maximal runs of X along γ (each run is one
edge of M) and c_X = number of corners of Z at which such a run merges with an arc of X on β. Then i_Z(X) = i_M(X) − g_X and
e_Z(X) = e_M(X) + g_X − c_X, so κ_Z(X) = κ_M(X) − g_X + 2c_X. In M, κ_M(X) ≤ 0 for every X ⊂ Z (no shells off v: §1.2). Vertices of
Z keep their M-degree except the two corners (one edge less; term ≤ 0 in Z as well, a corner of M-degree 3 being deleted) and, in
case (b), the end q of the shared edge (one edge less: term ≤ +2). Since Σ c_X ≤ 2 and Σ g_X ≥ 1:
6 = Σ_Z ≤ 0 − 1 + 4 + 2 = 5, a contradiction.

(c) *Vertices of degree 4 on u ("empty rungs") are not excluded.* Such a vertex p has defect 2, so σ = 2 and every other cell is
flat; the region X between D_j and D_{j+1} at p has no arc on u (by the argument of (a)) and is not interior, so it is a shell or a
flat (1,4) region on v crossing from p to v. Cutting M along X gives a pinched disc (Euler characteristic 0) whose count is
consistent (the two merges at the ends of δ_X balance p), so curvature does not exclude it. In the enumeration this is a core with
an empty side (Round 41's singular corner) and X is a strip region straddling the junction p: `cores(..., singular=True)`, switched
on by `DR2SING=1`, enumerates these cores (and copy segments, i.e. one-layer beads). The large certification runs of §2.3 use
`DR2SING=0` and are therefore conditional on (c) as well; the `DR2SING=1` reruns are reported there. The inner boundary word of N
is the *core* w = c₁ ⋯ c_J; its *junctions* are the ends of the rungs. Inner edges c_j may be longer than n/2 (they are covered).

### 1.4 Disc components: two shells each, and the strip (proof sketch; Lean counting steps)

If some region of N reaches v, the components Y of P = M ∖ N are discs attached along arcs π_Y ⊂ w. Gauss–Bonnet for Y (Euler
characteristic 1), rewritten with M's degrees, gives

  Σ_{D ∈ Y} κ_M(D) + Σ_{interior vertices of Y} κ_M = 2 + (P_Y − 2J_Y) + 2x_α + 2x_β   (★)

(J_Y junctions inside π_Y, P_Y segments of π_Y, x_α, x_β ∈ {0, 1} the corners that are not junctions). By the covering lemma of
Round 44 a fully covered column needs ≥ 2 segments and each end column ≥ 1, so P_Y ≥ 2J_Y (Lean `segments_ge_two_mul`); only shells
have positive terms (+1), so **Y contains at least two shells** (Lean `two_shells_of_gauss_bonnet`; this generalises Round 44's
Proposition B, the case of single regions). With σ ≤ 2 there is exactly one disc component and equality holds everywhere (Lean
`equality_of_two_shells`, `nonshell_flat`): P_Y = 2J_Y, no interior region, all vertices of degree 3, all non-shell regions of Y flat
((1,4) on v). A region of Y meeting v twice would cut off a pocket needing ≥ 3 shells (Lean `pocket_needs_three_shells`). The dual
structure of Y is then a forest of planar binary trees hanging from w; a cherry (two leaves on one node) encloses a 2-shell,
impossible when 2P₂ < n (Lean `BT.cherry_of_internal`), and the forest/segment count gives J = c + 1, t = J + ι with ι = 0 (Lean
`strip_counting`, `strip_one_layer`). So Y is a **staggered strip**: regions r_s = π_s g_s δ_s⁻¹ g_{s−1}⁻¹ ∈ R (s = 1 … t, t ≥ 2,
g₀ = g_t empty, g_s nonempty pieces), each π_s straddling exactly one junction with both of its parts pieces, the two end regions
3-shells, the middle regions (1,4) (Lean `strip_region_types`), \|δ_s\| ≤ n/2, and v = w[π → δ₁ ⋯ δ_t]. The double cap of Round 44 is
t = 2. Every staggered strip, of every length t, is curvature-neutral (+1 +1 for the end shells, −1 −1 for the two end columns,
which become (2,3), 0 for everything else; Lean `strip_balance`): curvature alone gives no bound on t.

### 1.5 The annular component: layers (proof sketch)

If no region of N reaches v, P is one annular component between w and v. Its regions meeting w: each straddles at most one junction
(covering lemma), a column covered by a_C regions has \|c_C\| ≤ a_C·m, and Σ_C (a_C − 2) = #fan shells ≤ σ. An interior region of P
between the two layers would have ≤ 2 lower segments (covering lemma) and hence ≥ 5 upper ones, forcing ≥ 3 shells (Lean
`lens_needs_three_shells`). So with σ ≤ 2, P is one **layer**: one annular row of straddlers and at most two fan shells. Brick walls
(Round 41) are the layers without fan shells, so DR₁'s Brick(u) ⊆ Layers(Cores(u)).

### 1.6 Bounds that make DR₂ finite, and the statement

With \|v\| ≤ L < 3(n − P₃) (Lean `strip_length_budget`): for a strip, the part U of w outside π satisfies
U + (t − 2)·max(1, n − P₄) ≤ L − 2(n − P₃) =: λ; untouched columns add up to ≤ λ, the two end columns are ≤ λ + m (≤ λ + 2m if the
strip wraps round), middle columns ≤ 2m, at most two columns exceed max(λ, 2m). For a layer: columns ≤ 4m, at most two exceed 2m,
Σ \|δ\| ≤ L. Arcs on u ≤ n/2, \|δ_s\| ≤ n/2. These are the bounds used by `experiments/round45_exact_dr2.py` (functions `cores`,
`strips`, `layers`, `DR2`).

**Theorem S (proof sketch).** Let W be C(7), not a proper power, 2P₂ < n; u strongly reduced; v Dehn-reduced, conjugate to u, with
\|v\| < 3(n − P₃), joined to u by a *non-singular* reduced annular diagram. Then v ∈ DR₂(u).

**Not covered (open):** (i) *singular* diagrams (u and v touching: bead chains with strips on beads; Round 41 handles the one-layer
case); (ii) 2P₂ ≥ n (2-shells exist; the 6 misses of §2.1 are there); (iii) u with a 3-site (shells on u); (iv) σ ≥ 3
(\|v\| ≥ 3(n − P₃)), where lenses, pockets and two disc components appear.

**Certification rule (conditional).** For a closure line (W, s) at cap L with W as above, ⌊L/(n − P₃)⌋ ≤ 2 and u = Dehn reduction of
s strongly reduced: if DR₂(u) ∩ {\|·\| ≤ L} = {u}, then (Theorem S, plus the singular case) u is the only Dehn-reduced partner of
length ≤ L, and Theorem DR (a) (Round 41; it does not use P3) with Dehn descent s → u inside cap \|s\| makes the cap-L component of s
contain every partner of length ≤ L (as Proposition E0). Lines with more words in DR₂ need `open42 --mincap` joins.

## 2. Computations for C(7) ∖ P3

### 2.1 Round 44's pairs (computed)

`python3 experiments/round45_exact_dr2.py pairs results/round44_exact_twolayer.txt` (101 s; output `results/round45_exact_pairs.txt`):
CAPCLOSED with 2P₂ < n 18/18 in DR₂ (all `strip2`, none in DR₁); CAPCLOSED with 2P₂ ≥ n 17/17; TWOLAYER (all 2P₂ ≥ n) 59/65. The 6
misses (outside Theorem S): W = xxxxxxxxxxxyyyXYXXYYYYYYY (u = YYxxxxxxxxxx and Yxxxxxxxxxx), W = xxxxxxxxxxxyyyyXYYYXYXYYYYY
(u = XXXXXXXXXXy, XXXXXXXXXXyy), W = xxxxxyxxxxyxxxxyXyxYxYXyyxY (u = YxyXyXYxxxxxyxxxxyX, not strongly reduced), W =
xxxxxxxxxxyXXyyXYYXYXXXyy (u = XYXXXyy). They need 2-shells (straddling ≤ 1 junction, Round 44 Proposition B (b)); Round 44's
two-layer construction for them is not a reduced ladder on u (it involves cancellation in u).

### 2.2 Ball validation (computed)

`experiments/round45_exact_runs.sh validate` / `dccheck`; output `results/round45_exact_validate.txt`. Each line: u = Dehn
reduction of a closure word, LM = max(\|u\|, 3(n − P₃) − 1) (the whole σ ≤ 2 range of Theorem S), ball of cap min(60, LM + 2m + 2)
(`open42 --ballwords`, budget 400,000), then `compare`: Dehn-reduced ball words of length ≤ LM against DR₂(u) ∩ {≤ LM}.

- *Random lines* (40 each from V22 bwl 24, F₃ bwl 21, E562 bwl 32, V20b bwl 25, V20b bwl 27, all with 2P₂ < n; all 200 Dehn
  reductions strongly reduced): on every line both sets are {u}; ball-only 0, enumeration-only 0; 59 balls stopped at the budget
  (incomplete). A weak test — random lines have no non-trivial partner.
- *Double-cap classes* (the 17 distinct (W, u) of Round 44's CAPCLOSED pairs with 2P₂ < n; caps 44–50, all balls complete):
  15 finished within 100 s, 2 timed out (W = xxxxxxxxxxyxxyxyyXXyXXXXY, n 25, m 9: with m > n/3 the column caps are n − 1 and the
  core enumeration is large). On all 15: ball-only 0, enumeration-only 0, i.e. **DR₂(u) is exactly the set of Dehn-reduced partners
  of length < 3(n − P₃) in the cap-(LM + 2m + 2) ball**; 8 of them have partners outside DR₁ (all `strip2`), \|DR₂\| = 3 on 7
  lines, 2 on 1, 1 on 7.
- The Round 44 pairs of §2.1 were run with an intermediate column cap (n/2 + m). Of their 18 CAPCLOSED 2P₂ < n partners, 8 have
  \|v\| ≤ LM and lie in a finished line above (so they are re-confirmed by the current enumeration and by the ball), 7 are longer than
  3(n − P₃) − 1 (outside Theorem S's range, found by DR₂ all the same), 3 belong to the timed-out class.

### 2.3 Certificates (conditional)

`experiments/round45_exact_runs.sh certify` (and `e34` for E562 bwl 34); here 3,000 random closure lines per closure
(`random.Random(45)`), distinct pairs, `DR2SING=0` (non-singular cores), `TLIM=8` seconds per (W, u); 36–180 s per closure. Output `results/round45_exact_certify.txt`
(all CERT2 lines and the `--mincap` lines).

| closure (L) | C(7) ∖ P3 pairs, 2P₂ < n | σ_max ≥ 3 (outside) | u with a 3-site | time-out | EXACT1 | MULTI (joined ≤ L) |
|---|---|---|---|---|---|---|
| V22 bwl 24 (28) | 1,415 | 349 | 0 | 4 | 1,061 | 1 (1) |
| F₃ bwl 21 (26) | 1,086 | 188 | 4 | 1 | 889 | 4 (4) |
| E562 bwl 32 (32) | 750 | 27 | 0 | 1 | 721 | 1 (1) |
| E562 bwl 34 (34) | 610 | 37 | 0 | 0 | 567 | 6 (6) |
| V20b bwl 25 (26) | 1,183 | 51 | 0 | 1 | 1,131 | 0 |
| V20b bwl 26 (26) | 1,128 | 62 | 0 | 3 | 1,062 | 1 (1) |
| V20b bwl 27 (27) | 954 | 74 | 0 | 1 | 878 | 1 (1) |
| total | 7,126 | 788 | 4 | 11 | 6,309 | 14 (14) |

EXACT1: DR₂(u) ∩ {≤ L} = {u}. MULTI: DR₂(u) ∩ {≤ L} has one more word, in all 14 cases a DR₁ (ladder/bead) partner; `open42
--mincap` joins it to u at caps 28 (L 32, excess 1), 9, 13, 17, 9 (L 26), 23 (L 27; \|u\| = \|v\| = 16, excess 7) and 21 (L 28);
E562 bwl 34: 16, 16, 16, 16, 14, 16; V20b bwl 26: 13; all ≤ L, the last seven with excess 0. So
**6,323 of the 6,338 sampled pairs in the Theorem S range (99.8 %) are certified exact at L, conditionally** on Theorem S (§1.4–1.5
are sketches), on the singular case and on empty rungs (§1.3 (c)); 11 time-outs and 4 pairs whose Dehn reduction has a 3-site remain.
No sampled pair has a strip or layer partner of length ≤ L: the double caps of Round 44 are rare, as Round 44 found.

*Empty rungs and beads (`DR2SING=1`).* The same samples rerun with singular cores (empty sides and copy segments, §1.3 (c)),
400 s per closure (F₃ bwl 21 and E562 bwl 32 reached the limit after 267 and 113 pairs, V20b bwl 27 was stopped after 7 pairs; step
`certsing`): of the 333 EXACT1 pairs reached, 284 stay EXACT1 and 49 time
out (8 s); none becomes MULTI; the 52 SKIP-SIGMA and 2 U3SITE pairs reached are unchanged. So no partner from an empty-rung core or
a one-layer bead with a strip appeared (part 2 of `results/round45_exact_certify.txt`).

*E562 bwl 34 and V20b bwl 26* (parts 3 and 4 of the results file). E562 bwl 34 (L 34; lines rebuilt from Round 44's signature,
md5 of the line list be31fae6…, 543,586 lines, 84 s): 610 pairs, 37 with σ_max ≥ 3, **all 573 others certified** (567 EXACT1,
6 MULTI joined at caps 14–16), no time-out, no 3-site. V20b bwl 26 (L 26, 99 s): 1,128 pairs, 62 with σ_max ≥ 3, 1,062 EXACT1,
1 MULTI (joined at cap 13), 3 time-outs. Together with the table: every closure named in Question 2 has a conditionally certified
sample.

*Complete closures* (step `full`; output `results/round45_exact_full.txt`, every CERT2 and MINCAP line). Every line of Round 44's
V22 bwl 24 (L 28, 12,002 lines, 526 s) and F₃ bwl 21 (L 26, 81,020 lines, 624 s):

| closure (L) | C(7) ∖ P3 pairs, 2P₂ < n | σ_max ≥ 3 | in range | 3-site | time-out | EXACT1 | MULTI (joined ≤ L) | certified lines / lines in range |
|---|---|---|---|---|---|---|---|---|
| V22 bwl 24 (28) | 5,633 | 1,296 | 4,337 | 3 | 13 | 4,319 | 2 (2; caps 21, 21) | 4,334 / 4,363 |
| F₃ bwl 21 (26) | 29,485 | 4,781 | 24,704 | 79 | 4 | 24,417 | 204 (204; caps 9–25) | 24,797 / 24,885 |

The pairs in range agree with the census (§2.4: 4,337 and 24,704). So, **conditionally on Theorem S, the singular case and empty
rungs, 99.3 % (V22) and 99.6 % (F₃) of the Theorem S lines of these two closures are exact at L**; what remains there is 16 + 83
pairs (time-outs and Dehn reductions with a 3-site), the σ_max ≥ 3 lines and the 2P₂ ≥ n lines. As in the samples, every MULTI
partner is a DR₁ (ladder/bead) partner; no strip or layer partner of length ≤ L occurs in either closure (among the finished pairs). Independent check of
the enumeration: the ball comparisons of §2.2 (40 of the 200 random lines are F₃ lines, 40 V22 lines).

### 2.4 σ census (computed)

`python3 experiments/round45_exact_census.py PK LINES L` (pk/lines files of Round 44 Q2): C(7) ∖ P3 lines by σ_max = ⌊L/(n − P₃)⌋
(lt2 = 2P₂ < n and σ_max ≤ 2: Theorem S range; ge = 2P₂ ≥ n):

| closure (L) | ge | lt2 | lt3 | lt4 |
|---|---|---|---|---|
| V22 bwl 24 (28) | 128 | 4,363 | 1,186 | 131 |
| F₃ bwl 21 (26) | 288 | 24,885 | 4,900 | 105 |
| E562 bwl 32 (32) | 514 | 26,148 | 970 | 58 |
| V20b bwl 25 (26) | 881 | 77,597 | 3,185 | 180 |
| V20b bwl 26 (26) | 1,708 | 138,403 | 7,324 | 456 |
| V20b bwl 27 (27) | 5,673 | 453,552 | 35,252 | 572 |
| E562 bwl 34 (34) | 2,114 | 105,813 | 5,705 | 221 |

(V20b bwl 27 pairs: ge 4,368, lt2 385,083, lt3 17,600, lt4 40. E562 bwl 34: lines and piece data built here from Round 44's
signature, `experiments/round45_exact_runs.sh e34`; pairs ge 1,337, lt2 93,183, lt3 2,488, lt4 55.) So Theorem S, once complete, addresses 75 % (V22), 82 % (F₃) and
92–95 % (E562 bwl 32 and 34, V20b) of the C(7) ∖ P3 lines (minus the lines whose Dehn reduction has a 3-site, counted in §2.3).

## 3. The non-C(7) lines of V20b bwl 27 L 27

### 3.1 What certifies them (answer to Question 3)

- *Proof (E0-type):* **none.** Proposition E0 needs the complete set of Dehn-reduced partners; for C(6) and below there is no area
  bound and no enumeration (Round 44 §2.2). Neither Theorem S nor DR₁ applies (both need C(7)).
- *Large balls (computed, bounded):* `open42 --ballwords` at cap max(27, \|s\|) (budget 100,000) and cap + 4 (budget 300,000), LM 27,
  on the 115,353 distinct pairs with cap + 4 ≤ 60 (306 pairs with longer start words not scanned); 5 + 28 min.

| class | pairs / lines | same at cap + 4 | NOT exact | inconclusive (small ball at budget) | a ball at budget | Dehn-reduced partners ≤ 27 in the big ball: 1 / 2 / ≥ 3 / 0 |
|---|---|---|---|---|---|---|
| C(6) | 91,789 / 144,023 | 91,686 / 143,909 | 37 / 48 | 0 | 66 | 91,183 / 475 / 56 / 75 |
| C(5) | 20,570 / 43,367 | 20,314 / 41,847 | 62 / 1,326 | 9 | 194 | 19,586 / 632 / 118 / 234 |
| C(4) | 2,870 / 10,721 | 2,749 / 10,527 | 21 / 94 | 3 | 101 | 2,407 / 140 / 73 / 250 |
| C(3) | 121 / 550 | 109 / 469 | 12 / 81 | 0 | 0 | 35 / 1 / 85 / 0 |
| C(2) | 3 / 3 | 2 / 2 | 1 / 1 | 0 | 0 | 0 / 2 / 1 / 0 |

"Same" is evidence, not a certificate (a larger cap could still add partners). 113,211 pairs have a single Dehn-reduced partner
≤ 27 in the big ball; E0 would certify them if that list were provably complete.

### 3.2 First failures (computed; full list in `results/round45_exact_nonc7.txt`)

Smallest n among the 133 definite failures (component at cap C misses a partner ≤ 27 found at cap C + 4; the small ball was complete):

- C(3), n 15: W = xxxxxxxxxyyxxyy, s = xxxyxxxyxxxyxxxyxxxyxxYXyyxxyyxY (\|s\| 32): cap 32 has no word ≤ 27; cap 36 has
  xxxyxxxyxxxyxxxyxxxyxxyxxy (26 letters).
- C(5), n 15: W = xxxxxxyXXXXYxyy, s = xyxyxyxyxY (**1,116 closure lines**): cap 27 has 553 words ≤ 27, cap 31 one more,
  xyyxYxyyxYxyyxYxyyXYYXyXY (25 letters).
- C(5), n 17: W = xxxxxxxxyxYxxxxyy, s = xxxxxxxyXYXyXYYXXXXyxxxxxxy: extra xxxxxxxyXYYXXXXyxxxxxxyXYXy.
- C(5), n 19: W = xxxxxxyXXXXXYYxyxyy, s = xyxyxyxyxY (136 lines): extra xxyxxyxxyxyyXYYXYXyyXYYxy.
- C(3), n 21: W = xxyXXyyXXyyXXyyXYxxYY, s = xYxYxYxYxYYY (69 lines); C(4), n 21: W = xxxyXYYXXYYXXYYXXYxyy, s = xyxyxyxyxyyy
  (65 lines).

The torus class xxxxxxxxxxxyy (x¹¹y², C(4)) also fails at cap + 4; torus classes are exact by Lemma E (enumerated by
`--exacttorus`), so it is not re-explored.

### 3.3 Re-exploration at cap + 4 and the family test (computed)

`--capcls` (Round 43) resumed Round 43's end checkpoint of the V20b bwl 27 L 27 BFS (`ck2.bin`, end of segment 2, read only; Round
43's segment-3 extension of two P3 classes is not included) with the 112 non-torus failing
classes at their cap + 4 (94 at 31, 11 at 32, 2 at 33, 3 at 34, 2 at 36): 140 s, exit 0. All 112 classes found; 2,915 components
re-explored; 250 new words ≤ 27 joined their components; 734,807 words met in other components (component merges); 3,159 new nodes
(2,915 extracap); classes 1,327,794 → 1,327,982; components 1,575,223; T(2,P) end states 1,561,801, **reflection outside D 0**,
T(m,n) end states 0, frame coincidences outside D 0, torus-key coincidences outside D 0, distinct T(2,·) end states 1,318,360
(unchanged), HUBESC 0 (HUBOPEN 3: Round 42's node 1528, Lemma H), no COINCIDENCE / ESCAPE / HUBSEP line. Phase 2 (`open42
--famfromsig`, family test cap 31, 92 s): **FAMESC 0**, FAMOPEN 2,481; compared with Round 43's 2,432 FAM lines: 49 new, 0 gone. The
49 new cases (`round37_exact_sep.py cases/reuse`: none reusable) were separated by `sepbatch` in 12 s; certificate
`certificates/round45_exact_v20b27cap_sep.txt` (49 MAT lines), checked by `round36_coord_sepcheck.py` (49 MAT OK, ALL OK) and
`round42_exact_sepcheck2.py` (49 OK, GL invariants). Groups named as in the checker: K = G is GL(2,p), K = S is SL(2,p), K = P is
SL(2,p) modulo ±I. Signature md5 24ec39caf963ab392169b8fb3c2ac4fc, class dump bd139cf4774b638d1f4052fc89945035 (scratch, not
committed: 522 MB).

So the extended closure has no elimination candidate. It is still not certified exact: the 113 classes are exact at L only if their
components contain all partners ≤ 27, which cap + 4 does not prove.

## 4. Answers to the decisive questions

1. **DR₂ for C(7) ∖ P3, 2P₂ < n:** the attachments beyond DR₁ with at most two shells are exactly staggered strips (k-column caps:
   t regions over t + 1 columns, double caps t = 2, three-region caps t = 3, …) and layers; there are no lenses, pockets or second
   components below three shells. Completeness: proof sketch (Theorem S) for non-singular diagrams and \|v\| < 3(n − P₃); the
   enumeration is finite with explicit caps (§1.6); Lean has the counting core. Validated on all 18 known 2P₂ < n partners and on
   200 random lines and on the 15 double-cap (W, u) that finished (no ball-only word; 2 time-outs). Open: singular diagrams, σ ≥ 3 (the next layer: two strips, a strip with a fan, lenses).
2. **2P₂ ≥ n:** not solved; DR₂ (with 2-shell-free strips) contains 76 of Round 44's 82 known partners, 6 need 2-shells.
   Certification of C(7) ∖ P3 lines with 2P₂ < n: conditional certificates for 6,323 of 6,338 sampled σ ≤ 2 pairs (99.8 %, all
   seven closures of the question, §2.3), and complete runs of V22 bwl 24 (4,321 of 4,337 pairs) and F₃ bwl 21 (24,621 of 24,704
   pairs); the large closures (V20b, E562) need the faster enumeration (lead 2). Lines with 2P₂ ≥ n (1–2 % of the C(7) ∖ P3 lines) and
   σ_max ≥ 3 are not certified.
3. **Non-C(7):** no proof; balls: 114,860 of 115,353 pairs unchanged at cap + 4, 133 pairs (1,550 lines) not exact, first failures
   in §3.2; re-exploring them adds no event, no end state outside D, no FAMESC.

## 5. Lean

`lean/ACResearch/Round45/ExactStrip.lean` (`nice -n 5 lake env lean ACResearch/Round45/ExactStrip.lean`: no errors, no `sorry`, no
`native_decide`). `#print axioms`: `segments_ge_two_mul`, `two_shells_of_gauss_bonnet`, `equality_of_two_shells`, `nonshell_flat`,
`BT.leaves_eq`, `BT.cherry_of_internal`, `strip_counting`, `strip_one_layer`, `strip_region_types`, `lens_needs_three_shells`,
`pocket_needs_three_shells`, `sigma_le_two`, `defect_budget`, `defect_each_le`, `strip_length_budget`: [propext, Classical.choice,
Quot.sound]; `strip_balance`: [propext, Quot.sound]. These are the arithmetic and tree-counting steps; the diagram facts (Euler's
formula, which cells exist, covering lemma) are on paper.

## 6. Files and reproduction

- `experiments/round45_exact_dr2.py` — DR₂ enumeration (`cores`, `strips`, `layers`, `DR2`) and modes `info`, `pairs`, `lines`,
  `compare`, `certify`, `nccmp` (docstring). Environment: `TLIM` (seconds per (W, u)), `DR2SING=1` (cores with empty rungs and copy
  segments).
- `experiments/round45_exact_runs.sh` — every run of this report (steps `build`, `pairs`, `census`, `validate`, `dccheck`,
  `certify`, `certsing`, `mincap`, `e34`, `full`, `nonc7`, `capcls`, `p2`, `sep`, `lean`); run from a scratch directory (`WD=…`).
- `experiments/round45_exact_census.py`, `experiments/round45_exact_nonc7.py` — σ census; non-C(7) extraction.
- `results/round45_exact_pairs.txt` (§2.1), `results/round45_exact_validate.txt` (§2.2), `results/round45_exact_certify.txt`
  (§2.3: samples, singular reruns, E562 bwl 34, V20b bwl 26), `results/round45_exact_full.txt` (§2.3: complete V22 bwl 24 and
  F₃ bwl 21, 3.1 MB), `results/round45_exact_census.txt` (§2.4), `results/round45_exact_nonc7.txt` (§3.1–3.2: summary, all 133 NONEXACT and
  12 INCONCL lines, 200 MULTIDR lines), `results/round45_exact_capcls.txt` (§3.3: class list, segment and phase-2 summaries, the
  89 re-explorations with new words, the 49 new FAM lines).
- `certificates/round45_exact_v20b27cap_sep.txt` — 49 MAT lines (check: `python3 experiments/round36_coord_sepcheck.py FILE`,
  `python3 experiments/round42_exact_sepcheck2.py FILE`).
- `lean/ACResearch/Round45/ExactStrip.lean`.

Not committed (scratch, regenerable by the runs script): ball files (31.6 MB and 22.3 MB, md5 49220a6b…, 7349adb7…), the extended
signature (522 MB) and class dump (45 MB).

## 7. Leads for Round 46

1. **Write Theorem S out and close the singular case.** The defect budget (§1.2, proved) leaves very little room: write the core
   lemma (§1.3, including the empty-rung count), the bookkeeping of (★) and the layer case (§1.5) in full, and apply the same budget
   to beads (each bead of a singular diagram is a disc between u and v, Euler characteristic 1, two corner terms). Then the
   conditional certificates of §2.3 become proved, and Proposition E0 applies to every C(7) ∖ P3 line with 2P₂ < n and σ ≤ 2 whose
   DR₂ is {u}. An independent check of the written proof is needed.
2. **Fast DR₂ and σ = 3.** Port `cores`/`strips`/`layers` to C++ with the length budget inside the core search (columns are ≤ 2m
   except ≤ 2, the uncovered part is ≤ L − 2(n − P₃)); the Python version times out when m > n/3 (it did finish V22 bwl 24 and F₃ bwl 21 in 9 and 10 minutes). Then certify all 453,552 σ ≤ 2
   lines of V20b bwl 27 (MULTI lines through `open42 --mincap`), and classify σ = 3 (defect budget 3: two strips, a strip with a fan
   shell, lenses), which covers most of the remaining C(7) ∖ P3 lines (35,252 lt3 lines of bwl 27). For 2P₂ ≥ n, allow 2-shell
   strip ends (the 6 misses of §2.1).
3. **Non-C(7): iterate the cap extension and look for a C(6) budget.** Re-explore the 113 failing classes at cap + 8, + 12 (and the
   MULTIDR classes) until no new word ≤ 27 appears, re-running phase 2 and the separation each time (this round: no event at cap + 4).
   For C(6) the defect budget fails (flat interior regions), so an E0-type argument needs extra structure (T(4)-type conditions, or
   a linear conjugacy-length bound) — the first classes to try are the C(5)/C(6) failures W = xxxxxxyXXXXYxyy and
   W = xxxxxxyXXXXXYYxyxyy (s = xyxyxyxyxY, 1,252 closure lines together).
