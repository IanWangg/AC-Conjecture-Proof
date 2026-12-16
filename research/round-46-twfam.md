# Round 46, track `twfam`: growth dichotomy along twist orbits (Theorem G), exact affinity at the inversion point 5/2 (Lemma N), Corollary C′ at level 34 for c₅ (two independent derivations), and the members on the {1,2}-funnel, on the slices k ≥ 1 of the {2,5/2}-funnel (Lemma N′) and, for the 344-member, on slice 0

**No disproof is claimed, and E562 is not eliminated.** All work this round went into Question 1, Corollary C′:
properness of ψ ↦ ‖ρ̄ψ(w)‖ on the Nielsen class of (a, b) in Ḡ = ℤ/5 ∗ ℤ/2, and in particular finiteness of the
(i)-cosets (ρ̄ψ(w) ~ ρ̄(c₅)^{±1}, length 34). Questions 2 and 3 (profinite, MC) were not attempted. Notation as in
`research/round-45-twfam.md` (R45): cosets Σψ ↔ conjugacy classes of ρ̄ψ; funnel cosets Σ Φ_e ε; u = ab Φ_eε(w);
s(εw) = number of cyclic sign changes; ‖·‖ = translation length on the Bass–Serre tree T of Ḡ (trivial edge
stabilisers, ‖g‖ = syllable length of the cyclic normal form).

## 0. Results

| # | Result | Status |
|---|---|---|
| 1 | **Theorem G (dichotomy along twist orbits).** Let g ∈ Ḡ be loxodromic and W_k = ∏_j g^{α_j+kδ_j}c_j (cyclic product, fixed c_j). Then either all W_k (k ∈ ℤ) are conjugate to one element, or ‖W_k‖ ≥ c\|k\| − C with c > 0. No hypothesis on the connectors: commuting and inverting connectors are absorbed. This replaces R45 Proposition G (a sketch assuming c_j ∉ E(g)). | **proved** (§2) |
| 2 | **Corollary G1.** A Theorem R orbit is finite (≤ 5 cosets) if the twisted element is elliptic; otherwise it has constant conjugacy class or only finitely many members of length ≤ L. Two different lengths in an orbit certify the second case. | **proved** (§3.1) |
| 3 | **Lemma N (exact affinity at 5/2).** With g = a³ba²b, p = a²b and W_k(V) = V(g^kp, g^{k+1}p) (= ρ̄Φ_eε(w) for e = top{2,5/2}·R^k·L·S′, V = Φ_{S′}(εw)): for cyclically reduced V (not (xY)^{±m}, (yX)^{±m}) and every k ≥ k₁(V), ‖W_k(V)‖ = 4Σ_long(k + β_j) + C(V); the increments are exactly 4N_long(V) ≥ 0. N_long, β_j, k₁ are read off the sign runs of V (§4.2). | **proved** (§4); **computed** checks with 0 mismatches: 293 random words, 558 Round 45 twist families (independent code), 248 funnel words (§4.5) |
| 3b | **Lemma N′ (below the threshold).** For 1 ≤ k < k₁(V) call a long block *degenerate* if k + β_j ∈ {0, −1}. If W_k(V) has no three cyclically consecutive degenerate blocks with alternating values (0, −1, 0) or (−1, 0, −1) (an *alternating triple*), the Lemma N path is still the axis, so ‖W_k(V)‖ ≥ Σ_j bridge_j ≥ 4(\|V\| − 2s(V)). Alternating triples can shorten the axis. | **proved** (§4.8); **computed**: 76,910 random pairs (V, k ≥ 1), 18,452 with degenerate blocks: 0 violations without alternating triples; 7 of the 41 pairs with an alternating triple fall below the bridge sum |
| 4 | **Lemma S (uniformity).** k₁(Φ_{S′}(εw)) ≤ 1 + ⌊s(εw)/2⌋ for every S′; N_long(V) ≥ max(\|V\| − 2s(V), \|λ(V)\|), λ(V) = m + n for ab V = (m, n). So every family top·R^k·L·S′ is non-decreasing in k from k₁* = 1 + ⌊s(εw)/2⌋ on. | **proved** (§4.3) |
| 5 | **No inverting connector for k ≥ k₁(V).** The connectors of W_k(V) are then p^{±1} and p^σg^βp^{−σ} (β ≠ 0), none in E(g) = ⟨g⟩ ⋊ ⟨b⟩; b-type (inverting/elliptic) connectors such as p g⁻¹ p = b a⁴ b occur only at the degenerate values k + β_j ∈ {0, −1}. (R45 lead 2.) | **proved** (§4.2) |
| 6 | **Corollary N.** The {2,5/2}-funnel cosets of an ordering ε with length ≤ L are finitely many if (a) every Theorem R orbit with \|2m − 5n\| ≤ K = L/2 + 3s(εw) + 1 and \|n\| ≤ (K + 2\|ab εw\|₁)(2k₁* + 3) is elliptic or takes two lengths, (b) the spine orbit top·R^k takes two lengths, (c) N_long ≥ 1 for the S′ that survive in slice k₁*. | **proved** (§4.4) |
| 7 | **c₅: Corollary C′ at level 34.** Only finitely many cosets Σψ of the Nielsen class of (a, b) have ‖ρ̄ψ(c₅)‖ ≤ 34; in particular c₅ has finitely many (i)-cosets. **Derivation 1** (§5): finiteness is invariant under w ↦ α(w) (α ∈ Aut F₂), and the Whitehead-minimal form w_min = xYXXXYxxx of c₅ has s(εw_min) = 2 for all 8 orderings, so all boxes are tiny (‖Bu‖₁ ≤ 24; \|2m − 5n\| ≤ 24, \|n\| ≤ 210). **Derivation 2** (§4.6–4.7): c₅ itself, boxes ‖Bu‖₁ ≤ 114 and, for the mixed orderings, \|2m − 5n\| ≤ 114, \|n\| ≤ 4440 (309,022 primitive u in the half-plane, 127 elliptic, all 617,790 loxodromic orbits take two lengths, `results/round46_twfam_chih_c5.txt`). | **proved**, conditional only on exact finite computations (**computed**, two independent derivations, C with Python re-checks); **non-effective** (no explicit list) |
| 8 | **Members (lengths 344, 504), {1,2}-funnel: finitely many (i)-cosets.** 142,376 resp. 246,536 orbits (half-plane) with ‖Bu‖₁ ≤ 342 resp. 450; the 129 resp. 193 orbits whose k = 0 member is an (i)-hit all take two lengths. | **proved** from #1, #2 and a finite computation (**computed**, §3.3; independent Python hit enumeration agrees); non-effective |
| 8b | **Members, {2,5/2}-funnel, slices k ≥ 1.** For e = top·R^k·L·S′ with k ≥ k₁(V), or with 1 ≤ k < k₁(V) and no alternating triple in W_k(V): ‖ρ̄Φ_eε(w)‖ ≥ 4(\|V\| − 2s(V)) ≥ 512 (344-member) resp. 864 (504-member), because both members are Whitehead-minimal (\|V\| ≥ 344, 504) and s(V) ≤ 108, 144. The spine orbits take two lengths (R45 data). So, apart from finitely many spine cosets, (i)-cosets of the members on the {2,5/2}-funnel lie in slice k = 0 or in slices with an alternating triple; for \|S′\| ≤ 8 there are none of the latter (all 212 resp. 178 pairs (S′, k) with 1 ≤ k < k₁(V) ≤ 4 checked). **Slice 0, 344-member:** finitely many (i)-cosets (box \|2m − 5n\| ≤ 342, \|n\| ≤ 1086: 225,936 u, all 103 W_0-hit orbits take two lengths). | **proved** (Lemmas N, N′, S; §6); the \|S′\| ≤ 8 statement and the slice-0 box are **computed** (Python re-check of all hit rows) |
| 9 | **Open.** 504-member: slice k = 0 of the {2,5/2}-funnel. It reduces to the finite box \|2m − 5n\| ≤ 450, \|n\| ≤ 1410, about 3.9·10⁵ u, not run (about 1.5 h). Both members: slices with an alternating triple for \|S′\| > 8. Effective bounds (explicit list of (i)-cosets, explicit \|t\|); Proposition Q with s(w); Questions 2, 3. | **open** |

