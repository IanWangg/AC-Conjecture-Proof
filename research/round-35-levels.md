# Round 35 — levels track: level 3 of L24_53 in Lean; chain amalgams decide the coordinate route

2026-12-14. Researcher: `levels`. Starting point: [Round 34 levels report](round-34-levels.md) (§4 Theorem 4.1), [Round 33](round-33-levels.md).

**No disproof is claimed.** Closing levels is evidence *for* AC-triviality of the tower quotients, not against the conjecture. Nothing below is an obstruction.

Setting and notation as in Round 34: AK(3) = (x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹); tower Q_m(R) = ⟨x, y | R^m⟩; "level m closed" means AK(3) ~AC a basis in Q_m(R). X = x⁻¹, Y = y⁻¹. Coordinate route (Round 32 §4): if (u, v) ~AC AK(3) in F₂ and the cokernel G_m(u) = ⟨x, y | u, R^m⟩ is metabelian (in practice cyclic), level m is closed (TH05 Theorem 1⁺ = Lean `pair_metabelian_cokernel`). Labels: Lean (theorem name) / proved / computed (command + second check) / conjectured / heuristic / external / open.

BG coordinate (Round 34 §4): u′ = XYxYXyxyy, v′ = XYxxyXXYXyxy, R = L24_53 = XXYxyXyxYxyXYYXyxyXYxyxY, p = XXyxYXYxx, q = Y, w = YXYx. The substitution σ: x ↦ Y, y ↦ X maps the Baumslag–Gersten relator (tat⁻¹)a(tat⁻¹)⁻¹a⁻² (a = x, t = y) to u′, so in ⟨x, y | u′⟩ the pair a = Y, t = X satisfies the BG law.

## 0. Summary

| # | Result | Label |
|---|---|---|
| 1 | **Level 3 of L24_53 is one Lean theorem**: `ACResearch.Round35.LevelsL2453L3.level3_L2453` (every surjection φ: F₂ ↠ Q with φ(R)³ = 1) and `level3_L2453_Q` (Q = ⟨x, y \| R³⟩). Ingredients: the two Britton facts as explicit products of 3 and 6 conjugates of u′^{±1} (`d1_ok`, `d2_ok`), q⁷ = 1 in H₃ from a 637-atom derivation (`d7_ok`, `h3_q7`), Baumslag's argument (`baumslag7`), cyclicity (`cyc_L2453`), and a generic wrapper `level_of_coordinate`. `#print axioms`: `propext`, `Classical.choice`, `Quot.sound` (no sorry, no native_decide). | Lean |
| 2 | **Chain-amalgam theorem** (Thm 2.1): if the kernel K of G → ℤ is a line of copies of a vertex group V glued along cyclic subgroups ⟨β_j⟩ = ⟨α_{j+1}⟩, an explicit order descent ends at V̄ = image of V in K, and K = 1 iff V̄ = 1; if α, β have infinite order, V embeds in K. With an edge law β^k α β^{-k} = α² and V = ⟨α, β⟩ (Thm 2.2): **K = 1 iff α or β has finite order in V.** | proved |
| 3 | **Exact criterion for u′** (Cor 2.3): for every m, ⟨x, y \| u′, R^m⟩ is cyclic iff q has finite order in H_m = ⟨p, q \| p²qp⁻²q⁻², (p⁻¹q)^m⟩. If q has infinite order, H_m embeds in the cokernel; H₄ is non-metabelian and H₆ non-solvable, so if ord q = ∞ in H₄ (H₆), u′ cannot close level 4 (6) by any coordinate-route argument. m = 2, 3: q has order 1, 7 (closures). m ≥ 4: **open**. | proved; computed |
| 4 | **H₄ facts**: H₄^ab = ℤ/4; the solvable residual of H₄ is the kernel of H₄ ↠ H₄/⟨⟨q⁹⟩⟩ (order 972 = 4·3⁵) and is perfect, so every solvable quotient of H₄ has q of order dividing 9; if q has finite order N in H₄ then 9 \| N. In every 2×2 representation over a field of characteristic 0, and in every metabelian quotient, q has finite order; H₄ has no quotient isomorphic to 30 small simple groups. So solvable quotients can never show ord q = ∞ (BG phenomenon). **Prop 2.5**: ord q = ∞ in H_m iff BS(1,2) embeds in H_m ≅ (BS(1,2) ∗ ℤ/m)/⟨⟨t⁻¹(qc⁻¹)²⟩⟩ (a Freiheitssatz question). | computed; proved |
| 5 | **Width scan** of all 12 256 Alexander-filtered cap-24 coordinates × 8 towers (Magnus–Moldavanskii rewriting, 25 twists): width-1 coordinates exist (308 for L20_5 and L24_53, 138 for each other tower), but R always has width 2; no (1,1) case. | computed |
| 6 | **Root coordinates** (§3): 8 coordinates (2 for L20_5, 6 for L24_53, u′ among them) have a BS(1,2) vertex law and R of width 1 in n-th-root generators; for all 8 the vertex group is ≅ H_m (proved by hand), so **Cor 2.3 holds verbatim: for each of these 8 coordinates u, G_m(u) is cyclic iff q has finite order in H_m** (and for m = 4, 6 a non-cyclic G_m(u) is non-metabelian, so the coordinate route through u works iff ord q < ∞). Felsch: m = 2, 3 trivial (descent ends in 1, confirmed by direct enumeration); m = 4, 5, 6 undecided. No root coordinate for the other six towers; all 136 BS(1,2)-type width-(1,2) cases give window groups > 5·10⁴ cosets at m = 2, 3, 4 (§3.3). | proved; computed |
| 7 | Obstructions: none found; no invariant separating AK(3) from a basis in any Q_m(R). K₃ (question 4): not attempted. | — |

