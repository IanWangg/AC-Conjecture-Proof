# Research round 37

2026-12-14. This is the fourteenth disproof-directed round ([plan](round-37-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. **No disproof of the ordinary or stable Andrews–Curtis conjecture was found.**

The round settled five things:
- **Infinite stabilisers are decided by a program, and two larger closures close** ([exact](round-37-exact.md)).
  - A decision procedure (HNN splitting, free-by-cyclic model, Collins reduction, a homology obstruction that also works with cyclotomic factors of Δ, uniqueness of the twist per component pair) decides all 4 infinite-stabiliser classes of F₃ at bwl 21 that Round 36 skipped. Every twist solution lies in D.
  - F₃ closes at bwl 22 and V20b at bwl 25, both with exact torus re-entry and nothing outside D. All 926 + 1,543 + 901 FAMOPEN cases of these runs are separated by finite quotients, and every certificate passes the coordinator checker.
  - **New limitation:** the bounded closures are not closed under "all partners of length ≤ L". In random samples of 3,650 components of F₃ bwl 21, 33 (about 0.9 %) miss non-torus partners with WL ≤ 21. They give 45 states whose classes the closure lacks entirely; closed under the closure's rules these grow to 64 new states with 75 T(2,·) end states, all with reflection in D. The one-layer partner bound for C′(1/6) classes that the track first used is false as stated.
- **Uniform separation: W2_k is closed for every k** ([uniform](round-37-uniform.md)).
  - Lemma U1 (Lean, every k ≥ 2) and three more k-uniform permutation models, proved for all k by a locality lemma plus one finite window computation each, separate every one of the 33 pair shapes met on W2_k, for every k ≥ 5. Small k (1–4) has certificates. So the W2_k mechanism behind 61 real cases of F₃, V20b and V22 is closed at every bound, as far as its partner families T, P, Q, Q′ go.
  - A classification of the 1,682 distinct separated cases of Round 36 finds 65 relator shapes that recur in the run length K; they are the next targets.
- **C2 is non-trivial; C1 is the last undecided order-12 census class** ([census](round-37-census.md)).
  - C2 = (x⁵yx⁻²y, xy⁷xy⁻⁶) maps onto ³D₄(2) (Lean, explicit images in Sym(819)), so it leaves the candidate list.
  - C1 has no non-trivial map to PGL(3, F) or GL(3, F) for any field F, nor to McL, PSU(6,2), Co3, Suz, Co2, Fi22, PSL(5,4), M22–M24, J1, HS. Own Todd–Coxeter runs stop at 1.2·10⁸ cosets.
  - Exact open closures of E(5)–E(12): no escape, nothing outside D. The first bridge B_n (excess 2n+6) has the same shape for every n, and the closure is identical for n = 9–12 (n-stability is conjectured).
- **Base-family uniqueness is the target itself, not a stepping stone** ([bridge](round-37-bridge.md)).
  - Lean: peak reduction that tolerates plateaus still gives Theorem R; and BFU ⟺ (Ŝ = D) ∧ (every torus family has a base key) (`bfu_iff`). This corrects the Round 37 plan (below).
  - Statement (a) (one step away from the torus skeleton) reduces to (TW∞) + (K_adj); Lemma Λ restricts the abelianisations of reachable T(2,·) relators to six lines if Ŝ = D.
  - Round 35's E562 bwl-30 grid misses 856 classes adjacent to the skeleton; the seeding bound λ ≤ WL + 16 is false; Round 36's three excess-1 bottleneck violations are cap artefacts (explicit paths to the T(2,5) word xyyyxYY). 12,894 + 3,818 classes pass the (TW) test with 0 violations.
  - W₁'s two families are distinct (SL(2,5) certificate). For W₂ it is open whether they coincide, and no SL(2) representation can decide it.
- **Stable route: an exact non-freeness battery with line certificates** ([stable](round-37-stable.md)).
  - Lemma 1.1 (Kurosh plus Euler characteristic) predicts H₁ of every finite-index subgroup if Γ(P) ≅ (ℤ/2)^{∗tw}; Proposition 1.4 shows deviations are always upward; the count lemma |Hom((ℤ/2)^{∗k}, G)| = #{g : g² = 1}^k is in Lean.
  - The battery (index 2 at 26 primes, all S₃, V₄, S₄ and A₅ homomorphisms, no node limits) is calibrated on B³'s cap-4 component (every GAP-FREE class passes, every GAP-NOTFREE class is certified) and decides Round 36's hard cases in about a second. 17,558 certificates, all accepted by an independent checker.
  - No candidate member with free Γ was found at any twist (V22 to cap 15, E562 to cap 21 completely, more time-limited). B³'s normal forms of King's tv~_{2,1} modulo Biedenharn–Elliott never meet the candidates'; their only N-stable feature is a blind numerical state sum (Proposition 3.1).

## Track reports

| Track | Result |
| --- | --- |
| [Exact closures: infinite stabilisers, non-torus slices, larger bounds](round-37-exact.md) | **Proved** (method) + **computed**: automatic decision of infinite-stabiliser classes (`round37_exact_infstab.py`); all 4 classes of F₃ bwl 21 decided, 10 components, 18 twist solutions, every g ∈ D; second route via α_* (sympy) and 8 explicit frozen paths. **Computed**: F₃ bwl 21 rerun identical to Round 36, 926 FAMOPEN all separated; V20b bwl 25 closes (327,856 nodes, 901 FAMOPEN separated); F₃ bwl 22 closes (498,348 nodes, 1,543 cases separated, 63 HUBOPEN covered by Lean hub lemmas). Census of F₃ bwl 21 classes (C′(1/6) 10.3 %, free-by-cyclic 84.2 %). **Refuted**: the one-layer partner bound for C′(1/6) classes; closures are not closed under all partners of length ≤ L (33 of 3,650 sampled components; the 64 missing states found end in D). Caveat: the closure program silently dropped states beyond `--maxnodes` (no earlier closure affected; now reported). |
| [Uniform separation families](round-37-uniform.md) | **Lean** `Round37.UniformW2.U1_sep`, `U1_sep_PP`, `U1_sep_of_pow`: Lemma U1 for every k ≥ 2 and every m with 3 ∤ m. **Proved**: models A, B, B′ kill W2_k for every k (locality Lemma L + one window computation), and with U1 separate all 33 pair shapes for every k ≥ 5; T⁺ ≁ (T⁻)^{±1} for every k ≥ 2. **Computed**: 132 small-k certificates; all 61 real W2_k cases separated; pool of 1,682 distinct cases, 501 shapes, 65 recurring. Negative: the reduced group has finitely many irreducible SL(2, ℂ) characters. |
| [C1, C2 and E(n) bridges](round-37-census.md) | **Lean** `Round37.CensusC2.C2_nontrivial`: C2 ↠ ³D₄(2). **Proved** + computed: C1, C2 have no non-trivial image in PGL(3, F) for any field F. **Computed**: C1 screens (McL, PSU(6,2), Co3, Suz, Co2, Fi22, PSL(5,4), and a re-check of M22–M24, J1, HS) negative; Todd–Coxeter bounds only; E(n) = 1 for n ≤ 20 with 5 ∤ 2n−1; exact closures of E(5)–E(12) with nothing outside D; the first bridge B_n at excess 2n+6 for n = 4–8. **Proved**: Theorem E's triviality half follows from ⟨b^m⟩ ⊴ L for one m = 2^i5^j (hypothesis open). **Conjectured**: n-stability of the closure for n ≥ 9. |
| [Base-family uniqueness and plateau peak reduction](round-37-bridge.md) | **Lean** `Round37.BridgePlateau` (plateau-PR implies the conclusion of Theorem R), `Round37.BridgeBFU.bfu_iff` (BFU ⟺ Ŝ = D ∧ K∞), `frames_agree`, `lambda_lines`. **Proved**: statement (a) ⟸ (TW∞) + (K_adj); Lemma Λ. **Computed**: exact slices of f₀, f₁ (one T(2,·) word each); (TW) test 12,894 + 3,818 classes, 0 violations; the R35 grid misses 856 skeleton-adjacent classes; λ ≤ WL + 16 fails (excess 17); growth to depth 3 (1,478 families, all T(2,7) states with base key and reflection in D); the three bwl-30 violations decided; W₁ A₁ ≠ B₁; W₂'s character variety lies in Fix(τ*). |
| [Exact non-freeness tests, higher twist, T-class normal forms](round-37-stable.md) | **Proved**: Lemma 1.1 (Kurosh prediction), Lemma 1.3, Proposition 1.4 (deviations ≥ 0), Proposition 3.1 (the mod-5 congruence is an F₂₅-point of the BE variety). **Lean** `Round37.StableCount.card_hom_free_prod_z2`. **Computed**: battery with 17,558 checked certificates; calibration on B³ cap 4 (19 GAP-undecided tw = 3 classes pass every stage, open); complete components V22 cap 15, E562 cap 21, C4 cap 10, R107 cap 12, R137 cap 11, U18a cap 12, V20c cap 13 certified non-free at every twist; time-limited E562 cap 22, F8, V20a, V20b; normal forms of B³ at caps 4–6 (21 / 51 / 117 at tw = 2) and the candidates' (96 at tw = 2, 116 at tw = 3), none shared. |

## Coordinator checks

- **exact.**
  - `round36_coord_sepcheck.py` on the three separation files: F₃ bwl 21 926 FTHREE OK; F₃ bwl 22 898 FTHREE, 644 MAT, 1 PERM OK; V20b bwl 25 57 FTHREE, 842 MAT, 2 PERM OK; ALL OK on each.
  - The decision procedure of §1.2 was read: the Collins reduction to B^j = C^j, the metabelian identity (t^{Nj} − 1)(z_B − z_C) = 0, the cyclotomic multiplicity argument behind the homology obstruction, and uniqueness of the twist per component pair are sound.
  - Own Fox-calculus computation of the four Alexander polynomials Δ of the base groups A (from W″ and ψ): all four agree with the report, including the cyclotomic periods P = 1, 6, 10, 6.
  - Own check of the 8 explicit frozen paths (each step a rotation of the previous partner times a rotation of W^{±1}, cyclically reduced; start = φ_k(s_i), end = s_j^σ, up to rotation and simultaneous inversion): 8 / 8 valid; with k replaced by k + 1, 0 / 8. Own computation of g = F_j μ(φ_k) F_i⁻¹ for all 8: equal to the report's and in D (D closed, of order 12).
  - `round37_exact_open.cpp` rebuilt; the F₃ bwl 21 closure rerun with the recorded command (seeds md5-checked) gives the same node line (137,952 nodes, 77,686 classes, 81,435 family searches), 77,162 end states in D and 0 outside, 926 FAMOPEN, and an INFSTAB file identical to the committed one. `round37_exact_infstab.py` on this own INFSTAB file: all 4 classes `DECIDED: no element outside D`, 6 + 3 + 6 + 3 = 18 solutions, 0 undecided, without the finite-quotient fallback.

- **uniform.**
  - `UniformW2.lean` recompiled (7 s); `rho_W2`, `U1_sep_of_pow`, `U1_sep`, `U1_sep_PP` use only propext, Classical.choice and Quot.sound, with no sorry and no native_decide. The Lean definitions of W2_k, T^±, P(m, ε), Q, Q′ match Round 36 fthree §2.5.
  - `certificates/round37_uniform_w2_smallk.txt`: `round36_coord_sepcheck.py` gives 107 MAT OK and 21 PERM OK (the 4 k = 1 cases rely on Round 36's I₃ cover certificates, not re-run).
  - Own re-implementation of models U1, A, B, B′ (own word builder from the Lean definitions, own permutation code) for k = 5–120, 199, 256, 301: each model kills W2_k, and each of the 33 pair shapes is split by cycle types in at least one model; 0 failures. Lemma L was read.
- **census.**
  - Own pure-Python check of `certificates/round37_census_C2_3D4_2.txt`: both relators act trivially on the 819 points, X, Y ≠ id, and ⟨X, Y⟩ is transitive of order 211,341,312 = |³D₄(2)| (sympy).
  - `CensusC2.lean` recompiled (27 s, `decide +kernel`), standard axioms only; the relators match C2.
  - Own GAP check: E(4)–E(7) present the trivial group.
- **bridge.**
  - `BridgePlateau.lean` and `BridgeBFU.lean` recompiled; all theorems use only standard axioms (`frames_agree` only propext); no sorry, no native_decide.
  - `certificates/round37_bridge_W1_sep.txt`: 3 MAT OK.
  - `certificates/round37_bridge_violpaths.txt`: own check of each step (a rotation of the previous partner times a rotation of W^{±1}, cyclically reduced) and of the endpoint keys: 3 / 3 paths valid, ending at xyyyxYY.
- **stable.**
  - `StableCount.lean` recompiled (3.7 s), standard axioms only. The proofs of Lemma 1.1 and Proposition 1.4 were read and are sound: the classes of the ∂f_i span H₁(Γ; F₂) = F₂^k, so each ∂f_i has order 2 and is conjugate to a distinct free factor, and Kurosh plus multiplicativity of χ give the prediction.
  - `round37_stable_certcheck.py` on all ten certificate files (the two gzip files decompressed): 17,558 / 17,558 accepted; with `--negctl` 0 accepted on every file.
  - Own GAP check, independent of the track's linear algebra (free group on the edges, own spanning tree and gauge transform, `GroupHomomorphismByImages`, preimage of the point stabiliser, `AbelianInvariants`): 200 / 200 sampled certificates (120 across all files, 80 of index 4–5) reproduce the claimed dimension and differ from the Kurosh prediction; the negative control fails on all 120.
  - Engine rebuilt; B³ cap-4 calibration rerun: verdict table and certificate file identical to the committed ones.
  - `round37_stable_nfpoint.py` on Round 36's 64 normal forms: G₀ has 22 monic integral elements, Singular's mod-5 standard basis is as stated, and all 64 values are 1.
- **Not rerun:** the exact track's F₃ bwl 22 and V20b bwl 25 closures, its coverage samples and the α_* second route; the census track's C1 screens, Todd–Coxeter runs, E(5)–E(12) closures and n-shift comparison; the bridge track's slices, (TW) tests, λ statistics, growth runs and the W₂ Singular computation; the stable track's higher-twist searches and the cap-5/6 normal forms.

## Corrections and clarifications to earlier rounds

- **Round 37 plan, base-family uniqueness.** The plan called BFU "the crux" towards Ŝ(E(n)) finite. The implication BFU ⇒ Ŝ = D is correct, but `bfu_iff` shows BFU is equivalent to Ŝ = D plus key uniqueness, so it is a reformulation of the disproof target, not a weaker lemma. The local statement (a) and its reduction to (TW∞) + (K_adj) are the real sub-steps.
- **Round 35, E562 grid.** The bwl-30 grid is incomplete at distance 1 from the torus skeleton: 856 classes with WL ≤ 30 adjacent to the skeleton (λ = 36–45, above the grid's teleport caps) are missing. Each is a complete ball with exactly one torus state, with the base key and reflection in D.
- **Round 36 peak, seeding bound.** The bound λ ≤ WL + 16 proposed for skeleton-based seeding is false: the excess reaches 17 at cap 45 and grows with the cap.
- **Round 36 peak, bottleneck violations.** The three excess-1 violations at bwl 30 are artefacts of the partner cap; each family contains the T(2,5) partner xyyyxYY.
- **Round 36 family, C2.** C2 is not a presentation of the trivial group (it maps onto ³D₄(2)); only C1 remains undecided.
- **All closures, coverage.** "Closes with nothing outside D" (Rounds 34–37) means closed under the closure's own rules. Those rules expand only partners found within the BFS cap, so a partner of length ≤ L reachable only through longer words is missed. The exact track measured this on F₃ bwl 21 (33 of 3,650 sampled components, about 0.9 %); the 64 missing states found so far all end in D. The statements remain computed bounds and are weaker than "every state with partners of length ≤ L".
- **Closure program, node cap.** States beyond `--maxnodes` were dropped silently. No closure of Round 36 or earlier reached the cap; Round 37's program reports such drops and prints `NOT A CLOSURE`.

## What is now ruled out, and what is left

- **Chirality** (ordinary route).
  - Cross-family cases: every case met so far is separated, now including F₃ bwl 21/22 and V20b bwl 25. The W2_k mechanism is closed for every k.
  - Infinite stabilisers: decided automatically for components of y-length 1 with free-by-cyclic A; none undecided so far.
  - Torus layers and the first bridge of E(n): (E_n) for all n, the first bridge B_n has one shape for all n = 4–8, and E(5)–E(12) close with nothing outside D.
  - Still open:
    - a proof of (TW∞) and (K_adj), i.e. of statement (a);
    - an a priori bound for the low region (λ-caps do not give one, and the closures are not closed under all short partners);
    - whether W₂'s two families coincide;
    - closures beyond the bounds listed.
  - No candidate was eliminated, and nothing shows Ŝ(U) finite. New candidates: none (C1 would be one if its group is trivial).
- **Quotients of AK(3)** (ordinary route). Not worked on this round; unchanged since Round 35.
- **Hopf-algebraic invariants** (stable route). Unchanged since Round 29.
- **Spines, orbifolds and covers** (stable route).
  - Non-freeness of Γ(P) is now certified line by line, and no candidate component has a member that passes the battery within the caps.
  - Possibly free members of B³'s own class have tw ≤ 5 at caps 4–5, so low-twist searches are the informative ones.
  - Within tv~_{2,1} modulo BE there is no N-stable refinement that distinguishes anything; a separating invariant must use a larger colour set.

## Leads for Round 38

1. **(TW∞) and the low region.** Statement (a) reduces to (TW∞) + (K_adj), and (TW∞) concerns only Aut-coincidences between preimages of conjugacy classes in the two base torus-knot groups; attack it through the Ḡ normal form of Lemma E. Find an a priori bound for the skeleton-adjacent states of a class with WL ≤ c₀, or show there is none. Decide whether W₂'s two families coincide (SL(3, q), coset actions of index 11–20).
2. **Coverage and exact partner bounds.** Close the coverage gap of F₃ bwl 21 (closure at L 30, or the coverage test on all 81,435 components), prove a correct partner bound for C′(1/6) frozen words or a conjugator bound for free-by-cyclic G_W, and push V20b to bwl 26 and E562 to bwl 32 with the automatic pipeline.
3. **The next uniform shapes.** The 115-, 65-, 47-, 46- and 45-case relator shapes: K-uniform models found by search and proved with Lemma L; a general Lean form of Lemma L; P(m, ε) for all m.
4. **C1 and the bridges of E(n).** Screen HN, Ly, O'N, J4 and small Lie-type groups with 7·11 dividing the order for C1; prove that the frozen families of B_n have all torus partners in D·{f₀, f₁} for every n, with an explicit n-shift map; Theorem E via ⟨b^m⟩ ⊴ L.
5. **Stable route.** Use the index-3 score as anneal energy at low twist (V22 tw = 2, E562 tw = 4); decide the 19 GAP-undecided B³ tw = 3 classes; compute King's tv~_{3,1} modulo BE on B³ and the candidates.
6. **Levels (ordinary route, not run since Round 35).** Decide the order of q in H₄ = ⟨p, q | p²qp⁻² = q², (p⁻¹q)⁴⟩.
