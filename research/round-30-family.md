# Round 30 — track `family`

**No disproof is claimed.** Ŝ(U) is not proved finite for any U. The torus layers (L1)/(L2) are now closed exactly for F_c with c ∈ {3, 5, 6, 8, 9, 11, 12}, so for them only the bridge layer (L3) remains. Two statements are proved for every c ≥ 3: the B-half of (E_c), and that B_c has no T(m ≥ 3) junctions.

Notation follows research/round-29-family.md (F_c = (x⁴yXy, y^{c+1}xY^cx), the families A = A_c of type T(2,5) and B_c of type T(2,2c+1), D₆ = ⟨R_A, R_B⟩, Γ = ⟨ρ_A, ρ_B⟩) and research/round-29-bridges.md (Theorem A_m, Lemma W_m). "Partner" means a T(m,n) twist form, m ≥ 3, |n| ≥ 3, in the same G-conjugacy class as the source family with admissible χ. |n| = 2 is the T(2,·) layer; |n| ≤ 1 gives no torus family.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | Cusp-class lifting is implemented in a new exact enumerator of T(m ≥ 3, ·) junctions, `experiments/round30_family_tmsol.py` (§1). With R29 Theorem A_m and Lemma W_m it lists **all** T(m ≥ 3,·) junctions of a torus family at every length. | method; reduction proved (§1.1, from R27 Thm 4.1/4.6 and R29 A_m/W_m) |
| 2 | Validation on the 3 classes where R29's Python and C++ engines disagreed (E65, E203, E289; 29 order-4 families): the new enumerator and the fixed C++ engine `round29_bridges_mslopes.cpp` now agree on 29/29 families. All 66 lifts were rebuilt as explicit automorphisms and re-checked in F₂. | computed (2 engines) |
| 3 | C4, all 57 known families (`results/round27_twisted_families_c4.fam`): every T(m ≥ 3,·) junction is listed exactly, at every length. There are 6 F-slope Ḡ-solutions (none lifts to G) and 80 cusp classes, giving 44 (m, slope) partner pairs, **all with m = 5**. 168/168 lift re-checks pass. The C++ engine agrees on 57/57 families. Its 186 frame comparisons all lie in D₆. | computed (2 engines) |
| 4 | Shape of C4's chain (L2). The A-family (f0) has 2 cusp classes, giving 5 partner slopes. Each of the 41 other T(2,n) families has exactly 2 cusp classes, both at m = 5 and slope (1,0), with partner progressions n′ ≡ ±k (mod 5n). Here k ∈ {8, 17, 33, 42, 47, 58, 63, 67} is the type of the family's T(5,·) parent. The frames are I or R_A. The B-family (f1), the 15 T(5,·) families and the T(3,4) seed have none. | computed for the 57; uniform statement conjectured |
| 5 | **F_c, c ≥ 3: no T(m ≥ 3,·) junctions at all.** Neither A_c nor B_c has a T(m,n) Ḡ-solution with m ≥ 3, |n| ≥ 3: none at F-slopes and no cusp classes, at every length. For B_c this is shown for **every c ≥ 3**: by a uniform symbolic case analysis for c > 16 (§4.4) and by exact enumeration for c = 3–40. For A_c it is shown for c = 3–9, 11, 12; A_c has no cusp classes for any c ≥ 3 (Lemma 3.1). | B_c: proved (computer-generated uniform analysis, §4.4) + computed (exact, c = 3–40). A_c: computed (exact Python; C++ second check for c = 3, 5, 6, 8); Lemma 3.1 proved |
| 6 | Consequence. For each c where #5 and (E_c) are both computed, the whole torus skeleton of F_c is the Γ-orbit of {A_c, B_c}, and all its reflections and frames lie in D₆. This is R29 Theorem 3.3 together with #5. So for F₃ = R107, F₅ = V20b, F₆, F₈, F₉, F₁₁, F₁₂ (the candidates c ≢ 1 mod 3 in this range), finiteness of Ŝ reduces to the **bridge layer (L3) alone**. | proved, given the computations #5 and R29 (E_c) |
| 7 | B_c has no cusp classes, for any c ≥ 2 and any m ≥ 2 (§4.1). | proved |
| 8 | **(E_c), B-half, for all c ≥ 2.** For c > 9 the T(2,·) Ḡ-solutions of B_c are exactly the 4 known ones (slope (c, ±1), (A,B) ∈ {(4,−1), (−1,4)}). Their χ-lifts are worked out by hand for all c and give exactly the partners at slopes (c,1) [R_A] and (c+1,1) [R_B R_A R_B]. For c ≤ 40 the statement is R29's exact computation. | proved: computer-generated uniform case analysis for c > 9 (§4.2), hand proof of the lifts (§4.3). Checks: numerical re-reduction at 13 values of c ≤ 101; lift formulas for c ≤ 2000; R29 exact batch for c ≤ 40 |
| 9 | (E_c), A-half (key length 4c+2 in ℤ/5∗ℤ/2): open beyond R29's list (c = 2–40, 45, 50, 60, 80). There is a reduction idea (§5). | open |
| 10 | Bridges for F₃/F₅ (question 4): not attempted this round. By #6 they are now the only open layer for these presentations. | open |

