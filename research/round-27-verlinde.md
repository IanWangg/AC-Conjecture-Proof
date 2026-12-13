# Round 27 — verlinde: Hopf-algebra spine invariants are blind in Ver_p, in Ver_{p^n}, and in every symmetric tensor category of moderate growth (proved); in MN categories they equal #Hom(π₁P, K)·|H₁(P)|^{N₁}; explicit non-commutative examples in Ver₅ and Ver₇ computed two ways. No disproof

2026-12-13. Track `verlinde` (Round 27). Final version.

**Labels.** **[proved]** proof given here; **[Lean]** checked by Lean 4 + Mathlib (none this round); **[computed]** exact computation, with the reproduction command in §7; **[external]** published or posted result, with citation; **[conjectured]**, **[heuristic]**, **[open]**.

**Nothing in this report disproves the ordinary or the stable AC conjecture.** The main results are negative. They close the Hopf-algebraic (functorial, 4-dimensional) route of Round 26 §3 for every linear symmetric target of moderate growth. They also show that in the remaining MN cases the invariant only counts homomorphisms and reads |H₁|.

## Summary

1. **The invariant, explicitly (§1).** For a unimodular cocommutative Hopf algebra H in a symmetric monoidal category, w ↦ w_H is the homomorphism F_n → Coalg(H^{⊗n}, H) (convolution group) with x_i ↦ i-th projection. Then Z_H(P) = λ^{⊗n}∘(r_{1,H}⊗⋯⊗r_{n,H})∘Δ^{(n)}∘Λ^{⊗n}. Prop. 1.3 re-proves, move by move, invariance under all Q\*\*-moves (arbitrary conjugators, Aut(F_n), stabilization) from Bobtcheva's Prop. 3.7 identities [proved].
2. **Theorem A [proved].** In every *maximally nilpotent* (MN) pre-Tannakian category over an algebraically closed field — Vec and sVec in characteristic 0, **Ver_p for every p**, Ver₄ and others — every finite unimodular cocommutative Hopf algebra gives Z_H(P) = 1 on every balanced presentation P of the trivial group. The proof needs no structure theory. The sign is controlled by the identity (−1)^{N₁} = c_{Int,Int} (top 𝔪-adic degree versus self-braiding of the integral object), read off from ⟨x,y | y,x⟩. This also re-proves Round 26's Theorem 3.6 without Waterhouse or Masuoka.
3. **Theorem C [proved; standard identifications sketched].** In an MN category, for every balanced P,
   **Z_H(P) = #Hom(π₁(P), K) · det(E_P)^{N₁}**, where G = Spec H^∨, K ⊂ G(k) is the subgroup of k-points acting trivially on the cotangent object V = 𝔪_e/𝔪_e², and N₁ is the top degree of gr O(G)_e. Twisted contributions vanish by Fox's fundamental formula. **Prop. C.1 [proved, elementary]:** Round 24's twisted torsion sums satisfy T_{G,V}(P) = #Hom(π₁P, ker ρ_V)·det(E_P)^{dim V}, which explains every entry of the Round 24 table.
4. **Theorem B [proved, from external theorems].** Blindness holds for every finite unimodular cocommutative Hopf algebra in **every pre-Tannakian category of moderate growth**, in any characteristic. This includes **Ver_{p^n} and Ver_{p^∞}** (Benson–Etingof–Ostrik), every finite tensor category, and every Karoubian rigid symmetric category (with the trace condition) whose semisimplification has moderate growth. The route is semisimplification (Etingof–Ostrik), then Deligne in characteristic 0 or Coulembier–Etingof–Ostrik in characteristic p (fibre functor to Ver_p), then Theorem A. **Round 26's Conjecture 3.9 holds for all categories of moderate growth.**
5. **Computations [computed, two independent implementations, 230/230 values agree].** Explicit unimodular cocommutative Hopf algebras in Ver₅ and Ver₇ that do not come from Vec or sVec: **U(𝔰𝔩(L₂)) = U(L₃)**, which is non-commutative; S(L₃); S(L₅); the Harish-Chandra pairs S(L₃)⋊k[ℤ/2] and S(L₃)⋊k[ℤ/4]; and a supergroup Λ(L₄⊗k²)⋊k[ℤ/3] inside Ver₅. They are implemented through lifts to Rep_{F_p}(ℤ/p), with every Hopf axiom verified modulo negligible morphisms. Every algebra gives **1 on AK(3), P1, P2, C4, U₁₇, U₁₈ᵃ, R325 and all AC-trivial controls**, and the predicted non-trivial values on presentations of non-trivial groups, e.g. Z_{U(L₃)}(Q₈) = 4 in Ver₇. 100 random Q\*\*-move sequences and stabilizations show no failure.
6. **What is left of the Hopf route (§5).** Only categories whose Hopf algebras generate tensor subcategories of *non-moderate* growth (Deligne/oligomorphic interpolation categories), Karoubian categories in which nilpotent endomorphisms can have non-zero trace, non-reduced coefficient rings, and non-linear targets.

## 0. Conventions

- A presentation is a tuple of words; capitals are inverses. std = ⟨x,y | x,y⟩, AK(2) = (xxYYY, xyxYXY), AK(3) = (xxxYYYY, xyxYXY), P1 = (XyyxYYY, xYXXyxx), P2 = (XyyxYYY, xyXXyxx), C4 = (xxxxyXy, xyyyxYY), U₁₇ = (xxxyXYXy, xyyyyxYYY), U₁₈ᵃ = (xxxyXXy, xyyyyyyxYYY), U₁₈ᵇ = (xxxyy, xyyyyyyxYYYYY), R325 = (xxyXYXy, xyXyyXYYY), u066 = (XyyyxYYYY, XyxyyyXy), u102 = (XyyyxYYYY, XYxYYYXY) (the last two have Carreras certificates).
- E_P ∈ M_n(ℤ) is the exponent-sum matrix, (E_P)_{ji} = exponent sum of x_i in r_j. For a balanced presentation of the trivial group, det E_P = ±1.
- Q\*\*-moves: invert a relator; multiply a relator by another; conjugate a relator by an arbitrary element; permute relators; apply an automorphism of F_n; (de)stabilize ⟨X | R⟩ ↔ ⟨X, z | R, z⟩.
- *Pre-Tannakian category* (Coulembier, CEO): k-linear abelian rigid symmetric monoidal, bilinear ⊗, End(1) = k, objects of finite length. *Moderate growth*: the length of X^{⊗n} is at most a_X^n.
- Ver_p is the semisimplification of Rep_k(ℤ/p), with k of characteristic p. Its simple objects L₁ = 1, L₂, …, L_{p−1} are the images of the Jordan blocks J₁, …, J_{p−1}; J_p is projective and becomes 0. L_{p−1} is the odd line, so sVec ⊂ Ver_p; Ver₂ = Vec and Ver₃ = sVec.

