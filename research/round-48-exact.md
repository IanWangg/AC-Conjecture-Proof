# Round 48 — track `exact`: σ = 3 without a shape list (three shells ⇒ three 3-site arcs); λ₃ = 0 classified and certified; two non-exact C(7) lines at L = 27; λ₃ ∈ {3, 6} partially certified

No disproof is claimed. Nothing here contradicts the Andrews–Curtis conjecture: every result is a certification of exactness, a
certificate that some word is *not* a partner, or a witness that one closure line is not exact at its cap.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Theorem S′.** Theorem S (Rounds 46–47) uses \|v\| < 3(n − P₃) only through σ(M) ≤ 2. For any L: every Dehn-reduced partner v with \|v\| ≤ L that has a minimal diagram M with σ(M) ≤ 2 lies in DR₂^full(u; L), the enumeration run at that L. | proved (re-reading of R46 §1 / R47 §1 and of the bounds in `round46_exact_dr2.cpp`; not independently checked) |
| 2 | **σ = 3 reduction.** If L < 4(n − P₃), every Dehn-reduced partner v (\|v\| ≤ L) of a strongly reduced u is in DR₂^full(u; L) or has σ(M) = 3; then v contains three pairwise disjoint 3-site arcs a₁, a₂, a₃ (prefixes of relators whose remaining letters are ≤ 3 pieces, each of length ≥ n − P₃) in cyclic order, with total non-shell length g ≤ λ₃ := L − 3(n − P₃), and φ(v) = ±φ(u). This *weak C3* set is a rigorous superset of the σ = 3 partners for every λ₃. | proved (§1.2); arithmetic in Lean `shells_le_three`, `nonshell_length_le` |
| 3 | **Proposition Z (λ₃ = 0).** If L = 3(n − P₃), a σ = 3 diagram is a non-singular annulus with exactly three v-regions, the three shells; \|v\| = L, each shell arc has length exactly n − P₃, and at least two of the three junctions are degree-3 vertices, hence *compatible* (the letter after a_j in its relator is inverse to the letter before a_{j+1} in its relator). Every Dehn-reduced partner of length ≤ L is in DR₂^full(u; L) ∪ C3⁰(u). The same structure holds for every *gapless* σ = 3 diagram (g = 0), for any λ₃. | proved on paper (§1.3); counting in Lean `lam0_*`, `annulus_defect_three`, `at_most_one_high_vertex`, `lam0_compatible_junctions` |
| 4 | **λ₃ = 0 lines of V20b bwl 27 (13,782 pairs / 25,587 SKIP-SIGMA lines): 13,769 pairs / 25,568 lines decided.** 13,765 pairs / 25,559 lines exact at L = 27 (13,717 EXACT1; 28 pairs whose 30 C3⁰ candidates are all separated by finite quotients; 20 MULTI pairs joined inside cap 27); **2 pairs / 3 lines NOT exact at 27** (row 5); 15 pairs / 25 lines U3SITE, of which 2 pairs / 6 lines certified through a strongly reduced conjugate (row 6). | computed (`round48_exact_dr3 certify3`); C3⁰ re-implemented independently in Python: 13,767 / 13,767 agree; the 30 separations are PERM lines passing `round36_coord_sepcheck.py` (ALL OK); exactness modulo rows 1 and 3 + Proposition E0 / Theorem DR (a) |
| 5 | **Two C(7) lines that are not exact at their cap.** W = xxxxxxxyXXXXYYxyxxyxyyy (2 lines) and W = xxxxxxxyXXXXyyyxyxxyxYY (1 line), both with s = u = xxyxxyxxyxxyxxyxyxy (\|u\| = 19, n = 23, n − P₃ = 9, L = 27): the undirected cap-27 component of u is {u}, but v = XXXXXXXYYYxyxxyxyyxxxxYXXXY resp. XXXXXXXyyxyxxyxYYYxxxxYXXXY (\|v\| = 27 = L, Dehn-reduced, a DR₁ ladder/bead partner found by DR₂^full) is joined to u by two AC moves at cap 28. These are not counterexamples to anything (v is inside the families); they show that σ = 3 lines can be non-exact at L, so "exact at L" cannot be extended to σ = 3 without exceptions. | computed (open42 `--mincap`: mincap 28, cap-27 ball 1 word); independent Python check (`round36_peak_frozen`): path of length 2 at cap 28, none at 27; u has no forward move ≤ 27, C(u) = ∅, B(u) needs cap ≥ 44, so by R38 Lemma 1 the undirected cap-27 component of u is {u} |
| 6 | U3SITE among the λ₃ = 0 lines: 15 pairs (all complete balls). 2 have a strongly reduced Dehn-reduced conjugate u′ with DR₂^full(u′; 27) = {u′, u}, C3⁰(u′) = ∅, u′ joined to u at excess 0 ⇒ exact at 27. 13 pairs / 19 lines have no strongly reduced word in their complete balls (u is the only Dehn-reduced word there) and stay open (Question 2). | computed (R47 method); open |
| 7 | **λ₃ ∈ {3, 6} (3,818 pairs / 9,665 lines): 3,165 pairs / 7,457 lines exact at 27**, 582 pairs / 2,091 lines with candidates left, 70 / 116 U3SITE, 1 / 1 at the DR₂ step budget. Weak C3 produces 740,371 candidate words; 665,481 are separated by homomorphisms to S_k (k ≤ 8); GAP quotients (PSL(2,q), PGL(2,q), PSL(3,3); natural actions, cycle types) then complete 766 more pairs; 72,633 words in 582 pairs are left. No U3SITE pair has a strongly reduced conjugate in its complete ball. | computed; weak C3 re-implemented independently (150 / 150 sampled pairs agree); all separations in one HOM certificate (2,613 pairs, 277,992 words) checked by `round48_exact_homcert.py` (ALL OK); exactness modulo rows 1–2 + Proposition E0 |
| 8 | σ = 4 (40 pairs / 572 lines, n − P₃ = 6, λ₄ = 3): not attempted. | open |
| 9 | Question 2 (Theorem S with shells on u) and Question 3 (ψ for the non-C(7) free-by-cyclic classes): not attempted beyond row 6; plans in §5. | open |

