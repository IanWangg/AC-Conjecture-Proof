# Round 41, track `kfree`: the last collapse questions and K-free separation proofs

No disproof is claimed. Nothing here is an elimination. One new **collapse** is proved: Q76 at `K = 2`, a
conjugacy, certified in Lean. The other results are separations, proofs that SL(2) is blind, and one negative result:
finitely many finite quotients can never settle Q8 or Q9.

Notation as in Rounds 39–40. The groups are `G_K = ⟨x, y | W_K⟩`, with tokens `z = x^K`, `Z = x^-K`, `t = y`, `T = y⁻¹`
(capitals are inverses). `QC W a b` means that `a` is conjugate to `b` or to `b⁻¹` modulo `W`
(`ACResearch.Round39.CollapseIds.QC`). The question data is `Q.json`, produced by
`python3 experiments/round40_kfree_questions.py --json Q.json`. "Qn" is entry `n` of that list, counted from 0.

## Summary

| # | Result | Label |
|---|---|---|
| 1 | **Q76 (shape 7, `C3/C4`) at `K = 2` is a conjugacy**: `u ~ v⁻¹` in `G_2`. One relator application suffices: `u = x⁻² W x² · g v⁻¹ g⁻¹` with `g = x⁻² y x²`. This is a collapse at `K = 2` only. Q76's case has `K = 5`, and Round 40 proved separation for every `K ≥ 3`. The uniform statement for Q76 is therefore "separated for every `K ≥ 3`, conjugate at `K = 2`". | **Lean** `KFreeQ76.Q76_K2_conj`, `Q76_K2_explicit`. Also computed: `certificates/round41_kfree_q76K2_conj.txt`, checked by `experiments/round41_kfree_conjcheck.py` (`ALL OK`). |
| 2 | **Shape 7 is decided for every `K ≥ 2`, for all 37 shape-7 questions** (Q63–Q99). Each one is separated for every `K ≥ 2`, except Q76 at `K = 2`. This covers **Q85, which is SL(2)-blind**. The method is a Bass–Serre normal-form argument (§2): `G_K` is an amalgam over `⟨y²⟩` of an HNN extension of the torus-knot group `T(2, 2K−1)`. | proved (paper, §2). Computed: `experiments/round41_kfree_s7bs.py` gives a symbolic verdict for all `K` plus exact checks of every exceptional `K`. An independent check by a faithful Hecke-group representation (`experiments/round41_kfree_s7hecke.py`, `K ≤ 60`) agrees. |
| 3 | **Why SL(2) is blind on Q85, exactly.** `z₀ = x^(2K−1)` is central in the vertex group `H`. When `ρ(z₀)` is a central involution, `ρ(u) ~ ρ(v)⁻¹` in any group. In SL(2) this always holds when `ρ(x)` is diagonal with distinct eigenvalues and `ρ(b)₀₁ ≠ 0`, by Schur. The remaining SL(2) representations are handled on paper (§3). | **Lean** `KFreeQ85.Q85_conj_of_central` (any group), `z0_comm_b`, `Q85_trace_eq` (SL(2, ℂ), every `K`). Paper for the degenerate cases. Computed: Singular decomposition of the K-free variety (§3.3). |
| 3b | **SL(2)-blindness of Q8, Q9, Q107 is exact, for every `K`.** Two ideals, both saturated: the K-free variety (`ρ(x)` diagonal, `x^K` an independent diagonal matrix) and the parabolic family (`ρ(x)` parabolic, `k = K` a free parameter). In both, `tr u − tr v` lies in the ideal. The scalar and reducible representations are handled by the abelianisation (§4.3). So `tr ρ(u) = tr ρ(v)` for every `ρ : G_K → SL(2, ℂ)` and every `K`. The mechanism is not identified: it is not the hyperelliptic involution or word reversal (§4.3). | computed: exact Gröbner ideal membership over ℚ (`experiments/round41_kfree_blindpow.py`, `results/round41_kfree_blindpow.txt`). Controls: the SL(2)-separated Q54, Q0, Q1, Q113 give non-membership, as they must. Independent check: Round 40's numerical K-free scan (`experiments/round40_kfree_complexblind.py`), rerun (§4.3). The degenerate cases are proved on paper. |
| 4 | **Periodic blindness of Q8 and Q9.** Take any group and any `ρ` with `ρ(W_K) = 1`. If `ρ(x)^K = ρ(x)` then `ρ(u_Q8) ~ ρ(v_Q8)⁻¹`. If `ρ(x)^K = 1` then `ρ(u_Q9) ~ ρ(v_Q9)⁻¹`. The reason: `G_1` (Q8) and `G_0` (Q9) are `BS(1,2)`, and there `u ~ v⁻¹` with conjugator `y⁻¹¹`. **Corollary: no finite family of finite quotients separates Q8 (or Q9) for every `K ≥ 2`.** Such a family is blind at `K = L+1` (Q8) or `K = 2L` (Q9), where `L` is the lcm of the orders of `x` in the family. This explains Round 40's residue gaps: `K ≡ 1 (mod 120)` is uncovered for Q8 and `K ≡ 0 (mod 120)` for Q9. | **Lean** `KFreePeriodic.Q8_periodic`, `Q9_periodic`, `Q8_K1_conj`, `Q9_K0_conj`, `Q8_blind_at_lcm`, `Q9_blind_at_lcm`. Computed independently in a faithful affine representation of `BS(1,2)` (`experiments/round41_kfree_periodic.py`, `ALL OK`). The corollary is proved on paper (two lines, §4.1). |
| 5 | Q107 has no such obstruction at `K ≡ 0, 1`. `G_0` and `G_1` are `BS(1,2) *_{⟨w⟩} ⟨y⟩`, and `u ≁ v⁻¹` in both. **Q107 at `K = 2` is not a collapse.** An epimorphism `G_2 → PSU(3,3)` (`x` of order 7) gives cycle types `7^13` for `u` and `3^30` for `v`. This separates Q107 for every `K ≡ 2 (mod 7)`. Further new classes come from `PSp(4,3)`, `M11` and `Sz(8)`: `(3, 7 mod 9)`, `(5 mod 8)`, `(3 mod 13)`. Uncovered residues drop from 23.8% (Round 40) to 12.0% (3,924 of 32,760), see §4.5. | proved (paper, §4.2). Consistent with Round 40's `PERM` classes `(0,5)`, `(1,5)`. Quotients: computed (GAP `experiments/round41_kfree_q107quot.g`; independent Python check `experiments/round41_kfree_q107check.py`, `ALL LINES OK`). |
| 6 | SL(3) is not blind on Q8, Q9, Q85 or Q107. For Q85, Schur gives `tr ρ(u) = ζ⁻² tr ρ(v)⁻¹` with `ζ³ = 1`. | heuristic (numerical SL(3) points, §3.4 and §4.4). For Q85, proved on paper. |
| 7 | Question 3 (433 NEWTEMP and 1,059 NOSHAPE cases): classification in §5. | computed (§5) |
| 8 | Not done: the Lean ports of Theorem U, Theorem S2 and the arcs. The Bass–Serre theorem of §2 is not in Lean. | — |