## 1. The invariant

**Setting.** (C, ⊗, 1, c) is a symmetric monoidal category, k-linear with End(1) = k when scalars are meant. H is a *unimodular cocommutative Hopf algebra* in the sense of Bobtcheva (arXiv:2309.04830v3, Def. 3.5): a bialgebra (μ, η, Δ, ε) with c_{H,H}∘Δ = Δ, a two-sided integral form λ: H → 1 ((id⊗λ)Δ = ηλ = (λ⊗id)Δ), a two-sided integral element Λ: 1 → H (μ(Λ⊗id) = Λε = μ(id⊗Λ)), λ∘Λ = id₁, and antipode S.

**[external] Bobtcheva, Prop. 3.7.** For such H: S² = id; S∘Λ = Λ; λ∘S = λ; λ∘μ∘c_{H,H} = λ∘μ (trace property); Δ∘S = (S⊗S)∘Δ.

**Definition 1.1 (word maps).** For n ≥ 0, H^{⊗n} is a cocommutative Hopf algebra, factorwise via c. The set Coalg(H^{⊗n}, H) of coalgebra morphisms is a group under convolution f⋆g := μ∘(f⊗g)∘Δ_{H^{⊗n}}, with unit η∘ε and inverse S∘f **[proved, standard]**. Here f⋆g is a coalgebra map because H^{⊗n} is cocommutative; S∘f is one because Δ∘S = (S⊗S)∘Δ; and (S∘f)⋆f = μ(S⊗id)Δ_H∘f = ηε∘f. The projections p_i = ε^{⊗(i−1)}⊗id⊗ε^{⊗(n−i)} are coalgebra maps. Let w ↦ w_H be the unique homomorphism F_n → Coalg(H^{⊗n}, H) with x_i ↦ p_i.

Concretely, for w = x_{i_1}^{e_1}⋯x_{i_L}^{e_L},

  w_H = μ^{(L)} ∘ (S^{[e_1=−1]} ⊗ ⋯ ⊗ S^{[e_L=−1]}) ∘ σ_w ∘ (Δ^{(k_1)} ⊗ ⋯ ⊗ Δ^{(k_n)}),

where:
- k_i is the number of occurrences of x_i^{±1} in w;
- Δ^{(k)} is the iterated coproduct, with Δ^{(0)} = ε;
- σ_w is the symmetry isomorphism routing the copies of the i-th factor to the positions of the occurrences of x_i;
- μ^{(L)} multiplies in word order, with μ^{(0)} = η.

By cocommutativity the routing does not matter (Bobtcheva (a11)). **The symmetry enters only through σ_w and through Δ_{H^{⊗n}}; in a lift to Rep(ℤ/p) (§4) it is the plain flip.**

**Definition 1.2.** For P = ⟨x₁..x_n | r₁..r_m⟩ put W_P := (r_{1,H}⊗⋯⊗r_{m,H})∘Δ^{(m)}_{H^{⊗n}}: H^{⊗n} → H^{⊗m}. For m = n,

  **Z_H(P) := λ^{⊗n} ∘ W_P ∘ Λ^{⊗n} ∈ End_C(1).**

Normalization: Z_H(std) = λ(Λ)^n = 1. For C = Vec and H = kΓ (Λ = Σ_g g, λ = coefficient of e), Z_H(P) = #Hom(π₁(P), Γ) in k.

**Proposition 1.3 (Q\*\*-invariance) [proved].** Z_H(P) is unchanged by each of the following:
- (i) permuting relators;
- (ii) r_j ↦ r_j^{−1};
- (iii) r_j ↦ w r_j w^{−1} for any w ∈ F_n;
- (iv) r_i ↦ r_i r_j (i ≠ j);
- (v) any automorphism of F_n applied to all relators;
- (vi) stabilization ⟨X | R⟩ ↦ ⟨X, z | R, z⟩;
- (vii) free reduction.

Hence Z_H is an invariant of Q\*\*-classes, i.e. of 3-deformation types. This is also a consequence of Bobtcheva's Theorem A.

*Proof.* We use Sweedler notation, which is legitimate in a symmetric monoidal category: each line is an identity of string diagrams using only the listed axioms. Let x := Λ^{⊗n}. The r_{j,H} are coalgebra maps and H^{⊗n} is cocommutative, so the legs of Δ^{(n)}x may be regrouped freely.
- (i) W_{σP} = σ∘W_P for the corresponding symmetry σ (cocommutativity and naturality of c), and λ^{⊗n}∘σ = λ^{⊗n}.
- (ii) (r^{−1})_H = S∘r_H and λ∘S = λ.
- (iii) (w r w^{−1})_H = w_H ⋆ r_H ⋆ (S∘w_H). With a := w_H(x_{(1)}) and b := r_H(x_{(2)}):
  - λ(a_{(1)} b S(a_{(2)})) = λ(S(a_{(2)}) a_{(1)} b) by the trace property;
  - = λ(S(a_{(1)}) a_{(2)} b) by cocommutativity;
  - = ε(a)λ(b) by the antipode axiom;
  - and ε∘w_H = ε.
- (iv) λ(r_i(x_{(1)}) r_j(x_{(2)})) λ(r_j(x_{(3)})) = λ(r_i(x_{(1)}) b_{(1)}) λ(b_{(2)}) with b := r_j(x_{(2)}). By (id⊗λ)Δ = ηλ this is λ(r_i(x_{(1)})) λ(r_j(x_{(2)})).
- (v) For an endomorphism α of F_n, α_H := (α(x₁)_H⊗⋯⊗α(x_n)_H)∘Δ^{(n)} is a coalgebra endomorphism of H^{⊗n}, and α(w)_H = w_H∘α_H. Both sides are homomorphisms in w, because precomposition with a coalgebra map preserves convolution, and they agree on generators. So Z(αP) = λ^{⊗n}W_Pα_HΛ^{⊗n}. For the Nielsen generators α_HΛ^{⊗n} = Λ^{⊗n}:
  - for x₁ ↦ x₁x₂, α_H(a⊗b) = a b_{(1)}⊗b_{(2)}, and Λb_{(1)}⊗b_{(2)} = Λ⊗b;
  - for x₁ ↦ x₁^{−1}, α_H = S⊗id, and SΛ = Λ;
  - permutations are symmetries.
