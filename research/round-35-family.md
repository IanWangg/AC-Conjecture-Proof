# Round 35 — track `family`

2026-12-14. Track `family` of the Round 35 plan. Conventions, the disproof standard and the labels (**Lean**, **proved**, **computed**, **conjectured**, **heuristic**, **external**, **open**) are those of the Round 24 plan. Capitals are inverses. E(n) = (xⁿyx^{1−n}y, W), W = xyXYYYXYYYXyxyyy (R34 §1); D = the order-12 local group ⟨ρ_E = (1,−1,0,−1), ρ_W = (−2,1,−3,2), −I⟩ (quadruple (a,b,c,d) = [[a,b],[c,d]]).

**No disproof is claimed.** Nothing here shows that some Ŝ(U) is finite. The results are uniform statements that turn finitely many computations into statements for infinitely many members or all bounds: one separation lemma (Lean) that holds for every k, the torus layer of one of the two base families of E(n) for every n, and decisions on census classes.

## 0. Results at a glance

| # | statement | label |
|---|---|---|
| **H** | **Lemma H (hub separation, every k ≥ 1).** In G_k = ⟨x, y ∣ x^{k+1}yx^{−k}y^{−4}⟩ the family partner s = xy⁻¹xy⁻⁶ is **not conjugate** to t^{±1} for t ∈ {t₁ = x^k y⁻¹x^{1−k}y⁻¹, t₂ = x^{k+2}y⁻¹x^{−k−1}y⁻¹, t₃ = x²y⁻⁵}. | **Lean** `ACResearch.Round35.FamilyHub.hub_sep` and `hub_not_conj` (¬ IsConj in F₂ ⧸ ⟨⟨H_k⟩⟩) (axioms: propext, Classical.choice, Quot.sound); pen-and-paper proof §1; 600 exact SL(2,p) certificates (k ≤ 200) pass `round32_conj_sl2check.py` |
| H′ | Consequence: the hub H_k is not an escape route in any class at any bound, for every k (via these partners). This covers 9 of the 10 HUBOPEN cases of R34 openend §4 (V22, V20b, F₃: k = 6, 5, 3) by a single argument, which replaces the three separate quotients PSL(2,25), PSL(2,11), A₇. | proved (from H) |
| **E0** | **(E_n), T(2,2n−1) side, every n ≥ 4.** In the base family where xⁿyx^{1−n}y is the torus relator (Ḡ = ℤ/2 ∗ ℤ/(2n−1)), the Ḡ-solutions are exactly 4 (slopes (3n−2, ±3)) with no cusp classes. The T(2,·) junction partners are exactly two, at slopes (3n−2,3) and (3n−1,3), with hidden reflections ρ_W and (1,0,3,−1), both in D. There is no T(m,·) junction for m ≥ 3. With R28 Thm A this list is exact at every length. | **proved** for all n ≥ 4 (computer-generated uniform analysis as in R30): uniform symbolic analysis (n > 10 for T(2,·), n > 29 for T(m ≥ 3)) plus exact enumeration (n ≤ 60, resp. n ≤ 32), cusp lemma, and a hand χ-lift uniform in n (§2) |
| E1 | (E_n), T(2,5) side (W the torus relator): exactly 4 Ḡ-solutions at (7, ±3), no cusp classes, partners (7,3) with ρ_E and (8,3) with (1,0,3,−1), both in D. | **computed** for n = 4..18 (T(2,·) layer; the T(m ≥ 3) layer of f1 was not run this round); a uniform statement is **open** (the key has 6n−7 syllables, §2.4) |
| **C** | **Census.** 38 of the 44 undecided classes of `results/round34_e562_census.txt` are **non-trivial groups**: 30 of the 32 order-12 classes and 8 of the 9 two-syllable order-0 classes. Each has an explicit non-abelian PSL(2,ℓ) image (ℓ ≤ 172171). None is a candidate. | **proved** per class (certificate `certificates/round35_family_census_psl2.txt`; two independent checkers, Python and GAP: 38/38 valid) |
| C′ | The two remaining order-12 classes C1 = (x⁴yx⁻³y, xy⁷xy⁻⁴) (length 22, T(2,7)+T(2,11)) and C2 = (x⁵yx⁻²y, xy⁷xy⁻⁶) (length 24, T(2,7)+T(2,13)), and the order-0 class (x⁴yx⁻³y, xy¹¹xy⁻⁶), have **no non-trivial homomorphism to PSL(2,F) for any field F**. The groups are perfect and an exact resultant equals 1. For C1 and C2 there is no quotient onto A₁₁–A₁₃, S₁₁–S₁₃, M₂₂, M₂₃, M₂₄, J₁, HS (C1), Sz(8), G₂(3) (C2), and no proper subgroup of index ≤ 18 (C1) resp. ≤ 17 (C2). | proved (§3.2, exact integer resultant) / computed (GAP) |
| C″ | Still undecided: C1, C2 (order 12) and four order-0 classes (not candidates). If C1 or C2 is the trivial group, it is a **new order-12 candidate** outside the E and F families. | **open** |
| T | Theorem E (E(n) = 1 iff 5 ∤ 2n−1). New reduction: it suffices that b^{10} is central in the quotient L = ⟨b, a ∣ a², (b⁻¹ababa)⁵, ((ab⁻¹)³b²(ab⁻¹)³b²(ab⁻¹))²⟩ of K. In every irreducible SL(2,ℂ) representation of L, b has projective order 5. | reduction **proved** (§4); character variety **computed**; Theorem E **open** |