## 1. Exact T(m ≥ 3,·) enumeration with cusp-class lifting

### 1.1 Reduction (proved from earlier rounds)

Let V be a torus family of type (P,Q) with key c̄ ∈ Ḡ = ℤ/P∗ℤ/Q, |c̄| = L, and admissible χ₀. Suppose a T(m,n) form (m ≥ 3, |n| ≥ 3) W = p^{n+s} q (p^s q)^{m−1} is G-conjugate to V's key with χ(W) = ±χ₀. By R29 Theorem A_m and Lemma W_m, W is Stab₀-equivalent to one of two kinds:

- (a) a form at a slope u ∈ F = {2/Q ≤ |u₁/u₂| ≤ P/2} with 2·min ≤ L, m ≤ L/2 + 1, and explicit (n, s) windows. This part is the same as R29 `round29_bridges_tmsol.py`.
- (b) a form at a cusp u ∈ {(1,0), (0,1)} with m ≤ L/2 + 2.

R29 enumerated (b) only at the level of Ḡ-classes and did not lift them. Here they are lifted.

*Cusp classes.* Take u = (1,0), p = x, q = y, o = P. The Ḡ-image of W(A,s) = x^A y (x^s y)^{m−1} depends only on (A mod o, s mod o). Fix a class (A₀, s₀). Its words have v = ab W = (N, m) with N = A + (m−1)s ∈ N₀ + oℤ, and n = N − ms.

- The parabolic α_A (y ↦ y x^P, matrix A) maps the class to itself and shifts N by o·m. So up to Stab₀ the class is the union of m orbits, through v_t = (N₀ + o t, m), t = 0, …, m−1.
- Each v_t is lifted by R27 Theorem 4.6, whose proof uses only v, χ and Γ₀′: μ(σ) = s⁻¹N₀⁻¹G, with N₀ ∈ {I, S, τ, B⁻¹} and s ∈ {I, β̄_P} when Q = 2.
- For a fixed v_t, all words of the class with that v (s = s₀ + oj) are equal in G_{P,Q}, because x^P is central. They give the progression of partner types T(m, |n|) with n ≡ N_t − m s₀ (mod m·o). These are the R26 Lemma 3.4 progressions, now obtained exhaustively.
- At u = (0,1) (p = y, q = X, o = Q) the same holds with v = (−m, N), and α_B shifts N by −o·m.

So for every family the output is the complete, finite list of T(m ≥ 3,·) junction slopes, with a full progression at each cusp junction. *Independent re-check (`--check`):* each lift M is rebuilt as a word in α_A (y ↦ y x^{kP}), α_B (x ↦ x y^{kQ}) and α_S (y ↦ Y). The script asserts that the matrix equals M, applies the automorphism to a concrete word of the class, and checks the Ḡ-necklace and χ of the image directly in F₂.

### 1.2 Validation against the C++ engine (computed)

`results/round30_family_validation_o4.txt` covers E65 (15 families), E203 (5) and E289 (9). The (m, slope) partner sets of the two engines agree family by family, 29/29, in the normalisation m < |n|, m ≤ 7, height ≤ 400 (`round30_family_cmp.py`). Lift re-checks pass: 34 + 20 + 12, with 0 failures. This includes the R29 discrepancies:

