# Research round 28

2026-12-13. This is the fifth disproof-directed round ([plan](round-28-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. **No disproof of the ordinary or stable Andrews–Curtis conjecture was found.**

The round settled three things:
- **Chirality: torus skeleton.** The torus-skeleton side of the chirality route is now exact. The Length Lemma proves (F1′) for every torus family, so T(2,·) junction lists are complete at all lengths and slopes.
- **Chirality: what a proof needs.** It was isolated precisely, with two consequences:
  - A finiteness proof must control "bridges" through non-torus states. Certified escapes of three classes pass through such states.
  - The W-family escape holds for every m, and F(4,1,c+1,c) gives infinitely many D₆-candidates.
- **Quotients of AK(3).** The last five open F₂″ tower orbits close at m = 2 (Lean). Classical algebraic invariants of normally generating pairs (crossed modules, relation modules, Fox calculus, Whitehead torsion) provably cannot obstruct.
- **Stable route.** Hopf spine invariants are blind whenever dim H is not a zero divisor, in any symmetric monoidal category, including Deligne categories and arbitrary commutative base rings.

- **Null sectors.** The three-label null-sector programme is closed at p = 3 and p = 7: every three-label solution over any F₃- or F₇-algebra, nilpotents included, gives Y7 the B³ value. The characteristic-0 "self-odd constraint" is false in general, via a Rep(S₄) solution, but that solution has B ≠ 0 and so cannot separate.

## Track reports

| Track | Result |
| --- | --- |
| [Finiteness of stabilisers](round-28-finiteness.md) | **Theorem A, the Length Lemma** (proved, not formalized): for the image (g,h) of a basis in Ḡ = ℤ/P∗ℤ/Q, ‖gⁿh²‖ ≥ (\|n\|−2)‖g‖ for \|n\| ≥ 3. The proof goes through a new Involution Lemma. Computed check: 5.4M cases, 0 violations. **(F1′) holds for every torus family** (proved, with Round 27 Lemmas 2.1 and 4.5), with H₀ = max(1, ⌊P\|c̄\|/4⌋). So T(2,·) junctions are a finite exact computation. **Complete T(2,·) junction lists** (computed; a new Python enumerator agrees with Round 27's C++ engine): U₁₈ᵃ has exactly its four known edges, now unconditionally; V20a/b/c and V22 have two partner slopes per family, all inside the order-12 groups; R325 has none. C4's T(3,4) family and its 39 T(2,n ≥ 11) families have no T(2,·) junction at any length. **Gap theorem** (proved): for these candidates, Ŝ finite ⟺ Ŝ = D ⟺ every T(2,·) relator anywhere in the AC class has its reflection in D. An Aut-equivariant frame invariant exists iff Ŝ is finite. Three layers remain: (L1) T(m,·) junctions, (L2) uniformity over C4's families, (L3) bridges. **Bridges are real** (computed, certified): escapes of E59 ([[−1,−1],[1,2]], 72 moves), E120 and E334 cross 14–185 non-torus states, so the skeleton alone cannot prove finiteness. Lean `FinitenessTwist`: twist identities, the H₀ bound, normality of the hidden-reflection group. |
| [Escape hunting](round-28-escape.md) | **Theorem W** (proved): W_m ~AC H_m(W_m) with μ(H_m) = [[−1,−13],[0,1]] for every m ≥ 1. The partner is a fixed σ-image of the family's trivial partner, so the parameter m enters only through θ(y). **Theorem S** (proved): for T(2,P ≥ 5) families each Stab₀-orbit carries at most one β̄_P-pair of partner slopes, so the W-mechanism cannot close C4, U₁₈ᵃ, V20a/b/c or V22. **Theorem F** (proved): F(4,1,c+1,c) presents the trivial group iff c ≢ 1 (mod 3); otherwise its group is SL(2,5). So there are infinitely many D₆-candidates. **New engine** for exact per-slope T(m,·) partners. For m = 2 it reproduces Round 27 about 30× faster. Its m ≥ 3 word rebuild has a disclosed bug (75 of 251 rebuilt words failed verification), so **all m ≥ 3 bounds are heuristic**. **Computed:** V20a/b/c and V22 have only their 4 known T(2,·) partner slopes to twist height 10,000; U₁₈ᵃ has its 4 to height 4000; R325 has none to 4000. The 37 order-4 survivors give 48 partner slopes to height 1000, all inside the reference groups. No escape anywhere. Not done: decisive-presentation searches, bridges, Lean. |
| [Quotient towers](round-28-towers.md) | **All five open F₂″ tower Aut-orbits close at m = 2** (Lean `TowersL{205,222,223,224,225}m2Cert.acEquiv`, kernel-checked certificates in ⟨x,y \| R²⟩). Three were found by the relator-targeted BFS. The other two, L22_3 and L22_4, were found by a new targeted **flip search**. Every closure has the same shape: AK(3) ~AC (Wc, v) and (W⁻¹c, v) ~AC (x,y) in F₂, with W a rotation of R^{±1}. For m ≥ 3 the tower is obstructed iff an explicit pair T_m (a presentation of the trivial group) is not AC-trivial in Q_m. This is open; searches at m = 3 are inconclusive. **Lemma B″** (Lean). **A BS(3,4)-type coordinate** (Lean) with non-residually-finite cokernel gives necessary condition (S7). **Proposition H** (proved): any two unimodular normally generating pairs give simple-homotopy-equivalent 2-complexes rel K_Q. So crossed-module, relation-module, Fox-calculus and Whitehead-torsion invariants cannot obstruct. C4 has no BS- or Baumslag-type coordinate up to cap 28; P1 has 15 and P2 has 36. |
| [Hopf invariants beyond moderate growth](round-28-deligne.md) | **Theorem G** (proved, any symmetric monoidal category): if P presents the trivial group, λ^{⊗n}∘W_P = Z_H(P)·λ^{⊗n}. Hence λ(1)ⁿ(Z − 1) = 0 and dim H = ε(Λ)λ(1). So H is blind whenever dim H is not a zero divisor in End(1); no moderate growth, abelianness or semisimplicity is needed. **Deligne categories:** Rep(S_t), Rep(O_t), Rep(Sp_t) and Rep(GL_t) are blind for every t in characteristic 0, and in characteristic p for t ∈ F_p (D1, by specialization). There is an independent proof for transcendental t (D2), and their abelian envelopes are blind (D4, via Harman's ultraproducts). Computed in Singular: the object V of the partition category carries no unimodular cocommutative Hopf structure at any t. **Theorem H** (proved, citing Wiebe, Waterhouse and EGA): finite projective cocommutative unimodular Hopf algebras over any commutative ring are blind exactly. This settles the non-reduced question of Round 26. Computed: all first-order deformations over F_p[ε] of 10 examples give Z₁ = 0. **Non-linear targets** (sets, spans, Burnside, groupoids, crossed modules): blind. **Remaining gap:** dim H = 0 and λ(1) = 0, e.g. in the Delannoy category. Literature audit: no new 3-deformation invariants, and no change in the status of AK(3). |
| [Null sectors in characteristic p](round-28-charp.md) | **Self-odd splitting** (proved): if the self-odd ideal 𝔰 is idempotent, a chart splits as R/𝔰 × R[W_c⁻¹]. A grading lemma reduces R[W_c⁻¹] to small weight-free charts with W_c = 1. **Chart closures** (computed with two chart generators and one CAS; points also checked without Singular): (++−) at p = 7 gives Y7 ≡ B³, with R[W65⁻¹] ≅ F₄₉¹⁶ consisting of 32 points (16 Ver₇⁺ up to gauge and relabelling, 16 Ver₇⁺ plus a trivial sector). (−+−) at p = 7 and p = 3: both self-odd charts are empty, so Y7 ≡ B³. Hence **all six sign classes are closed at p = 3 and p = 7**: every three-label solution over any F₃- or F₇-algebra gives Y7, Y3, Y5, Y9 and the Poincaré spine the B³ value. (++−) at p = 5: Y7 ≡ B³; the 80 sampled points are Fib5, Fib5 plus a trivial sector, or Fib5 plus a ℤ/2-type sector, with no new null sector. Open: (−+−) at p = 5 (one of four pieces), (−++) at p = 11 (memory), and p = 13. **Self-odd constraint:** holds in characteristic 0 for \|F\| ≤ 3 (one CAS). It is **false** in general: Rep(S₄) with t = (+,−,+,+,−) solves every move equation exactly and is non-zero on 9 self-odd classes, because Λ³(3′)^{S₄} ≠ 0 (proved). Since B = 24 it depends only on (π₁, χ). **New candidates:** Deligne products of solutions are solutions with multiplicative state sums (proved), so Ver_p⁺ ⊠ Vec_G^ω cannot separate. Vec_{ℤ/2}^ω with ω ≠ 1 is not a solution; Ver_{p^n} (n ≥ 2) is not semisimple (BEO); tilting data with ≤ 3 labels fall in the closed charts. **Literature:** T1^{±1}, T2^{±1}, T3 generate 3-deformations of non-embeddable special polyhedra (Matveev 1987), and invariance of solutions is due to King. |

## Coordinator checks

- **Lean.** Every new Round 28 file compiles, and every `#print axioms` lists only `propext`, `Classical.choice` and `Quot.sound` (some theorems use fewer). No file uses `sorry` or `native_decide`.
  - `FinitenessTwist`.
  - All twelve `Towers*` files, including the five m = 2 certificates, `TowersBaumslagPQ.baumslag_pq` and `TowersBS34.not_obstructs_of_bs34type_torsion`.

  The statement of `TowersL223m2Cert.acEquiv` was read: the group is ⟨x,y | (XXXYYxyXyxxxYXXYXyxxxy)²⟩, the start is AK(3) = (xxxYYYY, xyxYXY) and the target is (x,y). It is checked by kernel evaluation through Round 26's `qcheck_sound`.
- **Finiteness certificates.** Five escapes were checked: E59, E120 and three for E334.
  - All pass the [coordinator AC verifier](../experiments/round24_coordinator_acverify.py) and the elementary [chirality replay](../experiments/round24_coordinator_chirality_replay.py).
  - An independent script checked that each endpoint is exactly φ(start), that φ is an automorphism (Nielsen reduction), and that the matrix is as stated.
  - E59's and E120's matrices have infinite order. E334 has a hyperbolic element (trace 4).
  - A truncated certificate is rejected.
  - GAP confirms that E59, E120 and E334 present the trivial group.
- **Towers certificates.** All five m = 2 certificates replay in the [coordinator quotient replay](../experiments/round24_coordinator_quotient_replay.py). The four flip half-paths and the BS(3,4)-type coordinate pass the AC verifier.
- **Theorem W, independent check.** The coordinator built a W₁₁ escape certificate with Round 27's generator, using the partner v₂₃ (256 letters) from the formula. It passes the AC verifier (28,733 moves) and the endpoint/automorphism check, with matrix [[−1,−13],[0,1]]. This extends the certified range from m ≤ 10 to m = 11. The certificate is at `certificates/round28_coordinator_w11_escape_coord.json.gz`. The escape researcher's check script (`ALL CHECKS PASSED`) and the Theorem F scripts and GAP batch (c ∈ [−10, 30]) reproduce the committed outputs.
- **Escape engine.** The new engine was rebuilt from source. At m = 2 it agrees with the Round 27 engine on V20a (4 slopes, all in the reference group) and on U₁₇ (6 slopes, including both escapes).
- **Finiteness computations.** The V-family Ḡ-solution run reproduces the committed content. The Length Lemma check (P = 3, Q = 2, words up to length 16) gives 41,088 cases and 0 violations.
- **Deligne computations.** The Theorem G and deformation checks reproduce, apart from timings. The partition-category Singular systems give the same outputs as committed: no structure on V, and solutions for the controls 1 and 1⊕1.
- **Null sectors.**
  - Rep(S₄) rerun: byte-identical. Every U, T1 and L̃ template (15,625 each) and all 1,953,125 T equations hold. The solution is non-zero on 9 self-odd classes, with B = 24.
  - Rep(S₄) evaluation rerun: identical. It gives Z = 1 on the abalone, Bing and Y7 (mod 1000003), with 0 violations under random moves, and negating any one t-sign breaks the U equations (201–392 violations).
  - The products check reproduces.
  - The weight-free (++−) chart at p = 7 was regenerated from scratch and split along W65. Its Singular output is identical to the researcher's first-implementation output, apart from timing: Gröbner basis 110/111 elements, dimension 0, vdim 32 and radical vdim 32 (reduced), 16 minimal primes. The only non-zero differences TV(X) − TV(B³) are the 15 controls with H₁ ≠ 0 (including L(7,2)). The numeric fields and control list also agree with the researcher's second implementation.

## What is now ruled out, and what is left

- **Chirality** (ordinary route).
  - T(2,·) junctions are fully decided for every torus family ((F1′) proved). The W-family is out for every m, and the W-mechanism provably cannot close T(2,P ≥ 5) candidates.
  - Remaining candidates:
    - C4, U₁₈ᵃ, R325, V20a, V20b, V20c and V22;
    - the infinite subfamily F(4,1,c+1,c) with c ≢ 1 (mod 3);
    - the order-4 survivors.
  - A finiteness proof, which would disprove ordinary AC, still needs:
    - (L1) T(m,·) junctions, m ≥ 3 (Theorem A_m is only conjectured, and the m ≥ 3 engine is buggy);
    - (L2) uniformity over C4's families;
    - (L3) a bridge lemma, since escapes through non-torus states are now certified for E59, E120 and E334.
- **Quotients of AK(3)** (ordinary route).
  - Every F₂″ tower class of length ≤ 22 is closed at m = 2, and 22 of the 30 classes for all m.
  - An obstruction must satisfy (S1)–(S7). It cannot be detected by crossed-module, relation-module, Fox-calculus or Whitehead-torsion data (Proposition H).
  - The first open cases are m ≥ 3 for the five orbits (the pairs T_m) and F₂″ classes of length 24.
- **Hopf-algebraic invariants** (stable route).
  - Blind whenever dim H (or λ(1)) is not a zero divisor, in any symmetric monoidal category, over any commutative ring.
  - Only dim H = 0 = λ(1) remains, outside maximally nilpotent categories (e.g. Delannoy).
- **Local state sums** (stable route).
  - Three labels: closed at p = 3 and p = 7 (all sign classes), mostly closed at p = 5.
  - Every solution found gives Y7 the B³ value, and products of solutions cannot separate.
  - Remaining room:
    - four or more labels in positive characteristic, where self-odd components could carry new null sectors;
    - the unfinished p = 5, 11 and 13 charts;
    - a structure theorem reducing every self-odd component to fusion null sectors plus decoupled sectors, which together with the Bobtcheva–Quinn law would close the route.

## Leads for Round 29

1. **Bridges and T(m,·) junctions for U₁₈ᵃ and V20a.** By the gap theorem these are the last missing pieces for a finiteness proof. Prove Theorem A_m, and carry Theorem 4.6 over to T(m,·). Fix the m ≥ 3 engine rebuild (test case E63 at slopes (3,1) and (8,3)). Test whether the candidates' AC classes share low-complexity non-torus words with other torus families. Every certified bridge so far leaves a T(3,4) family.
2. **Higher tower levels for AK(3).** Decide whether T₃ is AC-trivial in Q₃ = ⟨x,y | R³⟩ for the five orbits, e.g. by conjugacy tests in ⟨x,y | v, R³⟩. Run the flip search on F₂″ classes of length 24. A T_m proved non-trivial in Q_m would be an obstruction.
3. **The infinite D₆ family.** Uniform analysis of F(4,1,c+1,c), c ≢ 1 (mod 3): torus skeleton, T(5,·)/T(2,·) chains, and the connection of C4's T(3,4) family. Formalize Theorems W and F in Lean.
4. **Hopf algebras of dimension 0.** Classify unimodular cocommutative Hopf algebras on small objects of the Delannoy category, and in characteristic-p Rep(S_t) with t ∉ F_p. Compute Z(AK(3)) for any example that is not a group object.
5. **Four-label null sectors.** Apply the self-odd splitting to four labels (triv4 (+++−) at p = 5, 7; four-label sub-charts of Ver₁₁⁺). Compute integer certificates for I + (W_c − 1) + (1 − y·w₀) over ℤ, which would locate the primes carrying self-odd points for all p at once.
