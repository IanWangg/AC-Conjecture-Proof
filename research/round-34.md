# Research round 34

2026-12-13/14. This is the eleventh disproof-directed round ([plan](round-34-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. **No disproof of the ordinary or stable Andrews–Curtis conjecture was found.**

The round settled five things:
- **Chirality: every open conjugacy question of Rounds 32–33 is answered *no*.**
  - Proposition 1 extends Round 33's free-by-cyclic picture by one derived step. A twisted conjugacy h_t = k h_u φ(k)⁻¹ forces a linear system over F_ℓ[A] to be consistent, for every finite quotient A = F_q[s]/(f) of the Alexander module. That system is twisted conjugacy in the finite group F/K′K^ℓ, so its quotients are finite quotients of G/G‴.
  - All 438 FL1-open halves are refuted (V22 107, V20b 156, U₁₈ᵃ 37, F₃ 138). So are both halves of each of the 33 open family-length-2 candidates. With Round 33, all 63 family-length-2 candidates are refuted. Each certificate passes two independent checkers, and 485 of the 501 are re-proved by a Fox-free Reidemeister–Schreier test in an explicit finite quotient.
  - Inside the enumeration bounds of Rounds 30–33, no chirality chain of the Lemma-D or E72 shapes has frame ratio outside D. No candidate was eliminated.
- **Chirality: the open-end closure gets hub-family teleport and torus re-entry. It finds no escape, and at depth 20 four closures close completely within their bounds.**
  - The program re-finds E334's first escape at its hub. It also re-finds E977's import [[13,24],[−7,−13]], seeded by the cap-34 closure, which is two caps below the plain search.
  - E334's second escape is a frame coincidence of one hub family. Within words of length ≤ 30 that family has a single T(2,·) relator, so the escape is a loop, not a reflection import. For the candidates, such a loop forces a reflection outside D (R28 Theorem 1.1), so the reflection test stays complete there.
  - On the six candidates and E562: no escape and no coincidence outside D. All 6,295 torus-hub tests are separated exactly in ℤ/P∗ℤ/Q. All 10 undecided non-torus hub cases are separated by explicit finite quotients. With depth 20 the closures of E562, V22, V20a and V20c close, so within their word-length and BFS bounds they cover every family depth.
- **E562 is E(4) in an infinite family E(n) = (xⁿyx^{1−n}y, W), with W a fixed T(2,5) relator.**
  - The order-12 group D lies in Ŝ(E(n)) for every n (Lean). The group is non-trivial when 5 ∣ 2n−1 (Lean), and trivial for every other n ≤ 24 (GAP).
  - On E562 itself: its torus layers are exact, and every bridge test finds nothing outside D. All 570 FL1-open halves up to partner word length 27 are refuted, and the certified spine reduces to 20 vertices.
  - The census to total length 32 adds E(5), E(6) and E(7) as new candidates. Round 32's census had missed E(5).
- **Quotients of AK(3): level 3 of L24_53 is closed by a Baumslag–Gersten coordinate.** This was the last open level 3 among the eight towers.
  - AK(3) ~AC (v′, u′) with u′ = XYxYXyxyy, a Baumslag–Gersten relator (Lean).
  - ⟨x, y | u′, R³⟩ ≅ ℤ by Britton's lemma and a group of order 168. This step rests on two computed facts, each re-checked by an independent implementation.
  - The D₈ₖ local mechanism behind Round 33's level 4 is proved in Lean for every k. It works only when k ≡ m/2.
- **Stable route.**
  - A 2-cell is twisted iff its attaching curve reverses the orientation of the thickened singular graph, i.e. tw = δw₁ (proved). Every mod-2 characteristic class therefore vanishes.
  - Round 33's new p = 5 solution is the permutation orbifold of Fib5: Z_new(X) = ½·2^{−χ}·Σ_a Z_Fib5(X̃_a) over double covers (proved), so it can only separate where Fib5 does.
  - Six strict-unit King charts of rank-6 fusion rings are certified unit ideals. No new state sum was found.

## Track reports

| Track | Result |
| --- | --- |
| [Twisted conjugacy, decided](round-34-twisted.md) | **Proved**: Proposition 1 (3-step solvable obstruction: Fox calculus over F_ℓ[A], A = F_q[s]/(f) with f \| charpoly(Φ) mod q; equivalent to twisted conjugacy in F/K′K^ℓ); Lemma 2 (substitution reduction to \|A\| unknowns); Lemma 3 (ascending HNN case reduces to twisted conjugacy in the base). **Computed (two independent checkers, Python/numpy and GAP; full and reduced systems agree)**: all 438 FL1-open halves and all 66 halves of the 33 open FL2 candidates refuted (501 distinct halves; q ≤ 19, \|A\| ≤ 512, ℓ ≤ 13). **Computed (method-independent)**: 485/501 re-proved as non-conjugacy in G/N′N^ℓ by a Reidemeister–Schreier rewriting without Fox calculus (16 with \|A\| > 64 not run). **Calibration**: 0 separations on 46 + 232 + 48 true conjugacies; 6/6 negative controls; Proposition 1 holds exactly over ℤ[ℤ^r] for the 22 known conjugacies; 0/448 tampered certificates accepted. With Rounds 32–33: 63/63 FL2 candidates refuted, 0 eliminated, 0 open. |
| [Open-end closure with hub teleport](round-34-openend.md) | **Computed**: `round34_openend_open.cpp` adds hub-family teleport (Lemma-S partners of every H(A,B,e) reading; HUBESC / HUBSEP / HUBOPEN), torus re-entry, an exact skip of explored components and closure seeding; identical node and class counts to Round 33 on a shared run. **Controls**: E334 escape 1 (HUBESC at o8, R = [[6,5],[−7,−6]]); E977 ([[13,24],[−7,−13]], seeded by the plain cap-34 closure, L 28, depth 4). **Computed**: E334 escape 2 = frame coincidence h₂⁻¹ of Fam(o7, ·) (6-move frozen path, pathcheck valid); the family has one T(2,·) relator up to word length 30, so h₂ is not a product of its reflections; o7's Lemma-S partners separated by A₅ and PSL(2,7) (**proved**). **Computed (bounded)**: runs A (teleports, L 26, depth 5 and 20) and C (closure-seeded, L 26, depth 3/2) on the six candidates and E562: no escape, no coincidence outside D, no HUBESC; E562, V22, V20a, V20c close at depth 20 (again at L 28–30 for three of them); U₁₈ᵃ had 24 BFS budget hits; V20b does not close by depth 20. **Proved**: all 6,295 torus-hub tests separated in Ḡ = ℤ/P∗ℤ/Q; all 10 non-torus HUBOPEN cases separated by PSL(2,25), PSL(2,11), A₇, A₅. The hub x^{k+1}yx^{−k}y^{−4} occurs in V22, V20b and F₃ (k = 6, 5, 3), all partners separated. |
| [E562 and the family E(n)](round-34-e562.md) | **Lean** (`Round34.E562Family`): `DE_le_mu_stab`, `trace_rhoE_rhoW`, `second_junctions` for every n; `E_nontrivial` (5 ∣ 2n−1), `E3_nontrivial`, `E8_nontrivial`, `E562_words`. **Proved**: E(n) is trivial iff P_n = ⟨b,a \| b^{2n−1}, a², W(b⁻²,ba)⟩ = 1. **Computed**: P_n = 1 for all n ≤ 24 with 5 ∤ 2n−1 (conjectured for all). **Computed (exact, two engines)**: E562's torus layers, two T(2,·) partner slopes per base family, all in D, no T(m,·) or primitive junction; (E_n) for n = 4–7, 9–12. **Computed (bounds)**: FL1 0 bridge candidates; open-end closure 203,442 end states, all in D; FL1-open (end words ≤ 30, partner WL ≤ 27): 570 OPEN1 halves, **all refuted** by 540 permutation (degree ≤ 12) and 30 SL(2,p) certificates (two checkers). **Computed**: certified spine V = 29 → 20 by 97 Matveev moves, both ends certified, Fib5 and Ver₇⁺ give B³ values. Census of total length 29–32: E(5), E(6), E(7) are the new trivial-group order-12 classes outside the F family; closures to cap 48/52 find nothing outside D; 44 classes undecided (32 order-12 two-syllable). |
| [Tower levels](round-34-levels.md) | **Lean** (`Round34.LevelsL2453Coord.acEquiv_bgcoord`): AK(3) ~AC (v′, u′) = (XYxxyXXYXyxy, XYxYXyxyy), 127 primitive moves; the 105-move JSON passes the AC verifier. **Proved modulo two computed facts (each checked twice)**: ⟨x, y \| u′, R³⟩ ≅ ℤ for R = L24_53. (a) In ⟨x,y \| u′⟩ (Baumslag–Gersten), R ~ p⁻¹q and p²qp⁻² = q² (Britton reduction, two implementations). (b) H₃ = ⟨p,q \| p²qp⁻²q⁻², (q⁻¹p)³⟩ has order 168 with q of order 7 (GAP, Felsch). Baumslag's argument then gives y = 1, and `pair_metabelian_cokernel` closes level 3. **Lean** (`Round34.LevelsD8k`): `d8k_local`, `d8k_shift`, `d8k_shift_inv`, so a 5-syllable arithmetic-progression RS law with k ≡ m/2 forces c² = 1. **Computed**: for every other k there are finite quotients with ord(c) = m (m ≤ 12); for m ≡ 2 mod 4 the collapse maps onto PGL(2,7). Scans of all towers at m = 4, 6, 8, 9, 12 find no new level ≥ 4. **Proved**: frame lemma for irreducible PGL(n,ℂ) images of K₃. **Heuristic**: no PGL(3,ℂ) image of K₃. |
| [Twisted cells, orbifolds, rank 6](round-34-stable.md) | **Proved**: Lemma 1.1, tw = δw₁(H(P)) (checked on 45,108 classes and 4 spines, 0 violations), so [tw] = 0 in H²(P;F₂) and every mod-2 cohomology, Stiefel–Whitney and 4-thickening candidate vanishes; for contractible P, tw = 0 iff P is a 3-manifold spine. T preserves tw; the orientation double cover P̃ is untwisted with H₁ = ℤ^{tw−1} (computed). **Proved (with an exact finite gauge check)**: Theorem 2.1, Z_new(X) = ½·2^{−χ(X)}·Σ_{a∈H¹(X;F₂)} Z_Fib5(X̃_a); on contractible X, Z_new = ¼·Z_Fib5². Prop 2.3: sums over covers from G-bundles reduce to Z_A^{\|G\|}/\|G\| on simply connected X. **Computed (two enumerators)**: 20 rank-6 multiplicity-free commutative self-dual fusion rings, 12 candidates. Strict-unit King charts of rings 2/p13, 3/p13, 5/p229, 6 (Ver₁₂⁺, dims 1,1,2,2,1,2)/p3, 8/p37, 11/p7 are unit ideals, each with a Gröbner certificate re-verified in pure Python; 4 Ver₁₂⁺/p3 patterns time out. **Computed**: R137small cap 12 exhaustive (5,120,029 classes, least V 9, least tw 2). **Computed**: π₁(P̃) ≅ ℤ for 60/60 tested tw = 2 classes of the B³ component; ≇ ℤ for all 168 of C4 cap 10 and for 345/345 tested of R107small cap 12 (A₅ images). |

## Coordinator checks

- **twisted.**
  - A coordinator matcher (keys up to cyclic order and inversion of W, u, t) finds 500 distinct certificate keys in the 501 lines. They cover all 438 FL1-open halves of `round34_coord_open1.txt` and both halves of each of the 33 Round-33-open FL2 candidates.
  - `round34_twisted_metacheck.py … both` rerun: 501 valid, 0 invalid. GAP `round34_twisted_metacheck.g` rerun: 501 valid, 0 invalid.
  - The direct test `round34_twisted_direct.g` (Fox-free) was rerun on 30 random certificates (|A| ≤ 32): 26 DIRECT NO, 0 conjugate, 4 skipped.
  - The direct test's argument was read and is sound: a conjugator c̄ ∈ P with c̄⁻¹ūc̄ = t̄, then the class of c t c⁻¹ u⁻¹ is tested in span(relators) + span{[z] − [uzu⁻¹]} over F_ℓ.
- **openend.**
  - Program and Round 33 program rebuilt. The V22 regression gives identical nodes (710; 337/298/75), classes (457) and recorded states (9106). There are fewer frozen searches, which is the explored-component skip.
  - Both positive controls rerun: E334 escape 1 (HUBESC, (6,5,−7,−6), 2.5 s) and E977 (3 ESCAPE lines with (13,24,−7,−13), 48 s).
  - An own permutation checker confirms all 10 HUBOPEN separations and the two o7 separations: the relator holds, and neither v nor v⁻¹ is conjugate to u. The group orders are PSL(2,25) 7800, PSL(2,11) 660, A₇ 2520, A₅ 60 and PSL(2,7) 168.
  - The Ḡ re-check script confirms 156/156 printed HUBSEP lines. Its argument is sound: x^P is central in ⟨x,y | x^P y^Q⟩, and cyclic syllable length in ℤ/P∗ℤ/Q is a conjugacy invariant.
- **e562.**
  - The Round 31 and Round 32 checkers and the coordinator's unified checker accept all 540 permutation and 30 SL(2,p) certificates. The certificates cover all 570 OPEN1 halves of the FL1-open run, with 0 missing.
  - `E562Family.lean` recompiled with standard axioms; its statements are uniform in n.
  - GAP: E(4)–E(7) and E562 in its Round 33 form present the trivial group.
  - The stable path was replayed: 97 moves confirmed in both directions, and both ends certified by Round 31's certifier.
- **levels.**
  - `LevelsD8k.lean` (propext only) and `LevelsL2453Coord.lean` (standard axioms) recompiled. Both AC certificates pass the verifier; the start is AK(3) = (xxxYYYY, xyxYXY).
  - A third Britton implementation (coordinator's; original letters, BS(1,2) in its affine model, HNN letter x) confirms p²qp⁻²q⁻² = 1 and wRw⁻¹(p⁻¹q)⁻¹ = 1 in ⟨x,y | u′⟩, with w = YXYx. Four negative controls are non-trivial, and 2000 random products of conjugates of u′^{±1} reduce to 1.
  - GAP: |H₃| = 168, ord(q) = 7, and [⟨x,y | u′, y⁷⟩ : ⟨x⟩] = 1.
  - Baumslag's step was checked by hand: a⁷ = 1 ⇒ b⁷ = 1 ⇒ a = a^{2⁷} ⇒ a¹²⁷ = 1 ⇒ a = 1.
- **stable.**
  - All six unit-ideal certificates pass the track's checker. A separate sympy check, with the generators re-parsed from the chart scripts, gives Σ M_i g_i = 1 mod p for ring 6a/p3 and ring 8/p37.
  - Theorem 2.1 rerun: 145/145 polyhedra with H¹ ≠ 0 agree. With Round 33's normalisation c^χ, 78 of them differ, and all 5,143 H¹ = 0 polyhedra agree under both.
  - Lemma 1.1 rerun on the spines, B³ cap 4 and C4 cap 10: no failure, and 0 failures of Proposition 1.4.
- **Not rerun:**
  - the twisted searches themselves and the 16 large-|A| direct tests;
  - the candidate runs A and C of the open-end closure (no independent re-implementation exists; the regression and the two positive controls are the checks);
  - E562's open-end closure and census enumerations;
  - the level scans and Felsch runs;
  - the rank-6 ring enumerations and the Singular chart runs;
  - the 5,120,029-class R137small component.

## Corrections to Round 33

- **Key test H on E977.** Round 33 said key test H "fires at canonical length 26–27 while the plain search needs cap 36". The closure reaches those hub orbits only through states of length 36. Key test H finds no outside-D partner at caps ≤ 35, so it does not lower the cap. What lowers the cap to 34 is the open-end continuation of the closure ([openend §2.2](round-34-openend.md)).
- **The new pure-null solution.** Round 33 conjectured Z_new = c^χ Z_Fib5² (c = ¼ ≡ −1 mod 5) on polyhedra with H¹(X;ℤ/2) = 0. Theorem 2.1 gives the factor ½·2^{−χ}, which equals c^χ exactly when χ = 1. That covers every contractible polyhedron, every candidate spine and every H¹ = 0 polyhedron of the test set. For χ ≠ 1, the c^χ form is not the right normalisation.
- **Round 32 census.** E(5) (total length 27) is a trivial-group order-12 class that Round 32's census missed, because a coset enumeration failed ([e562 §0 row 12](round-34-e562.md)).

## What is now ruled out, and what is left

- **Chirality** (ordinary route).
  - Every chain produced by the Round 30–33 engines, inside their bounds and after their filters, is refuted. This covers:
    - FL2 between base families: V20b with seeds cap 28, partner WL ≤ 19, |u| ≤ 22; V22 with WL ≤ 21, |u| ≤ 24; F₃ with WL ≤ 16, |u| ≤ 20; U₁₈ᵃ, V20a, V20c as in Round 32;
    - FL1-open imports with end words ≤ 30;
    - the open-end closure to family length 4 (Round 33), and to depth 20 at L 26 with hub teleport.
  - No candidate was eliminated, and nothing shows Ŝ(U) finite. The bounds that still apply:
    - V20b at partner WL ≤ 21 (93,704 FL2 candidates, never processed);
    - family length ≥ 3 for V20b, V22, F₃;
    - FL1-open with end words > 30;
    - larger teleport caps and closure seeding at higher caps, which is the mode that found E977 two caps early;
    - V20b, U₁₈ᵃ and F₃ closures that do not close.
  - New candidates E(5), E(6), E(7). Closures to cap 48/52 and first bridge tests find nothing outside D. Uniformity in n, (E_n) for all n and Theorem E, is open.
- **Quotients of AK(3)** (ordinary route).
  - Levels 2–3 are closed for every listed orbit. Level 3 of L24_53 rests on the coordinate route, with its last step not yet a single Lean theorem.
  - Level 4 is closed only for L22_2. The D₈ₖ mechanism is the only 5-syllable local collapse, and it occurs nowhere else in the scans.
  - K₃ is undecided, but no longer needed for level 3.
- **Hopf-algebraic invariants** (stable route). Unchanged since Round 29.
- **Local state sums and spines** (stable route).
  - Twistedness is δ of a mod-2 class, so mod-2 cohomological invariants cannot bound tw from below.
  - Round 33's new solution is a Fib5 orbifold, and sums over covers reduce to powers of Z_A on simply connected X.
  - Every known pure-null solution still takes the B³ value on all candidates.
  - The open question is whether some candidate class contains an untwisted special polyhedron. One new invariant to test is π₁ of the orientation double cover, which is ℤ on the tested tw = 2 classes of the B³ component but not on those of C4 and R107small.

## Leads for Round 35

1. **Push the chirality bounds with the new filter.**
   - Put the metabelian-cover test of Proposition 1 into the bridge engines as a cheap filter.
   - Then process V20b at partner WL ≤ 21 (93,704 FL2 candidates), FL3 chains for V20b, V22 and F₃, and FL1-open with end words 31–34 and partner WL 28.
   - Run the full battery on E(5)–E(7).
   - A conjugacy that survives every filter is the only way this route eliminates a candidate.
2. **Turn closing closures into evidence for finiteness.**
   - For E562, V22, V20a and V20c, which close at depth 20, raise wl, bwl and L until the closure changes or clearly stabilises.
   - Seed with closures 2–4 caps above Round 30's.
   - Search for loops whose frame change lies outside D.
   - Look for a peak-reduction or length-monotonicity statement for the frozen-family graph of E562, the smallest closure (26 classes). A bridge lemma is still the only route to a finite Ŝ(U).
3. **Make E(n) uniform.**
   - Prove (E_n) for all n (R28 Theorem A makes it a finite computation), and Theorem E (b^{10} central in K suffices).
   - Prove one separation lemma for the hub x^{k+1}yx^{−k}y^{−4} for all k.
   - Decide the 32 undecided order-12 two-syllable classes (one-relator quotients of triangle groups).
4. **Tower levels.**
   - Finish the Lean closure of L24_53 level 3: explicit derivations for (a) and a certificate for q⁷ = 1 in H₃.
   - Use Baumslag–Gersten and other one-relator coordinates with a solvable word problem for level 4+ of every tower (the test is a finite local group in which the base generator has finite order).
   - Prove an exact SL(3) Theorem P for K₃.
5. **Stable route.**
   - Test π₁(P̃) on every low-tw class of each candidate component, and try to prove the cover heuristic. A tw = 2 member with π₁(P̃) ≅ ℤ, or a tw = 1 member with simply connected P̃, would make a class stably trivial.
   - Prove the general localisation theorem for equivariantised King solutions.
   - Finish the 4 open Ver₁₂⁺/p3 patterns, then rank 7 and the non-commutative cases.
