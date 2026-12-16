# Round 54 — track `exact`: a second reading of Lemma T and Lemma NF₄ (no gap; three clarifications; an independent brute-force check), more σ_max = 4 lines certified, E562 bwl 34 continued, and a rigorous tiling filter for U3SITE pairs with one u-shell

**No disproof is claimed.** Everything below is about *exactness* of closure lines (whether every Dehn-reduced partner v of u with
|v| ≤ L lies in u's closure component). A certified pair removes a possible escape route; it never eliminates a candidate. No
Dehn-reduced partner outside u's closure component was found.

Notation as in Rounds 47–53 (R52 §0, R53 §0): W C(7) with P₆ < n, not P3, 2P₂ < n (P_k = longest product of k pieces); u strongly
reduced (no 3-site) except on U3SITE pairs; v a Dehn-reduced partner, |v| ≤ L; M a reduced annular diagram (outer label v, inner
label u) with σ v-shells; κ(D) = 6 − i(D) − 2e(D), κ(x) = 6 − 2d(x), boundary runs counted as single edges, Σκ = 6χ. Tiles,
junctions, explicit choices X, the doubled cost c(X), the doubled budget b = 2σ and r = b − c(X) are those of R49 Theorem G and
R50–R53.

| # | Result | Label |
|---|---|---|
| 1 | **Second reading of Lemma T and Lemma NF₄ (R53 §1)** (§1): no gap found; three points to state explicitly — (N1) "outside its run" includes a second passage of a v-tile through an end vertex of its run (covered verbatim by the v-pinch proof of NP₄ (i)); (N2) extra far-side edges at the ends of π; (N3) every vertex of ∂Z with an edge into Z is a leaf of G — and two details of Lemma T (why M ∖ γ is an annulus and a disc: H₁ argument; γ simple also when X = Y) | **proved** (reading) |
| 2 | **Independent brute-force check of the fold pocket** (§1.3, not using the forest count): all plane forests and one-bounded-face graphs in the pocket, k = 2, 3, 4, m ≤ 12 runs, every switch position: **1,522,393 configurations, Euler identity Σκ = k verified on every one, 0 admissible**; positive controls (five shells allowed / i = 2 allowed) do produce admissible configurations | **computed** + Lean (`pocket_forest_count`, `pocket_components_of_faces`, `interior_on_pi_impossible`) |
| 3 | **σ_max = 4 certification continued** (§2): T₃ on V22's remaining 141,241 candidates, T₃ on 168,098 E562 bwl 32 candidates, Lemma 1L′ on 1,256 T₃-tileable words (1,244 DEAD, 12 TIMEOUT, no OPEN). **CERT-S4MAX now: V22 bwl 24 90 pairs / 93 lines (R53: 69 / 72), V20b bwl 26 22 / 362 (21 / 357), V20b bwl 25 22 / 119 (21 / 118), E562 bwl 32 7 / 48 (new, incl. a 33-line pair): 30 new pair records / 75 lines; cumulative 622 lines**; certificate with 192,650 verdict lines | **computed** + second implementation (R49 `tile cand`) on three new pairs, exact agreement |
| 4 | **V20b bwl 27's 140-line pair is blocked by theory, not compute** (§2.5): at \|v\| = 27 Theorem G is not applicable (2 g_max = n = 18) and weak C3 at λ₃ = 9 exceeds 2·10⁷ steps; F₃ bwl 21 and E562 bwl 34 at σ_max = 4 too large for this round | **computed** + Lean `hang_v20b_b27` |
| 5 | **E562 bwl 34 (σ_max = 3)** (§3): Lemma 1L′ on 294 of the 2,989 T₃-tileable words without a verdict (273 DEAD, 21 TIMEOUT, no OPEN): **199 more pairs / 568 more lines exact; E562 bwl 34 now 1,972 of 2,488 pairs, 4,385 of 5,705 lines** (R53: 1,773 / 3,817) | **computed** |
| 6 | **U3SITE** (§4): τ_max = 1 on all 70 V20b bwl 27 U3SITE pairs (independent check); **T₃^U (budget 2σ + 2, the three 3-piece conditions relaxed at the 3-site occurrences of u) is a rigorous σ = 3 filter for τ ≤ 1** (Theorem G, Lemma NP/NP₄, Lemma T with u-shells); run on 37,113 of the 58,300 weak C3 candidates: 35,234 DROP, 1,879 KEEP; **3 pairs (3 lines) have σ = 3 closed** (first U3SITE pairs with σ = 3 closed), 52 have T₃^U-tileable words; σ ≤ 2 with one u-shell remains open | **proved** (reading; arithmetic in Lean) + **computed** |
| 7 | Lean: `Round54/ExactU3.lean`, 10 theorems (pocket arithmetic, u-shell budget and corners, engine cost ranges, the HANG condition), standard axioms only | **Lean** |

No Dehn-reduced partner outside u's closure component was found; no OPEN verdict (Lemma 1L′ never failed to kill a word it
finished).

## 1. Second reading of Lemma T and Lemma NF₄ (proofs first)

