# Research round 36

2026-12-14. This is the thirteenth disproof-directed round ([plan](round-36-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. **No disproof of the ordinary or stable Andrews–Curtis conjecture was found.**

The round settled five things:
- **Every cross-family case met so far is separated.**
  - Round 35 left 63 open F₃ cases. All 76 F₃ cases of the Round 34 run are now separated by finite quotients, and so are all 1,361 distinct cases of four larger F₃ runs, V20c and a Round 35 regression ([fthree](round-36-fthree.md)).
  - The torus track met 468 new cases. It separated 145 and left 323 undecided. The coordinator separated all 323 (141 by fthree certificates with the same canonical keys, 182 by new finite quotients). Every certificate is re-checked by `experiments/round36_coord_sepcheck.py`.
  - So no loop through a frozen family met twice gives an element of Ŝ(U) outside D, in any closure computed so far. No candidate is eliminated, and no Ŝ(U) is shown finite.
- **Exact torus re-entry, and closures at larger bounds** ([torus](round-36-torus.md)).
  - Lemma E (proved, small Lean core) enumerates a torus family exactly. It uses normal forms in ℤ/P ∗ ℤ/Q and the χ-lift of Round 30 Lemma K, and replaces the budget-limited BFS inside torus families.
  - With it, U₁₈ᵃ, V20b and F₃ close, and V20c, V22 and V20a close at bounds where Round 35 timed out. Nothing lies outside D, and only the two base torus families of each candidate are ever entered.
  - The first frozen class with an infinite stabiliser (F₃, bwl 20) is decided by hand: G_{W₀} is an HNN extension of F₆ ⋊ ℤ, the Alexander polynomial has no cyclotomic factor, and so no twist fixes a component.
- **Peak reduction for E562: one lemma and an exact gap** ([peak](round-36-peak.md)).
  - Lemma S (Lean core): if ab(W) ≠ 0 and μ(Stab W) is finite, then μ(Stab W) ⊆ {±I, ±ρ}. So frame rigidity is a single reflection condition. A census of 130,087 checks finds 0 violations.
  - Every explored family is within distance 2 of the torus skeleton. Round 35's "WL peaks are necessary" is an artefact of the seed cap (correction below).
  - Strict local peak reduction fails on plateaus for the natural complexities. What remains open is stated exactly (§5 of the report).
- **(E_n) for every n, both sides** ([family](round-36-family.md)).
  - Theorems F, Fm and C (hand proofs): the T(2,5) base family of E(n) has exactly 4 Ḡ-solutions, no T(m ≥ 3,·) junction and no cusp class, for every n ≥ 4.
  - With Round 35's T(2,2n−1) side, the torus skeleton of every E(n) is D·{f₀, f₁}. So Ŝ(E(n)) ⊋ D can only come from a bridge.
  - C1 and C2 have no irreducible image in PGL(3, ℂ), no absolutely irreducible image in PGL(3, F̄_ℓ) for ℓ ∤ 462 resp. 546, and no rigid image in PGL(n, ℂ) for n = 4–7. They remain undecided.
- **Stable route: the cover criterion now rests on classical theorems, and its natural strengthening is false** ([orbifold](round-36-orbifold.md)).
  - Theorem 1.3′: for contractible P, π₁(P̃) free ⇔ Γ(P) ≅ (ℤ/2)^{∗tw} ⇔ O(P) ≅ ♮^{tw} cone(RP²). The proof uses only the classical loop theorem, Kurosh, Perelman and the one-fixed-point case; the flagged equivariant loop theorem is gone.
  - Proposition 2.1 gives the exact effect of N and L̃ on the twisting and on Γ. Theorem 3.1 (modulo King's T-invariance): B³'s tw = 1 classes fall into 4 T-classes although all their orbifolds are cone(RP²). So "same orbifold ⇒ T-equivalent" is false.
  - About 755,000 low-twist class tests found no candidate member that meets the criterion. All 182 S₃/D₅/S₄ passes and the 37 undecided classes of a complete R137 cap-12 search are certified not free.

## Track reports

| Track | Result |
| --- | --- |
| [F₃'s cross-family cases, the tenth hub, the recurring pair](round-36-fthree.md) | **Computed**: all 76 Round 35 F₃ cases separated (64 by cycle types at degree ≤ 9, 12 by the cover-homology invariant I₂). Larger F₃ runs: L 28 (closes, 72 cases), bwl 20 (closes at depth 11, 185 new cases), bwl 21 (closes at depth 25, 137,952 nodes, 628 new cases), torus re-entry (finishes in 610 s, 51 new cases). All separated, 1,361 distinct cases in all, 726 + 613 of them also by SL(2,p) traces; a calibration on 2,820 true conjugates gives no false separation. **Lean** `Round36.FThreeHub.hub10_sep_general`: the hub x⁶y²xy² is no escape for any partner s with x ∈ ⟨⟨W, s⟩⟩. **Lean** `Round36.FThreeRecPair.recpair_sep_all`: Lemma R, the recurring pair for every k. E(5)–E(7) family test: 0 triples with g ∉ D. Open: 4 infinite-stabiliser classes skipped at bwl 21. |
| [Exact torus re-entry](round-36-torus.md) | **Proved** (Lemma E, Lean core `Round36.TorusEnum`): exact enumeration of a torus family from the Ḡ-normal form and χ. **Computed**: validation against brute force and BFS (0 missing, 0 extra). Regression identical to Round 35, positive controls found again. Closures with exact re-entry: U₁₈ᵃ (bwl 20, L 30), (22, 28); V20b (22, 28), (24, 26); F₃ (18, 28), (20, 26); V20c (22, 30); V22 (22, 30), (24, 28); V20a (22, 32). Nothing outside D; only the two base torus families entered. **Proved**: W₀ (F₃, bwl 20, Stab = ⟨y ↦ yx⟩) gives no element outside D. Cross-family: 145 new cases separated, 323 undecided (all 323 since separated by the coordinator). |
| [Peak reduction for E562](round-36-peak.md) | **Proved** (Lean core `Round36.PeakStab`): Lemma S. **Computed**: frame-rigidity census 130,087 checks, 0 violations (W₁, W₂ of WL 29 pass with FρF⁻¹ ∈ D); W-determinacy of frames; all 19,530 torus components at bwl 30 carry one of two Round 26 keys; every explored family within distance 2 of the skeleton; WL-led bottleneck: 3 violations of excess 1 at bwl 30. **Proved**: plateau obstruction for strict local PR. Correction to Round 35 (below). |
| [Uniform family theorems](round-36-family.md) | **Proved** (hand proofs, two-front lemma + Fine–Wilf): Theorems F, Fm, C, L, hence (E_n) for every n ≥ 4 on both sides. **Computed**: f1 T(m ≥ 3) layer for n = 4, 5, 6; C1, C2 have no irreducible PGL(3, ℂ) image (floating point, large margin, positive control) and no absolutely irreducible PGL(3, F̄_ℓ) image for ℓ ∤ 2·3·7·11 resp. 2·3·7·13 (exact norms); no rigid PGL(4..7, ℂ) image. Open: C1, C2, Theorem E. |
| [The cover criterion and the orbifold](round-36-orbifold.md) | **Proved**: Theorem 1.3′ (classical inputs only); Proposition 2.1 (N flips the cells with an odd number of corners at v, L̃ the cell through corner {B,C}; explicit Γ(N_v P)); Proposition 5.2 (\|Hom(Γ, D_p)\| from the branched double covers, so ≥ (1+p)^{tw}). **Proved modulo King**: Theorem 3.1, orbifold Matveev conjecture false. **Computed**: ≈ 755,000 class tests with tw ≤ 4 in the components of C4, R107, R137, U₁₈ᵃ, V20a/b/c, F₈, E562 and V22; 182 passes, all certified not free; complete R137 cap-12 search (33,508 classes, 0 passes, 37 undecided, all not free). |

## Coordinator checks

- **peak.**
  - `PeakStab.lean` recompiled (8.6 s); its four theorems use only propext, Classical.choice and Quot.sound, with no sorry and no native_decide. The statements are 2×2 integer-matrix lemmas; the step from them to Stab W is on paper and was read.
  - W₁, W₂: own check that τ(W) ~ W⁻¹ cyclically, and FρF⁻¹ = (1,0,−3,−1), (−1,−1,0,1) both lie in E562's D in the Round 33 frame.
  - The correction to Round 35 was spot-checked: for one of the 99 "peak" classes, `open35 --connect` joins it to E562's first relator t = xxxxyXXXy in 4 moves, each re-verified by own relator substitution. So that class lies in E562's own base family f₀.
- **family.**
  - `round36_family_f1check.py` rerun with the same parameters: all checks pass (keys n ≤ 60, 1,522 slopes, 283,500 brute-force words with exactly 4 solutions for each n, 0 non-generic exceptions).
  - Own extension with Round 28's `gsol` to n = 19, 20 (beyond the track's n ≤ 18): 4 solutions at (7, ±3), partners in D, 0 cusp classes.
  - The PGL(3, F_ℓ) positive control (5,4,7,4) gives gcd = 109¹² exactly.
- **fthree.**
  - Own checker (own canonical keys, own application of every τ, own permutation and SL(2,p) evaluation): all 1,227 permutation certificates and all 1,376 SL(2,p) certificates are valid.
  - The 76 Round 35 F₃ lines and the 1,465 Round 36 FAMOPEN lines all map to an own-verified certificate, with τ(s₁) = u checked on every line.
  - `FThreeHub.lean` (3.4 s) and `FThreeRecPair.lean` (6.5 s) recompiled with standard axioms only; `hub10_sep_general` holds for every partner s′ with x ∈ ⟨⟨W, s′⟩⟩.
- **torus.**
  - `TorusEnum.lean` recompiled (standard axioms or fewer).
  - `round36_torus_open.cpp` rebuilt; u18a_b20_L26 in exact mode reproduces nodes 4,464, classes 1,995, 2,033 T(2,·) end states, 0 budget hits.
  - All 156 separated cases checked independently: own exhaustive SL/PSL/GL(2,p) search for the 137 prime-field ones, and own permutation check of GAP's images for all 156.
  - W₀: `round36_torus_w0_twist.py` rerun (all checks true); own sympy computation of the characteristic polynomial t⁶ − t⁵ − t² + t − 1 (no cyclotomic factor) and own free reduction of the rewriting of W₀ in x₀ = x, x₁ = yxy⁻¹.
  - The 323 undecided cases: see the first summary item and `results/round36_coord_torus_undecided.txt`.
    - 141 are F₃ cases with an own-verified fthree certificate.
    - 177 fall to an own exhaustive search over SL/PSL(2,p) (p ≤ 43) and GL(2,p) (p ≤ 13), re-checked by an independent Python checker with exact conjugacy tests.
    - 4 fall to GAP coset actions of index 7 and 9, and 1 to a degree-10 action.
    - The checker passes on every line, and a negative control (v replaced by u) fails on every line.
- **orbifold.**
  - Engines rebuilt. `nstudy` (Bing, depth 2): 357 N and 714 L̃ moves, 0 rule violations, 714 hom-count comparisons with 0 mismatches; the negative control gives 161 mismatches.
  - Theorem 3.1 data reproduced: 254 tw = 1 polyhedra in 5 groups with 5 distinct normal forms and none split; one normal form on all 49 spines of B³ with ≥ 2 vertices.
  - Own GAP non-freeness test (a subgroup of index ≤ 4 with an abelian invariant outside {0, 2}, impossible in a free product of copies of ℤ/2): 181 of the 182 passes are certified (106 at index 2, 75 at index 3). The last one has |Hom(Γ, A₅)| = 251,776 ≠ 65,536 by an own exact count (control (ℤ/2)^{∗4}: 65,536). The 37 undecided R137 classes: 37 / 37 not free at index 3.
  - Theorem 1.3′ and Proposition A were read; sound at that level.
- **Not rerun:**
  - the peak track's rigidity census, W-determinacy, bottleneck tests and family-graph distances (they read Round 35's scratch signature files);
  - the family track's PGL(3, ℂ) scan and PGL(3, F_ℓ) norms (only the control), and the rigid PGL(4–7) search;
  - the fthree F₃ runs themselves and the GAP cover-invariant checker;
  - the torus closures other than u18a_b20_L26, and its validation runs;
  - the orbifold searches themselves (only the certification of their output), Proposition 5.2's check on 3,304 classes, and the tw = 2 T-classes at cap 6.

## Corrections and clarifications to earlier rounds

- **Round 35, WL peaks.** Round 35 found 99 classes of E562's grid reachable "only through WL peaks". All 99 are adjacent to the torus skeleton. The connecting state (W, t) with t a torus word has Gersten complexity λ = 31–37, above the caps 30 / 29 of the Round 34 teleport seeds, and Round 35 entered torus families only through those seeds and a budget-limited BFS. So the peaks are an artefact of the seed cap, not evidence that peak reduction must fail.
- **Round 35, F₃.** "F₃ has 63 open cases" is superseded: all 76 F₃ cases of that run are separated.
- **Group labels in the quotient-separation scripts.** `experiments/round33_e977_quotsep.g` and its Round 36 copy build their target as `Image(IsomorphismPermGroup(SL(2,q)))`. In GAP 4.12 this is the image of GL(2,q): sizes 480, 2016, 5760, 13200 and 26208 for q = 5, 7, 9, 11, 13. So every "SEPARATED by SL(2,q)" in those outputs (Rounds 33, 35 and 36) is a separation by GL(2,q). The separations remain valid, since any finite quotient will do; only the group name is wrong, and SL(2,q) itself was never a target of those scripts. The fthree and coordinator SL(2,p) certificates are genuine SL(2,p) (det 1 is checked).
- **Round 35, Theorem 1.3.** The input flagged for re-checking (an equivariant loop theorem for orientation-reversing involutions) is no longer needed; see Theorem 1.3′.
- **Orbifold track, A₅ images.** The track first wrote that every tw = 2 member of the R107 / R137 / V20a regions maps onto A₅. The correct figure is 4,349 of 4,589, and the report was corrected before hand-back.

## What is now ruled out, and what is left

- **Chirality** (ordinary route).
  - Loops through a frozen family met twice: none of the cross-family cases met in any closure so far gives an element of Ŝ(U) outside D. That covers V22, V20a, V20b, V20c, U₁₈ᵃ and F₃ at every bound computed, and E(5)–E(7) with re-entry.
  - Torus layers: (E_n) holds for every n ≥ 4, so for every E(n) only bridges (layer L3) can make Ŝ(E(n)) larger than D.
  - Hubs: Lemma H (Round 35) and the tenth hub (Round 36) are uniform for every partner and every k; the recurring pair of Lemma R is uniform in k.
  - Still open:
    - 4 infinite-stabiliser classes at F₃ bwl 21, skipped by the family test;
    - all closures beyond the bounds listed in the track table; they grow ×5–6 per +2 in bwl;
    - a peak-reduction statement (Theorem R's PR) for any candidate. Peak's plateau obstruction says that PR must tolerate ties or be stated on the family graph Γ;
    - base-family uniqueness (the torus track's conjecture: each candidate's AC class meets exactly two torus families up to D).
  - No candidate was eliminated, and nothing shows Ŝ(U) finite.
  - New candidates: none. C1 and C2 would be new order-12 candidates if their groups are trivial.
- **Quotients of AK(3)** (ordinary route). Not worked on this round; unchanged since Round 35 (level 4 open for L24_53 and L20_5, equivalent to the order of q in H₄).
- **Hopf-algebraic invariants** (stable route). Unchanged since Round 29.
- **Spines, orbifolds and covers** (stable route).
  - Stable triviality of a class ⇔ some member has Γ(P′) ≅ (ℤ/2)^{∗tw(P′)}; this now rests on classical theorems only.
  - No candidate component meets the criterion within the caps (≈ 755,000 more tests this round).
  - The orbifold alone does not determine the T-class, so a separating invariant cannot be a function of O(P) alone.

## Leads for Round 37

1. **Turn closures into certificates: base-family uniqueness and exact non-torus slices.** Every exact closure enters only two torus families. Proving this for a candidate would reduce Ŝ(U) to bridges between two fixed torus families. Lemma E made torus families exact; frozen words with an HNN or Magnus–Moldavanskii splitting (as for W₀) or small-cancellation conjugacy could make non-torus families exact as well. Automate the W₀ method for infinite-stabiliser classes (the 4 at F₃ bwl 21 first).
2. **Uniform separation families instead of more cases.** Every cross-family case so far is separated, mostly by SL(2,5), GL(2,5) or permutation actions of degree ≤ 9. Recurring relator shapes (W2_k, the Lemma R family, the hub families) suggest k-dependent SL(2) or GL(2) representations that separate whole families at once, as Lemma R′ does. A uniform statement closes a mechanism at every bound.
3. **Peak reduction with plateaus.** State PR on the family graph Γ with ties allowed, test it on E562's grid with skeleton-based seeding (λ up to WL + 16), and decide the three excess-1 violations at bwl 30 with partner cap 36–40.
4. **E(n) bridges uniformly.** (E_n) now holds for all n; look for bridge statements uniform in n (frozen families met at fixed excess as functions of n). C1 and C2: Todd–Coxeter over ⟨x⟩ with 10⁸ cosets, non-rigid PGL(4) families, small-cancellation over Δ(2,7,11).
5. **Stable route, higher twist.** Replace the hom-count cascade by Proposition 5.2 (linear algebra on double covers) plus index-3 and index-4 kernels. Push the criterion to tw 5–8 for V22 (start tw 7) and E562 (start tw 8). Compare candidates' Biedenharn–Elliott normal forms with B³'s tw = 2 T-classes at caps 5–6; a shared normal form with the same Γ is a T-path elimination attempt.
6. **Levels (ordinary route, not run this round).** Decide the order of q in H₄ = ⟨p, q | p²qp⁻² = q², (p⁻¹q)⁴⟩.
