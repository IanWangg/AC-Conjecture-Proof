# Round 27 — track `twisted`: T(2,·) junctions decided slope by slope at every length and reduced to one ℤ/P∗ℤ/Q orbit hypothesis; no escape for U₁₈ᵃ, R325 or the 57 known C4 families in the computed range. No disproof.

The hidden reflection of a T(2,·) partner is fixed by its twist slope, and existence at a given slope is decidable exactly. U₁₇'s escape is re-found in milliseconds. For U₁₈ᵃ, R325 and all 57 known C4 families, no T(2,·) partner escapes, whether of any length with twist height ≤ 2000 or of length ≤ 500 at any slope. Theorem 4.6 solves the χ-part of the problem exactly, so finiteness over all slopes reduces to the hypothesis (F1′) on ℤ/P∗ℤ/Q-solutions. (F1′), T(m,·) junctions and bridges remain open.

**No disproof of the Andrews–Curtis conjecture is claimed.** Everything here concerns the ordinary (rank-2, fixed-rank) conjecture.

Labels:
- **proved**: proof given here, or cited.
- **Lean**: machine-checked, with no `sorry` and no `native_decide`.
- **computed**: a reproduction command is given in §10.
- **conjectured**.
- **external**: with a citation.

## 0. Summary

Setting (Round 26):
- Ŝ(U) is the stabiliser in GL₂(ℤ) of U's component of the family graph.
- A hidden reflection outside the finite reference group arises exactly when some frozen torus family V = Fam(x^P y^Q, c) of the component has a T(2,n) partner w whose reflection ρ_w is wrong in V's frame (condition (J), Round 26 §6).
- Round 26 decided only the *progression-type* partners, i.e. twist ±(1,0) or ±(0,1). Every escape ever observed (U₁₇, C3, AK(3)) is twisted.

This round makes the twisted case a finite problem *for each twist slope*, uniformly in the partner length.

1. **Twist-basis lemma (proved; Lean `twist_torus`).** Fix a primitive vector u (the *twist slope*), a primitive element p with ab(p) = u, and any complement q. Up to conjugacy and inversion, the T(2,·) words with twist slope ±u are exactly
   - w_{a,b} = p^a q p^{−b} q, with |a + b| = n ≥ 3,
   - where w_{a,b} = θ(x^{a+b}y²) for θ: x ↦ p, y ↦ p^{−b}q.

   So every T(2,·) junction is of "progression type" in its own twist basis.
2. **Reflection-by-slope theorem (proved; matrix identities Lean `matOf_twist_hidden`, `matOf_twist_hidden_eq`, `chi_twist`).** Let w_{a,b} be a T(2,·) partner of a torus family V in the class of a balanced presentation of the trivial group.
   - χ = Q e_x − P e_y forces a − b = t = (εχ₀ − 2χ(q))/χ(u), where ε = ±1 and χ₀ = χ(c) = ±1.
   - So **all T(2,·) partners of V with twist slope u have the same hidden reflection**, R(u,ε) = M[[1,−t],[0,−1]]M⁻¹ with M = [u | ab q].
   - *Abelian normal form:* with v = ab(w) (so χ(v) = ±1), R = B[[−1,k],[0,1]]B⁻¹, where B = [v | (P,Q)] ∈ GL₂(ℤ), k is odd and u = ±(kv + 2(P,Q)). The *twist* of a partner is the odd integer k.
3. **Exact decision at one slope, all lengths (proved; implemented).** Whether V has a partner at slope u (of any length) is a finite computation in ℤ/P ∗ ℤ/Q.
   - If the image of p is elliptic of order m, the partners form residue classes of a mod m, all with the same reflection. These are the progressions of Round 26 Theorem 3.3 and their twisted analogues.
   - If the image is hyperbolic, the set of a is finite. It lies in a window computed exactly by a locality lemma for free-product reduction (Theorem 3.2).
4. **Stab(π̄)-equivariance (proved).** Let σ ∈ Aut(F) act trivially on ℤ/P ∗ ℤ/Q.
   - σ(w) is again a partner, and then *equal to w in G_{P,Q}*, iff a cocycle condition δ_{μ(σ)}(ab w) = 0 holds. Its reflection is μ(σ)ρ_wμ(σ)⁻¹ (Theorem 4.1).
   - **Computed:** inside the ball ‖M‖∞ ≤ 200, Γ = μ(Stab π̄) equals Γ₀′ = ⟨[[1,P],[0,1]], [[1,0],[Q,1]]⟩ (extended by diag(1,−1) when Q = 2). This holds for all eight types checked: (3,2), (5,2), (7,2), (9,2), (4,3), (5,3), (8,5), (7,5).
   - **Conditional theorem:** if Γ = Γ₀′ (Conjecture 4.2), then every partner has only finitely many Stab(π̄)-translates that are partners (Theorem 4.3). The remaining finiteness question is (F1): finitely many Γ-orbits of slopes carry a solution in ℤ/P∗ℤ/Q.
   - **New (§4.5): the χ-part solved exactly.** For any T(2,·) word w whose image in ℤ/P∗ℤ/Q lies in the partner class (a *Ḡ-solution*), the translates σ(w) under Stab₀ = ⟨y ↦ yx^P, x ↦ xy^Q, (y ↦ Y)⟩ contain at most 1 (Q ≥ 3), resp. 4 (Q = 2), partner slopes. They are explicit (Theorem 4.6, proved by ping-pong for Γ₀′). Its integer steps are in Lean (`TwistedChiLift.lean`), and its matrix statement was re-checked exhaustively for 13 types in a ball of Γ₀′.
     - So the whole T(2,·)-junction problem of a family reduces to one hypothesis (F1′): every Ḡ-solution is Stab₀-equivalent to one of bounded twist height (Corollary 4.7).
     - Computed: up to height 300, U₁₈ᵃ's families each have a *single* orbit signature of Ḡ-solutions, whose exact lifts are exactly the four known partners. R325's family, and C4's 39 T(2,n ≥ 11) and T(3,4) families, have no Ḡ-solution at all (to heights 500 and 100).
     - Hence, conditionally on (F1′), U₁₈ᵃ's T(2,·) junction graph is exactly the four known edges, at every length.
5. **Engines (computed).**
   - `experiments/round27_twisted_slopes.cpp` decides every twist slope of height ≤ H exactly at all lengths, and rebuilds and independently re-verifies each partner word.
   - `experiments/round27_twisted_tsearch.cpp` is a theory-free, length-bounded, T(2,·)-only streaming search. It is the memory-lean replacement for the Round 26 skeleton asked for in the mandate.
   - `experiments/round27_twisted_check.py` is an independent Python implementation.
   - `experiments/round27_twisted_gbar.cpp` finds all Ḡ-solutions per slope (exact 2-D window), their Γ₀′-orbits, and their exact χ-lifts (§4.5). For every source, the lifts reproduce the slope engine's complete partner list with identical reflections: a second, independent route.
6. **Validation (computed).**
   - **U₁₇:** the slope engine re-finds the Round 26 escape (slope (5,7), 64 letters, reflection [[19,−40],[9,−19]]) in milliseconds. It also finds a 119-letter T(2,7) partner at slope (16,7) with reflection [[1,−13],[0,−1]] ∉ D₆. This one is the image of the 64-letter partner under the family's own hidden reflection β₃ (Remark 4.4), so its reflection is a D₆-conjugate of the known one, **not** a new independent element of Ŝ(U₁₇). The theory-free length-bounded search re-finds both, and finds no other partner of U₁₇'s families up to length 500 (the slope engine finds none up to height 2000).
   - **AK(3) and C3:** all Round 25/26 escapes are re-found.
   - All 78 partner words found (one per partner slope: C4 19, U₁₈ᵃ 4, U₁₇ 6, C3 40, AK(3) 9, R325 0) were rebuilt in F and re-verified by a word-level key and a Whitehead type check, with 0 failures.
7. **U₁₈ᵃ, R325, C4 (computed).** At twist height ≤ 2000 (4,866,352 slopes per family, every slope decided exactly, all partner lengths):
   - **U₁₈ᵃ:** its two families have exactly the four known junction slopes, with reflections in G₁₂.
   - **R325:** its T(2,3) family has no T(2,·) partner at all.
   - **C4:** its 57 known families (the L_t = 150 skeleton plus the T(3,4) bridge family) have 19 partner slopes, all with reflections in D₆.
   - The theory-free length-bounded search agrees exactly: up to partner length 300 for all six sources, and up to 500 for U₁₇, U₁₈ᵃ, R325 and C4 (§7).
8. **Gap (§8).** A disproof would still need four things, none of which is done:
   - (G1) finiteness of partner slopes beyond the computed height, which by §4.5 reduces to the single hypothesis (F1′) (every ℤ/P∗ℤ/Q-solution is Stab₀-equivalent to one of bounded height);
   - (G2) T(m,·) junctions, m ≥ 3;
   - (G3) bridges through non-torus families;
   - (G4) uniformity over the infinitely many families in C4's class.

   **No disproof is claimed.**

## 1. Setting and conventions (Round 26 §1)

- F = F(x, y), with X = x⁻¹ and Y = y⁻¹. μ: Aut F → GL₂(ℤ), whose columns are the exponent vectors of σ(x) and σ(y). ker μ = Inn F (Nielsen).
- A torus family V = Fam(r̄, c) has r^{±1} ~ θ_V(x^P y^Q), with P > Q ≥ 2 coprime. It has:
  - a standard state (x^P y^Q, c_V);
  - a frame Φ_V = μ(γ_V), where γ_V maps the standard state into U's class;
  - its key: (P, Q), the necklace of the image of c_V in Ḡ = ℤ/P ∗ ℤ/Q, and χ(c_V), normalised over inversion and ι: x ↦ X, y ↦ Y.
- G = G_{P,Q} = ⟨x, y | x^P y^Q⟩. z = x^P = y^{−Q} is central, and Ḡ = G/⟨z⟩.
- χ(w) = Q e_x(w) − P e_y(w) = det(ab w, ρ₀), with ρ₀ = (P, Q). χ is a homomorphism G → ℤ with χ(z) = PQ.

**Lemma 1.1 (proved).** g ↦ (ḡ, χ(g)) is injective on G. Hence the conjugacy class of g in G is determined by the class of ḡ in Ḡ together with χ(g), and the torus key is a complete invariant of conjugacy classes of G up to inversion and ι.

*Proof.* If ḡ = 1 then g = z^k, and χ = kPQ = 0 forces k = 0. If ḡ and h̄ are conjugate, then after conjugating, g = hz^k, and equal χ forces k = 0. Conjugacy classes of ℤ/P ∗ ℤ/Q are cyclically reduced syllable sequences up to cyclic permutation, or the classes of x̄^i and ȳ^j (Serre, *Trees* I.1.3; Magnus–Karrass–Solitar §4.1). ∎

**Balanced presentations of the trivial group.** The abelianisation matrix of (x^P y^Q, c) has determinant −χ(c). So χ₀ := χ(c_V) = ±1.

