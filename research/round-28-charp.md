# Round 28, track `charp`: null sectors in characteristic p

**No disproof is claimed.** Nothing in this report separates Y7, or any other spine of a balanced
presentation of the trivial group, from a spine of B³ by a proved 3-deformation invariant.
Every solution found here gives Y7 the B³ value.

Conventions are those of `research/round-27-nullsector.md`: King's ideal I_F for the label set
F = {0,1,2} with trivial involution, CRT charts by t-signs at w(0) = 1 (Proposition A, Lemma H, colour
symmetry), state sums TV(X), and B³ = `V2_2_thick`. "Y7 ≡ B³ in a chart" means that
TV(Y7) − TV(B³) lies in the chart ideal. This covers every solution over every commutative algebra of
that characteristic, nilpotents included. Labels: **proved**, **computed** (reproduction command plus a
second check), **computed (one CAS)**, **conjectured**, **heuristic**, **external**, **open**.

## 0. Results

1. **Chart closures over F_p (task 1).** A new exact splitting along the self-odd ideal 𝔰 (§3.1,
   **proved**) closes most of the charts that Round 27 could not finish. In every chart where it was
   tested, 𝔰 is idempotent, and the characteristic-p part sits in small W_c = 1 charts.
   * (++−) at p = 7: **Y7 ≡ B³** [computed: two implementations of the chart, one CAS; points
     checked without Singular].
     * The chart is R = R/𝔰 × R[W65⁻¹], and R[W65⁻¹] ≅ F₄₉^16 is reduced: 32 points.
     * 16 of them are Ver₇⁺ up to sign gauge, Galois conjugation and relabelling. The other 16 are
       Ver₇⁺ plus a decoupled trivial sector. There is no new point.
   * (−+−) at p = 7 and at p = 3: **Y7 ≡ B³** [computed: two implementations, one CAS; at p = 3 the
     second implementation reaches D(W65) through the verified symmetry σ = (0 2), §3.6]. Both
     D(W_c)-charts are empty, so 𝔰 ⊆ I and the chart equals its 110-element free part.
   * (++−) at p = 5: **Y7 ≡ B³** [computed: two implementations, one CAS]. Here D(W65) is
     one-dimensional (§3.5). A factorising decomposition gives 16 isolated F₂₅-point pairs and 8
     one-dimensional components. All 80 sampled points satisfy every move equation exactly. Their state sums are Fib5 plus a Vec_{Z/2}-type
     sector, Fib5 plus a trivial sector, or Fib5 alone [computed; the names are heuristic].
   * **Complete primes.** With Round 27's charts, all six sign classes are now closed at **p = 7** and
     at **p = 3**. So TV(Y7) = TV(B³), together with Y3, Y5, Y9, the Poincaré spine and King's acyclic
     polyhedra, holds for **every three-label solution over every F₇- or F₃-algebra**, nilpotents
     included.
   * The other cases are in the table in §3.5. (−+−) at p = 5 is closed on 3 of its 4 CRT pieces.
     (−++) at p = 11 is not closed: its free part I + 𝔰 alone exceeds 2.9 GB (p = 13 not run).
2. **The self-odd constraint (task 2).**
   * For |F| ≤ 3 it holds in characteristic 0 in every sign chart [computed (one CAS), exact over Q].
   * It is **false** for larger label sets. Rep(S₄), with labels (1, sgn, 2, 3, 3′) and
     t = (+,−,+,+,−), solves every move equation exactly over Q and is non-zero on 9 vertex classes
     with the self-odd node triad (3′,3′,3′) [computed, with an independent mod-p check].
   * The mechanism is that Λ³(3′) contains the trivial representation [proved].
   * So the constraint cannot locate characteristic-p solutions in general. The primes where a
     self-odd class stops vanishing do show up exactly as the self-odd D(W_c)-charts that are
     non-empty mod p (§2.4).
3. **New candidate null sectors (task 3).**
   * Products: a Deligne product of solutions is a solution, with multiplicative state sums and
     bubbles [proved; computed on Fib5 ⊠ Vec_{Z/2}]. Hence Ver_p⁺ ⊠ Vec_G^ω cannot separate Y7 from
     B³.
   * Vec_{Z/2}^ω with the non-trivial cocycle is not a point of the framework in any of 16 sign and
     weight normalisations [computed].
   * Ver_{p^n} for n ≥ 2 is not semisimple, so it has no fusion 6j-data [external: BEO].
   * Semisimplified tilting categories: every ≤ 3-label multiplicity-free datum lies in the closed
     charts [proved: Lemma H with CRT]. Ver₅(SL₃) restricted to its self-dual part is Fib5-like
     [heuristic]. Larger ones are **open**.
4. **Literature (task 4).** The move set does generate 3-deformations of special polyhedra, by
   Matveev 1987. When one of the two polyhedra does not embed in a 3-manifold (Y7 has twisted cells),
   the moves T1^{±1}, T2^{±1}, T3 suffice. These are the V-, T- and U-moves [external; §5].

---

## 1. What was asked, and the shape of the answer

The decisive question was to find or rule out null-sector solutions over F_p that are not reductions of
characteristic-0 solutions or of Bobtcheva–Quinn invariants.
* For three self-dual labels, the AC-relevant part is answered completely at p = 3 and p = 7.
  TV(Y7) − TV(B³) lies in King's quotient ideal over F_p, so no F_p-algebra-valued solution, nilpotent
  or not, separates Y7 from B³.
* At p = 5 it is answered up to one CRT piece of (−+−) (§3.5).
* The characteristic-p points with self-odd support that we could decompose are:
  * Ver₇⁺, relabelled, sign-gauged or Galois-conjugated;
  * Ver₇⁺ with a decoupled trivial sector;
  * at p = 5: Fib5 with a dead third label, Fib5 with a trivial sector on the third label, Fib5 with
    a Vec_{Z/2}-type sector sharing one label, and a one-parameter family with Fib5's state sums
    (§3.5).