I read R53 §1.1–1.3 line by line against R52 §1.2–1.3 (pocket identity, forest count, Lemma NF), R52 §3.1 (Lemma NP₄), R51 §2
(Lemma 1L′, (F)) and R49 §1 (Theorem G, Lemma NP), without using R53's or R52's programs.

### 1.1 Lemma T

**Verdict: correct.** The statement and both parts of the proof hold as written; I add the two points the proof leaves to the
reader.

* *Why M ∖ γ is an annulus and a disc* (R53 asserts it). Let v₁, v₂ be the two arcs of v between the ends of γ (oriented so that
  v = v₁v₂). The closed curves c₁ = v₁γ⁻¹ and c₂ = γv₂ are simple and [c₁] + [c₂] = [v] = ±1 in H₁(M) = ℤ, while a simple closed
  curve in an annulus has class 0 or ±1. So exactly one of them, say c₂, is inessential and bounds a disc; M ∖ γ has two
  components, the open disc Δ inside c₂ (it meets ∂M only in the open arc v₂) and A ⊇ u. The conclusion cl(Δ) ∩ u = ∅ only
  needs: u is connected and disjoint from γ, so u lies in one component; Δ ∩ ∂M ⊂ v, so that component is A; and cl(Δ) ⊂ Δ ∪ γ ∪ v₂.
  This is case (a), M non-singular (a topological annulus, so v is a simple closed curve). If M is singular, X, Y and γ lie in one
  bead B (a disc) and case (b) applies: the same argument in B, where the interval I between the two ends on β_B contains no
  corner, so the side cut off over I meets ∂B only in I ⊂ v.
* *γ can be taken simple, and π ⊂ cl(Δ) whatever ∂X looks like.* For X ≠ Y take γ = γ_X ∪ γ_Y with γ_X ⊂ int X from a point of
  X's run to an interior point e of ε and γ_Y ⊂ int Y from e to a point of Y's run (int X, int Y are disjoint open discs). For
  X = Y (the essential case of Lemma NF (ii)) the two sides of ε are two disjoint segments of the boundary circle of the open
  disc int X, and the two chords from two points of X's run to the two sides of e are not interleaved on that circle, so they can
  be chosen disjoint and γ is simple. The path π is the image of the Δ-side boundary arc of the half-discs of int X and int Y cut
  off by γ; its closure lies in cl(Δ). So a vertex of u on ∂X (∂X need not be embedded) can only lie on the other boundary arc,
  and π avoids u for whatever path π is. This is exactly what R52's step (2) needed, at every σ.

So R52's open σ = 4 configuration (π through a vertex w ∈ u of degree 4) does not occur: w would lie in A, not in the pocket.

### 1.2 Lemma NF₄

**Verdict: correct; no gap.** Every step of R53 §1.2 was checked; the arithmetic was redone independently (Lean `pocket_forest_count`,
`pocket_components_of_faces`, `interior_on_pi_impossible` below, which re-derive R52's `pocket_graph_vertices` /
`pocket_components` in a different formulation). Three points should be stated explicitly; none changes the proof.

* **(N1) "outside its run" includes a second passage through an end of the run.** The step "ends of ε" says that an end q ∈ v of
  ε with d(q) ≥ 4 puts X or Y into an angle between two interior edges at q, "outside its run". That region can also be the left
  or right tile at q (its run then *ends* at q and it passes through q a second time). The v-pinch proof of NP₄ (i) covers this
  verbatim: it only uses that P's boundary comes back to x ∈ v through an angle between two interior edges (the disc Z is cut off
  by P's boundary from the far end of its run to x; if that disc is essential the other side is the pocket, as in the proof).
  So (i) should be read as "no v-tile passes a second time through a vertex of v".
* **(N2) The ends b of π.** If X (or Y) passes through its own run end b again (extra far-side edges at b), R52's parenthetical
  count applies unchanged (each extra far-side edge lowers Σ_Z κ_M by 2 and raises the defect of b by 2); and d_Z(b) = 2 follows,
  since a further edge of Z at b puts a region of Z into an angle between two interior edges at b, which by (N1) has no v-run and
  does not meet u (Lemma T), so it is interior: defect ≥ 2 + 1 > D_Z.
* **(N3) The forest count needs that every vertex of ∂Z with an edge into Z is a leaf of G.** It is: spoke junctions and
  non-switch inner vertices of π have exactly one edge into Z, b_X, b_Y and z none. Hence cycles of G pass through inner vertices
  only, bounded faces of G are interior regions, and (with no interior region on π, shown by the count for k ≤ 3; n_I = 0 at k = 4)
  c(G) = k − 2. At k = 3, n_I = 1 the boundary of R_I is a simple 7-cycle (convention at inner vertices) and the third edge at each
  cycle vertex leaves R_I (R_I is one region), so seven pairwise disjoint subtrees hang off the cycle (b(G) = 1), as R53 says.

The convention on region boundaries (a region does not pass twice through an inner vertex) is used, as in R47–R53, at z, at the
inner vertices of π and on ∂R_I; Lemma T (§1.1) and (i) make all these vertices inner vertices of M. Everything else in R53 §1.2
(the degrees at r ≤ 2, the wild-junction cost ≥ 3 > D_Z, the cases k = 2; k = 3 with n_I = 0 (cherries) and n_I = 1 (five
shells > s_Z = 4); k = 4 (two trees, the separating region with one π-segment, cherries or the end gaps a + b + c = 4)) is correct as
written, and in each case the region found has a run on σ_Z, hence is a 1- or 2-site of v.

