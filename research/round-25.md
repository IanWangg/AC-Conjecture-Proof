# Research round 25

2026-12-13. This is the second disproof-directed round ([plan](round-25-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. **No disproof of the ordinary or stable Andrews–Curtis conjecture was found.**

The round tested every concrete lead from [Round 24](round-24.md):
- the only known candidate 3-deformation invariant, King's ideal Turaev–Viro invariants, on the AK(3) fake surface;
- new state-sum solutions of the 3-deformation moves;
- the decisive C4 chirality question;
- quotient towers;
- crossed-module torsion.

All five came back negative. The negatives are now exact where feasible, and they sharpen what a disproof would need.

## Track reports

| Track | Result |
| --- | --- |
| [King's ideal TV invariants](round-25-kingtv.md) | King's ideal invariants tv_F do not separate the Fagan–McCammond AK(3) fake surface Y7 from the 3-ball class. The test is exact over Q for every colour set with \|F\| ≤ 2, using cofactor certificates checked by a second implementation. It is also exact over Q in King's full quotient for F = {−1,0,1}. For F = {0,1,2} it holds in every weight-specialised component computed. On 41 test polyhedra, tv_F sees only χ and \|H¹(·;Z/2)\|, \|H¹(·;Z/3)\|. Every component tested is reduced, so King's coset reduces to finitely many numerical state sums (proved, with a Lean core). The only remaining escape is nilpotent structure, which never occurred. King's printed lens-space values contain a misprint. |
| [New state-sum solutions](round-25-statesum.md) | The local move equations (T, U = King's N, Matveev's T1, King's L̃) are derived with exact twist factors and validated three ways. For two labels, every solution over **every commutative ring** gives Y7 the same value as Bing's house and the abalone. This is a strong Gröbner basis over Z, also with edge weights and with an independent twisted weight. On 306 enumerated polyhedra, two-label state sums are a closed formula in χ and dim H₂(·;Z/2); in general this is a conjecture. Four three-label fusion ansätze are equally blind. |
| [The C4 question](round-25-c4.md) | A new closed, framed Aut-quotient engine shows that Round 24's orbit graphs were not closed. Re-run closed, it finds only D₆ for C4 through canonical length 32: 1.17·10⁷ orbits expanded, 2.1·10⁹ edges, 6.1·10⁷ frame coincidences, including long-conjugator moves. For R325 it finds only G₃₂₅ through canonical length 30. A torus-family frame test made 2.3·10⁷ comparisons through frozen moves with unbounded conjugators, all in D₆. Proved: Ŝ(C4) = D₆ ⇔ every hidden reflection in C4's class lies in D₆. A survey found four new length-17/18 presentations of the trivial group with Lean-proved order-12 stabiliser subgroups. Two of them, U₁₇ and U₁₈ᵃ, are new chirality candidates. Scope: ordinary AC only, because one stabilization removes this chirality (research-th14). |
| [Quotient towers](round-25-towers.md) | AK(3) is AC-trivial in ⟨x,y \| b⁶⟩ with b = xyxy⁻¹x⁻¹y⁻¹, and in ⟨x,y \| c⁴⟩ with c = y⁻¹x³yx⁻⁴. Both certificates are new, and there is a shorter Q₇ certificate. By Pride's theorem, no surjection onto these groups obstructs AK(3). Q₈ remains open: no path up to cap 28 (10.8M orbits, exhausted). Proved: ⟨x,y \| Rᵐ⟩ has girth m\|R\|, so a Qₙ search with cap ≤ 2n is a free-group search. Exact AC distances in 2-group, p-central and PSL₂ congruence towers show no separation: AC-trivial AK(2) tracks AK(3) throughout. New exact value: d_{P₆}(AK(3)) = 13. The PSL₂ markings found have trace 0 or 1, so they are elliptic; their towers are quotients of ℤ/2∗ℤ or ℤ/3∗ℤ. |
| [Crossed modules and s-moves](round-25-crossed.md) | **Theorem A** (core in Lean): a crossed module over a free group is a fibre product, C ≅ N ×_{N^ab} C^ab, and π₂ ∩ [C,C] = 1. So bases of free crossed modules carry no "non-abelian torsion" beyond relator tuples and linear data, and the crossed-module form of stable AC is tautological. A crossed-module separation of the substitution pairs would be a quotient obstruction for P itself. Quinn's s-moves have elementary linear part, so linear, crossed-module and quotient invariants never see them. Barmak's pair: the Suslin E₃ factorization is realised by 37 checked Q-moves, and the pair is reduced to an explicit relative pair (s₁,s₂,z) vs (s₁,s₂,ze) with a Magnus-type obstruction. |

## Coordinator checks

All checks below were run independently of the researchers' own checkers unless stated otherwise.

- **Lean.** All seven new Round 25 files compile: `CrossedFibre`, `C4Survey`, `C4CtrlD6_0`, `C4CtrlD6_4`, `TowersElliptic`, `KingtvCRT` and `KingtvReduced`. Every headline theorem depends only on `propext`, `Classical.choice` and `Quot.sound`. One lemma in `KingtvReduced` does not even use choice. The `decide` proofs in `C4Survey` are checked by the kernel; there is no `native_decide`.
- **AC certificates** (coordinator verifier [round24_coordinator_acverify.py](../experiments/round24_coordinator_acverify.py)):
  - all six C4 D₆-generator certificates and all three crossed certificates (Barmak E₃ step, relative certificates A and B) return `ok`;
  - the six elementary C4 certificates also pass the chirality replay, which checks φ(start), the basis property and the matrix;
  - a corrupted target is rejected.
- **Quotient certificates.** The three towers certificates (b⁶, c⁴, Q₇) replay in [round24_coordinator_quotient_replay.py](../experiments/round24_coordinator_quotient_replay.py), with relator substitutions decided by Dehn's algorithm (valid by Newman's theorem). A certificate with one corrupted substitution word is rejected.
- **Survey groups.** GAP coset enumeration confirms that U₁₇, U₁₈ᵃ, U₁₈ᵇ and U₁₈ᶜ present the trivial group.
- **Y7.** The two researchers transcribed Fagan–McCammond Table 1 independently and identically. A separate GAP computation from the face list gives χ = 7 − 14 + 8 = 1 and π₁ = 1.
- **State sums.** The statesum researcher's move-equation substitution test (0 mismatches) and its Z/2-model test (0 failures) were re-run. Its Singular inputs were regenerated from scratch, and the integer Gröbner computation (runZ, 74 s) was re-run. The result matches the record: all 12 differences TV(P) − TV(abalone), including Y7, Bing's house and the Poincaré spine, reduce to 0.
  - Control: the ideal is proper (1 ∉ GB), and the abalone's own normal form is a non-zero polynomial, so the agreement is not vacuous.
- **King's invariants.** The kingtv second implementation reproduces all 22 state sums of the primary one, and both lift certificates (`triv1`, `inv2`) verify. Two tracks cross-check the two-label case: statesum (over Z, its own conventions and code) and kingtv (over Q, King's conventions) independently find Y7 ≡ B³.

## What is now ruled out, and what is left

- **State-sum invariants of 3-deformation (stable route).**
  - King's ideal invariants and general local state sums are blind on contractible special polyhedra in every case computed: all two-label solutions over every ring, F = {−1,0,1} exactly, and several three-label families.
  - Every quotient computed is reduced, hence a finite set of numerical state sums. The numerical solutions found are cycle counts, i.e. homomorphism counts into Z/2, Z/3, S₃, which are constant on contractible complexes.
  - What is left:
    - non-reduced (nilpotent) components, which would be new;
    - numerical solutions that are not constant on contractible polyhedra, which would have to escape a Bobtcheva–Quinn-type reconstruction;
    - labels with a non-trivial involution, i.e. oriented sheets.
- **Algebraic torsion (stable route).** Crossed modules over free groups give nothing beyond relator tuples and linear data (Theorem A). s-moves are invisible to all linear, crossed-module and quotient data. No invariant finer than simple homotopy type is in sight from algebra alone.
- **Chirality (ordinary route).**
  - C4's stabiliser image is D₆ in every closed search through canonical length 32.
  - The question is now equivalent to a statement about hidden reflections of torus relators in C4's AC class.
  - A proof that the "torus triangle" is constant on that class would disprove ordinary AC. It is provably not a general invariant, since it fails on C3 and AK(3).
  - U₁₇ and U₁₈ᵃ are cleaner test cases: they meet no foreign torus families in the searched range.
- **Quotients (ordinary route).**
  - AK(3) is unobstructed in ⟨b⁶⟩ and ⟨c⁴⟩. Finite-quotient distance towers show no separation, and no monotone function can separate inside a finite quotient (Lemma 4.1).
  - Q₈ remains open; caps ≤ 16 are free-group searches by the girth theorem.

## Leads for Round 26

1. **Nilpotents in King's quotient.** Do the primary decomposition of the weight-free CRT components (F = {−1,0,1}, then {0,1,2}), find embedded primes, and test Y7 against B³ in the non-reduced components. Finish F = {0,1,2} exactly and try |F| = 4 with fusion-rule ansätze. Y9 (AK(4)) is ready as a second test input.
2. **No-go theory for numerical state sums.** Prove that every field-valued solution of the local move equations gives an invariant determined by homomorphism counts into a finite group, or find a counterexample. This includes statesum's Conjecture 6 and the oriented-label (non-trivial involution) case.
3. **Frozen-family search for C4, U₁₇, U₁₈ᵃ and R325.** Build a graph whose vertices are frozen families, classify the bridge orbits, and attempt a proof of torus-triangle invariance for the cleanest classes. Push C4 to cap 33.
4. **Q₈ and relator-targeted quotient search.** Use disk-backed tables for Q₈ cap ≥ 29 and b⁷. Only relator runs longer than 2n can add anything beyond a free-group search, so build a search that targets them.
5. **Fresh literature and route audit.** Sweep 2025–2026 work on AC, 3-deformation and 4-dimensional 2-handlebody invariants (Beliakova–De Renzi non-semisimple invariants and Bobtcheva–Piergallini). State exactly what thickening invariants can prove about spines, and update the candidate table (AK(3), C4, U₁₇, U₁₈ᵃ, R325).
