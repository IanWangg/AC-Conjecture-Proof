# Round 39, track `collapse`: family collapse by free-group identities, and uniform separation of the remaining shapes

**No disproof is claimed.** This track finds K-uniform free-group identities that merge the partner families of the
recurring relator shapes (conjugacies). What is left is separated (non-conjugacies) by K-uniform permutation models,
and, for W2 and shapes 1 and 2, by explicit SL(2,ℂ) families valid for every K (Theorems U, S1, S2).
No identity pairs two partners of an observed cross-family case, so no element of Ŝ outside D arises, and nothing here
shows Ŝ(U) finite.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Decision procedure for one relator application.** For cyclically reduced A, B in a free group, every cyclic word A^g B^h is either the cyclic reduction of A′B′ for rotations A′, B′ of A, B, or a cyclically reduced word A′kB′k⁻¹ (k ≠ 1) of length \|A\|+\|B\|+2\|k\|. So "u ~ v^{±1} by one application of W" is decided by a finite scan of rotation pairs. | **proved** (§1, Lemma 1) |
| 2 | **K-uniform identities.** In the group H = ⟨x, z \| [x, z]⟩ ∗ ⟨t⟩ (z ↦ x^K, t ↦ y), an identity u = c W^{e} c⁻¹ · g v^{d} g⁻¹ holds in F₂ for every K. The F₂ scan at K₁ = 13 is lifted to H and checked exactly there. | proved (§1); implementation computed (`round39_collapse_mine.py`) |
| 3 | **Collapse of all 93 multi-K shapes.** 1,226 cases, 456 partner templates, 1,028 observed pair templates. 177 one-step and 32 two-step K-uniform identities merge the templates into **247 components**. The 1,028 pair templates reduce to **226 questions**. **No observed pair template lies inside one component**, which is consistent with the certificates. | computed; independent check: the 0 inconsistencies of item 5 |
| 4 | **Lean: all 241 identities and all component memberships, for every K.** Each identity is proved by `group` with K symbolic; `QC W T R` (T conjugate to R or R⁻¹ modulo W) for every template T of a non-trivial component and its root R (209 theorems, 73 components). `QC_symm`, `QC_trans` and `QC_congr` reduce every cross-component question to its two roots. | **Lean** `ACResearch.Round39.CollapseIds.*` (compiles, 583 s; §7) |
| 5 | **Shapes 1 and 2 collapse almost completely.** Shape 1 (173 cases): 36 templates form 3 components, so **2 questions** remain (C0 vs C1, 164 cases; C1 vs C2, 9), both closed for every K ≥ 2 by item 12. Shape 2 (86 cases): 23 templates form 2 components, so **1 question** remains, closed for every K ≥ 3 by item 13. Shape 0: 70 templates, 9 components, 14 questions. W2 (shape 4): 6 components, 14 questions, as in Round 38's P(a,+) reduction. | computed + Lean (item 4) |
| 6 | **Models in the forced frame (U1 family and other local permutations).** 80 of the 93 shapes have a frame y = x^c t (c = c₀ + c₁K) in which the relator has exponent sums (0, 0); the other 13 have exponent sums (±1, 0) and admit no Lemma-L model. The U1 family (x = shift on ℤ/2K ⊔ {o}, t a 3-cycle) separates 37 of the 169 framed questions for every large K. All local permutations with support ≤ 8 (q ≤ 4) separate **103 / 169 questions (742 / 1,144 cases)** for every K ≥ K₀, and **24 shapes (692 cases) completely**: shapes 0, 4 (W2), 8, 20, 44, 46, 68, 80, 82, 95, 106, 114, 120, 197, 201, 203, 206, 211, 212, 215, 218, 248, 262, 277. The cycle-type invariants are constant on every collapse component (0 inconsistencies in all models), an independent check of the identities. | computed (Lemma L symbolic, `round39_collapse_models.py`; `results/round39_collapse_models.txt`) |
| 7 | **Lean: 70 fixed-point separations for every K ≥ K₀.** These are the questions of shapes with c = 0 whose separation is by a fixed point. They are stated for the component roots of `CollapseIds` with the same token lists, so with `QC_congr` they cover every template pair of the two components. | **Lean** `ACResearch.Round39.CollapseModels.*_sep` (compiles, 99 s; §7) |
| 8 | **Shapes 1 and 2 and SL(2,p) by residues of K.** For the 3 remaining questions, x ↦ A (order n), y ↦ B ∈ SL(2,p) with W_r(A,B) = I and tr u ≠ tr v separates the question for every K ≡ r (mod n). With p ≤ 43, shape 2's question is separated for all K ≤ 3000 except 95 values, and shape 1's C0/C1 question except 1,092. No modulus has all its residues covered. | computed (`round39_collapse_sl2res.{c,py}`; 495 certificate lines, independent checker 495/495 OK). Uniformly in K: superseded by items 12 and 13 |
| 9 | **W2 residual classes closed: P(m,±) ≁ P(m+30,±)^{±1} in G_5 and G_6 for every m ∈ ℤ.** One SL(2,p) representation with y of even order each: SL(2,83), ord y = 42 (k = 5); SL(2,113), ord y = 14 (k = 6). With Round 38's k = 3 this settles the question at every K of the W2 pool (3, 5, 6). | **Lean** `ACResearch.Round39.CollapseW2SL2.K5.sep_P30`, `K5.sep_P30_minus`, `K6.sep_P30`, `K6.sep_P30_minus`; certificate 56 MAT lines, coordinator `round36_coord_sepcheck.py` ALL OK |
| 10 | **Why the residual classes arose (Lemma W).** For a solution (A, B) of W2_k in SL(2) with tr AB = tr AB⁻¹ and B of order n ∤ 30 (not degenerate), P(m,+) and P(m+30,+) have equal traces iff n \| 2m + 33. So odd-order representations never split m ≡ −33/2, which is 1419 mod 2871 and 15 mod 63, and one even-order representation splits every m. All 2,057 solutions found for p ≤ 199 satisfy tr AB = tr AB⁻¹, and even-order ones cover every k ∈ [3, 163] and all but 280 k ≤ 20,000. | Lemma W **proved** (§4.2); the observations **computed** (`round39_collapse_w2sl2.c`, independent re-check 2,057/2,057 OK); tr AB = tr AB⁻¹ for all solutions in characteristic 0: **proved** by computer algebra (§4.3); uniformity in k: see item 11 |
| 11 | **W2_k for every k ≥ 3 (Theorem U): P(m,±) ≁ P(m+30,±)^{±1} in G_k for all k ≥ 3 and all m ∈ ℤ.** An explicit real curve of representations x ↦ (d 1; d²−1 d), y ↦ diag(L, 1/L), with d² a rational function of L, solves W2_k = I for some L_k > 1 at every k ≥ 3 (intermediate value theorem), and on it tr P(m,+) − tr P(m+30,+) = q₂₂L^{−m}(1 − L³⁰)(L^{2m+3} − L^{−30}) ≠ 0. This settles Round 38's question 3 for W2 uniformly. | **proved** (§4.3; the algebraic identities are checked by sympy and Singular, `round39_collapse_w2uniform.py`, `round39_collapse_w2fam.sing`); independent numerical check k ≤ 60 |
| 12 | **Shape 1 for every K ≥ 2 (Theorem S1): in G_K, C0 ≁ C1^{±1} and C1 ≁ C2^{±1}.** The representation is x ↦ −C², y ↦ B with C = diag(ν_K, ν_K⁻¹), ν_K = e^{iπK/(2K−1)} (so x^K ↦ C), and B in an explicit family in which b₄ is a root of a quadratic over ℚ(ν). On the family tr C0 = tr C2, and a resultant shows tr C1 ≠ tr C0 whenever ν is a root of unity other than ±1, ±i. With the Lean memberships (item 4), **all 173 shape-1 cases are separated for every K ≥ 2.** | **proved** (§4.4; exact Gröbner and resultant computation, `round39_collapse_s1family.sing`; independent cyclotomic and numerical check K ≤ 60, `round39_collapse_s1check.py`); not in Lean |
| 13 | **Shape 2 for every K ≥ 3 (Theorem S2): in G_K, C0 ≁ C1^{±1}.** An explicit K-free family: x ↦ diag(μ, μ⁻¹), x^K ↦ diag(ν, ν⁻¹) on the plane curve F(μ, ν) = 0 of bidegree (10, 8), with y ↦ B given by rational functions of μ, ν. On the torus the curve is G(θ, φ) = 0 for an explicit trigonometric polynomial G, and the angle condition φ = Kθ has a root θ* ∈ (π/(3K), 2π/(3K)) for every K ≥ 3. Interval arithmetic shows tr C0 ≠ tr C1 on the curve in [0, 2π/9] × [π/3, 2π/3]. With the Lean memberships, **all 86 shape-2 cases are separated for every K ≥ 3**, so with item 12 all 259 cases of shapes 1 and 2 are. | **proved** (§4.4; exact Singular identities, `round39_collapse_s2family.sing`; sympy, interval arithmetic, a second grid check with Lipschitz bounds, and an independent numerical check K ≤ 60, `round39_collapse_s2verify.py`); not in Lean |