**Status after this round:** Lemma T and Lemma NF₄ have now been read by two people besides the author (R53's coordinator and this
reading); their planar steps are still on paper only.

### 1.3 Computation second: an independent brute-force check of the pocket (computed)

`experiments/round54_exact_nf4brute.py MMAX` does **not** use the forest count. For every k ∈ {2, 3, 4}, every number m ≤ MMAX of
runs on σ_Z and every position of the switch z, it enumerates every plane graph G inside the pocket with the boundary data of
Lemma NF₄ (m − 1 spokes and k − 2 π-ports as leaves, all inner vertices of degree 3): (F) all plane forests (every non-crossing
partition of the ports into blocks of size ≥ 2, every plane trivalent tree on each block) and (U) one bounded face of length
L = 7 … 6 + (4 − k) (a cycle with a plane trivalent tree or an edge hanging off each cycle vertex) together with any forest on
the other ports. For every configuration it traces all faces, counts r (σ_Z-runs) and i (interior edges of M: edges of G and
π-edges), **asserts the pocket identity Σ(6 − i − 2r) = k** (a check of the enumeration), and calls the configuration admissible
if no face has r ≥ 2 (NP₄ (i)), every face with r = 1 has i ≥ 3 (no 1- or 2-site), every face with r = 0 has i ≥ 7 (C(7)), and
at most 4 faces are shells. Lemma NF₄ (ii) says that nothing is admissible.

Result for MMAX = 12 (`results/round54_exact_nf4brute.txt`, 1 min): **1,522,393 configurations (k = 2: 30,466; k = 3: 240,474;
k = 4: 1,251,453), the identity holds for all, 0 admissible.** Positive controls (same program, one constraint loosened, MMAX = 9,
26,893 configurations each): allowing five shells (mode `shells5`) gives 9 admissible configurations — 6 at k = 3 (a 7-cycle with
five shells: R53's case n_I = 1) and 3 at k = 4 (an interior region on π with five shells, the case D_Z = s_Z − k ≥ 1); allowing a
face r = 1, i = 2 (mode `i2`) gives 3,545 (k = 2: 1, k = 3: 1,282, k = 4: 2,262). So the program does find admissible
configurations when they exist, and with the lemma's facts there are none. Not covered: two bounded faces at k = 2 (there
c(G) = 0 by the count). *computed*; R52's brute force (2,077,770 configurations) covered the k = 3 trees only.

## 2. σ_max = 4 certification continued