**Status of the 120 Question-1 questions after this round:**

* 116 are separated for every `K ≥ 2`: Round 40's 115, plus Q85 (§2).
* Q76 is separated for every `K ≥ 3` and conjugate at `K = 2`.
* Q8, Q9 and Q107 remain open uniformly in `K`. Each is separated at its own case `K` by a `PERM` line. Q8 and Q9 now
  provably need an infinite family of quotients, or a non-quotient argument (§4.1). For Q107 the finite-quotient
  residue coverage grew this round (§4.5), and `K = 2` is now separated.

## 1. Q76 at `K = 2`: a conjugacy (Lean)

Q76 is shape 7, `W = zTTXttZxTTXtt`, with `u = TTXttXXXTz` (`C3`) and `v = TTXtttzzXX` (`C4`). Its case has `K = 5`.
At `K = 2`, the following holds in `F(x, y)`:

```
u = x⁻² · W · x² · (g v⁻¹ g⁻¹),   g = x⁻² y x²        (W, u, v the K = 2 expansions)
```

So `u ~ v⁻¹` in `G_2`.

Structurally (§2), `u ~ g_u y⁻¹` with `g_u = c^K b⁻¹ c⁻³`, and `v⁻¹ ~ h y⁻¹` with `h = b c^(2−2K)`. Here `c = x` and
`b = y⁻² x y²`. At `K = 2` the vertex relation `c² = b c b` gives `c² b⁻¹ c⁻³ · c² b⁻¹ = c² (b c b)⁻¹ = 1`, so
`g_u = b c⁻² = h`. For every other `K`, the criterion of §2 separates them.

* Lean: `lean/ACResearch/Round41/KFreeQ76.lean`.
  * `Q76_K2_explicit` is the `F₂` identity `g u g⁻¹ v = h W h⁻¹`, with axioms `[propext, Quot.sound]`.
  * `Q76_K2_conj : QC (toF2 2 s7_W) (toF2 2 q76_u) (toF2 2 q76_v)`, with axioms
    `[propext, Classical.choice, Quot.sound]`.
  * The compile log is `results/round41_kfree_q76lean_compile.txt`.
* Certificate: `certificates/round41_kfree_q76K2_conj.txt`, in the format `CONJ id K W u v g h e`. It is checked by
  `python3 experiments/round41_kfree_conjcheck.py certificates/round41_kfree_q76K2_conj.txt Q.json`, which does free
  reduction and also checks that `W`, `u`, `v` are the `K = 2` expansions of Q76's token words. The output is `ALL OK`.
* Sanity checks: the same identity fails at `K = 3, …, 8`. Round 40 found no quotient of index ≤ 14 separating Q76 at
  `K = 2`, which is consistent with this.

This is **not an elimination**. `K = 2` is not the `K` of Q76's case, where the classes are separated (Round 40,
`PERM`). It changes the uniform statement for Q76 to "separated for every `K ≥ 3`, conjugate at `K = 2`".

## 2. Shape 7 for every `K`: a Bass–Serre theorem (proved; computed checks)

**Structure.** Let `W = x^K y⁻² x⁻¹ y² x^−K x y⁻² x⁻¹ y²`, and put `c = x`, `w = y²`, `b = w⁻¹ x w`. Then
`W = x^K b⁻¹ x^(1−K) b⁻¹`, which is a word in `x` and `w`. Hence:

1. `G_K = G' *_{⟨w⟩ = ⟨y²⟩} ⟨y⟩`, where `G' = ⟨x, w | x^K (w⁻¹xw)⁻¹ x^(1−K) (w⁻¹xw)⁻¹⟩`. Here `w` has infinite order
   in `G'`, because `H₁(G') = ℤ` is generated by `w`.
2. `G' = HNN(H, w : c ↦ b)`, where `H = ⟨c, b | c^K = b c^(K−1) b⟩`.
3. `H ≅ ⟨s, c | s² = c^(2K−1)⟩` via `s = b c^(K−1)` (so `b = s c^(1−K)`). This is the torus-knot group `T(2, 2K−1)`.
   Its centre is `⟨z₀⟩`, with `z₀ = s² = c^(2K−1)`. The map `H → (ℤ/2 * ℤ/(2K−1)) × ℤ` given by `s ↦ (σ, 2K−1)` and
   `c ↦ (γ, 2)` is injective: its kernel lies in `Z(H) ∩ [H, H] = 1`.
4. In `H` we have `⟨b⟩ ∩ ⟨c⟩ = 1`, and `b`, `c` have infinite order. In the free product, `b ↦ σγ^(1−K)` is cyclically
   reduced of length 2 for `K ≥ 2`.

**Reduction of a question.** Every root of a shape-7 question has exactly one odd `y`-syllable. So every root is
cyclically `P · y^o`, with `P` a word in `x` and `y²` and `o` odd. Write `y^o = w^m y^ε` with `ε = ±1`. Then Britton
pinches (`w⁻¹ c^j w → b^j`, `w b^j w⁻¹ → c^j`) reduce `P w^m` to an element `g` of `H`. This happens for all 37
questions; the script would stop otherwise.

