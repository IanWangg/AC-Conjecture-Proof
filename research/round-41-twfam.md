# Round 41, track `twfam`: (TW∞_fam) on the coincidence sets, finite-quotient certification, the |t| bound, and the last (K_adj) pairs

**No disproof is claimed, and E562 is not eliminated.** For the start coincidence t = `XYYYXyy` (P = P′ = 5), no member w
of W_t with t ~ T^{±1} in G_w was found, and none was excluded for all of W_t. Instead, this round shows why finite
quotients have trouble with (TW∞_fam) on W_t:

* a quotient through a member always fails (Lemma 1, Lean);
* every member coset contains members whose quotient is solvable (Proposition S, proved, key steps in Lean);
* a certifying quotient would need every member's quotient to be non-metabelian (Proposition C, via Lemma M in Lean).

Accordingly, none of the 4,920 transitive actions of F₂ of degree 2–7 certifies W_t (exact test). The degree-10 action
of Round 40 fails too (6 of 7 member classes are bad), and so do all 2,494 elementary-abelian layers over it that were
tested. For all 48 coincidences, no action of degree ≤ 6 certifies W_t.

On the (K_adj) side, **all 45 pairs left open by Round 40 are separated** by line-checkable certificates (both checkers
pass). With Rounds 39 and 40, every one of the 140,692 class pairs of Round 39's frame-test enumeration now has a
certificate. No |t| bound was proved.

## 0. Results

