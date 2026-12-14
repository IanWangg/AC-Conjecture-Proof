# Round 40, track `twcase`: (TW∞) case 1, the |t| bound, and the open (K_adj) pairs

No disproof is claimed. **(TW∞) is false.** The counterexample is explicit, and its combinatorial core is checked in Lean.
It is a failure of W-determinacy, not an element of Ŝ ∖ D, so it eliminates nothing. The reduction of statement (a)
survives in a family-level form (TW∞_fam). A counterexample to (TW∞_fam) *would* be an element of Ŝ ∖ D and would kill
E562. For (K_adj), a new non-metabelian separator (holonomy layers, in C) certifies 769 of the 814 pairs left open in
Round 39. 45 pairs, in 14 classes, remain open. No |t| bound was proved, and V20b/V22 were not run.

Notation is as in [round-37-bridge.md](round-37-bridge.md) and [round-38-twinf.md](round-38-twinf.md): r₀ = `xxxxyXXXy`
(T(2,7)), s₀ = `xyXYYYXYYYXyxyyy` (T(2,5)), D the order-12 frame group, θ₀ = (x ↦ x, y ↦ yxxx) and
θ₁ = (x ↦ XXYXXXYXXXY, y ↦ yxxx) the normal frames (P = 7 and P = 5). T_P = x^P y², G_P = ⟨x, y | T_P⟩,
Ḡ = ℤ/P ∗ ℤ/2, χ = 2e_x − P e_y. c₇ = θ₀(s₀) (length 43) and c₅ = θ₁(r₀) (length 59) are the base words. C_P ⊆ F₂ is the
preimage of the class of c_P^{±1} in G_P, so P₁ = θ₁⁻¹(C₅) and P₀ = θ₀⁻¹(C₇). μ: Aut F₂ → GL₂(ℤ) is taken with columns
ab α(x), ab α(y), so μ(α∘β) = μ(α)μ(β). Matrices are written (a, b, c, d) = [[a, b], [c, d]].

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Proposition C (coincidence criterion).** Let ψ ∈ Aut F₂ with ψ(t) ~ T_{P′}. Some w ∈ C_P has ψ(w) ∈ C_{P′} (so t is a second base-type partner of w, with transporter ψ) iff c_P ~ ψ⁻¹(c_{P′})^{±1} in Q_t = ⟨x, y \| T_P, t⟩. | **proved** (§1.2); abstract core **Lean** `ACResearch.Round40.TwCaseCoin.coin_iff`, `coin_of_isConj` |
| 2 | **(TW∞) is false.** w (length 658, Whitehead-minimal, normal frame P = 5) has the base-type partners T₅ = x⁵y² and t = `XYYYXyy`, with transporters id and φ = (x ↦ yxx, y ↦ x). The frame difference is F = μ(θ₁)⁻¹μ(φ)μ(θ₁) = (5, −2, 7, −3) ∉ D. So s = θ₁⁻¹(w) and s′ = θ₁⁻¹(φ w) lie in P₁, χ = θ₁⁻¹φθ₁ maps s to s′, and μ(χ) ∉ D. | **proved**. w ∈ C₅ and φ(w) ∈ C₅ hold by construction (free-group identities), and a second check is the Lemma K key test (computed). Core **Lean**: `Q_trivial` (from `x_eq`, `y_eq`, `B_conj`), `frame_value`, `theta_inv`, `frame_not_in_D`, with R38 `TwInf.not_tw_of_two_partners` |
| 3 | The two families at w differ: t is conjugate neither to T₅ nor to T₅⁻¹ in G_w (degree-10 permutation image). This is a W-determinacy failure, not an element of Ŝ ∖ D. | computed; certificate `certificates/round40_twcase_witness_famsep.txt` passes `round36_coord_sepcheck.py` (1 PERM OK, ALL OK) and the independent `round39_kadj_permcheck.py` (1 OK, 0 FAIL) |
| 4 | **Statement (a).** Proposition 6.3 of R37 still holds with (TW∞) replaced by the family-level (TW∞_fam) (§1.5). A counterexample to (TW∞_fam) is an element of Ŝ ∖ D (R37 §6.3, "meaning"). (TW∞) itself can no longer be used. | **proved** (§1.5, from R37's proof) |
| 5 | **Census, \|t\| ≤ 24.** 616 pairs (P, P′, t) were tested. Each (P, P′) has 1 allowed t. Of the rest, 545 are separated in H₁(Q_t) and 2 by small permutation quotients. Of the 65 left, **48 are coincidences**, i.e. (TW∞) failures for some base partner: 5 for (7,7), 14 for (7,5), 13 for (5,7) and 16 for (5,5). GAP separates 2 in finite Q_t (order 2184), and 15 are undecided (more than 200,000 cosets). | computed (Python + GAP coset enumeration and `IsConjugate`; `results/round40_twcase_coin24.txt`). The (5,5) entry t = `XYYYXyy` is also Lean (#2) |
| 6 | **Profinite obstruction.** No residue-class cover by finite quotients of F₂ can prove case 1 of (TW∞) for all transporters at once (§1.7). | **proved** |
| 7 | **The pure stabiliser Σ of ρ₀: F₂ → Ḡ.** For ψ ∈ Σ, a coincidence holds iff m \| k, where m = (a, b)·(P, 2), k = (a, b)·ab(c_P) and (a, b) = (χμ(ψ) − χ)/2P. | **proved** (§1.7) |
| 7′ | For μ(ψ) ∈ ⟨T_P = (1,P,0,1), L₂ = (1,0,2,1), R_P = (1,−P,0,−1)⟩, the only coincidences are μ(ψ) ∈ {I, R_P}, which are allowed. Also μ(Σ) = ⟨T_P, L₂, R_P⟩. | **conjectured**. The ping-pong proof is sketched in scratch, not written out. Computed: all of μ(Σ) with entries ≤ 25 for P = 5, 7 (5,830 and 5,586 matrices) gives only R_P; Γ₀-search over reduced words ≤ 14 gives 0 solutions; in the box \|entries\| ≤ 30, μ(Σ) ⊆ ⟨T_P, L₂, R_P, −I⟩ (`results/round40_twcase_sigma.txt`) |
| 8 | **\|t\| bound.** None proved. R38's existence argument for L(c₀) assumed (TW∞), so it no longer applies. The witness has partners of length 7 on a minimal word of length 658. | **open** |
| 9 | **Lemma H (holonomy invariant).** For a transitive action of G_W with point stabiliser H, the multiset of pairs (cycle length, holonomy in H^ab) is a conjugacy invariant, and inversion negates holonomies. This gives hyperplane layers of degree k·p. | **proved** (§3.1) |
| 10 | **(K_adj): 769 of the 814 open pairs of R39 are separated.** Pass 1 separates 645 and pass 2 separates 124. Permutation degrees are 9–870, median 21. | computed; certificate `certificates/round40_twcase_kadj_sep.txt` passes `round36_coord_sepcheck.py` (769 PERM OK, ALL OK) and the independent `round39_kadj_permcheck.py` (769 OK, 0 FAIL) |
| 11 | R38's (K_adj) pair, which R39 decided by a degree-30 action, is separated in degree 24: a 3-layer over a degree-8 action with dim H^ab/3 = 2. | computed; `certificates/round40_twcase_r38pair_sep.txt` (sepcheck 2 PERM OK, ALL OK; permcheck 2 OK) |
| 12 | 45 pairs in 14 classes remain open (`results/round40_twcase_kadj_open.txt`). No conjugacy is known. | **open** |
| 13 | (K_adj) on the base classes of V20b and V22. | **not done** (open) |

## 1. (TW∞) case 1

### 1.1 Statement

Lean `ACResearch.Round38.TwInf.TW D P`: for all i, j, s ∈ P_i, s′ ∈ P_j and χ ∈ GL₂(ℤ) (acting on cyclic words up to
inversion through Out F₂), χ·s = s′ implies χ ∈ D. Case 1 (R38 §1.2): one base partner has two base-type torus partners
whose transporters differ outside D. `not_tw_of_two_partners` turns such a pair into ¬TW. Write w for a base partner in
normal frame P, and t for a second torus partner with transporter ψ (ψ(t) ~ T_{P′}, ψ(w) ∈ C_{P′}). The frame is
allowed iff μ(θ_{P′})⁻¹ μ(ψ) μ(θ_P) ∈ D (θ₇ = θ₀, θ₅ = θ₁).

### 1.2 Proposition C (proved; abstract core in Lean)

Put N₁ = ⟨⟨T_P⟩⟩ and N₂ = ⟨⟨t⟩⟩ = ψ⁻¹⟨⟨T_{P′}⟩⟩. Then w ∈ C_P iff w ≡ g c_P^{±1} g⁻¹ (mod N₁). Similarly ψ(w) ∈ C_{P′} iff
w ≡ h d^{±1} h⁻¹ (mod N₂), where d = ψ⁻¹(c_{P′}). `coin_iff` proves, for any normal N₁, N₂ and any c, d: some w satisfies
both congruences iff g c g⁻¹ (h d h⁻¹)⁻¹ ∈ N₁N₂ for some g, h, that is, iff c ~ d in F₂/N₁N₂ = Q_t. The signs are handled by
applying this to c^{±1} and d^{±1}. `coin_of_isConj` is the quotient form. The witness is constructive: write
g c g⁻¹ (h d h⁻¹)⁻¹ = m₁m₂ with m_i ∈ N_i, and put w = m₁⁻¹ g c g⁻¹ = m₂ h d h⁻¹. Equivalently, the image of F₂ in
G_P × G_{P′} under (π, π′ψ) is the fibre product over Q_t (Goursat).

So the existence of a case-1 failure with second partner t depends only on one conjugacy question in a two-relator group.
It does not depend on any length bound for w.

### 1.3 The explicit counterexample (proved)

Take P = P′ = 5, T = `xxxxxyy`, t = `XYYYXyy` and φ = (x ↦ yxx, y ↦ x). Then φ(t) ~ T⁻¹.

* `Q_trivial`: ⟨x, y | T, t⟩ is trivial. `x_eq` and `y_eq` write x and y as products of 7 and 17 conjugates of T^{±1} and
  of B^{±1}, where B = `yyXYYYX` = y²·t·y⁻² (`B_conj`). These are free-group identities proved by `decide`.
* Hence c₅ ~ φ⁻¹(c₅)^{±1} in Q_t, and Proposition C gives a coincidence. `experiments/round40_twcase_witness.py` uses the
  same factorisation to split g = c₅·φ⁻¹(c₅)⁻¹ = m₁m₂ (|m₁| = 715, |m₂| = 629). It outputs w = m₂·φ⁻¹(c₅), cyclically
  reduced and Whitehead-minimal, of length 658 with ab(w) = (−7, −3). The word is in `results/round40_twcase_witness.txt`.
  By construction w ≡ c₅ (mod N₁) and φ(w) ≡ c₅ (mod N₁). As a second check, the Lemma K keys give
  key(5, w) = key(5, φ w) = KEY[5].
* Frames: μ(θ₁) = (−8, 3, −3, 1) and μ(φ) = (2, 1, 1, 0), so F = μ(θ₁)⁻¹μ(φ)μ(θ₁) = (5, −2, 7, −3) (`frame_value`,
  `theta_inv`, which use no axioms). F ∉ D (`frame_not_in_D`, checked against a verbatim copy of the twelve matrices of `Round38.TwInf.Dlist`).
  The left D-cosets reported by R38's `dleft` are (1, −1, 0, −1) (= D) and (2, −1, −1, 0).
* An independent re-test with R38's partner code (`experiments/round40_twcase_wpartners.py 30`) lists every T(2,5) and
  T(2,7) word u with |u| ≤ 30 and |det(ab u, ab w)| = 1. Exactly two have the base key: `XXXXXYY` (frame D) and `XYYYXyy`
  (frame (2, −1, −1, 0)).

So s = θ₁⁻¹(w) ∈ P₁, s′ = θ₁⁻¹(φ(w)) ∈ P₁ and χ = θ₁⁻¹φθ₁ satisfy χ·s = s′ with μ(χ) = F ∉ D, and ¬TW follows from the
definition (or from `not_tw_of_two_partners`). R38's frame test (14,917 classes with WL ≤ 34, partners up to 30) found no
failure. That is consistent: the failure here sits at Whitehead length 658, even though its partners are short.

### 1.4 The families at w differ: a W-determinacy failure (computed)

R37 §6.3 ("meaning of a (TW∞) failure"): s′ has the families Fam(s′, [t₁]) (frame D) and Fam(s′, [χ t₁]) (frame Dμ(χ)⁻¹).
If they coincide, μ(χ) ∈ Ŝ ∖ D and E562 is dead. Otherwise W-determinacy fails. In the normal frame the question is
whether t ~ T^{±1} in G_w. A transitive degree-10 action of G_w gives t the cycle type 2·4² and T the type 1²·8, so
t ≁ T^{±1}. The certificate passes both PERM checkers. **This w is therefore not an elimination.** Nothing was found for
`round24_coordinator_acverify.py` or `round24_coordinator_chirality_replay.py`, because no element of Ŝ ∖ D was found.

### 1.5 What this means for statement (a) (proved)

**(TW∞_fam).** Let s ∈ P_j, s′ ∈ P_i and χ ∈ Aut F₂ with χ(s) = s′, and suppose χ(t_j) ~ t_i^{±1} in G_{s′}, i.e. the
families coincide. Then μ(χ) ∈ D.

**Proposition 6.3′.** (TW∞_fam) ∧ (K_adj) ⇒ (a).

*Proof.* As in R37: (t, W) = ψ(t_j, s) and (t′, W) = ψ′(t_i, s′), with t′ a partner of W in g = Fam(W, [t]), so
t′ ~ t^{±1} in G_W. Then χ = ψ′⁻¹ψ maps s ↦ s′ and χ(t_j) = ψ′⁻¹(t) ~ ψ′⁻¹(t′)^{±1} = t_i^{±1} in G_{s′}. So the
families coincide, and (TW∞_fam) gives μ(χ) ∈ D. ∎

By R37's meaning paragraph, a counterexample to (TW∞_fam) is an element of Ŝ ∖ D. So (TW∞_fam) follows from Ŝ = D, and
the local route to (a) is now exactly "no family coincidence outside D". (TW∞) as stated, the W-determinacy observed in
R36, is false. This does not refute (a). In the frame-D family g = Fam(s′, [t₁]), the second partner χt₁ is not in g (#3),
so (a) is not violated at g.

**A (K_adj) conjugate pair**, if one existed, would be a state (t′, W) with t′ ~ t^{±1} in G_W, in a family adjacent to the
skeleton, with a non-base key. By Theorem T, (t′, W) ∉ Aut·f_i, so the class of E562 would contain a torus state outside
Aut·{f₀, f₁}. Statement (a) and key uniqueness, hence base-family uniqueness (R38 `bfu_iff`), would fail. This gives no
element of Ŝ ∖ D, so E562 would not be eliminated. Instead it would open a new torus skeleton to analyse.

### 1.6 Census of second partners, |t| ≤ 24 (computed)

`experiments/round40_twcase_coin.py 24 6 11` loops over P, P′ ∈ {7, 5} and every T(2,P′) word t in R38's `torus_list`
(|t| ≤ 24; 126 words for P′ = 7, 182 for P′ = 5). For each t it decides whether t is allowed. Otherwise it tries to
separate ψ(c_P) from c_{P′}^{±1} in Q_t by H₁, by the transitive permutation quotients of G_{P′} of degree ≤ 6 that kill
ψ(T_P), and by SL(2, q) for q ≤ 11. The unseparated cases go to GAP (`round40_twcase_coingap.py`; coset enumeration up to
200,000 cosets, then `IsConjugate`). Results by (P, P′), counted as ab-separated / allowed / quotient-separated / open:

* (7,7): 114 / 1 / 0 / 11
* (7,5): 163 / 1 / 0 / 18
* (5,7): 109 / 1 / 0 / 16
* (5,5): 159 / 1 / 2 / 20

GAP finds 48 coincidences among the 65 open cases (5, 14, 13, 16). Many have Q_t trivial (`size=1`), for example
`XYYYXyy`, `XYXYXYXyxy` and `XXXYXXXYXXXYxyxY`. Each of the 48 is a (TW∞) failure for some base partner, by
Proposition C. GAP separates 2 in finite Q_t (order 2184), and 15 are undecided. Coincidences are therefore abundant at
small |t|, and the explicit one is not an accident. The GAP results have no independent second check, except for
t = `XYYYXyy` (Lean). The trivial-Q cases need only the coset enumeration.

### 1.7 Why finite quotients cannot settle case 1, and the pure stabiliser (proved / conjectured)

**Profinite obstruction (proved).** Fix a finite quotient F₂ → K with characteristic kernel N, and let Γ_N ≤ Out F₂ be
the finite-index kernel of the action on F₂/N. Whether K separates ψ(c_P) from c_{P′}^{±1} in the image of Q_t depends
only on the coset Γ_Nψ. An allowed ψ has a coincidence, so K cannot block any coset Γ_Nψ₀ with ψ₀ allowed. For finitely
many quotients K₁, …, K_m, the coset of an allowed ψ₀ modulo ∩Γ_{N_i} is infinite and contains infinitely many
non-allowed ψ, none of which can be blocked. So residue-class covers, the method of R39 Theorem TW, cannot prove case 1.
This was moot once case 1 turned out false. It does **not** apply to (TW∞_fam) for one fixed t: a single non-allowed
μ(ψ) can be separated from the finitely many allowed matrices by a congruence quotient (lead 1).

**Pure stabiliser (proved).** Let Σ be the set of ψ with ρ₀∘ψ conjugate to ρ₀, where ρ₀: F₂ → Ḡ. For ψ ∈ Σ, in G_P
(a central extension of Ḡ by z = x^P):

  ψ(w) = g w g⁻¹ z^{f(w)}, with f a homomorphism, f(w) = (a, b)·ab(w) and (a, b) = (χμ(ψ) − χ)/2P.

Elements of N₁ map to ⟨z^m⟩ with m = f(T_P) = (a, b)·(P, 2). Lemma K (conjugacy in G_P = Ḡ-necklace plus χ) then gives:
a coincidence exists iff m | k, where k = f(c_P). Put λ = χμ(ψ) and β = λ·(P, 2)ᵀ = 2Pm. Using χ(c_P) = ±1 and
e_y(c_P) = −1 (odd), this reduces to β | (λ₁ − 2) with the parity condition. If λ₁ = 2, it forces λ = χ.

The generators act on z = λ₂/λ₁ by z ↦ z + P (T_P), 1/z ↦ 1/z + 2 (L₂) and z ↦ −P − z (R_P), starting from
z₀ = −P/2, the fixed point of R_P. Claim 7′ is that no other orbit point satisfies the divisibility. A ping-pong argument
was sketched but not written out, so 7′ is labelled **conjectured**, with the box computations of #7′ as support. The
twists I + kN about u = (P, 2) lie in the level-Λ congruence group (Λ = Pℤ ⊕ 2ℤ), but the twist I + N is not in Σ (computed for k = 1).

## 2. The |t| bound (open)

Not proved. R38 #4 derived the existence of L(c₀) from (TW∞), so that derivation is void now. Per-class finiteness of base
partners (`orbit_inter_finite_of_tw`) also loses its hypothesis. What remains:

* Under Proposition C, the existence of second partners does not need long t. The census and the witness have |t| ≤ 24
  and |t| = 7. The witness's partners have length 7 on a minimal word of length 658, so a bound |t| ≤ f(|w|) is not
  contradicted. But short partners say nothing about the length of the base partner.
* A |t| bound would now make the transporter set per class finite and effective. That is the input (TW∞_fam) needs class
  by class (lead 2). The syllable analysis (which syllables of φ(s) can grow) was not done this round.

## 3. (K_adj): the open pairs

### 3.1 Lemma H (proved)

Let G_W act transitively on {0, …, k−1}, H = Stab(0), with a Schreier transversal h_i (0·h_i = i). For a cycle
C = (i₀ … i_{ℓ−1}) of g put hol(g, C) = [h_{i₀} g^ℓ h_{i₀}⁻¹] ∈ H^ab.

* Changing the transversal by η ∈ H conjugates the element inside H. Starting the cycle at i₁ = i₀g gives
  η(h_{i₀}g^ℓh_{i₀}⁻¹)η⁻¹. Both leave the class in H^ab unchanged.
* Conjugating g by u sends cycles to cycles (C ↦ Cu) with the same holonomies, by the same computation. So the multiset
  {(ℓ_C, hol(g, C))} is a conjugacy invariant, and g⁻¹ gives the negated holonomies.

For a functional λ: H^ab → F_p, the action induced from H → F_p has degree kp. In it a cycle (ℓ, v) becomes p cycles of
length ℓ if λ(v) = 0, and one cycle of length ℓp otherwise. If the resulting cycle types of u and t differ, the explicit
degree-kp permutations form a PERM certificate. H^ab/p is computed by Reidemeister–Schreier as F_p^{k+1} modulo the k rows
of the rewritten conjugates h_i W h_i⁻¹. The certificates do not depend on Lemma H: the checkers verify the permutations
directly.

### 3.2 The separator and the results (computed)

`experiments/round40_twcase_hol.c` builds two kinds of base action:

* all transitive non-abelian actions of degree ≤ NB, found by brute force and deduplicated;
* SL(2, q) representations with W = ±I and tr[a, b] ≠ 2, acting on P¹(F_q).

Note that this is the action of the SL(2, q) image on the projective line, not GAP's `IsomorphismPermGroup` image. It
also uses derived actions on orbits of points, ordered pairs and unordered pairs (degree ≤ KMAX). For each prime p it
compares holonomy multisets for u against t and against t⁻¹. It prints a base PERM line if cycle types already differ;
otherwise it searches functionals for a separating layer.

* Pass 1 (`./hol 8 200 5,7,11,13,17,19,23 2,3,5,7,11,13 20000`) separates 645 of the 814 pairs.
* Pass 2 (`./hol 8 600 5,7,11,13,17,19,23,29,31,37 2,3,5,7,11,13,17,19,23 40000`) separates 124 of the remaining 169.

A crash in pass 2 ("relator does not close") was caused by truncated pair-orbits. It was fixed by computing full orbits,
and the remaining pairs were rerun. All 769 lines pass both checkers. R38's pair (W = `XXXXYYxYXyyyXyyyXYxxxxy`,
u = `XXXyxxy` against t₇ and t₅) is separated in degree 24, a 3-layer over a degree-8 action with dim H^ab/3 = 2. R39
needed degree 30.

### 3.3 The 45 open pairs

`results/round40_twcase_kadj_open.txt` lists them as (W, t′, t), 45 pairs in 14 classes. They survive every holonomy layer
for:

* base actions of degree ≤ 8;
* SL(2, q) on P¹ for q ≤ 37;
* pair actions of degree ≤ 600;
* p ≤ 23.

No conjugacy is known (R39: the frozen search to cap 40 finds none). Lemma M rules out metabelian images. Natural next
steps are layers of depth 2 (H^ab of the layer kernel), base actions of degree 9–12, and PSL(2, q) for q ≤ 100 on cosets
of the Borel or dihedral subgroups.

### 3.4 V20b and V22

Not run (time). The separator takes "W u t" lines on standard input, so this needs only R39's candidate generation for
the base classes of V20b and V22.

## 4. Reproduction

```
cd experiments
python3 round40_twcase_witness.py                      # witness; prints keys, frames, w   (results/round40_twcase_witness.txt)
python3 round40_twcase_wpartners.py 30                 # all partners of w (R38 partner code)
python3 round36_coord_sepcheck.py ../certificates/round40_twcase_witness_famsep.txt
python3 round40_twcase_coin.py 24 6 11 > coin24.txt     # census; then
python3 round40_twcase_coingap.py coin24.txt > coin24.g; gap -q -o 2g coin24.g < /dev/null | grep ^RES   # (results/round40_twcase_coin24.txt)
python3 round40_twcase_gamma0.py; python3 round40_twcase_sigma.py 25; python3 round40_twcase_sigcount.py 30
gcc -O2 -o hol round40_twcase_hol.c
grep '^OPEN' ../results/round39_kadj_bulk.txt | awk '{print $2, $3, $4}' | ./hol 8 200 5,7,11,13,17,19,23 2,3,5,7,11,13 20000
python3 round36_coord_sepcheck.py ../certificates/round40_twcase_kadj_sep.txt        # 769 PERM OK, ALL OK
python3 round39_kadj_permcheck.py ../certificates/round40_twcase_kadj_sep.txt        # 769 OK, 0 FAIL
export PATH=$HOME/.elan/bin:$PATH; cd ../lean; lake env lean ACResearch/Round40/TwCaseCoin.lean   # axioms printed
```

Lean axioms: `coin_iff`, `coin_of_isConj`, `x_eq`, `y_eq`, `Q_trivial` and `frame_not_in_D` use
[propext, Classical.choice, Quot.sound]. `frame_value` uses none. There is no sorry and no native_decide.

## 5. Files

* `research/round-40-twcase.md` (this report)
* Lean: `lean/ACResearch/Round40/TwCaseCoin.lean`
* Experiments:
  * `experiments/round40_twcase_hol.c`
  * `round40_twcase_coin.py`
  * `round40_twcase_coingap.py`
  * `round40_twcase_witness.py`
  * `round40_twcase_wpartners.py`
  * `round40_twcase_gamma0.py`
  * `round40_twcase_sigma.py`
  * `round40_twcase_sigcount.py`
* Certificates:
  * `certificates/round40_twcase_kadj_sep.txt`
  * `certificates/round40_twcase_witness_famsep.txt`
  * `certificates/round40_twcase_r38pair_sep.txt`
* Results:
  * `results/round40_twcase_kadj_open.txt`
  * `results/round40_twcase_witness.txt`
  * `results/round40_twcase_coin24.txt`
  * `results/round40_twcase_sigma.txt`

## 6. Leads for Round 41

1. **(TW∞_fam) on the coincidence sets.** For each non-allowed coincidence t (48 known), let W_t be the set of
   w ∈ C_P with ψ(w) ∈ C_{P′}. W_t is explicit: w = m₁⁻¹gcg⁻¹ over all splittings. Decide whether some w ∈ W_t has
   t ~ T^{±1} in G_w, which would put an element of Ŝ ∖ D in hand. Alternatively, find one finite quotient K that keeps
   π(T) and π(t)^{±1} non-conjugate in K/⟨⟨v⟩⟩ for every v ∈ π(W_t). That is a finite check per t; the profinite
   obstruction does not apply to a fixed t. The degree-10 action that separates at w is the first candidate.
2. **Uniformity in t.** Find a structural criterion for which t give coincidences, for instance Q_t trivial or a finite
   quotient where c_P ~ c_t. Also look for short members of W_t, to find the smallest (TW∞) failures. Then attack
   (TW∞_fam) for all t at once, which needs the |t| bound (§2).
3. **(K_adj).** Finish the 45 open pairs (depth-2 layers, larger base actions, PSL(2, q) on Borel or dihedral cosets) and
   run the separator on the base classes of V20b and V22.