**Conjugacy criterion** (Magnus–Karrass–Solitar Thm 4.6 for the amalgam, then Britton's lemma in `G'`). Let
`g, h ∈ H`. Then `g y^ε ~ h y^ε'` in `G_K` if and only if `ε = ε'` and one of the following holds:

* `h = g` in `H`;
* `g = b^j` and `h = c^j` for some `j`;
* `g = c^j` and `h = b^j` for some `j`.

Why:

* The `y`-exponent sum is invariant, because `G_K^ab = ℤ` is generated by `y`.
* A cyclically reduced element of length 2 can only be conjugated by cyclic permutation and then by `w^j`, which is
  central in `⟨y⟩`. So `h = w^j g w^-j` in `G'`.
* By Britton's lemma, and because `⟨b⟩ ∩ ⟨c⟩ = 1`, this allows only `j = 0`, or `j = ±1` together with
  `g ∈ ⟨b⟩` or `g ∈ ⟨c⟩`.

To decide `u ~ v^±1`, test `u` against `v` and against `v⁻¹`.

**Uniformity in `K`.** All comparisons are made in `(ℤ/2 * ℤ/(2K−1)) × ℤ`.

* A `γ`-exponent `α + βK` vanishes mod `2K−1` if and only if `(2K−1) | (2α + β)`, since `2K ≡ 1`. So each zero test
  either holds for every `K` (when `2α + β = 0`) or for finitely many `K`.
* The abelianisation comparisons are linear in `K`.
* `experiments/round41_kfree_s7bs.py` therefore computes a **generic verdict** with symbolic exponents. It also records
  the finite **exceptional set** (all exceptional sets lie in `{2, …, 6}`) and decides those `K` numerically by the
  same normal forms. It runs to `K ≤ 200`, which covers every exceptional `K`.

Result (`results/round41_kfree_s7bs.txt`): `{'ALLK': 36, 'ALLK_EXCEPT [2]': 1}`. All 37 shape-7 questions are
separated for every `K ≥ 2`, except Q76 at `K = 2`.

* Q85 (`C2/C5`): `g_u = c^(1−2K) b⁻¹ c⁻¹` with `ε = −1`, and `g_v = c^(2−2K) b` with `ε = +1`. The test is `u ~ v⁻¹`.
  The generic verdict is SEP and the exceptional set is empty, so **Q85 is separated for every `K ≥ 2`**.
* This also re-proves, by a single method, Round 40's 27 exact and 9 exact-plus-`PERM` shape-7 results.

**Independent check:** `experiments/round41_kfree_s7hecke.py`, output in `results/round41_kfree_s7hecke.txt`.

* It has its own parser for runs and pinches.
* At each fixed `K ≤ 60` it maps `H` into a faithful Hecke-group representation. In `PSL(2, ℝ)`,
  `S = (0 −1; 1 0)` and `U = (0 −1; 1 λ)` with `λ = 2cos(π/(2K−1))` generate `ℤ/2 * ℤ/(2K−1)`, and
  `b = S U^(1−K)`. Abelianisation is added on top.
* It applies the same criterion. The only non-separated pair is Q76 at `K = 2`.
* Its self-tests confirm the conjugacies the theory predicts: `b y ~ c y` by `y²`, and the centrality of `z₀` in `H`.

Lean: not formalised. It would need HNN and amalgam normal forms plus Collins' lemma in Mathlib (lead 2).

## 3. Q85: why SL(2) is blind (Lean + paper), and why SL(3) is not

### 3.1 The mechanism

In `F₂` the roots satisfy, exactly:

```
u = b⁻¹ c⁻¹ y⁻¹ z₀⁻¹,   v = b y z₀⁻¹ c,   z₀ = x^(2K−1),   b = y⁻² x y²
```

* If `ρ(z₀)` is central with `ρ(z₀)² = 1`, then `(ρ(b)ρ(z₀)) ρ(u) (ρ(b)ρ(z₀))⁻¹ = ρ(v)⁻¹` in any group. This is
  `Q85_conj_core` and `Q85_conj_of_central`.
* `z₀` commutes with `b` in `G_K` (`z0_comm_b`). This is the centre of `T(2, 2K−1)`.
* In SL(2), Schur forces `ρ(z₀) = ±I` whenever `ρ|_H` is irreducible. So the involution condition holds.

### 3.2 Lean (`lean/ACResearch/Round41/KFreeQ85.lean`; compile log `results/round41_kfree_q85lean_compile.txt`)

* `Q85_conj_of_central (K) (ρ : F2 →* G)`: any group, central involution `ρ(z₀)` ⟹ `∃ k, k ρ(u) k⁻¹ = ρ(v)⁻¹`.
  Axioms `[propext, Quot.sound]`.
* `z0_comm_b (K) (ρ) (hW : ρ(W) = 1)`: `ρ(z₀)` commutes with `ρ(b)`. Axioms `[propext, Quot.sound]`.
* `scalar_of_comm`: Schur by hand on the matrix entries.
* `Q85_trace_eq (K) (ρ : F2 →* SL(2, ℂ))`: assume `ρ(W) = 1`, `ρ(x)` diagonal with distinct eigenvalues and
  `ρ(b)₀₁ ≠ 0`. Then `tr ρ(u) = tr ρ(v)`. Axioms `[propext, Classical.choice, Quot.sound]`.

### 3.3 The remaining SL(2) representations (proved, paper) and the exact K-free variety (computed)

Trace is a conjugation invariant, so diagonalise `ρ(x)` when possible.

* `ρ(b)₁₀ ≠ 0` (and `ρ(b)₀₁ = 0`): swap the basis, and `Q85_trace_eq` applies.
* `ρ(b)` diagonal:
  * `ρ(H)` is diagonal. The relation `a^K = β² a^(K−1)` gives `a = β²`. Since `b ~ c`, `β = a^±1`. With `a ≠ ±1`
    this forces `β = a⁻¹` and `a³ = 1`.
  * `Y⁻² C Y² = B = diag(a², a)` swaps the eigenlines of `C`, so `Y²` is antidiagonal. Cayley–Hamilton,
    `(tr Y) Y = Y² + I`, then forces `Y₀₀ = Y₁₁`.
  * With `D = diag(a^(1−2K), a^(2K−1))` we get `tr ρ(u) = tr(D Y⁻¹)` and `tr ρ(v) = tr(D Y)`. These are equal because
    `Y₀₀ = Y₁₁`.
* `ρ(x) = ±I`: `ρ(z₀) = ±I`, so `Q85_conj_of_central` applies.
* `ρ(x)` parabolic:
  * If `ρ(x)` and `ρ(b)` have no common fixed line, `ρ|_H` is irreducible, and Schur plus `Q85_conj_of_central`
    applies.
  * Otherwise `Y²` fixes that line and has eigenvalues `±√2^±1`, which are distinct. So `Y` is triangular too and `ρ`
    is reducible. Traces then factor through `G^ab = ℤ = ⟨y⟩`, where `u` and `v⁻¹` have the same image `y⁻¹`.

So **`tr ρ(u) = tr ρ(v)` for every SL(2, ℂ)-representation of every `G_K`** (the trace identity, exactly). The
argument is written over ℂ. It should carry over to the algebraic closure of `F_q` when the characteristic is not 2
or 3, but that has not been checked. If it does, it explains why SL(2)-type finite quotients never separated Q85.

Singular confirms this independently on the **K-free variety**. There `A = diag(a, 1/a)` and `C = diag(c, 1/c)` are
independent, `Y` is generic, `W = I`, and the degenerate locus `a = 1/a` is saturated away. See
`experiments/round41_kfree_blindsing.py` and `results/round41_kfree_blindsing.txt`. There are exactly two
components, and on each `D = tr u − tr v` lies in the prime ideal:

* dim 2, `c² = −a`. With `c = a^K` this is `ρ(z₀) = −I`.
* dim 1, `a² + a + 1 = 0` and `Y₀₀ = Y₁₁`. This is the cube-root case above.

### 3.4 SL(3) is not blind on Q85

* Proved (paper): if `ρ|_H` is irreducible in SL(3), Schur gives `ρ(z₀) = ζI` with `ζ³ = 1`. The same computation then
  gives `tr ρ(u) = ζ⁻² tr ρ(v)⁻¹`, which differs from `tr ρ(v)⁻¹` when `ζ ≠ 1`.
* Heuristic (numerical): `experiments/round41_kfree_sl3scan.py` finds SL(3) points of `G_K` with
  `min |tr u − tr v^±1| > 10⁻⁶`. For Q85 these exist at `K = 4` and `K = 5`. Example at `K = 4`:
  `tr u = −7.51+7.03i`, `tr v = −5.23+0.02i`, `tr v⁻¹ = 9.85+2.99i`.

SL(3) is not needed for Q85, since §2 settles it.

## 4. Q8 (shape 77), Q9 (shape 78), Q107 (shape 66)

### 4.1 Periodic blindness of Q8 and Q9 (Lean), and the no-go corollary

**Q8.** Shape 77 has `W = zTTXtttZxTT`, with `u = tzXTTTTZ` and `v = tzXTTTxTTTTZx`.

* At `x^K = x`, the relator becomes cyclically `x y⁻² x⁻¹ y`, so `G_1 = ⟨x, y | x y² x⁻¹ = y⟩ = BS(1,2)`.
* There `u = y⁻³ x⁻¹` and `v = y⁻² x y⁻⁴`.
* Using `x⁻¹ y⁹ x = y¹⁸`, we get `y⁻¹¹ u y¹¹ = v⁻¹`.

**Q9.** Shape 78 has `W = zTTZxTTXttt`, with `u = TZxTTXTzX` and `v = TZxTTTTTTz`.

* At `x^K = 1` the relator becomes the same `BS(1,2)` relator.
* There `u = y⁻¹ x y⁻² x⁻¹ y⁻¹ x⁻¹` and `v = y⁻¹ x y⁻⁶`.
* Using `x y⁻² x⁻¹ = y⁻¹` and `x⁻¹ y¹⁰ x = y²⁰`, we get `y⁻¹¹ u y¹¹ = v⁻¹`.

Lean (`lean/ACResearch/Round41/KFreePeriodic.lean`; compile log `results/round41_kfree_periodiclean_compile.txt`):

* `Q8_periodic (K) (ρ : F2 →* G) (hW : ρ(W_K) = 1) (hK : ρ(x)^K = ρ(x)) : ∃ k, k ρ(u) k⁻¹ = ρ(v)⁻¹`, for any
  group `G`. Axioms `[propext, Quot.sound]`.
* `Q9_periodic`: the same with `hK : ρ(x)^K = 1`. Axioms `[propext, Quot.sound]`.
* `Q8_K1_conj : QC (toF2 1 s77_W) (toF2 1 q8_u) (toF2 1 q8_v)` and
  `Q9_K0_conj : QC (toF2 0 s78_W) (toF2 0 q9_u) (toF2 0 q9_v)`. Axioms `[propext, Classical.choice, Quot.sound]`.
* `Q8_blind_at_lcm (L) (ρ) (hW : ρ(W_(L+1)) = 1) (hL : ρ(x)^L = 1)` and
  `Q9_blind_at_lcm (L) (ρ) (hW : ρ(W_(2L)) = 1) (hL : ρ(x)^L = 1)`: in such quotients, `u ~ v⁻¹`. This is the corollary
  below, stated per quotient. Axioms `[propext, Quot.sound]`.

Independent check: `python3 experiments/round41_kfree_periodic.py`, output in `results/round41_kfree_periodic.txt`.

* It verifies that `W_r` is cyclically `x y⁻² x⁻¹ y`.
* In the faithful affine representation `x ↦ diag(1/2, 1)`, `y ↦ (1 1; 0 1)` of `BS(1,2)`, with exact rationals, it
  verifies `y⁻¹¹ u y¹¹ v = 1`.
* The representation does not satisfy `W_K` for `K = 2..6`.
* Output: `ALL OK`.

**Corollary (proved).** Let `ρ_1, …, ρ_n` be homomorphisms from `G_K`-type presentations onto finite groups, used as a
family of separators for Q8, each valid for the `K` in a residue class modulo the order `o_i` of `ρ_i(x)`. Let
`L = lcm(o_i)` and `K = L + 1 ≥ 2`. Every `ρ_i` that is a quotient of `G_K` has `ρ_i(x)^K = ρ_i(x)`, so by
`Q8_periodic` it does not separate. The same holds for Q9 with `K = 2L`.

So **no finite set of finite quotients proves Q8 or Q9 for every `K`**. This holds for any finite target, including
SL(3, q) or alternating groups. A uniform proof needs one of:

* quotients in which `x` has infinite order;
* a family of quotients whose `x`-orders grow with `K`, as shape 7 used `ℤ/2 * ℤ/(2K−1)`;
* a combinatorial argument.

This matches Round 40's residue coverage exactly (`experiments/round40_kfree_residues.py`, rerun this round). Among
the uncovered residues mod 120 are `121 ≡ 1` for Q8 and `120 ≡ 0` for Q9.

Remark: in `G_K/⟨⟨y³⟩⟩` (shape 77) the relator gives `x^K y x^−K = y⁻¹`, and then `u ~ v⁻¹` by `z`. That quotient
explains one SL(2) component of Q8 (`tr Y = −1`, see §4.3).

### 4.2 Q107: no obstruction at `K ≡ 0, 1` (proved, paper)

Shape 66 has `W = x^K y⁻¹ x^(1−K) y³ x⁻² y⁻²`. Its kernel presentation is
`x₂² = x₀^K x₋₁^(1−K)` with `x_i = y^i x y^−i`, which has span 3 for every `K`.

**At `K = 1`.** With `w = y²`, `G_1 = BS(1,2)⟨x, w | w⁻¹ x w = x²⟩ *_{⟨w⟩} ⟨y⟩`. We have
`u ~ x^(5/2) y⁻¹` and `v⁻¹ ~ x y⁻¹`, where `x^(1/2) = w x w⁻¹`. Length-2 elements are conjugate only via `w^j`, so
this needs `5/2 = 2^−j`, which is impossible.

**At `K = 0`.** With `w = y³`, the same kind of amalgam gives `u ~ y² w⁻¹ x^(1/2)` and `v⁻¹ ~ y² w⁻¹ x^(5/2)`. This
needs `1/2 · 2^−j = 5/2`, which is impossible.

So `u ≁ v⁻¹` in `G_0` and in `G_1`. This agrees with Round 40, whose `PERM` lines cover `K ≡ 0, 1 (mod 5)` for Q107.
No periodic obstruction is known for Q107.

**Q107 at `K = 2` is separated, so there is no collapse there** (computed). Round 40's residues left `K = 2` open for
Q107, and SL(2) is blind, so a Q76-type collapse at `K = 2` had to be ruled out.

* GAP's `GQuotients(G_2, PSU(3,3))` gives one epimorphism up to automorphisms. `PSU(3,3)` here is GAP's
  permutation group on the 91 points of PG(2, 9), order 6048.
* In it, `u` has cycle type `7^13` and `v` (hence also `v⁻¹`) has cycle type `3^30`. So `u ≁ v^±1` already in
  `Sym(91)`.
* `x` has order 7, so the same quotient separates Q107 for every `K ≡ 2 (mod 7)`.
* Checks:
  * `experiments/round41_kfree_q107quot.g` (GAP) finds the quotient.
  * `experiments/round41_kfree_q107check.py` re-checks it independently in Python: the relator, the order of `x`,
    and the cycle types.
  * The new class `(2 mod 7)` together with Round 40's classes leaves 75 of 420 residues uncovered (Round 40: 100).
  * Further `K` are in §4.5.

### 4.3 SL(2)-blindness of Q8, Q9, Q107 is exact, for every `K` (computed, exact)

`experiments/round41_kfree_blindpow.py` (output in `results/round41_kfree_blindpow.txt`) builds two ideals over ℚ
for each question and tests whether `D = tr u − tr v` belongs to them. In SL(2), `tr v⁻¹ = tr v`.

* **diag.** `A = diag(a, 1/a)`, `C = diag(c, 1/c)` (in place of `x^K`, independent of `A`),
  `T = (t1 1; t1t4−1 t4)`, with equations `W(A, C, T) = I`, saturated by `a − 1/a`.
  * Every `ρ : G_K → SL(2, ℂ)` with `ρ(x)` diagonalisable with distinct eigenvalues and `ρ(y)₀₁ ≠ 0` in the eigenbasis
    is conjugate, by a diagonal matrix, to a point of this variety with `c = a^K`.
  * `D ∈ I_sat` for Q8, Q9, Q107 and Q85. Each Gröbner basis takes under a second.
* **par.** `A = e(1 1; 0 1)`, `C = f(1 k; 0 1)` with `e² = f² = 1` and `k` free (`k = K`), `Y` generic with
  `det Y = 1`, saturated by `k`. `D ∈ I_sat` for all four.
* **Remaining representations** (proved, paper):
  * `ρ(x) = ±I`. For Q8 and Q9 the relator becomes `Y⁻¹ = I`. For Q107, `ρ(W) = ρ(x)^(−1)` forces `ρ(x) = I`.
    Either way the traces agree.
  * `ρ(x)` diagonal with `ρ(y)₀₁ = 0`. Then `ρ` is triangular, and traces factor through `G_K^ab ≅ ℤ`.
    For Q8 and Q9 this is generated by `x`, and `u`, `v⁻¹` both have `x`-exponent `−1`. For Q107 it is generated by
    `y`, and both have `y`-exponent `−1`.
* **Controls.** Q54, Q0, Q1 and Q113 are separated by SL(2) in Rounds 39–40. For them the same computation gives
  `D ∉ I_sat` in both modes. So the test does discriminate.
* **Independent check** (numerical). Round 40's K-free scan (`experiments/round40_kfree_complexblind.py`: complex
  Newton at random `a`) was rerun this round; output in `results/round41_kfree_complexblind.txt`.
  * Q8, Q9, Q107: `max |tr u − tr v| ≤ 10⁻¹²` over 180–242 points.
  * Q85: `5·10⁻¹⁰`.
  * Control Q54: `83`.