- E203_f0: m = 3 at (1,1), (6,1); m = 7 at (1,0), (1,±2), (13,2), (15,2).
- E289_f0: m = 5 at (1,0), (1,2), (13,2).
- E289_f6: m = 5 at (1,0).
- E65: m = 3/4 at (1,0) for the T(3,·) and T(4,·) families.

These were exactly the cusp junctions that R29's Python enumerator did not lift.

## 2. C4: all T(m ≥ 3,·) junctions of the 57 known families (computed)

Output files: `results/round30_family_tmsol_c4.txt` (Python, exact) and `results/round30_family_cpp_c4.txt` (C++, depth 0, `--ref d6`, H = 400 for m ≤ 7 and H = 80 for 8 ≤ m ≤ 14).

- Totals: 6 F-solutions, all at m = 3 (4 in f0 and 2 in f14). None has an admissible lift. There are 80 cusp classes and 44 partner (m, slope) pairs, 168 lift checks and 0 failures. The m-ranges cover the proved bounds (L = 10 for every family, so m ≤ 6 at F-slopes and m ≤ 7 at cusps).
- f0 (A-family, T(2,5)) has 2 cusp classes at m = 5:

| Slope | Progressions (mod 25) |
|---|---|
| (1,0) | n ≡ 8, 17 |
| (1,−2) | n ≡ 7, 18 |
| (1,2) | n ≡ 2, 23 |
| (9,2) | n ≡ 2, 23 |
| (11,2) | n ≡ 7, 18 |

  These are R26's T(5, 8+25j), T(5, 17+25j), … chains.
- Every other T(2,n) family (41 of them): 2 cusp classes, m = 5, slope (1,0), n′ ≡ k and 5n − k (mod 5n). The value of k is:

| Families | k |
|---|---|
| f14–f30 | 8 |
| f31–f38 | 17 |
| f39–f42 | 33 |
| f43–f44 | 42 |
| f45–f46 | 58 |
| f47–f48 | 67 |
| f52–f53 | 47 |
| f54–f55 | 63 |

  For example, f14 = T(2,11) gives n′ ≡ 8, 47 (mod 55). These are the types of f3 = T(5,8) and f49 = T(5,47). The C++ frame comparisons give frames I and R_A respectively.
- f1 (B-family), the 15 T(5,·) families and seed T(3,4) have no partners.
- Second check: the C++ engine shares no code with the Python enumerator. It agrees on all 57 families (`round30_family_cmp.py --mmax 14`). The C++ hits that the normalisation drops are only n = ±2 (T(2,·) seen from the other side) or |n| < m (the same word counted at m′ = |n|). Its 186 FRAMECMP lines are all `[in ref]` for ref = D₆ (closure of −I, R_B, −R_A): 91 × I, 91 × R_A, and 4 from T(2,·) junctions (R_B, R_B R_A R_B type). 266 words are VERIFIED.
- Meaning for (L2): within the 57 known families there is no T(m ≥ 3) escape. The chain is bipartite: T(2,n) ↔ T(5,·) through m = 5 cusp lifts, with frames in {I, R_A}. A uniform proof for C4's infinitely many families would need the analogue of (E_c) for every T(2,n) and T(5,k) key of the chain. That is **open**, and is Lead 3.

## 3. F_c, c ≥ 3: the T(m ≥ 3) layer is empty (computed)

Command: `python3 -B experiments/round30_family_tmsol.py FAM --check`, where FAM is one source family. The A_c family is `FAMILY Fc_A 5 2 (xy)^{c+1}x(YX)^{c−1}Y 1,-1,0,1`. The B_c family is `FAMILY Fc_B 2c+1 2 (x^c y)^4 x Y X^{c−1} 0,1,1,-c`. Output: `results/round30_family_tmsol_fc.txt`.

| Family | c with no Ḡ-solution (m ≥ 3, \|n\| ≥ 3) at F-slopes and no cusp class | m-range (proved bound) |
|---|---|---|
| B_c (L = 10) | 3–40 (every c, including c ≡ 1 mod 3); all c ≥ 3 by §4.4 | m ≤ 6 (F), ≤ 7 (cusps) |
| A_c (L = 4c+2) | 3–9, 11, 12 (A₁₂ took about 3 min; the cost grows roughly like c³) | m ≤ 2c+2 (F), ≤ 2c+3 (cusps) |