## 1. Method: one relator application, decided, and lifted to all K

**Lemma 1.** Let A, B ≠ 1 be cyclically reduced in a free group F and g, h ∈ F. Then A^g B^h is conjugate either to A′B′
for cyclic permutations A′ of A and B′ of B (with arbitrary cancellation), or to A′kB′k⁻¹ for some k ≠ 1 such that
this word is reduced and cyclically reduced.

*Proof.* A^g B^h is conjugate to A k B k⁻¹ with k = g⁻¹h. Take k reduced.
- If k starts with the inverse of the last letter a of A (A = A₀a, k = a⁻¹k′), then A k B k⁻¹ ~ (aA₀) k′ B k′⁻¹.
- If k starts with the first letter a of A (A = aA₀, k = ak′), then A k B k⁻¹ ~ (A₀a) k′ B k′⁻¹.
- If k ends with x and B starts with x⁻¹, or B ends with x and k ends with x, then k B k⁻¹ = k′ B″ k′⁻¹ with B″ a rotation of B.

Each step shortens k and replaces A or B by a cyclic permutation. When no step applies, either k = 1, or no
cancellation occurs at the four junctions A|k, k|B, B|k⁻¹ and k⁻¹|A (cyclically), so A k B k⁻¹ is cyclically
reduced. ∎

So v^{±1} ~ W^{e} u holds in F (one application of the relator) iff cyc(v^{±1}) is the cyclic reduction of a rotation
pair W′u′, or v^{±1} literally contains a rotation of W^{±1} followed by a conjugate h u′ h⁻¹ (only possible when
\|v\| ≥ \|W\| + \|u\| + 2). The scan is finite and complete at a fixed K.

**K-uniformity.** Every template is a word of H = ⟨x, z \| [x, z]⟩ ∗ ⟨t⟩ (an x-run of length a + bK is the syllable x^a z^b).
H maps to F₂ by z ↦ x^K, t ↦ y for every K, so an identity in H holds for every K. Conversely, a non-trivial reduced
word of H stays non-trivial in F₂ once K exceeds its constants.

The scan runs in F₂ at K₁ = 13. A cut inside an x-run at position i is lifted to x^{i−bK₁} z^b with b = round(i/K₁).
The resulting identity u = c W^{−e} c⁻¹ · g v^{d} g⁻¹ is then checked **exactly in H** (syllable normal form); only
identities that pass are kept. "Non-uniform matches" (F₂ coincidences at K₁ whose lift fails in H) are counted; there
were none. Two-step identities u ~ M ~ v go through an intermediate word M, found as a common element of the two
one-step neighbourhoods and lifted in the same way.

**Templates.** Each pooled case of a multi-K shape is put in the shape's canonical frame (Round 38 classification).
Each partner is tokenised at its own K: runs |L| ≥ max(2, K−1) are K-related, L = mK + r. The split is constrained
to the z-sum that a K-uniform partner must have: with W of exponent sums (a₀ + a₁K, b), the partner's z-sum is
e₁ = a₁e_y/b, because det = ±1 for every K. Instantiating a template at the case's K gives back the actual partner
(asserted for every case).

## 2. Collapse results

### 2.1 Totals and the largest shapes (`results/round39_collapse_mine.txt`)

| shape | relator (canonical frame) | cases | K | templates | pair templates | identities 1-step / 2-step | components | questions |
|---|---|---|---|---|---|---|---|---|
| 0 | x^K y⁻¹x⁻¹y⁻¹xy x^{−(K−1)} y² | 504 | 3, 5, 6 | 70 | 462 | 40 / 21 | 9 | 14 |
| 1 | x^K y⁻¹x⁻¹yx⁻¹y⁻¹ x^{−(K−1)} y² | 173 | 4, 6, 7 | 36 | 161 | 32 / 1 | **3** | **2** |
| 2 | x^K y⁻¹x^{−(K−1)}yx⁻¹y⁻²x^{−(K−1)}y | 86 | 4, 6 | 23 | 84 | 20 / 1 | **2** | **1** |
| 4 (W2) | x^K y⁻¹x⁻¹y³xy⁻¹x^{−K}y⁻² | 61 | 3, 5, 6 | 14 | 39 | 8 / 0 | 6 | 14 |
| 7 | x^K y⁻²x⁻¹y²x^{−(K−1)}y⁻²x⁻¹y² | 46 | 5, 6 | 14 | 37 | 0 / 0 | 14 | 37 |
| 8 | x^K y⁻¹xy³x⁻¹y⁻¹x^{−K}y⁻² | 45 | 4, 6, 7 | 12 | 29 | 4 / 2 | 6 | 14 |
| 15 | x^K y⁻¹xy⁻²x⁻¹y⁴x^{−K}y⁻² | 27 | 4, 6, 7 | 6 | 15 | 0 / 0 | 6 | 15 |
| 20 | x^K y⁻¹x⁻¹y⁻¹x^{−K}y²xy⁻¹ (Lemma R's W_k) | 19 | 4, 6, 7 | 14 | 13 | 10 / 1 | 3 | 2 |
| 22 | x^K y⁻¹xy³x⁻¹y⁻¹x^{K−1}y⁻² | 17 | 4, 6 | 17 | 16 | 15 / 0 | 2 | 1 |
| all 93 | | 1,226 | | 456 | 1,028 | 177 / 32 | 247 | 226 |

Remarks.
- W2 (shape 4) reproduces Round 38's reduction: 6 components, one per value of a in P(a,+) (Round 38: 15 questions
  with a different template convention; here 14). The identities include `P_identity`-type relations.
