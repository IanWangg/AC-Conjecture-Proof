# Round 42, track `twfam`: Conjecture MB, the direct attack on W_t, and Claim 7′

No disproof is claimed, and nothing is eliminated. This round has three parts:

* Conjecture MB has an exact reformulation: K_v is metabelian iff ⟨⟨v⟩⟩ ⊇ [L, L] (Proposition MB′, in Lean). No
  finite quotient tested certifies, including the relative p-central covers.
* For the direct question (is there a member w with t ~ T in G_w?), the "same element" case g = 1 is closed,
  modulo an external structure theorem: T = t in G_w forces w to be primitive. No word gTg⁻¹t⁻¹ is a member, for any g.
* R40's Claim 7′ is now proved on Γ = ⟨T_P, L₂, R_P⟩ by a ping-pong argument. The matrix identities, the window lemma
  and the ping-pong over reduced words are in Lean. Whether μ(Σ) = Γ is still open, and it is reduced to a Nielsen-equivalence question in the torus knot group
  G_P.

Notation follows [round-41-twfam.md](round-41-twfam.md) §1.1:

* F = ⟨x, y⟩, T = x⁵y², t = `XYYYXyy`.
* N₁ = ⟨⟨T⟩⟩, N₂ = ⟨⟨t⟩⟩, G₁ = F/N₁, G₂ = F/N₂, and Q_t = F/N₁N₂ = 1.
* W_t is the preimage of Cl^±(c̄) × Cl^±(d̄), with c = c₅ and d = φ⁻¹(c₅). It is conjugation- and inversion-invariant.
* For every member w, H₁(G_w) = ℤ via f(a, b) = 3a − 7b, and f(T) = f(t) = 1.
* (T, w) ~AC (T, c) for every member w: the second relator is multiplied by conjugates of T^{±1}, conjugated and inverted.
  (T₅, c₅) is the E562 pair in the normal frame θ₁ (R40). "E562 AC-trivial" below means: in this frame, as in R37–R41.
