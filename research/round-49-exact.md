# Round 49 — track `exact`: a tiling filter for σ-shell diagrams; 407 of the 582 open λ₃ ∈ {3, 6} pairs at V20b bwl 27 certified; σ = 4 candidates; σ = 3 at V22 bwl 24 and E562 bwl 32; three F₃ bwl 21 pairs that are not exact at L although their partners are shorter than L

No disproof is claimed. Nothing here contradicts the Andrews–Curtis conjecture: every result is a certification of exactness, a
statement that some candidate word has no diagram of a given kind, witnesses that three closure pairs (5 lines) are not exact at their
cap (their partners are inside the families and are joined to u 1–3 lengths above the cap), or a list of what is still open.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Theorem G (tiling filter T_σ, σ ≤ 3).** If a Dehn-reduced v (\|v\| ≤ L) has a reduced annular diagram with u (u strongly reduced; W C(7), not P3, 2P₂ < n) with exactly σ ≤ 3 v-shells and 2 g_max < n (g_max = \|v\| − σ(n − P₃)), then the cyclic word v is cut into *tiles* (v-arcs of regions, copy segments) and *junctions* with checkable letter conditions whose doubled costs sum to ≤ 2σ (§1.2–1.3). A word with no such tiling has no σ-shell diagram. | proved on paper (§1.3); the curvature arithmetic is Lean `Round49.ExactTile` (22 theorems); not independently checked |
| 2 | **Lemma NP (no pockets at σ ≤ 3).** If σ ≤ 3 and 2 g_max < n: no region has two v-edges, no bead region holds both corners, no disc hangs off v. So T₃ needs no pocket tiles. | proved (§1.4); arithmetic Lean (`pocket_exact`, `pocket_neighbour_flat`, `pocket_neighbour_gap`, `shared_corner_sigma3`, `hanging_disc_sigma3_gap`) |
| 3 | **V20b bwl 27, λ₃ ∈ {3, 6}: the 582 open pairs / 2,091 lines (72,633 candidates of R48).** T₃ rejects 72,178 candidates. **407 pairs / 1,497 lines are now exact at L = 27** (λ₃ = 3: 129 / 319; λ₃ = 6: 278 / 1,178). 175 pairs / 594 lines keep 455 candidates. With R48: **3,572 of the 3,818 λ₃ ∈ {3, 6} pairs (8,954 of 9,665 lines) are exact at 27**; open: 175 pairs (T₃ survivors), 70 U3SITE, 1 at the DR₂ step budget. | computed (C++ filter; the separate Python filter gives the same verdict on all 387 compared words, 44 of them kept); rests on rows 1–2, Theorem S′ and weak C3 (R48) |
| 4 | The 455 surviving candidates: none is separated from u by a homomorphism to S_k, k ≤ 8; none is joined to u inside cap 32 (the cap-32 components of u are complete, 5–21 words). | computed; **open** (heuristically not partners) |
| 5 | **σ = 4 at V20b bwl 27 (40 pairs / 572 lines, n − P₃ = 6, λ₄ = 3).** DR₂^full: 27 pairs EXACT1 (459 lines), 7 at the DR₂ step budget (51), 6 U3SITE (62). Weak C4 (four disjoint 3-site arcs + ≤ 3 letters; proved as weak C3) gives 1,069 candidates; for 9 EXACT1 pairs (84 lines) there is none, so these have no σ = 4 partner. The heuristic T₄ keeps 319; for 13 more EXACT1 pairs (230 lines) it keeps none; for 5 EXACT1 pairs (145 lines) it keeps 56 words outside DR₂^full, of which S_k (k ≤ 8) separates 27 (3 pairs / 3 lines fully). The σ = 3 component of these lines (λ₃ = 9) was not enumerated (too slow), so no σ = 4 line is certified. | computed; **open** |
| 6 | **Question 3 (other closures), σ_max ≥ 3 lines.** V22 bwl 24 (L = 28): DR₂^full on all σ_max ≥ 3 lines (1,317): 4 MULTI partners, all joined inside the cap (mincap 19, 21, 22, 28). Weak C3 + T₃ + S_k (k ≤ 8): **1,123 of 1,169 σ_max = 3 pairs (1,139 of 1,186 lines) exact at 28**; 46 pairs / 47 lines keep 118 candidates. **E562 bwl 32 (L = 32): 523 of 557 σ_max = 3 pairs (881 of 970 lines) exact at 32**; 34 pairs / 89 lines keep 49 candidates. F₃ bwl 21 (L = 26): DR₂^full on its 4,781 σ_max ≥ 3 pairs (5,005 lines; 76 U3SITE pairs and 1 at the step budget not decided), 49 DR₂ words joined by mincap: 46 inside the cap, 3 not (row 7); weak C3 on λ₃ = 5 (723 CAND3 pairs, 191,221 candidates), T₃ not run. E562 bwl 34, V20b bwl 25 / 26, σ ≥ 3 parts of σ_max = 4 lines: not done. | computed (as row 3; Python filter agrees on 180 + 180 sampled words; 402 + 580 S_k separation certificates, checked by R48's `sepcheck`); partial |
| 7 | **Three F₃ bwl 21 pairs (5 lines) that are not exact at L = 26, each with a partner shorter than L.** E.g. W = xxxxxxyxyyxYxYXXy, s = u = xxxxxxyXyxxxxyxxxxyxxxxy (\|u\| = 24, 2 lines): the DR₁ partner v = XXyXYXyXYYXXyXYYXXyXYY (\|v\| = 22) is not in the undirected cap-26 component of u (4 words) and is joined to u at cap 27; the other two (W = xxxxxyXXyyxxYxyXY, \|u\| = 21, \|v\| = 25, mincap 28; W = xxxxxyXYxyxyyxYxYXy, \|u\| = 26, \|v\| = 22, cap-26 component {u}, mincap 29) are in §4. R48's non-exact lines had \|v\| = L; so every DR₂ word of a σ_max ≥ 3 line must be joined, not only those of length L. The partners are inside the families: not counterexamples to anything; no published claim covers these σ_max ≥ 3, non-P3 lines, so none needs an exception. | computed (`open42g --mincap`); independent Python check (`round36_peak_frozen` forward closures + R38 Lemma 1 B-move bound; bidirectional search finds paths exactly from the mincap) |
| 8 | Question 2 (U3SITE pairs, 13 + 70 + 266): not attempted beyond the plan in §5. | open |

## 1. The tiling filter

### 1.1 Setting

Notation of Rounds 45–48 (R47 §1.1–1.4, R48 §1.1–1.2): G = ⟨x, y | W⟩, W cyclically reduced of length n, C(7) (P₆ < n), not P3,
2P₂ < n; m = P₁ is the longest piece, P_k the longest product of k pieces. u is strongly reduced (cyclically Dehn-reduced, no
3-site: no subword r[0, l) of a relator r ∈ R = rotations of W^{±1} whose complement r[l, n) is a product of ≤ 3 pieces); v is a
Dehn-reduced cyclic word with |v| ≤ L conjugate to u^{±1}; M is a reduced annular diagram for (u, v) of minimal area.
Curvature: κ(x) = 6 − 2d(x), κ(D) = 6 − i(D) − 2e(D) (i interior edges, e boundary edges); Σ κ = 0 on an annulus, 6 on a disc.
A *shell* is a region with e = 1, its edge on v, and i = 3 (κ = +1); σ = σ(M) is the number of shells. A shell's v-arc is
r[0, l) with r[l, n) a product of three pieces, so l ≥ n − P₃; the non-shell v-length is g ≤ g_max := |v| − σ(n − P₃).

Structure (R47 §1.4): M is a non-singular annulus, or a cyclic chain of *beads* (discs with boundary αβ^{-1}, α ⊂ u, β ⊂ v,
meeting at two *corners*) joined by *copy segments* (where u and v run together); no disc hangs off u; a leaf block hanging off v
holds ≥ 3 shells. In the annulus every cell except the shells has κ ≤ 0 (R47 (F1)–(F4): interior regions i ≥ 7; a v-region with
e = 1 and i ≤ 2 is a 2-site of v, excluded by Dehn-reducedness; a u-region with e = 1 and i ≤ 3 is a 3-site of u, excluded by
strong reducedness; a region with e ≥ 2 has i ≥ 2), so Σ_{non-shell} defect = σ (Lean `annulus_budget`). In a bead the two
corners have κ = 2 and #shells(B) = (i_p − 1) + (i_q − 1) + rest (Lean `bead_shells`); summed over the beads this is again σ
(`tiling_budget`). Regions with two u-edges are impossible (the disc they cut off on the u-side would need ≥ 3 u-shells, the
pocket count of §1.4 with u for v).

### 1.2 Tiles and junctions

Read v once around. Every letter of v lies on exactly one boundary edge of M: on a region's v-arc (a *tile*: the subword
r[0, l) of the relator r read from the start of the arc) or on a copy segment (a *copy tile* F). Consecutive tiles meet at a
*junction*, a vertex of ∂M. For a region tile X let c_X = r[l, n) be its complement and let A, B be its first and last interior
edges at the two ends of the arc.

