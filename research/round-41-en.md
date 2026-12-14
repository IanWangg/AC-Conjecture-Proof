# Round 41, track `en`: C1 types (4,6,8) and (6,4,8) in every characteristic; H₄ in dimension ≤ 6; the family test

**No disproof is claimed.** Nothing here shows that a balanced presentation of the trivial group is not AC-trivial. The C1
results concern C1's finite images (whether C1 is a candidate at all), not an AC invariant.

Labels: **Lean** (theorem name), **proved** (argument written here), **computed** (exact computation; reproduction command and
a second check named), **conjectured**, **heuristic**, **external** (literature), **open**.

Notation as in [Round 40 en](round-40-en.md) §3: C1 = (x⁴yx⁻³y, xy⁷xy⁻⁴); every non-trivial ρ from C1's group to PGL(4, F)
(F any field) factors through T1 = ⟨a, c ∣ a⁷, c¹¹, (ac)², (c⁻⁴a²)²⟩ with absolutely irreducible image, and Scott's bound
leaves the types (dim C(a), dim C(c), dim C(ac)) ∈ {(4,4,10), (4,6,8), (6,4,8), (4,4,8)} (R40, proved). Type (4,4,10) is
excluded in every characteristic (R40). Lifts are normalised by a⁷ = 1 and s² = 1 for s = ac (eigenvalues (1,1,−1,−1); s
unipotent of Jordan type (2,2) in characteristic 2); c = μ·(11th roots of unity) with μ⁴ fixed by det s = 1. ζ = ζ₆₁₆.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Types (4,6,8) and (6,4,8) are excluded in every characteristic.** For every field F there is no homomorphism T1 → PGL(4, F) with absolutely irreducible image of type (4,6,8) or (6,4,8). With R40's type (4,4,10): **every irreducible PGL(4) image of C1 (in particular every image in PSL(4,q), PSp(4,q), PSU(4,q) through the natural projective representation) would have type (4,4,8)** | proved (§2), resting on exact computations (§2.3–2.6; second checks named there) and on external theorems (Dettweiler–Reiter, Scott, linear rigidity) |
| 2 | R40's local-data counts were 11-fold redundant: the 69,300 and 138,600 data of type (4,6,8), (6,4,8) are 6,300 and 12,600 distinct eigenvalue data (105 and 216 Galois orbits under (ℤ/616)^×); R40's 1,540 + 4,620 "degenerate" data are 140 + 420 distinct data | computed (§2.2) |
| 3 | **The degenerate data are reducible in every characteristic**: each has a twist with λ = 1, i.e. eigenvalues α of a, γ of c, σ of s with αγ = σ and geometric multiplicities 1 + 2 + 2 = 5 > 4, which contradicts Scott's bound on V (no irreducible tuple) | proved (§2.2) |
| 4 | **Exact char-0 statement.** For all 6,160 + 12,180 non-degenerate data, all 8 Katz reductions are valid; the rigid tuple is built and verified exactly over F_p (explicit quotient: local data, a⁷ = s² = 1, c¹¹ = μ¹¹, absolute irreducibility; 49,280 + 97,440 (datum, choice) tuples at p = 1,073,734,201), and the 8 reductions give the same invariants. The invariants ε = tr([g², X]h) (g = c⁷a², X ∈ {a, c}, h ∈ {1, a, c, ac}) have exact Galois norms (CRT over 300 primes with a rigorous size bound, ≤ 430 bits); every orbit has a non-zero norm, so (c⁻⁴a²)² is never scalar in characteristic 0. This replaces R40's double-precision search | computed (§2.3; second check: an independent Python implementation over F_ℓ reproduces the norms mod 617 and 3697 on 6 orbits) |
| 5 | Characteristics ℓ ∤ 616: the gcd of the norms is 1 for 93 of 99 and 173 of 208 orbits; the other orbits leave ℓ = 23 (6 orbits, type (4,6,8)) and ℓ = 43, 197 (35 orbits, type (6,4,8)), which are decided directly in F_{23⁶}, F_{43²}, F_{197²}: every datum gives a verified absolutely irreducible tuple with (c⁻⁴a²)² not scalar | computed (§2.4) |
| 6 | Characteristics 2, 7, 11 (non-semisimple local data): all 1,575 / 180 / 140 (type (4,6,8)) and 3,150 / 120 / 420 (type (6,4,8)) characteristic-ℓ data are excluded, by a norm prime to ℓ through a reduction that stays valid mod P, by Scott's bound on V, or (42 + 20 data) by a new **rank-3 Scott argument**: ker(B̄₁B̄₂ + 1) ≅ ker(λA₁A₂ + 1) is 2-dimensional, so a "reducible rank-3" coincidence makes MC_λ(T_ℓ) reducible, contradicting Dettweiler–Reiter | proved (§2.5) + computed |
| 7 | **H₄: a new invariant, linear representations with ρ(q) not semisimple.** Any such representation in characteristic 0 proves that q has infinite order. **None exists in dimension ≤ 6**: for ρ: H₄ → GL_n(F), char F = 0, n ≤ 6, ρ(q) is semisimple, hence of finite odd order (dividing 105, 3255, 9765 for n ≤ 4, 5, 6). Method: Q = ρ(q) in Jordan form J, T = ρ(p²) in the linear space {T : TJ = J²T}, and X = ρ(p⁻¹q) of order 4 forces (det T)² = 1 on every subquotient invariant under J and ρ(p) (available when T has disjoint spectra on the two sides); unipotent ρ(q) is trivial in every dimension (flag argument with s = (p⁻¹q)², s² = 1) | proved for n ≤ 5 (§3; machine-checked by `round41_en_h4dim4.py`, `round41_en_h4dim5.py`); computed for n = 6 (`round41_en_h4auto.py`, automatic case split, Gröbner bases); n = 7: 36 of 39 types closed (computed), 3 open; open for n ≥ 8 |
| 8 | **Family test, question 1: not advanced.** The exact-cap theorems cannot justify a family-test cap for B_n: r1 and r2 fail P3 (computed for n = 9, 12, 20, 40: m = n + 3 resp. n, P₃ = |W| − 2 resp. |W| − 10; the same for all n is conjectured from the run structure), so Theorems 2 and 3 give caps ≥ L + 2n. The two-parameter engine and the σ-stability proof for the whole closure were not attempted | computed (§4) / open |
| 9 | Type (4,4,8) (spectral type (1111, 1111, 22), a two-parameter family, not reducible by middle convolution) | open (§2.7) |

