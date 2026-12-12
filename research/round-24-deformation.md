# Round 24, track `deformation`: no 3-deformation invariant finer than simple homotopy type is known for any group, and for substitution pairs (a strict generalization of the free-product route) every invariant class analysed here provably cannot see AK(3) — no disproof

2026-12-12. Researcher slug `deformation`. Status of AK(3) is unchanged by this report: open in this lineage (stable status publicly disputed; see §0).

## Summary

**No disproof is claimed.** This round asked whether the stable route can work: find an invariant of Q\*\*-classes (3-deformation types) of finite presentations, for any group, that is finer than simple homotopy type. Applied to Q\*P versus Q, or to the more general substitution pairs introduced below, such an invariant would detect a stable AC counterexample P. The findings:

1. **Literature (§1, external).** No published invariant of 3-deformation type is known to be finer than simple homotopy type, for any fundamental group. The generalized AC conjecture (simple homotopy equivalence implies 3-deformation) is open (Barmak 2018: "All these three conjectures are open"). I found no group for which it is known to fail. I did not survey the groups for which it has been proved, and make no claim about them.
   - Barmak's example separates Q\* (fixed rank, with automorphisms) from simple homotopy type over π1 = Z². The invariant dies after one stabilization because GL₃ = GE₃ over Laurent polynomial rings (Suslin). The Q\*\* status of his pair is unknown.
   - Quinn's s-move describes the gap: simple homotopy equivalence = 3-deformation, then s-moves, then 3-deformation.
   - The TQFT invariants of 2-complexes (Quinn; Bobtcheva–Quinn; Bobtcheva–Messia) are multiplicative or symmetric. They are determined by homology when χ ≥ 1, and cannot see contractible complexes. Unitary and semisimple TQFTs cannot separate stable equivalence from 3-deformation (Khovanov–Krushkal–Nicholson).
   - The only known 3-deformation invariants that escape these reductions are King's ideal Turaev–Viro invariants. They are non-multiplicative, but have never been seen to separate two special polyhedra with the same homology.
