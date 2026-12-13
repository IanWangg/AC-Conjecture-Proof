# Round 27, track `nullsector`: null sectors in positive characteristic. The Verlinde null sectors Ver_p⁺ are built for p = 5, 7, 11, 13 from classical 6j-symbols mod p. For p = 5 and 7 they are reductions, at the prime above p, of SO(3) Turaev–Viro data that solve T, T1, L̃ but not King's N in characteristic 0, and they are not specialisations of any characteristic-0 solution. All four obey the Bobtcheva–Quinn law on the test set. The group-type null sectors are proved (π₁, χ)-invariants. Three-label move ideals over F_p separate nothing in the charts computed (partial). No disproof.

2026-12-13. Researcher slug `nullsector`. Standards and conventions: [round-24-plan](round-24-plan.md), [round-27-plan](round-27-plan.md). Builds on [round-26-nogo](round-26-nogo.md) (bubble move, Theorem 1, Theorem 3.2, the null sector) and [round-26-nilpotent](round-26-nilpotent.md) (Lemma H, King's quotient for F = {0,1,2}).

**No disproof is claimed.** Nothing below separates the Fagan–McCammond fake surface Y7, or any other contractible special polyhedron, from a special spine of B³ by a 3-deformation invariant. Every null-sector solution evaluated takes the B³ value on every contractible or acyclic polyhedron of the test set, and every Gröbner chart computed puts TV(Y7) − TV(B³) in the move ideal. (§3.3 exhibits a characteristic-0 state sum that does separate Y7 from the B³ spines, but it violates King's N-move and is therefore not a 3-deformation invariant; it is used only to explain the mechanism.)

## Summary

1. **Verification [computed].** All null-sector points satisfy their local move equations exactly over finite fields:
   * Fib5 = Ver₅⁺ (four variants), Ver₇⁺ (five variants), RepS3_3 (four variants) and the five F₂ points: three independent derivations of the equations (automatic T, U, T1, L̃; Round-25 templates; King's BE, N, L̃), two state-sum implementations, random move sequences, Z(bubbled P) = 0;
   * the new points Ver₁₁⁺ (5 labels) and Ver₁₃⁺ (6 labels): all Round-25 template equations (up to 1.0·10⁷ of them); for Ver₁₁⁺ also random move sequences and Z(bubbled P) = 0.

   All have B = 0 on every supported triad and Σ_a w(a)² = 0.
2. **The Verlinde family [computed].** For every prime p ≥ 5, *classical* SU(2) Racah–Wigner 6j-symbols reduced mod p, restricted to the integer spins 0..(p−3)/2, define a point Ver_p⁺ over F_{p²}. For p = 5 and 7 it reproduces Round 26's Fibonacci-mod-5 and Ver₇⁺ points exactly (same V², same w, equal state sums on 610 polyhedra). For p = 11 and 13 it gives new null-sector solutions with 5 and 6 labels (§3.4). So the Verlinde null sectors have an explicit uniform construction. It is verified for p ≤ 13 and expected for all p ≥ 5, since Ver_p⁺ is a fusion category for every p; the equations were not proved for general p.
3. **Mechanism: reduction of thickening-dependent data [computed; exact for Fibonacci].** The Fibonacci Turaev–Viro point over Q(√φ) satisfies all T, T1 and L̃ equations and violates 3 of the 19 U-equations (U = King's N). Each defect has √5-adic valuation exactly 1. Its reduction at the ramified prime above 5 is exactly Fib5.
   * The same holds for SO(3)₅ at q = e^{iπ/7} and Ver₇⁺: 19 of 144 U-equations fail, everything else holds (floating point), and the exact reductions of w and V² match.
   * The characteristic-0 Fibonacci state sum takes 169 different values on 116 421 acyclic polyhedra. For example it is 1 on Bing's house and the abalone but 4φ − 6 on Y7. All these values are ≡ 1 mod √5.

   This is Bobtcheva–Quinn's mechanism made explicit in the state-sum language: the dependence on more than the 2-complex is carried exactly by the N-move defect, and that defect is divisible by the uniformiser.
4. **The Verlinde points obey the Bobtcheva–Quinn law [computed].** For Fib5 and Ver₇⁺ the law was checked on all 5434 polyhedra with χ ≥ 1, out of a test set of 5736; for Ver₁₁⁺ and Ver₁₃⁺ on 520 of 610.
   * Z(P) = c·t₁⁻² mod p if b₂ = 0 and p ∤ t₁, and Z(P) = 0 otherwise. Here t₁ = |Tors H₁(P;Z)| and c = Z(B³).
   * This is exactly BQ's Proposition 1.3 for the class-0 SL(2) Q-invariant ([external] arXiv math/0012212).
   * Every acyclic polyhedron, including Y7, Y3, Y5, Y9 and the Poincaré spine, takes the B³ value.
   * At χ ≤ 0 the values are not homological, and "Conjecture V" (Z = 0 when H₂(P;F_p) ≠ 0) is false there.
5. **Group-type null sectors are (π₁, χ)-invariants [proved; lifts verified in exact arithmetic].** RepS3_3 over F₉ and all five F₂ points are reductions of explicit characteristic-0 solutions with B ≠ 0 on their support. Round 26's Theorem 3.2 then applies. Explicitly, Z_{RepS3,3}(P) ≡ |Hom(π₁P, S₃)|·6^{χ−1}·2^{χ} mod 3.
6. **Fib5 and Ver₇⁺ are not specialisations of characteristic-0 solutions [proved; computer-assisted] (§3.2).**
   * Fib5 is excluded by explicit integer elements of all 29 minimal primes of the two-label T+U ideal over Q. Independently, V011111 lies in King's ideal over Q on the chart t = (+,−), w(0) = 1; an explicit cofactor certificate is verified in exact arithmetic, and its denominator is 30 = 2·3·5.
   * For Ver₇⁺, the Q-Gröbner basis of King's ideal on the chart t = (+,−,+), w(0) = 1 has 503 elements and is 7-integral. It contains the single variable V011111, which equals 5 ≠ 0 at Ver₇⁺. An independent implementation of the generators gives a byte-identical reduced basis. The control RepS3_3, which does lift (item 5), passes the same test.
   * In characteristic 0 this chart forces V = 0 on 29 vertex classes, each containing a triad with t(a)t(b)t(c) = −1. Among them are all 10 classes containing the triad (1,1,1), where t(1)³ = −1. The other 19 classes with an odd triad are not forced: for V000001, V011120 and V122221, Rabinowitsch tests show that characteristic-0 solutions with non-zero weights can have them non-zero.
   * Every Ver_p⁺ has t(1) = −1 and supports the triad (1,1,1): V111111 = {1 1 1; 1 1 1} = 1/6, a unit mod p for p ≥ 5 (checked for p ≤ 13). For p = 5 and 7 the point escapes the characteristic-0 constraint only because every membership certificate has p in its denominators.

   Together with item 3: for p = 5 and 7, the only natural characteristic-0 lifts of the Verlinde points are non-solutions.
7. **Rigidity [computed].** The Zariski tangent space of the solution scheme is the scaling line at Fib5, at Ver₇⁺ and at RepS3_3. So these points are reduced and isolated in their charts, and carry no nilpotent deformations. The F₂ points have 1–2 extra tangent directions, but no first-order deformation separates any of 28 acyclic polyhedra from the abalone.
8. **Theory (§4).**
   * We state BQ precisely, with its hypotheses, and give a conditional theorem (Proposition 4.3).
   * We formulate the precise conjecture suggested by item 3 (Conjecture 4.7): Verlinde null sectors are reductions of BQ's normalised 4-thickening invariants.
   * Two lucky-prime lemmas [proved]. Lemma L: reducedness over F_p at a lucky prime implies reducedness over Q, a route to Round 26's open (+++) reducedness. Lemma F: in a lucky chart every F̄_p-solution is a specialisation of characteristic-0 solutions, so null sectors can only live in unlucky charts.
   * The general statement "every null-sector solution is homological at χ = 1" reduces to gaps G1–G3, none of which is closed here.
   * Lemma H extends to characteristic 2 [proved].
9. **Move ideals over F_p (§5) [computed].**
   * **Two labels: complete.** For p ∈ {2, 3, 5, 7, 11, 13} and both involutions, every chart finished, and TV(X) − TV(B³) lies in King's full ideal over F_p for all 23 acyclic test polyhedra X, Y7 included. So no two-label solution over any commutative F_p-algebra, nilpotents included, separates Y7 from B³.
   * **Three labels (triv3): partial.** Every chart that finished is clean in the same sense:
     * (−−−), (+++) and (+−−) at p = 3, 5, 7, 11, 13;
     * (−++) at p = 3 and 5, and at p = 7 through a CRT splitting tree (9 nodes, 6 leaves, all clean). Its zero-dimensional leaves consist exactly of Ver₇⁺ (8 sign variants) and of "Ver₇⁺ plus a trivial sector" (8 variants, Z = 3^{−χ}·Z_{Ver₇⁺} + 4^χ);
     * (++−) at p = 3.

     The sign classes {−−−} and {+++} are therefore settled for all five primes.
   * The remaining charts exhaust 2.9 GB in Singular: (++−) and (−+−) at p ≥ 7, (−++) at p = 11 and 13, (++−) and (−+−) at p = 5, and (−+−) at p = 3. At p = 7, splitting finds no univariate element with two or more coprime factors at degree bounds 3 and 4. This is the gap for three labels; the characteristic-p components live there (Ver₇⁺ sits in (++−)).
   * **Three labels with a non-trivial involution (inv3): complete** for p ∈ {2, 3, 5, 7, 11, 13} (8 charts per odd prime, 2 in characteristic 2, all clean). At p = 3 this includes the Vec_{Z/3} null sector (B = 3 ≡ 0) with all its nilpotent neighbourhood.
   * Characteristic 2 with three labels: the single chart ran out of memory (open).
10. **King's (+++) component (§6).** Y7 ≡ B³ there holds over Q (Round 26) and now over F₃, F₅, F₇, F₁₁ and F₁₃, each with a 2567-element basis. Since ideal membership covers nilpotents, reducedness is not needed for AC on this component. Reducedness itself is still open; Lemma L reduces it to a single lucky prime.

## 0. Setting

Conventions are those of [round-26-nogo](round-26-nogo.md) §0. In brief:
* P is a special polyhedron with ≥ 2 true vertices.
* The state sum is Z(P) = Σ_c Π_f w(c_f)·t(c_f)^{tw f}·Π_v V(c|v), over colourings c of the 2-cells by a finite label set L.
* The local move equations are T (2–3), U (= King's N), T1 and L̃, with twist factors.
* By King's Theorem 13 ([external], Habilitation; Matveev's moves), a solution gives a 3-deformation invariant of special polyhedra with ≥ 2 true vertices.

Further notation:
* The bubble weight of a triad τ = (a,b,c) is B(τ) = Σ_{x,y,z} w(x)w(y)w(z)V(a,b,c,x,y,z)².
* The *null sector* is the set of supported triads with B(τ) = 0.
* Round-26 Theorem 1 [proved]: the sectors with B ≠ 0 depend only on (π₁, χ). Round-26 Theorem 3.2 [proved]: specialisations of solutions over a domain whose generic fibre has B ≠ 0 on its support are (π₁, χ)-functions.
* χ = χ(P), b_i = rank H_i(P;Z), t₁ = |Tors H₁(P;Z)|. For a 2-complex, H₂(P;Z) is free, and dim H₂(P;F_p) = b₂ + #{cyclic factors of Tors H₁ of order divisible by p}.
* Vertex colourings: the six wings at a vertex are the six edges of K₄ and the four triads are the stars of the K₄-vertices. V is given on lexicographically minimal S₄-representatives, arc order 01,02,03,12,13,23.

The points:

| point | field | labels | w | t | supported triads | source |
|---|---|---|---|---|---|---|
| Fib5 (= Ver₅⁺) | F₂₅ (s² = 2) | 2 | (2w₁, w₁) | (1, −1) | 000, 011, 111 | Round-26 nogo prime 30 (two labels, F₅); = Ver_5⁺ of §3.4 |
| Ver7 (= Ver₇⁺) | F₄₉ (s² = 3) | 3 | (3w₂, 2w₂, w₂) = (1,3,5) at w₂ = 5 | (1, −1, 1) | 000, 011, 022, 111, 112, 122 | Round-26 nogo SO(3)₅-ansatz primes 29–32 over F₇; = Ver_7⁺ of §3.4 |
| Ver11, Ver13 | F₁₂₁, F₁₆₉ | 5, 6 | (1, 3, 5, …, p−2) | ((−1)^j) | 18, 27 triads | new, §3.4 |
| RepS3_3 | F₉ (s² = −1) | 3 | (−w₂, −w₂, w₂) | (1, −1, 1) | 000, 011, 022, 122, 222 | Round-26 nogo RepS3-ansatz primes 15/16 over F₃ |
| Z2_1 … Z2_5 | F₂ | 2 | (1, 1) | (1, 1) | see `Z2_PRIMES` | Round-26 nogo type (ii) primes over F₂ |

Values in detail:
* **Fib5**, with v = −2/w₁: V000000 = V111111 = v, V011110 = V011111 = 2v, V000111 = s·v, all other V = 0.
* **Ver7**, with A = 2/w₂ and S² = 3A²:
  * V000000 = −A, V111111 = A, V011110 = V011111 = V011112 = 2A;
  * V011221 = V011222 = e₂e₃A, V022220 = V022221 = −3A, V111112 = −A, V112211 = 3A, V112212 = 2A, V122221 = A;
  * V111222 = S, V000111 = 2e₃S, V000222 = e₂S, V111122 = 3S.

  The signs e₂ = σ(022) and e₃ = σ(011) form an edge gauge.
* **RepS3_3**, with A = −1/w₂:
  * V000000 = V000111 = V011110 = V122222 = A;
  * V122221 = V022222 = V022221 = V022220 = −A;
  * V011222 = V000222 = iA with i² = −1, and V222222 = 0.

Code:
* `experiments/round27_nullsector_core.py`: field arithmetic, special polyhedra, the state sum, and the Fib5/Ver7 points.
* `experiments/round27_nullsector_groupeval.py`: RepS3_3 and Z2_k.
* `experiments/round27_nullsector_verp.py`: Ver_p⁺ for any p.

## 1. Verification of the points [computed]

`python3 -B experiments/round27_nullsector_verify.py all` (about 80 s) and `python3 -B experiments/round27_nullsector_groupeval.py verify` (about 90 s) run six checks per point. All arithmetic is exact over the point's field.

1. **Automatic equations.** The T, U, T1 and L̃ equations read off generic move instances (`round26_nogo_oriented.build_ideal`): 74/19/19/28 equations for two labels, 1950/144/144/243 for three.
2. **Hand templates.** Round 25's hand-written templates (`round25_statesum_equations`): m⁹ T-equations and m⁶ each of U, T1, L̃.
3. **King's relations.** BE, N and L̃ as coded in `round25_kingtv_core`, with variables matched through King's S₄-classes.
4. **Bubble weights.** B(τ) on the supported triads, from the formula and from the automatic bubble instances.
5. **Two state-sum implementations.** This round's backtracking evaluator against Round 25's `Poly` with Round 26's colourings (brute force), on about 600 small polyhedra.
6. **Move invariance.** Random T/U/T1/L̃ sequences starting from Y7, Bing's house and the abalone, and Z(bubbled P).

Results:

| point (variants) | equations violated (1)/(2)/(3) | B on support | Σ w² | (5) mismatches | (6) violations; Z(bubble) |
|---|---|---|---|---|---|
| Fib5 (w₁ ∈ {1,3}, ±s) | none/none/none | 0,0,0 | 0 | 0 of 609 | 0; 0 |
| Ver7 ((sgn,e₂,e₃) ∈ {(1,1,1),(−1,1,1),(1,−1,1),(1,1,−1),(1,−1,−1)}) | none/none/none | 0 (six triads) | 0 | 0 of 607 | 0; 0 |
| Ver11 | –/none (1.95·10⁶ + 3·15625)/– | 0 (18 triads) | 0 | – | 0; 0 |
| Ver13 | –/none (1.01·10⁷ + 3·46656)/– | 0 (27 triads) | 0 | – | not run |
| RepS3_3 ((w₂,i,gauge) ∈ {(1,+,1),(1,−,1),(2,+,1),(1,+,−1)}) | none/none/none | 0 (five triads) | 0 | 0 of 607 | 0; 0 |
| Z2_1, Z2_2, Z2_5 | none/none/none | 0 | 0 | 0 of 609 | 0; 0 |
| Z2_3 (B(000) = 1), Z2_4 (B(111) = 1) | none/none/none | mixed | 0 | 0 of 609 | 0; 1 |

* **Ver11 and Ver13.** Derivations (1) and (3) were not run: the symbolic ideals for ≥ 4 labels exceed the 3 GB limit (King's ideal raised MemoryError). Their equations were checked with derivation (2), streamed. Ver11 also passed the independent move-invariance test (6). The T-check evaluates a written-out form of the T template; it is first compared with Round 25's `lhs_T`/`rhs_T` on 300 random colourings.
* **Negative control.** Flipping the signs of V011221 and V011222 of Ver7 alone violates 7 T-equations. So the checks do discriminate, and the gauge relation sign(V011221) = sign(V011222) = sign(V000222)·sign(V000111) is forced.
* **Z2_3 and Z2_4** are not pure null-sector points: one triad has B = 1. By Theorem 1 their value splits into a null part and a (π₁, χ)-part.

## 2. Values on the test set [computed]

### 2.1 The Verlinde points

`nice -n 10 python3 -B experiments/round27_nullsector_eval.py --rand 60000 60000 --fqw 4 --out results/round27_nullsector_eval.txt` takes 27 s and writes the per-polyhedron JSON (`results/round27_nullsector_eval.json.gz`). The test set has 5736 special polyhedra:
* the 306 enumerated polyhedra of Round 25;
* the abalone, Bing's house, and Y7 in the Round-25 encoding;
* Y3, Y5, Y7, Y9 from Round 25 kingtv;
* King's 19 small acyclic polyhedra and 16 torsion controls;
* L(7,2), L(8,3), L(8,3)#L(7,2), L(8,3)#L(8,3);
* all 4934 FQW fake surfaces of complexity ≤ 4, together with 5.1.1 and the Poincaré spine 5.28.136;
* random duals of 3- and 4-tetrahedron face pairings, with H₁ up to Z/17 and Z/56.

**Result (computed).** Normalise c := Z(abalone): c = 2 for Fib5 and c = 1 for Ver7. For all 5434 polyhedra with χ ≥ 1, and for both points:

  Z(P) = c·t₁⁻² ∈ F_p  if b₂ = 0 and p ∤ t₁,   Z(P) = 0  otherwise     (BQ law)

with 0 mismatches. Every χ ≥ 2 polyhedron has Z = 0 (there b₂ ≥ 1). The χ = 1, b₁ = 0 rows, as (Z_Fib5, Z_Ver7) with counts:

| Tors H₁ | 0 | Z/2 | (Z/2)² | Z/2×Z/4 | Z/2×Z/6 | Z/3 | Z/4 | Z/5 | Z/6 | Z/7 | Z/8 | (Z/8)² | Z/9 | Z/10 | Z/11 | Z/12 | Z/13 | Z/14 | Z/15 | Z/16 | Z/17 | Z/56 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (Fib5, Ver7) | (2,1) | (−2,2) | (2,−3) | (−2,1) | (−2,2) | (−2,−3) | (2,−3) | (0,2) | (2,1) | (−2,0) | (−2,1) | (2,1) | (2,2) | (0,−3) | (2,−3) | (−2,2) | (−2,1) | (2,0) | (0,1) | (2,2) | (−2,−3) | (2,0) |
| count | 5016 | 29 | 15 | 6 | 1 | 42 | 30 | 33 | 13 | 20 | 17 | 1 | 10 | 7 | 10 | 3 | 2 | 2 | 2 | 1 | 1 | 1 |

All χ = 1 rows with b₁ > 0 (so b₂ > 0) are (0, 0). Some checks of the formula:
* Ver7, t₁ = 2: 2⁻² = 2 in F₇, observed 2. The Legendre fit predicts (2/7)·1 = 1, which is wrong.
* Ver7, t₁ = 3: 3⁻² = 4 = −3, observed −3.
* Fib5, t₁ = 2: 2·2⁻² = 2·4 = 3 = −2 in F₅, observed −2.

For p = 5, t⁻² ≡ t² ≡ (t/5) for 5 ∤ t (Euler's criterion), which is why Round 26 saw a Legendre symbol. For p = 7 the Legendre fit fails on 197 polyhedra.

* **Ver11 and Ver13** (`experiments/round27_nullsector_verp.py p --maxdisks 8 --fqw 3`). On the 610 polyhedra with ≤ 8 vertices of the enumerated, King, lens and FQW ≤ 3 sets plus the named ones, the BQ law holds with c = 1, with 0 mismatches on the 520 with χ ≥ 1.
* **Contractible and acyclic polyhedra.** All 5016 acyclic χ = 1 polyhedra, 5005 of them with ≥ 2 vertices, give (2, 1) = (c_Fib5, c_Ver7). This includes Y7 (both encodings), Y3, Y5, Y9, Bing's house, the abalone, King's 19 small acyclic polyhedra, the FQW surface 5.1.1 and the Poincaré spine 5.28.136, whose π₁ is perfect of order 120. For Ver11 and Ver13, all 328 acyclic polyhedra of their test set give 1, including Y7, Y9 and the Poincaré spine.
* **χ ≤ 0.** The values are not functions of homology together with the counts of homomorphisms to Z/2, Z/3, S₃, A₄. For example, on χ = 0, H₁ = Z with counts (2, 3, 6, 12) there are 8 different value pairs. This is consistent with BQ §3.14.
* **Conjecture V is false.** The tempting statement "Z₀(P) = 0 whenever H₂(P;F_p) ≠ 0" fails at χ ≤ 0 for both points. Examples: enum2_265 (χ = 0, H₁ = Z², b₂ = 1) has Z = −2 for both; rand3_4361 (χ = 0, H₁ = Z ⊕ Z/7) has Z_Ver7 = 3. At χ ≥ 1 the BQ law says exactly "Z ≠ 0 iff H₂(P;F_p) = 0".

### 2.2 The group-type points

`nice -n 10 python3 -B experiments/round27_nullsector_groupeval.py eval --rand 60000 60000 --out results/round27_nullsector_groupeval.txt` takes 22 s on 1046 polyhedra: the test set with FQW complexity ≤ 3, plus random duals. It computes |Hom(π₁P, S₃)| by backtracking over a presentation and dim H₂(P;F₂) by linear algebra.

* **RepS3_3.** Z is a function of (χ, |Hom(π₁,S₃)|): 39 classes, none with two values. The data fit Z ≡ |Hom(π₁,S₃)|/(2·3^{1−χ}) mod 3 in every class, e.g. at χ = 1: 1 ↦ −1, 3 ↦ 0, 4 ↦ −1, 10 ↦ −1. Equivalently, it is the reduction of the characteristic-0 formula of §3.1.
* **Z/2 points.** Z2_1 = Z2_5 = 1 iff H₂(P;F₂) = 0, for every χ in the sample. Z2_2 ≡ 0 on the sample. Z2_3 = Z2_4 = 1 iff H₂(P;F₂) ≠ 0.
* Every acyclic χ = 1 polyhedron gives the B³ values: (−1; 1, 0, 0, 0, 1).

## 3. Lifting

### 3.1 The group-type points are specialisations of type-(i) solutions [proved]

**Proposition 3.1.** Let x be one of the null-sector points RepS3_3 (any of its variants) or Z2_1, …, Z2_5. Then x is the specialisation of a solution φ of the local equations over an integral domain A of characteristic 0 whose generic fibre has B(τ) ≠ 0 for every supported triad. Consequently (Round-26 Theorem 3.2), Z_x(P) = Z_x(P′) whenever π₁(P) ≅ π₁(P′) and χ(P) = χ(P′). In particular Z_x takes the same value on Y7, on Bing's house and on every special spine of B³.

*Proof.*
* **RepS3_3.** Let A = Z[½, √2], so K = Q(√2). Let φ be given by
  * t = (1, −1, 1) and w = (2, 2, 4);
  * V000000 = V000111 = V011110 = ½, V122222 = −¼;
  * V122221 = V022222 = V022221 = V022220 = ¼;
  * V011222 = V000222 = √2/4, V222222 = 0, and V = 0 off the Rep(S₃) fusion rules.

  Then:
  1. *φ is a solution over K.* It satisfies all 1950 + 144 + 144 + 243 automatic equations, all 19683 + 3·729 template equations and all 1950 + 144 + 243 King relations, exactly in Q(√2).
  2. *Type (i).* B(τ) = 12 ≠ 0 on each of the five supported triads.
  3. *Reduction.* 3 is inert in Q(√2), since 2 is a non-residue mod 3, so A → Z[√2]/(3) = F₉ with √2 ↦ a square root of −1. Under this map (w = (2,2,4) ↦ (2,2,1) = (−1,−1,1)) φ reduces to RepS3_3 with w₂ = 1. The two choices √2 ↦ ±i give the two Galois variants. The gauge variant (prime 16) is an edge-gauge transform, and RepS3_3 at another w₂ is a rescaling (V, w) ↦ (λV, w/λ), which multiplies Z by λ^{−χ}. All of these are again specialisations of A-valued solutions (apply the gauge or rescaling over A[1/λ]).
* **Z2_k.** The same 0/1-valued vertex weights, with t = (1,1) and w = (1,1), define integer points φ_k. Each φ_k satisfies all equations exactly over Q and has B = 2 (or 1) ≠ 0 on every supported triad. Reducing mod 2 gives Z2_k. Take A = Z.
* All of these checks are `python3 -B experiments/round27_nullsector_lift.py` ("ALL LIFT CHECKS PASSED"). The lifts were found as minimal primes of the RepS3-ansatz T+U ideal at w = (2,2,4) (prime 5 of 10) and of the two-label T+U ideal at w = (1,1) over Q (Singular `minAssGTZ`). Their correctness, however, rests only on the exact checks listed.
* Theorem 3.2 applies verbatim: Z_φ(P) ∈ A; over K, Theorem 1(3) gives Z_{φ_K}(P) = Z_{φ_K}(P′); and A ↪ K.  ∎

**Characteristic-0 values [computed].**
* On 368 polyhedra (≤ 7 disks), the lift satisfies Z_φ(P) = |Hom(π₁P, S₃)|·6^{χ−1}·2^{χ}, i.e. the Rep(S₃) Dijkgraaf–Witten count |Hom(π₁,S₃)|·|S₃|^{χ−1} after the rescaling λ = 2.
* Reducing mod 3 gives §2.2's formula. As a by-product, |Hom(π₁P, S₃)|·6^{χ−1}·2^{χ} ∈ Z_(3) for all special P; at χ ≤ 0 this is the divisibility 3^{1−χ} | |Hom(π₁P, S₃)|. This follows from Proposition 3.1 only once the formula is proved for all P, which we have not done.
* The same argument covers every null-sector point that is the reduction of an integral Vec_G^ω-type point: integral 0/1 or root-of-unity data with w = 1 have B = |G| ≠ 0 in characteristic 0 and B ≡ 0 mod p | |G|.

### 3.2 Fibonacci mod 5 is not the reduction of a solution [proved; computer-assisted]

**Proposition 3.2.** No solution of the two-label T + U equations over an integral domain of characteristic 0 specialises to Fib5, in any of its variants (w₁ ∈ F₅*, ±s).

*Proof.*
1. Let A be a domain of characteristic 0 and φ an A-valued solution specialising to x = Fib5 under ψ: A → F₂₅. The kernel of the evaluation Z[vars] → A ⊂ K, where K = Frac(A), is a prime 𝔮 with 𝔮 ∩ Z = 0. So 𝔮 ⊗ Q is a prime of Q[vars] containing the T+U ideal I.
2. It therefore contains a minimal prime P of I. The point x is a zero of every element of 𝔮 (reduced through ψ), hence of every element of P ∩ Z[vars], which includes every primitive integer multiple of every element of P.
3. `python3 -B experiments/round27_nullsector_nolift.py primes_Q.txt` reads the 29 minimal primes of I over Q, with weights and t as variables (Singular `minAssGTZ` on `round26_nogo_btype.py 2 none`, script `primes.sing` of §7; the prime list is `results/round27_nullsector_primes_L2_Q.txt`).
4. For every prime and every variant of x, the script finds a primitive integer element of the reduced basis that does not vanish at x in F₂₅. This contradicts step 2.  ∎

*Control.* The same test does not exclude the five F₂ points: Z2_1 survives on primes {2, 3, 10, 11}, Z2_2 on {12, 13, 15, 16}, Z2_3 on {14, 17}, Z2_4 on {18, 19}, Z2_5 on {6, 7, 20, 21}. This matches Proposition 3.1.

*Remark.* All 29 primes are of group type or degenerate: Z/2-type families with all V = ±V111111, two copies of the trivial theory, the trivial theory on one label, and V = 0. None is a Fibonacci prime: the Fibonacci 6j-symbols do **not** solve U in characteristic 0 (§3.3).

**Proposition 3.2′ (Fib5 and Ver₇⁺ do not lift; witness V011111).** Let x be Fib5 (any variant) or Ver₇⁺ (any of the five variants of §1). No solution of King's relations (BE, N, L̃, t² = 1) over an integral domain of characteristic 0 specialises to x. In particular no solution of the full local equations does.

*Proof.*
1. **Reduction to one chart.** Let φ be a solution over a domain D of characteristic 0, and ψ: D → F_{p²} a homomorphism with ψ(φ) = x.
   * t² = 1 in a domain gives t(φ) = ±1, and p is odd, so t(φ) = t(x). This is (+,−) for Fib5 and (+,−,+) for Ver₇⁺.
   * ψ(w(0)) = w(0)(x) ≠ 0, so ψ extends to D[1/w(0)].
   * King's relations are homogeneous for the grading of Lemma H (deg t = 0), so the rescaling (V, w) ↦ (λV, w/λ) with λ = w(0) maps φ to a solution with w(0) = 1. It specialises to x rescaled by w(0)(x). We normalise x to w(0) = 1 (w₁ = 3 for Fib5, w₂ = 5 for Ver₇⁺); then the rescaled φ specialises to x itself.
   * Hence φ is a point of the chart C = {t fixed, w(0) = 1} of King's ideal over Frac(D) ⊇ Q. Every g ∈ I_C ∩ Z[vars] satisfies g(φ) = 0, and therefore g(x) = ψ(g(φ)) = 0.
2. **The witness.** V011111 ∈ I_C over Q in both charts (computations below). It is an integer polynomial, so V011111(x) = 0 by step 1. But V011111(x) = 2 for Fib5 (w₁ = 3) and V011111(x) = 2A = 5 for Ver₇⁺ (w₂ = 5). Both are non-zero.  ∎

*Computations [computed; reproduction in §7].*
* **Two labels (Fib5).** `round26_nilpotent_gen.py triv2 +- … --char 0 --wvals 1,x` gives 121 generators in 12 variables. The reduced basis over Q has 16 elements, all monic with integer coefficients. Eight are single variables: exactly the eight vertex classes that contain a triad of t-product −1, among them V011111 and V111111. The other eight are binomials describing the Z/2-graded solutions, e.g. V000111² = V011110.
  * Singular's `lift` gives explicit cofactors for V011111 and V111111. `experiments/round27_nullsector_liftcert.py` multiplies them out with Fractions and verifies both identities, without using any Gröbner basis. The common denominators are 30 and 10. They necessarily contain 5, since Fib5 is an F₂₅-point of the generators with V011111 ≠ 0.
  * `experiments/round27_nullsector_ver7lift.py` checks the variable matching, then evaluates the basis at Fib5: 6 of 16 elements do not vanish, the shortest being V111111.
* **Three labels (Ver₇⁺).** `round26_nilpotent_gen.py triv3 +-+ … --char 0 --wvals 1,x,x` gives 2337 generators in 68 variables. Singular `slimgb` over Q finishes in 35 s with 503 elements, Krull dimension 2. Every element has a leading coefficient prime to 3 and to 7, so the monic basis is 3- and 7-integral. 75 of the 503 elements do not vanish at Ver₇⁺, in each of its five variants; the shortest is the single variable V011111 (= W36 = |0 1 1; 1 1 1|).
  * *Mapping checks.* All 2337 generators vanish at the five Ver₇⁺ variants and at three RepS3_3 variants. Negating one non-zero vertex value of Ver₇⁺ makes 6 generators fail.
  * *Control.* RepS3_3 also lies in this chart (t = (+,−,+), normalised by w₂ = 2 so that w(0) = 1), and it does lift (Proposition 3.1). All 503 basis elements vanish at its three variants over F₉. Since the basis is 3-integral, the argument of Lemma F (§4.7) shows conversely that RepS3_3 lies in V(J mod 3), consistent with Proposition 3.1.
  * *Second implementation.* `--second` generates the chart with the independent implementation `round25_kingtv_second.py`. It gives 2337 generators and a reduced basis byte-identical to the first (`cmp`), and all the checks above repeat. The bases are stored as `certificates/round27_nullsector_gb_triv3_pmp_Q.txt` and `certificates/round27_nullsector_gb_triv2_pm_Q.txt`, the certificates as `certificates/round27_nullsector_cert_triv2_V011111.txt` and `…_V111111.txt`. Output: `results/round27_nullsector_ver7lift.txt`.
  * *Engine cross-check.* Singular's Buchberger `std`, instead of `slimgb`, did not finish on this chart within 10 minutes. So the second check rests on the independent generator implementation, which gives the byte-identical basis.
  * *Structure* (`experiments/round27_nullsector_parity.py`).
    * The 503-element basis contains 29 single variables. Each is a vertex class with a triad (a,b,c) such that t(a)t(b)t(c) = −1, for t = (+,−,+).
    * They include all 10 classes containing the self-odd triad (1,1,1).
    * The converse fails. Of the 48 classes with an odd triad, 19 are not in the ideal, and no power ≤ 8 of W or of W·w(1)w(2) reduces to 0 modulo the basis. All 19 involve only the odd triads (0,0,1), (0,1,2) and (1,2,2).
    * For three of them, V000001, V011120 and V122221 (one for each of these triads), Rabinowitsch tests (`experiments/round27_nullsector_rabin.sing`) show that W·w(1)w(2) is not in the radical: 1 ∉ I + (1 − y·W·w(1)w(2)). So there are characteristic-0 solutions over Q̄, with non-zero weights, on which these odd vertices are non-zero. The constraint "V = 0 on every triad of t-product −1" is therefore false in characteristic 0; only the self-odd version survives in these charts.
    * Ver₇⁺ is non-zero on six forced classes: V011111, V111111, V111112, V111122, V111222 and V112212. The first five contain (1,1,1); V112212 contains the odd triad (1,2,2).
    * In the two-label chart t = (+,−), the forced zeros are exactly the eight odd classes, which include the four containing (1,1,1).

    So in characteristic 0 these charts forbid the self-odd triad (1,1,1) when t(1) = −1. The Verlinde points violate this constraint.
* Proposition 3.2′ re-proves Proposition 3.2 for King's relations by a different method (one Gröbner basis and a verified certificate instead of 29 minimal primes). It extends the result to Ver₇⁺, which answers the liftability question for Ver₇⁺ raised in the first draft of this report.

### 3.3 The Verlinde points are reductions of SO(3) Turaev–Viro data that violate N [computed]

**Proposition 3.3 (Fibonacci, exact).** Let K = Q(u) with u⁴ = u² + 1, so u = √φ and φ = u² is the golden ratio. The *Fibonacci point* Fib0 over K is
* w = (1, φ), t = (1, −1);
* V000000 = 1, V111111 = −φ⁻² = u² − 2, V011110 = V011111 = φ⁻¹ = u² − 1;
* V000111 = φ^{−1/2} = u³ − u, and all other V = 0.

These are the symmetric Racah–Wigner 6j-symbols of the Fibonacci category, read in the convention of §0. Then (`python3 -B experiments/round27_nullsector_fibred.py --maxdisks 8`, 3 min, `results/round27_nullsector_fibred.txt`):
1. Fib0 satisfies all 74 T-, 19 T1- and 28 L̃-equations exactly. It violates 3 of the 19 U-equations, and every defect has √5-adic valuation exactly 1 (√5 = 2φ − 1).
   * Second derivation (`--second`, `results/round27_nullsector_fibred_second.txt`): all 512 T-, 64 T1- and 64 L̃-template equations of Round 25 hold, and 4 of the 64 U-templates fail.
   * Random T/T1/L̃ move sequences from Y7, Bing's house and the abalone (12 moved polyhedra) leave Z_Fib0 unchanged, while 12 of 18 U-moves tried change it.
2. B = 2 + φ = φ·√5 on each supported triad. This is dim(Fib), as it must be.
3. The coordinates lie in Z[u]. Since u⁴ − u² − 1 ≡ (u² − 3)² mod 5, the prime 5 ramifies, and Z[u] → Z[u]/(5, u² − 3) = F₂₅ maps u ↦ r with r² = 3. Under this map Fib0 reduces **exactly** to `fib5_point(w₁ = 3, ±s)`, with both signs, and B ↦ 0.
4. With t = (1, 1) instead, 3 U-equations fail with defects of valuation 0. So the twist sign t(τ) = −1 is forced.
5. Z_Fib5(P) = Z_Fib0(P) mod (5, u² − 3) holds on all 116 439 polyhedra tested (≤ 8 vertices: enumerated, named, King, lens, FQW ≤ 5). This is automatic, since Z is a polynomial in the point with integer coefficients, and the check confirms the bookkeeping.
6. On the 116 421 acyclic χ = 1 polyhedra, Z_Fib0 takes **169 different values**:
   * 1 on 79 295 polyhedra, including the abalone and Bing's house;
   * 4φ − 6 = 2φ⁻³ on Y7 (both encodings);
   * φ − 2 = −φ⁻² on Y3 and Y5.

   Every value is ≡ 1 mod √5.

*Reading.* Z_Fib0 satisfies the T-, T1- and L̃-equations, so it is invariant under those moves. It violates U = King's N, so it is **not** a 3-deformation invariant, and its separation of Y7 from the B³ spines says nothing about AC.

(The computation does show, under the standard equations ⇒ invariance argument of Rounds 25–26, that Y7 cannot be joined to Bing's house by T, T1 and L̃ moves alone. Any 3-deformation would need N-moves.)

Modulo the uniformiser, the N-defect vanishes and with it the separation. This is the state-sum shadow of BQ's Theorem 1.1. Ẑ(W) depends on the 4-thickening W, but its reduction mod p does not, because crossings and twists of the undotted components become trivial (BQ 2.7). Here the data that depend on more than the 2-complex sit exactly in the N-defect, and the N-defect is divisible by √5.

**SO(3)₅ and Ver₇⁺ [computed: floating point plus exact identification].** `python3 -B experiments/round27_nullsector_so3.py` (2 s, `results/round27_nullsector_so3.txt`) builds the SO(3)_k Turaev–Viro point for k = 3 and k = 5:
* q = e^{iπ/(k+2)}, labels the integer spins 0..(k−1)/2;
* w_j = [2j+1]_q and t_j = (−1)^j;
* V = (−1)^{Σj}·{6j}_q, the Kirillov–Reshetikhin Racah–Wigner formula, with the identification (j₁,…,j₆) = (c01, c02, c03; c23, c13, c12). The sign (−1)^{Σj} makes Biedenharn–Elliott and orthogonality sign-free for integer spins.

Results:
* **k = 5.** All 1950 T-, 144 T1- and 243 L̃-equations hold to |residual| ≤ 6·10⁻¹⁶. 19 of the 144 U-equations fail, with maximal defect 1.22.
* **k = 3.** The pattern is the same: 3 of the 19 U-equations fail. This is a consistency check of the code against the exact Proposition 3.3.
* **Exact identification.** w and every V² lie in (1/64)·Z[c], c = 2cos(2π/(k+2)). They are identified from the (k+1)/2 real Galois conjugates q ↦ q^m (m odd), with rounding residual < 10⁻⁶. Under c ↦ 2, at the prime above k + 2 where q² ≡ 1, they reduce **exactly** to the w and V² of `ver7_point` (k = 5, all 66 classes) and of `fib5_point` (k = 3).

### 3.4 The Verlinde family Ver_p⁺ for all p from classical 6j-symbols [computed]

At the prime 𝔭 above p in Z[ζ_{2p}], q = e^{iπ/p} ≡ −1, so q² ≡ 1 and [n]_q ≡ (−1)^{n−1}n. Up to signs, the reduction of the SO(3)_{p−2} data of §3.3 is therefore given by the **classical** SU(2) 6j-symbols mod p. We do not track the signs through the Racah sum. Instead the resulting point is checked directly: equations, and V² and state sums against Round 26's points. This yields an explicit point for every prime p ≥ 5:
* labels j = 0, …, (p−3)/2, so m = (p−1)/2 labels;
* w_j = 2j + 1 and t_j = (−1)^j;
* V(col) = (−1)^{j₁+…+j₆}·{j₁ j₂ j₃; j₄ j₅ j₆}_classical mod p, with (j₁,…,j₆) = (c01, c02, c03; c23, c13, c12) and admissibility j₁ + j₂ + j₃ ≤ p − 2;
* Δ(a,b,c) = ((a+b−c)!(a−b+c)!(−a+b+c)!/(a+b+c+1)!)^{1/2} ∈ F_{p²}, with one root fixed per triad.

All factorials in denominators have argument ≤ p − 2, so they are units; the code asserts this. Then `python3 -B experiments/round27_nullsector_verp.py p` (`results/round27_nullsector_verp.txt`) gives:

| p | labels | non-zero V-classes | template equations (U, T1, L̃; T) | B on support | Σ w² | agrees with | BQ law (χ ≥ 1) | acyclic values |
|---|---|---|---|---|---|---|---|---|
| 5 | 2 | 5 | 3·64; 512: all hold | 0 (3 triads) | 0 | Fib5: V², w, Z on 610 | 0 / 520 | all 1 |
| 7 | 3 | 17 | 3·729; 19 683: all hold | 0 (6) | 0 | Ver7: V², w, Z on 610 | 0 / 520 | all 1 |
| 11 | 5 | 119 | 3·15 625; 1 953 125: all hold | 0 (18) | 0 | (new) | 0 / 520 | all 1 (328) |
| 13 | 6 | 268 | 3·46 656; 10 077 696: all hold | 0 (27) | 0 | (new) | 0 / 520 | all 1 (328) |

* Random move sequences (`--second`) give no violation for p = 11 (9 moved polyhedra from Y7, Bing's house and the abalone), and Z(bubbled P) = 0. For p = 13 this run was stopped after 10 minutes under the compute rules, so only the template equations are claimed.
* That Σ_{n odd ≤ p−2} n² ≡ 0 mod p for p ≥ 5 is elementary: the sum is (p−2)(p−1)p/6.
* **Consequences.** The Verlinde null sectors have a uniform, explicit construction (verified for p ≤ 13, expected for all p ≥ 5). For p = 5 and 7 it identifies Round 26's points, up to gauge, as the classical 6j-symbols mod p. These should be the 6j-symbols of the semisimplification Ver_p⁺ of Rep SL₂ in characteristic p ([external] Gelfand–Kazhdan; Etingof–Ostrik); that is standard, but we did not re-derive it. The values of all four on Y7, Y9 and the Poincaré spine equal the B³ value.

### 3.5 First-order structure [computed]

`python3 -B experiments/round27_nullsector_tangent.py` (`results/round27_nullsector_tangent.txt`) computes the Zariski tangent space of the scheme cut out by the automatic equations together with t_a² − 1, by the rank of the Jacobian over the point's field.

| point | equations | variables | rank | dim T |
|---|---|---|---|---|
| Fib5 | 142 | 15 | 14 | 1 |
| Ver7 | 2484 | 72 | 71 | 1 |
| RepS3_3 | 2484 | 72 | 71 | 1 |
| Z2_1, Z2_2, Z2_5 (char 2, t free) | 142 | 15 | 12 | 3 |
| Z2_3, Z2_4 | 142 | 15 | 13 | 2 |

* In every case the scaling vector (V, w) ↦ (λV, w/λ) is tangent.
* For Fib5, Ver7 and RepS3_3, dim T = 1 is the dimension of the scaling orbit. So the scheme is smooth of dimension 1 at these points. In the chart w(0) = 1 they are **reduced isolated points**, and no nilpotent thickening of them exists. Nilpotent-valued solutions (Round 26's concern) cannot hide there.
* For the F₂ points we evaluated the first-order variation of Z(X) − Z(abalone) along each tangent vector, with dual numbers. It vanishes for all 28 acyclic named polyhedra: Bing's house, Y7 (three entries, two encodings), Y3, Y5, Y9, King's 19 small acyclic polyhedra, the FQW surface 5.1.1 and the Poincaré spine 5.28.136.

## 4. Theory: what a null-sector solution can see

### 4.1 Null sector = dimension zero

For tetrahedrally normalised 6j-symbols of a spherical fusion category 𝒞 with w = quantum dimensions, orthogonality gives B(τ) = dim 𝒞 on every admissible triad (Round 26 §3.3; Proposition 3.3(2) and §3.4 are instances). In characteristic 0, dim 𝒞 ≠ 0 ([external] Etingof–Nikshych–Ostrik, Ann. Math. 162 (2005), Thm 2.3). So null sectors of fusion type occur only in characteristic p, for categories of global dimension 0. Every null-sector point known has Σ_a w(a)² = 0. There are two kinds:
* Vec_G or Rep(G)-type with p | |G|: Z/2 in characteristic 2, S₃ in characteristic 3;
* the Verlinde categories Ver_p⁺ (p = 5, 7, 11, 13 verified).

### 4.2 Bobtcheva–Quinn: statement, hypotheses, mechanism [external, with our reading]

Source: I. Bobtcheva, F. Quinn, *The reduction of quantum invariants of 4-thickenings*, Fund. Math. 188 (2005) 21–43, [arXiv:math/0012212](https://arxiv.org/abs/math/0012212). Section numbers refer to the arXiv version.

* **Setting (2.4–2.5).** R = Z_(p)[v]/(1 + v + … + v^{p−1}), with v a primitive p-th root of unity. A is a semisimple tortile category over R with ranks r_a, X² = Σ r_a² and C± = Σ r_a² θ_a^{±1}. It is *nondegenerate* if:
  * (a) X² is not a zero divisor;
  * (b) C± are not zero divisors;
  * (c) every non-trivial simple object is detected by some tangle;
  * (d) θ_a = v^{t(a)} on each simple object.

  Lie-type categories (quantum groups at v, Gelfand–Kazhdan subquotients, p above the dual Coxeter number) satisfy (a)–(d).
* **Prop 2.8.** φ_p(A), the mod-p reduction, is finite semisimple and *symmetric*, because (d) forces the twists to 1 mod p.
* **Theorem 1.1.**
  * For a 4-thickening W of a 2-complex, Ẑ(W) = X^{−2n}·Z(L) lies in R. Here L is the Kirby link of W with n dotted components, all components are labelled by Σ r_a a, and the dots are forgotten.
  * Ẑ(W) is invariant under 2-deformations of thickenings.
  * Its mod-p reduction is Quinn's Q-invariant of the spine. It is independent of the thickening, because crossings among undotted components and twists become trivial mod p (2.7).
* **Corollary 1.2 (proof §3.13).**
  * Huck's standard thickening W_P of a presentation P = ⟨x₁..x_n | R₁..R_m⟩ embeds in S⁴ with complement (W_P)*, whose spine is P* = ⟨r₁..r_m | X_k = Π_l r_l^{f_{kl}}⟩, where f_{kl} is the exponent sum of x_k in R_l.
  * W_P and (W_P)* have the same underlying link, so X^{2n}Ẑ(W_P) = X^{2m}Ẑ(W_P*).
  * For χ ≥ 1 (m ≥ n): Z_Q(P) = φ_p(X^{2(m−n)})·Z_Q(P*), and P* depends only on the cellular chain complex, hence only on homology.
  * For Gelfand–Kazhdan categories φ_p(X²) = 0. The Q-invariant is multiplicative under one-point unions, with Z_Q(S¹) = 1 and Z_Q(S²) = 0. So it vanishes when b₂ > 0, and otherwise depends only on Tors H₁.
* **Prop 1.3 (§4).** For χ ≥ 1, the class-0 SL(2) Q-invariant is 0 if b₂ > 0 or p | t₁, and t₁⁻² ∈ Z/p otherwise. Class-0 SL(2) is the even part of the Gelfand–Kazhdan category, i.e. Ver_p⁺.
* **§3.14.** For χ ≤ 0 homology does not suffice: ⟨x,y | [x,y]⟩ has invariant |S|, while ⟨x,y | ∅⟩ has 0.

*Two essential ingredients.*
1. **Dot-blindness.** Z(L) does not distinguish 1-handles from 2-handles. For a symmetric category, the Ω-coloured link evaluation (chain mail) has this property automatically. In characteristic p, however, Z(L) = X^{2n}·Ẑ(W) ≡ 0 for n ≥ 1, so the link evaluation carries no information there. The invariant is the *divided* quantity Ẑ(W), and dividing by X^{2n} needs the lift to R, where X² is a non-zero-divisor.
2. **The lift itself.** For the Verlinde points the lift is the quantum-group category at v. §3.3 shows concretely that its 6j-symbols satisfy T, T1 and L̃ but not U (Fib0: 3 of 19 U-equations; SO(3)₅: 19 of 144). So it is not a lift *as a solution of our local equations*, consistent with Proposition 3.2. A purely local proof would need a substitute for both ingredients.

### 4.3 A conditional theorem [proved, given the external theorem]

**Proposition 4.3.** Let Z be a k-valued solution of the local equations, with k of characteristic p. Suppose there are a unit u ∈ k and a Lie-type tortile category A over R satisfying BQ 2.5(a)–(d) such that Z(P) = u^{χ(P)}·Z_Q^A(P) for every special polyhedron P with ≥ 2 true vertices and χ(P) ≥ 1. Then Z is homology-determined on χ ≥ 1. In particular it takes the same value on all contractible special polyhedra with ≥ 2 true vertices.

*Proof.* BQ Corollary 1.2. ∎

**Status of the hypothesis for Ver_p⁺ [computed, not proved].** On every polyhedron tested (5434 for p = 5 and 7, 520 for p = 11 and 13), Z = c·Z_Q^{SL(2), class 0} with u = c (§2.1). A proof needs:
* (i) the identification of our points with the mod-p reductions of the SO(3) quantum 6j-symbols at v. This is now done: §3.3 for p = 5 exactly, for p = 7 up to the signs of V, and §3.4 for the classical-6j description;
* (ii) the chain-mail identity relating the Turaev–Viro-type state sum on P, with the twist data of §0, to BQ's normalised Ẑ of a 4-thickening of P ([external] Roberts, Topology 34 (1995) 771–787, in the 3-manifold setting).

### 4.4 The general question: what remains open

*Claim to be decided:* every null-sector solution over a field of characteristic p is, on χ = 1 special polyhedra, a function of homology and homomorphism counts.

Neither a proof nor a counterexample was found. The proof outline that the evidence suggests has three gaps:
* **(G1) Reconstruction.** Every solution of (T, U, T1, L̃) with B ≡ 0 on its support comes from a spherical fusion category with symmetric-type 6j-symbols (multiplicity-free, self-dual labels). This is not known. Round 26 found characteristic-0 families that are not visibly of fusion type (e.g. B = w₀ + w₁ on all triads).
  * Vec_G-type solutions for non-abelian G satisfy U although Vec_G admits no braiding. So U is not literally "C is symmetric"; at most it says something Morita-invariant, like "C is Morita equivalent to a symmetric category".
  * §3.3 adds evidence for the symmetric reading. The modular categories Fibonacci and SO(3)₅ fail U, and their reductions, which are symmetric (BQ Prop 2.8), satisfy it.
* **(G2) Classification.** Symmetric fusion categories in characteristic p ≥ 5 admit a fibre functor to Ver_p ([external] V. Ostrik, *On symmetric fusion categories in positive characteristic*, Selecta Math. 26 (2020), [arXiv:1503.01492](https://arxiv.org/abs/1503.01492)). So they are representation categories of finite group schemes in Ver_p. Dimension zero forces a Verlinde factor or p | |G|.
* **(G3) Homological property for each class.**
  * Group-scheme types: Proposition 3.1 proves this for every reduction of an integral type-(i) point.
  * Ver_p⁺: BQ via Proposition 4.3, with hypothesis (ii) still to be verified.
  * Products: multiplicativity Z_{𝒞⊠𝒟} = Z_𝒞·Z_𝒟 holds for state sums of Deligne products, since colourings are pairs.

*What the computations add.*
* For |L| ≤ 3 the move ideals over F_p decide the AC-relevant question without (G1)–(G3), in the charts computed (§5).
* §3.5 shows that the known points do not sit on non-reduced structure.
* §3.3 shows that the U-equation is the only place where Verlinde data differ from characteristic-0 TV data.
* Proposition 3.2′ locates the difference inside the solution scheme. In characteristic 0, in the charts computed, King's relations force V = 0 on every vertex containing a triad (a,a,a) with t(a) = −1, and the Verlinde points violate this. A proof of this constraint for all label sets would be a first structural step towards (G1).

### 4.5 Lemma H in characteristic 2 [proved]

Round 26's Lemma H was stated for char k ≠ 2, inside a CRT component (t := ε substituted). In characteristic 2, t² − 1 = (t − 1)², so Proposition A (the CRT over t-signs) is unavailable. We keep t as variables.

**Lemma H₂.** Let k be any field, A = k[W, w, t]/I_F with King's full ideal I_F (BE, N, L̃, t² − 1), and 𝔫 = (W)A. Then:
1. every prime of A containing all w_x is 𝔪 = (W, w, t − 1)A when char k = 2, and one of the (W, w, t − ε)A otherwise;
2. A → Π_x A[w_x⁻¹] is injective;
3. A[w_x⁻¹] ≅ (A/(w_x − 1))[u^{±1}].

Hence a homogeneous f lies in I_F iff f ∈ I_F + (w_x − 1) for every weight orbit x.

*Proof.* We follow Round 26 Lemma H.
* (N) still gives W_c ∈ (w)·𝔫² + I_F, so 𝔫 ⊆ (w)𝔫.
* A prime containing all w_x therefore contains 𝔫, hence also t − 1 in characteristic 2 (from (t − 1)² ∈ I_F). It equals 𝔪.
* By Nakayama 𝔫_𝔪 = 0, so A_𝔪 = (k[w,t]/(t² − 1))_𝔪. This ring is free over k[w]_(w) with basis 1, t. So each w_x is a non-zero-divisor in A_𝔪. This is all that step (2) of Round 26's proof uses; Round 26's Lean lemma `eq_zero_of_pow_mul_eq_zero` (`lean/ACResearch/Round26/NilpotentWeights.lean`) is stated with exactly this hypothesis.
* Step (3) is the graded dehomogenisation with deg t = 0, and t² − 1 is homogeneous of degree 0.  ∎

By the colour symmetry, one chart w(0) = 1 suffices for triv3 in characteristic 2 (no sign pattern breaks the symmetry). For inv3, the two charts w(±1) = 1 and w(0) = 1 suffice.

### 4.6 The reduction mechanism [proved, elementary] and Conjecture 4.7

**Proposition 4.6.** Let O be a discrete valuation ring with maximal ideal 𝔪 and residue field k. Let x̃ ∈ O^N satisfy the T-, T1- and L̃-equations, and the U-equations modulo 𝔪. Then:
* x = x̃ mod 𝔪 is a solution of all local equations;
* Z_x(P) = Z_x̃(P) mod 𝔪 for every special polyhedron P;
* Z_x̃ is invariant under T, T1 and L̃, and for a U-move P → P′, Z_x̃(P′) − Z_x̃(P) ∈ 𝔪.

*Proof.* The equations and Z are polynomials with integer coefficients in the coordinates. ∎

The content is the computation: Fib5 and Ver₇⁺ arise exactly this way, with x̃ the SO(3)_{p−2} Turaev–Viro point (§3.3). By §3.4 this presumably holds for Ver_p⁺ for every p, although the check that the q-data satisfy T, T1 and L̃ was done for k = 3 and 5 only. The general principle behind the computed BQ law is then the following conjecture.

**Conjecture 4.7.** For p ≥ 5 and every special polyhedron P with ≥ 2 true vertices, Z_{SO(3)_{p−2}}(P) = u^{χ}·Ẑ(W_P) for a unit u, where W_P is a 4-thickening of P determined by the twisting data of P and Ẑ is BQ's normalised invariant for the class-0 SL(2) category at v.

If this holds, BQ Theorem 1.1 and Corollary 1.2 imply that Z_{Ver_p⁺} is homology-determined on χ ≥ 1 (Proposition 4.3), with exactly the observed law.

*Consistency checks [computed].*
* Z_x̃ is invariant under T, T1 and L̃. BQ's Ẑ is a 2-deformation invariant of thickenings.
* The U-defect of x̃ vanishes mod 𝔪. BQ's reduction is independent of the thickening.
* Z_x̃ takes many values on contractible polyhedra (169 for Fibonacci). Ẑ(W) of contractible thickenings is not constant either: it sees ∂W, a homology sphere.

### 4.7 Lucky primes: reducedness and absence of characteristic-p solutions [proved]

**Lemma L.** Let F ⊂ Z[x] be finite, I = ⟨F⟩ ⊆ Q[x], and I_p = ⟨F mod p⟩ ⊆ F_p[x]. Let G be the reduced Gröbner basis of I for some monomial order. Suppose:
* every g ∈ G has p-integral coefficients (G is monic, being reduced);
* G mod p ⊆ I_p, and G mod p is a Gröbner basis of I_p.

The second condition holds, for example, when the reduced basis of I_p computed directly equals G mod p. Then if I_p is radical, I is radical.

*Proof.* Suppose f^n ∈ I and f ∉ I. Replace f by its normal form modulo G. It is non-zero, (f mod I)^n = 0 still holds, and no term of f is divisible by a leading monomial of G. Scale f to be primitive in Z_(p)[x].

Division of f^n by the monic, p-integral G stays in Z_(p)[x]. Its remainder is the normal form of f^n ∈ I, which is 0. So f^n = Σ h_g g with h_g ∈ Z_(p)[x], and reducing mod p gives (f mod p)^n ∈ ⟨G mod p⟩ ⊆ I_p. As I_p is radical, f mod p ∈ I_p.

But f mod p ≠ 0, because f is primitive, and it is in normal form modulo the Gröbner basis G mod p of I_p, because the leading monomials are those of G. Hence f mod p ∉ I_p, a contradiction. ∎

**Lemma F (lucky charts carry no characteristic-p solutions).** Keep the notation of Lemma L, and suppose G mod p is the reduced Gröbner basis of I_p. Then every point x of V(I_p) over a field of characteristic p is the specialisation of a point over a domain of characteristic 0 that lies on a minimal prime of I.

Consequently, if every minimal prime of I over Q is of type (i) (B ≠ 0 on its support at the generic point), then by Round-26 Theorem 3.2 every field-valued solution in the chart over F_p is a (π₁, χ)-invariant on **all** special polyhedra, not only on the test set.

*Proof.* Let J = I ∩ Z_(p)[x] and A = Z_(p)[x]/J. A is p-torsion free, hence flat over Z_(p).

Division by the monic, p-integral G shows J = G·Z_(p)[x]. Since G mod p ⊆ I_p, this gives J + (p) ⊆ ⟨F⟩ + (p) ⊆ J + (p). So A/pA = F_p[x]/I_p.

A point x corresponds to a prime 𝔓 of A over (p). Choose a minimal prime 𝔔₀ ⊆ 𝔓 of A. Minimal primes of a flat Z_(p)-algebra lie over (0). Then A/𝔔₀ is a domain of characteristic 0, its fraction field is the generic point of a minimal prime of I, and x factors through A/𝔔₀ → A_𝔓/𝔔₀A_𝔓 → κ(𝔓). ∎

In general, the same argument shows that the points of V(J mod p) are specialisations of characteristic-0 solutions. Conversely, every such specialisation lies in V(J mod p). So in an unlucky chart, the points of V(I_p) outside V(J mod p) are exactly the solutions that are not specialisations from characteristic 0. Fib5 and Ver₇⁺ are such points (Propositions 3.2 and 3.2′). In the chart of Proposition 3.2′ the Q-basis G is 7-integral, so J = G·Z_(7)[x], and V011111 ∈ J. Yet V011111 does not vanish on V(I_7). So G mod 7 is not contained in I_7, and the chart is unlucky at 7 in exactly the sense of Lemma F. The growth of the basis at p = 5 in §5 (651, 247, 20 instead of 519, 112, 16) marks such charts. Equality of sizes, as for (+++) at all five primes, is necessary for luckiness but not sufficient. The Q bases of Round 26 are not stored, so the comparison G mod p = G_p was not made.

*Use.* Round 26's (+++) basis over Q has 2567 elements, and so do the bases over F₃, F₅, F₇, F₁₁ and F₁₃ (§5). If at one of these primes the bases agree, and I_p is shown to be radical, then (+++) is reduced over Q. Over F_p, radicality can be attacked with tools that are unavailable over Q or cheaper there: Frobenius-based radical algorithms, modular `minAssChar`, fibre-wise tests.

## 5. Three-label and two-label move ideals over F_p [computed; partial]

**Method.**
* For p odd: by Proposition A (CRT over t-signs, char ≠ 2), Lemma H and the colour symmetry, a homogeneous f lies in King's full ideal I_F ⊗ F_p iff it reduces to 0 in the six charts (−−−), (+++), (−++), (++−), (+−−), (−+−) at w(0) = 1 (triv3).
  * The sign class {+++} needs one chart and so does {−−−}.
  * {−++, +−+, ++−} needs (−++) and (++−).
  * {+−−, −+−, −−+} needs (+−−) and (−+−).
* For two labels (triv2) the four sign patterns at w(0) = 1 suffice by the colour symmetry 0 ↔ 1. inv2 (one orbit) needs its two sign patterns.
* In characteristic 2, t is kept free (Lemma H₂). One chart w(0) = 1 suffices for triv3; triv2 needs (1, x).
* King's ideal equals the T, U, L̃ move ideal (Round 26 kingcmp) and contains t² − 1.
* Membership of f = TV(X) − TV(B³) in I_F ⊗ F_p means: for every commutative F_p-algebra R and every R-valued solution in the chart, Z_R(X) = Z_R(B³), nilpotents included.
* `python3 -B experiments/round27_nullsector_fpcharts.py <dir> <p> <colourset> [--engine slimgb|std] [--only=...] [--timeout s]` does the following:
  * it generates each chart with `round26_nilpotent_gen.py --char p --wvals ...`, or with `round27_nullsector_gen2.py` (t free) in characteristic 2;
  * it computes a reduced Gröbner basis (Singular `slimgb`, ≤ 2.9 GB);
  * it reduces TV(X) − TV(B³), with B³ = V2_2_thick, for the 41 test polyhedra: Y3, Y5, Y7, Y9, the Poincaré spine, King's acyclic polyhedra, the 16 torsion controls, L(7,2) and L(8,3).
* A variant with msolve's F4 (`experiments/round27_nullsector_f4charts.py`) failed: on (+−−) at p = 7, msolve died at a degree-5 F4 round (705 000 pairs, 200 000 × 525 000 matrix).

**Results, triv3** (`results/round27_nullsector_fpcharts.json`). Entries give the size of the reduced basis. "✓" means: TV(X) − TV(B³) reduces to 0 for all 23 non-control polyhedra (Y3, Y5, Y7, Y9, P120 and 18 of King's small acyclic polyhedra). The controls separated are listed. OOM means Singular exhausted 2.9 GB.

| p | (−−−) | (+++) | (−++) | (++−) | (+−−) | (−+−) |
|---|---|---|---|---|---|---|
| Q (Round 26) | 66 ✓ | 2567 ✓ ctrl₂ | 519 ✓ ctrl₂,₃ | 496 ✓ ctrl₂,₃ | 112 ✓ ctrl₂ | 110 ✓ ctrl₂ |
| 3 | 66 ✓ nothing | 2567 ✓ ctrl₂ | 519 ✓ ctrl₂,₃ | 496 ✓ ctrl₂,₃ | 112 ✓ ctrl₂ | OOM |
| 5 | 66 ✓ nothing | 2567 ✓ ctrl₂ | 651 ✓ ctrl₂,₃,₅,₇ | OOM | 247 ✓ ctrl₂,₃,₅,₇ | OOM |
| 7 | 66 ✓ nothing | 2567 ✓ ctrl₂ | split: 6 leaves ✓ ctrl₂,₃,₅,₇ | OOM (split: no root split) | 112 ✓ ctrl₂ | OOM (split: no root split) |
| 11 | 66 ✓ nothing | 2567 ✓ ctrl₂ | OOM | OOM | 112 ✓ ctrl₂ | OOM |
| 13 | 66 ✓ nothing | 2567 ✓ ctrl₂ | OOM | OOM | 112 ✓ ctrl₂ | OOM |

Each chart took 15–150 s; OOM runs died at 2.9 GB after 80–130 s. At p = 7 one OOM chart, (−+−), was also tried with `std`: it stayed at about 215 MB but did not finish in 12 minutes.

**CRT splitting at p = 7** [computed]. `round26_nilpotent_split.py` (Round 26 Lemma S) uses a squarefree univariate p(x_i) = Π_j p_j ∈ I found by a degree-bounded `slimgb`. Then F_p[x]/I = Π_j F_p[x]/(I + (p_j)) exactly, nilpotents included, and the procedure recurses. `experiments/round27_nullsector_leafcheck.py` reduces every TV(X) − TV(B³) modulo every leaf basis and checks that no node is unresolved. Results:
* **(−++) at p = 7: complete and clean** (`results/round27_nullsector_split_mpp_p7.json`, 560 s).
  * The root splits on W14 ∈ {0, 3, 1}.
  * The branch W14 = 0 is a leaf: 590 elements, dimension 2.
  * The branch W14 = 3 splits on W38 into three unit ideals.
  * The branch W14 = 1 splits on W55 into two zero-dimensional leaves of 71 elements each.
  * No leaf separates a non-control polyhedron. The separated controls (ctrl₂,₃,₅,₇) are those predicted by the BQ law for Ver₇⁺-type points, which appear in this chart after relabelling (3⁻² ≡ 4, 5⁻² ≡ 2, and Z = 0 at 7 | t₁).
  * **Points of the leaves** [computed; `experiments/round27_nullsector_leafpoints.py`, with Singular `vdim` and `radical`].
    * Both zero-dimensional leaves are radical with vdim 8.
    * The leaf W55 = 0 consists exactly of the 8 sign variants (sgn, e₂, e₃) of Ver₇⁺. They are relabelled so that new label n is old label π(n), with π = (0↦1, 1↦2, 2↦0), and rescaled to w(0) = 1, which gives w = (1, 4, 5). All 8 are distinct, satisfy all chart generators and lie in this leaf.
    * The leaf W55 = 2 (W55 = V111111) consists exactly of the same 8 points with V111111 := 2. This is "Ver₇⁺ plus a trivial sector": the triad (1,1,1) now has B = 4 ≠ 0, and all 1950 + 144 + 144 + 243 automatic equations hold. The only non-zero vertex containing that triad is V111111, so the only extra colouring is the constant one. Hence Z = Z′ + w(1)^f·V111111^v = Z′ + 4^χ in F₇, which was checked on 370 polyhedra. Here Z′ = 3^{−χ}·Z_{Ver₇⁺} is the state sum of the relabelled and rescaled Ver₇⁺ (rescaling by λ = 3 multiplies Z by λ^{−χ}).
    * The other relabelling of Ver₇⁺, π = (0 1), lies on the two-dimensional leaf W14 = 0, which was not decomposed.

    So the branch W14 = 1 of this chart consists of Ver₇⁺ and Ver₇⁺ plus a trivial sector, and the branch W14 = 3 is empty. This is a first piece of evidence for (G1) inside a chart that contains characteristic-p solutions.
* **(++−) and (−+−) at p = 7: unresolved.** The full basis fails within 120 s, and the degree-bounded bases at degBound 4 and 3 contain no univariate element with two or more coprime factors. A retry of (++−) at degBound 5 and 2 also found no split (200 s). The same happens for (−+−) at p = 3 (degBound 4 and 3, 146 s), which is the only chart missing at p = 3, and for (++−) and (−+−) at p = 5 (114 s and 110 s). msolve's F4, given (−+−) at p = 3 as the full attempt, stopped without output after about 75 s under the 2.9 GB limit.

Here ctrl₂ means: some separated control has even torsion, i.e. H¹(·;Z/2) ≠ 0 (the Z/2-, Z/4-, Z/6-, Z/8-, (Z/2)²-controls and L(8,3)). ctrl_q for an odd prime q means: some separated control has odd torsion divisible by q (Z/3, Z/5, Z/7, and L(7,2) for q = 7). At p = 5 the extra ctrl₃,₅,₇ separations come from Fib5-type components, as the BQ law predicts: 3⁻² ≡ 7⁻² ≡ 4 ≢ 1 and Z = 0 at 5 | t₁. Over Q (Round 26), and at p = 3, the ctrl₃ separations in the class {−++} come from the Rep(S₃)-type primes.

*Reading.*
* **Complete:** for p ∈ {3, 5, 7, 11, 13}, the sign classes {−−−} and {+++} of King's quotient over F_p satisfy TV(Y7) = TV(B³), and the same for every acyclic test polyhedron. Nilpotents are included.
* **Partial:** for {−++, +−+, ++−} and {+−−, −+−, −−+}, one of the two needed charts is complete at some primes (table). At p = 7 the chart (−++) is now complete through splitting, so the class {−++, +−+, ++−} at p = 7 lacks only (++−). The missing charts are exactly where characteristic-p components live. Ver7, for example, lies in (+−+) ≅ (++−). Their state sums are known to agree with B³ at the points we know (§2), and those points are reduced (§3.5), but not for the whole chart.
* **Bad primes are visible:** the basis sizes differ from Q (Round 26: 519, 496, 112, 110, 2567) exactly where characteristic-p solutions exist. At p = 5 we get (−++) 651 and (+−−) 247. At p = 3, (−++) has 519, the same size as over Q, and RepS3_3 sits in (++−).

**Results, two labels and characteristic 2.**

By the colour symmetry (0 ↔ 1), the four sign patterns at w(0) = 1 cover triv2 completely, and the two patterns cover inv2 (labels ±1 exchanged by the involution). In characteristic 2, t is free and one chart suffices (Lemma H₂).

| p | triv2 (−−) | triv2 (++) | triv2 (+−) | triv2 (−+) | inv2 (−) | inv2 (+) |
|---|---|---|---|---|---|---|
| 2 (t free) | 58 ✓ ctrl₂ (one chart) | | | | 5 ✓ nothing (one chart) | |
| 3 | 11 ✓ nothing | 43 ✓ ctrl₂ | 16 ✓ ctrl₂ | 16 ✓ ctrl₂ | 4 ✓ nothing | 5 ✓ nothing |
| 5 | 11 ✓ nothing | 43 ✓ ctrl₂ | 20 ✓ ctrl₂,₃,₅,₇ | 20 ✓ ctrl₂,₃,₅,₇ | 4 ✓ nothing | 5 ✓ nothing |
| 7 | 11 ✓ nothing | 43 ✓ ctrl₂ | 16 ✓ ctrl₂ | 16 ✓ ctrl₂ | 4 ✓ nothing | 5 ✓ nothing |
| 11 | 11 ✓ nothing | 43 ✓ ctrl₂ | 16 ✓ ctrl₂ | 16 ✓ ctrl₂ | 4 ✓ nothing | 5 ✓ nothing |
| 13 | 11 ✓ nothing | 43 ✓ ctrl₂ | 16 ✓ ctrl₂ | 16 ✓ ctrl₂ | 4 ✓ nothing | 5 ✓ nothing |

**Two labels: complete [computed + Lemma H/H₂ + Proposition A].** For every p ∈ {2, 3, 5, 7, 11, 13} and both involutions, TV(X) − TV(B³) lies in King's full two-label ideal over F_p for all 23 acyclic test polyhedra X, including Y7, Y9 and P120. So **no two-label solution over any commutative F_p-algebra, p ≤ 13, nilpotents included, separates Y7 from B³.** This covers Fib5 and the five F₂ points and everything near them. At p = 5 the bases of the mixed-sign charts grow (20 instead of 16): that is the Fib5 component.

**Results, inv3 (labels 0, ±1 with ±1 exchanged by the involution).** Lemma H with the colour symmetry needs the four sign patterns (t(0), t(±1)) at w(0) = 1 and at w(±1) = 1, so eight charts per prime. All finished within 4 s each:

| p | (−−) w(0)=1, w(±1)=1 | (−+) | (+−) | (++) |
|---|---|---|---|---|
| 2 (t free; charts w(0)=1, w(±1)=1) | 335, 335 ✓ nothing (no sign split) | | | |
| 3 | 42, 42 ✓ nothing | 47, 47 ✓ ctrl₂ | 63, 68 ✓ ctrl₂ | 465, 476 ✓ ctrl₂,₃ |
| 5 | 42, 42 ✓ nothing | 95, 95 ✓ ctrl₂,₃,₅,₇ | 70, 76 ✓ ctrl₂,₃,₅,₇ | 465, 476 ✓ ctrl₂,₃ |
| 7 | 42, 42 ✓ nothing | 47, 47 ✓ ctrl₂ | 63, 68 ✓ ctrl₂ | 465, 476 ✓ ctrl₂,₃ |
| 11 | 42, 42 ✓ nothing | 47, 47 ✓ ctrl₂ | 63, 68 ✓ ctrl₂ | 465, 476 ✓ ctrl₂,₃ |
| 13 | 42, 42 ✓ nothing | 47, 47 ✓ ctrl₂ | 63, 68 ✓ ctrl₂ | 465, 476 ✓ ctrl₂,₃ |

**inv3: complete [computed + Lemma H/H₂ + Proposition A]** for every p in the table, i.e. p ∈ {2, 3, 5, 7, 11, 13}. No solution over any commutative F_p-algebra with the label set {0, ±1} (±1 dual) separates Y7, or any other acyclic test polyhedron, from B³.

At p = 3 this includes the Vec_{Z/3}-type null sector: w = 1, B = 3 ≡ 0. It also includes its nilpotent neighbourhood. The basis sizes at p = 3 equal those at 7 and 11, consistent with Vec_{Z/3} being the reduction of a characteristic-0 point (Lemma F, Proposition 3.1). At p = 5 the (−+) and (+−) bases grow: Fib5-type components again.

**Characteristic 2, three labels.** The single chart triv3 (t free, w(0) = 1) exhausted 2.9 GB after 261 s. Open.

## 6. King's (+++) component for F = {0,1,2}

* **Y7 versus B³ [computed].** Round 26 showed TV(X) − TV(B³) ∈ I_F ⊗ Q on the (+++) chart for all acyclic test X, by an exact Gröbner basis of 2567 elements. The same holds over F₃, F₅, F₇, F₁₁ and F₁₃, each with a 2567-element basis (§5). Only controls with even torsion are separated: Z/2, Z/4, Z/6, Z/8, (Z/2)² and L(8,3), except that at p = 3 the (Z/2)²-control is not separated. Since ideal membership covers nilpotent points, reducedness is **not needed** for the AC question on this component.
* **Reducedness: open.** It was not attempted directly; Round 26's overflow is characteristic-independent, since it lives in the `int` Hilbert series. Lemma L (§4.7) reduces it to a single lucky prime. A W_c-chart cover (Lemma H\*) would cut the 59-variable chart into pieces, one per 6j-class. Neither was completed here.
* **Generic fibres:** reduced, with 160 points each (Round 26, F_32003).

## 7. Reproduction

All commands are run from the repository root. Heavy jobs were run under `nice -n 10`, `ulimit -v 3000000`, single-threaded.

```
python3 -B experiments/round27_nullsector_verify.py all                  # §1, Fib5 + Ver7 (80 s)
python3 -B experiments/round27_nullsector_groupeval.py verify            # §1, RepS3_3 + Z2_k (90 s)
python3 -B experiments/round27_nullsector_eval.py --rand 60000 60000 --fqw 4 --out results/round27_nullsector_eval.txt   # §2.1 (27 s)
python3 -B experiments/round27_nullsector_groupeval.py eval --rand 60000 60000 --out results/round27_nullsector_groupeval.txt  # §2.2
python3 -B experiments/round27_nullsector_lift.py                        # §3.1 (2 min) -> results/round27_nullsector_lift.txt
# §3.2: minimal primes over Q of the two-label T+U ideal, then the test
python3 -B experiments/round26_nogo_btype.py 2 none DIR
#   DIR/primes.sing = experiments/round27_nullsector_primes_L2.sing (minAssGTZ; writes primes_Q.txt)
python3 -B experiments/round27_nullsector_nolift.py DIR/primes_Q.txt     # -> results/round27_nullsector_nolift.txt
python3 -B experiments/round27_nullsector_fibred.py --maxdisks 8         # §3.3 (3 min) -> results/round27_nullsector_fibred.txt
python3 -B experiments/round27_nullsector_fibred.py --second             # §3.3 (1 s)   -> results/round27_nullsector_fibred_second.txt
python3 -B experiments/round27_nullsector_so3.py                         # §3.3 (2 s)  -> results/round27_nullsector_so3.txt
for p in 5 7 11 13; do python3 -B experiments/round27_nullsector_verp.py $p --maxdisks 8 --fqw 3; done   # §3.4 (90 s)
python3 -B experiments/round27_nullsector_verp.py 11 --second --noT --maxdisks 6 --fqw 2                  # §3.4 move test (2 min)
python3 -B experiments/round27_nullsector_tangent.py                     # §3.5 (2 min) -> results/round27_nullsector_tangent.txt
# §5 (each chart <= 15 min, <= 2.9 GB)
python3 -B experiments/round27_nullsector_fpcharts.py DIR p triv3 [--engine std] ["--only=<signs>:1,x,x;..."]
python3 -B experiments/round27_nullsector_fpcharts.py DIR p triv2 ; ... inv2
python3 -B experiments/round27_nullsector_fpcharts.py DIR 2 triv3_free   # characteristic 2, t free
# §5 CRT splitting of the chart (-++) at p = 7 (560 s) and the leaf check
python3 -B experiments/round26_nilpotent_gen.py --char 7 --wvals 1,x,x -- triv3 -++ DIR/triv3_mpp_w1xx_p7.sing
python3 -B experiments/round26_nilpotent_split.py DIR/triv3_mpp_w1xx_p7.sing DIR/split_mpp_p7 --fulltime 120 --unitime 300 --memkb 2900000
python3 -B experiments/round27_nullsector_leafcheck.py DIR/triv3_mpp_w1xx_p7.sing DIR/split_mpp_p7 --json leaf.json   # -> results/round27_nullsector_split_mpp_p7.json
python3 -B experiments/round27_nullsector_leafpoints.py DIR/triv3_mpp_w1xx_p7.sing DIR/split_mpp_p7 --statesums   # points of the leaves -> results/round27_nullsector_leafpoints.txt
# §3.2, Proposition 3.2': Ver7 and Fib5 do not lift (run the .sing files inside DIR)
python3 -B experiments/round26_nilpotent_gen.py triv3 +-+ DIR/triv3_pmp_w1xx_Q.sing --char 0 --wvals 1,x,x --polys core
#   second check: the same with --second into another directory DIR2 (same file name), then repeat the next two lines there
(cd DIR && rm -f gb_pmp_Q.txt && Singular -q $REPO/experiments/round27_nullsector_ver7lift.sing)   # slimgb over Q, 35 s -> DIR/gb_pmp_Q.txt (appends); REPO = repository root
python3 -B experiments/round27_nullsector_ver7lift.py DIR/triv3_pmp_w1xx_Q.sing DIR/gb_pmp_Q.txt   # -> results/round27_nullsector_ver7lift.txt
python3 -B experiments/round26_nilpotent_gen.py triv2 +- DIR/triv2_pm_w1x_Q.sing --char 0 --wvals 1,x --polys core
(cd DIR && rm -f gb_pm2_Q.txt && Singular -q $REPO/experiments/round27_nullsector_fib5lift.sing)   # -> DIR/gb_pm2_Q.txt
(cd DIR && Singular -q $REPO/experiments/round27_nullsector_liftcert.sing)   # lift() certificates -> DIR/cert2_1.txt, DIR/cert2_2.txt
python3 -B experiments/round27_nullsector_ver7lift.py DIR/triv2_pm_w1x_Q.sing DIR/gb_pm2_Q.txt
python3 -B experiments/round27_nullsector_liftcert.py DIR/triv2_pm_w1x_Q.sing DIR/cert2_1.txt DIR/cert2_2.txt
python3 -B experiments/round27_nullsector_parity.py DIR/triv3_pmp_w1xx_Q.sing DIR/gb_pmp_Q.txt DIR/triv2_pm_w1x_Q.sing DIR/gb_pm2_Q.txt   # forced zeros vs odd classes
(cd DIR && Singular -q $REPO/experiments/round27_nullsector_parity_nilp.sing; Singular -q $REPO/experiments/round27_nullsector_parity_nilp2.sing)   # powers <= 8 of the 19 non-forced odd classes
Singular -q experiments/round27_nullsector_rabin.sing   # Rabinowitsch: V000001, V011120, V122221 times w(1)w(2) not in the radical
```

## 8. Open problems

1. **Conjecture 4.7** and its corollary, the BQ law for Ver_p⁺ at χ ≥ 1 for all P. The missing step is the chain-mail identification of the twisted, unoriented Turaev–Viro state sum of a special polyhedron with BQ's Ẑ(W_P), including the precise normalisation of the 4-thickening and its dot structure.
2. **(G1) Reconstruction:** is every null-sector solution of (T, U, T1, L̃) of fusion type? For |L| = 3 over F₇, the branch W14 = 1 of the chart (−++) consists exactly of Ver₇⁺ and Ver₇⁺ plus a trivial sector (§5). Still open: the two-dimensional branch W14 = 0, and the charts (++−) and (−+−). Is every point there Ver₇⁺ up to gauge and relabelling, a group-type point, a sum with trivial sectors, or a degenerate one?
3. **The missing triv3 charts** over F_p: (++−) and (−+−) at p ≥ 7, (−++) at p = 11 and 13, (++−) and (−+−) at p = 5, and (−+−) at p = 3. slimgb exhausts 2.9 GB in about 90 s, although the same charts take 30 s over Q. The likely cause is the extra characteristic-p components. The CRT splitting tree closed (−++) at p = 7. For (++−) and (−+−) at p = 7 it found no univariate element at degree bounds 3 and 4. Higher degree bounds, a W_c-chart cover, or splitting along the self-odd variables of §3.2 (V111111 = 0 versus V111111 invertible) remain to be tried.
4. **Reducedness of King's (+++) component**, via Lemma L at a lucky prime.
5. **χ ≤ 0:** the null-sector values there are neither homological nor hom-count functions (§2.1). This is no threat to AC, which concerns χ = 1, but it marks the limit of any "null sector = homology" statement.
6. **Non-liftability for all p.** Fib5 and Ver₇⁺ do not lift (Proposition 3.2′). Does every Ver_p⁺ fail to lift, with the same witness V011111? Every Ver_p⁺ has t(1) = −1 and V011111 = 1/3 ≠ 0, from the classical symbol {0 1 1; 1 1 1} = −1/3 and the sign (−1)^{Σj}; `verp_point` confirms this for p = 5, 7, 11, 13. For p ≥ 11 the chart has ≥ 5 labels, which is out of reach of a direct Gröbner basis here. Is the constraint of §3.2 a theorem in characteristic 0: does every characteristic-0 solution of King's relations satisfy V = 0 on every vertex containing a triad (a,a,a) with t(a) = −1? The stronger statement, for every triad of t-product −1, is false (§3.2, Rabinowitsch tests). If the self-odd version holds, every Ver_p⁺ (t(1) = −1, V111111 ≠ 0) is non-liftable, and Proposition 3.2′ becomes a one-line argument.

## Leads for Round 28

1. **Prove Conjecture 4.7, at least for Fibonacci and p = 5.** Z_Fib0 is an explicit T/T1/L̃-invariant over Z[√φ] whose N-defect has √5-valuation 1. Identify it with BQ's Ẑ(W) of the canonical 4-thickening, or with Turaev's shadow invariant with gleams fixed by the twisting data. That identification would make the whole Verlinde null sector provably homological at χ ≥ 1, closing the Verlinde part of the null-sector programme. The computed values (1 on B³ spines, 4φ − 6 on Y7, φ − 2 on Y3/Y5) are test data for the identification.
2. **Make the self-odd constraint a theorem and use it to classify null sectors.** In characteristic 0, King's relations on the charts t = (+,−) and (+,−,+) force V = 0 on every vertex class containing a triad (a,a,a) with t(a) = −1 (§3.2; for two labels the certificate's denominators are 2·3·5). The stronger "every odd triad" version is false for three labels. A proof for all label sets would show that no characteristic-0 solution supports a self-odd triad. Then a null-sector point that does so, as every Ver_p⁺ does, cannot lift. Characteristic-p solutions must live where the certificate's denominators vanish. That gives a concrete handle on (G1): the primes p and the self-odd vertex classes would locate all genuinely characteristic-p solutions. The same variables give a natural splitting for the missing F₇ charts: V111111 = 0 versus V111111 invertible.
3. **Close the |L| = 3 F_p-charts and search beyond Verlinde.** At p = 7 only (++−), which contains Ver₇⁺, and (−+−) are missing. With them, every three-label solution over every F₇-algebra would be decided. Splitting along the self-odd variables, W_c-charts, or eliminating the linear W-variables first are the options. Then look for null-sector solutions *without* a characteristic-0 TV-type lift (unlike §3.3). Candidates are Ver_p⁺ ⊠ Vec_G^ω, the semisimplifications of other Lie types in characteristic p, and Benson–Etingof–Ostrik's Ver_{p^n}. Such an object would be the first place where a separation of Y7 from B³ could hide.

## References

* I. Bobtcheva, F. Quinn, *The reduction of quantum invariants of 4-thickenings*, Fund. Math. 188 (2005) 21–43; [arXiv:math/0012212](https://arxiv.org/abs/math/0012212). Theorem 1.1, Corollary 1.2, Proposition 1.3, §2.5–2.8, §3.13–3.14 are used.
* F. Quinn, *Lectures on axiomatic topological quantum field theory*, in: Geometry and Quantum Field Theory (Park City 1991), IAS/Park City Math. Ser. 1, AMS 1995, 323–453 (the Q-invariant of 2-complexes).
* G. Huck, *Embeddings of acyclic 2-complexes in S⁴ with contractible complement*, Springer LNM 1440 (1990) 122–129.
* S. Gelfand, D. Kazhdan, *Examples of tensor categories*, Invent. Math. 109 (1992) 595–617.
* V. Ostrik, *On symmetric fusion categories in positive characteristic*, Selecta Math. 26 (2020); [arXiv:1503.01492](https://arxiv.org/abs/1503.01492).
* P. Etingof, D. Nikshych, V. Ostrik, *On fusion categories*, Ann. Math. 162 (2005) 581–642 (Theorem 2.3).
* P. Etingof, V. Ostrik, *On semisimplification of tensor categories*, [arXiv:1801.04409](https://arxiv.org/abs/1801.04409) (Verlinde categories Ver_p).
* D. Benson, P. Etingof, V. Ostrik, *New incompressible symmetric tensor categories in positive characteristic*, [arXiv:2003.10499](https://arxiv.org/abs/2003.10499) (Ver_{p^n}; cited for Lead 3 only).
* A. N. Kirillov, N. Yu. Reshetikhin, *Representations of the algebra U_q(sl(2)), q-orthogonal polynomials and invariants of links*, in: Infinite-dimensional Lie algebras and groups, World Scientific 1989, 285–339 (the q-Racah formula of §3.3).
* V. G. Turaev, O. Ya. Viro, *State sum invariants of 3-manifolds and quantum 6j-symbols*, Topology 31 (1992) 865–902.
* J. Roberts, *Skein theory and Turaev–Viro invariants*, Topology 34 (1995) 771–787 (chain mail).
* S. King, Habilitation (generation of 3-deformations of special polyhedra by T, N, L̃; Theorem 13), as used in [round-25-kingtv](round-25-kingtv.md).
* Round 25/26 reports: [round-25-statesum](round-25-statesum.md), [round-25-kingtv](round-25-kingtv.md), [round-26-nogo](round-26-nogo.md), [round-26-nilpotent](round-26-nilpotent.md).
