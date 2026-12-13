# Round 28 — track `deligne`: Hopf spine invariants are blind in every Deligne category, over every commutative ring, in the non-linear targets studied, and in *any* symmetric monoidal category once dim H ≠ 0. No disproof.

**No disproof is claimed.** Every result below points towards blindness. Z_H(P) = λ^{⊗n}∘W_P∘Λ^{⊗n} is the invariant of Round 27 (H a unimodular cocommutative Hopf algebra, λ and Λ two-sided integrals with λΛ = 1). Throughout, "blind" means Z_H(P) = 1 for every balanced presentation P of the trivial group.

## 0. Summary

| # | Statement | Label |
|---|---|---|
| F | In **any** symmetric monoidal category, H is self-dual: ev = λ∘μ and coev = (id⊗S)∘Δ∘Λ satisfy both zigzag identities. Also SΛ = Λ, λS = λ, and every integral form is a multiple of λ. | proved (§1) |
| G | In **any** symmetric monoidal category: if P presents the trivial group, then λ^{⊗n}∘W_P = Z_H(P)·λ^{⊗n}. Hence λ(1)^n·(Z_H(P) − 1) = 0 and dim H = ε(Λ)·λ(1). **If λ(1) (equivalently, if End(1) is a field, dim H) is not a zero divisor in End(1), then H is blind.** Also Z(P∘Q) = Z(P)Z(Q) under substitution. | proved (§1); computed on 11 examples |
| D1 | **Deligne's Karoubian Rep(S_t), Rep(O_t), Rep(Sp_t), Rep(GL_t) are blind for every t** in characteristic 0, and in characteristic p when t ∈ F_p. | proved (§2.1), by specialization to Rep(G_n) and Round 26 Thm 3.6 |
| D2 | Second, independent proof for transcendental t: every nonzero object has nonzero dimension, so Theorem G applies. | proved (§2.2) |
| D3 | For transcendental t (char 0), every unimodular cocommutative Hopf algebra in these categories is a trivial object kΓ⊗1. In particular there are **no** nontrivial "smallest examples" to evaluate on AK(3). | proved (sketch, §2.3); computed: V and 1⊕V carry no structure (Singular) |
| D4 | Abelian envelopes Rep(S_t)^{ab}, Rep(GL_t)^{ab}: blind (Harman's ultraproduct theorem + Łoś). | external + proved (§2.4) |
| O | Oligomorphic (Harman–Snowden) categories: group-object Hopf algebras give Z = μ(Hom(π₁P, Γ)), which is blind. Any H with dim H ≠ 0 is blind (Theorem G). Open: dim H = 0, e.g. in the Delannoy category (simples have dimension ±1). | proved / open (§3) |
| K | Karoubian Rep_k(S_t) in char p with t ∉ F_p: no tensor functor to any pre-Tannakian category (Etingof–Harman–Ostrik). Blind whenever dim H ≠ 0 (Theorem G). Open when dim H = 0. | proved / external / open (§4) |
| H | **Finite projective cocommutative unimodular Hopf algebras over any commutative ring R are blind** (exactly, not just mod nilpotents). This settles Round 26 Remark 3.10, the open "non-liftable finite flat group scheme over an Artinian ring" escape, negatively. | proved (§5; proof uses standard commutative algebra, cited) |
| H′ | All first-order deformations over F_p[ε]/ε² of 10 small Hopf algebras (connected, étale and mixed; p = 2, 3, 5; dimension up to 9) have Z₁ = 0 on 9 trivial-group presentations, including AK(3), P1 and C4. | computed (§5.3), consistent with H |
| N | Non-linear targets: (Set, ×) admits only the trivial H. Spans of finite sets, Burnside categories (via marks), ℤ-linear and super-ℤ categories (in the cases stated in §6), and groupoid or crossed-module (homotopy) invariants are all blind. | proved (§6) |
| L | Literature 2025–2026: no new invariant of 3-deformation or AC classes found, and no change in the status of AK(3) or of the stable conjecture. New and relevant: Flake–Mader arXiv:2611.33152 (Hopf algebras in Knop's interpolation categories). | external (§8) |

**What is left (§7).** The single open configuration, in any setting with End(1) a field, is a unimodular cocommutative Hopf algebra with **dim H = 0 and λ(1) = 0** whose commutative dual O = H^* is neither infinitesimal at e (where Round 27 Steps 4–6 apply) nor split at e (where Round 27 Step 3 applies). Deligne categories (all t in char 0) and finite group schemes over rings cannot supply it. The Delannoy category and char-p Rep(S_t) with t ∉ F_p are the remaining candidates.

---

## 1. Two facts valid in every symmetric monoidal category

**Setting.** C is a symmetric monoidal category and H ∈ C is a cocommutative Hopf algebra (μ, η, Δ, ε, S). Λ: 1 → H is a two-sided integral (μ(h⊗Λ) = ε(h)Λ = μ(Λ⊗h)). λ: H → 1 is a right integral, (λ⊗id)Δ = η∘λ; by cocommutativity it is also a left integral. Finally λΛ = id_1. No linearity, abelianness, finiteness or semisimplicity is assumed. I write Sweedler notation as shorthand for string diagrams. Every step uses only the axioms, naturality of the symmetry, coassociativity and cocommutativity, so it is valid in any symmetric monoidal category. Two standard facts are used: S² = id (cocommutativity), and S is an algebra and coalgebra anti-morphism.

**Claim 1 [proved].** Σ yΛ₁ ⊗ Λ₂ = Σ Λ₁ ⊗ S(y)Λ₂ for every y.
*Proof.* Σ yΛ₁⊗Λ₂ = Σ y₁Λ₁ ⊗ S(y₂)y₃Λ₂. Reorder y₂ and y₃ (cocommutativity); this gives (1⊗S(y₂))·Δ(y₁Λ) = (1⊗S(y₂))·ε(y₁)Δ(Λ) = Σ Λ₁ ⊗ S(y)Λ₂. ∎

**Lemma F (self-duality) [proved].** With ev = λ∘μ: H⊗H → 1 and coev = (id⊗S)ΔΛ: 1 → H⊗H, both zigzag identities hold. Moreover SΛ = Λ, λ∘S = λ, and every integral form φ: H → 1 (meaning (φ⊗id)Δ = ηφ) equals φ(Λ)·λ.
*Proof.*
- (i) First zigzag. Σ λ(hΛ₁)S(Λ₂) equals Σ λ(Λ₁)S(S(h)Λ₂) by Claim 1 with y = h, which is Σ λ(Λ₁)S(Λ₂)·h = S((λ⊗id)ΔΛ)·h = h.
- (ii) SΛ = Λ. Apply (i) to any two-sided integral Λ′, using Λ′Λ₁ = ε(Λ₁)Λ′: Λ′ = λ(Λ′)·SΛ. For Λ′ = Λ this gives Λ = SΛ.
- (iii) Second zigzag. By Claim 1 followed by id⊗S, Σ Λ₁⊗S(Λ₂)h = Σ hΛ₁⊗S(Λ₂). So Σ Λ₁λ(S(Λ₂)h) = h·(id⊗λS)ΔΛ. Next, (id⊗λS)Δ(x) = λ(Sx)·1 (use (S⊗S)Δ = Δ∘S and cocommutativity). Hence the right side is λ(SΛ)h = λ(Λ)h = h by (ii).
- (iv) Uniqueness. For an integral form φ, φS is again an integral form, so (id⊗φS)ΔΛ = φ(SΛ)1 = φ(Λ)1. Applying φ to (i): φ(h) = Σ λ(hΛ₁)φ(SΛ₂) = φ(Λ)λ(h). Taking φ = λS gives λS = λ(SΛ)λ = λ. ∎

*Consequences.* H is dualizable, so in Ind(C) it lies in C (dualizable objects are compact). In (Set, ×) the only dualizable object is a point, so only the trivial Hopf algebra occurs. "Quantum groups" that are genuinely infinite (Ind-objects, e.g. the coordinate algebras in Flake–Mader, §8) carry no normalized integral pair.

**Theorem G (integral-form rigidity) [proved].** Let P = ⟨x₁..x_n | r₁..r_n⟩ present the trivial group, and set φ_P := λ^{⊗n}∘W_P: H^{⊗n} → 1, where W_P = (r_{1,H}⊗…⊗r_{n,H})∘Δ^{(n)} and w_H: H^{⊗n} → H is the convolution word map. Then
  **φ_P = Z_H(P)·λ^{⊗n}.**
*Proof.*
- (a) Word maps are coalgebra maps, because H^{⊗n} is cocommutative and convolution products of coalgebra maps into a cocommutative Hopf algebra are coalgebra maps. Hence (r_{j,H}⊗φ_P)Δ = η⊗φ_P: combine the j-th factor of φ_P with the free copy and use (id⊗λ)Δ = ηλ.
- (b) Let N = {w ∈ F_n : (w_H⊗φ_P)Δ = η⊗φ_P}.
  - N is closed under products: (ww′)_H = μ(w_H⊗w′_H)Δ.
  - N is closed under inverses: (w⁻¹)_H = S∘w_H and Sη = η.
  - N is closed under conjugation: (uwu⁻¹)_H = μ^{(3)}(u_H⊗w_H⊗Su_H)Δ^{(3)}. Cocommutativity lets φ_P sit next to w_H, and μ(u_H⊗Su_H)Δ = ηε.
  So N is a normal subgroup containing every r_j. Since ⟨⟨r⟩⟩ = F_n, it contains every x_i, i.e. (p_i⊗φ_P)Δ = η⊗φ_P.
- (c) id_{H^{⊗n}} = (p₁⊗…⊗p_n)Δ^{(n)}. Eliminating the p_i one at a time with (b) gives (id⊗φ_P)Δ = η^{⊗n}⊗φ_P. So φ_P is an integral form on the unimodular cocommutative Hopf algebra H^{⊗n}, whose normalized integrals are λ^{⊗n} and Λ^{⊗n}.
- (d) Lemma F (iv) applied to H^{⊗n} gives φ_P = φ_P(Λ^{⊗n})λ^{⊗n} = Z_H(P)λ^{⊗n}. ∎

**Corollaries [proved].**
- **G1.** W_P(η^{⊗n}) = η^{⊗n}, so λ(1)^n = Z_H(P)·λ(1)^n, where λ(1) := λ∘η ∈ End(1). *If λ(1) is not a zero divisor in End(1), H is blind.*
- **G2.** dim H = ev∘c∘coev = Σ λ(S(Λ₂)Λ₁) = ε(Λ)·λ(1). *If dim H is not a zero divisor, H is blind.* If End(1) is a field: **dim H ≠ 0 ⇒ blind**, in every k-linear symmetric monoidal category (Karoubian or not, of any growth).
- **G3.** If P presents the trivial group and P∘Q denotes substitution of Q's relators into P's words (so W_{P∘Q} = W_P∘W_Q), then Z(P∘Q) = Z(P)Z(Q) for every balanced Q. So on trivial-group presentations, Z is a character of the substitution monoid.
- **G4 (dictionary).** λ ∈ Hom(H,1) = "δ ∈ O = H^*" is the cointegral, and λ(1) = δ(e). In classical terms λ(1) ≠ 0 means G is étale at e (G° trivial), while for connected G, δ ∈ 𝔪_e and λ(1) = 0. Theorem G is therefore the categorical form of the étale half of Round 27's Theorem A; Round 27's Steps 4–6 give the infinitesimal half.

**Computed checks.** `experiments/round28_deligne_hopfcheck.py` verifies exactly over F_p, on 11 Hopf algebras (p = 2, 3, 5, dimension 2–10, connected, étale and mixed), that: all axioms hold; dim H = ε(Λ)λ(1); the Frobenius identity of Lemma F holds; φ_P = 1·λ^{⊗2} for 11 trivial-group presentations (std, AK2, AK3, AK3⁻¹, P1, P2, C4, U17, U18a, R325, and the swap ⟨x,y | y,x⟩); and G3 holds on four (P, Q) pairs. Output: `results/round28_deligne_hopfcheck_full.txt`. For the 8 controls with π₁ ≠ 1, φ_P is in general *not* proportional to λ² (marked N in the output), as expected.

---

## 2. Deligne categories

Notation: D_A(t) is the A-linear partition category (for S_t), Brauer category (O_t), signed Brauer category (Sp_t, Deligne's normalization with the ordinary symmetry), or walled/oriented Brauer category (GL_t). Its composition is defined over ℤ[t]: a closed loop contributes t (for Sp_t, with Deligne's signs). Rep_A(G_t) = Kar(additive envelope of D_A(t)).

### 2.1 Specialization theorem

**Theorem D1 [proved].** Let k be a field and t ∈ k, and let C = Rep_k(S_t), Rep_k(O_t), Rep_k(Sp_t) or Rep_k(GL_t) (Karoubian). Assume char k = 0, or char k = p with t ∈ F_p (and p ≠ 2 for O and Sp). Then every unimodular cocommutative Hopf algebra in C is blind.

*Proof.*
1. All structure maps of H, the idempotents cutting out its summands, and λ and Λ are finitely many matrices of k-linear combinations of diagrams. Let A ⊂ k be the ℤ-algebra generated by t and these coefficients; it is a finitely generated domain. All axioms are identities in D_A(t), so H is a Hopf algebra in Rep_A(G_t). For every ring map φ: A → F, base change gives H_φ in Rep_F(G_{φ(t)}) with Z_{H_φ}(P) = φ(Z_H(P)).
2. Suppose g := Z_H(P) − 1 ≠ 0. We need a field F and φ: A[1/g] → F with φ(t) the image of a nonnegative integer n (even n for Sp).
   - char k = p, t ∈ F_p: take any maximal ideal of A[1/g] ≠ 0.
   - char 0, t transcendental: ℤ[t] ⊂ A[1/g]. By Chevalley, the image of Spec A[1/g]⊗ℚ → 𝔸¹_ℚ contains a dense open set, hence t = n for infinitely many n.
   - char 0, t algebraic: Spec A[1/g] → Spec ℤ[t] has dense constructible image, so it contains all but finitely many closed points. By Schur's theorem, the minimal polynomial of t has a root mod p for infinitely many p. Take a degree-one point (p, t ↦ a ∈ F_p) and a maximal ideal of A[1/g] above it; its residue field is a finite field, with φ(t) = a ≡ n mod p.
3. The standard functor D_F(n) → Rep_F(G_n), with [1] ↦ F^n and diagrams ↦ the usual maps, is symmetric monoidal over any field (for O_n and Sp_n use the standard forms; p ≠ 2). It extends to Karoubi envelopes. Composing with the forgetful functor to Vec_F turns H_φ into a finite-dimensional cocommutative Hopf algebra with normalized integrals, i.e. O(G)^∨ for a finite group scheme G/F, with Z = φ(g) + 1 ≠ 1. This contradicts Round 26 Theorem 3.6 (finite group schemes over every field are blind). ∎

*Remarks.*
- Only the existence of a symmetric monoidal functor to *some* Rep(G_n) over *some* field, and the preservation of Z under it, is used. Z ∈ End(1) is a scalar, and symmetric monoidal functors preserve it.
- The obstruction to the "polynomial in t" heuristic is that no such functor exists for t ∉ F_p in characteristic p (§4).

### 2.2 Second, independent proof for transcendental t

**Theorem D2 [proved, using standard facts on Deligne categories: Deligne 2007; Comes–Ostrik 2011].** For transcendental t, C is semisimple. The simples X_λ (resp. X_{λ,μ}) have dimension P_λ(t), where P_λ ∈ ℚ[t] has degree |λ| (resp. |λ|+|μ|) and positive leading coefficient f^λ/|λ|! (resp. f^λf^μ/(|λ|!|μ|!)). A nonzero object has dimension Σ m_λP_λ(t) with m_λ ≥ 0 not all zero. This is a nonzero polynomial with positive leading coefficient evaluated at a transcendental, hence ≠ 0. By G2, every H is blind. ∎ This uses neither Theorem 3.6 nor any specialization.

### 2.3 Classification for transcendental t, and the explicit computations

**Theorem D3 [proved, sketch].** In char 0, for transcendental t, every unimodular cocommutative Hopf algebra H in Rep(S_t), Rep(O_t), Rep(Sp_t) or Rep(GL_t) is isomorphic to kΓ⊗1 for a finite group Γ, so Z_H(P) = #Hom(π₁P, Γ).

*Sketch for S_t.*
- Specialize as in D1 at infinitely many large n. H(n) is a cocommutative Hopf algebra over a char-0 field with an S_n-action, i.e. kΓ_n with S_n acting by group automorphisms. Its dimension is a polynomial of degree d in n.
- |Aut Γ_n| ≤ |Γ_n|^{log₂|Γ_n|} = exp(O(log² n)) < |A_n|, so A_n acts trivially and H(n) is a sum of trivial and sign representations.
- The image of X_λ (λ ≠ ∅) is the irreducible (n−|λ|, λ), which is neither trivial nor sign for n ≫ 0. So all m_λ = 0 for λ ≠ ∅, and H = 1^{⊕N}, which lies in Vec ⊂ C.
- GL_t and Sp_t are similar. For O_t, the determinant character is not in the image.

**Computed [Singular, exact over ℚ(t) and ℚ[t]].** `experiments/round28_deligne_partition.py` encodes every partition-diagram coefficient of μ, η, Δ, ε, S, Λ, λ on a given object and imposes all unimodular cocommutative Hopf axioms.

| object | unknowns | equations | result |
|---|---|---|---|
| 1 (control) | 7 | 10 | GB ≠ (1) over ℚ(t); elimination ideal in ℚ[t] = 0: solutions for all t (k itself) ✓ |
| 1⊕1 (control) | 28 | 102 | GB ≠ (1); elimination ideal 0 (k[ℤ/2]) ✓ |
| V = [1] | 16 | 61 | GB = (1) over ℚ(t) **and** elimination ideal = (1): no structure for **any** t ∈ ℂ |
| 1⊕V | 43 | 202 | GB = (1) over ℚ(t) and at t = 0, 1, 2, 3, 4, −1, 1/2 |

Independent second check:
- For V at t = n ≥ 2: a structure would give kΓ (|Γ| = n) with S_n acting by automorphisms so that kΓ ≅ kⁿ as a permutation module. But {e} and Γ∖{e} are distinct orbits, so the invariants have dimension ≥ 2 > 1. Contradiction.
- For 1⊕V at generic t, D3 predicts no structure.
- In Rep(S_n) the object 1⊕kⁿ *does* carry kΓ for n = 1, 2, 3 (Γ = ℤ/2, ℤ/3, (ℤ/2)²). The computation shows that these structures do not lift to Deligne's Karoubian P(n): the axioms hold only modulo negligible morphisms.

**So the "smallest nontrivial examples" requested do not exist at generic t.** In Deligne categories the only examples are kΓ⊗1, with Z(AK(3)) = Z(P1) = Z(C4) = 1 = #Hom(1, Γ) and Z(controls) = #Hom(π₁, Γ).

### 2.4 Abelian envelopes

**D4 [external + proved].** Harman (arXiv:1601.03426, Thm 1.1(a),(b)) realizes Rep(GL_t), Rep(S_t) and their abelian envelopes as full symmetric tensor subcategories of an ultraproduct ∏_U C_n of the categories C_n = Rep(GL(t_n, F_{p_n})), resp. Rep(S_{t_n}, F_{p_n}). Here t_n → ∞, p_n → ∞ and t is the ultralimit of the t_n under a fixed field identification; every t ∈ ℂ arises, by choosing t_n ≡ a_n mod p_n large. A Hopf algebra with integrals there is U-almost everywhere a sequence of Hopf algebras with integrals (Łoś: the axioms are equalities of morphisms). Z_H(P) = [Z_{H_i}(P)] = [1] by Theorem 3.6 (each Rep(G_n) has a fibre functor). This covers the abelian envelopes at t ∈ ℤ_{≥0} (Comes–Ostrik, Entova-Aizenbud–Hinich–Serganova) for S_t and GL_t, where dim H = 0 can occur. For O_t and Sp_t abelian envelopes I did not find an ultraproduct theorem in the literature: open when dim H = 0.

---

## 3. Oligomorphic categories (Harman–Snowden)

Reference: Harman–Snowden, *Oligomorphic groups and tensor categories*, arXiv:2204.04526 [external]. Rep(G, μ) for an oligomorphic group G with a k-valued measure μ is a k-linear rigid symmetric monoidal category with End(1) = k.
- **O1 [proved].** Theorem G applies: every H with dim H ≠ 0 (or λ(1) ≠ 0) is blind.
- **O2 [proved, given the HS formalism].** For a finitary G-group Γ (a group object in finitary G-sets), H = C(Γ) has convolution product m_*, coproduct diag_*, Λ = 1_Γ and λ = ev_e (λΛ = μ({e}) = 1). Then W_P(1_{Γⁿ}) = r_*1, so Z_H(P) = μ(r⁻¹(e)) = μ(Hom(π₁P, Γ)). For π₁P = 1 this is μ({e}) = 1. Blind.
- **O3 [proved, sketch].** For G = S_∞ and for Aut(ℚ,<) (the Delannoy group), every finitary G-group has trivial G-action: a non-trivial orbit lets one move a point outside the support of y, and products of many translates contradict finiteness of orbits. For Knop's GL_∞(F_q) there are nontrivial ones (V, V ⋊ F_q^×, the Heisenberg group V ⊕ V_* ⊕ F_q), but by O2 they are still blind.
- **Open.** The Delannoy category (Harman–Snowden–Snyder, Duke Math. J. 173 (2024) 3219–3291, arXiv:2211.15392 [external]) is semisimple pre-Tannakian, every simple has dimension ±1, and it is not of moderate growth. Objects of dimension 0 abound, so G2 does not apply. A unimodular cocommutative Hopf algebra there with dim H = 0 that is not of group-object type is the main remaining candidate (Lead 1).

---

## 4. Karoubian Rep_k(S_t) in characteristic p, and traces of nilpotents

- **t ∈ F_p:** blind (D1).
- **t ∉ F_p [external]:** in a pre-Tannakian category of characteristic p every object has dimension in F_p (Etingof–Harman–Ostrik, *p-adic dimensions in symmetric tensor categories in characteristic p*, arXiv:1510.04339). Since dim V = t ∉ F_p, Rep_k(S_t) admits no symmetric tensor functor to any pre-Tannakian category. Semisimplification and abelian envelopes are unavailable, and so is Theorem B of Round 27. Specialization (§2.1) also fails: only finitely many F_p-points exist, and they can all lie in the bad locus.
- **[proved]** Theorem G needs none of this: H is blind whenever dim H ≠ 0 ∈ k. The same holds in any k-linear symmetric monoidal category, including Karoubian ones where nilpotent endomorphisms have nonzero trace: Theorem G never uses traces of nilpotents, only End(1) = k.
- **Open:** Hopf algebras with dim H = 0 in Rep_k(S_t), t ∉ F_p. I do not know whether any nontrivial one exists. The trivial ones are kΓ with p | |Γ|, which lie in Vec and are blind.

---

## 5. Non-reduced coefficients: finite flat group schemes over rings are blind

### 5.1 Statement

**Theorem H [proved].** Let R be any commutative ring and H a cocommutative Hopf algebra over R that is a finitely generated projective R-module, with integrals λ, Λ, λΛ = 1. Then Z_H(P) = 1 for every balanced presentation P of the trivial group.

This removes the escape left open by Round 26 Remark 3.10, which proved only Z − 1 ∈ nil(R), and the "non-liftable group schemes over Artinian rings" lead of Rounds 26–27.

### 5.2 Proof

*Reductions.*
- Z − 1 ∈ R vanishes iff it vanishes in every localization, so assume R local and H free.
- The structure constants and the coefficients of λ, Λ generate a finitely generated ℤ-subalgebra over which everything is defined, so assume R Noetherian.
- By Krull's intersection theorem, assume R Artinian local.
- By EGA 0_III 10.3.1 (flat local extensions with any residue field), base change faithfully flat to R′ with algebraically closed residue field k.

Write H = O(G)^∨, where G is a finite flat group scheme over R. In O(G), λ is the cointegral δ ∈ Ann(I_e) and Λ is the Haar functional, and Z_H(P) = Λ^{⊗n}(r^*δ^{⊗n}) with r = (r₁..r_n): Gⁿ → Gⁿ the word map.

*Step 1: reduction to G connected.*
- O(Gⁿ) is the product of the local rings at the points γ ∈ Γⁿ, where Γ = G(k) is the group of points of the special fibre. The cointegral δ^{⊗n} lives on the e-factor, because 1 − 1_e ∈ I.
- r^*(1_e) = Σ_{γ: r(γ)=e} 1_γ = 1_e, since r(γ) = e means γ ∈ Hom(π₁P, Γ) = 1.
- So only the identity component contributes, and Z_G(P) = Z_{G°}(P) (Haar functionals restrict compatibly).

*Step 2: coordinates.* G connected means O(G) is local. Since k is perfect, O(G)⊗k ≅ k[x₁..x_s]/(x_i^{p^{e_i}}) with all e_i ≥ 1 (Waterhouse, *Introduction to Affine Group Schemes*, Thm 14.4). Lift the x_i into I_e and write x_i^{p^{e_i}} = h_i(x) with h_i a polynomial with coefficients in 𝔪_R and h_i(0) = 0. Then f_i := X_i^{p^{e_i}} − h_i(X) gives O(G) = R[X]/(F) = R[[X]]/(F): R[X]/(F) is spanned by the ∏p^{e_i} standard monomials and surjects onto a free module of that rank. F = (f₁..f_s) is a regular sequence at the origin (flatness plus the local criterion), and f_i(0) = 0. Likewise B_n := O(Gⁿ) = R[X^{(1)},…,X^{(n)}]/(F(X)).
Choose polynomial lifts Y = y(X) of r^* with y(0) = 0, and write F(Y) = C(X)·F(X) (C polynomial) and Y = D(X)·X.

*Step 3: r is an automorphism.*
- Mod 𝔪_R, F ⊂ (X)², and the comultiplication is x⊗1 + 1⊗x modulo I⊗I, so D(0) ≡ E_P ⊗ I_s. Here E_P ∈ GL_n(ℤ) is the exponent-sum matrix (π₁P = 1 and P balanced). Hence D(0) is invertible over R, and the substitution X ↦ Y is an automorphism of R[[X]].
- So R[[X]]/(F(Y)) ≅ B_n. It surjects onto R[[X]]/(F(X)) = B_n, and both are free of the same rank, so (F(Y)) = (F(X)) and C(0) is invertible.

*Step 4: socle formula.* By Wiebe's theorem, for (F) ⊂ (X) with F = M·X, Ann_{B_n}(X) = ((F):(X))/(F) is free of rank one over R, generated by det M; its class mod (F) does not depend on M (standard; see e.g. E. Kunz, *Kähler Differentials* (Vieweg 1986), the appendix on Wiebe's theorem and residues, and G. Scheja–U. Storch, J. reine angew. Math. 278/279 (1975) on traces of complete intersections). There are two presentations of the same ideal:
- F(X) = blockdiag(A(X^{(k)}))·X, with determinant δ^{⊗n};
- F(Y) = A(Y)D(X)·X = C·blockdiag(A)·X.
Comparing the two determinants gives r^*(δ^{⊗n})·det D(X) = det C(X)·δ^{⊗n} in B_n. Both r^*δ^{⊗n} and δ^{⊗n} are killed by I_n, so functions act through their value at 0:
  **Z_H(P) = det C(0) / det D(0).**

*Step 5: the ratio is 1.*
- Since F is a regular sequence, K := [(F)/(X)(F) → (X)/(X)²], with differential f ↦ df(0), is a two-term complex of free R-modules of ranks (ns, ns). It is e^* of the conormal complex [(F)/(F)² → Ω_{R[X]/R}⊗B_n], which computes L_{Gⁿ/R} for this polynomial lci presentation, so K represents e^*L_{Gⁿ/R}. The chain map Φ = (C(0), D(0)) is induced by the polynomial map of presentations X ↦ Y, so it represents e^*L(r).
- C(0) is invertible: in R[[X]], (F(Y)) = (F(X)) gives F(X) = C′F(Y), and the rows of C′C − I are syzygies of a regular sequence, hence Koszul with entries in (F) ⊂ (X).
- By functoriality alone, e^*L(r) = E_P^T ⊗ id_ℓ in D(R), where ℓ = e^*L_{G/R}: the multiplication induces the diagonal (restrict along G×e and e×G); the inverse induces −1 (m∘(id, inv)∘diag is constant).
- E_P^T ⊗ id_K is a chain map with determinant det(E_P)^s / det(E_P)^s = 1.
- Two chain maps between bounded complexes of free modules that agree in D(R) are homotopic. For two-term complexes, homotopic automorphisms have equal determinant: f = g + (hd, dh) gives g⁻¹f = (1 + BA, 1 + AB), and Sylvester's identity det(1 + AB) = det(1 + BA) holds over any commutative ring.
- Hence det D(0)/det C(0) = 1, and Z_H(P) = 1. ∎

*Consistency check.* Over a field, with det E_P ∈ F_p^× and π₁ arbitrary, Steps 3–5 give Z = 1. Round 27's Corollary A′ gives det(E_P)^{N₁} with N₁ = Σ(p^{e_i} − 1), and a^{p^e − 1} = 1 for a ∈ F_p^×, so the two agree. For Tate–Oort type deformations O = R[x]/(x^p − εx) with additive comultiplication, C = D = E_P directly.

*Scope.* Theorem H concerns Hopf algebras in R-modules. For Hopf algebras in R-linear symmetric categories (e.g. Ver_p ⊗ F_p[ε]/ε²), Theorem G gives blindness when λ(1) is not a zero divisor. Otherwise this is open; extending Step 5 needs a complete-intersection presentation of O in Ver_p (Lead 3).

### 5.3 Computation (second, independent check on examples)

`round28_deligne_hopfcheck.py` uses dual-number arithmetic over F_p[ε]/ε². For each base Hopf algebra H₀ it:
- linearizes **all** axioms (associativity, unit, coassociativity, counit, bialgebra, antipode, cocommutativity, two-sided integrals, λΛ = 1), giving N = 2d³ + d² + 4d unknowns;
- computes the full first-order deformation space by exact modular RREF;
- verifies every basis deformation exactly;
- evaluates Z = Z₀ + εZ₁.

| H₀ | p | dim | eqs / unknowns | dim of deformation space | Z₁ on 9 trivial presentations |
|---|---|---|---|---|---|
| F₂[x]/x², x primitive | 2 | 2 | 106 / 28 | 6 | 0 |
| F₃[x]/x³ | 3 | 3 | 380 / 75 | 11 | 0 |
| F₅[x]/x⁵ | 5 | 5 | 2302 / 295 | 27 | 0 |
| F₃[x]/x³ # F₃[ℤ/2] | 3 | 6 | 4538 / 492 | 38 | 0 |
| Dist(G_a)_{<4}, char 2 | 2 | 4 | 1026 / 160 | 19 | 0 |
| u(heis₃), char 2 | 2 | 8 | 13570 / 1120 | 68 | 0 |
| F₃[ℤ/3] | 3 | 3 | 380 / 75 | 10 | 0 |
| F₂[S₃] | 2 | 6 | 4538 / 492 | 37 | 0 |
| Dist(G_a)_{<9}, char 3 | 3 | 9 | 21386 / 1575 | 84 | 0 |
| F₂[x,y]/(x²,y²) (x, y primitive) | 2 | 4 | 1026 / 160 | 21 | 0 |

The trivial presentations are std, AK2, **AK3** = (x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹), AK3⁻¹, **P1**, P2, **C4**, U18a and R325. Z₁ = 0 also holds on the controls Z/2×Z, Q₈, Z/3∗Z/2 and Z/5×Z. The deformation spaces include the GL_d-orbit directions, which are trivially Z-preserving, and the genuinely nontrivial directions. **[computed]**, consistent with Theorem H.

---

## 6. Non-linear targets

General principle [proved, trivial]: if symmetric monoidal functors F_i: C → D_i into blind categories jointly detect End_C(1) (∩ ker = 0), then C is blind, because Z is a scalar preserved by symmetric monoidal functors.
- **(Set, ×), (FinSet, ⊔)-type cartesian targets:** by Lemma F, H is dualizable, which in (Set, ×) forces H = point. Only the trivial Hopf algebra occurs.
- **Span(FinSet):** End(1) = ℕ. Linearization X ↦ ℚ^X is symmetric monoidal and injective on End(1). The image is a Hopf algebra in Vec_ℚ, which is blind (Round 26 Thm 3.6). Blind.
- **Burnside category of a finite group K (spans of finite K-sets):** End(1) = A(K). For each subgroup L, the fixed-point functor X ↦ X^L is symmetric monoidal into Span(FinSet), and on End(1) it is the mark φ_L. The mark homomorphism A(K) → ∏_L ℤ is injective. Blind.
- **ℤ-linear categories:** if End(1) = ℤ, then λ(1) ≠ 0 suffices (G1; ℤ is a domain). For sVec_ℤ (finite free Hopf superalgebras over ℤ), use ⊗ℚ and Round 27 Theorem B for sVec_ℚ: blind. A general ℤ-linear C with λ(1) = 0 is open (same gap as §7).
- **Groupoids, crossed modules, 2-groups:** invariants functorial in the 2-complex up to homotopy are constant on contractible complexes. A balanced presentation of the trivial group gives a contractible 2-complex (π₁ = 1, χ = 1 ⇒ H₂ = 0 ⇒ contractible). Blind.

---

## 7. What remains (precise)

Combining Theorem G (étale-at-e half), Round 27's Steps 4–6 (infinitesimal half, valid in every pre-Tannakian category per Round 27 Remark 2), D1–D4, O1–O2 and H: in a pre-Tannakian category over a field, a non-blind H would need
1. dim H = 0 and λ(1) = δ(e) = 0, and
2. O = H^* connected at e (no idempotent of Hom(1,O) separates e) but with 𝔪_e not nilpotent. This happens in non-MN categories, e.g. O = C(Ω) in Rep(S_t), where Hom(1, O) = k while 𝔪_e·𝔪_e ≠ 0.

Deligne categories (all t, char 0; t ∈ F_p, char p) cannot supply such an H. Neither can finite flat group schemes over any ring, nor group objects in oligomorphic categories.

---

## 8. Literature audit (2025–2026) [external]

- **Flake–Mader**, *Abelian envelopes and quantum groups in Knop's interpolation categories*, arXiv:2611.33152 (Nov 2026). Abelian envelopes of Knop's interpolation categories (including Deligne's Rep(S_t)) are realized as comodule categories of commutative Hopf algebras ("quantum groups") in the parent interpolation category. As far as I read it (abstract and introduction), these are Ind-objects (coordinate algebras). By Lemma F a Hopf algebra with normalized integrals is dualizable, so the infinite ones do not define Z_H. The finite ones fall under D1/D3 when they live in Deligne categories.
- **Coulembier**, *Commutative algebra in tensor categories*, arXiv:2306.09727 (v2, Feb 2026). The finiteness and Nakayama-type properties needed for a Step-3 splitting are proved for MN/GR categories. Remark 3.1.7(2) and Example 6.4.5 show that Rep(GL_t) fails Noetherianity-type hypotheses, consistent with §7(2).
- **Harman**, *Deligne categories as limits in rank and characteristic*, arXiv:1601.03426, Thm 1.1: used in D4.
- **Harman–Snowden**, arXiv:2204.04526, and **Harman–Snowden–Snyder**, *The Delannoy category*, Duke Math. J. 173 (2024), arXiv:2211.15392: used in §3.
- **Etingof–Harman–Ostrik**, arXiv:1510.04339: used in §4 (dimensions lie in F_p).
- **Bobtcheva**, arXiv:2309.04830: the source of the Hopf-algebra description of 3-deformation invariants (unchanged).
- Searches (Dec 2026) for new invariants of 3-deformation, of balanced presentations or of AC classes, and for AK(3) status changes, found nothing beyond the items already recorded in Rounds 24–27: Carreras arXiv:2607.23611; Fagan–McCammond arXiv:2611.31420; Fagan–Qiu–Wang arXiv:2412.12293; Buchinskiy arXiv:2612.04029; Gilman–Myasnikov arXiv:2506.23031; the Lisitsa correction (doi:10.1016/j.jaca.2025.100041). **AK(3) and the stable AC conjecture remain open.**

---

## Reproduction

All commands are run from `/home/user/ac-conjecture-proof/experiments` and are single-threaded.
1. Theorem G checks and first-order deformations (about 1 minute; peak memory well under 1 GB):
   `nice -n 10 bash -c 'ulimit -v 3000000; OPENBLAS_NUM_THREADS=1 python3 -B round28_deligne_hopfcheck.py ../results/round28_deligne_hopfcheck_full.txt'`
   Add `--quick` for the 8-example subset (`results/round28_deligne_hopfcheck_quick.txt`). Each case prints axioms, dim = ε(Λ)λ(1), the Frobenius identity, φ_P ∝ λ², multiplicativity, the deformation-space dimension, exact verification of every basis deformation, and Z₁.
2. Deligne partition-category systems (needs Singular):
   `python3 -B round28_deligne_partition.py V /tmp/V.sing && nice -n 10 bash -c 'ulimit -v 3000000; Singular -q /tmp/V.sing'` (seconds)
   - the same with object `1` or `11` for the positive controls;
   - `python3 -B round28_deligne_partition.py 1V /tmp/1Vt.sing 1,2,3,0,4,-1,1/2`, then Singular (about 7 minutes).
   Outputs are in `results/round28_deligne_partition_obj{V,1,11,1Vt}.txt`. Look for GENERIC_T_GB_IS_ONE, ELIMINATION_IDEAL_IN_t, and "t=…: GB_IS_ONE".
3. Independent second checks: D2 for D1 (transcendental t); the orbit argument of §2.3 for the V computation; Theorem H for the Z₁ = 0 table; Round 26 Theorem 3.6 for the ε = 0 parts.

## Leads for Round 29

1. **Delannoy category, dim H = 0.** Classify the unimodular cocommutative Hopf algebras with dim H = 0 in the Delannoy category, starting with objects of length ≤ 4 (simples have dimension ±1, and the category is semisimple in every characteristic). Either prove a Step-3 splitting there, or compute Z(AK(3)) for a non-group-object example. Theorem G already disposes of every H with dim ≠ 0, and O2 of every group object.
2. **Char-p Rep_k(S_t), t ∉ F_p.** Decide whether objects of dimension 0 carry unimodular cocommutative Hopf structures. The partition-category solver here works over any field after changing `ring rq=(0,t)` to `(p,t)`; try 1⊕V, 1⊕1⊕V and V⊕V at p = 2, 3.
3. **Hopf algebras in R-linear symmetric categories with λ(1) nilpotent** (e.g. Ver_p over F_p[ε]/ε²). Extend Theorem H's cotangent-complex argument (Step 5) to Ver_p. This needs a complete-intersection presentation of O(G°) in Ver_p, plausibly available from Venkatesh's Harish-Chandra pairs. That would close the non-reduced route for all MN categories.
