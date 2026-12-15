# Round 43, track `en`: C1 type (4,4,8) chart by chart, the B_n family test at cap 2n+26 for all n, H₄

No disproof is claimed. Labels: Lean / proved / computed (reproduction command + independent second check) /
conjectured / heuristic / external / open. Programs: `experiments/round43_en_*`, outputs `results/round43_en_*`,
certificates `certificates/round43_en_*`.

## 0. Results

| # | statement | label |
|---|---|---|
| 1 | **Chart lemma for C1 type (4,4,8).** For a type-(4,4,8) tuple (C diagonal regular, S = AC = τ(2P − 1), P = UW a rank-2 idempotent, WU = I₂) with ⟨A, C⟩ irreducible, every row of U is non-zero, and up to the torus × GL₂ action U is one of 12 normal forms (charts A1 (one parameter x), A2, B_{ij}{g,p,s} (9), C). In each chart WU = I₂ is solved by an integral unimodular substitution, so the chart system has the same solutions over every ring. | proved (§1.1) |
| 2 | **Certificates over ℚ(ζ₇₇) for 11 of the 12 charts, all 8 Galois orbits** (88 chart systems, two monomial orders each, 176 certificates 1 = Σ Tᵢfᵢ, exact identity checked by Singular in the ring with minpoly Φ₇₇). The primes dividing both denominators (per chart and orbit) lie in {2, 3, 7, 11, 23, 67, 89, 197, 397, 419, 857}. | computed (§1.2); second check: an independent program (own parser, own derivation of the equations) confirms all 176 certificates modulo p = 1000231 at all 60 primitive 77th roots (§1.3) |
| 3 | **The six new primes are excluded**: no type-(4,4,8) tuple in characteristics 67, 89, 197, 397, 419, 857. | computed (§1.4; two encodings: all 12 charts over F_ℓ(ζ₇₇), and R42's full system without charts) |
| 4 | **C1 in PGL(4), Theorem 1.4: for every field F, every homomorphism C1 → PGL(4, F) is trivial.** In particular C1 has no quotient isomorphic to PSL(4, q), PSp(4, q) or PSU(4, q), for any prime power q. | computed (§1.5; combines rows 1–4b with R38–R42; every computation has a second check: the independent verifier for all 176 + 16 certificates, two encodings for every prime that remains; the chart-A1 certificates use tr h = 0, i.e. R42 §2.3) |
| 4b | **Chart A1, all 8 orbits**: after eliminating ν and τ (Lemma 1.5, proved), two two-stage certificates per orbit, in two monomial orders (part 1 over ℤ[ζ₁₁], no denominators: a standard basis G = J·T₁ of the 16 α-free equations J; part 2 over ℚ(ζ₇₇): 1 = Σ a_k G′_k + Σ b_j F_j). Each one alone leaves an unfactored integer of 227–895 digits; the gcd of the two leaves only 2, 11 and 23, 43, 67, 197, 397, 857, 3389, 2674517, 26665781, all excluded (R42; §1.4; the scan of §1.5 and R42's chart-free system; direct checks in two encodings). For orbits 1, 2, 5, 6 already 22 ∈ (J). | computed (§§1.6–1.7; Singular checks every identity exactly; second check: independent verifier `--two` for all 16 certificates at p = 1000231, gcds recomputed with its own parser, the three large primes in two encodings) |
| 5 | **B_n at the family-test cap 2n + 26 for every n ≥ 8.** For n ≥ 18 the family of r1 is the specialisation of 336 fixed words in n and 10 one-parameter families in (n, k), 9 ≤ k ≤ n − 9 (all of length 2n + 25), the family of r2 of 52 fixed words; B-moves are impossible; the torus words are exactly R_n and W_E (family of r1) and R_n (family of r2); every other word is strictly Whitehead-minimal with more than two syllables. n = 8…19 by brute force. So the torus partners of B_n at the family-test cap have the frames f₀, f₁ of E(n)'s own torus layers for all n ≥ 8 (Round 40's result 8 is no longer an obstruction for B_n). | computed (§3; two-parameter symbolic engine, region-uniform; second check: brute-force balls equal to the specialised symbolic balls at n = 18, 19, 20, 21, 24, 29, 30, 37, 45) |
| 6 | **H₄: translation lengths.** In every isometric action of H₄ (or of a quotient) on a metric space, q has stable translation length 0 (q² is conjugate to q). Hence q fixes a vertex in every action on a simplicial tree without inversions, and q has finite order in every quotient of H₄ that is CAT(0) (proper cocompact), word-hyperbolic or biautomatic. In particular, if H₄ is CAT(0), hyperbolic or biautomatic, then ord q < ∞; tree, CAT(0), hyperbolic and biautomatic arguments can only prove finiteness of ord q, never infiniteness through q's own displacement (for merely automatic groups the analogue of Gersten–Short is not used here). | proved (§2.1) + external (cited theorems) |
| 7 | ord q in H₄ | **open** (§2.2) |

## 1. C1 type (4,4,8) in every characteristic (question 1)

Setting (R38, R40, R42): non-trivial PGL(4, F) images of C1 = (x⁴yx⁻³y, xy⁷xy⁻⁴) factor through
T1 = ⟨a, c ∣ a⁷, c¹¹, (ac)², (c⁻⁴a²)²⟩ with absolutely irreducible image; types (4,4,10), (4,6,8), (6,4,8) are excluded
in every characteristic (R40, R41); type (4,4,8) (a, c regular, s = ac a projective involution with two 2-dimensional
eigenspaces) was excluded in characteristic 0 and in the characteristics 2, 3, 7, 11, 23, 43, 463, 617, 1000231,
1000847, 1003003 (R42). Characteristics 2, 7, 11 need their own encodings and are done (R42); below ℓ ∉ {2, 7, 11}.
The C-diagonal encoding of R42 §2.4: C = diag(γ) with γ a 4-set of 11th roots of unity, S = AC = τ(2P − 1),
A = τS₀C⁻¹ with S₀ = 2P − 1, τᵏeₖ(S₀C⁻¹) = eₖ(α) (k = 1, 2, 3), τ⁴ = ∏α · det C, and the g-relation
h = C⁻⁴S₀C⁻¹S₀C⁻¹, h² = ν·1. The 150 data (α, γ) modulo twists form 8 Galois orbits over ℚ (sizes 15, 30, 30, 15, 10,
20, 20, 10); all data are written in w = ζ₇₇.

### 1.1 Charts (proved)

**Lemma 1.1.** Let ⟨S, C⟩ act irreducibly on F⁴ (F a field, char F ≠ 2), C diagonal, S = τ(2P − 1) with P an
idempotent of rank 2, P = UW (U ∈ F^{4×2}, W ∈ F^{2×4}, WU = I₂). Then every row uᵢ of U is non-zero.

*Proof.* If uᵢ = 0 then the i-th row of P is zero, so im P ⊆ H = {v : vᵢ = 0}. Then P(H) ⊆ H, hence S(H) ⊆ H, and C
(diagonal) preserves H: a proper invariant subspace. ∎

The group GL₂(F) × D (D the diagonal torus of GL₄) acts by U ↦ TUg, W ↦ g⁻¹WT⁻¹; this replaces P by TPT⁻¹ and fixes
C, so it maps solutions for a datum (α, γ) to solutions for the same datum. On rows: uᵢ ↦ tᵢ·uᵢg.

**Lemma 1.2 (normal forms).** Every U with non-zero rows and rank 2 is equivalent to one of the following (rows
u₁, …, u₄; e₁ = (1,0), e₂ = (0,1)):
* A1: e₁, e₂, e₁+e₂, (1, x) (x ∈ F); A2: e₁, e₂, e₁+e₂, e₂;
* B_{ij}g / B_{ij}p / B_{ij}s for {i, j} ⊂ {1, 2, 3}: uᵢ = uⱼ = e₁, the third of u₁, u₂, u₃ equal to e₂, and
  u₄ = e₁+e₂ / e₁ / e₂;
* C: e₁, e₁, e₁, e₂.

*Proof.* Consider the points [uᵢ] ∈ P¹. (i) [u₁], [u₂], [u₃] pairwise distinct: choose g with u₁g ∥ e₁, u₂g ∥ e₂,
rescale t₁, t₂; u₃g has both coordinates non-zero, so a diagonal change of g (compensated in t₁, t₂) and t₃ give
u₃ = e₁+e₂; u₄ = (c, d) ≠ 0 becomes (1, x) by t₄ if c ≠ 0 (A1), e₂ if c = 0 (A2). (ii) Exactly two classes among
u₁, u₂, u₃: the parallel pair becomes e₁, e₁ and the third e₂; a diagonal g (compensated in t₁, t₂, t₃) and t₄
bring u₄ = (c, d) to e₁+e₂ (cd ≠ 0), e₁ (d = 0) or e₂ (c = 0). (iii) u₁ ∥ u₂ ∥ u₃: they become e₁, and rank 2
forces u₄ ∦ e₁, which g (fixing e₁) and t₄ bring to e₂. ∎

Computed check of Lemma 1.2 (`experiments/round43_en_chartcover.py 3`, brute force over all g ∈ GL₂(F₃)): each of the
4,032 matrices U ∈ F₃^{4×2} of rank 2 with non-zero rows is equivalent to one of the 14 chart forms (A1 for x ∈ F₃).

In each chart the equations WU = I₂ are linear in W with coefficients 0, ±1, x; they are solved for four entries of W
(pivot columns at rows equal to e₁, e₂) as integral polynomials in the other four entries (and x), so the chart system
in the variables (x,) W_free (4), ν, τ has, over every ring, exactly the solutions of the original system in that
chart (`experiments/round43_en_c1chart.py`, `wsolve`, re-checked symbolically). By Lemmas 1.1–1.2, an absolutely
irreducible type-(4,4,8) image in characteristic ℓ ∉ {2, 7, 11} gives a point of one of the 12 chart systems over
F̄_ℓ for one of the 150 data with ζ₇₇ ↦ a primitive 77th root of unity in F̄_ℓ.

**Corollary 1.3.** If for a chart X and a Galois orbit O there is an identity 1 = Σ Tᵢfᵢ in ℚ(ζ₇₇)[vars] (fᵢ the
chart equations of the orbit representative) whose coefficients have denominators dividing D, then for every prime
ℓ ∤ 154·D no datum of O has a solution in chart X over F̄_ℓ: reduce the identity modulo ℓ and map w to each
primitive 77th root of unity in F̄_ℓ (this runs through all Galois conjugates of the representative, i.e. the whole
orbit). With two certificates for two monomial orders, only primes dividing gcd(D₁, D₂) can remain.

### 1.2 Certificates (computed)

`experiments/round43_en_c1chart.py lift I CHART ... --variants=rdp,Dp` writes, for orbit I, the chart system in
Singular (`ring r=(0,w),(vars),order; minpoly = Φ₇₇`), computes `std`, `lift(I, 1)`, checks `matrix(I)*T == 1`
exactly in Singular, saves I and T, and reports the lcm of the denominators of T and the gcd over the orders. Orders:
`rdp` (reverse variable order, degrevlex) and `Dp` (deglex); for A1 a hand-chosen order (best of 5,040 variable
orders by the number of terms of the certificate over F_p, `x,nu,tau,W03,W02,W12,W13`, dp).

Run (`results/round43_en_c1.txt`, 18 min in total): for every orbit I = 0…7 and the 11 charts other than A1,

```
python3 -B experiments/round43_en_c1chart.py lift I A2 B12g B12p B12s B13g B13p B13s B23g B23p B23s C --variants=rdp,Dp --timeout=600
```

All 176 computations return `UNIT` (the reduced Gröbner basis over ℚ(ζ₇₇) is {1}) and `IDENTITY OK` (Singular's own
exact check of Σ Tᵢfᵢ = 1 in the ring with minpoly); the largest certificate has 496 terms, the slowest run took 78 s,
the largest lcm of denominators has 71 digits. gcd(D_rdp, D_Dp), factored (all cofactors are 1):

| orbit | A1 | A2 | B12g | B12p | B12s | B13g | B13p | B13s | B23g | B23p | B23s | C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | §1.7 | 2*11*89*197 | 2*11*23 | 11 | 2*11 | 2*11*197 | 11 | 2*11 | 2^3*3*11*23^2 | 11 | 2*11*23 | 11 |
| 1 | §1.7 | 2*11*23 | 2*11*23*67 | 11 | 2*11 | 2*11*23 | 11 | 2*11 | 2*11*23 | 11 | 2*11 | 11 |
| 2 | §1.7 | 2*11*23*89 | 2*11*89 | 11 | 2*11 | 2*11*89 | 11 | 2*11 | 2*11 | 11 | 2*11 | 11 |
| 3 | §1.7 | 2*11*67*397 | 2*11*857 | 11*419 | 2*11 | 2*11*397 | 11*419 | 2*11 | 2^3*3*11*23 | 11 | 2*11 | 11 |
| 4 | §1.7 | 2*11*89*197 | 2*11*23 | 11*23 | 2*11 | 2*11*197 | 11*23 | 2*11 | 2^3*11*23^2 | 11 | 7 | 11 |
| 5 | §1.7 | 2*11*23 | 2*11*23*67 | 11 | 2*11 | 2*11*23 | 11 | 2*11 | 2*11*23 | 11 | 2*11 | 11 |
| 6 | §1.7 | 2*11*23*89 | 2*11*89 | 11*23 | 2*11 | 2*11*89 | 11 | 2*11 | 2*11 | 11 | 2*11 | 11 |
| 7 | §1.7 | 2*11*67*397 | 2*11*857 | 11 | 2*11 | 2*11*397 | 11 | 2*11 | 2^3*11 | 11 | 7 | 11 |

(Single certificates contain spurious primes, e.g. 190301, 947, 4159, 8081177281 in earlier `dp` runs; they disappear in
the gcd.) So for the 11 charts other than A1, **a type-(4,4,8) tuple in characteristic ℓ ∉ {2, 7, 11} can exist only
for ℓ ∈ {3, 23, 67, 89, 197, 397, 419, 857}** (computed, Corollary 1.3). Characteristics 3 and 23 are excluded by R42
(direct Gröbner bases over F_{3³⁰}, F_{23³}); the six others are decided in §1.4.

Chart A1 (the generic chart: u₁, u₂, u₃ pairwise non-parallel, u₄ = (1, x) not parallel to u₂, x the cross-ratio, a
seventh unknown) did
not finish over ℚ(ζ₇₇) in the time available: orbit 4 with the best order (`x,nu,tau,W03,W02,W12,W13`, dp; best of all
5,040 variable orders by the size of the certificate over F_p: 4,221 terms, `rdp` 13,204, worst 41,279) ran 10 min
without result; with the additional equation trace(h) = 0 (option `--trace`, valid by R42 §2.3: in the remaining,
doubly non-rigid subcase g has two 2-dimensional eigenspaces, so in characteristic ≠ 2 h is a scalar times an
involution of trace 0; over F_p this shrinks the certificate to 1,237 terms of degree ≤ 8) it ran 12.5 min (330 MB)
without result and was stopped. Over F_p (p = 1000231, all 150 data, all 12 charts: 1,800 `UNIT`, `round43_en_c1chart.py fp
1000231`) and in characteristic 0 (R42) A1 is empty, so its exceptional characteristics are finite;
with ν and τ eliminated and two monomial orders (the gcd step used above for the other charts) they are identified and
excluded in §§1.6–1.7.

### 1.3 Independent verification (computed)

`experiments/round43_en_c1verify.py` (no Singular) parses a certificate, (a) re-derives the chart equations itself
(own normal forms, own solution of WU = I₂ modulo p, own minors) and compares them, at two random points for each of
the 60 primitive 77th roots ω in F_p (p ≡ 1 mod 77), with the parsed fᵢ; (b) checks Σ Tᵢfᵢ = 1 as polynomials over
F_p after w ↦ ω, for all 60 roots; (c) recomputes the lcm of the denominators.

All 176 certificates (both orders, all 8 orbits, 11 charts) pass at p = 1000231 (`ALL OK`: the parsed generators are
exactly the independently derived chart equations at 2 random points for each of the 60 roots, and the identity holds as
polynomials at all 60 roots); six of them (`cert_0_A2_rdp`, `cert_2_B23s_rdp`, `cert_3_B12g_Dp`, `cert_5_B12g_rdp`, `cert_6_C_Dp`, `cert_7_A2_Dp`)
also at p = 1000847. Since the identity is checked
modulo p only, this is a second check of Singular's exact check, not a replacement (`results/round43_en_c1.txt`).

### 1.4 The exceptional primes (computed)

The new primes 67, 89, 197, 397, 419, 857 are decided directly, by two encodings, each an exact Gröbner basis over
F_ℓ(ζ₇₇) = F_{ℓ^f} for every datum up to the Frobenius (`results/round43_en_c1.txt`, sections 3 and 4):

* chart level, all 12 charts including A1 (`round43_en_c1chart.py fq ℓ I`, I = 0…7): every chart system is `UNIT`
  (48 runs, 0.3–2.9 s each);
* the full system of R42 without charts (`round42_en_c1gb.py small ℓ`, P-encoding, all 150 data up to the Frobenius):

| ℓ | field | cases | result |
|---|---|---|---|
| 67 | F_{67³} | 90 | 90 UNIT (21.7 s) |
| 89 | F_{89⁶} | 60 | 60 UNIT (36.2 s) |
| 197 | F_{197²} | 100 | 100 UNIT (13.6 s) |
| 397 | F_{397⁶} | 60 | 60 UNIT (29.6 s) |
| 419 | F_{419²} | 120 | 120 UNIT (19.9 s) |
| 857 | F_{857⁶} | 50 | 50 UNIT (34.1 s) |

**So no type-(4,4,8) tuple exists in characteristics 67, 89, 197, 397, 419, 857** (computed, two encodings), and
characteristics 3 and 23 were excluded in R42.

### 1.5 Status

Chart A1 is the only chart that needs more than one certificate (§§1.6–1.7). Independently of those, it was solved directly over
F_ℓ(ζ₇₇) for every prime ℓ ≤ 1987 (ℓ ≠ 2, 7, 11) and all 150 data up to the Frobenius, by exact Gröbner bases
(`results/round43_en_c1.txt` §6): `experiments/round43_en_c1scan.py 3 101 A1` (the plain chart system, ℓ = 3…97,
up to 52 s per prime for f = 30) and `round43_en_c1scan.py 101 1993 A1 --trace` (ℓ = 101…1987, with the extra
equation trace(h) = 0, valid by R42 §2.3 and 4× faster). **All 297 primes ℓ ≤ 1987, ℓ ∉ {2, 7, 11}, give `UNIT` for
every datum** (22 primes 3…97 in 8.1 min, at most 52 s per prime; 275 primes 101…1987 in 31 min, at most 20 s per
prime; a parser over both logs checks that every prime in the range is present and that the number of `UNIT` answers
equals the number of data up to the Frobenius in every line). Second check (partial): at the eleven primes
3, 23, 43, 67, 89, 197, 397, 419, 463, 617, 857 the scan agrees with the chart-free full system of R42
(`round42_en_c1gb.py small ℓ`, resp. `fp ℓ` for 463 and 617; R42 and §1.4); a second encoding was not run for the
other primes of the range.

**Theorem 1.4 (computed).** For every field F, every homomorphism C1 → PGL(4, F) is trivial. In particular **C1 has no
quotient isomorphic to PSL(4, q), PSp(4, q) or PSU(4, q) for any prime power q** (all three embed in PGL(4, F_{q²})).

*Proof.* By R38/R40 §3.1 a non-trivial image factors through T1 with absolutely irreducible image; by R40–R41 it then
has type (4,4,8); by Lemmas 1.1–1.2 the tuple lies in one of the 12 charts. Characteristic 0 is excluded (R42, and again
by every certificate). Charts other than A1: the certificates of §1.2 leave only 2, 3, 7, 11, 23, 67, 89, 197, 397, 419,
857; 2, 3, 7, 11, 23 are excluded by R42, the other six in §1.4. Chart A1: the two certificates per orbit of §§1.6–1.7
leave only 2, 7, 11 (R42) and the primes of the table in §1.7: 23 (R42), 43, 67, 197, 397, 857 (the scan above and R42's
chart-free system; 67, 197, 397, 857 also §1.4) and 3389, 2674517, 26665781 (§1.7, two encodings). ∎

It rests on: R38/R40 §3.1, R40–R41 (types (4,4,10), (4,6,8), (6,4,8) excluded in every characteristic), R42
(characteristic 0; characteristics 2, 3, 7, 11, 23; the rigid subcase in every characteristic, R42 §2.3, computed exactly,
which the chart-A1 certificates of §§1.6–1.7 and the `--trace` scan use through tr h = 0; the certificates of the other
charts and the direct checks without `--trace` do not), Lemmas 1.1, 1.2, 1.5 (proved) and the computations of §§1.2–1.7,
each with a second check: the independent verifier for all 176 certificates of §1.2 and all 16 two-stage certificates of
§§1.6–1.7, the gcds of §1.7 recomputed with the verifier's own parser, and two encodings (chart system and R42's chart-free
system) for every prime that remains. The verifier checks identities modulo p (part 1 of the two-stage certificates at
random points); Singular checks every identity exactly.

