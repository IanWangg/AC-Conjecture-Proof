# Round 43, track `twfam`: μ(Σ) = Γ, no primitive member, the J_g route closed for most short conjugators

**No disproof is claimed, and E562 is not eliminated.** This round has four results:

* **μ(Σ) = Γ** (Theorem 1). This completes Claim 7′ and classifies the Nielsen classes of pairs (x^A, y^B) in
  G_P = ⟨x, y | x^P = y⁻²⟩. In particular (x⁶, y⁵), (x⁶, y⁷), (x⁻⁴, y⁻³) and (x⁻⁴, y⁻⁵) are **not** Nielsen-equivalent to
  (x, y) in G₅, although no finite or SL₂ quotient tested in Round 42 tells them apart.
* **No member of W_t is primitive** (Lemma P). The primitive class with abelianization ±(7, 3) is a single class,
  and its image in ℤ/5 ∗ ℤ/2 is too short.
* **Fibration criterion** (Theorem 2). For a conjugator g, call J_g = ⟨x, y | gTg⁻¹t⁻¹⟩ closed if it is fibred
  (Brown's criterion) and its Alexander polynomial has no proper monic factor with value ±1 at 1. Then no member w
  has gTg⁻¹ = t in G_w. Among the 469 conjugacy classes of u_g with |g| ≤ 5, 400 are closed, including 44 of the 53
  reduced g with |g| ≤ 3.
* **The two shorter known members (|w| = 344, 504) are certified non-eliminations.** In G_w, T is conjugate to neither
  t nor t⁻¹. With R40's witness, all three explicitly known members are now separated.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Theorem 1.** For P ≥ 3 odd (used: P = 5, 7), suppose ψ ∈ Aut F₂ has ρ₀ψ(x) conjugate to a and ρ₀ψ(y) conjugate to b in Ḡ = ℤ/P ∗ ℤ/2. Then μ(ψ) ∈ Γ = ⟨T_P, L₂, R_P⟩. With Γ ⊆ μ(Σ) (R40/R42) this gives **μ(Σ) = Γ**. | **proved** (§1.2). The externals are Nielsen (primitive elements of F₂ are determined up to conjugacy by their abelianization) and the conjugacy theorem for free products. The arithmetic core (Euclid-type reduction to the region F, and the final step) is in **Lean**: `ACResearch.Round43.TwFam.reduce`, `mu_sigma_sub_gamma`, `gamma_moves`. |
| 1a | Computed check: (C1) Christoffel words for all coprime (m, n) ≤ 80. (C2) The Γ-reduction of all primitive vectors with entries ≤ 80: P = 5 gives 708 elliptic and 15,020 in F; P = 7 gives 452 and 15,276. (C3) All 8,168 matrices in GL₂(ℤ) with entries ≤ 20, using the exact Σ-test of R40 (lifts), the reduction, and a BFS of Γ: 0 differences (102 resp. 66 lie in Σ = Γ). (C4) The (A, B) table for \|A\|, \|B\| ≤ 200, using ping-pong and an independent BFS: 0 differences. | **computed**: `python3 experiments/round43_twfam_sigma.py 80 20 200` prints "ALL CHECKS PASSED" (`results/round43_twfam_sigma.txt`) |
| 2 | **Claim 7′ (complete).** If ψ ∈ Σ gives a coincidence, then μ(ψ) ∈ {I, R_P}. This is the Σ-part of the \|t\| bound. | **proved** (R42's theorem on Γ plus Theorem 1) |
| 3 | **Nielsen classification.** Let A ≡ 1 (mod P) and B be odd. Then (x^A, y^B) ~ (x, y) in G_P iff (A, B) ∈ Γ·(1, 1), under the affine action T: (A, B − 2A), L: (A − PB, B), R: (A, 2A − B). The four candidates (−4, −3), (−4, −5), (6, 5), (6, 7) (P = 5) are not in the orbit. They are generating pairs of G₅ that are **not Nielsen-equivalent** to (x, y). | **proved** (Theorem 1 plus R42 §3.2). The orbit table is **computed** (C4). For P = 5, 1,636 of 13,582 admissible pairs with \|A\|, \|B\| ≤ 200 lie in the orbit. |
| 4 | **Lemma P.** No member of W_t is primitive. The primitive elements with abelianization ±(7, 3) form one class up to conjugacy and inversion, with representative γ = x³yx²yx²y. Its image ρ₀(γ) has cyclically reduced length 6 in ℤ/5 ∗ ℤ/2, while ρ₀(c₅) has length 34. So γ ≁ c₅^{±1} in G₁. | **proved** (externals as in #1). **Certificate** `certificates/round43_twfam_primitive_nonmember.txt` (an A₅ action with cycle types [1,2,2] and [5]): sepcheck 1 PERM OK, ALL OK; permcheck 1 OK, 0 FAIL. R41's key check also says γ ∉ C₅ and φ(γ) ∉ C₅. |
| 4a | Consequence: R42's g = 1 theorem (T = t in G_w ⇒ w primitive) now gives **no member at all** for g ∈ ⟨t⟩⟨T⟩. The case G_w ≅ ℤ in R42 §2.4 (metabelian members) is excluded too, which leaves BS(1, 2). | **proved** (modulo R42's externals) |
| 5 | **Theorem 2 (fibration criterion).** Suppose (a) the cyclic path of u_g under f = (3, −7) attains its maximum and its minimum exactly once, and (b) Δ_g has no factor in ℤ[s] of degree strictly between 0 and deg Δ_g with leading and trailing coefficients ±1 and value ±1 at s = 1. Then **no member w ∈ W_t has u_g ∈ ⟨⟨w⟩⟩**, i.e. none has gTg⁻¹ = t in G_w. | **proved** modulo externals: Brown 1987 (BNS criterion for two-generator one-relator groups), Moldavanskii 1967 (a f.g. normal subgroup with infinite cyclic quotient in a one-relator group is free), Magnus 1930, Hopficity of f.g. free groups. Also uses R42 #6 (no u_g is a member, certificate) and Lemma P. |
| 5a | Theorem 2 applies to **44 of the 53** reduced g with \|g\| ≤ 3 (including g = 1, T(3, 7)) and to **400 of the 469** conjugacy classes of u_g with \|g\| ≤ 5. Open at \|g\| ≤ 3: not fibred x, Yxy, YXy, yxY; fibred with a reducible Δ: XYx, yyy, YYY, XXY, yxx. At \|g\| ≤ 5 there are 27 non-fibred and 42 fibred-open classes. | **computed**: `round43_twfam_jg.py 3` and `5` (sympy). **Independent check** `round43_twfam_jgcheck.g` (GAP: Fox derivative in y instead of x, GAP's own factorization, its own Brown test): 0 differences on 53 and on 469 lines. |
| 6 | **The 344- and 504-members are not eliminations.** In G_w, T is conjugate to neither t nor t⁻¹. Degree-14 action (\|image\| = 2688) and degree-7 action (\|image\| = 168). | **proved from certificate** `certificates/round43_twfam_members_sep.txt`: sepcheck 2 PERM OK, ALL OK; permcheck 2 OK, 0 FAIL |
| 7 | Under MC no finite quotient can certify, for a single g, that no member realizes u_g. In a K with a member v whose K_v is cyclic, π(u_g) ∈ ⟨⟨πv⟩⟩ for every g. Theorem 2 avoids this because it is not a profinite argument. | the implication is **proved**; MC itself is **conjectured** (R42) |
| 8 | **Greendlinger bound.** If a member w is C′(λ) with λ ≤ 1/6 and u_g ∈ ⟨⟨w⟩⟩, then 2\|g\| + 14 ≥ \|u_g\| > (1 − 3λ)\|w\|. | **proved** (external: Greendlinger's lemma, Lyndon–Schupp V.4). For the known members #6 supersedes it. |
| 9 | The \|t\| bound outside Σ (finiteness per coset of Γ in GL₂(ℤ)); Q2 for the 69 open classes with \|g\| ≤ 5 and for longer g; Conjectures MB and MC. | **open** |

## 1. μ(Σ) = Γ

### 1.1 Setting (R40 §1.7, R42 §3)

P is odd and at least 3, G_P = ⟨x, y | x^P = y⁻²⟩ with z = x^P central, Ḡ = G_P/⟨z⟩ = ⟨a⟩ ∗ ⟨b⟩ ≅ ℤ/P ∗ ℤ/2, and
ρ₀: F → Ḡ sends x ↦ a, y ↦ b. Σ = {ψ ∈ Aut F : ρ₀ψ = ρ₀}, and μ(ψ) ∈ GL₂(ℤ) has columns ab ψ(x), ab ψ(y). Then
Γ = ⟨T_P, L₂, R_P⟩ ⊆ μ(Σ), with T_P = [[1, P], [0, 1]], L₂ = [[1, 0], [2, 1]], R_P = [[1, −P], [0, −1]], and
R_P T_P = diag(1, −1). On column vectors (m, n) with slope q = m/n, T_P acts by q ↦ q + P, L₂ by 1/q ↦ 1/q + 2, and
diag(1, −1) by q ↦ −q.

### 1.2 Proof of Theorem 1

1. **Types.** For a primitive v ∈ ℤ², let γ_v be a primitive element of F with ab γ_v = v. It is unique up to
   conjugacy (external: Nielsen; equivalently IA(F₂) = Inn(F₂), by completing to bases with equal matrices). Put
   κ(v) = the conjugacy class of ρ₀(γ_v) in Ḡ.
2. **Invariance.** For N ∈ Γ, take ψ_N ∈ Σ with μ(ψ_N) = N. Then ψ_N(γ_v) is primitive with abelianization Nv, so
   κ(Nv) = [ρ₀ψ_N(γ_v)] = [ρ₀(γ_v)] = κ(v).
3. **Reduction (Lean `reduce`).** Γ moves every vector to an axis or into F = {(m, n) : n ≠ 0, |n| ≤ |m|,
   2|m| ≤ P|n|}. This is Euclid with q ↦ q + kP and 1/q ↦ 1/q + 2k (`exists_small_rem`).
4. **F is hyperbolic.** Let m ≥ n ≥ 1 be coprime. Induction with σ_k: x ↦ x, y ↦ x^k y and with the swap x ↔ y gives a
   positive primitive word x^{k₁}y ⋯ x^{k_n}y with abelianization (m, n) and every k_i ∈ {⌊m/n⌋, ⌈m/n⌉}. For general
   signs, replace x, y by x^{±1}, y^{±1}. On F we get 1 ≤ k_i ≤ ⌈P/2⌉ ≤ P − 1. So ρ₀(γ_v) = a^{±k₁}b ⋯ a^{±k_n}b is
   cyclically reduced of length 2|n| ≥ 2. Hence it has infinite order and is conjugate into neither factor (external:
   free-product normal form and conjugacy theorem). On the axes, κ(e₁) = [a], κ(−e₁) = [a⁻¹] ≠ [a] (since P ≥ 3), and
   κ(±e₂) = [b].
5. **Conclusion (Lean `mu_sigma_sub_gamma`).** Let EA(v) be "κ(v) = [a]" and EB(v) be "κ(v) = [b]". Both are
   Γ-invariant (step 2) and fail on F (step 4), and on the axes EA holds only at e₁. Let M have det ±1 with EA on its
   first column and EB on its second. By steps 2–4, M = N·M₀ with N ∈ Γ and M₀ = [[1, β], [0, ±1]]. Reduce β mod P
   with T_P to |β′| ≤ P/2. If β′ ≠ 0, the column (β′, ±1) lies in F, which contradicts EB. So P | β and
   M₀ = T_P^j·diag(1, ±1) ∈ Γ. ∎

The Lean theorem abstracts EA and EB as predicates (`GInv`: invariance under the three moves). Its hypotheses are
exactly steps 2, 4 and the axis condition. `gamma_moves` identifies the moves with left multiplication by T_P, L₂ and
R_P T_P. There is no sorry and no native_decide. `#print axioms` gives at most [propext, Classical.choice,
Quot.sound] (`results/round43_twfam_lean_axioms.txt`).

### 1.3 Consequences

* **Claim 7′** (R40) is now proved in full: by R42 §3.1, Stab_Γ(z₀) = {I, R_P}, and the window lemma applies to all of
  μ(Σ) = Γ. So the Σ-part of the |t| bound holds.
* **Nielsen classes of (x^A, y^B).** If (x^A, y^B) ~ (x, y), some ψ maps the basis to (x^A, y^B) in G_P. Then
  ρ₀ψ = ρ₀, because a^A = a and b^B = b. So ψ ∈ Σ, μ(ψ) ∈ Γ and (2A, −PB) ∈ χΓ, i.e. (A, B) ∈ Γ·(1, 1). The converse
  is R42. For the four candidates the slope z = −PB/(2A) is within δ of z₀ but different from it (e.g. (−4, −3):
  z = −15/8, z₀ = −5/2), so by the ping-pong they are not in the orbit.
* For P = 5 the non-equivalent pairs (x^A, y^B) with |A − B| = 1 begin (−4, −3), (−4, −5), (6, 5), (6, 7), (−14, −13),
  (−14, −15). For P = 7 they begin (−6, −5), (−6, −7), (8, 7), (8, 9), … (computed, C4). These pairs show that the
  finite and SL₂ invariants of R42 #11 are incomplete for Nielsen equivalence in G₅.

### 1.4 The |t| bound outside Σ (open)

Aut F₂ → GL₂(ℤ) carries the cosets Σψ to the cosets Γμ(ψ). By §1.2, a coset is determined by the types
(κ(col₁), κ(col₂)). These are [a^{±1}] or [b] on Γe₁ ∪ Γe₂, or a hyperbolic class with F-representative v. Within a
coset, a coincidence is a lattice condition along one line, λ·u = ±1, intersected with χΓ. A bound on |t| needs
translation-length growth of ρ₀ψ(c) outside Σ, i.e. finiteness per coset. This is not proved.

## 2. Q2: members with T ~ t in G_w

### 2.1 Reduction

f(T) = f(t) = 1, so T ~ t⁻¹ is impossible in any G_w (abelianise). T ~ t via g ⟺ u_g = gTg⁻¹t⁻¹ ∈ ⟨⟨w⟩⟩ ⟺ G_w is
a quotient of J_g = ⟨x, y | u_g⟩. The class of u_g depends only on the double coset ⟨t⟩g⟨T⟩. ab(u_g) = (7, 3), and
H₁(J_g) = H₁(G_w) = ℤ via f. So the kernel of J_g → G_w lies in J_g′ = ker f.

### 2.2 Lemma P: no primitive member

Primitive elements with abelianization ±(7, 3) form one class up to conjugacy and inversion (Nielsen, as in §1.2). A
representative is γ = x³yx²yx²y: it is a Christoffel word, and its Whitehead-minimal length is 1 (R41 `checkW`). Its
image ρ₀(γ) = a³ba²ba²b has cyclic length 6 in ℤ/5 ∗ ℤ/2. R38's key of c₅ is a necklace of 17 b-syllables, so
ρ₀(c₅) has cyclic length 34. So γ is conjugate to neither c₅ nor c₅⁻¹ in G₁ = ⟨x, y | x⁵y²⟩, and W_t, which is
conjugation- and inversion-closed, contains no primitive element. Certificate: `round43_twfam_primitive_nonmember.txt`
(x ↦ 5-cycle, y ↦ double transposition, image A₅; cycle types of γ and c₅ are [1, 2, 2] and [5]).

R42 showed that a primitive member would make E562 AC-trivial. Lemma P says there is none. So every argument that
forces a member to be primitive ends in "no such member".

### 2.3 Theorem 2 (fibration criterion)

*Hypotheses* (a) and (b) as in table #5. Here Δ_g = (∂u_g/∂x)^φ (s − 1)/(s⁻⁷ − 1) with φ(x) = s³, φ(y) = s⁻⁷.
For two-generator one-relator groups with H₁ = ℤ the Alexander module is Λ/(Δ), Λ = ℤ[s^{±1}]: the kernel of
∂₁ = (s³ − 1, s⁻⁷ − 1)ᵀ is free of rank 1.

*Proof.* Let w be a member with u_g ∈ ⟨⟨w⟩⟩.
1. By (a) and Brown's criterion (f(x) = 3 and f(y) = −7 are both non-zero), J_g′ is finitely generated. By
   Moldavanskii it is free, of rank n = deg Δ_g, so J_g = F_n ⋊ ℤ.
2. J_g → G_w is onto with kernel K ⊆ J_g′ (§2.1). So G_w′ = J_g′/K is finitely generated, hence free (Moldavanskii) of
   rank m, with ℤ^m ≅ Λ/(Δ_w). So Δ_w has extreme coefficients ±1, deg Δ_w = m, and Δ_w(1) = ±1.
3. The map J_g′ → G_w′ is equivariant for conjugation by T. On abelianizations it gives a Λ-surjection
   Λ/(Δ_g) → Λ/(Δ_w), so Δ_w | Δ_g. By (b), m = 0 or m = n.
4. If m = n, the surjection F_n → F_n is an isomorphism (Hopfian), so K = 1 and ⟨⟨w⟩⟩ = ⟨⟨u_g⟩⟩. By Magnus,
   w ~ u_g^{±1}, which contradicts R42 #6 (no u_g is a member).
5. If m = 0, then G_w ≅ ℤ. Then ⟨⟨w⟩⟩ = ker f = ⟨⟨γ⟩⟩, and by Magnus w ~ γ^{±1}. This contradicts Lemma P. ∎

For g = 1 (J₁ = T(3, 7), Δ = Φ₂₁) this recovers R42 §2.3 without the structure theorem for groups with centre.

### 2.4 Short conjugators (computed, independently checked)

`experiments/round43_twfam_jg.py L` enumerates the reduced g with |g| ≤ L. For each conjugacy class of u_g it
computes the Brown test, Δ_g, its factorization, and the verdict: CLOSED (Theorem 2 applies), fibred-open, or not-fibred.

| | g / classes | fibred | CLOSED | fibred-open | not fibred | Aut-classes of u_g |
|---|---|---|---|---|---|---|
| \|g\| ≤ 3 | 53 / 53 | 49 | **44** | 5 | 4 | 45 |
| \|g\| ≤ 5 | 485 / 469 | 442 | **400** | 42 | 27 | 412 |

* Open at |g| ≤ 3:
  * Not fibred (non-monic Δ): x, Yxy, YXy, yxY.
  * Fibred with a proper admissible factor: XYx (Φ₁₂ · deg 11), yyy ((s¹⁸ − s¹⁵ + 1) · Φ₂₁), YYY
    ((s¹⁸ − s³ + 1) · Φ₂₁), XXY ((s³ + s − 1) · Φ₂₁), yxx ((s⁴ − s + 1) · Φ₂₁).
* For g = y^{±3}, J_g maps onto J₁, because y³ is central in J₁. This explains the factor Φ₂₁. In all, 9 of the 42
  fibred-open classes at |g| ≤ 5 have the factor Φ₂₁.
* Consistency: every Brown-fibred u_g has monic Δ_g, with 0 exceptions. One non-fibred class at |g| ≤ 5 has monic Δ;
  this is allowed.
* Independent check: `experiments/round43_twfam_jgcheck.g` (GAP) shares no code with the Python script. It uses the
  Fox derivative in y, GAP's factorization over ℚ with Gauss's lemma, and its own Brown test. It agrees on
  fibred/degree/monic/verdict for all 53 and all 469 lines (`results/round43_twfam_jgcheck.txt`).

So any member with T ~ t needs either a conjugator outside these 400 classes, or one of the 69 open classes with
G_w = J_g/K a proper quotient. In the fibred-open case, G_w = F_m ⋊ ℤ with Δ_w a proper factor listed above.

### 2.5 The known members

`experiments/round43_twfam_memsep.py` is R41's depth-2 layer separator `round41_twfam_kadj.g`, with index-based file
names because the members are too long for file names. On the 344- and 504-members of `results/round41_twfam_short.txt`
it found transitive actions in which T and t have different cycle types: degree 14 ({1², 12} vs {2, 6²}, image of order
2688) and degree 7 ({7} vs {1, 2, 4}, image of order 168). So T ≁ t^{±1} in either G_w. Together with R40's
witness certificate, none of the three explicit members is an elimination.

### 2.6 Remarks

* **Greendlinger** (#8). This gives a lower bound on |g| for any C′(1/6) member. It is moot for the known members
  (§2.5).
* **MC versus Theorem 2** (#7). Under MC every finite quotient contains a member image realizing every u_g. Hence a
  g-specific non-existence proof cannot be profinite. Theorem 2 is not profinite (Hopficity, Magnus), although its
  ingredient Lemma P is certified by A₅. MC predicts a profinitely primitive ŵ in the closure of W_t. Lemma P shows
  ŵ is not the primitive class itself, because γ is separated from c₅ by A₅.

## 3. MB / MC (question 3)

No new progress beyond §2.6 this round; both remain **open/conjectured** as in R42. The Round 42 reformulation MB′
stands.

## 4. Reproduction

```
cd /home/user/ac-conjecture-proof
python3 experiments/round43_twfam_sigma.py 80 20 200        # Theorem 1 checks C1–C4, a few minutes; "ALL CHECKS PASSED"
(cd lean && lake env lean ACResearch/Round43/TwFam.lean)    # Lean core, ~10 s, prints axioms
python3 experiments/round43_twfam_jg.py 3                   # results/round43_twfam_jg3.txt (~10 s)
python3 experiments/round43_twfam_jg.py 5                   # results/round43_twfam_jg5.txt (~3 min)
gap -q -o 2g results/round43_twfam_jg5_ug.g experiments/round43_twfam_jgcheck.g < /dev/null | grep CHK
python3 experiments/round36_coord_sepcheck.py certificates/round43_twfam_members_sep.txt
python3 experiments/round39_kadj_permcheck.py certificates/round43_twfam_members_sep.txt --order
python3 experiments/round36_coord_sepcheck.py certificates/round43_twfam_primitive_nonmember.txt
python3 experiments/round39_kadj_permcheck.py certificates/round43_twfam_primitive_nonmember.txt --order
python3 experiments/round41_twfam_checkW.py FILE 5 yxx,x 5  # FILE containing xxxyxxyxxy: not in C_P, phi not in C_P2
# member search (input lines "OPEN w xxxxxyy XYYYXyy", w from results/round41_twfam_short.txt), ~15 min:
python3 experiments/round43_twfam_memsep.py SCRATCH INPUT OUT 7 2 40 3000 360 2,3,5,7
```

## 5. Files

* `lean/ACResearch/Round43/TwFam.lean` (`reduce`, `mu_sigma_sub_gamma`, `gamma_moves`, `reach_det`, helpers)
* `experiments/round43_twfam_sigma.py`, `experiments/round43_twfam_jg.py`, `experiments/round43_twfam_jgcheck.g`,
  `experiments/round43_twfam_memsep.py`
* `results/round43_twfam_sigma.txt`, `results/round43_twfam_jg3.txt`, `results/round43_twfam_jg5.txt`,
  `results/round43_twfam_jg5_ug.g`, `results/round43_twfam_jgcheck.txt`, `results/round43_twfam_lean_axioms.txt`
* `certificates/round43_twfam_members_sep.txt`, `certificates/round43_twfam_primitive_nonmember.txt`

## 6. Leads for Round 44

1. **The 69 open conjugator classes at |g| ≤ 5.** Δ_w | Δ_g holds for any quotient J_g → G_w (§2.3 step 3), fibred
   or not.
   * Fibred-open: exclude G_w = F_m ⋊ ℤ with the listed Δ_w, for example through the monodromy or Nielsen classes in
     F_m ⋊ ℤ. For g = y^{±3}, use J_g → J₁.
   * Not fibred: at |g| ≤ 3 the four Δ_g are irreducible and not monic, so Δ_w ∈ {1, Δ_g}. Try BNS-invariants of
     G_w, or decide what Δ_w = 1 forces.
2. **Coset-finiteness for the |t| bound** (§1.4). The cosets of Γ are now explicit (types of columns, F-representatives),
   so translation-length growth of ρ₀ψ(c₅) can be attacked coset by coset.
3. **Profinite versus actual primitivity.** By Lemma P and Theorem 2, an elimination needs a non-primitive member whose
   G_w is a proper quotient of some J_g. Compare with MC: find a finite quotient where the profinitely primitive class
   from MC is forced away from every genuine member class, or prove MC fails somewhere. Either would sharpen MB/MC.
