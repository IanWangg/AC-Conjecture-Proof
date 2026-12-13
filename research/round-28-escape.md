# Round 28 — track `escape`: the W-family escape is proved for every m and explained as the P = 3 boundary lift of Theorem 4.6; F(4,1,c+1,c) is trivial iff c ≢ 1 (mod 3); an exact per-slope T(m,·) engine finds no escape for any order-12 or order-4 candidate. No disproof.

2026-12-13. Ordinary (rank-2) AC only. **No disproof is claimed.** No candidate was closed this round, and no candidate is shown to have finite Ŝ.

Labels: **proved** (proof given here or cited), **Lean** (none new this round), **computed** (reproduction command in §7, with an independent second check where stated), **conjectured**, **heuristic**, **external**, **open**.

Notation as in Rounds 24–27: Ŝ(U) = μ({σ ∈ Aut F₂ : σ(U) ~AC U}); G = G_{P,Q} = ⟨x,y | x^P y^Q⟩, z = x^P central, Ḡ = ℤ/P ∗ ℤ/Q, χ(w) = Q e_x(w) − P e_y(w), ρ₀ = (P,Q); A = [[1,P],[0,1]], B = [[1,0],[Q,1]], S = diag(1,−1), Γ₀′ = ⟨A, B (, S if Q = 2)⟩, Stab₀ ⊂ Aut F₂ its lift (Round 27 §4.5); β̄_P = AS. W_m = (x³YXyXY, x y^m x Y^{m+1}), s_m = x y^m x Y^{m+1}. F(a,b,c,d) = (x^a y X^b y, y^c x Y^d x).

## 0. Summary

