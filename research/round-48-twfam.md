# Round 48, track `twfam`: Corollary C′ made effective for both members (every box orbit certified; the (i)-cosets are exactly the four core cosets; the partners are exactly T and t, |t| = 7), the decision at these members, a uniform no-triple criterion (Lean bookkeeping) and a correction to Lemma P

No disproof is claimed. Notation as in Rounds 44–47: P = 5, T = x⁵y², c₅, Ḡ = ℤ/5 ∗ ℤ/2 (ρ̄(x) = a, ρ̄(y) = b),
‖·‖ = cyclic syllable length (‖ρ̄c₅‖ = 34), Σ = μ⁻¹(Γ), Γ = ⟨T₅, L₂, R₅⟩; a coset Σψ is an *(i)-coset* of w if
ρ̄ψ(w) ~ ρ̄(c₅)^{±1}. Members: m344, m504 = the two words of `results/round41_twfam_short.txt` (cyclically reduced);
t = `XYYYXyy`, G_w = ⟨x, y | w⟩.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Theorem 1 (effective Corollary C′ for the members).** For w = m344 and w = m504 the (i)-cosets are exactly the four core cosets Γ·I, Γ·diag(−1, 1), Γ·(2, 1; 1, 0), Γ·(−2, −1; −1, 0) (in μ-coordinates; representatives id, (x ↦ X, y ↦ y), (x ↦ yxx, y ↦ x), (x ↦ YXX, y ↦ X)). This proves the Conjecture of Round 47 §3.4. | **proved**, conditional on exact finite computations (**computed**, §2; independent re-checks §2.4) and on the reductions of R45 (Proposition F, Theorem R, ι-pairing), R46 (boxes, Lemmas N, N′, S, half-plane reduction) and R47 (Proposition A, Lemma G*) |
| 1a | Every orbit of both members' {1, 2}-box and slice-0 box is certified, for all k ∈ ℤ: 142,376 + 451,872 orbits (m344) and 246,536 + 772,048 orbits (m504); NOCERT 0, self-check failures 0. Box hits: 463 (m344) and 696 (m504), each in one of the four classes. Of 15.4·10⁶ window values all but 1,160 are separated from ρ̄(c₅)^{±1} by one of five explicit permutation actions; of those 1,160, 1,159 are hits and one is a non-hit. | **computed** (`round48_twfam_fastcert.c`: 48 min of C in 8 resumable segments, against ≈ 15 h per box for R47's code); independent Python re-checks: all 1,159 hit matrices, all 1,159 hit orbits (all have ‖g‖ ≤ 120) and 1,272 random orbits (‖g‖ up to 2,600), 0 mismatches |
| 1b | Hits at k ≠ 0 exist: the 581 base-point hits (R47's W₀-hit orbits) all have s = +1, and all 578 other hits have (s, k) = (−1, 1). So the orbit-level form of the conjecture ("every (i)-coset in a box is the base point of an orbit") is **false as stated**; the coset-level statement (#1) holds. | **computed** |
| 2 | **Corollary 2 (explicit \|t\| bound).** Each member has exactly two T(2,5)-partners up to conjugacy and inversion, T = `XXXXXYY` (from Γ·I and Γ·diag(−1,1)) and t = `XYYYXyy` (from the other two cosets); in particular every partner has cyclically reduced length 7. | **proved** from #1 and R44 Theorem C; the four predicted coincidences are built and verified on the literal words (**computed**, `round48_twfam_partners.py`, ALL OK) |
| 3 | **Decision at these members (Q2).** T has frame D; t has frame D·(2, −1, −1, 0) ∉ D and would give an element of Ŝ(E562) ∖ D iff t ~ T^{±1} in G_w. R43's certificate separates T from t^{±1} in G_w for both members (degree-14 action, \|⟨x, y⟩\| = 2688; degree-7 action, \|⟨x, y⟩\| = 168), and it passes both coordinator checkers (re-run this round). Hence **no element of Ŝ(E562) ∖ D arises from any T(2,5)-partner of m344 or m504**: (TW∞_fam), and the T(2,5) part of (TW∞) at W = w, hold for these two members in complete form (all partner pairs, not only (T, t)). W-determinacy fails at them (two distinct families with different frames), as known since R40–R43. | **proved** (#1, #2 + certificate); certificate **computed**, checked by `round36_coord_sepcheck.py` (ALL OK) and `round39_kadj_permcheck.py --order` (2 OK, 0 FAIL) |
| 4 | T(2,7)-partners of the members: none with \|t\| ≤ 30 (206 T(2,7) torus words, 5 with \|det(ab t, ab w)\| = 1, none passes R38's key test); T(2,5) at the same cap gives exactly T and t (consistent with #2). A finite-quotient obstruction (no pair in the Nielsen orbit of (π a, π b) puts w into the cycle type of π ρ̄(c₇)) would exclude T(2,7)-partners completely; none exists in 40 random small actions of ℤ/7 ∗ ℤ/2 (sanity: never for P = 5). Over all ψ of Nielsen length ≤ 14, ‖ρ̄₇ψ(w)‖ ≥ 42 resp. 78 > 22 = ‖ρ̄₇c₇‖, minimum at ψ = id (heuristic for "no T(2,7)-partner"). Theorem C's machinery has not been run for P = 7. | **computed, bounded**; heuristic; the general statement is **open** |
| 5 | **Proposition 3 (uniform no-triple criterion).** For a cyclic word V and k ≥ 1: if every x/Y-stretch of V and of V⁻¹ has fewer than 6k + 1 pure runs (or fewer than 6k + 3 letters in pure runs), then W_k(Φ_{S′}(V)) has no alternating triple for every S′ ∈ {L, R}*. In particular "< 7 pure runs (or < 9 pure letters) in every stretch" excludes all slices k ≥ 1 of the {2, 5/2}-funnel, and with R46 Lemmas N, N′, S gives ‖ρ̄Φ(V)‖ ≥ 4(\|V\| − 2s(V)) there. | **proved** (Lemma T, corrected Lemma P); run-level bookkeeping **Lean** (`no_triple_criterion`, `iterL_R_pureRuns_le`, `tripleRuns`, `tripleLen`, `stepL_pureRuns_le`, …, `lean/ACResearch/Round48/TwFamRuns.lean`) |
| 5a | For the members the longest stretches have 9 (m344) and 11 (m504) pure runs over all 8 orderings and both sides, so Proposition 3 alone excludes every k ≥ 2; k = 1 still needs R47's finite search (Proposition A). | **computed** (`round47_twfam_triple.py stretch`) |
| 6 | **Correction to R47 Lemma P.** "Pure runs never lengthen" is false: under L, x x Y x Y x x ↦ x Y Y x x (the run x¹ vanishes and two Y¹ merge into Y²). What holds, and what R47's finiteness argument needs, is that the number of pure runs and the number of pure letters of a stretch never increase. Proposition A is unaffected. | **Lean** (`stepL_pureLen_le`, `stepR_pureLen_le`, and the example `stepL [cutN, x 2, Y 1, x 1, Y 1, x 2, cutN] = [cutN, x 1, Y 2, x 1, cutN]` by `decide`) |
| 7 | What the whole family W_t still needs: #1–#3 cover exactly the two members m344, m504 (and only their T(2,5)-partners). W_t is infinite, members can have infinitely many partners (R44 Proposition D), and no single finite quotient can certify all members if Conjecture MC holds; a family statement needs a uniform argument (§3.4). | **proved** (the reductions) / **open** (the family) |
| 8 | Q4 (profinite question for the Δ = 1 members) was not attempted. | — |

## 1. What had to be certified

By R45 Proposition F every coset Σψ is one of 28 core cosets or lies in the {1, 2}-funnel or the {2, 5/2}-funnel.
For the members (R46 §3.3–§4, R47 §2–§3):

* core: evaluated directly (4 (i)-hits per member, the four classes of #1);
* {2, 5/2}-funnel, spines top·R^k: Lemma G* thresholds 8–16, all lengths ≥ 582 resp. 814, no hit (R47; re-run here,
  `round47_twfam_members_eff.py`);
* {2, 5/2}-funnel, slices k ≥ 1: no (i)-coset (R47 Proposition A + R46 Lemmas N, N′, S: lengths ≥ 512 resp. 864);
* {1, 2}-funnel: every (i)-coset is Σψ_k for a twist orbit W_k = w′(g, h^s g^k) (R45 Theorem R) through the box
  ‖Bu‖₁ = \|2n − m\| + \|m − n\| ≤ K, K = 342 resp. 450 (R46 §3.3);
* slice 0 of the {2, 5/2}-funnel: the same with the box \|2m − 5n\| ≤ K, \|n\| ≤ 3(K + 20) = 1086 resp. 1410
  (R46 §6 via Corollary N, §4.4; R47 §3.1).

The −u half of each box is θ of the +u half (R46 §3.1: prim_basis(−u) = ι prim_basis(u), ρ̄ι = θρ̄), with hit
matrices M ↦ −M; the four classes of #1 are closed under M ↦ −M (Γ·(−I) = Γ·diag(−1, 1), Γ·(−2, −1; −1, 0) =
−Γ·(2, 1; 1, 0); exact Γ-membership test `in_gamma`). Round 47 certified only the orbits whose base point W₀ is a hit
(581 orbits); the other ≈ 10⁶ orbits of the four boxes were open. This round certifies all of them, for all k ∈ ℤ.

## 2. All box orbits certified (Q1)

### 2.1 Method (`experiments/round48_twfam_fastcert.c`)

Write w′ = w(BX, BY) in the basis (γ, δ) = (XXXYXXYXXY, XXY) (β⁻¹ = (yyyX, YxYYYxYYY), as R46/R47); cyclically
w′ = ∏ᵢ γ^{Aᵢ} δ^{εᵢ}, so W_k = ∏ᵢ g^{Aᵢ + kDᵢ} h^{sεᵢ} with Dᵢ = [εᵢ₋₁ = 1] − [εᵢ = −1]. The Dᵢ ≠ 0 are the
*twisted blocks* (994 resp. 1542); between two of them sits a k-independent *connector* C_j. For both members the
connectors fall into only **6 types** (as words in g, h): h^{±1} and h^e g^{±1} h^{e′}.

*Loxodromic g (‖g‖ = ℓ > 0), Lemma G* (R47 §4.1).* Conjugate g to cyclically reduced form. For a direction
(k → +∞ or −∞) let σ_j be the eventual sign of a_j + kd_j at the j-th twisted block. A margin M_j ≥ 1 is admissible if
T_j = g^{σ_j M_j} C_j g^{σ_{j+1} M_j} (reduced in Ḡ) has \|T_j\| ≥ 2ℓ, starts with g^{σ_j} and ends with
g^{σ_{j+1}}. Then for k beyond k₀ = max_j ⌈(M_{j−1} + M_j − σ_j a_j)/\|d_j\|⌉,
‖W_k‖ = Σ_j \|a_j + kd_j\|ℓ + Σ_j (\|T_j\| − 2M_jℓ) ≥ Σ_j \|T_j\| ≥ 2ℓ·(#twisted blocks) > 34. **New:** an
admissible margin depends only on (type of C_j, σ_j, σ_{j+1}), so it is computed once per class (≤ 24 classes)
instead of once per connector (994 resp. 1542 times in R47's `xorbit`).

*The window* [−k₀⁻, k₀⁺] (k₀ ≤ 9 in all boxes). For each k in it, W_k is pushed through five homomorphisms
π_r: Ḡ → S_d (r = 0, …, 4): Q0 = R44's degree-15 action (`certificates/round44_twfam_hp0_fill.txt`), Q1–Q4 seeded
random transitive actions of degrees 16, 21, 12, 25 (a = disjoint 5-cycles, b = disjoint transpositions; a⁵ = b² = 1
and transitivity checked at start; all permutations printed in each output header). With tables of π_r(g)^e
(\|e\| ≤ 64) and π_r(h)^{±1}, π_r(W_k) costs one product per letter of w′ instead of a word of ≈ 10⁵–10⁶ syllables.
If the cycle type of π_r(W_k) differs from that of π_r(ρ̄c₅) (the same for ρ̄c₅^{−1}), W_k ≁ ρ̄(c₅)^{±1}
(*separated*). Otherwise W_k is evaluated exactly and compared cyclically with ρ̄(c₅)^{±1} (R47's test).

*Elliptic g:* order 1, 2 or 5, so the pair (g, h^s g^k), hence the coset, depends only on k mod 10: window 0..9.

*Self-checks:* every 2000th orbit: all window values evaluated exactly (a separated value must not be a hit —
`FILTER-BUG`) and the Lemma G* formula compared with the exact length at k₀ and k₀ + 1 in both directions
(`FORMULA-MISMATCH`).

### 2.2 Validation against Round 47's code

| test | fastcert (half-plane) | R47 `xorbit` restricted to the half-plane |
|---|---|---|
| c₅'s w_min, {1,2}-box K = 24 | 720 orbits, 40 hits | identical (m, n, s, k)-set |
| c₅'s w_min, slice-0 box K = 24, n ≤ 210 | 6,216 orbits, 36 hits | identical |
| m344, {1,2}-box K = 40 | 1,960 orbits, 11 hits (5 at k = 1) | identical |

### 2.3 The four boxes

| member, box | half-plane u | orbits (elliptic) | NOCERT | window values | separated (Q0 / Q1 / Q2 / Q3 / Q4) | direct = hits (k = 0 / k = 1) | max k₀ | self-checks (failures) | time |
|---|---|---|---|---|---|---|---|---|---|
| m344, ‖Bu‖₁ ≤ 342 | 71,188 | 142,376 (1,656) | 0 | 1,359,250 | 1,358,989 (1,322,844 / 35,997 / 148 / 0 / 0) | 261 (129 / 132) | 9 | 70 (0) | 1.3 min |
| m344, \|2m − 5n\| ≤ 342, n ≤ 1086 | 225,936 | 451,872 (1,330) | 0 | 4,297,929 | 4,297,727 (4,159,281 / 137,875 / 537 / 30 / 4) | 202 (103 / 99) | 9 | 225 (0) | 15 min |
| m504, ‖Bu‖₁ ≤ 450 | 123,268 | 246,536 (2,470) | 0 | 2,352,458 | 2,352,074 (2,275,788 / 75,977 / 306 / 3 / 0) | 384 (193 / 191) | 9 | 122 (0) | 3.8 min |
| m504, \|2m − 5n\| ≤ 450, n ≤ 1410 | 386,024 | 772,048 (1,954) | 0 | 7,342,417 | 7,342,104 (7,105,724 / 235,416 / 918 / 35 / 11) | 313: 312 hits (156 / 156) + 1 non-hit | 9 | 383 (0) | 28 min |

The half-plane counts agree with R46/R47 (71,188; 225,936; 123,268; 386,024). The k = 0 hits are exactly R47's 581
W₀-hit orbits (129, 103, 193, 156; identical (m, n, s, k, M) sets with `results/round47_twfam_certlist_members.txt.gz`). No elliptic orbit has a hit. Outputs: `results/round48_twfam_cert_*.txt.gz` (one
line per orbit) and `results/round48_twfam_boxes.txt` (headers, summaries, all hit lines).

### 2.4 Independent checks

* **Matrices:** all hit matrices re-derived in Python from (m, n, s, k) (R46 `prim_basis`, R47 `members_eff.py
  mcheck`): 463 (m344) + 696 (m504), 0 mismatches.
* **Orbits:** `round48_twfam_pycheck.py` recomputes sampled orbits with the R46/R47 Python code only (Stern–Brocot
  basis, R47 `conj_reduce`, R47 `lemma_gstar` with one margin per connector and a different search rule, so the
  windows differ; the permutation actions are re-read from the C header and re-checked; direct evaluation by R47
  `is_hit`) and compares the hit sets: m344 {1,2}: all 261 hit orbits + 300 random orbits (ℓ ≤ 120), 0 mismatches;
  m344 slice 0, n ≤ 540: all 202 hit orbits + 300 random, 0 mismatches; m344 slice 0, n ≥ 541 (ℓ ≥ 1082 there):
  30 random orbits (ℓ ≤ 1200), 0 mismatches; m504 {1,2}: all 384 hit orbits + 300 random (ℓ ≤ 120); m504 slice 0,
  n ≤ 450: all 312 hit orbits + 300 random; n ≥ 451 (ℓ ≥ 902, 1602, 2222 in the three far segments): 20 + 12 + 10
  random orbits; and the single non-separated non-hit window value (orbit (3158, 1263), s = −1, ℓ = 2526) alone:
  0 mismatches everywhere.
* **Γ-reduction:** `round47_twfam_members_eff.py` (exact Γ-membership by slope reduction, R45) puts every hit, the
  core hits and the spine scan together: 4 classes per member (§0 #1).

### 2.5 Theorem 1 and the k = 1 hits

Combining §1 with §2.3–2.4: the (i)-cosets of each member are the four classes of #1. The new orbits contribute no new
coset, but they do contribute hits at k = 1: every hit with W₀ a hit has s = +1, every other hit has (s, k) = (−1, 1)
(W₁ = w′(g, h⁻¹g)), always in an orbit with exactly one hit. So "every (i)-coset in a box is a base point" is false
for the Christoffel normalisation of δ_u; it becomes true only after re-basing the s = −1 orbits at δ_u⁻¹γ_u.
Proving the coset-level statement without computation would need a reason why the s = −1, k = 1 points are Γ-equivalent
to s = +1, k = 0 points; the data say they always are (heuristic).

## 3. From the bound to E562 (Q2)

### 3.1 The partners

By R44 Theorem C each (i)-coset satisfying (ii) carries exactly one class of coincidences ψ (ψ(w) ∈ C₅) and one
partner t_ψ = ψ⁻¹(T) up to conjugacy and inversion; cosets without (ii) carry none. `round48_twfam_partners.py`
builds, for each of the four cosets, the predicted coincidence from R44's part_B and checks it on the literal word
(R38 `fullkey`):

| coset | ε | u₀ | k | μ(ψ) | partner | frame (left D-coset) |
|---|---|---|---|---|---|---|
| Γ·I | +1 | (−7, −3) | 0 | (1, 0, 0, 1) | `XXXXXYY` | D |
| Γ·diag(−1, 1) | −1 | (7, −3) | 1 | (−1, 5, 0, 1) | `XXXXXYY` | D |
| Γ·(2, 1; 1, 0) | +1 | (−17, −7) | 0 | (2, 1, 1, 0) | `XYYYXyy` | D·(2, −1, −1, 0) ∉ D |
| Γ·(−2, −1; −1, 0) | −1 | (17, 7) | 0 | (−2, −1, −1, 0) | `XYYYXyy` | D·(2, −1, −1, 0) |

identical for m344 and m504. So the T(2,5)-partners of each member are exactly T and t (Corollary 2), and the
"explicit \|t\|" asked for in Q1 is 7. The bounded search of #4 (torus words up to length 30) finds the same two.

### 3.2 Decision

An element of Ŝ(E562) ∖ D through a member w needs two T(2,·) partners of w with frames in different left D-cosets
whose families Fam(w, ·) coincide (R37 §6.3, R40 Proposition 6.3′). By §3.1 the only such pair among T(2,5)-partners
is (T, t), and the families coincide iff t ~ T^{±1} in G_w. `certificates/round43_twfam_members_sep.txt` (two PERM
lines, one per member; their W are m344 and m504 up to rotation and inversion, checked) separates them:

    python3 experiments/round36_coord_sepcheck.py certificates/round43_twfam_members_sep.txt     -> 2 PERM OK, ALL OK
    python3 experiments/round39_kadj_permcheck.py certificates/round43_twfam_members_sep.txt --order
      OK n 14 u xxxxxyy v XYYYXyy ctype(u) {1: 2, 12: 1} ctype(v) {2: 1, 6: 2}  |<x,y>| = 2688
      OK n 7  u xxxxxyy v XYYYXyy ctype(u) {7: 1}        ctype(v) {1: 1, 2: 1, 4: 1}  |<x,y>| = 168

(the groups are the permutation groups generated by the printed images; we do not identify them further). Hence: **for
m344 and m504 the finite list of T(2,5)-partners is {T, t}, T gives nothing outside D, and t gives nothing because
its family differs from T's.** No elimination of E562 comes from these members.

### 3.3 T(2,7)-partners

A T(2,7)-partner of w is t = ψ⁻¹(T₇) with ψ(w) ~ c₇^{±1} in G₇ = ⟨x, y | x⁷y²⟩ (c₇ = R38's c0 = θ₇(s₀),
‖ρ̄₇c₇‖ = 22, χ₇(c₇) = −1). Three computed checks, none a proof:

* `round48_twfam_p7bounded.py 30`: every T(2,7) torus word of length ≤ 30 (206 words, one transporter each) — no
  partner of either member (the same search for T(2,5) returns exactly T and t).
* `round48_twfam_p7quot.py`: if w had a T(2,7)-partner, then for every action π: ℤ/7 ∗ ℤ/2 → S_d some pair of the
  Nielsen orbit of (πa, πb) (Aut F₂ acting by precomposition) evaluates w to an element with the cycle type of
  π(ρ̄₇c₇). An action where this fails would prove that the members have no T(2,7)-partner at all. In 40 random
  transitive actions of degree 7–14 with Nielsen orbits of ≤ 20,000 pairs (up to conjugacy) the target cycle type
  always occurs, for both members (and, as it must, for P = 5 in 20 actions). So no cheap obstruction exists in small
  quotients; the question needs the P = 7 version of the coset analysis (lead 1).
* `round48_twfam_p7ball.py` (heuristic): the generating pairs (g, h) = (ρ̄₇ψ(x), ρ̄₇ψ(y)) for all ψ of Nielsen word
  length ≤ 14 (173,796 pairs): min ‖w(g, h)‖ = 42 (m344) resp. 78 (m504), attained already at ψ = id, against
  ‖ρ̄₇c₇‖ = 22; no pair satisfies condition (i). For P = 5 the same walk (depth 10, 5,988 pairs) reaches the minimum
  34 = ‖ρ̄c₅‖ at 136 pairs (by Theorem 1 all in the four core cosets), as it must. So for P = 7 the members look like
  "no (i)-coset at all" (the minimum sits at ψ = id and is well above the target) — consistent with no T(2,7)-partner,
  not a proof.

### 3.4 What this covers, and what the family needs

* Covered: the two known short members m344, m504 and their T(2,5)-partners, completely.
* Not covered: (a) T(2,7)-partners of these members (bounded search only, #4; Theorem C works for every odd P ≥ 5, but
  the funnel analysis of R45–R47 and the boxes are specific to ℤ/5 ∗ ℤ/2 and c₅); (b) R40's 658-letter witness and every
  other member: W_t is infinite (Lean `mem_W_mul`: unions of (N₁ ∩ N₂)-cosets). The per-member pipeline (core, spines,
  Proposition A or Proposition 3, two boxes of size ~K² and ~K·3K with K = 18 + 3s*) is finite for each Whitehead-minimal
  member but grows with s(εw); it cannot reach the family.
* For the family, (TW∞_fam) asks t ≁ T^{±1} in G_w for EVERY member. A member conjugate into H_{p₀} has infinitely many
  partners (R44 Proposition D), so partner lists are not uniformly finite, and if Conjecture MC holds no single finite
  quotient separates T from t^{±1} for all members (R42). What is needed is a uniform argument in G_w (e.g. a
  small-cancellation or JSJ description of the members, or a proof of MC's negation for one explicit quotient), not more
  member-by-member computation.

## 4. Uniform no-triple criterion and Lean (Q3)

### 4.1 Statement and proof

**Proposition 3.** Let V be a cyclic word and k ≥ 1. If every x/Y-stretch of V and of V⁻¹ has fewer than 6k + 1 pure
runs, or fewer than 6k + 3 letters in pure runs, then for every S′ ∈ {L, R}* the word W_k(Φ_{S′}(V)) has no
alternating triple.

*Proof.* By Lemma T (R47 §2.1) an alternating triple of W_k(V′) (V′ = Φ_{S′}(V)) is, in V′ or V′⁻¹, a run pattern
B_l · Y(xY)^{q₁−1} · xx · Y(xY)^{q₂−1} · xx · Y(xY)^{q₃−1} · B_r with (q₁, q₂, q₃) ∈ {(k, k+1, k), (k+1, k, k+1)};
its interior consists of 2(q₁ + q₂ + q₃) − 1 ≥ 6k + 1 consecutive pure runs with 2(q₁ + q₂ + q₃) + 1 ≥ 6k + 3 letters
(Lean `pattern_runs`, `pattern_len`, `tripleRuns`, `tripleLen`), so it lies inside one x/Y-stretch of V′ (or V′⁻¹ —
and Φ_{S′}(V)⁻¹ = Φ_{S′}(V⁻¹)). By Lemma P (letter level: R47 Lean `L_junction_pm`, `L_junction_mp`, `L_run_no_cancel`
and the R-versions) a stretch together with its two bounding mixed runs evolves on its own under L and R, by the token
rules of §4.2; every pure run of a stretch of V′ descends from the corresponding stretch of V. By `iterL_R_pureRuns_le`
the number of pure runs and of pure letters of that region never increases along S′, so the stretch of V already had
≥ 6k + 1 pure runs and ≥ 6k + 3 pure letters (`no_triple_criterion`). ∎

With R46 Lemmas N (k ≥ k₁(V)), N′ (1 ≤ k < k₁(V) without alternating triples) and S this gives, under the hypothesis
for all k ≥ 1 (i.e. < 7 pure runs or < 9 pure letters per stretch), ‖ρ̄Φ_{top·R^k·L·S′}ε(w)‖ ≥ 4(\|V\| − 2s(V)) on all
slices k ≥ 1, with no finite search. For the members (#5a) the longest stretches have 9 resp. 11 pure runs (every
ordering, both sides), so the criterion settles k ≥ 2 (13 needed) and R47's exact finite search (Proposition A) is
still needed for k = 1; the refinement that decides k = 1 is the B_l/B_r condition (runs of length ≥ 2 next to the
pattern), which R47 §2.3 tracks in the abstract states.

### 4.2 Lean (`lean/ACResearch/Round48/TwFamRuns.lean`)

A stretch with its bounding runs is a list of tokens `x n`, `Y n` (pure runs) and `cutP`, `cutN` (mixed runs with
their sign). `stepL = mergeN ∘ mapL`: `x n ↦ x (n−1)` (vanishes at n = 1), `Y 1 ↦ Y 1`, `Y n ↦ cutN` (n ≥ 2), mixed
runs fixed; then adjacent negative tokens merge (`Y a, Y b ↦ Y (a+b)`, `Y, cutN ↦ cutN`, …). `stepR` is the mirror.
Theorems (no sorry, no native_decide): `pushN_le`, `pushP_le`, `mergeN_le`, `mergeP_le`, `mapL_runs`, `mapL_len`,
`mapR_runs`, `mapR_len`, `stepL_pureRuns_le`, `stepL_pureLen_le`, `stepR_pureRuns_le`, `stepR_pureLen_le`,
`iterL_R_pureRuns_le` (any word in L, R), `blockRuns_runs`, `blockRuns_len`, `pattern_runs`, `pattern_len`,
`tripleRuns`, `tripleLen`, `no_triple_criterion`; and the merge example of #6 by `decide`.
`#print axioms` for the ten main theorems: `[propext, Classical.choice, Quot.sound]` (results/round48_twfam_lean.txt).
What is *not* in Lean: that concrete L, R act on stretches by these token rules (R47 §2.2, checked there against
concrete L, R on 5,426 pairs) and Lemma T's reading of alternating triples as the pattern (R47 Lean covers its letter
level).

### 4.3 Correction to Lemma P

R47's table (#2) and §2.3 say pure runs never lengthen. Under L, `x x Y x Y x x` ↦ `x x XY x XY x x` = `x Y Y x x`:
the middle x¹ vanishes and the runs Y¹, Y¹ merge into Y². The correct invariants are the number of pure runs (R47 §2.2
states this one correctly) and the number of pure letters of a stretch (new; Lean `stepL_pureLen_le`). R47's
Proposition A needs only finiteness of the abstract state space, which follows from the corrected invariants (pure
letters bounded, mixed runs abstracted to (sign, first, last)), and its exhaustive search itself implements the
merges; so Proposition A stands.

## 5. Q4

Not attempted. For m344, m504 the question gTg⁻¹ = t^{±1} in G_w is already decided by R43's quotients (§3.2).

## 6. Reproduction

    bash experiments/round48_twfam_run.sh WD build      # compile; member words; validation vs R47 xorbit (seconds)
    bash experiments/round48_twfam_run.sh WD boxes      # 8 resumable segments, 48 min in all (each <= 11 min here)
    bash experiments/round48_twfam_run.sh WD reduce     # Gamma-reduction (members_eff) and mcheck (seconds)
    bash experiments/round48_twfam_run.sh WD pycheck    # Python re-checks of samples (minutes)
    bash experiments/round48_twfam_run.sh WD partners   # partners, T(2,7) tests, R43 certificate checkers (~3 min)
    bash experiments/round48_twfam_run.sh WD lean       # lake env lean ACResearch/Round48/TwFamRuns.lean (~15 s)

## 7. Files

* `experiments/round48_twfam_fastcert.c` — certification of every orbit of a box (§2.1).
* `experiments/round48_twfam_pycheck.py` — independent Python re-check of sampled orbits (§2.4).
* `experiments/round48_twfam_partners.py` — the four cosets → partners and frames (§3.1).
* `experiments/round48_twfam_p7bounded.py` — bounded T(2,5)/T(2,7) partner search (#4).
* `experiments/round48_twfam_p7quot.py` — finite-quotient (Nielsen-orbit) test for T(2,P)-partners (§3.3).
* `experiments/round48_twfam_p7ball.py` — Nielsen-ball minimum of ‖ρ̄_Pψ(w)‖ (§3.3, heuristic).
* `experiments/round48_twfam_run.sh` — reproduction.
* `results/round48_twfam_boxes.txt` — per segment: headers (the five actions), summaries, all hit lines; Γ-reduction,
  mcheck and pycheck outputs.
* `results/round48_twfam_cert_*.txt.gz` — full per-orbit output of the 8 segments.
* `results/round48_twfam_partners.txt`, `results/round48_twfam_lean.txt`.
* `lean/ACResearch/Round48/TwFamRuns.lean` — §4.2.

## 8. Limits

* Theorem 1 is conditional on exact finite computations (C, with Python re-checks on samples and on all hits) and on
  R45–R47's reductions, which are pen-and-paper (with Lean for some arithmetic cores). The quotient filter is only used
  to *exclude* hits, and a separation is a cycle-type difference in an explicit permutation action, which any checker can
  re-verify from the printed permutations.
* The certificate program is new code. It implements R47's Lemma G* (proved there) and is validated by identical hit
  sets with R47's `xorbit` on three boxes, by in-run self-checks (295 + 505 orbits re-evaluated in full, Lemma G*
  formula compared at the thresholds; 0 failures) and by the independent Python re-check; a bug that loses hits would
  have to evade all three.
* Nothing here concerns T(2,7)-partners beyond length 30 (and 40 small quotients), members other than m344, m504, or
  the family W_t.

## 9. Leads for Round 49

1. **P = 7 for the members.** Run Theorem C's (i)/(ii) analysis in ℤ/7 ∗ ℤ/2 with c₇ = θ₇(s₀): core cosets, funnel
   lengths, boxes (fastcert needs its ℤ/5 syllable arithmetic and its target generalised to P = 7). The Nielsen walk
   suggests the members have NO (i)-coset for P = 7 at all (minimum 42 resp. 78 > 22 at ψ = id); a proof of that,
   e.g. by R45/R46-type funnel growth, would close the members' contribution to (TW∞) completely.
2. **Base-point lemma.** Prove that a twist orbit can be hit only at its re-based base point (k = 0 for s = +1, k = 1
   for s = −1, i.e. at the pairs (g, h) and (g, h⁻¹g)); all 1,159 hits obey this. Then two evaluations per u (R46's fast
   mode) would certify a box, and the pipeline would scale to longer members.
3. **A third member and the family.** Run the pipeline (Proposition 3 first, then fastcert) on R40's 658-letter witness
   and on new short members; look for a uniform separation of T from t^{±1} in G_w over W_t (the obstruction to MC), or
   for a member where the quotients R43 used fail — the only place an elimination of E562 can come from on this route.