So **`tr ρ(u) = tr ρ(v)` holds for every SL(2, ℂ)-representation of every `G_K`, for Q8, Q9, Q107 and Q85.** The trace
identity is exact.

**Mechanism.** For Q85 the mechanism is §3: the centre of the torus-knot vertex group. For Q8, Q9, Q107 no
conceptual reason is identified.

* The usual SL(2) symmetries of `F₂` do not apply. The hyperelliptic involution `x ↦ x⁻¹, y ↦ y⁻¹` and word reversal
  act trivially on SL(2) characters, but neither maps the relator to a conjugate of `W^±1` for these shapes.
* Heuristic, from a numerical exploration this round that was not saved as an experiment: the K-free variety of Q8
  appears to have two kinds of components.
  * `tr Y = −1`, `c = ±i`. This one is explained by the quotient `G_K/⟨⟨y³⟩⟩`, where `x^K y x^−K = y⁻¹` and
    `u ~ v⁻¹`.
  * `c = a²`. These are representations of `G_2` (`x^K` acting as `x²`). SL(2) is blind there, although a finite
    quotient separates Q8 at `K = 2` (Round 40, class `(2 mod 4)`).

### 4.4 SL(3) (heuristic)

`experiments/round41_kfree_sl3scan.py` (Gauss–Newton, `X` diagonal, `Y` in a gauge) finds SL(3) points of `G_K` with
`min |tr u − tr v^±1| > 10⁻⁶`:

* Q8 at `K = 4` and `K = 7`. At `K = 7` one eigenvalue of `X` is `ω²`.
* Q9 at `K = 4` and `K = 8`.
* Q107 at `K = 2, 5, 6, 7`.

The output is in `results/round41_kfree_sl3scan.txt`. These are numerical solutions, not certificates. They suggest
that SL(3) families in which `x` has infinite order are the natural candidates for a uniform proof (lead 1).

### 4.5 Q107: more residue classes from finite quotients (computed)

Q107 has no known periodic obstruction (§4.2), so finite quotients may still settle it by residues.

`experiments/round41_kfree_q107quot.g` works as follows:

* For each `K`, it runs GAP's `GQuotients(G_K, T)` for 12 target groups `T`, named by their GAP constructors:
  `PSU(3,3)`, `PSL(3,3)`, `PSL(3,4)`, `MathieuGroup(11)`, `AlternatingGroup(7)`, `SymmetricGroup(7)`,
  `AlternatingGroup(8)`, `SymmetricGroup(8)`, `PSp(4,3)`, `PSU(3,4)`, `PSL(2,7)`, `PSL(3,2)`.
* It keeps the epimorphisms whose images of `u` and `v^±1` are not conjugate in the image group.
* A separating epimorphism in which `x` has order `o` separates Q107 for every `K' ≡ K (mod o)`.