### 1.6 Chart A1: ν and τ eliminated, two-stage certificates (proved reduction; computed)

**Lemma 1.5.** In a chart, let I_X be the chart ideal of §1.2 with trace(h) added (generators (h² − ν)ᵢⱼ, τ tr(sc) − e₁,
τ²E₂(sc) − e₂, τ³E₃(sc) − e₃, τ⁴ − e₄ det C, tr h; sc = S₀C⁻¹, E_k the sum of the principal k-minors, e_k = e_k(α)).
The 19 polynomials in the W-variables (and x) only

  (h²)ᵢⱼ (i ≠ j), (h²)ⱼⱼ − (h²)₁₁ (j = 2, 3, 4), e₁²E₂(sc) − e₂ tr(sc)², e₁³E₃(sc) − e₃ tr(sc)³,
  e₁⁴ − e₄ det C · tr(sc)⁴, tr h

lie in I_X over every ring. *Proof.* The first 15 are entries or differences of entries of h² − ν·1. For k = 2, 3:
e₁ᵏE_k − e_k trᵏ = E_k·(e₁ᵏ − (τ tr)ᵏ) + trᵏ·(τᵏE_k − e_k); for k = 4: e₁⁴ − e₄ det C tr⁴ = (e₁⁴ − (τ tr)⁴) +
tr⁴·(τ⁴ − e₄ det C); and e₁ᵏ − (τ tr)ᵏ is a multiple of the generator τ tr − e₁. ∎