| junction | condition | doubled cost |
|---|---|---|
| degree 3 | the third edge is shared by the left tile X and the right tile Y: c_X[0, e) = (last e letters of r_Y)^{-1}, a piece | 0 |
| wild (degree ≥ 4) | none (both sides free) | 4 (κ ≤ −2) |
| bead corner (bead-degree 2) | after DR / DR*, before DL / DL*, around copy segments | 0 (paid in the bead identity) |
| wild corner (bead-degree ≥ 3) | the region side is free | 6 (`wild_corner_shells`: the bead holds ≥ 3 shells) |

| tile | region | condition on c = A·M·B | doubled cost |
|---|---|---|---|
| S | shell, i = 3 | M one nonempty piece (`shell_middle_one_piece`) | 0 |
| B | e = 1 on v, i ≥ 4 | \|M\| ≥ 2, M a product of k ≤ 6 pieces | 2 max(0, k − 2) ≤ 2(i − 4) (`B_cost_bound`) |
| C | u–v column, i = i₁ + i₂ | c = S₂ a′ S₁, S₂ = A·(i₂ − 1 pieces), S₁ = (i₁ − 1 pieces)·B, a′ ≠ ∅, S₁ t S₂ not a product of ≤ 3 pieces (else a′ is a 3-site of u) | 2(i₁ + i₂ − 2) (`column_cost`) |
| DL / DR | bead corner region, e = 2 | c = S a′ (DL) resp. a′ S (DR), S = A·(i − 1 pieces) resp. (i − 1 pieces)·B, t S resp. S t not ≤ 3 pieces | 2(i − 1) (`corner_cost`) |
| P | region with two v-edges (T₄ only) | none | 1 per tile (0 if n − 2m ≤ g_max) |
| DL*, DR* | bead region holding both corners (T₄ only) | none | 3 each |
| F | copy segment, a cyclic subword of u or u^{-1}, between corners | none | 0 |