- (vi) The new relator contributes λ(Λ) = 1. The old relators do not involve z, so the new leg is contracted with ε.
- (vii) w ↦ w_H is defined on F_n. ∎

So (iii) and (iv) together give every move r_i ↦ r_i w r_j^{±1} w^{−1}.

**Dual description.** Now let C be pre-Tannakian over k = k̄ and H ∈ C finite. Put O := H^∨ with the dual Hopf structure; O is commutative. δ := λ^∨: 1 → O is an integral of O (m(f⊗δ) = ε(f)δ), and ∫ := Λ^∨: O → 1. The object of integrals Int(O) = Ann_O(I), I = ker ε, is invertible **[external: Takeuchi, J. Pure Appl. Algebra 138 (1999) 59–82; Bespalov–Kerler–Lyubashenko–Turaev, J. Pure Appl. Algebra 148 (2000) 113–164]**, so Int(O) = δ(1) ≅ 1. G = Spec O is the group functor R ↦ Alg(O, R) on commutative algebras in Ind C, and G(k) := Alg(O, 1) is an ordinary finite group. For a presentation P, ρ_P: G^n → G^n, g ↦ (r_j(g))_j, is represented by an algebra map ρ_P^*: O^{⊗n} → O^{⊗n}.

**Lemma 1.4 [proved].** W_P^∨ = ρ_P^*. Hence **Z_H(P) = ∫^{⊗n}(ρ_P^*(δ^{⊗n}))**.

*Proof.* Transposition identifies Coalg(H^{⊗n}, H) with Alg(O, O^{⊗n}) = G(O^{⊗n}), and convolution with the group law of G. The projection p_i corresponds to the universal point pr_i. So (r_{j,H})^∨ = r_j(pr₁..pr_n) = (ρ_P)_j^*, and W_P^∨ = μ^{(n)}∘⊗_j(ρ_P)_j^* = ρ_P^*. With the other convention for (X⊗Y)^∨ one gets ρ^*_{P^{rev}}, where P^{rev} reverses every relator. P^{rev} has the same exponent matrix and presents the opposite group, so nothing below depends on the convention. ∎

## 2. Theorem A: blindness in MN categories

**Definition [external: Coulembier, *Commutative algebra in tensor categories*, arXiv:2306.09727, §3.2].** C is *maximally nilpotent* (MN) if (MN1) Sym L is finite for every simple L ≇ 1, and (MN2) for every non-split 1 ↪ X some α^n: 1 → Sym^n X vanishes. For semisimple C, (MN2) is vacuous. By Prop. 3.2.2 there, C is MN iff R(A) ⊂ Nil(A) for every commutative algebra A, where A/R(A) is the largest quotient algebra of A lying in Vec.

**[external] MN examples.**
- Vec and sVec in characteristic 0.
- Ver_p for every p, because S^N(L_i) = 0 for N > p − i and i ≥ 2 (Venkatesh, IMRN 2016, quoted as Lemma 2.20 in arXiv:1909.11240).
- Ver₄ (Coulembier, Ex. 3.2.4).
- Ver_{2^∞} and Ver₉ (Coulembier–Etingof–Ostrik, Adv. Math. 457 (2024) 109935).

**[computed]** Independent re-check for p = 5, 7: S^{p−i+1}(J_i) is projective for 2 ≤ i ≤ p − 1 (table in `results/round27_verlinde_run.txt` §1). Since p − i + 1 < p, S^{p−i+1}(J_i) is a direct summand of J_i^{⊗(p−i+1)} (image of the symmetrizer), so its image S^{p−i+1}(L_i) in Ver_p is 0, and hence S^N(L_i) = 0 for all N > p − i.

**Theorem A [proved].** Let C be an MN pre-Tannakian category over an algebraically closed field k, and H ∈ C a cocommutative Hopf algebra with a two-sided integral Λ: 1 → H and a two-sided integral form λ: H → 1, λΛ = 1. Then for every balanced presentation P of the trivial group, ρ_P^*(δ^{⊗n}) = δ^{⊗n}, and therefore **Z_H(P) = 1**.

*Proof.*

*Step 1 (the fibre is the reduced point).* X_P := ρ_P^{−1}(e) is represented by O^{⊗n}/J, where J is the ideal generated by ρ_P^*(I_n) and I_n = ker ε^{⊗n}. For every R, X_P(R) = {g ∈ G(R)^n : r_j(g) = e for all j} = {e}: each x_i is a product of conjugates of the r_j^{±1} in F_n, and G(R) is a group. Yoneda (applied to R = O^{⊗n}/J) gives J = I_n.

*Step 2 (integrals go to integrals).* For h ⊂ I_n, ρ^*(h)·ρ^*(δ^{⊗n}) = ρ^*(hδ^{⊗n}) = 0. So ρ^*∘δ^{⊗n} factors through Ann(J) = Ann(I_n) = Int(O^{⊗n}). This object is invertible, hence simple, and contains δ^{⊗n}(1) ≠ 0. So ρ^*∘δ^{⊗n} = c(P)·δ^{⊗n} for a scalar c(P), and Z_H(P) = c(P)(λΛ)^n = c(P) by Lemma 1.4.

*Step 3 (the local factor at e; the only use of MN).*
- Points. For g ∈ G(k) let I_g = ker g. By MN every prime ideal of O contains R(O) (Coulembier, Prop. 3.2.2(b) and Thm 5.3.1), so Spec O = Spec(O/R(O)), and O/R(O) is a finite-dimensional commutative k-algebra. Hence Spec O = {I_g : g ∈ G(k)}: all primes are maximal and pairwise comaximal.
- Nilradical. Nil(O) = ∩_g I_g (Coulembier, Lemma 2.2.5), and it is nilpotent (a finitely generated nil ideal, Lemma 2.2.4).
- Stable powers. Put J_g := I_g^M for M large (descending chains of subobjects stabilize). Then J_g = J_g² and J_g + J_h = O for g ≠ h.
- They intersect to 0. For comaximal ideals (I∩I′) = (I∩I′)(I+I′) ⊂ II′, so by induction K := ∩_g J_g = Π_g J_g. Then K = K², and K ⊂ Nil(O) is nilpotent, so K = 0.
- Splitting. With J′ := ∩_{g≠e} J_g we have J_e + J′ = O and J_e ∩ J′ = 0, so O = O_e × O′ with O_e := O/J_e (Chinese remainder theorem: the map O → O/J_e × O/J′ is injective, and surjective because J′ maps onto O/J_e and J_e onto O/J′). The augmentation ideal 𝔪_e = I/J_e of O_e is nilpotent.
- Hopf ideal. J_e is a Hopf ideal: Δ(I^{2M}) ⊂ Σ_{a+b=2M} I^a⊗I^b ⊂ I^M⊗O + O⊗I^M, and I^{2M} = I^M. The same holds for O^{⊗n}, whose factor at e is O_e^{⊗n}.
- Restriction. Since (1 − e_e)δ = ε(1 − e_e)δ = 0, δ^{⊗n} lies in O_e^{⊗n}. By Step 1 the idempotent e_e^{⊗n} is fixed by ρ^*: ρ^*(e_e^{⊗n}) = Σ_{ψ ∈ X_P(k)} e_ψ = e_e^{⊗n}. So ρ^* restricts to a local endomorphism ρ_e^* of O_e^{⊗n}, with ρ_e^*(δ^{⊗n}) = c(P)δ^{⊗n}.

