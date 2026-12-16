# Round 51, track `twfam`: a box-free pipeline for W_t (Proposition PQ* and a block automaton), the first type B members decided, partnered and separated, and 28 further members (type A down to 318 letters, type B down to 904) all decided and all separated

No disproof is claimed. Nothing here eliminates E562.

33 members of W_t were tested: the three certified type A words, two type B members, and 28 new members of both types
(the shortest has 318 letters, below m344; the shortest type B one has 904). Every one has exactly the
T(2,5)-partners T = x⁵y² and t = XYYYXyy and no T(2,7)-partner. In every one of the 33 groups G_w, t is separated from
T^{±1} by an explicit SL(2,p) or PSL(2,p) quotient with p ≤ 29; the certificate has 35 lines and all pass the
coordinator verifier.

Everything is relative to the earlier rounds' set-up. The coset space of Γ_P is the core plus the funnels: R45
Proposition F for P = 5, R49 for P = 7 (**external to this round, proved there**). Membership uses R38's keys and the
partner construction is R44 Theorem C.

## 0. Results

| # | Claim | Label |
|---|---|---|
| 1 | **Proposition PQ\*** (§1). Take any letter pair p = a^e₁ b, q = a^e₂ b with e₁, e₂, e₁ − e₂ ≢ 0 (mod P). For every cyclically reduced U, ‖U(p,q)‖ = 2(\|U\| − s(U)) − 4Z. Here s(U) is the number of sign-runs and Z is the number of b-pair cancellations among the PQ\* segments. Those segments are the inner letters of the runs of length ≥ 2 (with value val) and one chain segment per transition between consecutive runs of length ≥ 2. Z = 0 iff no chain segment is ≡ 0. The zero chains are: ℓ ≡ 3, 0, 7 (mod 10) for {1,2} at P = 5; ℓ ≡ 3, 0, 11 (mod 14) for {1,2} at P = 7; ℓ ≡ 5, 0, 9 (mod 14) for {2,3} at P = 7. Same-sign merges never vanish in the full funnels. They can vanish in the inversion funnels (e₁ + e₂ = P). | **proved** (§1); **Lean** core `ACResearch.Round51.TwFamFull`: `seg_table`, `chain_xY`, `chain_yX`, `chainval_xY`, `zero_chain_12_P5`, `zero_chain_12_P7`, `zero_chain_23_P7`, `zero_chain_12_P5_yX`, `shortest_zero_chains`, `inrun_nonzero_full`, `inversion_merge_zero`, `pq_hypotheses` (no sorry, standard axioms); **computed** check: 1,500 random funnel words, formula = exact length in every case (`pqstar`) |
| 2 | **Lemma C (block automaton).** Under L = (x, yx) and R = (yx, y): runs keep their sign; exactly one pair cancels at each (+,−) junction under L and at each (−,+) junction under R; runs only vanish or merge, with no further cancellation; mixed runs never shrink; and the first and last K letters of a long mixed run evolve on their own. So the blocks between consecutive long mixed runs evolve independently, and the b-pair cancellations inside a block can be simulated exactly with markers for the unknown parts. If no reachable state is flagged, Z(U) = Σ_blocks Z_block and ‖U(p,q)‖ ≥ 2(n_min − s\*) − 4·max Σ_blocks max_states Z_block for every funnel word of depth > d₀. This includes zero chains *and their cascades*: this is the cascade bound. | **proved** (§2, the run-image argument) / **computed** (implementation: 11,976 run images, 2,885 random words, 297 walk states, 0 mismatches; 30,920 concrete funnel words of m344, m504, w658 and uB934, exact Z ≤ block bound, 0 violations) |
| 3 | **Box-free pipeline, validated.** `round51_twfam_member.py` decides m344, m504 and w658 in a few seconds each. The core is evaluated exactly, and every funnel ({1,2} and inversion for P = 5; {1,2}, {2,3} and inversion for P = 7) is bounded by the automaton. The (i)-cosets are exactly the four Γ₅-classes Γ·I, Γ·diag(−1,1), Γ·(2,1;1,0), Γ·(−2,−1;−1,0), and there is none for P = 7. This is exactly the certified result of R48 (m344, m504, P = 5), R49 (P = 7) and R50 (w658). The smallest funnel lower bounds are 384 (m344), 540 (m504) and 864 (w658), against the targets 34 and 22 (table §3). | **computed** (`round51_twfam_member.py`); second check: the certified boxes of R48–R50 (same (i)-coset set) and the 27,432 type A concrete words of #2 |
| 4 | **Type II on loxodromic tails (question 2).** For a given member nothing is left: by Proposition F every type II coset is a core coset or lies in a funnel, and #2 bounds every funnel word of every tail, elliptic or loxodromic, folded or not. The R50 type II minima are all core values: 182, 370 (m344, P = 5/7), 250/258, 302 (m504), 270, 474, 714 (w658) all occur in the core lists. A **uniform** Lemma G\* over all members is **open**. The proved part is Lemma Z (§4): an odd zero chain with both flanks of length ≥ 4 costs exactly 4. A cascade can only start from (i) an odd zero chain with a flank of length ≤ 2 or a length-3 flank shared with another zero chain, or (ii) an even zero chain (ℓ ≡ 0 mod 2P) between opposite-sign runs whose facing letters mirror each other (x … \| chain \| … X merges to e₁ − e₁ = 0). Case (ii) can run arbitrarily far in principle; this is where a uniform statement is missing. | **proved** (per member, with #2) / **computed** (core lists) / **open** (uniform) |
| 5 | **Type B, shortened.** u_B (1342 letters, R50) was shortened with R41's shortener (insertions of conjugates of [T^{±1}, g t^{±1} g⁻¹], \|g\| ≤ 4, in [N₁, N₂]) to **uB934**: 934 letters, Whitehead-minimal, ab = (3, 1). Membership was re-checked: w ∈ C₅ and φ(w) ∈ C₅ (R38 keys; R41 `checkW`). | **computed** |
| 6 | **Type B decided.** For u_B and uB934 the pipeline gives exactly the same four Γ₅-classes and no P = 7 class. All funnels are excluded with bounds ≥ 1112 (≥ 1864 for u_B). R44 Theorem C applied to each class gives the partners **exactly T (classes Γ·I, Γ·diag(−1,1)) and t (the other two)**. Each predicted coincidence was checked on the literal word: ψ(w) ∈ C₅ and ψ(t) ~ T^{±1}. These are the first decided type B members. | **computed** (`round51_twfam_member.py`, `round51_twfam_partners.py`; the latter reproduces R48's table for m344, m504 and gives w658's); second check: `bcheck` on 3,488 concrete funnel words of uB934 (P = 5 {1,2} and inv, P = 7 {1,2} and {2,3}), exact Z ≤ block bound, 0 violations |
| 7 | **Type B separated.** In G_{u_B} and G_{uB934}, t is conjugate to neither T nor T^{−1}. The witnesses are transitive actions on 7 points, with images A₇ (u_B) and S₇ (uB934), in which t and T have different cycle types. No action of degree ≤ 6 separates them in either group (all subgroups of index ≤ 6, GAP `LowIndexSubgroupsFpGroup`). No abelian quotient separates in either type: t ≡ T in H₁ for type A and t ≡ T⁻¹ for type B. | **computed**, certificate `certificates/round51_twfam_typeB_sep.txt` passes `round36_coord_sepcheck.py` (2 PERM OK) and `round39_kadj_permcheck.py --order` (2 OK); a second, SL(2,5) separation of uB934 is in #8's certificate; abelian part **Lean** `typeA_ab`, `typeB_ab`, `typeA_char`, `typeB_char` |
| 8 | **28 further members, all decided and all separated.** 25 further members come from random insertion walks of 200 moves each (each move lengthens by ≤ 2). There are 5 each from m344, m504, w658, uB934 and u_B, of lengths 330–1290: 15 of type A and 10 of type B. Three further members come from descents: **m344-descent (322 letters) and m344-descent318 (318 letters)**, type A and shorter than m344 (344), the shortest member this track knew before; and **uB904** (type B, 904 letters). All are Whitehead-minimal. All 28 are standard: exactly the four Γ₅-classes, no P = 7 class, all funnels excluded, partners exactly T and t. **All 33 words** (these 28 plus m344, m504, w658, u_B and uB934) are separated: in each, t is conjugate to neither T nor T⁻¹. The witnesses are SL(2,p) (W ↦ I) or PSL(2,p) (W ↦ −I) representations with tr t ≠ ±tr T, with p ∈ {3, …, 29}, plus two permutation actions. | **computed** (`round51_twfam_scan.py`, `round51_twfam_sl2.py`, 22 s for the first 31); certificate `certificates/round51_twfam_members_sep.txt`: `round36_coord_sepcheck.py` "33 MAT OK, 2 PERM OK, ALL OK"; independent re-check (right-to-left products, each W re-checked as a member): 35/35 OK |
| 9 | **What remains for the whole family** (§6). (a) The (i)-cosets of a single member are now a seconds-long computation. Nothing bounds them uniformly over W_t. (b) Every member tested has the same partner pair {T, t}, so the route can eliminate E562 only through a member w with t ~ T^{±1} in G_w, or a member with a new (i)-coset. Separation is per member: no uniform separating quotient is known, and R41's Conjecture MB predicts none. (c) None of the 33 members has a T(2,7)-partner: no P = 7 (i)-coset at all (core minima 42–82 for the five base words, funnels ≥ 384). (d) Every G_w maps onto Q₁ = ⟨x, y \| T, c₅⟩, because w ≡ c₅^{±1} mod ⟨⟨T⟩⟩. So a finite quotient of Q₁ with t ≠ 1 would separate the whole family at once. But Q₁ has no transitive action of degree 2–12 and no PSL(2,p)-representation for p ≤ 43, as expected if it is trivial. A uniform separating quotient, if one exists, must keep T non-trivial. | **open** / **computed** (GAP `LowIndexSubgroupsFpGroup(Q₁, 12)`: only Q₁ itself; `round51_twfam_sl2.py common 43`: 0 representations) |