The `K` tried were Round 40's uncovered residues: 2, 7, 14, 17, 18, 23, 32, 38, 42, 44, 49, 53, 58, 59, 67, 73,
74, 77, 79, 94, 98, 102.

`experiments/round41_kfree_q107check.py` re-checks every line independently in Python: the relator, the order of
`x`, and different cycle types for `u` and `v`. It then recomputes the residue coverage together with Round 40's
classes. Output in `results/round41_kfree_q107quot.txt`.

**Run 1** (12 default targets, 22 values of `K`, about 8 minutes): 10 separating epimorphisms, all `ALL LINES OK`.

| `K` | Target (GAP) | Degree | Order of `x` | Class |
|---|---|---|---|---|
| 2, 23, 44, 58, 79 | `PSU(3,3)` | 91 | 7 | `K ≡ 2 (mod 7)` |
| 7, 79 | `PSp(4,3)` | 40 | 9 | `K ≡ 7 (mod 9)` |
| 102 | `PSp(4,3)` | 40 | 9 | `K ≡ 3 (mod 9)` |
| 53, 77 | `MathieuGroup(11)` | 11 | 8 | `K ≡ 5 (mod 8)` |

Combined with Round 40's eight classes, 327 of 2520 residues (13.0%) remain uncovered, against 100 of 420 (23.8%) in
Round 40.

**Run 2** (the 13 first uncovered `K`: 14, 17, 18, 32, 38, 42, 49, 59, 67, 73, 74, 94, 98; about 17 minutes). The
targets were `AlternatingGroup(9)`, `SymmetricGroup(9)`, Sz(8) (as
`Image(IsomorphismPermGroup(SuzukiGroup(IsMatrixGroup, 8)))`, degree 65), `PGammaL(2,8)`, `PSL(2,8)`, `PSL(2,13)`,
`PGL(2,9)`, `PSL(2,27)`, `PSL(2,11)` and `PSU(3,5)`.

* At `K = 42` and `K = 94`, two epimorphisms onto Sz(8) each have `x` of order 13. Both separate, giving the class
  `K ≡ 3 (mod 13)`.
* Nothing else separates. In particular, none of the `PSL(2, q)` and `PGL(2, 9)` targets separate, consistent with
  SL(2)-blindness.

**Total.** The new classes are `(2 mod 7)`, `(3 mod 9)`, `(7 mod 9)`, `(5 mod 8)` and `(3 mod 13)`. Together with
Round 40's classes, **3,924 of 32,760 residues (12.0%) remain uncovered**. The first are 14, 17, 18, 32, 38, 49, 59,
67, 73, 74, 98, 108, …. The independent checker reports `ALL LINES OK` for all 14 lines.

So Q107 is not closed. No obstruction of the §4.1 kind is known for it, so a covering system remains possible but
unproven.

## 5. Question 3: the 433 NEWTEMP and 1,059 NOSHAPE cases (computed)

Reproduction:

```
python3 experiments/round41_kfree_q3.py --qjson Q.json certificates/round39_undirected_v20b26u_sep.txt certificates/round39_undirected_f3b21x_sep.txt
```

The run takes under a minute. Output: `results/round41_kfree_q3.txt`.

Every line of the two files is a coordinator-checked separation certificate (`PERM`/`MAT`/`FTHREE`) at its own `K`.
So **every one of the 1,492 cases is separated at its own `K` by an exact quotient**. None is "numerically separated
only", and none is without a separator. What remains to classify is the uniform-in-`K` status of the question each
case belongs to.