*Step 4 (only the associated graded acts on the socle).* Let 𝔪 be the augmentation ideal of O_e^{⊗n} and N maximal with 𝔪^N ≠ 0. Then 𝔪^N ⊂ Ann(𝔪) = Int(O^{⊗n}), so 𝔪^N = δ^{⊗n}(1). ρ_e^* preserves the 𝔪-adic filtration and acts on 𝔪^N = gr_N through gr(ρ_e^*).
- The 𝔪_e-adic filtration of O_e is a Hopf filtration, so gr(O_e) is a connected graded commutative Hopf algebra generated by its primitive degree-1 part V := 𝔪_e/𝔪_e². Thus gr(O_e) = S(V)/K for a graded Hopf ideal K.
- By biexactness of ⊗, gr(O_e^{⊗n}) = gr(O_e)^{⊗n} = S(V⊗kⁿ)/K^{(n)}, where K^{(n)} = Σ_i S(V)^{⊗(i−1)}⊗K⊗S(V)^{⊗(n−i)}.
- N = nN₁, where N₁ is the top degree of gr(O_e), and gr_{N₁}(O_e) = 𝔪_e^{N₁} = Int(O) ≅ 1.

*Step 5 (the top degree carries a character of GL_n).*
- For M ∈ M_n(k) let Φ_M be the algebra endomorphism of S(V⊗kⁿ) induced by id_V⊗M. On the j-th tensor factor, Φ_M = (⊗_i σ_{M_{ij}})∘Δ^{(n)}, with σ_t the grading scalar (t^d on degree d).
- K is a graded Hopf ideal, so Φ_M(K^{(n)}) ⊂ K^{(n)}, Φ_M acts on gr(O_e)^{⊗n}, and Φ_{MM′} = Φ_MΦ_{M′}.
- gr(ρ_e^*) = Φ_{E^T}. Both are algebra maps on an algebra generated in degree 1, and they agree in degree 1: r_j^*(v) ≡ Σ_i (E_P)_{ji} v^{(i)} modulo 𝔪², since Δ(v) ≡ v⊗1 + 1⊗v and S(v) ≡ −v.
- On the invertible top object gr_N = Int(O)^{⊗n}, Φ_M acts by a scalar χ(M), polynomial in the entries of M and multiplicative. Hence χ = det^a on GL_n(k): χ is trivial on the perfect group SL_n(k), and t ↦ χ(diag(t,1,…,1)) is a multiplicative polynomial, i.e. t^a. By Zariski density, χ = det^a on all of M_n(k).
- The torus acts on the top by Φ_{diag(t)} = Π_i t_i^{N₁}, so a = N₁.
- Therefore **c(P) = det(E_P)^{N₁}**.

*Step 6 (the parity comes from the symmetry).* Take n = 2 and the swap matrix s. Φ_s is the symmetry of gr(O_e)⊗gr(O_e) (both are algebra maps that swap the degree-1 parts). So Φ_s acts on the top Int(O)⊗Int(O) by c_{Int,Int} = c_{1,1} = id, using Int(O) ≅ 1 (unimodularity). Hence (−1)^{N₁} = χ(s) = 1. Independently: for ⟨x | x^{−1}⟩, E = (−1) and c = (−1)^{N₁}, while c = λ(SΛ) = 1 by λ∘S = λ. For a balanced presentation of the trivial group det E_P = ±1, so c(P) = (±1)^{N₁} = 1. ∎

**Remarks.**
1. Steps 4–6 replace the structure theorems used for Round 26's Theorem 3.6 (Waterhouse, Masuoka); Theorem 3.6 is the case C = Vec, sVec. The sign mechanism is categorical: without unimodularity the same computation gives **(−1)^{N₁} = c_{Int,Int}**. For a supergroup this says dim W is odd iff the integral is odd. In Ver_p, S(L_i) has top degree p − i and top object L_{p−1}^{⊗(p−i)}, which is the unit iff i is odd. **[computed]** Accordingly S(L₂) in Ver₅ admits no normalized integral pair (`results/round27_verlinde_run.txt` §2).
2. Steps 1–2 and 4–6 hold in every pre-Tannakian category. MN is used only to split off the local factor at e (Step 3).

**Corollary A′ (connected group schemes) [proved].** If C is MN and G is connected (O = O_e local), then for **every** balanced presentation P, Z_H(P) = det(E_P)^{N₁}. This equals |H₁(P)|^{N₁} in k (N₁ is even), and 0 if H₁(P) is infinite. *Proof:* Steps 4–5 do not use Step 1. ∎

### 2.1 Theorem C: the closed formula in MN categories

**Proposition C.1 [proved, elementary].** Let G be a finite group, R a commutative ring and ρ_V: G → SL_d(R). Round 24's twisted torsion sum T_{G,V}(P) = Σ_{φ ∈ Hom(π₁P, G)} det(ρ_Vφ(∂r_j/∂x_i))_{j,i} then satisfies

  T_{G,V}(P) = #Hom(π₁(P), ker ρ_V) · det(E_P)^d.

