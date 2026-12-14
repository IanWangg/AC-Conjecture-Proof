# Round 37, track `uniform`: uniform separation families for the cross-family cases

**No disproof is claimed.** Nothing below produces an element of Ŝ(U) outside D for any candidate, and nothing proves
Ŝ(U) finite. Every result is a separation (a "no" to a cross-family question), which keeps the candidates alive. What is
new is that one recurring mechanism, the resistant relator family W2_k, is now closed **uniformly in k** for all the
partner shapes ever met on it.

Sections:
- §0 results
- §1 classification of the pooled cases (question 1)
- §2 W2_k: four k-uniform permutation models, Lemma U1 (Lean), the locality lemma, small k (question 2)
- §3 what is and is not shown
- §4 reproduction and files
- §5 leads for Round 38

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Pool and classification.** The certificate and result files of Round 36 contain **1,682 distinct separated cases** (key: W up to rotation and inversion, {u, v} up to rotation and inversion), plus the 420 synthetic W2_k cases of `round36_fthree_fam2.txt` (≈ 2,100 in all). Separators: permutation actions of degree ≤ 7 for 804 cases, degree 8 for 258, degree 9–10 for 31; I_ℓ covers for 110; SL/PSL/GL(2,p) or A_n quotients for 337; 141 by fthree keys. There are 501 relator shapes. **65 shapes recur with ≥ 2 values of the run length K, covering 594 cases.** The largest: x^K y⁻¹x⁻¹y⁻¹xy x^{−(K−1)} y² (115 cases, K = 3, 5, 6; F₃, V20b, V22/V20a), x^K y⁻¹ x^{−(K−1)} y x⁻¹ y⁻² x^{−(K−1)} y (65; K = 4, 6), **W2_k** (61; k = 3, 5, 6), the Lemma R relative x^K y⁻¹x⁻¹yx⁻¹y⁻¹x^{−(K−1)}y² (47; K = 4, 6, 7), x^K y⁻² x⁻¹ y² x^{−(K−1)} y⁻² x⁻¹ y² (46; V20c, V22). The K-values follow the candidates: F₃ ↔ k = 3, V20b ↔ 5, V22 ↔ 6. | computed (`experiments/round37_uniform_classify.py`, `results/round37_uniform_classify.txt`) |
| 2 | **Lemma U1 (every k ≥ 2, every m with 3 ∤ m, every ε).** In G_k = ⟨x, y \| W2_k⟩, W2_k = x^k y x⁻¹ y⁻³ x y x^{−k} y², the partner P(m, ε) = x^k y^ε x⁻¹ y^m x^{−k} y^ε is conjugate to neither u nor u⁻¹ for u ∈ {T⁺, T⁻, Q, Q′} and for u = P(m′, ε′) with 3 \| m′; more generally for every u with ρ_k(u)^{2k} = 1. The representation has degree 2k+1: x ↦ shift on ℤ/2k fixing a point o, y ↦ (o, 0, k). | **Lean** `ACResearch.Round37.UniformW2.U1_sep`, `U1_sep_PP`, `U1_sep_of_pow` (standard axioms only) |
| 3 | **Three more k-uniform models** (right action, x = shift i ↦ i+1 on ℤ/n): **A**: n = k−1, two extra points a, b, y = (0, 2, 1, a, b) (degree k+1); **B**: n = 4k, y = (0, k)(2k, 3k)(k+1, 2k+1, 3k+1); **B′**: n = 4k, y = (0, k)(2k, 3k)(k+1, 3k+1, 2k+1) (degree 4k). Each kills W2_k for every k (A for k ≥ 5, B and B′ for k ≥ 2). Cycle types: in A, ρ(T⁺) has type (1, 2, k−2) and ρ(T⁻) is a (k+1)-cycle; in B, ρ(T⁺) is a 4k-cycle and ρ(T⁻) has type (k, k, 2k). | **proved** for every k (locality Lemma L, §2.4, plus one finite window computation per model); computed for every k ≤ 400 (`round37_uniform_models.py`) and independently in GAP for 5 ≤ k ≤ 40 (`round37_uniform_modelcheck.g`) |
| 4 | **W2_k closed for all k.** For every k ≥ 5, each of the 33 pair shapes met on W2_k (Round 36 §2.5: T⁺/T⁻, T/P, T/Q, P/P, P/Q, Q/Q′ with m ∈ {±2, ±3, ±5, ±8}) is separated by at least one of U1, A, B, B′. For k ≥ 2, U1, B and B′ alone separate 30 of the 33 shapes. In particular **T⁺ ≁ (T⁻)^{±1} for every k ≥ 2** (B, B′); this is the pair behind the resistant F₃ cases 10 and 15, which needed the binary icosahedral group at k = 3. | proved (2, 3 and Lemma L); the table of which model separates which pair is in `results/round37_uniform_models.txt` |
| 5 | **Small k.** For k = 1, 2, 3, 4 all 132 (k, pair) cases have certificates: 107 by SL/PSL/GL(2,p), p ≤ 11, 21 by permutation actions of degree ≤ 9, and 4 (k = 1 only) by the Round 36 I₃ cover, re-confirmed as non-conjugacy in a finite quotient of order 10,628,820. | computed (`certificates/round37_uniform_w2_smallk.txt`; coordinator checker `round36_coord_sepcheck.py`: 107 MAT OK, 21 PERM OK; GAP `round36_fthree_covercheck.g` MODE quotient 4/4) |
| 6 | **The real cases.** All 61 real W2_k cases among the 1,682 (F₃ at k = 3, V20b at k = 5, V22 at k = 6) have both partners in {T^±, P(m, ε), Q, Q′}. 58 are separated by a uniform model at their own k. The other 3 (k = 3: P(−2,−)/P(2,+), P(2,+)/P(−5,+), P(5,−)/P(−5,+)) are separated by the small-k certificates. So the W2_k mechanism is closed at every bound for all three candidates, as far as the partner families T, P, Q, Q′ go. | computed (`round37_uniform_w2cases.py`, `results/round37_uniform_w2cases.txt`) |
| 7 | **Negative results that shaped the search.** (a) The reduced group ⟨x, y \| x⁻¹yx⁻¹y⁻³xyxy²⟩ (the image of G_k when x^{k+1} is central) has only finitely many irreducible SL(2, ℂ) characters, all with x of order 4 or of infinite order. So "x^{k+1} = ±I" SL(2) families exist only for odd k; a k-uniform SL(2, ℂ) family must use the k-free curve of §2.6. (b) No single-window model (y supported near one point plus fixed points) kills that reduced relator. (c) For k = 1 the 4 cases of item 5 have no SL(2,p) separation with p ≤ 61 and no permutation separation of degree ≤ 9. | computed (Singular primary decomposition; search scripts in scratch, method in §2.6) |