**Partners, reflections, twist slopes (Round 26 Lemma 6.1).**
- A T(2,·) partner of V is a word w with w^{±1} ~ θ(xⁿy²) (θ ∈ Aut F, n odd ≥ 3) and key(w) = key(c_V). Then (x^P y^Q, w) lies in V or in ιV; the frame changes only by −I, which lies in every reference group used.
- Its hidden reflection in V's coordinates is ρ_w = μ(θ)β̄_nμ(θ)⁻¹, with β̄_n = [[1,−n],[0,−1]]. In U's coordinates it is Φ_Vρ_wΦ_V⁻¹ ∈ ±Ŝ(U) (Round 24 Prop. 5.3, Lean `hidden_mem_stab`).
- Its twist slope is u_w = ±μ(θ)(1,0), the (+1)-eigenvector of ρ_w, well defined up to sign.

## 2. Twist slopes

**Lemma 2.1 (twist basis; proved; Lean `twist_torus` for (b)).** Let u ∈ ℤ² be primitive, p ∈ F primitive with ab(p) = u, and q with (p, q) a basis.
- (a) Every T(2,·) word of twist slope ±u is conjugate to w_{a,b} = p^a q p^{−b} q or to its inverse, for some a, b ∈ ℤ with |a + b| = n.
- (b) w_{a,b} = θ_b(x^{a+b}y²) for θ_b: x ↦ p, y ↦ p^{−b}q, with μ(θ_b) = [u | ab q − bu].

*Proof.*
- (b) θ_b(x^{a+b}y²) = p^{a+b}(p^{−b}q)² = p^a q p^{−b} q. (Lean `twist_torus`: θ = θ₀∘φ_b for every automorphism θ₀ and all integers a, b with a + b = n ∈ ℕ.)
- (a), step 1. Let w^{±1} ~ θ(xⁿy²). Replacing p by p⁻¹ if necessary (w_{a,b}(p⁻¹, q) = w_{−a,−b}(p, q)), we may assume μ(θ)(1,0) = u.
- Step 2: θ(x) is conjugate to p. Let θ₀ = (x ↦ p, y ↦ q). Then μ(θ₀)⁻¹μ(θ) fixes (1,0), so it equals [[1,s],[0,±1]] = μ(α) with α: x ↦ x, y ↦ x^s y^{±1}. By Nielsen (ker μ = Inn), θ₀⁻¹θ = ι_g α for some g, so θ(x) = θ₀(gxg⁻¹) is conjugate to p.
- Step 3. After an inner automorphism, θ(x) = p. The same argument applied to a basis (x, v) shows v = x^i y^{±1} x^j, so θ(y) = p^i q^{±1} p^j.
- Step 4. Then θ(xⁿy²) is conjugate to p^{n+i+j} q^{±1} p^{i+j} q^{±1}.
  - With sign +, this is w_{a,b} with a = n+i+j, b = −(i+j) and a + b = n.
  - With sign −, its inverse is conjugate to p^{−(n+i+j)} q p^{−(i+j)} q = w_{a,b} with a + b = −n. ∎

So the set of T(2,·) words of slope u does not depend on the complement q; changing q re-indexes (a, b).

**Theorem 2.2 (reflection by slope; proved; Lean `matOf_twist_hidden`, `matOf_twist_hidden_eq`, `chi_twist`).** Let V be a torus family of type (P, Q) with χ₀ = ±1. Let w = w_{a,b} be a T(2,·) partner of V of twist slope u, with p, q as in Lemma 2.1, and put t = a − b and v = ab(w).
- (a) v = tu + 2ab(q), and χ(w) = tχ(u) + 2χ(q) = εχ₀ for some ε ∈ {±1}. Hence χ(u) and t are odd, and **t = (εχ₀ − 2χ(q))/χ(u) is determined by (u, q, ε)**.
- (b) ρ_w = M[[1,−t],[0,−1]]M⁻¹ with M = [u | ab q]. So the T(2,·) partners of V of slope ±u have at most two reflections, R(u,+1) and R(u,−1), whatever their lengths.
- (c) (Abelian normal form.) det(v, ρ₀) = χ(v) = ±1, so B = [v | ρ₀] ∈ GL₂(ℤ). Moreover ρ_w = B[[−1,k],[0,1]]B⁻¹ with k = −det(u,q)χ(u) odd, and u = ±(kv + 2ρ₀). So ρ_w fixes u, negates v, and maps ρ₀ to ρ₀ + kv.

*Proof.*
- (a) Abelianise. The key records χ, and inversion and ι change its sign (reversal keeps it), so equal keys force χ(w) = ±χ₀ = ±1. The parities follow, since εχ₀ − 2χ(q) is odd.
- (b) μ(θ_b) = M[[1,−b],[0,1]], and [[1,−b],[0,1]]β̄_n[[1,b],[0,1]] = [[1, 2b−n],[0,−1]] = [[1, b−a],[0,−1]]. Inversion and conjugation change θ_b only by the stabiliser {id, ι, β_n, ιβ_n}·Inn of xⁿy² (Round 26 §1.2), whose matrices ±I, ±β̄_n commute with β̄_n. (Lean: `matOf_twist_hidden` proves matOf(θβ_nθ⁻¹) = matOf θ₀ · (1, b−a, 0, −1) · matOf θ₀⁻¹; `matOf_twist_hidden_eq` states the independence of n.)
- (c) ρ_w u = u and ρ_w v = −v by (b). Write ρ₀ = αu + βv. Then χ(u) = det(u, ρ₀) = β det(u, v) = 2β det(u, q), so ρ_wρ₀ = ρ₀ − 2βv = ρ₀ + kv. In the basis (v, ρ₀) this is [[−1,k],[0,1]]. A primitive u fixed by it satisfies u = ±(kv + 2ρ₀), since k is odd. ∎

