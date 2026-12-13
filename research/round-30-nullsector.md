# Round 30 — `nullsector`: the sign-twisted Fib5 ⊠ VecZ2 is the Deligne product up to a grading twist, and grading twists preserve every state sum. All known pure-null components reduce on contractible polyhedra to Fib5 and Ver₇⁺, which take the B³ value on every AC-relevant polyhedron tested.

2026-12-13. Track `nullsector` of the [Round 30 plan](round-30-plan.md). Conventions, the disproof standard and the labels (**proved**, **computed**, **computed (one CAS)**, **conjectured**, **heuristic**, **external**, **open**) are those of the [Round 24 plan](round-24-plan.md). Notation follows [round-29-fourlabel](round-29-fourlabel.md) (points (V, w, t) in King's normalisation, vertex classes in PAIRS order 01, 02, 03, 12, 13, 23, node triads = stars of K₄) and [round-27-nullsector](round-27-nullsector.md) (Fib5, Ver_p⁺, the BQ law).

**No disproof is claimed.** No state sum separates any contractible special polyhedron from B³. The open structural question of Round 29 (the twisted component) is closed *in favour of* Conjecture 2.5, which therefore loses its sharpest test case.

## 0. Summary

1. **The twisted component is identified [proved + computed].**
   * *Twistedness lemma (Lemma 1.2) [proved].* For every ℤ/2-cycle z of a special polyhedron P, the link of S = supp z at each vertex is empty, a triangle or a 4-cycle of K₄. A 2-cell f ⊂ S is twisted iff f has an odd number of corners at vertices where the link of S is a 4-cycle.
   * *Grading twists (Theorem 1.3) [proved].* Suppose every supported triad of a solution contains an even number of labels from a set A (a ℤ/2-grading). For B ⊆ A, define T_B: flip t on B, and multiply V(K) by (−1)^{n_B(K)} on the classes K whose A-coloured edges form a 4-cycle (n_B(K) = number of B-coloured edges). Then T_B preserves the state sum of every special polyhedron, **colouring by colouring**. So it is a gauge symmetry of King's normalisation that is not a triad sign gauge.
   * *Identification (Proposition 1.5) [computed, exact].* The Round 29 component is **exactly** T_{τg}(Fib5 ⊠ VecZ2) (Fib5 with w₁ = 3 and +√2, VecZ2 with ω = ε = 1, Round 29's label map), equal in all 19 V-values, w and t. Round 29's "Hamiltonian-path rule" is T_{τg} on this support. Corrected to T_B, the twist at g also gives a solution (0 violations of U, T1, L̃ and the written-out T), where Round 29's rule at g violated U 36 times.
   * Hence Z_twisted(P) = Z_{Fib5⊠VecZ2}(P) = Z_Fib5(P)·|H₂(P;F₂)| for every special polyhedron P [proved]. Two evaluators confirm this on 8 288 polyhedra, among them 2 399 with twisted cells and H₂(P;F₂) ≠ 0 (894 with Z ≠ 0), and colouring by colouring on 35 744 admissible colourings [computed].
2. **Grading reduction and the AC content of all known pure-null components [proved].**
   * Lemma 1.6: on polyhedra with H₂(P;F₂) = 0, which includes all contractible ones, only the labels of degree 0 for every ℤ/2-grading contribute.
   * Corollary 1.7: on every contractible special polyhedron, the twisted component, Fib5 ⊠ VecZ2 and all refinements of Fib5 give exactly Fib5's value, and Fib5 ⊠ Fib5 gives its square. Refinements of Ver₇⁺ give Ver₇⁺'s value. So **every pure-null component found in Rounds 27–30 is AC-blind iff Fib5 and Ver₇⁺ are**, that is, iff the BQ law holds for them on contractible special polyhedra.
3. **AC-relevant evaluations [computed, two evaluators].** Fib5, Ver₇⁺, the twisted component, Fib5 ⊠ VecZ2 and Fib5 ⊠ Fib5, and on the smaller polyhedra also Ver₁₁⁺ and Ver₁₃⁺, were evaluated on three families, each against the B³ spines (V2_2_thick, Bing, abalone). Every value equals the B³ value, and the two evaluators agree everywhere (details in §3):
   * the Fagan–McCammond spines Y_{2n+1} of AK(n) for n = 1, …, 10 (Y₂₁ has 21 vertices and 22 2-cells);
   * the whole "trefoil spine + one disc" family obtained by allowing every strip sequence in FM's construction: 228 distinct acyclic polyhedra for all sequence lengths ≤ 9, 33 of them with π₁ = 1 proved by Tietze;
   * 200 random contractible, non-3-thickenable special polyhedra from face pairings (mostly 3–5 vertices, so inside the FQW census and AC-trivial; a weak test).

   The second evaluator reads a face pairing off the disk words (its own corner tracing, cells, twistedness and vertex colourings) and shares nothing with Round 27's evaluator but the input.
4. **Conjecture 2.5 [open, sharpened].** Its sharpest test case is now explained, so no counterexample is known. The gauge group must include grading twists (Conjecture 2.5′, §4). Because of Lemma 1.6, the AC application needs only a weaker form for solutions without a non-trivial ℤ/2-grading (Conjecture 2.5_AC). A further consequence: King's t is not an intrinsic invariant of graded solutions, so "t multiplicative" is not a valid product test. Sign charts that differ on a graded label class contain each other's graded solutions.

## 1. The twisted component

### 1.1 Setting

A *ℤ/2-grading* of a point (V, w, t) is a map χ: L → ℤ/2 with χ(a) + χ(b) + χ(c) = 0 for every supported triad {a, b, c}. Put A = χ⁻¹(1). For a vertex class K, let S_A(K) be the set of its A-coloured edges (as edges of K₄) and n_B(K) the number of its B-coloured edges.

If V(K) ≠ 0, each node triad of K is supported, so every node of K₄ meets an even number of A-edges. The even subgraphs of K₄ are ∅, the four triangles and the three 4-cycles, so S_A(K) is one of them.

### 1.2 The twistedness lemma

**Lemma 1.2 [proved].** Let P be a special polyhedron, z ∈ Z₂(P;F₂) a cellular 2-cycle and S = supp z (a set of 2-cells). Then:
* (a) at each vertex the link of S (the corners of S-cells) is ∅, a triangle or a 4-cycle of the link K₄;
* (b) a 2-cell f ⊂ S is twisted iff the number of corners of f (counted along ∂f with multiplicity) at vertices where the link of S is a 4-cycle is odd.

*Proof.* (a) z is a cycle, so each triple line carries 0 or 2 wings of S (counted with multiplicity), and each node of the link K₄ meets 0 or 2 S-corners.

(b) Twistedness is defined by transport (King; `SP._twisted_dual` in `round27_nullsector_core.py`): carry the ordered pair of the two other sheets around ∂f and ask whether it returns swapped.
* Along a triple line the three sheets keep their identity, so whether a sheet lies in S does not change.
* Through a corner of f at a vertex v, from node a to node b of the link, the transport sends the sheet whose corner at a goes to node x ∈ {c, d} to the sheet whose corner at b goes to the same node x. This is the far-end matching of the code.
* Since f ⊂ S, the S-link at v is a cycle through ab.
  * If it is a triangle abc: the other S-sheet at a (corner ac) goes to the sheet with corner bc, which lies in S. The fin (corner ad) goes to the fin bd. The order (S-sheet, fin) is preserved.
  * If it is a 4-cycle a–b–d–c–a: the S-sheet at a (corner ac) goes to bc, which is not in S, and the fin ad goes to bd, which is in S. The order is swapped.
* At every point of ∂f the two other sheets are one S-sheet and one fin: S has exactly two wings at each of its triple lines, and one of them is f. So the pair returns swapped iff the number of 4-cycle corners is odd. ∎

**Corollary 1.4 [proved].** For every z ∈ Z₂(P;F₂), the number of twisted cells in supp z is even. Each 4-cycle vertex contributes four corners, so Σ_{f ⊂ S} tw(f) ≡ 4·#{4-cycle vertices} ≡ 0. Hence the twisted-cell cochain is 0 in H²(P;F₂) = Hom(H₂(P;F₂), F₂). In particular, flipping t on a whole grading class A changes no state sum. (This is why ε = ±1 never mattered in Round 29.)

*Check [computed].* On every ℤ/2-cycle of every test polyhedron with H₂(P;F₂) ≠ 0 there were 0 violations: 3 152 polyhedra (Round 27 test set with FQW ≤ 4, plus 3 000 random face pairings), 3 632 cycles, 7 101 cells. The twistedness computed by `SP` and by the face pairing (edge identified with its reverse) agree on all polyhedra.

### 1.3 Grading twists

**Theorem 1.3 [proved].** Let (V, w, t) be any point over any commutative ring, χ a ℤ/2-grading with A = χ⁻¹(1), and B ⊆ A. Define T_B(V, w, t) = (V′, w, t′) by
* t′(x) = −t(x) for x ∈ B and t′(x) = t(x) otherwise;
* V′(K) = (−1)^{n_B(K)}·V(K) if S_A(K) is a 4-cycle, and V′(K) = V(K) otherwise.

Then for every special polyhedron P and every colouring c, the weight of c under V′ equals its weight under V. In particular Z_{V′}(P) = Z_V(P).

*Proof.* V and V′ have the same support. Let c have non-zero weight. Every triple line then carries a supported triad, so the A-coloured cells form a ℤ/2-cycle S (as in §1.1).
* The ratio of the two weights is (−1)^{N(c)}, with N(c) = #{twisted f with c_f ∈ B} + Σ_v [S_A(c|v) is a 4-cycle]·n_B(c|v).
* Each B-coloured cell lies in S. By Lemma 1.2(b), the first term is ≡ Σ_{f: c_f ∈ B} #(4-cycle corners of f).
* Regrouping by vertices, this equals Σ_{v: 4-cycle} #(B-coloured corners at v) = Σ_v [4-cycle]·n_B(c|v).
* So N(c) ≡ 0. ∎

Remarks.
* The T_B commute and T_B ∘ T_{B′} = T_{B Δ B′}. T_A only flips t on A, since n_A = 4 on a 4-cycle class. So for one grading the twists form (ℤ/2)^{|A|}, with T_A acting by t ↦ t·(−1)^χ.
* The theorem is about closed polyhedra. That T_B also maps solutions to solutions (all local move equations) was verified for Fib5 ⊠ VecZ2 and every B (§1.4). A sketch for general solutions: the sign of a monomial of a relation depends only on boundary data, through the transports along the strips of boundary cells. This is **not** written out (**conjectured** in general).

### 1.4 Identification of the Round 29 component

**Proposition 1.5 [computed (exact arithmetic over F₂₅) + proved consequences].** `round30_nullsector_twist.py` loads the component exactly as `round29_fourlabel_twist.py` does: prime 1 of the (+++−) p = 5 D(W70)-piece, regenerated chart, Round 29 component file.
* Under Round 29's label map 0 ↦ 0, g ↦ 1, τ ↦ 3, τg ↦ 2, the component **equals** T_B(Fib5(w₁ = 3, +√2) ⊠ VecZ2(ω = ε = 1)) with A = {g, τg} and B = {τg}. All 19 V-values, w = (1, 1, −2, −2) and t = (+, +, +, −) agree, with no gauge needed. With −√2 it is equal up to a triad sign gauge.
* The single class whose sign differs, (g, τg, τ, τ, τg, τg) (chart (1,2,3,3,2,2)), is the only supported class with S_A a 4-cycle and n_{τg} odd (n_{τg} = 3). Its τg-edges form a Hamiltonian path. So Round 29's "Hamiltonian-path rule" is T_{τg} on this support.
* Move equations (Round 25 templates: U, T1, L̃ with 4 096 equations each, written-out T with 262 144) for the product, the Round 29 component, T_g, T_τg and T_{g,τg} of the product: **0 violations in every case**. Round 29's twist at g (`round29_fourlabel_twistrule.py`) violated U because the Hamiltonian-path rule is not T_g. T_g also flips V on the class (1,2,3,3,2,2), which has n_g = 1.
* Consequences [proved]:
  * by Theorem 1.3, Z_twisted(P) = Z_{Fib5⊠VecZ2}(P) for every special polyhedron P;
  * the Deligne product formula gives Z_{Fib5⊠VecZ2}(P) = Z_Fib5(P)·Z_VecZ2(P). (Colourings are pairs, and V, w, t factor.)
  * Z_VecZ2(P) = |H₂(P;F₂)|: admissible colourings are exactly the ℤ/2-cycles, each of weight 1.
* State sums [computed, two evaluators]: on 8 288 polyhedra (Round 27 test set with FQW ≤ 4, enumerated polyhedra, controls, lens spaces, plus 3 000 random face pairings of 1–6 tetrahedra with H₂(P;F₂) ≠ 0):
  * the twisted component, the product, T_g(product) and T_τg(product) agree everywhere;
  * Z = Z_Fib5·|H₂(P;F₂)| holds everywhere;
  * Round 27's evaluator and the face-pairing evaluator agree;
  * on the face pairings, the weights agree colouring by colouring (35 744 admissible colourings).
  * 2 399 of these polyhedra have both twisted cells and H₂(P;F₂) ≠ 0, which is exactly where t(τg) can matter; 894 of those have Z ≠ 0.

So question 1 of the plan is settled by option (a). The twist preserves all state sums. The component is the Deligne product Fib5 ⊠ VecZ2 presented in a different gauge of King's normalisation. It is not a new ℤ/2-extension of Fib5 and not a counterexample to Conjecture 2.5. Option (c) (a separating polyhedron) is impossible.

### 1.5 Grading reduction

**Lemma 1.6 [proved].** Let χ₁, …, χ_r be ℤ/2-gradings of a point and L₀ = ∩ ker χ_i. Let V^{(0)} be the restriction of V to the classes with all six labels in L₀ (same w, t). Then Z_V(P) = Z_{V^{(0)}}(P) for every special polyhedron P with H₂(P;F₂) = 0, in particular for every acyclic or contractible P.

*Proof.* In a colouring of non-zero weight, the χ_i-odd cells form a ℤ/2-cycle (§1.1). A 2-complex has no 3-cells, so Z₂(P;F₂) = H₂(P;F₂) = 0 and there are no odd cells. ∎

V^{(0)} is itself a solution if, in addition, the internal cells of King's configurations BE, N and L̃ carry no closed ℤ/2-cycle; this was not checked for L̃. For the components of Corollary 1.7 the question does not arise: V^{(0)} is Fib5, which is a solution.

**Corollary 1.7 [proved].** For every contractible special polyhedron P:
* the twisted component, Fib5 ⊠ VecZ2 and every refinement of Fib5 have state sum Z_Fib5(P), in the matching normalisation. The Round 29 §5.2 points where Fib5 ⊠ VecZ2 shares its odd labels with a second pure-null Fib5 give a sum of two such Fib5 values, one per triad component (Lemma 2.1);
* Fib5 ⊠ Fib5 has Z_Fib5(P)²;
* refinements of Ver₇⁺ have Z_{Ver₇⁺}(P).

The proofs use Lemma 2.4 of Round 29 for refinements, the product formula, Lemma 2.1 for components sharing labels, and Lemma 1.6. So every pure-null triad component met in Rounds 27–30 is AC-blind iff Fib5 and Ver₇⁺ are, that is, iff they satisfy the BQ law on contractible special polyhedra. The BQ law is computed on thousands of polyhedra but is a conjecture in general (Round 27 Conjecture 4.7, gap G1).

## 2. Why this matters for the route

* By Theorem 2.3 of Round 29 only the pure-null solution V₀ can separate contractible polyhedra.
* By Corollary 1.7, every V₀ found so far reduces to Fib5 and Ver₇⁺; the newer Verlinde points Ver₁₁⁺ and Ver₁₃⁺ are also fusion null sectors.
* So the null-sector route can still produce a disproof only through:
  * (i) a pure-null solution that is not a fusion null sector up to sign gauge, grading twists and refinement (a counterexample to Conjecture 2.5′); or
  * (ii) a failure of the BQ law for a Verlinde null sector on some contractible special polyhedron.

  §3 tests (ii) on new AC-relevant families; §4 discusses (i).

## 3. AC-relevant polyhedra [computed, two evaluators]

`round30_nullsector_ac.py` evaluates Fib5 (w₁ = 1), Ver₇⁺, the twisted component (as T_τg of the product), Fib5 ⊠ VecZ2 and Fib5 ⊠ Fib5. Ver₁₁⁺ and Ver₁₃⁺ (Round 27 `verp_point`) are evaluated only on polyhedra with at most 10 2-cells. Every value is computed twice:
* (1) Round 27's backtracking evaluator on the disk words;
* (2) `facepairing_from_disks` + `FacePairing.statesum`. This evaluator traces corners from the disk words to get vertices, nodes and the gluing permutations, then rebuilds the cells by walking around edge classes, takes twistedness from edge reversal, and reads vertex colourings off the tetrahedra.

The converter reproduces the input disks exactly (checked on the abalone, Bing and Y7) and finds Y7's two twisted cells. Reference values (V2_2_thick, Bing, abalone):

| point | Fib5 | Ver₇⁺ | twisted | Fib5 ⊠ VecZ2 | Fib5 ⊠ Fib5 | Ver₁₁⁺ | Ver₁₃⁺ |
|---|---|---|---|---|---|---|---|
| Z(B³) | 2 | 1 | 1 | 1 | −1 (= 2²) | 1 | 1 |

### 3.1 AK(n): the Fagan–McCammond spines Y_{2n+1}

Built with FM's construction (`round25_kingtv_ym.build_Y`; Y₇ matches FM Table 1). Y_{2n+1} is FM's special spine of AK(n) = ⟨a, b | aⁿ = bⁿ⁺¹, aba = bab⟩ [external: FM, arXiv 2611.31420]. Each has 2n+1 vertices, 2n+2 2-cells, χ = 1, H₁ = 0, and 2 or 4 twisted cells.

| n | polyhedron | V, F | twisted cells | Fib5 | Ver₇⁺ | twisted | Fib5 ⊠ VecZ2 | Fib5 ⊠ Fib5 | Ver₁₁⁺ | Ver₁₃⁺ | = B³ | evaluators agree |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Y₃ | 3, 4 | 2 | 2 | 1 | 1 | 1 | −1 | 1 | 1 | yes | yes |
| 2 | Y₅ | 5, 6 | 2 | 2 | 1 | 1 | 1 | −1 | 1 | 1 | yes | yes |
| 3 | Y₇ (AK(3)) | 7, 8 | 2 | 2 | 1 | 1 | 1 | −1 | 1 | 1 | yes | yes |
| 4 | Y₉ | 9, 10 | 4 | 2 | 1 | 1 | 1 | −1 | 1 | 1 | yes | yes |
| 5–10 | Y₁₁ … Y₂₁ | 2n+1, 2n+2 | 4 | 2 | 1 | 1 | 1 | −1 | – | – | yes | yes |

* Ver₇⁺ on Y₂₁ took 21 s and Fib5 ⊠ Fib5 30 s (both evaluators together). Y₂₃ and Y₂₅ were started but stopped to keep within the time budget.
* GAP's Tietze simplification proves π₁ = 1 for Y₃ and Y₅ only. For n ≥ 3 we rely on FM (Y_{2n+1} is a spine of AK(n)) and on the triviality of AK(n) [external].
* Since every Y_{2n+1} has H₂ = 0, Corollary 1.7 predicts the columns "twisted", "Fib5 ⊠ VecZ2" and "Fib5 ⊠ Fib5" from the Fib5 column (normalisation c = 1 for w₁ = 3, Fib5 ⊠ Fib5 = Fib5² = 4 = −1). The table confirms this.
* Output: `results/round30_nullsector_ac_Y.txt`.

### 3.2 The trefoil-spine-plus-one-disc family

In FM's model the complex S ∪ M (the Möbius band whose boundary wraps three times around a circle) is the double mapping cylinder of the trefoil group ⟨a, b | aba = bab⟩. The disc is attached along a loop γ through a sequence of strips. FM's Y_{2n+1} uses one palindromic sequence. `build_trefoil_disc` (the same formulas, with the strip sequence as a parameter; it reproduces `build_Y` exactly for n ≤ 5) accepts every sequence whose arcs neither cross nor fail to close. Each accepted polyhedron is a special polyhedron with χ = 1 and H₁ = 0 (all sequences of length ≤ 9). Those with π₁ = 1 are contractible special polyhedra, hence AC-relevant whatever presentation they realise. π₁ = 1 is proved when GAP's Tietze simplification (`SimplifiedFpGroup`) reaches zero generators; the rest are recorded as acyclic with π₁ not decided.

| strip-sequence length m | distinct polyhedra | acyclic | π₁ = 1 by Tietze |
|---|---|---|---|
| 3 | 3 | 3 | 3 |
| 5 | 11 | 11 | 9 |
| 7 | 43 | 43 | 11 |
| 9 | 171 | 171 | 10 |

* Every value of Fib5, Ver₇⁺, the twisted component, Fib5 ⊠ VecZ2 and Fib5 ⊠ Fib5 on all 228 distinct polyhedra (and of Ver₁₁⁺, Ver₁₃⁺ on the 57 with at most 8 2-cells) equals the B³ value; 0 acyclic ones differ.
* The two evaluators agree on 228 of 228.
* 33 of them are contractible special polyhedra with π₁ = 1 proved by Tietze transformations [computed].
* Output: `results/round30_nullsector_ac.{txt,json.gz}`.

### 3.3 Random contractible non-thickenable special polyhedra

Random face pairings of 3–7 tetrahedra with all six gluing maps were generated, so an edge may be identified with itself reversed, which gives a twisted cell. Kept were those with χ = 1, H₁ = 0 and at least one twisted cell; such a polyhedron is not a spine of any 3-manifold. Duplicates (same disks up to rotation and inversion) were removed.

200 distinct polyhedra from 25022 random face pairings of 3–7 tetrahedra. π₁ = 1 is proved by Tietze for 200 of them. On all 200, Fib5, Ver₇⁺, the twisted component and the products take the B³ value (Ver₁₁⁺ and Ver₁₃⁺ on the 200 with at most 8 2-cells), and 0 differ. The two evaluators agree on 200 of 200 [computed]. By number of vertices: 3: 138, 4: 43, 5: 16, 6: 2, 7: 1. Contractible special polyhedra with at most 6 vertices lie in the FQW census, where every one has a reduction certificate (a 3-deformation to a smaller polyhedron), so only the single seven-vertex polyhedron lies beyond known AC-trivial territory. As an AC test this family is weak; it mainly tests the BQ law and the evaluators on non-thickenable polyhedra.

### 3.4 What was not done

The plan's other candidates (C4, U₁₈ᵃ, V20a, …) were not evaluated: the repository has no special spines for them, and none was built here. Both of their relators are of type T(2, P) with P ≥ 5. FM's model would have to be extended to a double mapping cylinder S¹ ←²− S¹ −P→ S¹ with the P-fold line resolved into triple lines, and the second relator drawn as a curve in general position, where self-crossings become vertices. Two facts would make such a construction a 3-deformation:
* attaching maps homotopic in the base give 3-deformation equivalent complexes;
* the base can be replaced by any complex 3-deformation equivalent to the one-relator complex.

This is Lead 2. By Corollary 1.7 the only question for such spines is the BQ law for Fib5 and Ver_p⁺.

## 4. Conjecture 2.5

**Conjecture 2.5′ [conjectured].** Every connected pure-null point over F̄_p, p ≥ 3, is, up to label permutation, scaling, triad sign gauge and grading twists T_B, a refinement of the null sector of a spherical fusion category of dimension 0.

**Conjecture 2.5_AC [conjectured; weaker; enough for the route].** The same for connected pure-null points that have no non-trivial ℤ/2-grading.
* Sufficiency: by Lemma 1.6 the state sum of any pure-null V₀ on contractible P is that of its degree-0 part V₀^{(0)}, which has no grading.
* A component of V₀^{(0)} that is again graded is handled by iterating, since each step strictly shrinks L₀.
* Together with the BQ law for fusion null sectors (gap G1), 2.5_AC closes the null-sector route.

Status and evidence:
* The sharpest test case of Round 29, the twisted component, is now explained (Proposition 1.5). Every pure-null component found in Rounds 27–30 is covered by 2.5′ [computed + proved].
* **Lesson for identification procedures.** King's t is not an intrinsic invariant of a graded solution: T_B changes t on B and leaves all state sums unchanged. So:
  * "t is multiplicative" is not a gauge-invariant criterion for Deligne products. The correct test is "multiplicative up to a grading twist", and `round29_fourlabel_points.py` should quotient by grading twists before declaring a component unidentified.
  * A graded solution found in one sign chart has T_B-images in every chart that differs from it by B ⊆ A. The twisted component lives in (+++−); the untwisted product is in (++−−), one of the 14 sign patterns of the triangle rule that Round 29 did not run. So the sign patterns of a chart are not independent for graded components, and the search space of Round 29's Lead 2 shrinks accordingly.
* **Ingredients of a proof (open).** A connected pure-null solution should have a unit up to refinement (Round 29 Lead 1), and then be a multiplicity-free 6j-system:
  * King's BE is the Biedenharn–Elliott identity and N gives orthogonality;
  * tetrahedral symmetry is built in;
  * t is the Frobenius–Schur-type sign, now known to be defined only up to grading twists.

  The classical reconstruction of a spherical fusion category from a symmetric multiplicity-free 6j-system (pentagon from BE, F-matrices from 6j-symbols times square roots of dimensions over F̄_p) does not need non-zero global dimension. The gaps are:
  * the existence of the unit;
  * the exact dictionary between L̃ and the twisted-cell signs;
  * a full description of the gauge group of King's normalisation. Is it generated by triad sign gauges, grading twists and scaling? **Open.**
* No counterexample to 2.5′ is known. The secondary question (the Hopf core case of Round 29 Theorem R) was not attempted.

## 5. Status of the decisive questions

| question | status |
|---|---|
| 1. identify the twisted component | **settled**: it equals T_τg(Fib5 ⊠ VecZ2) exactly [computed, exact]; grading twists preserve every state sum colouring by colouring [proved]; so Z_twisted = Z_Fib5·\|H₂(P;F₂)\| for all P [proved]; consistent on 8 288 polyhedra, two evaluators [computed] |
| 2. pure-null components on AC-relevant spines | all known components reduce on contractible P to Fib5 and Ver₇⁺ [proved, Corollary 1.7]; Fib5, Ver₇⁺ (Ver₁₁⁺, Ver₁₃⁺ on small cases) and the products take the B³ value on Y₃–Y₂₁ (AK(1)–AK(10)), on the trefoil+disc family and on random contractible non-thickenable polyhedra [computed, two evaluators]; C4, U₁₈ᵃ, V20a not built (**open**, Lead 2) |
| 3. Conjecture 2.5 | **open**; its test case is explained; sharpened to 2.5′ (grading twists in the gauge group) and the weaker, AC-sufficient 2.5_AC [conjectured] |
| secondary: Hopf core case | not attempted |

The disproof standard is not met.

## Reproduction

All heavy commands ran as `nice -n 10 bash -c 'ulimit -v 3000000; …'`, single-threaded. Scratch: `/tmp/claude-0/s/481689775154/scratchpad/nullsector/`. The FQW census is read from the Round 25 scratch copy (`FQW_DATA`).

```
# chart and Round 29 component file (component file from certificates/round29_fourlabel_gb.tar.gz, tri/out/)
python3 -B experiments/round29_fourlabel_gen.py --char 5 --wvals x,x,x,x --polys core --rule ver11_0123 -- triv4 +++- tri_pppm_p5.sing
# §1: identification, move equations, twistedness lemma, state sums (about 50 s)
python3 -B experiments/round30_nullsector_twist.py tri_pppm_p5.sing out/tri_pppm_p5_dchart_W70_comps.out \
        --nrand 3000 --maxtet 6 --fqw 4 --json results/round30_nullsector_twist.json  > results/round30_nullsector_twist.txt
# §3: AC-relevant polyhedra (GAP for the Tietze check)
TMPDIR=<scratch> python3 -B experiments/round30_nullsector_ac.py --ym 10 --seq 0 --nrand 0 --big 10 > results/round30_nullsector_ac_Y.txt
   # (the recorded file comes from a --ym 12 run stopped during Y23; Y3..Y21 are identical; about 2 min)
TMPDIR=<scratch> python3 -B experiments/round30_nullsector_ac.py --ym 0 --seq 9 --nrand 600 --tets 3,7 --big 10 --gap \
        --json results/round30_nullsector_ac.json   > results/round30_nullsector_ac.txt
```

Files written in this round (all new):
* programs: `experiments/round30_nullsector_lib.py` (grading twists, ℤ/2-cycles and the twistedness-lemma check, face pairings, the independent evaluator, the disk-word → face-pairing converter, the trefoil+disc builder), `experiments/round30_nullsector_twist.py` (§1), `experiments/round30_nullsector_ac.py` (§3);
* results: `results/round30_nullsector_twist.{txt,json}` (§1), `results/round30_nullsector_ac.{txt,json.gz}` (§3).

## Leads for Round 31

1. **Conjecture 2.5_AC, structurally (and the local form of Theorem 1.3).** First write out the local version of Theorem 1.3 (T_B maps solutions to solutions) and check it on further graded solutions, e.g. VecZ2 ⊠ VecZ2 and Ver₇⁺ ⊠ VecZ2.
   Then: Restrict to connected pure-null solutions without a ℤ/2-grading. Prove that such a solution has a unit up to refinement, then derive pentagon and orthogonality from BE and N. Use grading twists and triad sign gauges to fix t to a Frobenius–Schur form, and decide whether these generate the whole gauge group of King's normalisation. Computationally: rerun Round 29's identification on all triangle-rule sign patterns modulo grading twists, and look for a pure-null component that is neither a fusion null sector nor a grading twist of one.
2. **Special spines for two-T(2,P) presentations.** Extend FM's model to the double mapping cylinder of ℤ/2 ← ℤ → ℤ/P with the P-fold line resolved into triple lines, and draw the second relator in general position (self-crossings become vertices). This gives spines of C4, U₁₈ᵃ, V20a and of the D₆ family F(4,1,c+1,c). Evaluate Fib5 and Ver_p⁺ on them; by Corollary 1.7 nothing else is needed.
3. **The BQ law for Verlinde null sectors, proved.** Gap G1 is now the whole remaining content of the route for every known component. Prove Conjecture 4.7 of Round 27: Fib5 and Ver_p⁺ are reductions at the prime above p of BQ's normalised 4-thickening invariants. Alternatively prove directly that their state sums on F₂-acyclic special polyhedra depend only on |H₁|; the colouring-level methods of §1 (ℤ/2-cycles, transports) might extend to the Fib-nets of Fib5.
