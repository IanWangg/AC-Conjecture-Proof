# Round 39, track `kadj`: (K_adj) and (TW∞)

No disproof is claimed. This round decides the open (K_adj) pair of Round 38, extends the certified (K_adj) test to whole
level sets and to all 14,917 frame-test classes, and excludes the twist case of (TW∞) (modulo cited standard facts) by a
reduction to one family of subgroups of the torus-knot groups and a finite-quotient covering of its parameter.

Notation as in round-38-twinf: W is a frozen (non-torus) cyclic word, G_W = ⟨x, y | W⟩, capital letters are inverses.
t₇ = `XXXXyxxxy`, t₅ = `XYxYYYxYXyyyXyyy`, u = `XXXyxxy`, W = `XXXXYYxYXyyyXyyyXYxxxxy` (WL 23).
Scratch directory for the runs below: /tmp/claude-0/s/481689775154/scratchpad/kadj39.

## 0. Results

| # | Result | Label |
|---|--------|-------|
| 1 | **The open (K_adj) pair is decided: u is not conjugate to t₇^{±1} or to t₅^{±1} in G_W.** The map G_W → 2⁴·A₈ (a non-split extension, order 322,560) given by a transitive action of degree 30 sends u to an element with 2 fixed points and t₇, t₅ to fixed-point-free elements. | **Lean** (`ACResearch.Round39.KadjOpen.not_conj_u_t7`, `not_conj_u_t5`; axioms propext, Classical.choice, Quot.sound); certificate `certificates/round39_kadj_open_sep.txt` passes `round36_coord_sepcheck.py` (4 PERM OK, ALL OK) and the independent checker `round39_kadj_permcheck.py`; GAP `IsConjugate` agrees |
| 2 | G_W ≅ F₁₄ ⋊ ℤ (free-by-cyclic). In any group G_w with H₁ = ℤ, all elements of degree ±1 are conjugate up to inversion modulo G_w″. So no metabelian quotient (cyclic, reducible SL(2), 2³:7, 11:10) can separate any (K_adj) pair. This explains the SL(2)-blindness of Round 38. | proved (§1.2); Magnus rewriting computed |
| 3 | The separating group arises as an elementary abelian 2-layer above the unique A₈ quotient: H = preimage of a subgroup of index 15 (2³:PSL(3,2)) of A₈, H → H^{ab}/2H^{ab}. | computed (`round39_kadj_a8layer.g`, `round39_kadj_e30.g`) |
| 4 | Undirected frozen search from u (`round38_coverage_open.cpp` B-moves, via `round39_kadj_symbfs.cpp`): complete components at caps 26–46 (20 → 1,064,370 words). t₇ and t₅ are never reached. From t₇, cap 30 reaches t₅. | computed (consistent with #1, not needed for it) |
| 5 | (K_adj) on the 13 cross-type classes, whole minimal level sets: 112 level words, 1,760 (w, t′) candidates (they cover the 794 census entries of R38), 3,520 pairs. **All 3,520 separated** (3,152 by SL(2,p), 368 by permutation actions). | computed; certificate `certificates/round39_kadj_level13_sep.txt` passes sepcheck (3152 MAT OK, 368 PERM OK, ALL OK) |
| 6 | (K_adj) on all 14,917 classes of the frame test: 1,123,912 level pairs = 140,692 pairs at the class representatives; **139,878 separated** by line-checkable certificates, **814 open** (in 262 classes; listed with what was tried; frozen search to cap 40 finds no conjugacy). | computed; certificate `certificates/round39_kadj_all_sep.txt.gz` passes sepcheck (ALL OK) and the independent PERM checker; open list `results/round39_kadj_bulk.txt` |
| 7 | **Twist case of (TW∞) excluded: no base partner of E562 has a Dehn-twist symmetry.** Proposition T reduces it to: the base class C_P meets none of the subgroups K(n, ε) = ⟨p₀rⁿ, r^ε p₀ rⁿ r^{−ε}⟩ (n ∈ ℤ, ε = ±1) of the T(2,P) group. Five finite quotients (GL(2,13) twice and PSL(2,8) for P = 7; GL(2,5) and PSL(2,11) for P = 5) block every n by a covering of residue classes. | proved modulo cited standard facts (F1, F2); finite part computed (GAP + independent Python check, `certificates/round39_kadj_twist_cover.txt`: ALL COVERED); elementary core **Lean** (`ACResearch.Round39.KadjTwist.twist_fixes_A`, `nontrivial_of_mem_A`, `chi7`, `chi5`) |
| 8 | A \|t\| bound for torus partners of Whitehead-minimal words would exclude twist symmetries (Lemma A), and Theorem TW now excludes them unconditionally. The bound itself is not proved. | proved (Lemma A); bound **open** |

## 1. The open pair (decisive question 1)

### 1.1 Structure of G_W (proved, computed rewriting)

ab(W) = (−2, 3), ab(u) = ab(t₇) = (−1, 2), ab(t₅) = (−1, 1). The degree map is ψ = 3e_x + 2e_y (kernel contains ab W), so
ψ(u) = ψ(t₇) = 1 and ψ(t₅) = −1. With a = xy⁻¹ (ψ = 1) and b = ya⁻² (ψ = 0), i.e. x = aba², y = ba², the relator
rewritten in b_i = a^i b a^{−i} involves the indices −14, …, 0, and the extreme indices −14 and 0 occur exactly once
(`python3 experiments/round39_kadj_magnus.py`). By the Magnus–Moldavanskii criterion the kernel of ψ is free of rank 14:
**G_W ≅ F₁₄ ⋊ ℤ**, and the Alexander polynomial of W is monic of degree 14 with Δ(1) = ±1.

### 1.2 Metabelian blindness (proved)

**Lemma M.** Let G be a group with H₁(G) = ℤ (degree map ψ) and M = G′/G″. If ψ(g), ψ(h) ∈ {±1}, then g is conjugate
to h or to h⁻¹ in G/G″.

*Proof.* Let ψ(g) = ψ(h) = 1 (replace h by h⁻¹ otherwise) and write h = m g with m ∈ G′ = ker ψ. Let t act on M by
conjugation with g. In G/G″, conjugating g by n ∈ G′ gives n g n⁻¹ = n · (g n⁻¹ g⁻¹) · g = ((1 − t)·n) g in additive
notation. For the extension 1 → G′ → G → ℤ → 1 the Wang sequence M --(t−1)--> M → H₁(G) → ℤ → 0 is exact. Since
H₁(G) → ℤ is an isomorphism, (t − 1) is surjective on M. So m = (1 − t)·n for some n ∈ G′, and h = n g n⁻¹ in G/G″. ∎

For every word w with |det(ab w, ab t)| = 1 and ψ(t) = ±1, the group G_w has H₁ = ℤ. So every (K_adj) pair (u, t), which
always has ψ(u), ψ(t) ∈ {±1}, is inseparable in every metabelian quotient (up to inversion). This includes all
reducible SL(2,q) representations, which is the SL(2)-blindness seen in R38 §3.1 (all solutions had tr[a, b] = 2).
A separating quotient must be non-metabelian; here it is a 2-group layer over A₈.

### 1.3 The separating quotient (computed; Lean)

* Low-index subgroups of G_W of index ≤ 12 (GAP, 236 s): 15 subgroups; images C₂–C₁₂, 2³:7, 11:10 and **A₈** (index 8).
  u ~ t₇ in all of them (`results/round39_kadj_open.txt`). There is exactly one epimorphism G_W → A₈ up to Aut(A₈).
* For each subgroup S ≤ A₈ of index ≤ 60 and its preimage H ≤ G_W, the abelian invariants of H were computed, and the
  action of G_W on the cosets of the kernel of H → H^{ab}/p (p ≤ 23 dividing the torsion) was built
  (`experiments/round39_kadj_a8layer.g`). Eight such actions separate u from t₇^{±1}; the smallest is index 15
  (S = 2³:PSL(3,2)), p = 2, degree 60, |image| = 645,120, where u and t₇ even have different cycle types.
* Structure (`experiments/round39_kadj_e30.g`): the degree-60 image E = E′ × Z(E) with |Z(E)| = 2 and
  E′ = 2⁴·A₈ (|E′| = 322,560; O₂(E′) elementary abelian of order 16; no complement, so the extension is non-split).
  E has a block system with 30 blocks whose action has image E′ ≅ 2⁴·A₈. **In this degree-30 action u has cycle type
  1²·4·6²·12 and t₇, t₅ have cycle type 2³·3²·6³** (no fixed points). Conjugate elements have equal numbers of fixed
  points, so u ≁ t₇^{±1} and u ≁ t₅^{±1}.
* Certificate: `certificates/round39_kadj_open_sep.txt` (PERM lines for (u, t₇) and (u, t₅) in degree 30 and 60).
  Checks: `python3 experiments/round36_coord_sepcheck.py certificates/round39_kadj_open_sep.txt` → 4 PERM OK, ALL OK;
  `python3 experiments/round39_kadj_permcheck.py --order certificates/round39_kadj_open_sep.txt` (own code: relator
  trivial, transitive, cycle types differ; group orders 322,560 and 645,120 by sympy Schreier–Sims) → 4 OK.
* Lean: `lean/ACResearch/Round39/KadjOpen.lean` (generated by `experiments/round39_kadj_leangen.py` from the certificate).
  It defines the degree-30 permutations as products of `List.formPerm` cycles, proves by `decide` that W acts trivially
  and that u has 2 fixed points and t₇, t₅ have none, and proves `not_isConj_of_nfix` (fixed-point counts are
  conjugation- and inversion-invariant). Main theorems:
  `not_conj_u_t7 : ¬ IsConj (mk u) (mk t7) ∧ ¬ IsConj (mk u) (mk t7)⁻¹` in `PresentedGroup {W}`, and `not_conj_u_t5`
  likewise. `#print axioms`: [propext, Classical.choice, Quot.sound] (`results/round39_kadj_lean_axioms.txt`).
  No sorry, no native_decide. Compile: `nice -n 5 lake env lean ACResearch/Round39/KadjOpen.lean` (25 s).

### 1.4 Undirected frozen search from u (computed)

`experiments/round39_kadj_symbfs.cpp` links `round38_coverage_open.cpp` (forward moves, B-moves and (D′) moves of
round-38-coverage Lemma 1) and runs `frozen_family_sym` from u for W. Complete components (all words of length ≤ cap):

| cap | 26 | 28 | 30 | 32 | 34 | 36 | 38 | 40 | 42 | 44 | 46 |
|-----|----|----|----|----|----|----|----|----|----|----|----|
| words | 20 | 53 | 159 | 489 | 1,453 | 4,365 | 13,100 | 39,342 | 118,109 | 354,562 | 1,064,370 |

t₇ and t₅ are in none of them (`results/round39_kadj_symbfs.txt`). Sanity check: from t₇ at cap 30 the component
contains t₅ (69 words). After §1.3 this is consistent and expected: the two families are distinct, so no cap can join
them.

### 1.5 Meaning

The (K_adj) candidate of R38 §3.1 is not a failure: (u, W) lies in a family different from Fam(W, [t₇]). The R38
certified test of 400 pairs is now complete (400/400). Nothing is implied for Ŝ: since u is not in the base family,
the frame of u gives no element of Ŝ. Whether ⟨x, y | W, u⟩ is trivial is not needed and is still undecided (§1.6).

### 1.6 The two-relator group ⟨x, y | W, u⟩

Not decided, and no longer needed for (K_adj). R38 showed that it is perfect (|det(ab W, ab u)| = 1), has no transitive
permutation representation of degree 2–14, and that coset enumeration of ⟨y⟩ exceeds 3.3·10⁷ cosets. The 2⁴·A₈ image of
§1.3 does not help here: u maps to an element of order 12, not to 1. If ⟨x, y | W, u⟩ is trivial, (W, u) is another
balanced presentation of the trivial group with frozen word W, outside the base family; whether it is AC-equivalent to
E562 is a separate question that this round does not address.

## 2. The extended certified (K_adj) test (decisive question 2)

(K_adj) for a level word w asks: no T(2,·) word t′ with a non-base key, |det(ab t′, ab w)| = 1 and |t′| ≤ 18 is
conjugate to a base partner t^{±1} of w in G_w. Candidates and base partners are generated exactly as in R38
(`round38_twinf_partners.py`: Theorem T keys, torus lists to length 18, the minimal level set of each class).

### 2.1 The 13 cross-type classes, whole level sets (computed, certified)

`experiments/round39_kadj_pairs.py 18 <13 words>`: 112 level words, 1,760 candidates (w, t′), 3,520 pairs (w, t′, t).
The R38 census count of 794 merges equal (P, t′, key) across level words; every one of them occurs here.
All 3,520 pairs are separated: 3,152 by SL(2,p) traces (p ≤ 23, `round39_kadj_sl2sep.c`) and 368 by transitive
permutation actions (brute force over S_n, n ≤ 8, `round39_kadj_permsep.c`; GAP low index and A₈ layers,
`round39_kadj_hardgap.g`, for the u-pairs of W). The pairs are separated at the class representative and moved to each
level word by the explicit automorphism φ_w⁻¹ (`round39_kadj_transport.py`, `round39_kadj_assemble.py level`), so every
line of `certificates/round39_kadj_level13_sep.txt` is checked directly against (w, t′, t): sepcheck "3152 MAT OK,
368 PERM OK, ALL OK".

### 2.2 All 14,917 classes of the frame test (computed, certified; 814 class pairs open)

`experiments/round39_kadj_transport.py 18 classes14917.txt` (input: `results/round39_kadj_classes14917.txt.gz`) walks the minimal level set of each of
the 14,917 classes with explicit automorphisms φ_w (φ_w(m) ~ w) and transports every pair (w, t′, t) to the class
representative m: (φ_w⁻¹ t′, φ_w⁻¹ t) as cyclic words. Totals: 119,092 level words, 1,122,152 candidates (w, t′),
**1,123,912 level pairs**, which collapse to **140,692 distinct pairs at the class representatives**
(`results/round39_kadj_transport_all.txt.gz`, one level-word representative and its automorphism per class pair).
Separation stages, each applied to what the previous ones left:

| stage | method | separated | left |
|-------|--------|-----------|------|
| 1 | SL(2,p) traces, p = 5, …, 23, a over all class types, b over SL(2,p) (`round39_kadj_sl2sep.c`, 22.7 min) | 127,296 | 13,396 |
| 2 | all transitive actions of degree ≤ 8 with differing cycle types (brute force, `round39_kadj_permsep.c`) | 10,297 | 3,099 |
| 3 | transitive actions of degree ≤ 10 by backtracking with relator propagation (`round39_kadj_permbt.c`; node limit 5·10⁶ per class for the first 519 classes, 10⁶ for the other 680) | 1,561 | 1,538 |
| 3′ | the two u-pairs of W: the degree-30 2⁴·A₈ action of §1.3 | 2 | 1,536 |
| 4 | GAP: transitive actions of index ≤ 8, then elementary abelian p-layers (p ≤ 23, degree ≤ 20,000) and their hyperplane quotients above the preimages of the subgroups of index ≤ 60 of the non-solvable images of order ≤ 40,320; time-limited per class (`round39_kadj_hardgap2.g`, `round39_kadj_hardgap3.g`; details below) | 722 | 814 |

Stage 4 details (computed; scratch logs `gap_part1.log`, `gchunks/*.log`). (a) The first 27 classes: `hardgap2.g` with at
most 6 s (low-index stage) and 15 s (layer stage) per class. GAP 4.12 then stopped with an internal error in
`EpimorphismPGroup` ("basic object of type '<null>' is unkind") on class 28, `XXXXYYxxYXXXyxyyxyxyXYxxxxyy`; that class
was run again alone at the end, where `hardgap3.g` separated all 5 of its pairs. (b) The next 75 classes: `hardgap2.g`
with 4 s and 8 s; two similar crashes skipped 15 of them, which were rerun at the end with `hardgap3.g`, one class per GAP
process. (c) `hardgap3.g` (4 s and 8 s) on the remaining 572 classes, then once more on the equal-cycle-type and open
pairs of (a) and (b). `hardgap3.g` adds
*hyperplane layers*: the action of G_m on the cosets of K_λ = preimage of an index-p subgroup of the elementary abelian
quotient H/H′H^p (degree k·p for [G_m : H] = k). Such an action is a quotient of the full layer action and is small, so it
often shows a separation by cycle types where the full layer shows it only by `IsConjugate`; on the 40 equal-cycle-type
separations of (a) and (b) it produced cycle-type separations for 36.

Counting rule. A GAP separation is counted only if it is line-checkable: a PERM line in which the images of t′ and t have
different cycle types, or (`round39_kadj_gaponly2perm.py`) an equal-cycle-type line with |image| ≤ 8,000, where
`round36_coord_sepcheck.py` decides conjugacy by enumerating the image. Equal-cycle-type separations in larger images rest on
GAP's `IsConjugate` alone; they are listed with the tag GAPONLY in `results/round39_kadj_bulk.txt` and are **not**
counted. Stage 4 certified 722 pairs (degrees 6 to 14,580, median 120); 41 of the open pairs carry a GAPONLY separation.

Final count (computed). Of the 140,692 class pairs, **139,878 are separated by line-checkable certificates**
(`certificates/round39_kadj_all_sep.txt.gz`, class form: 127,296 MAT and 12,582 PERM lines plus the 814 `# OPEN` lines;
`round36_coord_sepcheck.py`: "127296 MAT OK, 12582 PERM OK, ALL OK"; independent PERM checker `round39_kadj_permcheck.py`: 12,582 OK, 0 FAIL (with `--brute 20000`, which enumerates the image for the 6 equal-cycle-type lines of degree ≤ 8)). The level form
(every line rewritten at a level word by φ_w⁻¹ and checked against (w, t′, t) directly, `round39_kadj_assemble.py level`)
also passes sepcheck: "127296 MAT OK, 12582 PERM OK, ALL OK; permcheck 12,582 OK". **814 class pairs are open**, in 262 of the 14,917 classes; 14,655 classes are
completely decided, and at most 23,080 of the 1,123,912 level pairs lie in a class with an open pair. Tags in
`results/round39_kadj_bulk.txt`: 773 pairs open after the GAP stage (tag gap-done) and 41 with a GAPONLY separation; no pair was left without the GAP stage.

Frozen search on the leftovers (computed). Each of the 1,538 pairs left after stage 3 was also run through the undirected
frozen-family search from t′ (`round39_kadj_symbfs.cpp`, caps 32, 36 and 40, budget 2·10⁷ words): every component is complete
inside the cap and none contains t (`results/round39_kadj_symb_open.txt`). This is evidence, not a separation: a family need
not be connected inside a length cap.

Meaning. No open pair is known to be conjugate. A conjugate pair would be a (K_adj) failure: a non-base-key T(2,P) word
in the base family of a level word. The open pairs are invisible to every metabelian quotient (Lemma M), and SL(2,p) for
p ≤ 23 and the small non-solvable images tried did not separate them either. The 2⁴·A₈ example of §1.3 suggests that
p-layers above larger simple images, or above images of index > 8, are the next tool (lead 3).

## 3. The twist case of (TW∞) and the |t| bound (decisive question 3)

Normal frame: G_P = ⟨x, y | x^P y²⟩ for P ∈ {7, 5}, χ = 2e_x − P e_y (so H₁(G_P) ≅ ℤ via χ), and C_P is the base class:
the conjugacy class, up to inversion, of c₀ = θ₇(s₀) (P = 7) or c₁ = θ₅(r₀) (P = 5) as in `round38_twinf_partners.py`.
P_j is the set of non-torus words mapping into C_P (R38 §1.3, Lemma D). A *twist* is an automorphism of F₂ conjugate
to D_k = (x ↦ x, y ↦ y x^k) for some k ≠ 0, and s has a twist symmetry τ if τ(s) ~ s^{±1}.

Two standard facts are used and cited, not re-proved:
(F1) the conjugacy classes fixed by D_k (k ≠ 0) are exactly the classes that meet A = ⟨x, y x y⁻¹⟩ (elliptic classes
of the cyclic splitting of F₂ along ⟨x⟩; already used in R38 §1.2; checked here by brute force for k = 1, −1, 2 on all
88,592 cyclically reduced words of length ≤ 10);
(F2) two primitive elements of F₂ with the same image in ℤ² are conjugate (Osborne–Zieschang), and the bases that contain a
primitive p are (p, p^a q^{±1} p^b) for one fixed partner q (Cohen–Metzler–Zimmermann).

### 3.1 Reduction to one family of subgroups (proved, modulo F1, F2)

Let k = (P − 1)/2, r = x^k y x^k y x and p₀ = x^k y x. Then (p₀, r) is a basis of F₂ (from (x, v), v = x^k y, by
x ↦ v x and then v ↦ v·vx), ab(r) = (P, 2), χ(r) = 0 and χ(p₀) = 1. For n ∈ ℤ and ε = ±1 put

  K(n, ε) = ⟨ p₀ rⁿ , r^ε p₀ rⁿ r^{−ε} ⟩ ≤ F₂.

**Proposition T.** If some s ∈ P_j (type P) has a twist symmetry, then s is conjugate into K(n, ε) for some n ∈ ℤ and
ε = ±1. Conversely, every non-torus word in K(n, ε) that maps into C_P is a base partner fixed by the twist
(p ↦ p, q ↦ q p) of the basis (p, q) = (p₀rⁿ, r^ε), whose image in GL₂(ℤ) has infinite order; it would refute (TW∞)
(R38 `not_tw_of_stab`).

*Proof.* Let τ be a twist (or any infinite-order element of Out(F₂), see the remark after Theorem TW) with
τ(s) ~ s^{±1}. Then τ² fixes the class of s and τ² = β D_k β⁻¹ up to an inner automorphism, for some β and k ≠ 0. By (F1)
β⁻¹(s) is conjugate into A, i.e. s is conjugate into β(A) = ⟨p, q p q⁻¹⟩ with p = β(x), q = β(y). Elements of A have e_y = 0, so χ(s) = e_x(β⁻¹s)·χ(p).
Base partners have χ = ±1, so χ(p) = ±1; since ⟨p⁻¹, q p⁻¹ q⁻¹⟩ = ⟨p, q p q⁻¹⟩ we may take χ(p) = 1. The integer
solutions of 2a − Pb = 1 are (a, b) = ab(p₀) + n(P, 2) (Lean `chi7`, `chi5`), i.e. ab(p) = ab(p₀ rⁿ). By (F2) p is conjugate
to p₀rⁿ (which is primitive: (p₀rⁿ, r) is a basis), and every basis (p₀rⁿ, q′) has q′ = p^a r^{±1} p^b, which gives
⟨p, q′ p q′⁻¹⟩ = p^a K(n, ±1) p^{−a}. The converse: every element of K(n, ε) is fixed by the twist of the basis
(p, r^ε), the Lean lemma `twist_fixes_A` in that basis. ∎

**Corollary (finite criterion, proved).** Let π: G_P → Q be an epimorphism onto a finite group and m = ord(π r). Then
π K(n, ε) depends only on n mod m. Call (n mod m, ε) *blocked* if the Q-class of π(c) does not meet π K(n, ε). If for
each ε every n ∈ ℤ is blocked by at least one of finitely many quotients, then no base partner of type P has a Dehn-twist
symmetry. (Blocking is preserved under pull-back: if π(c)^Q ∩ π K = ∅ then c^G ∩ K = ∅.)

Lemma M of §1.2 applies here too: in every metabelian quotient all χ = ±1 elements are conjugate up to inversion, and
p₀rⁿ ∈ K(n, ε) has χ = 1. So no metabelian quotient blocks anything; blocking needs a non-metabelian Q in which π K(n, ε)
is a proper subgroup.

### 3.2 Finite-quotient computation: the twist case is excluded (computed, two independent checks)

`experiments/round39_kadj_twobs.g` runs GQuotients from G_P onto PSL(2,q) (q ≤ 29), the GAP groups
Image(IsomorphismPermGroup(SL(2,q))) (q ≤ 13; by the Round 36 correction these are GL(2,q) acting on F_q², orders
480, 5,760, 26,208 for q = 5, 9, 13), A₅–A₈, S₅–S₇ and PSL(3,2), PSL(3,3). For each epimorphism it lists the residues
(n mod m, ε) where the class of π(c) meets π K(n, ε) (GAP `IsConjugate` on the class representatives of π K(n, ε)).
`experiments/round39_kadj_twist.py` combines them by the Chinese remainder theorem and **recomputes every blocked residue
it uses with its own code** (relator check, full Q-class of π(c) by conjugation orbit, π K(n, ε) by closure,
disjointness). Output (`results/round39_kadj_twobs.txt`, 138 epimorphisms for P = 7 and 67 for P = 5):

* Blocking is rare and n-dependent: most quotients block zero to four residues mod m. In all 205 epimorphisms the blocked
  sets are symmetric under n ↦ −1 − n, and the two signs ε = ±1 behave identically (observed, not explained).
* **P = 7: every n ∈ ℤ is blocked.** Already three quotients suffice: G₇ → GL(2,13) (two epimorphisms, m = 12, blocking
  n ≡ 0, 5, 6, 11 and n ≡ 2, 3, 8, 9 mod 12) and G₇ → PSL(2,8) (m = 3, blocking n ≡ 1 mod 3).
* **P = 5: every n ∈ ℤ is blocked.** Two quotients suffice: G₅ → GL(2,5) (m = 3, blocking n ≡ 0, 2 mod 3) and
  G₅ → PSL(2,11) (m = 3, blocking n ≡ 1 mod 3).
* Certificate `certificates/round39_kadj_twist_cover.txt` (10 TWIST lines: the permutation images of x and y, |Q|, m, the
  blocked residues). `python3 experiments/round39_kadj_twist.py --check certificates/round39_kadj_twist_cover.txt`
  re-verifies each line from the permutations alone and checks the cover: "P=7 e=±1: modulus 84, unblocked residues none;
  P=5 e=±1: modulus 120, unblocked residues none; ALL COVERED".

**Theorem TW (twist case of (TW∞)).** No base partner of E562 (no element of P₀ or P₁) has a Dehn-twist symmetry; hence
every base partner has a finite stabiliser in Out(F₂), and configuration 2 of R38 §1.2 reduces to finite symmetries
(±ρ for a reflection ρ, Lemma S).
*Status:* proved from Proposition T and the corollary, modulo the cited facts (F1), (F2) and Nielsen's isomorphism
Out(F₂) ≅ GL₂(ℤ). (If τ ∈ Out(F₂) has infinite order and τ(s) ~ s^{±1}, then μ(τ) has the eigenvector ab(s) ≠ 0 with
eigenvalue ±1, because χ(s) = ±1. So μ(τ) is not hyperbolic, μ(τ²) is a non-trivial unipotent matrix, and τ² is
conjugate in Out(F₂) to some D_k. Inner automorphisms do not move conjugacy classes.) The finite part is computed with
two independent implementations (GAP, Python). It refutes nothing and proves (TW∞) only in this configuration. The same method applies to
the base classes of the other candidates (U₁₈ᵃ, V20a–c, V22, F₃), with their own words c, P and quotients (not done).

### 3.3 Lemma A: a |t| bound excludes twist symmetries (proved, modulo F1)

**Lemma A.** Suppose there is a function c such that every base-type torus partner t of every Whitehead-minimal base
partner s satisfies |t| ≤ c(|s|). Then no base partner has a twist symmetry.

*Proof.* Let s′ ∈ P_j have a twist symmetry τ. Choose ψ ∈ Aut F₂ with s = ψ(s′) Whitehead-minimal; τ′ = ψτψ⁻¹ is a twist
symmetry of s, and t = ψ(t_j) is a base-type torus partner of s. For every n, τ′ⁿ(t, s) = (τ′ⁿt, τ′ⁿs) with
τ′ⁿ(s) ~ s^{±1}, so every τ′ⁿ(t) is a base-type torus partner of s. By the bound only finitely many cyclic words occur, so
τ′^a(t) ~ τ′^b(t)^{±1} with a ≠ b, and the twist τ″ = τ′^{2(a−b)} fixes the classes of t and of s. By (F1), after an
automorphism both t and s are conjugate into A ⊆ ⟨⟨x⟩⟩. Then ⟨x, y | t, s⟩ maps onto ⟨y⟩ ≅ ℤ (Lean
`nontrivial_of_mem_A`, `y_ne_one_of_mem_normalClosure`), but it is isomorphic to ⟨x, y | t_j, s′⟩, which presents the
trivial group (an AC-image of E562). Contradiction. ∎

Lemma A was the route proposed in R38 lead 2 (a bound first, then no twists). Theorem TW reaches the conclusion
directly, without a bound.

### 3.4 The |t| bound (open)

No bound was proved. The logic after this round: (i) R38 §3: a bound for WL ≤ c₀ exists if (TW∞) holds (not
effectively), and if the bound fails then (TW∞) fails. (ii) Theorem TW: every base partner has a finite stabiliser, so
infinitely many torus partners on one word cannot come from a symmetry of the word; they would need infinitely many
automorphisms φ with φ(s) ∈ C_P that are pairwise inequivalent modulo Stab(s), and these would give infinitely many
frames on one word, a (TW∞) failure of case 1. (iii) The Ḡ view: for a base partner s and a torus partner
t = φ⁻¹(x^P y²), φ(s) has fixed Ḡ-syllable length (22 for P = 7, 34 for P = 5), but its free length is not controlled,
because syllables x^{jP} and y^{2j} vanish in Ḡ (R38 §1.3). No argument bounding |φ| from this was found. The observed
maximum |t| ≤ 17 (R38, searched to 30) is unchanged.

## 4. Reproduction

All heavy runs: `nice -n 10 bash -c 'ulimit -v 3000000; ...'`. C programs: `gcc -O2 -o NAME experiments/round39_kadj_NAME.c`
(`symbfs`: `g++ -O2 -std=c++17`, compiled from `experiments/`).

* §1.1: `python3 experiments/round39_kadj_magnus.py`.
* §1.3: `gap -q -o 2g experiments/round39_kadj_a8layer.g < /dev/null` (writes the separating PERM lines),
  `gap -q -o 2g experiments/round39_kadj_e30.g < /dev/null` (structure of the image, degree-30 action);
  checks: `python3 experiments/round36_coord_sepcheck.py certificates/round39_kadj_open_sep.txt`,
  `python3 experiments/round39_kadj_permcheck.py --order certificates/round39_kadj_open_sep.txt`;
  Lean: `python3 experiments/round39_kadj_leangen.py > lean/ACResearch/Round39/KadjOpen.lean` and
  `cd lean && nice -n 5 lake env lean ACResearch/Round39/KadjOpen.lean`.
* §1.4: `./symbfs39 XXXXYYxYXyyyXyyyXYxxxxy XXXyxxy CAP 50000000 XXXXyxxxy,XYxYYYxYXyyyXyyy` for CAP = 26, …, 46.
* §2.1: `python3 experiments/round39_kadj_transport.py 18 classes13.txt --all > tp13_all.txt`,
  `./sl2sep 5,7,11,13,17,19,23 < tp13.txt`, `./permsep 8 < unsep.txt`, GAP `round39_kadj_hardgap.g`,
  `python3 experiments/round39_kadj_assemble.py level tp13_all.txt sl2.txt perm.txt gap.txt`.
* §2.2: `zcat results/round39_kadj_classes14917.txt.gz | grep -v '^#' > classes14917.txt` (the 14,917 class words of
  R38's frame test), `python3 experiments/round39_kadj_transport.py 18 classes14917.txt > tp_all.txt`, then the stages
  of §2.2: `./sl2sep 5,7,11,13,17,19,23 < tp_all.txt > sl2_all.txt`; `./permsep 8 < unsep_all.txt > perm_all.txt`
  (UNSEP lines of the previous stage); `./permbt 10 5000000` and `./permbt 10 1000000` on the UNSEP2 lines; GAP:
  `python3 experiments/round39_kadj_mkcases.py unsep3.txt 8 gap_out.txt 4000 > cases.g` (TLAYER, QMAX as in §2.2) and
  `gap -q -o 3g cases.g experiments/round39_kadj_hardgap3.g < /dev/null` (`hardgap2.g` for the first parts),
  `python3 experiments/round39_kadj_gaponly2perm.py gap_out.txt 8000 > gaponly_small.txt`; then
  `python3 experiments/round39_kadj_assemble.py class tp_all.txt sl2_all.txt perm_all.txt <permbt outputs> <GAP outputs> > cert_class.txt`
  (`level` instead of `class` gives the same certificate rewritten at the level words) and
  `python3 experiments/round39_kadj_mkbulk.py DIR > results/round39_kadj_bulk.txt`.
  Check: `zcat certificates/round39_kadj_all_sep.txt.gz | grep -v '^#' > c.txt`,
  `python3 experiments/round36_coord_sepcheck.py c.txt`, `python3 experiments/round39_kadj_permcheck.py <(grep ^PERM c.txt)`.
  Frozen search on the leftovers: `./symbfs39 m t′ CAP 20000000 t` for every leftover pair, CAP = 32, 36, 40.
* §3.2: `gap -q -o 2g experiments/round39_kadj_twobs.g < /dev/null > twobs.txt`,
  `python3 experiments/round39_kadj_twist.py twobs.txt` (cover + independent re-verification),
  `python3 experiments/round39_kadj_twist.py --emit twobs.txt > cover.txt`,
  `python3 experiments/round39_kadj_twist.py --check certificates/round39_kadj_twist_cover.txt`;
  Lean: `cd lean && nice -n 5 lake env lean ACResearch/Round39/KadjTwist.lean`.

## 5. Files

* research/round-39-kadj.md (this report).
* experiments: `round39_kadj_magnus.py` (Magnus rewriting), `round39_kadj_a8layer.g`, `round39_kadj_e30.g` (open pair),
  `round39_kadj_permcheck.py` (independent PERM checker), `round39_kadj_leangen.py` (Lean generator),
  `round39_kadj_symbfs.cpp` (undirected frozen search driver), `round39_kadj_pairs.py`, `round39_kadj_transport.py`,
  `round39_kadj_sl2sep.c`, `round39_kadj_permsep.c`, `round39_kadj_permbt.c`, `round39_kadj_hardgap.g`,
  `round39_kadj_hardgap2.g`, `round39_kadj_hardgap3.g`, `round39_kadj_mkcases.py`, `round39_kadj_gaponly2perm.py`,
  `round39_kadj_assemble.py`, `round39_kadj_mkbulk.py` ((K_adj) test), `round39_kadj_twobs.g`, `round39_kadj_twist.py`
  (twist case).
* results: `round39_kadj_open.txt`, `round39_kadj_symbfs.txt`, `round39_kadj_lean_axioms.txt`, `round39_kadj_twobs.txt`,
  `round39_kadj_bulk.txt` (counts and open pairs of §2.2), `round39_kadj_symb_open.txt` (frozen search on the leftovers),
  `round39_kadj_transport_all.txt.gz` (the 140,692 transported pairs with one level-word representative and its
  automorphism each), `round39_kadj_classes14917.txt.gz` (input classes).
* certificates: `round39_kadj_open_sep.txt`, `round39_kadj_level13_sep.txt`, `round39_kadj_all_sep.txt.gz`,
  `round39_kadj_twist_cover.txt`.
* Lean: `lean/ACResearch/Round39/KadjOpen.lean`, `lean/ACResearch/Round39/KadjTwist.lean` (no sorry, no native_decide;
  standard axioms only).

## 6. Leads for Round 40

1. **(TW∞) beyond the twist case.** With Theorem TW, a (TW∞) failure must come from case 1 of R38 §1.2: two base-type
   torus partners of one word whose transporters differ outside D, with a finite stabiliser. Proposition T's method
   (reduce to an explicit family of subgroups of the torus-knot group, then cover the parameter by residue classes of
   finite quotients) may extend: fix the transporter difference χ ∉ D up to the finite group D and ask whether
   C_P ∩ χ(C_{P′}) can be non-empty in F₂; a finite quotient of F₂ in which the images of the two class preimages are
   disjoint for all χ in a coset of a finite-index subgroup would settle families of χ at once.
2. **A |t| bound.** Theorem TW removes infinite symmetries of base partners. A bound now needs a
   finiteness statement for {φ ∈ Aut F₂ : φ(s) ∈ C_P} modulo Stab(s) for Whitehead-minimal s, e.g. by a peak-reduction
   argument in the Ḡ = ℤ/P ∗ ℤ/2 normal form (syllable length of φ(s) is fixed at 22 or 34).
3. **(K_adj) with SL(2)-blind leftovers.** Lemma M shows that every (K_adj) pair is invisible to metabelian quotients, and the
   leftovers of §2.2 (814 class pairs in 262 classes, `results/round39_kadj_bulk.txt`) are exactly the pairs where small non-metabelian images also fail. Elementary abelian layers above
   A_n images (the 2⁴·A₈ mechanism of §1.3) were the decisive tool; a dedicated C implementation of "p-layer above a given
   permutation image" (Reidemeister–Schreier + abelian invariants) would make this cheap enough for all leftovers and for
   the base classes of the other candidates.