Section numbers: §1 Lemma H, §2 (E_n), §3 census, §4 Theorem E, §5 files and commands, §6 leads.

## 1. Lemma H: the hub H_k for every k

**Setting** (R34 openend §4). V22, V20b and F₃ all meet the non-torus hub H_k = x^{k+1}yx^{−k}y^{−4} (k = 6, 5, 3), with family partner s = xy⁻¹xy⁻⁶. The three Lemma-S partners are t₁ = x^k y⁻¹x^{1−k}y⁻¹ (T(2,2k−1)), t₂ = x^{k+2}y⁻¹x^{−k−1}y⁻¹ (T(2,2k+3)) and t₃ = x²y⁻⁵ (T(2,5)), each with R ∉ D. The hub could give an escape only if s were conjugate to some t^{±1} in G_k = ⟨x,y ∣ H_k⟩. R34 excluded this for k = 6, 5, 3 with three unrelated finite quotients.

**Lemma H.** For every k ≥ 1 and every t ∈ {t₁, t₂, t₃}, s is conjugate to neither t nor t⁻¹ in G_k.

**Proof** (proved; Lean `hub_sep`, and `hub_not_conj` for the formulation with `IsConj` in the quotient group). Let F be a field and l, t, p ∈ F with l ≠ 0, l^{2k+1} = 1, t² = t + 1, p(1 − l) = t. Put

  X = diag(l, l⁻¹),  Y = [[p, 1], [p(t−p) − 1, t − p]]  (tr Y = t, det Y = 1).

1. *Relator.* By Cayley–Hamilton, Y² = tY − 1. With t² = t + 1 this gives Y⁴ = (tY − 1)² = Y − t·1 and Y⁵ = −1. Also X^{k+1}YX^{−k} = [[lp, l^{2k+1}], [l^{−2k−1}(p(t−p)−1), l⁻¹(t−p)]] = [[lp, 1], [p(t−p)−1, l⁻¹(t−p)]]. Since t − p = −lp, this equals [[p − t, 1], [p(t−p)−1, −p]] = Y − t·1 = Y⁴. So x ↦ X, y ↦ Y defines ρ: G_k → SL(2,F) (Lean `rho_hub`).
2. *Traces* (w = l + l⁻¹; Lean `tr_s`, `tr_t1`, `tr_t2`, `tr_t3`).
   - ρ(s) = XY⁻¹XY⁻⁶ = −(XY⁻¹)², and tr(XY⁻¹) = l(t−p) + l⁻¹p = p l⁻¹(1 − l³) = t(1 + l + l⁻¹). So **tr ρ(s) = −(t²(w+1)² − 2)**.
   - Y⁻¹ = −Y⁴ = −X^{k+1}YX^{−k} and X^{2k+1} = 1 give ρ(t₁) = −YX^{−(2k−1)}Y⁻¹, ρ(t₂) = −X² and ρ(t₃) = −X². Since X^{−(2k−1)} = X², **tr ρ(tᵢ) = −(w² − 2)** for i = 1, 2, 3.
3. *Separation* (Lean `sep_of_trace`). Traces are class functions, and tr(A⁻¹) = tr(A) in SL(2). So conjugacy of s with t^{±1} would force t²(w+1)² = w².
4. *Instantiation* (Lean `lC_pow`, `lC_ne_one`, `real_ne`, `trace_ne`). Take F = ℂ, l = exp(2πi/(2k+1)), t = φ = (1+√5)/2 and p = φ/(1−l) (l ≠ 1 because cos(2π/(2k+1)) ≠ 1). Then w = 2cos(2π/(2k+1)).
   - For k = 1, w = −1, so φ²(w+1)² = 0 ≠ 1 = w².
   - For k ≥ 2, 0 < 2π/(2k+1) < π/2 gives w > 0. With φ > 1 this gives φ(w+1) > w > 0, so φ²(w+1)² > w². ∎

