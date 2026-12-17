# Round 56, track en: the last R ∈ D pairs (twisted Fox components, Lean), R₂₂⁻¹ in Ḡ_{W₁}, and Cl(10, 6)

No disproof is claimed. No family member with a hidden reflection outside D was found. **All 13 open R ∈ D pairs of
Round 55 are now separated** (Cl(9, 6): 3, Round 54's survivors: 10), ten of them by Lean theorems. **R₂₂⁻¹ in Ḡ_{W₁}
stays open.** A new obstruction explains why: every finite quotient of Ḡ_{W₁} whose structure was examined has x³⁰
central, and that alone makes R₂₂⁻¹ conjugate to s^{±1} in the quotient; all solvable quotients of Ḡ_{W₁} are cyclic.
**Cl(10, 6), new classes:** the SL(2)-poor slice (900 pairs) and segments 0, 1, 2 and 4 (2,374,497 pairs, 61,446 classes) are finished. Every pair in them is separated; the 13 R ∈ D
survivors at level 1 or 3, nine of them by Lean theorems. No decisive pair survived the five level-1 stages in any of them. Segment 3 (640,014 pairs) was not run. Lemma 3 (proved): metabelian quotients never separate a candidate pair.

Labels as in earlier rounds:

* **Lean**: theorem name given; kernel-checked, no `sorry`, no `native_decide`.
* **proved**: the argument is written out here.
* **computed**: reproduction command plus an independent second check.
* **heuristic**, **conjectured**, **open**.

Notation as in Rounds 52–55:

* s = W_E = xyXY³XY³Xyxy³ (node partner), W₁ = x⁸yX⁷y³xy³xYXY³.
* R_k = x^k y X^{k−1} y, ν: x ↦ x⁻¹, y ↦ y⁻¹, Ḡ_W = ⟨x, y | W, νW⟩.
* A candidate t is **decisive** if its hidden reflection lies outside D. A decisive t with t ~ s^{±1} in G_W would
  eliminate the candidate. **R ∈ D** pairs are harmless either way.
* "Separated" means t is conjugate to neither s nor s⁻¹ in G_W (Round 30 Lemma D: (W, t) ∉ Fam(W, [s])).

| # | Result | Label | § |
|---|---|---|---|
| 1 | **Twisted Fox test.** Take a representation ρ of the base M over F_ℓ, a row α fixed by ρ(m_{s'}), and a column β killed by all ρ(∇W_i). Then λ = αρ(·)β kills the Round 55 obstruction module S. So αρ(D_g)β ≠ 0 for every g in the transporter separates t from s'. Each g may use its own ρ and its own ℓ. Corollary: if the level-3 extension μ_N(G) has order \|M\| ("inflated" class), ρ adds nothing beyond M | proved | 1.1 |
| 2 | **All 13 open R ∈ D pairs separated.** 69 certificates: level-3 over A₇, S₇, A₈, S₈, PSL(2, 11/13/17/23/25/31), PSL(3, 3), PSU(3, 3), M₁₁ and level-1 (empty transporter). The independent checker accepts all 69 and rejects 7/7 forged certificates | computed (`round56_en_twcheck.py`: "certificates in file 69 all valid") | 1.2 |
| 3 | **10 of the 13 pairs are Lean theorems** (`not_conj_c01` … `not_conj_c13` except c02, c04, c11): single epimorphisms onto M₁₁ (deg 11), PSL(3, 3) (deg 13), PSL(2, 25) (deg 26), fixed-point counts of t^k vs s^k | **Lean** (`ACResearch.Round56.EnSep`) | 1.3 |
| 4 | **R₂₂⁻¹ in Ḡ_{W₁}: open, with a reason.** If x³⁰ or x¹³ is central in a quotient of G_{W₁}, then R₂₂ ~ R₉ ~ s there. In every finite quotient whose structure was examined (GQuotients images A₅, PSL(2, 11)², PSL(2, 13)², PSL(2, 23), PSL(2, 49); all level-3 extensions μ_N; iterated char-5 extensions up to dimension 67) x³⁰ is central. Level 4 over 5⁵:PSL(2, 11): all monomial constituents for q ≡ 1 (mod 5) and the F₂ affine permutation module give no new H¹, and R₂₂⁻¹ ~ s⁻¹ in both extensions E₁₁, E₁₂. The full level-3 test over F_ℓ[M] (A₅, PSL(2, 11)², PSL(2, 13)², ℓ ≤ 13) and Sym^k components over SL(2, p) do not separate. Of all nontrivial h¹ > 0 modules found, only three classes are G-specific (PSL(2, 11) #2: two 5-dim F₅; PSL(2, 23): one 22-dim F₂); all others are inflated. Ḡ_{W₁}' is perfect (its Alexander module vanishes, Res = −1), so every solvable quotient is cyclic | proved (mechanism, inflation lemma, Ḡ' = Ḡ'') / computed (tests) / conjectured (x³⁰ central in Ḡ_{W₁}) | 1.4 |
| 5 | **Cl(10, 6), SL(2)-poor slice** (24 new classes with no absolutely irreducible SL(2, F_p)-point for 7 ≤ p ≤ 61; 900 pairs, 838 decisive): all separated. PSL(2, p ≤ 37) separates none; S₅–S₈ separate 665; PSL(2, 67 … 107) separate 235 | computed (`round53_en_pslcheck.py` 235 / 0, `round52_en_permcheck.py` 665 / 0) | 2.1 |
| 6 | **Cl(10, 6), segments 0, 1, 2 and 4** (61,446 new classes, 2,374,497 pairs): all separated. 62,178 decisive pairs survive PSL(2, p ≤ 37); none survives the five stages. The 13 R ∈ D survivors are separated at level 3 (AGL(1, 5) with a 4-dim F₁₃-module; A₇, S₇, A₈, S₈; PSL(2, 11/13/17/19/23/25); PSL(3, 3), PSU(3, 3), M₁₁) or at level 1 (PSL(3, 3), M₁₁, PSU(3, 3)); nine of them are Lean theorems | computed (pslcheck 630,262 + 629,462 + 629,835 + 446,524 / 0, permcheck 9,743 + 10,550 + 10,165 + 7,943 / 0, `round56_en_twcheck.py` 21 + 7 + 9 + 42 valid) / **Lean** (`ACResearch.Round56.EnSepCl106`) | 2.2–2.6 |
| 7 | **Uniform statement: none found.** Separating stages of decisive pairs are spread over S₅ … S₈ and PSL(2, 41 … 107). R ∈ D pairs need bases from order 20 (AGL(1, 5)) up to 40,320 (S₈). No proof that R ∉ D forces a level-3 obstruction. Lemma 3: metabelian quotients (in particular level ℓ over an abelian base) never separate, so a separating base must be non-abelian | computed (data) / proved (Lemma 3) / open | 3 |

## 1. Question 1: the open R ∈ D pairs

The 14 open cases are listed in `results/round56_en_summary.txt` §A, with tags c01–c13 and w1b:

* **c01–c10**: Round 54's ten survivors of Cl(10, 2) ∪ Cl(10, 4) that Round 55 could not separate. c01 and c10 are
  the x⁷ / x¹² central-power pairs.
* **c11–c13**: Cl(9, 6) segments 2 and 3.
* **w1b**: R₂₂⁻¹ in Ḡ_{W₁}.

All 13 pairs c01–c13 have t ∈ {XXXYxxY, XXXyxxy, XYXYYXYXYxyyxyxyyxY} and hidden reflection in D.

### 1.1 The twisted Fox component test (proved)

**Setting.**

* G = ⟨x, y | W₁, …, W_r⟩ and π: G → M a finite base. R = F_ℓ[M].
* v_w = ∇w = (∂w/∂x, ∂w/∂y) mod ℓ ∈ R². m_w = π(w).
* Z = {z ∈ R²: z₁(m_x − 1) + z₂(m_y − 1) = 0}.

**Round 55 criterion** (§1.6 there, proved). t ~ s' in Q_ℓ = G/K'K^ℓ, K = ker π, iff some g ∈ T(t, s') = {g: g m_t g⁻¹ =
m_{s'}} has

D_g = v_{s'} − g·v_t − (1 − m_{s'}) u_g ∈ S = (1 − m_{s'}) Z + Σ_i R·∇W_i,

where u_g is the Fox vector of a word for g. If c t c⁻¹ = s' in G, then g = π(c) satisfies D_g ∈ S_ℓ **for every ℓ
simultaneously**: the element c, hence g, does not depend on ℓ.

**Lemma 1 (proved).**

* *Hypotheses.* ρ: M → GL_d(F_ℓ) is any representation (row vectors, ρ(gh) = ρ(g)ρ(h)), extended linearly to R; put
  ρ(z) = [ρ(z₁) | ρ(z₂)] for z ∈ R². α is a row with αρ(m_{s'}) = α. β is a column with ρ(∇W_i)β = 0 for all i.
* *Claim.* λ(z) = α ρ(z) β vanishes on S.
* *Proof.* λ((1 − m_{s'})z) = α(1 − ρ(m_{s'}))ρ(z)β = 0, and λ(r∇W_i) = αρ(r)ρ(∇W_i)β = 0. ∎

**Consequence.** Suppose every g ∈ T(t, s) ∪ T(t, s⁻¹) carries a triple (ρ_g, α_g, β_g), over any prime ℓ_g, with
α_g ρ_g(D_g) β_g ≠ 0. Then t is conjugate to neither s nor s⁻¹ in G. Two simplifications follow from the hypotheses on
α and β:

* The u_g-term drops out, so a certificate needs only the matrices ρ(g), not a word for g.
* Coboundary directions β ∈ col[ρ(x) − 1; ρ(y) − 1] always give 0 on T. This uses Φ(D_g) = m_{s'}g − g m_t = 0, where
  Φ(z) = z₁(m_x − 1) + z₂(m_y − 1).

So only H¹(G; ρ) matters, with h = dim ker[ρ(∇W_i)] − rank[ρ(x) − 1; ρ(y) − 1].

**Lemma 2 (inflated classes are useless; proved).**

* *Construction.* N is a basis of ker[ρ(∇W_i)]_i. Then μ_N(w) = [[ρ(w), ρ(∇w)N], [0, I]] is a representation of G.
* *Conjugacy in μ_N(G).* If μ_N(c)μ_N(t)μ_N(c)⁻¹ = μ_N(s'), compare top-right blocks: ρ(D_g)N = 0 with g = π(c).
* *Claim.* If μ_N(G) → M is an isomorphism (|μ_N(G)| = |M|, i.e. the classes are inflated from H¹(M; ρ)), then every
  g ∈ T lifts to such a c. So ρ separates nothing that M does not.

**Exactness (heuristic, not proved here; no claim depends on it).** For absolutely irreducible ρ we expect the test to
be exactly the ρ-isotypic part of the Round 55 criterion. For non-semisimple F_ℓ[M] the full test
(`round55_en_fox3np.py`) can be stronger than all components together, which is why §1.4 runs both. "OPEN" for the
component test therefore means only "not separated by the tested components".

**Implementation.**

* `experiments/round56_en_epimods.g` (GAP) computes the bases. It runs GQuotients onto a target list (images named
  exactly as the target group; PSU(3, 3) as a permutation group via IsomorphismPermGroup). It then takes the composition
  factors of the permutation module over F_ℓ, plus tensor products of constituents.
* `experiments/round56_en_limods.g` gives bases from the actions on cosets of subgroups of index ≤ k.
* `experiments/round56_en_twfox.py` runs the test and writes certificates.
* `experiments/round56_en_twcheck.py` is the independent checker. It uses its own BFS over xyXY. It verifies that every
  MOD is a representation of the base, by comparing R[g]·ρ(c) with R[gc] along its own words for all g and all four
  letters. It computes Fox derivatives by a suffix recursion (twfox uses a prefix one). For each candidate and sign it
  checks the transporter; then, for every transporter element, the block's α, β, both constraints and αρ(D_g)β ≠ 0,
  using its own word for g. EMPTY lines are verified as an empty transporter.
* The checker is new rather than an extension of `round55_en_fox3check.py`. The twisted certificates carry module
  matrices and functionals (α, β) instead of F_ℓ[M]-vectors.

**Validation (computed).** On Round 55's Question 3 base (Ḡ_{W₁} → PSL(2, 11) #2) the test reproduces Round 55
exactly: R₃⁻¹, R₄⁻¹, R₁₀⁻¹, R₁₅⁻¹, R₁₆⁻¹, R₂₁⁻¹ separated, R₂₂⁻¹ and the controls not. The separating module is one of the
two 5-dimensional F₅-modules; the trivial module separates one sign. Positive controls (t = s) were never separated in
any base of this round: 236 control lines over all logs, 0 SEP.

### 1.2 Results for c01–c13 (computed)

Bundle: `certificates/round56_en_twfox_open13.txt`, 69 certificates (several bases per case, some twice from two
target lists).

* Check: `python3 experiments/round56_en_twcheck.py certificates/round56_en_twfox_open13.txt` gives "certificates in
  file 69 all valid" (2 min). Each file `cert3_cNN` was also checked separately: 13 files, all valid.
* Negative tests on one PSL(2, 31) certificate of c09 (`results/round56_en_summary.txt` §C). All 7 forgeries are
  rejected (exit 1):
  * one α entry flipped → FAILED;
  * one β entry flipped → FAILED;
  * a letter of W changed → "relator not trivial in the base";
  * one block deleted → MISSING;
  * blocks relabelled to the control t = s → FAILED / MISSING;
  * a false EMPTY claim for t = s → "transporter not empty";
  * one module entry changed → rejected (not a representation of the base).

| case | t | level-1 separations (images) | level-3 separating bases (ℓ ∈ {2, 3, 5, 7}) |
|---|---|---|---|
| c01 | XXXYxxY | M₁₁ | PSL(2, 13) (14-dim F₂), PSL(3, 3), PSU(3, 3) |
| c02 | XXXYxxY | – | A₈ (two actions), PSL(2, 31) |
| c03 | XYXYYXYXYxyyxyxyyxY | PSL(3, 3) (2 epis) | – |
| c04 | XYXYYXYXYxyyxyxyyxY | – | S₈, M₁₁ |
| c05 | XXXyxxy | PSL(2, 25), M₁₁ | A₇, A₈, PSU(3, 3) |
| c06 | XXXyxxy | M₁₁ | S₇ (2), S₈ |
| c07 | XXXyxxy | PSL(2, 25) | S₈, PSL(2, 11), PSL(2, 17), PSL(3, 3) (2) |
| c08 | XXXyxxy | M₁₁ | S₈, PSL(2, 25) |
| c09 | XXXYxxY | M₁₁ (2) | PSL(2, 31) |
| c10 | XXXYxxY | PSU(3, 3), M₁₁ | S₇ (2), PSL(2, 11), PSL(2, 13) |
| c11 | XYXYYXYXYxyyxyxyyxY | – | S₈ (2), PSL(2, 17) |
| c12 | XXXYxxY | PSU(3, 3), M₁₁ | S₇, S₈, PSL(2, 17) (2) |
| c13 | XXXYxxY | M₁₁ | PSL(2, 11), PSL(2, 13), PSL(2, 23), PSL(2, 25) (2), PSL(3, 3) |

Round 55's level-3 search used bases of order ≤ 1344 coming from actions of small degree. The new separations use
GQuotients images, mostly of order 2,448 – 40,320. The exceptions are c01 (PSL(2, 13), order 1092, a 14-dim F₂-module)
and c07, c10, c13 (PSL(2, 11) / PSL(2, 13)).

**Consequences (computed, from the certificates).**

* With c01–c10 decided, every candidate of Round 54's Cl(10, 2) and Cl(10, 4) slices is separated: Round 54 did all
  decisive ones, Round 55 51 of the 61 R ∈ D survivors, and this round the last 10.
* With c11–c13, the same holds for the Cl(9, 6) slice: Round 55 separated every decisive pair and 12 of the 15 R ∈ D
  pairs.

### 1.3 Lean (10 of the 13)

`lean/ACResearch/Round56/EnSep.lean` imports only Mathlib. The criterion `not_conj_of_perm` and its helpers are copied
verbatim from `ACResearch.Round55.EnSolv`.

* Command: `export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round56/EnSep.lean`.
  23 s, no errors.
* Output (`results/round56_en_lean_axioms.txt`): `not_conj_c01`, `c03`, `c05`, `c06`, `c07`, `c08`, `c09`, `c10`,
  `c12`, `c13` and `not_conj_of_perm` depend on [propext, Classical.choice, Quot.sound].
* Each theorem states, for its pair, ¬∃ c e, (e = 1 ∨ e = −1) ∧ t·(c s^e c⁻¹)⁻¹ ∈ normalClosure {W}.
* Each proof is one permutation pair checked by `decide`:
  * M₁₁ of degree 11 for c01, c05, c06, c08 (k = 2), c09, c10, c12, c13;
  * PSL(3, 3) of degree 13 for c03;
  * PSL(2, 25) of degree 26 for c07.

  The relator maps to 1, and nfix(t^k) ≠ nfix(s^k) (k = 1 unless stated).
* Generator: `python3 experiments/round56_en_lev1lean.py CASES "epi_{tag}.out" OUT`. It picks the smallest-degree image
  with a fixed-point difference.
* c02, c04 and c11 have no level-1 separation among the images found; their level-3 certificates are not formalised.

### 1.4 R₂₂⁻¹ in Ḡ_{W₁}: open

**Mechanism (proved).** R_{1−k} = X^{k−1}yx^k y is a cyclic rotation of R_k, so R_{1−k} ~ R_k in the free group. If x^N
is central in a quotient, then R_{k+N} = x^N R_k X^N = R_k there. By Round 55, R₉ ~ W_E = s in G_{W₁}. Hence in every
quotient of G_{W₁} (so also of Ḡ_{W₁}):

* if **x¹³** is central: R₂₂ = R₉;
* if **x³⁰** is central: R₂₂ = R₋₈ ~ R₉ (1 − (−8) = 9).

In either case R₂₂⁻¹ ~ s^{±1} in that quotient.

In particular, a level-3 quotient G/K'K^ℓ over a base in which x has order dividing 6 has x^{6ℓ} = 1. With ℓ = 5 that
gives x³⁰ = 1. This is why Round 55's PSL(2, 11), ℓ = 5 quotient separates R₃⁻¹ but not R₂₂⁻¹. With ℓ = 2 the same
argument gives R₂₂ ~ R₃, so ℓ = 2 helps only if R₃⁻¹ is already separated.

**Everything tried (computed; `results/round56_en_summary.txt` §B).**

1. *Level 1.* GQuotients of Ḡ_{W₁} onto the following target groups:
   * A₅, A₇, S₇, A₈, S₈, PSL(3, 3), PSU(3, 3), M₁₁;
   * PSL(2, q) for q ∈ {11, 13, 17, 19, 23, 25, 27, 29, 31, 37, 41, 43, 47, 49, 53}.

   Images found: A₅ (1), PSL(2, 11) (2), PSL(2, 13) (2), PSL(2, 23) (1), PSL(2, 49) (1). In all of them x has order 3
   or 6, and none separates.
2. *Level-3 components* over all seven images: R₂₂⁻¹ not separated. Primes: ℓ ∈ {2, 3, 5, 7} for the five images of
   the first list, ℓ ≤ 13 for A₅, and ℓ ∈ {2, 3, 7, 11, 13} for PSL(2, 49) (there only the constituents of the
   50-point permutation module).
3. *Defining characteristic.* `experiments/round56_en_symtest.py` uses the SL(2, p)-lifts of the PSL(2, p)
   epimorphisms. W₁ and νW₁ both map to I and det = 1; this is GAP output from `round56_en_sl2lift.g` and is
   rechecked in Python.
   The bases are SL(2, 11) (2), SL(2, 13) (2), SL(2, 23); the modules are Sym^k, 1 ≤ k ≤ p − 1. Only Sym^{p−3} (and
   Sym² for p = 23) have h > 0. Nothing is separated, not even R₃⁻¹.
4. *Full level 3* (Round 55's exact criterion over F_ℓ[M], `round55_en_fox3np.py`): A₅, PSL(2, 11) #1 and #2,
   PSL(2, 13) #1 and #2, with ℓ ∈ {2, 3, 5, 7, 11, 13}. R₂₂⁻¹ is never separated. R₃⁻¹ is separated only by
   PSL(2, 11) #2 with ℓ = 5, as in Round 55.
5. *Which classes are G-specific* (`round56_en_w1bext.py infl`, §B): for every module with h > 0, build μ_N and compute the order of its
   image.
   * A₅, PSL(2, 11) #1, both PSL(2, 13) and PSL(2, 49): every nontrivial h > 0 class is inflated (image order = |M|),
     hence useless by Lemma 2.
   * The only G-specific classes are two 5-dim F₅-modules over PSL(2, 11) #2 and one 22-dim F₂-module over PSL(2, 23).
   * In their extensions: over PSL(2, 23) x has order 6 (x⁶ = 1). Over PSL(2, 11) #2 x has order 30 and x⁶ is not
     central (Round 55's Proposition C consequence, recomputed), but x³⁰ = 1.
6. *Level 4 in characteristic 5* (`round56_en_w1bext.py iter`, §B): H¹ of the 6-dim extension modules μ(m11), μ(m12)
   is 0. The tensor products μ⊗μ' (36-dim) and μ⊗m_j for the nontrivial F₅-constituents m_j (30–66-dim) have h = 1.
   In all their extensions (31–67-dim) x³⁰ = 1.
7. *Level 4 in characteristic q ≡ 1 (mod 5)* (`round56_en_w1bext.py mono`, §B). E = μ(m11)(G) is an extension of
   PSL(2, 11) by the irreducible module m11. It is larger than PSL(2, 11), so |E| = 660·5⁵ = 2,062,500 (proved). The
   nonzero rows of F₅⁵ form 18 orbits under PSL(2, 11): 55 (4), 66 (4), 165 (4), 330 (6). On each orbit the monomial
   E-module Ind(χ̃) is given by e_u·g = ζ^{−u·N_g} e_{uX_g}. Over F_q with q ∈ {11, 31, 41, 61}, and for μ(m12) with
   q ∈ {11, 31}, every one of them has h¹ = 0. Not tested: the other constituents Ind(χ̃ ⊗ ψ) with ψ ≠ 1, and
   characteristics 2, 3, 7, … (these need F₁₆, F₈₁, …).
8. *Level 4 over F₂, the whole affine permutation module* (`experiments/round56_en_w1baff2.py MI`).
   * Setup: E_i = μ(m_i)(G) for i = 11, 12. The module is F₂[F₅⁵], 3125-dim, with E acting by affine maps. The kernel
     of the stacked 6250 × 6250 relator matrix is computed by bit-packed elimination. The E-transporter is computed as
     the lifts of the PSL(2, 11)-transporter times the 3125 translations.
   * Result: h = 1 (kernel dimension 3125 = 3124 coboundaries + 1). For R₂₂⁻¹, the E-transporter of s is empty and
     that of s⁻¹ has 30 elements, in both E₁₁ and E₁₂; none of them is resolved. So R₂₂⁻¹ ~ s⁻¹ in E₁₁ and in E₁₂.
   * Positive control: R₃⁻¹ ~ s⁻¹ in E₁₁ (s-transporter empty), but R₃⁻¹ ~ s in E₁₂ (s⁻¹-transporter empty). So
     R₃⁻¹ is separated in the fibre product E₁₁ ×_M E₁₂, which matches Round 55's level-3 separation.
9. *Solvable quotients: there are none beyond the cyclic ones* (proved; computed second check). Ḡ_{W₁}' is perfect.
   * Proof: H₁(Ḡ_{W₁}) = ℤ with φ(x) = t³, φ(y) = t⁻². With u = xy and a = x(xy)⁻³ (a free basis, φ(a) = 1) the
     Alexander module A = Ḡ'/Ḡ'' is the cyclic Λ-module Λ/(f₁, f₂), Λ = ℤ[t^{±1}], with f_i = φ(∂r_i/∂x)(t − 1)/(t⁻² − 1)
     up to units (Fox chain rule; the u-column vanishes by the fundamental formula). For r₁ = W₁, r₂ = νW₁ both f_i
     have degree 28, leading coefficient ±1 and constant term ±1, and Res(f₁, f₂) = −1. So ℤ[t]/(f₁, f₂) = 0 and A = 0.
   * Reproduction: `python3 experiments/round56_en_alex.py W1,νW1` ("Res(f1, f2) = -1").
   * Second check: GAP gives abelian invariants [0] for the kernels of Ḡ_{W₁} → ℤ/n, 2 ≤ n ≤ 12
     (`experiments/round56_en_alexcyc.g`). For G_{W₁} alone the same kernels have torsion (109 for n = 3, 71 for
     n = 5, 29 for n = 7, …): Δ_{W₁} has degree 28, so G_{W₁} has large metabelian quotients.
   * Consequence: every solvable quotient of Ḡ_{W₁} is cyclic, and every finite quotient is an extension of a
     perfect group by a cyclic group. So the search for a quotient with non-central x³⁰ must go through perfect
     groups, as done in items 1–8. Metabelian quotients would not help anyway (Lemma 3, §3).

**Conclusion.**

* In every finite quotient of Ḡ_{W₁} whose structure was examined here, x³⁰ is central. These are the GQuotients
  images, the μ_N-extensions and the level-4 groups of items 5–8, and trivially all solvable quotients, which are
  cyclic (item 9). By the mechanism none of them can separate R₂₂⁻¹ (proved for those quotients). The complete level-3 quotients of item 4 do not separate it either (computed).
* **Conjectured:** x³⁰ is central in Ḡ_{W₁}, or at least in its profinite completion. In the first case R₂₂⁻¹ ~ s^{±1}
  in Ḡ_{W₁}. This would be harmless: the pair is R ∈ D, and Ḡ_{W₁} is a quotient of G_{W₁}, so nothing about G_{W₁}
  follows.
* Consistent with this: the SL(2, ℂ)-characters of Round 55 have x⁶ = −I. In G_{W₁} alone, x³⁰ is not central. Round
  54's SL(3, 5) representation has x of projective order 31, so x³⁰ is not scalar there; this is the same argument
  Round 55 used for x⁶ and x¹¹.
* The question cannot be settled by any quotient in which x³⁰ is central. A separation needs a quotient with
  non-central x³⁰. Items 7 and 8 tested the first natural candidates (level 3 over E: monomial constituents for
  q ≡ 1 mod 5, the full F₂ affine permutation module). They carry no new H¹.

## 2. Question 2: Cl(10, 6)

Candidate lists:

* Round 52's class signatures for Cl(10, 6) give 108,896 classes and 4,222,281 candidates, computed with
  `round52_en_famcand.py` as in Round 55. famcand also reports 115,915 "met" torus partners; these are controls, not
  candidates.
* The new classes (not class words of Cl(10, 4)) are 78,180 classes with 3,014,511 pairs. They are split into five
  segments of about 640,000 pairs: `fam/n10c6seg00` … `04`, with 15,589 / 16,908 / 18,007 / 16,734 / 10,942 classes.

Pipeline:

* `experiments/round56_en_pipe.sh` runs Round 55's five stages: PSL(2, p ≤ 37), then S₅–S₇, then PSL(2, 41 … 73),
  then S₈, then PSL(2, 79 … 139). Hidden reflections are computed after stage 0 and at the end.
* Level 1 and level 3 on the final survivors: `experiments/round56_en_l3drive.sh`.
* Deviation from the plan: level 3 was applied to the final survivors only. The level-1 stages left no decisive pair,
  so running level 3 right after PSL(2, p ≤ 37) on ≈ 19,000 pairs per segment was unnecessary.

### 2.1 SL(2)-poor slice first (computed)

The slice: the 24 new classes whose word is among Round 55's 56 words with no absolutely irreducible SL(2, F_p)-point
for 7 ≤ p ≤ 61. That is 900 pairs, 838 of them decisive. The hard words were searched first, as asked.

| stage | separated | open (decisive / R ∈ D) |
|---|---|---|
| PSL(2, p ≤ 37) | 0 | 900 (838 / 62) |
| S₅–S₇ | 480 | 420 (384 / 36) |
| PSL(2, 41 … 73) | 213 | 207 (191 / 16) |
| S₈ | 185 | 22 (19 / 3) |
| PSL(2, 79 … 139) | 22 | **0** |

* Decisive pairs were separated by S₅ 64, S₆ 31, S₇ 359, S₈ 172, p = 67: 150, 71: 20, 73: 23, 79: 4, 83: 13, 89: 1,
  107: 1.
* Checks: `round53_en_pslcheck.py certificates/round56_en_pslsep_n10c6blind.txt.gz` gives 235 verified / 0 failed;
  `round52_en_permcheck.py …permsep_n10c6blind…` gives 665 / 0. 235 + 665 = 900.
* None of the SL(2)-poor relators yields a decisive candidate surviving PSL(2, p ≤ 139) and S₈.

### 2.2 Segment 0 (computed)

640,008 pairs; PSL(2, p ≤ 37) ran 16 min, the whole segment 42 min.

| stage | separated | open (decisive / R ∈ D) |
|---|---|---|
| PSL(2, p ≤ 37) | 621,225 | 18,783 (16,714 / 2,069) |
| S₅–S₇ | 9,646 | 9,137 (7,722 / 1,415) |
| PSL(2, 41 … 73) | 8,971 | 166 (112 / 54) |
| S₈ | 97 | 69 (38 / 31) |
| PSL(2, 79 … 139) | 66 | **3 (0 / 3)** |

* Decisive pairs were separated by S₅ 2,371, S₆ 1,806, S₇ 4,815, S₈ 74, p = 41: 2,831, 43: 1,831, 47: 952, 53: 621,
  59: 600, 61: 478, 67: 176, 71: 84, 73: 37, 79: 8, 83: 17, 89: 1, 103: 12.
* Checks: pslcheck 630,262 / 0 and permcheck 9,743 / 0. These plus the 3 level-3 pairs make 640,008.

The 3 R ∈ D survivors (`certificates/round56_en_twfox_n10c6seg00.txt`; `round56_en_twcheck.py`: "certificates in file
21 all valid"):

* (x⁹yX⁸y³xy⁴xy³xyXY³XY⁴XY³, XYXYYXYXYxyyxyxyyxY). This W has no epimorphism onto any group of the target list. Its
  only non-cyclic image of index ≤ 8 is AGL(1, 5) = C₅:C₄ (order 20). A level-3 quotient over it with the 4-dim
  F₁₃-module (h = 1) separates: one sign has an empty transporter, the other 4 elements are resolved. This is the
  smallest base of the round. It is non-modular (13 ∤ 20).
* (x⁹yX⁸y⁴xy³xyXYxy³xYXY³XY⁴, XXXYxxY): level 3 over S₇ (two actions), PSL(2, 17) and others (17 certificates).
* (x¹⁰yX⁹y²xYXY³XY²xy⁴xy³xyXY², XXXYxxY): level 1, empty transporter in PSL(3, 3) (two epis) and in M₁₁.

**Segment 0 of the new Cl(10, 6) classes is therefore completely separated.**

### 2.3 Segment 1

640,013 pairs (16,908 classes); 36 min (PSL(2, p ≤ 37) 17.5 min).

| stage | separated | open (decisive / R ∈ D) |
|---|---|---|
| PSL(2, p ≤ 37) | 620,951 | 19,062 (16,912 / 2,150) |
| S₅–S₇ | 10,427 | 8,635 (7,222 / 1,413) |
| PSL(2, 41 … 73) | 8,469 | 166 (131 / 35) |
| S₈ | 123 | 43 (23 / 20) |
| PSL(2, 79 … 139) | 42 | **1 (0 / 1)** |

* Decisive pairs were separated by S₅ 2,476, S₆ 2,396, S₇ 4,818, S₈ 108, p = 41: 2,839, 43: 1,530, 47: 998, 53: 631,
  59: 475, 61: 207, 67: 233, 71: 126, 73: 52, 79: 11, 83: 7, 89: 3, 97: 2.
* Checks: pslcheck 629,462 / 0 and permcheck 10,550 / 0. These plus the 1 level-3 pair make 640,013.
* The R ∈ D survivor is (x¹⁰yxy³xy³xyXY²XY³XY³XYX¹⁰y, XYXYYXYXYxyyxyxyyxY). It is separated at level 3 over S₇,
  PSL(2, 11) (two epis) and PSL(2, 19) (three epis), and at level 1 (empty transporter) in PSU(3, 3)
  (`certificates/round56_en_twfox_n10c6seg01.txt`, "certificates in file 7 all valid").

**Segment 1 is therefore completely separated as well.**

### 2.4 Segment 2

640,002 pairs (18,007 classes); 23 min (PSL(2, p ≤ 37) 12 min).

| stage | separated | open (decisive / R ∈ D) |
|---|---|---|
| PSL(2, p ≤ 37) | 621,822 | 18,180 (16,084 / 2,096) |
| S₅–S₇ | 10,110 | 8,070 (6,637 / 1,433) |
| PSL(2, 41 … 73) | 7,967 | 103 (74 / 29) |
| S₈ | 55 | 48 (29 / 19) |
| PSL(2, 79 … 139) | 46 | **2 (0 / 2)** |

* Decisive pairs were separated by S₅ 2,521, S₆ 2,433, S₇ 4,493, S₈ 45, p = 41: 2,856, 43: 1,145, 47: 871, 53: 546,
  59: 428, 61: 350, 67: 137, 71: 156, 73: 74, 79: 11, 83: 2, 89: 3, 97: 13.
* Checks: pslcheck 629,835 / 0 and permcheck 10,165 / 0. These plus the 2 level-3 pairs make 640,002.
* The 2 R ∈ D survivors (both with t = XYXYYXYXYxyyxyxyyxY; `certificates/round56_en_twfox_n10c6seg02.txt`,
  "certificates in file 9 all valid"):
  * W = x¹⁰yX¹⁰y³xy³xyXY²XyxYXY³XY³: level 3 over PSL(2, 13) and M₁₁, level 1 (empty transporter) in a second M₁₁
    image;
  * W = x⁹yX⁹yxyxY²XY³XY²Xyxy³xy²XYXY: level 3 over PSL(2, 11), PSL(2, 13) and PSL(2, 17), level 1 in three M₁₁
    images.
* The control t = s stays open in every base of both runs.

**Segment 2 is therefore completely separated.**

### 2.5 Segment 4

454,474 pairs (10,942 classes); 15 min (PSL(2, p ≤ 37) 6.7 min). Segment 4 was run before segment 3 because it is
the smallest.

| stage | separated | open (decisive / R ∈ D) |
|---|---|---|
| PSL(2, p ≤ 37) | 440,572 | 13,902 (12,468 / 1,434) |
| S₅–S₇ | 7,876 | 6,026 (5,076 / 950) |
| PSL(2, 41 … 73) | 5,924 | 102 (77 / 25) |
| S₈ | 67 | 35 (17 / 18) |
| PSL(2, 79 … 139) | 28 | **7 (0 / 7)** |

* Decisive pairs were separated by S₅ 2,043, S₆ 1,375, S₇ 3,974, S₈ 60, p = 41: 2,685, 43: 809, 47: 623, 53: 333,
  59: 247, 61: 97, 67: 135, 71: 45, 73: 25, 79: 14, 89: 1, 97: 1, 103: 1.
* Checks: pslcheck 446,524 / 0 and permcheck 7,943 / 0. These plus the 7 level-3 pairs make 454,474.
* The 7 R ∈ D survivors (`certificates/round56_en_twfox_n10c6seg04.txt`, "certificates in file 42 all valid"; the
  control t = s stays open in every base). Here s is the class's own node partner, not always W_E:

| tag | W | s | t | level 3 over | level 1 in |
|---|---|---|---|---|---|
| s04_001 | x⁹yxyXy³Xy²xYXy²XY²xY³xYXYX⁹Y | xyXy³XyxY³xY³ | XYxYxY²xYxYXy²XyXy² | S₈, PSL(2, 13), PSL(2, 25) | PSL(3, 3) |
| s04_002 | x¹¹yX¹¹yxy³xy²XY²XyxY²XY³XY | W_E | XYXY²XYXYxy²xyxy²xY | PSL(2, 17), PSL(2, 23) (2) | M₁₁ |
| s04_003 | x¹⁰yX¹⁰yxY²XY³XYxYX²yxy³xy²XY | W_E | XYXY²XYXYxy²xyxy²xY | PSL(2, 17) (2), PSU(3, 3) | M₁₁ (3) |
| s04_004 | x¹⁰yX⁹y⁵XY³XYxy³xy³xY⁵ | W_E | X³Yx²Y | A₇, S₇ (2), PSL(2, 11), PSL(2, 13), PSL(3, 3) | PSL(3, 3) |
| s04_005 | x¹⁰yxy²Xy³XyxYxYXYxY³xY²XYX⁹Y | xyXy³XyxY³xY³ | X³yx²y | S₇ (2), PSL(2, 17), PSL(2, 23) | – |
| s04_006 | x¹⁰yX⁹Y⁵xy³xy³xYXY³Xy⁵ | W_E | X³Yx²Y | A₇, A₈, S₈, PSL(2, 13) (4), PSL(2, 25) (2), PSL(3, 3) (2), PSU(3, 3), M₁₁ | – |
| s04_007 | x⁷yX⁷yxy²xyxy²xY²XYxy³xy²XY²XYXY²XY | xyxyXY²XYXY²Xyxyxy² | X³Yx²Y | PSL(2, 13), PSL(2, 19) | PSU(3, 3), M₁₁ |

**Segment 4 is therefore completely separated.**

### 2.6 Lean: nine of the 13 R ∈ D survivors

`lean/ACResearch/Round56/EnSepCl106.lean` (imports only Mathlib; same criterion `not_conj_of_perm` as §1.3) proves
`not_conj_s00_003`, `not_conj_s01_001`, `not_conj_s02_001`, `not_conj_s02_002` and `not_conj_s04_00k` for
k ∈ {1, 2, 3, 4, 7} (tags as in `results/round56_en_summary.txt` §D3; each theorem states its own W, s, t).

* Each proof is one permutation pair checked by `decide` with nfix(t^k) ≠ nfix(s^k), k ∈ {1, 2}: M₁₁ of degree 11 (s00_003,
  s02_001, s02_002, s04_002, s04_003, s04_007), PSL(3, 3) of degree 13 (s04_001, s04_004), and GAP's permutation group
  PSU(3, 3) of degree 91 (s01_001).
* Command: `export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round56/EnSepCl106.lean`.
  16–29 s, no errors. All nine theorems and `not_conj_of_perm` depend on [propext, Classical.choice, Quot.sound]
  (`results/round56_en_lean_axioms.txt`).
* Generator: `round56_en_lev1lean.py` on the `.epi` files of `round56_en_l3drive.sh`. s00_001, s00_002, s04_005 and
  s04_006 have no fixed-point separation in any image found; they are separated at level 3 only.

### 2.7 Not done

Segment 3 (640,014 pairs, 16,734 classes) was not run, except for its 324 pairs (6 classes) that belong to the
SL(2)-poor slice of §2.1. Its candidate file can be regenerated: see §4. The queue is resumable per segment. So
2,374,821 of the 3,014,511 new Cl(10, 6) pairs (79 %) are decided.

## 3. Question 3: uniform statements (open)

**No fixed small base or level separates all decisive pairs.** The separating stage of a decisive pair (after
PSL(2, p ≤ 37)) ranges over S₅, S₆, S₇, S₈ and PSL(2, p) for every prime 41 ≤ p ≤ 107 (§2.1, §2.2). The R ∈ D pairs of
this round needed bases ranging from AGL(1, 5) (level 3, F₁₃) to S₈ and M₁₁.

**A structural remark (proved, from Lemma 2).** For a pair to be separated at level 3 over M, it needs a G-specific
class: some ρ with H¹(G; ρ) ≠ H¹(M; ρ). For Ḡ_{W₁}, such classes are rare among the computed bases (§1.4). There the
mechanism "x^N central ⇒ R_{k+N} = R_k" decides which R_k can be separated.

**Lemma 3 (proved): metabelian quotients separate nothing.** Let ⟨x, y | W, s⟩ present the trivial group, G = G_W,
φ: G → ℤ = ⟨τ⟩ the abelianization, and t any word with φ(t) = ±1 (true whenever ⟨x, y | W, t⟩ is trivial). Then t is
conjugate in G/G'' to the s' ∈ {s, s⁻¹} with φ(s') = φ(t). Hence the same holds in every metabelian quotient of G, in
particular in every G/K'K^ℓ over an abelian base M.

* H₁(G) = ℤ and φ(s) = ±1, because the exponent-sum matrix of (W, s) is unimodular.
* A = G'/G'' satisfies A/(τ − 1)A = G'/[G, G'] = γ₂/γ₃ = 0: the commutator pairing H₁ ⊗ H₁ → γ₂/γ₃ is onto and
  alternating, and ∧²ℤ = 0.
* Fix u with φ(u) = 1 and write g = a·u^ε (a ∈ A, ε = ±1). Conjugation by b ∈ A gives (a + (1 − τ^ε)b)·u^ε, and
  (1 − τ^ε)A = A. So every g with φ(g) = ε is conjugate to u^ε in G/G''.
* If M is abelian, K = ker(G → M) ⊇ G', so K' ⊇ G'' and G/K'K^ℓ is a quotient of G/G''. ∎

So a separating base must be non-abelian. This is why the low-index scans skip cyclic images. For Ḡ_{W₁} even
G' = G'' holds (§1.4 item 9).

Statements of the form "R ∉ D ⇒ separated by level ≤ 3 over a base of order ≤ B" were not proved. The data gives no
counterexample: every decisive pair examined so far has been separated, and in this round always at level 1. It also
gives no candidate for B.

## 4. Files and reproduction

New files of this track. Nothing else in the repository was changed. Scratch: `/tmp/claude-0/s/481689775154/scratchpad/en56`.

* `research/round-56-en.md` (this report); `results/round56_en_summary.txt` (raw outputs); `results/round56_en_lean_axioms.txt`;
  `results/round56_en_w1b_bases.txt` (the Ḡ_{W₁} bases and modules of §1.4).
* `lean/ACResearch/Round56/EnSep.lean` (§1.3) and `lean/ACResearch/Round56/EnSepCl106.lean` (§2.6).
* `experiments/round56_en_epimods.g` (GQuotients + modules), `round56_en_limods.g` (low-index bases + modules),
  `round56_en_twfox.py` (twisted test + certificates; `--lev4`), `round56_en_twcheck.py` (independent checker),
  `round56_en_lev1lean.py` (Lean generator), `round56_en_symtest.py` (Sym^k over SL(2, p)), `round56_en_sl2lift.g`
  (SL(2, p)-lifts), `round56_en_pipe.sh` (five stages), `round56_en_l3drive.sh` (level 1/3 on final survivors), `round56_en_w1bext.py`
  (μ_N extensions of the Ḡ_{W₁} bases: inflation, x-powers, char-5 iteration, monomial level-4 modules),
  `round56_en_w1baff2.py` (level 4 over F₂, affine permutation module of E), `round56_en_alex.py` (Alexander module,
  §1.4 item 9) and `round56_en_alexcyc.g` (its GAP check).
* `certificates/round56_en_twfox_open13.txt` (69 certificates, c01–c13), `certificates/round56_en_twfox_n10c6seg00.txt` (21),
  `certificates/round56_en_twfox_n10c6seg01.txt` (7),
  `certificates/round56_en_{pslsep,permsep,candrefl}_n10c6blind.txt.gz`, `…_n10c6seg00.txt.gz`, `…_n10c6seg01.txt.gz`, `…_n10c6seg02.txt.gz`, `…_n10c6seg04.txt.gz`; `certificates/round56_en_twfox_n10c6seg02.txt` (9) and `certificates/round56_en_twfox_n10c6seg04.txt` (42).

Reproduction:

* §1.2: per case, GAP `EpiMods(…)` with the target list of `round56_en_l3drive.sh` (ℓ ∈ {2, 3, 5, 7}, DMAX 25, TMAX 5,
  PMAX 150), and low-index bases of index ≤ 8 as in Round 55 (`LiMods(…, 8, …)` of `round56_en_limods.g` computes this
  kind of base). Then `python3 experiments/round56_en_twfox.py W s t,s EPIFILE CERT --maxbase 60000` and
  `python3 experiments/round56_en_twcheck.py CERT`.
* §1.4:
  * `round55_en_fox3np.py W1,νW1 s R22inv,XXXYxxY,s BASEFILE 2,3,5,7,11,13 1200` (BASEFILE = one EPI line);
  * `round56_en_symtest.py W1,νW1 s … SL2FILE`;
  * `python3 experiments/round56_en_w1bext.py infl|xcentral|iter|mono …` on the EPI files collected in
    `results/round56_en_w1b_bases.txt` (one file per `##` section).
* §2:
  * `round52_en_famcand.py` on Round 52's Cl(10, 6) signature list
    (`en52/capr/rerun/c6_n10/runs/sig_en10_undd6.txt`). Keep the classes that are not class words of Cl(10, 4)
    (`en48/rerun/r28_n10_undd4_b066da8d/runs/sig_en10_undd4.txt`), and split them in input order into segments of
    about 640,000 pairs.
  * Then `experiments/round56_en_pipe.sh TAG CANDFILE SIG`, the tally `python3 experiments/round54_en_tally.py fam TAG`,
    the checks `round53_en_pslcheck.py` / `round52_en_permcheck.py` on the gz certificates, and
    `experiments/round56_en_l3drive.sh fam/TAG.final.in PREFIX`.

## 5. Leads for Round 57

1. **Is x³⁰ central in Ḡ_{W₁}?** A proof would show R₂₂⁻¹ ~ s^{±1}, decide the last case and explain all the blind
   quotients. A counterexample would most likely come from modules of E = 5⁵:PSL(2, 11), the μ(m11) extension (§1.4
   items 7–8), followed by the twisted test with R₂₂⁻¹. Item 8 did this for the F₂ affine permutation module (h = 1,
   nothing new). The next steps:
   * the same over F₃, and over F₂ for permutation modules on other cosets of E;
   * modules of E₁₁ ×_M E₁₂ (order 660·5¹⁰), the base in which R₃⁻¹ is separated.
2. **Finish Cl(10, 6)**: segment 3 (640,014 pairs, ≈ 25 min with this pipeline). Then run level 1/3
   (`round56_en_l3drive.sh`, plus `LiMods` index ≤ 8 when GQuotients finds nothing) and `round56_en_lev1lean.py` on its
   R ∈ D survivors.
3. **Formalise the twisted Fox test.** Lemma 1 needs only the product rule and the fundamental formula. A Lean version
   would turn the c02/c04/c11 certificates (and the level-3 parts of the others) into theorems. The Round 55 note on
   §1.6 applies.