Pipeline and criteria exactly as in R53 §4 (`round53_exact_s4cert.py`, status CERT-S4MAX): σ ≤ 2 — DR₂^full(u; L) = {u}
(Theorem S′, R50 status EXACT1); σ = 3 — every weak C3 candidate (side-file engine of R53) is T₃-DROP (Theorem G, R49's engine)
or Lemma-1L′/S0-DEAD (R52's escape-free program, `round53_exact_nf4.py test FILE 3`); σ = 4 — R52's T₄ says S4-NONE, or every
T₄-kept word is NF4-DEAD. σ ≥ 5 does not occur (σ ≤ ⌊L/(n − P₃)⌋ = 4). Labels: as in R53 §4 (σ ≤ 2 Theorem S′ *proved* +
DR₂^full *computed*; σ = 3 weak C3 reduction *proved* (R48) + Theorem G *proved* (R49) + T₃ *computed* + Lemma 1L′ / level A
*proved* (R50–R53, second reading of NF₄ in §1) + *computed*; σ = 4 R52/R53).

### 2.1 V22 bwl 24 (W of length 18–24, L = 28, λ₃ = 7)

**T₃ on the 19 pairs R53 did not reach** (141,241 weak C3 candidates, one run of 14.5 min): **138,270 DROP, 2,971 KEEP**, no
HANG/LIMIT (KEEP per pair: 6, 6, 8, 15, 16, 26, 27, 33, 56, 63, 68, 74, 126 ×3, 185, 670 ×3). All 286,311 candidates of the 98
selected pairs now have a T₃ verdict. **Lemma 1L′ (σ = 3)** on the 3,236 T₃-kept words without a verdict (R53's 264 and the new
2,971, and R53's TIMEOUT word), pairs with fewest words first, one 30-minute box: **1,087 verdicts — 1,082 DEAD, 5 TIMEOUT
(60 s), no OPEN**; 2,149 words not reached (139 of one pair, 3 × 670 of the three pairs with W = xxxxxxyXYYYxyXXXXXXyy). All five
TIMEOUT words have u = xyyyyxY and |v| = 27 (R53's timeout word again among them). *computed*.

*Second implementation* (`round54_exact_runs.sh check`): R49's `tile cand` (its own weak C3 generator, then T₃) on two pairs
certified this round reproduces the candidate count and the T₃-kept set exactly: W = xxxxxxyxYxYXYYYXXXXXXy, u = xYxYYYYYY
1,847 / 35 (node count 2,075,766 = the certify3 step count) and W = xxxxxxxxyXXXXyXyyxYXY, u = xyxyxyxyxY 3,651 / 6 (all 41 kept
words Lemma-1L′ DEAD). As in R53 this checks the code, not R48's weak C3 reduction itself. *computed*.

| V22 bwl 24, σ_max = 4 (127 pairs / 131 lines) | R53 pairs / lines | **R54 pairs / lines** |
|---|---|---|
| **CERT-S4MAX** (σ ≤ 2 EXACT1; σ = 3 all weak C3 candidates T₃-DROP or Lemma-1L′-DEAD; σ = 4 S4-NONE) | 69 / 72 | **90 / 93** |
| open: a Lemma-1L′ TIMEOUT word (5 words) | — | 4 / 4 |
| open: T₃-tileable words not yet run (2,149 words) | 29 / 29 (19 of them not T₃-tested) | 4 / 4 |
| C3 SKIP-BUDGET (step budget of the weak C3 run) | 12 / 12 | 12 / 12 |
| NO-DR2 / U3SITE | 8 / 9, 9 / 9 | 8 / 9, 9 / 9 |

**21 new V22 pairs (21 lines) are certified exact at σ_max = 4**; per-pair lines in `results/round54_exact_s4.txt.gz`, records in
`certificates/round54_exact_s4max.txt.gz`. *computed*.

### 2.2 V20b bwl 25 and bwl 26 (L = 26, λ₃ = 8)

The 58 T₃-kept words of the one pair R53 did not finish (W = xxxxxxyXXXXXYXyyXY, u = xyxYYYY; 410 kept words in all) were run
(1 min): **58 of 58 DEAD**. So that pair is CERT-S4MAX too (8,824 weak C3 candidates: 8,414 T₃-DROP, 410 Lemma-1L′-DEAD; S4-NONE;
DR₂ EXACT1), with **5 lines in bwl 26 and 1 line in bwl 25**. **V20b bwl 26: 22 pairs / 362 lines CERT-S4MAX; V20b bwl 25: 22 pairs
/ 119 lines**, i.e. all 22 S4-NONE / DR₂-EXACT1 CAND3 pairs of these files. Not certified (unchanged): 6 U3SITE pairs (bwl 26:
54 lines, among them W = xxxxxxyXXXXXYYXyXY with 26 and xxxxxxyXXXXXYXyXYY with 24 lines; bwl 25: 38 lines) and 4 (bwl 26, 40 lines)
/ 3 (bwl 25, 23 lines) NO-DR2 pairs (R50's DR₂ step over its step budget; W = xxxxxyxxxxxYxyxYY with 22 and xxxxxxyxxxxxxYXyXYY
with 16 lines in bwl 26). *computed*.

### 2.3 E562 bwl 32 (L = 32, λ₃ = 8)

The σ_max = 4 file E562 bwl 32 has 13 pairs / 58 lines: 12 CAND3 pairs (57 lines; all S4-NONE and DR₂ EXACT1; 232,298 weak C3
candidates from R53's side-file run) and one SKIP-BUDGET pair (weak C3 over its step budget; its σ = 4 part closed in R53).
**T₃** on the 12 CAND3 pairs, fewest candidates first, one 30-minute box: **168,098 candidates tested, 167,924 DROP, 174 KEEP**
(10 pairs complete; 10,241 candidates of the 11th and all 53,959 of the 12th not reached). **Lemma 1L′ (σ = 3)** on the 174 kept
words, complete pairs first, fewest words first, one 15-minute box: **111 verdicts — 104 DEAD, 7 TIMEOUT (60 s; all seven in one
pair, |v| = 31–32), no OPEN**. *computed*.

| E562 bwl 32, σ_max = 4 (13 pairs / 58 lines) | pairs | lines |
|---|---|---|
| **CERT-S4MAX** (σ ≤ 2 EXACT1; σ = 3 all candidates T₃-DROP or Lemma-1L′-DEAD; σ = 4 S4-NONE) | **7** | **48** |
| open: Lemma-1L′ TIMEOUT words (7) | 1 | 1 |
| open: T₃-tileable words not yet run (2 and 45 words) | 2 | 2 |
| open: T₃ not complete (10,241 and 53,959 candidates) | 2 | 6 |
| C3 SKIP-BUDGET (σ = 4 closed) | 1 | 1 |

The certified pairs include **W = xxxxyxxxyXYXXXYXYYxyyyy, u = xyyyyxYYY (33 lines; 11,874 candidates, 7 T₃-kept, all DEAD)** and
W = xxxyxxxyXyyyxYYYXXYXy, u = xyyyyxYYY (10 lines). *Second implementation:* R49's `tile cand` on the 33-line pair reproduces
the candidate count and the kept set exactly (11,874 candidates, node count 8,232,924 = the certify3 step count, kept 7 = the
seven T₃-KEEP words). *computed*.

### 2.4 Total and certificate

**New this round: 30 pair records / 75 closure lines certified exact at σ_max = 4** (counted per file: V22 bwl 24 21 / 21, V20b
bwl 26 1 / 5, V20b bwl 25 1 / 1, E562 bwl 32 7 / 48; 29 distinct pairs). **Cumulative (R53 + R54): V22 bwl 24 90 / 93, V20b bwl 26
22 / 362, V20b bwl 25 22 / 119, E562 bwl 32 7 / 48 — 141 pair records, 119 distinct pairs, 622 closure lines.** *computed*.
Certificate `certificates/round54_exact_s4max.txt.gz` (R53's format; only the 30 new records): per record R52's T4R line, the
certify3 line with all weak C3 candidates, one verdict line per candidate — 192,650 verdict lines (190,781 T₃ DROP, 1,869 Lemma-1L′
NF-DEAD at σ = 3). A structural self-check (every candidate has exactly one DROP / NF-DEAD line, T4R = EXACT1 + S4-NONE,
DR2<=L = 1, line counts match) passes on all 30 records. All Lemma 1L′ runs of this section: 1,256 verdicts (V22 1,087, V20b 58,
E562 bwl 32 111), 1,244 DEAD, 12 TIMEOUT, 0 OPEN.

### 2.5 Why V20b bwl 27, F₃ bwl 21 and E562 bwl 34 at σ_max = 4 were not started (computed, small probes)

* **V20b bwl 27, the 140-line pair W = xxxxxxyxYYxyXXXXXy, u = xxyxxyxxyxYxy** (σ = 4 part closed in R53 §2.3; σ ≤ 2 EXACT1).
  Weak C3 at L = 27, λ₃ = 27 − 3·6 = 9 from the side file: stopped at the 2·10⁷ step budget after 45 s with 12,686,519 raw and
  2,019,129 φ-admissible candidates and the enumeration unfinished. And T₃ cannot test the words of length 27 of this pair at all:
  R49's engine returns HANG (`tile gen W 27 3`), because Theorem G needs 2 g_max < n and here g_max = |v| − σ(n − P₃) = 27 − 18 = 9,
  2 g_max = 18 = n (Lean `hang_v20b_b27`; for 18 ≤ |v| ≤ 26 the condition holds). So the σ = 3 part of this pair needs a
  different argument for |v| = 27 (Lemma 1L′ directly on the words of length 27, or a variant of Theorem G with 2 g_max ≤ n), not
  more computation. *computed* (`round54_exact_runs.sh probes`).
* **F₃ bwl 21** (σ_max = 4, closure lines at L = 26, n − P₃ = 6, λ₃ = 8; 44 of its pairs / 92 lines are S4-NONE or S4-closed with
  DR₂ EXACT1; side file = the DR₂-EXACT1 pairs of R52's T₄ tally plus R53's one MULTI entry): one pair (W = xxxyxYxyxxxYY,
  u = xxxxxxxxxxxYxxxxY, 8 lines) alone gives **17,598 weak C3 candidates** (complete, 10 s, 8.96·10⁶ steps; C3raw 4,023,702);
  if the other pairs are similar the file has several hundred thousand candidates, i.e. hours of T₃ — not this round.
* **E562 bwl 34 at σ_max = 4** (λ₃ = 10; 46 pairs / 196 lines S4-NONE or S4-closed with DR₂ EXACT1): not attempted (λ₃ = 10 is
  above E562 bwl 32's λ₃ = 8, whose weak C3 already gave 232,298 candidates for 13 pairs). The 11 σ = 4 TIMEOUT words of R53 §2.3
  belong to this part; closing them would not certify a line while the σ = 3 part is not run, so they were left.

## 3. E562 bwl 34 (σ_max = 3): the T₃-tileable words without a verdict

R53 left 2,989 T₃-tileable words of E562 bwl 34 (λ₃ = 4 and 7) without a verdict (2,988 not run and R53's one TIMEOUT word).
Queue: these words, pairs with fewest words first (146 pairs with one word, 157 with two, ...); Lemma 1L′ / S0 at σ = 3,
30 s per word, one 22-minute box (`round54_exact_runs.sh e562b34`): **294 verdicts — 273 DEAD, 21 TIMEOUT (one word in each of
21 pairs; R53's timeout word timed out again), no OPEN**; 220 pairs got a verdict for every queued word, **199 of them all DEAD**
(all at λ₃ = 4); 2,695 words not reached. Tally with R51's `round51_exact_pipetally.py` (NF-* read as OL-*, R51's MULTI flags), as
in R53:

| E562 bwl 34, σ_max = 3 | R53 exact pairs / lines | **R54 exact pairs / lines** | R54 open |
|---|---|---|---|
| λ₃ = 4 (963 pairs / 2,598 lines) | 287 / 817 (EXACT1 54 / 95, CERT-T3 223 / 712, CERT-A 10 / 10) | **486 / 1,385** (EXACT1 54 / 95, CERT-T3 223 / 712, CERT-A 177 / 488, CERT-1L 32 / 90) | 20 pairs with a TIMEOUT word (20 lines); 457 pairs / 1,193 lines with words not run |
| λ₃ = 7 (185 pairs / 443 lines) | 148 / 338 | 148 / 338 | 1 TIMEOUT pair (1 line); 36 pairs / 104 lines not run |
| λ₃ = 1 (1,340 pairs, R52) | 1,338 / 2,662 | 1,338 / 2,662 | 2 U3SITE |
| **total (2,488 pairs / 5,705 lines)** | 1,773 / 3,817 | **1,972 / 4,385** | |

**+199 pairs / +568 lines of E562 bwl 34 certified exact this round.** CERT-A = every T₃-tileable candidate killed at level A,
CERT-1L = some by Lemma 1L′ beyond level A (R51's categories). *computed* (labels of the parts as in §2: weak C3 + T₃ + Lemma 1L′;
σ ≤ 2 by Theorem S′). The per-pair lines and all new verdicts are in `results/round54_exact_e562b34.txt.gz`.

## 4. U3SITE pairs: a rigorous tiling filter with one u-shell, and what remains

Setting: V20b bwl 27 (σ_max = 3, L = 27, λ₃ = 3 or 6), the 70 U3SITE pairs of R53 §5 (116 lines; u Dehn-reduced with a 3-site).
R53 closed "σ ≤ 2 without a u-shell" (DR₂^full with the 3-site stop off = {u} on all 70). Left: (a) σ ≤ 2 with a u-shell,
(b) σ = 3.

### 4.1 The u-shell bound (computed, independent check)

A u-shell is a region with one run s on u and i = 3, so s is a 3-site occurrence of u (a cyclic subword of u^{±1} that is the
complement in a relator of a product of ≤ 3 pieces), and distinct u-shells have letter-disjoint runs. So τ ≤ the largest number
of pairwise letter-disjoint 3-site occurrences. `round54_exact_tau.py` lists all occurrences (every length, both orientations;
pieces from scratch, not R52's code) and computes that maximum by brute force: **τ_max = 1 on all 70 pairs** (each pair has 1–2
occurrences, 1 of them minimal; `results/round54_exact_u3.txt.gz`). Agrees with R52 §5. *computed*; Lean `tau_le_one` is the
trivial step.

### 4.2 Theorem G and Lemma NP with u-shells (proved; arithmetic in Lean)

Let M be a reduced annular diagram for (u, v) with σ v-shells and τ u-shells. The curvature identity of Theorem G (R49 §1) is
Σκ = 0 with κ = +1 exactly on the shells; with u-shells allowed it reads **(sum of all non-shell defects) = σ + τ**. Every bound of
Theorem G is "the doubled cost of an explicit choice is at most twice the defect available", so all of them hold with the doubled
budget **2σ + 2τ ≤ 2σ + 2** (Lean `u3_budget`), provided the structural lemmas the tiles rest on survive:

* **Lemma NP (i), (iii)** (no v-pinch, no second v-run): the pockets of these proofs are the discs cut off by an arc from v to v
  — by Lemma T (§1.1) their closures miss u, so they contain no u-shell, and the proofs are unchanged.
* **Lemma NP₄ (ii)** (corners in a bead): the bead identity becomes s(B) + τ(B) = 2 + Σ defects; the proof only needs
  s(B) + τ(B) ≤ 4 (Lean `u3_corner`: with i ≥ 1 interior edges in j ≥ 1 paths i + 2j ≤ s + τ ≤ 4 is what R52 used), and the disc
  cut off on the u side holds no v-shell, so its positive curvature is ≤ τ ≤ 1 < 2 + i (Lean `u3_corner_u_side`).
* **Regions with two u-runs**: such a region cuts off a disc on the u side with 6 = S + 4 − k, k ≥ 1, where S ≤ τ ≤ 1 is the
  positive curvature in it — impossible (Lean `u3_two_urun`). So as for strongly reduced u, every region meets u in at most one run.
* **The word-level uses of "no 3-site"** in Theorem G (b): the column condition "S₁ t S₂ is not a product of ≤ 3 pieces" and the
  corner conditions "t S (DL), S t (DR) are not ≤ 3 pieces" (otherwise the region's u-arc a′ is a 3-site of u). On a U3SITE pair
  these regions exist only if a′ is a 3-site occurrence, in particular a cyclic subword of u or u⁻¹. Relaxed condition, checked for
  every split the engine allows (a superset of the true ones): **pieces(complement of a′) ≥ 4 or a′ is a cyclic subword of
  u^{±1}**.
* **Weak C3** (the σ = 3 candidate generator) does not use u's reducedness (R52 §5 (a)): a v with a σ = 3 diagram contains three
  disjoint 3-site arcs whatever happens on the u side, and the candidates left out are those in DR₂^full(u), which lie in u's
  component. The engine's cost tables cover every doubled cost ≤ 8 (Lean `u3_engine_costs`; R52's T₄ already ran at budget 8).

So **T₃^U = R49's T₃ with budget 8 and the three relaxed conditions is a rigorous filter for σ = 3, τ ≤ 1** on these pairs (every v
with such a diagram is T₃^U-tileable). *proved* (by the reading above; planar steps on paper). Implementation:
`experiments/round54_exact_u3tile.py` patches `round49_exact_tile.cpp` (active only with `U3TILE=1`; without it the patched
engine gives byte-identical output to R49's engine on a 150-candidate test, and with it the kept set is a superset: 16 KEEP ⊇ 3).

### 4.3 T₃^U on the 70 U3SITE pairs of V20b bwl 27 (computed)

All 58,300 weak C3 candidates of the 70 pairs (R53's `--ignore-u3` certify3 lines; λ₃ = 3 or 6), pairs with fewest candidates
first, one 10-minute box (`round54_exact_runs.sh u3`): **37,113 candidates tested: 35,234 DROP, 1,879 KEEP** (no HANG/LIMIT);
55 pairs complete, one partial (1,099 of its 1,469 candidates tested, 46 KEEP), 14 not reached (21,187 candidates untested in
all). The keep rate (5 %) is well above T₃'s on the σ_max = 4 files (0.1–2 %); on the 150-candidate test pair T₃ keeps 3 and
T₃^U 16: the extra budget and the relaxed corners cost filtering power.

| V20b bwl 27 U3SITE pairs (70 pairs / 116 lines) | pairs | lines |
|---|---|---|
| **σ = 3 closed for τ ≤ 1: every weak C3 candidate T₃^U-DROP** | **3** | **3** |
| some candidate T₃^U-tileable (KEEP) | 52 | 94 |
| not completely tested (the partial pair, 5 lines, already has KEEP words) | 15 | 19 |

The three closed pairs (W = xxxxyxYxyyxyxYxyXYYXyXYxYYY, u = xxxxyxYxyyxYXyXYYXyXYY, 2 candidates; W = xxxyxyXyxYYYXyyyXXyxYYYxy and
W = xxxyxyxYYYxyXXyyyXYYYxyXy, u = xxxyxyxyxyxy, 16 and 20 candidates) are the **first U3SITE pairs with σ = 3 closed**; with R53's
σ ≤ 2 / τ = 0 result, all that is open for them is σ ≤ 2 with one u-shell (§4.4). The KEEP words cannot go to Lemma 1L′ yet: its
level-A rules and Lemma NF₄ were proved for strongly reduced u, and their u-shell versions have not been checked. *computed*
(the theory of §4.2 *proved*).

### 4.4 (a) σ ≤ 2 with one u-shell: open

Not settled this round. Observation (*proved*, but not yet usable): for σ = 0 the diagram read with u outside and v inside
satisfies (F1)–(F4) of R47 with the roles swapped (no v-shell means every region with one edge on v has i ≥ 4), so u ∈
DR₂^full(v; ·); turning this into a finite list of v from u needs the inverse of the DR₂ enumeration, which does not exist yet.
For σ = 1, 2 with τ = 1 the total positive curvature is ≤ 3 and the thin-diagram structure of Theorem S does not apply as it
stands.

## 5. Lean

`lean/ACResearch/Round54/ExactU3.lean` (namespace `ACResearch.Round54.ExactU3`; `export PATH=$HOME/.elan/bin:$PATH; cd lean; lake
env lean ACResearch/Round54/ExactU3.lean`, 5 s; no `sorry`, no `native_decide`; `#print axioms` for every theorem gives
`[propext, Classical.choice, Quot.sound]`). The arithmetic of §1 and §4; the planar statements are proved on paper only.

| theorem | content |
|---|---|
| `pocket_forest_count` | Euler + degree sum for the pocket: \|V(G)\| = 2(m + n_I − 1), \|V(G)\| − \|E(G)\| = k − 1 − h − n_I (re-derived) |
| `pocket_components_of_faces` | if the bounded faces of G are the n_I interior regions, G has k − 1 − h components |
| `interior_on_pi_impossible` | k ≤ 3: an interior region with an edge on π leaves c(G) ≤ 0 with \|V(G)\| > 0 |
| `u3_budget` | non-shell defect σ + τ, cost ≤ twice it, τ ≤ 1 ⇒ cost ≤ 2σ + 2 |
| `u3_two_urun` | 6 = S + 4 − k with S ≤ 1, k ≥ 1 is impossible (no region with two u-runs) |
| `u3_corner`, `u3_corner_u_side` | Lemma NP₄ (ii) with s(B) + τ(B) ≤ 4; the u-side disc cannot pay 2 + i with τ ≤ 1 |
| `u3_engine_costs` | R49's cost enumerations (DL/DR k ≤ 5, columns i₁ + i₂ ≤ 6, B k ≤ 6) cover every doubled cost ≤ 8 |
| `hang_v20b_b27` | n = 18, n − P₃ = 6: 27 − 18 = 9, ¬(2·9 < 18); 2(N − 18) < 18 for 18 ≤ N ≤ 26 |
| `tau_le_one` | τ ≤ max disjoint 3-site occurrences ≤ 1 ⇒ τ ≤ 1 |

## 6. Files and reproduction

Written this round (track `exact` only):
- `research/round-54-exact.md` (this report);
- `experiments/round54_exact_nf4brute.py` — brute-force check of the fold pocket of Lemma NF₄ (§1.3), with positive-control modes;
- `experiments/round54_exact_tau.py` — the u-shell bound τ (§4.1);
- `experiments/round54_exact_u3tile.py` — the U3SITE patch of R49's tile engine (T₃^U, §4.2);
- `experiments/round54_exact_runs.sh` — reproduction of every run (sections `build v22 check v20b e562b32 s4cert e562b34 u3 tau
  brute probes results lean`);
- `lean/ACResearch/Round54/ExactU3.lean` (§5);
- `results/round54_exact_s4.txt.gz` (§2: per-pair S4C verdicts of the four σ_max = 4 files, all T₃ verdicts of this round (V22,
  E562 bwl 32), all Lemma 1L′ verdicts of this round, the probes of §2.5), `results/round54_exact_e562b34.txt.gz` (§3: tallies
  and per-pair verdicts at λ₃ = 4 and 7, the new Lemma 1L′ verdicts), `results/round54_exact_u3.txt.gz` (§4: τ per pair, T₃^U
  per pair and all T₃^U verdicts), `results/round54_exact_nf4brute.txt` (§1.3: the brute-force runs and the positive controls);
- `certificates/round54_exact_s4max.txt.gz` — the pair records of the σ_max = 4 pairs certified this round that are not in
  R53's certificate, in R53's format (`## CERT-S4MAX W u L lines` header; R52's T4R line; the certify3 line with all weak C3
  candidates; one verdict line per candidate: T₃ DROP or the Lemma 1L′ line); checkable with the same checker as
  `certificates/round53_exact_s4max.txt.gz`.

**Compute note.** Heavy jobs ran as `nice -n 10` with `ulimit -v 3000000`, one at a time through a sequential queue, each in a
box of ≤ 30 minutes (T₃ V22 14.5 min; Lemma 1L′ V22 30 min; T₃ E562 bwl 32 30 min (box reached); T₃^U 10 min (box reached);
Lemma 1L′ E562 bwl 32 15 min; Lemma 1L′ E562 bwl 34 22 min; the three `tile cand` checks 45 s and 2 min; the 58 V20b words 1 min). Deviations: short probes ran while a queued job was running — the
two weak C3 probes of §2.5 (45 s and 10 s), the `tile gen` probe (< 1 s), the tile_u3 sanity runs (5 s), the brute force of §1.3
(1 min at `nice -n 15`) and its controls (seconds), the τ check (seconds), the s4cert/tally runs (seconds). The machine was shared
with other tracks (load 5–10 on 4 cores), so rates are wall-clock rates under load. Lean: two compiles, 5 s each. All my background
processes (the queue runner and its jobs) were stopped by PID before the final report.

## 7. Leads for Round 55

1. **V20b bwl 27's 140-line pair needs theory, not computation** (§2.5): at |v| = 27, Theorem G's hypothesis 2 g_max < n fails
   exactly (2 g_max = n = 18), and the weak C3 enumeration at λ₃ = 9 explodes (> 1.2·10⁷ raw candidates). Two concrete steps:
   (i) extend Theorem G to 2 g_max = n (analyse exactly the configurations that R49 §1 excludes with the strict inequality, at
   equality; conjectured to be few), and (ii) a weak C3 generator that applies the tile constraints during the
   enumeration instead of after it (R49's `tile cand` has the same node count as certify3, i.e. no pruning). The same two tools
   would open F₃ bwl 21 and E562 bwl 34 at σ_max = 4 (§2.5).
2. **U3SITE (a): σ ≤ 2 with one u-shell.** With T₃^U (§4) the σ = 3 part of U3SITE pairs is now testable; what blocks the 70
   V20b bwl 27 pairs (116 lines) is σ ≤ 2 with τ = 1. Two routes: (i) Theorem G itself — with σ ≤ 2 and τ = 1 the defect is
   σ + 1 ≤ 3, so a T_σ^U-type tiling of v with budget 2σ + 2 ≤ 6 (Theorem G's proof does not need σ ≥ 3; what needs checking is
   Lemma NP at σ ≤ 2 with a u-shell and the candidate generation, since weak C3 is a σ = 3 notion); (ii) peel the u-shell: its
   run is one of the ≤ 2 known 3-site occurrences s of u (§4.1), so M minus that region is a diagram for (u′, v) with u′ = u with s
   replaced by the complementary ≤ 3 pieces — finitely many u′ per pair; what is missing is Theorem S′ for an inner word u′ that
   need not be Dehn-reduced (the regions along the new boundary arc).
3. **Finish the started files** (all resumable, inputs in place): V22 bwl 24 — 2,149 T₃-tileable words of 4 pairs (≈ 30 min)
   and the 5 TIMEOUT words (u = xyyyyxY, |v| = 27) with a larger time limit; then the 12 C3 SKIP-BUDGET pairs one at a time with a
   larger step budget; E562 bwl 32 — T₃ on the last 64,200 candidates (≈ 12 min; includes the 5-line pair), Lemma 1L′ on 63 + new
   kept words, the 7 TIMEOUT words; V20b bwl 26/25 — the NO-DR2 pairs (40 + 23 lines) need R50's DR₂^full step with a larger
   budget, then the same pipeline; E562 bwl 34 (σ_max = 3) — 2,695 words not reached (≈ 4 h at the present rate, in resumable segments) and 21 TIMEOUT words.