**Remarks.**
- The proof also gives finite separating quotients: reducing ρ modulo a prime p ≡ 1 (mod 2k+1), p ≡ ±1 (mod 5) gives explicit SL(2,p) certificates in which tr s ≠ tr tᵢ. The R34 quotients for k = 6, 5 (PSL(2,25), PSL(2,11)) are fields over which reductions of ρ_k exist (traces in the field: l of order 13 resp. 11, √5 in the field). Lemma H replaces the case-by-case search.
- More generally, Y⁵ = −εI and l^{2k+1} = ε^k (ε = ±1, t² = εt + 1) also work. In every variant the values of w at which the two traces coincide are never of the form l + l⁻¹ with l of odd order 2k+1 (computed, `round35_family_hubsep.py sym`).
- The 10th HUBOPEN case of R34 (F₃, hub x⁶y²xy², separated by A₅) is not of this shape and is not covered.

**Checks.**
- **Lean:** `lean/ACResearch/Round35/FamilyHub.lean` compiles with no errors or warnings (no sorry, no native_decide). `#print axioms` for `rho_hub`, `sep_of_trace`, `hub_sep` and `hub_not_conj` prints [propext, Classical.choice, Quot.sound]. Log: `results/round35_family_lean.txt`.
- **Computed, independent of Lean:**
  - `python3 -B experiments/round35_family_hubsep.py sym 7`: the relator identity holds exactly in ℚ(μ, τ) modulo (μ^{2k+1} − 1, τ² − τ − 1) for k = 1..7; trace formulas verified for general ε.
  - `num 40`: double-precision check of all variants, an independent code path (6560 representations, k ≤ 40, all ε, τ, μ; max |ρ(H_k) − I| = 8.3e−10, min |tr ρ(s) − tr ρ(tᵢ)| = 1.8e−3).
  - `certs 200` writes `certificates/round35_family_hubsep_sl2.txt` (600 SEP lines, k = 1..200, three partners each). The Round 32 checker `python3 -B experiments/round32_conj_sl2check.py certificates/round35_family_hubsep_sl2.txt` reports **600 valid, 0 invalid**. It recomputes W(X,Y) = I and tr u ≠ tr t over F_p.

## 2. (E_n): the torus layers of the two base families

E(n) has two base families (R34 §2; the existence of the two junctions is Lean for all n, R34 `second_junctions`). In **f0** the relator r_n = xⁿyx^{1−n}y = φ_{n−1}(x^{2n−1}y²) (φ_b: x ↦ x, y ↦ x^{−b}y) is the torus relator, of type T(2,2n−1), and W moves. In **f1**, W ~ θ′(x⁵y²) is the torus relator, of type T(2,5), and r_n moves. Here θ′ = θ∘ι, θ: x ↦ xyyy, y ↦ YYYXYYYXY (Lean `Round34.E562Family.thetaW`).

The family files come from `experiments/round35_family_efam.py N1 N2`. Each rep is checked: the frame applied to x^P y² is conjugate to the source relator, and the frame⁻¹-image of the other relator is the rep.
- f0: frame (1, −(n−1), 0, 1), rep = φ_{n−1}⁻¹(W).
- f1: frame (−1, 2, −3, 7), rep = θ′⁻¹(r_n).

For n = 4, 5 they reproduce the R34 data.

### 2.1 Key of f0

In Ḡ = ℤ/2 ∗ ℤ/N, N = 2n−1 = 2c+1 (c = n−1), the key of f0 has **11 syllables**. Its ℤ/N-exponents are

  (c+1, 2c, c+1, c+1, c, c+1, c+1, 2c, c+1, c, c),

all affine in c. This is exactly the setting of the Round 30 symbolic engine, in which the exponent bookkeeping is affine in (k, c) modulo N.

### 2.2 T(2,·) layer of f0 (proved, every n ≥ 4)

- **Uniform part (n ≥ 11).** `experiments/round35_family_ecsym.py` is `round30_family_ecsym.py` with this key (L = 22, β range 1..L/2). Output: 1642 types, **0 generic matches**, 1438 special lines examined, and exactly one solution family:
  - β = 3, r = 1, (A,B) = (−3,2) and (2,−3), k = c, for all c;
  - "uniform statement valid for c > C₀ = 9".