So a certificate 1 = Σ Tⱼfⱼ for these 19 polynomials excludes the chart exactly as in Corollary 1.3 (for ℓ ∤ 2·7·11·D;
ℓ ≠ 2 because of tr h = 0, which is valid in the doubly non-rigid subcase, the rigid one being excluded over every field
by R42 §2.3). The system has 5 unknowns instead of 7 and no 4-fold branching in τ.

Over F_p this shrinks the A1 certificate (with tr h = 0) from 1,237 terms of degree ≤ 8 to 660 of degree ≤ 6 in the same
variable order, and to 304 of degree ≤ 5 in the best of all 240 orders (deglex `Dp`, W13 > W12 > W02 > W03 > x), the
same for all 8 orbits (`round43_en_c1lift7.py fpe 1000231 I A1 --allorders`, `results/round43_en_c1.txt` §7b). Over
ℚ(ζ₇₇) the direct `lift` of the eliminated system for orbit 4 (`lifte`) did not finish either: stopped by hand after 34 min
(807 MB, no result) in favour of the two-stage method below. Galois descent of orbit 4 to a field of degree 20 (`lift`,
`liftp`: s = ζ₇³ + ζ₇⁵ + ζ₇⁶ as a ring variable over ℚ(ζ₁₁), or a primitive element of ℚ(ζ₇₇)^{1,23,67}) was not faster
than ℚ(ζ₇₇) on charts A2 and B12g and gave certificates with far larger denominators (94–353 digits instead of 6–14;
§7c), and ζ₇₇ as a ring variable over ℚ (a scratch test, not in the repository) did not finish chart A2 in 10 min; these
are not used.