* All other points lie on self-odd-free parts, where Y7 ≡ B³ holds by ideal membership.
* No genuinely new null sector appears in the three-label charts decomposed here (p = 5, 7). For three
  labels at p ≥ 11, the charts (++−), (−+−) and (−++) remain open. A new null sector more likely needs
  ≥ 4 labels, and §2, §4 and the leads point there [heuristic].

Reductions of characteristic-0 solutions can never separate. If Z(Y7) = Z(B³) holds over a ring O,
it holds mod every prime of O [proved, trivial]. So only non-liftable points matter: Ver_p⁺, Fib5 and
their sums with trivial sectors. These obey the BQ law on every polyhedron evaluated.

## 2. The self-odd constraint

**Definition.** A vertex class c is *self-odd* if one of its node triads is (a,a,a) with t(a) = −1.
The self-odd ideal of a chart is 𝔰 = (W_c : c self-odd).

### 2.1 Three labels, characteristic 0 [computed (one CAS)]

`experiments/round28_charp_selfodd.py` generates each chart over Q with `round26_nilpotent_gen.py`. It
computes a reduced basis with Singular `slimgb`, reduces every self-odd W_c and records the primes in
the leading coefficients.

| chart (w(0) = 1) | basis | dim | self-odd classes | in the ideal | primes in lead coefficients |
|---|---|---|---|---|---|
| triv2 (+−), (−+), (−−) | 16, 16, 11 | 1 | 4, 4, 8 | all | none |
| triv3 (−++) | 519 | 2 | 10 (W0–W9) | 10/10 | {2} |
| triv3 (++−) ≅ (+−+) | 496 | 2 | 10 (W25,…,W65) | 10/10 | {2} |
| triv3 (+−−) | 112 | 2 | 20 | 20/20 | none |
| triv3 (−+−) ≅ (−−+) | 110 | 2 | 20 | 20/20 | none |

(−−−) is the ideal (W) (Round 26 §4), and (+++) has no self-odd class. So **for |F| ≤ 3 with trivial
involution, every characteristic-0 solution vanishes on every self-odd class.**

### 2.2 Rep(S₄): a counterexample with five labels [computed]

`experiments/round28_charp_repg.py S4 --signedE` builds exact 6j-data over Q for the rational
irreducible representations 1, sgn, 2, 3 = std and 3′ = std ⊗ sgn. It works in an ε-symmetric gauge:
T_{σ(abc)} = ε^{sgn σ} σ(T_abc) with ε(abc) = t(a)t(b)t(c). V is the planar tetrahedral network value,
and E(τ) = ε(τ)/θ(τ) is the planar theta normalisation.
* With t = (+,−,+,+,−), dims (1,1,2,3,3) and 15 admissible triads:
  * the S₄-invariance check gives 0 violations;
  * U, T1 and L̃ (15 625 equations each) give 0 violations;
  * the written-out T (1 953 125 equations) gives 0 violations, exact in Fractions, in 15 s;
  * the bubble is B = 24 on every triad.
* 9 non-zero vertex classes contain the node triad (3′,3′,3′), with t(3′) = −1. An example is
  V(1; 3′,3′,3′,3′,3′) = −29 491 200 000 in PAIRS order (0,4,4,4,4,4).
* **Second check** (`experiments/round28_charp_repg_eval.py S4`, mod 1 000 003, independent code path):
  * 400 random T colourings agree with `round25_statesum_equations.lhs_T/rhs_T`;
  * Z(abalone) = Z(Bing) = Z(Y7) = 1;
  * random T/U/T1/L̃ move sequences give 0 violations;
  * negating t of sgn, 2, 3 or 3′ breaks U (201, 392, 360, 360 violations). So t(3′) = −1 is forced.
* Over Q̄ the edge weights can be absorbed (V′ = V·Π√E). This gives a point of King's ideal with a
  non-zero self-odd class. It is of type (i), B ≠ 0, so it depends only on (π₁, χ) by the Round 26
  bubble theorem and is harmless for AC.
* Calibration: Rep(S₃) gives t = (+,−,+), B = 6, 0 violations, no self-odd support, and Z = 1 on
  abalone, Bing and Y7. This reproduces Round 27's RepS3 lift.

### 2.3 Mechanism [proved]

In the ε-symmetric gauge, S₃ acts on the one-dimensional space (a⊗a⊗a)^G through a character, and
ε(aaa) = t(a)³ = t(a). So t(a) = −1 together with (a,a,a) admissible means exactly that the invariant
is alternating, i.e. that Λ³(a)^G ≠ 0.
* For S₄, Λ³(3′) = det(std) ⊗ sgn³ = sgn ⊗ sgn = 1.
* For SU(2) spin 1, the Verlinde case, Λ³(V) = det = 1.
* No group-type datum with ≤ 3 labels has such a triad. A fusion-closed label set is Rep(G/N), and a
  group with ≤ 3 irreducible representations is 1, Z/2, Z/3 or S₃. None of these has a self-dual
  irreducible of dimension ≥ 3.

So the constraint in §2.1 is a small-label phenomenon. Ver_p⁺ violates it because the classical SU(2)
symbol {0 1 1; 1 1 1} = −1/3 survives truncation mod p (Round 27 §3).

### 2.4 Locating the characteristic-p primes

The constraint does not hold in general. In each chart, though, the primes where self-odd classes stop
vanishing are visible directly:
* W_c ∈ I ⊗ Q (§2.1);
* W_c is non-nilpotent modulo I ⊗ F_p exactly when the D(W_c)-chart (W_c = 1, w(0) invertible; §3)
  is non-empty mod p;
* if every chart of a cover is empty, then 𝔰 ⊆ I ⊗ F_p exactly (§3.1).

| chart, class | Q | p = 3 | p = 5 | p = 7 |
|---|---|---|---|---|
| (++−), W65 = (2,2,2)⁶ | empty | (not run) | non-empty, dim 1: Fib5-type points (§3.5) | 32 points: Ver₇⁺ and Ver₇⁺ ⊕ trivial sector |
| (−+−), W0 = (0,0,0)⁶ and W65 | empty | both empty | non-empty: Fib5 with τ = 0 (resp. τ = 2), third label dead | both empty |