- **Exact part (n ≤ 60).** `round28_finiteness_gsol.py` on the 57 families n = 4..60 (`--ref` = the 12 elements of D). Every n gives:
  - "solutions=4 at slopes [(3n−2, −3), (3n−2, 3)]; cusp residue classes=0";
  - partners exactly at slopes (3n−2, 3) with R_src = [[−2,1],[−3,2]] = ρ_W and (3n−1, 3) with R_src = [[1,0],[3,−1]];
  - all [in ref], 0 outside.
- **χ-lifts of the solution family, uniform in c** (proved by hand; agrees with the program for n ≤ 60).
  - For u = (3c+1, ±3): v = (c+1, ±1), and reduction into the fundamental domain uses G = ((1, ∓P), (0,1)), giving v₀ = (−c, ±1).
  - The admissible lifts are M₂ = I, at slope (3n−2, 3) with ρ = ((−3c−2, (3c+1)(c+1)), (−3, 3c+2)) and source reflection ρ_W, and M₁ = S·G, at slope (3n−1, 3) with source reflection (1,0,3,−1).
  - Auxiliary data: M_u = ((3c+1, 2c+1), (3, 2)), q = (2c+1, 2), Φ = ((1, −c), (0, 1)), signs = [−1].
- **Cusp classes** (proved, for every m ≥ 2 and every n ≥ 3). None, by the case analysis of R30 Lemma 3.1 / §4.1:
  - At u = (1,0) a cusp form has a-syllables of which all but at most one are equal (or length ≤ 2). The f0 key has the values c+1 (6 times), c (3 times) and 2c (twice).
  - At u = (0,1) all a-syllables are ≡ −1 = 2c, or one is ≡ −2 and the rest ≡ −1 (or length ≤ 2). The key contains c+1 and c, neither ≡ 2c or 2c−1 mod 2c+1 for c ≥ 2.
  - The program confirms 0 cusp classes for n ≤ 60 (T(2,·)) and in the m ≥ 3 runs.

### 2.3 T(m ≥ 3) layer of f0

- **Uniform part (n ≥ 30).** `experiments/round35_family_ecsym_m3.py` (the R30 m ≥ 3 engine with this key): 14046 types, **0 generic matches**, 11775 special lines, **0 line matches**, "uniform statement valid for c > C₀ = 28".
- **Exact part (n = 4..32).** `round30_family_tmsol.py --check` on f0. Every one of the 29 families gives "Zbar-solutions m>=3,|n|>=3: 0 in F, 0 cusp classes; partner slopes (m, slope): 0". The run was stopped after n = 32, so n = 30–32 overlap the uniform range as a consistency check.

Together with §2.2 and the cusp lemma this proves **E0** for all n ≥ 4: T(2,·) by the uniform part for n ≥ 11 and enumeration for n ≤ 60; T(m ≥ 3) by the uniform part for n ≥ 30 and enumeration for n ≤ 32. As in R30, "proved" here means a computer-generated uniform case analysis plus exact enumeration. The engines are the R30 programs with the f0 key substituted; the substitution was checked by reproducing the program output for n ≤ 60.

### 2.4 f1 (T(2,5) side): computed, not uniform

- **Computed** (T(2,·) layer only; R34 §2 has the T(2,·) layers of both families for n = 4–7, 9–12 and the T(m ≥ 3) layers for n = 5, 6). `round28_finiteness_gsol.py` for n = 4..18: every n gives "solutions=4 at slopes [(7,−3),(7,3)]; cusp residue classes=0". The (A,B) values are (n−1, −n) and (−n, n−1). The partners are (7,3) with R_src = ρ_E = [[1,−1],[0,−1]] and (8,3) with R_src = [[1,0],[3,−1]], both in D.
- **Why it is not uniform yet.** In the f1 frame the key is 4·(3 3 2)^{n−2}·3·3·4·(3 2 2)^{n−2}·3, i.e. 6n−7 syllables, so the engine of §2.2 does not apply. Partial arguments (sketched in the scratch notes, not written out in full here; **heuristic** until written) exclude:
  - β = 1 slopes and 1 < α/β < 2 (single-class factors have length ≤ 4);
  - the same-sign case, since there are no syllables equal to 4 in the periodic parts.
- **What remains.** The mixed-sign case 2 < α/β ≤ 5/2, with slopes near 7/3 the critical ones. It needs a two-front/Fine–Wilf argument for the periodic blocks (3 3 2)^m and (3 2 2)^m, as in the R31 proof for F_c. **Open** (lead 1).

## 3. The undecided census classes

### 3.1 Method and the 38 decided classes