Second check: the C++ engine (`results/round30_family_cpp_fc.txt`, c = 3, 5, 6, 8, both families, H = 400 for m ≤ 7 and H = 60 for 8 ≤ m ≤ 19) agrees on 8/8 families. Its only m ≥ 3 hits have n = ±2: for example, A₃ at m = 7, n = ±2 is the T(2,7) = B₃ junction. All 32 of its frame comparisons are in D₆.

This sharpens R29's bounded statement ("no T(m,·) junctions of length ≤ 150 for c ≥ 3") to an exact one at every length for these c. C4 = F₂ is the exception: its A-family has the two m = 5 cusp classes that generate the whole T(5,·)/T(2,·) chain.

**Lemma 3.1 (proved). For c ≥ 3, A_c has no cusp classes, for any m ≥ 2.** key_A = (ab)^{c+2}(a⁻¹b)^{c−1} has a-syllables 1^{c+2} 4^{c−1} in ℤ/5.

- At u = (1,0) the image of x^A y (x^s y)^{m−1} is cyclically a word whose a-syllables are (A′, s^{m′−1}). Here (A′, m′) = (A, m) when A, s ≢ 0. When A ≡ 0 the two b's merge and the syllables are (2s, s^{m−3}), i.e. (A′, m′) = (2s, m−2). When s ≡ 0 the word has length ≤ 2. So all but at most one syllable are equal. The key has c+2 ≥ 5 syllables equal to 1 and c−1 ≥ 2 equal to 4, so this is impossible. (For c = 2, 1⁴4¹ is of this form: these are C4's two classes.)
- At u = (0,1) the image of y^A X (y^s X)^{m−1} has a-syllables (−1)^m (A, s odd), (−2, (−1)^{m−2}) (A even, s odd), or length ≤ 2 (s even). The key contains the syllable 1 ≢ −1, −2 (mod 5), so this is impossible.

Together with §4.1 (B_c), the T(m ≥ 3) question for F_c, c ≥ 3, is purely an F-slope question with explicit finite windows. The exact enumerator answers it for the c listed above. A uniform answer for all c is Lead 2.

**Consequence (proved given computations).** Let c be such that (E_c) holds (R29: c = 2–40, 45, 50, 60, 80) and A_c, B_c have no T(m ≥ 3) partners (here). Γ ⊆ stab F_c permutes families and junctions, so the families reachable from {A_c, B_c} by chains of T(m,·) junctions (m ≥ 2) form the T(2,·)-skeleton 𝔗₂(F_c) = Γ·{A_c, B_c} of R29 Theorem 3.3. All its hidden reflections and frame comparisons lie in D₆. So layers (L1) and (L2) are closed for F_c at these c. Any element of Ŝ(F_c) outside D₆ would have to come from a bridge (L3).

## 4. (E_c) for B_c, uniformly in c

### 4.1 No cusp classes (proved)

key_B = (a^c b)³(ab)², with a-syllables (c, c, c, 1, 1) in ℤ/(2c+1). The case analysis is the one in Lemma 3.1.

- At u = (1,0) the cyclic image of x^A y (x^s y)^{m−1} has a-syllables (A′, s^{m′−1}): (A, s^{m−1}) if A, s ≢ 0; (2s, s^{m−3}) if A ≡ 0; length ≤ 2 if s ≡ 0. Matching 5 syllables would need at least 4 equal ones. The key has at most 3 equal syllables, since c ≢ 1.
- At u = (0,1) the image of y^A X (y^s X)^{m−1} has a-syllables all ≡ −1, or (−2, −1, …, −1), or length ≤ 2. The key contains 1 and c, and neither is ≡ −1 or −2 mod 2c+1 for c ≥ 2.

This holds for every m ≥ 2 and every c ≥ 2.

### 4.2 F-slope solutions: uniform case analysis (proved, computer-generated; `experiments/round30_family_ecsym.py`)

By R28 Corollary 3.2, a T(2,·) Ḡ-solution at an F-slope is γ^A η γ^B η. Here γ is the image of the Christoffel word p(u), η is that of its left Farey parent, u = (α, ±β), 1 ≤ α/β ≤ c + ½, 2β ≤ 10, n = A − B odd, 3 ≤ |n| ≤ 10/(2β) + 2, and |B| ≤ B_max(n) (the R28 gsol window, which depends only on L, β and ‖η‖).