The leading coefficients of the Q basis are no guide: (++−) has only the prime 2 there, yet it carries
Ver₇⁺ at p = 7. The relevant primes sit in the denominators of the membership certificates of W_c. This
is "unlucky" in the sense of Round 27 Lemma F, not in the sense of leading coefficients.

## 3. Closing the three-label charts over F_p

### 3.1 Splitting lemma [proved]

Let R = F_p[x]/I be a chart and 𝔰 = (W_c : c ∈ SO)·R.
1. *(idempotent)* If 𝔰 ⊆ I + 𝔰², then 𝔰 = 𝔰², so the finitely generated ideal 𝔰 is generated by an
   idempotent e. Hence R ≅ R/𝔰 × R[e⁻¹], exactly (CRT, nilpotents kept).
2. *(cover)* If 𝔰 ⊆ I + (W_c : c ∈ C) for a subset C ⊆ SO, then the W_c (c ∈ C) generate the unit
   ideal of R[e⁻¹], and W_c = eW_c gives R[e⁻¹][W_c⁻¹] = R[W_c⁻¹]. So
   **f ∈ I ⟺ f ∈ I + 𝔰 and f = 0 in R[W_c⁻¹] for every c ∈ C.**
3. *(grading)* Let A be the weight-free chart, graded by deg w = 1 and deg W = −1. All 2337 generators
   are homogeneous (checked), I_B = I_A|_{w0=1} (checked generator by generator), and every TV(X) is
   homogeneous of degree χ(X) = 1. For homogeneous f and a W-variable u:
   B[u⁻¹] ≅ (A/(u − 1))[w0⁻¹], and f = 0 there ⟺ f ∈ (I_A + (u − 1)) : w0^∞.

   *Proof.* A[u⁻¹] ≅ A₀′[u^{±1}] with A₀′ = A[u⁻¹]₀ ≅ A/(u − 1). Setting w0 = 1, i.e.
   (w0u)·u⁻¹ = 1, identifies u with the degree-0 element a = w0u, which becomes a unit. The image of a
   in A/(u − 1) is w0. ∎

`experiments/round28_charp_split.py` implements the modes free (I + 𝔰), sq (test 𝔰 ⊆ I + 𝔰²),
cover:C, and wc1:c (the weight-free chart with W_c = 1 and w0 inverted by 1 − y·w0, plus `--points`).
`experiments/round28_charp_batch.sh` chains them.

### 3.2 (++−) at p = 7 [computed]

Here SO = {W25, W28, W34, W45, W51, W54, W59, W62, W64, W65}.
* **free:** 496 elements, dim 2, 9 s. Every non-control difference reduces to 0. The only separated
  polyhedra are controls: C1_H1_3_tw2, C1_H1_4_tw0, C2_H1_2_tw0/1, C2_H1_2x2_tw0, C2_H1_3_tw0/1,
  C2_H1_4_tw1/2, C2_H1_6_tw1, C2_H1_8_tw0, L(8,3).
* **sq:** 𝔰 ⊆ I + 𝔰² (0 of 10 not contained). The splitting is exact.
* **cover:** 𝔰 ⊆ I + (W65). So R[e⁻¹] = R[W65⁻¹].
* **wc1:W65:** GB(I_A + (W65 − 1)) has 110 elements, dim 0, 186 s, vdim 32. After inverting w0 it
  has 111 elements, vdim 32 and radical vdim 32. So the chart is **reduced**, with 16 minimal primes,
  each with residue field F₄₉.
  Every non-control difference reduces to 0.

So **TV(X) − TV(B³) ∈ I_7^{(++−)} for X = Y3, Y5, Y7, Y9, P120 and all of King's acyclic test
polyhedra** [computed]. Moreover R ≅ R/𝔰 × F₄₉^16.

**Points** (`experiments/round28_charp_identify.py`, independent of Singular):
* All 32 points satisfy U, T1, L̃ (729 each) and the written-out T (19 683) exactly over F₄₉.
* The identification is exact. Each point is compared with Round 27's `ver7_point(w2, sgn, e2, e3)`
  under the label permutations that respect t. The sign-gauge equations
  V(c) = ±V′(σc) = Π_{x} ε(triad_x(c))·V′(σc) are solved over F₂.
  * **16 points = Ver₇⁺.** 8 have L₀ at label 0, w ∝ (1, 5, 3), σ = (0, 2, 1). 8 have L₀ at label 1,
    σ = (1, 2, 0). Each matches all 8 variants (sgn, e₂, e₃) up to gauge. The bubble is B = 0
    throughout.
  * **16 points = Ver₇⁺ ⊕ trivial sector.** The class (L₄)⁶ is non-zero with V = 1/w(L₄), and every
    other class containing (L₄, L₄, L₄) vanishes. Removing it leaves Ver₇⁺ up to gauge. B = 2 on
    (L₄,L₄,L₄). State sums: Z = Z_{Ver₇⁺} + w(L₄)^χ on all 17 test evaluations (16 polyhedra, Y7 in two encodings). This is the same
    phenomenon as Round 27's (−++) leaf W55 = 2.
  * Direct state sums give Z(Y7) = Z(abalone) = Z(Bing) = Z(Y3) = Z(Y5) = Z(B³ spines) at every point:
    −1 for Ver₇⁺ at this normalisation, and +1 for the trivial-sector sums.

### 3.3 (−+−) at p = 7

Here SO is the 20 classes W0–W9 ((0,0,0) self-odd) together with the 10 above ((2,2,2) self-odd).
* **free:** 110 elements, dim 2, 3 s. Every non-control difference is 0. Separated: C1_H1_4_tw0,
  C2_H1_2_tw0/1, C2_H1_2x2_tw0, C2_H1_4_tw1/2, C2_H1_6_tw1, C2_H1_8_tw0, L(8,3). These are exactly
  the even-torsion controls (ctrl₂).