## 1. What was asked

Decisive questions of the Round 41 plan for this track: (1) the family test beyond its cap and σ-stability for all n ≥ 9;
(2) C1 types (4,6,8) and (6,4,8) in every characteristic ℓ, their 6,160 degenerate data, then type (4,4,8); (3) H₄ beyond the
current bound. Question 2 is settled for the two rigid types (§2). Question 3: a new invariant, excluded in dimension ≤ 6 (§3).
Question 1 was not advanced beyond a negative remark (§4).

## 2. C1: types (4,6,8) and (6,4,8) in every characteristic

### 2.1 Set-up and external inputs

Type (4,6,8): a regular (4 distinct 7th roots of unity), c with a double eigenvalue γ (semisimple: rank(c − γ) = 2), s = ac of
type (1,1,−1,−1). Type (6,4,8): the double eigenvalue on a. Over any field K the following are used.

* **(DR) Dettweiler–Reiter's middle convolution** (external: M. Dettweiler, S. Reiter, *An algorithm of Katz and its
  application to the inverse Galois problem*, J. Symbolic Comput. 30 (2000) 761–798; stated over an arbitrary field). For
  A = (A₁, A₂) ∈ GL(V)² and λ ∈ K^×, B₁ = [[λA₁, λ(A₂ − 1)], [0, 1]], B₂ = [[1, 0], [A₁ − 1, λA₂]] act on V², the subspaces
  K = ker(A₁ − 1) ⊕ ker(A₂ − 1) and L = ker(B₁ − 1) ∩ ker(B₂ − 1) are invariant, and MC_λ(A) is the action on V²/(K + L).
  If A satisfies DR's conditions (*), (**) (true for irreducible tuples of dimension ≥ 2) and λ ≠ 1, then MC_λ(A) is
  irreducible iff A is (DR, Cor. 3.6), and MC_{1/λ}(MC_λ(A)) ≅ A.
* **(S) Scott's bound** (external: L. Scott, *Matrices and cohomology*, Ann. Math. 105 (1977)), any field: for g₁g₂g₃ = 1
  acting irreducibly and non-trivially on V, Σ dim ker(g_i − 1) ≤ dim V (applied to V itself), and, for an absolutely
  irreducible triple in GL_n (applied to End V), Σ dim C(g_i) ≤ n² + 2 (= 18 for n = 4).
* **(R) Linear rigidity**: an absolutely irreducible triple with Σ dim C(g_i) = n² + 2 is determined up to conjugation by
  the conjugacy classes of g₁, g₂, g₃, over any algebraically closed field (external: Katz, *Rigid local systems*, 1996, Thm
  1.1.2 over ℂ; Strambach–Völklein, J. reine angew. Math. 510 (1999) for arbitrary fields).
* **(Lev) Levelt**: an irreducible pair of 3×3 matrices whose quotient is a scalar times a pseudo-reflection is conjugate to
  a pair of companion matrices (external, as in R40 §3.2: Beukers–Heckman, Thm 3.5; the proof works over any algebraically
  closed field); such a pair is irreducible iff the two companion polynomials have no common root (Beukers–Heckman,
  §3, elementary and valid over any field; the "if" direction is the one used in §2.4–2.5, and the "only if"
  direction is re-proved in characteristic ℓ by (B′) in §2.5).

### 2.2 Data, reductions, degenerate data (computed; proved)

Program: `experiments/round41_en_c1norm.cpp` (C++). Data are exponent multisets mod 616. R40's enumeration lists each
eigenvalue datum of c 11 times (μ·ζ₁₁ʲ with the base shifted by −j); deduplicated there are **6,300** data of type (4,6,8)
(105 Galois orbits) and **12,600** of type (6,4,8) (216 orbits).