Write α = kβ + r. Every x-run of p and of q has length k + offset, where the offset ∈ {0, 1} depends only on (β, r). This was checked by direct comparison for β ≤ 5, k < 60, with 0 mismatches. So there are 356 c-independent types (β, r, A, B).

Each type is reduced in ℤ/(2c+1)∗ℤ/2 symbolically, with exponents as affine forms s_k k + s_c c + s_1 mod 2c+1:

- In the generic region every form with s_k ≠ 0 is treated as nonzero, and every such test is recorded. No generic word matches the key, because generic exponents have s_c = 0 while key exponents have s_c = 1.
- The recorded vanishing loci are the lines s_k k = P′c + R′. 397 special lines are examined. Each line that meets 1 ≤ k ≤ c for infinitely many c is parametrised (c = dc′ + c₀, k = e₁c′ + e₀) and re-reduced modulo 2dc′ + 2c₀ + 1.
- Lines that leave the domain, and the at most one exceptional c′ per normalised form, contribute to the bound C₀.

Output (`results/round30_family_ecsym.txt`): for c > C₀ = 9 the only solutions are β = 1, r = 0, k = c, (A,B) ∈ {(4,−1), (−1,4)}, at slopes (c, ±1). Hand check for β = 1: the exponent sequence is (1, k^{A−1}, 1, (−k)^{|B|−1}), of length 2|n|, which forces k = c and {A, B} = {4, −1}. For 2 ≤ c ≤ 40 the statement is R29's exact enumeration (`round28_finiteness_gsol.py`, an independent code path). Numerical second check of the symbolic reduction: `round30_family_ecsym_numcheck.py` evaluates all 356 types at every k ≤ c for c ∈ {3,…,11, 17, 33, 64, 101}. It finds exactly these 4 solutions each time.

### 4.3 χ-lifts for every c (proved by hand)

Take v₁ = ab = (3c+2, 3) at slope (c, 1) with q = x. Reduction into F gives G = A⁻¹ and v₀ = (−3c−1, 3), which is interior to F. The candidates are {I, β̄, A⁻¹, β̄A⁻¹}, with χ = 1, 1, −12c−5, −12c−5. So the admissible lifts are I and β̄. They give partner slopes (c,1) and (c+1,1).

For v₂ = (3c+2, −3) we get G = A. The candidates are {A, β̄A, SA, β̄SA}; the first two are admissible, giving the same two slopes.

Reflections: at (c,1), M = [[c,1],[1,0]], t = 3 and M⁻¹ = Φ_B, so R_src = R_A. The slope (c+1,1) is the β̄-image, so R_src = R_B R_A R_B. `round30_family_ecsym.py --lifts` re-derives these with the R28 `chi_lifts` code for c = 1–2000, with 0 mismatches.

With R29 Theorem 3.3, the B-half of (E_c) is unconditional for every c ≥ 2. The T(2,·)-closure theorem still needs the A-half.

### 4.4 B_c has no T(m ≥ 3,·) junction, for every c ≥ 3 (proved, computer-generated; `experiments/round30_family_ecsym_m3.py`)

The engine of §4.2 is applied to the twisted words W = γ^{n+s} η (γ^s η)^{m−1}, using the F-slope windows of R29 Theorem A_m (the same windows as `round30_family_tmsol.py`): 3 ≤ m ≤ 6, |n| ≥ 3, gcd(|n|, m) = 1, |n| ≤ 10/ℓ + 2, and the explicit s-window. That gives 1000 c-independent types and 1215 special lines.

- Result: no generic match and no line match. The statement is valid for c > C₀ = 16.
- Together with §4.1 (no cusp classes), B_c has no T(m ≥ 3) partner for any c > 16. The exact enumerator covers c = 3–40.
- Numerical re-check (`round30_family_ecsym_numcheck.py --m3`): every type is evaluated at every k ≤ c for c ∈ {3, 5, 8, 11, 17, 18, 33, 50}, with 0 hits. The script also asserts that the m = 2 specialisation of the word builder equals the builder that found the 4 solutions of §4.2.
- Caveat: there is no positive control at m ≥ 3, because no solution exists. The matching code is the one that finds the m = 2 solutions.

## 5. (E_c), A-half (open) — reduction idea