**Caution (computed).** Orbits can be flat over several consecutive k and still grow: u = (4, 1) gives
114, 94, 74, 54, 34, 14, 14, 14, 14, 34, 54, …. A window k ∈ {−1, 0, 1} flagged 10 such orbits as constant; wider
windows resolve all of them. In the proofs only *non-constancy* verdicts (two different printed lengths) and
*ellipticity* of the twisted element are used; "constant on a window" is never used as evidence of constancy.

## 1. What had to be shown

By R45 (Proposition F) the coset space is 28 core cosets plus the {1,2}- and {2,5/2}-funnels. R45 Proposition Q and
Theorem R reduce the {1,2}-funnel to finitely many orbits of one Dehn twist τ_γ (ab γ = ab w): the cosets of length
≤ L lie in the orbits {Σψ₀τ_γ^k}, {Σψ₀σ̃τ_γ^k} for u in U_L = {u : |2n − m| + |m − n| ≤ L/2 + 3s* + 1},
s* = max_ε s(εw), and along such an orbit ρ̄ψ₀τ_γ^k(w) ~ w′(g, h^{±1}g^k) with g = ρ̄(γ_u), h = ρ̄(δ_u), w = w′(γ, δ).
Missing were growth along every orbit and any reduction at all for the {2,5/2}-funnel, where Proposition Q controls
only χ(u) = 2m − 5n and the twist about the slope 5/2 (image a³ba²b, inverted by b) moves u inside the strip |χ| ≤ K.

## 2. Theorem G

**Theorem G.** Let g ∈ Ḡ be loxodromic with axis A. Let E := Stab(A) (virtually cyclic: E = ⟨g₀⟩ or ⟨g₀⟩ ⋊ ⟨t⟩
with t an involution reversing A, g = g₀^m, ℓ₀ = ‖g₀‖). Let W_k = ∏_{j=1}^r g^{α_j+kδ_j}c_j be a cyclic product with
fixed c_j ∈ Ḡ and α_j, δ_j ∈ ℤ. Then either

* (A) all W_k, k ∈ ℤ, are conjugate in Ḡ to one element, or
* (B) there are c > 0 and C with ‖W_k‖ ≥ c|k| − C for all k ∈ ℤ.

**Lemma G0.** If c ∉ E then A ∩ cA contains at most ℓ₀ edges.

*Proof.* Suppose A ∩ cA contains a segment σ of ℓ₀ + 1 edges. Both g₀ and c g₀^{±1}c⁻¹ (sign chosen so that both
translate σ in the same direction) translate their axes A and cA by ℓ₀, so they map the first edge e of σ to the same
edge of σ. Then g₀⁻¹ c g₀^{±1} c⁻¹ fixes e, hence is 1 (edge stabilisers are trivial). So c g₀^{±1}c⁻¹ = g₀ and
cA = A, i.e. c ∈ E. ∎

*Proof of Theorem G.* Call k ↦ g₀^{μ+kν} a *translation block* and k ↦ t g₀^{μ+kν} a *reflection block*. Since
t g₀^i t = g₀^{−i}, products of such affine E-blocks are affine E-blocks. Start from the cyclic sequence of pieces
(blocks g₀^{m(α_j+kδ_j)} alternating with connectors c_j) and apply, as long as possible:

* (M1) a connector lying in E is an affine E-block with ν = 0: merge it with the neighbouring blocks;
* (M2) a translation block with ν = 0 is a constant element: merge it into the neighbouring connectors (two adjacent
  connectors are multiplied into one).

Each step lowers the number of pieces and is independent of k. At the end either

* (T1) there is no connector: W_k is, up to cyclic permutation, one affine E-block. A translation block with ν ≠ 0
  gives (B) (‖W_k‖ = |μ + kν|ℓ₀), ν = 0 gives (A), and a reflection block is an involution for every k, all of which
  are conjugate to b in Ḡ, so (A). If everything merged into one connector: (A). Or