## 1. Classification of the pooled cases (question 1)

**Pool.** `experiments/round37_uniform_classify.py` reads:
- the six fthree certificate files (`certificates/round36_fthree_{f3,f3b20,f3re,f3b21,v20c,r35}_famsep.txt`, 1,361 cases);
- the torus track's separated cases (`results/round36_torus_famsep.txt`, CASES blocks with a "SEPARATED by" line);
- the coordinator's 323 lines (`results/round36_coord_torus_undecided.txt`).

After de-duplication (W up to rotation and inversion, {u, v} up to rotation and inversion) there are **1,682 distinct
cases**. With the 420 synthetic cases of `round36_fthree_fam2.txt` this is the "about 2,100" of the plan.

**Separators** (first certificate per case): perm degree ≤ 7: 804; degree 8: 258; degree 9–10: 31; I_ℓ cover: 110;
GAP SL/PSL/A_n targets (torus track, "SL" means GL, Round 36 correction): 160; coordinator MAT lines: S 42, P 54, G 81;
FTHREE keys: 141; SL(2,19) only: 1. So 804 cases (48 %) fall to permutation actions of degree ≤ 7, 878 (52 %) to actions or covers of degree ≤ 7.

**Shapes.** A relator is written in the frame where x carries its longest power run, as a cyclic syllable sequence; with
K = max |x-exponent|, exponents of size ≥ max(2, K−1) are written ±K, ±(K−1); the form is minimised over rotations,
inversion and sign changes. There are 501 shapes. **65 of them occur with at least two values of K, covering 594
cases**; this is the reservoir of parametrised families. The ten largest (cases, K values, candidates):

