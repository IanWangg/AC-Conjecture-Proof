# Round 45, track `twfam`: the funnel of the Nielsen class (Proposition F), a quasimorphism bound that reduces the |t| bound on half of it to twist orbits (Proposition Q, Theorem R), inversions only at slope 5/2 (Proposition E), computed growth

**No disproof is claimed, and E562 is not eliminated.** All work this round went into Question 1 (Corollary C′:
properness of (g, h) ↦ ‖w(g, h)‖ on the Nielsen class of (a, b) in Ḡ = ℤ/5 ∗ ℤ/2). Questions 2 and 3 were not
attempted (§7). Main results:

* **Proposition F (the coset space is a core plus a funnel).** Γ = μ(Σ) is the reflection group of the polygon
  D = {0 ≤ Re z ≤ 5/2, |z − 1/2| ≥ 1/2}, which has two cusps and one free side [1, 5/2]. The cosets Σψ, i.e. the generating pairs in the
  Nielsen class of (a, b) modulo conjugation, are 28 core cosets plus the **funnel**: 8 cosets
  Σ Φ_e ε for every edge e of the two Stern–Brocot subtrees below the Farey edges {1, 2} and {2, 5/2}. Here Φ_e = (x ↦ c(L), y ↦ c(U)) for
  lower Christoffel words c and ε runs over the 8 signed orderings of (x, y). All these funnel cosets are distinct. On the
  funnel, ρ̄Φ_e(x) and ρ̄Φ_e(y) are collapse-free positive words in ab, a²b (top {1, 2}) or in a²b, a³ba²b (top {2, 5/2}).
  Properness is therefore a statement about the two funnels.
* **Proposition Q (quasimorphism bound) and Theorem R (reduction to twist orbits).** Odd syllable-counting
  quasimorphisms change by at most 3 per sign change. This gives ‖ρ̄Φ_eε(w)‖ ≥ 2(|2n − m| + |m − n| − 3s(εw) − 1) on
  the {1, 2}-funnel, where (m, n) = ab Φ_eε(w), and ‖·‖ ≥ 2(|χ(m, n)| − 3s(εw) − 1) on the {2, 5/2}-funnel. On the
  {1, 2}-funnel the matrix (m, n) ↦ (2n − m, m − n) is unimodular. So, for every w with χ(w) = ±1 (every member, and c₅),
  the cosets of bounded length there lie in **finitely many orbits of one Dehn twist τ_γ** (γ primitive,
  ab γ = ab w). Properness on the {1, 2}-funnel follows from growth along every such twist orbit, and it fails iff
  some twist orbit has infinitely many {1, 2}-funnel cosets of bounded length.
* **Proposition E (where inversions can occur).** In a twist orbit the twisted element g = ρ̄ψ₀(γ) is, up to Γ,
  elliptic (the orbit is finite), or loxodromic with E(g) infinite cyclic, or conjugate to a³ba²b (slope 5/2), which
  b inverts. **Up to Γ, the only inversion point of the whole coset space is the slope 5/2.** This is the boundary point of the
  {2, 5/2}-funnel where all homogeneous quasimorphisms vanish. Proposition G turns this into a growth criterion: along a
  twist orbit the length grows linearly unless an explicit "connector" lies in E(g).
* **Computed (bounded).** Proposition Q held with 0 violations on 3,571,024 (edge, ordering) pairs. For c₅, both
  funnels were scanned to depth 16 (2,097,136 pairs). The minimum length per depth grows by exactly 4 per level from
  depth 8 (top {1,2}) and depth 7 (top {2,5/2}) on. Along the minimal rays the length equals 2Q, resp. 2Q + 8, where Q
  is the quantity of Proposition Q. Every coset at depth 13–16 has length ≥ 38 > 34 = ‖ρ̄(c₅)‖. The cosets satisfying the necklace
  condition (i) are 2 core cosets plus one funnel edge (two orderings), the R44 length-34 partner's coset. They come in
  **ι-pairs** (proved; ι = (x ↦ x⁻¹, y ↦ y⁻¹)). For the members of length 344 and 504, the funnel lengths are ≥ 384 and
  ≥ 540 at depths ≤ 12 and ≤ 10, growing by exactly 210 and 270 per level, and all four (i)-cosets of each are core
  cosets. Along the twist families around the inversion point 5/2 (4088 families for c₅ and for the 344-member, 2040
  for the 504-member), every length sequence grows strictly. The smallest increment over the last four steps is 8 for c₅,
  420 for the 344-member and 540 for the 504-member.

## 0. Results