- Shape 0's 70 templates fall into 9 components, each inside one S0 class: class A (cycle type (1, 2K)) or class B
  ((K, K+1)), consistent with Round 38.
- Shape 7 and shape 15 have no identity at all within the observed templates: every template is its own family.
- The 13 shapes without a frame (exponent sums (±1, 0): shapes 7, 63, 66, 138, 162, 166, 170, 188, 241, 259, 265, 269,
  279) cannot be killed by a Lemma-L model. Their 57 questions keep their per-K certificates.

**Shape 1** (W = zTXtXTZxtt in tokens). The 3 components have roots:
- C0 = y⁻¹x^{−(K−1)}y⁻¹x^K (26 templates, among them the short "torus-like" partner);
- C1 = y⁻¹xy⁻¹xy⁻¹xy⁻¹x^{−(K−1)}yx^K (9 templates);
- C2 = TXtXXtxTxtXtxTxtZTz (1 template, K = 6).

Every one of the 173 cases is one of the 2 questions C0 vs C1 or C1 vs C2.

**Shape 2** (W = zTZxtXTTZxt). The roots are C0 = y x⁻¹ y x^{2K−2} and C1 = y² x^K y x^{K−1} y x^{2K−2}. All 86 cases are the single question C0 vs C1.

### 2.2 Elimination check (question 1, second half)

An identity that put the two partners of one observed case into one component would prove u ~ v^{±1} for a pair whose
frames differ outside D, i.e. an element of Ŝ outside D. **None of the 1,028 observed pair templates lies inside one
component** (computed). Each case is also separated at its own K by a coordinator-checked certificate (Rounds 36–38),
and a certificate and a collapse would contradict each other; none does.

Within the existing closures a collapse cannot produce an elimination in any case, provided the closures and
certificates are correct. Two states with the same W and frame ratio outside D were either connected by the bounded
frozen search (then the ratio was recorded as a coincidence, and all coincidences lie in D) or posed as a FAMOPEN case
(all separated). An elimination through a collapse can only come from **new** states, at larger bounds. The collapse
tables are the tool to recognise those: a new partner that falls into an existing component of the other partner's
shape needs no separation and, if its frame ratio is outside D, it is an elimination candidate.

### 2.3 Lean (`lean/ACResearch/Round39/CollapseIds.lean`)

- **Definitions.** `QC W a b := ∃ g, g a g⁻¹ b⁻¹ ∈ ⟨⟨W⟩⟩ ∨ g a g⁻¹ b ∈ ⟨⟨W⟩⟩`.
- **General lemmas.** `QC_refl`, `QC_symm`, `QC_trans`, `QC_congr`, `not_QC_of_sep` (the conclusion of
  `Geo.sep_of_local` is `¬ QC`), and `QC_pp`, `QC_mp`, `QC_pm`, `QC_mm` (an identity u = c W^{±1} c⁻¹ · g v^{±1} g⁻¹
  gives `QC W u v`).
- **Identities.** For every shape `s` and identity `e`: `s<shape>_e<j> (K : ℕ) : toF2 K u = …`, proved as
  `u · rhs⁻¹ = 1` by `group` with K symbolic. The direct form hits a gap in `group`'s normal form (`b * b` against
  `b ^ 2`). Each has a corollary `…_qc : QC (toF2 K W) (toF2 K u) (toF2 K v)`.
- **Components.** `s<shape>_C<i>_T<j>_rep (K : ℕ) : QC (toF2 K W) (toF2 K T) (toF2 K R)`, by chaining along a
  spanning tree. That makes 209 theorems for 73 non-trivial components.
- **Generation and build.** Generated by `experiments/round39_collapse_lean.py results/round39_collapse_ids.json
  lean/ACResearch/Round39/CollapseIds.lean`. It imports only `Round38.UniformLocal`. No sorry, no native_decide.
  `#print axioms` (first and last three component theorems and `QC_trans`) gives [propext, Classical.choice, Quot.sound].
- **Compile status.** The full file compiles with no errors (583 s, §7).

## 3. Models in the forced frame (question 2)

### 3.1 Computation (`results/round39_collapse_models.txt`, `results/round39_collapse_u1.txt`)

For a relator with exponent sums (a₀ + a₁K, b) the substitution y = x^c t with c = −(a₀ + a₁K)/b is the only frame in
which a Lemma-L model can kill it: far points move by the exponent sums. It exists iff b ≠ 0 and b divides a₀ and a₁.
This holds for 80 shapes (169 questions), and the other 13 have b = 0. For each framed shape:
- **U1 family** (q = 2, d = 0, f = 1, window offsets {0}, {0,1}, {−1,0}, {0,2}, {−1,0,1}, every permutation of the
  support, which contains the 3-cycles (o, (0,a), (1,b))).
  - It kills the relator of shapes 0, 4, 8, 20, 68, 77, 80, 114 and a few others.
  - It separates 37 questions (590 / 1,144 cases), 28 of them by a fixed point.
- **All local permutations**: q ≤ 4, d ∈ {−1, 0, 1}, O ∈ {{0}, {0,1}, {0,1,2}, {−1,0,1}}, f ≤ 2, support ≤ 8, exhaustive
  by `round38_uniform_msearch.c`.
  - **103 / 169 questions (742 / 1,144 cases)** are separated for every K ≥ K₀ (Lemma L symbolic; K₀ ≤ 12), 79 of
    them by a fixed point.
  - 24 shapes (692 cases) are closed completely, among them shape 0 (14/14 questions), W2 (14/14), shape 8 (14/14),
    shape 20 (2/2), shapes 44, 46, 80, 114.
  - Shape 15 has 14/15 questions closed, shape 24 5/6.
- **Not killed by any of these models**: shapes 1, 2 and 22. For shapes 1 and 2 this agrees with Round 38's 56/42
  geometries.
- **Consistency.** In every killing model the Lemma-L cycle type is the same for all templates of a component, so the
  identities never contradict a model (0 inconsistencies over all models and shapes).

### 3.2 Lean (`lean/ACResearch/Round39/CollapseModels.lean`)

- **Scope.** The 70 fixed-point separations in shapes whose frame is the canonical one (c = 0, so t = y). Each one
  gives `Geo` data, `decide +kernel` checks (`…_kill`, `…_fix`, `…_band`, `…_nofix`) and
  `…_sep (K : ℕ) (hK : K₀ ≤ K) (g : F2)`: g u g⁻¹ v^{∓1} ∉ ⟨⟨W_K⟩⟩.
- **Statements.** u and v are the component roots of `CollapseIds` (same token lists `s<shape>_T<j>`, same relator
  `s<shape>_W`). With `CollapseIds.QC_congr` and the `…_rep` theorems, each separation therefore extends to every
  template pair of the two components.
- **Example.** `s4_T1_T0_sep` is Round 37's model A (T⁺ against T⁻ on W2_k), now for every K ≥ 8.
- **Generation and build.** Generated by `experiments/round39_collapse_leanmodels.py`. It imports only
  `Round38.UniformLocal`. No sorry, no native_decide. The full file compiles with no errors (99 s, §7).