For the two-syllable shape G = ⟨x, y ∣ x^a y x^{−b} y, x y^c x y^{−d}⟩ (p = a+b, q = c+d):
- z₁ = x^p and z₂ = y^q are central (R34 §6).
- G is **perfect**, since the abelianization determinant (a−b)(c−d) − 4 = ±1 for these classes.

A non-trivial homomorphism G → PSL(2,F) therefore has perfect image. Such an image is neither in a Borel subgroup nor in the normalizer of a torus (both solvable), so it is irreducible and its centralizer in PSL(2,F̄) is trivial. Hence it kills z₁ and z₂ and factors through H = ⟨x, y ∣ x^p, y^q, (x^{−b}y)², (y^{−d}x)²⟩.

In trace coordinates (x, y, z) = (tr X, tr Y, tr XY), with U_n the Chebyshev polynomials of the second kind and tr(X^{−b}Y) = U_b(x)y − U_{b−1}(x)z, this means

  U_{p−1}(x) = 0, U_{q−1}(y) = 0, U_b(x)y = U_{b−1}(x)z, U_d(y)x = U_{d−1}(y)z, x² + y² + z² − xyz − 4 ≠ 0.

`experiments/round35_family_psl2.py` scans primes ℓ. Each hit is re-verified on the original relators (±I) together with non-commutation.

Hits were found for **30 order-12 and 8 order-0 classes**, so each of these 38 is a **non-trivial group** (proved per class). The certificates are in `certificates/round35_family_census_psl2.txt` (line format `QUOT r1 r2 l=L X=… Y=…`). They were checked by two independent checkers:
- `python3 -B experiments/round35_family_quotcheck.py certificates/round35_family_census_psl2.txt` → **38 valid, 0 invalid**;
- the generated GAP script `gap -q experiments/round35_family_quotcheck.g` → **38 valid, 0 invalid**.

The large primes (172171, 69239, 54377) were predicted by the norm computation below before the scan found them.

| census length | order-12 classes decided (ℓ) | order-0 decided |
|---|---|---|
| 24 | (6,3,6,5) 307; (5,4,7,4) 109; (4,3,8,5) 13 | — |
| 26 | 23, 1223, 467, 419, 631 | 43, 181, 181, 29 |
| 28 | 131, 1871, 1531, 307, 239 | 727, 2521, 857, 4861 |
| 30 | 79, 14519, 172171, 3673, 2143, 1483, 797, 251 | — |
| 32 | 69239, 389, 67, 67, 37, 54377, 13, 13, 139 | — |

The certificate file has the exact class for each prime.

### 3.2 The two remaining order-12 classes have no PSL(2) image at all

Eliminating z gives E(x,y) = U_b(x)U_{d−1}(y)y − U_d(y)U_{b−1}(x)x = 0. This is necessary even in degenerate cases, since it is a combination of the two linear conditions. Put

  R = Res_x(U_{p−1}(x), Res_y(U_{q−1}(y), E)) = ± ∏_{j,l} E(2cos(πj/p), 2cos(πl/q)).

Since U_{p−1}, U_{q−1} are monic with integer coefficients and split over ℤ[ζ], any common zero over F̄_ℓ reduces from a pair (j,l). So a non-trivial G → PSL(2,F) in characteristic ℓ forces ℓ ∣ R, and in characteristic 0 it forces R = 0.

`python3 -B experiments/round35_family_resultant.py 4,3,7,4 5,2,7,6 4,3,11,6 6,3,6,5` (exact sympy):

| class | (a,b,c,d) | p, q | R |
|---|---|---|---|
| C1 = (x⁴yx⁻³y, xy⁷xy⁻⁴), length 22, order 12 | (4,3,7,4) | 7, 11 | **1** |
| C2 = (x⁵yx⁻²y, xy⁷xy⁻⁶), length 24, order 12 | (5,2,7,6) | 7, 13 | **1** |
| (x⁴yx⁻³y, xy¹¹xy⁻⁶), length 28, order 0 | (4,3,11,6) | 7, 17 | **1** |
| control (6,3,6,5) | (6,3,6,5) | 9, 11 | 307⁴ (matches its certificate ℓ = 307) |

**Proposition** (proved, given the exact resultant). For C1, C2 and the order-0 class (4,3,11,6), every homomorphism G → PSL(2,F) (F any field) is trivial. The Galois-orbit norms (`round35_family_psl2.py norms`, 120 digits) are all ±1, an independent check.

### 3.3 Further tests on C1 and C2