| # | Result | Status |
|---|---|---|
| 1 | **Proposition F** (§2). Γ = ⟨m₁, m₂, m₃⟩ with m₁ = R₅T₅ = diag(1, −1), m₂ = R₅, m₃ = L₂·diag(1, −1) = (1, 0; 2, −1), the reflections in Re z = 0, Re z = 5/2 and \|z − 1/2\| = 1/2. D is a fundamental domain. Every ordered basis of ℤ² is Γ-equivalent to a core edge ({∞,0}, {∞,1}, {∞,2}, {0,1}, {2,3}; these give 28 distinct cosets) or to a funnel edge. Funnel edges have trivial stabiliser and are pairwise inequivalent, and −I ∉ Γ, so each funnel edge gives 8 distinct cosets. The representatives Φ_e use lower Christoffel words, with c(mediant) = c(U)c(L). | **proved** (Poincaré's theorem for reflection groups; R43 Theorem 1: μ(Σ) = Γ, Σ = μ⁻¹(Γ)); **computed** check `python3 experiments/round45_twfam_funnel.py check 3000` (ALL CHECKS PASSED: 3000 random bases reduce to core/funnel with N ∈ Γ checked exactly; 1,124,250 pairs of funnel representatives inequivalent; 16,382 Christoffel pairs collapse-free); the 28 core cosets by `... core` |
| 2 | **Lemma ℓ.** For ρ₁ = (x ↦ ab, y ↦ a²b) and v cyclically reduced with both signs and no cyclic subword xYx or XyX: ‖ρ₁(v)‖ = 2(\|v\| − 2k), where k is the number of positive sign segments; ‖ρ₁(v)‖ = 2\|v\| for one-signed v. Cascades occur only at xYx (ρ₁(xYx) = b) and XyX, and they are unbounded: P′(xⁿy)(XyXXyX)(YXⁿ)N′ loses 2n + 8 letters. | **proved** (§3.1); **computed** check on 1632 random words |
| 3 | **Proposition Q** (§3.2). Let φ_τ count a-syllables of cyclic normal forms with an odd weight τ. Then \|φ_τ(g₁⋯g_r) − Σφ_τ(g_i)\| ≤ 3‖τ‖∞·s for products of positive and negative elements with s sign changes. Consequences: ‖ρ̄Φ_eε(w)‖ ≥ 2(\|2n − m\| + \|m − n\| − 3s(εw) − 1) on the {1,2}-funnel, and ≥ 2(\|2m − 5n\| − 3s(εw) − 1) on the {2,5/2}-funnel, where (m, n) = ab Φ_eε(w). | **proved** (gap-parity potential, §3.2); **computed**: 0 violations on 3,571,024 pairs (c₅ both tops depth 16; members 344 (depth 12) and 504 (depth 10); 40 random words depth 10) |
| 3a | The stronger inequality with s(w) in place of s(εw) also held in all 3,571,024 pairs. For c₅ this is the difference between 3·2 and 3·32 for the mixed orderings. | **computed**, unproved |
| 4 | **Theorem R** (§3.3). If ab w is primitive (e.g. χ(w) = ±1), the {1,2}-funnel cosets with ‖ρ̄ψ(w)‖ ≤ L lie in at most 2·#{u : \|2n − m\| + \|m − n\| ≤ L/2 + 3s* + 1} orbits {Σψ₀τ_γ^k : k ∈ ℤ} of one Dehn twist τ_γ (γ primitive, ab γ = ab w, s* = max_ε s(εw)). So properness on the {1,2}-funnel follows from growth along every twist orbit, and fails iff some twist orbit has infinitely many {1,2}-funnel cosets of bounded length. | **proved** |
| 5 | **Proposition E** (§4.1). Every primitive u is Γ-equivalent to slope ∞, 0 or a slope in [1, 5/2]. For γ_u primitive with ab γ_u = u: slope ∞ or 0 makes ρ̄(γ_u) elliptic, and the twist orbits are finite. A slope in [1, 5/2) makes it loxodromic and not conjugate to its inverse, so E is infinite cyclic. Slope 5/2 gives ρ̄(γ_u) ~ a³ba²b with b·a³ba²b·b = (a³ba²b)⁻¹, so E ≅ D∞. | **proved** (uses Osborne–Zieschang: a primitive element of F₂ is determined up to conjugacy by its abelianisation, **external**) |
| 6 | **Proposition G** (§4.2). Write w = ∏ γ^{a_i}δ^{ε_i}. Then ρ̄ψ₀τ_γ^k(w) ~ ∏ g^{a_i + kδ_i}h^{ε_i}. The twisted set I = {δ_i ≠ 0} is non-empty for filling w (R44 D′). If g is loxodromic and no connector lies in E(g), the length grows ≥ \|I\|·‖g‖·\|k\| − C. | **proved** (sketch; standard tree argument) |
| 7 | **ι-pairing** (§4.3). Σψι ≠ Σψ, ‖ρ̄ψι(w)‖ = ‖ρ̄ψ(w)‖, and Σψ satisfies (i) iff Σψι does (with ε ↦ −ε), because θρ̄ = ρ̄ι for θ: a ↦ a⁻¹, b ↦ b, and the key of ρ̄(c₅) is reversal-symmetric. So the number of (i)-cosets of any w is even. | **proved**; consistent with all hits below |
| 8 | c₅: minima per depth on both funnels to depth 16 (§5.1). The (i)-cosets found: the core cosets Σid, Σι, and the funnel edge {16/7, 7/3} below {2, 5/2} (path LRR) with orderings (x ↦ c(7/3)⁻¹, y ↦ c(16/7)) and (x ↦ c(7/3), y ↦ c(16/7)⁻¹). The latter is R44's coset (7, −16, −3, 7) of the allowed length-34 partner (they differ by m₁ ∈ Γ, exact test). No other (i)-coset at depth ≤ 16, and all lengths ≥ 38 at depths 13–16. | **computed, bounded** |
| 9 | Members of length 344 and 504: 4 (i)-cosets each, all core (Σid, Σι, Σ(x ↦ xxy, y ↦ x) and its ι-partner). This matches R44 (4 cosets, partners T and t). Funnel lengths ≥ 384 (344-member, depth ≤ 12) and ≥ 540 (504-member, depth ≤ 10). The minima eventually grow by exactly 210 and 270 per level. | **computed, bounded** |
| 10 | Twist families top{2,5/2}·R^k·S around the inversion point 5/2, \|S\| ≤ 8 (≤ 7 for the 504-member), k ≤ 12 (≤ 10): every family grows strictly. Smallest increments over the last four steps: 8 (c₅), 420 (344-member), 540 (504-member). | **computed, bounded** (`results/round45_twfam_twist52.txt`) |
| 11 | **Exact formula** (§5.4). On the {1,2}-funnel, the 4 sign-preserving orderings give ‖ρ̄Φ_e(c₅)‖ = 2(40n_L + 15n_U + 2) for 'x,y' and 'X,Y', and 2(15n_L + 40n_U + 2) for 'y,x' and 'Y,X' (n_L, n_U = syllable counts of ρ̄c(L), ρ̄c(U)). These are all ≥ 114 and proper. So every small length of c₅ there comes from the 4 mixed orderings (s(εc₅) = 32). | **proved** modulo the standard Christoffel-pair property (external); **computed** check: 4092 pairs at depth ≤ 9, 0 mismatches |
| Q2, Q3 | Δ = 1 members killing PSL(2, q); Conjecture MC | **not attempted** (§7) |

## 1. Notation

F₂ = ⟨x, y⟩, Ḡ = ⟨a⟩ ∗ ⟨b⟩ = ℤ/5 ∗ ℤ/2, ρ̄(x) = a, ρ̄(y) = b, χ = 2e_x − 5e_y, and c₅ is R37's 59-letter word
(ab c₅ = (−2, −1), ‖ρ̄(c₅)‖ = 34, key (1,2,2,3,2,2,3,2,2,1,2,3,3,2,3,3,2)). Σ = {ψ : ρ̄ψ ~ ρ̄} and μ: Aut F₂ → GL₂(ℤ).
A matrix's columns are ab ψ(x) and ab ψ(y). Cosets satisfy Σψ = Σψ′ iff Γμ(ψ) = Γμ(ψ′) (R43). ‖g‖ is the
translation length on the Bass–Serre tree, twice the number of a-syllables of the cyclic normal form ∏ a^{e_i}b
(0 for elliptic g). A **positive element** is one with normal form a^{e₁}b ⋯ a^{e_m}b (m ≥ 1), and a **negative**
element is the inverse of a positive one. s(v) is the number of sign changes of a cyclic word v. ε ranges over the 8
signed orderings 'x,y', 'X,y', …, 'Y,X'. 'X,y' means x ↦ c(L)⁻¹, y ↦ c(U); in 'y,x' the roles of L and U are swapped.
Conditions (i) and (ii) are those of R44 Theorem C, and (i) says ρ̄ψ(w) ~ ρ̄(c₅)^{±1}.

## 2. Proposition F (the funnel)

**Γ is a reflection group.** R43 gives Γ = ⟨T₅, L₂, R₅⟩. Put m₁ = R₅T₅ = diag(1, −1), m₂ = R₅ = (1, −5; 0, −1) and
m₃ = L₂·diag(1, −1) = (1, 0; 2, −1). Then R₅² = I, T₅ = m₂m₁ and L₂ = m₃m₁, so Γ = ⟨m₁, m₂, m₃⟩. Let a column
(m, n) have slope m/n, and let matrices of determinant −1 act anti-holomorphically. Then m₁: z ↦ −z̄,
m₂: z ↦ 5 − z̄ and m₃: z ↦ z̄/(2z̄ − 1) are the reflections in Re z = 0, Re z = 5/2 and |z − 1/2| = 1/2.

**The polygon D.** D = {0 ≤ Re z ≤ 5/2, |z − 1/2| ≥ 1/2} has two ideal vertices with angle 0: ∞ (between the two
vertical sides) and 0 (where Re z = 0 is tangent to the circle). Its free side is the interval [1, 5/2] of the real
axis. By Poincaré's polygon theorem for reflection groups, D is a fundamental domain of Γ.

**Every coset is core or funnel.** A Farey geodesic that meets D either lies in a mirror ({∞,0}, {0,1}), crosses a
mirror orthogonally ({2,3}, crossing Re z = 5/2), is vertical inside D ({∞,1}, {∞,2}), or is a semicircle over a
Farey interval contained in [1, 5/2]. The last kind are the **funnel edges**: the Stern–Brocot subtrees below the top
edges {1, 2} and {2, 5/2}. A funnel geodesic meets int D, so its stabiliser is trivial and two different ones are
inequivalent.

**Eight cosets per funnel edge.** The 8 orderings of one edge differ by right multiplication with signed permutation
matrices. Two of them define the same coset only if a non-trivial element of Γ fixes the edge, or if −I ∈ Γ. Neither
happens: no stabiliser, and −I ∉ Γ (exact membership test `in_gamma`).

**Core cosets.** For the core edges, the 40 (edge, ordering) pairs give 28 distinct cosets (computed modulo Γ).

**Representatives and their images.** For a funnel edge with endpoints L < U, Φ_e = (x ↦ c(L), y ↦ c(U)) with lower
Christoffel words, and c(mediant) = c(U)c(L). The edge (L, U) has children (L, U ⊕ L) (path letter L) and (U ⊕ L, U)
(path letter R), i.e. Φ_{eL} = Φ_e∘(y ↦ yx) and Φ_{eR} = Φ_e∘(x ↦ yx). Below {1, 2} every c(L) is a positive word in
xy, xxy, so ρ̄c(L) is a positive word in A = ab, B = a²b (syllables 1, 2). Below {2, 5/2} every c(L) is a positive
word in xxy, xxxyxxy, so ρ̄c(L) is a positive word in p = a²b and qp = a³b·a²b (syllables 2, 3, every 3 followed by a 2).

**Checks.** `check 3000` confirms all of this numerically: 3000 random bases reduce to core or funnel and N ∈ Γ is
verified exactly; 1500 sampled funnel representatives give 1,124,250 pairs, all Γ-inequivalent; at depth ≤ 12 the
words are the Christoffel words and the images are collapse-free.

## 3. Proposition Q and Theorem R

### 3.1 Lemma ℓ (exact length away from xYx, XyX)

**Gap analysis.** In the naive concatenation of the ρ₁-images, every letter contributes one b. Consider the gaps
between consecutive letters:

* Same sign: nothing happens.
* Positive → negative: xY gives ab·ba³ = a⁴ and yX gives a²b·ba⁴ = a. Two b's cancel and the a-syllables merge to a
  non-trivial one.
* Negative → positive: Xy gives ba⁴·a²b = bab and Yx gives ba³·ab = ba⁴b. One merge, no b lost.

**When merges collide.** A merged syllable can vanish only when the merges from both sides of a one-letter segment
meet. The vanishing triples are exactly xYx (a·a³·a = 1, so ρ₁(xYx) = b) and XyX. The other one-letter segments
survive: yXy gives a³b and YxY gives ba².

**Count.** Without these patterns the b-count is |v| − 2k, which gives the formula. The example
P′(xⁿy)(XyXXyX)(YXⁿ)N′ shows that the loss per sign segment is not bounded once xYx and XyX are allowed.

### 3.2 Proposition Q (proof)

**Statement.** Let τ: ℤ/5 → ℝ with τ(0) = 0 and τ(−e) = −τ(e), and let φ_τ(g) = Σ τ(e_i) over the a-syllables of the
cyclic normal form (φ_τ = 0 on elliptic elements). φ_τ is a class function, homogeneous, and φ_τ(g⁻¹) = −φ_τ(g).

> Let g = g₁⋯g_r with each g_i positive or negative and s sign changes in the cyclic sequence. Then
> |φ_τ(g) − Σ_i φ_τ(g_i)| ≤ 3‖τ‖∞·s if g is loxodromic, and |Σ_i φ_τ(g_i)| ≤ (3s + 1)‖τ‖∞ if g is elliptic.

**Gaps.** Write the naive cyclic concatenation as a cyclic sequence of a-syllables separated by gaps containing 0, 1
or 2 b's. A gap holds 1 b inside a factor and between two factors of the same sign. It holds 2 b's at a
positive → negative junction (…a^e b · b a^{−f}…) and 0 b's at a negative → positive junction (…b a^{−f} · a^e b…).
So **exactly s gaps are even**.

**Reduction.** Free-product reduction merges two syllables across an even gap. In the result x + y, if x + y = 0 the
syllable disappears and its two outer gaps join, with parities adding. The final cyclic normal form has all gaps odd,
or it is elliptic.

**Potential.** Let Π be the number of even gaps, so Π = s at the start. A non-vanishing merge lowers Π by 1 and
changes the τ-sum by τ(x + y) − τ(x) − τ(y), which is at most 3‖τ‖∞ in absolute value. A vanishing merge changes the
τ-sum by −τ(x) − τ(−x) = 0 (τ is odd), and changes Π by −1 + ([g₁ + g₂ even] − [g₁ even] − [g₂ even]) ∈ {0, −2}.
Since Π ≥ 0 throughout, **at most s merges are non-vanishing**.

**Conclusion.** This gives the inequality. In the elliptic case at most one syllable of weight ≤ ‖τ‖∞ is left. Since
‖g‖ ≥ 2|φ_τ(g)|/‖τ‖∞ for loxodromic g, we get ‖g‖ ≥ 2(|Σφ_τ(g_i)|/‖τ‖∞ − 3s − 1) in all cases. ∎

**Corollary for the funnels.** For a funnel word with ab = (m, n) below {1, 2}, ρ̄c has 2n − m letters A and m − n
letters B, so φ_τ(ρ̄c) = τ(1)(2n − m) + τ(2)(m − n). Hence

  Σ_i φ_τ(g_i) = τ(1)(2n_u − m_u) + τ(2)(m_u − n_u), where u = (m_u, n_u) = ab Φ_eε(w).

Choosing τ(1), τ(2) ∈ {±1} with the signs of these two terms gives

  ‖ρ̄Φ_eε(w)‖ ≥ 2(‖Bu‖₁ − 3s(εw) − 1), where B = (−1, 2; 1, −1) and det B = −1.

Below {2, 5/2} the images have #p − #q = 5n − 2m = −χ, so Σφ_τ(g_i) = −τ(2)·χ(u) and
‖·‖ ≥ 2(|χ(u)| − 3s(εw) − 1). Here **only one direction is controlled**: p = a²b and q = a³b ~ p⁻¹, so every odd
weight sees only #p − #q.

**Numerical check.** The C scanner tests both inequalities for every (edge, ordering) pair it visits. There were 0
violations and no equality case on 3,571,024 pairs (`results/round45_twfam_funnel_scans.txt`, 'Proposition Q bound'
lines).

### 3.3 Theorem R (reduction to twist orbits on the {1, 2}-funnel)

Let ab w = v be primitive. This holds whenever χ(w) = ±1: χ is linear and integral, so d | ±1 when v = d·v′. Fix L.

**Finitely many u.** By §3.2, every {1,2}-funnel representative Φ_eε with ‖ρ̄Φ_eε(w)‖ ≤ L has
u = ab Φ_eε(w) = μ(Φ_eε)v in the finite set U_L = {u : ‖Bu‖₁ ≤ L/2 + 3s* + 1}, because B is unimodular.

**Each u gives at most two twist orbits.** For fixed u, {N ∈ GL₂(ℤ) : Nv = u} = N₀·Stab(v). Here
Stab(v) = ⟨T_v⟩ ⋊ ⟨σ_v⟩, T_v is the transvection fixing v and μ(τ_γ) = T_v for the Dehn twist about the primitive γ
with ab γ = v. The automorphisms with that abelianisation, modulo Inn F₂ ⊂ Σ, are therefore ψ₀τ_γ^k and
ψ₀σ̃τ_γ^k. So the cosets of length ≤ L lie in at most 2|U_L| twist orbits {Σψ₀τ_γ^k}.

**Infinite orbits.** In a twist orbit, ψ₀(γ) is primitive with ab = u, so g := ρ̄ψ₀(γ) ~ ρ̄(γ_u)^{±1}. If the orbit
meets the funnel infinitely often, then slope(u) ∈ [1, 2]. The reason is that det(c₁, u) stays bounded while the
columns grow, so their slopes tend to slope u. Then g is loxodromic (Proposition E) and the cosets Σψ₀τ^k are
pairwise distinct: Σψ₀τ^j = Σψ₀τ^k would give c ∈ C(g) with c h c⁻¹ = h g^{k−j}, which forces h ∈ E(g), and that is
impossible since ⟨g, h⟩ = Ḡ.

**Hence** ψ ↦ ‖ρ̄ψ(w)‖ is proper on the {1,2}-funnel if it tends to ∞ along every twist orbit. Properness fails iff
some twist orbit contains infinitely many {1,2}-funnel cosets of bounded length. A twist orbit with slope(u) = 2 has
one end in each funnel. ∎

What Theorem R does **not** give: each relevant twist orbit is infinite, and growth along it is Proposition G's
question. On the {2, 5/2}-funnel the bound controls only χ(u). The set {|χ(u)| ≤ K} is then not a finite union of
twist orbits: twisting around 5/2 adds multiples of (5, 2), and χ(5, 2) = 0.

## 4. Twist orbits

### 4.1 Proposition E (inversions only at slope 5/2)

**Reduction to D.** Rational points of ∂ℍ are either Γ-cusps, equivalent to ∞ or 0, or lie in the domain of
discontinuity. For the second case: if Γ contains no parabolic fixing p, the PSL₂(ℤ)-horoball at p embeds in Γ\ℍ, so
p is not a conical limit point. Points of the domain of discontinuity are equivalent to points of the free side
[1, 5/2]. Replacing u by Nu (N ∈ Γ, N = μ(σ)) does not change ρ̄(γ_u) up to conjugacy and inversion, since ρ̄σ ~ ρ̄.

**The cases.**

* Slope ∞ or 0: ρ̄(γ_u) ~ a^{±1} or b is elliptic of order r. Then τ^r acts trivially on cosets, so the orbit is finite.
* Slope in [1, 2]: ρ̄c(u) is a positive word in A, B with syllables {1, 2}, while its inverse has syllables {3, 4}.
  Their cyclic normal forms cannot be rotations of each other.
* Slope in (2, 5/2): c(u) is a positive word in P′ = xxy and Q′ = xxxyxxy containing both. So ρ̄c(u) is a cyclic word
  in p, q with no qq, and it contains pp (some Q′ is followed by P′). Its inverse contains (3, 3) and has no (2, 2),
  so it is not conjugate.
* Slope 5/2: g = a³ba²b and b g b = ba³ba² = g⁻¹.

**E(g).** In a free product with trivial edge stabilisers, E(g) acts faithfully on the axis of g. So E(g) is ℤ or
D∞, and it is D∞ iff g ~ g⁻¹. ∎

**Consequence.** On the {1, 2}-funnel, and in every twist orbit with u ∉ Γ·(5, 2), **no element of Ḡ inverts the
twisted element g**. The twist orbits with u ∈ Γ·(5, 2) are exactly those with χ(ψ₀(w)) = 0 for the representative in
D, where Proposition Q gives no information. Everything suspicious is concentrated there.

### 4.2 Proposition G (growth criterion)

**Setting.** Let (γ, δ) be a basis and w = ∏_{i=1}^r γ^{a_i}δ^{ε_i} cyclically, with ε_i = ±1. Since ab w ∥ ab γ, the
δ-exponent sum is 0. Under τ = τ_γ (δ ↦ δγ), δ^{+1} becomes δγ^k and δ^{−1} becomes γ^{−k}δ⁻¹, so

  τ^k(w) ~ ∏ γ^{a_i + kδ_i}δ^{ε_i}, with δ_i = [ε_{i−1} = 1] − [ε_i = −1] ∈ {−1, 0, 1} and Σδ_i = 0.

**(a) Some syllable is twisted.** δ_i = 0 for all i iff the ε_i alternate, i.e. iff w is conjugate into
⟨γ, δγδ⁻¹⟩ = Fix(τ). R44 Proposition D′ excludes this for every w with ρ̄(w) ~ ρ̄(c₅)^{±1}, in particular for every
member and for c₅.

**(b) Growth when no connector lies in E(g).** Let g = ρ̄ψ₀(γ) be loxodromic and group the image as
∏_{i∈I} g^{N_i}c_i, with N_i = a_i + kδ_i and fixed connectors c_i. If no c_i lies in E(g), each c_i·Axis(g) meets
Axis(g) in a compact segment of length D_i. This holds because Ḡ acts properly on its locally finite Bass–Serre tree,
and there two axes sharing a ray belong to commensurable elements. The broken-geodesic argument then gives
‖∏ g^{N_i}c_i‖ ≥ Σ_i(|N_i|‖g‖ − 2D_i) for large |k|. This is standard; only a sketch is given here.

**(c) What can go wrong.** By (b), a twist orbit can have bounded lengths only if some connector lies in E(g). After
merging such connectors, all net twists must then cancel. On the {1, 2}-funnel (Proposition E) this needs a connector
commuting with g. At u ∈ Γ(5, 2) a connector inverting g also works, since g^k c g^k = c when c inverts g. Note that
the twisted exponents sum to 0, so **every homogeneous quasimorphism is bounded along every twist orbit**: growth there
can only be proved with tree or length arguments, not with Proposition Q.

### 4.3 ι-pairing

Let ι = (x ↦ x⁻¹, y ↦ y⁻¹), so μ(ι) = −I, which is central. Then ψι and ιψ agree modulo Inn, and
ρ̄ψι(w) ~ ρ̄ι(ψ(w)) = θ(ρ̄ψ(w)) with θ(a) = a⁻¹, θ(b) = b.

* **Same length:** θ is an automorphism of Ḡ preserving the tree, so ‖ρ̄ψι(w)‖ = ‖ρ̄ψ(w)‖.
* **Distinct cosets:** −I ∉ Γ, so Σψι ≠ Σψ.
* **Condition (i) transfers:** θ negates the key of ρ̄(c₅) without reversing it, and the key is reversal-symmetric
  (rotation of the reversed key by 7 places). So θρ̄(c₅) ~ ρ̄(c₅)⁻¹, and Σψι satisfies (i) iff Σψ does, with ε
  flipped. ∎

The number of (i)-cosets is therefore even. R44's "3 cosets with (i)" for c₅ was a count inside explored balls. We
find exactly 4: 2 core and 2 funnel (§5.1).

Two further facts: c₅ = N′⁻¹P with palindromic blocks N′ and P, so ι(c₅) ~ c₅⁻¹. Nothing is claimed here about
whether the two cosets of an ι-pair give the same partner; that depends on (ii).

## 5. Computations (all bounded; none is a finiteness statement)

### 5.1 c₅

Both funnels to depth 16, 131,071 edges × 8 orderings each. Minimum length per depth (top {1,2} / top {2,5/2}):

| depth | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| {1,2} | 14 | 4 | 14 | 2 | 0 | 14 | 14 | 10 | 18 | 22 | 26 | 30 | 34 | 38 | 42 | 46 | 50 |
| {2,5/2} | 4 | 2 | 14 | 4 | 14 | 14 | 14 | 18 | 22 | 26 | 30 | 34 | 38 | 42 | 46 | 50 | 54 |

**Where the minima lie.** From depth 8 (top {1,2}) and depth 7 (top {2,5/2}) the minimum is attained along
L^k RLRLL in the mixed ordering 'X,y' and grows by exactly 4 per level. Along this ray the quantity Q of Proposition Q
grows by exactly 2 per step. On {1,2}, Q = ‖Bu‖₁ = 3, 5, …, 25 at depths 5–16 and **the length equals exactly 2Q**
from depth 8 on. On {2,5/2}, Q = |χ(u)| = 1, 3, …, 23 and the length is exactly 2Q + 8 from depth 7 on.

So along the minimal rays the length is governed by the quasimorphism quantity up to an additive constant. This is
far better than the proved error term 6s(εc₅) + 2 = 194 for these mixed orderings, and it is the evidence behind #3a
and Lead 3. Elliptic images occur, e.g. top{1,2}·LRLL with 'X,y'.

**(i)-cosets.**

* **Core:** Σid (ε = +1) and Σι (ε = −1), via `... core`.
* **Funnel:** the edge {16/7, 7/3} = top{2,5/2}·LRR, with c(7/3) = xxxyxxyxxy and
  c(16/7) = xxxyxxyxxyxxxyxxyxxyxxy, in two orderings:
  * 'Y,x' (x ↦ c(7/3)⁻¹, y ↦ c(16/7)), ε = +1;
  * 'y,X' (x ↦ c(7/3), y ↦ c(16/7)⁻¹), ε = −1. This one is R44's coset (7, −16, −3, 7): the matrices differ by
    m₁ ∈ Γ (exact test), and the coset gives the allowed partner of length 34.

These are an ι-pair. There is no other (i)-coset at depth ≤ 16, and from depth 13 to 16 every coset has length ≥ 38.
The scan found 48 (edge, ordering) pairs of length exactly 34 on the {1,2}-funnel and 26 on the {2,5/2}-funnel. Only
the two above satisfy the necklace condition.

### 5.2 Members of W_t (lengths 344 and 504, from `results/round41_twfam_short.txt`)

| word | s(εw) | top {1,2}: minima by depth | top {2,5/2}: minima by depth |
|---|---|---|---|
| 344-member | 98 or 108 | 384, 506, 732, 966, 1180, 1390, …, 2860 (d = 12): +210 per level from d = 4 | 582, 760, 970, 1180, …, 3070 (d = 12): +210 per level from d = 1 |
| 504-member | 136 or 144 | 540, 686, 1024, 1278, 1548, …, 3168 (d = 10): +270 per level from d = 3 | 814, 1064, 1318, 1588, …, 3478 (d = 10): +270 per level from d = 2 |

No (edge, ordering) pair has length ≤ 60. The (i)-cosets of both members are the 4 core cosets Σid, Σι,
Σ(x ↦ xxy, y ↦ x) and Σ(x ↦ YXX, y ↦ X), which form two ι-pairs. This agrees with R44 (4 cosets, partners T and t).

Proposition Q is useless for members as it stands, because s(εw) ≥ 98 makes 3s exceed the available Q. The stronger
form (#3a, s(w) instead of s(εw)) would not help either. The members' funnel lengths are nevertheless far above 34
everywhere scanned.

### 5.3 Twist families around the inversion point 5/2

Families top{2,5/2}·R^k·S: the twist about c(5/2) = xxxyxxy, whose image a³ba²b is inverted by b.

| word | families (S, ε) | k range | smallest increment over the last four steps |
|---|---|---|---|
| c₅ | 4088 (\|S\| ≤ 8) | 0..12 | 8 (16 families), 20 (84), 28, 40, 60, … |
| 344-member | 4088 (\|S\| ≤ 8) | 0..12 | 420 |
| 504-member | 2040 (\|S\| ≤ 7) | 0..10 | 540 |

No family stalls or decreases; along the bare ray (S empty) the c₅ lengths grow by 60 or 160 per step. These families
are not twist orbits in the sense of Theorem R (u changes by multiples of (5, 2)). They are the directions in which
Proposition Q sees nothing and an inversion is available, i.e. the most likely place for a bounded family. None was
found.

### 5.4 Exact length for the sign-preserving orderings of c₅ on the {1, 2}-funnel

**Formula.** c₅ = N′⁻¹P with positive blocks N′ = yxxxyxxxyxxyxxxyxxxyxxyxxxyxxxy and
P = xyxxyxxxyxxxyxxyxxxyxxxyxxyx, both palindromes. On the {1, 2}-funnel, ρ̄Φ_e = ρ₁Φ′_e for a positive Christoffel
automorphism Φ′_e, with letters x ↦ A (one syllable) and y ↦ B (one syllable). For the orderings 'x,y' and 'X,Y'
(similarly 'y,x', 'Y,X' with L and U swapped) the image is W₁⁻¹W₂, with W₁ = ρ₁Φ′(N′) and W₂ = ρ₁Φ′(P), cyclically.
Its length is 2(|Φ′N′| + |Φ′P| − 2·lcp − 2·lcs − 2), with lcp and lcs taken over the positive words Φ′N′ and Φ′P. N′ starts with yx and P with xy, while N′ ends with xy and P with yx.
c′(U)c′(L) and c′(L)c′(U) differ exactly in positions |c′(L)| and |c′(L)| + 1, which is the standard property of
Christoffel pairs, checked on examples. So lcp = n_L − 1 and lcs = n_U − 1, and

  ‖ρ̄Φ_e(c₅)‖ = 2(40·n_L + 15·n_U + 2) for 'x,y' and 'X,Y';
  ‖ρ̄Φ_e(c₅)‖ = 2(15·n_L + 40·n_U + 2) for 'y,x' and 'Y,X'.

Both are ≥ 114.

Here n_L and n_U are the numbers of syllables of ρ̄c(L) and ρ̄c(U). Hence **no (i)-coset of c₅ lies on the
{1,2}-funnel in a sign-preserving ordering**, and those lengths are proper. Everything small comes from the four mixed
orderings, where s(εc₅) = 32 and the images are dominated by xYx-type cascades.

Status: proved modulo the Christoffel-pair property (external, standard; e.g. Berstel–Lauve–Reutenauer–Saliola,
*Combinatorics on Words: Christoffel Words and Repetitions in Words*, 2008). Computed check:
`python3 experiments/round45_twfam_exact.py 9` finds 4092 (edge, sign-preserving ordering) pairs at depth ≤ 9 with
0 mismatches (an independent implementation from the C scanner). The top edge (n_L = n_U = 1) gives 114, which agrees
with Lemma ℓ: c₅ has k = 1 positive segment and no xYx or XyX, so 2(59 − 2) = 114.

## 6. What is open (precise)

1. **{1, 2}-funnel:** whether a connector c_i (Proposition G) can commute with g = ρ̄ψ₀(γ) along a twist orbit of
   Theorem R. If no connector ever does, ψ ↦ ‖ρ̄ψ(w)‖ is proper on the {1,2}-funnel for every member.
2. **{2, 5/2}-funnel:** no finite reduction is known. Proposition Q controls only χ(u), and the inversion point 5/2
   lies on its boundary. There, b inverts g, so an inverting connector could cancel twists.
3. Consequently Corollary C′ (finiteness of the (i)-cosets) remains **open** for every w, including c₅ and the members.
   The scans are computed bounds only.

## 7. Questions 2 and 3

Not attempted this round. No member with Δ = 1 was constructed beyond R44's w′, no PSL(2, q) quotient was killed,
and nothing new is known about Conjecture MC. The judgement was that Question 1 had a concrete theoretical opening:
the funnel structure and the quasimorphism bound.

## 8. Reproduction, checks and files

* `bash experiments/round45_twfam_run.sh WORKDIR` (about 6 minutes) recompiles the scanner, reruns every computation
  of §5 and writes the raw outputs into WORKDIR. A rerun reproduced all scan files byte for byte.
* `python3 experiments/round45_twfam_funnel.py check 3000` checks Proposition F and Lemma ℓ (independent Python
  implementation). `... core WORDFILE` gives the core cosets, and `... scan WORDFILE D` is a Python funnel scan; it
  agreed with the C scanner at depth 8 (identical minima and hits for c₅).
* `experiments/round45_twfam_funnel.c`: `funnel WORD TOP DEPTH MAXLEN [KEYWORD|- [PREFIX]]`. It prints lengths,
  u = ab Φ_eε(w), the Proposition Q quantity and its check, necklace hits and per-depth minima. PREFIX starts the
  search at top·PREFIX (twist families).
* `python3 experiments/round45_twfam_exact.py 9` (about 4 minutes): the exact formula of §5.4. Its output line is
  appended to `results/round45_twfam_funnel_scans.txt`, section (5).

Files written: `research/round-45-twfam.md`, `experiments/round45_twfam_funnel.py`,
`experiments/round45_twfam_funnel.c`, `experiments/round45_twfam_run.sh`, `experiments/round45_twfam_exact.py`,
`results/round45_twfam_funnel_scans.txt`, `results/round45_twfam_twist52.txt`. No Lean file this round. No
certificate: nothing was eliminated or separated.

## 9. Leads for Round 46

1. **Close the {1, 2}-funnel.** By Theorem R, Proposition E and Proposition G(b), properness there follows from the
   absence of connectors commuting with the twisted element. The connectors are images of alternating words
   y x^{a₁} Y x^{a₂} y ⋯ under positive Christoffel automorphisms followed by ρ₁. An extension of Lemma ℓ that
   controls the xYx/XyX cascades, or a "relative" version of the gap-parity potential measured along Axis(g), looks
   sufficient. The exact formula of §5.4 already settles the sign-preserving orderings for c₅.
2. **The {2, 5/2}-funnel and the inversion point 5/2.** The automorphism a ↦ a³ of Ḡ turns it into positive words in
   ab and a⁻¹b, so only #p − #q = −χ is quasimorphism-visible. Prove a Lemma ℓ-type exact formula for
   ρ₂ = (x ↦ a²b, y ↦ a³ba²b), and decide whether an inverting connector (b·g^j) can occur along R^k·S. All 10,216
   scanned families grow, with minimum increments 8, 420 and 540.
3. **Effective finiteness for the actual members, then Q2.** The members' funnel lengths start at 384 and 540 and grow
   by 210 and 270 per level. Prove a lower bound of this shape, for instance via the stronger Proposition Q (#3a, held
   in 3.57M cases) applied to a Whitehead-minimal representative with few sign changes. Then (i) holds only on the 4
   core cosets, and the |t| bound for those members follows by Corollary C′. Questions 2 and 3 (killing PSL(2, q)
   quotients of w′ while keeping Δ = 1, and MC) were not touched and remain as stated in the Round 45 plan.