*Proof.* Let D_φ be the nd × nd block matrix (ρ_Vφ(∂r_j/∂x_i)). Fox's fundamental formula w − 1 = Σ_i (∂w/∂x_i)(x_i − 1) in ℤ[F_n], mapped through ρ_Vφ (with ρ_Vφ(r_j) = 1), gives Σ_i D_{ji}(ρ_Vφ(x_i) − 1) = 0 for every j. So D_φ·c = 0 for the nd × d matrix c = (ρ_Vφ(x_i) − 1)_i.
- If φ(π₁) ⊄ ker ρ_V, then c ≠ 0, and det(D_φ)·c = adj(D_φ)D_φc = 0. Hence det D_φ annihilates a non-zero entry of c. Over a domain, such as ℤ or F_p (the cases used in Round 24), this forces det D_φ = 0.
- If φ(π₁) ⊂ ker ρ_V, every prefix acts trivially and D_φ = E_P⊗I_d. ∎

All entries of the Round 24 table (research/round-24-deformation.md §7.2) are of this form for faithful ρ_V. For example T_{S₃,std²}(Q₈) = 256 = 4⁴, T_{SL(2,3),F₃²}(SL(2,3)-pres.) = (−3)² ≡ 0 (mod 3), and T_{SL(2,5),F₅²}(ℤ/5) = 25 ≡ 0 (mod 5).

**Theorem C [proved; the identifications in (b) are standard and only sketched].** Let C be MN, H ∈ C finite unimodular cocommutative, G = Spec H^∨, V = 𝔪_e/𝔪_e² ∈ C and N₁ the top degree of gr(O_e). Let K ⊂ G(k) be the subgroup acting trivially on V by conjugation. Then for every balanced presentation P,

  **Z_H(P) = #Hom(π₁(P), K) · det(E_P)^{N₁}.**

*Proof.*
- (a) By Step 3 applied to G^n, O^{⊗n} = Π_{ψ ∈ G(k)^n} O_ψ, and ρ^*(e_e^{⊗n}) = Σ_{φ ∈ X_P(k)} e_φ with X_P(k) = Hom(π₁P, G(k)). So Z_H(P) = Σ_φ ∫^{⊗n}(e_φ ρ^*(δ^{⊗n})).
- (b) Translation by φ is an algebra isomorphism τ_φ: O_φ → O_e^{⊗n}, and ∫^{⊗n} is translation invariant (it is a cointegral). The composite ψ_φ := τ_φ∘e_φ∘ρ^*|_{O_e^{⊗n}} is a local algebra endomorphism of O_e^{⊗n}. It acts on the socle δ^{⊗n}(1) by the scalar χ_φ by which gr(ψ_φ) acts on the top degree. gr(ψ_φ) is the algebra map determined by its linear part, which is the transpose of the twisted Fox Jacobian D_φ = (Ad∘φ(∂r_j/∂x_i)) on 𝔤^n, 𝔤 = V^∨. Hence Z_H(P) = Σ_φ χ_φ.
- (c) If φ(π₁) ⊄ K, D_φ is not injective, as in Prop. C.1. So the linear part of gr(ψ_φ) maps U := V⊗kⁿ into a proper subobject U′, and gr(ψ_φ)(gr_N) lies in the image of S^N(U′). That image is 0, by the following argument.
  - Choose a non-zero ξ: U → L vanishing on U′, with L simple.
  - D_ξ := (id⊗ξ∘pr₁)∘Δ is a degree −1 derivation of the graded Hopf algebra A = gr(O_e)^{⊗n} that kills U′, hence kills the image of S^N(U′).
  - D_ξ is non-zero on the top A_N = Int(A): the copairing Δ(δ_A) of a finite Hopf algebra is non-degenerate (Frobenius property, Larson–Sweedler/BKLT), so (id⊗ξ)Δ(δ_A) ≠ 0.
  - A_N is simple, so D_ξ is injective on A_N, and the image of S^N(U′) in A_N is 0.
  - So χ_φ = 0.
- (d) If φ(π₁) ⊂ K, every prefix acts trivially on V. The linear part is then id_V⊗E^T, gr(ψ_φ) = Φ_{E^T}, and χ_φ = det(E_P)^{N₁} by Step 5. ∎

Consequences:
- **In MN categories the Hopf spine invariants are exactly "homomorphism counts into a finite group K, times |H₁|^{N₁}".** They see only Hom(π₁, finite group) and H₁. On a balanced presentation of the trivial group they are 1, and on a presentation of a perfect group they equal #Hom(π₁, K). For example SL(2,5) gives 1 for every connected example below.
- **[computed]** The formula is confirmed exactly for all algebras of §4 on all 23 test presentations, including S(L₃)⋊k[ℤ/4] in Ver₅ with K = ℤ/2 (`results/round27_verlinde_twisted.txt`). A random search of 800 presentations found no non-zero twisted term, as (c) predicts.

## 3. Theorem B: blindness for every symmetric tensor category of moderate growth

**Theorem B [proved, modulo the cited external theorems].** Let k be algebraically closed and let C be a k-linear Karoubian rigid symmetric monoidal category such that:
- Hom spaces are finite-dimensional and End(1) = k;
- the trace of every nilpotent endomorphism is zero (this holds in every abelian, e.g. pre-Tannakian, category);
- the semisimplification C̄ = C/𝒩 has moderate growth (this holds whenever C is pre-Tannakian of moderate growth).

Then every unimodular cocommutative Hopf algebra H in C satisfies Z_H(P) = 1 for every balanced presentation P of the trivial group.

*Proof.*
1. **[external: Etingof–Ostrik, arXiv:1801.04409, Thm 2.6, Rem. 2.8–2.9]** The negligible morphisms form a tensor ideal 𝒩, and C̄ = C/𝒩 is a semisimple symmetric tensor category whose simple objects are the indecomposables of non-zero dimension. The quotient functor S: C → C̄ is k-linear and symmetric monoidal. Symmetric categories carry the canonical spherical structure. Condition (1) of Thm 2.6 is our hypothesis on traces, automatic for abelian C by additivity of traces.
2. S(H) is a unimodular cocommutative Hopf algebra in C̄ (all axioms are equations between morphisms), with S(λ)S(Λ) = id₁. End(1) contains no non-zero negligible morphism (tr(id₁) = 1), so S is the identity on End(1) = k, and Z_H(P) = Z_{S(H)}(P).
3. If C is pre-Tannakian of moderate growth, so is C̄: the length of S(X)^{⊗n} is the number of indecomposable summands of X^{⊗n} of non-zero dimension, which is at most the length of X^{⊗n}.
4. C̄ is a semisimple pre-Tannakian category of moderate growth. In characteristic 0 it admits a tensor functor F to sVec **[external: Deligne, Mosc. Math. J. 2 (2002) 227–248]**. In characteristic p it admits a tensor functor F to Ver_p **[external: Coulembier–Etingof–Ostrik, arXiv:2107.02372: "any semisimple pre-Tannakian category of moderate growth has a fiber functor to Ver_p"]**.
5. F(S(H)) is a finite unimodular cocommutative Hopf algebra in the MN category sVec or Ver_p, and Z_H(P) = Z_{F(S(H))}(P) = 1 by Theorem A. ∎