- **R34.** Transitive quotients of degree ≤ 10: none. Coset enumeration over 1, ⟨x⟩, ⟨y⟩: fails.
- **This round** (computed). GQuotients of H (equivalent to G for simple targets): no epimorphism onto A₁₁, A₁₂, A₁₃, M₂₂, M₂₃ or M₂₄ (`experiments/round35_family_hquot.g`). For S₁₁–S₁₃ this is trivial, since G is perfect. Coset enumeration of H over ⟨x⟩ and over ⟨y⟩ fails at 12,000,000 cosets (`experiments/round35_family_hce.g`).
- **Simple quotients must have order divisible by 7·11 (C1) or 7·13 (C2).** In H, x and y have orders dividing 7 and 11 (resp. 13), and a simple image kills the centre; x ↦ 1 or y ↦ 1 would make the image cyclic, hence trivial. The cheapest non-PSL(2) groups with this property were tested with GQuotients (`experiments/round35_family_c12.g`; computed):
  - C1 → J₁ (order 175560): 0 epimorphisms; C1 → HS (order 44352000): 0;
  - C2 → Sz(8) (order 29120): 0; C2 → G₂(3) (order 4245696): 0;
  - C1 → McL: not completed (GAP workspace of 2 GB exhausted after about 8 minutes).
- **Low-index subgroups** (computed, GAP `LowIndexSubgroupsFpGroup` on G itself). The only subgroup of index ≤ 18 in C1, and of index ≤ 17 in C2, is G itself (C1: 290 s at index 18; C2: 295 s at index 17). So C1 (resp. C2) has no non-trivial transitive permutation representation of degree ≤ 18 (resp. ≤ 17); every non-trivial finite quotient has minimal faithful transitive degree ≥ 19 (resp. ≥ 18). R34 had degree ≤ 10.
- **Interpretation (heuristic).** In this census every other class of the shape has a PSL(2,ℓ) image (30/30 order-12). C1 and C2 are the only order-12 classes with no PSL(2) image in any characteristic. That makes them the best remaining chance for new trivial-group candidates outside the E and F families.
- **What would decide them.**
  - Triangle-group form (proved by substitution). For C1 put a = x^{−3}, c = y (so x = a², y = c): H₁ = ⟨a, c ∣ a⁷, c¹¹, (ac)², (c^{−4}a²)²⟩ = Δ(2,7,11)/⟨⟨g₁²⟩⟩ with g₁ = c^{−4}a². For C2 put a = x^{−2}, c = y: H₂ = Δ(2,7,13)/⟨⟨g₂²⟩⟩ with g₂ = c^{−6}a³.
  - In the Fuchsian representation g₁ and g₂ are **hyperbolic**: |tr| = 10.577 and 16.361, translation lengths 4.70 and 5.58 (computed, double precision). So H is the quotient of a cocompact triangle group by the *square* of a hyperbolic element. G = 1 iff H = 1, because z₁, z₂ are central and G is perfect.
  - Small cancellation over hyperbolic groups only handles large powers. Showing H infinite (a spelling theorem or the Tits alternative for such quotients) shows G ≠ 1.
  - An enumeration that terminates shows G = 1, and then G is a new candidate: record the torus layers and D.

### 3.4 Remaining order-0 classes

Order-0 classes (infinite local group) are not candidates. The order-0 classes (x⁵yx⁻²y, W), (x²yx²yx⁻¹y⁻¹x⁻²y⁻¹x⁻¹y, xyx⁻¹y²x⁻¹yxy⁻²xy⁻²) and (x⁶yx⁻³y, W) are not two-syllable and were not searched. (x⁴yx⁻³y, xy¹¹xy⁻⁶) has no PSL(2) image (§3.2). All four are **open**.

## 4. Theorem E

R34 reduced Theorem E (E(n) = 1 iff 5 ∤ 2n−1) to P_n = ⟨b, a ∣ b^{2n−1}, a², W(b⁻², ba)⟩ = K/⟨⟨b^{2n−1}⟩⟩ with K = ⟨b, a ∣ a², W(b⁻², ba)⟩. It suffices that b^{10} is central in K. The "only if" direction is Lean (`E_nontrivial`).