- **Not in Lean.** Separations by cycle types other than fixed points (24 questions), and those in shapes with c ≠ 0
  (frame change needed, as Round 38's `S0_sep_orig`; shape 0 is already in Lean through Round 38's `S0_sep_all`).

## 4. Question 3: SL(2,p) by residues

### 4.1 Shapes 1 and 2 by residues of K

After the collapse only 3 questions are left: shape 1 C0/C1 and C1/C2, and shape 2 C0/C1.

`round39_collapse_sl2res.c` works as follows:
- for each prime p and each class representative A ∈ SL(2,p) (companion matrices and the two non-semisimple
  classes), let n = ord(A);
- for each residue r mod n and each B ∈ SL(2,p), test W_r(A, B) = I with x^K = A^r, and tr u ≠ tr v;
- a hit separates the question for every K ≡ r (mod n).

The proof is the one of Round 38's `sep_P30`: traces are class functions and tr V⁻¹ = tr V. Each COV line (p, A, B, n, r)
is an explicit certificate. All 495 lines in `certificates/round39_collapse_sl2cov.txt` pass an independent pure-Python
check (`experiments/round39_collapse_covcheck.py`, which re-evaluates at K = r + n and r + 2n with explicit powers):
495 OK, 0 bad.

| question | primes | moduli used | uncovered K ∈ [3, 3000] |
|---|---|---|---|
| shape 2 C0/C1 | 5–43 | 26 moduli (e.g. 38: 14/38 residues) | 95 (first: 40, 58, 100, 106, 121) |
| shape 1 C0/C1 | 5–43 | 22 moduli | 1,092 (first: 7, 9, 10, 16, 21) |
| shape 1 C1/C2 | 5–43 | the same 22 moduli and residues as C0/C1 | 1,092 (the same K) |

No modulus has all its residues covered, so this is **not** a uniform proof. It shows why the per-K certificates
exist (real cases are at K = 4, 6, 7) and why a single SL(2,p) does not suffice: the SL(2,p) representations of G_K
exist only for sparse residues of K. The K-free SL(2,ℂ) approach is in §4.4: it closes shape 1 for every K ≥ 2
(Theorem S1) and shape 2 for every K ≥ 3 (Theorem S2).

### 4.2 W2_k: the residual classes are closed, and why they arose

Notation of Round 38: W2_k = x^k y x⁻¹ y⁻³ x y x^{−k} y², P(m,ε) = x^k y^ε x⁻¹ y^m x^{−k} y^ε, G_k = ⟨x, y | W2_k⟩. The
question is whether P(m,ε) ~ P(m+30,ε)^{±1} in G_k. Round 38 settled it for every m at k = 3 (Lean); at k = 5 and 6 it
left m ≡ 1419 (mod 2871) and m ≡ 15 (mod 63).

**Search.** `round39_collapse_w2sl2.c` finds, for a prime p and every k at once, the irreducible pairs (A, B) in
SL(2,p) with W2_k(A, B) = I:
- B runs over class representatives with ord(B) = n not dividing 30;
- A is kept once per character (tr A, tr AB) (traces of all words depend only on (tr A, tr B, tr AB));
- the k-free condition tr(B A⁻¹ B⁻³ A B) = tr(B⁻²) is tested first; then every k₀ mod N = ord(A) with
  W2_{k₀}(A, B) = I is listed, with the set U ⊆ ℤ/n of residues m that the pair does **not** split
  (tr P(m,+) = tr P(m+30,+)).

For 7 ≤ p ≤ 199 this gives 2,057 REP lines in under a minute (`results/round39_collapse_w2reps.txt`).

**Observation (computed, all 2,057 lines).**
- Every pair satisfies **2 tr(AB) = tr(A) tr(B)**, i.e. tr AB = tr AB⁻¹.
- Every pair with n odd leaves exactly the residue m ≡ −33/2 (mod n) unsplit (1,290 lines).
- Every pair with n even splits **every** m (689 lines).
- 78 lines are degenerate (tr P(m,+) independent of m, e.g. ord(y) = 7).

Independent check: `round39_collapse_w2check.py` recomputes every line from scratch (det, orders, W2_k at k₀ and
k₀ + N, U, the symmetry flag, the traces), with 2,057 OK and 0 bad.

**Lemma W (proved).** Let (A, B) ∈ SL(2,F)² satisfy W2_k(A, B) = I and tr AB = tr AB⁻¹. Then
tr P(m,+) = tr P(−3−m,+) for every m. If moreover B is diagonalisable with eigenvalues λ^{±1}, λ of order n ∤ 30
(n = ∞ allowed), and m ↦ tr P(m,+) is not identically 0, then tr P(m,+) = tr P(m+30,+) **iff n | 2m + 33**.

*Proof.*
1. γ : x ↦ x, y ↦ y⁻¹ maps W2_k to a cyclic permutation of W2_k⁻¹, so (A, B⁻¹) is again a solution.
   γ(P(m,+)) = P(−m,−), and P(−m,−) ~ P(−m−3,+) in G_k (Lean `Round38.UniformW2Conj.P_conj`).
   Hence tr P(m,+)(A, B⁻¹) = tr P(−3−m,+)(A, B).
2. (A, B⁻¹) has character (tr A, tr B, tr AB⁻¹) = (tr A, tr B, tr AB). Traces of words are polynomials in the
   character (Fricke), so the left side equals tr P(m,+)(A, B).
3. P(m,+) ~ y^m Q with Q = x^{−k} y x^k y x⁻¹. In an eigenbasis of B, tr P(m,+) = q₁₁λ^m + q₂₂λ^{−m}. As λ² ≠ 1,
   the symmetry gives q₁₁ = q₂₂λ³. Then
   tr P(m,+) − tr P(m+30,+) = q₂₂ λ^{−m} (1 − λ³⁰)(λ^{2m+3} − λ^{−30}),
   and q₂₂ ≠ 0, λ³⁰ ≠ 1. ∎

**Consequences.**
- Representations with ord(y) odd can never split the class 2m + 33 ≡ 0. Round 38's residual classes are exactly this
  class: −33·2⁻¹ ≡ 1419 (mod 2871) and ≡ 15 (mod 63). This also explains why each odd-order representation left one
  residue.
- One representation with ord(y) even splits every m at once.

**k = 5 and k = 6 closed (Lean).** `lean/ACResearch/Round39/CollapseW2SL2.lean` uses:
- k = 5: x ↦ (1 36; 11 65), y ↦ (0 82; 1 7) in SL(2,83), ord y = 42 (and ord x = 41, so the same quotient works for
  every k ≡ 5 mod 41);
- k = 6: x ↦ (1 16; 90 85), y ↦ (0 112; 1 104) in SL(2,113), ord y = 14 (ord x = 57).

It proves, for every m ∈ ℤ and g ∈ F₂, g P(m,±) g⁻¹ P(m+30,±)^{∓1} ∉ ⟨⟨W2_k⟩⟩
(`CollapseW2SL2.K5.sep_P30`, `K5.sep_P30_minus`, `K6.sep_P30`, `K6.sep_P30_minus`). The proofs are those of Round 38's
`sep_P30` with the numbers changed.