**NEWTEMP (433 cases, all from V20b bwl 26).** At the case's own `K`, each unknown partner `p` is linked to a template
`T` of its shape, `p ~ T^±1` modulo `W_K`, by 0, 1 or 2 relator applications. This is an exact free-group computation
(rotation pairs, meet in the middle).

| Shape | `K` | Cases | Assignment | Question reached | Uniform status of that question |
|---|---|---|---|---|---|
| 0 | 5 | 287 | `C0/C1` (1 application) | shape 0 `C0/C1` | proved for every `K ≥ 3` (Round 38 model S0; **Lean** `UniformShape0.S0_sep_all` for `K ≥ 13`; Round 39 fixed-point model for `K ≥ 4`) |
| 0 | 5 | 33 | unassigned (no template within 2 applications) | — | separated at `K = 5` by its own certificate only |
| 1 | 6 | 105 | `C0/C1` (72 by 1 application, 33 by 2) | shape 1 `C0/C1` | **Lean** for every `K ≥ 2` (Theorem S1, `KFreeS1.S1_sep`) |
| 1 | 6 | 1 | `C1/C2` (2 applications) | shape 1 `C1/C2` | **Lean** for every `K ≥ 2` (`KFreeS1C2.S1_sep_C1C2`) |
| 73 | 4 | 1 | `C0/C1` | Q6 | proved for every `K ≥ 2` (Round 40) |
| 75 | 4 | 2 | `C0/C1` | Q7 | proved for every `K ≥ 2` (Round 40) |
| 88 | 5 | 2 | `C0/C1` | Q12 | proved for every `K ≥ 2` (Round 40) |
| 106 | 5 | 1 | `C0/C1` | shape 106 `C0/C1` (not among the 120) | Round 39 fixed-point model for `K ≥ 6`; at `K = 5`, its own certificate |
| 170 | 6 | 1 | unassigned | — | its own certificate only |

Totals:

* 399 NEWTEMP cases now lie in questions proved for every `K` (shape 0 for `K ≥ 3`).
* 1 lies in a question proved for `K ≥ 6`.
* 34 are unassigned and separated only at their own `K`.

No case has both partners in one component. There is no elimination candidate, consistent with the certificates.

**NOSHAPE (1,059 cases: 328 from V20b bwl 26, 731 from F₃ bwl 21).** They fall into 482 relator shapes in Round 38's
canonical frame.

* 474 shapes occur at a single `K` in these files:
  * `K = 2`: 35 shapes
  * `K = 3`: 131
  * `K = 4`: 155
  * `K = 5`: 105
  * `K = 6`: 40
  * `K = 7`: 8
* For these, no K-family question arises from the data. Each case is separated at its `K` (computed).
* 426 of the 482 shapes are already in Round 38's single-K table, and 56 are new. The largest are
  `x+K y-3 x-1 y1 x-1 y-1 x-2 y1 x-1 y-1 x-1 y3` (60 cases, `K = 5`) and `x+K y-1 x-1 y2 x+K y-1 x-K-1 y1`
  (40 cases, `K = 4`).
* **8 shapes occur at two values, `K = 4` and `K = 6`** (18 cases). These are the only new multi-K question candidates:

```
x+K y-1 x-1 y-1 x-1 y1 x+K-1 y-2 x1 y1 x-K-1 y1        (3 cases)
x+K y-1 x-1 y-1 x-1 y1 x-K-1 y1 x+K-1 y-2 x1 y1        (3)
x+K y-1 x-1 y1 x-1 y1 x+K-1 y2 x1 y-1 x-K-1 y-1        (2)
x+K y-1 x-1 y1 x-1 y1 x1 y2 x+K-1 y-1 x-K-1 y-1        (2)
x+K y-1 x-1 y-1 x-1 y1 x1 y-2 x+K-1 y1 x-K-1 y1        (2)
x+K y-1 x-K-1 y-1 x-1 y1 x-1 y1 x+K-1 y2 x1 y-1        (2)
x+K y-1 x+K-1 y2 x1 y1 x-1 y1 x-1 y-1 x-K-1 y-1        (2)
x+K y-1 x+K-1 y2 x1 y-1 x-K-1 y-1 x-1 y1 x-1 y1        (2)
```

Their uniform-in-`K` status is **open** and was not studied this round. Every one of their 18 cases is separated at
its own `K`.

**Classification, in the requested terms:**

* **Proved for every `K`** (uniform question proved): 399 NEWTEMP cases.
* **Separated at the case `K` by an exact certificate, uniform question open or not applicable:** 34 + 1 NEWTEMP cases
  and all 1,059 NOSHAPE cases.
* **Numerically separated only:** none.
* **No separator:** none.

## 6. Lean ports

| Item | Status |
|---|---|
| Q76 at `K = 2` (collapse) | **done**: `KFreeQ76.Q76_K2_conj`, `Q76_K2_explicit` |
| Q85 SL(2) trace identity | **done** for the main case: `KFreeQ85.Q85_trace_eq`, `Q85_conj_of_central`, `z0_comm_b`. Degenerate cases are on paper (§3.3). |
| Q8, Q9 periodic blindness | **done**: `KFreePeriodic.Q8_periodic`, `Q9_periodic`, `Q8_K1_conj`, `Q9_K0_conj`, `Q8_blind_at_lcm`, `Q9_blind_at_lcm` |
| Shape 7 separation for every `K` | not done. The proof is Bass–Serre (§2). Mathlib has the normal forms: `Monoid.PushoutI`, and `HNNExtension` with Britton's lemma (`HNNExtension.ReducedWord.toList_eq_nil_of_mem_of_range`). A Collins-type conjugacy lemma for amalgams is not in Mathlib (none was found in `PushoutI.lean` or `HNNExtension.lean`). Round 40's SL(2) route cannot work for the SL(2)-blind Q85. |
| Theorem U, Theorem S2, arcs | not done this round |

Every new Lean file compiles with `lake env lean`, with no `sorry` and no `native_decide`. The `#print axioms` output
is in the three compile logs. None of the files imports another new file.

## 7. What is shown and what is not

**Shown:**

* Q76 collapses at `K = 2` (Lean).
* All shape-7 questions are decided for every `K` (paper proof plus two independent computations), so Q85 is
  separated for every `K ≥ 2`.