| shape | cases | K | candidates |
|---|---|---|---|
| x^K y⁻¹ x⁻¹ y⁻¹ x y x^{−(K−1)} y² | 115 | 3, 5, 6 | F₃, V20b, r35 (V22/V20a) |
| x^K y⁻¹ x^{−(K−1)} y x⁻¹ y⁻² x^{−(K−1)} y | 65 | 4, 6 | F₃, V20b |
| **W2: x^K y⁻¹ x⁻¹ y³ x y⁻¹ x^{−K} y⁻²** | 61 | 3, 5, 6 | F₃, r35 |
| x^K y⁻¹ x⁻¹ y x⁻¹ y⁻¹ x^{−(K−1)} y² | 47 | 4, 6, 7 | F₃, V20b, r35 |
| x^K y⁻² x⁻¹ y² x^{−(K−1)} y⁻² x⁻¹ y² | 46 | 5, 6 | V20c, r35 |
| x^K y⁻¹ x y³ x⁻¹ y⁻¹ x^{−K} y⁻² | 45 | 4, 6, 7 | F₃, r35 |
| x^K y⁻¹ x y⁻² x⁻¹ y⁴ x^{−K} y⁻² | 27 | 4, 6, 7 | F₃, V20b, r35 |
| x^K y⁻¹ x⁻¹ y⁻² x y⁴ x^{−K} y⁻² | 15 | 5, 6 | r35 |
| Lemma R's W_k: x^K y⁻¹ x⁻¹ y⁻¹ x^{−K} y² x y⁻¹ | 12 | 4, 6, 7 | F₃, V20b, r35 |
| x^K y⁻¹ x⁻¹ y⁻² x y x^{−K} y⁻¹ x⁻¹ y³ x y⁻¹ | 8 | 3, 5, 6 | F₃, V20b, r35 |

(The W2 row is W2_k up to the sign change y ↦ y⁻¹ and inversion.) The full list is in `results/round37_uniform_classify.txt`.
Two observations (heuristic):
- the families come in pairs K = k and K = k+1 (F₃ k = 3 ↔ K ∈ {3, 4}, V20b k = 5 ↔ {5, 6}, V22 k = 6 ↔ {6, 7}), as for W2_k
  and Lemma R's W_k;
- the large single-K shapes (e.g. 60 cases at K = 5, 40 at K = 4) all come from F₃ bwl 21; they are expected to become
  multi-K once V20b and V22 are run at the same bwl.

## 2. W2_k (question 2)

### 2.1 Setting
W2_k = x^k y x⁻¹ y⁻³ x y x^{−k} y² (k ≥ 1), G_k = ⟨x, y \| W2_k⟩. Partners (Round 36 fthree §2.5):
T^± = x^{k+1} y^{±1} x^{−k} y^{±1}, P(m, ε) = x^k y^ε x⁻¹ y^m x^{−k} y^ε, Q = x^k y x⁻¹ y⁻¹ x⁻¹ y³ x y⁻¹ x^{−k} y⁻¹,
Q′ = x^k y⁻¹ x⁻¹ y x⁻¹ y⁻³ x y x^{−k} y. The 33 pair shapes are those of `experiments/round36_fthree_fam2.py`
(m ∈ {2, −2, ±3, ±5, ±8}). The automorphism y ↦ y⁻¹ fixes W2_k up to inversion and rotation and swaps T⁺ and T⁻, so a
separating representation must not be invariant under it.

In translate notation y_j = x^j y x^{−j}: W2_k = y_k y_{k−1}⁻³ y_k y_0². So for a permutation model with x a shift
of ℤ/n, the relator couples the windows of y at 0 and at k−1, k (mod n). The windows coincide only if n divides k+d
for small d, possibly after splitting ℤ/n into q blocks (x^k = rotation by n/q composed with a shift by −d). The search
`experiments/round37_uniform_msearch.c` enumerates y on q windows plus f fixed points and keeps the y that kill W2_k at two
values of k. It found the four models below (q, d) = (2, 0), (1, −1), (4, 0), (4, 0).

### 2.2 Lemma U1 (Lean)
Representation of degree 2k+1 on `Option (ZMod (2k))` (Lean, left action): X = shift by 1 fixing `none`, Y = the
3-cycle none → 0 → k → none, Z = X^k (shift by k). The identities Y³ = 1, Z² = 1, XZ = ZX, YZY = Z and X^{2k} = 1
(`rels`) give, by pure group theory (`img_*`):
- ρ(W2_k) = Z Y X⁻¹ X Y Z Y² = (ZYZ)² Y² = 1;
- ρ(T⁺) = ρ(T⁻) = X, ρ(Q) = Y⁻¹ X⁻¹ Y, ρ(Q′) = Y X⁻¹ Y⁻¹ (all of order dividing 2k);
- ρ(P(m, ε)) = Y^{−ε} (X⁻¹ Y^{−m}) Y^{ε}. For 3 \| m this is conjugate to X⁻¹. For m ≡ 1 (mod 3) it is conjugate to
  (XY)⁻¹, and for m ≡ 2 to (Z(XY)Z)⁻¹ (since Z X Y Z = X Y⁻¹).