The coordinator-format certificate `certificates/round39_collapse_w2m_sl2.txt` (56 MAT lines, one per residue m mod
ord y) passes `experiments/round36_coord_sepcheck.py`: **56 MAT OK, ALL OK**. Together with Round 38's k = 3, the
question P(m,ε) vs P(m+30,ε) is now settled in Lean at every K of the W2 pool (K = 3, 5, 6), for every m and both
signs.

**All k (computed, not uniform).** The even-order pairs with 7 ≤ p ≤ 199 separate every m for every
k ∈ [3, 163], and for all k ≤ 20,000 except 280 values (first: 164, 198, 217, 362, 371; k = 1, 2 are never covered)
(`results/round39_collapse_w2sl2.txt`). Each pair covers one class k ≡ k₀ (mod ord x) with ord x of the size of p.
A finite covering system of ℤ is therefore not in sight with finite fields. By Lemma W, a uniform proof needs, for
each k, a representation of G_k with tr AB = tr AB⁻¹ and y of even or infinite order. §4.3 constructs one over ℝ
for every k ≥ 3.

### 4.3 W2_k for every k ≥ 3 at once: an explicit real curve (Theorem U)

The k-free curve settles the uniform question. Replace x^k by an element C commuting with x. Then W2_k(A, B) = I
becomes C X C⁻¹ = B⁻² with X = B A⁻¹ B⁻³ A B, which defines a curve. On the part where A is elliptic, the condition
C = A^k is an angle condition that the intermediate value theorem solves for every k ≥ 3.

**Theorem U (proved; the algebraic identities are computer-checked).** For every integer k ≥ 3 and every m ∈ ℤ,
P(m,±) is conjugate in G_k = ⟨x, y | W2_k⟩ neither to P(m+30,±) nor to its inverse.

*Proof.* For L > 1 put t = L + 1/L and d = (1 − 1/(t(t−1)(t+2)))^{1/2}; then √(7/8) < d < 1. Let
A = (d 1; d²−1 d), B = diag(L, 1/L) ∈ SL(2,ℝ), r = d(L²−1)/L² + 1/(L² d (L³+1)), and X = B A⁻¹ B⁻³ A B.

1. **Identities.** With d² = R(L) := (L⁶+L⁵+L⁴+L³+L²+L+1)/((L+1)²(L²+1)(L²−L+1)):
   - (A − r) X = B⁻² (A − r) holds identically;
   - det(A − r) = L³(L²+1)/((L²−L+1)(L⁶+…+1)) > 0;
   - tr AB = tr AB⁻¹;
   - Q := (A − r)⁻¹ B (A − r) B A⁻¹ has q₂₂ = d(L+1)/(L(L²+1)) ≠ 0 and q₁₁ = q₂₂ L³.

   These are checked by sympy (`round39_collapse_w2uniform.py`, part 1) and the first one independently by Singular
   (`round39_collapse_w2fam.sing`: all entries reduce to 0 modulo the curve ideal).
2. **When C = A^k.** A has eigenvalues μ^{±1} with μ = e^{iθ}, θ = arccos d ∈ (0, θ₁) and θ₁ = arccos √(7/8).
   A^k and A − r are polynomials in A, so A^k is a non-zero multiple of A − r iff
   μ^{2k} = (μ − r)/(μ̄ − r) = e^{2iψ} with ψ = arg(μ − r) ∈ (0, π) (r is real and μ is not). This holds whenever
   F_k(L) := kθ(L) − ψ(L) = 0.
3. **IVT.** F_k is continuous on (1, ∞).
   - As L → 1⁺: d² → 7/8, r → √(2/7) and cos ψ → 3/4 = cos 2θ₁, so F_k → (k − 2)θ₁ > 0 for k ≥ 3.
   - As L → ∞: θ → 0 and ψ → π/2, since d − r ~ L⁻² is small against sin θ ~ L^{−3/2}. So F_k < 0 for L large.

   Hence F_k(L_k) = 0 for some L_k > 1.
4. **A representation of G_k.** At L_k, A^k = γ(A − r) with γ ≠ 0, so A^k X A^{−k} = B⁻², i.e. W2_k(A, B) = I.
5. **Traces differ.** P(m,+) ~ y^m · x^{−k} y x^k y x⁻¹, whose image is B^m Q (the scalar γ cancels). So
   tr P(m,+) = q₂₂(L^{m+3} + L^{−m}), and
   tr P(m,+) − tr P(m+30,+) = q₂₂ L^{−m} (1 − L³⁰)(L^{2m+3} − L^{−30}).
   This is ≠ 0 because L > 1 and 2m + 33 ≠ 0.
6. **Conclusion.** Traces are class functions on SL(2,ℝ) and tr V⁻¹ = tr V, so P(m,+) ≁ P(m+30,+)^{±1} in G_k. The
   sign − follows from P(m,−) ~ P(m−3,+) (Lean `P_conj`). ∎

Remarks.
- k = 2 is exactly the boundary case (F₂ → 0 as L → 1⁺), and k = 1, 2 are the two values never covered by the
  finite fields (§4.2).
- **Independent numerical check** (`round39_collapse_w2uniform.py`, part 2; mpmath, 50 digits, letter by letter):
  - for k = 3, …, 60 the root L_k is found (L₃ ≈ 1.7908, L₅ ≈ 2.5918, L₆ ≈ 2.9240);
  - ‖W2_k(A, B) − I‖ ≤ 1.4·10⁻⁴⁵;
  - min |tr P(m,+) − tr P(m+30,+)| over m ∈ [−40, 40] is 3157.7.
- The curve is the component a = d of the k-free curve. Singular (`round39_collapse_w2kfree.sing`) shows that the
  k-free curve has exactly two components outside the excluded loci: this one, and one on which y has order 10 (which
  divides 30). This proves the observation of §4.2 in characteristic 0: **every** irreducible representation of any
  G_k in SL(2,ℂ) with y semisimple of order not in {1, 2, 3, 4, 6, 10} satisfies tr xy = tr xy⁻¹ (proved, computer
  algebra).
- Theorem U is not in Lean (it needs the intermediate value theorem and the explicit square roots). The finite-field
  Lean theorems of §4.2 cover k = 5, 6, and Round 38 covers k = 3.

### 4.4 Shapes 1 and 2 on the K-free curve: shape 1 for every K ≥ 2 (Theorem S1), shape 2 for every K ≥ 3 (Theorem S2)

Shape 1 in the canonical frame is G_K = ⟨x, y | W⟩ with W = x^K y⁻¹x⁻¹yx⁻¹y⁻¹x^{−(K−1)}y². The roots of its three
components are `s1_T0` and `s1_T2` of `CollapseIds`, and template T24, which is the only member of C2:
- C0 = y⁻¹x^{−(K−1)}y⁻¹x^K;
- C1 = y⁻¹xy⁻¹xy⁻¹xy⁻¹x^{−(K−1)}yx^K;
- C2 = y⁻¹x⁻¹yx⁻²yxy⁻¹xyx⁻¹yxy⁻¹xyx^{−K}y⁻¹x^K.

**Theorem S1 (proved; the identities are exact computer algebra).** For every K ≥ 2, C0 is conjugate in G_K neither
to C1 nor to C1⁻¹, and C1 is conjugate neither to C2 nor to C2⁻¹. Together with the Lean memberships `s1_C0_T*_rep`,
`s1_C1_T*_rep` and `QC_congr` (§2.3), this separates **all 173 shape-1 cases** (164 C0/C1, 9 C1/C2) for every K ≥ 2.

