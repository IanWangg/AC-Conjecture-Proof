# Round 49, track `twfam`: no T(2,7)-partner for either member (every P = 7 coset certified), the exact base-point lemma (type I / type II cosets), and the pipeline on Round 40's 658-letter witness

No disproof is claimed. Notation as in Rounds 44–48. Members: m344, m504 = the two words of
`results/round41_twfam_short.txt`; w658 = the witness of `results/round40_twcase_witness.txt`; t = `XYYYXyy`,
T = x⁵y², G_w = ⟨x, y | w⟩. For odd P: Ḡ_P = ℤ/P ∗ ℤ/2, ρ̄_P(x) = a, ρ̄_P(y) = b, ‖·‖ = cyclic syllable length
(translation length on the Bass–Serre tree). c₅ = R38's c1 (‖ρ̄₅c₅‖ = 34), c₇ = R38's c0 = θ₇(s₀)
(43 letters, ‖ρ̄₇c₇‖ = 22, necklace [4, 6, 4, 4, 3, 4, 4, 6, 4, 3, 3], χ₇(c₇) = −1).
Γ_P = ⟨m₁, m₂, m₃⟩ with m₁ = diag(1, −1), m₂ = R_P = (1, −P; 0, −1), m₃ = (1, 0; 2, −1): the reflection group of
D_P = {0 ≤ Re z ≤ P/2, |z − 1/2| ≥ 1/2}, free side [1, P/2]. A coset ψ is an *(i)-coset for P* if
ρ̄_Pψ(w) ~ ρ̄_P(c_P)^{±1}.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Theorem 1 (P = 7 at the members).** For w ∈ {m344, m504} and **every** ψ ∈ Aut F₂, ρ̄₇ψ(w) is not conjugate to ρ̄₇(c₇)^{±1} in ℤ/7 ∗ ℤ/2: the members have **no (i)-coset for P = 7**. | **proved**, conditional on exact finite computations (**computed**: 48 core pairs, 16 spines, 10 box segments, §2) and on the P = 7 versions of R45–R47's reductions (§2.1–2.3; the P-dependent inputs are re-verified exactly for P = 7) |
| 1a | The P = 7 boxes: {1,2} and {2,3} boxes with K = 12 + 3s* = 336 (m344) resp. 444 (m504), and slice 0 of the {3, 7/2}-funnel (\|2m − 7n\| ≤ K, 0 ≤ n ≤ 3(K + 20) = 1068 resp. 1392): 1,943,500 orbits (971,750 half-plane u, s = ±1), all certified for all k ∈ ℤ (NOCERT 0), 18,507,249 window values, **every one separated from ρ̄₇(c₇)^{±1} by one of five explicit permutation actions of ℤ/7 ∗ ℤ/2** (0 direct evaluations needed), 0 hits, in-run self-check failures 0. | **computed** (`round49_twfam_pcert.c`, 59 min of C on the shared machine); independent Python re-check (`round49_twfam_pycheck7.py`: 832 sampled orbits from all 10 segments, 10,119 window values evaluated exactly, 0 mismatches; positive control on c₇ itself); P = 5 regression of the new program against R48's certifier: byte-identical output |
| 2 | **Corollary 2.** m344 and m504 have **no T(2,7)-partner** (of any length). With R48 (T(2,5)-partners exactly T and t) their torus partners of both types are exactly T and t, and R43's certificate separates t from T^{±1} in G_w. Hence **no element of Ŝ(E562) ∖ D arises from m344 or m504 at all**: the members' contribution to (TW∞) is closed. | **proved** (#1 + R38's partner definition + R48 Corollary 2 + R43 certificate, which passes both coordinator checkers) |
| 3 | **Lemma B (base-point lemma, exact form).** For an occurrence (u, s, k) of a coset with frame (u, d), d = s d_u + k u: if \|n_u\| ≥ 2, it is a base point ((s, k) ∈ {(1, 0), (−1, 1)}) iff 0 < n_d/n_u < 1 iff ∞ lies in the open arc between d and u − d not containing u. For a coset C with frame arc B(C) (closed arc from d* through u* to u* − d*), the occurrence N·(u*, d*), N ∈ Γ, is a base point with \|n_u\| ≥ 2 iff N⁻¹∞ ∉ B(C). **Type I** (B(C) ∩ Γ∞ = ∅): every occurrence of C is a base point. **Type II**: occurrences off the base points exist. | **proved** (§3); integer core **Lean** (`basepoint_iff`, `basepoint_den_ge_two`, `cross_ratio_identities`, `lean/ACResearch/Round49/TwFamBase.lean`) |
| 3a | B(C) = M·B₀ with B₀ = [d₀, v, v − d₀] (slopes [2, 7/3, 5/2] for v = ab w = (−7, −3)), so **C is of type II iff ρ̄ψ(c(r)) is elliptic of order P for some ψ ∈ C and some primitive c(r) with slope r ∈ [2, 5/2]**. The members' four (i)-cosets have B(C) inside the free side [1, 5/2] (type I): this explains why all 1,159 R48 hits are base points. c₅'s (via w_min) four (i)-cosets are of type II: all 152 R47 hits are off the base points. The orbit-level statement asked for in R48 lead 2 is **false in general** and **true exactly for type I cosets**. | **proved** (§3.3); the classification of the observed hits is **computed** (`round49_twfam_basept.py`: 1,159 + 152 hits, frames consistent, criterion violations 0, all predictions confirmed) |
| 3b | Consequence for the pipeline: base-point evaluation (two evaluations per u) finds every type I (i)-coset met by a box; type II (i)-cosets (a one-parameter family Σ·S·α_r⁻¹, r ∈ [2, 5/2] ∩ ℚ, S finite) still need the full certification. Excluding type II (i)-cosets for a member a priori is **open**. | **proved** / **open** |
| 3c | **The type II family, explored.** Proposition B′'s family (r ∈ B₀ to Stern–Brocot depth 7–8, all 2P representatives s): for c₅ (w_min, P = 5) it contains exactly R47's four (i)-classes (each matched by exact Γ-membership): an independent confirmation of Proposition B′. For m344, m504, w658 and P = 5, 7: no hit; minimum lengths 182/182, 250/258, 270/270, attained at the end points r ∈ {d₀, v − d₀} and recurring from depth 4–6 on (lengths along Stern–Brocot sequences towards an end point are 2-periodic). | **computed** (`round49_twfam_type2.py`; exploration of an infinite family, not a certificate) |
| 4 | **w658 (R40's witness), effective pipeline.** s* = 164 (K₅ = 510, K₇ = 504). Proposition 3 excludes all slices k ≥ 2 (longest stretch 11 < 13 pure runs), Proposition A (exhaustive, 80 abstract states) excludes k = 1: no alternating triple in any funnel word, so the slices k ≥ 1 of the inversion funnel have length ≥ 4(658 − 328) = 1320 for P = 5 and P = 7. P = 5 core: exactly the four (i)-classes of the members (Γ·I, Γ·diag(−1, 1), Γ·(2, 1; 1, 0), Γ·(−2, −1; −1, 0)); spines: no hit (Lemma G*, k₀ ≤ 13, lengths ≥ 1282). P = 7 core (48 pairs) and spines: no hit (lengths ≥ 82). Boxes, base-point scans of all five funnel boxes (Lemma B; 1,443,222 half-plane u, 2,886,444 base evaluations; independent Python coverage check): the type I (i)-cosets are **exactly the four member classes for P = 5** (834 hits, all in them) and **there is none for P = 7** (0 hits); full certification of the three full-funnel boxes (P = 5 {1,2}; P = 7 {1,2}, {2,3}; 935,408 orbits, 8,448,926 window values, NOCERT 0): no hit outside the four member classes, all hits at base points, so the full funnels have no type II (i)-coset either; slice 0 fully certified only for P = 5, n ≤ 530 (372 hits, all at base points, four classes). R43's actions are not actions of G_{w658}; R40's degree-10 action is, and separates t from T^{±1}. | **computed** (`round49_twfam_w658.py`; boxes `round49_twfam_pcert.c`, base-point mode `-B` and full mode); base scans: `round49_twfam_basecheck.py` (coverage and exact re-evaluation, 0 mismatches); type II (i)-cosets in the uncertified parts of the slice-0 boxes: **open** |
| 5 | **The family W_t.** What remains is stated in §4.3: per member a finite (but s*-dependent) certification for P = 5 and P = 7, then a separation of each new partner; no uniform argument over W_t is known, and by Conjecture MC (R42) no single finite quotient can supply one. Not attempted beyond w658. | **open** |

## 1. The P = 7 setting

*Cosets.* Γ₇ = ⟨T₇, L₂, R₇⟩ (T₇ = m₂m₁, L₂ = m₃m₁, R₇ = m₂), and the lifts σ_T = (x, x⁷y), σ_L = (y²x, y),
σ_R = (x, x⁻⁷y⁻¹) of T₇, L₂, R₇ (R44 §1.3) satisfy ρ̄₇σ = ρ̄₇, and inner automorphisms change ρ̄₇ψ(w) by conjugation. So the property "ρ̄₇ψ(w) ~ ρ̄₇(c₇)^{±1}"
depends only on Γ₇μ(ψ) ∈ Γ₇\GL₂(ℤ) (μ: Aut F₂ → GL₂(ℤ), kernel Inn F₂). Nothing about μ(Σ₇) is needed: to prove
that no ψ is a hit it suffices to cover Γ₇\GL₂(ℤ), and Γ₇ ⊆ μ(Σ₇) only makes the cover redundant.

*Target symmetry.* θ: a ↦ a⁻¹, b ↦ b. θ(ρ̄₇c₇) ~ ρ̄₇(c₇)⁻¹, and ρ̄₇c₇ is not conjugate to its inverse
(**computed**, `round49_twfam_p7theory.py theta`). So the target set {ρ̄₇(c₇)^{±1}} is θ-invariant and the −u half of
every box is the θ-image of the +u half (R46 §3.1: prim_basis(−u) = ι prim_basis(u), ρ̄ι = θρ̄). This is needed:
−I ∉ Γ₇, because Γ₇ preserves "row 1 ≡ (1, 0) mod 7, row 2 ≡ (0, 1) mod 2" (**Lean** `gamma7_cong`,
`neg_one_not_mem_gamma7`).

*Partners.* A T(2,7)-partner of w is a torus word t with φ_t(t) ~ (x⁷y²)^{±1} and key₇(φ_t(w)) = key₇(c₇)
(R38 `partners`, `fullkey`): the necklace of ρ̄₇φ_t(w) equals that of ρ̄₇(c₇), its inverse, its θ-image or the
θ-image of its inverse, together with χ₇. By the target symmetry this says ρ̄₇φ_t(w) ~ ρ̄₇(c₇)^{±1}, i.e. φ_t is a
hit. So Theorem 1 excludes T(2,7)-partners of every length (Corollary 2), without Theorem C.

## 2. Theorem 1: every P = 7 coset of the members

### 2.1 Decomposition (Proposition F for P = 7)

The Farey edges meeting D₇ are: the core edges {∞, 0}, {∞, 1}, {∞, 2}, {∞, 3}, {0, 1}, {3, 4} (the last is the only
Farey edge crossing the mirror Re z = 7/2; {0, 1} lies on the mirror |z − 1/2| = 1/2, {∞, 0} on Re z = 0); the edges
in the closed regions below {1, 2} and below {2, 3} (two *full funnels*); and the edges below {3, 4} with both end
points in [3, 7/2] (the *inversion funnel* {3, 7/2}: spine top·R^k, k ≥ 0, and slices top·R^k·L·S′, with
top = (x ↦ xxxy, y ↦ xxxxyxxxy)). Edges below {3, 4} in [7/2, 4] are m₂-images of these. Every coset of Γ₇ is
represented by such an edge with one of 8 orderings ε. (The P = 5 decomposition of R45 has 5 core edges and the
funnels {1, 2}, {2, 5/2}; for P = 7 the full funnel {2, 3} is new, because a² and a³ are no longer inverse.)

### 2.2 Core and full funnels

*Core (computed, `p7theory.py core`).* 6 edges × 8 orderings = 48 pairs (a superset of the cosets), 0 hits; smallest
lengths 42 (m344) and 78 (m504) at {∞, 0}, all others ≥ 88 resp. 124.

*Proposition Q₇.* R45's potential argument (§3.2 there) works for any odd P and any odd weight τ: ℤ/P → ℝ:
‖g‖ ≥ 2(\|Σφ_τ(g_i)\|/‖τ‖∞ − 3s − 1). Below {1, 2} the images are positive words in ab, a²b with 2n − m resp. m − n
letters; below {2, 3} in a²b, a³b with 3n − m resp. m − 2n letters. For P = 7 the weights τ(1), τ(2), τ(3) are
independent (τ(6) = −τ(1), τ(5) = −τ(2), τ(4) = −τ(3)), so with τ = ±1 on the relevant exponents

  ‖ρ̄₇Φ_eε(w)‖ ≥ 2(\|2n − m\| + \|m − n\| − 3s(εw) − 1)  below {1, 2},
  ‖ρ̄₇Φ_eε(w)‖ ≥ 2(\|3n − m\| + \|m − 2n\| − 3s(εw) − 1)  below {2, 3}   (B₂₃ = (−1, 3; 1, −2), det −1),

while below {3, 7/2} the images are positive words in a³b and a⁴b, and a⁴ = a⁻³ forces τ(4) = −τ(3), so only
#a³b − #a⁴b = 7n − 2m = −χ₇(u) is visible: ‖·‖ ≥ 2(\|χ₇(u)\| − 3s − 1).

*Theorem R₇.* As in R45 §3.3 (whose algebra is region- and P-independent): every full-funnel coset of length ≤ 22
lies in one of the two twist orbits W_k = w′(g, h^s g^k) (s = ±1, k ∈ ℤ) of a u in the box ‖B₁₂u‖₁ ≤ K resp.
‖B₂₃u‖₁ ≤ K, K = 22/2 + 3s* + 1 = 12 + 3s*. s* = max_ε s(εw) = 108 (m344), 144 (m504) (R46), so K = 336, 444
(**Lean** `box_numbers`).

### 2.3 The inversion funnel {3, 7/2}

*Geometry.* g = ρ̄₇(xxxxyxxxy) = a⁴ba³b, p = ρ̄₇(xxxy) = a³b. Every fact about g, p used in R46's proofs of
Lemma N (§4.1–4.2) and Lemma N′ (§4.8) holds verbatim for P = 7 (**computed exactly**, `p7theory.py geom`, printed next
to P = 5): ‖g‖ = 4, ‖p‖ = 2; the overlaps ‖g^M p^e g^{±M} p^{−e}‖ − 8M are [0, −4], [0, −4], [0, 0] for e = 1, −1, 2
(as for P = 5); dist(p⁻¹A, g^j pA) = 2\|2j + 1\| − 2 (j = −3..3); b g b = g⁻¹; p g⁻¹ p = b a⁶ b is elliptic, fixes b⟨a⟩
and rotates its 7 edges by i ↦ i + 6, while A uses the labels {0, 4}, so A ∩ b a⁶ b A is one vertex (P = 5: i ↦ i + 4,
{0, 3}); A ∩ pA = {b, 1}, A ∩ p⁻¹A = {ba⁴b, ba⁴}, p⁻¹A ∩ pA = {b⟨a⟩}. The edge labels at the two touching vertices
are A {0, 4}, pA {0, 3}, p⁻¹A {1, 4}, pg⁻¹pA {3, 6} at b⟨a⟩ and A {0, 3}, p⁻¹A {0, 4}, g⁻¹pA {3, 6}, g⁻¹p²A {2, 6} at
ba⁴b⟨a⟩: the pairwise-intersection pattern (1, 1, 0, 0, 1, 0) is the same as for P = 5 at both vertices, which is all
the entry/exit argument of Lemma N′ (ii) uses (entry labels {1, 4} resp. {0, 4}, exit labels {3, 6} resp. {2, 6},
disjoint). Lemma S and Lemma T, Proposition A and Proposition 3 are statements about the words V = Φ_{S′}(εw) and k
only (P-independent). The identity W_k(Φ_{S′}(εw)) ~ ρ̄₇Φ_{top R^k L S′}ε(w), W_k(V) = V(g^kp, g^{k+1}p), was checked on
30 random cases (0 mismatches, `p7theory.py ident`).

*Checks of the transferred lemmas (computed, P = 7):* Lemma N on 276 random words (increments exactly 4N_long from
k₁(V) on, 0 mismatches); Lemma N′ on 15,539 pairs (V, k ≥ 1), 3,807 with degenerate blocks: of the 15,532 pairs without
an alternating triple 0 violate ‖W_k‖ ≥ Σ bridges ≥ 4(\|V\| − 2s(V)).

*Spines (computed, `p7theory.py spine`).* top·R^k for the 8 orderings: R47's Lemma G* certifies all 16 (k₀ ≤ 13,
formula exact at k₀ and k₀ + 1), minimum lengths 582 (m344) and 814 (m504) at k = 0, no hit for 0 ≤ k ≤ k₀ + 1, and
the formula exceeds 22 beyond. (The k = 0 lengths and the slopes coincide with R47's P = 5 values, as the identical
axis combinatorics suggests.)

*Slices k ≥ 1.* No alternating triple occurs (R47 Proposition A, P-independent), so Lemmas N, N′ (P = 7) give
‖ρ̄₇Φ_{top R^k L S′}ε(w)‖ ≥ 4(\|V\| − 2s(V)) ≥ 4(344 − 216) = 512 resp. 4(504 − 288) = 864 > 22 (members
Whitehead-minimal, s(V) ≤ s(εw) ≤ s*).

*Slice 0.* Corollary N with k₁* = 0: the edges have end points in [3, 10/3], 7 − 2ξ ≥ 1/3, χ₇(u) = n(2ξ − 7) + 2err
with \|err\| ≤ \|ab w\|₁ = 10, so a slice-0 coset of length ≤ 22 lies in a twist orbit of a u with \|χ₇(u)\| ≤ K and
\|n\| ≤ 3(K + 20) = 1068 resp. 1392 (**Lean** `slice0_height`).

### 2.4 Certification of the boxes (`experiments/round49_twfam_pcert.c`)

The program is R48's `round48_twfam_fastcert.c` with the syllable arithmetic of ℤ/5 replaced by ℤ/P (global P), the
target ρ̄₇(c₇) (length 22), the elliptic window k = 0..2P − 1 (an elliptic g has order 1, 2 or 7), a new box mode
`box23` (‖B₂₃u‖₁ ≤ K) and `boxchi` with \|2m − Pn\| ≤ K. For P = 7 it uses five seeded random transitive actions of
ℤ/7 ∗ ℤ/2 (degrees 14, 21, 15, 28, 22; printed in every output header with the cycle type of ρ̄₇(c₇)) as the
separating filter. Everything else is unchanged: per orbit, Lemma G* thresholds in both directions with one margin per
connector class (6 classes for both members), every k of the window [−k₀⁻, k₀⁺] either separated by a cycle-type
difference in one of the actions or evaluated exactly, the formula > 22 beyond the window; in-run self-checks (full
evaluation of every 2000th orbit, formula at the thresholds). With `-P7` absent the program is the P = 5 certifier:
on m344 box12 K = 40 its output is byte-identical to R48's program (1,960 orbits, the same 11 hits).

Results (each segment: NOCERT 0, hits 0, self-check failures 0):

| member | box | u (half-plane) | orbits | elliptic | window values | separated (Q0/Q1/Q2/Q3/Q4) | direct | max k₀ | time |
|---|---|---|---|---|---|---|---|---|---|
| m344 | {1,2}, K = 336 | 68,684 | 137,368 | 966 | 1,312,601 | 1,231,907/80,494/178/22/0 | 0 | 9 | 89 s |
| m344 | {2,3}, K = 336 | 68,684 | 137,368 | 690 | 1,310,239 | 1,230,424/79,618/178/19/0 | 0 | 7 | 90 s |
| m344 | slice 0, n ≤ 540 | 110,350 | 220,700 | 630 | 2,101,421 | 1,974,907/126,183/285/46/0 | 0 | 7 | 227 s |
| m344 | slice 0, 541 ≤ n ≤ 1068 | 107,952 | 215,904 | 0 | 2,051,088 | 1,927,776/122,943/320/49/0 | 0 | 5 | 591 s |
| m504 | {1,2}, K = 444 | 120,008 | 240,016 | 1,420 | 2,291,599 | 2,151,187/139,953/412/45/2 | 0 | 9 | 226 s |
| m504 | {2,3}, K = 444 | 120,008 | 240,016 | 994 | 2,287,904 | 2,148,514/138,946/390/53/1 | 0 | 7 | 245 s |
| m504 | slice 0, n ≤ 450 | 121,628 | 243,256 | 930 | 2,318,113 | 2,177,093/140,561/407/51/1 | 0 | 7 | 379 s |
| m504 | slice 0, 451 ≤ n ≤ 800 | 94,566 | 189,132 | 0 | 1,796,754 | 1,687,974/108,475/260/44/1 | 0 | 5 | 512 s |
| m504 | slice 0, 801 ≤ n ≤ 1110 | 83,712 | 167,424 | 0 | 1,590,528 | 1,494,034/96,189/266/38/1 | 0 | 5 | 557 s |
| m504 | slice 0, 1111 ≤ n ≤ 1392 | 76,158 | 152,316 | 0 | 1,447,002 | 1,359,787/86,968/209/37/1 | 0 | 5 | 595 s |
| **all** | **10 segments** | **971,750** | **1,943,500** | 5,630 | **18,507,249** | 17,383,603/1,120,330/2,905/404/7 | **0** | ≤ 9 | 3,511 s |

### 2.5 Independent checks

* `round49_twfam_pycheck7.py` re-derives sampled orbits with independent code: R46's Stern–Brocot basis and Nielsen
  inverse, the Python ℤ/7 ∗ ℤ/2 arithmetic of `round49_twfam_p7theory.py`, R47's per-connector margin rule for
  Lemma G* (so the windows are computed differently), and **exact evaluation of every k of the window** (no quotient
  filter); it also re-verifies the five actions (a⁷ = b² = 1, cycle type of ρ̄₇(c₇)). Per segment: 120 random orbits with ‖g‖ ≤ 200 and 12 with
  ‖g‖ ≤ 2000 (the slice-0 segments beyond n = 540 resp. 450 contain no orbit with ‖g‖ ≤ 200, and the last one none
  with ‖g‖ ≤ 2000; there 4 orbits with ‖g‖ ≤ 3000 were taken). In total **832 orbits, 10,119 window values evaluated
  exactly, 0 mismatches** with the C output (hit counts, ELL/LOX, ‖g‖), all windows certified by the Python Lemma G*
  (`results/round49_twfam_boxes.txt`).
* **Positive control** (`run.sh WD control7`): on c₇ itself (w = c₇, so Γ·I is an (i)-coset and hits must be found)
  the certifier finds 32, 24 and 24 hits in the {1,2}-, {2,3}-boxes (K = 30) and the slice-0 box (K = 30, n ≤ 100);
  the Python re-check of every hit orbit plus 40 random orbits per box (997, 888, 892 window values evaluated exactly)
  agrees exactly (0 mismatches). So the P = 7 hit test, the filter and the windows do detect hits.
* The theoretical P = 7 inputs (§2.1–2.3) are printed by `p7theory.py all` (`results/round49_twfam_p7theory.txt`).

### 2.6 Proof of Theorem 1 and Corollary 2

By §1 it suffices to show that no representative (edge, ε) of §2.1 is a hit. Core: §2.2. Full funnels: a hit would
lie in a twist orbit through the {1,2}- or {2,3}-box (Proposition Q₇, Theorem R₇), and every such orbit is certified
hit-free for all k ∈ ℤ (§2.4; the −u half by θ). Inversion funnel: spines and slices k ≥ 1 have length > 22 (§2.3);
slice 0 lies in twist orbits through the slice-0 box, all certified hit-free. ∎ Corollary 2 follows by §1 (partners),
R48 Corollary 2 and R48 §3.2: an element of Ŝ(E562) ∖ D through w needs two torus partners with frames in different
left D-cosets whose families coincide; the only candidate pair is (T, t), and R43's certificate
(`certificates/round43_twfam_members_sep.txt`) separates t from T^{±1} in G_w.

## 3. The base-point lemma

### 3.1 Frames

Write v = ab w (primitive), (γ, δ) = prim_basis(v), d₀ = ab δ, and for primitive u let (γ_u, δ_u) = prim_basis(u),
d_u = ab δ_u. The twist orbit of u is ψ_{u,s,k}: γ ↦ γ_u, δ ↦ δ_u^s γ_u^k (W_k = ρ̄ψ_{u,s,k}(w) = w′(g, h^s g^k)); its
matrix M = μ(ψ_{u,s,k}) has M v = u and M d₀ = d := s d_u + k u, the *frame* (u, d). Conversely every M ∈ GL₂(ℤ) with
M v = u has this form, because det(u, Md₀) = ±det(v, d₀) = ±1 forces M d₀ ∈ ±d_u + ℤu. The base points are
(s, k) = (1, 0) and (−1, 1), i.e. d ∈ {d_u, u − d_u}: d is one of the two Farey parents of u. (δ_u is the right
factor of the standard factorisation c(u) = c(u − d_u)·c(d_u), det(u, d_u) = ±1; the certifiers self-check this
identity for all 1 ≤ p, q ≤ 60 at start-up, and the criterion below holds on all 1,311 observed frames.)

### 3.2 Statement and proof

**Lemma B.** (a) Let \|n_u\| ≥ 2. The occurrence (u, s, k) is a base point iff 0 < n_d/n_u < 1 iff ∞ lies in the open
arc of ℙ¹(ℝ) between d and u − d that does not contain u.
(b) Let C be a coset, M* ∈ C with frame (u*, d*), and B(C) the closed arc from d* through u* to u* − d*. The
occurrences of C are the frames N(u*, d*), N ∈ Γ (Γ acts on the left on matrices, hence on frames), and the
occurrence N(u*, d*) is a base point with \|n_u\| ≥ 2 iff N⁻¹∞ ∉ B(C).
(c) If B(C) ∩ Γ∞ = ∅ (type I), every occurrence of C is a base point, with \|n_u\| ≥ 2. In particular every hit of a
type I (i)-coset, in any box, is at (s, k) ∈ {(1, 0), (−1, 1)}.

*Proof.* (a) The parents of u have denominators in (0, n_u) (resp. (n_u, 0)), so the base points give
n_d/n_u = r or 1 − r with r = n_{d_u}/n_u ∈ (0, 1). For other (s, k), n_d/n_u = s r + k ∉ (0, 1)
(**Lean** `basepoint_iff`: for 0 < r < n and s = ±1, 0 < s r + k n < n iff (s, k) ∈ {(1, 0), (−1, 1)}). The real
Möbius map f(ξ) = det(d, ξ)/det(u, ξ) sends d ↦ 0, u ↦ ∞, u − d ↦ 1 and ∞ = (1, 0) ↦ n_d/n_u (**Lean**
`cross_ratio_identities`); it maps the arc between d and u − d avoiding u onto (0, 1).
(b) N(u*, d*) has u = Nu*, d = Nd*; ∞ ∉ N·B(C) iff ∞ lies in the complementary open arc, which by (a)'s Möbius map
means 0 < n_d/n_u < 1; that forces n_u ≠ 0 and \|n_u\| ≥ 2 (`basepoint_den_ge_two`), and then (a) applies.
(c) is (b) for all N. ∎

### 3.3 Which cosets are of type I

Since M* maps (v, d₀) to (u*, d*) and preserves arcs, B(C) = M*·B₀ with B₀ the arc from d₀ through v to v − d₀. For
the members (v = (−7, −3), d₀ = (−2, −1)) B₀ is the slope interval [2, 7/3, 5/2] = [2, 5/2]. Hence
N⁻¹∞ ∈ B(C) iff r := (NM*)⁻¹∞ ∈ B₀, i.e. iff σ_Nψ* maps the primitive word c(r) (slope r ∈ [2, 5/2]) to a primitive
element with abelianisation ±(1, 0), i.e. to a conjugate of x^{±1}. Since ρ̄σ_N = ρ̄ (up to inner), and since a
primitive element has ρ̄-image elliptic of order P iff its abelianisation is Γ-equivalent to ±(1, 0) (R45
Proposition E; for P = 7 the same argument with the free side [1, 7/2]):

**Proposition B′.** C is of type II iff ρ̄ψ(c(r)) is elliptic of order P for some ψ ∈ C and some r ∈ B₀ ∩ ℚ
(for the members: some positive primitive word in xxy and xxyxxxy). The type II cosets are therefore
Σ·S·α_r⁻¹ (α_r an automorphism with α_r(x) = c(r), r ∈ B₀ ∩ ℚ, S in the finite set Γ\Γ·Stab(±e₁)). ∎

*Sufficient condition.* If B(C) lies in the free side [1, P/2] (or in the component
((P − √(P² − 2P))/2, (P + √(P² − 2P))/2) of the domain of discontinuity that contains it; its end points are the fixed
points of m₂m₃), then C is of type I, since points of Γ∞ are limit points.

*The observed hits (computed, `round49_twfam_basept.py`, `results/round49_twfam_basept.txt`).*

* Members (R48's 1,159 box hits): every frame satisfies Mv = u, Md₀ = d; all 1,159 are base points; the criterion
  "base ⟺ \|n_u\| ≥ 2 and 0 < n_d/n_u < 1 ⟺ ∞ ∉ arc" holds on all of them; four Γ-classes (451, 453, 127, 128 hits),
  all of type I. The member cosets Γ·I and Γ·(2, 1; 1, 0) have B = [2, 7/3, 5/2] and [12/5, 17/7, 5/2], inside the
  free side [1, 5/2]; the other two are their mirror images.
* c₅ via w_min = xYXXXYxxx (R47's certificates of both boxes, both half-planes): 152 hits, **none** at a base point,
  criterion violations 0, four classes of 38 hits each, all of type II (arcs such as 22/5..13/3..35/8 ∋ 13/3 ∈ Γ∞ after
  reduction), with (s, k) ∈ {(−1, −1), (−1, 0), (1, −2), (1, −1)} resp. {(−1, 2), (−1, 3), (1, 1), (1, 2)}.

*The type II family, explored (computed, `round49_twfam_type2.py`, `results/round49_twfam_type2.txt`).* Proposition
B′ is directly computable: for r in B₀ (end points and Stern–Brocot descendants to a given depth), α_r = prim_basis(r),
and the 2P representatives s = (x ↦ x^e, y ↦ x^k y), evaluate ρ̄ψ(w) for ψ = s∘α_r⁻¹ (so ψ(c(r)) = x^e). For c₅
(w_min, P = 5, depth 8, 257 points r) this finds 36 hits in **exactly four Γ-classes, which are R47's four (i)-cosets of
c₅** (checked by exact Γ-membership against the class representatives of `results/round49_twfam_basept.txt`). For the
members and w658 (depth 7, 129 points, P = 5 and 7) there is no hit; the minimum of ‖ρ̄ψ(w)‖ over the family is 182
(m344, P = 5 and 7), 250 resp. 258 (m504) and 270 (w658), attained at the end points r = d₀, v − d₀ and again from
depth 4–6 on; along Stern–Brocot sequences converging to an end point the lengths are 2-periodic (e.g. m344, P = 5:
366, 444, 366, … towards d₀). This suggests that the minimum over the whole type II family is attained at the two end
points, which would exclude type II (i)-cosets by a finite check (lead 1); it is not proved.

So R48's lead 2 in its orbit form is false (c₅), and the correct statement is Lemma B (c): base points suffice for
type I cosets. For a box certification this saves work only if type II (i)-cosets are excluded by another argument
(Proposition B′ turns this into a one-parameter family question); this was not done, so the full certification (§2.4)
remains the method.

## 4. Beyond the two members

### 4.1 The 658-letter witness (`experiments/round49_twfam_w658.py`)

w658 is cyclically reduced and Whitehead-minimal (R40), ab w = (−7, −3) (the same frame basis as the members).

* s(εw) = 144 (x,y; X,Y; y,x; Y,X) and 164 (the mixed orderings): s* = 164, K₅ = 18 + 3s* = 510 (slice 0:
  n ≤ 1590), K₇ = 12 + 3s* = 504 (slice 0: n ≤ 1572).
* Proposition 3: pure runs 31 resp. 51, longest x/Y- or X/y-stretch 11 < 13, so all slices k ≥ 2 are free of
  alternating triples. Proposition A (exhaustive stretch-state search, 80 abstract states, R47 code): no pattern is
  reachable for any ordering, side and k ≥ 1. Hence (Lemmas N, N′, S for P = 5 and, by §2.3, P = 7) all slices k ≥ 1 of
  the inversion funnel have length ≥ 4(658 − 2·164) = 1320.
* P = 5: core 28 cosets, exactly 4 (i)-hits, in the four classes of the members; spines (8 orderings): Lemma G*
  thresholds 11–13, lengths ≥ 1282, no hit.
* P = 7: core 48 pairs, no hit (smallest length 82); funnel tops ≥ 976; spines: Lemma G* k₀ ≤ 11, lengths ≥ 1282, no
  hit.
* The witness has |w′| = 2757 letters in the basis (γ, δ), 1904 twisted blocks, again only 6 connector types.
* Boxes, base points (Lemma B). The full certification of the witness's five boxes would not fit in this round's budget, so
  the boxes were first scanned at the base points only (`pcert -B`: for each u and s only k = 0 resp. 1, i.e. about 9×
  fewer evaluations; 81 s against 258 s for the full P = 5 {1,2}-box). By Lemma B (c) every occurrence of a type I coset is a base point, and by
  Proposition Q / Theorem R every (i)-coset of the funnels occurs in the corresponding box, so **the scan finds every
  type I (i)-coset of the funnels**. Validation: on m344's {1,2}-box (P = 5, K = 342) the scan reproduces exactly
  R48's 261 hits of that box (35 s; `run.sh WD basecheck`). Results (`run.sh WD base658`,
  `results/round49_twfam_cert_base658_*.txt.gz`; every half-plane u of the box, both base points):

  | P | box | u | base evaluations | separated by a quotient | evaluated directly | hits | time |
  |---|---|---|---|---|---|---|---|
  | 5 | {1,2}, K = 510 | 158,328 | 316,656 | 316,194 | 462 | 462 | 81 s |
  | 5 | slice 0, \|2m − 5n\| ≤ 510, n ≤ 1590 | 493,332 | 986,664 | 986,292 | 372 | 372 | 739 s |
  | 7 | {1,2}, K = 504 | 154,688 | 309,376 | 309,376 | 0 | 0 | 97 s |
  | 7 | {2,3}, K = 504 | 154,688 | 309,376 | 309,376 | 0 | 0 | 104 s |
  | 7 | slice 0, \|2m − 7n\| ≤ 504, n ≤ 1572 | 482,186 | 964,372 | 964,372 | 0 | 0 | 710 s |

  All 834 P = 5 hits lie in the four member classes (exact Γ₅-membership, `w658.py classify 5`: 322, 323, 93, 96),
  i.e. every directly evaluated base point is a hit of a known class. Python check (`round49_twfam_basecheck.py`,
  `run.sh WD basepy`): for every scan the set of u in the file is exactly the set of primitive half-plane u of the box
  (enumerated independently from the box inequality), each with both base points; 60 random hit lines per P = 5 scan
  and 150 random hit-free lines (‖g‖ ≤ 300) per scan re-evaluated exactly, with the matrices (M v = u, M d₀ = d):
  0 mismatches. (Tamper tests: a deleted line gives "coverage FAIL", a shifted hit line "H MISMATCH".) **Hence, by
  Lemma B (c) with the core, spine and slice results above: the type I (i)-cosets of w658 are exactly the four member
  classes for P = 5 (partners T and t), and w658 has no type I (i)-coset for P = 7** (**computed**).
* Boxes, full certification (all k, as for the members; `run.sh WD boxes658`): **P = 5, {1,2}-box (K = 510):** 158,328 u, 316,656 orbits
  (2,990 elliptic), NOCERT 0, 2,860,370 window values (2,859,908 separated by a quotient, 462 evaluated directly),
  **462 hits, all at base points (235 at (1, 0), 227 at (−1, 1)), the same hit set as the base scan, all in the four
  member classes**, self-check failures 0, 258 s (`results/round49_twfam_cert_w658_p5_box12_0_510.txt.gz`). R48's
  Python re-check (`round48_twfam_pycheck.py`, 20 hit orbits + 30 random orbits with ‖g‖ ≤ 300, 610 window values,
  quotients re-verified, hits evaluated exactly): 0 mismatches. (That script reads w′ = w(BX, BY) as a cyclic word
  without cyclically reducing it; for w658 as given w′ has 2763 letters and is not cyclically reduced, which makes
  its Lemma G* fail on every orbit, so it was run on w658 rotated by one letter, whose w′ is the cyclically reduced
  2757-letter word the C program uses; `round49_twfam_pycheck7.py` now cyclically reduces w′ itself. The members'
  w′ are cyclically reduced.) **So the {1,2}-funnel of w658 has no type II (i)-coset for P = 5.** **P = 7, {1,2}-box (K = 504):** 154,688 u,
  309,376 orbits (1,700 elliptic), NOCERT 0, 2,796,174 window values, all separated by a quotient, **0 hits**, 329 s
  (`results/round49_twfam_cert_w658_p7_box12_0_504.txt.gz`; `round49_twfam_pycheck7.py`: 30 random orbits with
  ‖g‖ ≤ 300, 360 window values evaluated exactly, 0 mismatches). **P = 7, {2,3}-box (K = 504):** 154,688 u, 309,376 orbits (1,210 elliptic), NOCERT 0,
  2,792,382 window values, all separated by a quotient, **0 hits**, self-check failures 0, 337 s
  (`results/round49_twfam_cert_w658_p7_box23_0_504.txt.gz`; Python re-check: 30 random orbits with ‖g‖ ≤ 300, 362 window values evaluated exactly, 0 mismatches). **So the full funnels of w658
  ({1,2} for P = 5; {1,2}, {2,3} for P = 7) contain no (i)-coset other than the four member classes, of either type.** The slice-0 boxes of both
  primes were not certified in full this round, except the first P = 5 segment: **P = 5, slice 0, n ≤ 530** (164,586 u, 329,172
  orbits, NOCERT 0, 2,970,446 window values, 372 evaluated directly): **372 hits, all at base points (190 at (1, 0),
  182 at (−1, 1)), the same hit set as the base scan of the whole slice-0 box (whose hits all have n ≤ 113), all in
  the four member classes** (346 s, `results/round49_twfam_cert_w658_p5_boxchi_0_530.txt.gz`; R48's Python re-check:
  20 hit orbits + 30 random orbits with ‖g‖ ≤ 300, 598 window values, 0 mismatches). Not certified in full: P = 5 slice 0 for 531 ≤ n ≤ 1590 and P = 7 slice 0 (n ≤ 1572), together about
  1.5 h here (estimated from the base scans); `run.sh WD boxes658` resumes there.
* Separation: R40's certificate `certificates/round40_twcase_witness_famsep.txt` (degree 10) separates t from T^{±1}
  in G_w; its relator is w658 up to rotation (checked), and it passes `round36_coord_sepcheck.py` (1 PERM OK, ALL OK)
  and `round39_kadj_permcheck.py --order` (1 OK, 0 FAIL), re-run this round.

**Status of w658** (**computed**, conditional like Theorem 1 on the transferred reductions): its type I (i)-cosets are
exactly the four member classes for P = 5 and there are none for P = 7, so every torus partner of w658 coming from a
type I coset is T or t, and t is separated from T^{±1} in G_{w658} by R40's degree-10 action. **Open for w658:** type II
(i)-cosets in the rest of the two slice-0 boxes (P = 5: 531 ≤ n ≤ 1590; P = 7: n ≤ 1572), which need the full
certification; Proposition B′'s family shows no hit to depth 7, minimum length 270 (§3.3). If they are excluded, w658 contributes no element of Ŝ(E562) ∖ D, exactly like
the members; if not, each new (i)-coset gives a partner whose separation from T, t would be the next question.

### 4.2 Uniform separation over W_t

Not attempted beyond the observation that the three known members behave identically: the same four core (i)-classes
for P = 5, none for P = 7, the same 6 connector types, and the inversion-funnel lengths do not depend on P ∈ {5, 7}.
By definition every member has the (i)-cosets Γ·I (ψ = id) and Γ·μ(φ) (φ = (x ↦ yxx, y ↦ x), φ(t) ~ T⁻¹) and their
mirror images, giving the partners T and t; the question at a member is whether there are more (i)-cosets and whether
t ~ T^{±1} in G_w. The separating actions are member-specific: R43's actions (degrees 14 and 7) and R40's degree-10
action are each an action of exactly one of G_{m344}, G_{m504}, G_{w658} (the other two relators act non-trivially;
**computed**, `w658.py quot`, appended to `results/round49_twfam_w658.txt`). So R43's quotients do not apply to w658 at
all, while the same low-index method does (R40, degree 10); no member was found where that method fails, because no
new member was built.

### 4.3 What remains for the whole family

For (TW∞_fam) on all of W_t one needs, for every member w: (a) the T(2,5)- and T(2,7)-(i)-cosets (by Rounds 45–49 a
finite certification for each Whitehead-minimal member, with boxes growing like s*²; Proposition 3/A for the slices;
Lemma B makes the type I part cheap, Proposition B′ isolates the type II part); (b) a separation in G_w of every partner
pair with frames in different left D-cosets. W_t is infinite, partner sets are not uniformly bounded in general (R44
Proposition D, although every member fills, R44 Proposition D′), and if Conjecture MC holds no single finite quotient
separates T from t^{±1} for all members. A family statement therefore needs a uniform argument in G_w (e.g. a uniform
description of the (i)-cosets of members, which would reduce (a) to the four core classes, plus a non-profinite or
member-adaptive separation for (b)); none is available.

## 5. Reproduction

    bash experiments/round49_twfam_run.sh WD build     # compile; member words; P = 5 regression vs R48 (seconds)
    bash experiments/round49_twfam_run.sh WD boxes7    # the 10 P = 7 member segments (resumable; about 1 h)
    bash experiments/round49_twfam_run.sh WD pycheck   # Python re-checks of every finished P = 7 segment
    bash experiments/round49_twfam_run.sh WD theory7   # P = 7 core, spines, geometry, Lemma N/N' checks (~10 s)
    bash experiments/round49_twfam_run.sh WD basept    # base-point lemma against R48 and R47 hits (~1 s)
    bash experiments/round49_twfam_run.sh WD control7  # positive control of the P = 7 certifier on c7 (~1 min)
    bash experiments/round49_twfam_run.sh WD basecheck # base-point mode reproduces R48's 261 hits of m344's {1,2}-box
    bash experiments/round49_twfam_run.sh WD type2     # Proposition B' family to Stern-Brocot depth 7-8 (minutes)
    bash experiments/round49_twfam_run.sh WD w658      # witness: s*, Prop 3/A, core and spines, P = 5 and 7, quot
    bash experiments/round49_twfam_run.sh WD base658   # witness boxes at the base points, P = 5 and 7 (~20 min)
    bash experiments/round49_twfam_run.sh WD basepy    # Python checks of the base-point scans, classification of hits
    bash experiments/round49_twfam_run.sh WD boxes658  # witness boxes, full certification (resumable; hours)
    bash experiments/round49_twfam_run.sh WD py658     # Python re-checks of the witness's fully certified boxes
    export PATH=$HOME/.elan/bin:$PATH; cd lean; lake env lean ACResearch/Round49/TwFamBase.lean

## 6. Files

* `experiments/round49_twfam_pcert.c` — the certifier for P = 5 and P = 7 (§2.4).
* `experiments/round49_twfam_pycheck7.py` — independent Python re-check of P = 7 certificates (§2.5).
* `experiments/round49_twfam_p7theory.py` — P = 7 geometry, Lemma N/N′ checks, identity, θ, core, spines (§2.1–2.3).
* `experiments/round49_twfam_basept.py` — Lemma B checks on R48 and R47 hits (§3).
* `experiments/round49_twfam_w658.py` — the witness pipeline (§4.1), classification of hits, `quot` (§4.2).
* `experiments/round49_twfam_basecheck.py` — independent Python check of base-point scans (coverage, exact
  re-evaluation of hit and random lines, frames).
* `experiments/round49_twfam_type2.py` — the type II family of Proposition B′ (§3.3).
* `experiments/round49_twfam_run.sh` — reproduction.
* `results/round49_twfam_boxes.txt` — headers (the five actions), summaries and Python re-checks of all segments.
* `results/round49_twfam_cert_p7_*.txt.gz` — full per-orbit output of the 10 member segments;
  `results/round49_twfam_cert_base658_*.txt.gz` — the witness's base-point scans; `results/round49_twfam_cert_w658_*`
  — the witness's fully certified boxes (§4.1).
* `results/round49_twfam_p7theory.txt`, `results/round49_twfam_basept.txt`, `results/round49_twfam_w658.txt`,
  `results/round49_twfam_type2.txt`, `results/round49_twfam_lean.txt`.
* `lean/ACResearch/Round49/TwFamBase.lean` — §3 and §2 arithmetic (8 theorems).

## 7. Limits

* Theorem 1 is conditional on exact finite computations (new C code, validated by the P = 5 regression, in-run
  self-checks and the independent Python re-check) and on R45–R47's reductions transferred to P = 7. The transfer is
  by inspection of R46's proofs: their only P-dependent inputs are the listed axis facts, re-verified exactly for P = 7
  and backed by the computed Lemma N/N′ checks; it is not formalised. Proposition Q₇ and Theorem R₇ are R45's proofs
  with the weights of §2.2.
* The quotient filter is used only to exclude hits; a separation is a cycle-type difference in an explicit
  permutation action, re-verifiable from the printed permutations.
* Lemma B is proved; whether a member can have a type II (i)-coset is open, so base-point evaluation alone certifies
  nothing.
* For w658 the slice-0 boxes are certified in full only for P = 5, n ≤ 530, and otherwise scanned at the base points
  (complete for type I (i)-cosets by Lemma B, nothing for type II); its status is "closed modulo type II (i)-cosets in
  the uncertified parts of the two slice-0 boxes".
* Nothing here concerns members other than m344, m504, w658, or a uniform argument over W_t.

## 8. Leads for Round 50

1. **Type II exclusion.** Immediate: finish w658's two slice-0 boxes (`run.sh WD boxes658`, resumable, about
   1.5 h here for the remaining segments), which closes w658 exactly like the members. Structural: Proposition B′ makes the type II (i)-cosets of a member a one-parameter family indexed by
   r ∈ [2, 5/2] ∩ ℚ (the Stern–Brocot subtree below {2, 5/2}) and a finite set S. A growth argument along that
   family (in the style of Lemma N) would give "(i)-cosets of type II: none", after which a box needs only the two
   base-point evaluations per u: the pipeline then costs O(K²) evaluations instead of O(K²·window) and reaches much
   longer members.
2. **Uniform (i)-cosets on W_t.** All three known members have exactly the four core (i)-classes for P = 5 and none
   for P = 7. Try to prove this for all members of W_t (or find a member where it fails, the only place where new
   partners, and hence an elimination, can come from on this route), e.g. through the Round 41 description of W_t as
   unions of (N₁ ∩ N₂)-cosets.
3. **Separation without finite quotients.** For members with partner set {T, t}, (TW∞_fam) is the single question
   t ≁ T^{±1} in G_w. Look for a uniform obstruction (e.g. via the JSJ/Bass–Serre structure of G_w or a translation-
   length argument in a fixed non-finite quotient), since Conjecture MC predicts that no single finite quotient works.