* (T2) there are r′ ≥ 1 connectors c′_j ∉ E, separated by affine E-blocks B_j(k), each a reflection block or a
  translation block with ν_j ≠ 0.

In case (T2) use one line L_j = h_j(k)A per block (h_j(k) = product of the pieces before B_j). In the coordinates of
L_j the previous line is c′_{j−1}^{−1}A and the next one is B_j(k)c′_jA. The *arrival region* R^a_j = π_A(c′_{j−1}^{−1}A)
and π_A(c′_jA) are fixed (a point or ≤ ℓ₀ edges, Lemma G0); the *departure region* is R^d_j(k) = B_j(k)π_A(c′_jA). A
translation block moves it by (μ_j + kν_j)ℓ₀, a reflection block reflects it in a point moving by ν_jℓ₀/2 per step;
either way dist(R^a_j, R^d_j(k)) ≥ |ν_j|ℓ₀|k| − C_j. Once all these distances are positive (|k| ≥ k₀), the path that
runs on each line from its arrival to its departure region has no backtracking (it enters each line on one side and
leaves on the other, and consecutive lines meet in at most ℓ₀ edges or are joined by a bridge). It is W_k-invariant,
hence the axis, and ‖W_k‖ ≥ Σ_j dist(R^a_j, R^d_j(k)) ≥ c|k| − C, c = Σ_j|ν_j|ℓ₀. Enlarge C for |k| < k₀. ∎

**Remarks.** (1) A constant orbit must collapse completely (T1). (2) k₀ is not explicit, so the finiteness results
below are **non-effective**. (3) In (B) growth holds in both directions; on a funnel direction (k ≥ 0) only finitely
many k give ‖W_k‖ ≤ L.

## 3. The {1,2}-funnel

### 3.1 Corollary G1

A Theorem R orbit is W_k = w′(g, h^{±1}g^k); writing w′ = ∏ γ^{a_i}δ^{ε_i} gives W_k ~ ∏ g^{a_i+kδ_i}(h^{±1})^{ε_i},
the shape of Theorem G (R45 §4.2). If g is elliptic, g^r = 1 with r ∈ {1, 2, 5}, so ρ̄ψ₀τ^{k+r} = ρ̄ψ₀τ^k and the orbit
has at most 5 cosets. If g is loxodromic, Theorem G applies. Hence: if every loxodromic orbit through U_L takes two
lengths, the {1,2}-funnel has finitely many cosets of length ≤ L. For (i)-cosets alone it suffices that every orbit
whose k = 0 member is an (i)-hit takes two lengths (a constant orbit with non-hit W_0 has no hits).