**Structure (computed).** The 16 generators J of Lemma 1.5 that do not involve α ((h²)ᵢⱼ, (h²)ⱼⱼ − (h²)₁₁, tr h)
depend only on γ, i.e. are defined over ℚ(ζ₁₁), and in chart A1 they already cut out a finite set: for orbit 4
(γ = ζ₁₁^{0,1,2,3}) a standard basis of J over ℚ(ζ₁₁) has 8 elements, vdim 4 and k-basis x, W03, W02, 1 (4 s). The three
generators F_k = e₁ᵏE_k(sc) − e_k tr(sc)ᵏ (k = 2, 3) and F₄ = e₁⁴ − e₄ det C tr(sc)⁴ of Lemma 1.5, which carry α,
then only have to be non-zero at these 4 points.

**Two-stage certificate (computed).** `python3 -B experiments/round43_en_c1lift7.py lift2 I A1 --Dp --order=W13.W12.W02.W03.x`:
* part 1, over ℚ(ζ₁₁): `liftstd` gives a standard basis G of J and T₁ with G = J·T₁; T₁ and G have coefficients in
  ℤ[ζ₁₁] (no denominators at all); Singular checks `matrix(J)*T1 == matrix(G)` exactly;
* part 2, over ℚ(ζ₇₇): G' = G with ζ₁₁ ↦ ζ₇₇⁷, and 1 = Σ a_k G'_k + Σ b_j F_j (`lift`, 1 s); exact check in Singular.