* For a finite quotient π: F → K: L = π(N₁ ∩ N₂) = [πN₁, πN₂] (R41's L′; N₁ ∩ N₂ = [N₁, N₂], external as in R41),
  and K_v = K/⟨⟨πv⟩⟩.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Proposition MB′.** Let V ⊴ K and L ≤ K with L ≤ [K, K] ≤ V·L. Then K/V is metabelian iff [L, L] ≤ V, and K/V is abelian iff L ≤ V. For a member v (V = ⟨⟨πv⟩⟩), the hypotheses are R41 Prop C(i). So **MB(K) ⟺ some member v has ⟨⟨πv⟩⟩ ⊇ [L, L]**, and "MC(K)" (some K_v cyclic) ⟺ some member has ⟨⟨πv⟩⟩ ⊇ L. | **Lean** `ACResearch.Round42.TwFam.mb_prime`, `mc_prime`, `mb_prime_quot`, `mc_prime_quot` |
| 2 | MB′ was checked class by class: in every K tested (E10 and its 2-, 3- and 5-central covers; all base actions in #4), met ⟺ [L, L] ⊆ ⟨⟨v⟩⟩ and cyc ⟺ L ⊆ ⟨⟨v⟩⟩, with 0 violations. | computed (`round42_twfam_mb.g`, `MBInfo`) |
| 2b | **MC holds in every K tested**, i.e. some member has K_v cyclic (equivalently, by MB′, ⟨⟨πv⟩⟩ ⊇ L). This covers E10 (4 of 7 classes), its 2-, 3- and 5-covers (10, 8 and 8 of 14), and every base action of the battery in #4. **Conjecture MC** (stronger than MB): every finite quotient has a member with K_v cyclic. Equivalently, cl(W_t) ⊆ F̂ contains a "profinitely primitive" ŵ (§1.1). | MC data computed; Conjecture MC **conjectured** |
| 3 | **Certification is upward-closed.** A bad member of K maps to a bad member of every quotient of K. So among the central p-extensions of K, only the full relative p-central cover E = F/[N, F]N^p (N = ker π) needs testing. | **proved** (§1.2) |
| 4 | **Central-cover battery.** For the degree-10 action E10 (\|K\| = 320), its p-central covers (p = 2, 3, 5; \|E\| = 2560, 2880, 8000) have 14 member classes, 12 bad, and none certifies. The sweep covered all 36 transitive actions of degree ≤ 4 and 47 of the 97 of degree 5 (stopped at the time limit), with 332 relative p-covers (p ∈ {2, 3, 5, 7}) and 811 second covers (\|E\| ≤ 1000). It found **no certifying E**, and MB′ had 0 violations. | computed (`round42_twfam_ccbattery.g`; output `results/round42_twfam_ccbattery.txt`) |
| 5 | **Reformulation of Q2.** T ~ t in G_w via g ⟺ u_g = gTg⁻¹t⁻¹ ∈ ⟨⟨w⟩⟩ ⟺ G_w is a quotient of J_g = ⟨x, y \| gTg⁻¹ = t⟩ (both have H₁ = ℤ). | **proved** (§2.1) |
| 6 | **No u_g is a member,** for any g ∈ F. Modulo N₁, u_g ≡ t⁻¹ for every g. A degree-6 action of G₁ (image A₆) separates u₁ (≡ t⁻¹ mod N₁) from c^{±1} (cycle types [4,2] vs [5,1]). A degree-5 action of G₂ (image A₅) separates u₁ from d^{±1}. So whenever T ~ t in G_w via g, G_w is a **proper** quotient of J_g. | **proved** from a certificate (`certificates/round42_twfam_u1_nonmember.txt`: sepcheck 2 PERM OK, ALL OK; permcheck 2 OK, 0 FAIL) |
| 7 | **The case g = 1 is closed.** If T = t in G_w for a member w, then w is primitive, so E562 would be AC-trivial. The proof: J₁ is the torus knot group T(3, 7), and a one-relator quotient of J₁ with H₁ = ℤ, whose relator is not a proper power, is J₁ itself or ℤ. The same holds for every g ∈ ⟨t⟩⟨T⟩. | **proved**, modulo the external structure theorem for one-relator groups with centre (§2.3) |
| 8 | If some member w has G_w metabelian, then T ~ t in G_w (Lemma M). By Moldavanskii, G_w ≅ ℤ or BS(1, 2). If w = α(yxYXX) with α ∈ Aut F, the pair (T, w) is AC-trivial, so E562 would be AC-trivial. | **proved** (Lemma M: R41 Lean `metabelian_conj`; the Moldavanskii classification is external) |
| 9 | **Claim 7′ on Γ.** For μ(ψ) ∈ Γ = ⟨T_P, L₂, R_P⟩ (P = 5, 7), the only coincidences are μ(ψ) ∈ {I, R_P}. Proof: a window lemma (coincidence ⇒ \|z − z₀\| ≤ δ = P/(2(P−1))) and ping-pong (every other orbit point has \|z − z₀\| ≥ Δ = P(P−2)/(2(P−1)) > δ). | **proved** (§3.1). The algebraic and arithmetic steps and the ping-pong inequalities are in **Lean** (`RP_sq`, `RP_TP_RP`, `RP_L2_RP`, `chi_TP`, `chi_L2`, `chi_RP`, `claim7_window`, `slope_offset`, `pp_L`, `pp_T`, `pp_dist_small`, `pp_dist_large`, `delta_lt_Delta`, and the induction over reduced words `pingpong_dist`, with `slope_TP_pow`, `slope_L2_pow`). The step from `pingpong_dist` to the statement about Γ (Γ = H ∪ HR_P and the slope of χg) is on paper. Computed check over all 354,292 reduced words of length ≤ 11 in H = ⟨T_P, L₂⟩ for P = 5 and 7: regions as claimed, min \|z − z₀\| = Δ exactly, 0 coincidences (`round42_twfam_claim7.py`) |
| 10 | **μ(Σ) reformulated.** ψ ∈ Σ ⟺ ψ(x) = x^A and ψ(y) = y^B in G_P, with A ≡ 1 (mod P) and B odd. Then λ = (2A, −PB) and m = A − B. So χ·μ(Σ) = {(2A, −PB) : (x^A, y^B) Nielsen-equivalent to (x, y) in G_P}. Γ acts by T: (A, B − 2A), L: (A − PB, B), R: (A, 2A − B). | **proved** (§3.2) |
| 11 | The first (A, B) outside Γ·(1, 1) that would give a coincidence are (−4, −3), (−4, −5), (6, 5), (6, 7), all with \|m\| = 1 and all generating G₅. For (6, 5): λ = (12, −25). None of the 49 matrices with χM = (12, −25), det ±1 and parameter \|r\| ≤ 300 is in μ(Σ). **No finite or SL₂ invariant tested separates any of them from (x, y).** The tests: Nielsen orbits in all 12 transitive actions of G₅ of degree ≤ 12 with non-trivial centre image (images cyclic or A₅ ⋊ C₄), and SL(2, p) character-triple orbits for p ∈ {11, …, 71}. Both tests do separate the control (x², y). So μ(Σ) = Γ cannot be proved by these quotients. | computed (bounds only; `round42_twfam_nielsen.py`, output `results/round42_twfam_nielsen.txt`) |
| 12 | μ(Σ) = Γ (the rest of Claim 7′), translation-length growth outside Σ, and the \|t\| bound. | **open**. μ(Σ) = Γ would follow from a Zieschang-type classification of Nielsen classes of generating pairs of ⟨a, b \| a^P = b²⟩ (external, not checked) |
| 13 | (K_adj) on V20b and V22. | **not done** (no pair lists) |
| 14 | Conjecture MB itself, and Q2 for general g. | **open** |

## 1. Conjecture MB

### 1.1 Proposition MB′ (Lean)

Lean `mb_prime`: let V ⊴ K and L ≤ K with L ≤ [K, K] ≤ V ⊔ L. Then derivedSeries K 2 ≤ V ⟺ ⁅L, L⁆ ≤ V.

*Proof.*
* (⇒) [L, L] ≤ [K′, K′] = K″ ≤ V.
* (⇐) K″ ≤ [VL, VL]. Its image in K/V is the image of [L, L], which is trivial (`commutator_sup_le`, via
  `map_commutator`).

`mc_prime` is the abelian analogue. `quot_derivedSeries_eq_bot_iff` translates derivedSeries (K/V) n = ⊥ into
derivedSeries K n ≤ V. ∎

For a member v, put V = ⟨⟨πv⟩⟩. Then L ≤ [K, K] holds because L = [πN₁, πN₂]. And [K, K] ≤ V·L is R41 Prop C(i):
K/L is a quotient of G₁ × G₂, and modulo a member image it is cyclic. Every member v has H₁(K_v) cyclic, so K_v is
cyclic iff it is abelian. Hence:

* **MB(K)** (some K_v metabelian) ⟺ ∃ member v: [L, L] ⊆ ⟨⟨πv⟩⟩.
* **MC(K)** (some K_v cyclic) ⟺ ∃ member v: L ⊆ ⟨⟨πv⟩⟩. This is stronger, and by Prop C every such v is bad.

**Profinite meaning (proved, by R41's compactness argument).** MC for all K ⟺ the closure of W_t in F̂ contains some ŵ
whose closed normal closure is the kernel of f̂: F̂ → ℤ̂ (f(a, b) = 3a − 7b on abelianizations). The good-for-MC member
images form an inverse system, because quotients of cyclic groups are cyclic. A limit ŵ has F̂/cl⟨⟨ŵ⟩⟩ procyclic with
abelianization ℤ̂²/ℤ̂·(7, 3) ≅ ℤ̂. Call such a ŵ "profinitely primitive". An honest member with
⟨⟨w⟩⟩ ⊇ N₁ ∩ N₂ would have G_w = ℤ, so it would be primitive, and E562 would be AC-trivial. MB is the weaker statement
with N₁ ∩ N₂ replaced by its derived subgroup.

**Where MB can fail (R41 §1.5, restated through MB′).** In the chief-factor induction, a non-abelian chief factor M ≤ L
is absorbed (`coset_centralizer_unique`). So is an abelian factor on which some member acts non-trivially
(`le_normalClosure_of_not_commute`). An obstruction to MC therefore lives in an abelian chief factor centralised by the
members: a central extension.

Example: in a Q₈ ⋊ C₃ = SL(2, 3)-type layer, T ↦ an element of order 3 and t ↦ an element of order 6 in the coset sQ₈.
This is the mechanism by which K_v is metabelian but not cyclic.

### 1.2 Upward closure and central covers (proved)

If K → K̄ is surjective and v is bad in K (πT ~ πt^{±1} in K_v), its image is bad in K̄. So a certifying K has only
certifying covers among those tested, and failure propagates down. For p-central extensions of K, every one is a
quotient of the relative cover E = F/[N, F]N^p, so E is the only one that needs testing.

Z = N/[N, F]N^p is the space of coinvariants of the F_p-cycle space of the Cayley graph of K under left translation.
By the 5-term exact sequence, dim Z = dim H₂(K; F_p) + 2 − dim H₁(K; F_p). `CentralCover` builds E as a regular action on K × Z, from a BFS spanning tree and the
fundamental cycles.

### 1.3 Battery (computed)

Commands:

* `gap -q -o 2g round42_twfam_ccbattery.g`, with NMAX = 5, PR = [2, 3, 5, 7], MAXDEG = 40000, MAX2 = 1000.
* Output: `results/round42_twfam_ccbattery.txt`. Each line is
  `G [deg, |K|, |L|, |[L,L]|, nW, nbad, ncyc, nmet, viol, [p, d, nW(E), nbad(E)], [p, q, d₂, nW(E₂), nbad(E₂)], …]`.

In EARLY mode, FamTest stops at the first bad member, so nbad(E) = 1 means "E does not certify".

**Result.** The run covered all 36 transitive actions of degree ≤ 4 and the first 47 of the 97 of degree 5 (in GAP's order; the run was stopped at the time limit): 83 base actions K in all (65 with L ≠ 1). It tested 332 relative
p-central covers E (p ∈ {2, 3, 5, 7}, |E| ≤ 5880) and 811 second covers E₂ (|E| ≤ 1000).

* Every E and E₂ has a bad member, so there is **no certificate** (no PASS line).
* MB′ violations: 0.
* Every base action satisfies MB (83/83) and even MC (83/83): some member has K_v cyclic.

These are computed bounds, not finiteness statements.

E10 (separate run: `round42_twfam_e10cover.g`, output `results/round42_twfam_e10cover.txt`; `MBInfo` and
`CentralCover` on the R40/R41 degree-10 action):

| K | \|K\| | \|L\| | \|[L,L]\| | member classes | bad | K_v cyclic | K_v metabelian | MB′ violations |
|---|---|---|---|---|---|---|---|---|
| E10 | 320 | 80 | 16 | 7 | 6 | 4 | 6 | 0 |
| 2-cover (d = 3) | 2560 | 160 | 32 | 14 | 12 | 10 | 12 | 0 |
| 3-cover (d = 2) | 2880 | 80 | 16 | 14 | 12 | 8 | 12 | 0 |
| 5-cover (d = 2) | 8000 | 80 | 16 | 14 | 12 | 8 | 12 | 0 |

The good members are exactly the non-metabelian ones (met_and_good = 0) in all four groups. The R40 witness is
non-trivial in all three covers, so none of them is a quotient of G_w.

**Status of MB:** open. MB′ turns it into a normal-generation question about [L, L], and no counterexample appeared.

## 2. Direct attack on W_t (Question 2)

### 2.1 Reformulation (proved)

For a member w and g ∈ F: gTg⁻¹ = t in G_w ⟺ u_g := gTg⁻¹t⁻¹ ∈ ⟨⟨w⟩⟩. Equivalently, F → G_w factors through
J_g = F/⟨⟨u_g⟩⟩. Both groups have H₁ = ℤ, because ab(u_g) = (7, 3) = −ab(w), and G_w′ is the image of N₁ ∩ N₂.
The case t ~ T⁻¹ is impossible, since f(T) = 1 = f(t). An element of Ŝ(E562) ∖ D is therefore exactly a member w
together with some g ∈ F with u_g ∈ ⟨⟨w⟩⟩.

### 2.2 No u_g is a member (proved; certificate)

Modulo N₁, u_g ≡ g·1·g⁻¹·t⁻¹ = t⁻¹, independently of g. If u_g were a member, t⁻¹ would be conjugate to c^{±1} in G₁.
Line 1 of `certificates/round42_twfam_u1_nonmember.txt` rules this out: it is the transitive degree-6 action of G₁ with
x ↦ (0,2,4,1,5,3) and y ↦ (1,0,2,5,4,3), image A₆. In it, u₁ = Tt⁻¹ ~ x⁷y³ (≡ t⁻¹ mod N₁) has cycle type [4, 2] and
c has [5, 1].

Line 2 is an independent second witness in G₂ (u_g ≡ T mod N₂, degree 5, image A₅): u₁ has [2, 2, 1] and d has [5].

Both lines pass `round36_coord_sepcheck.py` (2 PERM OK, ALL OK) and `round39_kadj_permcheck.py` (2 OK, 0 FAIL). Found by
`round42_twfam_g1.g`. In G₁, 10 of 20 actions of degree ≤ 6 separate; in G₂, 8 of 20 do.

**Consequence.** If a member w has T ~ t in G_w via g, then ⟨⟨w⟩⟩ ⊋ ⟨⟨u_g⟩⟩. The inclusion is strict by Magnus'
theorem, since w ≁ u_g^{±1}. So G_w is a proper quotient of the one-relator group J_g with the same H₁ = ℤ. The
cheapest candidates, the u_g themselves, are all excluded.

### 2.3 The case g = 1 (proved modulo an external theorem)

u₁ = Tt⁻¹ = x⁶y³x ~ x⁷y³, so J₁ = ⟨a, b | a⁷ = b³⟩ (a = x, b = y⁻¹) is the T(3, 7) torus knot group, with centre ⟨ζ⟩,
ζ = a⁷.

**Theorem.** If w ∈ W_t and Tt⁻¹ ∈ ⟨⟨w⟩⟩, then w is primitive. The same holds for every g in the double coset
⟨t⟩·1·⟨T⟩ = {t^j T^k}. For g = t^j h T^k, u_g = t^j u_h t^{−j} is conjugate to u_h, so only the double coset
⟨t⟩ g ⟨T⟩ matters.

*Proof.*
1. ab(w) = (−7, −3) is primitive in ℤ², so w is not a proper power. Hence G_w is torsion-free (Karrass–Magnus–Solitar,
   external).
2. Let ζ̄ be the image of ζ in G_w. It is central.
3. If ζ̄ = 1, then x⁷ = 1, so x = 1 (torsion-free). Then y³ = 1, so y = 1, and G_w = 1, contradicting H₁ = ℤ.
4. If G_w is abelian, then G_w ≅ ℤ. Every epimorphism F₂ → ℤ has kernel ⟨⟨p⟩⟩ for a primitive p, so by Magnus,
   w ~ p^{±1} is primitive.
5. Otherwise G_w is non-abelian with non-trivial centre. By the structure theorem for two-generator one-relator groups
   with non-trivial centre (**external**: Murasugi 1964; Baumslag–Taylor 1968; Pietrowski 1974; the exact form was not
   re-checked this round), Z(G_w) ≅ ℤ and G_w/Z(G_w) ≅ C_m ∗ C_n with m, n ∈ {2, …, ∞}.
6. G_w/Z(G_w) is a quotient of J₁/⟨ζ⟩ = C₇ ∗ C₃. Its abelianisation C_m × C_n is therefore a quotient of C₂₁. So m and n
   are finite and coprime with mn | 21, i.e. {m, n} = {3, 7}.
7. C₇ ∗ C₃ is finitely generated and residually finite, hence Hopfian. So J₁/⟨ζ⟩ → G_w/Z is an isomorphism, and
   ker(J₁ → G_w) ⊆ ⟨ζ⟩. Since ζ̄ has infinite order, J₁ ≅ G_w.
8. Then ⟨⟨u₁⟩⟩ = ⟨⟨w⟩⟩, and by Magnus w ~ u₁^{±1}. But u₁ is not a member (§2.2), and W_t is conjugation- and
   inversion-invariant. Contradiction. ∎

Now let w be a primitive member, so w = p in a basis {p, q} of F, and write T = T′(p, q). Multiplying T by conjugates
of p^{±1} turns it into T′(1, q) = q^e, and e = ±1 because the group is trivial. So (T, w) ~AC (q^{±1}, p), which is
AC-trivial, and E562 would be AC-trivial. In particular, no member has T = t in G_w as elements, unless E562 is AC-trivial.

**Beyond g = 1.** The proof only uses that J₁ is a torus knot group T(m, n) with m, n prime. For the 52 reduced g with
1 ≤ |g| ≤ 3, greedy Whitehead reduction (R36 `wmin`) of u_g stops at length 12–20 with 4–10 syllables. Only g = 1
reaches the two-syllable form x⁶y³x ~ x⁷y³. So these J_g are presumably not torus knot groups, and §2.3 does not extend
to them directly (computed; the inference is heuristic).

### 2.4 Metabelian members (proved; external classification)

If G_w is metabelian, then T ~ t in G_w by R41 `metabelian_conj`, because H₁(G_w) = ℤ is generated by T and
T ≡ t mod G_w′. By Moldavanskii (**external**), a solvable one-relator group is ℤ, ℤ² or BS(1, n). The condition
H₁ = ℤ leaves ℤ and BS(1, 2).

In BS(1, 2) = ℤ[1/2] ⋊ ⟨b⟩ = ⟨a, b | b a b⁻¹ = a²⟩, every element of b-exponent ±1 is conjugate to b^{±1}. So for
w = α(yxYXX)^{±1} with α ∈ Aut F:
* T ≡ g α(y) g⁻¹ mod ⟨⟨w⟩⟩, so (T, w) ~AC (α(y), w) ~AC (α(y), α(x)⁻¹).
* Hence the pair is AC-trivial.

So a metabelian escape of this form is also an AC-trivialisation of E562. Whether every one-relator presentation of
BS(1, 2) is Aut-equivalent to the standard one was not checked.

**Status of Q2 for general g:** open. Nothing here rules out a member with T ~ t via a long conjugator. The 344- and
504-letter members of R41 were not re-tested this round.

## 3. The |t| bound: Claim 7′

### 3.1 Claim 7′ on Γ (proved)

Setting (R40 §1.7):
* χ = (2, −P), and λ = χ μ(ψ) ≡ χ (mod 2P).
* (a, b) = (λ − χ)/2P, m = Pa + 2b, k = a c₁ + b c₂ with (c₁, c₂) = ab(c_P): (−2, −1) for P = 5 and (4, 1) for P = 7.
  In both cases 2c₁ − Pc₂ = 1 and c₂ is odd (Lean `chi_c5`, `chi_c7`).
* A coincidence means m | k.
* Slopes z = λ₂/λ₁, with z₀ = −P/2 the slope of χ.

Matrices act on row vectors from the right, so T_P: z ↦ z + P, L₂: 1/z ↦ 1/z + 2, R_P: z ↦ −P − z. Along Γχ, the
coordinates λ₁ = 2(1 + Pa) and λ₂ = P(2b − 1) never vanish, so all slopes are finite and non-zero.

**Window lemma (Lean `claim7_window`, `slope_offset`).** Since 2k = a + c₂m, m | k implies m | a.
* If a = 0, then 2b | b c₂ with c₂ odd, so b = 0 and λ = χ.
* If a ≠ 0, then 0 < |m| ≤ |a|. With z − z₀ = P m / (2(1 + Pa)) and (P − 1)|m| ≤ |1 + Pa|, this gives
  |z − z₀| ≤ δ = P/(2(P − 1)).

**Structure (Lean `RP_sq`, `RP_TP_RP`, `RP_L2_RP`, `chi_TP`, `chi_L2`, `chi_RP`).** R_P² = 1, R_P T_P R_P = T_P⁻¹ and
R_P L₂ R_P = T_P L₂⁻¹ T_P⁻¹. So Γ = H ∪ H R_P with H = ⟨T_P, L₂⟩. Every element of Γ preserves λ ≡ χ (mod 2P), and
R_P fixes χ.

**Ping-pong (Lean `pingpong_dist`, from the steps `pp_L`, `pp_T`, `pp_dist_small`, `pp_dist_large`, `delta_lt_Delta`;
syllables are encoded as (type, exponent) lists, and `slope_TP_pow` / `slope_L2_pow` identify them with the matrix
actions on slopes).** Let h ∈ H be a non-trivial reduced word, and put z = z₀·h. Since |z₀| = P/2, induction on the
syllables gives:
* If h = T^k (k ≠ 0), then z = z₀ + kP.
* If the last syllable is L^j (j ≠ 0), the point before it has |z′| ≥ P/2. So |1/z′ + 2j| ≥ 2 − 2/P, and
  |z| ≤ P/(2(P − 1)).
* If the last syllable is T^k (k ≠ 0) after an L-syllable, then |z| ≥ P − P/(2(P − 1)) ≥ P/2.

In every case |z − z₀| ≥ Δ = P(P − 2)/(2(P − 1)), and the bound is attained. For P ≥ 5 we have Δ > δ (5: 15/8 > 5/8;
7: 35/12 > 7/12). Hence z₀·h ≠ z₀, so H is free and acts freely on the orbit of z₀. For g = hR_P,
z₀·g = (z₀·h)·R_P = z₀ iff h = 1, so Stab_Γ(z₀) = {I, R_P}.

**Theorem.** If μ(ψ) = g ∈ Γ gives a coincidence, then z₀·g lies within δ of z₀, so z₀·g = z₀ and g ∈ {I, R_P}. ∎

The computed check (`python3 experiments/round42_twfam_claim7.py 11`, about 1 min) reports "ALL CHECKS PASSED". It
covers all 354,292 non-trivial reduced words of length ≤ 11 for each P: the region assertions, min |z − z₀| = Δ
(15/8, 35/12), 0 coincidences for g and gR_P, and the window bound for |a| ≤ 200. R40's box computations
(entries ≤ 25) agree.

### 3.2 What remains: μ(Σ) = Γ (reformulated, open)

ψ ∈ Σ means ρ₀∘ψ = ρ₀ for ρ₀: F → Ḡ = G_P/Z. In G_P, with z = x^P = y^{−2} central, this says ψ(x) = x z^α = x^A and
ψ(y) = y z^β = y^B, where A = 1 + Pα and B = 1 − 2β. Then λ = (χ(x^A), χ(y^B)) = (2A, −PB), so a = α, b = β and
m = A − B.

ψ ranges over the automorphisms whose basis maps to the pair (x^A, y^B). So χ·μ(Σ) is the set of (A, B) such that
(x^A, y^B) is Nielsen-equivalent to (x, y) in G_P. Two realizations of the same (A, B) differ by an automorphism that is
trivial on G_P. On the Γ-orbit the generators act by T: (A, B) ↦ (A, B − 2A), L: (A − PB, B), R: (A, 2A − B).

By the theorem of §3.1, every (A, B) ≠ (1, 1) with m | k lies outside Γ·(1, 1). The pair (x^A, y^B) generates G₅ iff
gcd(A, B) = 1. Ordered by |A| + |B|, the first such candidates for P = 5 are (−4, −3), (−4, −5), **(6, 5)** and (6, 7),
all with |m| = 1 (computed). For example, (x⁶, y⁵) = (xz, yz⁻²) has λ = (12, −25) and z = −25/12, and it generates G₅
(it contains z⁶ and z⁻⁵). The realizations M = (11, −20, 6, −11) of (−4, −3) and (−19, 40, −10, 21) of (6, 5) fail
R40's `in_sigma` test, as do all 49 realizations of (6, 5) with |r| ≤ 300.

So Claim 7′ (and with it the Σ-part of the |t| bound) comes down to one question: are (x⁻⁴, y⁻³), (x⁶, y⁵), … Nielsen-
equivalent to (x, y) in ⟨x, y | x⁵ = y⁻²⟩? More generally, are the Nielsen classes of pairs (x^A, y^B) exactly the Γ-orbit? A
Zieschang-type classification of Nielsen classes of generating pairs of ⟨a, b | a^p = b^q⟩ would answer this
(**external**, not checked).

Computed bounds (none settles the question):
* Matrices: none of the 49 integer matrices M = M₀ + (5, 2)ᵀ r with χM = (12, −25), det M = ±1 and |r| ≤ 300 is in μ(Σ),
  by R40's `in_sigma` test (M₀ = (−19, 40, −10, 21)). The family is infinite.
* Finite quotients: a Nielsen equivalence in G₅ maps to one in every quotient. In each of the 12 transitive actions of G₅
  of degree ≤ 12 where z acts non-trivially, each of (x^A, y^B) for (A, B) ∈ {(6, 5), (−4, −3), (−4, −5), (6, 7)} lies in
  the Nielsen orbit of (x, y). Of these actions, 8 are
  cyclic (C₃, C₄, C₆, C₇, C₈, C₉, C₁₁, C₁₂), and 4 have image A₅ ⋊ C₄ (order 240, centre C₂; GAP StructureDescription).
  The control (x², y) is separated by all four A₅ ⋊ C₄ actions.
* SL(2, p) characters: put x ↦ order 10 (x⁵ = −I), y ↦ trace 0 and tr xy = c arbitrary. Then all four candidates map to (−x, y), and the
  Aut(F₂)-orbit of the trace triple is a Nielsen invariant. For p ∈ {11, 19, 29, 31, 41, 59, 61, 71}, every c and both
  roots of a² − a − 1, the triple (−a, 0, −c) lies in the orbit of (a, 0, c). The control (x², y) is separated for
  almost all c (e.g. 22/22 for p = 11).
* The Γ-controls (11, 1) and (1, 3) are, as they must be, never separated.

This matches R41's picture of MB: here too the question is invisible to the obvious finite and linear quotients, so a
proof of μ(Σ) = Γ has to use the amalgam structure of G_P. For pairs whose images in Ḡ are (x̄^{±1}, ȳ), Γ is exactly
the group generated by the "central" Nielsen moves u ↦ u v^{2s} and v ↦ v u^{Pr}, computed in [i, j] coordinates
u = x z^i, v = y z^j (proved). What is missing is Zieschang's peak reduction: any Nielsen path between two Nielsen-reduced
pairs can be replaced by one through Nielsen-reduced pairs.

Translation-length growth outside Σ was not attacked. (K_adj) on V20b and V22 was not run, because no pair lists exist.
Porting `round38_twinf_partners.py` remains to be done.

## 4. Reproduction

```
cd experiments
# Lean (MB', Claim 7' algebra, window lemma, ping-pong), ~1 min:
export PATH=$HOME/.elan/bin:$PATH; (cd ../lean && nice -n 5 lake env lean ACResearch/Round42/TwFam.lean)
# Claim 7' ping-pong check (P = 5, 7; words <= 11):
python3 round42_twfam_claim7.py 11
# u_g non-membership: search and certificate check
gap -q -o 2g round42_twfam_g1.g < /dev/null
python3 round36_coord_sepcheck.py ../certificates/round42_twfam_u1_nonmember.txt
python3 round39_kadj_permcheck.py ../certificates/round42_twfam_u1_nonmember.txt
# Nielsen tests for the candidates (x^A, y^B) in G5 (actions file, then both tests; ~1 min):
gap -q -o 2g round42_twfam_nielsen_acts.g < /dev/null
python3 round42_twfam_nielsen.py ../results/round42_twfam_nielsen_acts.txt
# E10 and its 2-, 3-, 5-central covers (a few minutes):
gap -q -o 2g round42_twfam_e10cover.g < /dev/null
# central-cover battery (heavy):
# (SCRATCH = a scratch directory of your own)
nice -n 10 bash -c 'ulimit -v 3000000; echo "NMAX := 5;" > "$SCRATCH"/n5.g; gap -q -o 2g "$SCRATCH"/n5.g round42_twfam_ccbattery.g < /dev/null'
```

## 5. Files

* `research/round-42-twfam.md` (this report)
* `lean/ACResearch/Round42/TwFam.lean`. No sorry and no native_decide. Axioms are
  [propext, Classical.choice, Quot.sound] (`results/round42_twfam_lean_axioms.txt`).
* `experiments/round42_twfam_mb.g` (`MBInfo`, `CentralCover`), `experiments/round42_twfam_ccbattery.g`,
  `experiments/round42_twfam_g1.g`, `experiments/round42_twfam_claim7.py`, `experiments/round42_twfam_nielsen.py`,
  `experiments/round42_twfam_nielsen_acts.g`, `experiments/round42_twfam_e10cover.g`
* `results/round42_twfam_ccbattery.txt`, `results/round42_twfam_claim7.txt`, `results/round42_twfam_lean_axioms.txt`,
  `results/round42_twfam_nielsen.txt`, `results/round42_twfam_nielsen_acts.txt`, `results/round42_twfam_e10cover.txt`
* `certificates/round42_twfam_u1_nonmember.txt`

## 6. Leads for Round 43

1. **Nielsen classes in G_P: settle (x⁻⁴, y⁻³) and (x⁶, y⁵).** Finite quotients and SL₂ characters do not decide
   them (§3.2), so the work has to be done in the amalgam:
   * Either prove Zieschang-type peak reduction for pairs (x z^i, y z^j) in ⟨x, y | x^P = y⁻²⟩ (check Zieschang 1970/77
     and Dunwoody–Pietrowski 1973). That proves μ(Σ) = Γ, hence Claim 7′.
   * Or find an explicit Nielsen path from one of them to (x, y), by BFS in Ḡ-length-bounded pairs. That would be a new
     coincidence with |m| = 1 outside {I, R_P}: a (TW∞) failure, though not an element of Ŝ ∖ D.
2. **Q2 beyond g = 1.** Classify the one-relator quotients of J_g = ⟨x, y | gTg⁻¹ = t⟩ with H₁ = ℤ for short g
   (|g| ≤ 3), extending §2.3. Hopficity plus the "proper quotient" constraint of §2.2 may close the short conjugators.
3. **MB via MB′.** Search directly for a member v with ⟨⟨πv⟩⟩ ⊇ [L, L] in iterated non-central extensions:
   * abelian chief factors with a non-trivial member action;
   * SL(2, q)-type layers over E10.
   Alternatively, prove MB (or MC) by induction on a K-chief series of [L, L] (or of L). By MB′, the inductive step is
   to find, in the coset vM of a member that works for K/M, an element whose normal closure contains M. This is
   automatic unless M is central in the relevant quotient (R41 §1.5), so the central case is the whole problem.