**Reduction to L (proved).**
- Since W ~ θ(x⁵y²)⁻¹ (Lean `thetaW`), W(b⁻², ba) = 1 iff u₀⁵v₀² = 1 with u₀ = θ(x)(b⁻², ba) = b⁻¹ababa and v₀ = θ(y)(b⁻², ba) = (ab⁻¹)³b²(ab⁻¹)³b²(ab⁻¹) (using a² = 1).
- So z = u₀⁵ = v₀^{−2} is central in K, and L := K/⟨z⟩ = ⟨b, a ∣ a², u₀⁵, v₀²⟩.
- If b^{10} is central in L and 5 ∤ 2n−1, then in L/⟨⟨b^{2n−1}⟩⟩ the element b is a power of b^{10}, hence central. Then L/⟨⟨b^{2n−1}⟩⟩ is abelian, a quotient of L^{ab} with b ↦ 0, and therefore trivial (b = 1 forces u₀ = a³ = a, so a = a⁵ = u₀⁵ = 1).
- Hence P_n is cyclic, generated by the image of z, and central. P_n is therefore abelian. P_n^{ab} = 1, since W has exponent sums (−1, −1), so W(b⁻², ba) ↦ b − a and P_n^{ab} = ⟨a, b ∣ (2n−1)b, 2a, b − a⟩ = 1. So P_n = 1.
- Thus **"b^{10} central in L" implies Theorem E**. This is weaker than the R34 requirement on K, since L is a quotient of K. L is generated by a and b subject to three proper powers (a², u₀⁵, v₀²).

**Index-2 form (proved, Reidemeister–Schreier).**
- Put c = ab⁻¹ and d = aca = b⁻¹a. Then u₀ = dc⁻², v₀ = c²d⁻¹c²d⁻¹c, dc = b⁻² and cd = ab⁻²a.
- The kernel of L → ℤ/2 (a ↦ 1, b ↦ 1) is N = ⟨c, d ∣ (dc⁻²)⁵, (cd⁻²)⁵, (c²d⁻¹c²d⁻¹c)², (d²c⁻¹d²c⁻¹d)²⟩. Conjugation by a swaps c and d.
- "b^{10} central in L" is equivalent to **(cd)⁵ = (dc)⁵ in N**: this is [a, b^{10}] = 1, and then (dc)⁵ commutes with c and with d.

**Computed.**
- GAP (`experiments/round35_family_L.g`): L/⟨⟨b^k⟩⟩ = 1 for k = 1, 3, 7, 9, 11, 13 and has order 2 for k = 2. The enumerations for k = 5, 10, 15, 20 and for L itself (over 1 and ⟨b⟩, 4,000,000 cosets) fail.
- SL(2,ℂ) character variety of L (`experiments/round35_family_Lchar.py`, sympy), with tr A = 0, β = tr B, γ = tr AB:
  - tr u₀ = −γ(β² + γ² − 3), and tr v₀ = −γ·(a sextic in γ).
  - With tr v₀ = 0 and tr u₀ = c ∈ {±φ, ±φ⁻¹} (U₀⁵ = ±I, U₀ non-scalar), eliminating γ gives β ∈ {±φ⁻¹} for c = ±φ and β ∈ {±φ} for c = ±φ⁻¹. So in every irreducible representation of this kind B has projective order 5.
  - This is consistent with b^{10} central, as is every finite quotient of K found (b of order 1, 2, 5, 10).
- No derivation of [b^{10}, a] = 1 was found. **Open.**

## 5. Files and commands

Written this round (track `family`):
- `lean/ACResearch/Round35/FamilyHub.lean` — Lemma H in Lean: `hub_sep`, `hub_not_conj`, `rho_hub`, `tr_s`, `tr_t1`, `tr_t2`, `tr_t3`, `sep_of_trace`, `trace_conj`, `trace_inv`, `lC_pow`, `lC_ne_one`, `real_ne`, `trace_ne`.
- `experiments/round35_family_hubsep.py` (sym / certs / num); `certificates/round35_family_hubsep_sl2.txt` (600 SEP lines).
- `experiments/round35_family_efam.py` (family files of E(n)); `experiments/round35_family_ecsym.py`, `experiments/round35_family_ecsym_m3.py` (uniform symbolic analysis of f0).
- `experiments/round35_family_psl2.py` (PSL(2,ℓ) scan and Galois norms); `experiments/round35_family_resultant.py` (exact resultant); `experiments/round35_family_quotcheck.py` and the generated `experiments/round35_family_quotcheck.g` (independent checkers); `certificates/round35_family_census_psl2.txt` (38 certificates).
- `experiments/round35_family_c12.g` (GQuotients onto J₁, HS, Sz(8), G₂(3) and LowIndexSubgroups for C1, C2), `experiments/round35_family_hquot.g` (GQuotients of H onto A₁₁–A₁₃, S₁₁–S₁₃, M₂₂–M₂₄), `experiments/round35_family_hce.g` (coset enumeration of H).
- `experiments/round35_family_L.g`, `experiments/round35_family_Lchar.py` (Theorem E: L and its character variety).
- `results/round35_family_En_torus.txt`, `results/round35_family_census.txt`, `results/round35_family_hub.txt`, `results/round35_family_lean.txt`.