* The exact reason SL(2) is blind on Q85 (Lean plus paper).
* SL(2) is exactly blind on Q8, Q9 and Q107 for every `K` (exact ideal membership).
* Q8 and Q9 cannot be closed by any finite set of finite quotients (Lean plus paper).
* Q107 is not a collapse at `K = 2` (an exact `PSU(3,3)` quotient).

**Not shown:**

* Any uniform separation of Q8, Q9 or Q107.
* A Lean proof of the shape-7 theorem.
* Lean ports of U, S2 and the arcs.

Q8, Q9 and Q107 are separated at their own case `K` (Round 40 `PERM` lines), so no case is at risk. Their uniform
statement is open.

## 8. Reproduction

```
python3 experiments/round40_kfree_questions.py --json Q.json
python3 experiments/round41_kfree_conjcheck.py certificates/round41_kfree_q76K2_conj.txt Q.json      # ALL OK
python3 experiments/round41_kfree_s7bs.py Q.json --kmax 200     # results/round41_kfree_s7bs.txt (0.2 s)
python3 experiments/round41_kfree_s7hecke.py Q.json --kmax 60   # results/round41_kfree_s7hecke.txt
python3 experiments/round41_kfree_periodic.py                   # results/round41_kfree_periodic.txt, ALL OK
python3 experiments/round41_kfree_blindsing.py Q.json 85,8,9,107 OUTDIR   # Singular primary decomposition; stopped after Q85
python3 experiments/round41_kfree_blindpow.py Q.json 8,9,107,85,54,0,1,113 OUTDIR   # results/round41_kfree_blindpow.txt (seconds)
python3 experiments/round40_kfree_complexblind.py Q.json 8,9,107,85,54           # results/round41_kfree_complexblind.txt
gap -q -o 2g RUN.g < /dev/null   # RUN.g: KS := [...];; [TARGETS := [...];;] Read("experiments/round41_kfree_q107quot.g"); QUIT;
                                 # (the KS and TARGETS of runs 1 and 2 are in the header of results/round41_kfree_q107quot.txt)
python3 -B experiments/round41_kfree_q107check.py RUN1_OUT RUN2_OUT   # results/round41_kfree_q107quot.txt, ALL LINES OK
python3 experiments/round41_kfree_sl3scan.py Q.json 85:5,8:4 --starts 150  # results/round41_kfree_sl3scan.txt
python3 experiments/round41_kfree_sl3scan.py Q.json 9:4,107:5,107:6,8:7,9:8,107:2,107:7,85:4 --starts 120
python3 experiments/round41_kfree_q3.py --qjson Q.json certificates/round39_undirected_v20b26u_sep.txt \
        certificates/round39_undirected_f3b21x_sep.txt                                     # results/round41_kfree_q3.txt
export PATH=$HOME/.elan/bin:$PATH; cd lean
nice -n 5 lake env lean ACResearch/Round41/KFreeQ76.lean        # 10 s
nice -n 5 lake env lean ACResearch/Round41/KFreeQ85.lean        # 14 s
nice -n 5 lake env lean ACResearch/Round41/KFreePeriodic.lean   # 15 s
```

## 9. Files

* `research/round-41-kfree.md`: this report.
* `lean/ACResearch/Round41/KFreeQ76.lean`, `KFreeQ85.lean`, `KFreePeriodic.lean`.
* `certificates/round41_kfree_q76K2_conj.txt`.
* `experiments/`:
  * `round41_kfree_s7bs.py`, `round41_kfree_s7hecke.py`;
  * `round41_kfree_conjcheck.py`, `round41_kfree_periodic.py`;
  * `round41_kfree_blindsing.py`, `round41_kfree_blindpow.py`, `round41_kfree_sl3scan.py`;
  * `round41_kfree_q107quot.g`, `round41_kfree_q107check.py`;
  * `round41_kfree_q3.py`.
* `results/`:
  * `round41_kfree_s7bs.txt`, `round41_kfree_s7hecke.txt`, `round41_kfree_periodic.txt`;
  * `round41_kfree_q76lean_compile.txt`, `round41_kfree_q85lean_compile.txt`,
    `round41_kfree_periodiclean_compile.txt`;
  * `round41_kfree_blindsing.txt`, `round41_kfree_blindpow.txt`, `round41_kfree_complexblind.txt`;
  * `round41_kfree_sl3scan.txt`, `round41_kfree_q107quot.txt`, `round41_kfree_q3.txt`.

## 10. Leads for Round 42

1. **Q8, Q9, Q107 uniformly.** §4.1 rules out every finite periodic family for Q8 and Q9. Two options:
   * Imitate §2. Shape 66 has a span-3 kernel presentation `x₂² = x₀^K x₋₁^(1−K)` for every `K`, so `G_K` is an HNN
     extension of `ℤ * (F(p, q) *_{r² = q^K p^(1−K)} ⟨r⟩)`. Shapes 77 and 78 are HNN extensions over
     `y_K² = y_(K−1)³ y_0⁻²`-type vertex groups. A Collins-type criterion for length-1 elements `a y^−1` needs a
     twisted-conjugacy test in the vertex group.
   * Find SL(3) K-free families in which `x` has infinite order, with an algebraic proof that the trace difference
     does not vanish on `c = a^K` for large `K` (exponent separation), plus exact checks for small `K`.
2. **Lean for shape 7.** Formalise the §2 criterion: amalgam over `⟨y²⟩`, HNN over the torus-knot group, Collins'
   lemma for length 2. Mathlib's `Monoid.PushoutI` normal words and `HNNExtension`'s Britton lemma are the starting
   point. This would put all 37 shape-7 questions, including Q85, into Lean uniformly.
   **Q107 by residues.** This round's `PSU(3,3)`, `PSp(4,3)`, `M11` and Sz(8) quotients extend Round 40's classes
   (§4.5), leaving 12.0% of residues mod 32,760 uncovered. The first are 14, 17, 18, 32, 38, 49. No periodic
   obstruction is known for Q107, so a covering system of finite quotients might close it.
3. **Question 3 follow-up.** Run the NOSHAPE multi-K shapes through the collapse pipeline (templates, components,
   K-free arcs and §2-style structure). Port Theorem U and Theorem S2 to Lean.