* **sq:** 𝔰 ⊆ I + 𝔰² (0 of 20 not contained).
* **cover:** 𝔰 ⊆ I + (W0, W65).
* **wc1:W0:** I_A + (W0 − 1) = (1), 295 s. D(W0) is empty.
* **wc1:W65:** I_A + (W65 − 1) = (1), 283 s. D(W65) is empty.

So R[e⁻¹] = 0. Since e is idempotent, e = 0, i.e. **𝔰 ⊆ I**: every self-odd class vanishes on every
(−+−)-solution over every F₇-algebra. The chart *is* its free part. Its reduced basis is the
110-element basis of I + 𝔰, the same size as over Q, and **Y7 ≡ B³** [computed]. Round 27's direct
attempt ran out of memory (slimgb) or did not finish in 12 minutes (std).

### 3.4 Consequence at p = 7 [computed]

Round 27 completed (−−−), (+++) and (+−−), and (−++) by splitting. §3.2 and §3.3 add (++−) and (−+−).
So all six sign classes of King's quotient for F = {0,1,2} are now closed over F₇. By Proposition A
(CRT over t-signs, p ≠ 2), Lemma H and the colour symmetry:

> **For every commutative F₇-algebra R and every R-valued solution of King's relations with three
> self-dual labels, Z_R(Y7) = Z_R(B³). The same holds for Y3, Y5, Y9, the Poincaré spine and King's
> 18 acyclic test polyhedra.**

The only polyhedra that any F₇-solution separates from B³ are the torsion controls and the lens spaces.
The characteristic-7 points with self-odd support:
* (++−) (§3.2): exactly Ver₇⁺ and Ver₇⁺ ⊕ trivial sector;
* (−+−): none;
* (−++): Round 27 §5 found Ver₇⁺ and Ver₇⁺ ⊕ trivial sector on its zero-dimensional leaves; one
  two-dimensional leaf was not decomposed.

### 3.5 Table of the chart closures

"✓" means that all 23 non-control differences reduce to 0, i.e. Y7 ≡ B³. "ctrl" lists the separated
controls by torsion as in Round 27: ctrl₂ is even torsion including L(8,3); ctrl_q is torsion divisible
by the odd prime q, including L(7,2) for q = 7.

| chart | p | free part I + 𝔰 | 𝔰 = 𝔰² | cover | D(W_c)-charts (W_c = 1, w0 inverted) | Y7 ≡ B³ |
|---|---|---|---|---|---|---|
| (++−) | 7 | 496, dim 2; ctrl₂,₃ | yes | W65 | W65: 0-dim, reduced, 32 points over F₄₉ (Ver₇⁺, Ver₇⁺ ⊕ triv); ctrl₂,₃,₅,₇ | ✓ |
| (−+−) | 7 | 110, dim 2; ctrl₂ | yes | W0, W65 | both empty, so 𝔰 ⊆ I | ✓ |
| (++−) | 5 | 496, dim 2; ctrl₂,₃ | yes | W65 | W65: 382 elements, dim 1, 24 factorising components (below); ctrl₂,₃,₅,₇ | ✓ |
| (−+−) | 5 | 110, dim 2; ctrl₂ | yes | W0, W65 | W0 and W65 charts exceed 2.9 GB; finer splitting (below) closes 3 of 4 pieces | partial |
| (−+−) | 3 | 110, dim 2; ctrl₂ except (Z/2)² | yes | W0, W65 | both empty (284 s, 321 s), so 𝔰 ⊆ I | ✓ |
| (−++) | 11 | exceeds 2.9 GB (102 s) | not run | not run | not run | open |

**(++−) at p = 5: the points of D(W65)** [computed; the names in the last column are heuristic].
* minAssGTZ fails on the 382-element basis (Hilbert-series overflow). Singular's `facstd` splits it
  into 24 components whose union is the zero set of D(W65): 16 zero-dimensional ones, each a pair of
  conjugate F₂₅-points, and 8 one-dimensional ones. Each one-dimensional component was cut at the two
  values w = 2 and w = 3 of its free weight, and by W43 = ±W58 where that was needed
  (`experiments/round28_charp_facstd_pts.sing`).
* `round28_charp_identify.py` then checks all 80 points independently of Singular
  (`results/round28_charp_points_ppm_p5.jsonl`). Every point satisfies U, T1, L̃ and the written-out
  T exactly over F₂₅, and Z(Y7) = Z(B³) holds at every point.
* Every test polyhedron has χ = 1, so in the table λ^χ = λ. Labels 0 and 1 have t = +1; label 2 = τ
  has t = −1 and w(τ) = −2.

| components | w | Z(B³) = Z(Y7) | state sums (17 test evaluations) | reading |
|---|---|---|---|---|
| 12, 20 (dim 1) | (1, w1, −2), (w0, 1, −2) | 1 | Fib5's | Fib5 on {0,2} or {1,2}; third label dead, weight free (matches `fib5_point` up to gauge) |
| 11, 19 (dim 1) | the same | 1 + w(x) | Fib5's + w(x) | the same plus a decoupled trivial sector V(x⁶) = 1/w(x) on the dead label x |
| 21–24 (dim 1) | w0 + w1 = 1, w2 = −2 | 1 | Fib5's | support on all three labels (21 classes), B = 0; heuristically Fib5 with its unit mixed with the dead label |
| 1–4 | (1, 1, −2) | 2 | Z_Fib5 + \|H¹(X; Z/2)\| | Fib5 on {1,2} plus a Z/2-sector on {0,1} (triads (0,0,0), (0,1,1); B = 2) that shares label 1 |
| 5–8, 13–16 | (1, −1, −2), (−1, 1, −2) | 0 | Z_Fib5 − \|H¹(X; Z/2)\| | the same type, λ = −1 (B ∈ {0, −2}) |
| 9, 10, 17, 18 | (1, −2, −2), (−2, 1, −2) | −1 | Z_Fib5 − 2·\|H¹(X; Z/2)\| | the same type, λ = −2 (B ∈ {0, 1}) |