- XY has the cycle none → 1 → 2 → ⋯ → k → none of length k+1 (`XY_pow_none`). For k ≥ 2, (XY)^{2k}(none) = k−1 ≠ none
  (`XY_pow_d_ne`).

Orders are class invariants and ρ(u⁻¹) has the order of ρ(u), so `sep_of_pow` with exponent 2k gives the theorems:
- `U1_sep_of_pow` (k ≥ 2, any u with ρ_k(u)^{2k} = 1, any m with 3 ∤ m, any ε, any g): g u g⁻¹ P(m,ε)^{∓1} ∉ ⟨⟨W2_k⟩⟩;
- `U1_sep`: the instances u = T⁺, T⁻, Q, Q′;
- `U1_sep_PP`: u = P(m′, ε′) with 3 \| m′.

This is the representation that Round 36 called "the obvious analogue of ρ_k" and rejected because it identifies T⁺
and T⁻. It does separate the 16 T/Q-against-P shapes, uniformly in k, m (mod 3) and ε. File:
`lean/ACResearch/Round37/UniformW2.lean` (no sorry, no native_decide, imports only Round24.Chirality and Mathlib; about
11 s). `#print axioms` gives [propext, Classical.choice, Quot.sound] for `rho_W2`, `U1_sep_of_pow`, `U1_sep`, `U1_sep_PP`.

### 2.3 Models A, B, B′
All in the right action (i ↦ i^g, words read left to right), x = shift i ↦ i+1 on ℤ/n:

| model | n | extra points | y | kills W2_k for | separates (for every k ≥ 5) |
|---|---|---|---|---|---|
| U1 | 2k | o | (0, k, o) | k ≥ 1 | 16 shapes: {T^±, Q, Q′} against P(m, ε), 3 ∤ m |
| A | k−1 | a, b | (0, 2, 1, a, b) | k ≥ 5 | 21 shapes, among them T⁺/T⁻, Q/Q′, T⁺/Q, P(2,+)/P(−5,+), P(−2,−)/P(2,+), P(5,−)/P(−5,+) |
| B | 4k | – | (0,k)(2k,3k)(k+1,2k+1,3k+1) | k ≥ 2 | 16 shapes, among them T⁺/T⁻, Q/Q′, P(−2,−)/P(5,+), P(−5,+)/P(5,+) |
| B′ | 4k | – | (0,k)(2k,3k)(k+1,3k+1,2k+1) | k ≥ 2 | 16 shapes, among them T⁺/T⁻, P(2,+)/P(−8,+), P(5,−)/P(−8,+) |

The invariant is the cycle type. In A every partner has type (1, 2, k−2) or (k+1); in B and B′ every partner has type
(4k) or (k, k, 2k); in U1 type (1, 2k) or (k, k+1). The partition of the partners differs between the models, and
every one of the 33 shapes is split by at least one of them for every k ≥ 5. The per-pair table is in
`results/round37_uniform_models.txt`. Model A reduces G_k to G_1 (x^{k−1} = 1, so x^k = x). B and B′ use x^k = the
quarter rotation, which plays the role of the central element of the binary icosahedral representation of the resistant
cases.

### 2.4 Lemma L (locality) and the proof for all k
**Lemma L.** Let Ω_n be ℤ/n split into q blocks of length s = n/q, plus a finite set F fixed by x. Let y be supported on
F and on windows of width w at the block starts. Let z := x^k act as the rotation by one block composed with a shift
by −d (true when n = q(k+d)). Let u be a word in x^{±1}, z^{±1}, y^{±1} with z-exponent sum 0, x-exponent sum e ∈ {0, ±1}
and prefix x-exponents in [−R, R]. If s ≥ w + 2R + 2, then:
1. every point at distance > R from all windows is mapped by u to itself plus e (in its block);
2. the action of u on the R-neighbourhoods of the windows and on F does not depend on s.

*Proof.* Along the trajectory of a point under the letters of u, every x-letter moves it by ±1 inside its block, and every
z-letter moves it to the same offset (shifted by ∓d) in the next block. A y-letter acts only on window and F points.
So a point starting at distance > R from the windows never meets a window or F, and ends at offset +e. A point
starting near a window stays within distance R + w of the windows or in F. For s ≥ w + 2R + 2 these neighbourhoods do
not overlap, so the computation is literally the same as in the infinite model (ℤ × ℤ/q) ⊔ F. ∎