Example (C4's x⁸y⁵, u = (1,0), t = 3): v = (3,2), χ(v) = −1, k = −5, and B[[−1,−5],[0,1]]B⁻¹ = [[1,−3],[0,−1]], as in Round 26 Theorem 3.3.

**Corollary 2.3 (condition (J) slope by slope).** V has a T(2,·) partner with a wrong reflection iff there are a slope u and a sign ε such that:
- (i) t(u, ε) ∈ ℤ;
- (ii) some a gives a partner w_{a,a−t};
- (iii) Φ_V R(u,ε) Φ_V⁻¹ ∉ ±D.

(iii) is a 2×2 matrix test. (ii) is decided exactly in §3, uniformly in the length.

*Remarks.*
- (1) **Abelian admissibility.** (i) holds iff u ≡ ±2ρ₀ (mod χ(u)ℤ²), by Cramer: det(u,q)ρ₀ = χ(u)q − χ(q)u. Equivalently, the χ-integral slopes are u = ±(kv + 2ρ₀) with χ(v) = ±1 and k odd. For each sign this is a two-parameter family (v ∈ v₀ + ℤρ₀, k odd). Computed counts up to height 2000 are 6,655 and 3,410 for U₁₈ᵃ's families.
- (2) Progression-type partners (Round 26 Prop. 6.3) are the case u = ±(1,0), ±(0,1); Round 26's parity Lemma 6.4 is (a) at those slopes.
- (3) **A long partner can carry a new reflection only through a new twist slope.** U₁₇'s escape appears first at length 64 because its slope (5,7) is far from the slopes (4,3) and (5,3) of the short partners. The reflection at a slope is fixed before any partner there has been found.

## 3. Exact decision at one slope, at all lengths

Fix V, a slope u and a sign ε with t ∈ ℤ. Let ḡ and h̄ be the images in Ḡ of p = c(u) and q. Write ḡ = κγκ⁻¹ with γ cyclically reduced, and η = κ⁻¹h̄κ. Then w̄_{a,a−t} is conjugate to the cyclic word

  W(a) = γ^a · η · γ^{t−a} · η.

By Lemma 1.1, w_{a,a−t} is a partner iff the cyclic reduction of W(a) has the family's necklace; χ = εχ₀ holds by construction. Write 2ℓ for the cyclically reduced length of c̄_V.

**Proposition 3.1 (elliptic slopes; proved).** If |γ| ≤ 1, then γ has finite order m. The set A(u,ε) of good a is a union of residue classes mod m, found by testing a = 0, …, m−1, and all its partners have reflection R(u,ε).
- In the data there are 0–4 elliptic χ-integral slopes per family.
- They carry the Round 26 progressions, e.g. x⁸y⁵ at u = (1,0), m = 8, a ≡ 4, 7 (mod 8): Round 26 Theorem 3.3, re-found.

**Theorem 3.2 (hyperbolic slopes: finite exact window; proved).** Let L = |γ| ≥ 2. Reduce W(a) by the stack algorithm, followed by cyclic end reduction.
- Call a syllable of a γ-block *untouched* if it survives and is never merged.
- Suppose a > 0 > t − a, and both γ-blocks keep ≥ L + 2 untouched syllables.
- Then W(a+1) reduces to the reduced word of W(a) with one untouched period of γ inserted in block 0 and one untouched period of γ⁻¹ inserted in block 2.

So |W(a+1)|_red = |W(a)|_red + 2L and the hypothesis persists. The same holds for a < 0 < t − a and a ↦ a − 1. Hence once the hypothesis holds in a direction and |W(a)|_red > 2ℓ, there is no partner further out in that direction, and A(u,ε) is finite and computed exactly.

*Proof.*
- Step 1: the untouched syllables of a block form one run J. The block is reduced, so the stack algorithm touches it only at its ends, and cyclic end reduction acts only at the two ends of the stack.
- Step 2: a period boundary inside J. |J| ≥ L + 2, and any L consecutive integers contain a multiple of L. So J contains consecutive syllables s_j, s_{j+1} at positions kL − 1 and kL of block 0. They are γ's last and first syllables, of different factors.
- Step 3: the stack algorithm on W(a+1), which is W(a) with γ inserted between s_j and s_{j+1}.
  - Up to s_j it acts as on W(a). s_j is untouched in W(a), so it sits on top of the stack.
  - γ is pushed unchanged: it alternates, and its first syllable differs in factor from s_j. Then s_{j+1} is pushed onto γ's last syllable, of a different factor.
  - In W(a), the processing after s_{j+1} never touched s_{j+1}. The algorithm reads only the top of the stack, and a merge with s_{j+1} is excluded, so it never inspected anything below s_{j+1}. It runs identically.
- Step 4: cyclic end reduction compares only the current bottom and top entries. In W(a) it stopped without touching s_j or s_{j+1}. The entries outside [s_j, s_{j+1}] are unchanged, so it stops at the same point.
- Step 5. The same argument with γ⁻¹ applies to block 2, which is (γ⁻¹)^{|t−a|}. Since a > 0 > t − a, the step a ↦ a+1 lengthens both blocks by one period.
- Step 6. Cyclically reduced length in a free product is a conjugacy invariant, unchanged by inversion and ι. So no a beyond the stopping point has the right length. ∎

*Remarks.*
- The engine caps a scan at 200,000 steps, but the largest window ever needed was 9 steps. No slope was left undecided in any run.
- Partners at one slope have lengths growing linearly in |a|, and beyond the window there are none. This is where "all lengths" comes from.

**Completeness of the slope enumeration.**
- Slopes are taken up to sign: (1,0), (0,1), and the coprime (a, b) with a ≥ 1, b ≠ 0, max(|a|,|b|) ≤ H.
- The positive quadrant is enumerated by the Stern–Brocot tree, with p = c(a,b) the Christoffel word and q = c(left Farey parent), so (p, q) is a basis. The fourth quadrant is its image under y ↦ Y.
- Pruning at max(a, b) > H is safe, because children dominate their parents componentwise.
- The number of slopes visited for H = 2000, 4,866,352, equals 2 + 2(2Φ(2000) − 1) with Φ(2000) = Σ_{k≤2000} φ(k) = 1,216,588 (computed). So every slope of height ≤ H is decided exactly once.

## 4. Stab(π̄)-equivariance and the finiteness problem

Let K = ker(F → Ḡ) = ⟨⟨x^P, y^Q⟩⟩, Stab(π̄) = {σ ∈ Aut F : σ(x) ∈ xK, σ(y) ∈ yK} and Γ = μ(Stab π̄).
- Γ contains A = [[1,P],[0,1]] (y ↦ yx^P) and B = [[1,0],[Q,1]] (x ↦ xy^Q).
- If Q = 2, Γ also contains diag(1,−1) (y ↦ Y), and if P = 2 it contains diag(−1,1).
- An automorphism of F that induces an inner automorphism of Ḡ lies in Inn(F)·Stab(π̄).

**Theorem 4.1 (proved; the χ-identity of (a) Lean `chi_congr`, `chi_A`, `chi_B`, `chi_S`).**
- (a) Every M ∈ Γ has the form [[1+Pi, Pj],[Qk, 1+Ql]]. Moreover χ(Mv) = χ(v) + PQ·δ_M(v) with δ_M(v) = (i−k)v₁ + (j−l)v₂, and δ is a cocycle: δ_{MM′}(v) = δ_M(M′v) + δ_{M′}(v). In particular χ mod PQ is Γ-invariant.
- (b) Let w be a T(2,·) partner of V, v = ab(w), and σ ∈ Stab(π̄). Then σ(w) is a T(2,·) word with the same image in Ḡ. It is a partner of V iff δ_{μ(σ)}(v) = 0, and then σ(w) = w in G_{P,Q}. Its twist slope is μ(σ)u_w and its reflection μ(σ)ρ_wμ(σ)⁻¹.
- (c) (Cusp criterion.) Suppose some σ ∈ Stab(π̄) of infinite order has μ(σ)v = v and μ(σ)u_w ≠ ±u_w. Then V has infinitely many partner slopes with pairwise distinct reflections, all in Φ_V⁻¹Ŝ(U)Φ_V, so Ŝ(U) is infinite.

*Proof.*
- (a) ab(K) = Pℤ × Qℤ gives the congruences. The χ formula is a direct expansion, and the cocycle identity follows from χ(MM′v) − χ(v) = [χ(M(M′v)) − χ(M′v)] + [χ(M′v) − χ(v)].
- (b) σ(w) = (σθ)(xⁿy²), and σ̄ = id. By (a), χ(σw) ≡ χ(w) mod PQ, and PQ ≥ 6, so χ(σw) = ±χ₀ iff δ = 0. Equal Ḡ-images and equal χ give σ(w) = w in G (Lemma 1.1). The slope and reflection statements follow by functoriality of μ.
- (c) δ vanishes along the powers of μ(σ), so every σ^k(w) is a partner. An infinite-order element of GL₂(ℤ) fixing a primitive v is ± a transvection along v, so the slopes μ(σ)^k u_w are pairwise non-parallel. ∎

**Remark 4.4 (pairing by the family's own hidden reflection; proved; computed).** Let V be a T(2,P) family (Q = 2).
- Its own hidden reflection β_P (x ↦ x, y ↦ y⁻¹x^{−P}) lies in Stab(π̄), because y⁻¹ ≡ y mod K. It even acts as the identity on G_{P,2} (Lean `betaN_frozen`), so δ ≡ 0.
- Hence, by Theorem 4.1(b), the partner slopes of V come in pairs u ↔ β̄_P u (up to sign), with reflections conjugate by β̄_P. Since Φ_Vβ̄_PΦ_V⁻¹ ∈ Ŝ(U), the two members of a pair are both in or both outside any reference group containing the family's hidden reflection.
- Every computed partner-slope set of a T(2,·) family is a union of such pairs:
  - U₁₇: {(4,3),(5,3)} and {(5,7),(16,7)} (P = 3); {(10,3),(11,3)} (P = 7);
  - U₁₈ᵃ: {(2,1),(3,1)} (P = 5); {(3,1),(6,1)} (P = 9);
  - C4: {(1,1),(4,1)} and {(2,1),(3,1)} (P = 5).
- In particular U₁₇'s 119-letter partner at (16,7) is the β₃-image of the 64-letter escape (§6.1).
- For Q ≥ 3 this argument is not available: diag(1,−1) violates the congruence of Theorem 4.1(a), since −1 ≢ 1 mod Q. Consistently, each C4 T(5,·) family has a single partner slope (computed).

**Computation 4.2′ (Γ in a ball; computed).** `experiments/round27_twisted_gamma.py` enumerates every congruence matrix M (as in (a), det ±1, ‖M‖∞ ≤ N). It decides M ∈ Γ by building one automorphism σ₀ with μ(σ₀) = M and testing whether (σ₀(x), σ₀(y)) is *simultaneously* conjugate to (x̄, ȳ) in Ḡ. It compares the result with the elements of Γ₀′ = ⟨A, B⟩ (extended by the sign changes above) in the same ball.

For N = 200, the two sets coincide for every type tested:

| (P,Q) | (3,2) | (5,2) | (7,2) | (9,2) | (4,3) | (5,3) | (8,5) | (7,5) |
|---|---|---|---|---|---|---|---|---|
| congruence candidates | 32,698 | 11,134 | 5,738 | 4,014 | 8,141 | 4,211 | 747 | 743 |
| in Γ = in Γ₀′ | 8,210 | 2,778 | 1,678 | 1,226 | 887 | 649 | 209 | 225 |

**Conjecture 4.2.** Γ = Γ₀′ for all coprime P > Q ≥ 2.

For PQ > 4, Γ₀ = ⟨A, B⟩ is a free Fuchsian group of the second kind:
- AB⁻¹ has trace 2 − PQ, so it is hyperbolic;
- its cusps are the two orbits Γ₀·(1,0), with χ ≡ Q, and Γ₀·(0,1), with χ ≡ −P (mod PQ);
- its limit set is a Cantor set.

**Theorem 4.3 (conditional on Conjecture 4.2; proved under it).** Let w be a T(2,·) partner of a family of type (P, Q) with PQ > 4. Then only finitely many σ(w), σ ∈ Stab(π̄), are partners of V. In other words, (F2) below holds.

*Proof.*
- By Theorem 4.1(b), the partners among the σ(w) correspond to M ∈ Γ with χ(Mv) = χ(v). Since χ(Mv) = det(M)·det(v, M⁻¹ρ₀), these are the M with M⁻¹ρ₀ on the two lines det(v, ·) = ±1.
- Suppose there are infinitely many. Stab_Γ(ρ₀) is finite, because ρ₀ is not a cusp (χ(ρ₀) = 0 ≢ ±Q, ±P mod PQ). So infinitely many distinct primitive orbit points lie on those lines. Their directions accumulate at [v], so [v] lies in the limit set Λ(Γ): orbits of the domain of discontinuity accumulate only on Λ, and [ρ₀] ∉ Λ.
- But Γ₀′ is finitely generated, hence geometrically finite. For a geometrically finite subgroup of GL₂(ℤ), rational limit points are parabolic fixed points: the SL₂(ℤ)-orbit of a point of ℍ² stays outside a fixed horoball at each rational cusp, so a rational point cannot be a conical limit point.
- Under Conjecture 4.2 the parabolic fixed points are Γ·(1,0) ∪ Γ·(0,1), with χ ≡ ±Q, ±P mod PQ. They cannot contain v, since χ(v) = ±1, a contradiction. ∎

**The finiteness problem.** By Theorem 4.1(b), the partner condition splits into a Ḡ-part, constant on Γ-orbits of slopes, and the χ-condition. So the set of partner slopes of V is finite iff both of the following hold:
- **(F1)** only finitely many Γ-orbits of slopes admit a Ḡ-solution (some (a,b) with p̄^a q̄ p̄^{−b} q̄ ~ c̄);
- **(F2)** each Ḡ-solution has only finitely many χ-lifts.

(F2) follows from Conjecture 4.2 (Theorem 4.3). (F1) is **open**.
- A plausible route: a Ḡ-solution forces heavy cancellation in γ^a η γ^{t−a} η.
- Two conjugates of γ whose axes in the Bass–Serre tree overlap in more than 2L commute, and in Ḡ = ⟨ḡ, h̄⟩ that is impossible. This bounds the cancellation at each junction by 2L.
- But |η| grows with the slope as well, so this does not yet bound |γ|.

Under Conjecture 4.2, (F1) is a statement about the fundamental domain of Γ₀′ on slopes. The non-cusp orbits are represented by slopes u with |u₁| < (P/2)|u₂| and |u₂| < (Q/2)|u₁|, roughly. For those, c(u) maps to a reduced word of length about 2 min(|u₁|,|u₂|).

### 4.5 Ḡ-solutions, Stab₀-orbits and exact χ-lifts

This subsection splits the partner problem into its ℤ/P∗ℤ/Q-part and its χ-part, and solves the χ-part exactly.

Definitions:
- Stab₀ ⊆ Stab(π̄) is the subgroup generated by α_A: y ↦ yx^P, α_B: x ↦ xy^Q and, if Q = 2, α_S: y ↦ Y. So μ(Stab₀) = Γ₀′.
- A **Ḡ-solution** of V is a T(2,n) word w (n odd ≥ 3) whose image in Ḡ is conjugate to the image of c_V^{±1} or ι(c_V)^{±1}. Partners are the Ḡ-solutions whose full key matches.
- For a Ḡ-solution, ab(w) mod (P,Q) is that of ±c_V, so χ(w) = εχ₀ + mPQ for an integer m, the *χ-defect*. Partners have m = 0 (for an admissible sign ε).
- By Theorem 4.1, σ ∈ Stab₀ maps a Ḡ-solution w to a Ḡ-solution σ(w), with slope μ(σ)u_w, abelianisation μ(σ)v and χ(σw) = χ(μ(σ)v).
- On directions [z] ∈ P¹(ℝ), with r = z₁/z₂, put F = {2/Q ≤ |r| ≤ P/2}, Y_A = {|r| ≥ P/2} and Y_B = {|r| ≤ 2/Q}.

**Lemma 4.5 (ping-pong; proved).** Let PQ > 4.
- (a) A^k (k ≠ 0) maps F ∪ Y_B into Y_A, and the interior of Y_B into the interior of Y_A. B^k (k ≠ 0) maps F ∪ Y_A into Y_B, and the interior of Y_A into the interior of Y_B. S preserves F, Y_A and Y_B. Hence every N ∈ ⟨A,B⟩ ∖ {I} maps F into Y_A ∪ Y_B, which meets F only in its four boundary directions.
- (b) (Reduction.) If |z₁| > (P/2)|z₂|, replace z by A^{−k}z; if |z₂| > (Q/2)|z₁|, replace z by B^{−k}z (k the nearest integer to z₁/(Pz₂), resp. z₂/(Qz₁)). Each step strictly lowers max(|z₁|,|z₂|). So the process stops with [z] ∈ F or at a cusp, and yields G ∈ ⟨A,B⟩ with [Gz] ∈ F.
- (c) Stab_{Γ₀′}(±ρ₀) is {I} if Q ≥ 3 and {I, β̄_P} if Q = 2, where β̄_P = AS = [[1,−P],[0,−1]].

*Proof.*
- (a) If |r| ≤ P/2 then |r + kP| ≥ |k|P − P/2 ≥ P/2. If |r| < 2/Q then |r + kP| > P − 2/Q > P/2. The B-statements are the same in the coordinate 1/r, with Q in place of P; they use P/2 > 2/Q, i.e. PQ > 4. A reduced word N = g₁⋯g_k then maps F into the ping-pong set of g₁.
- (b) In the first case the new first coordinate has absolute value ≤ (P/2)|z₂| < |z₁|, and |z₂| < |z₁|. The second case is symmetric.
- (c) For Q ≥ 3, [ρ₀] = P/Q is interior to F, so by (a) only I fixes it. For Q = 2, [ρ₀] = P/2 lies on the boundary.
  - Suppose N = g₁⋯g_k ∈ ⟨A,B⟩ ∖ {I} fixes P/2. Applying (a) to N and to N⁻¹ shows that g₁ and g_k are powers of A.
  - If k = 1, A^j(P/2) ≠ P/2. Otherwise k ≥ 3, g_k = A^j and g_{k−1} = B^i with i, j ≠ 0.
    - If j ≠ −1, then g_k(P/2) = (j + 1/2)P has |r| ≥ 3P/2, which is interior to Y_A, and B^i maps it into the interior of Y_B.
    - If j = −1, then g_k(P/2) = −P/2, and B^i maps it to the direction with 1/r = −2/P + 2i. Since |1/r| ≥ 2 − 2/P > 1 = Q/2, this is again interior to Y_B.
    - From there the strict statements of (a) keep every later image interior to the next ping-pong set. So N(P/2) is interior to Y_A, a contradiction.
  - Hence the stabiliser lies in {I} ∪ ⟨A,B⟩S. Since S(P/2) = −P/2 and A(−P/2) = P/2, it is {I, AS}. ∎

**Theorem 4.6 (χ-lifts inside a Stab₀-orbit; proved; integer steps Lean `prim_ne_zero`, `step4_interior`, `boundary_only_P3`, `caseb_P3`; matrix statement re-checked exhaustively in a ball, see the remarks).** Let w be a Ḡ-solution of V (type (P,Q), PQ > 4) with v = ab(w). Let G be as in Lemma 4.5(b), so v₀ := Gv has [v₀] ∈ F. Then for σ ∈ Stab₀, σ(w) can be a partner of V only if

  μ(σ) = s⁻¹ N₀⁻¹ G, with N₀ ∈ 𝒩 and s ∈ 𝒮,

where:
- 𝒩 = 𝒮 = {I} if Q ≥ 3;
- 𝒩 = {I, S, τ, B⁻¹} and 𝒮 = {I, β̄_P} if Q = 2, with τ = SB⁻¹ = [[1,0],[2,−1]] (the reflection fixing (1,1)).

So the Stab₀-orbit of a Ḡ-solution contains at most one partner slope if Q ≥ 3 and at most four if Q = 2 (in each case of the proof only two values of N₀ occur). Testing χ on the candidates lists them exactly, at every height and length.

*Proof.*
1. Put M = μ(σ). σ(w) is a partner iff χ(Mv) = εχ₀ with an admissible sign. Now χ(Mv) = det(Mv, ρ₀) = det M · det(v, M⁻¹ρ₀). With z₀ = GM⁻¹ρ₀ ∈ Γ₀′ρ₀, a partner requires |det(v₀, z₀)| = 1.
2. χ mod PQ is Γ₀′-invariant, since A, B and S have the congruence form of Theorem 4.1(a). So χ(z₀) ≡ χ(ρ₀) = 0 (mod PQ), i.e. P | z₀,₁ and Q | z₀,₂. Also z₀ is primitive. Likewise χ(v₀) ≡ χ(v) ≡ ±χ₀ (mod PQ) is prime to P and Q.
3. Write GM⁻¹ = N′ or N′S with N′ ∈ ⟨A,B⟩. Both [ρ₀] and [Sρ₀] lie in F. If N′ ≠ I, Lemma 4.5(a) puts [z₀] in Y_A ∪ Y_B. Otherwise z₀ ∈ {ρ₀, Sρ₀} (Sρ₀ only if Q = 2).
4. (a) *[v₀] interior to F.*
   - Suppose [z₀] ∈ Y_A ∪ Y_B. The shortest arc of P¹(ℝ) from [v₀] to [z₀] leaves F through a boundary direction b ∈ {(P,±2), (2,±Q)}. So sin∠(v₀,z₀) ≥ |det(v₀,b)|/(|v₀||b|) ≥ 1/(|v₀||b|).
   - Then 1 = |det(v₀,z₀)| ≥ |z₀|/|b| gives |z₀| ≤ √(P²+4).
   - With step 2, z₀ = (Pa, Qb′) is primitive with P²a² + Q²b′² ≤ P² + 4. This forces Q = 2 and z₀ = ±(P, ±2) ∈ {±ρ₀, ±Sρ₀} (Lean `prim_ne_zero`, `step4_interior`).
   - So z₀ ∈ ±𝒩′ρ₀ with 𝒩′ = {I, S}.
5. (b) *[v₀] on the boundary of F.* By step 2, the boundary directions (P, ±2) and (2, ±Q) are excluded except when Q = 2 and [v₀] = [1 : ε′], ε′ = ±1 (χ(1, ε′) = 2 − ε′P). Moreover 2 ∓ P ≡ ±1 (mod 2P) forces P = 3 (Lean `boundary_only_P3`), so this case occurs only for type (3,2); the estimate below is written for general P anyway. Take ε′ = +1; the case ε′ = −1 is its image under S.
   - |det(v₀, z₀)| = 1 forces v₀ = ±(1,1).
   - Put F⁺ = {1 ≤ r ≤ P/2}. It is a fundamental domain for Γ₀′ (S swaps the two halves of F). By step 3 and the argument of Lemma 4.5(c), the only orbit direction in F⁺ is [ρ₀]: r = 1 is not an orbit direction, because z = λ(1,1) has χ = λ(2 − P), which is ≡ 0 mod 2P only if 2P | λ.
   - Hence the orbit directions in the interval J = F⁺ ∪ τF⁺ = [P/(2P−2), P/2], which contains [v₀] in its interior, are exactly [ρ₀] and [τρ₀].
   - For an orbit point outside J, the argument of (a) with the endpoints b₁ = (P,2) and b₂ = τb₁ = (P, 2P−2) gives |z₀| ≤ max|b_i|/(P−2) = √(5P²−8P+4)/(P−2), since |det((1,1), b_i)| = P − 2.
   - For P ≥ 5 this bound is below √(P²+4) = min{|z| : z = (Pa, 2b′) primitive}. For P = 3 it equals 5, and the only primitive (3a, 2b′) of norm ≤ 5 with |det((1,1), z)| = 1 are ±(3,2) = ±ρ₀ and ±(3,4) = ±τρ₀ (Lean `caseb_P3`).
   - So z₀ ∈ ±{ρ₀, τρ₀}, and for ε′ = −1, z₀ ∈ ±{Sρ₀, Sτρ₀} (Sτ = B⁻¹).
6. In all cases GM⁻¹ρ₀ = ±N₀ρ₀ with N₀ ∈ 𝒩. So N₀⁻¹GM⁻¹ ∈ Stab_{Γ₀′}(±ρ₀) = 𝒮 (Lemma 4.5(c)), and M = s⁻¹N₀⁻¹G. ∎

Remarks:
- For Q ≥ 3, [v₀] is always interior: the boundary vectors have χ divisible by P or Q (by P/2 if P is even).
- For Q = 2 the boundary case occurs only for P = 3: χ(1, ±1) = 2 ∓ P ≡ ±1 (mod 2P) forces P = 3. It does occur there. All Ḡ-solutions of the T(2,3) families of U₁₇ and AK(3), and 24 of those of C3's first T(2,3) family, reduce to v₀ = ±(1, ±1). Case (b) of the proof covers them.
- The engine counts boundary cases and tests all candidates in 𝒩 × 𝒮.
- **Second check (computed; `experiments/round27_twisted_thm46_check.py`, independent Python code).** Theorem 4.6 is a statement about Γ₀′ acting on ℤ². The script verifies it exhaustively:
  - for 13 types: (3,2), (5,2), (7,2), (9,2), (11,2), (21,2), (4,3), (5,3), (7,3), (11,4), (7,5), (8,5), (17,5);
  - for every M ∈ Γ₀′ with ‖M‖∞ ≤ 300, found by a BFS that is complete by the ping-pong argument (its ball sizes at N = 200 reproduce Computation 4.2′);
  - and for every primitive v with |v_i| ≤ 120 and χ(v) ≡ ±1 (mod PQ).
  - All 37,218 pairs (M, v) with |χ(Mv)| = 1 have M = s⁻¹N₀⁻¹G with N₀ ∈ 𝒩 and s ∈ 𝒮. Boundary-reduced v occur only for type (3,2) (4,788 of them). Output: `results/round27_twisted_thm46_check_N300_V120.txt` (3 s).

**Corollary 4.7 (conditional).** Suppose **(F1′)**: every Ḡ-solution of V is Stab₀-equivalent, up to conjugacy and inversion, to a Ḡ-solution of height ≤ H₀.

Then the partners of V are exactly the χ-lifts (Theorem 4.6) of its Ḡ-solutions of height ≤ H₀. In particular V has finitely many partner slopes, and they are computable.

*Proof.*
- A partner is a Ḡ-solution. By (F1′) it is σ(w) for a Ḡ-solution w of height ≤ H₀ and some σ ∈ Stab₀, i.e. a χ-lift of w. Conversely, every χ-lift is a partner.
- Finiteness. There are finitely many slopes of height ≤ H₀. At a hyperbolic slope the Ḡ-solutions are finitely many: the window of Theorem 3.2 uses only the Ḡ-condition.
- At an elliptic slope u (p̄ of finite order m) they form finitely many classes of (a, b) mod m. Within a class, v runs through v₀ + kmu, k ∈ ℤ.
- The stabiliser of u in Γ₀′ contains a parabolic T = μ(ψ), ψ ∈ Stab₀ (a conjugate of A or B). ψ maps Ḡ-solutions at slope u to Ḡ-solutions at slope u, and T fixes no v ∦ u. So some power of ψ maps each class to itself and shifts k by a nonzero constant, and each class meets only finitely many Stab₀-orbits.
- Each Stab₀-orbit contains at most 4 partner slopes (Theorem 4.6). ∎

(F1′) replaces (F1)+(F2) and Conjecture 4.2: Theorem 4.6 solves the χ-part exactly, so only the ℤ/P∗ℤ/Q-part remains.

**Computation 4.8 (computed; `experiments/round27_twisted_gbar.cpp`).** For every slope of height ≤ H, the engine finds **all** Ḡ-solutions.
- The search over (A,B) ∈ ℤ² is exact by the one-block form of Theorem 3.2. Find K such that at the four corners (±K, ±K) both γ-blocks keep ≥ L+2 untouched syllables and the length exceeds |c̄|; then exact one-dimensional scans in A (for |B| ≤ K) and in B (for |A| ≤ K) cover ℤ².
- The engine reduces each slope modulo Γ₀′ (Lemma 4.5(b), plus the boundary identifications and |r| for Q = 2), and records the *orbit signature* (Gu, Gv), a Stab₀-invariant.
- It computes the exact χ-lifts of Theorem 4.6.
- At elliptic slopes (|γ| = 1; they occur only in cusp orbits here) the Ḡ-solutions form residue classes of (A, B) mod m. The engine keeps one representative per class, of χ-defect 0 when one exists, so for cusp orbits the lift statement covers these representatives only. U₁₈ᵃ's, U₁₇'s and R325's orbits contain no elliptic slope.
- `experiments/round27_twisted_gbar_compare.py` compares the lifted partners (slope and source reflection) with the slope engine's list.

| source | H | families with Ḡ-solutions | Γ₀′-orbits of Ḡ-solution slopes per family | χ-lifts vs slope engine (H = 2000; AK(3): 60; C3: 40) |
|---|---|---|---|---|
| U₁₈ᵃ | 100; 300 | 2 of 2 | 1, 1 (one orbit signature each, at both heights) | 4/4 identical, none new |
| U₁₇ | 100 | 2 of 2 | 1, 1 (T(2,3): two signatures) | 6/6 identical, none new |
| R325 | 200; 500 | **0** of 1 | — (no Ḡ-solution at all; 304,464 slopes at H = 500) | 0/0 |
| C4 | 50; 100 | 17 of 57 (at both heights) | f0: 2; f1 and every T(5,·) family: 1 (orbit signatures: 2 for f0, f1 and T(5,8), 1 otherwise); the 39 T(2,n≥11) families and T(3,4): **no Ḡ-solution** | 19/19 identical, none new |
| AK(3) | 30 | 4 of 4 | 1 each (signatures 1, 1, 1, 2) | 9/9 identical |
| C3 | 20 | 33 of 53 | 1 (31 families) or 2 (2 families); signatures ≤ 4 | 40/40 identical |

Notes on the table:
- *Second, independent route to the partner lists.* For every source, the exact χ-lifts of the Ḡ-solutions of small height reproduce the slope engine's complete partner list (H = 2000; AK(3) H = 60, C3 H = 40), with identical reflections. They produce no partner outside it. This route goes through Γ₀′-translation, not slope-by-slope decision.
- **U₁₈ᵃ.** Up to height 300, every Ḡ-solution of each family has the same orbit signature (T(2,5): 6,344 solutions at 3,172 slopes; T(2,9): 1,952 at 976; up to height 100: 1,236 at 618 and 452 at 226). By Theorem 4.6, the Stab₀-orbit of each of them contains exactly the two known partners of its family, at every height.
  - **Hence (conditional, Corollary 4.7):** if (F1′) holds with some H₀ ≤ 300, U₁₈ᵃ's two families have exactly the four known T(2,·) partners, at all lengths and slopes, all with reflections in G₁₂.
- **U₁₇, T(2,3) family.** There are two signature classes. One lifts to the two partners with reflections in D₆, (4,3) and (5,3). The other lifts to the escape (5,7) and its β₃-image (16,7). So the escape is visible as a second class of ℤ/3∗ℤ/2-solutions.
- **R325, and C4's T(2,n ≥ 11) and T(3,4) families.** They have no Ḡ-solution at all in the range. That is, no T(2,·) word of twist height ≤ 500 (resp. ≤ 100), of any length, is conjugate in ℤ/P∗ℤ/Q to the partner class. If this holds at all heights, these families have **no T(2,·) junction at all**.
  - For R325, Ḡ = ℤ/3∗ℤ/2 ≅ PSL₂(ℤ), and x̄ȳ, x̄²ȳ are parabolic. Under x ↦ [[0,−1],[1,1]], y ↦ [[0,−1],[1,0]] they map to R⁻¹ and L⁻¹ (L = [[1,1],[0,1]], R = [[1,0],[1,1]], up to sign). The partner class is the cyclic word (x̄ȳ)⁴(x̄²ȳ)(x̄ȳ)(x̄²ȳ)³(x̄ȳ)(x̄²ȳ), read off the necklace of the torus key. It is the inverse of the hyperbolic class of the positive word LRL³RLR⁴, of |trace| 82.
  - An SL₂(𝔽_ℓ) character test (`experiments/round27_twisted_trace.py`, ℓ ≤ 43) finds no obstruction for R325. Traces of T(2,n) words fill 𝔽_ℓ.
  - Nor does the integer trace (`experiments/round27_twisted_trace_int.py`, `results/round27_twisted_trace_int_B1000.txt`). For x ↦ [[0,−1],[1,1]], y ↦ [[0,−1],[1,0]] (which kills x³y²), tr(θ(x)ⁿθ(y)²) = U_{n−1}(a)(bc−a) − U_{n−2}(a)(b²−2) over the Aut(F₂)-orbit of the character (a,b,c) = (1,0,−2). The value ±82 already occurs for n = 3 at (a,b,c) = (−4,−2,5). Trace does not separate conjugacy classes of PSL₂(ℤ), so this is no contradiction with the scan. The controls (U₁₇, AK(3), C3), which do have partners, also have hits.

## 5. Engines

| file | what | independence |
|---|---|---|
| `experiments/round27_twisted_slopes.cpp` | Slope engine (§2–3): all slopes of height ≤ H, exact decision, reflections in standard and source coordinates. `--verify`: every partner found is rebuilt as a word of F and re-checked by a word-level torus key (literal port of Round 26 `torus_inv`) and by its torus type via Whitehead reduction. | Two keys per hit (normal-form and word-level); type check independent of the theory |
| `experiments/round27_twisted_tsearch.cpp` | Length-bounded, T(2,·)-only, streaming search. All T(2,n) cyclic words of length ≤ L are enumerated by BFS in each Aut-orbit (complete by peak reduction), one orbit at a time; each carries μ(θ). Keys are compared and reflections computed **directly** as Φμ(θ)β̄_nμ(θ)⁻¹Φ⁻¹. | Uses no theory of this report |
| `experiments/round27_twisted_check.py` | Python second implementation. `slopes`: Euclid bases (not Christoffel), Round 26's Python key, brute-force a-window. `enum`: BFS. `compare`: slope classes and reflections between outputs. | Python key from `round26_families_progression_check.py` |
| `experiments/round27_twisted_gamma.py` | Computation 4.2′ | — |
| `experiments/round27_twisted_gbar.cpp` | §4.5: all Ḡ-solutions per slope (exact 2-D window), Γ₀′-orbit reduction and signatures, exact χ-lifts (Theorem 4.6), optional ball lifts (`--lift N`) | Reaches the partner lists by Γ₀′-translation, not slope by slope |
| `experiments/round27_twisted_gbar_compare.py` | Compares exact lifts with slope-engine output (slope and source reflection) | — |
| `experiments/round27_twisted_trace.py` | SL₂(𝔽_ℓ) character test for torus-type partners (negative result for R325, §4.5) | — |
| `experiments/round27_twisted_trace_int.py` | Integer trace test for type (3,2) via PSL₂(ℤ) (negative result for R325, §4.5) | — |
| `experiments/round27_twisted_famfile.py` | Converts Round 26 FAM/FAMREP/SEEDFAM lines into FAMILY lines | — |
| `lean/ACResearch/Round27/TwistedSlopes.lean` | Lean: twisted words, hidden reflection in stab, reflection matrix independent of n, χ-identity | Kernel-checked; imports only Round 24 `Chirality` |
| `lean/ACResearch/Round27/TwistedChiLift.lean` | Lean: integer arithmetic of Theorems 4.1(a) and 4.6 | Kernel-checked; imports only Mathlib tactics |
| `experiments/round27_twisted_thm46_check.py` | Exhaustive check of the matrix statement of Theorem 4.6 in a ball of Γ₀′ (13 types) | Independent Python code (numpy) |

**Lean status (Lean; `results/round27_twisted_lean_axioms.txt`).** Both files compile with `lake env lean` (about 4 s and 8 s). They have no `sorry` and no `native_decide`, and `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound`.

`TwistedSlopes.lean` formalises, for an arbitrary automorphism θ₀ (basis p = θ₀x, q = θ₀y) and arbitrary integers a, b with a + b = n ∈ ℕ:
- `twist_torus`: θ₀φ_b(xⁿy²) = p^a q p^{−b} q, i.e. Lemma 2.1(b);
- `twist_hidden_mem_stab`: the hidden reflection θβ_nθ⁻¹ (θ = θ₀φ_b) lies in `stab (s, p^a q p^{−b} q)` for every s;
- `matOf_twist_hidden` and `matOf_twist_hidden_eq`: its matrix is μ(θ₀)·[[1, b−a],[0,−1]]·μ(θ₀)⁻¹ and depends only on θ₀ and a − b, not on n (Theorem 2.2(b));
- `ev_twist` and `chi_twist`: ab(p^a q p^{−b} q) = (a−b)ab(p) + 2ab(q) and the χ-identity of Theorem 2.2(a);
- `matOf_inv_mul`: μ(θ₀⁻¹) is the inverse of μ(θ₀).

`TwistedChiLift.lean` formalises the integer arithmetic of §4:
- `chi_congr`: a congruence matrix [[1+Pi, Pj],[Qk, 1+Ql]] changes χ by PQ·((i−k)v₁ + (j−l)v₂) (Theorem 4.1(a)); `chi_A`, `chi_B`, `chi_S` for the generators of Γ₀′;
- `prim_ne_zero`: a primitive (Pa, Qb) with P, Q ≥ 2 has a, b ≠ 0;
- `step4_interior`: (Pa)² + (Qb)² ≤ P² + 4 with a, b ≠ 0 and P ≥ 3 forces Q = 2 and a, b = ±1 (Theorem 4.6, step 4);
- `boundary_only_P3`: χ(1, ±1) = 2 ∓ P ≡ ±1 (mod 2P) only for P = 3 (Theorem 4.6, case (b));
- `caseb_P3`: the primitive (3a, 2b) with norm² ≤ 25 and |det((1,1), ·)| = 1 are ±(3,2) and ±(3,4).

Not formalised: Lemma 2.1(a) (it uses Nielsen's theorem), Theorem 2.2(c), Theorem 3.2, Theorem 4.1(b),(c), Remark 4.4 beyond Round 24's `betaN_frozen`, the ping-pong Lemma 4.5 and the angle estimates of Theorem 4.6, and all computations.

## 6. Results of the slope engine

### 6.1 Controls (computed)

| source | families | H | partner slopes | outside reference | escapes |
|---|---|---|---|---|---|
| U₁₇ (ref D₆) | 2 | 40 (and 2000) | 6 | 2 | (5,7): [[19,−40],[9,−19]], 64 letters (Round 26); (16,7): [[1,−13],[0,−1]], 119 letters, the β₃-image of the former (Remark 4.4) |
| AK(3) (ref {±I}) | 4 | 60 | 9 | 9 | includes [[0,1],[1,0]], [[1,0],[3,−1]], [[1,0],[5,−1]] (Round 26) |
| C3 (ref G₁₂) | 53 | 40 | 40 | 5 | [[1,0],[5,−1]], [[1,0],[−9,−1]] (Rounds 25/26), [[4,−3],[5,−4]], [[10,−11],[9,−10]], [[10,1],[−99,−10]] |

Notes:
- All partner words were re-verified (key and type), with 0 failures.
- The C3 file has 53 of the 60 Round 26 families; 7 have abbreviated representatives in the Round 26 output and no FAMREP line.

U₁₇'s 119-letter partner lies in the family of its T(2,3) relator. Engine line:

`SLOPE u=(16,7) eps=-1 t=-1 TWISTED hyperbolic Rstd=[[15,-32],[7,-15]] Rsrc=[[1,-13],[0,-1]] [OUTSIDE REF: ESCAPE] solutions: a=3(n=7) a=-4(n=-7)`

The word, a T(2,7) word of 119 letters:

`XXXYXXYXXYXXXYXXYXXYXXYXXXYXXYXXYXXXYXXYXXYXXYXXXYXXYXXYXXXYxyxxyxxyxxyxxxyxxyxxyxxxyxxyxxyxxyxxxyxxyxxyxxxyxxyxxyxxyxY`

- **This is not an independent new escape.** In standard coordinates, (16,7) = −β̄₃·(5,7) with β̄₃ = [[1,−3],[0,−1]], and Rstd(16,7) = β̄₃·Rstd(5,7)·β̄₃ (checked by hand: [[15,−32],[7,−15]]).
  - In U₁₇'s frame, Φβ̄₃Φ⁻¹ = [[2,−3],[1,−2]] ∈ D₆, and [[2,−3],[1,−2]]·[[19,−40],[9,−19]]·[[2,−3],[1,−2]] = −[[1,−13],[0,−1]].
  - So the 119-letter partner is the image of the 64-letter one under the T(2,3) family's own hidden reflection β₃. By Remark 4.4, β₃ acts as the identity on G_{3,2}, so the two partners are even equal in G_{3,2}.
  - It adds nothing to ⟨D₆, known escape⟩ ⊆ Ŝ(U₁₇).
- U₁₇ was already known to have infinite Ŝ (Round 26, Lean). The slope engine finds no further partner slope of U₁₇'s two families up to height 2000 (`results/round27_twisted_slopes_u17_H2000.txt`), and tsearch none up to length 500.

### 6.2 U₁₈ᵃ and R325 (computed, H = 2000)

U₁₈ᵃ, T(2,5) family (frame [[1,−2],[0,1]]):

| slope | t | reflection (source) | partners (all lengths) |
|---|---|---|---|
| (2,1) | 3 | [[1,0],[3,−1]] ∈ G₁₂ | a = 6, −3 (n = ±9) |
| (3,1) | −3 | [[2,−1],[3,−2]] ∈ G₁₂ | a = 3, −6 (n = ±9) |

U₁₈ᵃ, T(2,9) family (frame [[0,1],[1,−3]]):

| slope | t | reflection (source) | partners (all lengths) |
|---|---|---|---|
| (3,1) | 1 | [[1,−1],[0,−1]] ∈ G₁₂ | a = 3, −2 (n = ±5) |
| (6,1) | −1 | [[2,−1],[3,−2]] ∈ G₁₂ | a = 2, −3 (n = ±5) |

- These are exactly the four known junction edges between the two families. Each is a single partner (up to inversion), not a progression.
- χ-integral slopes: 6,655 and 3,410. No slope undecided; the maximal window was 5 steps.
- **Computed statement:** at twist height ≤ 2000, neither family of U₁₈ᵃ has any T(2,·) partner of any length other than these four. In particular there is no escaping one.
- **R325** (T(2,3) family, frame [[2,−3],[1,−2]]): 11,995 χ-integral slopes, **no T(2,·) partner at all** up to twist height 2000.

### 6.3 C4 (computed)

Families:
- The 56 families of the memory-lean L_t = 150 skeleton, rerun to completion with `--nocache` (300 s; 56 families, 99 junctions, 0 primitive partners, 45 frame comparisons and 41 hidden reflections, all in D₆; FAMREP lines for all 56). This completes the Round 26 run that was truncated.
- Plus the T(3,4) bridge family of the cap-33 census (`SEEDFAM 4 3 YXyxxYXXYXXYXXY 2,-3,-1,1`).
- Types:
  - T(2,5) ×2;
  - T(5,P) for P ∈ {7, 8, 17, 18, 23, 27, 33, 42, 47, 58, 63, 67, 83, 92, 97};
  - 39 T(2,n) families with n ∈ {11, 21, 27, 29, 37, 39, 43, 53, 59, 61, 63, 69, 71, 73, 75, 79, 83, 85, 89, 91, 97, 101, 105, 107 (×2), 111, 115, 117, 121, 123, 127, 129, 131, 133, 137 (×2), 139 (×2), 141};
  - T(3,4).

Partner slopes:

| family | slope(s) | kind | reflection in C4's frame |
|---|---|---|---|
| T(2,5) f0 (frame [[1,−1],[0,1]]) | (1,1), (4,1) | twisted, n = ±5 | [[1,0],[1,−1]], [[2,−3],[1,−2]] ∈ D₆ |
| T(2,5) f1 (frame [[0,1],[1,−2]]) | (2,1), (3,1) | twisted, n = ±5 | [[1,−3],[0,−1]], [[2,−3],[1,−2]] ∈ D₆ |
| T(5,8), T(5,17), T(5,33), T(5,42), T(5,47), T(5,58), T(5,63), T(5,67), T(5,83), T(5,92), T(5,97) | (1,0) | elliptic progression, period P | [[1,−3],[0,−1]] ∈ D₆ |
| T(5,7), T(5,18), T(5,23), T(5,27) | (3,2), (7,2), (9,2), (11,2) | twisted, n = ±5 | [[1,−3],[0,−1]] ∈ D₆ |
| 39 T(2,n) families, n ≥ 11 | none | — | — |
| T(3,4) bridge family | none | — | — |

Totals: 19 partner slopes, 0 outside D₆, 0 primitive partners, 19 words re-verified with 0 failures; 0 slopes undecided.

So in C4's known torus skeleton, at twist height ≤ 2000 and any partner length:
- every T(2,·) junction leads into one of the two T(2,5) families, and every one has its reflection in D₆;
- every T(5,·) family has exactly one partner slope, all with the reflection hA = [[1,−3],[0,−1]] (Round 24 Lean `hA_mem_stab`);
- the 39 T(2,n) families (n ≥ 11) and the T(3,4) family have **no** T(2,·) partner at all;
- Round 26's twisted return edges T(5,7) → A and T(5,18) → A are the slopes (3,2) and (7,2).

## 7. Length-bounded twisted-only search (mandate (2))

`r27tsearch` enumerates every T(2,n) cyclic word of length ≤ L, for every odd n ≥ 3 with n + 2 ≤ L. It does so by BFS in the Aut-orbit of xⁿy², one orbit at a time; completeness follows from peak reduction, as for the Round 26 skeleton. It tests each word against all families of a file and computes reflections directly from the tracked μ(θ). It uses no theory from this report.

Checks:
- Self-test: 58 T(2,5) words of length ≤ 13 (Round 25 survey: 58).
- Word count at L = 66: 13,628, identical to the independent Python enumeration (`check.py enum`).

Results at **L = 300**: 383,044 T(2,n) cyclic words; the largest single orbit has 108,234 words; about 10 s per family file. All runs used `nice -n 10` and `ulimit -v 3000000`.

| source | partner slope classes found (length ≤ 300) | outside reference | agreement with the slope engine |
|---|---|---|---|
| U₁₇ | 6 | 2 | 6/6 classes, same reflections; the escape (5,7) at minimal length 64 and its β₃-image (16,7) at minimal length 119 are both re-found |
| AK(3) | 9 | 9 | 9/9 |
| C3 (53 families) | 40 | 5 | 40/40 |
| U₁₈ᵃ | 4 | 0 | 4/4 (minimal lengths 25, 32 for the T(2,5) family; 16, 25 for the T(2,9) family) |
| R325 | 0 | 0 | 0/0 |
| C4 (57 families) | 19 | 0 | 19/19. Twisted minimal lengths: 10, 19, 13, 16, 29, 55, 45, 51. Progressions found with up to 37 members (T(5,8): n = 5, 11, 21, 27, …) |

In each case the set of (family, slope) classes, with their source reflections, is *identical* to the slope engine's list. `check.py compare` checks that every class found by tsearch occurs in the slope engine's output with the same source reflection (0 mismatches), and the two lists have the same number of classes. So the theory-free search confirms both directions on all six sources:
- every partner of length ≤ 300 has one of the slopes the slope engine found, with the same reflection;
- every slope the engine found carries a partner of length ≤ 300.

Results at **L = 500** (U₁₇, U₁₈ᵃ, R325, C4): 1,152,776 T(2,n) cyclic words; the largest single orbit has 301,886 words; 49 s per family file; sampled peak RSS 136–141 MB (`results/round27_twisted_tsearch_L500_runtimes.txt`).

| source | (family, slope) classes found (length ≤ 500) | outside reference | agreement with the slope engine (H = 2000) |
|---|---|---|---|
| U₁₇ | 6 | 2 | 6/6, same reflections |
| U₁₈ᵃ | 4 | 0 | 4/4 |
| R325 | 0 | 0 | 0/0 |
| C4 (57 families) | 19 | 0 | 19/19 |

No new class appears between length 300 and length 500.

Hence, **for the known families of C4, U₁₈ᵃ and R325, there is no escaping T(2,·) partner of length ≤ 500** (computed, theory-free), **and none at any length with twist height ≤ 2000** (computed, slope engine).

This replaces the Round 26 request ("a memory-lean C4 skeleton rerun at partner length 150 with --nocache"):
- the L_t = 150 rerun was completed (§6.3);
- the twisted-only search went to L = 300 for all six sources and to L = 500 for U₁₇, U₁₈ᵃ, R325 and C4.

The Round 26 skeleton stores the words of all 3,280 torus types; tsearch keeps only one T(2,n) orbit at a time.

## 8. What is proved, and the exact gap

Proved:
- For a torus family, the hidden reflections of all its T(2,·) partners are indexed by twist slopes (Theorem 2.2).
- Existence at a slope is decidable uniformly in the length (Theorem 3.2).
- Partners propagate along Stab(π̄) exactly under a cocycle condition (Theorem 4.1), and under Conjecture 4.2 each Stab(π̄)-orbit contributes finitely many partners (Theorem 4.3).
- Unconditionally, the Stab₀-orbit of any ℤ/P∗ℤ/Q-solution contains at most 1 (Q ≥ 3) or 4 (Q = 2) partner slopes, listed explicitly (Theorem 4.6, via the ping-pong Lemma 4.5). So finiteness of the partner slopes of a family reduces to (F1′) (Corollary 4.7).

Computed: the exact list of partner slopes of height ≤ 2000 for all known families of U₁₈ᵃ, R325 and C4, plus the controls, all agreeing with a theory-free length-bounded search to length 300 (to 500 for C4, U₁₈ᵃ, R325 and U₁₇). The Ḡ-solution orbits (§4.5; heights 100, 200 and 50 for U₁₈ᵃ, R325 and C4) and their exact lifts reproduce the same lists by a third route.

A disproof (finite Ŝ for C4, U₁₈ᵃ or R325) needs, in increasing order of difficulty:
- **(G1) All slopes.** No partner beyond an explicit slope height, for each family.
  - By §4.5 this is exactly (F1′): every Ḡ-solution is Stab₀-equivalent to one of bounded height. The χ-part is solved by Theorem 4.6.
  - For U₁₈ᵃ, (F1′) with some H₀ ≤ 300 would prove that the T(2,·)-junction graph on its two families is exactly the four computed edges, at all lengths and slopes. The data show a single orbit signature per family up to height 300.
  - For R325's family and C4's T(2,n ≥ 11) and T(3,4) families, (F1′) with H₀ ≤ 500 (R325), resp. H₀ ≤ 100 (C4), is equivalent to having no Ḡ-solution at all, since none exists up to those heights.
- **(G2) T(m,·) junctions, m ≥ 3.** They create new torus families; C4 has T(5,·) families, infinitely many. A T(m,n) word is θ(xⁿy^m) = p^{a₁} q p^{a₂} q ⋯ (m blocks) in a twist basis, so Lemma 2.1 generalises with m − 1 free exponents. These junctions give frame comparisons rather than reflections, and are not analysed here.
- **(G3) Bridges.** States whose second relator is not of torus type lie in non-torus families. Their partner classes live in one-relator groups F/⟨⟨s⟩⟩ with no known computable conjugacy invariant. The C4 census has bridges (Round 26 §4), and U₁₈ᵃ has 1,338 non-torus states at length ≤ 36. Ŝ(U) is the stabiliser of the *whole* component (Round 26 Prop. 1.5), so a disproof must control every family of it, torus or not. Nothing here does.
- **(G4) Uniformity.** C4's component contains infinitely many torus families (Round 26 Theorem 3.3). Our computation covers the 39 T(2,n) families with n ≤ 141 one at a time; a proof must be uniform in n.

The T(2,·)-junction problem is now locally finite (per slope) and decided far beyond the previous length range. Globally, (G1)–(G4) are open. With the present tools I see no way to close (G3), so I see no near-term disproof along this route.

## 9. Open problems

1. **(F1′)** For a torus family V, is every Ḡ-solution (a T(2,·) word whose image in ℤ/P∗ℤ/Q lies in the partner class) Stab₀-equivalent to one of bounded twist height? By Corollary 4.7, this alone would make the T(2,·) partners of V finite and explicitly computable.
   - Data: up to the computed heights, every family has at most 4 orbit signatures. U₁₈ᵃ's families have exactly one each (to height 300).
2. **No Ḡ-solution at all.** Prove that R325's T(2,3) family, and C4's T(2,n ≥ 11) and T(3,4) families, have no Ḡ-solution. Then they have no T(2,·) junction at any length.
   - Neither SL₂(𝔽_ℓ) characters (ℓ ≤ 43) nor the integer trace obstruct for R325 (§4.5). For R325 the question is about PSL₂(ℤ): no element ā^n b̄² (with (ā, b̄) the image of a basis of F₂, n odd ≥ 3) lies in the class of LRL³RLR⁴ or its inverse. Cutting sequences (continued fractions) of the elements ā^n b̄² over the Farey tree of bases are the natural tool. For C4's families, other finite quotients of ℤ/P∗ℤ/Q, or a length or small-cancellation argument, are the next candidates.
3. Prove Conjecture 4.2 (Γ = ⟨[[1,P],[0,1]], [[1,0],[Q,1]]⟩, with sign changes). It is no longer needed for Corollary 4.7, but it would identify Stab₀ with Stab(π̄) on the abelian level.
4. Twist bases for T(m,·) partners (G2), with a decision procedure per "multi-slope", and the analogue of Theorem 4.6.
5. Any finiteness principle for bridges (G3).

## 10. Reproduction

Scratch: S = /tmp/claude-0/s/481689775154/scratchpad/twisted. Every heavy job was run as `nice -n 10 bash -c 'ulimit -v 3000000; …'`, single-threaded, one at a time. Run from the repository root (the binaries and `*.fam` files in the working directory).

```
g++ -O2 -march=native -std=c++17 -o r27slopes  experiments/round27_twisted_slopes.cpp
g++ -O2 -march=native -std=c++17 -o r27tsearch experiments/round27_twisted_tsearch.cpp
# family files (copies in results/round27_twisted_families_{c4,u18a,r325,u17,c3,ak3}.fam):
python3 -B experiments/round27_twisted_famfile.py u18a results/round26_families_skel_u18a_L150.txt > u18a.fam
python3 -B experiments/round27_twisted_famfile.py r325 results/round26_families_skel_r325_L150.txt > r325.fam
python3 -B experiments/round27_twisted_famfile.py c3   results/round26_families_skel_c3_L60.txt   > c3.fam
python3 -B experiments/round27_twisted_famfile.py ak3  results/round26_families_skel_ak3_L60.txt  > ak3.fam
#   u17.fam: FAM 0 and FAM 1 of results/round26_families_skel_u17_L150.txt (U17's own two relators), written by hand
# C4: memory-lean skeleton rerun (Round 26 engine, unmodified; 300 s) + the census T(3,4) seed
#   outputs copied to results/round27_twisted_c4_skel_L150.txt and results/round27_twisted_c4_skel_L150_edges.txt
g++ -O2 -march=native -std=c++17 -o r26skel experiments/round26_families_skeleton.cpp
./r26skel --source xxxxyXy,xyyyxYY --Lt 150 --ref d6 --nocache --edges c4_L150.edges > c4_L150.out
cat c4_L150.out c4_L150.edges > c4_L150.full
python3 -B experiments/round27_twisted_famfile.py c4 c4_L150.full results/round26_families_census_c4_c33_l33.txt > c4.fam
# slope engine  (outputs: results/round27_twisted_slopes_<src>_H<H>.txt)
./r27slopes --families c4.fam   --H 2000 --ref d6 --verify 5000                                       # 1638 s
./r27slopes --families c4.fam   --H 300  --ref d6 --verify 2000
./r27slopes --families u18a.fam --H 2000 --ref "1,-1,0,-1;-1,0,-3,1" --verify 400                     # 64 s
./r27slopes --families r325.fam --H 2000 --ref "-1,0,-1,1;-1,0,0,-1;1,0,1,-1;-1,1,0,1"               # 34 s (no partner, nothing to verify)
./r27slopes --families u17.fam  --H 2000 --ref d6 --verify 3000                                       # 62 s
./r27slopes --families u17.fam  --H 40   --ref d6 --verify 200
./r27slopes --families u17.fam  --H 25   --ref d6
./r27slopes --families ak3.fam  --H 60   --ref none --verify 400
./r27slopes --families c3.fam   --H 40   --ref "1,-1,0,-1;-1,0,-3,1" --verify 400
# length-bounded twisted-only search  (outputs: results/round27_twisted_tsearch_<src>_L<L>.txt; runtimes in
#   results/round27_twisted_tsearch_L{300,500}_runtimes.txt)
./r27tsearch --families c4.fam --L 300 --ref d6        # likewise u18a, r325, u17 (ref d6), c3, ak3 (ref none)
./r27tsearch --families c4.fam --L 500 --ref d6        # likewise u18a, r325, u17
# second implementation and comparisons  (outputs: results/round27_twisted_check_*.txt)
python3 -B experiments/round27_twisted_check.py slopes c4.fam 8 30 d6 > py_c4_slopes.out            # 4 s
python3 -B experiments/round27_twisted_check.py compare c4_H300.out py_c4_slopes.out --maxheight 8   # 17 classes agree, 0 mismatches
python3 -B experiments/round27_twisted_check.py enum c4.fam 40 d6 > py_c4_enum40.out                # 19 s
python3 -B experiments/round27_twisted_check.py compare c4_H300.out py_c4_enum40.out                 # 15 classes agree, 0 mismatches
python3 -B experiments/round27_twisted_check.py slopes u17.fam 25 20 d6 > py_u17_slopes.out
python3 -B experiments/round27_twisted_check.py compare cpp_u17_H25.out py_u17_slopes.out --maxheight 25  # 6 agree
python3 -B experiments/round27_twisted_check.py enum u17.fam 66 d6 > py_u17_enum66.out
python3 -B experiments/round27_twisted_check.py compare cpp_u17_H25.out py_u17_enum66.out            # 5 agree
python3 -B experiments/round27_twisted_check.py compare results/round27_twisted_slopes_c4_H2000.txt results/round27_twisted_tsearch_c4_L500.txt
#   (all comparisons collected in results/round27_twisted_check_compare.txt)
# Gbar-solutions, Gamma0'-orbits and exact chi-lifts (§4.5; outputs results/round27_twisted_gbar_<src>_H<H>.txt)
g++ -O2 -march=native -std=c++17 -o r27gbar experiments/round27_twisted_gbar.cpp
./r27gbar --families u18a.fam --H 100 --ref "1,-1,0,-1;-1,0,-3,1" --exactlift                  # 10 s
./r27gbar --families u18a.fam --H 300 --ref "1,-1,0,-1;-1,0,-3,1" --exactlift                  # 167 s
./r27gbar --families u17.fam  --H 100 --ref d6 --exactlift                                     # 13 s
./r27gbar --families r325.fam --H 200 --ref "-1,0,-1,1;-1,0,0,-1;1,0,1,-1;-1,1,0,1" --exactlift  # 37 s
./r27gbar --families r325.fam --H 500 --ref "-1,0,-1,1;-1,0,0,-1;1,0,1,-1;-1,1,0,1" --exactlift  # 379 s
./r27gbar --families c4.fam   --H 50  --ref d6 --exactlift                                     # 108 s
./r27gbar --families c4.fam   --H 100 --ref d6 --exactlift                                     # 336 s
./r27gbar --families ak3.fam  --H 30  --ref none --exactlift
./r27gbar --families c3.fam   --H 20  --ref "1,-1,0,-1;-1,0,-3,1" --exactlift
./r27gbar --families u18a.fam --H 30  --ref "1,-1,0,-1;-1,0,-3,1" --lift 3000                  # ball lifts, same 4 partners
python3 -B experiments/round27_twisted_gbar_compare.py results/round27_twisted_slopes_u18a_H2000.txt results/round27_twisted_gbar_u18a_H100.txt --maxheight 2000
#   (likewise for every source; all collected in results/round27_twisted_gbar_compare.txt)
python3 -B experiments/round27_twisted_thm46_check.py --N 300 --V 120   # results/round27_twisted_thm46_check_N300_V120.txt (3 s)
for f in r325 u17 ak3 c3; do python3 -B experiments/round27_twisted_trace_int.py results/round27_twisted_families_$f.fam --B 1000 --nmax 61; done   # results/round27_twisted_trace_int_B1000.txt
python3 -B experiments/round27_twisted_trace.py r325.fam 5,7,11,13,17,19,23,29,31,37,41,43   # results/round27_twisted_trace_r325.txt
python3 -B experiments/round27_twisted_trace.py u18a.fam 11,19,29,31,41                      # sanity check (partners exist, so 0 obstructions is forced): results/round27_twisted_trace_u18a.txt
# Gamma in a ball (results/round27_twisted_gamma_N200.txt)
for pq in "3 2" "5 2" "7 2" "9 2" "4 3" "5 3" "8 5" "7 5"; do python3 -B experiments/round27_twisted_gamma.py $pq 200; done
# Lean (results/round27_twisted_lean_axioms.txt; about 4 s once Round24/Chirality is built, and 8 s)
cd lean && nice -n 10 lake env lean ACResearch/Round27/TwistedSlopes.lean && nice -n 10 lake env lean ACResearch/Round27/TwistedChiLift.lean
```

### 10.1 Files (all new this round)

- Report: `research/round-27-twisted.md`.
- Engines and scripts: `experiments/round27_twisted_{slopes.cpp, tsearch.cpp, gbar.cpp, check.py, gbar_compare.py, gamma.py, trace.py, trace_int.py, famfile.py, thm46_check.py}`.
- Lean: `lean/ACResearch/Round27/TwistedSlopes.lean`, `lean/ACResearch/Round27/TwistedChiLift.lean`; axioms and compile log `results/round27_twisted_lean_axioms.txt`.
- Family files: `results/round27_twisted_families_{c4,u18a,r325,u17,c3,ak3}.fam`. C4 skeleton rerun: `results/round27_twisted_c4_skel_L150.txt`, `results/round27_twisted_c4_skel_L150_edges.txt`.
- Slope engine: `results/round27_twisted_slopes_{c4_H2000, c4_H300, u18a_H2000, r325_H2000, u17_H2000, u17_H40, u17_H25, ak3_H60, c3_H40}.txt`; runtimes `results/round27_twisted_runtimes.txt`.
- Length-bounded search: `results/round27_twisted_tsearch_{u17,u18a,r325,c4,c3,ak3}_L300.txt` and `results/round27_twisted_tsearch_{u17,u18a,r325,c4}_L500.txt`; runtimes `results/round27_twisted_tsearch_L{300,500}_runtimes.txt`.
- Python second implementation: `results/round27_twisted_check_{c4_slopes_H8, c4_enum_L40, u17_slopes_H25, u17_enum_L66}.txt`; all comparisons `results/round27_twisted_check_compare.txt`.
- Γ in a ball: `results/round27_twisted_gamma_N200.txt`.
- Ḡ-solutions and exact lifts: `results/round27_twisted_gbar_{u18a_H100, u18a_H300, u17_H100, r325_H200, r325_H500, c4_H50, c4_H100, ak3_H30, c3_H20}.txt`; ball lifts `results/round27_twisted_gbar_u18a_H30_lift3000.txt`; comparisons with the slope engine `results/round27_twisted_gbar_compare.txt`.
- Theorem 4.6 matrix check: `results/round27_twisted_thm46_check_N300_V120.txt`. Character tests: `results/round27_twisted_trace_{r325,u18a}.txt`, `results/round27_twisted_trace_int_B1000.txt`.
- No certificates: no escape was found for C4, U₁₈ᵃ or R325, so there was nothing to certify. U₁₇'s escape is certified in Round 26, and its β₃-image adds no new element (§6.1).

## 11. Leads for Round 28

1. **Prove (F1′) for U₁₈ᵃ** (types (5,2) and (9,2)). Every Ḡ-solution should be Stab₀-equivalent to one of height ≤ 300; the data show a single orbit signature per family up to height 300.
   - With Corollary 4.7 this proves that U₁₈ᵃ's T(2,·) junction graph is exactly the four known edges, at all lengths. That would be the first complete junction theorem for a candidate.
   - Suggested route: move a Ḡ-solution by Stab₀ until its slope u lies in F. There the image of p = c(u) is cyclically reduced: for 1 ≤ u₁/u₂ ≤ P/2 its x-runs have length ⌊u₁/u₂⌋ or ⌈u₁/u₂⌉, both < P, and its y-runs have length 1.
   - A Ḡ-solution then needs near-total cancellation at the four junctions of γ^A η γ^B η. Besides free cancellation (equal runs against inverse runs, bounded by the tree-overlap lemma of §4), ℤ/P∗ℤ/Q allows *complementary cascades*: two merged x-runs summing to 0 mod P vanish, the adjacent y-runs merge (and vanish if Q = 2), and so on. For P = 5, runs {2, 3} (slopes in [2, 5/2]) are exactly complementary.
   - Bounding the depth of such cascades by the balance and palindromicity of Christoffel words, in terms of the height of u, would give (F1′) with an explicit H₀.
2. **No-Ḡ-solution theorems.** R325's family and C4's T(2,n ≥ 11) and T(3,4) families have no Ḡ-solution in the computed range. A proof, for instance by a finite quotient of ℤ/P∗ℤ/Q other than SL₂(𝔽_ℓ), or a length argument, would remove all their T(2,·) junctions.
   - For C4 this must be uniform in n, since the T(2,n) families form infinite progressions (Round 26 Theorem 3.3).
3. **T(m,·) twist bases (G2).** A T(m,n) word is p^{a₁}qp^{a₂}q⋯ (m blocks) in a twist basis. Extend both the slope engine and Theorem 4.6 to C4's T(5,·) junctions.
   - Such junctions give frame comparisons, not reflections. The exact per-slope decision should again follow from Theorem 3.2's locality argument, now with m − 1 exponents.
4. **Bridges (G3).** Classify the non-torus families of U₁₈ᵃ (1,338 non-torus states at length ≤ 36): which one-relator groups occur, and whether their partner classes have computable invariants (e.g. small cancellation, or cyclically pinched one-relator groups). Without this no disproof is possible along the family-graph route.
5. **Formalise Theorem 4.1(b), Remark 4.4, the ping-pong Lemma 4.5 and the geometric part of Theorem 4.6 in Lean** (its integer steps are done in `TwistedChiLift.lean`). For σ ∈ Stab₀, σ(w) = w modulo ⟨⟨x^P y^Q⟩⟩ when δ = 0, so the hidden reflection of σ(w) is μ(σ)ρ_wμ(σ)⁻¹ ∈ Ŝ. One certificate would then produce whole Stab₀-orbits of reflections (e.g. U₁₇'s 119-letter partner from the 64-letter one).
6. **Use the slope engine and `r27gbar --exactlift` as fast escape detectors** for new candidates from other tracks. They find escapes at partner lengths far beyond any enumeration (U₁₇'s 119-letter partner takes milliseconds). The slope engine costs about 30 s per family at H = 2000; the Ḡ-scan about 5 s per family at H = 100.

## 12. References

Internal:
- research/round-24-plan.md; Round 24 Lean `Chirality.lean` (`hidden_mem_stab`, `matOf`, `betaN`);
- research/round-25-c4.md;
- research/round-26.md and research/round-26-families.md (frozen families, family graph, Lemma 6.1, Prop. 6.3/6.7, Theorem 3.3); Lean `Round26/FamiliesC4.lean`, `FamiliesU17.lean`.

External:
- J. Nielsen, *Die Isomorphismengruppe der freien Gruppen*, Math. Ann. 91 (1924) 169–209. (ker μ = Inn F₂.)
- W. Magnus, A. Karrass, D. Solitar, *Combinatorial Group Theory*, Wiley 1966, §3.5 and §4.1. (Nielsen; normal forms and conjugacy in free products.)
- J.-P. Serre, *Trees*, Springer 1980, Ch. I.1 and I.4. (Free products, Bass–Serre tree.)
- R. P. Osborne, H. Zieschang, *Primitives in the free group on two generators*, Invent. Math. 63 (1981) 17–24.
- M. Cohen, W. Metzler, A. Zimmermann, *What does a basis of F(a,b) look like?*, Math. Ann. 257 (1981) 435–445.
- J. Berstel, A. Lauve, C. Reutenauer, F. Saliola, *Combinatorics on Words: Christoffel Words and Repetitions in Words*, CRM Monograph Ser. 27, AMS 2008. (Christoffel words of Farey neighbours form bases.)
- J. H. C. Whitehead, *On equivalent sets of elements in a free group*, Ann. of Math. 37 (1936) 782–800. (Peak reduction; completeness of the BFS.)
- O. Schreier, *Über die Gruppen AᵃBᵇ = 1*, Abh. Math. Sem. Hamburg 3 (1924) 167–169.
- A. F. Beardon, *The Geometry of Discrete Groups*, Springer 1983, §§8–10; S. Katok, *Fuchsian Groups*, Chicago 1992. (Limit sets, geometric finiteness, parabolic points.)
- C. Series, *The modular surface and continued fractions*, J. London Math. Soc. (2) 31 (1985) 69–80. (Cutting sequences and conjugacy classes in PSL₂(ℤ).)
- M. Culler, J. W. Morgan, *Group actions on ℝ-trees*, Proc. London Math. Soc. (3) 55 (1987) 571–604. (Axes and overlap.)
- *Groups generated by powers of Dehn twists*, arXiv:math/9809155, https://arxiv.org/abs/math/9809155. Related context: subgroups ⟨T_a^P, T_b^Q⟩ of mapping class groups; our Γ₀ is this subgroup for the one-holed torus.

A brief web search (2026-12-13) found no statement of Conjecture 4.2 in the literature.