## 1. σ = 3

### 1.1 Theorem S′ (proved by re-reading)

Notation and conventions are those of Round 47 §1.1 (κ(x) = 6 − 2d(x), κ(D) = 6 − i(D) − 2e(D), facts (F1)–(F4); a *shell* is a
region with one edge, on v, and i = 3, so its arc is ≥ n − P₃; σ(M) = number of shells). In Round 46 §1 / Round 47 §1 the
hypothesis \|v\| < 3(n − P₃) enters exactly once: R47 §1.3, "σ := #shells ≤ ⌊\|v\|/(n − P₃)⌋ ≤ 2". Every later step (at most one
vertex of degree 4, interior regions with i ≤ 8, Lemma 0 on v "≥ 3 shells, impossible for σ ≤ 2", the bead corner analysis "both
corners of degree 2 when σ ≤ 2", Cases A/B, §1.7–1.9) uses σ ≤ 2, never \|v\| itself. The enumeration bounds of R47 §1.10
(`round46_exact_dr2.cpp`) depend on \|v\| ≤ L and σ ≤ 2 only (checked in the code: λ = L − 2(n − P₃), layer loops `sg ≤ 2`, the
strip prune `dl + (n − P₃)·(parts.empty() ? 2 : 1) > L`; `dr2 info` has no σ test). Hence: **for every L, a Dehn-reduced partner
v with \|v\| ≤ L having a minimal diagram with σ ≤ 2 lies in DR₂^full(u; L)** (u strongly reduced, W C(7), not P3, 2P₂ < n).
This is a re-reading, not a new proof; its reliability is that of Theorem S.

### 1.2 Three shells ⇒ three 3-site arcs (proved)

Let L < 4(n − P₃) (all SKIP-SIGMA lines with σ_max = 3). Shell arcs are pairwise disjoint arcs of v of length ≥ n − P₃, so
σ(M) ≤ 3 (Lean `shells_le_three`). If σ(M) = 3, let a₁, a₂, a₃ be the shell arcs in the cyclic order of v and g the remaining
v-length: g ≤ \|v\| − 3(n − P₃) ≤ λ₃ (Lean `nonshell_length_le`). A shell S has boundary a·p₁p₂p₃ with p_i the labels of its three
interior edges (pieces), so a is a prefix of some r ∈ R whose remaining n − \|a\| letters are a product of ≤ 3 pieces (greedy
covering is exact because subwords of pieces are pieces), and \|a\| ≤ n/2 since v is Dehn-reduced. Conjugate words have equal φ
(φ(x) = e_y(W), φ(y) = −e_x(W)), inverse words opposite. So v ∈ **weak C3(u; L)** := {cyclically reduced, Dehn-reduced words of
length ≤ L containing three disjoint 3-site arcs in cyclic order with gaps of total length ≤ λ₃, φ = ±φ(u)}.

### 1.3 Proposition Z: λ₃ = 0, and every gapless σ = 3 diagram (proved on paper)

Assume σ(M) = 3 and g = 0 (automatic when λ₃ = 0; then every arc has length exactly n − P₃ and \|v\| = L, Lean `lam0_arcs_exact`).
Every v-edge belongs to a shell. Then:

1. *No copy edge*: a copy edge is v-length outside the shells (`lam0_copy_edge`).
2. *No hanging disc.* On u: R47 §1.4 (total ≤ 3 < 6, independent of σ). On v, a leaf block Z attached at p: if p has Z-degree 2,
   the region holding both boundary edges at p has two v-edges, so it is not a shell and g ≥ 2 (`lam0_hanging_disc_corner_two`);
   if p has Z-degree ≥ 3, every term of Z except the shells is ≤ 0, so 6 = Σ_Z κ ≤ #shells ≤ 3 (`lam0_hanging_disc_corner_high`).
3. *No bead chain.* In a bead B (corners p, q) with ≥ 2 regions: a corner of B-degree 2 has a corner region holding a u-edge and a
   v-edge, not a shell, so g ≥ 1 (`lam0_bead_corner_two`); if both corners have degree ≥ 3 they cost ≥ 3 each and
   #shells(B) = Σ costs + Σ defects ≥ 6 > 3 (R47 §1.3; `lam0_bead_corners_high`). A one-region bead is a relator αβ⁻¹ with
   \|β\| = n/2 on v outside the shells (`lam0_bead_one_region`).
4. So M is a non-singular annulus, Σκ = 0, the three shells give +3 and the non-shell cells carry total defect exactly 3
   (`annulus_defect_three`); a vertex of degree ≥ 4 has defect ≥ 2, so at most one exists (`at_most_one_high_vertex`).
5. The v-boundary is a₁a₂a₃ with junction vertices q₁, q₂, q₃ (q_j between a_j and a_{j+1}); S_j ≠ S_{j+1}, so d(q_j) ≥ 3, and
   d(q_j) = 3 for at least two of them (`lam0_compatible_junctions`). At a degree-3 junction the third edge e is shared by S_j and
   S_{j+1}; with both regions read in the orientation induced by v, S_j reads a_j and then λ(e), S_{j+1} reads λ(e)⁻¹ and then
   a_{j+1}. So some relator r with prefix a_j and ≤ 3-piece complement has r[\|a_j\|] = c and some r′ with prefix a_{j+1} and
   ≤ 3-piece complement has r′[n − 1] = c⁻¹: the junction is **compatible**.

Hence v ∈ **C3⁰(u)** := {a₁a₂a₃ : a_j 3-site arcs of length n − P₃, cyclically reduced, Dehn-reduced, φ = ±φ(u), ≥ 2 compatible
junctions}. With Theorem S′: **if L = 3(n − P₃), every Dehn-reduced partner of length ≤ L lies in DR₂^full(u; L) ∪ C3⁰(u).**
The argument used only g = 0, so for any λ₃ a *gapless* σ = 3 diagram also has ≥ 2 compatible junctions (used as a filter on
gapless decompositions in §3).

This replaces, for certification purposes, the complete budget-3 shape list asked for (R46 §4 + R47's four missing shapes): no
shape list is needed, because the three shells alone pin v down to finitely many explicit words, which are then either DR₂ words
or separated by finite quotients. The price is that C3 is a superset; the separations do the rest.

## 2. The λ₃ = 0 lines of V20b bwl 27 (computed)

`experiments/round48_exact_dr3.cpp` = `round46_exact_dr2.cpp` (DR₂^full unchanged) + mode `certify3 FILE L` (per pair: Dehn
reduction u of s; U3SITE if u has a 3-site; DR₂^full(u; L); C3 (C3⁰ when λ₃ = 0, weak C3 with the gapless junction filter
otherwise); NEW3 = C3 ∖ DR₂; status EXACT1 / MULTI / CAND3 / U3SITE / SKIP-BUDGET). Input: the 13,782 σ = 3, λ₃ = 0 SKIP-SIGMA pairs
of `results/round46_exact_full_v20b_b27.cert.gz` (all have n − P₃ = 9).

| status | pairs | lines | outcome |
|---|---|---|---|
| EXACT1 (DR₂^full ∪ C3⁰ = {u}) | 13,717 | 25,422 | exact at 27 |
| CAND3 (NEW3 ≠ ∅, no other DR₂ word) | 28 | 113 | 30 candidate words, all separated ⇒ exact at 27 |
| MULTI (a further DR₂ word, NEW3 = ∅) | 22 | 27 | 20 pairs / 24 lines joined inside cap ≤ 27 (exact); 2 pairs / 3 lines joined only at cap 28 ⇒ **not exact at 27** |
| U3SITE | 15 | 25 | 2 pairs / 6 lines exact via u′; 13 / 19 open |
| SKIP-BUDGET | 0 | 0 | |

Run time 26 min; 22,678 gapless decompositions rejected by the junction test.

**Independent check of C3⁰.** `experiments/round48_exact_c3check.py` recomputes C3⁰ in Python from `round47_exact_wordlib.py`
(its own 3-site arcs, compatibility, Dehn reduction, φ): on all 13,767 non-U3SITE rows the count of C3⁰ equals the C++ count and
NEW3 ⊆ C3⁰ (13,767 agree, 0 differ, 40 s). DR₂^full itself is Round 46's validated program.

**Separations of the 30 candidates (certificates).** `round48_exact_permsep` enumerates homomorphisms G_W → S_k (k ≤ 8, then 9):
21 + 2 separated by cycle types. The last 7 (W = xxxxxxyXYXyXXXXXYY ×4, xxxxxyyxYXXXyyXYYYxyy, xxxxyXYYXXXyxxxYYYY,
xxxxxxxyXyyXYYXXYYYYY) are separated by GAP epimorphisms onto PSL(2,11), PSL(2,16), PSL(2,17) and PSL(2,27) in their natural
actions on q + 1 points (`round48_exact_gapsep.py`, 14 s). All 30 are written as transitive PERM lines
(`round48_exact_sep2perm.py`, `certificates/round48_exact_s3_lam0_perm.txt`) and pass `experiments/round36_coord_sepcheck.py`:
**30 PERM OK, ALL OK**. Before the GAP step the 9 then-unseparated candidates were also tested by `open42 --mincap` up to cap 37:
complete balls of 585–11,764 words, none contains v — consistent with the separations.

**MULTI joins.** `open42 --mincap` (cap 27) joins 20 of the 22 further DR₂ words (excess 0–3, largest mincap 25). The other two are
row 5 of §0: u = xxyxxyxxyxxyxxyxyxy, cap-27 ball {u}, joined at cap 28 (ball 3). Independent check (`round36_peak_frozen.py`,
forward moves only, bidirectional): distance 2 at cap 28, not connected at 27; u has no forward move of length ≤ 27; the reverse
moves of R38 Lemma 1 are B(u) (length ≥ \|u\| + 2 + \|W\| = 44 > 27) and C(u) (u = cyc(suffix of a rotation of W^{±1}): no
solution, checked). So the undirected cap-27 component of u is exactly {u} while v (\|v\| = 27) is a partner: by Theorem DR (a)
these 3 lines are **not exact at L = 27**. The 19 other λ₃ = 0 pairs with s = u = xxyxxyxxyxxyxxyxyxy (other W) are EXACT1.

**U3SITE.** Complete balls of u (cap max(L, \|u\|) + 2m + 4 ≤ 45, budget 4·10⁵ never reached): 2 of the 15 contain a strongly
reduced Dehn-reduced u′ (W = xxxxyXXyxYxyxYXXXXYY, u′ = xxxxyXXyxYXXXXy; W = xxyXXyxxyXYXyXYxxYXXYY, u′ = xxyXXyxxyXYxxYXXy). For
both, certify3 on u′ gives DR₂^full(u′; 27) = {u′, u}, C3⁰(u′) = ∅, and u′ is joined to u at cap \|u\| (excess 0): exact at 27
(Theorem S′ + Proposition Z applied to u′). In the other 13 balls u is the only Dehn-reduced word.

**Summary for λ₃ = 0 (modulo Theorem S′, Proposition Z, Proposition E0):** 13,769 of 13,782 pairs (25,568 of 25,587 lines) are
decided: 13,767 pairs / 25,565 lines exact at 27 (13,765 / 25,559 directly, 2 / 6 via u′), 2 pairs / 3 lines non-exact at 27;
13 pairs / 19 lines (U3SITE) open.

## 3. λ₃ ∈ {3, 6} (computed; partial)

Input: the 3,818 σ = 3 SKIP-SIGMA pairs of V20b bwl 27 with λ₃ = 3 (3,124 pairs) or 6 (694), 9,665 lines. `certify3` with weak C3
(§1.2; gapless decompositions must have ≥ 2 compatible junctions, §1.3) in two chunks (36 + 16 min). Statuses: EXACT1 551,
CAND3 3,195, MULTI 1, U3SITE 70, SKIP-BUDGET 1 (W = xxxyxYXXYYXXYYXXyyyxxyyxxyy: DR₂^full itself exceeded 2·10⁸ steps). The CAND3
pairs carry **740,371** NEW3 words (the gap letters are unconstrained in weak C3, so the candidate sets are large; 1,182,418 gapless
decompositions were rejected by the junction test).

**Independent check of weak C3.** `experiments/round48_exact_c3check36.py` (own DFS on `round47_exact_wordlib.py`: arcs, gap letters,
relator-window pruning, cyclic Dehn reduction, φ, junction test) reproduces the C3 count and contains NEW3 on a random sample of 150 pairs (seed 4848; 125 with λ₃ = 3, 25 with λ₃ = 6; 29,499 C3 words): **150 agree, 0 differ** (60 s); two earlier samples of chunk 0 (60 and 120 pairs) also agree.

**Separations.** `permsep 7` on all CAND3 pairs: 541,698 words separated (all 541,698 SEP lines pass `round48_exact_sepcheck.py`),
198,673 left. Then `permsep 8` on the leftovers, ordered by increasing number of leftovers per pair, under a 20-minute limit: all 2,058 pairs finished in 10 min; 123,783 more words separated (all SEP lines pass `round48_exact_sepcheck.py`), 74,890 words in
1,348 pairs left. Then GAP (`round48_exact_gaphom.py`): for the 906 pairs with ≤ 10 leftovers, epimorphisms onto PSL(2,8),
PGL(2,9), PSL(2,11), PGL(2,11), PSL(3,3), PSL(2,13), PSL(2,16), PSL(2,17), PSL(2,19), PSL(2,23), PSL(2,25), PSL(2,27), PSL(2,29),
PSL(2,31) (degree ≥ 9; degree ≤ 8 is covered by the exhaustive S_k search), separation by cycle type in the natural action only
(line-checkable): 865 pairs finished within the 12-minute limit, **766 with every leftover separated**. Left: **72,633 words in 582
pairs** (`results/round48_exact_s3_lam36_left.txt.gz`, CERT3-format input for a further run).
For the fully separated pairs the certificate is compact: `certificates/round48_exact_s3_lam36_hom.txt` lists, per pair, the distinct
homomorphisms used (S_k and the GAP ones, named in a comment; 2,613 pairs, 531 KB); `round48_exact_homcert.py check` re-evaluates W, u and every NEW3 word of the pair (taken
from `results/round48_exact_s3_lam36.cert.gz`) on them: **2,613 pairs OK (277,992 NEW3 words), 0 BAD, ALL OK**. (Each separating homomorphism restricted to a suitable orbit gives
a transitive PERM line, as for λ₃ = 0; not written out for these.)

**MULTI.** W = xxxxxxxyxYxxYxYYXXXXY, u = xxYxxYxxYxxYxxYxYxY (\|u\| = 19): the DR₁ partner XXXXXXXyXXXyxxxxyyxYxxYxY (\|v\| = 25) is
joined at cap 26 (excess 1) ≤ 27: exact.

| λ₃ | pairs | exact at 27 (EXACT1 / MULTI / CAND3 all separated) | candidates left | U3SITE / budget |
|---|---|---|---|---|
| 3 | 3,124 pairs / 7,283 lines | 2,899 / 6,671 (549 / 1 / 2,349) | 202 / 589 | 23 / 23; budget 0 |
| 6 | 694 / 2,382 | 266 / 786 (2 / 0 / 264) | 380 / 1,502 | 47 / 93; budget 1 / 1 |
| all | 3,818 / 9,665 | **3,165 / 7,457** | 582 / 2,091 | 70 / 116; 1 / 1 |

(After S_k alone, k ≤ 8: 2,399 / 5,169 exact. Four separated CAND3 pairs also have a further DR₂ word, all joined inside cap 27:
mincap 13, 17, 25 and 27 — W = xxxxxxyxxxxxxYXXXXXYXyyyXY, u = xxxxxxxxxxxyy, partner XXXXXXyxYYYXXXXYXyyyXYY at cap 25;
W = xxxxxxyxyXXyxyXYxYYxxYXY, u = xxxxxxxxxxxxxYxxY, partner of length 27 at cap 27.)

The 70 U3SITE pairs of this range: complete balls of u (caps 41–49, 7.0·10⁶ words in all, budget never reached) contain no strongly reduced word, and u is the only Dehn-reduced word in each; so the u′ method of §2 does not apply and they stay open (Question 2; computed, evidence only). The pairs with candidates left are undecided. For λ₃ = 0 every last candidate fell to a larger quotient (§2); whether that persists
here is not known, and a candidate that is a genuine partner would be a σ = 3 partner (inside weak C3, so not a counterexample to
§1.2) whose line would then need a join inside cap 27.

## 4. Lean

`lean/ACResearch/Round48/ExactS3.lean` (namespace `ACResearch.Round48.ExactS3`; no `sorry`, no `native_decide`): `shells_le_three`,
`nonshell_length_le`, `lam0_arcs_exact`, `lam0_bead_corner_two`, `lam0_bead_corners_high`, `lam0_bead_one_region`,
`lam0_copy_edge`, `lam0_hanging_disc_corner_two`, `lam0_hanging_disc_corner_high`, `annulus_defect_three`,
`at_most_one_high_vertex`, `lam0_compatible_junctions` (a 3-element junction set minus ≤ 1 high-degree vertex has ≥ 2 elements,
via `Finset.le_card_sdiff`). Compiled with `lake env lean` without errors or warnings; `#print axioms` for all twelve:
[propext, Classical.choice, Quot.sound]. These formalise the counting only; the diagram facts are on paper.

## 5. Questions 2 and 3 (not attempted beyond §2's U3SITE rows; plans)

**Question 2 (U3SITE: shells on u).** Without (F2), a u-region with one edge and i = 3 (a *u-shell*, κ = +1) is allowed and the
annulus identity becomes σ_u + σ_v = total defect. A u-shell's arc is one of the (finitely many, explicit) 3-sites of u, and peeling
it replaces that arc by the inverse of its 3-piece complement — a *site flip*. Round 47 observed that on the 197 open (W, u) every
site flip Dehn-reduces back to u. The natural statement to prove is a peeling lemma: *a minimal diagram for (u, v) can be chosen
without u-shells, or the u-shell together with the region that Dehn-reduces the flipped word form a mirror pair* — which would put
every U3SITE pair under Theorem S′ (with the budget shared as σ_u + σ_v ≤ 2 or 3). Not attempted this round; the 13 λ₃ = 0 U3SITE
pairs of §2 (u the only Dehn-reduced word in a complete ball of cap ≤ 45) are added to Round 47's 266 as test cases.

**Question 3 (non-C(7) via free-by-cyclic).** Not attempted. For W = xxxxxxyXXXXYxyy: φ = (2, −3), t = xxy has φ(t) = 1, the
φ-path of W has its maximum 12 and its minimum 0 each at one vertex, so ker φ = F₈ (window X̃[0, 12]: 13 vertices, 21 edges, one
cell) and G_W = F₈ ⋊_ψ ⟨t⟩ with ψ(g) = t g t⁻¹ computed by collapsing the top cell's free face. Deciding u ~ v then reduces to
ψ-twisted conjugacy in F₈ of the ker φ parts of u t^{−k} and v t^{−k} (k = φ(u)); Lemma H's height window bounds the conjugators
whose diagrams stay within the window, which is the finite search to implement first.

## 6. Files and reproduction

Reproduction: `WD=/scratch/dir bash experiments/round48_exact_runs.sh STEP` with STEP = `build`, `split`, `lam0`, `lam36`, `lean`
(each step lists its commands and expected tallies).

- `experiments/round48_exact_dr3.cpp` — DR₂^full (Round 46, unchanged) + φ, 3-site arcs, junction compatibility, C3⁰ / weak C3,
  mode `certify3` (`--maxsig`, `--c3f` = an experimental refined gap filter, not used for any result).
- `experiments/round48_exact_c3check.py` — independent Python C3⁰ (λ₃ = 0) and comparison with `certify3` output.
- `experiments/round48_exact_c3check36.py` — independent Python weak C3 (λ₃ > 0) and comparison on a random sample.
- `experiments/round48_exact_permsep.cpp` — homomorphisms G_W → S_k (k ≤ KMAX), SEP / UNSEP per candidate.
- `experiments/round48_exact_homcert.py` — compact HOM certificates (make / check) and the leftover list for further runs (left).
- `experiments/round48_exact_sepcheck.py` — independent check of SEP lines (permutations, W ↦ 1, cycle types of u and v differ).
- `experiments/round48_exact_sep2perm.py` — SEP lines → transitive PERM lines (format of `round36_coord_sepcheck.py`).
- `experiments/round48_exact_gapsep.py` — GAP script generator / parser (GQuotients onto PSL(2,q), PGL(2,q), A7, A8, …), λ₃ = 0.
- `experiments/round48_exact_gaphom.py` — GAP quotients for many leftover words per pair (cycle-type separation) → HOM lines, λ₃ ∈ {3, 6}.
- `experiments/round48_exact_split.py` — the SKIP-SIGMA lines of Round 46's V20b bwl 27 certificate by σ and λ₃.
- `experiments/round48_exact_tally36.py` — per-status tally of `certify3` output against SEP / PERM / MINCAP files.
- `experiments/round48_exact_runs.sh` — reproduction.
- `results/round48_exact_s3_lam0.cert.gz` — `certify3` output for the 13,782 λ₃ = 0 pairs (CERT3 lines with every NEW3 word).
- `results/round48_exact_mincap_lam0.txt` — mincap inputs / outputs (MULTI joins, the two cap-28 joins, the 9 cap-37 tests).
- `results/round48_exact_u3_lam0.txt` — the 15 λ₃ = 0 U3SITE pairs: ball scan, certify3 of the two u′, joins.
- `certificates/round48_exact_s3_lam0_perm.txt` — 30 PERM lines (check: `python3 experiments/round36_coord_sepcheck.py FILE`).
- `results/round48_exact_s3_lam36.cert.gz` — `certify3` output for the 3,818 λ₃ ∈ {3, 6} pairs (all NEW3 words; 2.3 MB).
- `results/round48_exact_s3_lam36_left.txt.gz` — the 72,633 candidates left after S_k (k ≤ 8) and GAP (582 pairs).
- `results/round48_exact_summary.txt` — every tally, check and program summary line quoted in this report.
- `certificates/round48_exact_s3_lam36_hom.txt` — HOM certificate of the 2,613 fully separated CAND3 pairs (check:
  `python3 experiments/round48_exact_homcert.py check results/round48_exact_s3_lam36.cert.gz FILE`).
- `lean/ACResearch/Round48/ExactS3.lean` — §4.

## 7. Leads for Round 49

1. **A rigorous gap filter for λ₃ > 0.** Weak C3 lets the ≤ λ₃ non-shell letters be arbitrary, which makes the candidate sets
   large (§3). In a non-singular σ = 3 annulus every non-shell v-region is either an e = 1 region with i ≥ 4 (arc ≥ n − P_i,
   defect i − 4, Σ defects ≤ 3) or a u–v column whose v-arc β satisfies "p₁βp₂ is not a product of ≤ 3 pieces" (else its u-arc would
   be a 3-site of the strongly reduced u). Both are checkable letter by letter; with the singular cases (beads, Lemma 0 discs) costed
   as in §1.3 this should cut the candidate sets by orders of magnitude and finish the 582 open λ₃ ∈ {3, 6} pairs and the 40 σ = 4 pairs.
2. **The peeling lemma for u-shells (Question 2)** of §5: it would decide the 13 + 266 U3SITE pairs with Theorem S′ / Proposition Z.
3. **Non-exactness at σ = 3.** Row 5's two lines are C(7), not P3, 2P₂ < n lines with a strongly reduced u that are not exact at
   their cap (Rounds 46–47 found none with σ ≤ 2): a DR₁ ladder/bead partner of length exactly L = 3(n − P₃) joined only at cap L + 1. Every closure line whose DR₂^full has a word of length L (or C3 candidates)
   should be checked by mincap the same way; on the other closures of Round 46 (E562 bwl 34 / 32, F₃ bwl 21, V22 bwl 24) the σ = 3
   lines are a small computation with `certify3`. Then Question 3 (§5) for the non-C(7) classes.