## 1. Lean closure of level 3 of L24_53

Files: `lean/ACResearch/Round35/LevelsL2453Cert.lean` (generated certificate data) and `lean/ACResearch/Round35/LevelsL2453L3.lean` (proof).

**Main theorem** (Lean, `ACResearch.Round35.LevelsL2453L3.level3_L2453`):

```lean
theorem level3_L2453 {Q : Type u} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    (hR : φ R2453 ^ 3 = 1) : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2)
theorem level3_L2453_Q : ACEquiv (πw (R2453 ^ 3) ∘ Cert.decode QnUniformCert.ak3)
    (πw (R2453 ^ 3) ∘ basis 2)
```

Structure of the proof:

1. **AC path** AK(3) ~AC (u′, v′): Round 34 `acEquiv_bgcoord` (target (v′, u′)) followed by a swap (`acEquiv_coord`).
2. **Britton facts as derivations** (Lean, `ACResearch.Round35.LevelsL2453Cert.d1_ok`, `d2_ok`, both `decide` on free-group words via Round 30's `foldA`):
   - W1 = p²qp⁻²q⁻² is a product of **3** conjugates of u′^{±1}: conjugators XXyx, XYxYXyXyx, 1.
   - W2 = wRw⁻¹(p⁻¹q)⁻¹ is a product of **6** conjugates of u′^{±1}: conjugators YXy, XYYXyxyXYxyyx, XYXyx, XXyx, XXyxY, XXyxy.
   These were extracted from the Britton reduction in the BG group by a tracking implementation (`experiments/round35_levels_bgderiv.py`: rules ba → aab etc. in the BG normal form, each rule application recorded as one conjugate of the relator). Second check: free expansion in Python and the Lean `decide`.
3. **q⁷ = 1 in H₃** (Lean, `d7_ok`, `h3_q7`): a derivation of y⁷ from h0 = x²yx⁻²y⁻² and h1 = (y⁻¹x)³ with **637** atoms (max conjugator length 10), extracted from a coset table of H₃ (order 168) by Round 30's ProofTC; `h3_q7 : P²QP⁻²Q⁻² = 1 → (Q⁻¹P)³ = 1 → Q⁷ = 1` in every group.
4. **Baumslag's argument** (Lean, `baumslag7`): in any group, (tat⁻¹)a(tat⁻¹)⁻¹ = a² and a⁷ = 1 imply a = 1. With b = tat⁻¹ (a conjugate of a, so b⁷ = 1), `conj_pow_two_pow` gives a = b⁷ab⁻⁷ = a^(2⁷) = a^128, hence a^127 = 1, and gcd(127, 7) = 1 gives a = 1.
5. **Cyclicity** (Lean, `cyc_L2453`): every ρ: F₂ → M with ρ(u′) = 1 and ρ(R)³ = 1 kills y. (From 2: ρ(p)²ρ(q)ρ(p)⁻² = ρ(q)² and ρ(p⁻¹q) is conjugate to ρ(R), so (ρ(q)⁻¹ρ(p))³ = 1; by 3, ρ(q)⁷ = 1; since q = Y = a, by 4, ρ(Y) = 1.)
6. **Wrapper** (Lean, `level_of_coordinate`): a copy of Round 30's `level_of_witness` in which the metabelian hypothesis is replaced by a cyclicity hypothesis "∀ M ρ, ρ(s) = 1 → ρ(R)^n = 1 → ρ(c) = 1" with ⟨c, d⟩ = F₂; it ends with TH05 Theorem 1⁺ (`pair_metabelian_cokernel`). Here c = Y, d = X, and the basis pair (y, x⁻¹y) with the exponent sums of (u′, v′) (`acEquiv_pq`, `check_pq` by `decide`).

`#print axioms` (all in the files): `d1_ok`, `d2_ok`, `d7_ok`, `baumslag7`: [propext]; `h3_q7`, `cyc_L2453`, `level_of_coordinate`, `level3_L2453`, `level3_L2453_Q`: [propext, Classical.choice, Quot.sound]. No `sorry`, no `native_decide` (grep). Compilation: `LevelsL2453Cert.lean` 42 s.

Reproduction:
```
python3 -B experiments/round35_levels_bgderiv.py --lean lean/ACResearch/Round35/LevelsL2453Cert.lean \
    --json certificates/round35_levels_L2453_m3_derivations.json
export PATH=$HOME/.elan/bin:$PATH; cd lean
lake build ACResearch.Round35.LevelsL2453Cert
nice -n 5 lake env lean ACResearch/Round35/LevelsL2453L3.lean
```
The JSON certificate holds all three derivations with u′, v′, R, p, q, w.

Status of level 3: closed in Lean for **every** listed orbit now that L24_53 is done (the others since Rounds 30–33).

## 2. Chain amalgams: when does a coordinate close a level?

### 2.1 Setting

Let u be a coordinate, normalised by Nielsen moves so that ⟨x, y | u⟩ ↠ ℤ, x ↦ 1, y ↦ 0. The kernel of G_m(u) → ℤ is K_m = ⟨a_h (h ∈ ℤ) | û_h, R̂_h^m⟩ (Magnus–Moldavanskii, a_h = x^h y x^{-h}). G_m(u) is cyclic iff K_m = 1. When suitable generators e_j make every relator live in a window {e_j, e_{j+1}}, K_m is a **chain amalgam**: the colimit of copies V_j of one 2-generator group V = ⟨α, β | …⟩ with β_j = α_{j+1}.

### 2.2 Theorems

**Theorem 2.1** (proved). Let V be a group, α, β ∈ V, and K the colimit of the line of copies V_j (j ∈ ℤ) with β_j identified with α_{j+1}. Put V⁽⁰⁾ = V and V⁽ᵏ⁺¹⁾ = V⁽ᵏ⁾/⟨⟨α^N, β^N⟩⟩ with N = gcd(ord α, ord β) in V⁽ᵏ⁾ (nothing is added when both orders are infinite). The sequence stops after finitely many steps at V̄, in which ord α = ord β; K is the colimit of the line of copies of V̄, and V̄ → K is injective. Hence K = 1 iff V̄ = 1, and if α and β have infinite order in V, then V embeds in K.

*Proof.* The shift V_j → V_{j+1} induces an automorphism of K that maps the image of α_j to that of α_{j+1} = β_j, so the images of α and β in K have equal order, dividing both orders in V⁽ᵏ⁾; therefore α^N, β^N die in K and the colimit does not change. The gcds form a divisibility chain, so they stabilise, and at the fixed point ord α = ord β = N. Then ⟨β_j⟩ → V̄_j and ⟨α_{j+1}⟩ → V̄_{j+1} are injective maps of the same cyclic group; K is the ascending union of the iterated amalgams V̄_{−n} ∗_C ⋯ ∗_C V̄_n, in which each factor embeds (normal form theorem). ∎

**Theorem 2.2** (proved). If moreover V = ⟨α, β⟩ and β^k α β^{−k} = α² holds in V for some k ≠ 0, then K = 1 iff α or β has finite order in V.

*Proof.* β^{ki} α β^{−ki} = α^{2^i}. If β has order b < ∞, then α = α^{2^b}, so α has finite order. So if either has finite order, the descent is finite and ends with ord α = ord β = N < ∞ in V̄, where α = β^{kN} α β^{−kN} = α^{2^N}; thus N | 2^N − 1, which forces N = 1 (the least prime ℓ | N would have ord_ℓ(2) | gcd(N, ℓ − 1) = 1). So α = β = 1 in V̄, V̄ = 1 and K = 1. If both have infinite order, V embeds by Theorem 2.1. ∎

Round 34's m = 3 proof is the case N = gcd(7, 6) = 1: in V₃ (order 168) the edge elements have orders 7 and 6.

### 2.3 The BG coordinate u′

In ⟨x, y | u′⟩ put a = Y, t = X, b_j = t^j a t^{−j} (so b_{j+1} b_j b_{j+1}⁻¹ = b_j²) and e_j = b_{j+1}⁻¹ b_j b_{j+1}. Then e_j² = b_j, t e_j t⁻¹ = e_{j+1}, and the kernel of ⟨x, y | u′⟩ → ℤ is ⟨e_j | e_{j+1}² e_j e_{j+1}⁻² = e_j²⟩. The BG words satisfy p = X e₀ x = e₁ and q = Y = b₀ = e₀², so p⁻¹q = e₁⁻¹e₀², and by `d2_ok` R is conjugate to p⁻¹q modulo u′. Hence K_m(u′) is the chain amalgam of

V_m = ⟨e₀, e₁ | e₁²e₀e₁⁻²e₀⁻², (e₁⁻¹e₀²)^m⟩ ≅ H_m = ⟨p, q | p²qp⁻²q⁻², (p⁻¹q)^m⟩

(proved: e₁ ↦ p, e₀ ↦ p⁻¹qp and p ↦ e₁, q ↦ e₁e₀e₁⁻¹ are mutually inverse; both relators are checked by hand), with edge law β²αβ⁻² = α², α = e₀ (a conjugate of q), β = e₁ (= p). In H_m, if p has order N then q = p^{2N} q p^{−2N} = q^{2^N}, so q has finite order.

**Corollary 2.3** (proved). For every m ≥ 1: G_m(u′) = ⟨x, y | u′, R^m⟩ is cyclic iff q has finite order in H_m. If q has infinite order, H_m embeds in K_m ⊂ G_m(u′).

Computed: H₂ has order 2 (q = 1); H₃ has order 168 with ord q = 7 (Felsch, both). H₄/⟨⟨q³⟩⟩ ≅ ((C₃×C₃):C₃):C₄ of order 108 with derived series 108 > 27 > 3 > 1, so H₄ is not metabelian; H₆/⟨⟨q³⟩⟩ ≅ C₃ × (SL(2,5):C₂) of order 720, so H₆ is not solvable (GAP `DerivedSeriesOfGroup`, `StructureDescription`). Hence, if q has infinite order in H₄ (H₆), G₄(u′) (G₆(u′)) is not metabelian and u′ cannot close level 4 (6) by any version of the coordinate route.

### 2.4 What is known about H₄

All computed with GAP 4.12 and the Round 33 Felsch enumerator (`experiments/round33_levels_felsch.cpp`):

| quotient | order | comment |
|---|---|---|
| H₄/⟨⟨q³⟩⟩ | 108 | q of order 3 |
| H₄/⟨⟨q⁷⟩⟩ | 4 | q = 1 |
| H₄/⟨⟨q⁹⟩⟩ | 972 = 4·3⁵ | q of order 9 |
| H₄/⟨⟨q¹⁵⟩⟩, H₄/⟨⟨q²¹⟩⟩ | 108 | |
| H₄/⟨⟨q²⁷⟩⟩ | 972 | so q²⁷ = 1 ⇒ q⁹ = 1 |
| H₄/⟨⟨q⁶³⟩⟩ | > 10⁶ cosets | |
| H₅/⟨⟨q³¹⟩⟩, H₆/⟨⟨q⁷⟩⟩, H₆/⟨⟨q²¹⟩⟩ | > 10⁶ cosets | |
| H₄, H₅, H₆ | > 2·10⁶ cosets | |
| H₄ over ⟨q⟩, ⟨p⟩, ⟨p², q⟩ | > 3·10⁷ cosets | only ≈ 9 400 coincidences each |

- H₄^ab = ℤ/4, generated by the image of p, with q ↦ 0; L₄ = H₄′ = ⟨⟨q⟩⟩ has index 4 and L₄^ab = (ℤ/3)². The kernel of H₄ ↠ H₄/⟨⟨q³⟩⟩ (index 108) has abelianization (ℤ/3)², and the kernel K₉ of H₄ ↠ H₄/⟨⟨q⁹⟩⟩ (index 972) is **perfect** (GAP `AbelianInvariants` = [ ]). Since a group of order 4·3⁵ is solvable, K₉ is the solvable residual of H₄: every solvable quotient of H₄ is a quotient of the group of order 972 (computed; `experiments/round35_levels_h4.g`).
- The 8 subgroups of H₄ of index ≤ 12 all have finite abelianization (computed).
- Reidemeister–Schreier: L_m = ⟨⟨q⟩⟩ is generated by q_k = p^k q p^{−k} with q_{k+2} = q_k²; for m = 2n, L_m = ⟨q₀, q₁ | Zq₀Z⁻¹ = q₀^{2^n}, Zq₁Z⁻¹ = q₁^{2^n}⟩ with Z = q₁^{2^{n−1}}q₀^{2^{n−1}}⋯q₁q₀ (= p^m); for m odd, Zq₀Z⁻¹ = q₁^{2^{(m−1)/2}}, Zq₁Z⁻¹ = q₀^{2^{(m+1)/2}}. Checked: L₂ = 1, |L₃| = 56. L₄ = ⟨q₀, q₁ | Zq₀Z⁻¹q₀⁻⁴, Zq₁Z⁻¹q₁⁻⁴⟩, Z = q₁²q₀²q₁q₀, overflows at 3·10⁶ cosets over [], ⟨q₀⟩, ⟨q₁⟩, ⟨Z⟩, ⟨q₀³⟩, ⟨q₀³, q₁³⟩. L₄ is a one-relator quotient (the relator identifies the stable letter with Z) of the ascending HNN extension of F(q₀, q₁) by q_i ↦ q_i⁴.
- (proved) In any representation over a field of characteristic 0, ρ(q) is conjugate to ρ(q)², so its eigenvalues are roots of unity; in dimension 2 a non-semisimple ρ(q) forces ρ(H₄) into a Borel subgroup, and then (p⁻¹q)⁴ = 1 contradicts (α/δ)² = 2 for the diagonal of ρ(p). (The same argument works for every m: α^m = δ^m = 1 contradicts (α/δ)^{2m} = 2^m.) So 2×2 representations and metabelian quotients (for m = 4 the module is F₃[t]/(t²+1) = F₉, so q has order 3) never show q of infinite order, and solvable finite quotients bound ord q by 9.
- H₄ has **no epimorphism onto** PSL(2, r) for r ∈ {5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37, 41, 43, 47, 49, 53, 59, 61, 64, 73}, A₇, A₈, PSL(3,3), PSU(3,3), PSL(3,4) (computed: brute force over generating pairs, `experiments/round35_levels_h4simple.g`; GAP's `GQuotients` was too slow on the fp group). Since K₉ is perfect, every finite quotient of H₄ of order > 972 has a non-abelian composition factor; none of the listed simple groups is even a quotient of H₄. This is consistent with (but does not prove) a Baumslag–Gersten-type scarcity of finite quotients (BG itself has only cyclic finite quotients).
- (proved) If some cyclic subgroup ⟨g⟩ had finite index in H₄, H₄ would be finite (its core ⟨g^k⟩ would be normal of finite index; if infinite, H₄ and hence the perfect finite-index subgroup K₉ would be virtually ℤ, but infinite virtually cyclic groups map onto ℤ or D∞); so a completed enumeration over ⟨q⟩ or ⟨p⟩ would prove ord q < ∞. The enumerations over ⟨q⟩, ⟨p⟩, ⟨p², q⟩ overflow at 3·10⁷ cosets with almost no coincidences (computed: `felsch 30000000 "xxyXXYY,XyXyXyXy" "y"` etc., x = p, y = q), heuristic evidence that H₄ is infinite.
- Consequence: if q has finite order N in H₄ then 9 | N (computed). If H₄ is infinite (all evidence: overflow, perfect K₉ not collapsing), q⁹ ≠ 1 and N is a proper multiple of 9 (heuristic). Whether q has infinite order in H₄ is **open**; deciding it needs a normal form for H₄, not quotients. GAP's built-in Knuth–Bendix (shortlex on p, p⁻¹, q, q⁻¹) did not complete in 10 minutes (computed; no confluent system found).

**Proposition 2.5** (proved; a reformulation). With t = p² and c = p⁻¹q, H_m ≅ (BS(1,2) ∗ ℤ/m)/⟨⟨t⁻¹(qc⁻¹)²⟩⟩, where BS(1,2) = ⟨q, t | tqt⁻¹ = q²⟩ and ℤ/m = ⟨c⟩ (Tietze: p = qc⁻¹, so t = p² becomes the relator, and p²qp⁻² = q² becomes the BS law). Every nontrivial normal subgroup of BS(1,2) = ℤ[1/2] ⋊ ⟨t⟩ meets ℤ[1/2] (a normal N with N ∩ ℤ[1/2] = 0 commutes with ℤ[1/2], which forces N = 1), and then contains q^k for some k ≥ 1. Hence **q has infinite order in H_m iff BS(1,2) embeds in H_m** — a Freiheitssatz question for a one-relator product of BS(1,2) (locally indicable) and ℤ/m with a relator of free-product length 4. For m = 3 the factor does not embed (q⁷ = 1); m = 4 is the first open case, and it decides level 4 of L24_53 and L20_5 for all eight root coordinates (§3). (Computed check of the Tietze step: the presentation ⟨q, t, c | tqt⁻¹q⁻², c^m, t⁻¹(qc⁻¹)²⟩ has order 2, 168 for m = 2, 3, and order 972 for m = 4 with q⁹ added — GAP.)

*Remark (proved, Reidemeister–Schreier; orders checked in GAP).* For m = 4, the index-2 subgroup H₄⁺ = ker(H₄ → ℤ/2, p ↦ 1, q ↦ 0) is ⟨q, q′, t | tqt⁻¹ = q², tq′t⁻¹ = q′², (t⁻¹q′q)²⟩ with q′ = pqp⁻¹, t = p²: the ascending HNN extension of F(q, q′) by q ↦ q², q′ ↦ q′², with the involution relation s² = 1 for the hyperbolic element s = t⁻¹q′q. (Check: adding q⁹, q′⁹ gives order 486 = 972/2; adding q³, q′³ gives 54 = 108/2.) So the open question is whether this exponent-2 "filling" of an element of t-exponent −1 forces q to have finite order; small-cancellation results for power relators need exponents far larger than 2, so no standard theorem applies.

## 3. Width scan and root coordinates (question 2)

### 3.1 Width scan

`experiments/round35_levels_widthscan.py`: each of the 12 256 coordinate classes (u, v) of the Round 34 cap-24 component that pass the Alexander (Δ) filter is Nielsen-normalised so that the exponent sums of u are (0, ±1), twisted by x ↦ y^j x y^k (j, k ∈ [−2, 2]), and u, R are rewritten in a_h = x^h y x^{−h} with free and cyclic reduction. Width = span of the indices.

| tower | (w(u), w(R)) = (1,2) | (2,2) | (1,1) |
|---|---|---|---|
| L20_5, L24_53 | 308 | 4656 | 0 |
| L22_2, L22_3, L22_4, L22_5, L24_6, L24_14 | 138 each | 2086 each | 0 |

Width-1 vertex relators û have 4, 6 or 8 syllables (L20_5/L24_53: 68/184/56; others 28/84/26), many of Baumslag–Solitar type (BS(1,2), BS(3,4), …). Computed: `results/round35_levels_widthscan.txt` (counts and the 1444 distinct width-(1,2) cases).

For width (1,2) the natural window vertex group W_m = ⟨a₀, a₁, a₂ | û(a₀,a₁), û(a₁,a₂), R̂^m⟩ gives a line of groups with edge group U = ⟨a, b | û⟩ (Theorem 2.4 below), but W_m is too large for enumeration even where K_m = 1: for u′, W₂ and W₃ exceed 2·10⁴ cosets (computed, `experiments/round35_levels_descent.g`). So the vertex group must be chosen cleverly: root coordinates.

**Theorem 2.4** (proved; generalises 2.1). For any w ≥ max(width û, width R̂), K_m is the colimit of the line of window groups W = ⟨a₀..a_w | all shifted relators inside [0, w]⟩ glued along U = ⟨a₀..a_{w−1} | relators inside [0, w−1]⟩ (ι_L = first w generators, ι_R = last w). The descent M ← ⟨⟨M, {ι_R(g) : ι_L(g) ∈ M}, {ι_L(g) : ι_R(g) ∈ M}⟩⟩ (in general transfinite; finite when W is finite) does not change the colimit and ends with ker ι_L = ker ι_R in U, the edge maps of W/M are then injective, and K = 1 iff W/M = 1 (Bass–Serre). For finite W this is a finite computation (GAP implementation in `experiments/round35_levels_descent.g`, via the subgroup D = ⟨(g₀,g₁), (g₁,g₂)⟩ ≤ W × W).

### 3.2 Root coordinates

If û is a BS(1,n) law a₁^ε a₀ a₁^{−ε} = a₀^n, the elements e_j = a_{j+1}^{−ε} a_j a_{j+1}^{ε} satisfy e_j^n = a_j, and K_∞ = ⟨e_j | e_{j+1}^{nε} e_j e_{j+1}^{−nε} = e_j^n⟩. R̂ becomes a width-1 word R_e(e₀, e₁) iff its V₁-syllables lie in the root subgroup (translations by (1/n)ℤ in the affine model). `experiments/round35_levels_rootscan.py` finds exactly **8** such coordinates, all with n = 2 (computed, `results/round35_levels_rootscan.txt`):

| tower | u | ε | R_e |
|---|---|---|---|
| L20_5 | yXYYXyxyxx | +1 | XXyyxxY |
| L20_5 | XyxxyXYXYY | −1 | xxyyXXY |
| L24_53 | yXYXyxYxx | −1 | XXyyxxY |
| L24_53 | yxYxyXYXX | +1 | xxyyXXY |
| L24_53 | XYxYXyxyy (= u′) | −1 | XXyyxxY |
| L24_53 | XyxyXYxYY | +1 | xxyyXXY |
| L24_53 | yXYYXyxyxx | +1 | xxYYXXy |
| L24_53 | XyxxyXYXYY | −1 | XXYYxxy |

None for L22_2, L22_3, L22_4, L22_5, L24_6, L24_14.

**Proposition 3.1** (proved by hand, Tietze). For each of the 8, the vertex group V′_m = ⟨x, y | y^{2ε} x y^{−2ε} x^{−2}, R_e^m⟩ (x = e₀, y = e₁) is isomorphic to H_m, with x ↦ a conjugate of q^{±1}. Using the vertex law, R_e reduces to x⁻²y (ε = 1, xxyyXXY), x²y (ε = 1, XXyyxxY), xy⁻¹ (ε = 1, xxYYXXy), x⁻¹y (ε = −1, XXyyxxY), xy (ε = −1, xxyyXXY), x²y⁻¹ (ε = −1, XXYYxxy). Example: for ε = 1 and R_e ~ x⁻²y, p ↦ y, q ↦ x² and y ↦ p, x ↦ p⁻²qp² are mutually inverse; the other cases follow by x ↦ x⁻¹ (which preserves y^{2ε}xy^{−2ε}x⁻²) and y ↦ y⁻¹.

**Corollary 3.2** (proved). For each of the 8 coordinates u and every m, G_m(u) is cyclic iff q has finite order in H_m. So **level m of L20_5 and of L24_53 is closed through a root coordinate with cyclic cokernel iff ord(q) < ∞ in H_m** (for m = 4, 6 also with metabelian cokernel, since otherwise H_m ⊂ G_m(u) is non-metabelian), and one open question about one group governs both towers at every m.

Computed (`experiments/round35_levels_rootdecide.py`, Felsch cap 2·10⁵): m = 2: (|V′|, ord e₀, ord e₁) = (2, 1, 2); m = 3: (168, 7, 6); in both cases the descent ends in 1 in one step, and the direct enumeration ⟨x, y | u, R^m, y^d⟩ : ⟨x⟩ (d = 1, 7) gives index 1 for all 8 (consistency check by a separate enumeration). m = 4, 5, 6: V′_m exceeds the cap (consistent with V′_m ≅ H_m). For L20_5 this is a coordinate-route closure of level 3 (already closed by other means in Rounds 32–33); the AC side rests on the Round 34 component computation (the coordinates are cap-24 component classes); a path certificate was not extracted this round.

### 3.3 Root windows for all BS(1,2) vertex laws

Vertex-law types of the width-1 û among the 1444 distinct width-(1,2) cases (computed, `experiments/round35_levels_vtypes.py`):

| type of û | L20_5 | L24_53 | each of L22_2, L22_3, L22_4, L22_5, L24_6, L24_14 |
|---|---|---|---|
| 6 syllables | 184 | 184 | 84 |
| 8 syllables | 56 | 56 | 26 |
| BS(1,2), conjugator a₁^s, \|s\| = 1 / 2 / 3 | 12 / 12 / 8 | 12 / 12 / 8 | 4 / 4 / 4 |
| BS(2,3), \|s\| = 2 | 8 | 8 | 4 |
| BS(3,4), \|s\| = 1 / 2 / 3 | 12 / 8 / 8 | 12 / 8 / 8 | 4 / 4 / 4 |

The root trick works for every BS(1,n) law a₁^s a₀ a₁^{−s} = a₀^n (proved: e_j = a_{j+1}^{−s} a_j a_{j+1}^{s} has e_j^n = a_j, and a_j ↦ e_j^n, e_j ↦ a_{j+1}^{−s}a_ja_{j+1}^{s} are inverse isomorphisms between ⟨a_j | law⟩ and ⟨e_j | e_{j+1}^{ns} e_j e_{j+1}^{−ns} = e_j^n⟩), so Theorem 2.2 applies whenever R becomes width 1 in the e_j. Only the 8 coordinates of §3.2 have that property. For all 136 BS(1,2) cases (32 each for L20_5 and L24_53, 12 for each other tower) the window groups W_e = ⟨e₀, e₁, e₂ | law(e₀,e₁), law(e₁,e₂), R_e^m⟩ of Theorem 2.4 (R_e = R̂ with a_h ↦ e_h^n) exceed 5·10⁴ cosets for every case and m = 2, 3, 4 (computed, `experiments/round35_levels_ewindow.py` + `experiments/round35_levels_ewindow.g`, `results/round35_levels_ewindow.txt`). For the 8 root coordinates this is expected (only one copy of the width-1 R_e lies in the window, so W_e contains an unfilled BS piece); for the others R_e has width 2 and the window is apparently infinite. So among the BS(1,2)-type width-(1,2) coordinates of the six other towers, none has a finite window group, and level 4 of these towers stays where Round 34 left it.

## 4. Obstructions (question 3)

No obstruction is claimed. What is known:
- For the 8 root coordinates, non-cyclicity of G₄(u) is equivalent to "q has infinite order in H₄", and then G₄(u) is non-metabelian (proved, §2.3). Neither alternative is proved.
- Even a proof of infinite order would only rule out these 8 coordinates (and all coordinates whose kernel reduces to the same chain amalgam), not the level: an obstruction needs an invariant of AC classes of pairs in Q₄(R), and none was found.
- Finite quotients are blind here: every solvable quotient of H₄ has q of order dividing 9 (§2.4), as in Baumslag's group.

## 5. K₃ (question 4)

Not attempted this round.

## 6. Leads for Round 36

1. **Decide the order of q in H₄** = ⟨p, q | p²qp⁻² = q², (p⁻¹q)⁴⟩, equivalently (Prop 2.5) whether BS(1,2) embeds in (BS(1,2) ∗ ℤ/4)/⟨⟨t⁻¹(qc⁻¹)²⟩⟩. It settles level 4 of L24_53 *and* L20_5 for all 8 root coordinates (Cor 3.2). Routes: Freiheitssatz results for one-relator products with relators of free-product length 4 (Edjvet–Howie–Juhász type, pictures/curvature), small cancellation over the amalgam BS(1,2) ∗_{t=p²} ⟨p⟩, a confluent rewriting system (KBMAG is not installed; GAP's built-in KB did not finish), or the structure of L₄ (a one-relator quotient of an ascending HNN extension of F₂). The perfect solvable residual K₉ is where a collapse would have to happen. If ord q < ∞, the closure comes with a derivation like `d7_ok` and goes to Lean as in §1; if ord q = ∞, these 8 coordinates are dead at level 4 (G₄ non-metabelian).
2. **More root-type coordinates**: extend the root scan to BS(k,l) and generalised-BG vertex laws (many width-1 û are BS(3,4)-like), to roots of higher order and to width-2 descents (Thm 2.4) with small vertex groups, especially for the six towers with no root coordinate (level 4 of L20_5, L22_3, L22_4, L22_5, L24_6, L24_14; L22_2 at m = 8).
3. **Lean**: formalise Theorems 2.1/2.2 (chain-amalgam criterion; the "⇐" direction needs only group lemmas like `baumslag7`), so that any future finite-order certificate in H_m closes the level in Lean at once; and K₃ Theorem P.

## 7. Files and reproduction

- `lean/ACResearch/Round35/LevelsL2453Cert.lean` — generated: words, derivations D1 (3 atoms), D2 (6), D7 (637); `d1_ok`, `d2_ok`, `d7_ok`.
- `lean/ACResearch/Round35/LevelsL2453L3.lean` — `conj_pow_two_pow`, `baumslag7`, `h3_q7`, `cyc_L2453`, `level_of_coordinate`, `acEquiv_coord`, `acEquiv_pq`, `level3_L2453`, `level3_L2453_Q`.
- `certificates/round35_levels_L2453_m3_derivations.json` — the three derivations with metadata.
- `experiments/round35_levels_bgderiv.py` — Britton reduction with derivation tracking; H₃ derivation; Lean/JSON output (command in §1).
- `experiments/round35_levels_widthscan.py` — `python3 -B experiments/round35_levels_widthscan.py alexcoords.txt towers.txt widthscan.out 2`.
- `experiments/round35_levels_rootscan.py`, `experiments/round35_levels_rootdecide.py` — `python3 -B experiments/round35_levels_rootdecide.py ./felsch rootscan.out towers.txt 2,3,4,5,6 200000 rootdecide.out` (felsch: `g++ -O2 -o felsch experiments/round33_levels_felsch.cpp`).
- `experiments/round35_levels_descent.g` — window descent (Thm 2.4) in GAP (a-coordinates); `experiments/round35_levels_ewindow.py`, `experiments/round35_levels_ewindow.g` — root windows for BS(1,2) laws; `experiments/round35_levels_vtypes.py` — vertex-law histogram.
- `experiments/round35_levels_h4.g` — H₄ quotient, solvable-residual and low-index computations; `experiments/round35_levels_h4simple.g` — search for simple quotients of H₄.
- `results/round35_levels_widthscan.txt`, `results/round35_levels_rootscan.txt`, `results/round35_levels_rootdecide.txt`, `results/round35_levels_h4.txt`, `results/round35_levels_ewindow.txt`.