* So at every point the state sums are those of Fib5, alone or plus those of a sector of type (i)
  (B ≠ 0), on all 17 test evaluations. A type-(i) sector depends only on (π₁, χ) (Round 26); here it
  contributes λ^χ or λ^χ·|H¹(X; Z/2)|.
* New here is that two sectors can **share a label**. In components 1–4, label 1 is Fib5's unit and
  also the non-trivial element of the Z/2-sector; no vertex class mixes label 0 with τ. The additive
  formula for Z holds on all 17 test evaluations at all 80 points, but it is not proved in general.
* None of these points can separate Y7 from B³. This also follows from the chart membership above.

**(−+−) at p = 5: finer splitting** [computed; one piece open]. Split 𝔰 = 𝔰₀ + 𝔰₂, where 𝔰₀ is
generated by the (0,0,0)-classes W0–W9 and 𝔰₂ by the ten (2,2,2)-classes.
* Both are idempotent: 𝔰₀ ⊆ I + 𝔰₀² and 𝔰₂ ⊆ I + 𝔰₂², with 120-element bases. So
  R ≅ R/𝔰 × R e₀(1−e₂) × R(1−e₀)e₂ × R e₀e₂.
* Covers: 𝔰₂ ⊆ I + (W65), and 𝔰₀ ⊆ I + 𝔰₂ + (W0) (7 s). The direct test 𝔰₀ ⊆ I + (W0) exceeded 2.9 GB.
* **R e₀(1−e₂) = (R/𝔰₂)[W0⁻¹]:** 69 elements, Y7 ≡ B³. Its points are Fib5 on {0 = τ, 1 = unit},
  with label 2 dead and w2 free: w1 = 1, w0 = −2, W10² = 2.
* **R(1−e₀)e₂ = (R/𝔰₀)[W65⁻¹]:** the direct chart exceeded 2.9 GB. The label swap σ = (0 2) is a
  symmetry of the weight-free (−+−) chart (`experiments/round28_charp_sigma.py`, at p = 5 and 7, both
  implementations): all 2337 generators map to scalar multiples of generators, all 42 TV polynomials
  are σ-invariant, and σ maps W0 ↔ W65 and 𝔰₀ ↔ 𝔰₂. So this piece is isomorphic to
  (A/(I_A + 𝔰₂ + (W0 − 1)))[w2⁻¹]. That chart has 69 elements and gives Y7 ≡ B³.
* **R e₀e₂** (both self-odd families non-zero) is **open**.
  * The natural chart is W0 = 1 with W65 and w0 inverted. It and its σ-image (W65 = 1 with W0 and w2
    inverted) both exceeded 2.9 GB (160 s and 184 s).
  * Closing the piece would also need a cover of 𝔰₀ inside R e₂. The cover 𝔰₀ ⊆ I + 𝔰₂ + (W0) gives
    nothing there, and the direct test 𝔰₀ ⊆ I + (W0) exceeded 2.9 GB.
  * Heuristically this piece has no points: a Fib5-type sector has one self-odd label.

Details:
* At p = 5 (++−), the free part has the Q size (496), and the whole characteristic-5 difference sits in
  D(W65). Round 27's full slimgb ran out of memory there.
* (−+−) at p = 3 and 7 has no self-odd point at all. Its full reduced basis is the 110-element basis of
  I + 𝔰, again the Q size.
* Separated controls only ever involve torsion, as the BQ law predicts. At the Ver₇⁺ points, for
  example, C1_H1_3_tw2 has Z/Z(B³) = 4 = 3⁻², C1_H1_5_tw0 has 2 = 5⁻², and L(7,2) has Z = 0. At the
  trivial-sector sums each summand follows its own law: the trivial summand contributes w^χ on every
  polyhedron.

**Status of the six sign classes after this round** (✓ = Y7 ≡ B³ over F_p, nilpotents included):

| p | (−−−) | (+++) | (−++) | (++−) | (+−−) | (−+−) | complete? |
|---|---|---|---|---|---|---|---|
| 3 | ✓ R27 | ✓ R27 | ✓ R27 | ✓ R27 | ✓ R27 | ✓ **R28** | **yes** |
| 5 | ✓ R27 | ✓ R27 | ✓ R27 | ✓ **R28** | ✓ R27 | 3 of 4 pieces ✓ (R e₀e₂ open) | no |
| 7 | ✓ R27 | ✓ R27 | ✓ R27 (split) | ✓ **R28** | ✓ R27 | ✓ **R28** | **yes** |
| 11, 13 | ✓ R27 | ✓ R27 | open (p = 11: free part > 2.9 GB) | open | ✓ R27 | open | no |


### 3.6 Second implementation

The chart generators and all 42 state-sum polynomials were regenerated with
`round26_nilpotent_gen.py --second`. This is Round 25's independent implementation: its own
canonicalisation of King symbols, its own vertex reconstruction and its own twistedness. The resulting
text differs from the first implementation's, while the class numbering agrees. The whole pipeline was
then rerun (`results/round28_charp_charts.jsonl`, field `"implementation": "second"`).
* (++−), p = 7: free, sq and cover agree (496 elements, same separated controls, 𝔰 = 𝔰²,
  𝔰 ⊆ I + (W65)). wc1:W65 agrees too: 110 elements, vdim 32, radical vdim 32, 16 primes and the same
  15 separated controls. `round28_charp_identify.py` on the second implementation's primes gives the
  same 32 points: all satisfy the move equations, 16 are Ver₇⁺ and 16 are Ver₇⁺ ⊕ trivial sector.
* (++−), p = 5: free, sq and cover agree (496 elements, the same 12 separated controls, 𝔰 = 𝔰²,
  𝔰 ⊆ I + (W65)). wc1:W65 agrees: GB0 358 and GB 382 elements, dim 1, 216 s. The same 3 self-odd
  classes are non-zero, and the same 18 controls (ctrl₂,₃,₅,₇) are the only separated polyhedra. The
  `facstd` decomposition of the second implementation's basis gives the same 24 components and the
  same 40 sliced primes. `round28_charp_identify.py` with the second implementation's chart gives
  output identical to §3.5: 80 points, all verified.