P, DL*, DR* are used only by the heuristic σ = 4 filter T₄ (§3): a P tile costs 1 because a region with two v-edges and
i = 2 has ≥ n − 2m non-shell letters (`pocket_region_cost`), so it has defect ≥ 1 when n − 2m > g_max; DL* + DR* cost ≥ 3
(`shared_corner_shells`).

A *T_σ-tiling* of the cyclic word v is a cyclic sequence of tiles and junctions as above with exactly σ S-tiles, total doubled
cost ≤ 2σ, total length of non-S tiles ≤ g_max, and junction conditions satisfied with the same choice of A, B (edge lengths) on
both sides of every degree-3 junction.

### 1.3 Theorem G and its proof

**Theorem G.** Let σ ≤ 3 and g_max = |v| − σ(n − P₃) with 2 g_max < n. If M has exactly σ shells, the tiles and junctions of
M form a T_σ-tiling of v.

*Proof.* (a) *Every v-letter is on a tile of the list.* A region touching v is a shell (S), an e = 1 region with i ≥ 4 (B: i = 3
is a shell, i ≤ 2 a 2-site of v), a region touching v once and u once (C, a column of the annulus or of a bead; DL / DR when it
holds a bead corner), or a region
with ≥ 2 v-edges (P, DL*, DR*); three v-edges cut off two disjoint pockets of ≥ 3 shells each (`two_pockets_impossible`, σ ≤ 4).
Lemma NP removes the last kind and discs hanging off v. A one-region bead has |β| = n/2 non-shell letters (`one_region_bead`),
excluded by 2 g_max < n. (For σ = 4 the same list is incomplete: a pocket region may also hold a bead corner, see §3.)
(b) *Conditions.* A shell has i = 3: c = A·M·B with M the middle interior edge, a nonempty piece. A B region: c = A·M·B with M
the i − 2 middle edges, so M is a product of k ≤ i − 2 pieces. A column: its u-arc a′ is a subword of u whose complement S₁ t S₂ is
covered by i₁ + i₂ + 1 edges; if S₁ t S₂ were ≤ 3 pieces, a′ would be a 3-site of the strongly reduced u. The same for DL / DR
with the complement t S. At a degree-3 junction the third edge is an interior edge between X and Y, read as c_X[0, e) and
backwards as the end of r_Y; interior edge labels are pieces. Copy segments are cyclic subwords of u^{±1} by definition.
(c) *Costs.* Each tile's doubled cost is at most twice its region's defect (B: 2 max(0, k − 2) ≤ 2(i − 4); C: 2(i₁ + i₂ − 2) =
2·defect) or twice its share of the bead cost (DL / DR: i − 1); wild junctions cost 4 ≤ 2(2d − 6); wild corners 6 ≤ 2·3.
Cells not seen by v (interior regions, u-regions, interior vertices) have defect ≥ 0. By `annulus_budget` / `tiling_budget` the
doubled costs sum to ≤ 2σ. (d) *Lengths.* The σ shell arcs have length ≥ n − P₃ each, so the other tiles have total length
≤ g_max. ∎

The filter is a finite search over the 2n·n/2 relator subwords at each position of v (C++ `round49_exact_tile.cpp test`,
memoised over (position, shells, cost, gap, pending tile, edge choice), anchored at every shell placement; Python
`round49_exact_gapfilter.py`, a separate implementation of the same definitions).

### 1.4 Lemma NP (no pockets at σ ≤ 3)

**Lemma NP.** Let σ(M) ≤ 3 and 2 g_max < n. Then (i) no region of M has two v-edges; (ii) no bead region holds both corners;
(iii) no disc hangs off v.