1. **Theorem W (proved; the two fixed identities it uses are computed and checked by two independent methods).** For every m ≥ 1, W_m ~AC H_m(W_m) with μ(H_m) = [[−1,−13],[0,1]], and Ŝ(W_m) is infinite. The partner is w_m = σ(θ(s_m)) = q₁P₁^{−m}q₁P₁^{m+1} for one fixed automorphism σ, a twisted T(2,2m+1) word at the fixed twist slope (5,7). This proves Round 27's Conjecture 4.1 (computed there only for m = 2,…,10). No Lean formalisation was done (§1.4).
2. **Theorem S (proved, from Round 27 Theorem 4.6).** The W-family escape is a Stab₀-translate of the family's *own* trivial partner: μ(σ) = BA⁻¹ ∈ Γ₀′. Such an "orbit escape" needs the boundary case of Theorem 4.6, which exists only for T(2,3) families. For a T(2,P) family with P ≥ 5, the Stab₀-orbit of any partner contains only that partner's β̄_P-pair of slopes. Both relators of every F-family candidate (C4, U₁₈ᵃ, V20a/b/c, V22) are T(2,P) with P ≥ 5. So a T(2,·) escape from their own two families needs a second Stab₀-orbit of ℤ/P∗ℤ/2-solutions; otherwise an escape needs a T(m≥3,·) junction or a bridge. The W-mechanism cannot occur in their own families. (C4's junction component also contains T(5,·) families, with Q ≠ 2; Theorem S says nothing about those.)
3. **Theorem F (proved; computed checks).** F(4,1,c+1,c) presents the trivial group iff c ≢ 1 (mod 3); for c ≡ 1 (mod 3) it presents SL(2,5). The general reduction: the group of F(a,b,c,d) is trivial iff ⟨x,y | x^{a+b}, (x^{−b}y)², y^{c+d}, (y^{−d}x)²⟩ is trivial. This settles Round 27's conjecture.
4. **A new engine (computed).** `round28_escape_mslopes.cpp` decides, slope by slope and at **all partner lengths**, the T(m,·) partners of a torus family for every m ≥ 2. It uses the twist form p^{n+s}q(p^sq)^{m−1}, enumerates only the χ-admissible slopes (O(H log H) of them instead of O(H²)), turns every T(m≥3,·) partner into a new torus family with its frame, explores the new families recursively and compares frames.
   - For m = 2 it reproduces the Round 27 slope engine exactly: same admissible slopes, partners and reflections. It is about 30× faster.
   - **The m ≥ 3 branch is not validated.** 75 of 251 rebuilt T(m≥3,·) partner words failed verification in the order-4 pass, while many others verified (§5.1 caveat). All m ≥ 3 results below are therefore heuristic.
   - It re-finds U₁₇'s escape, and C4's T(5,7), T(5,8), T(5,17), T(5,18), T(5,23) and T(5,27) families. All 148 frame comparisons with the 57 known C4 families land in D₆.
5. **Searches (computed, bounded; nothing outside the certified groups):** see the table in §5.
   - V20a, V20b, V20c, V22: T(2,·) partners at twist height ≤ 10,000 (all lengths), and T(m,·) partners for m = 3,…,13 at height ≤ 2000, with recursive exploration of new families to depth 2.
   - U₁₈ᵃ, R325: T(2,·) partners at height ≤ 4000, and T(m,·) partners for m = 3,…,11 at height ≤ 1000 (depth 1).
   - C4's 57 families: only the validation pass this round (T(5,·) and T(2,·) partners to height 300, depth 0). Round 27's T(2,·) run to height 2000 stands. The planned C4 extension was dropped for time.
   - The 37 order-4 survivors: the Round 27 engine to height 1000, and the new engine for T(m,·) partners, m = 3,…,7, to height 400 (with m = 2 to height 1000 for the new families; depth 1).
   - The gbar engine at height ≤ 150: every family of V20a, V20b, V20c and V22 has a single Γ₀′-orbit signature of Ḡ-solutions, whose exact lifts are exactly the slope engine's partners.
   - Structural finding (**heuristic**: the m ≥ 3 branch has unexplained verification failures, see §5.1 caveat): no V-candidate family, and no U₁₈ᵃ or R325 family, has any T(m,·) partner with m ≥ 3 and |n| ≥ 3 in these ranges. The only hits for m ≥ 3 are n = ±2 words, i.e. the known T(2,·) partners seen from the other side. Their junction graphs stay exactly their own families (two each; one for R325).

## 1. Theorem W: the W-family escape for every m

### 1.1 Statement

Let θ: x ↦ xYXX, y ↦ YXYXYXX (θ(x³YXyXY) ~ x³y², θ⁻¹: x ↦ xxxY, y ↦ yXXXyXY). Put

- P₁ = XYXYXYYXYXYY, with ab(P₁) = (−5,−7);
- q₁ = yyxyxyyxyxyxyXYYXYXYY, with ab(q₁) = (2,3);
- c = xyXyxyXyXyx.

**Theorem W.** For every integer m ≥ 1 (so n = 2m+1 ≥ 3):
- (a) w_m := q₁P₁^{−m}q₁P₁^{m+1} is conjugate in G_{3,2} to θ(s_m). Hence (x³y², θ(s_m)) ~AC (x³y², w_m) by frozen moves.
- (b) w_m⁻¹ ~ P₁^m q P₁^{−(m+1)} q with q = q₁⁻¹ and (P₁, q) a basis. So w_m is a T(2,|2m+1|) word of twist slope ±(5,7), and its hidden reflection is R = [[−6,5],[−7,6]] for every m.
- (c) W_m ~AC H_m(W_m) with μ(H_m) = μ(θ)⁻¹Rμ(θ) = [[−1,−13],[0,1]]. Since [[−1,0],[1,1]] ∈ Ŝ(W_m) (the hidden reflection of s_m, for every m) and [[−1,−13],[0,1]]·[[−1,0],[1,1]] has trace −11, Ŝ(W_m) is infinite.

For m ≥ 2, w_m is cyclically equal in F₂ to Round 27's partner v_n = xyxyxy·A(XYXY·A)^{m−1}·Xyxyxy·B(xyxy·B)^{m−2}.

### 1.2 Proof

*Free-group part (fixed identities).* Write C₁ = xyxyxy·A, C₂ = Xyxyxy·B, P₂ = xyxy·B and α = yyxyxyy (the first 7 letters of P₁⁻¹). In F₂:
- (i) P₂ = α⁻¹P₁⁻¹α;
- (ii) q₁ = αC₁;
- (iii) C₂α⁻¹ = P₁²q₁P₁⁻².

Hence for every m ≥ 2,

  v_n = C₁P₁^{m−1}C₂ α⁻¹P₁^{−(m−2)}α ~ q₁P₁^{m−1}·P₁²q₁P₁⁻²·P₁^{−(m−2)} = q₁P₁^{m+1}q₁P₁^{−m} ~ w_m.

Nielsen reduction takes (q₁, P₁) to (y, x), so (q₁, P₁) is a basis.

*Trefoil part (fixed identities).* Let ψ: x ↦ q₁, y ↦ P₁⁻¹ and σ = ψ∘θ⁻¹. Then σ(θ(x)) = q₁ and σ(θ(y)) = P₁⁻¹, so σ(θ(s_m)) = q₁P₁^{−m}q₁P₁^{m+1} = w_m for every m. The computation (§7) gives, in G = G_{3,2},

  σ(x) = c x c⁻¹ z^{−1},  σ(y) = c y c⁻¹ z^{2}  (z = x³, central in G).    (W1)

Since z is central, σ(g) = c g c⁻¹ z^{d(g)} for all g, where d(g) = −e_x(g) + 2e_y(g) is a homomorphism. Now ab(θ(s_m)) = μ(θ)(2,−1) = (2,1) for every m, so d(θ(s_m)) = −2 + 2 = 0. Therefore

  w_m = σ(θ(s_m)) = c·θ(s_m)·c⁻¹ in G, for every m ∈ ℤ (in particular for every m ≥ 1).

This is (a). Equality in G is ordinary AC-equivalence of the second relator modulo the first (frozen moves; Round 24 Lemma G0).

*(b)* Rotating w_m⁻¹ = P₁^{−(m+1)}q₁⁻¹P₁^m q₁⁻¹ gives P₁^m q P₁^{−(m+1)} q = w_{a,b}(P₁, q) with a = m, b = m+1 and a + b = 2m+1. Round 27 Lemma 2.1(b) (Lean `twist_torus`) gives w_{a,b} = θ_b(x^{2m+1}y²). By Theorem 2.2(b) (Lean `matOf_twist_hidden`) its hidden reflection is M[[1,b−a],[0,−1]]M⁻¹ with M = [ab P₁ | ab q] = [[−5,−2],[−7,−3]] and b − a = 1, which equals [[−6,5],[−7,6]] for every m.

*(c)* Combine θ, the frozen path (a), the hidden reflection ρ of w_m (Round 24 `hidden_mem_stab`; Round 27 `twist_hidden_mem_stab`) and θ⁻¹. Then W_m ~AC θ⁻¹ρθ(W_m), and μ(θ⁻¹ρθ) = [[3,−4],[−1,1]]·[[−6,5],[−7,6]]·[[−1,−4],[−1,−3]] = [[−1,−13],[0,1]]. ∎

**Where the escape comes from (proved).** μ(σ) = μ(ψ)μ(θ)⁻¹ = [[2,5],[3,7]]·[[3,−4],[−1,1]] = [[1,−3],[2,−5]] = B·A⁻¹ ∈ Γ₀′ for (P,Q) = (3,2), and σ acts on Ḡ = ℤ/3∗ℤ/2 as conjugation by c̄ = xyx²yxyx²yx²yx.
- So the escaping partner is the image of the family's trivial partner θ(s_m) under an element of Stab₀ (up to inner automorphisms), with vanishing cocycle δ_{μ(σ)}(ab θ(s_m)) = 0. This is Round 27 Theorem 4.1(b).
- The cocycle vanishes for every m because ab(s_m) = (2,−1) does not depend on m. That is the whole reason the formula is uniform: the parameter m enters only through the exponents of θ(y), on which σ acts as a fixed conjugation.

### 1.3 Checks (computed)

`experiments/round28_escape_wfamily_uniform.py` checks every identity used above:
- (i)–(iii) and the basis property, letter for letter in F₂;
- (W1) by two independent methods in G_{3,2}:
  - the ℤ/3∗ℤ/2 normal form together with χ (Round 27 Lemma 1.1: g ↦ (ḡ, χ(g)) is injective);
  - the reduced Burau representation of B₃ ≅ ⟨x,y | x³y²⟩ (x ↦ σ₁σ₂, y ↦ (σ₁σ₂σ₁)⁻¹), which is faithful for B₃ (external, classical), with exact Laurent-polynomial arithmetic;
- the derived statements as spot checks:
  - w_m = cθ(s_m)c⁻¹ in G for m = −20,…,40 (normal form) and for 8 values of m (Burau);
  - v_n ~ w_m for m = 2,…,40;
  - the twist form for m = −20,…,40;
  - the reflection, μ(H_m) and the trace −11.

Output: `results/round28_escape_wfamily_uniform.txt` ("ALL CHECKS PASSED"). Round 27's coordinator-verified certificates for m = 2,…,10 (Lean for m = 2, 5) are consistent with Theorem W: same partners, same matrix.

### 1.4 What is not done

- No Lean proof of Theorem W for all m.
- The proof needs only Lean's existing `twist_torus`/`twist_hidden_mem_stab`, a frozen-move lemma for "s′ ∈ g s g⁻¹·⟨⟨r⟩⟩", and the two fixed identities (W1), which are explicit elements of ⟨⟨x³y²⟩⟩ that `decide` can check. The m-dependent step is pure group algebra in F₂/⟨⟨x³y²⟩⟩.
- This is a natural Round 29 formalisation target.
- Triviality of W_m was not analysed. GAP: trivial for m = 2, 3, 5, 6, 8, 9; order 120 for m = 4, 7, 10 (Round 27).

## 2. Theorem S: why the F-family candidates show no W-type escape

Setting: a T(2,P) family V (Q = 2) and a Ḡ-solution w (Round 27 §4.5) with v = ab(w). Let G ∈ Γ₀′ reduce v to v₀ = Gv with [v₀] ∈ F = {2/Q ≤ |r| ≤ P/2}.

**Theorem S.**
- (i) If P ≥ 5, the Stab₀-orbit of w contains at most two partner slopes, and they form one β̄_P-pair {u′, β̄_P u′}. In particular, if w is itself a partner, its orbit contains no partner other than w's own β̄_P-pair. The two reflections are conjugate by the family's own hidden reflection, so both lie inside or both outside any reference group containing it (Round 27 Remark 4.4).
- (ii) If P = 3 and v₀ = ±(1,±1) (the boundary case), the orbit can contain two pairs. For W_m (and U₁₇) the trivial partner θ(s_m) has v = (2,1), G = A⁻¹ and v₀ = (−1,1). Its own pair is the lift (N₀, s) = (S, β̄₃), and the escape pair is the lift (N₀, s) = (B⁻¹, I), with μ(σ) = BA⁻¹ (§1.2).

*Proof.*
- (i) By Round 27 Theorem 4.6 (case (a), [v₀] interior to F, which is automatic for P ≥ 5 by its remark), a translate σ(w) is a partner only if μ(σ) = s⁻¹N₀⁻¹G with s ∈ {I, β̄_P}, and with N₀ ∈ {I, S} chosen so that |det(v₀, N₀ρ₀)| = 1.
- Write v₀ = (a, b). Then det(v₀, ρ₀) = 2a − Pb and det(v₀, Sρ₀) = −(2a + Pb). If both had absolute value 1, then 2Pb ∈ {0, ±2}, so b = 0 (since P ≥ 2), and then 2a = ±1, which is impossible.
- So at most one N₀ occurs, and the two values of s give the slopes u′ and β̄_P u′.
- (ii) In case (b) of Theorem 4.6 with ε′ = −1, the candidates are N₀ ∈ {S, Sτ = B⁻¹}. For v₀ = (−1,1): det(v₀, Sρ₀) = det((−1,1),(3,−2)) = −1 and det(v₀, Sτρ₀) = det((−1,1),(3,−4)) = 1, so both occur.
- The trivial partner is the lift (N₀, s) = (S, β̄₃): s⁻¹N₀⁻¹G = β̄₃·S·A⁻¹ = AS·S·A⁻¹ = I. The escape is the lift (N₀, s) = (B⁻¹, I): s⁻¹N₀⁻¹G = B·A⁻¹ = μ(σ). ∎

(Computed sanity check: for P ∈ {3,5,7,9,11,13} and all primitive v with |v_i| ≤ 60 and χ(v) ≡ ±1 mod 2P, the reduced v₀ never has both |χ(v₀)| = 1 and |χ(Sv₀)| = 1.)

**Consequences.**
- *(proved)* For C4, R107, R137, U₁₈ᵃ, V20a, V20b, V20c, V22 and the members F(4,1,c+1,c) with |2c+1| ≥ 5, the W-mechanism (a χ-lift of the trivial partner within its own Stab₀-orbit) cannot produce an escape from the candidate's own two families. Both own relators are T(2,P) with P ≥ 5. (For C4 this does not cover the T(5,·) families of its junction component.)
- *(proved)* Any escape through a T(2,·) partner of these candidates' own families must come from a Ḡ-solution in a *different* Stab₀-orbit from the trivial partners: a second "orbit signature" in Round 27's language.
- *(computed)* Round 27 found a single signature per family for U₁₈ᵃ (height ≤ 300). The V-candidates also have a single signature per family, at height ≤ 150 (§5.3).
- So for the F-family, exactly three routes to an escape remain: (F1′) failing (an extra Ḡ-orbit), T(m≥3,·) junctions, or bridges.
- This is a uniform *structural* non-escape statement for the W-type mechanism. It is not a finiteness theorem.

## 3. Theorem F: F(4,1,c+1,c) is trivial iff c ≢ 1 (mod 3)

**Lemma F0 (proved).** Let 𝒢 = 𝒢(a,b,c,d) be the group of F(a,b,c,d), and put u = x^{−b}y and v = y^{−d}x.
- x^a y X^b y = x^{a+b}u² and y^c x Y^d x = y^{c+d}v², so x^{a+b} = u⁻² and y^{c+d} = v⁻² are central in 𝒢. Each commutes with a generating pair: (x, u), resp. (y, v).
- If the presentation is balanced with det = ±1, 𝒢 is perfect. Then 𝒢 = 1 iff 𝒬 := 𝒢/⟨x^{a+b}, y^{c+d}⟩ = ⟨x, y | x^{a+b}, u², y^{c+d}, v²⟩ = 1.
- Indeed, if 𝒬 = 1 then 𝒢 is abelian and perfect, hence trivial; the converse is clear.

**Theorem F (proved).** Let 𝒢_c be the group of F(4,1,c+1,c) = (x⁴yXy, y^{c+1}xY^cx), c ∈ ℤ, and n = 2c+1 (det = −1).
- (a) If c ≢ 1 (mod 3) (⟺ 3 ∤ n), then 𝒢_c = 1.
- (b) If c ≡ 1 (mod 3), then 𝒢_c/⟨x⁵, yⁿ⟩ ≅ A₅ and 𝒢_c ≅ SL(2,5).

*Proof.*
1. By Lemma F0, 𝒬_c = ⟨x, y | x⁵, (x⁻¹y)², yⁿ, (y^{−c}x)²⟩.
2. In 𝒬_c put w = y^{−c}. Then w² = y^{−2c} = y, because y^{2c+1} = 1, and ⟨w⟩ = ⟨y⟩ since n is odd. Put a = wx, so that a² = 1.
3. Then x = w⁻¹a, x⁻¹y = aw³ and x⁵ = (w⁻¹a)⁵. With b = w⁻¹, conjugating and inverting the relators gives

  𝒬_c ≅ ⟨a, b | a², bⁿ, (ab)⁵, (ab³)²⟩.

4. (a) If 3 ∤ n, then d = b³ generates ⟨b⟩, and b = d^k with 3k ≡ 1 (mod n).
   - The relators a², dⁿ, (ad)² define a quotient of the dihedral group D_n, in which ad^k is an involution. So (ad^k)⁵ = 1 becomes ad^k = 1.
   - Then d^{2k} = d^{2−2k} = dⁿ = 1, so d^{gcd(n,2)} = d = 1, and a = 1.
   - Hence 𝒬_c = 1, so 𝒢_c = 1 by Lemma F0.
5. (b) If 3 | n, put e = b³. Then b commutes with e and aea = e⁻¹, by (ab³)² = 1, so ⟨e⟩ is normal.
   - 𝒬_c/⟨e⟩ = ⟨a, b | a², b³, (ab)⁵⟩ ≅ A₅ (the (2,3,5) triangle group; external, classical) is perfect.
   - The conjugation action 𝒬_c → Aut⟨e⟩ has abelian image and kills ⟨e⟩, so it factors through A₅ and is trivial. Hence e = e⁻¹. Since e has odd order, e = 1 and 𝒬_c ≅ A₅.
   - So 𝒢_c is a perfect central extension of A₅, hence a quotient of SL(2,5), the universal central extension (Schur multiplier ℤ/2; external).
   - Finally, X = [[0,1],[4,3]] and Y = [[0,2],[2,1]] ∈ SL(2,5) satisfy both relators for c = 1 and generate SL(2,5). Also Y³ = ±I is central, so Y^{c+4}XY^{−(c+3)}X = Y^{c+1}XY^{−c}X, and the same matrices work for every c ≡ 1 (mod 3). So |𝒢_c| = 120 and 𝒢_c ≅ SL(2,5). ∎

**Checks (computed).**
- `experiments/round28_escape_ffamily_period.py` checks:
  - the identities of Lemma F0;
  - the matrices: both relators for every c ≡ 1 (mod 3) in [−29, 31], failure for every c ≢ 1 in [−10, 10], and the generated group of order 120.
- A GAP batch (coset enumeration, generated by the same script) gives |𝒬_c| = 60 and |𝒢_c| = 120 for every c ≡ 1 (mod 3), and |𝒬_c| = |𝒢_c| = 1 otherwise, for all c ∈ [−10, 30] (`results/round28_escape_ffamily_gap.txt`). This independently confirms Round 27's values for c ≤ 10.

**Consequence.** The C4-subfamily F(4,1,c+1,c) with c ≢ 1 (mod 3) consists of balanced presentations of the trivial group for **every** such c: C4 (c = 2), R107 (3), V20b (5), V22 (6), F(4,1,9,8), F(4,1,10,9), …. Each has an order-12 certified group: Proposition 1.9 of Round 27 gives the hidden group D₆, since (a−b)(c−d) = 3. So there are infinitely many D₆-candidates, and by Theorem S the W-mechanism cannot eliminate any of them. Whether any of them escapes otherwise is **open**.

## 4. The exact T(m,·) engine

**Lemma 2.1′ (twist form for T(m,·); proved, as Round 27 Lemma 2.1).** Let m ≥ 2 and gcd(m,n) = 1. Let w ~ θ(xⁿy^m)^{±1} with twist slope u = ab θ(x), and fix p = c(u) (Christoffel word) and a complement q.
- Then w is conjugate to W_{n,s} = p^{n+s} q (p^s q)^{m−1} = θ_s(xⁿy^m), with θ_s: x ↦ p, y ↦ p^s q, or to its inverse, for some s ∈ ℤ.
- Proof: θ(x) ~ p and θ(y) = p^i q^{±1} p^j, as in Round 27; then s = i + j.

**Partner condition.**
- ab(W) = (n + ms)u + m·ab(q), so χ(W) = εχ₀ forces n + ms = N := (εχ₀ − mχ(q))/χ(u). One integer parameter s remains, and n = N − ms. gcd(n, m) = 1 is automatic.
- |n| = 1 means a primitive partner, i.e. U is AC-trivial (flagged). |n| = 2 means a T(2,m) word (covered by m = 2 at its own slope). |n| ≥ 3 with m ≥ 3 gives a new T(min,max) family.
- Admissible slopes: det(u, ab W) = ±m with χ(ab W) = ±1. In the basis (v₀, ρ₀) with χ(v₀) = 1 this reads u = αv₀ + βρ₀ with β ≡ ±m (mod α) and gcd(α, m) = 1. These are enumerated directly. Moreover |N| ≤ m(P+Q) + m + 1, because the Farey parent q satisfies |χ(q)| ≤ max(|χ(u)|, P+Q).

**Exact window (proved, as Round 27 Theorem 3.2).**
- In Ḡ the word is γ^{N−(m−1)s} η (γ^s η)^{m−1}.
- Elliptic γ: only s mod ord(γ) matters.
- Hyperbolic γ: once every γ-block keeps ≥ L+2 untouched syllables and the big block has the opposite sign, the next step inserts m−1 periods at untouched period boundaries of each block. The reduction is otherwise unchanged, and the cyclic length grows by 2(m−1)L. So the window is finite and exact.

**New families and frame comparisons.**
- A partner W = θ_s(xⁿy^m) of V (m ≥ 3, |n| ≥ 3) gives the state (x^Py^Q, W) of V. Pulling back by θ₂ = θ_s∘(x↦X if n < 0)∘(swap if |n| < m) gives V′ = Fam(x^{P′}y^{Q′}, θ₂⁻¹(x^Py^Q)) with frame Φ_V μ(θ₂).
- θ₂⁻¹ is applied through the Stern–Brocot path of u (runs of y ↦ x^{−k}y and x ↦ xy^{−k}), and each rebuilt representative is checked by applying θ₂ forward.
- Two occurrences of one family key give Φ₁Φ₂⁻¹ ∈ ±Ŝ(U). Proof: γ₁γ₂⁻¹(U) ~AC γ₁(state₂) ~AC γ₁(state₁) ~AC U.
- New families are explored recursively (BFS by depth, capped by `--maxfam`).

**Validation (computed).**
- *m = 2 against the Round 27 engine* (V20a, H = 2000):
  - identical admissible-slope counts (4,535 and 3,410), partner slopes and reflections;
  - 8 rebuilt words verified (word key plus Whitehead type);
  - 1.9 s instead of 62 s.
- *U₁₇:* (5,7) → [[19,−40],[9,−19]] and (16,7) → [[1,−13],[0,−1]] are re-found, flagged as escapes.
- *C4, m = 5, height 300:*
  - The T(2,5) families yield T(5,7), T(5,8), T(5,17), T(5,18), T(5,23) and T(5,27) families, as in the Round 26/27 skeleton.
  - With all 57 known C4 families loaded, 148 of the new-family occurrences have keys of known families. All 148 frame comparisons are in D₆, a check of the frame computation against the skeleton's independently computed frames.
  - 80 further occurrences are families not in the L_t = 150 list: longer members of C4's infinite progressions.

## 5. Searches and bounds (computed; nothing outside the certified groups)

### 5.1 Order-12 candidates

"Height" means twist height max(|u₁|,|u₂|), at every partner length. "m = 3–13" means T(m,·) partners for each m = 3,…,13, with every new family explored again (all m) to depth 2.

| candidate | families | T(2,·), Round 27 engine | T(2,·), new engine | T(m,·), m = 3–13 (height ≤ 2000, depth 2) | escapes |
|---|---|---|---|---|---|
| V20a | T(2,7), T(2,9) | H = 2000: 4 partner slopes, all in G₁₂ | H = 10,000: same 4 (27,264 + 20,615 admissible slopes) | no partner with \|n\| ≥ 3; only n = ±2 hits (the known T(2,·) junction words seen from the other side) | 0 |
| V20b | T(2,5), T(2,11) | H = 2000: 4, in G₁₂ | H = 10,000: same 4 | no partner with \|n\| ≥ 3; n = ±2 hits only (m = 5, 11) | 0 |
| V20c | T(2,5), T(2,11) | H = 2000: 4, in G₁₂ | H = 10,000: same 4 | no partner with \|n\| ≥ 3; n = ±2 hits only (m = 5, 11) | 0 |
| V22 | T(2,5), T(2,13) | H = 2000: 4, in G₁₂ | H = 10,000: same 4 | no partner with \|n\| ≥ 3; n = ±2 hits only (m = 5, 13) | 0 |
| U₁₈ᵃ | T(2,5), T(2,9) | (Round 27: H = 2000, 4) | H = 4000: same 4 (14,413 + 7,424 admissible slopes) | m = 3–11 only, height ≤ 1000, depth 1: no partner with \|n\| ≥ 3; n = ±2 hits only (m = 5, 9) | 0 |
| R325 | T(2,3) | (Round 27: H = 2000, none) | H = 4000: no partner (25,841 admissible slopes) | m = 3–11 only, height ≤ 1000, depth 1: no partner at all | 0 |
| C4 | 57 known families | (Round 27: H = 2000, 19) | not rerun; validation pass only (H = 300, depth 0): 148 frame comparisons with known families, all in D₆ | not rerun except m = 5 in the validation pass (H = 300): 148 new-family occurrences with known keys (frames in D₆) and 80 with keys outside the L_t = 150 list (longer members of the known progressions) | 0 |

*Second checks.* The m = 2 results agree with the Round 27 slope engine (a separate code path) at H = 2000 for all four V-candidates: the same 4 partner slopes and reflections each. Every partner word the new engine finds is rebuilt and verified by word key and Whitehead type (0 verification failures in all runs). The absence of T(m≥3,·) partners agrees with the Round 27 deep skeleton at L_t = 150, which found exactly the two own families for each V-candidate; that search is bounded by partner length rather than twist height. Every admissible slope was decided ("undecided 0" in every summary line).

**Caveat: the m ≥ 3 branch is not validated (found at the end of the round).** In the order-4 pass the engine rebuilt and checked T(m≥3,·) partner words for the first time; the V-candidate, U₁₈ᵃ and R325 runs had no |n| ≥ 3 hits to rebuild.
- All m = 2 words verified.
- Many m ≥ 3 words verified too, e.g. E63's known T(3,4) junction at slopes (2,1) (m = 3) and (7,3) (m = 4).
- But 75 of the 251 rebuilt m ≥ 3 words failed verification (wrong Ḡ-key), in 29 of the 37 classes (§5.2). In E63 the failures sit at the β̄₅-paired slopes (3,1) and (8,3) of the verified ones. The new families built there have the key of the known T(3,4) family, with frame ratio in the reference group.
- *Hand check of one failure (E63, slope (3,1), m = 3, s = −3, n = 4; proved by hand, script-checked).*
  - Take p = xxxy and q = x. Then χ(q) = 2, which matches the engine's N = (1 − 3·2)/1 = −5.
  - The twist-form word p q (p⁻³q)² reduces cyclically to xyxYXXXYXXXYXXYXXXYXXXY.
  - Its Ḡ-class (cyclic x-exponents 1,1,2,2,3,2,2) and χ = 1 equal the family's, so by Round 27 Lemma 1.1 it is a genuine state of the family.
  - The engine's rebuilt word yxYXXXYXXXYYXXXYXXXYX has a different Ḡ-class (after merging the y² = 1 syllable its cyclic x-exponents do not match), so it is not a state.
  - Checked by script as well: free and cyclic reduction, χ and the Ḡ-exponents.
  - So in this case the decision step is right and the word rebuild is wrong.
- The rebuild bug is not located, and the decision step is supported, not proved correct. **Unresolved.**
- Until this is fixed, every m ≥ 3 statement of this report (no |n| ≥ 3 partner for V20a/b/c, V22, U₁₈ᵃ, R325; the order-4 m ≥ 3 pass) is **heuristic**, not computed. The m = 2 statements are unaffected: they are checked against the Round 27 engine and the gbar lifts.

### 5.2 Order-4 survivors (37 classes)

- **Family files.** Regenerated by the Round 26 skeleton at L_t = 100 (`--nocache`). E65, E289, E203 and E491 have 15, 9, 5 and 5 families with full representatives; the other 33 classes have 2.
- **Round 27 engine, height 1000:** 37/37 classes clean: 48 partner slopes in total, all reflections in the class's reference group, 0 primitive partners, 0 verification failures. 34 classes have exactly one partner slope (the known junction; this includes E65 with 15 families); E203 has 4, E491 has 3, E289 has 7. No escape.
- **New engine (m = 3,…,7 to height 400, m = 2 to height 1000; depth 1):** all 37 classes run. 125 families explored, 25 of them new T(m,·) families found at depth 1; 331 partner slopes.
  - 325 frame comparisons, all in the reference groups. 0 reflections outside the reference group, 0 primitive partners, 0 escapes.
  - Rebuilt words: all 124 m = 2 words verified. Of the 251 m ≥ 3 words, 176 verified and 75 failed (m = 3: 25, m = 4: 16, m = 5: 17, m = 6: 4, m = 7: 13), in 29 classes; see the §5.1 caveat.
  - Many order-4 classes have genuine, verified T(3,·)–T(7,·) junctions (E63's own second family is T(3,4)). This is unlike the order-12 candidates, whose m ≥ 3 hits are all n = ±2.
- The eleven T(2,3) classes (E64, E65, E68, E72, E87, E89, E130, E136, E170, E241, E374) are the only order-4 classes where the Theorem S(ii) boundary mechanism is possible. None of them shows a second pair in its T(2,3) family in this range.

### 5.3 Ḡ-solutions (gbar engine, heights 60 and 150)

`round27_twisted_gbar --exactlift` at height ≤ 60 (1–3 s per candidate; computed). Every family of V20a, V20b, V20c and V22 has:
- exactly one Γ₀′-orbit of slopes carrying a Ḡ-solution, and exactly one orbit signature;
- exact χ-lifts (Theorem 4.6) giving exactly 2 partner slopes, the family's own β̄_P-pair;
- 0 lifts outside the reference group, 0 boundary-reduced solutions, 0 undecided slopes.

| family | slopes with a Ḡ-solution | Ḡ-solutions | canonical slope | lifts | partner slopes (u, source reflection) |
|---|---|---|---|---|---|
| V20a T(2,7) | 152 | 304 | (3,1) | 608 | (3,1) [[1,0],[−3,−1]]; (4,1) [[2,1],[−3,−2]] |
| V20a T(2,9) | 114 | 228 | (3,1) | 456 | (3,1) [[1,1],[0,−1]]; (6,1) [[2,1],[−3,−2]] |
| V20b T(2,5) | 276 | 1104 | (1,1) | 2208 | (1,1) [[1,0],[−1,−1]]; (4,1) [[2,3],[−1,−2]] |
| V20b T(2,11) | 78 | 156 | (5,1) | 312 | (5,1) [[1,3],[0,−1]]; (6,1) [[2,3],[−1,−2]] |
| V20c T(2,5) | 298 | 596 | (2,1) | 1192 | (2,1) [[1,0],[−3,−1]]; (3,1) [[2,1],[−3,−2]] |
| V20c T(2,11) | 84 | 168 | (4,1) | 336 | (4,1) [[1,1],[0,−1]]; (7,1) [[2,1],[−3,−2]] |
| V22 T(2,5) | 276 | 1104 | (1,1) | 2208 | (1,1) [[1,0],[−1,−1]]; (4,1) [[2,3],[−1,−2]] |
| V22 T(2,13) | 62 | 124 | (6,1) | 248 | (6,1) [[1,3],[0,−1]]; (7,1) [[2,3],[−1,−2]] |

- *Second check (computed).* The lifted partner list equals the slope engine's list at height 10,000, slope by slope and with identical source reflections, for all 8 families. The two routes are independent: Γ₀′-translation of Ḡ-solutions against a per-slope decision.
- *Height 150 (computed, 23–24 s per candidate).* Every family again has exactly 1 orbit and 1 signature, with 2 partner slopes in its Stab₀-orbit: none of height > H, 0 outside the reference group, 0 undecided.
- *Reading.* So (F1′) holds in its single-orbit form for the four V-candidates up to height 150. By Theorem S, a T(2,·) escape from their own families would need a second Ḡ-orbit of height > 150. **Open** beyond that height.

### 5.4 Not done this round

- **Decisive presentations directly** (mandate 4): no bidirectional or relator-targeted closed search was run. The compute queue was used for the exact engines above, which cover partner lengths no closed search reaches. Bounds from earlier rounds stand: V20a closed to canonical length 39; C4 7·10⁵ orbits at cap 33.
- **Bridges through non-torus states and skeleton runs at partner length 300–500** (mandate 2): not run. The T(m,·) engine replaces the skeleton's torus-junction search per slope at all partner lengths, but it sees only states with a torus relator; bridges remain outside every exact engine.
- **Certificates** (mandate 5): no escape was found for any candidate, so there was nothing to certify. Theorem W is a proof for all m, and Round 27's certificates cover m = 2,…,10.
- **Lean:** none this round (§1.4).

## 6. What is and is not shown

- **Proved:**
  - Theorem W: W_m ~AC H_m(W_m) and Ŝ(W_m) infinite, for all m ≥ 1, modulo the two fixed trefoil identities (W1), which are computed with two independent checks.
  - Theorem S.
  - Lemma F0 and Theorem F.
  - Lemma 2.1′ and the exact window for T(m,·).
- **Computed, bounded:** every m = 2 and gbar statement of §5. No candidate escapes in the ranges searched.
- **Heuristic:** the m ≥ 3 statements of §5 (unexplained verification failures in the m ≥ 3 branch, §5.1 caveat).
- **Not shown:**
  - finiteness of Ŝ for any candidate;
  - any negative answer to a decisive question;
  - (F1′);
  - control of bridges.

  A disproof along this route still needs all of Round 27's (G1)–(G4).

## 7. Reproduction

From the repository root; B = /tmp/claude-0/s/481689775154/scratchpad/escape. Heavy runs used `nice -n 10` and `ulimit -v 3000000`, single-threaded, one at a time.

```
g++ -O2 -march=native -std=c++17 -o $B/mslopes experiments/round28_escape_mslopes.cpp
g++ -O2 -march=native -std=c++17 -o $B/r27slopes experiments/round27_twisted_slopes.cpp
g++ -O2 -march=native -std=c++17 -o $B/r27gbar experiments/round27_twisted_gbar.cpp
g++ -O2 -march=native -std=c++17 -o $B/r26skel experiments/round26_families_skeleton.cpp
# Theorems W and F
python3 -B experiments/round28_escape_wfamily_uniform.py           > results/round28_escape_wfamily_uniform.txt
python3 -B experiments/round28_escape_ffamily_period.py $B/ffam.g  > results/round28_escape_ffamily_period.txt
gap -q -o 2g $B/ffam.g                                              > results/round28_escape_ffamily_gap.txt
# family files of the V-candidates (copies: results/round28_escape_families_{v20a,v20b,v20c,v22}.fam):
#   FAM lines of the L_t=150 sections of results/round27_newcand_deep_skeletons.txt, converted with
#   python3 -B experiments/round27_twisted_famfile.py v20a <section> > v20a.fam   (likewise v20b, v20c, v22)
# validation
$B/mslopes --families v20a.fam --H 2:2000 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --verify 3000          # = r27slopes --H 2000
$B/mslopes --families results/round27_twisted_families_u17.fam --H 2:2000 --ref d6 --verify 3000
$B/mslopes --families results/round27_twisted_families_c4.fam --H 5:300,2:300 --ref d6 --depth 0      # 148 FRAMECMP, all in D6
# production (summarised in results/round28_escape_prod_summary.txt)
$B/mslopes --families v20a.fam --H 2:10000 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --verify 2000 --depth 0
$B/mslopes --families v20a.fam --H 3:2000,4:2000,...,13:2000,2:2000 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --verify 2000 --depth 2 --maxfam 300 --emit v20a_mall_fams.txt
#   likewise v20c (same ref), v20b and v22 (ref "1,3,0,-1;-1,0,1,1;-1,0,0,-1")
$B/mslopes --families u18a.fam --H 2:4000,3:1000,...,11:1000 --ref "1,-1,0,-1;-1,0,-3,1" --verify 1500 --depth 1 --maxfam 100
$B/mslopes --families r325.fam --H 2:4000,3:1000,...,11:1000 --ref "-1,0,-1,1;-1,0,0,-1;1,0,1,-1;-1,1,0,1" --verify 1500 --depth 1 --maxfam 100
#   (u18a.fam, r325.fam = results/round27_twisted_families_{u18a,r325}.fam)
$B/r27slopes --families v20b.fam --H 2000 --ref "1,3,0,-1;-1,0,1,1;-1,0,0,-1" --verify 3000           # likewise v20a, v20c, v22
# order-4 survivors (list and references: headers of results/round27_newcand_order4_L150.txt)
$B/r26skel --source <U> --Lt 100 --ref <H> --nocache --maxfam 400 > E.txt
python3 -B experiments/round27_twisted_famfile.py E E.txt > E.fam
$B/r27slopes --families E.fam --H 1000 --ref <H> --verify 2000
$B/mslopes --families E.fam --H 2:1000,3:400,4:400,5:400,6:400,7:400 --ref <H> --verify 1500 --depth 1 --maxfam 100 --emit E_ms_fams.txt
# gbar
timeout 90 $B/r27gbar --families v20a.fam --H 60 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --exactlift    # likewise v20c; v20b, v22 with ref "1,3,0,-1;-1,0,1,1;-1,0,0,-1"
timeout 45 $B/r27gbar --families v20a.fam --H 150 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --exactlift   # same four; outputs gzipped
# summaries: results/round28_escape_prod_summary.txt, results/round28_escape_order4_summary.txt (collected from the logs)
```

## Leads for Round 29

1. **Formalise Theorem W in Lean for all m.** All ingredients exist (`twist_torus`, `twist_hidden_mem_stab`, the Round 24 stabiliser API). What is new: two explicit elements of ⟨⟨x³y²⟩⟩ for (W1), a frozen-move lemma, and m-uniform group algebra in F₂/⟨⟨x³y²⟩⟩. Theorem F(a) is also short enough to formalise (dihedral argument).
2. **Theorem S reduces every F-family escape to a second Stab₀-orbit of ℤ/P∗ℤ/2-solutions.**
   - Prove (F1′) in the "single orbit" form: every Ḡ-solution of the families of C4, U₁₈ᵃ and V20a is Stab₀-equivalent to the trivial partner. With Theorem S this would prove that the T(2,·) junction graph of these classes is exactly their own two families.
   - Together with the computed absence of T(m≥3,·) partners (§5), the remaining gap would be bridges alone. This is now the sharpest formulation of the finiteness problem for the D₆ candidates, and it is uniform over the infinite family F(4,1,c+1,c), c ≢ 1 (mod 3), from Theorem F.
3. **Fix, then push, the T(m,·) engine.**
   - First resolve the m ≥ 3 verification failures (§5.1 caveat). Test: rebuild the failing E63 words at slopes (3,1) and (8,3) with the inverse or ε-flipped orientation and compare the Ḡ-keys. Then rerun the m ≥ 3 passes of §5; they take minutes.
   - It is fast enough to run all order-12 and order-4 candidates at height 10⁴ for m = 2 and 10³ for m ≤ 20, in a few CPU-hours.
   - The C4 component (infinitely many T(5,·) and T(2,n) families) needs a uniform treatment of the progressions. The engine's elliptic-slope output lists them explicitly and could seed a periodicity proof like Round 26's `FamiliesC4.lean`.
   - Bridges (non-torus states) remain outside every exact engine.

## Files (all new)

- Report: `research/round-28-escape.md`.
- Programs:
  - `experiments/round28_escape_mslopes.cpp` (exact T(m,·) engine, recursive families, frame comparisons);
  - `experiments/round28_escape_wfamily_uniform.py` (Theorem W checks, two independent equality tests in B₃);
  - `experiments/round28_escape_ffamily_period.py` (Theorem F checks, SL(2,5) matrices, GAP batch generator).
- Results:
  - `results/round28_escape_wfamily_uniform.txt`, `results/round28_escape_ffamily_period.txt`, `results/round28_escape_ffamily_gap.txt`;
  - `results/round28_escape_families_{v20a,v20b,v20c,v22}.fam`;
  - `results/round28_escape_validation.txt`;
  - `results/round28_escape_prod_summary.txt` (job log, every partner-slope line, new-family and frame-comparison lines, and the totals of all production runs);
  - `results/round28_escape_order4_summary.txt`, `results/round28_escape_gbar_{v20a,v20b,v20c,v22}_H60.txt` and `_H150.txt.gz`.
- Certificates: none (no escape found).

## References

- Internal:
  - research/round-27-twisted.md (Lemma 2.1, Theorems 2.2, 3.2, 4.1, 4.6, Remark 4.4; Lean `twist_torus`, `matOf_twist_hidden`, `twist_hidden_mem_stab`);
  - research/round-27-newcand.md (W-family, Proposition 1.9, survivors, Conjecture 4.1);
  - research/round-26-families.md; Round 24 Lean `hidden_mem_stab`.
- External:
  - J. S. Birman, *Braids, Links, and Mapping Class Groups*, Princeton 1974 (Burau representation of B₃ faithful; B₃ ≅ ⟨a,b | a³ = b²⟩).
  - H. S. M. Coxeter, W. O. J. Moser, *Generators and Relations for Discrete Groups*, Springer (triangle group (2,3,5) ≅ A₅).
  - I. Schur (1911) / G. Karpilovsky, *The Schur Multiplier* (M(A₅) = ℤ/2, universal central extension SL(2,5)).
  - J.-P. Serre, *Trees* (free products).