*Proof.*
1. **Sub-family.** Let C ∈ SL(2,ℂ) with C^{2K−1} = (−1)^K, and put A = −C². Then A^K = (−1)^K C^{2K} = C. For
   x ↦ A, y ↦ B this gives W(A, B) = C B⁻¹(−C⁻²)B(−C⁻²)B⁻¹(−C)B² = −R, with R := C B⁻¹C⁻²BC⁻²B⁻¹CB². So (A, B) is
   a representation of G_K as soon as R = −I.
2. **Family.** Let C = diag(ν, ν⁻¹) and B = (b₁ 1; b₁b₄−1 b₄), with
   - G₂ := (ν²−1)²(ν²+1)b₄² + (ν¹⁰−2ν⁶+1)b₄ + ν⁴ = 0, and
   - b₁ = −1 − ν⁻² − ν⁻⁴ − b₄ν⁻⁴.

   In Singular (`round39_collapse_s1family.sing`, part 1), every entry of R + I reduces to 0 modulo a Gröbner basis
   of the ideal ⟨νν̄ − 1, G₂, b₁ + 1 + ν̄² + ν̄⁴ + b₄ν̄⁴⟩ ⊂ ℚ[b₁, b₄, ν, ν̄], where the variable ν̄ stands for
   ν⁻¹. So R = −I at every point of the family.
3. **Choice of ν.** Take ν_K = e^{iπK/(2K−1)}, so ν_K^{2K−1} = (−1)^K. Also ν_K² ≠ ±1, since ν_K⁴ = 1 would need
   (2K−1) | 2K. So the leading coefficient of G₂ is non-zero and G₂ has a root b₄. Step 2 then gives a
   representation ρ_K of G_K with x^K ↦ C.
4. **Traces.** Let d₀₁ = tr C0 − tr C1 and d₁₂ = tr C1 − tr C2, polynomials in b₁, b₄, ν, ν̄.
   - Singular, part 2: d₀₁ + d₁₂ = tr C0 − tr C2 lies in the family ideal, so d₁₂ = −d₀₁ on the family.
   - Part 3: substitute b₁, then put P(ν) := Res_ν̄(Res_{b₄}(d₀₁, G₂), νν̄ − 1). A resultant is a polynomial
     combination of its two arguments, so d₀₁ = 0 at a family point over ν forces P(ν) = 0.
   - P factors over ℚ into powers of ν, ν − 1, ν + 1, ν² + 1, and three more irreducible factors (listed in
     `round39_collapse_s1check.py`): f₈ = ν⁸ − ν⁶ − ν⁴ − ν² + 1, g₈ = 3ν⁸ + 8ν⁶ + 7ν⁴ + 8ν² + 3, and f₂₄ of
     degree 24.
5. **No root at ν_K.** ν_K is a root of unity (ν_K^{4K−2} = 1) other than 0, ±1, ±i. An irreducible polynomial over
   ℚ that vanishes at a primitive m-th root of unity is a rational multiple of the cyclotomic polynomial Φ_m.
   - f₈ and f₂₄ are monic and differ from every Φ_m of the same degree (m ∈ {15, 16, 20, 24, 30}, resp.
     m ∈ {35, 39, 45, 52, 56, 70, 72, 78, 84, 90}).
   - g₈/3 does not have integer coefficients.

   Hence P(ν_K) ≠ 0, so d₀₁ ≠ 0 and d₁₂ = −d₀₁ ≠ 0 at both points over ν_K.
6. **Conclusion.** Traces are class functions and tr M⁻¹ = tr M on SL(2,ℂ), so ρ_K separates C0 from C1^{±1} and C1
   from C2^{±1}. ∎

Remarks.
- **Independent check** (`round39_collapse_s1check.py 60`, 2 s):
  - sympy confirms that f₈, g₈ and f₂₄ are irreducible and equal to no cyclotomic polynomial;
  - mpmath (60 digits) builds both points over ν_K for K = 2, …, 60 and evaluates W letter by letter, with x^K = A^K
    computed as a power of A (not set to C). It finds ‖W(A, B) − I‖ ≤ 6.7·10⁻⁵⁷ and
    min(|tr C0 − tr C1|, |tr C1 − tr C2|) = 3.005.
- ρ_K is irreducible, although the proof does not need it: ⟨A, B⟩ is reducible iff b₁b₄ = 1, and the corresponding
  resultant has only the factors f₈ and ν (Singular, part 4).
- **How it was found.** `round39_collapse_kfreenum.py torus` scans the K-free torus numerically: x ↦ diag(e^{iθ}, e^{−iθ}),
  x^K replaced by C = diag(e^{iφ}, e^{−iφ}), and Newton in B. For shape 1 the scan shows a straight branch
  φ = π/2 + θ/2, i.e. x = −C², which suggested step 1.
- Theorem S1 is not in Lean: it needs the algebraic numbers ν_K and b₄ and the cyclotomic argument. Before S1, the
  SL(2,p) residues of §4.1 left 1,092 values K ≤ 3000 of shape 1 open, among them the real case K = 7.

**Shape 2 for every K ≥ 3 (Theorem S2).** The remaining question of shape 2 compares the roots `s2_T0` and `s2_T1`:
C0 = yx⁻¹yx^{2K−2} and C1 = y²x^Kyx^{K−1}yx^{2K−2}, in G_K = ⟨x, y | x^K y⁻¹x^{−(K−1)}yx⁻¹y⁻²x^{−(K−1)}y⟩. There are 86
cases, at K = 4 and 6.

**Theorem S2 (proved; exact computer algebra plus interval arithmetic).** For every K ≥ 3, C0 is conjugate in G_K
neither to C1 nor to C1⁻¹. Together with the Lean memberships `s2_C0_T*_rep`, `s2_C1_T*_rep` and `QC_congr`, this
separates **all 86 shape-2 cases** for every K ≥ 3.

*Proof.* Write μ = e^{iθ} for the eigenvalue of x and ν = e^{iφ} for that of C, which replaces x^K. Then
D = C⁻¹A is the image of x^{−(K−1)}, and the relator reads C B⁻¹ D B A⁻¹ B⁻² D B.
1. **K-free family.** Put
   - F(μ, ν) = μ¹⁰ν² − 2μ⁸ν² + μ⁶ν⁶ − μ⁶ν⁴ + μ⁶ − μ⁴ν⁸ + μ⁴ν⁴ − μ⁴ν² + 2μ²ν⁶ − ν⁶;
   - Dn = μ² + μ⁻² − ν² − ν⁻² and N = μν⁻¹ − μ⁻³ν.

   For F(μ, ν) = 0 and Dn ≠ 0, let A = diag(μ, μ⁻¹), C = diag(ν, ν⁻¹), b₄ = N/Dn, b₁ = −μ²b₄ and
   B = (b₁ 1; b₁b₄−1 b₄) ∈ SL(2,ℂ).

   Singular (`round39_collapse_s2family.sing`, part 1): after B is conjugated by diag(1/Dn, 1) to clear
   denominators, Dn⁵(C B⁻¹DBA⁻¹B⁻²DB − I) reduces to 0 modulo ⟨F, μμ̄ − 1, νν̄ − 1⟩, where the variables μ̄, ν̄
   stand for μ⁻¹, ν⁻¹. So the relator is I on the family.

   Part 0 shows where the family comes from:
   - the saturated K-free ideal (x and x^K diagonal, B normalised) is 1-dimensional;
   - its elimination ideal is generated by multiples of F;
   - it contains b₄Dn − N and b₁ + μ²b₄.