2. **Proved reductions (§2–§6).**
   - (a) A **substitution principle** (Propositions 1–2). For any presentation Q = ⟨X | S⟩ and any homomorphism ψ: F(Y) → F(X), stable AC-triviality of P = ⟨Y | R⟩ implies that K_ψ(P) = ⟨X | S, ψ(R)⟩ and K_ψ(std) = ⟨X | S, ψ(Y)⟩ are Q\*\*-equivalent (Q-equivalent if P is AC-trivial). Free products are the special case ψ = inclusion. Substitution pairs need not be wedges, so they escape multiplicativity.
   - (b) Substitution pairs always present the same group and are always **simple homotopy equivalent** (Proposition 3). Separating them therefore requires exactly the missing ingredient: a Q\*\*-invariant finer than simple homotopy type.
   - (c) **Linear blindness** (Proposition 4). Fox matrices and relation-module tuples of a substitution pair differ by the integer matrix I ⊕ A with A ∈ GL_k(Z). So Barmak-type GE-obstructions, Whitehead and twisted torsions and Fitting/Alexander invariants cannot separate them, not even at fixed rank. The Fox identities are checked in Lean.
   - (d) **Quotient blindness** (Proposition 5). Any separation of a substitution pair through a quotient group already gives a quotient obstruction for P itself.
   - (e) **Cocommutativity lemma** (Proposition 6, Lean). A Kuperberg-type Hopf contraction that does not use an order on the occurrences of each generator forces the Hopf algebra to be cocommutative. In characteristic 0 this leaves group algebras (#Hom) and supergroup algebras ∧V ⋊ k[G], whose contraction we model by the twisted torsion sums T_{G,V} = Σ_ρ det ρ_V(Fox Jacobian). Proposition 7 proves T is a Q\*\*-invariant equal to 1 on every balanced presentation of the trivial group.
   - (f) The simplest non-cocommutative contraction (Hopf algebra k^G) depends on the order of occurrences (computed), is not AC-invariant (computed), and in reading order reduces to the exponent-sum matrix (Proposition 9).
   - (g) Multiplicative invariants make the free-product route equivalent to direct evaluation (Proposition 8). Thickening-set invariants are Q\*-invariant but not known to be Q\*\*-invariant or computable (Proposition 10).
3. **Computations (§7).**
   - Implemented and tested: Hom counts H, twisted torsion sums T, ordered and averaged k^G contractions K, and Fox/winding matrices over Z[Z²].
   - H and T showed 0 violations on 428 random moves of six kinds, as proved.
   - On AK(3), AK(2) and the trivial presentation every H and T value is 1.
   - Q\*AK(3), Q\*AK(2) and Q\*std (Q = Z/3, Z/5, Q8, SL(2,3)) agree. So do 15 substitution presentations of Q8, SL(2,3), SL(2,5), Z/3 and the trivial group built from AK(3), AK(2) and std; relators are up to 49 letters.
   - K_avg changes under multiplication, conjugation and Nielsen moves. K_read changes under multiplication moves (S4 examples). K depends on the order of occurrences (Q8, A5: values 256 and 76).
   - Barmak's published winding polynomials and Fox matrix are reproduced exactly.
   - An independent second implementation (different group realizations, brute-force Hom enumeration, Magnus-embedding Fox derivatives, rational determinants) agrees on all 224 reported values. It also checks Proposition 4 entrywise for every substitution pair and every homomorphism to S3, SL(2,3) and SL(2,5): 4,238 checks, 0 mismatches.

So the stable route, as far as the known invariant toolbox goes, is blocked at a precise point. A Q\*\*-invariant that is not a simple-homotopy invariant is needed, and none exists in the literature. Every construction examined here either is a simple-homotopy or group invariant, or depends on thickening data. The best remaining candidates are listed in §9.

## 0. Conventions, status labels, AK(3) status

- A presentation ⟨x₁..x_n | r₁..r_m⟩ is written as a tuple of words; capitals are inverses. AK(3) = ⟨x,y | xxxYYYY, xyxYXY⟩, AK(2) = ⟨x,y | xxYYY, xyxYXY⟩, std = ⟨x,y | x, y⟩.
- Move sets:
  - **Q**: invert a relator, multiply r_i by a conjugate of r_j^{±1} (j ≠ i), conjugate a relator, permute relators.
  - **Q\***: Q plus automorphisms of F.
  - **Q\*\***: Q\* plus stabilization ⟨X | R⟩ ↔ ⟨X, z | R, z⟩.
  - By Wright (1975; HAMS Ch. I), Q\*\*-equivalence of presentations is 3-deformation of standard complexes.
  - **Terminology warning**: Quinn, Bobtcheva–Quinn and Bobtcheva–Messia call this equivalence of 2-complexes a "2-deformation" (KKN §2 notes the clash). "2-deformation of 4-thickenings" means handle moves of 1- and 2-handles.
- Labels: **[proved]** (proof given here), **[Lean]** (checked by Lean 4 + Mathlib, no `sorry`, no `native_decide`), **[computed]** (exact computation; command in §7), **[external]** (citation), **[conjectured]**/**[heuristic]**.
- **AK(3).** Shehper et al. (arXiv 2408.15332) and Lisitsa (arXiv 2501.18601, v1) claim stable triviality. The repository README cites Lisitsa's corrected published paper (doi 10.1016/j.jaca.2025.100041), which reports that the earlier claim depended on an incorrect theorem. I could not retrieve that DOI page (publisher redirect), so I treat AK(3) as open, as this lineage does. **Nothing in this report depends on the stable status of AK(3).** All reductions are general statements about invariant classes.

## 1. Literature map (exact statements)

### 1.1 The three conjectures and the hierarchy of equivalences

- **[external] Barmak, arXiv 1806.11493, p. 1** (http://mate.dm.uba.ar/~jbarmak/andrewscurtisa.pdf): "The weak version of the Andrews-Curtis conjecture states that two balanced presentations of the trivial group are always Q∗∗-equivalent. ... The so called generalized Andrews-Curtis conjecture [12, Section 4.1] says that any two presentations P and Q with simple homotopy equivalent standard complexes K_P, K_Q are Q∗∗-equivalent. All these three conjectures are open." ([12] = Hog-Angeloni–Metzler, *Geometric aspects of two-dimensional complexes*, in HAMS, LMS LN 197, 1993, 1–35.)
- **[external] Wall**: "in dimensions n ≥ 3, two n-complexes are simple homotopy equivalent if and only if they are related by an (n + 1)-deformation" (KKN §1, citing Wall). For 2-complexes, simple homotopy equivalence is realized by 4-deformations (Wall; HAMS Ch. I). The AC question is whether 3-deformations suffice.
- **[external] Wedge with spheres.** If K, L are simple homotopy equivalent 2-complexes, then K ∨ kS² and L ∨ kS² are 3-deformation equivalent for some k (Bobtcheva–Messia, AGT 3 (2003), Introduction). KKN Remark 4.4(i) gives a version that only needs π1(L₁) ≅ π1(L₂): L₁ ∨ mS² ~3 L₂ ∨ lS², where l, m are the numbers of 2-cells.
- **[external] Quinn's s-move** (F. Quinn, *Handlebodies and 2-complexes*, LNM 1167 (1985) 245–259, Def. 2.1; restated in KKN §5): "a simple homotopy equivalence is a composition of a 3-deformation, an s-move, and another 3-deformation" (KKN, Section 5). The AC problem is therefore whether s-moves are 3-deformations.
- **[external] Homotopy vs simple homotopy type.** Examples of homotopy-equivalent, simple-homotopy-inequivalent 2-complexes exist (Metzler; Lustig, Proc. LMS 62 (1991) 537–562; others listed in KKN §2). The invariants used there (bias, Whitehead torsion, Nielsen classes) are simple-homotopy invariants. None is finer than simple homotopy type.

### 1.2 Fixed rank: Barmak's Q\* separation and why it dies stably

- **[external] Barmak, Theorem 5.** P = ⟨x,y | [x,y], 1⟩ and Q = ⟨x,y | [x,[x,y⁻¹]]² y[y⁻¹,x]y⁻¹, [x,[[y⁻¹,x],x]]⟩ have simple homotopy equivalent standard complexes but are not Q\*-equivalent.
  - The invariant: the winding polynomials of the relators (their images in the relation module N/N′ ≅ Z[X^±,Y^±] of ⟨x,y | [x,y]⟩) give Λ(Q) = (1 − 2(X−1)Y⁻¹, −(X−1)²Y⁻¹). Q\*-moves change Λ by matrices in GE₂(R). Evans' matrix is in GL₂(R) but not in GE₂(R) (Bachmuth–Mochizuki).
  - Barmak, Comments: "by a result of Suslin [19, Corollary 7.10], GL₃(R) = GE₃(R). This seems to give some evidence that P and Q could be Q∗∗-equivalent." So the invariant is not stable. The Q\*\* question is open ("We do not know whether these presentations are Q∗∗-equivalent or not", p. 1).
  - **[computed]** Our implementation reproduces Barmak's winding polynomials P_{r1} = 1 + 2Y⁻¹ − 2XY⁻¹, P_{r2} = −Y⁻¹ + 2XY⁻¹ − X²Y⁻¹ and the four Fox derivatives of his d₂ matrix exactly (§7.6).
- **[external] Test groups.** Barmak, p. 2: "The results of Hog-Angeloni and Metzler [12, Theorems 2.3 and 2.4] show that solvable groups are not useful as test groups to distinguish Q∗∗-equivalence." Guyot (arXiv 1612.06912) proves that f.g. soluble groups satisfy a generalized AC property. The parallel lineage (TH05/TH08) has rank-2 statements: quotient obstructions are insensitive to solvable normal subgroups.
- **[external] HAM normal form.** Barmak, Comments, citing Hog-Angeloni–Metzler [13, Theorem 2.3] (*The Andrews–Curtis conjecture and its generalizations*, HAMS 365–380): simple homotopy equivalent P and Q "can be Q∗∗-deformed into presentations P′ and Q′ with relators s′₁..s′_m and r′₁..r′_m having the same normal closure N and such that s′_j(r′_j)⁻¹ ∈ N′ for every j". Barmak shows this fails for Q\*-transformations. So the generalized AC conjecture is the question of removing differences lying in [N,N].
- **[external] Higher commutators of the relator group.** KKN Remark 5.4: "an algebraic extension of the s-move to derived series was established by Hog-Angeloni and Metzler [HM2]" ([HM2] = *Andrews-Curtis-Operationen und höhere Kommutatoren der Relatorengruppe*, J. Pure Appl. Algebra 75 (1991) 37–45; not read). Together with the previous item, any obstruction to Q\*\*-equivalence of simple homotopy equivalent presentations has to be invisible modulo the derived terms of the relator group N, at least in the senses established there.

### 1.3 TQFT and state-sum invariants of 2-complexes and 4-thickenings

- **[external] Quinn's Q-invariants** use finite semisimple symmetric monoidal categories in characteristic p (Gelfand–Kazhdan subquotients of mod-p representations of simple Lie algebras). They are multiplicative under one-point union. Bobtcheva–Messia, Introduction: "if an invariant of 2–complexes under a 2–deformation is multiplicative under one point union, in order to have some hope of detecting a counterexample of the AC–conjecture, its value on S² should not be a unit." The same introduction reports that numerical studies indicated "the invariants come from a representation of the free group on the generators into a subgroup of GL_N(Z/p) ... and in this representation every word has order p. Consequently, it was shown in [14] that any invariant possessing this property can't detect counterexamples to the AC–conjecture." ([14] = K. Müller, Dissertation, Frankfurt 2000.)
- **[external] Bobtcheva–Quinn**, *The reduction of quantum invariants of 4-thickenings*, Fund. Math. 188 (2005) 21–43 (arXiv math/0012212).
  - Ẑ(W) = Z(L)/X^{2n} is a 2-deformation invariant of 4-thickenings, and its mod-p reduction is Quinn's Q-invariant of the spine.
  - **Corollary 1.2**: "When the Euler characteristic of the 2-complex is greater or equal to 1 its quantum invariant is determined by the homology of the complex." Then: "The corollary implies that the invariant cannot detect counterexamples to the original Andrews-Curtis conjecture which concerns contractable complexes."
  - The proof uses a dual presentation (Huck's embedding of W_P in S⁴) whose invariant "depends only on the homology of P".
  - BQ also state that the (generalized) AC conjecture "is expected to be false, and the Q-invariant was developed to try to detect counterexamples."
- **[external] Bobtcheva–Messia**, *HKR-type invariants of 4-thickenings of 2-dimensional CW complexes*, AGT 3 (2003) 33–87 (math/0206307).
  - These are Hennings–Kauffman–Radford invariants of 4-thickenings up to 2-deformation, built from a finite-dimensional unimodular ribbon Hopf algebra and a trace element.
  - **Lemma 2.16**: for trace classes [z] ∈ T² the invariant depends only on the spine and the w₂-class.
  - **Corollary 2.17**: "Let A be a triangular Hopf algebra and let [z] ∈ T⁴. If (M₁, P₁) and (M₂, P₂) are two 4–thickenings such that P₁ and P₂ are related by a 2–deformation, then Z^{[z]}(M₁) = Z^{[z]}(M₂)." So **triangular Hopf algebras give invariants of 2-complexes under 3-deformation** (HAMS terminology).
  - Introduction: "Quinn's invariant can be derived in the HKR–framework from a triangular Hopf algebra over Z/p and a central element z_Q ≠ 1 in it." The triangular (symmetric) world is therefore exactly where spine invariants live.
- **[external] Khovanov–Krushkal–Nicholson**, *On the universal pairing for 2-complexes*, arXiv 2312.07429, Bull. LMS 57 (2025) 2838–2853.
  - **Theorem 4.1**: for 2-complexes L₁, L₂ with π1(L₁) ≅ π1(L₂) and χ(L₁) = χ(L₂), there are 2-deformation-equivalent L′₁, L′₂ with x = L′₁ − L′₂ satisfying x·x = 0. "It follows that a unitary TQFT cannot distinguish between stable equivalence and 3-deformation of 2-complexes" (the same holds for semisimple TQFTs over algebraically closed fields).
  - **Theorem 5.1**: the analogue for complexes related by an s-move.
- **[external] Simon King**, *Ideal Turaev–Viro invariants* (math/0509187; Topology Appl. 2007) and Habilitation (Jena 2007, https://users.fmi.uni-jena.de/~king/pub/Habilitation.pdf).
  - **Theorem 13** (Habilitation): "For special 2–polyhedra with at least two true vertices, the coset tv_F(P) = TV_F(P) + I_F^{AC} ∈ R/I_F^{AC} only depends on the 3–deformation type of P." The proof uses the generating moves T, N, L̃ of 3-deformation.
  - The invariants are not multiplicative, so they escape Bobtcheva–Quinn: "Hence, even after the result of Bobtcheva and Quinn, the possibility remains to detect Andrews–Curtis counterexamples by ideal Turaev–Viro invariants. Unfortunately, so far we did not succeed in finding a counterexample."
  - Also: "we have not been able to distinguish any two special 2–polyhedra that have the same homology groups."
  - These are the **only known 3-deformation invariants not known to factor through homotopy or homology data**.
- **[external] Matveev / Dynnikov.** Dynnikov, *On Zeeman's collapsibility conjecture for non-standard polyhedra*, arXiv 2608.23331 (Aug 2026), proves ZCC for standard polyhedra ⟹ ZCC in general. With Perelman this gives ACCS ⟺ ZCC.
  - He restates Matveev's theorem: if standard polyhedra K, K′ are 3-deformable to each other and K is not embeddable in a 3-manifold, then K′ is obtained from K by the moves T₁^{±1}, T₂^{±1}, T₃^{−1}.
  - T₃ involves twisted strata, i.e. regular neighbourhoods not embeddable in R³. So a state sum invariant of 3-deformations of non-thickenable polyhedra must satisfy relations for twisted strata, which is King's t(f)² − 1 and move N.
- **[external] Algebraic models of 4-dimensional 2-handlebodies.**
  - Bobtcheva–Piergallini (JKTR 21 (2012) 1250110): 4-dimensional 2-handlebodies up to 2-deformation are presented by a universal braided Hopf algebra category. Beliakova–Bobtcheva–De Renzi–Piergallini (arXiv 2312.15986) give the equivalence with the free category on a BP Hopf algebra.
  - Non-semisimple invariants: Beliakova–De Renzi (arXiv 2205.11385), Beliakova–De Renzi–Faes (arXiv 2512.15395).
  - All of these are invariants of **thickenings**. None is known to be independent of the thickening of a given spine.
- **[external] Thickenable contractible complexes are AC-trivial.** Lackenby (arXiv 2606.06122, Theorem 1.3, as cited in README): balanced presentations of the trivial group with thickenable presentation complexes are AC-trivial. So 3-manifold (Kuperberg/Heegaard) invariants of 3-thickenings cannot help on contractible complexes.
- **[external] AK(n) and 4-manifolds.** Gompf (Topology 30 (1991) 97–115) proved that the Akbulut–Kirby homotopy 4-spheres, the source of the AK(n) presentations, are standard. This is recorded in the parallel lineage, research-f.md; I did not re-read Gompf. So invariants of the ambient 4-manifold cannot detect AK(n). A 4-dimensional approach has to use invariants of the handle structure itself (2-deformation classes of 2-handlebodies), not diffeomorphism invariants.
- **[external] Wrong-direction constructions.** Bagherifard (arXiv 2109.13844) and Bagherifard–Eftekhary (arXiv 2205.14706, AGT 24 (2024)) map balanced 3-manifolds or sutured data to equivalence classes of presentations. That direction does not produce presentation invariants.
- **[external] Other 2016–2026 items read.**
  - Ivanov (arXiv 1606.08196): variants of AC (cyclic version equivalent; cancellative version false without stabilization).
  - Kaden (arXiv 1012.2228): sliced 2-complexes; no separation.
  - Fagan–McCammond (arXiv 2611.31420): (2n+1)-vertex fake surfaces for AK_n. The 7-vertex AK_3 surface is "the simplest fake surface whose Andrews-Curtis status is unknown". It is the natural input for King's invariants.

### 1.4 Verdict on mandate item (1)

**[external, summarized]** No published work exhibits a function on finite presentations (or 2-complexes) that is invariant under Q\*\*-moves and not an invariant of simple homotopy type. The table records what each family is invariant under and what it reduces to.

| family | invariant under | determined by / obstruction | can it see a contractible complex? |
|---|---|---|---|
| Whitehead torsion, bias, Reidemeister-type torsions | simple homotopy | simple homotopy type | no (all contractible 2-complexes are simple homotopy equivalent to a point) |
| Barmak winding/GE₂ class | Q\* (fixed rank) | relation-module tuple mod GE_m | no stable content (GL₃ = GE₃); blind on substitution pairs (Prop. 4) |
| quotient/test-group obstructions | Q (in each quotient) | images in a group H | for Q\*\*: solvable H useless [HAM]; substitution adds nothing (Prop. 5) |
| Quinn Q-invariants (char p, symmetric) | 3-deformation | homology if χ ≥ 1 (BQ Cor 1.2); multiplicative | no (BQ) |
| BQ Ẑ, BM HKR, Hennings/BP, refined BM | 2-deformation of 4-thickenings | thickening | only via thickening data; triangular A ⇒ spine invariant (BM Cor 2.17), which is Quinn's setting in char p |
| unitary / semisimple TQFTs of 2-complexes | 3-deformation | blind to stable equivalence vs 3-deformation (KKN) | no |
| King's ideal TV invariants | 3-deformation of special polyhedra (≥ 2 vertices) | unknown; non-multiplicative | unknown; never seen to beat homology |

## 2. The substitution route (generalizing Q\*P versus Q)

Fix a balanced presentation P = ⟨y₁..y_k | r₁..r_k⟩ of the trivial group, any finite presentation Q = ⟨x₁..x_n | s₁..s_l⟩, and any homomorphism ψ: F(Y) → F(X). Put w_i := ψ(y_i) and

> K_ψ(P) := ⟨X | s₁..s_l, ψ(r₁)..ψ(r_k)⟩,  K_ψ(std) := ⟨X | s₁..s_l, w₁..w_k⟩.

The free product is the special case Q′ = ⟨X ⊔ Y | S⟩ with ψ the inclusion: K_ψ(P) = Q\*P, and K_ψ(std) = Q\*⟨Y|Y⟩, which destabilizes to Q.

**Proposition 1 (substitution principle, ordinary) [proved].** If (r₁..r_k) is Q-equivalent to (y₁..y_k) in F(Y), then K_ψ(P) and K_ψ(std) are Q-equivalent by moves that never touch s₁..s_l. If P is Q\*-equivalent to std, then P is Q-equivalent to std, so the conclusion holds.

*Proof.* A Q-move on a tuple in F(Y) is r_j ↦ r_j⁻¹, r_j ↦ r_j·g r_l^{±1} g⁻¹, r_j ↦ g r_j g⁻¹, or a permutation. Applying ψ to every tuple of the sequence turns each move into a move of the same type on the last k entries of (s, ψ(·)), with conjugator ψ(g); ψ commutes with free reduction up to free reduction. The sequence from (r) to (y) maps to a sequence from (s, ψ(r)) to (s, w).

For the second claim, an automorphism α of F(Y) applied to the whole tuple commutes with Q-moves: α(move(t)) = move′(α(t)), where move′ uses the conjugator α(g). So a Q\*-sequence from (r) to (y) can be rewritten as Q-moves from (r) to α⁻¹(y) for one automorphism α. The tuple α⁻¹(y) is a basis of F(Y). By Nielsen's theorem it reaches (y) by elementary Nielsen transformations b_i ↦ b_i b_j^{±1}, b_i ↦ b_i⁻¹ and permutations. These are Q-moves (a transposition is (a,b) → (ab,b) → (ab,a⁻¹) → (aba⁻¹,a⁻¹) → (b,a⁻¹) → (b,a)). ∎

**Proposition 2 (substitution principle, stable) [proved].** If P is Q\*\*-equivalent to the empty presentation, then there is q ≥ 0 such that, for Z = {z₁..z_q} and Ψ: F(Y ⊔ Z) → F(X ⊔ Z) extending ψ by z ↦ z, the presentations K_ψ(P) ∨ ⟨Z|Z⟩ and K_ψ(std) ∨ ⟨Z|Z⟩ are Q-equivalent. In particular K_ψ(P) and K_ψ(std) are Q\*\*-equivalent.

*Proof.* Take a Q\*\*-sequence from P to std_k. Replace every destabilization ⟨V, z | R, z⟩ → ⟨V | R⟩ by doing nothing; R does not involve z, and later moves never need z (rename later stabilizations if necessary). Move every stabilization to the beginning; a pair (z, z) is not involved in any earlier move. The result is a Q\*-sequence from P ∨ ⟨Z|Z⟩ to ⟨Y ⊔ Z | Y ⊔ Z⟩, a balanced presentation of the trivial group of rank k + q.

Proposition 1 applied to it, with Q″ = ⟨X ⊔ Z | S⟩ and Ψ, gives a Q-equivalence from ⟨X,Z | S, ψ(R), Z⟩ to ⟨X,Z | S, W, Z⟩. Here Ψ(r_j) = ψ(r_j) because r_j involves no z. Finally destabilize. ∎

**Proposition 3 (same group, simple homotopy equivalent) [proved].** For every P, Q, ψ as above, K_ψ(P) and K_ψ(std) present the same group G_ψ = F(X)/⟨⟨S, W⟩⟩, and their standard complexes are simple homotopy equivalent.

*Proof.* The group: y_i ∈ ⟨⟨R⟩⟩_{F(Y)} because P presents the trivial group, so w_i = ψ(y_i) ∈ ⟨⟨ψ(R)⟩⟩. Conversely ψ(r_j) = r_j(w₁..w_k) ∈ ⟨⟨W⟩⟩. Hence ⟨⟨S, ψ(R)⟩⟩ = ⟨⟨S, W⟩⟩ =: N.

The map: let f: K_ψ(P) → K_ψ(std) be the identity on the common 1-skeleton and on the s-cells. The 2-cell e_j of K_ψ(P) is attached along ψ(r_j), which is freely equal to the unreduced product w_{i₁}^{ε₁}···w_{i_L}^{ε_L}, where r_j = y_{i₁}^{ε₁}···y_{i_L}^{ε_L}. Each factor bounds the cell c_{i_t}, so f extends over e_j. In the cellular chains of the universal covers, f_#(e_j) = Σ_t ε_t g_t c_{i_t}, with g_t the image in G_ψ of the corresponding prefix (for ε_t = −1 the coefficient is −(prefix·w_{i_t}⁻¹), which has the same image). All w_i map to 1 in G_ψ, so g_t = 1 and f_#(e_j) = Σ_i A_{ji} c_i, where A = (exponent sum of y_i in r_j) ∈ M_k(Z). (This is ε(∂r_j/∂y_i).)

Since P is a balanced presentation of the trivial group, H₁(P) = Z^k/AZ^k = 0, so det A = ±1. Thus f_# = id on C₀ and C₁ and id_l ⊕ A on C₂: a chain isomorphism of free Z[G_ψ]-complexes. f induces the identity on π1, so by Whitehead's theorem it is a homotopy equivalence. Its torsion is the class of id ⊕ A in Wh(G_ψ). A ∈ GL_k(Z) is a product of elementary matrices and a diagonal ±1 matrix (Z is Euclidean), so τ(f) = 0. ∎

**Remark 3.1.** Proposition 3 is why the substitution route cannot be powered by any invariant of simple homotopy type. Its value over free products: K_ψ(P) is generally not a one-point union, so multiplicativity (Proposition 8) does not apply. §7.3 lists 15 explicit substitution presentations, e.g. a 28+16-letter presentation of Q8 built from AK(3). If AK(3) is stably AC-trivial, each is Q\*\*-equivalent to its standard counterpart.

## 3. Linear blindness

**Proposition 4 [proved; the identities are Lean-checked].** Let ρ: F(X) → G′ be any homomorphism killing S and W (equivalently, any homomorphism from G_ψ), extended to Z[F(X)] → Z[G′]. Then for all j, i:

> ρ(∂ψ(r_j)/∂x_i) = Σ_m A_{jm} ρ(∂w_m/∂x_i),

so the Fox Jacobians satisfy J_ρ(K_ψ(P)) = (I_l ⊕ A)·J_ρ(K_ψ(std)) with A ∈ GL_k(Z). In the relation module N/[N,N] (a Z[G_ψ]-module), [ψ(r_j)] = Σ_m A_{jm}[w_m].

*Proof.* The Fox chain rule gives ∂ψ(r)/∂x_i = Σ_m ψ(∂r/∂y_m)·∂w_m/∂x_i. Applying ρ, ρψ(y_m) = ρ(w_m) = 1, so ρψ(∂r/∂y_m) is the augmentation of ∂r/∂y_m, i.e. A_{jm}. For the relation module, ψ(r_j) = w_{i₁}^{ε₁}···w_{i_L}^{ε_L} is a product of elements of N, and in N/[N,N] a product of elements of N maps to the sum of their classes. ∎

The identities are formalized in `lean/ACResearch/Round24/DeformationFox.lean` for unreduced words over any group G:
- product rule (`fox_append`);
- inverse rule (`fox_invW`);
- multiplication move as a left-elementary row operation, ∂(r w s w⁻¹) = ∂r + ρ(w)∂s when ρ(r) = ρ(s) = 1 (`fox_mulMove`);
- conjugation (`fox_conjMove`) and inversion (`fox_invMove`);
- the degenerate chain rule ∂(ψ(r)) = Σ_b (exponent sum of b in r)·∂(ψ b) when every ρ(ψ b) = 1 (`fox_subst`);
- invariance under free reduction (`fox_reduce`).

**Consequences [proved].** On every substitution pair:
- (i) Barmak's fixed-rank invariant (relation-module tuples modulo GE_m(Z[G]) and trivial units) is blind: the tuples differ by I ⊕ A with A ∈ GL_k(Z) = GE_k(Z) ⊂ GE_k(Z[G_ψ]).
- (ii) Whitehead torsion, all twisted (Reidemeister-type) torsions, and the sums T_{G,V} of §5 agree.
- (iii) Fitting/elementary ideals of Fox matrices, and Alexander-type invariants, agree.

None of these can separate a substitution pair even at fixed rank, so they cannot detect AC-nontriviality of P through this route.

**Remark 4.1 [proved].** Substitution pairs are already in the HAM normal form (§1.2), without stabilization. A ∈ GL_k(Z) = GE_k(Z) can be realized by Q-moves on the w-relators (products, inversions, permutations), giving w′ with w′_j ≡ ψ(r_j) mod [N,N] for all j. So the two presentations have the same normal closure and relators congruent modulo [N,N]. That is exactly the regime where every linear invariant vanishes and where the Hog-Angeloni–Metzler higher-commutator results apply.

## 4. Quotient blindness

**Proposition 5 [proved].** Let β: F(X) → H be a homomorphism, θ = β∘ψ: F(Y) → H, and H_Y = θ(F(Y)). Suppose some invariant of tuples under Q-moves inside H (conjugation by elements of H) separates (β(S), β(ψ(R))) from (β(S), β(W)). Then (θ(r₁)..θ(r_k)) is not Q-equivalent to (θ(y₁)..θ(y_k)) inside H_Y. That is a quotient obstruction for P itself, in the quotient F(Y)/ker θ ≅ H_Y. Both tuples normally generate H_Y. The stable version holds with Ψ.

*Proof.* If (θ(R)) ~_Q (θ(Y)) in H_Y, the same moves, performed in H with the entries β(S) fixed, give (β(S), θ(R)) ~_Q (β(S), θ(Y)). Also θ(r_j) = β(ψ(r_j)) and θ(y_i) = β(w_i). Normal generation follows as in Proposition 3. ∎

So test-quotient methods (the `quotients` track) gain nothing from substitution or free products. Combined with HAM's result that solvable test groups are useless for Q\*\*, this route reduces to the direct quotient problem for P.

## 5. Hopf-algebra contractions: why order-free means cocommutative, and what cocommutative gives

**Setting.** For a finite-dimensional Hopf algebra H with integral Λ ∈ H and integral λ ∈ H\*, a Kuperberg-style contraction of a presentation works as follows:
- for each generator x_i with k_i occurrences, feed Δ^{(k_i−1)}Λ into its occurrences (antipode on inverse occurrences);
- for each relator, multiply the legs in word order and apply λ.

The construction needs an **order on the occurrences** of each generator. A 4-dimensional thickening supplies one: the order of strands through the 1-handle. A 2-complex or presentation does not.

**Proposition 6 (cocommutativity lemma) [Lean].** Let C be a coalgebra over a commutative semiring and t ∈ C. Suppose the right translates f ↦ (id ⊗ f)Δt exhaust C, and (Δ ⊗ id)Δt is invariant under exchanging its first two legs. Then C is cocommutative.

*Proof.* Every c ∈ C has the form (id ⊗ f)Δt. Then Δc = (id ⊗ id ⊗ f)(Δ ⊗ id)Δt. Applying the flip τ to the first two legs commutes with contracting the third, so τΔc = (id ⊗ id ⊗ f)(τ ⊗ id)(Δ ⊗ id)Δt = Δc. ∎

The Lean proof is `isCocomm_of_symmetric` in `lean/ACResearch/Round24/DeformationCocommutative.lean`; it concludes Mathlib's `Coalgebra.IsCocomm`, and its axioms are propext, Classical.choice and Quot.sound. For a nonzero left integral Λ of a finite-dimensional Hopf algebra over a field, the surjectivity hypothesis is the Larson–Sweedler theorem **[external]** (Montgomery, *Hopf algebras and their actions on rings*, CBMS 82, Thm 2.1.3, applied to H\*). It is an explicit hypothesis in Lean, not formalized.

**Consequence [proved modulo the cited classification theorems].** Suppose a contraction scheme uses no order data, so that the tensor Δ^{(k−1)}Λ must be symmetric in its legs (k ≥ 3 occurs as soon as some generator occurs three times). Then H is cocommutative. This is a tensor-level statement: a scheme whose *scalar* output happened to be order-independent for special presentations is not covered.

Finite-dimensional cocommutative Hopf algebras:
- characteristic 0, algebraically closed: group algebras k[G] **[external: Cartier–Gabriel–Kostant; Montgomery §5.6]**. The contraction is #Hom(π1, G) up to normalization.
- super setting: ∧V ⋊ k[G] **[external: Kostant 1977]**. We model this case by the twisted torsion sums below **[heuristic identification; the invariance proof below is independent of it]**.
- characteristic p: finite group-scheme algebras. These are Quinn's setting, where Bobtcheva–Messia and Müller's thesis show non-detection for invariants of the reported representation type **[external]**.

The same conclusion arises for the other ways to make a thickening invariant spine-dependent:
- **Quotienting by crossing changes** forces c² = id, i.e. symmetric (triangular) data. This is exactly the class for which Bobtcheva–Messia (Cor. 2.17) obtain invariants of the spine.
  - Characteristic 0: by Etingof–Gelaki (arXiv math/0202258, using Deligne), every finite-dimensional triangular Hopf algebra over C has the Chevalley property and is a twist of a modified supergroup algebra (Andruskiewitsch–Etingof–Gelaki, math/0008232) **[external]**. Twisting does not change the symmetric representation category, so the spine invariants come from finite supergroups **[heuristic: identifying the resulting spine invariants with H/T-type sums is not proved here]**.
  - Characteristic p: this is Quinn's world, where BQ Cor 1.2 applies for χ ≥ 1.
- **Restricting to a thickening-independent sector** (trivial twist and double braiding) lands in the Müger centre, which is symmetric; same conclusion **[heuristic]**.
- **Averaging over framings** (summing over framing vectors in (Z/N)^m when the ribbon element has order N) gives invariants of unframed thickenings that are still handle-slide invariant: slides act bijectively on framing vectors **[proved, routine]**. We found no mechanism by which it yields invariance under crossing changes. The only known mechanism, Bobtcheva–Quinn's mod-p reduction where twists are ≡ 1, again makes the data symmetric **[external + heuristic]**.
- In characteristic p, symmetric fusion categories admit a symmetric tensor functor to Ver_p (Ostrik, arXiv 1503.01492) **[external]**. That is Quinn's setting, covered by BQ Cor 1.2 when χ ≥ 1.

**Why naive non-cocommutative word maps fail.** In §6 we give the explicit failure for H = k^G (commutative, non-cocommutative):
- the value depends on the order of occurrences;
- with the canonical reading order it collapses to the exponent-sum matrix;
- it is not invariant under r_i ↦ r_i r_j.

The structural reason is the move r_i ↦ r_i w r_j w⁻¹. In the cocommutative case invariance comes from the integral identity λ(a b₍₁₎)λ(b₍₂₎) = λ(a)λ(b), applied after the legs of the copied relator r_j have been made adjacent to those of r_j. Making them adjacent needs exactly the leg-permutation symmetry of Proposition 6. Without it, the identity applies only when the thickening dictates an order compatible with the band of the handle slide, which is the Hennings/BP situation, and the output is then a thickening invariant.

**Proposition 7 (twisted torsion sums) [proved].** Let G be a finite group and ρ_V: G → SL(V) a representation on a free module of **even** rank d over R = Z or F_p. For a balanced presentation P define

> T_{G,V}(P) = Σ_{φ ∈ Hom(π1(P), G)} det(ρ_V φ(∂r_j/∂x_i))_{j,i} ∈ R  (an nd × nd determinant).

Then:
- (a) T is invariant under Q\*\*-moves.
- (b) T(P) = 1 for every balanced presentation of the trivial group.
- (c) T(Q\*P) = T(Q) whenever P presents the trivial group.
- (d) T(K_ψ(P)) = T(K_ψ(std)) for every substitution pair.

*Proof.* The Hom sets correspond bijectively along every move. For an automorphism α, φ ↦ φ∘α⁻¹; for a stabilization, φ(z) = 1. The determinant changes as follows:
- multiplication r_j ↦ r_j w r_l^{±1} w⁻¹: row_j += ±ρ(w) row_l by `fox_mulMove` and `fox_invMove`; determinant unchanged;
- inversion: the block row is negated (`fox_invMove`), factor (−1)^d = 1;
- conjugation by g: the block row is multiplied by ρ(g) (`fox_conjMove`), factor det ρ(g) = 1;
- permutation of relators: a transposition of two block rows is d row swaps, sign (−1)^d = 1;
- Nielsen moves: right multiplication by the Fox Jacobian of the automorphism (chain rule). For x_i ↦ x_i x_k it is block unipotent; for x_i ↦ x_i⁻¹ it is the block −ρ(x_i)⁻¹ with determinant (−1)^d det ρ(x_i)⁻¹ = 1; a swap is a block-column permutation, sign 1;
- stabilization adds a block I_d.

For (b): only the trivial φ exists and det(E ⊗ I_d) = (det E)^d = 1 for the exponent matrix E. (c): the Jacobian of Q\*P is block diagonal, Hom(π_Q \* 1, G) = Hom(π_Q, G), and the P-block contributes (det E)^d = 1. (d): Proposition 4 and det(I ⊕ A ⊗ I_d) = 1. ∎

**[computed]** T was evaluated for (S3, std ⊕ std over Z), (SL(2,3), F₃²) and (SL(2,5), F₅²); see §7.

## 6. Multiplicativity, the k^G contraction, and thickening sets

**Proposition 8 (multiplicative invariants) [proved].** Let I be a Q\*\*-invariant with values in a commutative monoid such that I(X \* Y) = I(X)I(Y) for presentations on disjoint generator sets. If I(Q) is cancellable, then I(Q\*P) = I(Q\*std) ⟺ I(P) = I(std).

Examples:
- #Hom(−, G), since Hom(A\*B, G) = Hom(A, G) × Hom(B, G);
- T_{G,V};
- Quinn's wedge-multiplicative invariants.

For such invariants the free-product route is literally direct evaluation on P. If moreover I(S²) is a unit, I is a simple-homotopy invariant, by the wedge-with-spheres fact of §1.1 (BM's remark). ∎

**Proposition 9 (the k^G contraction) [proved, (c) computed].** For a finite group G and occurrence orders o, the k^G contraction is

> K(P, o; G) = #{h ∈ G^m : for each generator x_i, the o-ordered product over the occurrences of x_i^{±1} in r_j of h_j^{±1} equals 1}.

(Labels are forced equal within a relator because k^G multiplies pointwise.)

- (a) In reading order (relator 1 first, then relator 2, ...), K_read(P; G) = #Hom(P\*_read, G), where P\*_read = ⟨h₁..h_m | Π_{j=1}^{m} h_j^{e_{ji}} (i = 1..n)⟩ and e_{ji} is the exponent sum of x_i in r_j. This depends only on the exponent matrix and the order of the relators. For n = m = 2 and det E = ±1, P\*_read presents the trivial group, so K_read = 1.
- (b) If P is a balanced presentation of the trivial group (any rank), then for **every** order o, every solution h generates a perfect subgroup of G. In particular K(P, o; G) = 1 for every solvable G.
- (c) K is not a presentation invariant [computed]:
  - it depends on o (Q8 with G = A5: reading order 256, 2 of 40 random orders give 76);
  - K_read changes under r₀ ↦ r₀r₁ (four S4 examples, e.g. ⟨x,y | xyyxY, yyy⟩: 18 → 90; ⟨x,y | XX, YXXXYY⟩: 90 → 18);
  - the order-average K_avg changes under conjugation, multiplication and Nielsen moves (e.g. Q8, S3: 46/3 → 226/15 after conjugating r₀ by YY).

*Proof.* (a) In reading order the occurrences of x_i in r_j are consecutive and carry the same label h_j, so their product is h_j^{e_{ji}}.

For n = 2 the dual relators are h₁^{a}h₂^{b} and h₁^{c}h₂^{d} with (a, c) the exponent sums of r₁. So h₁^{a}, h₁^{c} ∈ ⟨h₂⟩. gcd(a, c) divides det E = ±1, hence h₁ ∈ ⟨h₁^a, h₁^c⟩ commutes with h₂. The group is abelian, equal to Z²/EᵀZ² = 0.

(b) Map a solution to the abelianization of L = ⟨h₁..h_m⟩. Each ordered product becomes Σ_j e_{ji}[h_j] = 0, so Eᵀ[h] = 0 and [h] = 0 because det E = ±1. Hence L^{ab} = 0. ∎

On AK(3), AK(2) and std, every order tried gives K = 1 for SL(2,3) (forced by (b)) and for A5 (100 random orders on AK(3)) [computed]. The non-cocommutative contraction has nothing to say about AK(3) here, and in any case is not an invariant.

**Proposition 10 (thickening sets) [proved].** Let Z be any invariant of 4-dimensional 2-handlebodies up to 2-deformation. For a presentation P let V_Z(P) be the set of Z(W) over all 2-handlebodies W whose attaching words, read with any base paths, freely reduce to P. Then V_Z is a Q\*-invariant.

*Proof.* Each move is realized on every thickening:
- inversion by reversing the attaching circle's orientation;
- conjugation by changing the base path;
- r_j ↦ r_j w r_l^{±1} w⁻¹ by sliding the j-th 2-handle over the l-th along a band representing w;
- Nielsen moves by 1-handle slides.

Z is unchanged by each, and the moves are reversible. ∎

Stabilization: V_Z(P) ⊆ V_Z(P ∨ ⟨z|z⟩), using a geometrically cancelling pair. Equality is not known, because a 2-handle with word z may run over the new 1-handle with geometric intersection > 1 and be knotted. So V_Z is **not known to be a Q\*\*-invariant**, and no method to compute V_Z exists. It is a formal object, recorded so the idea is not rediscovered as a solution.

## 7. Computations

All code is pure Python 3, single core, exact arithmetic (integers, Fractions, F_p).

### 7.1 Implementations

- `experiments/round24_deformation_invariants.py`: words; all move types (invert, multiply by w r_l^{±1} w⁻¹, conjugate, Nielsen r/l/inverse/swap, relator permutations, stabilization); free products and substitutions; matrix groups by closure; Hom enumeration by backtracking; T via prefix Fox sums and Bareiss / mod-p determinants; ordered and order-averaged k^G contractions (dynamic programming over multisets); Fox matrices and winding polynomials over Z[Z²].
- `experiments/round24_deformation_check.py`: independent second implementation. SL(2,p) by listing determinant-1 matrices, S3 via the sum-zero lattice of Z³ (a different basis), A5 as permutations; brute-force Hom enumeration over G^n; Fox derivatives through the Magnus-type embedding x_j ↦ [[ρ(x_j), δ_{ij}I],[0, I]]; Fraction Gaussian elimination; k^G averages by explicit permutations; the identity K_read = #Hom(P\*_read); an entrywise check of Proposition 4.
- `experiments/round24_deformation_kg.py`: k^G contraction with S4, SL(2,3), A5.

### 7.2 Values [computed]

H = #Hom(π1, G); T = twisted torsion sum (S3 on std ⊕ std over Z; SL(2,3), SL(2,5) natural representations mod 3, mod 5).

| presentation | H S3 | H SL(2,3) | H SL(2,5) | H A5 | T S3 | T SL(2,3) | T SL(2,5) |
|---|---|---|---|---|---|---|---|
| std ⟨x,y\|x,y⟩ | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AK(2) | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| **AK(3)** | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Q8 ⟨x,y\|xyxY,yxyX⟩ | 10 | 28 | 124 | 76 | 256 | 1 | 1 |
| SL(2,3) ⟨x,y\|(xy)²=x³=y³⟩ | 3 | 33 | 141 | 141 | 81 | 0 | 4 |
| SL(2,5) ⟨x,y\|(xy)²=x³=y⁵⟩ | 1 | 1 | 121 | 121 | 1 | 1 | 1 |
| ⟨x,y\|xyx=yxy, x³=y³⟩ (H₁ = Z) | 6 | 72 | 360 | 180 | 0 | 0 | 0 |
| Z/3 | 3 | 9 | 21 | 21 | 81 | 0 | 4 |
| Z/5 | 1 | 1 | 25 | 25 | 625 | 1 | 0 |

Hand checks:
- Hom(Q8, A5) = 1 + 3·15 + 6·5 = 76.
- Hom(SL(2,3), A5) = 1 + 2·10 + 24·5 = 141.
- Hom(SL(2,5), SL(2,5)) = 1 + |Aut| = 121.
- T(Z/3; S3) = det(3I₄) = 81. The trivial homomorphism contributes det(3I₄). The two homomorphisms sending x to a 3-cycle contribute 0, because 1 + ρ + ρ² = 0 on std ⊕ std.

### 7.3 Free products and substitution pairs [computed]

- **Free products.** For Q ∈ {Z/3, Z/5, Q8, SL(2,3)}, the presentations Q\*AK(3), Q\*AK(2) and Q\*std give identical H and T (S3, SL(2,3)). Example: Q8\*AK(3), Q8\*AK(2), Q8\*std all have (H, T) = (10, 256) for S3 and (28, 1) for SL(2,3).
- **Substitution pairs.** K_ψ(P) = ⟨a,b | ψ(r₁), ψ(r₂)⟩ for P ∈ {AK(3), AK(2), std}, with (w₁, w₂) presenting:
  - Q8: (abaB, babA), relator lengths 28/16 for AK(3);
  - SL(2,3): (ababAAA, aaaBBB), 41/23;
  - SL(2,5): (ababAAA, aaaBBBBB), 49/29;
  - Z/3: (aab, bab), 17/14;
  - the trivial group: (abABa, b), 19/18.

  All seven H and T values agree within each triple: 15 presentations, 105 values, as Propositions 3, 4 and 7 predict.
- Two explicit members:
  - (w₁, w₂) = (abABa, b) gives the balanced presentation ⟨a,b | abABaabABaabABaBBBB, abABababABaBAbaBAB⟩ of the trivial group. It is AC-trivial if AK(3) is (Proposition 1), and stably AC-trivial if AK(3) is (Proposition 2).
  - (abaB, babA) gives the presentation ⟨a,b | abaBabaBabaBaBABaBABaBABaBAB, abaabbaBaBAABBAB⟩ of Q8. It is simple homotopy equivalent to ⟨a,b | abaB, babA⟩, and Q\*\*-equivalent to it if AK(3) is stably AC-trivial.

### 7.4 Move-by-move tests [computed]

- **H and T** for S3 and SL(2,3): random sequences from Q8, SL(2,3), AK(2), Z/5, ⟨x,y | xyx=yxy, x³=y³⟩ and four random presentations. 428 moves were applied: invert 95, multiply 63, conjugate 61, Nielsen 87, permute 84, stabilize 38. **Zero violations**, consistent with the proofs.
- **K_avg** (S3), 108 moves without stabilization from Q8, AK(2) and Z/3: real violations under multiply (5), conjugate (6) and Nielsen (2) moves, all along the Q8 sequences.
  - No violation can occur along the AK(2) sequences: S3 is solvable, so K ≡ 1 on trivial-group presentations by Proposition 9(b). There, 11 values were not evaluated (some generator occurs more than 9 times).
  - None can occur along the rank-1 Z/3 sequences either: all labels of x are equal.
  - An earlier version of the test counted the not-evaluated values as changes. This was corrected before the final run, and the JSON separates `violations` from `not_evaluated`.
- **K_read** shows no violation with S3 (S3 is too small); see the S4 examples in Proposition 9(c).

### 7.5 k^G order dependence [computed]

See Proposition 9(c); `results/round24_deformation_kg.json`.

### 7.6 Barmak calibration [computed]

- Winding polynomials of Barmak's Q: 1 + 2Y⁻¹ − 2XY⁻¹ and −Y⁻¹ + 2XY⁻¹ − X²Y⁻¹, matching his Λ(Q).
- The Fox matrix entries equal his d₂ entries (1−y)(1−2(x−1)y⁻¹), (x−1)(1−2(x−1)y⁻¹), (x−1)²(1−y⁻¹), −(x−1)³y⁻¹.
- Fox matrices of torus\*AK(3) and torus\*std are recorded in the JSON; they are block diagonal with the integer AK(3) block, as Proposition 4 says.

### 7.7 Second check and Lean

- `round24_deformation_check.py` recomputed all 224 reported values (H, T, K_avg and the K_read identity). It also checked Proposition 4 directly: for every substitution pair built from AK(3) and AK(2), and every homomorphism to S3 (over Z), SL(2,3) (mod 3) and SL(2,5) (mod 5), the two Hom sets coincide and ρ(∂ψ(r_j)/∂x_i) = Σ_m A_{jm} ρ(∂w_m/∂x_i) holds as matrices. That is 4,014 further checks, **4,238 in total, 0 mismatches** (`results/round24_deformation_check.json`, `"all_agree": true`).
- Lean: `DeformationCocommutative.lean` (Proposition 6) and `DeformationFox.lean` (the Fox identities behind Propositions 4 and 7, plus `fox_reduce`: Fox derivatives are invariant under free reduction) compile with no `sorry` and no `native_decide`. `#print axioms` lists only propext, Classical.choice, Quot.sound.

### 7.8 Reproduction

```
cd /home/user/ac-conjecture-proof
nice -n 10 python3 experiments/round24_deformation_invariants.py results/round24_deformation_invariants.json   # ~3 min
nice -n 10 python3 experiments/round24_deformation_check.py results/round24_deformation_invariants.json > results/round24_deformation_check.json   # ~5 min; exit 0 iff all agree
nice -n 10 python3 experiments/round24_deformation_kg.py results/round24_deformation_kg.json                   # ~1 min
export PATH=$HOME/.elan/bin:$PATH; cd lean
lake env lean ACResearch/Round24/DeformationCocommutative.lean
lake env lean ACResearch/Round24/DeformationFox.lean
```

## 8. What remains open

1. **Whether any Q\*\*-invariant of finite presentations, for any group, is not a simple-homotopy invariant.** Equivalently: is the generalized AC conjecture false for some group? Barmak's pair is the natural first test. Is GE-type torsion shadowed by something non-abelian that survives stabilization?
2. Whether King's ideal Turaev–Viro invariants separate any two simple homotopy equivalent special polyhedra. They have never separated two with equal homology.
3. Whether Quinn/BQ mod-p invariants are π1-invariants in general, or only in the numerically generated examples (BM/Müller). If not, they could be evaluated on substitution pairs with χ ≤ 0, where BQ Cor 1.2 does not apply and multiplicativity is irrelevant.
4. Whether V_Z (Proposition 10) is stabilization-invariant for some non-trivial Z.

## 9. Leads for Round 25 (prioritized)

1. **King's ideal TV invariants on Fagan–McCammond's 7-vertex AK(3) fake surface** versus a 7-vertex special spine of the trivial group (e.g. one obtained from the AK(3) spine by known 3-deformations of AK(2)-type controls).
   - These are the only genuinely 3-deformation-invariant, non-multiplicative candidates.
   - Needs a Gröbner-basis system (Singular is not installed; installing it would need the environment owner's approval) or a dedicated implementation over F_p.
   - First calibrate on King's published examples.
2. **Barmak's pair at Q\*\* level.** It is the only known gap between Q\*-classes and simple homotopy type, so it is the test bed for any stable invariant.
   - By HAM [13, Thm 2.3] the pair is Q\*\*-equivalent to a pair with the same normal closure and relators congruent mod [N,N]. An explicit route: realize Suslin's elementary factorization of Evans' matrix ⊕ 1 in E₃(Z[Z²]) by relator moves on Q ∨ ⟨z|z⟩. Multiplying r_j by products of conjugates of r_l^{±1} realizes any E₃(ZG) row operation on relation-module images.
   - The remaining question is concrete and computable: can the explicit [N,N]-differences be removed by Q-moves, for example by bounded search with the repository's AC-search tools?
   - Read HM2 (JPAA 75 (1991)) first: it may already settle this modulo derived terms of N.
3. **Non-abelian torsion of free crossed modules.** Q-moves act on bases of the free crossed module ∂: C(R) → F by Peiffer-elementary changes. Barmak's GE obstruction is the abelianized, fixed-rank shadow.
   - Ask whether, after stabilization, crossed-module automorphisms over F that are trivial on C^{ab} = ZG^m are products of elementary basis changes. A negative answer is the natural candidate for a Q\*\*-invariant finer than simple homotopy type **[heuristic]**.
   - Caution (§1.2): by HM2 such an invariant must vanish modulo derived terms of N.
   - For substitution pairs the bases differ by ρ ↦ r(ρ). This is a quotient-type problem inside a crossed module rather than a group, so it is not covered by Proposition 5.
4. **Quinn/BQ so(3)₅ (mod p) invariants on substitution pairs with χ ≤ 0.** Example: ⟨a,b,c | ψ(r₁), ψ(r₂)⟩ built from AK(3) versus ⟨a,b,c | w₁, w₂⟩.
   - First settle whether these invariants factor through π1, using Müller's thesis (Frankfurt 2000) or by computing on a homotopy-inequivalent pair with equal π1.
   - Only if they do not factor through π1 is the computation (WRT-type colored Jones evaluations of a thickening, reduced mod p) worth doing.
5. Retrieve and verify Lisitsa's corrected JACA paper (doi 10.1016/j.jaca.2025.100041) to settle whether AK(3) remains the primary stable candidate (literature track).

## 10. References

- J. A. Barmak, *A counterexample to a strong version of the Andrews–Curtis conjecture*, arXiv 1806.11493; http://mate.dm.uba.ar/~jbarmak/andrewscurtisa.pdf.
- C. Hog-Angeloni, W. Metzler, A. Sieradski (eds.), *Two-dimensional homotopy and combinatorial group theory*, LMS LN 197, CUP 1993 (HAMS); in particular Hog-Angeloni–Metzler, *Geometric aspects of two-dimensional complexes*, 1–35, and *The Andrews–Curtis conjecture and its generalizations*, 365–380.
- P. Wright, *Group presentations and formal deformations*, Trans. AMS 208 (1975) 161–169.
- F. Quinn, *Handlebodies and 2-complexes*, LNM 1167 (1985) 245–259.
- I. Bobtcheva, F. Quinn, *The reduction of quantum invariants of 4-thickenings*, Fund. Math. 188 (2005) 21–43; arXiv math/0012212.
- I. Bobtcheva, M. G. Messia, *HKR-type invariants of 4-thickenings of 2-dimensional CW complexes*, AGT 3 (2003) 33–87; arXiv math/0206307.
- K. Müller, Dissertation, J. W. Goethe-Universität Frankfurt, 2000 (cited via Bobtcheva–Messia [14]; not read).
- M. Khovanov, V. Krushkal, J. Nicholson, *On the universal pairing for 2-complexes*, arXiv 2312.07429; Bull. LMS 57 (2025) 2838–2853.
- S. King, *Ideal Turaev–Viro invariants*, arXiv math/0509187; Habilitation, Jena 2007, https://users.fmi.uni-jena.de/~king/pub/Habilitation.pdf.
- I. Dynnikov, *On Zeeman's collapsibility conjecture for non-standard polyhedra*, arXiv 2608.23331.
- I. Bobtcheva, R. Piergallini, *On 4-dimensional 2-handlebodies and 3-manifolds*, JKTR 21 (2012) 1250110; A. Beliakova, I. Bobtcheva, M. De Renzi, R. Piergallini, arXiv 2312.15986; A. Beliakova, M. De Renzi, arXiv 2205.11385; A. Beliakova, M. De Renzi, Faes, arXiv 2512.15395.
- M. Lackenby, arXiv 2606.06122 (Theorem 1.3, via README).
- R. Gompf, *Killing the Akbulut–Kirby 4-sphere, with relevance to the Andrews–Curtis and Schoenflies problems*, Topology 30 (1991) 97–115.
- B. Fagan, J. McCammond, arXiv 2611.31420. L. Guyot, arXiv 1612.06912. S. V. Ivanov, arXiv 1606.08196. H. Kaden, arXiv 1012.2228. M. Bagherifard, arXiv 2109.13844; M. Bagherifard, E. Eftekhary, arXiv 2205.14706.
- A. Shehper et al., arXiv 2408.15332; A. Lisitsa, arXiv 2501.18601 and doi 10.1016/j.jaca.2025.100041 (not retrieved).
- S. Montgomery, *Hopf algebras and their actions on rings*, CBMS 82 (1993); R. Larson, M. Sweedler, Amer. J. Math. 91 (1969) 75–94; B. Kostant, *Graded manifolds, graded Lie theory, and prequantization*, LNM 570 (1977).
- P. Etingof, S. Gelaki, arXiv math/0202258 (Mosc. Math. J. 3 (2003) 37–43); N. Andruskiewitsch, P. Etingof, S. Gelaki, arXiv math/0008232; V. Ostrik, arXiv 1503.01492.
- M. Lustig, *Nielsen equivalence and simple-homotopy type*, Proc. LMS 62 (1991) 537–562.
- Parallel lineage (read-only): /home/user/ac-lineage-hopeful/research/research-n.md (Theorem N1, chirality invisible to Q\*\*-invariants), research-th05.md, research-th08.md (quotient obstructions and solvable normal subgroups).