*Half-plane reduction.* prim_basis(−u) = ι(prim_basis(u)) with ι = (x ↦ x⁻¹, y ↦ y⁻¹), and ρ̄ι = θρ̄ with
θ = (a ↦ a⁻¹, b ↦ b), so the orbit at −u is θ of the orbit at u: same lengths. θ(ρ̄c₅) ~ ρ̄(c₅)⁻¹ (necklace
(4,3,3,2,3,3,2,3,3,4,3,2,2,3,2,2,3) is a rotation of the inverse's necklace), so the hit sets correspond too.

### 3.2 c₅

`experiments/round46_twfam_orbits.c` enumerates the primitive u in the box, builds the Christoffel basis (γ_u, δ_u)
(ab γ_u = u) and evaluates W_k = w′(g, h^{±1}g^k) exactly in Ḡ; for c₅, (γ, δ) = (XXY, XY), ab c₅ = (−2, −1),
β⁻¹ = (yX, YxY) (checked to be inverse). With K = 114 = 17 + 3·32 + 1 (s* = 32, L = 34) and k ∈ [−3, 3]:

    # orbits 31872 const 220 elliptic 660 necklace-hits 528        (results/round46_twfam_orbits12_c5_K114.txt)

All 220 orbits with constant length on [−3, 3] are elliptic (u Γ-equivalent to a cusp, e.g. (0, ±1), (5, ±1),
(10, 1), (5, 9)); every loxodromic orbit takes two lengths. 31,872 = 2·15,936 agrees with an independent Python count
of primitive u. **Second check:** `round46_twfam_xcheck.py` (independent Python group code `round46_twfam_gbar.py`)
recomputed all 528 hit rows and 400 random rows, including the ELL/LOX and CONST/VAR flags: 0 mismatches; an
independent Python enumeration of all W_0-hits over the 7,968 half-plane u found the same 70 hits (symmetric
difference 0).

### 3.3 The members

Members of lengths 344 and 504 from `results/round41_twfam_short.txt`; γ = XXXYXXYXXY, δ = XXY (ab = (−7, −3)),
β⁻¹ = (yyyX, YxYYYxYYY); K = 17 + 3s* + 1 with s* = 108 resp. 144. Fast mode (half-plane of u, k = 0, and k = ±1 for
W_0-hits):

    m344: # FAST: orbits with W_0 not ~ rho(c5)^{+-1}: 142247; W_0-hit orbits non-constant on k in {-1,0,1}: 129   (129 hits)
    m504: # FAST: orbits with W_0 not ~ rho(c5)^{+-1}: 246343; W_0-hit orbits non-constant on k in {-1,0,1}: 193   (193 hits)

Every hit orbit takes two lengths (typically 5830, 34, 6362), so the {1,2}-funnel holds finitely many (i)-cosets of
each member. **Second check:** all 129 and 193 hit rows recomputed in Python: 0 mismatches; and an independent Python
enumeration of all W_0-hits (which also tests the C program's "non-hit" verdicts) found the same hit set on
sub-boxes: 6,088 half-plane u with ‖Bu‖₁ ≤ 100 (21 hits) for the 344-member and 3,932 u with ‖Bu‖₁ ≤ 80 (15 hits) for
the 504-member, symmetric difference 0. Finiteness of *all* member cosets of length ≤ 34 on this funnel was not computed.

## 4. The {2,5/2}-funnel: Lemma N

### 4.1 Setting

g = a³ba²b = ρ̄(c(5/2)), p = a²b = ρ̄(c(2)), ρ̄Φ_top = (x ↦ p, y ↦ g) for top = {2, 5/2}. Children: Φ_e∘L, Φ_e∘R with
L = (x ↦ x, y ↦ yx), R = (x ↦ yx, y ↦ y). Every edge of the {2,5/2}-funnel is top·R^k (the *spine*) or top·R^k·L·S′,
and ρ̄Φ_{top R^k L} = (x ↦ g^kp, y ↦ g^{k+1}p), so

    ρ̄ Φ_{top·R^k·L·S′} ε(w) = W_k(V),   V = Φ_{S′}(εw),   W_k(V) := V(g^k p, g^{k+1} p),

with Φ_{S′} a positive automorphism (checked by direct evaluation on 40 random (ε, S′, k): 0 mismatches). The spine is
the single twist orbit εw(g^kp, g), covered by Theorem G.

**Geometry of A = Axis(g) (proved by hand; also computed).** Edges of T are the elements of Ḡ (edge h joins h⟨a⟩ and
h⟨b⟩). A runs through the edges …, ba³b, ba³, b, 1, a³, a³b, a³ba², g, … (g shifts by 4). pA contains …, ba², b, 1, a²,
a²b, … and p⁻¹A = ba³A contains …, ba³ba³, ba³b, ba³, ba, bab, …. With A ≅ ℝ, g acting as +4:

* I₋ := A ∩ p⁻¹A = {ba³b, ba³} = [0, 2], I₊ := A ∩ pA = {b, 1} = [2, 4], and A = ⊔_j g^j(I₋ ⊔ I₊);
* A ∩ p²A is the single vertex ⟨a⟩; p g⁻¹ p = b a⁴ b (elliptic); E(g) = ⟨g⟩ ⋊ ⟨b⟩ (g is not a proper power).

Computed confirmation: ‖g^M p g^{±M} p⁻¹‖ = 8M / 8M − 4 (overlap 2), and dist(p⁻¹A, g^jpA) = 2|2j + 1| − 2
(j = −3…3: 8, 4, 0, 0, 4, 8, 12).

### 4.2 Block structure and Lemma N

Let V = z₁⋯z_n be cyclically reduced. A positive letter becomes g^{k+[z=y]}p, a negative one p⁻¹g^{−(k+[z=Y])}. At a
junction (+,−) the pair p p⁻¹ cancels, at (−,+) two g-powers meet, at (+,+) a p and at (−,−) a p⁻¹ remains. So
W_k(V) is cyclically ∏_j g^{e_j(k)}s_j with *separators* s_j = p inside positive runs and p⁻¹ inside negative runs,
and the *blocks* are:

* an interior letter of a run of length ≥ 3: e_j = σ(k + β), σ = sign of the run, β ∈ {0, 1};
* a *chain*: the last letter of a run of length ≥ 2, the c ≥ 0 following one-letter runs, and the first letter of the
  next run of length ≥ 2. Reducedness forces the chain to read x Y x Y …, y X y X …, X y X y … or Y x Y x ….
  * c odd: both end runs have the same sign σ and e_j = σ(k + β_j), β_j ∈ {−q, q + 1}, q = (c + 1)/2 (xYxYx gives
    k − 2, yXyXy gives k + 3): a **long** block;
  * c even: the end runs have opposite signs and e_j = β_j = ±(c + 2)/2 ≠ 0: a **bounded** block.

N_long(V) = number of long blocks, k₁(V) = max(1, max_long(1 − β_j)). (If all runs have length 1, V = (xY)^{±m} or
(yX)^{±m} and W_k(V) = g^{∓m}; impossible in the orbit of c₅, whose minimal length is 9. One-signed V: all blocks
are interior blocks.)

**Lemma N.** For every k ≥ k₁(V), W_k(V) is loxodromic and ‖W_k(V)‖ = 4Σ_long(k + β_j) + C(V) with C(V) independent
of k. In particular ‖W_{k+1}(V)‖ − ‖W_k(V)‖ = 4N_long(V) for k ≥ k₁(V).

*Proof.* One line per block; consecutive lines differ by one separator. In the coordinates of the line of a block with
separators s_in before and s_out after, the arrival interval is A ∩ s_in⁻¹A = I_{−sgn s_in} and the departure
interval is g^{e}(A ∩ s_outA) = I_{sgn s_out} + 4e; consecutive lines meet exactly in the shared interval (2 edges).

* Long block, σ = +1 (s_in = s_out = p): [0, 2] and [4e + 2, 4e + 4], disjoint at distance 4e if e = k + β ≥ 1;
* long block, σ = −1 (s_in = s_out = p⁻¹): [2, 4] and [4e, 4e + 2], distance 4|e| if e = −(k + β) ≤ −1;
* bounded block (s_in = p^σ, s_out = p^{−σ}): I_{−σ} and I_{−σ} + 4β, distance 4|β| − 2 ≥ 2.

So for k ≥ k₁(V) arrival and departure intervals are disjoint on every line, and the path running on each line from
arrival to departure enters each overlap J = L_j ∩ L_{j+1} from L_j ∖ J and leaves into L_{j+1} ∖ J: no backtracking.
It is W_k-invariant, hence the axis. Its length per period is the sum of these distances plus the traversed parts of
the overlaps, which depend only on (s_in, sign e, s_out) of neighbouring blocks, fixed for k ≥ k₁(V); long blocks
contribute exactly 4(k + β_j). ∎

For k < k₁(V) a long block with k + β ≤ −2 still has a positive gap (distance 4(|k + β| − 1)); only k + β ∈ {0, −1}
is degenerate: the block disappears (leaving p^{2σ}) or leaves p^σg^{−σ}p^σ, which is b a⁴ b or its inverse, an
elliptic connector. This explains the R45 families whose increment changes once (m344: 540 → 548 at k = 10, a block
|k − 10| turning around).

### 4.3 Lemma S (uniformity)

(a) If Φ is positive (Φ(x), Φ(y) positive words) then s(Φ(V)) ≤ s(V): the image is an alternating product of
positive and negative words, and free reduction only shortens or deletes them. (b) For V = Φ_{S′}(εw) the number of
runs is s(V) ≤ s(εw); a chain has c ≤ s(V) − 1 one-letter runs, so q ≤ s(εw)/2 and k₁(V) ≤ 1 + ⌊s(εw)/2⌋ =: k₁*.
(c) N_long(V) ≥ Σ_{runs of length ≥ 2}(l − 2) ≥ |V| − 2s(V); and N_long(V) ≥ |λ(V)|, because long blocks carry sign
sum ±1, bounded blocks 0, and the signs of all letters add up to λ(V) = #positive − #negative = m + n (ab V = (m, n)).

Consequently every family top·R^k·L·S′ is non-decreasing in k from k₁* on. For c₅: k₁* = 2 (sign-preserving
orderings, s = 2) and 17 (mixed, s = 32); for the members k₁* ≥ 50.

### 4.4 Corollary N (reduction to a finite computation)

Fix ε, s = s(εw), L, K = L/2 + 3s + 1, and ξ₀ = m_{k₁*+1} where m_j = (2 + 5j)/(1 + 2j) (5 − 2m_j = 1/(1 + 2j)).

* **Slices k ≤ k₁*.** Their edges have both endpoints m_L/n_L < m_U/n_U in [2, ξ₀]. With (a, b) = ab(εw),
  u = a(m_L, n_L) + b(m_U, n_U); put ξ = m_U/n_U and err = a(m_L − ξn_L), |err| ≤ |a| (Farey neighbours). Then
  χ(u) = n_u(2ξ − 5) + 2err, so Prop. Q (|χ(u)| ≤ K) gives |n_u| ≤ (K + 2|a| + 2|b|)(2k₁* + 3), and u lies in a finite
  box. All ψ with ab ψ(w) = u form two twist orbits (Theorem R's algebra, region-independent); by Theorem G the slices
  have finitely many cosets of length ≤ L if every orbit through the box is elliptic or takes two lengths.
* **k > k₁*.** ‖W_k(V)‖ ≥ ‖W_{k₁*}(V)‖ (Lemma S), so only the finitely many S′ with ‖W_{k₁*}(V)‖ ≤ L matter, and if
  N_long(V) ≥ 1 for each of them, Lemma N leaves finitely many k.
* **Spine.** One twist orbit; Theorem G.

### 4.5 Checks of Lemma N (computed)

`experiments/round46_twfam_near52.py` computes the blocks, N_long and k₁(V) from V, evaluates W_k(V) exactly in Ḡ and
compares the increments with 4N_long from k₁(V) on:

* `random 300 30 1`: 293 random cyclically reduced words, 0 mismatches (7 degenerate (xY)^m words skipped);
* `ident 40`: W_k(Φ_{S′}(εw)) ~ ρ̄Φ_{top R^k L S′}ε(c₅), 40 random cases, 0 mismatches;
* `r45`: the Round 45 lengths (`results/round45_twfam_twist52.txt`, independent code) of 510 c₅ families (every 4th),
  32 344-member and 16 504-member families (every 64th) of the form top·R^k·L·S′: all lengths reproduced and all
  increments equal to 4N_long from k₁(V) on, 0 mismatches;
* `funnel c5 4 2`: all 248 (ε, S′) with |S′| ≤ 4: increments, k₁(V) ≤ 1 + ⌊s/2⌋, s(V) ≤ s(εw) and
  N_long ≥ |V| − 2s(V) all hold, 0 violations; the largest k₁(V) seen is 4 (ε = X,y, S′ = LRLL, 12 runs, a chain of 5);
* `geom`: the axis facts of §4.1 (overlaps 2, 2, 0; dist(p⁻¹A, g^jpA) = 2|2j + 1| − 2; p g⁻¹ p = b a⁴ b), the Whitehead
  reduction of c₅ and N_long of the four λ = 0 words of §4.7.

### 4.6 c₅, sign-preserving orderings

s(εw) = 2: k₁* = 2, ξ₀ = 17/7, K = 24, |ab εw|₁ = 3, box |2m − 5n| ≤ 24, |n| ≤ 30·7 = 210.

    chi  24 4 210:   # orbits 12432 const 16 elliptic 52 necklace-hits 58            (all 16 window-constant orbits elliptic)
    chih 24 4 210 0: primitive u (half-plane) 3108, elliptic 13, loxodromic orbits non-constant 6190, constant on the window 0

Python re-check of all 58 hit rows and 200 random rows of the chi run: 0 mismatches. Spine (R45 data): 144, 304,
464, … (x,y and X,Y) and 194, 254, 314, … (y,x and Y,X). Condition (c): the Aut(F₂)-orbit of c₅ has minimal cyclic
length 9 (greedy Whitehead reduction 59 → 44 → 29 → 19 → 14 → 9, ending at xYXXXYxxx; computed), so |V| ≥ 9 and
N_long(V) ≥ |V| − 4 ≥ 5.

### 4.7 c₅, mixed orderings

s(εw) = 32: k₁* = 17, ξ₀ = m₁₈, K = 114, box |2m − 5n| ≤ 114, |n| ≤ 120·37 = 4440. The certificate mode `chih`
(half-plane; elliptic g skipped; otherwise W_k at k = 0, 1, −1, 2, … until two lengths differ; the Christoffel pair
is built directly by c(m,n)_i = y iff ⌊in/N⌋ > ⌊(i−1)n/N⌋, N = m + n, and d = c(m_L, n_L) with m n_L − n m_L = 1,
self-checked at start against the Stern–Brocot construction for all m ≤ 400, n ≤ 60):

    chih 114 4 4440 0: primitive u (half-plane) 309022, elliptic 127, loxodromic orbits non-constant 617790
                       (max |k| needed 2), constant on the window 0          (results/round46_twfam_chih_c5.txt, 22 min)

**Second check:** `round46_twfam_xcheck.py box c5 114 4440 8 46` takes 8 random u of this box (4 with n ≥ 2220; largest
n = 4423). It uses independent Python code: Stern–Brocot Christoffel words and the Python group arithmetic. All 16
orbits are loxodromic and take two lengths among k ∈ {0, 1, −1, 2}, as the C run says (319 s). The `chih` mode also
reproduces the `chi` verdicts on the small box of §4.6.

Spine (R45 data): 4, 184, 344, … (X,y and x,Y) and 134, 74, 14, 54, 114, … (Y,x and y,X): two lengths each.
Condition (c): for mixed ε, ab(εw) ∈ {±(2, −1), ±(1, −2)}, so λ(V) = ±(2|Φ_{S′}(x)| − |Φ_{S′}(y)|) resp.
±(2|Φ_{S′}(y)| − |Φ_{S′}(x)|). If the first vanishes, the Farey determinant 1 = |m_x n_y − n_x m_y| =
|Φ(x)|·|2m_x − m_y| forces |Φ_{S′}(x)| = 1, |Φ_{S′}(y)| = 2, i.e. S′ = L; symmetrically S′ = R. For these four words
(ε ∈ {X,y; x,Y} with S′ = L and ε ∈ {Y,x; y,X} with S′ = R) N_long = 10 (computed; lengths 44, 4, 44, 84, … and
124, 164, 204, …). So N_long(V) ≥ 1 for every S′.

**Conclusion (derivation 2 of result #7).** Core: 28 cosets. {1,2}-funnel: §3.2. {2,5/2}-funnel: §4.6 and §4.7 with
Corollary N. So only finitely many cosets Σψ have ‖ρ̄ψ(c₅)‖ ≤ 34. The argument is non-effective (Theorem G), so the
(i)-cosets are not listed; R45 found 2 core cosets and one funnel edge (two orderings) up to depth 16.

### 4.8 Lemma N′: slices 1 ≤ k < k₁(V)

Fix k ≥ 1. With the lines and intervals of the proof of Lemma N, the arrival and departure intervals on a line (2 edges
each) are at distance 4(k + β) (long, k + β ≥ 1), 4(|k + β| − 1) (long, k + β ≤ −2) or 4|β| − 2 ≥ 2 (bounded); interior
blocks have k + β ≥ 1. The only other case is a **degenerate** long block, k + β ∈ {0, −1}: the two intervals meet in
one vertex v_j (for σ = +1: [0, 2] and [2, 4], v = 2 = b⟨a⟩, if k + β = 0; [0, 2] and [−2, 0], v = 0 = ba³b⟨a⟩, if
k + β = −1). Call three cyclically consecutive degenerate blocks with values (0, −1, 0) or (−1, 0, −1) an
**alternating triple**. (Adjacent degenerate blocks share a separator, hence have the same sign σ.)

**Lemma N′.** If W_k(V) (k ≥ 1) has no alternating triple, the path of Lemma N (on each line the bridge between
arrival and departure interval, between lines the shared 2-edge interval where needed) is the axis of W_k(V), and
‖W_k(V)‖ ≥ Σ_j bridge_j ≥ 4·#(interior blocks) ≥ 4(|V| − 2s(V)).

*Proof.* It suffices to show the path is locally injective; it is W_k-invariant by construction. At the end points of
a bridge of positive length this holds as in Lemma N: the incoming and outgoing edges lie on different sides of a
shared interval, or on two lines at an end point of their intersection, where they diverge. Remaining are the touching
vertices v_j of degenerate lines L_j. There the path enters by an edge of L_{j−1} or of the arrival side of L_j and
leaves by an edge of L_{j+1} or of the departure side of L_j. (i) L_{j−1} ∩ L_{j+1} = {v_j}: in the frame of L_j
(σ = +1) it is p⁻¹A ∩ pA = p⁻¹(A ∩ p²A), a single vertex, resp. p⁻¹A ∩ g⁻¹pA = p⁻¹(A ∩ b a⁴ b A), a single vertex,
since b a⁴ b = p g⁻¹ p fixes b⟨a⟩ and rotates its five edges b aⁱ by i ↦ i + 4, while A uses i ∈ {0, 3}. So an
isolated degenerate block, and every run of degenerate blocks whose consecutive touching vertices differ, cause no
backtracking. (ii) Consecutive touching vertices coincide exactly for adjacent values (0, −1) and (−1, 0). Edge
labels at the common vertex, computed from the edge lists of §4.1:
for (0, −1) at b⟨a⟩ the lines are p⁻¹A {1, 3}, A {0, 3}, pA {0, 2}, b a⁴ b A {2, 4} (label i for the edge b aⁱ). The
path enters by 3 or 1 and leaves by 2 or 4.
For (−1, 0) at ba³b⟨a⟩ the lines are p⁻¹A {0, 3}, A {0, 2}, g⁻¹pA {2, 4}, g⁻¹p²A {1, 4} (label i for ba³b aⁱ). The
path enters by 0 or 3 and leaves by 4 or 1.
In both cases the entry and exit labels are disjoint, so there is no backtracking. A third alternating block adds the
line b a⁴ b p A {1, 4}, whose exit edge 1 equals the entry edge from p⁻¹A: this is the excluded case. (iii) σ = −1
reduces to σ = +1 by V ↦ V⁻¹, which inverts W_k, reverses the block order and keeps the values k + β. The bound is
the sum of the bridges, and interior blocks contribute 4(k + β) ≥ 4 each, which gives at least 4(|V| − 2s(V))
(Lemma S(c)). ∎

*Computed checks* (`round46_twfam_near52.py nprime 30000 2`): 76,910 pairs (V, k ≥ 1) for random words with many short
runs. 18,452 have degenerate blocks, 2,357 have ≥ 2 and 287 have ≥ 3 consecutive ones. The 76,869 pairs without an
alternating triple show 0 violations of ‖W_k‖ ≥ Σ bridges (including the parity ‖W_k‖ ≡ Σ bridges mod 2). This
includes 706 pairs with coinciding touching vertices, i.e. case (ii). Of the
41 pairs with an alternating triple, 7 have ‖W_k‖ < Σ bridges, so the hypothesis is needed.

## 5. Derivation 1 of result #7: the Whitehead-minimal representative of c₅

**Lemma W (proved).** For α ∈ Aut(F₂), Σψ ↦ Σψα is a bijection of the coset space Σ\Aut(F₂), and
ρ̄(ψα)(w) = ρ̄ψ(α(w)). Hence the set of cosets with ‖ρ̄ψ(w)‖ ≤ L (resp. with ρ̄ψ(w) ~ ρ̄(c₅)^{±1}) is finite for w iff
it is finite for α(w). All of R45 (Proposition F, Proposition Q, Theorem R) and Lemmas N, S apply to any word.

Greedy Whitehead reduction (the 12 type-II Whitehead automorphisms of F₂; by peak reduction the end point has minimal
length) takes c₅ through lengths 59 → 44 → 29 → 19 → 14 → 9 to **w_min = xYXXXYxxx** (cyclically x⁴YX³Y),
ab w_min = (1, −2). Every signed ordering of w_min has exactly two sign runs: **s(εw_min) = 2 for all 8 orderings**
(for c₅ itself the mixed orderings have s = 32). So L = 34 gives K = 17 + 6 + 1 = 24 everywhere, k₁* = 2, and the
{2,5/2} box is |2m − 5n| ≤ 24, |n| ≤ (24 + 2·3)·7 = 210 for every ordering. Basis γ, δ = prim_basis((1, −2)),
β⁻¹ = (xYY, Y).

    {1,2}  : orbits 12 24 4:  # orbits 1440 const 28 elliptic 72 necklace-hits 80      (all 28 window-constant orbits elliptic)
    {2,5/2}: chih 24 4 210 0: primitive u (half-plane) 3108, elliptic 13, loxodromic orbits non-constant 6190
             (max |k| needed 2), constant on the window 0
    spines : x,y X,y x,Y X,Y: 14, 34, 54, 74, …;   y,x Y,X: 24, 24, 24, 24, 32, 40, …;   Y,x y,X: 24, 24, 24, 32, 40, …
    (c)    : |V| ≥ 9 (minimal length), s(V) ≤ 2, so N_long(V) ≥ 5 (computed minimum over |S′| ≤ 6: 5)

All loxodromic orbits in both boxes take two lengths, all spines take two lengths, so by Theorem G, Corollary N and
Lemma W the cosets with ‖ρ̄ψ(c₅)‖ ≤ 34 are finitely many. This derivation shares only the group arithmetic of the C
program with derivation 2 (different word, different u-sets and orbits), and the arithmetic is cross-checked in
Python (§3.2, §4.6). (Remark: R45's quasimorphism bound with s(εw) is far stronger on w_min than on c₅; the R45
lead to use a Whitehead-minimal representative with few sign changes works perfectly for c₅. For the members the
greedy reduction does nothing: they are already Whitehead-minimal, with s(εw) ∈ {98, 108} and {136, 144}.)

## 6. The members on the {2,5/2}-funnel (result #8b)

For k ≥ k₁(V), Lemma N gives ‖W_k(V)‖ = Σ over lines of nonnegative distances ≥ Σ_long 4(k + β_j) ≥ 4N_long(V), and
Lemma S(c) gives N_long(V) ≥ |V| − 2s(V). Both members are Whitehead-minimal (greedy reduction finds no shorter
word), so |V| ≥ 344 resp. 504 for every V = Φ_{S′}(εw), while s(V) ≤ s(εw) ≤ 108 resp. 144. Hence

    ‖ρ̄Φ_{top·R^k·L·S′}ε(w)‖ ≥ 4(344 − 216) = 512   resp.   ≥ 4(504 − 288) = 864     for all k ≥ k₁(V),

and by Lemma N′ the same bound holds for 1 ≤ k < k₁(V) whenever W_k(V) has no alternating triple.

The spine orbits take two lengths (R45 data: 750, 926, …; 710, 938, …; 582, 1094, …; 590, 1022, … and 1138, 1326, …;
1110, 1414, …; 814, 1650, …; 898, 1606, …), so by Theorem G they contain finitely many (i)-cosets. Therefore
**(i)-cosets of the members on the {2,5/2}-funnel can only occur on finitely many spine cosets, in slice k = 0, or in
slices 1 ≤ k < k₁(V) ≤ 1 + ⌊s(εw)/2⌋ where W_k(V) has an alternating triple.**

*Computed (`round46_twfam_near52.py k1dist m344 8`, `k1dist m504 8`).* For all 8 orderings and all |S′| ≤ 8:
k₁(V) ≤ 3 (344-member) resp. ≤ 4 (504-member), far below the proved bound 55 resp. 73. Of the 212 resp. 178 pairs
(S′, k) with 1 ≤ k < k₁(V), none has an alternating triple. So for |S′| ≤ 8 the only possible member (i)-cosets on
the {2,5/2}-funnel are in slice 0 and on the spine. Independently (`round46_twfam_near52.py slices`, Round 45 lengths,
independent code), the 184 resp. 128 pairs (family, k) of R45's tables with 1 ≤ k < k₁(V) all satisfy
‖W_k‖ ≥ 4(|V| − 2s(V)) (minimum excess 844 resp. 1184, minimum length 1416 resp. 2048). R45's slice-0 lengths are
≥ 760 resp. 1064 (|S′| ≤ 7 resp. 6).

*Slice k = 0* (region below [2, 7/3]). Here every x-letter inside a run is degenerate, and alternating triples are
common (xxxYxxx gives (0, −1, 0)), so Lemma N′ does not apply. But Corollary N's first bullet with k₁* replaced by 0
(edges in [2, 7/3], 5 − 2ξ ≥ 1/3) puts every slice-0 coset of length ≤ 34 into twist orbits through the box
|2m − 5n| ≤ K, |n| ≤ 3(K + 2|ab εw|₁), with K = 17 + 3s(εw) + 1 ≤ 342 resp. 450 and |ab w|₁ = 10. That is about
2.3·10⁵ resp. 3.9·10⁵ primitive u in the half-plane. For the (i)-question only the W_0-hit orbits need two lengths:
a twist orbit whose base point is not a hit is either constant, and then has no hits, or by Theorem G has only
finitely many. Elliptic orbits have at most 5 cosets. Mode `chif` of `round46_twfam_orbits.c` (the `chih` box with
the fast hit test of §3.3) does this:

    chif 342 1 1086 0 (344-member): primitive u (half-plane) 225936, elliptic 665, loxodromic orbits with W_0 not
        ~ rho(c5)^(+-1): 450439; W_0-hit orbits non-constant on [-1, 1]: 103, constant: 0
        (results/round46_twfam_chif_m344.txt, 24 min)

**Second check:** `round46_twfam_xcheck.py` recomputed all 103 hit rows in Python: 103 rows, 0 mismatches. The hit test (necklace
comparison) is the same C function as in §3.3, where an independent Python enumeration of all W_0-hits agreed.
Hence, by Theorem G and Corollary G1, **the 344-member has only finitely many (i)-cosets in slice 0** (proved
from a finite computation; non-effective).

The 504-member box (K = 450, |n| ≤ 1410) was not run; the estimate is about 1.5 h.

## 7. Not attempted

Proposition Q with s(w) in place of s(εw); the profinite question (Theorem M insertion calculus, PSL(2, q) quotients,
gTg⁻¹ = t^{±1}); Conjecture MC. Nothing was eliminated or separated, so there is no certificate.

## 8. Honest limits

* All finiteness statements are **non-effective** (Theorem G has no explicit threshold): no list of (i)-cosets, no
  explicit |t| bound.
* The computations are exact (integer syllable arithmetic in Ḡ). They enter the proofs only through "two different
  lengths in an orbit" and "g elliptic", both re-checked by independent Python code on samples, on all hit rows of the
  member runs, and by an independent Python enumeration of hits.
* For the members, the (i)-question is settled on the {1,2}-funnel and on the {2,5/2}-funnel for every slice
  k ≥ 1 without alternating triples (proved), which covers all slices k ≥ 1 with |S′| ≤ 8 (computed). Slice 0 is
  settled for the 344-member (finite box, computed). Open: slice 0 for the 504-member (a finite box, not run) and
  alternating triples for |S′| > 8.
* The proofs of Theorem G and Lemmas N, N′ are written out here in full but have not been formalised (no Lean this
  round). The edge labels used in Lemma N′ (ii) were computed by hand from the edge lists of §4.1. The proof is backed
  by the random check of §4.8, which also confirms that alternating triples can shorten the axis.

## 9. Reproduction

`bash experiments/round46_twfam_run.sh WORKDIR` (about 1 hour; all heavy steps run under
`nice -n 10 bash -c 'ulimit -v 3000000; …'`). Individual steps:

* `gcc -O2 -o $WD/orbits experiments/round46_twfam_orbits.c`
* {1,2}, c₅: `$WD/orbits <c5> yX YxY 12 114 3 0` (seconds); members: `$WD/orbits <w> yyyX YxYYYxYYY 12 342 -1 0` and
  `… 12 450 -1 0` (2 and 10 minutes)
* {2,5/2}, c₅: `$WD/orbits <c5> yX YxY chi 24 4 210`, `… chih 24 4 210 0` (seconds), `… chih 114 4 4440 0` (22 min)
* w_min: `$WD/orbits xYXXXYxxx xYY Y 12 24 4 0` and `… chih 24 4 210 0` (seconds)
* 344-member, slice 0: `$WD/orbits <m344> yyyX YxYYYxYYY chif 342 1 1086 0` (about 25 min), then
  `round46_twfam_xcheck.py m344 FILE 0 5` (Python re-check of the hit rows)
* Python: `round46_twfam_xcheck.py TAG FILE NSAMPLE SEED [MAXHIT]`, `round46_twfam_xcheck.py hits TAG FILE K2`,
  `round46_twfam_xcheck.py box c5 114 4440 8 46` (Python re-check of `chih` verdicts at random u of the big box),
  `round46_twfam_near52.py random 300 30 1 | ident 40 | r45 100000 c5 4 | funnel c5 4 2 | geom`,
  `round46_twfam_near52.py nprime 30000 2 | slices | k1dist m344 8 | k1dist m504 8` (Lemma N′, §4.8 and §6; seconds),
  `round46_twfam_gbar.py` (self-test)

## 10. Files

* `research/round-46-twfam.md` (this report)
* `experiments/round46_twfam_gbar.py` (independent Ḡ / Christoffel / inverse-automorphism toolkit with self-test)
* `experiments/round46_twfam_orbits.c` (Theorem R orbit enumeration; modes 12, chi, chih; fast mode)
* `experiments/round46_twfam_orbitdrv.py`, `experiments/round46_twfam_xcheck.py` (Python cross-checks)
* `experiments/round46_twfam_near52.py` (Lemma N checks, axis geometry, Whitehead reduction), `experiments/round46_twfam_run.sh`
* `results/round46_twfam_orbits12_c5_K114.txt`, `results/round46_twfam_orbits12_members_fast.txt`,
  `results/round46_twfam_chi_c5_K24_N210.txt`, `results/round46_twfam_chih_c5.txt`, `results/round46_twfam_wmin.txt`,
  `results/round46_twfam_chif_m344.txt`, `results/round46_twfam_checks.txt`

## 11. Leads for Round 47

1. **Members: slice k = 0 of the {2,5/2}-funnel, then alternating triples.** This is all that is left for
   Corollary C′ (hence the |t| bound) for the two members.
   (a) Run the slice-0 box for the 504-member: `$WD/orbits <m504> yyyX YxYYYxYYY chif 450 1 1410 0`, about 1.5 h,
   then re-check the hit rows with `round46_twfam_xcheck.py m504 FILE 0 5`. The 344-member box is done (§6).
   (b) Prove that the Φ_{S′}(εw) never contain an alternating triple at 1 ≤ k < k₁(V). This means three consecutive
   chains x(Yx)^{q−1}Y with q-values (k, k+1, k) or (k+1, k, k+1), joined by runs xx (or the X/y analogue).
   Alternatively, bound the loss per triple: the composite connectors p(b a⁴ b)^j p are finitely many.
   (c) Alternatively find representatives of the members with few sign changes (Lemma W), as for c₅ (32 → 2).
2. **Effective version for c₅.** With w_min every box is tiny; an explicit k₀ in Theorem G for the hit orbits (the
   block analysis of Lemma N applied to Theorem R orbits) would list all (i)-cosets of c₅ (R45's depth-16 list is the
   candidate) and make the finiteness explicit.
3. **Questions 2/3** (profinite, MC) were untouched this round and remain as stated in the Round 46 plan.