If ℓ ∤ 154·D₂ (D₂ the lcm of the denominators of part 2) and a datum of the orbit had a solution in chart A1 over F̄_ℓ
(ζ₇₇ ↦ ω), then all G'_k would vanish there (part 1 reduced at ζ₁₁ ↦ ω⁷, valid for every ℓ) and part 2 would give
1 = 0. Second check: `python3 -B experiments/round43_en_c1verify.py --two CERT2A CERT2B 1000231` re-derives J and the F's
itself and checks part 1 at 3 random points for each of the 10 embeddings of ℚ(ζ₁₁) and part 2 as polynomials at all 60
roots (`ALL OK`; a certificate with one generator changed fails).

Orbit 4 (44 s): D₂ = 2²·11²·23·43·67·89·197²·3389·Q₄ with Q₄ a composite integer of 605 digits (`results/round43_en_c1.txt`
§7e), not factored. ℓ = 3389 is excluded directly (`round43_en_c1chart.py fq 3389 4 A1`, with and without `--trace`: 10/10
`UNIT`), 23…197 are ≤ 1987. So **an orbit-4 tuple in chart A1 can only occur in a characteristic ℓ > 1987 that divides
Q₄** (computed; certificate `certificates/round43_en_c1A1orbit4.tar.gz`). Q₄ divides the first (leading) coefficient of G'₁:
it is content of the basis that `liftstd` returns with T₁ integral, so it marks the primes at which part 1 says nothing about
the normalised basis. Whether J has extra solutions modulo these primes was not decided directly; §1.7 removes them with
a second certificate.

**Evidence about Q₄ (computed once, PARI; not used for any claim).** Dividing by G exactly (`det2`), the matrix
M_j of multiplication by F_j on the 4-dimensional algebra ℚ(ζ₇₇)[x, W03, W02]/(G) (denominators only from the leading
coefficients 22, 197, 4334, 44, 394 of the normalised basis) has determinant μ_j ∈ ℤ[ζ₇₇] (printed without denominators)
with norms N(μ₂) = 43¹²·67¹²·3389¹², N(μ₃) = 11¹²·43¹²·5147¹²·c (c composite, 77
digits), N(μ₄) = 11¹²·23¹²·463¹²·2003¹²·128941¹²·151337¹², with gcd 1. So at every prime 𝔩 ∤ 2·7·11·197 at which V(J mod 𝔩)
lies in the zero set of the normalised basis, F₂, F₃, F₄ have no common zero; only that inclusion is missing for the
primes dividing Q₄.

**All 8 orbits (computed).** The same command for I = 0…7 (`results/round43_en_c1.txt` §7e, §7g; 40–105 s each) gives a
two-stage certificate for every orbit; each passes `--two` at p = 1000231. Part 1 depends only on γ: for orbits 0, 3, 4, 7
the standard basis of J has 8 elements and vdim 4 as above; for orbits 1, 2, 5, 6 it is a single constant c,
which is a rational integer (the α-free equations J alone have no solution in chart A1 over ℚ(ζ₁₁), and c ∈ (J) ∩ ℤ;
the same c for orbits 1, 5 (883 digits) and for orbits 2, 6 (903 digits), which share γ), and part 2 only inverts c,
so D₂ = c. Part 1
has no denominators in all eight cases; D₂, factored by trial division up to 10⁶:

| orbit | D₂ |
|---|---|
| 0 | 2²·11²·23·89·197²·Q₀ (Q₀: 605 digits) |
| 1 | 2·11·67·Q₁ (880 digits) |
| 2 | 2·11·23·193469·Q₂ (895 digits) |
| 3 | 2·11²·23²·43·397²·857·912979·Q₃ (605 digits) |
| 4 | 2²·11²·23·43·67·89·197²·3389·Q₄ (605 digits) |
| 5 | 2·11·67·Q₅ (880 digits) |
| 6 | 2·11·23·193469·Q₆ (895 digits) |
| 7 | 2·11²·23²·397²·857·912979·Q₇ (606 digits) |

The prime factors > 1987 found, 3389 (orbit 4), 193469 (orbits 2, 6) and 912979 (orbits 3, 7), are excluded directly
(`round43_en_c1chart.py fq ℓ I A1 --trace`: `UNIT` for every datum of the orbit). So (computed, second check by the
independent verifier): **a tuple of orbit I in chart A1 can exist only in a characteristic ℓ > 1987 that divides Q_I**,
an explicit composite integer of 605–895 digits that was not factored (`ecm`-size factors were not searched for). For
orbits 1, 2, 5, 6 the Q_I come from inverting the constant c of part 1; for orbit 4, Q₄ is the content described above.
§1.7 removes these primes.

### 1.7 A second monomial order: chart A1 is empty in every characteristic (computed)

The integers Q_I depend on the monomial order. The same computation in the order `Dp` with x > W03 > W02 > W12 > W13
(`round43_en_c1lift7.py lift2 I A1 --Dp --order=x.W03.W02.W12.W13`, 18–28 s per orbit; `results/round43_en_c1.txt` §7h)
gives a second two-stage certificate for every orbit, again without denominators in part 1; its D₂′ has 236–312 digits
(unfactored cofactors of 227–260 digits), and each passes `round43_en_c1verify.py --two` at p = 1000231 (`ALL OK`, 8/8,
also from the stored `certificates/round43_en_c1A1order2.tar.gz`). A point of orbit I in chart A1 over F̄_ℓ contradicts each
of the two certificates unless ℓ divides 154·D₂ resp. 154·D₂′, so ℓ ∈ {2, 7, 11} or ℓ | gcd(D₂, D₂′), and these gcds are
small (`round43_en_c1verify.py --gcd CERT2B CERT2B′`, with the verifier's own parser; the program that wrote the
certificates gives the same):

