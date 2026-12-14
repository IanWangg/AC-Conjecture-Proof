# Research round 35

2026-12-14. This is the twelfth disproof-directed round ([plan](round-35-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. **No disproof of the ordinary or stable Andrews–Curtis conjecture was found.**

The round settled five things:
- **Chirality at larger bounds: everything the engines produce is refuted again, now at bounds no earlier round reached.**
  - The metabelian-cover test of Round 34 (Proposition 1) is now a filter stage in the bridge pipeline, run on a greedy cover of the open candidates.
  - V20b at partner WL ≤ 21, |u| ≤ 24: all 21,963 candidates that survive Round 32's filter are refuted. V22 at family length 3 (first run): all 14,267 FL2+FL3 candidates are refuted. E(5), E(6), E(7), FL1-open with end words ≤ 30: all 427 OPEN1 halves are refuted.
  - No half passed every filter, so no conjugacy was decided positively and no candidate was eliminated.
- **The closures that close do not stabilise in the relator bound, and the missing bridge lemma is now a precise statement.**
  - E562's grid closes at every bound up to (bwl 28, L 34) and (bwl 30, L 32), with nothing outside D, but the class count grows ×4–6 per +2 in bwl. WL peaks are necessary (excess ≤ 4 observed).
  - Theorem R reduces Ŝ(U) = D to a *local peak-reduction property* plus a consistent closure of a low region. Its combinatorial core is in Lean. The property itself is open.
  - E334's depth-4 loop is now an explicit 163-move AC certificate with automorphism matrix [[−7,−6],[13,11]] ∉ D, which checks the loop-to-certificate pipeline end to end.
  - A new cross-family test (Lemma D across components) finds 0 connections. All 673 undecided cases of V22, V20a, V20b and U₁₈ᵃ are separated by finite quotients. **F₃ has 63 open cases**; a connection there would eliminate F₃.
- **Uniform statements for families.**
  - Lemma H (Lean): the hub x^{k+1}yx^{−k}y^{−4} is no escape route for any k. This settles 9 of Round 34's 10 HUBOPEN cases by one argument.
  - (E_n) holds on the T(2,2n−1) side of E(n) for every n ≥ 4 (proved); the T(2,5) side is computed for n ≤ 18.
  - 38 of the 44 undecided census classes are non-trivial groups. C1 and C2, the two order-12 classes left, have no PSL(2,F) image over any field; if either is the trivial group it is a new candidate.
- **Tower levels.** Level 3 of L24_53 is one Lean theorem, so level 3 is closed in Lean for every listed orbit. For u′ and 7 other root coordinates, level m is closed by the coordinate route iff q has finite order in H_m = ⟨p, q | p²qp⁻² = q², (p⁻¹q)^m⟩ (proved). For m = 4 this is open, and no solvable quotient can decide it.
- **Stable route: the cover heuristic is a theorem.**
  - Theorem 1.3 (modulo external theorems, one of them flagged for re-checking): a special polyhedron is stably AC-trivial iff its 3-deformation class contains a P′ whose orbifold group Γ(P′) is (ℤ/2)^{*tw(P′)}.
  - About 63,000 low-twist members of the candidate components fail this criterion within the caps; in B³'s component at cap 4, 844 of 910 low-twist classes meet it. These are bounds, not invariants.

## Track reports

| Track | Result |
| --- | --- |
| [Chirality at larger bounds](round-35-scale.md) | **Computed (pipeline)**: engine → distinct halves → index ≤ 9 (Sims, once per relator) → SL(2,p) → metabelian covers on a greedy cover (Proposition 1; new driver `round35_scale_metadrv.py` routes fibred and ascending relators, fixes the singular-Φ crash) → second cover pass. **Computed (bounds), each refutation a checked certificate**: V20b λ = 21, ℓ = 24: the engine reproduces Round 32's 93,704 candidates at p ≤ 31; 21,963 survive Round 32's S_n ≤ 6, SL(2,p ≤ 61) filter (35,522 halves on 180 relators); refuted by index ≤ 9 (20,610), SL(2,p), 67 ≤ p ≤ 113 (304), metabelian (1049); **0 survivors**. V22 FL3 (first run, λ 21, ℓ 24, middle relators with \|s\| ≤ 28): 14,267 candidates, 18,768 halves; index ≤ 9 (12,033), metabelian (2230), degree-10 (4); **0 survivors**. E(5)–E(7) FL1-open (end words ≤ 30): 413 / 11 / 3 OPEN1 halves, all refuted (273 permutation, 154 metabelian). **Not done**: FL1-open with end words 31–34, E562 at partner WL 28, FL3 for V20b and F₃; the 71,741 V20b candidates removed by the engine's SL(2,p ≤ 61) filter are not certified. |
| [Closure, cycles and a bridge-lemma framework](round-35-closure.md) | **Computed**: `round35_closure_open.cpp` (exact incremental Whitehead canonicaliser with every stabiliser matrix re-checked, WL prefilter, signatures, cross-component family test `--famtest`, chain export); regression identical to Rounds 33 and 34; all three positive controls (E334 escape 1, E977 seeded at cap 34, and a FAMESC on E334's loop states). **Computed + verified**: E334's loop as a 163-move certificate (3188 elementary), matrix [[−7,−6],[13,11]]. **Computed (bounds)**: E562 grid bwl 22–28 × L 26–34 and bwl 30 / L 32 closes everywhere (59,734 nodes, 19,086 classes, 589.6 million family-test triples at bwl 30), no element outside D; classes 26 / 108 / 715 / 3733 / 19,086 for bwl 22 / 24 / 26 / 28 / 30; low layers stabilise (WL ≤ 26 identical at bwl 28 and 30); WL peaks necessary, excess ≤ 4; frame rigidity F μ(Stab W) F⁻¹ ⊆ D for every class. **Proved per case**: cross-family test, 673 / 673 cases of V22, V20a, V20b, U₁₈ᵃ separated (one by an index-9 coset action onto S₉). **Open**: F₃, 63 of 76 cases (13 separated, 3 not separated by the list, 60 not reached). **Proved**: Proposition A (labelling criterion for Ŝ = D); Theorem R (PR(c, c₀) plus a consistent exhaustive closure of c ≤ c₀ implies Ŝ(U) = D). **Lean**: `ACResearch.Round35.ClosurePeak.peak_reduction`, `label_eq_of_peakReduction`. **Computed**: non-closing classes (U₁₈ᵃ, V20b, F₃) are blocked by torus re-entry, not by growth of non-torus relators. |
| [Uniform family theorems](round-35-family.md) | **Lean** (`Round35.FamilyHub.hub_sep`, `hub_not_conj`): Lemma H, in ⟨x,y \| x^{k+1}yx^{−k}y^{−4}⟩ the family partner xy⁻¹xy⁻⁶ is conjugate to none of the three Lemma-S partners (or their inverses), for every k ≥ 1; the proof is an explicit SL(2,ℂ) representation with Y⁵ = −1 and a trace inequality. 600 SL(2,p) certificates (k ≤ 200). **Proved**: (E_n) on the T(2,2n−1) side for every n ≥ 4 (4 Ḡ-solutions, two T(2,·) junction partners with reflections ρ_W and (1,0,3,−1), both in D; no T(m ≥ 3,·) junction); uniform symbolic analysis plus exact enumeration (n ≤ 60, resp. 32) and a hand χ-lift. **Computed**: T(2,5) side for n = 4–18. **Proved per class**: 38 of 44 undecided census classes are non-trivial (PSL(2,ℓ) images, ℓ ≤ 172,171). **Proved / computed**: C1 = (x⁴yx⁻³y, xy⁷xy⁻⁴), C2 = (x⁵yx⁻²y, xy⁷xy⁻⁶) are perfect with no PSL(2,F) image (exact resultant 1), no quotient onto a list of simple groups, no subgroup of index ≤ 18 (C1), ≤ 17 (C2). **Proved**: Theorem E reduces to b^{10} central in an explicit quotient L; in every irreducible SL(2,ℂ) representation of L, b has projective order 5. |
| [Tower levels](round-35-levels.md) | **Lean** (`Round35.LevelsL2453L3.level3_L2453`, `level3_L2453_Q`): level 3 of L24_53 for every surjection with φ(R)³ = 1; the two Britton facts as products of 3 and 6 conjugates of u′^{±1} (`d1_ok`, `d2_ok`), q⁷ = 1 in H₃ from a 637-atom derivation (`h3_q7`), Baumslag's argument (`baumslag7`), and a wrapper `level_of_coordinate`. **Proved**: chain-amalgam theorem (Thm 2.1/2.2) and Cor 2.3, ⟨x,y \| u′, R^m⟩ is cyclic iff q has finite order in H_m; Prop 2.5, ord q = ∞ in H_m iff BS(1,2) embeds in a one-relator product. **Computed**: H₄^ab = ℤ/4; the solvable residual of H₄ is perfect, so solvable quotients cannot show ord q = ∞; no quotient onto 30 small simple groups. Width scan of 12,256 cap-24 coordinates × 8 towers: R always has width 2. 8 root coordinates (2 for L20_5, 6 for L24_53) satisfy Cor 2.3 verbatim; m = 4, 5, 6 undecided. |
| [Orbifolds and the cover criterion](round-35-stable.md) | **Proved (modulo Perelman, Hempel, Meeks–Yau, Livesay / Dinkelbach–Leeb, Illman, Wright; the equivariant loop theorem for an orientation-reversing involution flagged for re-checking)**: Theorem 1.3, if π₁(P̃) is free and H₂(P̃) = 0 then O(P) ≅ ♮^{tw} cone(RP²) ♮ V_{1−χ(P)}; for contractible P, P is stably AC-trivial. Corollary 1.4, a polyhedron is stably trivial iff its class contains P′ with Γ(P′) ≅ (ℤ/2)^{*tw(P′)}. Falsification test on 768 test-set polyhedra: 0 contradictions. **Computed (bounds)**: in C4 (caps 10, 11), R107small, R137small, U₁₈ᵃsmall (12), V20csmall (13), V22small (15), E562small (21) and time-limited V20a, V20b, F₈, E562 runs: no tw = 1 member, none of 14,672 tw = 2 members has π₁(P̃) ≅ ℤ, none of 48,330 tw = 3 members meets the criterion (exact Hom counts or GAP certificates). B³ at cap 4: 844 / 910 (tw ≤ 2) and ≥ 447 / 750 (tw = 3) meet it. **Proved**: Prop 3.1, twisted-sector sums S_{A,G} are 3-deformation invariants equal to Z_A/\|G\| on simply connected polyhedra. **Open**: the four Ver₁₂⁺/p3 patterns, rank 7. |

## Coordinator checks

- **scale.**
  - All certificates were rerun with the Round 31 to 34 checkers. Permutation: V20b 16,769, V22 FL3 8317, E(5)–E(7) 273, all valid. SL(2,p): V20b 229 valid. Metabelian: all 1855 lines valid under both the Python checker (mode `both`) and the GAP checker.
  - An own coverage matcher (own canonical forms, own application of α, with α(Wc) ~ u checked on every line) finds a certified half for 21,963 / 21,963 V20b candidates and 14,267 / 14,267 V22 FL2+FL3 candidates, and covers 427 / 427 distinct E(5)–E(7) OPEN1 halves.
- **closure.**
  - `round24_coordinator_acverify.py` on `certificates/round35_closure_e334_loop.json`: ok, 163 moves, peak total length 519. `round24_coordinator_chirality_replay.py` on the elementary file: OK, 3188 moves, matrix [[−7,−6],[13,11]], 0 failures.
  - `ClosurePeak.lean` recompiled; both theorems use only propext, Classical.choice and Quot.sound.
  - An own permutation checker (own deduplication of the FAMOPEN lines, own permutation parser; it checks W(a,b) = 1 and that neither v nor v⁻¹ is conjugate to u in ⟨a,b⟩) confirms 672 list separations plus U₁₈ᵃ case 51 (index-9 action, ⟨a,b⟩ = S₉): 673 / 673. It also confirms F₃'s 13. W(a,b) = 1 held in every case, which also confirms the mapping from case numbers to FAMOPEN lines.
- **family.**
  - `FamilyHub.lean` recompiled (standard axioms). Its definitions match the hub and the three Lemma-S partners of Round 34, and the statements are for all k ≥ 1.
  - `round32_conj_sl2check.py` on the 600 hub certificates: 600 valid.
  - An own check of the 38 census PSL(2,ℓ) certificates (ℓ prime, det 1, both relators map to ±I, [X,Y] ≠ ±I): 38 / 38 valid. The 38 classes are exactly 38 of the 44 undecided classes of `results/round34_e562_census.txt`; the remaining six are C1, C2 and four order-0 classes.
- **levels.**
  - `LevelsL2453L3.lean` built. `level3_L2453`, `level3_L2453_Q`, `level_of_coordinate`, `cyc_L2453` and `h3_q7` use the standard axioms; `baumslag7` uses propext only. No sorry, no native_decide. `R2453` is the L24_53 word.
  - An own replay of `certificates/round35_levels_L2453_m3_derivations.json`: the products of the 3, 6 and 637 conjugates freely reduce to p²qp⁻²q⁻², wRw⁻¹(p⁻¹q)⁻¹ and q⁷ (with the H₃ relators).
- **stable.**
  - `round35_stable_homcount.cpp` rebuilt; the A₅ run on the 168 tw = 2 classes of C4 cap 10 gives the same histogram as the track.
  - An independent GAP count (Tietze-simplified presentation; Σ over subgroup classes H of \|GQuotients(Γ,H)\|·\|Aut H\|·[A₅ : N(H)]) gives \|Hom(Γ, A₅)\| = 2056, 2056, 2056, 2056, 2056, 2056, 1576 for seven members, equal to homcount. All values lie in {1336, 1576, 2056}, never 256 = \|Hom(D∞, A₅)\|, so no tw = 2 member of C4 cap 10 has Γ ≅ (ℤ/2)∗(ℤ/2).
  - Theorem 1.3 was read at the level of its structure: (ℤ/2)^{*tw} ⇒ π₁(P̃) free of rank tw − 1, and χ(P̃) = 2 − tw for contractible P gives H₂(P̃) = 0. Consistent. The external inputs were not re-checked.
- **Not rerun:**
  - the fl3/fl4 candidate generation and the 71,741 V20b candidates removed by the engine filter;
  - the E562 grid, the higher-cap seeding runs and the cross-family enumeration itself (the regression and the three positive controls are the checks);
  - the (E_n) uniform analysis, the C1 / C2 resultant and simple-group screens, the Theorem E reductions;
  - the level width and root scans and the H₄ computations;
  - the low-twist runs on the other candidate components, and the localisation computations.

## Corrections and clarifications to Round 34

- **HUBOPEN cases.** Round 34 separated its 10 non-torus HUBOPEN cases by four unrelated finite quotients. Nine of them (the hub x^{k+1}yx^{−k}y^{−4} in V22, V20b, F₃ at k = 6, 5, 3) are now settled by Lemma H, uniformly in k ([family §1](round-35-family.md)). The tenth (F₃, hub x⁶y²xy²) still rests on its A₅ quotient.
- **The 93,704 V20b candidates.** Round 34 listed "V20b at partner WL ≤ 21 (93,704 FL2 candidates, never processed)". That is the count after the engine's SL(2,p ≤ 31) filter. Round 32's standard filter (S_n, n ≤ 6, SL(2,p ≤ 61)) leaves 21,963, and these are the candidates refuted here. The other 71,741 are removed by a computed necessary condition, not by certificates ([scale §2](round-35-scale.md)).
- **π₁ of the orientation double cover.** Round 34 found π₁(P̃) ≅ ℤ on 60 / 60 *tested* tw = 2 classes of B³'s component. At cap 4, 66 of the 910 low-twist B³ classes do not meet the criterion, so "π₁(P̃) free" is not a 3-deformation invariant. Only Γ(P) is (a T-invariant) ([stable §5](round-35-stable.md)).

## What is now ruled out, and what is left

- **Chirality** (ordinary route).
  - Refuted, inside their bounds: every FL2 candidate of V20b at partner WL ≤ 21, |u| ≤ 24 (after Round 32's filter); every FL2 and FL3 candidate of V22 at λ 21, ℓ 24; every FL1-open half of E(5)–E(7) with end words ≤ 30. With Rounds 32–34 this covers every chain the seed-to-seed and FL1-open engines have produced.
  - Loops through a family met twice: none of the 673 cases of V22, V20a, V20b and U₁₈ᵃ gives an element of Ŝ. E562 has no such case (frame rigidity). **F₃ has 63 open cases.**
  - No candidate was eliminated, and nothing shows Ŝ(U) finite. The bounds that still apply:
    - FL1-open with end words > 30 for all candidates; E562 at partner WL 28; FL3 for V20b and F₃; FL2 and teleports for E(5)–E(7);
    - E562 at bwl ≥ 32, or bwl 30 at L ≥ 34; V20a, V22 at bwl ≥ 26; V20c at L ≥ 28;
    - U₁₈ᵃ, V20b and F₃ closures, which are blocked by torus re-entry.
  - The finiteness side now has a precise target: a complexity c with the local peak-reduction property PR(c, c₀) (Theorem R). E562's data rules out the simplest WL-led complexity, but it is consistent with a peak reduction with additive slack ≤ 4.
  - New candidates: none. C1 and C2 would be new order-12 candidates if their groups are trivial.
- **Quotients of AK(3)** (ordinary route).
  - Levels 2–3 are closed in Lean for every listed orbit. Level 4 is closed only for L22_2.
  - For L24_53 and L20_5 at level 4, the 8 root coordinates work iff q has finite order in H₄. No solvable quotient and no 2×2 representation in characteristic 0 can show that the order is infinite.
- **Hopf-algebraic invariants** (stable route). Unchanged since Round 29.
- **Local state sums, spines and covers** (stable route).
  - Stable triviality of a class is now equivalent to the existence of a member with Γ(P′) ≅ (ℤ/2)^{*tw} (modulo the flagged external input). No candidate component meets this within the caps; B³'s component meets it often.
  - Every known pure-null solution still takes the B³ value on all candidates; Ver₁₂⁺/p3 has four open patterns.

## Leads for Round 36

1. **Decide F₃'s 63 open cross-family cases.** A connection eliminates F₃ (Ŝ infinite); a separation keeps it. Use frozen BFS at larger caps, low-index coset actions (as for U₁₈ᵃ case 51), quotients beyond PSL(2,q), and the metabelian and Fox-free tests of Round 34. Also look for a uniform separation of the recurring pairs (a torus partner and a hub partner of one W). Make the cross-family test a routine step for every candidate and for E(5)–E(7).
2. **Exact torus-family re-entry, then close U₁₈ᵃ, V20b and F₃.** Replace the BFS inside torus families by R30 Theorem T and the conjugacy theorem for ⟨x⟩ ∗_{x^P = y^{−Q}} ⟨y⟩. This removes the only obstruction found in the non-closing classes.
3. **A peak-reduction statement for E562.** Theorem R and its Lean core are in place; what is missing is a complexity c with PR(c, c₀). The grid gives a test bed: the classes whose only chains inside the bounds pass over WL peaks, with their chains in `results/round35_closure_grid_e562.txt`. Also seek an intrinsic proof of E562's frame rigidity F μ(Stab W) F⁻¹ ⊆ D. A proved PR, together with a consistent exhaustive closure of the region c ≤ c₀, would give Ŝ(E562) = D. That group is finite and E562 presents the trivial group, so this would disprove ordinary AC.
4. **Families.** Prove the T(2,5) half of (E_n) for every n (two-front / Fine–Wilf argument on the periodic blocks). Decide C1 and C2. Prove Theorem E through b^{10} central in L. Extend the census past total length 32.
5. **Stable route.** Put the criterion Γ(P′) ≅ (ℤ/2)^{*tw} into the stable descents and anneals at tw ≤ 4 and caps 12–13 for C4, R107, R137 and the V-family (pre-filters |Hom(Γ, D₅)| = 6^{tw}, |Hom(Γ, S₄)| = 10^{tw}). Study how Matveev's moves act on O(P), and look for a ℤ/2-equivariant invariant of (M̃(P), ι) that separates a candidate from ♮^k cone(RP²). Re-check the Meeks–Yau input for orientation-reversing involutions.
6. **Chirality pipeline.** Add the Fox-free finite-quotient test as a stage for relators that are neither fibred nor ascending. Then run FL1-open with end words 31–34, E562 at partner WL 28, and FL3 for V20b and F₃.
7. **Levels.** Decide the order of q in H₄ (Freiheitssatz for one-relator products, small cancellation over the amalgam, or a confluent rewriting system). Formalise the chain-amalgam criterion in Lean.