*Proof.* (i) Let D have two v-edges. The part of ∂D between them on the side away from u (away from the bead's u-side) is a path
π of k ≥ 1 interior edges and cuts off a disc Z bounded by π and a segment γ of v. In Z the two ends of π lose one edge each
(+2 each) and the k path edges become boundary (−1 each), so 6 = Σ_Z κ_Z = Σ_Z κ_M + 4 − k, i.e. Σ_Z κ_M = 2 + k
(`pocket_shells`). Shells count +1 and every other cell ≤ 0, so Z holds ≥ 3 shells; with σ ≤ 3 it holds exactly 3, k = 1, and
every other cell of Z, including the two ends a, b of π, is flat (`pocket_exact`): a and b have degree 3 in M. Let Y be the region
across the single edge π. At a the three edges are D's v-edge, π and one more edge, which separates Y from the outside, so it is a
v-edge of Y; likewise at b. If these are the same arc of Y, then Y's boundary is γπ^{-1}, Z = {Y}, and Z holds no shell. So Y has
two v-edges, is not a shell, hence flat: e = 2, i = 2 (`pocket_neighbour_flat`). Its relator is two v-arcs and two pieces, so it
has ≥ n − P₂ > n/2 > g_max non-shell letters (`pocket_neighbour_gap`): contradiction. (ii) A bead region holding both corners has
e = 3, i = 1 and the rest of the bead is flat (`shared_corner_sigma3`). Its boundary is one arc and one edge; if the arc runs
u–v–u the bead has no v-shell, contradicting #shells(B) ≥ 3 (`shared_corner_shells`); if it runs v–u–v, the edge cuts off a pocket
as in (i). (iii) A leaf block on v holds 3 shells and its corner region has e = 2, i = 1 (`hanging_disc_sigma3`), so its two
v-arcs carry ≥ n − m > n/2 > g_max non-shell letters (`hanging_disc_sigma3_gap`). ∎

So T₃ has no P, DL*, DR* tiles and needs only 2 g_max < n. (Not to be confused with R48's "Lemma P" about pure runs.)

### 1.5 Checks of the filter

- *Positive controls* (genuine partners must be accepted at their σ). The 18 σ = 2 strip / wrap-strip partners of
  `results/round46_exact_validate.txt` (C(7), not P3, 2P₂ < n): T₂ accepts all 18. 40 σ = 0 ladder / bead partners (R46 MULTI
  lines, V20b bwl 27, E562 bwl 34, F₃ bwl 21; seed 49): T₀ accepts all 40 (4 of them are one relator subword of length < n/2,
  handled by the whole-word anchor of the Python control). These controls only test T₀ and T₂; no σ = 3 partner outside DR₂^full
  is known, so T₃ has no direct positive control (the T₃ code differs from T₂ only in σ and the budget).
- *Two implementations.* C++ (`test`) and Python (`test`) give identical KEEP / DROP verdicts on the 47 words of `left40`
  (4 kept) and on 340 words of the full run (300 random + 40 random kept ones): 387 of 387 agree; on 180 words of the V22 bwl 24
  runs of §4 (30 of them kept): 180 of 180 agree.
- *Monotonicity.* An earlier, weaker C++ build (pocket tiles allowed at σ = 3) processed 14,482 of the 72,633 words before it was
  stopped; every word it dropped is dropped by the final build.
- *Before Lemma NP* the filter kept 5 of the 47 `left40` words and 14 of 124 `left_s60` words; with it, 4 and 8. The survivors are
  three shells with degree-3 junctions plus one column tile of cost 0, or gapless three-shell covers (witnesses from
  `round49_exact_gapfilter.py one`, §2).

## 2. σ = 3 at V20b bwl 27, λ₃ ∈ {3, 6}

Input: the 582 pairs / 2,091 lines / 72,633 candidates left open by R48 (`results/round48_exact_s3_lam36_left.txt.gz`: weak C3
candidates not in DR₂^full(u; 27) and not separated by R48's S_k homomorphisms (k ≤ 7 on all, k = 8 on part) or its GAP quotients). For each candidate v the C++
filter decides whether v has a T₃-tiling (|v| is the candidate's own length; g_max = |v| − 3(n − P₃) ≤ λ₃; 2 g_max < n holds for
every candidate, so no candidate is outside the scope of Theorem G).

| | pairs | lines | candidates | T₃-tileable | pairs certified (no candidate tileable) | lines certified |
|---|---|---|---|---|---|---|
| λ₃ = 3 | 202 | 589 | 2,716 | 147 | 129 | 319 |
| λ₃ = 6 | 380 | 1,502 | 69,917 | 308 | 278 | 1,178 |
| total | 582 | 2,091 | 72,633 | 455 | **407** | **1,497** |

A pair is certified when none of its candidates has a T₃-tiling: then (Theorem G + Lemma NP) no candidate has a σ = 3 diagram,
and by Theorem S′ and weak C3 (R48 rows 1–2) every Dehn-reduced partner of length ≤ 27 lies in DR₂^full(u; 27). For 581 of the
582 pairs R48's certificate has DR₂^full(u; 27) ∩ {\|v\| ≤ 27} = {u}; the remaining pair (W = xxxxxxyXXXXXYXXXXXYYYXyXy,
u = xxxxxxxxxxxyy, certified here: its 11 candidates are all dropped) has one more DR₂ partner, XXXXXXXYxYxyyXXXXXYYYXy, which
`open42g --mincap` joins to u at cap 24 (excess 1). So every certified pair is exact at 27. Certified pair list: `results/round49_exact_s3_lam36_tally.txt.gz` (all 582 pairs with their verdict counts) and
the full KEEP / DROP list `results/round49_exact_s3_lam36_filter.txt.gz`.

The 175 open pairs (594 lines) keep 455 candidates (1–15 per pair). Checks on them:
- `permsep 8` (R48 program, homomorphisms to S_k, k ≤ 8, cycle types): 0 of 455 separated.
- `open42g --mincap` with cap 32: none joined; the cap-32 components of u have 5–21 words (complete), and none contains v.
- Witness tilings (Python `one`, 8 random survivors): 5 are three shells plus one column tile (4 with every junction of degree 3,
  total cost 0; 1 with one wild junction, cost 4); 2 are gapless three-shell covers with degree-3 junctions (cost 0); 1 is three
  shells with one wild junction. All use the u-side through at most one column: v is three shell arcs (plus a column's v-arc of
  1–5 letters), and the inner side of the shell ring is a product of the three middle pieces; see lead 1 in §6.

So these 455 words are almost certainly not partners (no quotient of degree ≤ 8 sees them, but no bounded search joins them
either), and the 175 pairs stay **open**.

## 3. σ = 4 at V20b bwl 27

The 40 pairs / 572 lines with ⌊27/(n − P₃)⌋ = 4 (n − P₃ = 6, λ₃ = 9, λ₄ = 3).
- *Weak C4 (proved, as weak C3 in R48 §1.2):* a σ = 4 partner contains four pairwise disjoint 3-site arcs (relator prefixes of
  length ≥ n − P₃ whose complement is ≤ 3 pieces) and ≤ λ₄ = 3 further letters. `round49_exact_tile cand` enumerates all such
  cyclic words (Dehn-reduced, cyclically reduced, φ = ±φ(u)): 38,112 raw words, 1,069 distinct candidates ≠ u over the 40
  pairs (0–119 per pair; 30 s). 9 pairs have none.
- *T₄:* the same tiling model at σ = 4 (budget 8, with P, DL*, DR* tiles and the hanging-disc condition n − 2m > g_max). The
  σ = 4 case analysis of Theorem G is **not complete**: a bead corner region with a second v-edge (possible at σ = 4, where Lemma NP
  fails) is modelled only by a DL / DR tile plus a P tile, and its DL / DR condition is not justified. T₄ is therefore a heuristic
  filter. It keeps 319 of the 1,069 (no HANG: n − 2m > 3 and n > 6 for all 40 pairs).
- *DR₂^full* (σ ≤ 2, Theorem S′; `--noc3 --maxsig 4`, 17 min): 27 pairs / 459 lines EXACT1 (DR₂^full ∩ {≤ 27} = {u}), 7 pairs /
  51 lines at the step budget 2·10⁸, 6 pairs / 62 lines U3SITE.
- *Combined* (EXACT1 pairs only): 9 pairs / 84 lines have no σ ≤ 2 partner but u and no σ = 4 partner (rigorous); 13 pairs / 230
  lines have no σ = 4 partner if T₄ is sound; 5 pairs / 145 lines keep 56 T₄-tileable words outside DR₂^full, of which
  `permsep 8` separates 27 (homomorphisms to S_k, k ≤ 8; `certificates/round49_exact_sep_k8.txt`), clearing 3 pairs / 3 lines;
  2 pairs / 142 lines keep 29 unseparated words (`results/round49_exact_sigma4_b27.txt`).
- *σ = 3 on these lines* needs λ₃ = 9 free letters; both the weak C3 enumeration and the tiling-driven generator (`gen`) did not
  finish one pair in 60–300 s. Not done.

No σ = 4 line is certified this round.

## 4. Question 3: other closures

DR₂^full only (`round48_exact_dr3` with the extra flag `--noc3`, written by `round49_exact_noc3.py`: certify3 without the C3 step;
`--maxsig 4`)
on the SKIP-SIGMA lines of R46's other certified closures, split by σ_max = ⌊L/(n − P₃)⌋ and λ₃ (`round49_exact_split.py`):

| closure (L) | σ_max = 3 lines (pairs) by λ₃ | σ_max = 4 lines (pairs) |
|---|---|---|
| V22 bwl 24 (28) | λ₃ = 1: 856 (844); λ₃ = 4: 330 (325) | 131 (127) |
| F₃ bwl 21 (26) | λ₃ = 2: 4,089 (3,964); λ₃ = 5: 811 (761) | 105 (56) |
| E562 bwl 32 (32) | λ₃ = 2: 834 (471); λ₃ = 5: 136 (86) | 58 (13) |
| E562 bwl 34 (34) | λ₃ = 1: 2,664 (1,340); λ₃ = 4: 2,598 (963); λ₃ = 7: 443 (185) | 221 (55) |
| V20b bwl 25 (26) | λ₃ = 2: 2,445 (1,462); λ₃ = 5: 740 (381) | 180 (31) |
| V20b bwl 26 (26) | λ₃ = 2: 5,209 (1,591); λ₃ = 5: 2,115 (424) | 456 (32) |

V22 bwl 24 (all three files): λ₃ = 1: 841 EXACT1 + 3 MULTI pairs; λ₃ = 4: 324 EXACT1 + 1 MULTI; σ_max = 4: 110 EXACT1, 8 pairs
(9 lines) at the DR₂ step budget (2·10⁸), 9 U3SITE. The 4 MULTI partners were joined to u by `open42g --mincap`: mincap 19
(excess 0), 22 (1), 21 (0) and 28 (excess 1: W = xxxxxxxxyxYxxYxYYXXXXXY, u = xxYxxYxxYxxYxxYxYxY, v =
XXXXXXXXyXXXyxxxxxyyxYxxYxY, \|v\| = 27, joined exactly at cap 28 = L). So no V22 bwl 24 line is non-exact through a σ ≤ 2
partner; none of the MULTI partners has length exactly L.

Weak C3 + T₃ on the σ_max = 3 lines of V22 bwl 24 (R48's `certify3` with C3 at L = 28, then `round49_exact_tile test`, then
`permsep 8` on the T₃-tileable candidates; 2 g_max < n held for every candidate):

| λ₃ | pairs (lines) | EXACT1 / MULTI after C3 | CAND3 pairs (lines), candidates | T₃ certifies | T₃-tileable | separated (S_k, k ≤ 8) | open pairs (lines), words |
|---|---|---|---|---|---|---|---|
| 1 | 844 (856) | 760 + 3 MULTI (774 lines) | 81 (82), 183 | 41 (41) | 41 in 40 pairs | 29 words; 29 pairs (29) cleared | 11 (12), 12 |
| 4 | 325 (330) | 22 (22) | 303 (308), 10,351 | 184 (186) | 452 in 119 pairs | 346 words; 84 pairs (87) cleared | 35 (35), 106 |

So 1,123 of the 1,169 σ_max = 3 pairs (1,139 of 1,186 lines) of V22 bwl 24 are exact at 28 (computed; rests on Theorem G,
Lemma NP, Theorem S′ and weak C3); 46 pairs / 47 lines remain open with 118 candidates that have a T₃-tiling and no S_k (k ≤ 8)
separation. The 402 separations are in `certificates/round49_exact_sep_k8.txt` (format of R48: `SEP W u v k X Y`; R48's
`round48_exact_sepcheck.py` checks all 402: OK).

**E562 bwl 32 (L = 32), σ_max = 3** (same pipeline; T₃ = `round49_exact_tile test` with the final caps; 2 g_max < n held for
every candidate; 0 HANG / LIMIT):

| λ₃ | pairs (lines) | EXACT1 / MULTI after C3 | CAND3 pairs (lines), candidates | T₃ certifies | T₃-tileable | separated (S_k, k ≤ 8) | open pairs (lines), words |
|---|---|---|---|---|---|---|---|
| 2 | 471 (834) | 146 (255) + 3 MULTI (3) | 322 (576), 1,658 | 102 (161) | 448 in 220 pairs (415) | 415 words; 193 pairs (346) cleared | 27 (69), 33 |
| 5 | 86 (136) | 10 (18) | 76 (118), 13,591 | 23 (33) | 181 in 53 pairs (85) | 165 words; 46 pairs (65) cleared | 7 (20), 16 |

The three MULTI partners (all of length 29, DR₁ ladder / bead words) are joined to u at cap 29 (excess 0); no CAND3 line has a
further DR₂ word. So **523 of the 557 σ_max = 3 pairs (881 of 970 lines) of E562 bwl 32 are exact at 32**; 34 pairs / 89 lines
keep 49 T₃-tileable, unseparated candidates. The 580 separations are in `certificates/round49_exact_sep_k8_e562.txt` (R48's
`sepcheck`: 580 OK). The Python filter gives the T₃ verdict of the C++ filter on 180 sampled E562 words (80 KEEP, 100 DROP).

**F₃ bwl 21 (L = 26), all σ_max ≥ 3 lines (4,781 pairs / 5,005 lines).** λ₃ = 5 (761 pairs / 811 lines, n − P₃ = 7): weak C3
gives 8 EXACT1 (8 lines), 1 MULTI (1), 29 U3SITE (34) and 723 CAND3 pairs (768 lines) with 191,221 candidates; T₃ was **not
run** on these (about 25 min at the observed rate), so the 723 pairs stay open. λ₃ = 2 (3,964 / 4,089) and σ_max = 4 (56 / 105):
DR₂^full only (`dr2only`, no C3 step, so "EXACT1" there means only DR₂^full ∩ {≤ L} = {u}; the σ ≥ 3 part is not examined):
λ₃ = 2: 3,895 EXACT1 (4,015 lines), 32 MULTI (33), 37 U3SITE (41); σ_max = 4: 44 EXACT1 (92), 1 MULTI (1), 1 at the step budget
(1), 10 U3SITE (11). All 49 DR₂^full words ≤ L of the three files (DR₁ ladder / bead words) were joined by `open42g --mincap`:
46 inside cap 26 (excess 0: 41, 1: 4, 2: 1), and **three are not**:

| W (λ₃) | u (\|u\|) | v (\|v\|) | lines | undirected cap-26 component of u | mincap (excess) |
|---|---|---|---|---|---|
| xxxxxxyxyyxYxYXXy (5) | xxxxxxyXyxxxxyxxxxyxxxxy (24) | XXyXYXyXYYXXyXYYXXyXYY (22) | 2 | 4 words (lengths 24, 25, 26, 26) | 27 (3) |
| xxxxxyXXyyxxYxyXY (2) | xxxxxyxxxyxxxyxxxyXXy (21) | XXYxYXyXXYxYXyXXYxYXyXYXy (25) | 2 | 4 words (lengths 21, 24, 25, 26) | 28 (3) |
| xxxxxyXYxyxyyxYxYXy (2) | xxxxxyxxxxyxxxxyxxxxyXYxyy (26) | XXyXYXyXYYXXyXYYXXyXYY (22) | 1 | {u} | 29 (3) |

(s = u on all three; the three W are C(7), not P3, 2P₂ < n, with n = 17, 17, 19 and n − P₃ = 7, 8, 8.) So **3 pairs / 5 lines
of F₃ bwl 21 are not exact at L = 26** (computed: `open42g --mincap`, mincap rerun with cap 44; independent Python check with
`round36_peak_frozen`: for each, the forward closure of u at cap 26 is the listed set, v is not in it, no word of it has a B-move
inside the cap (\|z\| + 2 + \|W\| > 26), so by R38 Lemma 1 it is the undirected component; bidirectional forward search finds no
path at caps 26 … mincap − 1 and a path of 4 moves at the mincap). Unlike R48's two non-exact lines (\|v\| = L), every partner
here is **shorter** than L, so Question 3's test "mincap on the lines whose DR₂^full has a word of length exactly L" is not enough:
every DR₂ word of every σ_max ≥ 3 line has to be joined. The three partners are inside the families (DR₁): no counterexample to
anything. The lines are outside R46's range (σ_max ≥ 3) and the W are not P3, so no published "exact at L" claim covers them
(R46 certified only σ_max ≤ 2 lines; R40–41's F₃ exactness is for P3 lines); no stated claim needs an exception, but any future
"every C(7) line of F₃ bwl 21 is exact at 26" must list these 5 lines. E562 bwl 32 σ_max = 4 (13 pairs) was not run.

Not done: the σ ≥ 3 parts of the σ_max = 4 lines of V22 bwl 24 (8 pairs at the DR₂ step budget, 9 U3SITE, 110 EXACT1) and of
F₃ bwl 21 (T₃ on λ₃ = 5; weak C3 on λ₃ = 2 and σ_max = 4); E562 bwl 32 σ_max = 4; all of E562 bwl 34 and V20b bwl 25 / 26. No
"exact at L" claim of R46 is contradicted by anything computed here.

## 5. Question 2 (U3SITE pairs): not attempted

The 13 + 70 (R48) and 266 (R47) pairs whose u has a 3-site were not treated. Plan: (a) a *u-shell flip*: replacing a 3-site arc of
u by the inverse of its complement (three pieces) gives a conjugate u′ that is shorter by ≥ n − 2P₃; iterate to a strongly reduced
u″ when one exists (R48 row 6 did this by complete balls for 2 pairs) and transfer exactness from u″ to u (both are in the same
cap-L component if every flip stays inside the cap); (b) when no flip sequence reaches a strongly reduced word, run the tiling
filter of §1 with u-shells allowed: the budget becomes 2(σ_v + σ_u) with σ_u ≤ the number of disjoint 3-sites of u, and the
column / corner conditions "S₁ t S₂ not ≤ 3 pieces" are replaced by "a′ is not one of u's actual 3-site arcs".

## 6. Leads for Round 50

1. **The 455 T₃ survivors (175 pairs / 594 lines at V20b bwl 27).** Every sampled witness is three shells joined at degree-3
   junctions, plus at most one column. A *ring lemma* should kill most of them (sketch, not checked): in the gapless case let
   w₁, w₂, w₃ be the inner ends of the three shared edges and M₁, M₂, M₃ the shells' middle pieces. No w_j is on u (it would have
   degree ≥ 5, defect ≥ 4 > 3). If all three have degree 3, the regions across M₁, M₂, M₃ coincide and that region's boundary
   contains the closed ring M₁M₂M₃, impossible. So exactly one w_j has degree 4 (defect 2), the region R across all three middles
   lies on both sides of its fourth edge f, ∂R = M₁M₂M₃·f·K·f^{-1} with i(R) ≥ 7, the budget forces i(R) = 7 (K two pieces) and
   everything between K and u flat: u is conjugate, through a flat annulus, to a product of two pieces, and W has the shape
   p₁p₂p₃ f k₁k₂ f^{-1}. Both conditions are finite checks per W; the column case is the same with the column inserted in the ring.
   The alternative is larger quotients (S_9, S_10, PSL(2, q) for q up to 100), which R48 found slow.
2. **σ = 4 (40 pairs / 572 lines).** The σ = 4 part is small (1,069 weak C4 candidates), but (i) T₄ needs the missing case of a
   pocket region that holds a bead corner, and (ii) the σ = 3 part has λ₃ = 9 and needs a better generator (a T₃-driven search with
   memo on position-free states; the Lemma NP tile set is small).
3. **Question 3 at scale, and joins first.** Row 7 shows that σ_max ≥ 3 lines fail exactness through DR₁ partners shorter than L
   (3 of F₃'s 4,781 σ_max ≥ 3 pairs, all with excess 3). The cheap first step on every remaining closure (E562 bwl 34, V20b bwl
   25 / 26, E562 bwl 32 σ_max = 4) is DR₂^full (`dr2only`) plus `mincap` of every DR₂ word; then weak C3 + T₃ + S_k as in §4
   (T₃ on F₃ λ₃ = 5: 191,221 candidates, about 25 min). A structural question (open): in all three non-exact F₃ pairs the cyclic
   word u is made of three equal blocks x^b y (b = 4, 3, 4), one block x^a y (a = 6, 5, 5) and a tail of 2, 3, 5 letters; is the
   excess 3 forced by this shape, and does it predict the non-exact lines of the other closures?

## 7. Files and reproduction

Written this round (all under the track's patterns):

- `experiments/round49_exact_tile.cpp` — the T_σ filter: `test FILE SIGMA [K NCH]` (KEEP / DROP per NEW3 word of CERT3 lines),
  `cand FILE L SIGMA [K NCH]` (weak C_σ candidates, then T_σ), `gen FILE L SIGMA` (tiling-driven generator; too slow for λ ≥ 3 at
  σ ≥ 3, not used for results).
- `experiments/round49_exact_gapfilter.py` — independent Python implementation of the test (`test FILE SIGMA`, `one W u v L SIGMA`
  prints a witness tiling).
- `experiments/round49_exact_split.py` — splits R46 SKIP-SIGMA lines by σ_max and λ₃.
- `experiments/round49_exact_tally.py` — per-pair verdicts of a T₃ run.
- `experiments/round49_exact_septally.py` — per-pair effect of the S_k separations on the T₃-tileable candidates.
- `experiments/round49_exact_noc3.py` — writes the `--noc3` copy of `round48_exact_dr3.cpp` (DR₂^full only) used in §3–4.
- `experiments/round49_exact_runs.sh` — reproduction script (sections `build`, `split`, `filter36`, `checks`, `sigma4`, `q3`, `q3b`,
  `lean`).
- `lean/ACResearch/Round49/ExactTile.lean` — 22 theorems, `#print axioms` = [propext, Classical.choice, Quot.sound] for each; no
  sorry, no native_decide.
- `results/round49_exact_s3_lam36_filter.txt.gz` — KEEP / DROP for all 72,633 candidates.
- `results/round49_exact_s3_lam36_tally.txt.gz` — totals, one PAIR line per pair (CERTIFIED / OPEN), the open pairs' tileable
  candidates (CERT3 format).
- `results/round49_exact_s3_lam36_survivors.txt` — the 455 survivors with the `permsep 8` and cap-32 `mincap` results.
- `results/round49_exact_sigma4_b27.txt` — weak C4 / T₄ output and the DR₂^full lines of the 40 σ = 4 pairs.
- `results/round49_exact_q3.txt` — DR₂^full lines of V22 bwl 24 (σ_max ≥ 3), the mincap lines of its MULTI partners, the C3
  summaries and the per-pair T₃ verdicts.
- `certificates/round49_exact_sep_k8.txt` — 402 S_k separations (k ≤ 8) and 147 UNSEP lines (V22 bwl 24 T₃ survivors, σ = 4
  T₄ survivors); check with `python3 experiments/round48_exact_sepcheck.py`.
- `certificates/round49_exact_sep_k8_e562.txt` — 580 S_k separations and 49 UNSEP lines (E562 bwl 32 T₃ survivors); same check.
- `results/round49_exact_q3b.txt` — E562 bwl 32 and F₃ bwl 21 (§4): certify3 status lines (candidate words replaced by their
  number), the mincap lines of all DR₂ words (with the cap-44 rerun and the Python check of the first non-exact F₃ pair), per-pair T₃
  and separation verdicts, the Python cross-check, and the DR₂^full-only runs on F₃ λ₃ = 2 and σ_max = 4 (non-EXACT1 lines, their
  mincaps, the cap-44 reruns and the Python checks of the two further non-exact pairs).
- `results/round49_exact_checks.txt` — positive controls (T₂ on the 18 strip partners, T₀ on 40 ladder / bead partners) and the
  C++ / Python comparison.

Machine use: every non-Lean job ran under `nice -n 10`, `ulimit -v 3000000`, one at a time, each < 90 minutes (the T₃ run on all
72,633 candidates: 11 minutes in four chunks).