| orbit | gcd(D₂, D₂′) | primes ℓ ∉ {2, 7, 11} left | excluded by |
|---|---|---|---|
| 0 | 2²·11·23·197² | 23, 197 | R42; §1.4 |
| 1, 5 | 2·11 | none | — |
| 2, 6 | 2·11 | none | — |
| 3 | 2·11·23²·43·397²·857·2674517 | 23, 43, 397, 857, 2674517 | R42; scan + R42; §1.4; direct |
| 4 | 2²·11·23·43·67·197²·3389 | 23, 43, 67, 197, 3389 | R42; scan + R42; §1.4; direct |
| 7 | 2·11·23²·397²·857·26665781 | 23, 397, 857, 26665781 | R42; §1.4; direct |

"direct": `round43_en_c1chart.py fq ℓ I A1` with and without `--trace` gives `UNIT` for every datum of the orbit up to the
Frobenius (3389: 10 data, 2674517: 15, 26665781: 10), and, as the second encoding, R42's chart-free system
`round42_en_c1gb.py small ℓ` gives `UNIT` for all 150 / 90 / 60 cases (9–22 s). For 43, the scan of §1.5 and R42's
chart-free system both give `UNIT`. For orbits 1, 2, 5, 6 part 1 gives in both orders a single integer constant in (J)
(c and c′, gcd 22), so 22 ∈ (J): the α-free equations alone have no solution in chart A1 in any characteristic other
than 2 and 11 (a third order for orbit 1, `dp` with W12 > W13 > W02 > W03 > x, gives a 1,033-digit c″, again with
gcd(c, c″) = gcd(c′, c″) = 22).

**Corollary 1.6 (computed).** For no datum is there a type-(4,4,8) tuple in chart A1 over a field of characteristic
∉ {2, 7, 11} (characteristic 0 included); with R42, over no field. Together with §§1.2–1.4 this is Theorem 1.4.

Before the second order was tried, two attempts to compute (J + (Φ₁₁)) ∩ ℤ for orbit 1 directly did not finish: a strong
standard basis over ℤ (ζ₁₁ a variable) ran out of memory (3 GB) after 230 s; over ℤ/c (valid because c ∈ (J)) it was
stopped after 9.7 min at 2.3 GB. Neither is needed now. The gcd step works because the content that `liftstd` puts into
the basis (and hence into D₂) depends on the order, while a prime at which the chart really had a point would have to
divide 154·D₂ in every order.

## 2. H₄ = ⟨p, q ∣ p²qp⁻² = q², (p⁻¹q)⁴⟩ (question 2)

### 2.1 Translation lengths (proved; external theorems cited)

For an isometric action of a group G on a metric space X, the stable translation length
τ(g) = lim_{m→∞} d(x, gᵐx)/m exists (subadditivity), does not depend on x, and satisfies τ(hgh⁻¹) = τ(g) and
τ(gᵐ) = |m|·τ(g).

**Proposition 2.1.** In every isometric action of H₄, or of any quotient of H₄, τ(q) = 0.

*Proof.* q² = p²qp⁻² is conjugate to q, so 2τ(q) = τ(q²) = τ(q). ∎

Consequences:
* **Trees** (proved, with Serre, *Trees*, I.6.4): for an automorphism g of a simplicial tree without inversion,
  τ(g) = min_v d(v, gv) and g is hyperbolic iff this is > 0. So q fixes a vertex in every action of H₄ on a tree
  without inversions. A Bass–Serre argument for ord q = ∞ must therefore show that q has infinite order inside a
  vertex group of a splitting (for a splitting of a finite-index subgroup as an HNN extension with stable letter
  t = p², q lies in a conjugate of the base, and the question is the order of q there).
* **CAT(0)** (external: Bridson–Haefliger, *Metric spaces of non-positive curvature*, II.6.10): in a proper
  cocompact isometric action on a CAT(0) space every element is semisimple; τ = 0 makes it elliptic, and a proper
  action has finite point stabilisers. So q has finite order in every quotient of H₄ that acts properly and
  cocompactly on a CAT(0) space.
* **Hyperbolic** (external: Gromov; Bridson–Haefliger III.Γ.3): in a word-hyperbolic group every element of infinite
  order has positive stable translation length on the Cayley graph. So q has finite order in every hyperbolic
  quotient of H₄.
* **Biautomatic** (external: Gersten–Short, *Rational subgroups of biautomatic groups*, Ann. of Math. 134 (1991)):
  elements of infinite order in a biautomatic group have positive translation number. So q has finite order in every
  biautomatic quotient of H₄.

So: if H₄ is CAT(0), hyperbolic or biautomatic, then ord q < ∞. Conversely, ord q = ∞ ⟺ BS(1,2) ↪ H₄ (R35
Prop. 2.5), and then H₄ is none of these (consistent). Together with Theorem H (R42: no linear representation
shows ord q = ∞) this says where a proof of ord q = ∞ can come from: not from linear representations, not from
displacement in tree/CAT(0)/hyperbolic/biautomatic geometry; it must exhibit BS(1,2) = ⟨q, t⟩ directly (e.g. q of
infinite order in a vertex group of a splitting of a finite-index subgroup, or a solution of the word problem).
For finiteness, a biautomatic structure on H₄ (KBMAG; not installed on this machine) would suffice.

### 2.2 Computations and status (computed; open)

`experiments/round43_en_h4pq.g` (GAP): H₄^ab = ℤ/4 (q ∈ H₄′); the index-4 normal subgroup K = H₄′ is
⟨a, b ∣ TaT⁻¹ = a⁴, TbT⁻¹ = b⁴⟩, T = b²a²ba (a = q, b = pqp⁻¹; R40 §4.2), K^ab = (ℤ/3)²; the largest 3-quotient of K
(`EpimorphismPGroup`, classes 1…14, stable from class 3) has order 3⁵, with a, b of order 9 and T of order 3. This is
consistent with R35 (solvable residual of index 972 = 4·3⁵, perfect) and adds nothing to ord q: the image of q in
the largest 3-quotient of H₄′ has order 9. ord q in H₄ remains **open**.

## 3. The B_n family test at cap 2n + 26, uniformly in n (question 3)

### 3.1 The two-parameter engine (computed)