In ℤ/5∗ℤ/2, a⁻¹b = b(ab)⁻¹b, so key_A = (ab)^{c+2}(a⁻¹b)^{c−1} = γ^{c+2} η γ^{−(c−1)} η with γ = ab and η = b. The key's a-exponents are only ±1. In γ^A η γ^B η the syllables of γ^A that are untouched by cancellation keep their exponents. For slopes in F (1 ≤ α/β ≤ 5/2) these exponents lie in {1, 2} (or {3, 4}). So once |A| exceeds a constant, γ must be the image of xy (slope (1, ±1)).

The remaining cases are |A| ≤ const with β ≤ 2c+1. They should reduce to a finite, c-periodic check of the merged junction pieces (at most 4 syllables). Not done; Lead 2.

## 6. Reproduction

```
cd /home/user/ac-conjecture-proof
# §1.2 validation (o4/NAME.fam = NAME block of results/round29_bridges_order4_families.txt)
python3 -B experiments/round30_family_tmsol.py o4/E203.fam --check > py_E203.txt
python3 -B experiments/round30_family_cmp.py py_E203.txt results/round29_bridges_o4_ms29.txt.gz --prefix E203_
# §2 C4 (Python ~15 min; C++ ~2 min)
nice -n 10 bash -c 'ulimit -v 3000000; python3 -B experiments/round30_family_tmsol.py results/round27_twisted_families_c4.fam --check > py_c4.txt'
g++ -O2 -march=native -std=c++17 -o mslopes29 experiments/round29_bridges_mslopes.cpp
nice -n 10 bash -c 'ulimit -v 3000000; ./mslopes29 --families results/round27_twisted_families_c4.fam --H 2:400,3:400,4:400,5:400,6:400,7:400,8:80,9:80,10:80,11:80,12:80,13:80,14:80 --ref d6 --verify 1500 --depth 0 --maxfam 100 > cpp_c4.txt'
python3 -B experiments/round30_family_cmp.py py_c4.txt cpp_c4.txt --prefix c4_ --mmax 14
# §3 F_c (one family per file, format of §3)
python3 -B experiments/round30_family_tmsol.py F8_A.fam --check
# §4
python3 -B experiments/round30_family_ecsym.py --lifts
python3 -B experiments/round30_family_ecsym_numcheck.py
python3 -B experiments/round30_family_ecsym_m3.py
python3 -B experiments/round30_family_ecsym_numcheck.py --m3
```

## 7. Files written

- `experiments/round30_family_tmsol.py`: exact T(m ≥ 3) enumerator with cusp-class lifting and `--check`.
- `experiments/round30_family_cmp.py`: compares the Python and C++ partner sets.
- `experiments/round30_family_ecsym.py`: uniform (E_c) B-half and lift check.
- `experiments/round30_family_ecsym_m3.py`: uniform T(m ≥ 3) analysis for B_c.
- `experiments/round30_family_ecsym_numcheck.py`: numerical second checks (`--m3` for §4.4).
- `results/round30_family_validation_o4.txt`, `results/round30_family_tmsol_c4.txt`, `results/round30_family_cpp_c4.txt`, `results/round30_family_tmsol_fc.txt`, `results/round30_family_cpp_fc.txt`, `results/round30_family_ecsym.txt`.

No Lean file and no certificate were produced this round: no escape was found, so there was nothing to certify.

## 8. Leads for Round 31

1. **Bridges (L3) for F₃ = R107 and F₅ = V20b.** By §3 these are now the only open layer for these presentations. Run closed Aut-quotient searches (`round25_c4_orbit.cpp`) and look for any non-torus excursion. If an escape appears, try to transfer it to all c through parameter-c identities (FamilyW's central twist).
2. **A_c uniformly in c.** Two statements are needed for all c: the A-half of (E_c), and the absence of F-slope T(m ≥ 3) solutions (cusps are excluded by Lemma 3.1). The key length 4c+2 grows, so the types are not c-independent. Use the syllable argument of §5 (the exponents ±1 force γ = ab once |A| is large), then a periodic check of the bounded cases. With both, (L1) and (L2) close for every F_c, c ≥ 3.
3. **C4 (L2).** Prove uniformly that the T(2,n) ↔ T(5,k) chain closes, with frames in {I, R_A}. This is the analogue of (E_c) for the chain's keys, all of length 10 (§2).