**Corollary B.1 [proved from B].** The spine invariants of all finite unimodular cocommutative Hopf algebras are 1 on every balanced presentation of the trivial group in each of the following:
- Ver_p (p ≥ 5);
- **Ver_{p^n}** and Ver_{p^∞} (Benson–Etingof–Ostrik; finite tensor categories have moderate growth, since length ≤ FPdim);
- every finite tensor category;
- Rep of every affine (super)group scheme of finite type;
- tilting-module categories of reductive groups;
- every Frobenius-exact category of moderate growth.

In particular, **Round 26's Conjecture 3.9 is proved for every symmetric tensor category of moderate growth.** Theorem C applies after the functor F∘S, so in all of these categories the invariant has the form #Hom(π₁P, K)·det(E_P)^{N₁}.

**Remark B.2.** Theorem B never needs a fibre functor on C itself. Ver_{p^n} (n ≥ 2) is not Frobenius exact and has no fibre functor to Ver_p; its semisimplification does.

## 4. Explicit Hopf algebras in Ver₅ and Ver₇, and computations

### 4.1 The lift model

**Lemma 4.1 (negligibility test) [proved].** For a ℤ/p-module X over F_p with t = g − 1, put K_i(X) := ker t ∩ im t^{i−1} = t^{i−1}(ker t^i). An equivariant f: X → Y is negligible iff f(K_i(X)) ⊂ K_{i+1}(Y) for i = 1, …, p − 1.

*Proof.*
- M_i(X) := K_i(X)/K_{i+1}(X) is an additive functor, with M_i(J_j) = k for j = i (the socle) and 0 otherwise.
- For f ∈ End(J_i) = k[t]/(t^i), M_i(f) is the constant term of f.
- The negligible morphisms between indecomposables are: all maps J_i → J_j for i ≠ j (a composite J_i → J_j → J_i is nilpotent, since J_i is not a summand of J_j); all maps to or from J_p (any endomorphism of J_p has trace p·a₀ = 0); and the radical (t) of End(J_i) for i < p (tr(id_{J_i}) = i ≠ 0).
- 𝒩 is an ideal, so f is negligible iff all its components are, iff M_i(f) = 0 for every i < p. ∎

**Lemma 4.2 (lifts) [proved].** Let H̃ be a ℤ/p-module with equivariant maps μ̃, η̃, Δ̃, ε̃, S̃, Λ̃, λ̃ whose images in Ver_p = Rep(ℤ/p)/𝒩 satisfy the axioms of §1, i.e. every axiom holds modulo negligible maps. Then H := S(H̃) is a unimodular cocommutative Hopf algebra in Ver_p. The scalar Z̃(P) ∈ End(J₁) = F_p, computed from the lifts by the same formula in Rep(ℤ/p), with the flip as symmetry, equals Z_H(P) exactly. Indeed, the semisimplification functor is symmetric monoidal and full, and 𝒩(J₁, J₁) = 0. Moreover the projective summands (chains of length p) can be removed: if ι, π are the coordinate inclusion and projection onto the non-projective chains, then ιπ ≡ id mod 𝒩, so the "minimal lift" πμ̃(ι⊗ι), … lifts the same Ver_p morphisms.

### 4.2 The examples

All structure maps are F_p-linear and ℤ/p-equivariant, checked exactly. All Hopf axioms are checked modulo 𝒩 with Lemma 4.1: associativity, coassociativity, unit, counit, bialgebra compatibility, ε∘μ, Δ∘η, ε∘η, both antipode identities, cocommutativity, and both integral and both cointegral identities with λΛ = 1. The integrals are obtained by solving the integral equations modulo 𝒩; the solution space modulo 𝒩 is 1-dimensional in every case.

| Hopf algebra H | object in Ver_p (gr) | FPdim | lift: big / minimal | commutative | N₁ | K |
|---|---|---|---|---|---|---|
| S(L₃), Ver₅ | 1 ⊕ L₃ ⊕ 1 | 2+φ ≈ 3.618 | 10 / 5 | yes | 2 | 1 |
| **U(𝔰𝔩(L₂)) = U(L₃)**, Ver₅ | 1 ⊕ L₃ ⊕ 1 (PBW) | 3.618 | 10 / 5 | **no** | 2 | 1 |
| S(L₃)⋊k[ℤ/2], Ver₅ (ℤ/2 acts by −1) | (1 ⊕ L₃ ⊕ 1)⊗k² | 7.236 | 20 / 10 | no | 2 | 1 |
| S(L₃)⋊k[ℤ/4], Ver₅ (generator acts by −1) | (1 ⊕ L₃ ⊕ 1)⊗k⁴ | 14.47 | 40 / 20 | no | 2 | ℤ/2 |
| Λ(L₄⊗k²)⋊k[ℤ/3], Ver₅ (supergroup; ℤ/3 rotates k²) | (1 ⊕ L₄⊗k² ⊕ 1)⊗k³ | 12 | 135 / 30 | no | 2 | 1 |
| S(L₃), Ver₇ | 1 ⊕ L₃ ⊕ (1⊕L₅) ⊕ L₃ ⊕ 1 | ≈ 9.296 | 35 / 14 | yes | 4 | 1 |
| **U(𝔰𝔩(L₂)) = U(L₃)**, Ver₇ | same (PBW) | 9.296 | 35 / 14 | **no** | 4 | 1 |
| S(L₃)⋊k[ℤ/2], Ver₇ | ⊗k² | 18.59 | 70 / 28 | no | 4 | 1 |
| S(L₅), Ver₇ | 1 ⊕ L₅ ⊕ 1 | ≈ 3.802 | 7 / 7 | yes | 2 | 1 |
| S(L₂), Ver₅ (control) | 1 ⊕ L₂ ⊕ L₃ ⊕ L₄ | — | 10 / 10 | yes | 3 | **not unimodular** (top L₄ is odd) |

Here φ = 2cos(π/5) and FPdim L₂ = 2cos(π/7) in Ver₇.