* (−+−), p = 7: free, sq and cover agree (110 elements, ctrl₂, 𝔰 = 𝔰², 𝔰 ⊆ I + (W0, W65)).
  I_A + (W0 − 1) = (1) (336 s). The two-step wc1:W65 run exceeded 2.9 GB. The one-step run
  (`wc1y:W65`, which adds W65 − 1 and 1 − y·w0 together) gives I_A + (W65 − 1, 1 − y·w0) = (1)
  (304 s). So the second implementation also has D(W0) = D(W65) = ∅ and 𝔰 ⊆ I.
  A third route does not use the W65 run at all. `experiments/round28_charp_sigma.py` checks that
  σ = (0 2) maps the second implementation's 2337 generators to generators (up to scalars) and fixes
  all 42 TV polynomials. Since I_A + (W0 − 1) = (1) already holds *before* localisation (GB0 = 1, at
  p = 3 and 7 in both implementations), σ gives I_A + (W65 − 1) = (1).
  Negative control: the transposition (0 1) does not preserve t; 387 generator images and 28 TV
  polynomials fail.
* (−+−), p = 3: free, sq and cover agree (110 elements, the same separated controls (ctrl₂ except
  (Z/2)²), 𝔰 = 𝔰², 𝔰 ⊆ I + (W0, W65)). I_A + (W0 − 1) = (1) (GB0 = 1, 332 s). σ = (0 2) is a symmetry
  of the second implementation's p = 3 chart (`round28_charp_sigma.py`), so I_A + (W65 − 1) = (1) as
  well and 𝔰 ⊆ I. The direct W65 run was not repeated for lack of time.
* The points are also checked independently of Singular (§3.2), and their state sums are evaluated by
  `round27_nullsector_core.statesum`, which is not the chart generator's state-sum code.
* The two implementations share Singular as the CAS for the Gröbner bases. The ideal-membership claims
  are therefore labelled "computed (two generators, one CAS)".

## 4. New candidate null sectors

### 4.1 Products [proved; computed]

*Proposition.* Let (V_A, w_A, t_A) and (V_B, w_B, t_B) be solutions on label sets L_A and L_B. Define
the product on L_A × L_B by V((a,b)-colouring) = V_A(a-colouring)·V_B(b-colouring), with w and t
multiplicative. Then the product is a solution, and Z_{A⊠B}(P) = Z_A(P)·Z_B(P) for every special
polyhedron P.

*Proof.* Every move equation is a sum over internal labels of products of local factors. The sum over
L_A × L_B factorises, and so does every state sum. ∎

*Converse.* If A has, for each equation type, a boundary colouring with non-zero LHS, then A ⊠ B being
a solution forces B to be a solution. Fib5's all-0 colouring is such a colouring.

`experiments/round28_charp_products.py` checks the following:
* Fib5, Vec_{Z/2} (t(g) = ±1) and Fib5 ⊠ Vec_{Z/2} satisfy U, T1 and L̃, and T (512 and 262 144
  equations).
* Multiplicativity holds on 48 polyhedra × 4 products with 0 mismatches.
* Vec_{Z/2}^ω (V011110 = −1) fails U (7/64) and T (10/512), so it is not a point. A scan of all 16
  normalisations w(g) = ±1, V000111 = ±1, t(g) = ±1 (inline check) shows that only ω = 1 satisfies
  the equations.

*Consequence.* Ver_p⁺ ⊠ Vec_G^ω gives Z = Z_{Ver_p⁺}·Z_{Vec_G^ω}.
* Ver_p⁺ gives Y7 its B³ value (Round 27 BQ law; §3 here).
* Vec_G^ω with p ∤ |G| has B = |G| ≠ 0, so it is a (π₁, χ)-invariant (Round 26).
* For p | |G| the p-part of ω is trivial, since H³(Z/p, F̄_p^×) = 0.

So **no product of this kind separates Y7 from B³.**

### 4.2 Benson–Etingof–Ostrik categories [external]

Ver_{p^n} and Ver_{p^n}⁺ are not semisimple for n ≥ 2 (Benson–Etingof–Ostrik, *New incompressible
symmetric tensor categories in positive characteristic*, Duke Math. J. 172 (2023), arXiv:2003.10499).
So they carry no fusion 6j-data, and the King state sum needs a semisimple, multiplicity-free datum.
Their semisimplifications are fusion categories in characteristic p. By Ostrik's theorem
(arXiv:1503.01492, Cor. 1.6) every symmetric fusion category over an algebraically closed field of
characteristic p > 0 is Rep_{Ver_p}(G, ε). These are not new beyond Ver_p-equivariantisations
[external/heuristic].

### 4.3 Semisimplified tilting categories of other groups [heuristic; open]

Ver_p(G), the semisimplification of Tilt(G) for p > h, is a symmetric fusion category. By Ostrik it is
Rep_{Ver_p}(H) for some H.
* For three or fewer self-dual multiplicity-free labels, every such datum is a point of one of the six
  triv3 charts [proved: CRT + Lemma H]. So the charts closed in §3 already contain them.
* Ver₅(SL₃) (level 2) has self-dual part {1, ad} with ad ⊗ ad = 1 ⊕ ad and dimension φ. Mod 5,
  x² − x − 1 = (x − 3)², which is Fib5's datum [heuristic, not computed].
* For p = 7, Ver₇(SL₃) at level 4 has self-dual weights (0,0), (1,1), (2,2). These are not closed
  under fusion: (3,0) and (0,3) appear, and ad has multiplicity 2. So it lies outside the
  multiplicity-free self-dual framework.
* G₂ at p = 7 (level 3) has 6 self-dual labels. No explicit 6j-data were available; **open**.

## 5. Literature: the move set and 3-deformations [external]