`experiments/round43_en_bnsym2.py N0 M OFF [n ...]` extends Round 40's engine (`round40_en_bnsym.py`, Lemma A
(forward moves = maximal agreement intervals, Case 1 start-aligned, Case 2 a single overlap of two runs), Lemma B
(Whitehead length changes)) by a second parameter: run lengths are a·n + b·k + c on the region
R = {n ≥ N0, M ≤ k ≤ n − M}; a comparison is accepted only if its sign is constant on R (exact test at the vertices
and along the recession rays (1,0), (1,1)). In Case 2, for a constant run against a run of length n + e (the
obstruction of R40 §1.6), the exact range of overlap offsets −l₂ < d < l₁ is split into constants near one end
(|d| < M), the middle family d = ∓k (k ∈ R; the resulting words carry k) and ±n + constant near the other end; these
three sets are disjoint and cover the range. Any other different-growth overlap, and any such overlap inside a word
that already carries k (it would need a third parameter), stops the program; it did not occur. Canonical forms use
the run sequence (no length comparisons are needed). The rest is Round 40's.

Run: `python3 -B experiments/round43_en_bnsym2.py 18 9 26 18 19 20 21 24 29 30 37 45` (1.3 min;
`results/round43_en_bnsym2.txt`): uniform on R with N0 = 18, M = 9 (M = 8 fails on the comparison of k with n − 8; 9 is the smallest
M accepted).

* frozen r1, start r2: 346 symbolic words, 336 in n only and 10 one-parameter families (k), all ten of length 2n + 25,
  each containing a run X^k and a run X^{n−k−2} or X^{n−k−3} (they arise from the one-letter overlaps of W_E⁻¹ with the
  run X^{n−2} of r1); for every n ≥ 18 the ball has 336 + 10(n − 17) = 10n + 166 words;
* frozen r2, start r1: 52 words, none with k;
* B-moves impossible (every word longer than C − |W|); torus words: R_n and W_E (r1), R_n (r2), recognised
  literally; every other word strictly Whitehead-minimal (all 8 Whitehead changes > 0 on R) with > 2 syllables, hence
  not a torus word (Whitehead).

Second check (computed, independent program without run structure): the brute-force balls of
`experiments/round40_en_bnball.py` equal the specialised symbolic balls (each k-family specialised at every
k ∈ [9, n − 9]) at n = 18, 19, 20, 21, 24, 29, 30, 37, 45. Regression: with M = 0 the engine reproduces Round 40's
caps 2n + 22 (60 / 33 words, N0 = 9) and 2n + 24 (111 / 43 words, N0 = 10), validated by brute force.
Small n: `python3 -B experiments/round40_en_bnball.py 8 19 26`: for n = 8…19 the torus words are exactly W_E and
R_n (family of r1) and R_n (family of r2), B-moves impossible (ball sizes 304, 261, 267 for n = 8, 9, 10, then
10n + 166; family of r2: 57, 53, then 52).

**Result (computed).** For every n ≥ 8 the two B_n families at the family-test cap 2n + 26 contain no torus word
other than E(n)'s own relators R_n (T(2, 2n − 1)) and W_E (T(2, 5)); their frames are f₀, f₁, so the B_n part of the
bridge statement holds at the family-test cap for all n ≥ 8 (R40 had it at caps L, L + 2 and, at L + 4, only for
n ≤ 30). This rests on Lemma A, Lemma B, the correctness of the program, and the brute-force agreement at nine values
of n (plus n = 8…19 by brute force alone).

### 3.2 What is still open

σ-stability of the whole closure of E(n) for all n ≥ 9 (2791 nodes, 1921 frozen classes, n = 9…17 computed in R40)
is **open**: the engine handles one frozen class and one start word at a time; running it on every frozen class of
the closure (with the family test at L + 4) was not done this round. The one-parameter families found here are the
only new phenomenon at L + 4 for B_n; the same splitting of Case 2 should apply to the other frozen classes.

## 4. Files and reproduction

| file | content |
|---|---|
| `experiments/round43_en_c1chart.py` | chart systems (§1.1), modes `fp`, `lift` (certificates over ℚ(ζ₇₇), `--variants`, `--trace`), `dens` |
| `experiments/round43_en_c1verify.py` | independent verifier (own parser, own re-derivation of the equations, identity mod p at all 60 roots); also reads the `certe_*` certificates of the eliminated system and, with `--two`, the two-stage certificates (§1.6); `--gcd`: gcd of D₂ over several orders (§1.7) |
| `experiments/round43_en_c1lift7.py` | chart A1 (§1.6): `lift2` (two-stage certificates, used), `det2` (determinants and norms, evidence only), `fpe` (the eliminated system over F_p, choice of the order), `lifte` (direct lift of the eliminated system, did not finish), and the slower Galois-descent variants `lift`/`liftp` with their checks `verify`/`verifyp` (not used for any claim) |
| `experiments/round43_en_c1scan.py` | chart A1 (or any chart) over F_ℓ(ζ₇₇) for every prime ℓ in a range, all data up to the Frobenius |
| `experiments/round43_en_chartcover.py` | brute-force check of Lemma 1.2 over F_q |
| `experiments/round43_en_bnsym2.py` | two-parameter symbolic B_n engine (§3) |
| `experiments/round43_en_h4pq.g` | GAP: H₄^ab, H₄′, 3-quotients (§2.2) |
| `results/round43_en_c1.txt` | all certificate runs (per orbit, chart, order: timings, term counts, lcm of denominators, gcds), verifier output, direct checks of the exceptional primes |
| `results/round43_en_bnsym2.txt` | two-parameter run, validations, Round 40 regression, brute force n = 8…19 |
| `results/round43_en_h4.txt` | GAP output for §2.2 |
| `certificates/round43_en_c1A1orbit4.tar.gz` | the two-stage certificate of chart A1 for orbit 4 (`cert2a_4_A1_Dpo13120203xT.txt`: J, `GB`, G, `T1`, the entries of T₁ row by row; `cert2b_…`: G′ and F₂, F₃, F₄, `CERTIFICATE`, cofactors) with the Singular inputs `lift2a_…`, `lift2b_…` (the other orbits are recomputed in < 2 min each) |
| `certificates/round43_en_c1A1order2.tar.gz` | the second-order two-stage certificates of chart A1 for all 8 orbits (`cert2a_I_A1_Dpox03021213T.txt`, `cert2b_…`, with `lift2a_…`, `lift2b_…`; §1.7) |
| `certificates/round43_en_c1certs.tar.gz` | every certificate (`cert_ORBIT_CHART_ORDER.txt`: generators, then `CERTIFICATE`, then cofactors, as Singular prints them) with its Singular input (`lift_ORBIT_CHART_ORDER.sing`) |

Reproduction (Singular 4, Python 3 with sympy; work files in `$EN43`):