**Construction of U(𝔰𝔩(L₂)).** In Rep(ℤ/p), End(J₂) = J₁ ⊕ J₃, and 𝔰𝔩₂ = J₃ with g = Ad(u), u = (1 1; 0 1): e ↦ e, h ↦ h − 2e, f ↦ f + h − e. Its image L₃ = 𝔰𝔩(L₂) ⊂ End(L₂) is a Lie algebra in Ver_p in the strong sense (Venkatesh, Prop. 5.6), so U(L₃) satisfies PBW **[external: Etingof, Adv. Math. 327 (2018); Venkatesh, Prop. 5.18]** and is finite: gr U(L₃) = S(L₃).
- The lift is H̃ = ⊕_{k ≤ p−3} sym(S^k J₃) ⊂ U(𝔰𝔩₂) (symmetrization is defined since k < p).
- Left multiplication L̃_y by a generator y is computed in U(𝔰𝔩₂) and followed by deleting the sym(S^{p−2}J₃)-component. S^{p−2}(J₃) is projective [computed], so this is a negligible change.
- μ̃(sym(y₁⋯y_k) ⊗ b) = (1/k!)Σ_σ L̃_{y_σ1}⋯L̃_{y_σk}(b).
- Δ̃, ε̃ and S̃ = (−1)^{deg} are those of S(𝔰𝔩₂), transported by sym; they are exact.