* Matveev, *The Zeeman conjecture for nonthickenable special polyhedra is equivalent to the
  Andrews–Curtis conjecture*, Sib. Math. J. 28 (1987) 917–928, and Matveev, Izv. Akad. Nauk SSSR 51
  (1987) = Math. USSR-Izv. 31 (1988) 423–434. If K and K′ are special (standard) polyhedra with
  K ↗↘³ K′ and K does not embed in a 3-manifold, then K′ is obtained from K by T1^{±1}, T2^{±1} and
  T3. These are the V-move (T1), the 2–3 move (T2) and the lune/U-move (T3); see Matveev, *Algorithmic
  Topology and Classification of 3-Manifolds*, 2nd ed., Defs. 1.2.3, 1.2.6, 1.3.7.
* A modern restatement is Dynnikov, arXiv:2608.23331, §4.3 (Remark 4.10, Lemma 4.11). There T3
  occurs in one direction only, and T3⁻¹ is the contraction of a twisted standard bigon. A state sum
  that satisfies the U-equation is invariant in both directions, since the equation is symmetric.
* Y7 has twisted 2-cells, so it is non-embeddable, and the hypothesis holds with K = Y7.
* Matveev and Piergallini (Piergallini, Rend. Circ. Mat. Palermo Suppl. 18 (1988)): two special
  spines of the same 3-manifold with ≥ 2 vertices are related by T2^{±1}. So the B³ class (abalone,
  Bing) is well defined.
* King, *Ideal Turaev–Viro invariants*, Topology Appl. 154 (2007) 1141–1156 (arXiv:math/0509187), and
  King's Habilitation, Theorem 13: solutions of the T, N (= U) and L̃ equations give invariants of
  3-deformation of special polyhedra.
* Hence a solution of the four template families verified here (U, T1, L̃, T) is a stable-AC
  invariant of the presentation 2-complex. A separating value would therefore be a disproof once it
  is computed exactly by two implementations. None was found.

## Reproduction

All heavy commands ran as `nice -n 10 bash -c 'ulimit -v 3000000; …'`, single-threaded. DIR is any
scratch directory.

```
# §2.1 self-odd classes over Q   (results/round28_charp_selfodd_Q.jsonl)
python3 -B experiments/round28_charp_selfodd.py -- DIR triv2 +- 1,x        # also -+ and --
python3 -B experiments/round28_charp_selfodd.py -- DIR triv3 -++ 1,x,x     # also ++-, +--, -+-

# §2.2 Rep(S3) calibration and the Rep(S4) counterexample, with the mod-p second check
python3 -B experiments/round28_charp_repg.py S3 --signedE --out results/round28_charp_repg_S3.txt
python3 -B experiments/round28_charp_repg.py S4 --signedE --out results/round28_charp_repg_S4.txt
python3 -B experiments/round28_charp_repg_eval.py S3 > results/round28_charp_repg_S3_eval.txt
python3 -B experiments/round28_charp_repg_eval.py S4 > results/round28_charp_repg_S4_eval.txt
python3 -B experiments/round28_charp_repg.py S4 --signedE --flipt 4 --noT       # negative control

# §4.1 products
python3 -B experiments/round28_charp_products.py > results/round28_charp_products.txt

# §3 chart closures.  w1xx charts: Round 27's files (same generator); weight-free charts:
python3 -B experiments/round26_nilpotent_gen.py --char 7 --wvals 1,x,x -- triv3 ++- DIR/triv3_ppm_w1xx_p7.sing
python3 -B experiments/round26_nilpotent_gen.py --char 7 --wvals x,x,x -- triv3 ++- DIR/triv3_ppm_wxxx_p7.sing
#   free / sq / cover / wc1 in one go (writes JSON lines; GB files next to the .out files):
experiments/round28_charp_batch.sh ++- 7 W25,W28,W34,W45,W51,W54,W59,W62,W64,W65 W65 DIR DIR/out
experiments/round28_charp_batch.sh -+- 7 W0,W1,W2,W3,W4,W5,W6,W7,W8,W9,W25,W28,W34,W45,W51,W54,W59,W62,W64,W65 W0,W65 DIR DIR/out
#   (same pattern for p = 5, 3 and for -++ at p = 11, 13 with SO = W0..W9, cover W0)
#   single steps: python3 -B experiments/round28_charp_split.py CHART.sing free|sq|cover:W65|wc1:W65 OUT --so ... [--points]
#   second implementation of the chart polynomials: add --second to round26_nilpotent_gen.py

# §3.5 (-+-) at p = 5: finer splitting (SO0 = W0,...,W9, SO2 = W25,W28,W34,W45,W51,W54,W59,W62,W64,W65)
python3 -B experiments/round28_charp_split.py DIR/triv3_mpm_w1xx_p5.sing sq DIR/out --so $SO0 --tag s0        # and --so $SO2
python3 -B experiments/round28_charp_split.py DIR/triv3_mpm_w1xx_p5.sing cover:W65 DIR/out --so $SO2 --tag s2
python3 -B experiments/round28_charp_split.py DIR/triv3_mpm_w1xx_p5.sing cover:W0,$SO2 DIR/out --so $SO0 --tag s0mod2
python3 -B experiments/round28_charp_split.py DIR/triv3_mpm_wxxx_p5.sing wc1y:W0 DIR/out --so $SO0,$SO2 --zero $SO2 --tag e0
python3 -B experiments/round28_charp_split.py DIR/triv3_mpm_wxxx_p5.sing wc1y:W0 DIR/out --so $SO0,$SO2 --zero $SO2 --winv w2 --tag e2sigma
python3 -B experiments/round28_charp_sigma.py DIR/triv3_mpm_wxxx_p5.sing             # sigma = (0 2); --perm 1,0,2 = negative control
#   (results/round28_charp_sigma.txt: p = 5, 7 first implementation, p = 3, 7 second, negative control)
#   wc1y:<Wc> adds Wc - 1 and 1 - y*<winv> in one step; --zero sets a list of classes to 0;
#   --inv <W> also inverts W (open piece R e0 e2: wc1y:W0 --inv W65, exceeded 2.9 GB)

# §3.6 second implementation (-+-) p = 7, one-step D(W65) chart; p = 3 via W0 and the symmetry
python3 -B experiments/round28_charp_split.py DIR2/triv3_mpm_wxxx_p7.sing wc1y:W65 DIR2/out --so $SO0,$SO2 --tag second
python3 -B experiments/round28_charp_split.py DIR2/triv3_mpm_wxxx_p3.sing wc1:W0 DIR2/out --so $SO0,$SO2
python3 -B experiments/round28_charp_sigma.py DIR2/triv3_mpm_wxxx_p3.sing

# §3.2 points of the D(W65)-chart, independent of Singular (results/round28_charp_points_ppm_p7.jsonl,
#      second implementation: results/round28_charp_points_ppm_p7_second.jsonl)
python3 -B experiments/round28_charp_identify.py DIR/triv3_ppm_wxxx_p7.sing DIR/out/triv3_ppm_wxxx_p7_wc1_W65.out ++-
python3 -B experiments/round28_charp_identify.py DIR2/triv3_ppm_wxxx_p7.sing DIR2/out/triv3_ppm_wxxx_p7_wc1_W65.out ++-

# §3.5 (++-) at p = 5: facstd components of D(W65), one or more points per component, and their check
#      (results/round28_charp_points_ppm_p5.jsonl; the .sing reads DIR/out/triv3_ppm_wxxx_p5_wc1_W65.gb)
Singular -q --no-warn experiments/round28_charp_facstd_pts.sing > DIR/facstd_pts_ppm5.out
python3 -B experiments/round28_charp_identify.py DIR/triv3_ppm_wxxx_p5.sing DIR/facstd_pts_ppm5.out ++-
#   second implementation: batch.sh ++- 5 ... on DIR2 (charts made with --second), then the same two
#   commands with the .gb path in the .sing changed to DIR2; components, primes and identify output agree

# §3.5 (-++) at p = 11: the free part alone exceeds 2.9 GB (102 s)
python3 -B experiments/round28_charp_split.py DIR/triv3_mpp_w1xx_p11.sing free DIR/out --so W0,W1,W2,W3,W4,W5,W6,W7,W8,W9
```