2. **Traces.** Part 2 writes a Laurent polynomial Tn(μ, ν) with 45 terms (`results/round39_collapse_s2Tn.txt`) such
   that Tn = Dn⁴(tr C0 − tr C1) on the family.
3. **On the torus.** F(e^{iθ}, e^{iφ}) = 2i e^{i(5θ+4φ)} G(θ, φ) (sympy), with
   G = sin(5θ−2φ) − 2 sin(3θ−2φ) + sin(θ+2φ) − sin θ + sin(θ−4φ).
4. **Angle condition.** A representation of G_K needs C = A^K, i.e. φ = Kθ. Put g_K(θ) = G(θ, Kθ). Then
   g_K(π/(3K)) > 0 > g_K(2π/(3K)) for every K ≥ 3:
   - G(0, φ) = 4 sin 2φ sin²φ, which equals ±3√3/2 at φ = π/3, 2π/3, and |∂G/∂θ| ≤ 5 + 6 + 1 + 1 + 1 = 14.
     So |g_K(θ) − G(0, Kθ)| ≤ 14θ, and both inequalities hold once 3√3/2 > 28π/(3K), i.e. for K ≥ 12.
   - For 3 ≤ K ≤ 11 they are checked by interval arithmetic (`round39_collapse_s2verify.py`, part 3; for example
     K = 4 gives 2.380 and −2.500).

   So g_K has a zero θ* ∈ (π/(3K), 2π/(3K)), and (θ*, Kθ*) lies in R = [0, 2π/9] × [π/3, 2π/3].
5. **Non-degeneracy on R.** Part 2 of the script uses interval arithmetic (mpmath `iv`, outward rounding) on a box
   that contains R with a margin of 0.01. It covers the box by 864 sub-boxes:
   - on 805 of them, G ≠ 0;
   - on the other 59, Dn ≠ 0 and Tn ≠ 0 (its real or imaginary part is bounded away from 0).

   Part 5 repeats this without interval arithmetic: numpy on 355 × 534 cells of side 0.002, with explicit Lipschitz
   bounds from the coefficients. Every cell has G ≠ 0, or Dn ≠ 0 and Tn ≠ 0; none is undecided.

   Hence Dn ≠ 0 and tr C0 − tr C1 = Tn/Dn⁴ ≠ 0 at μ* = e^{iθ*}, ν* = e^{iKθ*} = μ*^K.
6. **Conclusion.** By steps 1 and 3, x ↦ diag(μ*, μ*⁻¹), y ↦ B is a representation of G_K (x^K ↦ C). By step 5,
   tr C0 ≠ tr C1, so C0 ≁ C1^{±1} in G_K. ∎

Remarks.
- **Independent check** (`round39_collapse_s2verify.py 60`, part 4; mpmath, 50 digits). For K = 3, …, 60 it finds the
  root θ*, builds B from the lift, and evaluates the relator letter by letter with x^K = A^K computed as a power of A.
  - ‖W − I‖ ≤ 1.0·10⁻⁴⁹ and min |tr C0 − tr C1| = 3.002.
  - For example, K = 4 gives θ*/π = 0.1310 and difference 3.426; K = 6 gives θ*/π = 0.0846 and 3.212.
  - Sanity check: Tn/Dn⁴ at three points of the arc equals the trace difference computed from the matrices.
- **How it was found.** The torus scan (`results/round39_collapse_kfreenum.txt`) traced this arc from the degenerate
  point (θ, φ) = (0, π/2): tr C0 − tr C1 stays between 2.08 and 4.00 for θ ∈ (0, 2.08]. Newton at fixed K (`perK`)
  found separating numerical solutions for K = 3, …, 12.
- At K = 2, g₂(θ) = 2 sin θ (1 − cos 6θ) ≥ 0, so this curve gives nothing there. Shape 2 has no case at K = 2.
- Theorem S2 is not in Lean: it needs the point μ*, the intermediate value theorem and interval bounds.

**Theorems S1 and S2 together:** all 259 cases of shapes 1 and 2 (the two largest shapes after shape 0) are separated
for every K ≥ 3. The separation is proved but not in Lean; the reduction to the roots is in Lean.

## 5. What is and is not shown

**Shown.**
- Lean: 241 K-uniform identities and the component structure of the 73 non-trivial components; 70 fixed-point
  separations for every K ≥ K₀ (both files compile, §7).
- Proved: Lemma 1, i.e. one relator application is decidable by rotations.
- Computed with an independent check (invariants constant on components):
  - 247 components, 226 questions;
  - 103 / 169 framed questions separated for every K ≥ K₀;
  - 24 shapes closed completely.
- Shapes 1 and 2 (259 cases) reduce to 3 questions.
- Lean: P(m,±) ≁ P(m+30,±)^{±1} in G_5 and G_6 for every m (with Round 38: at k = 3, 5, 6). Proved: Lemma W, which
  explains Round 38's residual classes, and Theorem U, which settles P(m,±) vs P(m+30,±) for every k ≥ 3.
- Proved (exact computer algebra, plus interval arithmetic for S2): Theorems S1 and S2. With the Lean memberships, all
  173 shape-1 cases are separated for every K ≥ 2 and all 86 shape-2 cases for every K ≥ 3. The memberships are in
  Lean; the separations are not.

**Not shown.**
- No disproof, no elimination, no Ŝ finiteness.
- The identity search is complete for one application at K₁ only up to the natural lift, and two-step chains are
  limited to common one-step neighbours. More identities may exist, so a separate component is **not** a proof of
  non-conjugacy.
- 63 framed questions and 57 unframed questions have no uniform separation.
- Theorems U (W2_k for every k ≥ 3), S1 (shape 1 for every K ≥ 2) and S2 (shape 2 for every K ≥ 3) are proved on
  paper with computer-checked identities (S2 also with interval arithmetic), not in Lean.
- New templates at larger bounds need their own check.

## 6. Reproduction and files

All heavy jobs ran as `nice -n 10 bash -c 'ulimit -v 3000000; …'`; each took under 1 minute except the SL(2,p) run
(about 20 minutes for p ≤ 43).
1. `python3 experiments/round39_collapse_mine.py --two --json results/round39_collapse_ids.json > results/round39_collapse_mine.txt` (48 s).
2. `python3 experiments/round39_collapse_lean.py results/round39_collapse_ids.json lean/ACResearch/Round39/CollapseIds.lean`.
3. `gcc -O2 -o msearch38 experiments/round38_uniform_msearch.c`; the binary path is `MSEARCH` in
   `round39_collapse_models.py`. Then
   - `python3 experiments/round39_collapse_models.py results/round39_collapse_ids.json > results/round39_collapse_u1.txt`;
   - `python3 experiments/round39_collapse_models.py results/round39_collapse_ids.json --local --smax 8 --json results/round39_collapse_models.json > results/round39_collapse_models.txt`.