```
export EN43=/tmp/somewhere
for I in 0 1 2 3 4 5 6 7; do
  python3 -B experiments/round43_en_c1chart.py lift $I A2 B12g B12p B12s B13g B13p B13s B23g B23p B23s C --variants=rdp,Dp --timeout=600
  # chart A1 (did not finish for orbit 4 within 10-12.5 min; see 1.2):
  # python3 -B experiments/round43_en_c1chart.py lift $I A1 --trace --variants=o:x.nu.tau.W03.W02.W12.W13,rdp --timeout=900
done
python3 -B experiments/round43_en_c1verify.py $EN43/cert_3_A2_rdp.txt 1000231 1000847      # any certificate
mkdir -p $EN43/c && tar -xzf certificates/round43_en_c1certs.tar.gz -C $EN43/c                 # all 176 stored ones:
for f in $EN43/c/cert_*.txt; do python3 -B experiments/round43_en_c1verify.py $f 1000231; done
python3 -B experiments/round43_en_c1lift7.py fpe 1000231 4 A1 --allorders                    # chart A1 (1.6): order
for I in 0 1 2 3 4 5 6 7; do                                                                  # two-stage certificates
  python3 -B experiments/round43_en_c1lift7.py lift2 $I A1 --Dp --order=W13.W12.W02.W03.x
  python3 -B experiments/round43_en_c1verify.py --two $EN43/cert2a_${I}_A1_Dpo13120203xT.txt $EN43/cert2b_${I}_A1_Dpo13120203xT.txt 1000231
done
mkdir -p $EN43/a4 && tar -xzf certificates/round43_en_c1A1orbit4.tar.gz -C $EN43/a4         # the stored orbit-4 one:
python3 -B experiments/round43_en_c1verify.py --two $EN43/a4/cert2a_4_A1_Dpo13120203xT.txt $EN43/a4/cert2b_4_A1_Dpo13120203xT.txt 1000231
python3 -B experiments/round43_en_c1lift7.py det2 4 A1 --Dp --order=W13.W12.W02.W03.x       # norms (evidence, needs gp)
for I in 0 1 2 3 4 5 6 7; do                                                                  # second order (1.7)
  python3 -B experiments/round43_en_c1lift7.py lift2 $I A1 --Dp --order=x.W03.W02.W12.W13
  python3 -B experiments/round43_en_c1verify.py --two $EN43/cert2a_${I}_A1_Dpox03021213T.txt $EN43/cert2b_${I}_A1_Dpox03021213T.txt 1000231
  python3 -B experiments/round43_en_c1verify.py --gcd $EN43/cert2b_${I}_A1_Dpo13120203xT.txt $EN43/cert2b_${I}_A1_Dpox03021213T.txt
done
mkdir -p $EN43/o2 && tar -xzf certificates/round43_en_c1A1order2.tar.gz -C $EN43/o2          # stored second-order ones:
for I in 0 1 2 3 4 5 6 7; do python3 -B experiments/round43_en_c1verify.py --two $EN43/o2/cert2a_${I}_A1_Dpox03021213T.txt $EN43/o2/cert2b_${I}_A1_Dpox03021213T.txt 1000231; done
python3 -B experiments/round43_en_c1chart.py fq 2674517 3 A1 --trace                         # the large primes of 1.7
python3 -B experiments/round43_en_c1chart.py fq 26665781 7 A1 --trace                        # (also without --trace)
for L in 3389 2674517 26665781; do EN42=/tmp/somewhere python3 -B experiments/round42_en_c1gb.py small $L; done   # 2nd encoding
python3 -B experiments/round43_en_c1chart.py fq 3389 4 A1 --trace                             # a prime of D2 (orbit 4)
python3 -B experiments/round43_en_c1chart.py fq 89 0                                         # chart-level check of a prime
python3 -B experiments/round43_en_c1scan.py 3 101 A1                                         # chart A1, primes 3..97
python3 -B experiments/round43_en_c1scan.py 101 1993 A1 --trace                               # chart A1, primes 101..1987
EN42=/tmp/somewhere python3 -B experiments/round42_en_c1gb.py small 89                   # direct check of a prime
python3 -B experiments/round43_en_bnsym2.py 18 9 26 18 19 20 21 24 29 30 37 45
python3 -B experiments/round40_en_bnball.py 8 19 26
gap -q -o 2g experiments/round43_en_h4pq.g < /dev/null
```


## 5. Leads for Round 44

1. **Consolidate Theorem 1.4 (no non-trivial C1 → PGL(4, F) over any field).** (a) Recompute the chart-A1 certificates
   without tr h = 0 (15 α-free generators), so that chart A1 no longer depends on R42 §2.3; (b) check the part-1
   identities G = J·T₁ exactly (the verifier checks them at random points modulo p; T₁ has 1–26 MB); (c) re-run the whole
   chain (§4) from a clean checkout. The two-order gcd step of §1.7 (the content that `liftstd` introduces depends on the
   order) applies to any certificate with large unfactored denominators, e.g. in R42.
2. **σ-stability of the whole closure of E(n) for all n ≥ 9.** The two-parameter engine `round43_en_bnsym2.py` removes
   the obstruction of R40 §1.6 for B_n (one-parameter offset families, region 9 ≤ k ≤ n − 9). Running it on every frozen
   class of E(n)'s closure (1921 classes, 2791 nodes, the same run structure) with the family test at L + 4 would turn
   R40's result 3 (σ-equivariance computed for n = 9…17) into a statement for all n; a failure is an element of
   Ŝ(E(n)) ∖ D candidate to be certified with the coordinator verifiers.
3. **H₄: decide ord q through the word problem, not geometry.** By Proposition 2.1 every CAT(0), hyperbolic or
   biautomatic quotient has q of finite order, so a biautomatic structure for H₄ (KBMAG or a shortlex Knuth–Bendix
   implementation; KBMAG is not installed here) would prove ord q < ∞; conversely ord q = ∞ must be shown by
   exhibiting BS(1,2) = ⟨q, p²⟩, e.g. in the mapping-torus description of K = H₄′ = ⟨a, b ∣ waw⁻¹ = a⁴, wbw⁻¹ = b⁴⟩,
   w = b²a²ba (a quotient of the ascending HNN extension of F(a, b) by the endomorphism a ↦ a⁴, b ↦ b⁴, in which a has
   infinite order: the question is whether identifying the stable letter with w kills a).