**Consequences.**
- For e = 0 (the relator), ρ_n(u) = 1 for all large s as soon as it holds for one such s.
- For e = ±1 (all partners: T^± has e = 1, P, Q, Q′ have e = −1, all have z-sum 0), the far points of each block form
  one run of consecutive points of a single cycle. The window dynamics, which does not depend on s, decides how the runs
  of the q blocks are joined into cycles. So the cycle type is {c_i s + δ_i} ∪ C with c_i, δ_i and the finite multiset
  C independent of s.

Here w ≤ 3 and R ≤ 2 (Q has prefix exponents down to −2), so the shape is fixed once s ≥ 9, i.e. k ≥ 10 for A and
k ≥ 9 for B, B′, U1. One computation at such a k determines (c_i, δ_i, C) for every larger k. The direct computation for
every k ≤ 400 (`round37_uniform_models.py 400`) covers k ≤ 9 and confirms the affine pattern. It is repeated in GAP,
with GAP's own permutation arithmetic, for 5 ≤ k ≤ 40: W2_k = () in all four models and 0 pairs uncovered.

So: **for every k ≥ 5 every one of the 33 shapes is separated by U1, A, B or B′** (proved: Lemma L + finite
computation; U1 also in Lean). Since a separation in any quotient answers the cross-family question, each such case is
no element of Ŝ outside D.

### 2.5 Small k and the real cases
- k = 1, …, 4: see §0 item 5 and `certificates/round37_uniform_w2_smallk.txt`. U1, B and B′ already cover all shapes except
  P(−2,−)/P(2,+), P(2,+)/P(−5,+) and P(5,−)/P(−5,+) for k = 2, 3, 4. Those, and k = 1, rely on the certificates.
- `round37_uniform_w2cases.py` finds the W2-family cases among the 1,682 pooled ones by matching W against W2_k up to
  sign changes, rotation and inversion. It applies the same sign change to u and v and tests them in the models at
  their own k. All 61 have both partners in {T^±, P(m, ε), Q, Q′} (|m| ≤ 8). 58 are separated by a model; the other 3
  (k = 3) by the certificates.

### 2.6 The routes that did not work, and an SL(2, ℂ) route that could
- **x^{k+1} central.** If ρ(x)^{k+1} is central, then W2_k ↦ V = x⁻¹yx⁻¹y⁻³xyxy². A Singular primary decomposition of
  the Riley-normalised SL(2, ℂ) representation variety of ⟨x, y \| V⟩ gives dimension 0. There are 5 components: three with x of
  order 4 (y of order 3 or 10) and two with y of order 5 on which x has infinite order (tr x ∈ {±2φ, ±(1−√5)}, not of the
  form 2cos(rπ)). So SL(2) families of this
  kind exist only for odd k, which explains why Round 36's binary icosahedral representation was isolated.
- **One window.** No y on one window of width w plus f ≤ 2 fixed points (w + f ≤ 6) kills V. Shifting supports gives y_{−2}³ =
  y_{−1}y_0²y_{−1}, and an extremal-point argument then forces y = 1 (heuristic; the search is exhaustive in that range).
- **A k-free SL(2, ℂ) curve (not carried out).** Treat μ = m^k (m an eigenvalue of x) as an independent variable. Then
  W2_k = I and all partner traces become k-free functions on a curve 𝒞 in (m, μ, s, r). The representations of G_k are
  the points of 𝒞 on μ = m^k, whose number grows linearly in k, while the zeros of tr u − tr v on 𝒞 are a fixed finite
  set. This would give SL(2, ℂ) separations for all large k without permutation models.

## 3. What is and is not shown

**Shown.**
- Lean: Lemma U1, for all k ≥ 2, all m with 3 ∤ m and all ε.
- Proved (Lemma L plus a finite computation): models A, B, B′.
- Computed with independent checkers: small k.
- Together: every pair of partners from the observed shapes T^±, P(m, ε) (m ∈ {±2, ±3, ±5, ±8}), Q, Q′ on W2_k is
  non-conjugate in G_k for every k ≥ 1. So the W2_k mechanism gives no element of Ŝ outside D for F₃, V20b and V22 at
  any bound, as long as the partners met on W2_k stay in these shapes.

