# Round 42, track `en`: H₄ in every dimension, C1 type (4,4,8), the B_n family test

**No disproof is claimed.** Nothing here shows that a balanced presentation of the trivial group is not AC-trivial. The H₄
result closes a route (linear representations cannot show that q has infinite order); the C1 results concern C1's finite
and linear images (whether C1 is a candidate at all), not an AC invariant.

Labels: **Lean** (theorem name), **proved** (argument written here), **computed** (exact computation; reproduction command
and a second check named), **conjectured**, **heuristic**, **external** (literature), **open**.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Theorem H.** For every finite-dimensional representation ρ of H₄ = ⟨p, q ∣ p²qp⁻² = q², (p⁻¹q)⁴⟩ over a field of characteristic 0, ρ(q) is semisimple of odd order dividing lcm(2^j − 1 : j ≤ dim); over every field ρ(q) has finite order. So the three open Jordan types of dimension 7, dimension 8 and all higher dimensions are closed at once, and **no linear representation over any field can show that q has infinite order** (if ord q = ∞, H₄ is not linear over any field). The same proof covers every ⟨p, q ∣ p^m q p^{−m} = q^r, w⟩ with \|r\| ≥ 2 and w of non-zero exponent sum in p | proved (§1; both hypotheses needed: exact examples, `round42_en_h4examples.py`; consistent with R41's case analyses in dimension ≤ 6 and 36/39 types of dimension 7) |
| 2 | C1 type (4,4,8): the fourth relator g = c⁻⁴a² is a projective involution with dim C(g) ∈ {10, 8} (rigid / doubly non-rigid subcase) | proved (§2.1) |
| 3 | The moduli of type (4,4,8) tuples with fixed eigenvalue data form a double cover of a plane Π_D ⊂ P⁵ (π-coordinates, explicit) | proved (§2.2); computed check for all 4,200 data over F_1005313 |
| 4 | **Rigid subcase excluded in every characteristic** (it is a Levelt pair of R40's type (4,4,10) with h = comp(α)⁴comp(β)³; exact norms, gcd 1 in all 28 orbits) | computed, exact (§2.3; second check: §2.4 agrees in every characteristic it covers) |
| 5 | **Type (4,4,8) (both subcases) excluded** by Gröbner bases with no gauge and no irreducibility assumption: in characteristic 0 for all 8 Galois orbits, i.e. all 150 data, so **completely in characteristic 0** (C-diagonal encoding; orbits 0, 4, 7 confirmed by a second, A-diagonal encoding); in characteristics 2, 3, 7, 11, 23, 43, 463, 617, 1000231, 1000847, 1003003 for all data (any Jordan type of the unipotent element in characteristics 7, 11) | computed, exact (§2.4) |
| 6 | Hence **C1 has no non-trivial PGL(4, F) image when char F ∈ {2, 3, 7, 11, 23, 43, 463, 617, 1000231, 1000847, 1003003}** (in particular no PSL(4,q), PSp(4,q), PSU(4,q) quotient for q a power of these primes, e.g. R38's randomised screens of PSL(4,11), PSL(4,23), PSp(4,43) become exact); **C1 has no non-trivial PGL(4, F) image for any field F of characteristic 0** (with R35/R37: no non-trivial projective representation of dimension ≤ 4 in characteristic 0); for every other characteristic the doubly non-rigid subcase is **open**, but by the characteristic-0 result only finitely many characteristics can carry an image | computed (§2.4); finiteness proved from it / open |
| 7 | T1 has no non-trivial PSL(2, F) image over any field (a re-derivation of R35's result: the fourth relation becomes t = x²y⁴ − 3x²y² + x² − y⁴ + 4y² − 2 = 0, and N(t) = 1); new consequence: the Sym³ sub-locus of the (4,4,8) family is empty in every characteristic | computed, exact (§2.5) |
| 8 | B_n family test uniformly in n | not advanced (§3); open |

## 1. H₄: ρ(q) is semisimple in every characteristic-0 representation, of every dimension (question 2)

H₄ = ⟨p, q ∣ p²qp⁻² = q², (p⁻¹q)⁴⟩. Round 41 introduced the invariant "a linear representation with ρ(q) not semisimple"
(it would prove ord q = ∞) and excluded it in dimension ≤ 6 by a case analysis (36 of 39 Jordan types closed in dimension 7).
The following uniform argument settles every dimension at once.

**Theorem H (proved).** Let F be a field and ρ: H₄ → GL(V) a representation on a finite-dimensional F-vector space.
1. If char F = 0, then ρ(q) is semisimple, of finite odd order dividing lcm(2^j − 1 : j ≤ dim V); moreover every eigenvalue
   of ρ(p) is a root of unity.
2. For every F, ρ(q) has finite order.

Consequently no linear representation, over any field and of any dimension, can show that q has infinite order; and if
q has infinite order in H₄, then H₄ has no faithful finite-dimensional representation over any field.

*Proof.* We may assume F algebraically closed. Write P = ρ(p), Q = ρ(q), T = P², so TQT⁻¹ = Q² and S := (P⁻¹Q)² satisfies
S² = 1.

(a) *Eigenvalues.* Q is conjugate to Q², so the set Λ of eigenvalues of Q satisfies {λ² : λ ∈ Λ} = Λ; squaring is a
bijection of the finite set Λ, so every λ ∈ Λ satisfies λ^{2^k − 1} = 1 for k a common multiple of the cycle lengths: the
eigenvalues are roots of unity of odd order m with ord_m(2) ≤ dim V (the squaring orbit of λ consists of eigenvalues).

(b) *Jordan decomposition.* Q = Q_s Q_u (semisimple part, unipotent part, commuting). Uniqueness of the decomposition gives
TQ_sT⁻¹ = Q_s² and TQ_uT⁻¹ = Q_u². With k as in (a), Q_s^{2^k} = Q_s, so R := T^k commutes with Q_s, and
RQ_uR⁻¹ = Q_u^{2^k}. In characteristic 0 put L = log Q_u (a nilpotent polynomial in Q_u − 1): RLR⁻¹ = 2^k L.

(c) *Grading.* Let V = ⊕_θ V^θ be the generalised eigenspace decomposition of R. P commutes with T, hence with R, and so does
Q_s; both preserve every V^θ. From RL = 2^k LR we get (R − 2^kθ)^N L = 2^{kN} L (R − θ)^N, so L maps V^θ into V^{2^kθ}.
Fix a class C = {θ₀ 2^{kj} : j ∈ ℤ} of eigenvalues; in characteristic 0 the exponent j of θ ∈ C is well defined (2^k is not
a root of unity). On W_C = ⊕_{θ∈C} V^θ the subspaces F_j = ⊕_{j′ ≥ j} V^{θ₀2^{kj′}} form a filtration preserved by P, Q_s
and L, hence by Q = Q_s exp(L), and the associated graded pieces are the V^θ, on which Q acts as Q_s.

(d) *Determinants.* On gr_j = V^θ the element S = P⁻¹QP⁻¹Q acts as P⁻¹Q_sP⁻¹Q_s (restricted to V^θ), and S² = 1 gives
(gr S)² = 1, so det(P|V^θ)⁴ = det(Q_s|V^θ)⁴, a root of unity by (a). Hence det(T|V^θ) = det(P|V^θ)² is a root of unity, and
so is θ^{dim V^θ} = det(R|V^θ) = det(T|V^θ)^k: every eigenvalue θ of R is a root of unity (and so is every eigenvalue of P,
since its 2k-th power is an eigenvalue of R = P^{2k}).

(e) *Conclusion.* If L ≠ 0, L(V^θ) is a non-zero subspace of V^{2^kθ} for some θ, so θ and 2^kθ are both eigenvalues of R, both roots of unity,
and 2^k would be a root of unity — impossible in characteristic 0. So L = 0, Q_u = 1 and Q = Q_s is semisimple; its order is
the lcm of the orders m of its eigenvalues, which by (a) divides lcm(2^j − 1 : j ≤ dim V). This proves 1.
For 2, in characteristic ℓ > 0, Q_s has finite order by (a) and Q_u is unipotent, so Q_u^{ℓ^e} = 1 for ℓ^e ≥ dim V. ∎

*Remarks.*
* **Generalisation (proved, same proof).** Let G = ⟨p, q ∣ p^m q p^{−m} = q^r, w⟩ with m ≥ 1, |r| ≥ 2 and w any word whose
  exponent sum e_p in p is non-zero. Then in every characteristic-0 representation ρ(q) is semisimple of finite order
  (coprime to r), and over every field ρ(q) has finite order. (Replace 2 by r and T = P² by T = P^m; in (d) use
  det(gr w) = det(P|V^θ)^{e_p}·det(Q_s|V^θ)^{e_q} = 1.) For H₄, w = (p⁻¹q)⁴ has e_p = −4; the statement covers the whole
  family ⟨p, q ∣ p²qp⁻² = q², (p⁻¹q)^n⟩, n ≥ 1, at once.
* Both hypotheses are needed (computed, `experiments/round42_en_h4examples.py`, exact): in characteristic 3,
  P = diag(i, 1), Q = [[1,1],[0,1]] over F₉ satisfy both relations of H₄ with Q unipotent of order 3; and the BS(1,2)
  representation P = diag(√2, 1), Q = [[1,1],[0,1]] satisfies p²qp⁻² = q² with Q unipotent of infinite order, while
  (P⁻¹Q)⁴ ≠ 1. The relator (p⁻¹q)⁴ enters only through step (d).
* Consistency with Round 41 (an independent check of the statement in small dimension): the case analyses of
  `round41_en_h4dim4.py`, `round41_en_h4dim5.py` and `round41_en_h4auto.py` (dimensions ≤ 6, and 36 of 39 types of dimension
  7) found no non-semisimple ρ(q); Theorem H closes the 3 open types of dimension 7 and all dimensions ≥ 8. The bound
  lcm(2^j − 1 : j ≤ n) reproduces Round 41's 105, 3255, 9765 for n = 4, 5, 6.
* Round 41's unipotent case ("ρ(q) unipotent ⇒ ρ(q) = 1") is the special case Q_s = 1; the new ingredient is to pass to
  R = T^k, which commutes with Q_s, and to use determinants on the graded pieces.
* What this means for the levels programme (R35): if ord q = ∞ in H₄, no argument through linear representations (finite,
  solvable, or characteristic-0 linear quotients) can detect it. The question ord q < ∞ is untouched.

## 2. C1 type (4,4,8) (question 1)

Notation as in [Round 41 en](round-41-en.md) §2: C1's non-trivial PGL(4) images factor through
T1 = ⟨a, c ∣ a⁷, c¹¹, (ac)², (c⁻⁴a²)²⟩ with absolutely irreducible image (R40, proved), and only the type
(dim C(a), dim C(c), dim C(ac)) = (4,4,8) remained: a and c regular, s = ac a projective involution with two 2-dimensional
eigenspaces (Jordan type (2,2) in characteristic 2). Put g = c⁻⁴a² (the fourth relator is g²).

### 2.1 The type of g (proved)

The triple (a⁻², c⁴, g) has product a⁻²c⁴c⁻⁴a² = 1 and generates the image (a = (a⁻²)³, c ∝ (c⁴)³). a⁻² and c⁴ are regular
(a⁻² has the eigenvalues α_i⁻², distinct; in characteristic 7, a = J₄(1) and a⁻² is again regular unipotent; likewise c⁴,
since 4 is a unit mod 11). Scott's bound on End V (R40 §3.1) gives 4 + 4 + dim C(g) ≤ 18, so dim C(g) ≤ 10. g is a projective
involution, and g ≠ 1 (else a² ∝ c⁴ commutes with c, hence a = (a²)⁴ does, and the image is abelian). So either
* dim C(g) = 10: g is a scalar times a pseudo-reflection (eigenvalue multiplicities (1,3) or (3,1); a transvection in
  characteristic 2) — the **rigid subcase**, or
* dim C(g) = 8: g has two 2-dimensional eigenspaces (Jordan type (2,2) in characteristic 2) — the **doubly non-rigid
  subcase**: (a, c, s) and (a⁻², c⁴, g⁻¹) are both of type (1111, 1111, 22).

### 2.2 The two-parameter family as a double cover of a plane (proved; computed check)

Fix a = diag(α₁, …, α₄) and a datum γ₁, …, γ₄ for c. A tuple is determined by the eigenspaces V₊, V₋ of s (s = 2P − 1,
P the projection onto V₊ along V₋), up to the torus centralising a. Let p, q be Plücker coordinates of V₊, V₋ and
π = (p₁₂q₃₄, p₁₃q₂₄, p₁₄q₂₃, p₂₃q₁₄, p₂₄q₁₃, p₃₄q₁₂) ∈ P⁵ (every π_k has torus weight t₁t₂t₃t₄, so π is torus-invariant).
* γ is an eigenvalue of c = a⁻¹s ⟺ (1 − γa)V₊ ∩ (1 + γa)V₋ ≠ 0 (su = γau with u = u₊ + u₋) ⟺
  L_γ(π) := x₁x₂y₃y₄π₁ − x₁x₃y₂y₄π₂ + x₁x₄y₂y₃π₃ + x₂x₃y₁y₄π₄ − x₂x₄y₁y₃π₅ + x₃x₄y₁y₂π₆ = 0, x_i = 1 − γα_i,
  y_i = 1 + γα_i (Laplace expansion of det[(1 − γa)V₊ ∣ (1 + γa)V₋]); V₊ ∩ V₋ = 0 ⟺ L₀(π) ≠ 0.
* Over a point π (all Plücker coordinates non-zero) the torus orbits are given by (A : B : C) = (p₁₂p₃₄ : p₁₃p₂₄ : p₁₄p₂₃),
  which satisfy the line A − B + C = 0 (Plücker for p) and the conic π₁π₆BC − π₂π₅AC + π₃π₄AB = 0 (Plücker for q,
  since q₁₂q₃₄ = π₁π₆/A etc.); the characters of the torus quotient of the Plücker torus are generated by A/C, B/C (a lattice
  computation), so each solution is one orbit.
So the moduli space of tuples with datum D maps to the plane Π_D = {L_{γ₁} = … = L_{γ₄} = 0} ⊂ P⁵, generically 2 : 1 (the
four forms have rank 3 for every datum, computed below; this matches the fact that det c = det a⁻¹ fixes the product of the
eigenvalues, so three of them determine the fourth). This is the
expected picture for the affine Dynkin diagram Ẽ₇ of spectral type (1111, 1111, 22), whose character varieties are affine
degree-2 del Pezzo surfaces (external, heuristic link: Etingof–Oblomkov–Rains, Adv. Math. 212 (2007)).
Computed check (`experiments/round42_en_c1pi.py`, p = 1,005,313): for all 4,200 data the four forms have rank 3, and at a
random point of Π_D both roots of the quadratic give explicit (V₊, V₋) with c of exactly the prescribed characteristic
polynomial (8,400 points, 0 failures). The exclusion below does not depend on this section; it is the parametrisation
in which an exact elimination by resultants and norms (as in R41) would be set up.

### 2.3 The rigid subcase (dim C(g) = 10) is excluded in every characteristic (computed, exact; proved from it)

Put a′ = a⁻², c′ = c⁴, so a′c′ = g⁻¹ is a scalar times a pseudo-reflection (a transvection in characteristic 2), and
a = a′³, c ∝ c′³ (a′⁷ = 1, c′¹¹ scalar). The pair (a′, c′) is then exactly a Levelt pair of Round 40's type (4,4,10)
(R40 §3.2: a′ = comp(α)⁻¹, c′ = comp(β), α four distinct 7th roots of unity, β = μ·(four distinct 11th roots),
∏β = −∏α, no common root; 4,200 pairs in 28 Galois orbits; every characteristic-ℓ pair, ℓ = 2, 7, 11 included, is the
reduction of a characteristic-0 pair, the companion matrices of the reduced polynomials). The relation (ac)² of T1 becomes
"h² is scalar" for h = a′³c′³ = comp(α)⁴·comp(β)³ (comp(α)⁷ = 1). The 15 test entries of h² (off-diagonal entries and
h²₀₀ − h²_kk) have exact norms by CRT (`experiments/round42_en_c1rigid.py`, derived from R40's `round40_en_pgl4modp.py`;
bound: companion matrices have row-sum norm ≤ 7, so |entry| ≤ 2·7¹⁴ and |N| ≤ (2·7¹⁴)^240; 323 primes, 12 s):

| orbits | an orbit with all 15 norms 0 | identically zero test entries | gcd of the norms |
|---|---|---|---|
| 28 | none | 3 per orbit (the same structural zeros) | 1 for all 28 orbits |

Hence for every prime ℓ and every orbit some test entry is a unit mod every P | ℓ, and h² is never scalar: **the rigid
subcase does not occur over any field.** (Second check: the Gröbner computations of §2.4 contain this subcase and agree
in every characteristic they cover.)

### 2.4 The doubly non-rigid subcase (dim C(g) = 8): Gröbner bases (computed)

**Formulation (proved equivalent).** Lift a, c to A, C with A⁷ = 1, C¹¹ = 1 (always possible: the scalars a⁷, c¹¹ have 7th
resp. 11th roots, unique in characteristic 7 resp. 11). Then S = AC has S² scalar, so S = τS₀ with S₀ = 2P − 1, P a projection
of rank 2 (characteristic ≠ 2; in characteristic 3, tr P = 2 still forces rank 2), resp. S₀ = 1 + N, N² = 0 (characteristic 2;
this includes the transvection and the scalar case). From C⁻¹ = τ⁻¹S₀A one gets g = C⁻⁴A² = τ⁻⁴(S₀A)⁴A², so
  g² scalar ⟺ A²(S₀A)⁴A² = ν·(A⁻¹S₀)⁴ for some ν,
and the characteristic polynomial of C = τA⁻¹S₀ is ∏(x − γ_j) ⟺ τ^k e_k(A⁻¹S₀) = e_k(γ) (k = 1, 2, 3) and
τ⁴ = det(A)∏γ_j. With A = diag(α) the unknowns are the 16 entries of P (resp. N), ν and τ; **no gauge is fixed and
irreducibility is not imposed**, so "the ideal is (1)" excludes every 4-dimensional tuple with these characteristic
polynomials, reducible or not, both subcases of §2.1 at once. Data: α a set of 4 distinct 7th roots of unity, γ a set of 4
distinct 11th roots, modulo the twists α ↦ ζ₇α, γ ↦ ζ₁₁γ: 5 · 30 = 150 classes, 8 orbits under Gal(ℚ(ζ₇₇)/ℚ) ≅ (ℤ/77)^×
(sizes 15, 30, 30, 15, 10, 20, 20, 10); over F_ℓ the Frobenius orbits suffice. In characteristic 7, A is unipotent; there the
roles are swapped (C = diag(γ) and A = S C⁻¹ with characteristic polynomial (x − 1)⁴ and **any** Jordan type); in characteristic
11, γ = (1,1,1,1) and C may have any Jordan type. A second formulation (`--cdiag`) diagonalises C instead of A and imposes the
characteristic polynomial of A = τS₀C⁻¹; a third (`--newton`, characteristic 0 only) imposes the characteristic polynomial of
C by Newton power sums instead of principal minors.

Program: `experiments/round42_en_c1gb.py` (Singular 4; work files in `$EN42`). Results (every line "the ideal is (1)"):

| characteristic | field | cases | result | time | command |
|---|---|---|---|---|---|
| 0 | ℚ(ζ₇₇) | orbit 0 (15 data) | (1), two formulations | 294 s (`--newton`, run as a scratch twin with the identical Singular input), 328 s (`--cdiag`) | `char0 0 --newton`, `char0 0 --cdiag` |
| 0 | ℚ(ζ₇₇) | orbits 1, 2, …, 7 (135 data) | (1) for each orbit | 236, 404, 227, 148, 167, 169, 156 s | `char0 I --cdiag` (I = 1, …, 7) |
| 0 | ℚ(ζ₇₇) | second formulation (A diagonal, minors) | (1) for orbits 4, 7; orbit 5: no result within 600 s; orbit 6: stopped unfinished at the session's time limit; orbits 1, 2, 3: not run | 326 s, 354 s | `char0 I` |
| 2 | F_{2³⁰} | 12 Frobenius orbits (all data), S₀ = 1 + N, N² = 0 | (1) in 12/12 | 775 s | `small 2` |
| 3 | F_{3³⁰} | 12 Frobenius orbits (all data) | (1) in 12/12 | 111 s | `small 3` |
| 7 | F_{7¹⁰} | 30 classes of γ, A of any unipotent type | (1) in 30/30 | 47 s | `small 7` |
| 11 | F_{11³} | 5 classes of α, C of any unipotent type | (1) in 5/5 | 3 s | `small 11` |
| 23, 43 | F_{23³}, F_{43²} | 90 resp. 100 Frobenius orbits (all data) | (1) in 90/90 resp. 100/100 | 28 s, 21 s | `small 23`, `small 43` |
| 463, 617, 1000231, 1000847, 1003003 | F_p | all 150 data | (1) in 150/150 for each p | 6 s per p | `fp 463 617 1000231 1000847 1003003` |

Second checks: (i) in characteristic 0, orbit 0 by two encodings (C diagonal with minors; A diagonal with Newton sums)
and orbits 4, 7 by the A-diagonal formulation with minors as well as the C-diagonal one; the remaining orbits (1, 2, 3, 5, 6) have
one characteristic-0 computation each (consistent with the F_p results for all 150 data at five primes, which use the
A-diagonal encoding); (ii) the rigid subcase (§2.3, exact norms, all characteristics) is contained in every Gröbner computation and agrees;
(iii) earlier scratch versions (not in the repository) agreed: Newton sums instead of minors gave (1) for all 150 data at the
same five primes, a version with ζ₆₁₆-data and s normalised to eigenvalues ±1 gave (1) for 40 random data at p = 1,005,313,
and separate scripts gave (1) in characteristics 3 and 11;
(iv) sanity of the encoding (`sanity 1000231`, first 6 data): without the g-relation the ideal is not (1) and has dimension 6
= 2 (the moduli of §2.2) + 3 (the torus centralising A; no gauge is fixed) + 1 (ν), as expected; keeping only the four
diagonal entries of the g-relation (A diagonal, so these are the torus-invariant conditions
tr(A^{k+4}(S₀A)⁴) = ν·tr(A^k(A⁻¹S₀)⁴), k = 0, …, 3) gives (1) for 5 of the 6 data but dimension 3 (finitely many torus
orbits) for the first, so the off-diagonal entries are needed in general.

**What this proves (computed).** Over every field F of a characteristic covered by the table, there is no homomorphism
T1 → PGL(4, F) with ρ(a), ρ(c) regular and ρ(ac) a projective involution of type (2,2), i.e. no image of type (4,4,8)
(irreducible or not). Together with R40/R41 (types (4,4,10), (4,6,8), (6,4,8) excluded in every characteristic; R40's
reduction of every non-trivial PGL(4) image of C1 to these four types): **C1 has no non-trivial PGL(4, F) image when
char F ∈ {2, 3, 7, 11, 23, 43, 463, 617, 1000231, 1000847, 1003003}**; in particular none of PSL(4,q), PSp(4,q), PSU(4,q)
for q a power of one of these primes is a quotient of C1 (this makes R38's randomised screens of PSL(4,11), PSL(4,23),
PSp(4,43) exact: C1 has no non-trivial homomorphism to any of them). In characteristic 0 all 8 Galois orbits give (1), so **C1 has no non-trivial PGL(4, F) image for any field F of characteristic 0** (in particular no non-trivial homomorphism to PGL(4, ℂ); with R35/R37, none to PGL(n, ℂ) for n ≤ 4). For a prime ℓ outside the table the doubly non-rigid subcase is **open**: finitely many
F_p computations do not lift to all characteristics (a Gröbner basis over ℤ[ζ₇₇], or a certificate 1 = Σ cᵢfᵢ with explicit
denominators, would; neither was attempted; the mode `zgb I` is prepared). Since every orbit gives (1) in characteristic 0,
the ideal is (1) over F_ℓ for all but finitely many ℓ (clear the denominators of a certificate 1 = Σcᵢfᵢ over ℚ(ζ₇₇)); the
finitely many exceptions are not determined, and none of the 11 tested characteristics is one.

### 2.5 A sub-locus excluded in every characteristic: Sym³ of PSL(2) images (computed, exact; proved from it)

If T1 had an irreducible PSL(2, F) image, its symmetric cube would be a 4-dimensional image of type (1111, 1111, 22):
eigenvalues η³, η, η⁻¹, η⁻³ (distinct for η of order 7 or 14), the same for c, and (−i, i, −i, i) for ac. With SL(2) lifts
A = [[x, −1], [1, 0]], C = [[0, i], [i, y]] (every irreducible pair with tr AC = 0 is conjugate to one of these, by the trace
parametrisation), the fourth relation is t := tr(C⁻⁴A²) = x²y⁴ − 3x²y² + x² − y⁴ + 4y² − 2 = 0, with x = ±2cos(2πk/7),
y = ±2cos(2πm/11) (t is even in x and y). The norm of t over ℚ(cos 2π/7, cos 2π/11) is **1**
(`experiments/round42_en_c1psl2.py`, exact resultants), so t is a unit in every reduction: T1, hence C1's group (T1 is
its central quotient), has no non-trivial PSL(2, F) image over any field F (reducible images are solvable, hence trivial,
the group being perfect). This is **not new**: it re-derives R35's "no PSL(2, F) image" (used in R38 claim 2) by a
three-line computation, an independent check of it. What is new is the consequence: the Sym³ sub-locus of the (4,4,8)
family is empty in every characteristic, consistent with §2.4 (where the Gröbner computations imply the same for the
characteristics they cover).

### 2.6 Status of C1 in dimension 4

* Characteristic 0: **no non-trivial PGL(4, F) image** (computed, exact: §2.4 for type (4,4,8), R40/R41 for the other three
  types). With R35/R37 (no PGL(2), PGL(3) images), C1's group has no non-trivial projective representation of dimension
  ≤ 4 over any field of characteristic 0.
* Characteristic ℓ ∈ {2, 3, 7, 11, 23, 43, 463, 617, 1000231, 1000847, 1003003}: no non-trivial PGL(4, F) image (computed,
  exact); so no PSL(4,q), PSp(4,q), PSU(4,q) quotient for q a power of such ℓ.
* Every other characteristic: the rigid subcase is excluded (§2.3), the doubly non-rigid subcase is **open**; by the
  characteristic-0 result only finitely many ℓ can carry an image.

## 3. The B_n family test uniformly in n (question 3): not advanced

The two-parameter (n, k) engine (runs a·n + b together with the overlap offset k as a second symbolic parameter, region
splitting on linear inequalities in (n, k)) was **not built** this round; all time went to questions 1 and 2. The status is
unchanged from Rounds 40–41: the B_n families are determined for all n at caps 2n + 22 and 2n + 24 (R40, uniform symbolic
engine), at the family-test cap 2n + 26 only for n ≤ 30 (family of r1: 10n + 166 words, torus words only R_n and W_E,
x-runs of every length, so the run-length form of the bridge lemma is false there), the undirected closures of E(9)…E(17)
have nothing outside D (cap 2000), and σ-stability of the whole closure for all n ≥ 9 is **open** (no failing n is known; no
element of Ŝ(E(n)) ∖ D is known). Round 40's observation that the family test at cap L + 2 (where the engine is uniform)
gives the same outcome as at L + 4 for E(9), E(13), E(17) remains the most direct way in (lead 3).

## 4. Files and reproduction

* `experiments/round42_en_h4examples.py` — exact checks for the remarks to Theorem H (characteristic-3 example, BS(1,2)
  example, the bounds lcm(2^j − 1 : j ≤ n)); `python3 -B experiments/round42_en_h4examples.py` (1 s) → `results/round42_en_h4.txt`.
* `experiments/round42_en_c1rigid.py` — exact CRT norms for the rigid subcase (§2.3), derived from R40's
  `round40_en_pgl4modp.py`; `python3 -B experiments/round42_en_c1rigid.py` (12 s).
* `experiments/round42_en_c1pi.py` — the π-coordinates and the double cover (§2.2) over F_1005313 for all 4,200 data;
  `python3 -B experiments/round42_en_c1pi.py 1`.
* `experiments/round42_en_c1gb.py` — the Gröbner computations of §2.4 (needs Singular; work files in `$EN42`), e.g.
  `EN42=/tmp/w nice -n 10 python3 -B experiments/round42_en_c1gb.py char0 I --cdiag` for I = 0, …, 7 (2.5–7 min each on
  the shared machine), `char0 I` and `char0 0 --newton` (second formulations), `small L` for L = 2, 3, 7, 11, 23, 43
  (13 min for L = 2, ≤ 2 min otherwise), `fp 463 617 1000231 1000847 1003003`, `sanity 1000231`, `orbits`; `zgb I`
  (Gröbner basis over ℤ) is prepared but was not run.
* `experiments/round42_en_c1psl2.py` — the PSL(2) norm (§2.5); `python3 -B experiments/round42_en_c1psl2.py` (1 s).
* `results/round42_en_c1.txt` — outputs of all of the above for C1; `results/round42_en_h4.txt` — H₄ checks.
* `certificates/round42_en_c1sing.txt.gz` — the Singular input files of the characteristic-0 and small-characteristic runs
  (exactly what was run; each prints `UNIT` when the ideal is (1)).

## 5. Leads for Round 43

1. **C1 type (4,4,8) in every characteristic.** Characteristic 0 is closed (§2.4), so only finitely many characteristics
   can still carry an image (doubly non-rigid subcase, primes outside the table of §2.4); they must be found. Routes:
   (a) per Galois orbit, an explicit certificate 1 = Σcᵢfᵢ over ℚ(ζ₇₇) (Singular `lift`, ideally in the faster C-diagonal
   encoding) whose denominators bound the exceptional primes, each then checked with `small ℓ`; or a Gröbner basis over ℤ
   with ζ₇₇ as a variable (`zgb I`) giving I ∩ ℤ = (d); (b) the R41 method one dimension up: on the plane Π_D of §2.2 the
   torus-invariant form of the g-relation (the four diagonal conditions of §2.4 (iv) are not enough for every datum, so
   invariant combinations of the off-diagonal entries must be added) consists of rational functions on a double cover of
   P²; resultants and a norm per orbit give integers whose gcd decides every characteristic. Either completes "C1 has no non-trivial PGL(4, F) image for
   any field F" (then PSL(4,q), PSp(4,q), PSU(4,q) are not quotients of C1), or isolates finitely many characteristics in
   which an image must be constructed and tested against C1. (Heuristic remark: in characteristic ℓ > 0 every image is
   finite and perfect; with no PSL(2) images (§2.5), Aschbacher's theorem and the tables of Bray–Holt–Roney-Dougal should
   leave only PSL(4,q), PSp(4,q), PSU(4,q) in their natural representations, the other candidates having order prime to
   77 — to be checked; it would make the open part a question about these three families only.)
2. **H₄ after Theorem H.** Linear representations cannot show ord q = ∞ (over any field), so the question "is q of
   infinite order?" needs a non-linear argument (rewriting/automatic structure, an action on a tree or a CAT(0) complex,
   small cancellation over the HNN structure t q t⁻¹ = q², t = p²), or else a proof that q has finite order (Theorem H says
   that in every finite quotient q has odd order dividing lcm(2^j − 1 : j ≤ d) for d the dimension of any faithful
   representation of the quotient; a word proof of q^m = 1 for such an m would close the case).
3. **B_n family test.** Prove that the family test at cap L + 2 (where R40's engine is uniform in n) decides the same as at
   L + 4 (identical outcomes for E(9), E(13), E(17)), or add the overlap offset k as a second parameter to
   `round40_en_bnsym.py`; then run the engine on the whole closure for σ-stability for all n ≥ 9.