## 1. Proposition PQ\*

**Setting.** Ḡ_P = ℤ/P ∗ ℤ/2 = ⟨a⟩ ∗ ⟨b⟩ and ‖g‖ is the cyclic syllable length (2·#b of the cyclic reduction). A
full-funnel coset (R45 Proposition F, R49) is ρ̄ Φ_top S ε, where:
* ε is one of the 8 orderings;
* S ∈ {L, R}\*, with L = (x, yx) and R = (yx, y);
* Φ_top maps x, y to the two Farey words of the top edge, so that its value is ‖U(p,q)‖ with U = S(εw), p = a^e₁ b
  and q = a^e₂ b.

The letter pairs are (e₁, e₂) = (1, 2) for {1,2} (P = 5, 7) and (2, 3) for {2,3} (P = 7). The inversion funnel uses the
words L S′(εw) at (m, m+1), P = 2m + 1 (R50).

**Statement.** Write each letter as a^{lead} b a^{trail}:

  p = a^e₁ b,  q = a^e₂ b,  p⁻¹ = b a^{−e₁},  q⁻¹ = b a^{−e₂}.

Let val x = e₁, val y = e₂, val X = −e₁, val Y = −e₂. The exponent between the b's of consecutive letters u v is
seg(u, v) = trail u + lead v, which equals (`seg_table`):
* 0 if u > 0 > v;
* val v if both are positive;
* val u if both are negative;
* val u + val v if u < 0 < v.

So every (+,−) junction carries b a⁰ b. These s(U)/2 pairs cancel ("round 1") and merge their two neighbours.
Grouping the result gives the PQ\* segments:
* each run of length k ≥ 2 contributes its k − 2 inner letters, each with its own value, all non-zero because
  e₁, e₂ ≢ 0;
* each transition between consecutive runs of length ≥ 2 contributes one *chain segment*. This is the sum of val over
  the last letter of the first run, the one-letter runs in between and the first letter of the next run.

A chain alternates x, Y, x, … or y, X, y, …. An x/Y chain with i x's and j Y's has value i e₁ − j e₂ (`chainval_xY`,
`chain_xY`). The segment count is Σ_{k≥2}(k − 2) + #transitions = \|U\| − s(U). So before any further cancellation
‖U(p,q)‖ = 2(\|U\| − s(U)). Each further b-pair cancellation (a segment ≡ 0, whose two b's cancel and whose neighbours
merge) lowers it by 4, which gives ‖U(p,q)‖ = 2(\|U\| − s(U)) − 4Z. Z = 0 iff no chain segment is ≡ 0, because inner
segments are never 0.

**Zero chains** (`zero_chain_*`, by omega):
* {1,2}, P = 5: ℓ ≡ 3 (x…x), 0 (mixed ends), 7 (Y…Y) (mod 10). The first are xYx and XyX (the involution b, R45
  Lemma ℓ), then ℓ = 7, 10, 13, ….
* {1,2}, P = 7: ℓ ≡ 3, 0, 11 (mod 14).
* {2,3}, P = 7: ℓ ≡ 5, 0, 9 (mod 14). The first are xYxYx and XyXyX.

Same-sign merges 2e₁, e₁ + e₂, 2e₂ are non-zero for every full funnel (`inrun_nonzero_full`). For the inversion pair
e₁ + e₂ = P (`inversion_merge_zero`), so there same-sign merges can vanish, which is R50's PQ caveat.

**Check (computed).** `pqstar` on 1,500 random funnel words (m344 P = 5 {1,2}, P = 7 {1,2} and {2,3}; m504 P = 5 {1,2};
w658 P = 7 {2,3}; \|S\| ≤ 9):
* 1,158 have no zero chain, and the formula is exact in all of them;
* 342 have a zero chain, and in all of them the exact length equals 2(\|U\| − s(U)) − 4Z with Z computed from the
  segment word.

There are 0 mismatches.

## 2. The block automaton (Lemma C) — the cascade bound

**Run images (proved).** Let U be cyclically reduced and op ∈ {L, R}. The images of positive letters are positive
words and those of negative letters are negative.
* Under L (L(x) = x, L(y) = yx, L(X) = X, L(Y) = XY), every image of a positive letter ends with x and every image of
  a negative letter starts with X. So at each (+,−) junction exactly the pair xX cancels. Cancelling a second pair
  would need the original junction to be x|X or y|Y, which is impossible in a reduced word. At (−,+) junctions the
  images meet as X|x, X|y, Y|x or Y|y with the original letters, so nothing cancels.
* Under R (R(x) = yx, R(y) = y, R(X) = XY, R(Y) = Y), every image of a positive letter starts with y and every image
  of a negative letter ends with Y. So exactly the pair Yy cancels at each (−,+) junction and nothing cancels at (+,−)
  junctions.

Hence:
* each run maps to a run of the same sign, minus one end letter. Under L a positive run loses its last letter and a
  negative run its first; under R a positive run loses its first letter and a negative run its last. A run without
  the corresponding junction loses nothing;
* a run that becomes empty lets its two same-sign neighbours merge, with no further cancellation;
* a mixed run u gains #y(u) ≥ 1 (under L) or #x(u) ≥ 1 (under R) letters and loses at most 1, so it never shrinks;
* the first and last K letters of a long mixed run (length > 2K + 1) determine those of its image (`bimage`).

So the cyclic sequence of long mixed runs ('M') is preserved, up to two of them merging when everything between them
vanishes. Each *block*, the run list from one 'M' to the next, evolves on its own. The state space reachable from a
block is finite, for three reasons:
* runs never split, so the number of runs in a block never grows;
* pure runs never grow as pure runs: they either shrink or turn mixed;
* a run that becomes long inside a block is kept there as an 'M' run, whose middle is a GAP marker.

So every run has finitely many representations.

**Exact cancellation inside a block.** The PQ\* segments of a block are known except in the middle of its 'M' runs
(marker GAP) and beyond its two bounding runs (END). `block_reduce` cancels zero segments and merges neighbours,
exactly as the cyclic reduction in ℤ/P ∗ ℤ/2 does. The number of cancellations does not depend on the order. If a
cancellation would need a marker's neighbour, the state is flagged. If no reachable state is flagged, no cancellation
ever reaches the middle of an 'M' run, whose segments are non-zero. Blocks then cancel independently and
Z(U) = Σ_blocks Z_block.

With \|U\| ≥ n_min (the Whitehead-minimal length) and s(U) ≤ s(εw) ≤ s\* (R46 Lemma S(a)) this gives, for every
funnel word of depth > d₀:

  ‖U(p,q)‖ ≥ 2(n_min − s\*) − 4 · max_{S₀, \|S₀\| = d₀} Σ_{blocks of Φ_{S₀}(εw)} max_{reachable states} Z_block.

Here d₀ is the first depth at which every word has an 'M' run. Words of depth ≤ d₀ are evaluated exactly.

* Cascades are part of this. A cascade (a merge of the neighbours of a cancelled zero chain that is again ≡ 0) is
  simulated exactly, and the bound counts it.
* At depth 0 cascades are large: m344's deficit reaches 108 (27 merges). At depth ≥ 2, merges equal zero chains
  (exhaustive for m344 to depth 8). That is why d₀ = 0 or 1 suffices, with K = 3 in all cases but one.
* For w658's P = 7 inversion funnel, K = 3 and d₀ = 0 flag a state, while K = 4 (or d₀ = 2) gives Z ≤ 0.
  `round51_twfam_member.py` tries the refinements (K, d₀) ∈ {(3,0), (4,0), (3,2), (4,2), (5,3)} in order.

**Checks (computed).**
* `bstepcheck 3000 1`: 11,976 abstract run images and merges agree with concrete L, R; on 2,885 random cyclic words
  Σ Z_block equals the exact Z (4 flagged words skipped); 297 states after random walks agree with the concrete runs.
  0 mismatches.
* `bcheck`: every concrete funnel word of depth d₀ < \|S\| ≤ 9 (m344, P = 5), ≤ 8 (m344, P = 7, both tops), ≤ 7 (m504;
  m344 inversion funnel) and ≤ 6 (w658) has exact Z ≤ the block bound. That is 27,432 words, 0 violations and minimum
  slack 0, so the bound is attained. The same holds for uB934 (depth ≤ 6 for P = 5 {1,2} and P = 7 {1,2}, {2,3};
  depth ≤ 5 for the P = 5 inversion funnel): 3,488 words, 0 violations.

## 3. The pipeline and its validation (question 1)

`python3 experiments/round51_twfam_member.py TAG` takes a few seconds per word. Its output is in
`results/round51_twfam_pipeline.txt`.

Each funnel entry has the form "exact min (depth ≤ d₀) / Z bound (depth > d₀) / lower bound". The lower bound is
min(exact min, 2(n_min − s\*) − 4·Z bound).

| word | n, s\* | P = 5 core min, (i)-classes | P = 5 {1,2} | P = 5 inv | P = 7 core min, classes | P = 7 {1,2} | P = 7 {2,3} | P = 7 inv |
|---|---|---|---|---|---|---|---|---|
| m344 | 344, 108 | 34, the 4 classes | 384 / 19 / **384** | 582 / 0 / **472** | 42, none | 384 / 19 / **384** | 464 / 1 / **464** | 582 / 0 / **472** |
| m504 | 504, 144 | 34, the 4 classes | 540 / 32 / **540** | 814 / 0 / **720** | 78, none | 540 / 29 / **540** | 720 / 0 / **720** | 814 / 0 / **720** |
| w658 | 658, 164 | 34, the 4 classes | 988 / 31 / **864** | 1282 / 0 / **988** | 82, none | 988 / 31 / **864** | 976 / 0 / **976** | 1282 / 0 / **988** (K = 4) |
| u_B (type B) | 1342, 294 | 34, the 4 classes | 2096 / 58 / **1864** | 2818 / 0 / **2096** | 62, none | 2096 / 58 / **1864** | 2096 / 0 / **2096** | 2818 / 0 / **2096** |
| uB934 (type B) | 934, 282 | 34, the 4 classes | 1140 / 48 / **1112** | 1394 / 0 / **1304** | 50, none | 1140 / 48 / **1112** | 1304 / 0 / **1304** | 1394 / 0 / **1304** |

The targets are 34 (P = 5) and 22 (P = 7). **Validation.** For m344 and m504 at P = 5, R48 certified every orbit of
the {1,2} box and the slice-0 box, and found the box hits in exactly these four classes. R49 certified the P = 7 boxes,
with 0 hits, and R50 did w658's slice-0 boxes. The pipeline reproduces exactly these (i)-coset sets, with no box. This is
consistent with R48's 463 + 696 box hits, each of which lay in one of the four classes: the frame boxes overlap the
core, while the funnels proper contain no hit.

## 4. Type II on loxodromic tails (question 2)

*Per member (proved, given #2 and Proposition F).* Proposition F puts every coset in the core or in a funnel. R50 §3.1
showed that the type II family, the positive funnel of W′ at a cusp with an involution, consists of such cosets, and
R50 §3.3 put its (i)-cosets in the core or the full funnels. Lemma C bounds every word of every funnel: all depths, all
tails, the elliptic ones and the loxodromic ones. So for each member that the pipeline decides, the type II question is
closed. No folding or tail-by-tail growth is needed. Folding (R50 #9) is visible in the automaton as cycles of the
finite state graph.

The R50 minima confirm this: they lie in the core.
* The end-point minima 182 (m344), 250/258 (m504) and 270 (w658) are core values.
* The internal-node minima 370 (m344, P = 7), 302 (m504, P = 5), 474 and 714 (w658, P = 5/7) are core values too.

All of these occur in the core lists below (**computed**; `core5`/`core7`):

    m344 P5 core: 34×4, 88, 182, 234, 242, 270, 338, ...      m344 P7 core: 42×4, 88×4, 146, 182×4, ..., 370, ...
    m504 P5 core: 34×4, 124, 250, 302, ...                     m504 P7 core: 78×4, 124×4, 186, 258×4, ...
    w658 P5 core: 34×4, 164, 270, 466, 474, ...                w658 P7 core: 82×4, 164×4, 270×4, ..., 714×4, ...

*Uniformly over W_t (open, with the exact obstruction).* The bound of Lemma C is a uniform growth statement over the
whole tree of one member. Making it uniform over all members needs a member-independent bound on Z. The local part is
proved.

**Lemma Z (proved).** Suppose every zero chain of U is odd, and each of its two flanking runs (necessarily of the same
sign: an x/Y chain of odd length starts and ends with x) has length ≥ 4, or length 3 with a non-zero chain on its far
side. Then Z equals the number of zero chains. Proof: cancelling a zero chain merges the two inner segments next to it,
one from each flank. These are same-sign values 2e₁, e₁ + e₂ or 2e₂, non-zero in the full funnels (`seg_table`,
`inrun_nonzero_full`). By the length condition no inner segment is merged twice, so no cascade starts.

The only configurations that can cascade are:
* (i) an odd zero chain with a flank of length ≤ 2, where the neighbour is then another chain segment;
* (i′) a run of length 3 between two zero chains. Its single inner segment is merged twice, giving a sum of three
  same-sign values, which can vanish: x + y + y = 1 + 2 + 2 ≡ 0 at P = 5;
* (ii) an even zero chain (ℓ ≡ 0 mod 2P: 10 at P = 5, 14 at P = 7) between runs of opposite sign. Its neighbours have
  values val u + val v with u > 0 > v, which is 0 exactly when the facing letters mirror each other (x|…|X or y|…|Y),
  and the cascade continues while the flanks keep mirroring.

Case (ii) can be arbitrarily long in principle (flanks …x^k | chain | X^k…). Nothing in the definition of W_t excludes
it, so a uniform statement must either control the mirror flanks or be per member.

Observed so far:
* for m344, exhaustively to depth 8, only xYx and XyX chains occur;
* there, short flanks (length ≤ 3) next to zero chains occur at every depth in a few words, but merges equal zero
  chains at every depth ≥ 2 (no extra merges);
* there, case (ii) never occurs;
* for all 33 members, the automaton leaves no uncontrolled cascade after refinement.

## 5. Type B and new members (question 3)

**Shortening (computed).** `round41_twfam_shorten.c` uses R41's 636 commutators [T^{±1}, g t^{±1} g⁻¹] (\|g\| ≤ 4, all
rotations: 23,096 insertables), which lie in [N₁, N₂] ⊆ N₁ ∩ N₂, so membership is preserved. Greedy runs took
1342 → 1142 and annealing (max loss 6) took that to **934**. A 3-minute anneal from 934 (max loss 6, seed 2) found
nothing shorter. A 6-minute anneal with max loss 8 (seed 3) reached **uB904**. uB904 is standard: s\* = 270, funnels
≥ 1088, P = 7 core minimum 50, partners T and t. It is separated by a PSL(2,5) representation. The word is in
`results/round51_twfam_uB904.txt`.
uB934 is Whitehead-minimal, has ab = (3, 1), and lies in C₅ with φ(uB934) ∈ C₅ (R38 `fullkey` and R41 `checkW`). The
word is in `results/round51_twfam_uB934.txt`.

**Partners (computed).** `round51_twfam_partners.py` is R48's partner script with the word as an argument. For u_B and
uB934 the four classes give:

| class | ε | u = M·ab w | u₀ | k | partner | ψ(w) ∈ C₅ (literal) | ψ(t) ~ T^{±1} |
|---|---|---|---|---|---|---|---|
| Γ·I | +1 | (3, 1) | (−2, 1) | 1 | XXXXXYY ~ T⁻¹ | True | True |
| Γ·diag(−1,1) | −1 | (−3, 1) | (2, 1) | 0 | XXXXXYY | True | True |
| Γ·(2,1;1,0) | −1 | (7, 3) | (7, 3) | 0 | XYYYXyy = t | True | True |
| Γ·(−2,−1;−1,0) | +1 | (−7, −3) | (−7, −3) | 0 | XYYYXyy | True | True |

So the T(2,5)-partners of both type B members are exactly T and t, as for type A. The ε's and u₀'s differ from type A
(Γ·I has u₀ = (−2, 1), k = 1). There are no T(2,7)-partners.

**Separation (computed, certified).** `certificates/round51_twfam_typeB_sep.txt` has one line per group:
* u_B: x acts as the 7-cycle (0 1 4 3 6 5 2), image A₇. Cycle types: t {2², 3}, T {1, 2, 4}.
* uB934: image S₇. Cycle types: t {1³, 4}, T {1², 2, 3}.

`round36_coord_sepcheck.py` reports "2 PERM OK, ALL OK" and `round39_kadj_permcheck.py --order` reports "lines OK 2".
For both groups, all subgroups of index 2–6 were tried and none separates.

**Member scan (computed).** `round51_twfam_scan.py` performs random insertion walks in which each accepted move
lengthens the word by at most 2. It took 200 moves from each of m344, m504, w658, uB934 and u_B, sampling every 40
moves.

| base | sampled lengths | type | result |
|---|---|---|---|
| m344 | 344, 338, 334, 330, 334 | A | all standard |
| m504 | 516, 514, 522, 514, 486 | A | all standard |
| w658 | 570, 552, 548, 544, 524 | A | all standard |
| uB934 | 940, 946, 950, 938, 936 | B | all standard |
| u_B | 1290, 1246, …, 1162 | B | all standard |

"Standard" means: exactly the four Γ₅-classes, no Γ₇-class, all funnels excluded, and partners exactly T and t with
the literal checks. In all, 25 of the 25 members are standard. The words are in `results/round51_twfam_members.txt`.

**Descent (computed).** `round51_twfam_scan.py descend` takes one walk of 4,000 accepted moves (max loss 2, seed 7)
from m344 and keeps the shortest member seen. It reaches **m344-descent, 322 letters**: type A, Whitehead-minimal, a
member by R38's keys. It is standard: the four classes, no P = 7 class, funnel lower bound 368, partners T and t.

R41's C shortener, annealing from it with max loss 6 (seed 11), reached **m344-descent318, 318 letters** within about
3 minutes and then plateaued. That member is also standard: s\* = 100, P = 5 funnels ≥ 356 and ≥ 436, P = 7 core
minimum 58, partners T and t. It is a member by R38's keys and R41's `checkW`, and is in
`results/round51_twfam_A318.txt` and `results/round51_twfam_pipeline.txt`. These members and the 330-letter scan
member are all shorter than m344 (344 letters), the shortest member used in earlier rounds. The same walk from
uB934 (seed 8) was stopped after 7 minutes without output. The shortest type B member is uB904 (above).

**Every member separated (computed, certified).** `round51_twfam_sl2.py` enumerates the trace triples
(tr A, tr B, tr AB) ∈ F_p³, builds one pair A, B ∈ SL(2,p) per triple and keeps it if:
* w(A, B) = I and tr t ≠ tr T; this is a representation into SL(2,p);
* or w(A, B) = −I and tr t ≠ ±tr T; this is a representation into PSL(2,p), and the matrices are SL(2,p) lifts.

Conjugate elements have equal traces (up to sign in PSL), and T⁻¹ has the trace of T, so either case separates t from
T^{±1}. For each of the 33 words the search finds a witness, in 22 seconds for the first 31. The first prime found, by
number of words:

| p | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 |
|---|---|---|---|---|---|---|---|---|---|
| words | 2 | 6 | 11 | 5 | 1 | 3 | 3 | 1 | 1 |

GAP's low-index search is slower and weaker here:
* m344-descent needs degree 8 (image of order 336);
* uB934's scan member #5 (936 letters) has no separating action up to degree 7, while SL(2,19) separates it;
* w658's member #5 separates in degree 5 (S₅).

`certificates/round51_twfam_members_sep.txt` has 33 MAT lines and 2 PERM lines:
* `round36_coord_sepcheck.py`: "33 MAT OK, 2 PERM OK, ALL OK";
* `round39_kadj_permcheck.py --order`: the 2 PERM lines OK;
* an independent re-check (products taken right to left, det 1, W ↦ ±I, traces, and every W re-checked as a member of
  W_t with R38's keys): 35 of 35 OK.

## 6. What remains for the whole family

1. **Deciding the (i)-cosets of a member** is now a finite computation that runs in seconds, with no boxes. It uses:
   * Proposition F (R45/R49);
   * PQ\* (proved, with a Lean core);
   * Lemma C (proved; the implementation is checked);
   * a finite exploration.

   It can fail for a member only if some state stays flagged under all refinements or a funnel bound reaches the target.
   Neither happened for the 33 words run. Nothing makes it uniform over W_t (§4).
2. **The partners** are {T, t} for every member tested, of both types. The partner construction depends only on the
   class and on ab w, while the class set must be computed per member.
3. **The route can eliminate E562 only through a member w with t ~ T^{±1} in G_w**, or a member with a new (i)-coset
   whose pair no quotient separates. This needs a proof of conjugacy in a specific one-relator group, which no search here can
   supply.
   * All 33 members tested are separated, each by a small SL(2,p)/PSL(2,p) quotient (p ≤ 29).
   * The separating prime varies from member to member, and no uniform separating quotient is known. R41's Conjecture
     MB predicts none.
   * A uniform separation would have to come from a common quotient of all G_w. One exists:
     Q₁ = ⟨x, y | T, c₅⟩ = G_w/⟨⟨T⟩⟩ for every member, since w ≡ c₅^{±1} mod ⟨⟨T⟩⟩. In Q₁, T = 1, so a finite quotient
     of Q₁ with t ≠ 1 would separate the whole family.
   * Q₁ has no subgroup of index 2–12 (GAP `LowIndexSubgroupsFpGroup`) and no PSL(2,p)-representation for p ≤ 43
     (`round51_twfam_sl2.py common 43`: 0 trace triples with T, c₅ ↦ ±I) (**computed**). A 2-minute coset enumeration
     of the trivial subgroup did not finish. All of this is consistent with Q₁ being trivial, as it is when (T, c₅) is a
     balanced presentation of the trivial group.
   * G_w/⟨⟨t⟩⟩ is the same group: φ(t) ~ T⁻¹ and φ(w) ∈ C₅ give G_w/⟨⟨t⟩⟩ ≅ F₂/⟨⟨φ(w), T⟩⟩ = Q₁.
   * So a uniform separating quotient, if any, must keep both T ≠ 1 and t ≠ 1.
   * To serve a whole insertion-walk component, it must also kill the inserted commutators [T^{±1}, g t^{±1} g⁻¹]. In a
     finite simple quotient this forces many conjugates of the image of t into the centraliser of the image of T.
     None of the 33 quotients found does this (§8). This is the precise form of R41's Conjecture MB to attack.
4. **T(2,7)**: none of the 33 members has any P = 7 (i)-coset. For the five base words the core minima are 42–82 and
   the funnel bounds are ≥ 384, against a target of 22.

## 7. Limits

* The funnel decisions are computer-assisted proofs. The reduction (PQ\*, Lemma C, Proposition F) is argued, but the
  exploration of the finite state graph and the exact evaluations at depth ≤ d₀ are trusted to
  `round51_twfam_fullfsm.py`. The independent checks are bstepcheck, bcheck (including uB934, results file) and
  agreement with R48–R50's certified boxes for the three type A words. For type B no box exists to compare with. A C
  re-implementation or a Lean formalisation of the automaton was not done.
* Lemma C uses s(U) ≤ s(εw) (R46 Lemma S(a)) and \|U\| ≥ n_min. The latter is used as the Whitehead-minimal length,
  which this round's patch now takes explicitly (`wmin`). All words run were Whitehead-minimal anyway.
* The SL(2,p) search tries one pair per trace triple. It is a search for witnesses, not an enumeration of all
  representations, so "first prime" is the first prime at which this search succeeds.
* The scan is local: walks of a few hundred to a few thousand moves around five base words. It says nothing about
  members far from them.
* Q₁: membership of w ∈ C₅ means that w is conjugate to c₅^{±1} modulo ⟨⟨T⟩⟩ (R38 Lemma K keys, R41's congruences).
  Hence G_w/⟨⟨T⟩⟩ = Q₁ is **proved** given that reading of C₅. About Q₁ only the negative searches above were run.

## 8. Leads for Round 52

1. **Uniform separation, now narrowed.** Q₁ = ⟨x, y | x⁵y², c₅⟩ is a quotient of every G_w and looks trivial (§6).
   The other natural common quotient is the same group: φ(t) = YXXXXXY ~ T⁻¹ (**computed**) and φ(w) ∈ C₅, so
   G_w/⟨⟨t⟩⟩ ≅ F₂/⟨⟨φ(w), T⟩⟩ = Q₁, with T ↦ φ(T). If Q₁ is trivial, any uniform separating quotient has both T, t ≠ 1
   and must
   kill the insertable commutators [T^{±1}, g t^{±1} g⁻¹]. A quotient that kills them and one member kills every member
   reachable from it by insertion walks. None of the 33 MAT quotients of `certificates/round51_twfam_members_sep.txt`
   does this: each kills at most 224 of the 636 (**computed**, `round51_twfam_sl2.py killcheck certificates/round51_twfam_members_sep.txt INS`). They also use 9 different primes. Both
   facts point to Conjecture MB.
2. **A uniform Lemma Z.** Close cases (i), (i′) and (ii) of §4: show that mirror flanks around even zero chains cannot occur
   at depth ≥ 2, or bound their length by s\*. That would make the funnel exclusion uniform over W_t, leaving only the
   finite core per member.
3. **Shorter members.** Insertion walks go below m344 (318 letters) and below uB934 (904). Run longer descents, with a C version of the walk.
   Shorter members give smaller G_w, where the conjugacy t ~ T^{±1} could be attacked directly, for example by a
   bounded search for g with g t g⁻¹ T^{∓1} ∈ ⟨⟨w⟩⟩. With every tested member separated, that is the only elimination
   route left.

## 9. Reproduction

    cd experiments
    python3 round51_twfam_member.py m344            # likewise m504, w658,
    python3 round51_twfam_member.py FILE:../results/round51_twfam_uB934.txt
    python3 round51_twfam_member.py FILE:../results/round51_twfam_uB1342.txt
    python3 round51_twfam_member.py FILE:../results/round51_twfam_A318.txt
    python3 round51_twfam_member.py FILE:../results/round51_twfam_uB904.txt
    python3 round51_twfam_partners.py m344 m504 w658 FILE:../results/round51_twfam_uB1342.txt FILE:../results/round51_twfam_uB934.txt
    python3 round51_twfam_fullfsm.py pqstar m344 5 12 300 1        # and the other four pqstar lines of results/round51_twfam_checks.txt
    python3 round51_twfam_fullfsm.py bstepcheck 3000 1
    python3 round51_twfam_fullfsm.py bcheck m344 5 12 9            # etc., see results/round51_twfam_checks.txt (minutes)
    python3 round41_twfam_mkins.py xxxxxyy XYYYXyy 4 > /tmp/ins4.txt   # R41's insertables (636 commutators)
    python3 round51_twfam_scan.py /tmp/ins4.txt 51 200 40 2 /tmp/words.txt m344 m504 w658 FILE:../results/round51_twfam_uB934.txt FILE:../results/round51_twfam_uB1342.txt
    python3 round51_twfam_scan.py descend /tmp/ins4.txt 7 4000 2 /tmp/desc.txt m344
    python3 round51_twfam_sl2.py WORDFILE CLS 47 1                  # per word; WORDFILE: the word on one line
    python3 round51_twfam_sl2.py common 43                          # Q1 = <x, y | T, c5>: 0 PSL(2,p)-representations
    python3 round51_twfam_sl2.py killcheck ../certificates/round51_twfam_members_sep.txt /tmp/ins4.txt
    gap -q -o 2g round51_twfam_q1.g < /dev/null                     # Q1: no subgroup of index 2..12 (results/round51_twfam_q1.txt)
    python3 round51_twfam_lowindex.py ../results/round51_twfam_uB934.txt twfam51_uB934 2 7 1 > /tmp/li.g; gap -q -o 2g /tmp/li.g < /dev/null
    cd ..; python3 experiments/round36_coord_sepcheck.py certificates/round51_twfam_typeB_sep.txt
    python3 experiments/round36_coord_sepcheck.py certificates/round51_twfam_members_sep.txt
    python3 experiments/round39_kadj_permcheck.py certificates/round51_twfam_typeB_sep.txt --order
    (lean) lake env lean ACResearch/Round51/TwFamFull.lean           # output: results/round51_twfam_lean_axioms.txt

The shortening uses R41's tool: `gcc -O2 -o shorten experiments/round41_twfam_shorten.c`, then
`(cat uB.txt; cat ins4.txt) | ./shorten 6000 6 1 best.txt` (greedy run: max loss 0). The 318-letter member came from
`(cat A322.txt; cat ins4.txt) | ./shorten 200000 6 11 best.txt`, where A322.txt holds the m344-descent word of
`results/round51_twfam_members.txt`; it was stopped at the plateau. uB904 came from
`(cat uB934.txt; cat ins4.txt) | ./shorten 200000 8 3 best.txt` under a 360-second timeout. The random walks use Python's
`random.Random(seed)`, so the scan words reproduce exactly only under the same Python version. The words themselves are
in `results/round51_twfam_members.txt`.

## 10. Files

* `experiments/round51_twfam_fullfsm.py` — PQ\*, the block automaton, the checks (`pqstar`, `bfsm`, `bcheck`,
  `bstepcheck`; the older window automaton `fsm`/`stepcheck` is kept for reference).
* `experiments/round51_twfam_member.py` — the box-free pipeline for one word.
* `experiments/round51_twfam_partners.py` — R48's partner construction for any member.
* `experiments/round51_twfam_scan.py` — insertion walks, the member scan and the descent.
* `experiments/round51_twfam_sl2.py` — SL(2,p)/PSL(2,p) separation search, output in MAT format.
* `experiments/round51_twfam_lowindex.py` — GAP low-index separation search, output in PERM format.
* `experiments/round51_twfam_q1.g` — GAP: the common quotient Q₁ = ⟨x, y | T, c₅⟩ has no subgroup of index 2–12.
* `results/round51_twfam_q1.txt` — Q₁ (GAP and PSL(2,p), p ≤ 43) and the insertable-commutator test of the 33 quotients.
* `results/round51_twfam_pipeline.txt` — the pipeline on m344, m504, w658, u_B and uB934, plus the partners.
* `results/round51_twfam_checks.txt` — pqstar, bstepcheck and bcheck (three type A words and uB934).
* `results/round51_twfam_members.txt` — the 25 scan members and the three descent members (322, 318, uB904), with logs.
* `results/round51_twfam_A318.txt` and `results/round51_twfam_uB904.txt` — the shortest type A and type B members (one word each, FILE: format).
* `results/round51_twfam_uB934.txt` and `results/round51_twfam_uB1342.txt` — the two type B words.
* `results/round51_twfam_lean_axioms.txt` — output of the Lean file.
* `certificates/round51_twfam_typeB_sep.txt` — PERM separations (u_B, A₇; uB934, S₇).
* `certificates/round51_twfam_members_sep.txt` — 33 MAT and 2 PERM separations, one or more for every member run.
* `lean/ACResearch/Round51/TwFamFull.lean` — 16 theorems, no sorry, no native_decide.