Katz reductions (8 per datum): ta an eigenvalue of a (type 468: any of the 4; type 648: the double one), tc₀ an eigenvalue of c
(468: the double one; 648: any of the 4), sgn = ±1 (the eigenvalue of s removed), tc = sgn·tc₀, λ = ta·tc. Rank-3 data
e1 = {λx/ta : x ≠ ta} and e2 = {λx/tc : x ∈ sgn·eig(c), x ≠ tc}, padded with 1's; Levelt pair A₁ = −comp(−1/e1)⁻¹,
A₂ = comp(e2); (B₁, B₂) = MC_{1/λ}(A₁, A₂); a = ta·B̄₁, c = tc₀·B̄₂ (as in R40's `pgl4rigid.py`, which used only 2 of the 8).

**Dimension formulas (proved, any field).** dim ker(A₁ − 1) = [1 ∈ e1], dim ker(A₂ − 1) = [1 ∈ e2] (companion matrices are
regular). For λ′ ≠ 1, (v, w) ∈ L iff v = λ′A₂w and λ′A₁A₂w = w, so L ≅ ker(λ′A₁A₂ − 1); A₁A₂ = −R with R = comp(p)⁻¹comp(e2)
(p = −1/e1) a pseudo-reflection (the companion matrices differ in one column) with special eigenvalue δ = ∏e2/∏p. Hence
dim L = 2 if τ = 1, 1 if τ = δ ≠ 1, 0 otherwise, τ = −1/λ′. A reduction is **valid** if λ ≠ 1, p ∩ e2 = ∅ and
dim K₁ + dim K₂ + dim L = 2 (quotient of dimension 4). Check (computed): these formulas reproduce exactly the rank-based
classification of the C++ program (`results/round41_en_c1.txt` §1 and §5: the same 8 failure signatures with the same counts).

Outcome: **6,160 + 12,180 data have all 8 reductions valid; 140 + 420 data (6 + 8 orbits; R40's 1,540 + 4,620) have none.**

**Degenerate data are reducible (proved).** Each of the 560 has a reduction with λ = 1, i.e. ta·tc₀ = sgn: eigenvalues
α = ta of a, γ = tc₀ of c, σ = sgn of s with αγ = σ and geometric multiplicities 1 + 2 + 2 (468) or 2 + 1 + 2 (648) = 5.
(S) applied to (a/α, c/γ, (s/σ)⁻¹) (product 1) requires a sum ≤ 4 for an irreducible tuple. The coincidence is an identity
among roots of unity, so it persists in every characteristic (with the characteristic-ℓ multiplicities, §2.5).

### 2.3 The invariants and their exact norms (computed)

**Invariants.** g = c⁷a² (= μ¹¹·c⁻⁴a²), ε_{X,h} = tr([g², X]·h) for X ∈ {a, c}, h ∈ {1, a, c, ac}. For an absolutely
irreducible tuple, g² is scalar iff [g², a] = [g², c] = 0, so a single ε ≠ 0 refutes the fourth relation of T1, in any
characteristic. Four of the eight vanish identically (traces of commutators, tr([g²,a]a) = 0, tr([g²,c]c) = 0) and
ε_{c,a} = −ε_{a,c}; three independent invariants remain.

**Lemma 1 (trace on V², proved).** On K₁ ⊕ K₂ ⊕ L (direct for λ′ ≠ 1) B₁ acts by (λ′, 1, 1) and B₂ by (1, λ′, 1). Hence
[G², B_X]·H (G = B₂⁷B₁², H the word of h) vanishes there, and tr_{V²}([G², B_X]H) = tr on the quotient. So
ε_{X,h} = (root of unity) · tr_{V²}([G², B_X]H), an explicit integral expression in the entries of the Levelt pair, valid over
every field in which the reduction is valid. ε is canonical (independent of the reduction), so the product over a Galois orbit
is the norm N_j(O) = N_{K^S/ℚ}(ε_j) (K = ℚ(ζ), S the stabiliser of the datum).

**Size bound (proved).** Companion matrices of cubics with roots of unity, and their inverses, have max-row-sum ≤ 4 in every
embedding, so ‖B₁‖, ‖B₂‖ ≤ 9 and |ε_{X,h}| ≤ 12·9^{19+|h|}; |N_j(O)| ≤ (12·9²¹)^{|O|} ≤ 2^{8,420} (|O| ≤ 120). 300 primes
p ≡ 1 (mod 616), p < 2³⁰, give a modulus of 8,999 bits; the recovered integers are also unchanged when 10 primes are dropped.

**Verification at one prime (computed).** `c1norm TYPE verify 1` builds the explicit quotient (complement of K + L, induced
matrices) for every datum and every valid reduction at p = 1,073,734,201 and checks: K + L invariant of dimension 2; a⁷ = 1,
s² = 1, c¹¹ = μ¹¹; the eigenvalue multiplicities of a, c, s as kernel dimensions (semisimple, right multiplicities);
absolute irreducibility (positive words of length ≤ 6 span M₄(F_p)); ε computed on the 4×4 quotient = ε via Lemma 1.
Result: 49,280 and 97,440 tuples, 0 failures, 0 mismatches, and the 8 reductions of each datum give identical invariants
(rigidity, observed).

**Norms (computed).** `c1norm TYPE norms 300 OUT` (110 s for both types) and `round41_en_c1crt.py`:

| type | non-degenerate orbits | an orbit with all norms 0 | gcd of the norms per orbit | largest |N| |
|---|---|---|---|---|
| (4,6,8) | 99 | none | 1: 93 orbits; 23: 2; 23³: 4 | 414 bits |
| (6,4,8) | 208 | none | 1: 173 orbits; 43: 14; 197: 14; 43²: 7 | 430 bits |

The exact norms are in `certificates/round41_en_c1norms.txt` (one line per orbit: representative, the 8 integers).

**Second check (computed, independent code).** `round41_en_c1charl.py TYPE ℓ REP --norms` (Python, own finite-field arithmetic,
explicit 4×4 quotient, traces taken directly with g = c⁷a²) reproduces N_j mod ℓ: ℓ = 617 on orbits 0, 19, 33 (type 468) and 0,
49, 57 (type 648), ℓ = 3697 on orbits 0, 19, 33 (type 468); all 8 residues agree in all 9 cases, including the zero residues
(617 divides N₃ for orbits 19 and 33).

**Characteristic 0 (proved from the computation).** Every non-degenerate orbit has some N_j ≠ 0, hence ε_j ≠ 0 and
(c⁻⁴a²)² is not scalar for the unique (R) irreducible tuple of every non-degenerate datum. With §2.2, no characteristic-0
tuple of type (4,6,8) or (6,4,8) satisfies the relations of T1. (R40 had this in double precision for 2 of the 8 reductions.)

### 2.4 Characteristics ℓ ∤ 616 (proved from the computation)

Let P | ℓ, ℓ ∤ 616. Reduction mod P is injective on 616th roots of unity, so every characteristic-ℓ datum (a, c, s semisimple
of finite order prime to ℓ) is the reduction of a characteristic-0 datum D with the same coincidence pattern. If D is
degenerate, §2.2 applies. Otherwise a reduction valid for D is valid mod P (validity is a pattern of coincidences, §2.2).
**Lemma 2 (reduction, proved).** Let O be the localisation of ℤ[ζ] at P and suppose the reduction is valid for D and mod P.
Let S = (K + L) ∩ O⁶ (saturated, rank 2) and Λ = O⁶/S, the image of O⁶ in the characteristic-0 quotient: a B-stable lattice
of rank 4. The reductions of K ∩ O⁶ and L ∩ O⁶ are K̄ and L̄ (same dimensions), K̄ ∩ L̄ = 0, so the reduction of S is K̄ + L̄
and Λ/PΛ ≅ F⁶/(K̄ + L̄), the characteristic-ℓ MC model. Hence the characteristic-ℓ model is the reduction of an integral
form of T_D: its characteristic polynomials and traces are the reductions, and rank(ḡ − ᾱ) ≤ rank(g − α) for every element
g of the tuple and eigenvalue α.

**Going down:** the characteristic-ℓ MC of the reduced Levelt pair is irreducible (DR, λ ≠ 1) of dimension 4. By Lemma 2 each
of ā, c̄, s̄ has dim C at least its characteristic-0 value (C(g) is the kernel of ad g on End Λ, an integral matrix, and the
rank of a matrix can only drop under reduction), and the three values already sum to 18 = n² + 2, Scott's maximum for an
irreducible triple; so all are equal and the reduced
tuple has exactly the local data (conjugacy classes) of the characteristic-ℓ datum. By (R) it is the unique irreducible tuple
T_ℓ with that datum, and by Lemma 1 its invariants are the reductions of ε_j(D). If ℓ ∤ N_j(O) for some j then ε_j(D) ∉ P for
every P | ℓ, so T_ℓ fails the relation. (For ℓ ∤ 616 everything is semisimple and Lemma 2 is only needed for the traces.)

This covers every ℓ ∤ 616 for the 266 orbits with gcd 1, and every ℓ ∉ {23} resp. {43, 197} for the others. For these 41
(orbit, ℓ) pairs the tuples were built directly in F_q (q = 23⁶, 43², 197²; 43² ≡ 197² ≡ 1 mod 616, so PSU(4, ℓ) would have
been possible) by `round41_en_c1charl.py` (run over all members of each orbit, which covers every P | ℓ): every datum gives a
tuple with verified local data and absolute irreducibility, and (c⁻⁴a²)² is never scalar (`results/round41_en_c1.txt` §4:
41 lines, 0 hits).

### 2.5 Characteristics 2, 7 and 11 (proved from the computation)

Here a (ℓ = 7), c (ℓ = 11) or s (ℓ = 2) is non-semisimple; the Jordan type is forced by the type (dim C = 4: one block per
eigenvalue; dim C = 6 at a single eigenvalue: (3,1); s in characteristic 2: (2,2)). With z the image of ζ (order m = 77, 88,
56), characteristic-ℓ data are reductions e ↦ e mod m of characteristic-0 data (Teichmüller lifts). `round41_en_c1small.py`
classifies every characteristic-ℓ datum:

* **(A) norm**: a lift D and a reduction valid for D and valid mod P (λ ≢ 1, Levelt irreducibility and the dimension
  formulas evaluated mod m), with ℓ ∤ N_j(O(D)) for some j. Going down as in §2.4 (Lemma 2 and Scott fix the Jordan types,
  e.g. ā = J₄(1) for ℓ = 7 in type (4,6,8), c̄ = μ̄·(J₃ ⊕ J₁) for ℓ = 11): the reduced model is T_ℓ by (R), and
  ε_j(T_ℓ) ≡ ε_j(D) ≢ 0.
* **(B) Scott on V**: α·γ = σ (mod P) with characteristic-ℓ geometric multiplicities summing to 5.
* **(B′) MC + Scott in rank 3 (proved here).** Suppose a lift has a reduction with λ ≢ ±1 (mod P), ℓ ≠ 2, and x ∈ e1, y ∈ e2
  with xy ≡ −1. If T_ℓ were irreducible, MC_λ of its twist would be irreducible (DR) of dimension 8 − 3 − 2 = 3 (the
  kernels of a/ta − 1 and c′/tc − 1 have total dimension 1 + 2 or 2 + 1, and L ≅ ker(sgn·s − 1) dimension 2). Its first two
  matrices have the characteristic polynomials with
  roots e1, e2 (V² modulo K + L, where B₁, B₂ act by known scalars). For λ ≠ −1 a direct computation gives
  ker(B₁B₂ + 1) ≅ ker(λA₁A₂ + 1) = ker(sgn·s + 1), of dimension 2, and −1 is not an eigenvalue on K + L (λ ≠ −1, ℓ ≠ 2), so
  B̄₁B̄₂ has a 2-dimensional (−1)-eigenspace. Then (S) for (B̄₁/x, B̄₂/y, xy(B̄₁B̄₂)⁻¹) gives 1 + 1 + 2 = 4 > 3: reducible,
  a contradiction. (In characteristic 0 this is the "only if" half of Levelt's irreducibility criterion.)

| type | characteristic | data | (A) norm | (B) Scott | (B′) MC + Scott | open |
|---|---|---|---|---|---|---|
| (4,6,8) | 2 | 1,575 | 1,505 | 70 | 0 | 0 |
| (4,6,8) | 7 | 180 | 170 | 10 | 0 | 0 |
| (4,6,8) | 11 | 140 | 70 | 28 | 42 | 0 |
| (6,4,8) | 2 | 3,150 | 2,940 | 210 | 0 | 0 |
| (6,4,8) | 7 | 120 | 80 | 20 | 20 | 0 |
| (6,4,8) | 11 | 420 | 378 | 42 | 0 | 0 |

(The 42 + 20 data of (B′) are exactly those where every lift and every reduction is "reducible rank-3" mod P; checked with
`diag`-style output in the scratch run, one class each: 45 resp. 105 lifts, all 8 reductions reducible mod P.)

### 2.6 Conclusion for C1 (proved, modulo the external theorems of §2.1)

§2.2–2.5 give result 1: no field carries an irreducible PGL(4) image of T1 of type (4,6,8) or (6,4,8). With R40 §3.2, the
only type left in PGL(4) is (4,4,8). Points a reader should check: the size bound (§2.3), Lemma 1, the dimension formulas and
(B′) (all short linear algebra written above), and that DR's Cor. 3.6 is stated over an arbitrary field.

### 2.7 Type (4,4,8): what remains (open)

a and c regular, s with two 2-dimensional eigenspaces; Σ dim C = 16, so the irreducible tuples with fixed local data form a
2-dimensional family, and no middle convolution lowers the rank (the reduction count is 3 + 3 + 2 − 4 = 4). A workable
parametrisation: in an eigenbasis of a, s = 2P − 1 with P = UVᵀ a rank-2 projection, c = a⁻¹s, and by the matrix determinant
lemma the spectrum of c is the zero set of det(1 − 2Vᵀ(xa + 1)⁻¹U), a 2×2 determinant of rational functions with poles at
−1/α_i. Modulo the torus this leaves 2 parameters per datum (about 4,200 distinct data, 46,200 in R40's counting); the
relation [g², a] = [g², c] = 0 then has to be shown inconsistent (an elimination over ℚ(ζ₆₁₆) per orbit, with norms as in §2.3
for the characteristics). Not attempted.

## 3. H₄: representations with ρ(q) not semisimple (question 3)

H₄ = ⟨p, q ∣ p²qp⁻² = q², (p⁻¹q)⁴⟩; the open question is whether q has finite order (R35: if ord q = ∞, u′ cannot close level 4
by any coordinate-route argument).

**New invariant (proved).** If ρ: H₄ → GL_n(F), char F = 0, has ρ(q) not semisimple, then q has infinite order: ρ(q) is
conjugate to ρ(q)², so its eigenvalues are roots of unity, and its unipotent part ≠ 1 has infinite order. (Finite quotients and
solvable quotients can never show this, R35; linear representations can.)

**Dimension ≤ 3 is impossible (proved).** Put t = p², q′ = pqp⁻¹, s = t⁻¹q′q = (p⁻¹q)², so s² = 1, tqt⁻¹ = q², tq′t⁻¹ = q′².
(i) In dimension ≤ 3 a non-semisimple ρ(q) is unipotent: its spectrum is a multiset of odd-order roots of unity closed under
squaring with a repeated value, and in dimension 3 the only such multiset is {1,1,1} (an orbit of squaring of size ≥ 2 uses
distinct values, and {1,1,λ} would need λ² = λ). (ii) Let ρ(q) = exp N, ρ(q′) = exp N′ be unipotent. Ad(T)N = 2N and
Ad(T)N′ = 2N′ (T = ρ(t)), so N, N′ lie in the 2-eigenspace of Ad(T_s) and generate a Lie algebra inside ⊕_{k≥1} g_{2^k}(T_s),
hence nilpotent; U = exp of it is unipotent and normalised by T. On the graded pieces of the U-fixed-point flag (preserved by
T) U acts trivially, so S = ρ(s) = T⁻¹·(element of U) acts as T⁻¹; S² = 1 forces T² = 1 on every graded piece, so every
eigenvalue of T is ±1 and Ad(T) cannot have the eigenvalue 2: N = 0. So in every representation where ρ(q) is unipotent,
ρ(q) = 1 (any dimension), and in dimension ≤ 3 ρ(q) is semisimple. (This extends R35's dimension-2 statement.)

**Jordan types (proved; enumeration computed).** Q = ρ(q) is conjugate to Q² (by ρ(p²)), so its spectrum is a multiset closed
under squaring: every eigenvalue is a root of unity of odd order m whose squaring orbit (of size ord_m 2) lies in the spectrum,
and, since squaring preserves Jordan block sizes in characteristic 0 ((μ + N)² = μ² + N(2μ + N)), the Jordan partition is
constant on squaring orbits. In dimension ≤ 4, m ∈ {1, 3, 5, 7, 15}, and a non-semisimple Q that is not unipotent has type
(A) J₂(1) ⊕ (ω) ⊕ (ω²) or (B) J₂(ω) ⊕ J₂(ω²), ω = e^{2πi/3}; in dimension ≤ 3 every non-semisimple type is unipotent.
(`experiments/round41_en_h4dim4.py`, part (0), enumerates all types closed under squaring and confirms this list.)

**Dimension 4 (proved).** Take Q = J in Jordan form, P = ρ(p), T = P², X = P⁻¹J = ρ(p⁻¹q); then TJ = J²T and X⁴ = 1. Two facts:
(a) P commutes with T, so P preserves every sum of generalised eigenspaces of T; (b) on a subquotient Y invariant under J and
P, X_Y = P_Y⁻¹J_Y has X_Y⁴ = 1, so (det T_Y)² = (det J_Y)⁴; for dim Y = 1 and J_Y = 1 this reads T_Y² = 1. Also TJ = J²T makes
T map the generalised μ-eigenspace of J into the generalised √μ-eigenspace (√μ the odd-order square root).

* Type (A), basis e₁, e₂ (Je₂ = e₁ + e₂), e₃ (eigenvalue ω), e₄ (ω²). Then T = [[2d, b], [0, d]] ⊕ [[0, f], [g, 0]] with
  d, f, g ≠ 0 (on the J₂(1) block, TN = 2NT), with spectrum 2d, d, ±s, s² = fg. The subspaces ⟨e₁⟩ and U = ⟨e₁, e₃, e₄⟩ are
  J- and T-invariant; J = 1, T = 2d on ⟨e₁⟩ and J = 1, T = d on V/U.
  (i) If fg ≠ d², then d is not an eigenvalue of T|U, so U is the sum of the generalised eigenspaces of T for the eigenvalues
  ≠ d, P-invariant by (a), and (b) on V/U gives d² = 1. (ii) If fg ≠ 4d², then 2d is a simple eigenvalue of T with eigenvector
  e₁, so ⟨e₁⟩ is P-invariant and (b) gives 4d² = 1. For fg ∉ {d², 4d²}, (i) and (ii) contradict each other. If fg = d²: (ii)
  gives 4d² = 1, and (b) on V/⟨e₁⟩ (det J = 1, det T = −d·fg = −d³) gives d⁶ = 1, a contradiction. If fg = 4d²: (i) gives
  d² = 1, and (b) on U (det J = 1, det T = −2d·fg = −8d³) gives 64d⁶ = 1, a contradiction.
* Type (B), basis e₁, e₂ (Je₂ = e₁ + ωe₂), e₃, e₄ (Je₄ = e₃ + ω²e₄). T swaps the blocks: Te₁ = 2ω²d·e₃, Te₂ = b·e₃ + d·e₄,
  Te₃ = 2ωd′·e₁, Te₄ = b′·e₁ + d′·e₂, d, d′ ≠ 0. U = ⟨e₁, e₃⟩ is J- and T-invariant; T|U has characteristic polynomial
  x² − 4dd′ and T on V/U has x² − dd′ (resultant 9(dd′)² ≠ 0), so U is a sum of generalised eigenspaces of T and is
  P-invariant. det J = 1 on U and on V/U, so (b) gives (4dd′)² = 1 and (dd′)² = 1, a contradiction.

**Dimension 5 (proved; case analysis machine-checked).** Up to Galois conjugation the non-semisimple, non-unipotent types are
(5a) 1 ⊕ J₂(ω) ⊕ J₂(ω²), (5b) J₂(1) ⊕ (ζ₇, ζ₇², ζ₇⁴) (two Galois classes), (5c) J₂(1) ⊕ 1 ⊕ ω ⊕ ω², (5d) J₃(1) ⊕ ω ⊕ ω².
The same two facts finish each of them; in every case the subspaces are spanned by basis vectors, invariant under J and T,
and P-invariant because the spectra of T on them and on the quotient are disjoint in that case.
* (5a): T = (c) ⊕ (the type-B family), spectrum c, ±2r, ±r (r² = dd′). If c² ∉ {r², 4r²}: ⟨e₁, e₃⟩ gives 16r⁴ = 1 and
  V/⟨e₀, e₁, e₃⟩ gives r⁴ = 1. If c² = r²: ⟨e₁, e₃⟩ and its quotient give 16r⁴ = 1 and c²r⁴ = r⁶ = 1. If c² = 4r²: ⟨e₀, e₁, e₃⟩
  gives 16c²r⁴ = 64r⁶ = 1 and its quotient r⁴ = 1. Contradiction each time.
* (5b): T = [[2d, b], [0, d]] ⊕ (a 3-cycle e_ζ → e_{ζ⁴} → e_{ζ²} → e_ζ with product k), spectrum 2d, d and the cube roots of k.
  Generic: ⟨e₁⟩ gives 4d² = 1 and V/⟨e₁, e_ζ, e_{ζ²}, e_{ζ⁴}⟩ gives d² = 1. If d³ = k: ⟨e₁⟩ and V/⟨e₁⟩ (det T = dk = d⁴) give
  4d² = 1, d⁸ = 1. If 8d³ = k: the 4-dimensional subspace (det T = 2dk = 16d⁴) and its quotient give 256d⁸ = 1, d² = 1.
* (5c): T(e₁) = 2e·e₁, T(e₂) ∈ e·e₂ + ⟨e₁, e₀⟩, T(e₀) ∈ i·e₀ + ⟨e₁⟩, T = [[0, f], [g, 0]] on ⟨e_ω, e_ω²⟩; spectrum 2e, e, i, ±s
  (s² = fg). Eleven cases (generic; i = 2e or i = e, each with fg ∈ {e², 4e², other}; i ∉ {2e, e} with fg = 4e², split by
  i = −2e; i ∉ {2e, e} with fg = e², split by i = −e), each closed by two of ⟨e₁⟩, ⟨e₁, e₀⟩, ⟨e₁, e_ω, e_ω²⟩, ⟨e₁, e₀, e_ω, e_ω²⟩ and their quotients (e.g. generic: 4e² = 1 and e² = 1;
  i = 2e, fg = e²: (2e·i)² = 16e⁴ = 1 on ⟨e₁, e₀⟩ and (e·fg)² = e⁶ = 1 on the quotient).
* (5d): T upper triangular on J₃(1) with diagonal 4e, 2e, e, and [[0, f], [g, 0]]; spectrum 4e, 2e, e, ±s. Generic: ⟨e₁⟩ gives
  16e² = 1 and V/⟨e₁, e₂, e_ω, e_ω²⟩ gives e² = 1. fg = 16e²: e² = 1 and ⟨e₁, e_ω, e_ω²⟩ gives 4096e⁶ = 1. fg = e²: 16e² = 1
  and V/⟨e₁⟩ (det T = −2e²·fg = −2e⁴) gives 4e⁸ = 1.

`experiments/round41_en_h4dim5.py` checks every ingredient exactly: the intertwiner families (the family satisfies TJ = J²T
in ℚ(ζ₂₁), and the 25×25 coefficient matrix has rank 25 − #parameters modulo a prime of ℤ[ζ₂₁] over 43, so the family is the
whole space), invariance, characteristic polynomials and determinants, P-invariance in each case (the ideal generated by the
case equations, the resultant of the two characteristic polynomials and 1 − t·(non-zero quantities) is (1)), and the
contradiction (Gröbner basis [1]); it re-checks types A and B of dimension 4 the same way (104 checks, ALL CHECKS PASSED).

**Dimension 6 (computed).** `experiments/round41_en_h4auto.py` automates the method: it enumerates the types, solves and
verifies the intertwiner family as above (prime p ≡ 1 mod M near 10⁶), lists the coordinate subspaces invariant under J and
every T of the family (det J = 1 on each and on its quotient, checked: they consist of whole squaring orbits, so (b) reads
(det T)² = 1), and runs a case split (DPLL) on the irreducible factors of the resultants (each zero or non-zero),
closing a branch when the ideal (zero factors, Φ_M(z), the determinant equations of the subspaces whose resultant factors are
all non-zero, 1 − t·det T·∏ non-zero factors) is (1). It re-derives dimensions 4 and 5 without the hand-made case lists
(7 types, all closed) and closes 14 of the 18 types of dimension 6 directly. The 4 others have an eigenvalue with two Jordan
blocks of the same size, so T may mix the blocks; for them a 2×2 matrix M attached to T is brought to diagonal or Jordan form
by a GL₂ inside the centraliser C(J) of J (conjugating ρ by an element of C(J) keeps Q = J): M = T on V₁ = ⟨e₀, e₀′⟩ for
1 ⊕ 1 ⊕ J₂(ω) ⊕ J₂(ω²); for J₂(1) ⊕ ω ⊕ ω ⊕ ω² ⊕ ω², first T: V_ω → V_ω² is made the identity by GL(V_ω) × GL(V_ω²), then
M = T: V_ω² → V_ω; M = T on V₁/ker N (conjugation by diag(A, A) on the two J₂(1) blocks) for J₂(1) ⊕ J₂(1) ⊕ ω ⊕ ω²;
M = T on ker N/⟨e₁⟩ = ⟨ē₀, ē₀′⟩ for J₂(1) ⊕ 1 ⊕ 1 ⊕ ω ⊕ ω². Both normal forms of each type are closed (the script checks that
each normal-form family is the whole slice of the intertwiner space). Result: `round41_en_h4auto.py 4 5 6 --normal` prints 29
PASS lines and ALL TYPES PASSED (about 50 s).

**Theorem.** Let ρ: H₄ → GL_n(F), char F = 0. If n ≤ 5, ρ(q) is semisimple (**proved**: hand proof above, machine-checked).
If n = 6, ρ(q) is semisimple (**computed**: the automatic case analysis, resting on the proved facts (a), (b), the type
enumeration and the normal forms). Hence ρ(q) has finite odd order, dividing 105, 3255, 9765 for n ≤ 4, 5, 6 (the lcm of the
odd m with ord_m 2 ≤ n), and linear representations of dimension ≤ 6 cannot show ord q = ∞. Independent check: the
numerical search of §3.1 (different formulation: X diagonal, Q unknown) found no solution in dimension 4 (heuristic).

**Dimension 7 (computed, partial).** `round41_en_h4auto.py 7 --normal --per-type-timeout=150` (about 16 minutes; normal forms
of the same kind for the 10 dimension-7 types (8 up to Galois conjugation) with two or three equal Jordan blocks at one
eigenvalue, 3×3 Jordan forms where
three 1-blocks occur): of the 39 types (25 up to Galois conjugation) 36 are closed; for 3 types, 1 ⊕ 1 ⊕ 1 ⊕ J₂(ω) ⊕ J₂(ω²),
J₂(1) ⊕ J₂(1) ⊕ 1 ⊕ ω ⊕ ω² and J₂(1) ⊕ 1 ⊕ 1 ⊕ 1 ⊕ ω ⊕ ω², some normal form did not finish within 150 s (the case split
grows with the number of coincidence factors). No branch was found open, but these 3 types are **open**.

**What remains (open).** The 3 types of dimension 7 above and all dimensions ≥ 8. A uniform proof, for instance from the
Jordan block of J at an eigenvalue (T-eigenvalues τ, 2τ, … along it, forced to ±μ² on 1-dimensional subquotients), would
settle all dimensions.

**Earlier attempts this round (superseded).** `experiments/round41_en_h4rep.py` writes Singular files for the formulation
X = diag(i^e) (10 classes of e), unknown Q, X⁻¹QX⁻¹Q = Q²X⁻¹QX⁻¹, power sums and saturation by m(Q); the first case did not
finish in 2 minutes. The numerical search (§3.1) found nothing, as the theorem now explains.

### 3.1 Numerical outcome (heuristic; consistent with the theorem)

`round41_en_h4num.py 3 1` (3 Levenberg–Marquardt starts for each of the 20 cases, 200 iterations, about 40 s): no residual below
10⁻⁸; the smallest residuals were of order 10⁻³–10⁻² (in cases A with e = (0,0,1,3), (0,1,2,3), (0,0,1,2), (0,0,2,3) and B with
e = (0,1,2,3)), the others 0.5–3. `round41_en_h4focus.py` (12 starts × 1,500 iterations on the four best cases): best residuals
1.3·10⁻³–2.2·10⁻³ (A) and 3.1·10⁻⁴ (B), always with max|Q_ij| ≈ 50–380 and cond Q ≈ 2·10³–1.5·10⁵, i.e. minimising sequences
escaping to infinity rather than solutions. Outputs: `results/round41_en_h4.txt`.

## 4. Question 1: the family test and σ-stability (not advanced)

* The planned two-parameter symbolic engine (run lengths a·n + b·k + c over polygonal (n, k)-regions with region splitting)
  was not built, and σ-stability of the whole E(n) closure for all n ≥ 9 remains **open** (computed for n = 9…17 in R40).
* **A negative remark (computed).** The piece theorems that make families exact (R39 Theorem 2, R40 Theorem 3) cannot justify
  any family-test cap for the bridge B_n uniformly in n: r1 = x^{n−1}yx^{2−n}y³xy³xy⁻¹x⁻¹y⁻³ has m = n + 3, P₃ = |r1| − 2, and
  r2 has m = n, P₃ = |r2| − 10 (n = 9, 12, 20, 40; `round40_exact_p3caps.analyse`), so P3 fails and the caps max(|s|, |s′|) + E
  are at least L + 2n. A proof that the test at L + 2 decides the B_n families must therefore use the run structure (the
  linear families at L + 4 all pass through W_E by a one-letter overlap with the run X^{n−2}, R40 §1.6), not piece bounds.
* What remains for E(n) (precise): (i) at the family-test cap L + 4 the B_n families are known only for n ≤ 30 (torus words
  R_n and W_E); (ii) the σ-equivariance of the corrected closures is computed for n = 9…16 (17 undirected), not proved;
  (iii) even both would only give the bridge statement inside the Round 37 bounds, not finiteness of Ŝ(E(n)).

## 5. Files

* `research/round-41-en.md` (this report).
* Programs: `experiments/round41_en_c1norm.cpp` (C1 engine: classify / verify / norms), `round41_en_c1crt.py` (CRT, exact
  norms, gcds, `--summary`, `--modcheck`), `round41_en_c1charl.py` (independent characteristic-ℓ construction and check,
  `--norms`), `round41_en_c1small.py` (characteristics 2, 7, 11), `round41_en_h4dim4.py` (H₄: Jordan types, exact checks
  for dimension 4, list of the types of dimensions 5 and 6), `round41_en_h4dim5.py` (H₄: machine check of the dimension-5
  case analysis, and of dimension 4 again), `round41_en_h4auto.py` (H₄: automatic case analysis, dimensions 4–7, normal forms
  for dimension 6), `round41_en_h4rep.py` (Singular generator, abandoned), `round41_en_h4num.py` and `round41_en_h4focus.py`
  (numerical search, heuristic).
* Results: `results/round41_en_c1.txt` (all C1 outputs: classification, verification, CRT summary, characteristic-ℓ checks,
  small characteristics, cross-checks), `results/round41_en_h4.txt` (H₄: outputs of `round41_en_h4dim4.py`,
  `round41_en_h4dim5.py`, `round41_en_h4auto.py`, the numerical runs).
* Certificates: `certificates/round41_en_c1norms.txt` (exact norms of the invariants, one line per Galois orbit; any line can
  be rechecked modulo a prime ℓ ≡ 1 mod 616 with `round41_en_c1charl.py TYPE ℓ REP --norms`).
* No Lean file this round.

Reproduction (work directory WD, about 3 minutes in total):
```
g++ -O2 -march=native -std=c++17 -o WD/c1norm experiments/round41_en_c1norm.cpp
WD/c1norm 468 classify; WD/c1norm 648 classify
WD/c1norm 468 verify 1; WD/c1norm 648 verify 1                           # 25 s + 50 s
WD/c1norm 468 norms 300 WD/norms468.txt; WD/c1norm 648 norms 300 WD/norms648.txt   # 110 s
python3 -B experiments/round41_en_c1crt.py --summary=WD/orbsum.txt WD/norms468.txt WD/norms648.txt
python3 -B experiments/round41_en_c1charl.py 648 43 88 88 0 352 64 120 232 288       # one of the 41 direct checks
python3 -B experiments/round41_en_c1small.py WD/orbsum.txt
python3 -B experiments/round41_en_c1crt.py --modcheck=617:0,19,33 WD/norms468.txt    # vs
python3 -B experiments/round41_en_c1charl.py 468 617 0 88 176 352 252 252 308 420 --norms
python3 -B experiments/round41_en_h4dim4.py                                       # H4, dimension <= 4: ALL CHECKS PASSED
python3 -B experiments/round41_en_h4dim5.py                                       # H4, dimension 5 (and 4): ALL CHECKS PASSED
python3 -B experiments/round41_en_h4auto.py 4 5 6 --normal                        # H4, dimensions 4-6: ALL TYPES PASSED (50 s)
python3 -B experiments/round41_en_h4auto.py 7 --normal --per-type-timeout=150     # H4, dimension 7: 36 of 39 types (16 min)
```

## 6. Leads for Round 42

1. **C1 type (4,4,8)**, the last PGL(4) type: parametrise the 2-dimensional family (§2.7), eliminate the relation
   [g², a] = [g², c] = 0 per Galois orbit over F_p for p ≡ 1 (mod 616) and take norms of the resulting resultants as in §2.3;
   characteristics 2, 7, 11 as in §2.5. If it is empty too, C1 has no image in PSL(4,q), PSp(4,q), PSU(4,q) for any q.
2. **H₄ in all dimensions**: turn the subquotient-determinant method of §3 into a uniform lemma (Q in Jordan form,
   T = ρ(p²) in {T : TJ = J²T}, (det T)² = 1 on subquotients invariant under J and ρ(p)), or extend `round41_en_h4auto.py`
   (automatic centraliser normal forms, a better branching order for the 3 open types of dimension 7, then dimension 8).
   Either all dimensions fall (then no characteristic-0 linear
   representation can show ord q = ∞, and that route to H₄ is closed), or a branch that stays open yields an explicit
   non-semisimple representation, an exact certificate that ord q = ∞.
3. **The B_n family test at L + 4 uniformly in n**: extend `round40_en_bnsym.py` by the overlap offset k as a second parameter
   (run lengths a·n + b·k + c over polygonal regions, splitting on undetermined signs); the torus test (Lemma B) is affine in
   (n, k) and is decided at the vertices of each region. Then the whole closure.
