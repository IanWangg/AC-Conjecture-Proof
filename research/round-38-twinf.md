# Round 38 — track `twinf`: (TW∞), the a priori bound, and W₂

**No disproof is claimed.** E562 = E(4) is neither eliminated nor shown to be stably AC-nontrivial. This report
contains a Lean reformulation of (TW∞) and its finiteness consequences, finite computations, and one decided question:
W₂'s two families are different (computed, with a certificate that passes the coordinator's separation checker).
A first certified (K_adj) test leaves one candidate undecided (§3.1).

Notation as in [round-37-bridge.md](round-37-bridge.md): r₀ = `xxxxyXXXy` (T(2,7)), s₀ = `xyXYYYXYYYXyxyyy` (T(2,5)),
D is the order-12 frame group, and f₀, f₁ are the base families. P_i is the set of non-torus partners s with
(t_i, s) ∈ f_i (t₀ = r₀, t₁ = s₀). The normal frames are given by θ₀ = (x ↦ x, y ↦ yxxx) and
θ₁ = (x ↦ XXYXXXYXXXY, y ↦ yxxx). Theorem T (R30) is the key test: (t, W) ∈ Aut·f_i iff
key(φ_t t, φ_t W) = key_i.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **(TW∞) as a statement about torus partners.** If Stab(t_i) ≤ D and t₀, t₁ lie in different Aut-orbits, then (TW∞) holds iff every base partner s′ ∈ P_j has all its base-type torus partners among the six skeleton relators D·r₀ ∪ D·s₀. | **Lean** `TwInf.tw_iff_partners` |
| 2 | Consequences of (TW∞): Stab(s) ≤ D for every base partner s, so a base partner with a Dehn-twist symmetry or a reflection outside D refutes (TW∞) (`stab_le_of_tw`, `not_tw_of_stab`). Two transporters of one word that differ outside D refute it (`not_tw_of_two_partners`). Under (TW∞) the frame is a function of the word (`frame_unique_of_tw`). | **Lean** |
| 3 | **Finiteness per class.** Under (TW∞) the base partners in one Aut-class are D-translates of one of them, so there are at most 12. Each class therefore has finitely many skeleton-adjacent states. | **Lean** `orbit_inter_subset_of_tw`, `orbit_inter_finite_of_tw` |
| 4 | **A priori bound.** (TW∞) implies that for every c₀ there is a bound L(c₀) on the normal-frame length of the skeleton-adjacent states of classes with WL ≤ c₀. The bound is not effective. Conversely, a class with infinitely many base-type partners (modulo the stabiliser) leaves no bound and refutes (TW∞). An explicit L(c₀) is **open**. | **proved** (from #3) |
| 5 | **All-partner frame test (Theorem T).** 14,917 Aut-classes (WL ≤ 34; the R37 exact slices f₀ cap 44 with WL ≤ 34, f₀ cap 45 with WL ≤ 30, f₁ cap 51). In every word of each class's minimal Whitehead level set, every T(2,5)/T(2,7) word t with \|t\| ≤ 30 and \|det(ab t, ab w)\| = 1 was key-tested. Result: **0 classes with two left D-cosets**. 13 classes have partners of both types (all frames agree), so the cross-type part of (TW∞) is now tested. Partners found have \|t\| ≤ 17, although the search went to 30. | **computed** (finite; sanity checks §2.1) |
| 6 | No Whitehead-minimal word of the slices (26,385 + 8,080) has an infinite stabiliser or a reflection. R37's `twcheck` silently treated infinite stabilisers as trivial; this closes that gap for these slices. | **computed** |
| 7 | **Search for twist-symmetric base partners** (the configuration of #2): U ∈ ⟨x, yxy⁻¹⟩ with e_x(U) = ±1. Tested: \|U\| ≤ 24 against all T(2,·) words with \|t\| ≤ 40 and \|e_y\| = 1 (56,678 words U). **0 hits.** | **computed** (bounded search, not finiteness) |
| 8 | **W₂: A ≠ B.** r₀ is conjugate neither to τ(r₀) nor to τ(r₀)⁻¹ in G_{W₂}, and s₀ is not conjugate to t₂^{±1}. The witness is a transitive quotient G_{W₂} ↠ H ≤ S₁₆, H = 16T1842, \|H\| = 43,008, O₂(H) = 2⁷, H/O₂(H) ≅ PGL(2,7). A second, non-isomorphic quotient is 16T1843. | **computed**: certificate `certificates/round38_twinf_W2_sep.txt`, `round36_coord_sepcheck.py` "4 PERM OK, ALL OK", own brute-force check, GAP `IsConjugate` |
| 9 | **Structure of W₂.** W₂ is the junction word t₂·τ(r₀)⁻¹, so G_{W₂} = ⟨x, y \| t₂ = τ(r₀)⟩. G_{W₂} has index 2 in Λ_{W₂} = ⟨g, j \| j², [j, x³yx⁻²]⟩, with x = g⁻³j and y = g². In Λ_{W₂}, τ is conjugation by g³. Hence A = B ⟺ C_Λ(r₀) ⊄ G_{W₂}. | **proved** (exact word identities, `round38_twinf_w2struct.py`) |
| 10 | **Why τ acts trivially on SL(2)-characters.** For absolutely irreducible ρ, χ_{ρ∘τ} = χ_ρ iff ρ extends to Λ_{W₂} → GL(2,ℂ) (proved). The character variety of G_{W₂} is the abelian curve plus **exactly six irreducible characters**, and all six lie on Fix(τ*) (computed: Singular, and an independent numeric check). τ acts trivially on H₁ = ℤ, which handles the curve (proved). So every irreducible SL(2,ℂ)-representation of G_{W₂} extends to the index-2 overgroup, in which τ is inner. The separating H needs the 2-group layer: H/O₂ = PGL(2,7) does not separate, H/N₂ (order 21,504) does. | proved + **computed** |
| 11 | (K_adj), first certified test. On the 13 cross-type classes (one word W each), 200 non-base-key T(2,·) candidates u with \|u\| ≤ 18 give 400 pairs (u, t). 398 are separated from the base partners t^{±1} in G_W, by certificate (`certificates/round38_twinf_kadj_sep.txt`, sepcheck ALL OK). **One candidate is not separated**: u = `XXXyxxy` for W = `XXXXYYxYXyyyXyyyXYxxxxy` (§3.1). (K_adj) in general is **open**. | computed (certificates); open |

## 1. (TW∞): what is proved

### 1.1 Reformulation (Lean)

`lean/ACResearch/Round38/TwInf.lean` works with an abstract group G acting on a set W. In the application, G is
Out(F₂) ≅ GL₂(ℤ), acting on cyclic words up to inversion. The file defines:

* `Partners G t P w`, the base-type torus partners of w: words g·t_i with g·s = w for some s ∈ P_i. By Theorem T these
  are exactly the T(2,·) relators u with (u, w) ∈ Aut·f_i.
* `TW D P`, (TW∞) as in R37 §6.3: ∀ i j, s ∈ P_i, s′ ∈ P_j, χ·s = s′ ⇒ χ ∈ D.
* `Skel D t` = D·t₀ ∪ D·t₁.

`tw_iff_partners`: given `hstab` (Stab t_i ≤ D, which is Lemma S together with the reflections of D) and `horb` (t₀, t₁ in
different orbits), TW D P ⟺ ∀ j, s′ ∈ P_j, Partners(s′) ⊆ Skel. `orbit_line_card` (decide) shows that D moves the
abelianisation lines of r₀ and s₀ through exactly three lines each. So |D·t_i| = 3 and the skeleton has six relators.
The hypothesis `hstab` holds for E562. μ Stab(r₀) = {±I, ±ρ_E} and μ Stab(s₀) = {±I, ±ρ_W}, both inside D
(computed with `round36_peak_wh.stab`; this agrees with R37's reflections ρ_E and ρ_W).

Axioms (`results/round38_twinf_lean_axioms.txt`): `tw_iff_partners`, `frame_unique_of_tw`, `orbit_line_card` and
`orbit_inter_finite_of_tw` use [propext, Classical.choice, Quot.sound]. `stab_le_of_tw`, `not_tw_of_stab`,
`not_tw_of_two_partners` and `orbit_inter_subset_of_tw` use [propext]. There is no sorry and no native_decide.

### 1.2 What a counterexample looks like (proved, from #1–#2 and R37 §6.3)

A failure of (TW∞) is a non-torus word s′ in two base-type states (u, s′) and (u′, s′) whose transporters differ by
χ ∉ D. There are three cases:

1. A base partner s′ ∈ P_j has a base-type torus partner outside D·{r₀, s₀}. Equivalently, two of its partners have
   transporters that differ outside D. The frame test of §2 looks for this.
2. s′ has a symmetry outside D. By Lemma S a finite symmetry is ±ρ for a reflection ρ, and #6 finds none in the slices.
   Otherwise it is a Dehn twist (an infinite stabiliser). The twist then produces infinitely many partners φᵐ(u), all with base key,
   because the key condition is φ-invariant.
3. In either case the two families Fam(s′, [u]) and Fam(s′, [χu]) either coincide, giving μ(χ) ∈ Ŝ ∖ D and killing E562,
   or differ, which is a failure of W-determinacy.

For case 2, write the twist as conjugate to (x ↦ x, y ↦ yxᵏ). Its fixed conjugacy classes are those of
⟨x, yxy⁻¹⟩. This is standard: they are the elliptic classes of the HNN splitting of F₂ along ⟨x⟩, and it is not
re-proved here. Since ab(s′) is fixed, ab(s′) must be the twist direction. This is what `round38_twinf_infstabsearch.py`
searches (#7).

### 1.3 The Ḡ view and what remains (open)

Write Ḡ = ℤ/P ∗ ℤ/2 = G_{x^P y²}/centre and χ = 2e_x − P e_y. The pair (Ḡ-necklace, χ) determines the conjugacy class in
G_{x^P y²} exactly: G is a central extension of Ḡ by ⟨z⟩, and χ(z) = 2P ≠ 0. So P_i, in the normal frame, is the full
preimage of one conjugacy class (up to inversion) of the torus-knot group. Its elements are degree-one elements
(χ = 1) and weight elements (killers) of that group. Their Ḡ-necklaces have 11 syllable pairs (P = 7) and 17
syllable pairs (P = 5), so they are not conjugate to meridians (e.g. x⁴y for P = 7), whose necklace has one pair.

In this language, (TW∞) says: if s lies in the class preimages of two torus relators u and u′ = χ⁻¹(t_j), with the base
classes in both, then u′ ∈ D·u. Equivalently, the Aut(F₂)-orbit of a base partner meets P₀ ∪ P₁ in at most one D-orbit.

The Ḡ-syllable length of φ_u(s) is fixed (22 or 34). Its free length is not controlled by that, because syllables
x^{kP} and y^{2k} vanish in Ḡ. A proof would need to show that only "short" automorphisms keep a base partner inside a
base class preimage. The partner data of #5 support this: in Whitehead-minimal frames every partner has |t| ≤ 17.
**No proof of (TW∞) was found**, not even for the twist-symmetric case (#7).

Context (external, cited from memory, not re-checked): C. Tsau, *Nonalgebraic killers of knot groups*, Proc. AMS 95
(1985), studies weight elements of knot groups that are not automorphic images of meridians. The base partners of E562
are degree-one weight elements of the T(2,7) and T(2,5) groups outside the meridian class (proved above via the
necklace).

## 2. Computations for (TW∞)

### 2.1 The all-partner frame test (`round38_twinf_twrun.py`, `round38_twinf_partners.py`)

For each slice word: Whitehead-minimise (`round36_peak_wh.wmin`), enumerate the minimal level set, and take the
canonical class representative m.

Frames come from two sources:

* the slice frame D μ(θ_i)⁻¹ μ(φ)⁻¹;
* for every word w of the level set and every T(2,P) word t with |t| ≤ 30 and |det(ab t, ab w)| = 1, Theorem T's key test
  on (φ_t t, φ_t w) and the frame D μ(θ_P)⁻¹ μ(φ_t), moved back to m.

The T(2,P) words are listed by BFS of Whitehead moves from x^P y², with transporter φ_t: 206 words for P = 7 and 310 for
P = 5 at length ≤ 30. A class with frames in two left D-cosets would refute (TW∞) by `not_tw_of_two_partners`.

Sanity checks (computed):

* s₀ has the partner r₀ with frame D, and r₀ has the T(2,5) partners s₀ and `XYXYYXYXYxyyxyxyyxY`, frame D.
* W₂ has the partners r₀ (T7), t₂ and s₀ (T5), all with frame D. These agree with R37's BFS families A and B.

Results (`results/round38_twinf_twrun_30_34.txt`, 764 s):

| quantity | value |
|---|---|
| classes (WL ≤ 34) | 14,917 |
| with a T(2,7) / T(2,5) partner / both / none | 14,190 / 740 / 13 / 0 |
| classes with > 1 left D-coset (violations) | **0** |
| classes with nontrivial μ(Stab) | 0 |
| partner lengths found, T(2,5) | 7 (576 classes), 11 (151), 13 (1), 16 (13) |
| partner lengths found, T(2,7) | 9 (10,261), 13 (9), 14 (3), 15 (3,595), 17 (325) |
| distinct (type, \|t\|) per class | 1: 14,902; 2: 14; 4: 1 |

The 13 classes with partners of both types are `XXXYXXXYxyxxxYYYXyy` (WL 19, coset (0,1,−1,3)), three classes of
WL 21 and nine of WL 23. One of them, `XXXYXXYYYxyyyxyxxxyxY` (WL 21), has two T(2,5) and two T(2,7) partners
(\|t\| = 13, 16, 9, 14), all in one coset. These are the first non-vacuous instances of the cross-type part of (TW∞).
R37's slices contained none, because of the caps. Their normal-frame lengths (computed transporters) are 42–45 in the x⁷y² frame, so they lie in the f₀ slices. In the
x⁵y² frame they are 53–75 (53 for the WL-19 class, then 55, 57, 59, 61, 61, 63, 67, 67, 69, 73, 73, 75). So an f₁ slice at
L = 53 would meet only one of them, while the partner test reaches all 13.

Limits: \|t\| ≤ 30 in the minimal frame of each class, and only classes that occur in the slices. This is a computed
bound, not finiteness.

### 2.2 Stabilisers (`round38_twinf_infscan.py`)

All 26,385 distinct Whitehead-minimal words of the f₀ cap-44 (WL ≤ 34) and f₁ cap-51 slices, and all 8,080 of the
f₀ cap-45 slice (WL ≤ 30), have |μ Stab| ≤ 2 (`results/round38_twinf_infscan.txt`). There is no infinite stabiliser
(`stab` returns None) and no reflection. R37's `round37_bridge_twcheck.py` counted a None stabiliser as trivial. This
scan shows the gap had no effect on these slices.

### 2.3 Twist-symmetric candidates (`round38_twinf_infstabsearch.py`)

Every cyclic word U in x₀ = x, x₁ = yxy⁻¹ with all exponents nonzero, e_x(U) = ±1 and |U| ≤ LMAX was tested against
every T(2,5)/T(2,7) word t with |t| ≤ ELL and |e_y(t)| = 1, using Theorem T's key. A hit would be a base partner with an
infinite stabiliser, refuting (TW∞) by `not_tw_of_stab`.

| LMAX / ELL | words U | torus words (P=7 / P=5) | hits |
|---|---|---|---|
| 16 / 30 | 424 | 22 / 42 | 0 |
| 22 / 40 | 16,260 | 34 / 70 | 0 |
| 24 / 40 | 56,678 | 34 / 70 | 0 |

(`results/round38_twinf_infstab.txt`. A run at LMAX 26 was stopped after its first 20,000 words, with no hit.)

## 3. (K_adj) and the a priori bound

* **Existence (proved, conditional on (TW∞)).** There are finitely many Aut-classes with WL ≤ c₀. By #3 each has at most
  12 base partners, so at most 24 skeleton-adjacent states in the normal frames. L(c₀) is the maximum of their
  normal-frame lengths. The argument gives no way to compute it: locating the partners still needs an unbounded search.
* **Equivalent form (proved, for classes with finite stabiliser).** A bound on the normal-frame length is equivalent to a
  bound on \|t\| for the torus partners t of the Whitehead-minimal words of the class. An automorphism carrying a minimal
  word w to a given normal-frame word is unique up to the finite group Stab(w), and there are finitely many minimal
  words.
* **Evidence (computed).** In #5 every partner found has \|t\| ≤ 17. The search covered \|t\| ≤ 30, so nothing occurs in
  18–30. The lengths found are 9, 13, 14, 15, 17 for T(2,7) and 7, 11, 13, 16 for T(2,5), close to |r₀| = 9 and
  |s₀| = 16.
* **Negative direction (proved).** If the bound fails for some c₀, then (TW∞) fails, through a class with infinitely many
  partners.
* **(K_adj)** concerns T(2,·) partners with a *non*-base key in the same family. It needs conjugacy decisions in G_W.
  New this round: a census and a first certified test.
  * Census: for the 13 cross-type classes, all words of the minimal level sets have 794 T(2,·) words t′ in total
    (36–146 per class) with \|t′\| ≤ 18, \|det\| = 1 and a non-base key, against 110 base-key partners
    (`round38_twinf_kadjsample.py`, `results/round38_twinf_kadj_census.txt`).
  * Certified test on one word per class (the canonical minimal word W): 200 non-base-key candidates u, giving 400 pairs
    (u, t) with t a base partner of W. **398 pairs are separated** (u ≁ t^{±1} in G_W): 346 by SL(2,p) traces with
    p ≤ 13 (`round38_twinf_kadjsep.py`), 52 by coset actions of G_W of index ≤ 12 (`round38_twinf_kadj_gap.g`).
    `certificates/round38_twinf_kadj_sep.txt` passes `round36_coord_sepcheck.py` ("346 MAT OK, 52 PERM OK, ALL OK").
  * **Two pairs are not separated:** W = `XXXXYYxYXyyyXyyyXYxxxxy` (WL 23) with u = `XXXyxxy` (σ(t₂), σ = (x ↦ X))
    against its base partners `XXXXyxxxy` (= σ(r₀)) and `XYxYYYxYXyyyXyyy` (T(2,5)). See §3.1.
  (K_adj) in general: **open**.
* The requested slice extensions (f₀ L ≥ 46: about 3·10⁷ words; f₁ L ≥ 53: about 5·10⁸, both estimated by
  extrapolating R37's slice sizes) were replaced by the partner test
  of #5. That test reaches the same classes' partners directly and covers the cross-type pairs that the slices cannot
  reach at feasible caps.

### 3.1 The unseparated (K_adj) candidate (open)

The word is W = `XXXXYYxYXyyyXyyyXYxxxxy` (WL 23, one of the 13 cross-type classes, frame coset (1,0,0,−1)).

* **Base partners.** t₇ = `XXXXyxxxy` = σ(r₀) and t₅ = `XYxYYYxYXyyyXyyy`, where σ = (x ↦ X, y ↦ y). They lie in one
  W-frozen family: one relator substitution turns t₇ into t₅ (computed, `frozenbfs` below).
* **The candidate.** u = `XXXyxxy` = σ(t₂) has \|det(ab u, ab W)\| = 1 and a non-base key.

What was tried:

* **SL(2,p), p ≤ 23.** No representation separates *any* of W's 10 candidates from t₇ or t₅: the traces always agree.
  This W is SL(2)-blind, like W₂.
* **Coset actions of G_W of index ≤ 12.** They separate 9 of the 10 candidates, but not u. A run over index 13–16
  (`round38_twinf_kadj_hard16.g`) reached no subgroup of index ≥ 13 within 15 minutes.
* **Quotient groups.** ⟨x, y | W, t₇⟩ = ⟨x, y | W, t₅⟩ = 1 (GAP coset enumeration). ⟨x, y | W, u⟩ is perfect and has no
  transitive permutation representation of degree 2–14 (`round38_twinf_kadj_hard.g`). Whether it is trivial is
  undecided: coset enumeration of ⟨y⟩ in it exceeded 3.3·10⁷ cosets (`results/round38_twinf_kadj_hard.txt`).
* **No irreducible SL(2) representations.** SL(2)-blindness here has a different cause than for W₂. All solutions of
  W(a, b) = I found for p ≤ 23 (49 to 1,321 per prime, with a ranging over the class types tried) have tr[a,b] = 2.
  So they are reducible, their traces are λ^{ψ} + λ^{−ψ}, and every candidate has ψ = ±1 (computed for the pairs
  tested).
* **Frozen-family BFS from u** (`round38_twinf_frozenbfs.py`): relator-piece substitutions, with every intermediate cyclic
  word of length ≤ L. At L = 26 / 30 / 34 / 38 / 44 / 50 the closed sets have 20 / 53 / 60 / 149 / 1,921 / 56,437 words,
  and neither t₇ nor t₅ is reached. From t₇ the same BFS reaches t₅ in one step.

Status: **open**, with two possible outcomes.

* **u ~ t^{±1} in G_W.** Then (u, W) is a torus state with a non-base key in a family adjacent to the skeleton.
  (K_adj) fails at distance 1, failure mode 1 of R37 §6.5. This is not a disproof, but it would break the route to
  statement (a).
* **⟨x, y | W, u⟩ ≠ 1, or any separating quotient exists.** Then u is excluded, by a proof in the first case.

This is the sharpest open item that this round's computations produced.

## 4. W₂ = `xxxxyXXXYYYXYYYXYxyyyxyyyxyyy`

### 4.1 Structure (proved; exact identities in `results/round38_twinf_w2struct.txt`)

* The cyclic class of t₂·τ(r₀)⁻¹ = `xxxyXXXYYYXYYYXYxyyyxyyyxyyyx` is W₂, so G_{W₂} = ⟨x, y | t₂ = τ(r₀)⟩, where
  t₂ = `xxxyXXy` (T(2,5)) and τ = (x ↦ XYYY, y ↦ y). Moreover τ(t₂) ~ s₀, and τ² is conjugation by y³ (τ is an
  involution in Out F₂).
* **Embedding.** Λ_free = ⟨g⟩ ∗ ⟨j | j²⟩, with x = g⁻³j and y = g². The parity kernel of Λ_free is free with basis {x, y}
  (Reidemeister–Schreier gives basis {jg⁻¹, g²} = {x⁻¹y⁻², y}). Then g³xg⁻³ = x⁻¹y⁻³ = τ(x) and g³yg⁻³ = y, so τ is
  conjugation by g³.
* gW₂g⁻¹ is conjugate to W₂⁻¹ in Λ_free. Since no element of a free group is conjugate to its inverse, the conjugator lies
  in the kernel. Hence G_{W₂} is the parity-kernel of Λ_{W₂} = Λ_free/⟨⟨W₂⟩⟩, which has index 2. Its relator is a
  24-syllable cyclic word, conjugate to [j, u] with u = x³yx⁻². So **Λ_{W₂} = ⟨g, j | j², [j, x³yx⁻²]⟩**.
* **Criterion.** ψ = 3e_x − 2e_y is a homomorphism G_{W₂} → ℤ, with ψ(r₀) = ψ(τ r₀) = −1. So r₀ is never conjugate to
  τ(r₀)⁻¹, and A = B ⟺ r₀ ~ τ(r₀) in G_{W₂} ⟺ C_{Λ_{W₂}}(r₀) ⊄ G_{W₂} (because τ(r₀) = g³r₀g⁻³ with g³ ∉ G_{W₂}).

### 4.2 A ≠ B (computed, certificate)

GAP `LowIndexSubgroupsFpGroupIterator` was run on Λ_{W₂} (`round38_twinf_lamlow.g`). For each transitive coset action it
takes the image H of ⟨x, y⟩, and when [Q : H] = 2 it tests r₀ against τ(r₀) and s₀ against t₂^{±1} in H.

* Index ≤ 12: 44 actions, 12 with [Q : H] = 2, no separation.
* Index ≤ 16: 106 actions, 33 with [Q : H] = 2, **8 separations**, all at index 16 with \|Q\| = 86,016 and \|H\| = 43,008.

Certificate `certificates/round38_twinf_W2_sep.txt` uses the PERM format of `round36_coord_sepcheck.py`, with two
quotients, each line pair for (r₀, τ r₀) and (s₀, t₂):

```
x = 3,1,0,4,8,10,12,9,6,2,5,7,13,14,11,15   y = 3,2,1,0,7,9,5,11,4,10,6,8,15,14,13,12   (H = 16T1842)
```

The images of r₀ and τ(r₀) have the same cycle type, [8, 8]. The separation is a genuine conjugacy computation in H.

Three checks:

1. `python3 experiments/round36_coord_sepcheck.py certificates/round38_twinf_W2_sep.txt` gives "4 PERM OK, ALL OK".
   It verifies W₂ ↦ 1 and transitivity, and brute-forces conjugacy over all of H against V and V⁻¹.
2. `round38_twinf_w2sepcheck.py` is my own closure-based check of all 8 records. In each, W₂(x, y) = 1, the action is
   transitive, \|H\| = 43,008, \|⟨g, j⟩\| = 86,016, r₀ ≁ τ(r₀), r₀ ≁ τ(r₀)⁻¹ and s₀ ≁ t₂^{±1}
   (`results/round38_twinf_w2sepcheck.txt`).
3. GAP `IsConjugate` (`results/round38_twinf_lamlow16.txt`).

**Group named** (`round38_twinf_w2grp.g`, `results/round38_twinf_w2grp.txt`): H = TransitiveGroup(16, 1842), with
chief factors 2, PSL(3,2), 2⁶, 2 (top to bottom), O₂(H) of order 2⁷, and H/O₂(H) ≅ PSL(3,2):2 ≅ PGL(2,7). The second
certificate quotient is 16T1843, of the same order and not isomorphic. Quotients of H:

* H/N₂, with N₂ the normal subgroup of order 2 (order 21,504), still separates;
* H/O₂ = PGL(2,7) does not;
* H/H′ = C₂ does not.

**Consequence.** τ maps A to B ≠ A. W₂ is therefore a two-family coincidence of the same kind as W₁ (A₁ ≠ B₁, R37). Its
frame consistency (μ(τ) = −ρ₃ ∈ D in the family frames) is closed by two independently reached families. No symmetry of
a single family explains it. This answers R37's open item 11.

### 4.3 Why τ acts trivially on SL(2,ℂ)-characters

1. **Extension criterion (proved).** Write G = G_{W₂}. Then Λ_{W₂} = G ⊔ g³G and g⁶ = y³ ∈ G. Let ρ be absolutely
   irreducible with ρ(τ h) = Mρ(h)M⁻¹. Then M²ρ(y³)⁻¹ commutes with ρ(G), so M² = λρ(y³) by Schur. Setting
   ρ̃(g³h) = λ^{−1/2}Mρ(h) extends ρ to Λ_{W₂} → GL(2,ℂ). Conversely an extension gives ρ∘τ ≅ ρ. So "τ* fixes χ_ρ"
   means "ρ extends to the overgroup in which τ is inner". For a = ρ(x), b = ρ(y), Fix(τ*) = {X = (Y−1)Z} is exactly
   tr(S³a) = 0 for the square root S = (b − I)/√(Y − 2) of b. That is, j = g³x can be sent to an involution of PSL(2,ℂ).
2. **Reducible characters (proved).** A reducible representation has the character of a diagonal one. Diagonal
   representations factor through H₁(G_{W₂}) = ℤ (via ψ), and ψ∘τ = ψ. The curve
   (λ³+λ⁻³, λ²+λ⁻², λ+λ⁻¹) lies on X = (Y−1)Z identically.
3. **Irreducible characters (computed).** I = (tr W₂ − 2, tr W₂a − X, tr W₂b − Y, tr W₂ab − Z) has dimension 1. The
   trace polynomials (degree 23–24) come from my own sympy parametrisation, checked on random SL₂(ℤ) pairs.
   J = sat(I, κ − 2) with κ = tr[a,b] is zero-dimensional and radical of degree 6. Its eliminants are X(X² − 3),
   (Y² − Y − 1)(4Y² − 4Y − 7) and Z(49Z⁴ − 216Z² + 144). f = X − (Y−1)Z ∈ J, and tr r₀ − tr τ(r₀) ∈ J.
   J + (tr r₀ ∓ 2) = (1), so no irreducible ρ sends r₀ to trace ±2.
4. **Second check (computed).** Of the 60 combinations of roots of the eliminants, exactly 6 give W₂(a, b) = I
   numerically, and all 6 satisfy f = 0 (`round38_twinf_w2irrnum.py`). Two have X = Z = 0, Y = (1 ± √5)/2. Four have
   X = ±√3, Y = (1 ± 2√2)/2.

So every SL(2,ℂ)-character of G_{W₂} comes from the index-2 overgroup in which τ is conjugation by g³. Rank-2 methods
see only the restriction of an inner automorphism. This explains R37's failed rank-2 separations in characteristic 0,
up to GL₂-conjugacy. R37's finite-field enumeration found no point off Fix(τ*) either.
The separating quotient needs the 2-group layer of 16T1842 above PGL(2,7). Why all six irreducible points extend has no
structural explanation here beyond the computation (open).

## 5. Reproduction

```
cd experiments
# all-partner frame test (slice files from round37_bridge_open.cpp, see round-37-bridge.md §8: slice_f0_L44_w34.txt,
# slice_f1_L51.txt, slice_f0_L45_w30.txt)
nice -n 10 bash -c 'ulimit -v 3000000; python3 round38_twinf_twrun.py 30 34 slice_f0_L44_w34.txt slice_f1_L51.txt slice_f0_L45_w30.txt'
python3 round38_twinf_infscan.py 34 slice_f0_L44_w34.txt slice_f1_L51.txt ; python3 round38_twinf_infscan.py 30 slice_f0_L45_w30.txt
python3 round38_twinf_infstabsearch.py 16 30 ; python3 round38_twinf_infstabsearch.py 22 40 ; python3 round38_twinf_infstabsearch.py 24 40   # 13 min
python3 round38_twinf_kadjsample.py 18 both13.txt      # the 13 words of the BOTH lines of round38_twinf_twrun_30_34.txt
for w in $(cat both13.txt); do python3 round38_twinf_kadjsep.py $w 18 5,7,11,13 > kadjsep_$w.out; done
gap -q -o 2g round38_twinf_kadj_gap.g < /dev/null ; python3 round38_twinf_kadj_assemble.py ../certificates/round38_twinf_kadj_sep.txt
python3 round36_coord_sepcheck.py ../certificates/round38_twinf_kadj_sep.txt
gap -q -o 2g round38_twinf_kadj_hard.g < /dev/null      # the unseparated pair (section 3.1)
python3 round38_twinf_frozenbfs.py XXXXYYxYXyyyXyyyXYxxxxy XXXyxxy 50 3000000 XXXXyxxxy,XYxYYYxYXyyyXyyy   # 221 s
gap -q -o 2g round38_twinf_kadj_hard16.g < /dev/null    # index 13..16 (see results/round38_twinf_kadj_hard.txt)
# W2
python3 round38_twinf_w2struct.py
gap -q -o 2g round38_twinf_lamlow.g < /dev/null          # index <= 16, about 110 s; writes round38_twinf_lamlow_sep.txt
python3 round38_twinf_w2sepcheck.py round38_twinf_lamlow_sep.txt
python3 round36_coord_sepcheck.py ../certificates/round38_twinf_W2_sep.txt
gap -q -o 2g round38_twinf_w2grp.g < /dev/null
python3 round38_twinf_w2irr.py round38_twinf_w2irr.sing && Singular -q round38_twinf_w2irr.sing ; python3 round38_twinf_w2irrnum.py
# Lean
export PATH=$HOME/.elan/bin:$PATH; cd ../lean; nice -n 5 lake env lean ACResearch/Round38/TwInf.lean
```

(`round38_twinf_w2irr.sing` is committed as generated. The generator's sympy step takes about 3 min. The Singular step
takes under 1 s.)

## 6. Files

* `lean/ACResearch/Round38/TwInf.lean`
* `experiments/round38_twinf_{partners,twrun,infscan,infstabsearch,kadjsample,kadjsep,kadj_assemble,frozenbfs,lam,w2struct,w2sepcheck,w2irr,w2irrnum}.py`,
  `round38_twinf_w2irr.sing`, `round38_twinf_lamlow.g`, `round38_twinf_w2grp.g`, `round38_twinf_kadj_gap.g`, `round38_twinf_kadj_hard.g`,
  `round38_twinf_kadj_hard16.g`
* `results/round38_twinf_{twrun_30_34,infscan,infstab,kadj_census,kadj_hard,lamlow16,w2sepcheck,w2grp,w2struct,w2irr,lean_axioms}.txt`
* `certificates/round38_twinf_W2_sep.txt`, `certificates/round38_twinf_kadj_sep.txt`

## 7. Leads for Round 39

1. **Decide the (K_adj) candidate of §3.1.** Is ⟨x, y | XXXXYYxYXyyyXyyyXYxxxxy, XXXyxxy⟩ trivial, and is `XXXyxxy`
   conjugate to the base partner `XXXXyxxxy`^{±1} in G_W? Tools: larger coset actions, other targets (PSL(3,q), A_n),
   and the frozen BFS above cap 50. A "yes" would be the first (K_adj) failure, a new key at distance 1. Then extend the
   certified test (398/400 pairs here) to the whole level sets (794 candidates) and to all 14,917 classes.
2. **(TW∞) through the twist case and a \|t\| bound in minimal frames.** First prove that no base partner (a degree-one
   killer of the T(2,P) group in the base class) has a Dehn-twist symmetry. Then bound \|t\| for partners in
   Whitehead-minimal frames (observed ≤ 17, searched to 30). Such a bound makes L(c₀) effective and turns (TW∞) for
   WL ≤ c₀ into a finite check.
3. **Index-2 overgroups for SL(2)-blind words.** W₂ was decided at index 16 of Λ_{W₂}, after every SL(2)/PSL(2)/GL(2)
   search had failed. The reason is that τ is inner in the overgroup and every irreducible character extends. Apply the
   same tool to other two-family words and to SL(2)-blind (K_adj) pairs.