4. `python3 experiments/round39_collapse_leanmodels.py results/round39_collapse_ids.json results/round39_collapse_models.json lean/ACResearch/Round39/CollapseModels.lean`.
5. `gcc -O2 -o sl2res experiments/round39_collapse_sl2res.c`; then `python3 experiments/round39_collapse_sl2res.py
   results/round39_collapse_ids.json 2:C0:C1,1:C0:C1,1:C1:C2 5,7,…,43 --kmax 3000 --cert FILE`. The binary path is
   `EXE` in the script.
6. Lean: `cd lean; lake env lean ACResearch/Round39/CollapseIds.lean`, and the same for `CollapseModels.lean` and
   `CollapseW2SL2.lean`.
7. W2_k: `gcc -O2 -o w2sl2 experiments/round39_collapse_w2sl2.c`; `./w2sl2 p` for each prime 7 ≤ p ≤ 199,
   concatenated into `results/round39_collapse_w2reps.txt` (under 1 minute in all). Then:
   - `python3 experiments/round39_collapse_w2check.py results/round39_collapse_w2reps.txt` (independent re-check);
   - `python3 experiments/round39_collapse_w2cover.py results/round39_collapse_w2reps.txt stats | fixed 3,5,6 | ktest 20000`
     (`results/round39_collapse_w2sl2.txt`);
   - `python3 experiments/round39_collapse_w2cert.py results/round39_collapse_w2reps.txt 5,6 certificates/round39_collapse_w2m_sl2.txt`,
     then `python3 experiments/round36_coord_sepcheck.py certificates/round39_collapse_w2m_sl2.txt` (56 MAT OK);
   - `python3 experiments/round39_collapse_w2lean.py lean/ACResearch/Round39/CollapseW2SL2.lean`.
8. Theorem U: `python3 experiments/round39_collapse_w2uniform.py 60` (16 s; sympy identities, then the mpmath check);
   `Singular -q experiments/round39_collapse_w2fam.sing` (identity modulo the curve ideal);
   `Singular -q experiments/round39_collapse_w2kfree.sing` (the two components of the k-free curve).
9. Theorem S1: `Singular -q experiments/round39_collapse_s1family.sing` (1 s; parts 1–4 of the proof), then
   `python3 experiments/round39_collapse_s1check.py 60` (2 s; cyclotomic check and mpmath check).
10. Theorem S2: `Singular -q experiments/round39_collapse_s2family.sing` (27 s; writes
   `results/round39_collapse_s2Tn.txt`), then `python3 experiments/round39_collapse_s2verify.py 60 > results/round39_collapse_s2verify.txt`
   (3 s; sympy, interval arithmetic, mpmath check, grid check). The shape 1 and 2 numerics in `results/round39_collapse_kfreenum.txt` come from `python3 experiments/round39_collapse_kfreenum.py
   torus W u v` and `… perK W u v 3-12` (W, u, v as token strings, listed in the file's headers).

**Files.**
- Experiments: `experiments/round39_collapse_{lib, mine, lean, models, leanmodels, sl2res, covcheck, w2check, w2cover,
  w2cert, w2lean, w2uniform, s1check, s2verify, kfreenum}.py`, `experiments/round39_collapse_{sl2res, w2sl2}.c` and
  `experiments/round39_collapse_{w2kfree, w2fam, s1family, s2family}.sing`.
- Results: `results/round39_collapse_{mine.txt, ids.json, u1.txt, models.txt, models.json, sl2res.txt, w2reps.txt,
  w2sl2.txt, kfreenum.txt, s2Tn.txt, s2verify.txt}`.
- Certificates: `certificates/round39_collapse_sl2cov.txt` (COV lines: p, trace of A, n, r, B, A, then shape and words);
  `certificates/round39_collapse_w2m_sl2.txt` (56 MAT lines, coordinator format).
- Lean: `lean/ACResearch/Round39/{CollapseIds, CollapseModels, CollapseW2SL2}.lean`.

## 7. Compile status

- `CollapseModels.lean`: `lake env lean ACResearch/Round39/CollapseModels.lean` exits 0 with no errors (only linter
  warnings about `<;>`), in 99 s with peak memory about 4.6 GB. All 70 `…_sep` theorems print
  `[propext, Classical.choice, Quot.sound]`.
- `CollapseIds.lean`: `lake env lean ACResearch/Round39/CollapseIds.lean` exits 0 with no errors, in 583 s with peak
  memory about 2.6 GB. `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for `QC_trans`,
  `s0_C0_T4_rep`, `s0_C0_T8_rep`, `s0_C0_T12_rep`, `s266_C0_T2_rep`, `s271_C0_T1_rep` and `s278_C0_T1_rep`.
- `CollapseW2SL2.lean` (imports `Round38.UniformW2Conj`): exits 0 with no errors in 14 s. `#print axioms` gives
  `[propext, Classical.choice, Quot.sound]` for `K5.sep_P30`, `K5.sep_P30_minus`, `K6.sep_P30` and `K6.sep_P30_minus`.
- In all three files `sorry` and `native_decide` occur only in the module docstring (the sentence saying they are not
  used). `lake build ACResearch.Round39.CollapseIds` also succeeds (needed by any later file that imports it).

## 8. Leads for Round 40

1. **Run the K-free pipeline on the remaining 63 framed and 57 unframed questions.** Theorems U, S1 and S2 follow one
   pattern, and each step is mechanical:
   - (a) Singular: saturate the K-free ideal (x and x^K diagonal, B normalised) and eliminate B. This gives a plane
     curve F(μ, ν) = 0 and a rational lift of B (S2: 27 s).
   - (b) Torus form G(θ, φ) and the angle condition φ = Kθ. Solve it by an explicit sign change for K ≥ K₀, from a
     bound on ∂G/∂θ, and by interval arithmetic for small K.
   - (c) Interval arithmetic for tr u ≠ tr v on the relevant region, or a resultant and cyclotomic argument when a
     sub-family puts the angle at a root of unity (S1).

   When the relator's z-sum is 0, C only matters up to a scalar. That is why W2 (Theorem U) needed C ∝ A − r
   rather than C ∈ SL(2).
2. **Lean ports of Theorems S1, S2 and U.**
   - S1: the family identities are ideal memberships, so `linear_combination` with Singular's lift coefficients
     proves them. For P(ν_K) ≠ 0, use minpoly(ν_K) = Φ_m: Φ_m | f forces φ(m) ≤ deg f, which leaves finitely many m
     to exclude, so irreducibility of f₈ and f₂₄ is not needed.
   - S2 and U: the intermediate value theorem (in Mathlib) on explicit real functions, plus rational error bounds in
     place of the interval boxes.
   - For the real cases only (shape 1 at K = 4, 6, 7; shape 2 at K = 4, 6), finite-field versions of the S1/S2
     families give `decide`-checkable certificates as in `CollapseW2SL2`. For example, for S1 at K = 7, ν has order 26
     in 𝔽_p with p ≡ 1 (mod 26).
3. **Use the collapse tables on new closures.** Classify every new FAMOPEN pair into the 247 components, and extend the
   identity search to the new templates. Only cross-component pairs need separation. A new pair inside one
   component, with frames outside D, is an elimination candidate that comes with a Lean-proved conjugacy. The
   computed cycle-type separations (24 questions) and the frame change for c ≠ 0 shapes still need Lean, through a
   power variant of `sep_of_local`.