Commands (from the repository root; heavy jobs with `nice -n 10 bash -c 'ulimit -v 3000000; …'`):

```
# Lemma H
export PATH=$HOME/.elan/bin:$PATH; (cd lean && nice -n 5 lake env lean ACResearch/Round35/FamilyHub.lean)
python3 -B experiments/round35_family_hubsep.py sym 7
python3 -B experiments/round35_family_hubsep.py num 40
python3 -B experiments/round35_family_hubsep.py certs 200 > certificates/round35_family_hubsep_sl2.txt
python3 -B experiments/round32_conj_sl2check.py certificates/round35_family_hubsep_sl2.txt      # 600 valid
# (E_n)
python3 -B experiments/round35_family_efam.py 4 60 > efam.fam; grep _f0_ efam.fam > f0.fam; grep _f1_ efam.fam > f1.fam
REFC="-2,1,-3,1;-2,1,-3,2;-1,0,-3,1;-1,0,0,-1;-1,1,-3,2;-1,1,0,1;1,-1,0,-1;1,-1,3,-2;1,0,0,1;1,0,3,-1;2,-1,3,-2;2,-1,3,-1"
python3 -B experiments/round28_finiteness_gsol.py f0.fam --ref "$REFC"          # n = 4..60
head -15 f1.fam > f1_4_18.fam; python3 -B experiments/round28_finiteness_gsol.py f1_4_18.fam --ref "$REFC"
head -37 f0.fam > f0_4_40.fam; python3 -B experiments/round30_family_tmsol.py f0_4_40.fam --check
python3 -B experiments/round35_family_ecsym.py; python3 -B experiments/round35_family_ecsym_m3.py
# census
python3 -B experiments/round35_family_psl2.py census 3000                       # first pass; larger primes with 'scan'
python3 -B experiments/round35_family_psl2.py scan 300 320 xxxxxxyXXXy,xyyyyyyxYYYYY
python3 -B experiments/round35_family_psl2.py norms xxxxyXXXy,xyyyyyyyxYYYY xxxxxyXXy,xyyyyyyyxYYYYYY
python3 -B experiments/round35_family_resultant.py 4,3,7,4 5,2,7,6 4,3,11,6 6,3,6,5
python3 -B experiments/round35_family_quotcheck.py certificates/round35_family_census_psl2.txt
gap -q -o 2g experiments/round35_family_quotcheck.g < /dev/null
gap -q -o 2g experiments/round35_family_c12.g < /dev/null
gap -q -o 2g experiments/round35_family_hquot.g < /dev/null; gap -q -o 2g experiments/round35_family_hce.g < /dev/null
# Theorem E
gap -q -o 2g experiments/round35_family_L.g < /dev/null; python3 -B experiments/round35_family_Lchar.py
```

## 6. Leads for Round 36

1. **f1-half of (E_n).** Prove the T(2,5)-side statement for all n. The key is 4·(332)^{n−2}·33·4·(322)^{n−2}·3. Only the mixed-sign slopes 2 < α/β ≤ 5/2 remain. A two-front / Fine–Wilf argument on the periodic blocks, as in R31 for F_c, should finish it; together with §2.2–2.3 that gives (E_n) for every n.
2. **Decide C1 and C2.** These are the only order-12 census classes with no PSL(2) image in any characteristic. Either show H (a one-relator quotient of Δ(2,7,11), resp. Δ(2,7,13), by a square) infinite, or get an enumeration to terminate (ACE/kbmag are not installed; a Todd–Coxeter with Felsch strategy over ⟨x⟩ with more memory, or a hand-guided enumeration). A trivial one is a new candidate outside both families.
3. **Theorem E via L.** Show that b^{10} is central in L = ⟨b, a ∣ a², (b⁻¹ababa)⁵, ((ab⁻¹)³b²(ab⁻¹)³b²(ab⁻¹))²⟩, equivalently (cd)⁵ = (dc)⁵ in the index-2 subgroup N = ⟨c, d ∣ (dc⁻²)⁵, (cd⁻²)⁵, (c²d⁻¹c²d⁻¹c)², (d²c⁻¹d²c⁻¹d)²⟩ (§4). The character variety says b has projective order 5 in every irreducible SL(2,ℂ) representation, so look for an amalgam or HNN splitting of N, symmetric under c ↔ d, in which (dc)⁵ is visibly central.