**Not shown.**
- **New m.** Partners P(m, ε) with other m are separated only when (m mod 30, ε) differs from the other partner's in some
  model. U1 sees m mod 3, A sees m mod 5, B and B′ see m mod 6. Pairs with m ≡ m′ (mod 30) and equal ε are not covered.
- **Other partner shapes and other families.** The 65 multi-K shapes of §1 other than W2 are not treated, including the
  115-case family x^K y⁻¹x⁻¹y⁻¹xy x^{−(K−1)} y².
- **No bridge lemma.** Closing one relator family uniformly removes one source of cases; it does not control the bridges.
  Ŝ finiteness is not addressed.
- **Lean coverage.** Models A, B, B′ are not in Lean. The Lean proof would need pointwise case analysis on ZMod n for
  variable n; a fixed-point invariant suffices for A.

**No positive case.** No case was found conjugate, so there was no certificate to build for the coordinator verifiers.

## 4. Reproduction and files

Heavy jobs: `nice -n 10 bash -c 'ulimit -v 3000000; …'`. All steps below take under 3 minutes each.
1. `python3 experiments/round37_uniform_classify.py` (add `--fam2` to include the synthetic cases), giving
   `results/round37_uniform_classify.txt`.
2. `python3 experiments/round37_uniform_models.py 400`, then
   `gap -q -o 2g -c 'KMAX := 40;' experiments/round37_uniform_modelcheck.g < /dev/null`, giving
   `results/round37_uniform_models.txt`.
3. `python3 experiments/round37_uniform_w2cases.py`, giving `results/round37_uniform_w2cases.txt`.
4. Small k: `gcc -O2 -o sepsearch experiments/round36_coord_sepsearch.c` and
   `./sepsearch P5 S5 G5 P7 S7 G7 P11 S11 G11 P13 S13 G13 P17 S17 P19 S19 P23 S23 P29 S29 P31 S31 < cases`
   (132 cases written from `round37_uniform_models.py`'s word functions, k = 1..4), GAP LowIndexSubgroupsFpGroup (index ≤ 9)
   for the rest. Check: `python3 experiments/round36_coord_sepcheck.py certificates/round37_uniform_w2_smallk.txt`
   (107 MAT OK, 21 PERM OK, ALL OK). The 4 k = 1 cover lines:
   `gap -q -o 2g -c 'CERTFILE := "k1cover.txt"; MODE := "quotient";' experiments/round36_fthree_covercheck.g` on the 4
   CASE/SEP pairs of `results/round36_fthree_fam2.txt` (confirmed 4).
5. Lean: `cd lean; nice -n 5 lake env lean ACResearch/Round37/UniformW2.lean`.

**Files written** (all new):
- `research/round-37-uniform.md` (this report);
- `experiments/round37_uniform_classify.py`, `round37_uniform_models.py`, `round37_uniform_modelcheck.g`,
  `round37_uniform_w2cases.py`, `round37_uniform_msearch.c` (model search);
- `results/round37_uniform_classify.txt`, `round37_uniform_models.txt`, `round37_uniform_w2cases.txt`;
- `certificates/round37_uniform_w2_smallk.txt`;
- `lean/ACResearch/Round37/UniformW2.lean`.

## 5. Leads for Round 38

1. **Run the model search on the next families.** `round37_uniform_msearch.c` (q-window models with x^k = block rotation ∘ shift)
   found four uniform models for W2_k in seconds. The next targets are the 115-case shape
   x^K y⁻¹x⁻¹y⁻¹xy x^{−(K−1)} y² (F₃, V20b, V22) and the 65-, 47-, 46- and 45-case shapes of §1. For each one, first
   extract the partner families as functions of K, then search models, then prove with Lemma L. Port U1-type models to
   Lean through the `rels` pattern (X^k = Z with a few identities).
2. **All m at once.** Classify P(m, ε) against P(m′, ε′) by (m mod 30, ε). Find a model with y of order 7 or 8, or the
   k-free SL(2, ℂ) curve of §2.6, for the residue pairs no model splits. Or test whether P(m, ε) ~ P(m+30, ε) can hold;
   a conjugacy with frames outside D would be an elimination.
3. **Lean for Lemma L.** A fixed-point version of model A (ρ(T⁺) has a fixed point, ρ(T⁻) has none) needs only one
   application of each word per point. A general Lean lemma "local permutation + shift on ZMod n" would turn every model
   found by the search into a Lean theorem, and so close recurring mechanisms at every bound in Lean.