* Every chart run reduces the 41 differences TV(X) − TV(V2_2_thick) and records the separated
  polyhedra. The JSON lines are in `results/round28_charp_charts.jsonl`. The Gröbner bases and raw
  Singular outputs are in `certificates/round28_charp_gb.tar.gz`.
* The checks behind §3.1(3) are short inline scripts, recorded here:
  * homogeneity: all 2337 generators of `triv3_ppm_wxxx_p7` have w-degree minus W-degree constant;
  * dehomogenisation: the generator sets of `wxxx` at w0 = 1 and `w1xx` coincide after normalisation
    (2337 = 2337 = |intersection|);
  * every TV(X) has χ-degree 1.

## Leads for Round 29

1. **Four labels with the self-odd splitting.**
   * With ≤ 3 labels there is nothing left at p = 3 and p = 7 (§3.4). Every decomposed characteristic-7
     point is Ver₇⁺ or Ver₇⁺ ⊕ trivial sector. Every other point lies in a part where Y7 ≡ B³ holds by
     ideal membership: the self-odd-free parts, and Round 27's undecomposed (−++) leaf.
   * A separating solution at p = 3 or 7 therefore needs |F| ≥ 4, and so does one at p = 5, up to the
     open piece R e₀e₂. King's symbolic ideal for 4 labels exceeded 3 GB in Round 27.
   * The tool of §3.1 should be tried there. Every D(W_c)-chart that finished had dimension ≤ 1 and was
     small (≤ 382 elements, ≤ 6 min). The free parts have the size of the Q-basis. Some charts at p = 5
     did exceed 2.9 GB.
   * Targets:
     * triv4 with t = (+,+,+,−) at p = 5, 7, the smallest charts holding Ver₇⁺ ⊕ one more label;
     * Fib5 ⊠ Vec_{Z/2} (4 labels), as a control;
     * the 4-label sub-charts of Ver₁₁⁺.
2. **Integer certificates for the self-odd charts.**
   * Over Z (Singular `ring r = integer`), I_A + (W_c − 1) + (1 − y·w0) contains a non-zero integer N_c.
   * The primes dividing N_c are exactly those where D(W_c) is non-empty, i.e. where self-odd
     (characteristic-p) points exist. For (++−) we expect N_{W65} to be supported on {5, 7}.
   * Away from these primes every three-label chart equals its free part, so the |F| = 3 problem
     would be decided for all p at once, given luckiness of the free part (Round 27 Lemma F; the
     free bases have the Q size at p = 5, 7).
   * This turns Round 27's "locate the genuinely characteristic-p solutions" into a finite
     computation per label set.
3. **(G1) for null sectors, attacked through the D(W_c)-charts.**
   * Every characteristic-p point found so far has the following form, and all of them obey the BQ
     law on χ = 1:
     * a Verlinde category (Fib5, Ver₇⁺);
     * a sum of such with decoupled trivial sectors on triads (x,x,x), with t(x) = +1 and
       V(x⁶) = 1/w(x);
     * at p = 5, Fib5 with a dead label, with a trivial sector, or with a Vec_{Z/2}-type sector that
       shares a label (§3.5), and a one-parameter family with Fib5's state sums.
   * A structure theorem along these lines would reduce the characteristic-p route to BQ's
     theorem (Round 27 Conjecture 4.7), which is homological. That would close the null-sector route
     to a stable-AC disproof:
     * every D(W_c)-component is a direct sum of a fusion-type null sector and trivial sectors;
     * the self-odd-free part satisfies Y7 ≡ B³.
   * Negative side: a self-odd-free point with B = 0 that is not of this form would be the first
     place to look for a separation.
   * Larger categories (Ver_p(G₂) at p = 7, Ver_p(SL₃) with multiplicities) need the framework to be
     extended to multiplicity (matrix-valued V). Rep(S₄) (§2.2) is a ready-made five-label test case
     for such code.