| # | Result | Status |
|---|---|---|
| 1 | **Lemma 1.** Let π: F₂ → K be a finite quotient with π(w₀) = 1 for a member w₀ of W_t, and let πT, πt be weights of K. Then some member w has π(w) = π(T^ε t⁻¹), so πT^ε = πt in K/⟨⟨πw⟩⟩. Such a K cannot certify (TW∞_fam) on W_t. | **Lean** `Round41.TwFam.{lemma1, lemma1_conj, map_eq_top_of_weight, mem_W_mul}` |
| 2 | The degree-10 action of `certificates/round40_twcase_witness_famsep.txt` (\|K\| = 320, \|L\| = 80) meets 7 conjugacy classes of members, and 6 of them are bad. The upper bound U has 11 classes, 10 of them bad. | computed (`round41_twfam_e10.g`); consistent with #1, since π(w_R40) = 1 |
| 3 | **Lemma M** (R39's metabelian blindness, general form). Let A ≤ [G, G] be a normal abelian subgroup with G = ⟨s⟩A. Then s·a ~ s for every a ∈ A. | **Lean** `Round41.TwFam.{lemmaM, metabelian_conj}` |
| 4 | **Proposition C.** Put L′ = π(N₁ ∩ N₂) and K_v = K/⟨⟨πv⟩⟩. A member v with K_v metabelian is bad. So if a finite quotient K certifies W_t, every K_v has derived length ≥ 3, and the image of L′ in K_v (which contains K_v′) is non-abelian. If L′ is abelian, every member is bad. | **proved** (§1.4; uses #3) |
| 5 | **Proposition S.** For every finite quotient K and every member v₀ there is l ∈ L′ with K/⟨⟨π(v₀)l⟩⟩ solvable. Non-abelian chief factors inside L′ can always be killed. | **proved** (§1.5); steps in **Lean** `coset_centralizer_unique`, `le_normalClosure_of_not_commute` |
| 6 | **Corollary C1.** If L′ is abelian or a minimal normal subgroup of K, then K fails. | **proved** (#4, #5) |
| 7 | **Compactness criterion.** A single finite quotient certifies W_t iff no ŵ in the profinite closure of W_t has T̂ ~ t̂^{±1} in F̂₂/cl⟨⟨ŵ⟩⟩. | **proved** (§1.6) |
| 8 | **Battery.** All 4,920 transitive actions of F₂ of degree 2–7 (all subgroup classes of index ≤ 7), tested exactly with the sections: none certifies W_t. For **all 48 coincidences**, none of the 757 transitive actions of degree 2–6 certifies W_t (36,336 tests, exact set or the sound bound U). | computed (`round41_twfam_battery.g`: `tested 4920 pass 0`; `round41_twfam_allt.g`: 48 rows, pass 0) |
| 8b | **Layers over the degree-10 action.** All 2,047 non-zero F₂-labellings of the 11 non-tree Schreier edges (degree-20 actions) and 447 random F₃-labellings (degree 30) were tested exactly for t = `XYYYXyy`, with \|K\| up to 18,895,680. None certifies W_t. | computed (`round41_twfam_e10lift.g`: `DONE tested 2494 pass 0`) |
| 9 | Prop C was checked on all 757 quotients of degree ≤ 6. In all 140 with L abelian, every member is bad with K_v metabelian (0 violations). In all 617 with L non-abelian, and in the degree-10 action, some member has metabelian K_v. (Degree ≤ 5: 56 + 77 of 133.) | computed (`round41_twfam_struct.g`, NMAX = 5 and 6) |
| 10 | **Conjecture MB.** For t = `XYYYXyy`, every finite quotient has a member with metabelian K_v. MB implies that no finite quotient certifies (TW∞_fam) on W_t. | **conjectured**; evidence #8, #9 |
| 11 | The 48 coincidences: \|Q_t\| = 1 ⟺ det(ab T, ab t) = ±1 (23 cases). \|Q_t\| = \|det\| (Q_t cyclic) in 40 of 48. The 8 exceptions have \|Q_t\| ∈ {10, 20, 28, 360}. No t lies in C_P, and no ψ(T_P) lies in C_{P′}. | computed (`round41_twfam_coindata.py`; \|Q_t\| from R40) |
| 12 | **Structural criterion.** If Q_t = 1, t is a coincidence automatically. If Q_t is abelian, t is a coincidence ⟺ ab(c_P) ≡ ±ab(d) mod ⟨ab T, ab t⟩. | **proved** (§2.1) |
| 13 | **Three-partner lemma.** If ⟨T, t₁⟩, ⟨T, t₂⟩ and ⟨t₁, t₂⟩ all present the trivial group, then W_{t₁} ∩ W_{t₂} ≠ ∅ iff three explicit affine lines in ℤ² (one per factor, from H₁) have a common point. | **proved** (§2.2); not evaluated on the census |
| 14 | **Shorter members.** Inserting conjugates of [T^{±1}, g t^{±1} g⁻¹] (\|g\| ≤ 4) shortens R40's witness (658) greedily to 504, then by an annealing walk to **344**. Both words are Whitehead-minimal members (independent key check). | computed (`round41_twfam_shorten.c`, `round41_twfam_checkW.py`; words in `results/round41_twfam_short.txt`) |
| 15 | A \|t\| bound for second partners of Whitehead-minimal base partners. | **open**; reformulation and obstruction in §2.4 |
| 16 | **(K_adj): all 45 open pairs of R40 are separated.** Degrees 10–440, median 90. The separator uses word-free depth-2 hyperplane layers over base actions of degree ≤ 10. | computed; `certificates/round41_twfam_kadj_sep.txt` passes `round36_coord_sepcheck.py` (45 PERM OK, ALL OK) and `round39_kadj_permcheck.py` (45 OK, 0 FAIL) |
| 17 | (K_adj) on the base classes of V20b and V22. | **not done** (open; §3.4) |

Lean: `lean/ACResearch/Round41/TwFam.lean` (no sorry, no native_decide). `#print axioms` (`results/round41_twfam_lean_axioms.txt`):
`mem_W_mul` and `coset_centralizer_unique` use [propext]. `map_eq_top_of_weight`, `lemma1`, `lemma1_conj`,
`le_normalClosure_of_not_commute`, `lemmaM` and `metabelian_conj` use [propext, Classical.choice, Quot.sound].

## 1. (TW∞_fam) on W_t: what one finite quotient can do

### 1.1 Setting

Notation follows R40 (`round-40-twcase.md` §1). F = F₂ = ⟨x, y⟩, T = T_P = x^P y², and t is a second partner with
ψ(t) ~ T_{P′}^{±1}. N₁ = ⟨⟨T⟩⟩, N₂ = ⟨⟨t⟩⟩, G₁ = F/N₁, G₂ = F/N₂, c = c_P and d = ψ⁻¹(c_{P′}). The coincidence set is

  W_t = { w : w ≡ g c^{±1} g⁻¹ (mod N₁) and w ≡ h d^{±1} h⁻¹ (mod N₂) for some g, h }.

By Proposition C of R40 (Lean `Round40.TwCaseCoin.coin_iff`), W_t ≠ ∅ iff c ~ d^{±1} in Q_t = F/N₁N₂. A member w with
t ~ T^{±1} in G_w = ⟨x, y | w⟩ is a family coincidence, and it would give an element of Ŝ(E562) ∖ D
(R40 Proposition 6.3′ and the meaning paragraph). W_t is conjugation-invariant and a union of (N₁ ∩ N₂)-cosets
(Lean `mem_W_mul`).

For the start coincidence t = `XYYYXyy` (P = P′ = 5, φ = (x ↦ yxx, y ↦ x)) we have Q_t = 1 and det(ab T, ab t) = −1.
Then F/(N₁ ∩ N₂) ≅ G₁ × G₂ (Goursat), and W_t is the preimage of Cl^±(c̄) × Cl^±(d̄). §1.4–1.6 assume Q_t = 1. That
holds for this t and for 22 other coincidences (§2.1). Lemma 1 needs no such assumption.

Take sections a, b ∈ N₂ with a ≡ x and b ≡ y mod N₁ (R40's `split`, |a| = 30, |b| = 53), and put c′ = x a⁻¹ and
d′ = y b⁻¹. These lie in N₁, with c′ ≡ x and d′ ≡ y mod N₂. Then u = c(a, b)·d(c′, d′) is an explicit member.
In F/[N₁, N₂] the images A = ⟨ā, b̄⟩ and B = ⟨c̄′, d̄′⟩ commute, and the image of W_t is S̄·Z, where

  S̄ = ⋃ Cl_A(c(ā, b̄)^{±1}) · Cl_B(d(c̄′, d̄′)^{±1}),  Z = (N₁ ∩ N₂)/[N₁, N₂].

Since ⟨x, y | T, t⟩ is a balanced presentation of the trivial group whose one-relator subcomplexes are aspherical, π₂ of
the (contractible) presentation complex vanishes. That gives N₁ ∩ N₂ = [N₁, N₂], i.e. Z = 1 (external: Gutiérrez–Ratcliffe
/ Brown–Loday description of π₂ of a union of presentations). Only exactness of the test below uses Z = 1. Every
negative conclusion uses only S̄ ⊆ image(W_t), which needs nothing.

### 1.2 The exact finite test (computed tool)

`experiments/round41_twfam_famtest.g`, `FamTest(px, py, T, t, c, d, a, b)` works in K = ⟨px, py⟩ (permutations). It
computes L = [N̄₁, N̄₂] and the set S̄ in K/L from the sections, and takes π(W_t) as the preimage of S̄. For each class
representative v it decides whether πT ~ πt^{±1} in K/⟨⟨v⟩⟩. A class is **bad** if they are conjugate. K **certifies**
W_t if no class is bad; then T ≁ t^{±1} in G_w for every w ∈ W_t.

The computed set is always contained in π(W_t), since its elements are images of the members above times
L = π([N₁, N₂]) ⊆ π(N₁ ∩ N₂). So every bad class found is unconditional. The set equals π(W_t) if Z = 1 in F
(external, §1.1), or unconditionally if N̄₁ ∩ N̄₂ = L in K, because π(N₁ ∩ N₂) ⊆ N̄₁ ∩ N̄₂.

Without sections, the bound U = {v : v ~ c^{±1} mod N̄₁, v ~ d^{±1} mod N̄₂} ⊇ π(W_t) is used; a certificate with U
is sound. `FamTest2` finds the sections inside K/[N̄₁, N̄₂] itself. It agrees with `FamTest` on all 88 quotients of
degree ≤ 5 where it applies; the other 45 fall back to U. So `FamTest2` can test the other 22 coincidences with
Q_t = 1, for which R40 provides no sections.

### 1.3 Lemma 1 (Lean) and the degree-10 action

**Lemma 1.** Let π: F → K be onto, with π(w₀) = 1 for some w₀ ∈ W_t, and let πT, πt be weights of K. Then for every
r with π(r) ∈ [K, K] there is a member w with π(w) = π(r).

*Proof (Lean `lemma1`).* π(N₁) = π(N₂) = K (`map_eq_top_of_weight`), so π([N₁, N₂]) = [K, K]. Pick n ∈ [N₁, N₂] ≤ N₁ ∩ N₂
with π(n) = π(r), and take w = w₀n (`mem_W_mul`). ∎

With r = T^ε t⁻¹, where ε makes the degree of r zero in H₁(G_{w₀}) = ℤ, `lemma1_conj` shows that πT^ε and πt coincide
in K/⟨⟨πw⟩⟩. Every quotient of G_{w₀} satisfies the hypotheses. R40's degree-10 action was built as such a quotient of
G_w for its witness w, to separate T from t at that w. So it cannot certify W_t. Computed: |K| = 320, N̄₁ = N̄₂ = K,
|L| = 80, π(W_t) has 7 classes and 6 are bad (`round41_twfam_e10.g`).

### 1.4 Lemma M (Lean) and Proposition C (proved)

**Lemma M** (Lean `lemmaM`). Let A ≤ [G, G] be a normal abelian subgroup and suppose every g ∈ G is s^k a with a ∈ A.
Then for every a ∈ A some c ∈ A has c s c⁻¹ = s a.

*Proof.* δ(c) = c s c⁻¹ s⁻¹ is a homomorphism A → A. Its image B is normal, and s commutes with A modulo B, so G/B is
abelian and A ≤ [G, G] ≤ B. Apply this to s a s⁻¹ ∈ A. ∎

`metabelian_conj` is the case A = [G, G]: in a metabelian group with cyclic abelianization generated by s, every
element ≡ s mod [G, G] is conjugate to s. This is R39's Lemma M in a form that applies directly to finite quotients.

**Proposition C.** Let K be a finite quotient, v a member and K_v = K/⟨⟨πv⟩⟩.
(a) If K_v is metabelian, then v is bad.
(b) In particular, v is bad if the image of L′ = π(N₁ ∩ N₂) in K_v is abelian, because K_v′ lies in that image by (i)
below.

*Proof.* (i) K/L′ is a quotient of G₁ × G₂. Modulo the normal closure of a member image (c₁, d₁), the quotient is cyclic.
Indeed ⟨⟨(c₁, d₁)⟩⟩ contains [c₁, G₁] × [d₁, G₂], and c₁, d₁ are weights of G₁, G₂ (since ⟨x, y | T, c⟩ is trivial),
so G₁/⟨⟨[c₁, G₁]⟩⟩ is generated by the central image of c₁. Hence K_v / (image of L′) is cyclic, and
K_v′ ⊆ image of L′. If that image is abelian, K_v is metabelian.
(ii) For any w with ab(w) in the finite set ab(W_t), H₁(G_w) = ℤ²/ab(w) ≅ ℤ, and T, t are weights of G_w. So both map to
±1, and T ≡ t^{ε} modulo [G_w, G_w] for some ε = ±1. The same holds in the quotient K_v, whose abelianization is cyclic
and generated by πT.
(iii) If K_v is metabelian, `metabelian_conj` with s = πT and a = s⁻¹ π(t^ε) ∈ [K_v, K_v] gives πT ~ πt^ε in K_v. This
proves (a); (b) follows from (i). ∎

So a certifying K needs every K_v non-metabelian, and in particular L′ non-abelian. If L′ is abelian, every member is
bad. This was checked on the 757 quotients of degree ≤ 6 (#9).

### 1.5 Proposition S (proved)

**Proposition S.** For every finite quotient K and every v₀ ∈ π(W_t) there is l ∈ L′ such that K/⟨⟨v₀l⟩⟩ is solvable.

*Proof.* Induction on |L′|. If L′ = 1, K/⟨⟨v₀⟩⟩ is cyclic by (i) above. Otherwise let M ≤ L′ be a minimal normal
subgroup of K. By induction for K/M, there is l₁ with (K/M)/⟨⟨v₀l₁⟩⟩ solvable. All of v₀l₁M consists of members.

* If M is non-abelian, its centre is trivial. By `coset_centralizer_unique`, at most one element of v₀l₁M centralises M.
  Pick v = v₀l₁m that does not. By `le_normalClosure_of_not_commute`, M ≤ ⟨⟨v⟩⟩, so K/⟨⟨v⟩⟩ = (K/M)/⟨⟨v̄⟩⟩.
* If M is abelian, K/⟨⟨v₀l₁⟩⟩ is an extension of an abelian group by a solvable one. ∎

**Corollary C1.** If L′ is a minimal normal subgroup of K, the same argument gives a member v with K_v cyclic, so v is
bad. Together with Proposition C: if L′ is abelian or minimal normal, K fails.

**Where a certificate could live.** Let K certify, and take a K-chief series 1 = L₀ < L₁ < … < L_r = L′. K/L_r
fails (Corollary C1 or (i)), so there is a smallest j with K/L_j failing. Then K̄ = K/L_{j−1} certifies, and the
**abelian** chief factor M = L_j/L_{j−1} satisfies the following for every member v₁ that is bad in K̄/M.

* M is abelian: otherwise some v₁m does not centralise M and M ≤ ⟨⟨v₁m⟩⟩.
* v₁ centralises M: otherwise [v₁, M] ≠ 1 and M ≤ ⟨⟨v₁m⟩⟩ for all m.
* M ∩ ⟨⟨v₁m⟩⟩ = 1 for all m.
* πT, and with it πt (conjugate modulo M⟨⟨v₁⟩⟩, which acts on M through a quotient), has non-zero fixed points on M.
  Otherwise t·m₀ ~ t by conjugation with M, and badness lifts.

So the obstruction lives in a twisted H¹-type class of an abelian chief factor. The quotients K_v at the members given by
Proposition S are solvable, and by Proposition C they have derived length ≥ 3.

### 1.6 Compactness criterion (proved) and Conjecture MB

For a cofinal chain of finite quotients K_i, let B_i be the bad elements of π_i(W_t). Bad elements map to bad elements,
so if no K_i certifies, the B_i form an inverse system of non-empty finite sets. Its limit gives ŵ in the closure of
W_t with T̂ ~ t̂^{±1} in F̂/cl⟨⟨ŵ⟩⟩; the conjugators form a second such system. The converse is clear. So **one finite
quotient certifies W_t iff no such ŵ exists.** The same argument for the property "K_v metabelian" shows that
Conjecture MB (#10) is equivalent to the existence of ŵ in the closure of W_t with F̂/cl⟨⟨ŵ⟩⟩ metabelian. MB would
make (TW∞_fam) on W_t invisible to all finite quotients, though it says nothing about the actual groups G_w. Evidence:
in every quotient where this was checked (#9), failure is witnessed by a metabelian K_v. In the degree-10 action, the
bad members are exactly the metabelian ones (6 of 6).

### 1.7 Battery (computed)

`round41_twfam_battery.g` runs `FamTest` with the sections on every transitive action of F₂ of degree 2–7. That is
4,920 classes of subgroups of index ≤ 7 (`LowIndexSubgroupsFpGroup(F, 7)`), and each test stops at the first bad
class. Result: `tested 4920 pass 0`. Degree ≤ 6 was also run without early exit (#9): 535 of 757 quotients have every
member bad. As a second check, the 88 exact `FamTest2` runs agree with `FamTest`.

**All 48 coincidences.** `round41_twfam_alltdata.py` computes d = φ⁻¹(c_{P′}) for every coincidence; φ⁻¹ comes from
Nielsen reduction of (φ(x), φ(y)) and is checked by φ(φ⁻¹(x)) = x and φ(φ⁻¹(y)) = y. For the start t it reproduces R40's
d. `round41_twfam_allt.g` then runs `FamTest2` on all 757 transitive actions of degree 2–6 for each t. That is 36,336
tests, using the exact set where K/[N̄₁, N̄₂] has N̄₁ ∩ N̄₂ = [N̄₁, N̄₂], and the sound upper bound U otherwise. Result:
**no action certifies any W_t**, and π(W_t) is never empty. For Q_t ≠ 1 only U is available, so there "not certified"
means only that U contains a bad class.

**Layers over the degree-10 action.** A certificate must make all 7 member classes of the degree-10 action good, and
badness does not lift automatically, so its lifts are natural candidates. `round41_twfam_e10lift.g` builds them as in
§3.1: H = Stab(1) is free of rank 11, and every F_p-labelling of the 11 non-tree Schreier edges gives a degree-10p
action. All 2,047 non-zero labellings for p = 2 and 447 random ones for p = 3 were tested exactly, with groups of order
320 to 18,895,680. None certifies W_t. The p = 2 part is exhaustive; the p = 3 sample depends on GAP's random state and
on the CPU budget.

Status of Q1: **open**. An elimination needs an explicit w ∈ W_t with t ~ T^{±1} in G_w. Excluding all of W_t needs
either a certifying finite quotient, which is impossible if MB holds, or a non-profinite argument.

## 2. Coincidences: structure, members, |t| bound

### 2.1 Structural criterion (proved) and the census data (computed)

The data for all 48 coincidences of `results/round40_twcase_coin24.txt` is in `results/round41_twfam_coin48.txt`:
P, P′, t, φ, frame matrix, D-coset, det(ab T, ab t), |Q_t|, t ∈ C_P, φ(T_P) ∈ C_{P′}.

* Q_t is a quotient of G₁ = T(2, P), and H₁(Q_t) = ℤ²/⟨ab T, ab t⟩ has order |det|, which is cyclic because ab T is
  primitive. If |Q_t| = |det|, then Q_t = H₁(Q_t) is cyclic. This holds in 40 of 48 cases, including all 23 with
  det = ±1 (Q_t = 1).
* **Criterion.** If Q_t = 1, the coincidence condition c ~ d^{±1} in Q_t is empty, so every such t is a coincidence. If
  Q_t is abelian, conjugacy in Q_t is equality in H₁, so t is a coincidence iff ab(c) ≡ ±ab(d) mod ⟨ab T, ab t⟩. A
  "coincidence" in 40/48 cases is therefore an H₁ accident. Only the 8 cases with |Q_t| ∈ {10, 20, 28, 360} (det = ±2,
  ±4, ±4, ±3) involve non-abelian conjugacy.
* No t lies in C_P, and no φ(T_P) lies in C_{P′} (0/48). Consider the "junction" words w = (g T^{±1} g⁻¹)(h t^{±1} h⁻¹),
  for which T ~ t^{±1} in G_w is immediate. They are never members: w ≡ h t^{±1} h⁻¹ mod N₁, so membership would need
  t ∈ C_P. A coincidence at a member must therefore come from a less direct relation.

### 2.2 Three partners (proved)

Suppose ⟨T, t₁⟩, ⟨T, t₂⟩ and ⟨t₁, t₂⟩ all present the trivial group, with normal closures N_T, N₁, N₂ pairwise
comaximal. Let E be the image of F in G_T × G_{t₁} × G_{t₂}.

* The map is **not** onto. N_T ∩ N₁ ⊆ [F, F], since ab T and ab t₁ are independent, and H₁ of the product has rank 3.
* E contains 1 × 1 × [G_{t₂}, G_{t₂}]. This is the image of [N_T, N₁], because N_T and N₁ both map onto G_{t₂}. The same
  holds for the other two factors.
* Hence E is the preimage of the image Λ of H₁(F) = ℤ² in H₁(G_T) × H₁(G_{t₁}) × H₁(G_{t₂}) ≅ ℤ³.

Membership in W_{t₁} ∩ W_{t₂} asks only for conjugacy classes in each factor, and conjugation does not change H₁ images.
So W_{t₁} ∩ W_{t₂} ≠ ∅ iff, for some signs, there is v ∈ ℤ² with v ≡ ±ab(c) mod ℤ ab T, v ≡ ±ab(d₁) mod ℤ ab t₁ and
v ≡ ±ab(d₂) mod ℤ ab t₂. In other words, three affine lines meet in a point. This would decide which pairs of
coincidences share members, and so which members carry two second partners. It was not evaluated on the census.

### 2.3 Shorter members (computed)

`round41_twfam_mkins.py T t 4` lists the 636 cyclically reduced commutators [T^{±1}, g t^{±1} g⁻¹] with |g| ≤ 4. They
lie in [N₁, N₂] ≤ N₁ ∩ N₂. `round41_twfam_shorten.c` inserts cyclic rotations of these (23,096 insertables) into a
member and cyclically reduces. Every step stays in W_t (`mem_W_mul` plus conjugation-invariance).

* Greedy, from R40's witness (|w| = 658): reaches 504 after 28 improvements, deterministically, in 9 s.
* Annealing walk (losses ≤ 6 accepted, seed 1, 2,500 steps, 7 min), from the 504-word: reaches **344** at step 599.

Both words are in `results/round41_twfam_short.txt`. They were re-checked independently with R38's keys
(`round41_twfam_checkW.py`):

* w ∈ C_5 and φ(w) ∈ C_5;
* ab(w) = (−7, −3);
* w is Whitehead-minimal (344 and 504).

The walk is still far from |c| + |d| = 88, and the descent had stalled at 344. A shortest-member search would need other
insertables (longer g, or products of two commutators). It becomes a finite problem only once a length bound for members
is known.

### 2.4 The |t| bound (open)

No bound is proved. What follows is a reformulation and the obstruction.

For a fixed Whitehead-minimal base partner w, the second partners t of type P′ correspond to the ψ ∈ Aut F₂ with
ψ(w) ∈ C_{P′}, modulo the stabiliser of [T_{P′}^{±1}] (since t = ψ⁻¹(T_{P′})). A bound |t| ≤ f(|w|) is therefore a
finiteness statement: the orbit Aut·w meets C_{P′} in finitely many points modulo that stabiliser.

* Inside the pure stabiliser Σ (R40 §1.7), membership is the divisibility m | k. R40's Claim 7′ (conjectured) says only
  I and R_P satisfy it in μ(Σ) = ⟨T_P, L₂, R_P⟩.
* Outside Σ, ψ changes ρ₀∘ψ: F₂ → Ḡ = ℤ/P′ ∗ ℤ/2. Membership needs the Ḡ-necklace of ψ(w) to equal that of c_{P′}^{±1}.
  The natural attack is to show that the Bass–Serre translation length of ρ₀ψ(w) grows along every ray of Aut F₂/Σ.

The obstruction is that C_{P′} is a union of N_{P′}-cosets and contains words of every length. Neither Whitehead length
nor translation length alone controls it, and the census (all |t| ≤ 24, witness partners of length 7 on |w| = 658)
gives no counterexample to a bound. Status: **open**, with Claim 7′ as the first concrete step.

## 3. (K_adj): the last 45 pairs

### 3.1 The separator (computed tool)

`experiments/round41_twfam_kadj.g` works with G_W = ⟨x, y | W⟩.

* **Base actions.** All transitive actions of degree ≤ NI (`LowIndexSubgroupsFpGroupIterator`).
* **Layers.** Breadth-first hyperplane layers, computed from the permutations alone, with no subgroup words. For
  H = Stab(1) in an action of degree k, Hom(H, F_p) is the space of F_p-labellings χ of the non-tree Schreier edges that
  sum to zero along each of the k lifts of W (Reidemeister–Schreier; `NullspaceMat` over GF(p)). Each χ ≠ 0 gives the
  degree-kp action (i, a)·g = (i·g, a + χ(i, g)). Depth 2 repeats this on the new action.
* **Test.** A pair (t′, t) is separated when t′ and t have different cycle types. Then t′ ≁ t^{±1} in G_W, and the two
  permutations form a PERM certificate.

The first version used GAP's subgroup machinery (`MaximalAbelianQuotient` plus `PreImage`) and ran out of memory on
depth-2 words. The word-free version takes 0.2–0.5 ms per action in passes 1–2. In pass 3 the time goes into
enumerating the subgroups of index ≤ 10, about 10 s per relator.

### 3.2 Results (computed)

The driver `round41_twfam_kadj_run.py` was run in three passes (logs in `results/round41_twfam_kadj_open.txt`):

| pass | NI | primes | MAXSUB | separated |
|---|---|---|---|---|
| 1 | 7 | 2, 3, 5, 7 | 40 | 25 of 45 |
| 2 | 8 | ≤ 13 | 60 | 16 of the remaining 20 |
| 3 | 10 | ≤ 23 | 60 | the last 4 |

All passes used depth 2. In pass 3, two pairs fall to degree-10 base actions and two to a 3-layer over a degree-9 action
(degree 27). `certificates/round41_twfam_kadj_sep.txt` has 45 PERM lines covering exactly the 45 pairs of
`results/round40_twcase_kadj_open.txt`. Degrees range from 10 to 440 (median 90). Checks:

* `round36_coord_sepcheck.py`: 45 PERM OK, ALL OK;
* `round39_kadj_permcheck.py`: 45 OK, 0 FAIL.

Together with R39 (139,878) and R40 (769), all 140,692 class pairs of R39's frame-test enumeration (14,917 classes) are
now separated by line-checkable certificates. That includes the 41 pairs that R39 could separate only by GAP's
`IsConjugate`. So **(K_adj) holds on R39's whole enumeration** (computed). It is not proved beyond that enumeration's
bounds.

### 3.3 What a (K_adj) failure would have meant for statement (a)

From R40 §1.5, unchanged: a conjugate pair would be a state (t′, W) with t′ ~ t^{±1} in G_W, in a family adjacent to the
skeleton and with a non-base key. By Theorem T it would be a torus state of E562's class outside Aut·{f₀, f₁}. Then
statement (a), key uniqueness and base-family uniqueness (R38 `bfu_iff`) would all fail. It would give no element of
Ŝ ∖ D and would not eliminate E562; it would open a new torus skeleton to analyse. Since every enumerated pair is
separated, this does not happen within the enumeration. Through Proposition 6.3′, the local route to (a) now rests on
(TW∞_fam), plus (K_adj) beyond the enumeration.

### 3.4 V20b and V22 (not done)

The separator only needs "W t′ t" lines. Producing them needs the analogue of `round38_twinf_partners.py` for V20b and
V22: their torus types, base words, Lemma K keys and Theorem-T frames. That was not set up this round (open).

## 4. Reproduction

```
cd experiments
python3 round41_twfam_coindata.py > ../results/round41_twfam_coin48.txt       # §2.1 table
python3 round41_twfam_secdata.py                                             # writes ../results/round41_twfam_t1data.txt
gap -q -o 2g round41_twfam_e10.g < /dev/null                                  # #2 (seconds)
gap -q -o 1g round41_twfam_struct.g < /dev/null                               # #9 (seconds)
echo 'NMAX := 6;' > /tmp/n6.g; gap -q -o 2g /tmp/n6.g round41_twfam_struct.g < /dev/null    # #9, degree <= 6 (1 min)
gap -q -o 2g round41_twfam_battery.g < /dev/null                              # #8 (about 15 min; NMAX = 7)
echo 'BUDGET := 600000; PRIMES := [2, 3];' > /tmp/in.g; gap -q -o 2g /tmp/in.g round41_twfam_e10lift.g < /dev/null  # #8b (12 min)
python3 round41_twfam_alltdata.py round41_twfam_allt_data.g; gap -q -o 2g round41_twfam_allt.g < /dev/null   # #8, all 48 t (6 min)
rm round41_twfam_allt_data.g                                                 # generated input
python3 round41_twfam_mkins.py xxxxxyy XYYYXyy 4 > /tmp/ins.txt
gcc -O2 -o shorten round41_twfam_shorten.c
(grep '^w ' ../results/round41_twfam_t1data.txt | cut -d' ' -f2; cat /tmp/ins.txt) | ./shorten 1000 > /tmp/s504.txt  # greedy: 504
(cat /tmp/s504.txt; cat /tmp/ins.txt) | ./shorten 2500 6 1 /tmp/best.txt                 # annealing walk (seed 1)
python3 round41_twfam_checkW.py ../results/round41_twfam_short.txt 5 yxx,x 5
cd ..
python3 experiments/round41_twfam_kadj_run.py /tmp/k1 /tmp/sep1.txt /tmp/open1.txt 7 2 40 3000 100
python3 experiments/round41_twfam_kadj_run.py /tmp/k2 /tmp/sep2.txt /tmp/open2.txt 8 2 60 5000 150 2,3,5,7,11,13 /tmp/open1.txt
python3 experiments/round41_twfam_kadj_run.py /tmp/k3 /tmp/sep3.txt /tmp/open3.txt 10 2 60 8000 240 2,3,5,7,11,13,17,19,23 /tmp/open2.txt
python3 experiments/round36_coord_sepcheck.py certificates/round41_twfam_kadj_sep.txt     # 45 PERM OK, ALL OK
python3 experiments/round39_kadj_permcheck.py certificates/round41_twfam_kadj_sep.txt     # lines OK 45, FAIL 0
export PATH=$HOME/.elan/bin:$PATH; cd lean; lake env lean ACResearch/Round41/TwFam.lean   # axioms printed
```

The scratch directories `/tmp/k1` etc. must exist. The heavy GAP runs were done under
`nice -n 10 bash -c 'ulimit -v 3000000; ...'`.

## 5. Files

* `research/round-41-twfam.md` (this report)
* `lean/ACResearch/Round41/TwFam.lean`: `mem_W_mul`, `map_eq_top_of_weight`, `lemma1`, `lemma1_conj`,
  `coset_centralizer_unique`, `le_normalClosure_of_not_commute`, `lemmaM`, `metabelian_conj`
* `experiments/round41_twfam_famtest.g`, `round41_twfam_e10.g`, `round41_twfam_battery.g`, `round41_twfam_struct.g`,
  `round41_twfam_allt.g`, `round41_twfam_alltdata.py`, `round41_twfam_e10lift.g`
* `experiments/round41_twfam_coindata.py`, `round41_twfam_secdata.py`, `round41_twfam_mkins.py`, `round41_twfam_checkW.py`,
  `round41_twfam_shorten.c`
* `experiments/round41_twfam_kadj.g`, `round41_twfam_kadj_run.py`
* `results/round41_twfam_coin48.txt`, `round41_twfam_t1data.txt`, `round41_twfam_quotients.txt`, `round41_twfam_short.txt`,
  `round41_twfam_kadj_open.txt`, `round41_twfam_lean_axioms.txt`
* `certificates/round41_twfam_kadj_sep.txt`

## 6. Leads for Round 42

1. **Prove or refute Conjecture MB** for t = `XYYYXyy`, and then for the other 22 coincidences with Q_t = 1, starting
   with the abelian-chief-factor analysis of §1.5. A proof would close the finite-quotient route to (TW∞_fam) on W_t.
   A counterexample would be a solvable quotient of derived length ≥ 3 that is a candidate certificate. Its search
   space is lifts of quotients of G₁ × G₂ by two non-trivial layers, e.g. through the degree-10 group. Either way, an
   elimination needs an explicit member w with t ~ T^{±1} in G_w. The H₁-accident criterion (§2.1) suggests looking at
   the 8 coincidences with non-abelian Q_t first.
2. **(K_adj) is now certified on R39's whole enumeration.** The word-free depth-2 separator (under 1 ms per action) can
   take V20b and V22 as soon as their pair lists exist (§3.4). It can also extend the enumeration bounds of R39
   (|t′|, level sets).
3. **The |t| bound via Claim 7′.** Prove R40's Claim 7′ (ping-pong on z ↦ z + P, 1/z ↦ 1/z + 2, z ↦ −P − z). Then
   show translation-length growth of ρ₀ψ(w) outside Σ (§2.4). Together these would make the second partners of each
   minimal base partner a finite, computable list.
