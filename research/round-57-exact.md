# Round 57 — track `exact`: a swapped tiling test closes "σ ≤ 2 with one u-shell" on 83 of the 112 U3SITE pair lines (45 V20b bwl 27 pairs, 19 + 19 V20b bwl 25 / 26 pairs) and so certifies them exact; 11 more E562 bwl 34 pairs certified at σ_max = 4; second reading of Lemma NP (i′) and Theorem G^O′ (correct); the SL(2)-blind words on W_k up to k = 20

No disproof is claimed. No Dehn-reduced partner outside u's closure component was found.

Setting as in Rounds 49–56: W a cyclically reduced relator of the class C(7) with 2P₂ < n (n = |W|, m = P₁, P_k the longest product
of k pieces), G_W = ⟨x, y | W⟩, u a closure word (Dehn-reduced; on U3SITE pairs u has a 3-site), v a Dehn-reduced partner (v ~ u^{±1},
|v| ≤ L), M a reduced annular diagram of minimal area (outer label v, inner label u) with σ v-shells and τ u-shells; κ(D) = 6 − i − 2e,
κ(x) = 6 − 2d, doubled costs as in R49 (shell 2, degree-4 vertex 4). A pair is *exact at L* when every such v lies in u's closure
component.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Swapped Proposition G^{U,O} (§1.1):** read M with its two boundary components exchanged (z ↦ 1/z): u^{±1} is the outer word with τ shells, v the inner word with σ shells. For σ ≤ 2 and τ ≤ 2 the word u^{±1} has a tiling with R49's tiles and O tiles, exactly τ S tiles, doubled cost ≤ 2τ + 2σ, with copy segments and O-tile complements of any content and the three 3-piece conditions of C / DL / DR dropped. Every exclusion in R55's proof of G^{U,O} has the form "a disc cut off on one side holds ≥ 3 shells of that side", so it holds with ≤ 2 shells on each side | **proved** (one author: me) + Lean `Round57.ExactSwap` (arithmetic) |
| 2 | **The swapped test** (`round57_exact_swap.py`: a patch of R49's engine, `SWAP=1`): tests u and u⁻¹ with σ′ = 1 (anchored at a u-shell), doubled budget 2 + `SWAPEXTRA`. If both are DROP at budget 6, **no partner of any length has a diagram with σ ≤ 2 and exactly one u-shell** | **proved** (via 1) / **computed** |
| 3 | **83 U3SITE pairs certified exact:** V20b bwl 27 (L = 27): **45 of 70 pairs, 77 of 116 lines**; V20b bwl 25 at λ₃ = 5 (L = 26): **19 of 21 pairs / 19 of 24 lines**; V20b bwl 26 at λ₃ = 5: **19 of 21 / 19 of 25** (the same 19 relator pairs). Cases: τ = 0, σ ≤ 2 by DR₂^full without the U3SITE stop (R53 for bwl 27; run here for bwl 25 / 26: DR₂ = {u} on all 21); τ = 1, σ ≤ 2 by item 2 (u and u⁻¹ DROP at budget 6); σ = 3 by R55 §5.3 (bwl 27) and here for bwl 25 / 26 (5,482 weak C3 candidates: 5,479 SLSEP, 3 SEP by S_k, k ≤ 10). V20b bwl 25 at λ₃ = 5 is now exact on **379 / 381 pairs (735 / 740 lines)**, bwl 26 on **422 / 424 (2,109 / 2,115)** | **computed** (on proved items 1–2, R53's DR₂ result, R54/R55's weak C3 and T₃^U, Lemma SL) |
| 4 | **Lemma W (§1.2)** (forced wild inner vertex): at a degree-3 junction between an S or B tile and a one-edge side of a C, DL or DR tile, the edge ends at a non-corner inner vertex of degree ≥ 4, a doubled defect ≥ 4 no tile charge counts. With it: **σ = 0, τ = 1 is impossible on all 112 pair lines** (budget 2), and **σ ≤ 1, τ = 1 on 52 bwl 27 pairs and all 21 bwl 25 / 26 pairs** (budget 4). None of the certifications of item 3 uses Lemma W (the budget-6 verdicts are the same with and without it) | **proved** (one author) + **computed** |
| 5 | **What remains of the U3SITE lines:** 25 bwl 27 pairs (39 lines) and 2 bwl 25 / 26 pairs (5 + 6 lines), all with u and u⁻¹ KEEP at budget 6: σ = 2 with one u-shell (and σ = 1 for 18 of the bwl 27 pairs). Two relators are open in all three files: W = xxxxxxyXXXXXyXYXYYYXY and xxxxxxyXXXXXyXYYYXYXY, u = xyxyxyxyxyyy; 18 of the 23 others have u = xyxyxyxyxY. Also: E562 bwl 34's two U3SITE pairs (σ_max = 3): σ ≤ 1, τ = 1 closed (Lemma W), σ = 2 open; the 15 U3SITE pairs of the σ_max = 4 files (R53): σ ≤ 1, τ = 1 closed on all, σ ≤ 2 on 1 | **computed** / **open** |
| 6 | **Checks:** a **second implementation** of the swapped test (R49's separately written Python filter `round49_exact_gapfilter.py`, patched the same way by `round57_exact_swappy.py`) gives the same KEEP / DROP verdict as the C++ engine on every word at budgets 2, 4 and 6 (224 words each; also on the controls and on the 2 + 15 pairs of item 5); independent recomputation (`round57_exact_check.py`, from the definitions) of C(7), 2P₂ < n, u Dehn-reduced, σ_max = 3, τ_max = 1 and "no whole-word 3-site" on all 112 pair lines; positive controls (R46's 18 genuine σ = 2 partners: all KEEP, with and without Lemma W, in the swapped and the relaxed direct reading); `SWAP=0` reproduces R49's engine output exactly; 6,053 new SLSEP lines (5,479 of §1.6, 574 of §2) pass both checkers; 17 SEP lines pass `round48_exact_sepcheck.py`; 4 SEP certificates in Lean | **computed** + Lean |
| 7 | **E562 bwl 34 at σ_max = 4 (§2):** the generator with separation inside on R56's 37 unreached pairs, one pair per process: **11 of 37 pairs complete, all 11 CERT-S4MAX (11 lines)** (σ = 3: 575 T₃-tileable words, 574 SLSEP, one SEP by an action of degree 10, Lean certificate d); with R55 / R56, **20 of 46 pairs (170 of 196 lines)** certified, 26 pairs / 26 lines left | **computed** |
| 8 | **Second reading (Q2, §3) of Lemma NP (i′) (the descent) and Theorem G^O′: correct**, with two clarifications (simple boundaries near π; the case k = 0 is a hanging disc, NP (iii)). R54's (U2) and R55's Theorems G^O and G= cite the unjustified n − P₂ bound, but every conclusion they draw from it is the conclusion of NP (i′), so all three stand. Piece data of the 140-line pair (n = 18, m = 5, P₂ = 7, P₃ = 12) and of the six F₃ pairs recomputed independently; `Round56/ExactDescent.lean` recompiled | **proved** (reading, second author) + **computed** |
| 9 | **SL(2)-blind words on W_k (Q3, §4):** v₁, v₂ (blind for k = 3…12) are separated from u by transitive permutation actions of degree 6–10 for k = 13…18 (both words) and k = 20 (v₁ only); **not** at index ≤ 10 for k = 19 (both: G₁₉ has only its 10 cyclic subgroups of index ≤ 10) and k = 20 (v₂); R56's k = 11 (v₁) open too. Conjugacy undecided there. (a) only a sufficient criterion (different pole orders of tr u, tr v at one ideal point of a curve component), not evaluated | **computed** / **proved** (criterion, elementary) / **open** |
| 10 | **Random walk partner search (§1.7):** relator substitutions on the cyclic word with lengths ≤ L + 8 and ≤ L + 14 (9.7 and 21.6 million steps) on all 108 U3SITE pairs (the 91 distinct (W, u, L) of the 112 pair lines, E562's 2, the 15 σ_max = 4 pairs): no Dehn-reduced partner of length ≤ L other than u; the same search reaches R46's known σ = 2 partner on 17–18 of 18 control pairs. Consistent with the 83 certifications; on the open pairs heuristic evidence of exactness. Also none on the 51 other open (W, u, L) of Q1 (E562 bwl 34's 37, 12 NO-DR2, the two SKIP pairs) | **heuristic** (search with a positive control) |

## 1. U3SITE pairs: the swapped tiling test

### 1.1 The swapped Proposition G^{U,O} (proved; one author)

Let M be as above (σ v-shells, τ u-shells, u and v Dehn-reduced, C(7), 2P₂ < n). The map z ↦ 1/z carries M to a reduced annular diagram
M* with the same regions, edges and labels; its outer boundary reads u^{ε} (ε = ±1, fixed by the orientation convention) and its inner
boundary v^{−ε}. The u-shells of M are the outer shells of M* (σ* = τ), the v-shells its inner shells (τ* = σ).

**Proposition (swapped G^{U,O}).** If σ ≤ 2 and τ ≤ 2, the outer word u^{ε} of M* is cut into R49's tiles S, B, C, DL, DR, F and O
tiles with R49's junctions and costs, with exactly τ S tiles, total doubled cost ≤ 2τ + 2σ and non-shell length ≤ |u| − τ(n − P₃), where
(i) a copy segment F is any arc (it is an arc common to u^{ε} and the unknown v^{−ε}); (ii) an O tile is any r[0, n/2) (n even; its
complement lies on v); (iii) the three 3-piece conditions of the C, DL and DR tiles are dropped.

*Proof.* R55's proof of G^{U,O} (§5.2 there; second-read in R56 §4) applied to M*, i.e. R49's proof of Theorem G with these steps:
* (U1) Curvature: u (outer in M*) and v (inner) are Dehn-reduced, so a one-run region with i ≤ 2 on either side would have a run of
  length ≥ n − P₂ > n/2; the one-run regions with i = 3 are the shells of either side (κ = +1); hence Σ(non-shell defects) = σ + τ,
  the doubled budget is 2τ + 2σ, and R49's cost tables apply unchanged (they charge regions and outer vertices only).
* (a) A region with two outer runs cuts off a pocket on the outer side; Lemma T (symmetric in the two boundary components, R55 (U3))
  says its closure misses the inner boundary, and the pocket identity gives Σκ = 2 + k ≥ 3 (k ≥ 1 path edges), all from outer shells:
  ≥ 3 > τ (Lean `swap_pocket`). A region with two inner runs: R54's identity 6 = S + 4 − k (k ≥ 1) needs S ≥ 3 inner shells > σ
  (`swap_two_run`; R54 had S ≤ 1, here S ≤ 2 suffices).
* (b) Discs hanging off the outer word need ≥ 3 outer shells (R46 Lemma 0); off the inner word, 6 ≤ 2 + 1 + σ ≤ 5 (R55 (U4),
  `swap_hang`).
* (c) A bead region holding both corners has i ≥ 1 interior edges; a path of them cuts off a disc on one side needing 2 + i ≥ 3 shells
  of that side (R55 (U2) with both sides now "short"; `swap_corner`).
* (d) One-region beads (κ = 2, both corners of κ = 2) are listed as O tiles; their complement is on the inner word, so unconstrained.
* (e) R49's three 3-piece conditions on C / DL / DR say that the region's arc on the *inner* word is not a 3-site of it (R54 §4.2:
  "otherwise the region's u-arc is a 3-site of u"); in M* the inner word is v, whose 3-sites are not excluded, so they are dropped.
  Copy segments are arcs shared by the two boundary words; in M* their content is checked against nothing.
* No step uses a length bound (R55 (d)); the non-shell length bound holds because each shell's run has ≥ n − P₃ letters. ∎

**Corollary (the certificate).** Let (W, u) be a pair with σ_max = 3 (3(n − P₃) ≤ L < 4(n − P₃)) and τ_max = 1 (no two letter-disjoint
3-site occurrences in u). Suppose (1) DR₂^full(u; L) with the U3SITE stop removed is {u} (complete for τ = 0, σ ≤ 2: R53 §5);
(2) the swapped test DROPs both u and u⁻¹ at σ* = 1, doubled budget 2 + 4 = 6; (3) every weak C3 candidate (complete for σ = 3,
τ ≤ 1: R53 §5, R54 §4.2, R55 §5.1) is separated from u. Then (W, u) is exact at L. *Proof.* A partner's minimal diagram has σ ≤ 3,
τ ≤ 1 (Lean `cases_cover`): τ = 0, σ ≤ 2 by (1); τ = 1, σ ≤ 2 by the Proposition (σ* = 1, τ* = σ ≤ 2, budget ≤ 6) and (2); σ = 3 by
(3). ∎

### 1.2 Lemma W: a forced wild inner vertex (proved; one author)

In M*, let q be a degree-3 vertex of the outer word between a region Y of an S or B tile (Y has no inner run) and a region X of a
C, DL or DR tile whose side at q is one interior edge e (so e runs from q to the inner boundary, ending at w). **Then w is not a
corner, d(w) ≥ 4, and the defect 2(d(w) − 3) ≥ 2 (doubled 4) is charged by no tile.** *Proof.* At w the boundary of Y continues past e
along a further interior edge f (Y does not reach the inner word), and X continues along its inner run: so w carries two inner-boundary
edges, e and f, d(w) ≥ 4; k such forced edges at one w give d(w) ≥ 3 + k (`lemmaW_defect`); k ≤ 2, and k = 2 with d(w) = 4 would give
Y one run and i ≤ 2 interior edges, a run ≥ n − P₂ > n/2 (`lemmaW_run`). If w were a corner, Y would be bounded by its run and e
alone (i = 1), again a run > n/2. R49's charges are region curvatures and outer-vertex costs, so the inner vertex w is uncharged. ∎
In the engine (`SWAPW=1`) such a side costs +4, or the constrained version of the tile with ≥ 2 edges on that side (cost ≥ 2) is used.
At budget 2 (σ = 0) one forced vertex already exceeds the budget (`lemmaW_budget2`).

### 1.3 Runs (computed)

Input: 112 pair lines (70 V20b bwl 27 U3SITE pairs at L = 27 — R53's list; 21 + 21 PAIR U3SITE lines of R50's V20b bwl 25 / 26
λ₃ = 5 files at L = 26), each tested as u and u⁻¹ (224 words; about 1 s per run, no node limit hit).

| doubled budget (σ = v-shells allowed) | without Lemma W: closed pairs (lines) | with Lemma W |
|---|---|---|
| 2 (σ = 0) | bwl 27 52/70 (98/116); bwl 25 21/21 (24/24); bwl 26 21/21 (25/25) | **all 112 lines** |
| 4 (σ ≤ 1) | bwl 27 45/70 (77/116); bwl 25 19/21 (19/24); bwl 26 19/21 (19/25) | bwl 27 52/70 (98/116); bwl 25 / 26 all |
| **6 (σ ≤ 2)** | **bwl 27 45/70 (77/116); bwl 25 19/21 (19/24); bwl 26 19/21 (19/25)** | the same pairs |

Monotonicity (every word kept at a budget is kept at a larger one; Lemma W only removes words) holds. At budget 6 every kept pair keeps
both u and u⁻¹; the witnesses are mostly "S DR (corner) DL" (36), "S C C DR DL" (7), "S C DR DL C" (6) and short column runs ("S C").

*The whole-word case.* R49's engine never anchors a tile that covers the whole tested word (not needed at σ ≥ 2). At σ* = 1 a u-shell
could carry all of u (u itself a 3-site; then its two ends meet at one vertex). The patch now closes this case as R49's Python filter
does (a degree-3 vertex where the tile shares an edge with itself, or a wild vertex, +4; patch item 8, tested on five 3-site words:
all KEEP via the whole-word tile), and `round57_exact_check.py` confirms that **no u (or u⁻¹) of the 112 lines, of the 2 + 15 pairs
of item 5, or of the controls is a whole-word 3-site**; the rerun outputs are byte-identical to the first ones.

### 1.4 Controls (computed)

* Positive: R46's 18 genuine σ = 2 partner pairs (results/round46_exact_validate.txt §3; 17 distinct (W, u)): swapped reading
  (outer u, σ* = 0, τ* = 2, budget 4) and relaxed direct reading (outer v, σ = 2, no inner shell, budget 4, `SWAP=1`): 36 / 36 KEEP in
  each, with and without Lemma W. (With σ = 1, the wrong count, 16 / 36 are kept.) A genuine diagram is never dropped.
* Regression: `SWAP=0` reproduces R49's engine byte for byte (the 224 U3SITE words at σ = 1, the 36 control words at σ = 2); `SWAPW=0`
  reproduces the pre-Lemma-W build at budgets 2 and 6.
* At σ* = 0 the swapped test is vacuous (all control words kept even at budget 0: free copy segments): its strength comes from the
  anchor at a 3-site of u and from |u| being short.

### 1.5 Second implementation and independent checks (computed)

`round57_exact_swappy.py` applies the swapped-test changes (budget, free copy segments, O tiles, dropped 3-piece conditions, no
applicability test) to R49's Python filter, which R49 wrote separately from the C++ engine (same definitions, no shared code; it also
handles the whole-word case natively). Without Lemma W, the two implementations agree on all 224 words at budgets 2, 4 and 6 (36, 58
and 58 kept), on the 72 control words (all KEEP) and on the 34 words of the 2 + 15 extra pairs. So the 83 certifications rest on two
implementations of the same tile definitions.

`round57_exact_check.py` (written from the definitions; no code shared with the C++ engines or `round54_exact_tau.py`): for all 112
pair lines C(7) (P₆ < n), 2P₂ < n, u cyclically and Dehn-reduced and not a proper power, σ_max = ⌊L/(n − P₃)⌋ = 3, u has a 3-site,
no two letter-disjoint 3-site occurrences (τ_max = 1) and no 3-site occurrence covering all of u. Twenty (n, m, P₂, P₃, L) shapes occur (n = 21…27, n − P₃ = 7 or 8); Lean
`shapes_ok` checks 2P₂ < n and 3(n − P₃) ≤ L < 4(n − P₃) on all twenty.

### 1.6 V20b bwl 25 / 26 at λ₃ = 5: the other two cases (computed)

The 21 U3SITE pairs are the same in both files (L = 26). `round54_exact_tau.py`: τ_max = 1 on all. R53's `dr3side2 --full --ignore-u3
certify3` (28 s): all 21 `CAND3 U3IGN` with `DR2<=L 1` (τ = 0, σ ≤ 2 closed) and 5,482 weak C3 candidates. `charsep` p ≤ 61: 5,463
SLSEP; p = 67…151: 16 more; the last 3 (W = xxxxxxyXXXXXyXYXYYYXY, v = XXYXYYYXYXXYXYYYXYxyXYXYYY; W = xxxxxxyXXXXXyXYYYXYXY,
v = XXYXYYYXYXXYYYXYXYxyXYYYXY and v = XXYYYXYXYXXYYYXYXYxyXYYYXY; u = xyxyxyxyxyyy) are separated by transitive actions of degree 10,
9 and 10 (R56's `lowidx.g`, 5 s; the last word is R55's S₁₀ word); Lean certificates a–c. So σ = 3 is closed on all 21 pairs; with
§1.3, 19 pairs certified (the 2 open ones are the two relators of item 5).

Per-pair records: `certificates/round57_exact_u3.txt.gz` (83 records: check line, CERT3 line of DR₂ without the U3SITE stop, the swap
verdicts with and without Lemma W, and for bwl 25 / 26 one SLSEP / SEP line per weak C3 candidate; bwl 27's σ = 3 by R55 §5.3).

### 1.7 A random walk partner search on the U3SITE pairs and the other open lines (heuristic)

`round57_exact_randwalk.py` (independent of tiles, shells and diagrams; R47's word library): from u, random relator substitutions on
the cyclic word (a random rotation q of the current word, a random rotation r of W^{±1}, mostly with r[0] = q[0], a random k ≤ lcp(q,
r), the prefix r[:k] of q replaced by r[k:]⁻¹, refused if the cyclic reduction is longer than L + slack); every visited Dehn-reduced
word of length ≤ L is a partner of u. Positive control (R46's 18 genuine σ = 2 partners, L = |v|, 90,000 steps per pair): the known
partner is reached on 5 / 18 pairs at slack 0, 17 / 18 at slack 2 and 4, 18 / 18 at slack 8 (R47's random Dehn descent,
`round57_exact_randdesc.py`, 2,000 trials: 0 / 18, too weak here). On the 108 U3SITE pairs (the 70 + 21 distinct (W, u, L) of §1, E562
bwl 34's 2, the 15 of the σ_max = 4 files): slack 8, 90,000 steps per pair (406,323 visits to Dehn-reduced words of length ≤ L) and
slack 14, 200,000 steps per pair (707,163 visits): **no partner class other than that of u on any pair**. On the 64 distinct (W, u, L)
of the 83 certified pair records this is what the certification says (the only Dehn-reduced partner of length ≤ L is u up to rotation
and inversion), so the search found no contradiction; on the 27 + 17 uncertified pairs it is heuristic evidence that they are exact
too (it proves nothing there). The same search on the other open lines of Q1 (51 (W, u, L): E562 bwl 34's 37 pairs of §2, the 12
NO-DR2 (W, u, L) of R53 / R54's σ_max = 4 files, E562 bwl 32's SKIP pair, V20b bwl 27's SKIP-BUDGET pair W =
xxxyxYXXYYXXYYXXyyyxxyyxxyy, u = xxyXYYXXYYXXyxxyyxxyy): slack 8 (4.6 million steps, 182,026 visits) and slack 14 (10.2 million steps,
298,954 visits): **no partner class other than that of u** (one NO-DR2 line, W = xxxxxxyxxxxxxYxyxYY, has |u| = 29 > L = 28 and no
visited word of length ≤ L). *heuristic* (search; control as stated).

## 2. E562 bwl 34 at σ_max = 4 (computed)

R56 left 37 pairs (37 lines) not reached (σ ≤ 2 DR₂ EXACT1 and σ = 4 closed by R55: S4-NONE or every T₄-kept word SLSEP). The
generator with separation inside (`round56_exact_tgensep`, `GEQ=1`, Theorem G / G=, SEPPMAX 61) ran one pair per process in R56's
order (e34_c.txt), 14-minute limit per pair (`round57_exact_runs.sh e34`, resumable; stopped after pair 11 for time):

| # | W | u | T₃-tileable words (σ = 3) | σ = 4 (R55) | generator time | verdict |
|---|---|---|---|---|---|---|
| 1 | xxxyxxyyXXyXXyyxxYXYYxxYxxYYXYYY | xyyxYYY | 20 {SLSEP: 20} | S4-NONE | 323 s | CERT-S4MAX |
| 2 | xxxxyyyxxYXYYYxYYYXXXXYYYXYxxyyy | xxxYXXY | 25 {SLSEP: 25} | S4-NONE | 526 s | CERT-S4MAX |
| 3 | xxxyxxxyXXYYYXyXXXYXXXyyxYxxyyXYY | xyyyxYY | 107 {SLSEP: 106, PERMSEP: 1} | S4-NONE | 534 s | CERT-S4MAX |
| 4 | xxxxyxYYYXYYYXYxyyxyyxyyyxyyyXXXy | xyXYYYXYYYXyxyyy | 53 {SLSEP: 53} | S4-OPEN{SLSEP: 2} | 523 s | CERT-S4MAX |
| 5 | xxxxyxxxYYXYxyxyxyyXXXYXXXYxYxyyy | xyyyxYY | 30 {SLSEP: 30} | S4-OPEN{SLSEP: 1} | 644 s | CERT-S4MAX |
| 6 | xxxyxxxyXXYYYXyXXXYXXXyyxyXYXYXYY | xyyyxYY | 59 {SLSEP: 59} | S4-NONE | 657 s | CERT-S4MAX |
| 7 | xxxyxxxyXyxYYxyXXXYXXXyyxyXYXYXYY | xyyyxYY | 81 {SLSEP: 81} | S4-NONE | 661 s | CERT-S4MAX |
| 8 | xxxyxxYxyxxyXXyyyxYYYXXYXyXXYXYxy | xxxyxxxyXYXXXYXy | 34 {SLSEP: 34} | S4-NONE | 565 s | CERT-S4MAX |
| 9 | xxxyxxyyXXYxyxyxxYYXXYXXXYxYXyyXY | xyyyxYY | 80 {SLSEP: 80} | S4-NONE | 632 s | CERT-S4MAX |
| 10 | xxxyxxyyXXYxyxyxxYYXXYXXXYxxyyyxY | xyyyxYY | 55 {SLSEP: 55} | S4-NONE | 529 s | CERT-S4MAX |
| 11 | xxxxyxxyyXXYxyxyxxYYXXYXXXYxYxyyy | xyyyxYY | 31 {SLSEP: 31} | S4-OPEN{SLSEP: 1} | 366 s | CERT-S4MAX |

All 11 runs complete (575 T₃-tileable words: 574 SLSEP at p ≤ 61; one SLUNSEP word, W = xxxyxxxyXXYYYXyXXXYXXXyyxYxxyyXYY,
v = XXYYYXyyXXYYYXyyXXYYYXyyxYxyyyXXyy, separated by a transitive action of degree 10 found by R56's `lowidx.g`, Lean
`ExactPerm.*_d`). R56's record writer (`round56_exact_cert.py s4`: σ ≤ 2 by DR₂ EXACT1, σ = 3 by the generator under Theorem G / G=,
σ = 4 by R55's T₄ tallies: S4-NONE, or 1–2 T₄-kept words, all SLSEP) gives **11 pairs / 11 lines CERT-S4MAX**
(`certificates/round57_exact_s4max.txt.gz`; its 574 SLSEP lines pass `round55_exact_slcheck.py`, its SEP line
`round48_exact_sepcheck.py`). With R55 / R56, **20 of the 46 pairs (170 of 196 lines)** of E562 bwl 34 at σ_max = 4 are certified;
26 pairs (26 lines) remain, 5–11 minutes each. *computed*.

## 3. Second reading of Lemma NP (i′) and Theorem G^O′ (Q2; proved, reading)

I read R56 §4.2–4.3 against R49 §1 and R55 §1, §5, without using any program, and re-derived each step.

* **Pocket identity** Σ_Z κ_M = 2 + k: correct. I re-derived it on the unmerged cellulation Δ of cl(Z) (a, b kept as vertices, each
  π-edge a boundary edge): Σ_Δ κ = 6; κ_Δ = κ_M + 2 at a and at b (one edge fewer); κ_Δ = κ_M − 1 for the region along each π-edge
  (one interior edge becomes a boundary run); the inner vertices of π keep their degree (D fills the outer angles); so
  Σ_Z κ_M = 6 − 4 + k. Cell bounds and k = 1, three shells, everything else flat: correct (`pocket_k_one`).
* **a, b of degree 3; Y across π has a v-run at a and one at b:** correct (flat vertices have degree 3; the third edge at a is the
  first v-edge of γ = Z ∩ v).
* **Same run ⇒ Z = {Y}, κ(Y) = 3:** correct. **Two runs ⇒ e = i = 2, e′ ≠ π, Z′ = Z ∖ Y a pocket of the same kind:** correct; Z′
  inherits Lemma T (cl(Z′) ⊂ cl(Z)), its end vertices are flat hence of degree 3, and Σ_{Z′} = 3 by the identity with k = 1. Each step
  removes a region: finite descent (`no_infinite_descent`). **Verdict: correct.**
* Clarification (C1): the argument uses that a region's boundary passes each inner vertex of π once (regions are discs with simple
  boundary in a reduced diagram of minimal area); standard, not stated in R56.
* Clarification (C2): "two v-runs" with k = 0 (the runs meet at a cut vertex) is one region with a disc hanging off v: Lemma NP (iii)
  (σ ≤ 2: curvature; σ = 3: g_max < n − m, Theorem G^O′).
* **Theorem G^O′ (iii):** in the hanging disc H, the attaching vertex counts κ = 2 and the corner region R has two v-arcs and i
  interior edges, κ_H(R) = 2 − i; Σ_H κ = 6 ≤ 2 + (2 − i) + #shells(H) gives #shells ≥ 2 + i, so σ ≤ 3 forces i = 1: R's relator is
  arc · arc · (one piece), the arcs carry ≥ n − m non-shell letters > g_max. Correct. (i), (ii) by NP (i′); O tiles have |β| = n/2.
  **Verdict: correct.**
* **R54 (U2), R55 G^O and G=:** each cites "the flat neighbour has ≥ n − P₂ > g_max non-shell letters" to exclude R49's pocket (i).
  That bound is not justified (R56), but the configuration it excludes — a pocket cut off by one edge holding three shells with every
  other cell flat — is exactly the one NP (i′)'s descent excludes with no length hypothesis; Lemma T gives the pocket no u-shell in the
  U3SITE case. So the three statements stand as written; only the cited reason changes. G='s use of NP (iii) at equality (n − m > n/2 ≥
  g_max) is correct.
* **Numbers:** `round57_exact_check.py` gives the 140-line pair W = xxxxxxyxYYxyXXXXXy: n = 18, m = 5, P₂ = 7, P₃ = 12 (g_max = 9 at
  |v| = 27, n − 2m = 8, n − P₂ = 11), and the six F₃ bwl 21 pairs of G^O′: (n, m, P₂) = (13, 3, 5) ×2, (15, 4, 7) ×3, (15, 5, 7) ×1
  (g_max = 8 = 26 − 3·6) — as in `Round56/ExactDescent.lean` (`p140_np_needs_descent`, `f3_six`), which recompiles cleanly.
* Attempts to break the descent: on the 140-line pair the only parameters entering NP (i′) are σ ≤ 3 and the cell bounds, none of
  which depends on lengths; I found no configuration (including k = 0 and pockets touching a bead corner, excluded by Lemma T) where a
  step fails.

## 4. SL(2)-blind relators (Q3)

**(b) W_k = x^k y x^{−(k−1)} y^{−1} x^{−1} y² x^{−1} y^{−1}, u = xyxy^{−4}** (computed). G_k^{ab} = ℤ for every k (exponent sums −1 and
+1), so cyclic quotients never separate. R56's lowidx (transitive actions, index ≤ 9, then ≤ 10 for the rest):

| k | v₁ = XXYXyxYYxyyxYYxyXyxYYxy | v₂ = XXyxYYxyXyxYYxyyxYYxyXY |
|---|---|---|
| 13 | SEP, degree 8 | SEP, 8 |
| 14 | SEP, 9 | SEP, 10 (not at ≤ 9) |
| 15, 16, 17, 18 | SEP (9, 6, 9, 8) | SEP (6, 8, 9, 8) |
| **19** | **not at index ≤ 10** | **not at index ≤ 10** |
| 20 | SEP, 9 | **not at index ≤ 10** |

For k = 19 GAP finds exactly 10 subgroups of index ≤ 10 — the kernels of G₁₉ → ℤ/d — so G₁₉ has **no non-abelian transitive
permutation image of degree ≤ 10**; together with SL(2)-blindness, finite-quotient separation of v₁, v₂ on W₁₉ needs larger index.
Conjugacy of v₁, v₂ to u^{±1} for k = 19, 20 (and R56's k = 11, v₁) is undecided (no rewriting system: GAP's kbmag is not installed).
All 13 SEP lines pass `round48_exact_sepcheck.py`. *computed*.

**(a) Curve components.** A sufficient criterion only (elementary; proved): let C be an irreducible curve component of X^irr(G_W) in
trace coordinates (tr x, tr y, tr xy) and ξ a branch of C at infinity (an ideal point; a Puiseux branch of the closure of C), with
valuation ord_ξ. If tr v = ε tr u on C (ε = ±1), then ord_ξ(tr v) = ord_ξ(tr u) at every ξ — equivalently u and v have the same
translation length in the Culler–Shalen tree of ξ. So **one ideal point where the pole orders of tr u and tr v differ (one of u, v
elliptic in the tree, the other not, or different translation lengths) shows tr u ≠ ± tr v on C**, and Lemma C then gives PSL(2, p)
separation for almost all p. The converse (equal pole orders at all ideal points ⇒ equality on C) is false in general, so this is not
the characterisation the question asks for; whether every non-conjugate v of length ≤ L is separated on curve components is **open**,
and the criterion was not evaluated on any component this round.

## 5. Lean

`lean/ACResearch/Round57/ExactSwap.lean` (no `sorry`, no `native_decide`; `#print axioms` for every theorem; compiles with
`lake env lean`): `swap_budget`, `swap_pocket`, `swap_two_run`, `swap_hang`, `swap_corner`, `cases_cover`, `lemmaW_defect`, `lemmaW_run`,
`lemmaW_budget2`, `shapes_ok` (by `decide` on the 20 shapes), and the permutation certificates `ExactPerm.{inv,relW,fix}_{a,b,c,d}` (the
three SEP words of §1.6 and the E562 word of §2: W acts trivially, and u^e, v^e (e = 3, 1, 1, 3) have different numbers of fixed points).
The planar statements (Proposition of §1.1, Lemma W, the corollary) are proved in this report only.

## 6. Files

- `experiments/round57_exact_swap.py` — patch of R49's engine: the swapped test (`SWAP=1`, `SWAPEXTRA`, `TRACE`, `SWAPW` = Lemma W).
- `experiments/round57_exact_swappy.py` — second implementation: the same patch applied to R49's Python filter
  `round49_exact_gapfilter.py` (§1.5).
- `experiments/round57_exact_check.py` — independent small-cancellation check (§1.5, §3).
- `experiments/round57_exact_randwalk.py`, `experiments/round57_exact_randdesc.py` — random walk partner search and R47-style random
  descent (§1.7).
- `experiments/round57_exact_cert.py` — U3SITE verdicts and records (§1).
- `experiments/round57_exact_leanperm.py` — Lean permutation certificates from SEP lines.
- `experiments/round57_exact_runs.sh` — reproduction (`inputs build swap ctl py extra check rd b2526 e34 gap cert lean q3`).
- `results/round57_exact_inputs.txt.gz` (pair lists), `results/round57_exact_swap.txt.gz` (all swap runs with witnesses, controls,
  second implementation, item 5's pairs, checks, verdicts, random walk), `results/round57_exact_b2526.txt.gz` (τ, DR₂ without U3SITE stop, charsep, SEP), `results/round57_exact_e34.txt.gz`
  (generator output, SEP, verdicts), `results/round57_exact_q3.txt` (W_k).
- `certificates/round57_exact_u3.txt.gz` (83 CERT-U3SWAP records), `certificates/round57_exact_s4max.txt.gz` (E562 bwl 34 records).
- `lean/ACResearch/Round57/ExactSwap.lean`.

## 7. Leads for Round 58

1. **The 25 + 2 U3SITE pairs left (σ = 2 with one u-shell; σ = 1 too on 18):** u and u⁻¹ survive the swapped test only through
   tilings like "S DR (corner) DL" or "S C": the test does not see the inner word. Add to it the inner length bound — copy segments, the
   inner runs of C / DL / DR / O regions (n − l − the side pieces) and σ inner shells (≥ n − P₃ each) must fit in L — with the side
   length tied to the cost actually charged (a crude version with ≤ 4 side pieces is not enough: on the "S DR DL" witnesses of
   u = xyxyxyxyxY the two inner runs can be as short as 4 + 5 = 9 ≤ L − 2(n − P₃) = 11; computed); or generate v from these few
   tilings (σ ≤ 2 inner shells, |v| ≤ L) with separation inside. Two relators (xxxxxxyXXXXXyXYXYYYXY, xxxxxxyXXXXXyXYYYXYXY,
   u = xyxyxyxyxyyy) would close lines in all three files at once. The same applies to E562 bwl 34's 2 U3SITE pairs and, with T₃^U / T₄,
   to the 15 U3SITE pairs of the σ_max = 4 files. The random walk of §1.7 (heuristic) finds no partner other than u on any of them,
   so the expected outcome is a proof, not a counterexample; a generator for these few tilings would also give certificates.
2. **E562 bwl 34 at σ_max = 4:** the remaining 26 pairs need 5–11 minutes each with `round57_exact_runs.sh e34` (resumable); the E562 bwl 32
   SKIP pair, V20b bwl 27's SKIP-BUDGET pair and the NO-DR2 pairs (DR₂ over its step budget; u with x^{17}) were not attempted
   beyond the random walk of §1.7 (no partner other than u: heuristic).
3. **SL(2)-blind words:** G₁₉ (W₁₉) has no non-abelian permutation image of degree ≤ 10; decide v₁, v₂ ~ u^{±1} there by larger
   index, SL(3, p) / PSL(3, p) images, or a rewriting system; prove criterion (a) via ideal points.