All axioms then hold modulo 𝒩 [computed], and **μ − μ∘c is not negligible**: U(L₃) is a genuinely non-commutative cocommutative Hopf algebra of Ver_p. These are the "Lie algebras / restricted enveloping algebras in Ver_p" of the mandate. None of these algebras comes from Vec or sVec: Ver_p has no fibre functor to sVec for p ≥ 5. They are group schemes *internal to Ver_p* (Venkatesh's Harish-Chandra pairs (G₀, 𝔤), G₀ = 1, ℤ/2, ℤ/4, ℤ/3), and Theorems A and C cover them uniformly.

### 4.3 Values [computed]

**Balanced presentations of the trivial group.** For std, AK(2), AK(3), AK(3) with r₁ inverted, **P1, P2, C4, U₁₇, U₁₈ᵃ**, U₁₈ᵇ, **R325**, u066 and u102, every algebra in the table gives **Z = 1**, as do kS₃, kA₄ and kSL(2,3). This is 13 presentations × 12 algebras.

**Presentations of non-trivial groups (controls).**

| P | det E | Ver₅: S(L₃), U(L₃), S(L₃)⋊ℤ/2, Λ(L₄⊗k²)⋊ℤ/3 | Ver₅: S(L₃)⋊ℤ/4 | Ver₇: S(L₃), U(L₃), S(L₃)⋊ℤ/2 | Ver₇: S(L₅) | kS₃ | kA₄ | kSL(2,3) |
|---|---|---|---|---|---|---|---|---|
| ℤ/2 = ⟨x\|x²⟩ | 2 | 4 | 3 | 2 | 4 | 4 | 4 | 2 |
| ℤ/3 | 3 | 4 | 4 | 4 | 2 | 3 | 9 | 9 |
| ℤ/5 | 5 | 0 | 0 | 2 | 4 | 1 | 1 | 1 |
| ℤ/2∗ℤ/3 = ⟨x,y\|x²,y³⟩ | 6 | 1 | 2 | 1 | 1 | 12 | 36 | 18 |
| Q₈ = (xyxY, yxyX) | 4 | 1 | 4 | **4** | 2 | 10 | 16 | 28 |
| SL(2,3) = ((xy)²x⁻³, x³y⁻³) | −3 | 4 | 4 | 4 | 2 | 3 | 33 | 33 |
| SL(2,5) = ((xy)²x⁻³, x³y⁻⁵) | −1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| ⟨xyx=yxy, x³=y³⟩ | 0 | 0 | 0 | 0 | 0 | 6 | 36 | 72 |
| ⟨x,y\|x,x⟩ | 0 | 0 | 0 | 0 | 0 | 6 | 12 | 24 |
| ⟨x,y\|[x,y],[x,y]⟩ | 0 | 0 | 0 | 0 | 0 | 18 | 48 | 168 |

Every Ver_p value equals #Hom(π₁, K)·det(E)^{N₁} mod p (Theorem C), and every kΓ value equals the brute-force Hom count. The kS₃ values agree with Round 24's table (Q₈: 10, SL(2,3): 3).

### 4.4 Checks [computed]

- **Negative controls** for Lemma 4.1:
  - id_H is not negligible, while t = g − 1 is;
  - adding x⊗Λ − Λ⊗x on L₃ to Δ destroys cocommutativity;
  - adding ε⊗ε·1 to μ destroys the unit axiom;
  - S(L₂) in Ver₅ has no normalized integral pair.
- **Random Q\*\*-moves.** 100 random sequences of 3–6 moves (inversion, multiplication by another relator or its inverse, conjugation by random words of length ≤ 3, Nielsen automorphisms, permutations), on Q₈, SL(2,3), ℤ/2∗ℤ/3, AK(3) and ⟨xyx=yxy, x³=y³⟩. They were run for U(L₃) in Ver₇ and Ver₅, S(L₃)⋊ℤ/2 in Ver₇, the supergroup in Ver₅, and kS₃. **0 failures**.
- **Stabilization.** For U(L₃) (Ver₇), S(L₃)⋊ℤ/2 (Ver₅) and kS₃, Z(r₁, r₂) = Z(r₁z, r₂, z) = Z(z r₂ z⁻¹, zx, r₁) on AK(3), Q₈ and ℤ/2∗ℤ/3 (n = 3).
- **Implementation 2** (`experiments/round27_verlinde_check.py`, standalone) compares **230 values; all agree**. It differs from implementation 1 in:
  - U(𝔰𝔩₂) arithmetic by generic rewriting;
  - big lifts without Jordan form or removal of projectives;
  - for p = 5, a *different* lift of the product of U(L₃) (direct product in U(𝔰𝔩₂), then projection);
  - integrals found with the *definition* of negligibility (tr(fψ) = 0 for all ψ ∈ End_{ℤ/p}(H̃));
  - O-side evaluation in float64 with exact reduction;
  - independent predictions: brute-force Hom counts, det(E)^{N₁} and twisted Fox sums.

## 5. What remains open

1. **Non-moderate growth.** Theorem B needs the tensor subcategory generated by H (after semisimplification) to have moderate growth. Open: does a pre-Tannakian category contain a *finite* unimodular cocommutative Hopf algebra whose tensor subcategory has super-exponential growth? Candidates: Deligne's Rep(S_t), Rep(GL_t), Rep(O_t) for generic t, and oligomorphic categories (Harman–Snowden). These are not MN: Sym of the standard object is infinite. Commutative algebras there can have points that are not k-points (e.g. the "t-point set" k^{[t]} has no invariant point). Step 3 of Theorem A — and with it Theorems A and C — can then fail, and extra components of Spec O could contribute to Z.
2. **The trace condition.** Karoubian categories in which nilpotent endomorphisms have non-zero trace, e.g. the Karoubian Rep_k(S_t) in characteristic p with t ∉ F_p (Etingof–Ostrik, footnote to Thm 2.6), cannot be semisimplified, so Theorem B does not apply.
3. **Non-reduced coefficients** (Round 26 Remark 3.10). Over Artinian bases, Int(O) need not be a line and c(P) may be 1 + nilpotent. Theorem A is not proved there.
4. **Non-linear targets.** Bobtcheva's 2Alg ≅ 2CW is itself the universal spine invariant. Theorems A–C show that every k-linear representation of 2Alg landing in a moderate-growth category forgets everything except Hom(π₁, finite K) and H₁.

## 6. Leads for Round 28

1. **Finite Hopf algebras in non-moderate-growth categories.** Classify finite commutative Hopf algebras O in Rep(S_t), Rep(GL_t) and Rep(O_t) (char 0, t generic) and in oligomorphic categories. Look for one with "non-classical points" (Spec O ≠ G(k)) or with a non-trivial component at e not controlled by Theorem C, then evaluate Z on AK(3) and P1. The implementation here can be reused once the interpolation category's Hom spaces are made explicit, e.g. via partition algebras.
2. **Karoubian categories violating the trace condition.** Rep_k(S_t) in characteristic p with t ∉ F_p: unimodular cocommutative Hopf algebras there are not reachable by semisimplification. Determine whether Theorem A's Steps 1–2 and 4–6 still go through and what replaces Step 3.
3. **Non-reduced or non-linear coefficients.** Test Theorem A over Artinian rings, e.g. Hopf algebras over F_p[ε]/ε² or ℤ/p² deforming S(L₃) or U(L₃). Compute c(P) on AK(3) with the lift code over ℤ/p². A value 1 + aε with a ≠ 0 would be a candidate stable-AC obstruction and would need the full Q\*\*-invariance proof over the base. Our heuristic expectation is a = 0: Steps 1, 2 and 5 seem to survive.
4. Housekeeping: Prop. C.1 is elementary and should be formalized in Lean (Fox fundamental formula ⇒ vanishing of twisted terms), extending Round 24's `fox_*` lemmas.

## 7. Reproduction

All runs: `ulimit -v 3000000; export OPENBLAS_NUM_THREADS=1; nice -n 10 python3 -B …`, single-threaded, peak memory below 1 GB.
- `python3 -B experiments/round27_verlinde_run.py results/round27_verlinde_run.txt results/round27_verlinde_values.json` (about 75 s): MN table; all Hopf algebras with axiom checks, integrals and values; negative controls; 100 random Q\*\*-move tests; stabilization.
- `python3 -B experiments/round27_verlinde_check.py results/round27_verlinde_values.json results/round27_verlinde_check.txt` (about 75 s): implementation 2, 230/230 agreement.
- `python3 -B experiments/round27_verlinde_twisted.py results/round27_verlinde_twisted.txt` (about 2 min): random search for non-zero twisted terms (none, as Theorem C(c) predicts) and S(L₃)⋊k[ℤ/4] versus #Hom(π₁, ℤ/2)·det(E)².
- Library: `experiments/round27_verlinde_core.py`. It provides mod-p linear algebra, Jordan bases, the Lemma 4.1 test (blockwise on tensor powers), the Hopf-lift class (change of basis, minimal lift, integrals, axioms, Z_H(P)), and the constructors (kΓ, truncated S(X) and smash products, U(𝔰𝔩(L₂))).

An early test run built a dense 38416 × 38416 matrix in the bialgebra check, exceeded the memory budget, and was stopped by the coordinator. All checks now use tensor contractions and the blockwise test, and all runs above were made under the compute rules. No Lean file was produced this round; the second check is the independent implementation.

## References

- I. Bobtcheva, *On the algebraic characterization of 4-dimensional 2-handlebodies and 2-complexes*, arXiv:2309.04830v3 (Def. 3.5, Prop. 3.7, Thms A–B). https://arxiv.org/abs/2309.04830
- K. Coulembier, *Commutative algebra in tensor categories*, arXiv:2306.09727 (§3.2 MN, Prop. 3.2.2, Lemmas 2.2.4–2.2.5, Ex. 3.2.4, Thm 5.3.1). https://arxiv.org/abs/2306.09727
- K. Coulembier, P. Etingof, V. Ostrik, *On Frobenius exact symmetric tensor categories*, arXiv:2107.02372 (fibre functors to Ver_p; semisimple moderate growth). https://arxiv.org/abs/2107.02372
- K. Coulembier, P. Etingof, V. Ostrik, *Incompressible tensor categories*, Adv. Math. 457 (2024) 109935.
- P. Etingof, V. Ostrik, *On semisimplification of tensor categories*, arXiv:1801.04409 (Thm 2.6, Rem. 2.8–2.9). https://arxiv.org/abs/1801.04409
- D. Benson, P. Etingof, V. Ostrik, *New incompressible symmetric tensor categories in positive characteristic*, arXiv:2003.10499 (Ver_{p^n}). https://arxiv.org/abs/2003.10499
- S. Venkatesh, *Hilbert basis theorem and finite generation of invariants in symmetric tensor categories in positive characteristic*, IMRN 2016 (symmetric powers in Ver_p); *Harish-Chandra pairs in the Verlinde category in positive characteristic*, arXiv:1909.11240 (Lemma 2.20, Prop. 5.6, Prop. 5.18, Cor. 2.21). https://arxiv.org/abs/1909.11240
- P. Etingof, *Koszul duality and the PBW theorem in symmetric tensor categories in positive characteristic*, Adv. Math. 327 (2018).
- P. Deligne, *Catégories tensorielles*, Mosc. Math. J. 2 (2002) 227–248.
- M. Takeuchi, *Finite Hopf algebras in braided tensor categories*, J. Pure Appl. Algebra 138 (1999) 59–82.
- Y. Bespalov, T. Kerler, V. Lyubashenko, V. Turaev, *Integrals for braided Hopf algebras*, J. Pure Appl. Algebra 148 (2000) 113–164.
- Repository: research/round-26-routes.md §3 (Thm 3.6, Cor. 3.7, Conj. 3.9, Rem. 3.10); research/round-24-deformation.md (Props. 6–7, table §7.2).
