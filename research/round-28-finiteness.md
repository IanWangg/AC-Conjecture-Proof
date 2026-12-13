# Round 28 — track `finiteness`: what must be proved for Ŝ(U) to be finite. (F1′) is proved for every torus family (Length Lemma), so the T(2,·) junction lists of U₁₈ᵃ, V20a/b/c, V22, R325 and of C4's known families are now complete at all lengths and slopes. Certified escapes of E59, E120 and E334 run through non-torus states: the torus skeleton cannot prove finiteness on its own. No disproof.

No disproof is claimed. Nothing below separates any candidate from the trivial presentation.

## Summary (labels in bold)

1. **The gap (§1; proved, except the computed items marked).**
   - For U with Ŝ(U) ⊇ D′ = ⟨ρ_r₀, ρ_s₀⟩ containing an element of order 3 or 6 (C4, U₁₈ᵃ, V20a, V20b, V20c, V22), Theorem 1.1 gives: Ŝ(U) finite ⟺ Ŝ(U) = D ⟺ every T(2,·) relator occurring in any state of the AC class has its hidden reflection (in U's frame) in D. Here D is the unique order-12 group containing D′. This is Round 25 Prop. 4.3 for C4, generalised.
   - Index formula (Proposition 1.2): [Ŝ(U) : Stab(𝔗₀)] is the number of Ŝ-translates of the torus-skeleton component 𝔗₀ inside the AC class.
   - So a proof of finiteness has three layers: (L1) completeness of the junctions of 𝔗₀; (L2) uniformity over the infinitely many families of 𝔗₀ (C4); (L3) bridges, i.e. torus components of the class reached only through non-torus states. Round 28 closes (L1) for T(2,·) junctions (item 2). (L1) for T(m,·), (L2) and (L3) remain open.
   - Equivalent reformulations are no easier (Proposition 1.4). An Aut-equivariant frame-valued AC invariant exists iff Ŝ(U) is finite, and no finite search can certify finiteness.
2. **Theorem A (Length Lemma; proved, §2).** Let P, Q ≥ 2 be coprime, Ḡ = ℤ/P∗ℤ/Q, and let (g,h) be the image in Ḡ of a basis of F(x,y) (x ↦ a, y ↦ b). Then ‖gⁿh²‖ ≥ (|n|−2)‖g‖ for all |n| ≥ 3, where ‖·‖ is the Bass–Serre translation length.
   - Exhaustive test (**computed**): 5.4·10⁶ checks over 10 types, 0 violations. The bound is attained for Q = 2.
3. **(F1′) holds for every torus family (Corollary 3.2; proved, given Round 27's proved Lemmas 2.1 and 4.5).** Every Ḡ-solution is Stab₀-equivalent to one at a cusp slope or at a slope u ∈ F with 2·min(|u₁|,|u₂|) ≤ L = |c̄|. Hence H₀ = max(1, ⌊PL/4⌋) (Lean `height_bound`).
   - With Round 27 Theorem 4.6 and Corollary 4.7 (proved there), the T(2,·) partners of a torus family are exactly the χ-lifts of finitely many explicit Ḡ-solutions.
4. **Complete T(2,·) junction lists (computed; two independent implementations agree, §3.3).** These hold at every length and every slope.
   - **U₁₈ᵃ:** the four known partner slopes. Combined with Round 27 §4.5 (computed to height 300 ≥ H₀ = 22), *U₁₈ᵃ's T(2,·) junction graph is exactly the four known edges.* This was conditional on (F1′) in Round 27 and is now unconditional, modulo computation.
   - **V20a, V20b, V20c, V22:** two partner slopes per family, all reflections in the Lean-certified order-12 group.
   - **R325:** no T(2,·) junction at all.
   - **C4 (57 known families):** 8 partner slopes at hyperbolic slopes, all in D₆; 11 cusp lifts as in Round 27. The 39 T(2,n ≥ 11) families and the T(3,4) family have **no T(2,·) junction at any length**.
   - Controls: U₁₇'s and C3's escapes and AK(3)'s partners are re-found.
5. **Bridges are real (computed, certified; §4).**
   - E59 = (xxxYXXY, xYxYxYYYYY) has an escape h with μ(h) = [[−1,−1],[1,2]] (hyperbolic): a 72-move certificate, accepted by the coordinator verifier, the coordinator chirality replay (444 elementary moves) and an independent replay here.
   - The path crosses **14 states with no torus or primitive relator** (a 12-state segment and a 2-state segment).
   - Meanwhile the hidden reflections and frame comparisons of E59's torus skeleton generate only ⟨−I, [[1,1],[0,−1]]⟩, of order 4. That skeleton is complete for T(2,·) junctions by Theorem A, and complete to length 100 for the other torus junctions.
   - The same holds for E120 (123 moves, 16 non-torus states) and for E334: 3 certificates with 149–185 non-torus states each. One E334 path passes through a **T(2,15) relator, although E334's 13-family torus skeleton has no T(2,·) family at all**.
   - All 5 new escape certificates (each in coordinator and elementary format) pass both coordinator checkers.
   - All four Round 27 escape certificates (R48, E436, V21, V23) stay inside the torus skeleton.
   - So a finiteness proof must control bridges (layer L3). For E59 and E120 the T(2,·)-skeleton retraction statement is false.
6. **T(m,·) (§5).**
   - The twist identity θ(xⁿy^{m+1}) = p^{n+c}(qp^c)^m q and its χ-formula: **Lean** (`twist_torus_m`, `chi_twist_m`).
   - Theorem A_m, ‖gⁿh^m‖ ≥ (|n|−2)‖g‖ for m = 3, 4, 5: **conjectured**. Computed: 0 violations in 5.0·10⁶ checks over 6 types, and the bound is attained for Q = 2. The proof of Theorem A does not transfer as it stands (§5).
7. **Lean:** `lean/ACResearch/Round28/FinitenessTwist.lean` contains 18 theorems. It has no `sorry` and no `native_decide`, and the axioms used are within {propext, Classical.choice, Quot.sound} (§6).

---

## 1. The gap

### 1.1 Setting

The setting is Round 26 §1.
- 𝔉 is the frozen-family graph. Its vertices are the families Fam(r̄, c), for *every* relator class r̄, torus or not. Its edges are the states.
- The AC class of U is the edge set of the component C_U (R26 Prop. 1.4), and Ŝ(U) = Stab_{GL₂(ℤ)}(C_U) (R26 §1, Lean `stab_eq_of_equiv`).
- The **torus skeleton** 𝔗 ⊂ 𝔉 is spanned by the torus families (relator Aut-equivalent to x^P y^Q, P, Q ≥ 2 coprime) and by the *junction* states, whose two relators are both torus or primitive words.
- 𝔗₀ is the component of 𝔗 that contains U's families.
- Rounds 25–27 compute ⟨Σ_K⟩ for a finite explored region K ⊂ 𝔗₀: family stabilisers (hidden reflections), state stabilisers and frame comparisons (R26 Prop. 1.5(b), Macbeath).

**Hidden reflections.** For a T(2,n) relator r ~ θ(xⁿy²)^{±1}, β_r = θβ_nθ⁻¹ satisfies β_r(U′) ~AC U′ for every state U′ containing r (R24 Prop. 5.3, Lean `hidden_mem_stab`). S(U′) = S(U) whenever U′ ~AC U, because AC moves commute with Aut. Hence ρ_r := μ(β_r) ∈ Ŝ(U).

**Definition.** R(U) = ⟨ρ_r : r is a T(2,·) relator of some state of the AC class of U⟩ ≤ Ŝ(U). Equivalently, R(U) is generated by the reflections of the T(2,·) family vertices of C_U.

R(U) is **normal** in Ŝ(U). For σ ∈ S(U), σ(U′) is again a state of the class, with T(2,·) relator σ(r) and β_{σ(r)} = σβ_rσ⁻¹, so μ(σ)ρ_rμ(σ)⁻¹ = ρ_{σ(r)}. The matrix identity is Lean `hidden_conj`.

### 1.2 The exact criterion

**Theorem 1.1 (proved).** Suppose R(U) contains an element c of order 3 or 6. This holds when two hidden reflections ρ, ρ′ ∈ R(U) have tr(ρρ′) = ±1. Let D be the unique maximal finite subgroup of GL₂(ℤ) containing c, of order 12. Then
  Ŝ(U) finite ⟺ R(U) ⊆ D ⟺ Ŝ(U) ⊆ D.

*Proof.*
1. The centraliser of c in GL₂(ℤ) is the unit group of an order of ℚ(ζ₃), hence finite (R25 Lemma 4.2). So for every subgroup H ∋ c, C(H) ⊆ C(c) is finite. N(H)/C(H) embeds in Aut(H), which is finite when H is finite. Hence **N(H) is finite for every finite H ∋ c**.
2. *D is unique.* Let H₀ = ⟨c, −I⟩. Every order-12 finite group containing c is dihedral, and its rotation subgroup H₀ is normal in it. So every such group lies in N(H₀), which is finite and contains H₀. A finite group of order 12 is maximal finite (R24 Lemma 1.5), so all of them equal N(H₀).
3. (⇐) R(U) ⊆ D is finite and contains c, and R(U) ⊴ Ŝ(U). So Ŝ(U) ⊆ N(R(U)), which is finite by step 1.
4. (⇒) Suppose Ŝ(U) is finite. It lies in some maximal finite subgroup (type D₄ or D₆). That subgroup contains c of order 3 or 6, so it is a D₆, hence equal to D by step 2. Then R(U) ⊆ Ŝ(U) ⊆ D. ∎

*Application.* For C4, U₁₈ᵃ, V20a, V20b, V20c and V22, both relators are T(2,·) and the product of the two reflections has trace 1 (order 6) (R25, R27 newcand §3). Their order-12 group D is proved in Lean (R24 `D6_le_mu_stab_C4`; R25 `C4Survey.lean`; R27 `NewcandSurvey.lean`).

Hence, for these six: **Ŝ(U) is finite ⟺ Ŝ(U) = D ⟺ every T(2,·) family vertex of C_U has its reflection in D.** If one reflection lies outside D, then Ŝ(U) is infinite. There is nothing in between.

For C4 this is R25 Prop. 4.3. The W-family (trace −1, order 3) is covered as well, and there R(U) is infinite (R27).

The theorem does not apply to R325, with one T(2,·) family, or to E59, with one T(2,·) relator.

### 1.3 The index formula and the three layers

**Proposition 1.2 (proved).** Stab_{GL₂}(𝔗₀) ≤ Ŝ(U), and [Ŝ(U) : Stab(𝔗₀)] = |Ŝ(U)·𝔗₀|, the number of distinct torus-skeleton components of C_U in the Ŝ-orbit of 𝔗₀.

*Proof.*
- If g𝔗₀ = 𝔗₀, then g(U) is a state of 𝔗₀ ⊂ C_U, so g(U) ~AC U and g ∈ Ŝ(U).
- Ŝ(U) permutes the torus components of C_U, because 𝔗 is Aut-invariant.
- Apply orbit–stabiliser. ∎

So Ŝ(U) is finite iff (i) Stab(𝔗₀) is finite and (ii) C_U contains only finitely many translates of 𝔗₀. Distinct translates are joined only through non-torus families. Three things lie between "the stabiliser computed by Rounds 25–27" and "Ŝ(U) finite":

- **(L1) junction completeness inside 𝔗₀.** Every junction of every family of 𝔗₀ must be known at every length. *For T(2,·) junctions this is closed by Theorem A* (§3), at every length and slope. T(m,·) junctions (m ≥ 3) are open.
- **(L2) uniformity.** C4's 𝔗₀ has infinitely many families (R26 Thm. 3.3). Any proof must treat them uniformly: progression families (R26 Lemma 3.4), T(5,·)/T(2,·) chains. This is open; §3.3 settles the 57 known families.
- **(L3) bridges.** Translates g𝔗₀ ≠ 𝔗₀ inside C_U are reached through states without torus relators. Theorem 1.1 shows this is exactly where a wrong reflection could hide for the six candidates: R(U) also contains the reflections ρ_{g r} = gρ_r g⁻¹ of the translated families.

### 1.4 Can a "skeleton" theorem close the gap? Tests

Statement **(R) (retraction)**: every AC path between two states of 𝔗 can be replaced by a path whose consecutive families share a junction state of 𝔗. Equivalently, Ŝ(U) = Stab(𝔗₀) for every U.

- *AC-trivial classes.* Here Ŝ = GL₂(ℤ). (R) predicts Stab(𝔗₀) = GL₂(ℤ) for the torus component of every torus state of the trivial class. The R26 skeleton records primitive partners, through which the Aut-orbit of (x, y) is reached. **Not tested here**; no contradiction is known.
- *Escapes U₁₇, C3, AK(3), W-family, E436.* Every escape of these found in Rounds 25–27 is a T(2,·) junction inside 𝔗₀, so (R) holds there trivially. They were found as skeleton partners or exact lifts, and Corollary 3.2 re-finds those of U₁₇ and C3. §4.2 re-checks the Round 27 certificates of R48 (W-family), E436, V21 and V23 state by state: none leaves 𝔗.
- **E59 (computed, certified; §4.1).** Ŝ(E59) ∋ [[−1,−1],[1,2]] of infinite order. The certified path crosses 14 non-torus states. E59's skeleton reflections and comparisons generate ⟨−I, [[1,1],[0,−1]]⟩ (order 4). The skeleton is complete for T(2,·) junctions at all lengths (Theorem A, §3.3) and complete to length 100 for all torus junctions. So:
  - **(R) restricted to T(2,·) junctions is false** (computed).
  - Full (R) is false for E59 unless its T(3,4) family has a T(m,·) junction (m ≥ 3) longer than 100 that recovers h. This is **open**, but the certified path does not use one.
- **E120 and E334 (computed, certified; §4.1).** Same picture.
  - E120's certified escape [[−1,−1],[−1,0]] (hyperbolic) leaves its T(3,4) family through 16 non-torus states. Its skeleton group is ⟨−I, [[0,1],[1,0]]⟩, complete for T(2,·) junctions.
  - E334's skeleton has 13 torus families (T(3,·), T(5,8), T(8,·)) and no T(2,·) family. Its three certified escapes run through 149–185 non-torus states, and one of them meets a T(2,15) relator on the way. That relator is a T(2,·) family of C_{E334} outside 𝔗₀, exactly the situation of layer (L3).
- *C4.* The T(3,4) family in C4's 57-family list has **no T(2,·) junction at any length** (computed with Theorem A). Its connection to C4's T(2,·) families therefore goes through T(m,·) junctions or bridges. So layers (L1, T(m,·)) and (L3) are present in C4's class itself, not only in E59.

**Proposition 1.4 (proved; reformulations that are not shortcuts).**
(a) *Frame invariants.* Let 𝒞 be the union of the Aut-translates of the AC class of U. Suppose Φ: 𝒞 → GL₂(ℤ)/H is constant along AC moves and Aut-equivariant, Φ(σV) = μ(σ)Φ(V). Then Ŝ(U) ⊆ Φ(U)HΦ(U)⁻¹.
   Conversely, if Ŝ(U) is finite, then Φ(σ(V)) := μ(σ)Ŝ(U) for V ~AC U is such an invariant with H = Ŝ(U). It is well defined because σ(V) ~AC σ′(V′) forces μ(σ′⁻¹σ) ∈ Ŝ(U).
   So constructing a frame invariant *is* the finiteness problem. Example: the torus triangle Tri of R25 Prop. 4.4, which is false in general (R25 Cor. 4.5).
(b) *No finite certificate.* The W-family escapes at partner lengths that grow linearly in m (R27 newcand §4.1). E59's escape needs states of total length 177. No bounded search certifies finiteness.

### 1.5 What a complete proof would have to contain (reduced to explicit lemmas)

For U ∈ {U₁₈ᵃ, V20a} (two T(2,·) families, all junction data closed under Theorem A):
- **(J2)** T(2,·) junctions of 𝔗₀'s families. **Done** (Theorem A + R27 Thm. 4.6 + §3.3). The partner families are the known ones (R27 §4.5 for U₁₈ᵃ; R27 newcand junction census for V20a).
- **(Jm)** T(m,·) junctions, m ≥ 3, of the two families: there are none, at any length. **Open.** Sufficient: Theorem A_m (§5), together with a T(m,·) version of Lemma 4.5(b), Theorem 4.6 and an enumeration as in §3. Computed so far: none up to length 100 (L_t = 100 skeletons, R27).
- **(B)** Bridge lemma: every state of C_U that contains a torus relator lies in a translate g𝔗₀ with g ∈ Stab(𝔗₀). For example: every AC path between two torus states can be shortened, in some complexity, to a path through junction states. **Open**, and false in general (E59, §4). Any proof must use a property of U that E59 lacks. Candidates:
  - V20a has *no* non-torus family adjacent to its torus families up to the computed range ("no bridge families", R27 newcand §3);
  - E59 has a T(3,4) family, while U₁₈ᵃ and V20a have only T(2,·) families.

Then Ŝ(U) = Stab(𝔗₀) = D follows by Proposition 1.2 and Theorem 1.1. For C4, add **(L2)**: a uniform description of all families of 𝔗₀ (R26 progressions and the T(5,·) chain) and their junctions.

---

## 2. Theorem A: the Length Lemma (proved)

**Notation.** Ḡ = A ∗ B with A = ⟨a⟩ ≅ ℤ/P, B = ⟨b⟩ ≅ ℤ/Q, P, Q ≥ 2 coprime. T is the Bass–Serre tree, with vertices gA, gB and edges g.
- Edge stabilisers are trivial, Ḡ acts without inversions, and the action preserves the bipartition.
- A nontrivial elliptic element fixes exactly one vertex.
- Translation lengths of hyperbolic elements are even.
- ‖f‖ = min_x d(x, fx). It equals the cyclically reduced syllable length of f if that is ≥ 2, and 0 otherwise.
- A_f is the axis of a hyperbolic f.

**Standard facts** (Serre, *Trees* §I.6; Culler–Morgan, Proc. LMS 55 (1987) §1):
- (T1) If x is a vertex and [φ⁻¹x, x] ∪ [x, φx] is a geodesic, then φ is hyperbolic, x ∈ A_φ and ‖φ‖ = d(x, φx). More generally, if d(x,φx) > 2(φ⁻¹x·φx)_x, then φ is hyperbolic with ‖φ‖ = d(x,φx) − 2(φ⁻¹x·φx)_x.
- (T2) Hyperbolic G, H with disjoint axes at distance D: ‖GH‖ = ‖G‖ + ‖H‖ + 2D. Hyperbolic G with elliptic K, Fix K = {v}, v ∉ A_G, d = d(v, A_G): ‖GK‖ = ‖G‖ + 2d. Axes meeting coherently, or in a single point: ‖GH‖ = ‖G‖ + ‖H‖.
- (T3) If hyperbolic g₁, g₂ have equal translation length λ and translate coherently along a common segment of length ≥ λ + 1, then g₁ = g₂. (g₂⁻¹g₁ fixes the first edge of the segment.) If hyperbolic g, h (lengths ℓ, m) translate coherently along a common segment of length ≥ ℓ + m, then [g, h] fixes a vertex.

**Lemma 2.1 (commutators; Lean for the free-group part).** For a basis (u, v) of F, [u, v] is conjugate to [x, y]^{±1}.
- External: Nielsen; MKS Thm. 3.9.
- Lean: `comm_conj_of_reach` for every pair reachable by Nielsen moves, and `comm_conj_map` for its image under any homomorphism.

Hence, for the image (g, h) of a basis, ‖[g,h]‖ = ‖[a,b]‖ = 4. With (T3): **(O) the axes of g and h, if both are hyperbolic, overlap in a segment of length Δ ≤ ℓ + m − 1**, for either orientation (apply (T3) to (g, h) or (g, h⁻¹), both images of bases).

**Lemma 2.2 (Involution Lemma; proved).** For the image (g, h) of a basis, g²h² is not of order 2.
*Proof.*
- (i) Suppose 4 ∤ P and 4 ∤ Q. If neither is even there are no involutions. Say Q ≡ 2 mod 4. Every involution is conjugate to b^{Q/2}, whose abelianisation (0, Q/2) has odd second coordinate, so it is not in 2·Ḡ^ab. But ab(g²h²) ∈ 2·Ḡ^ab. Lean `no_square_half_Q2` (Q = 2) and `no_square_half_mod4` (Q = 2k, k odd).
- (ii) Suppose 4 | P, so Q is odd. Every involution is conjugate to a^{P/2}. Let N = ⟨⟨a^{P/2}⟩⟩, so Ḡ/N ≅ ℤ/(P/2) ∗ ℤ/Q. If g²h² is an involution, then ḡ² = h̄⁻² in Ḡ/N. This element commutes with ḡ and with h̄, which generate, so it is central, hence trivial: a free product of two nontrivial groups has trivial centre. Then Ḡ/N is generated by two elements of order ≤ 2, so it is a quotient of ℤ/2∗ℤ/2 and virtually cyclic. But ℤ/(P/2)∗ℤ/Q with P/2 ≥ 2 and Q ≥ 3 contains F₂. Contradiction. ∎

**Lemma 2.3 (no reversal; proved).** Let (γ, η) be the image of a basis, with γ hyperbolic. Let κ be elliptic with a fixed vertex on A_γ and κγκ⁻¹ = γ⁻¹. Then κ² = 1 and κ ≠ η.
*Proof.*
- κ² commutes with γ, fixes a vertex of A_γ and preserves the orientation of A_γ. So it fixes A_γ pointwise, and κ² = 1 because edge stabilisers are trivial.
- If κ = η: then 2·ab(γ) = 0 (from ηγη⁻¹ = γ⁻¹) and 2·ab(η) = 0, so Ḡ^ab ≅ ℤ/PQ would be 2-torsion. It is not, since one of P, Q is odd and ≥ 3. ∎

**Theorem A.** For the image (g, h) of a basis of F and |n| ≥ 3: ‖gⁿh²‖ ≥ (|n|−2)‖g‖.

*Proof.*
**Set-up.**
- Replacing (g,h) by (g⁻¹,h) we may take n ≥ 3.
- If ℓ := ‖g‖ = 0 there is nothing to prove, so g is hyperbolic.
- Put G = gⁿ (translation a := nℓ, axis A_g), k = h², φ = Gk.

**(a) k = 1.** ‖φ‖ = nℓ.

**(b) h elliptic, k ≠ 1.** Fix k = {v}.
- (b1) v ∉ A_g: ‖φ‖ = nℓ + 2d(v, A_g), by (T2).
- (b2) v ∈ A_g. With x = v: φv = Gv, and φ⁻¹v = k⁻¹G⁻¹v. Let L₀ be the length of the common initial segment of [v, Gv] and k⁻¹[v, G⁻¹v]. On these segments g and k⁻¹g⁻¹k both translate away from v, by ℓ.
  - If L₀ ≥ ℓ + 1, (T3) gives g = k⁻¹g⁻¹k, i.e. kgk⁻¹ = g⁻¹. By Lemma 2.3 (κ = k), k² = 1, so h has order 4, h is conjugate into the factor of even order, and the other factor C has odd order ≥ 3.
  - The projection π: Ḡ → C kills h and gives π(g) = −π(g), so π(g) = 0 (C has odd order). Then π(Ḡ) = 0, a contradiction.
  - Hence L₀ ≤ ℓ, and by (T1) ‖φ‖ = nℓ − 2L₀ ≥ (n−2)ℓ > 0.

**(c) h hyperbolic** (m := ‖h‖, b := ‖k‖ = 2m, A_k = A_h).
- Disjoint axes: ‖φ‖ = a + b + 2D, by (T2).
- Coherent or one-point intersection: ‖φ‖ = a + b, by (T2).
- Otherwise the axes share a segment I = [p, q] of length Δ ≥ 1, with G translating towards q and k towards p. Positions on A_g are measured from p, so q is at position Δ. By (O), Δ ≤ ℓ + m − 1.
  - **Δ < min(a,b):** with x = q, (T1) gives ‖φ‖ = a + b − 2Δ ≥ (n−2)ℓ + 2. The branches of [q, φq] and [q, φ⁻¹q] at q are A_g beyond q and A_k beyond q.
  - **b < Δ:** then m ≤ ℓ − 2 and Δ < a. With x = q, φq is at position Δ − b + a on A_g. φ⁻¹q hangs off position b, which is interior to I, so the two paths leave q in opposite directions. ‖φ‖ = a − b ≥ (n−2)ℓ + 4.
  - **a < Δ:** then m ≥ (n−1)ℓ + 2 and Δ < b. Symmetrically, with x = q, ‖φ‖ = b − a ≥ (n−2)ℓ + 4.
  - **Δ = a = b:** impossible, since nℓ = 2m ≤ ℓ + m − 1 gives n < 2.
  - **(c4) Δ = b < a:** then m ≤ ℓ − 1. Take x = q. Then kq = p and φq = Gp lies at position a beyond q, while φ⁻¹q = k⁻¹G⁻¹q lies at distance a − Δ from q along k⁻¹(d₀), where d₀ is the edge of A_g beyond p.
    - If k⁻¹(d₀) is not the edge of A_g beyond q: ‖φ‖ = a − b.
    - Otherwise let E be the overlap, so ‖φ‖ = a − b − 2E, and k⁻¹(position −s) = position b + s for 0 ≤ s ≤ E. Then ψ := g⁻²h⁻² maps position −s to s − 2t, with t := ℓ − m ≥ 1. If E ≥ t + 1, ψ fixes position −t and swaps positions −(t+1) and −(t−1). So ψ² fixes an edge, ψ² = 1 and ψ ≠ 1. That contradicts Lemma 2.2 for the basis image (g⁻¹, h⁻¹).
    - Hence E ≤ ℓ − m, and ‖φ‖ ≥ nℓ − 2m − 2(ℓ − m) = (n−2)ℓ.
  - **(c5) Δ = a < b.** Then m ≥ (n−1)ℓ + 1.
    - (i) **m < nℓ.** Put h′ = g⁻ⁿh⁻¹, so (g, h′) is a basis image and gⁿh′² = h⁻¹g⁻ⁿh⁻¹ ~ (gⁿh²)⁻¹. With x = p, (T1) gives ‖h′‖ = nℓ − m =: m′. A_{h′} contains the A_g-segment [−m′, m′], translated in the negative direction. So for (g, h′) we have b′ = 2m′ ≤ Δ′ ≤ ℓ + m′ − 1 < a, which is case "b < Δ" or (c4).
    - (ii) **m = nℓ.** h′ = g⁻ⁿh⁻¹ fixes p, and h′ ≠ 1 because Ḡ is not cyclic. Case (a) or (b) applies to (g, h′).
    - (iii) **m > nℓ.** Take x = q. Then φ⁻¹q = k⁻¹p lies on A_k beyond q at distance 2m − a, and φq lies at distance 2m − a from q along G(d_k⁻), where d_k⁻ is the edge of A_k beyond p. If these first edges differ, ‖φ‖ = 2m − a > m. Otherwise let E′ be the overlap. Then G(A_k-position −s) = a + s for s ≤ E′, so ψ′ := h⁻¹g⁻ⁿ maps A_k-position a + s to m − s, for 0 ≤ s ≤ E′.
      - If E′ ≥ s₀ + 1 with s₀ = (m − a)/2 ≥ 1, then ψ′ swaps the neighbours of position a + s₀, so it is an involution. Then h = g⁻ⁿψ′ and φ = ψ′g⁻ⁿψ′ ~ g⁻ⁿ, so ‖φ‖ = nℓ.
      - Otherwise ‖φ‖ = 2m − a − 2E′ ≥ m > nℓ. ∎

**Lemma 2.4 (Lemma W; proved from the case list).** Let (g,h) be as in Theorem A, |n| ≥ 3, and f = gⁿh² with ‖f‖ = L. Then either f ~ g^{∓n}, which happens only in (c5)(iii), or ‖h‖ ≤ max(L, (L + (|n|+2)‖g‖)/2).
- Cases (a) and (b): ‖h‖ = 0.
- Disjoint or coherent axes: 2m ≤ L.
- (c5)(i) and (ii) use m ≤ nℓ ≤ (L + (n+2)ℓ)/2, which is Theorem A.
- Case "Δ < min" uses 2m < L + a.
- Case "a < Δ" gives m = (L + a)/2.
- (c4) and "b < Δ" give m < ℓ.
- (c5)(iii) gives m ≤ L. ∎

**Lemma 2.5 (growth; proved).** Let (γ, η) be the image of a basis, γ hyperbolic with ℓ = ‖γ‖, and e = ‖η‖. If |B|ℓ ≥ e + 3ℓ, then ‖γ^Bη‖ ≥ |B|ℓ − e − 2ℓ.
*Proof (B > 0).* This is the case analysis of Theorem A with G = γ^B and k replaced by η.
- η elliptic: ≥ Bℓ + 2d, or ≥ Bℓ − 2ℓ by Lemma 2.3.
- η hyperbolic, disjoint or coherent: ≥ Bℓ.
- Opposite with Δ < min(Bℓ, e): ≥ Bℓ + e − 2(ℓ + e − 1).
- Opposite with e < Δ < Bℓ: ≥ Bℓ − e.
- Δ ≥ Bℓ: impossible, since Bℓ ≤ Δ ≤ ℓ + e − 1.
- Δ = e < Bℓ: as in (c4) with overlap E. On the A_g-segment [e, e + E], η⁻¹γ⁻¹η translates coherently with γ. So if E ≥ ℓ + 1, (T3) gives ηγη⁻¹ = γ⁻¹. Then η reverses A_γ, hence is elliptic, contradicting hyperbolicity. So E ≤ ℓ and ‖·‖ ≥ Bℓ − e − 2ℓ. ∎

---

## 3. (F1′) for every torus family, and the complete T(2,·) junction lists

### 3.1 Christoffel words

**Lemma 3.1 (proved; also asserted by the enumerator on every slope used).** Let u = (u₁, u₂) be primitive with 2/Q ≤ |u₁/u₂| ≤ P/2 (the domain F of R27 Lemma 4.5). Then the slope generator γ_u of R27 Lemma 2.1 (Christoffel word; fourth quadrant via y ↦ Y) maps to a cyclically reduced element of Ḡ of syllable length 2·min(|u₁|,|u₂|).

*Proof.* Let α = |u₁| and β = |u₂|.
- If α ≥ β: the y's of the Christoffel word are isolated, and its x-runs have the two lengths ⌊α/β⌋ and ⌈α/β⌉ ≤ ⌈P/2⌉ ≤ P − 1 (balanced words, by the floor formula). So the cyclic word is ∏(x^{k_i} y^{±1}) with 1 ≤ k_i ≤ P − 1, a cyclically alternating product of 2β nontrivial syllables.
- If β > α (possible only for Q ≥ 3): the same argument with y-runs ≤ ⌈Q/2⌉ ≤ Q − 1. ∎

### 3.2 (F1′)

**Corollary 3.2 (proved, given R27 Lemma 2.1 and Lemma 4.5(b)).** Let V be a torus family of type (P, Q) (PQ > 4) with c̄ ∈ Ḡ of cyclically reduced length L. Every Ḡ-solution of V is Stab₀-equivalent, up to conjugacy and inversion, to a Ḡ-solution at a cusp slope ((1,0) or (0,1)) or at a slope u ∈ F with 2·min(|u₁|,|u₂|) ≤ L and |n| ≤ L/(2·min) + 2. In particular (F1′) holds with **H₀ = max(1, ⌊PL/4⌋)**.

*Proof.*
1. Stab₀ acts trivially on Ḡ, so it maps Ḡ-solutions to Ḡ-solutions. R27 Lemma 4.5(b) moves the slope into F or onto a cusp.
2. At u ∈ F, R27 Lemma 2.1 writes the word as γ^Aηγ^Bη = γⁿ(γ^Bη)² with n = A − B, where (γ, γ^Bη) is a basis of F.
3. Theorem A gives L ≥ (|n| − 2)ℓ ≥ ℓ = 2·min(|u₁|,|u₂|) (Lemma 3.1).
4. The height bound 4·max ≤ P·L is Lean `height_bound`. ∎

With R27 Corollary 4.7 (proved), the partners of V are **exactly the χ-lifts (R27 Theorem 4.6) of the Ḡ-solutions of height ≤ H₀**, at every length and slope. Twist parameters are bounded as well:
- Lemma 2.4 and Lemma 2.5 bound |B| ≤ (M_n + e + 2ℓ)/ℓ, with M_n = max(L, (L + (|n|+2)ℓ)/2) and e = ‖η‖.
- The exception f ~ g^{∓n} needs c̄ to be a proper power. The enumerator checks that it is not, for every family.

So for each family, the Ḡ-solutions form a **finite, explicitly enumerable** set, apart from the cusp residue classes (R27 Prop. 3.1, proved).

### 3.3 Computations (computed; two independent implementations)

`experiments/round28_finiteness_gsol.py` is written from scratch: free-product arithmetic in `round28_finiteness_fp.py`, Christoffel bases, necklaces and the χ-lifts of Theorem 4.6. It enumerates exactly the finite set of Corollary 3.2, using the window of §3.2. It was checked against Round 27's C++ engine (`r27gbar`, recompiled here, `--exactlift`), at height H ≥ H₀ in every case listed:

| class / family | type, L, H₀ | Ḡ-solution slopes in F | partner slopes (χ-lifts) | reflections | 2nd implementation |
|---|---|---|---|---|---|
| U₁₈ᵃ f0 | T(2,5), 18, 22 | (2,±1) | (2,1), (3,1) | in G₁₂ | R27 GSOL/EXACTLIFT, H = 300 (equal up to ±I) |
| U₁₈ᵃ f1 | T(2,9), 10, 22 | (3,±1) | (3,1), (6,1) | in G₁₂ | same |
| V20a f0 | T(2,7), 18, 31 | (3,±1) | (3,1), (4,1) | in D | r27gbar H = 40 |
| V20a f1 | T(2,9), 14, 31 | (3,±1) | (3,1), (6,1) | in D | r27gbar H = 40 |
| V20b f0 / f1 | T(2,5), 22 / T(2,11), 10; 27 | (1,±1) / (5,±1) | (1,1), (4,1) / (5,1), (6,1) | in D | r27gbar H = 40 |
| V20c f0 / f1 | T(2,5), 22 / T(2,11), 10; 27 | (2,±1) / (4,±1) | (2,1), (3,1) / (4,1), (7,1) | in D | r27gbar H = 40 |
| V22 f0 / f1 | T(2,5), 26 / T(2,13), 10; 32 | (1,±1) / (6,±1) | (1,1), (4,1) / (6,1), (7,1) | in D | r27gbar H = 40 |
| R325 | T(2,3), 22, 16 | none | none | — | R27: Ḡ-solutions to H = 500; all partners of slope height ≤ 2000 |
| C4, 57 families | see below | | | all in D₆ | R27: Ḡ-solutions to H = 500 (T(2,·)) and 100 (others); all partners of slope height ≤ 2000 |

Every lift agrees with the second implementation's exact lifts up to ±I.

**C4.**
- f0 (T(2,5)) has partner slopes {(1,1),(4,1)} and f1 (T(2,5)) has {(2,1),(3,1)}.
- The T(5,·) families f2 (T(5,7)), f5 (T(5,18)), f6 (T(5,23)), f7 (T(5,27)) have partner slopes (3,2), (7,2), (9,2), (11,2).
- That is 8 hyperbolic-slope partner slopes, all among Round 27's 19, all with reflections in D₆.
- The 11 T(5,·) families with L = 4 have only cusp solutions (2 residue classes each). Their lifts are Round 27's remaining 11; they come from R27 Prop. 3.1 and R27's representative-based cusp lifting, which was not repeated here.
- The **39 T(2,n ≥ 11) families (H₀ up to 352) and the T(3,4) family have no Ḡ-solution at all.** By Corollary 3.2 they have **no T(2,·) junction of any length**. Round 27 had this to heights 500 and 100; it is now proved for all heights, modulo the computation.

**Controls.**
- U₁₇: the escape at (5,7) with source reflection [[19,−40],[9,−19]] (outside D), and (16,7).
- C3: all 5 escapes ((7,5), (7,9), (8,5), (20,9); (14,9)).
- AK(3): Round 27's partner slopes.
- All identical to Round 27.

**Theorem A itself** (`experiments/round28_finiteness_lengthlemma.py`): BFS over Nielsen moves within syllable length 16 (≤ 60,000 pairs) for (P,Q) = (3,2), (5,2), (7,2), (9,2), (4,3), (5,3), (8,3), (5,4), (7,5), (8,5). That is 5.4·10⁶ checks of ‖gⁿh²‖ ≥ (|n|−2)‖g‖ (n ∈ ±{3,5,7,9}, both orderings), with **0 violations** and ‖[g,h]‖ = 4 in every pair. Equality is attained for Q = 2 and never for Q ≥ 3 in the range tested.

**Consequence for the decisive question (computed + proved).** For U₁₈ᵃ and V20a, layer (L1) restricted to T(2,·) is closed. The T(2,·) junction graph of their 𝔗₀ is finite and known, and all its hidden reflections lie in the order-12 group. Its frame comparisons are in the order-12 group by the R27 censuses. What remains are (Jm) and (B) of §1.5.

---

## 4. Bridges

### 4.1 E59: a certified escape through non-torus states (computed, verified three times)

E59 = (xxxYXXY, xYxYxYYYYY), relators T(2,5) and T(3,4). R27 newcand reported Ŝ(E59) infinite by closed search, without a certificate.

- `r25orb --source xxxYXXY,xYxYxYYYYY --cap 24 --store 26 --prodcap 36 --ref '1,1,0,-1;-1,0,0,-1' --stop-infinite --explain 3` stops with "group exceeds 12 elements (INFINITE)". Its chain hit is μ = [[−1,−1],[1,2]] (trace 1, det −1: hyperbolic).
- `round25_c4_chain2cert.py` turns this into `certificates/round28_finiteness_e59_escape_0.json`. That is 72 coordinator moves, peak total length 177, h: x ↦ YYXyyy, y ↦ YXyyy. It also writes `…_0_elem.json`, 444 elementary moves.
- Checks:
  - coordinator verifier `ok: true`;
  - coordinator chirality replay `OK … matrix [[-1,-1],[1,2]]`;
  - `round28_finiteness_bridgecheck.py`: own replay, final = target, target = h(start).
- **Whitehead classification of all 73 states** (`results/round28_finiteness_bridge_e59.txt`; exact by Whitehead's theorem: minimal-length orbit sets compared with x^p y^q):

| states | relators |
|---|---|
| 0–3 | T(2,5), T(3,4) |
| 4–21 | T(3,4) + non-torus |
| **22–33** | **no torus or primitive relator** (Whitehead-minimal lengths 8, 9, 11, 13) |
| 34 | T(3,4) + non-torus |
| **35–36** | **non-torus** (minimal lengths 22, 13) |
| 37–67 | T(3,4) + non-torus |
| 68–72 | T(2,5), T(3,4) |

- The skeleton of E59 (`r26skel`, L_t = 100) has two families (T(2,5), T(3,4)). Its only hidden reflection and its only frame comparison outside the reference group are both [[1,1],[0,−1]], so the skeleton group is ⟨−I, [[1,1],[0,−1]]⟩, of order 4. By Corollary 3.2 the T(2,·) junction list is complete at all lengths: the T(2,5) family has none, and the T(3,4) family has one partner slope (1,−1) with reflection [[1,1],[0,−1]].
- **Conclusion (computed):** the escape of E59 is invisible to the complete T(2,·)-junction data and to all torus junctions up to length 100. It is realised by a bridge from E59's T(3,4) family through non-torus families back into the same torus family type.
  - *Conditional consequence* (Proposition 1.2). Suppose 𝔗₀ is exactly the two-family skeleton, i.e. E59's T(3,4) family has no T(m,·) junction longer than 100, and its stabiliser is the computed order-4 group. Then [Ŝ(E59) : Stab(𝔗₀)] = ∞, and C_{E59} contains infinitely many disjoint torus components joined by bridges.

**E120 and E334, same pipeline (computed; each certificate accepted by both coordinator checkers and replayed by `bridgecheck`).**

| class (relators) | skeleton (L_t = 100) | certified escape μ(h) | moves (elementary) | states without torus/primitive relator |
|---|---|---|---|---|
| E59 (T(2,5), T(3,4)) | 2 families; group ⟨−I, [[1,1],[0,−1]]⟩ | [[−1,−1],[1,2]] | 72 (444) | 14 (segments 12 + 2), leaving and re-entering the T(3,4) family |
| E120 (T(3,4), T(2,7)) | 2 families; group ⟨−I, [[0,1],[1,0]]⟩ | [[−1,−1],[−1,0]] (hyperbolic) | 123 (669) | 16 (segments 13 + 3), leaving and re-entering the T(3,4) family |
| E334 (T(3,4), T(5,8)) | 13 families, no T(2,·) family, no hidden reflection | [[−6,−5],[7,6]] (a reflection) | 188 (1893) | 158 (one segment) |
| | | [[6,5],[−7,−6]] | 185 (2111) | 149; **meets a T(2,15) relator** (states 87–92) between two non-torus segments |
| | | [[−7,−6],[13,11]] (hyperbolic) | 215 (2856) | 185 (one segment) |

- Engine runs: E120 at `--cap 30 --store 32 --prodcap 42 --ref '0,1,1,0;-1,0,0,-1'`; E334 at `--cap 32 --store 34 --prodcap 44 --ref '-1,0,0,-1'`.
- Certificates: `certificates/round28_finiteness_{e120_escape_0,e334_escape_0,1,2}{,_elem}.json`.
- Classifications: `results/round28_finiteness_bridge_{e120,e334}.txt`.
- Complete T(2,·) lists (Corollary 3.2): E120 has one partner slope, reflection [[0,1],[1,0]]; E279 has one, [[−1,0],[9,1]]; E334 has no T(2,·) family to enumerate (`results/round28_finiteness_bridge_gsol_E*.txt`).
- **E279 (computed, one engine, not certified).** The closed search at cap 32 (`--ref '1,0,-9,-1;-1,0,0,-1'`) stores an orbit of canonical length 2 (`results/round28_finiteness_bridge_e279_closedsearch_head.txt`). So E279 appears to be **AC-trivial**, which would explain its infinite Ŝ. Not certified here.

So in E59, E120 and E334, each with a T(3,4) relator, every certified escape uses a bridge. By contrast, E436 has a T(8,9) relator and its certified escape stays in the skeleton (§4.2).

### 4.2 The Round 27 escapes stay in the skeleton (computed)

The same classification of R27's certificates gives 0 non-torus states in every case:
- E436, file `round27_newcand_r436_escape_coord.json` (1203 moves): T(2,3), T(8,9), T(2,17);
- R48, file `…_r48_…` (949 moves): T(2,3), T(2,5);
- V21 (5885 moves): T(2,3), T(2,11);
- V23 (8493 moves): T(2,3), T(2,13).

So E59, E120 and E334 give the first certified escapes that pass through non-torus states, as far as the certified data go. They show that the statement "every escape is a twisted T(2,·) junction inside a frozen torus family" (the working hypothesis of Rounds 26–27) is **false in general**.

*Observation (heuristic; 7 classes with certified escapes).* The certified bridge escapes all occur in classes with a T(3,4) family. The certified skeleton escapes occur in classes containing T(2,3) or several T(2,·) families.

### 4.3 What the bridge lemma (B) must use

E59, E120 and E334 each have a T(3,4) relator and at most one T(2,·) relator. U₁₈ᵃ and V20a have two T(2,·) relators and order-12 D, and for V20a no adjacent bridge families appear in R27's junction census. C4, however, does contain a T(3,4) family (§1.4).

Every torus family is adjacent to infinitely many non-torus families: the non-torus words of its partner class. So the object to control is a **bridge**, a path in 𝔉 of non-torus families between two torus families that does not return through the first family's own frame.
- E59's bridge (states 21 → 34) leaves the T(3,4) family through the family of the 11-letter-minimal relator XXYxxyXYYYX.
- It then runs through families of Whitehead-minimal lengths 9, 8, 11 and 13.
- It re-enters a T(3,4) family at state 34 in a different frame.

A bridge lemma must therefore depend on the candidate. Plausible routes:
- a Whitehead-complexity descent showing that every bridge of C_U between torus families of 𝔗₀-type can be replaced by a path through junction states;
- an analysis of which non-torus families of small Whitehead complexity occur in the partner classes of two different frozen T(2,·) families (R26 Def. 1.1). A bridge needs such a coincidence at each of its two ends.

Both are **open**.

---

## 5. T(m,·) junctions (m ≥ 3)

- **Lean.** `twist_torus_m`: for θ = θ₀∘φ_{−c} (x ↦ p, y ↦ p^c q), θ(xⁿy^{m+1}) = p^{n+c}(qp^c)^m q. This is the T(m+1,·) analogue of R27 Lemma 2.1. `ev_twist_m` and `chi_twist_m` give its exponent vector and χ = Qv₁ − Pv₂, linear in the twist c.
- **Theorem A_m (conjectured).** ‖gⁿh^m‖ ≥ (|n|−2)‖g‖ for basis images (g, h) and |n| ≥ 3.
  - Computed by `experiments/round28_finiteness_tmtest.py` for m = 3, 4, 5 and 2 ≤ |n| ≤ 8 with gcd(n,m) = 1, over 6 types ((3,2), (5,2), (7,2), (4,3), (5,3), (7,5); syllable length ≤ 14, ≤ 30,000 pairs each): 5.0·10⁶ checks, 0 violations (`results/round28_finiteness_tm.txt`). The bound is attained (minimal slack 0) for Q = 2; for Q ≥ 3 the slack is ≥ 0.6‖g‖.
  - The proof of Theorem A uses two things specific to m = 2: the overlap argument of (c4) through the Involution Lemma for g²h², and the elliptic case through h⁴ = 1. For k = h^m the analogue of (c4) needs "g²h^m is not an involution", which fails in general. A different argument is needed. **Open.**
- **Consequences if A_m holds (heuristic).** The analogue of Corollary 3.2 would bound the slopes of T(m,·) Ḡ-solutions in F. R27 Theorem 4.6's proof uses only v = ab(w), χ and the Γ₀′-geometry, not m = 2. If it transfers (**not checked here**), all torus junctions of a family become an explicit finite computation, closing (L1).
- By R27 newcand Lemma 1.4, T(p,q) with p, q ≥ 3 has no hidden reflection, so T(m,·) junctions never add generators to R(U) directly. They matter only by connecting to further T(2,·) families, as for C4's T(3,4) family (§1.4).

---

## 6. Lean

`lean/ACResearch/Round28/FinitenessTwist.lean` (self-contained; imports Round24 `Chirality`). It is compiled with `lake env lean`, exit 0. No `sorry` and no `native_decide`. `#print axioms` for the main theorems (`twist_torus_m`, `chi_twist_m`, `comm_conj_of_reach`, `comm_conj_map`, `no_square_half_Q2`, `no_square_half_mod4`, `height_bound`, `hidden_conj`) shows ⊆ {propext, Classical.choice, Quot.sound} (`results/round28_finiteness_lean_compile.log`). The remaining theorems are lemmas used by these.

| theorem | content |
|---|---|
| `pow_succ_conj` | (ab)^{m+1} = a(ba)^m b |
| `twist_torus_m`, `twistWordM_eq` | T(m+1,·) twist identity (§5) |
| `ev_twist_m`, `chi_twist_m` | exponent vector and χ of the twisted word |
| `comm'_swap`, `comm'_inv1`, `comm'_mulR`, `comm_conj_of_reach` | for every pair Nielsen-reachable from (x,y), [u,v] ~ [x,y]^{±1} (Lemma 2.1) |
| `comm_conj_map` | the same in any image group (used for Ḡ) |
| `no_square_half_Q2`, `no_square_half_mod4` | abelian part of the Involution Lemma 2.2(i) |
| `height_bound` | 2·min(a,b) ≤ L and slope in F ⟹ 4·max(a,b) ≤ P·L (H₀ of Corollary 3.2) |
| `hidden_conj` | μ(σβσ⁻¹) = μ(σ)μ(β)μ(σ)⁻¹ (normality of R(U), §1.1) |

Theorem A itself is not formalised; it would need a Bass–Serre tree library.

---

## Reproduction

All from the repository root, heavy jobs under `nice -n 10 bash -c 'ulimit -v 3000000; …'`.

```
# Theorem A exhaustive test (about 10 min)
for t in "3 2" "5 2" "7 2" "9 2" "4 3" "5 3" "8 3" "5 4" "7 5" "8 5"; do
  python3 -B experiments/round28_finiteness_lengthlemma.py $t 16 60000; done   # -> results/round28_finiteness_lengthlemma.txt
# Theorem A_m test
for t in "3 2" "5 2" "7 2" "4 3" "5 3" "7 5"; do python3 -B experiments/round28_finiteness_tmtest.py $t 14 30000; done
# complete T(2,.) junction lists (family files from Round 27 / results/round28_finiteness_families_v20.fam)
python3 -B experiments/round28_finiteness_gsol.py results/round28_finiteness_families_v20.fam          # V20a/b/c, V22
python3 -B experiments/round28_finiteness_gsol.py <R27 family file> --ref "<D as a,b,c,d;...>"           # U18a, C4, R325, U17, C3, AK3
#   outputs: results/round28_finiteness_gsol_{u18a,v20,c4,r325,u17,c3,ak3}.txt
# second implementation: Round 27 engine (results/round28_finiteness_gbar_v20_H40.txt)
# E59 escape: engine run, certificate, three checks, state classification
./r25orb --source xxxYXXY,xYxYxYYYYY --cap 24 --store 26 --prodcap 36 --ref '1,1,0,-1;-1,0,0,-1' \
   --maxorbits 2500000 --timelimit 200 --stop-infinite --explain 3 > results/round28_finiteness_bridge_e59_explain.txt
python3 -B experiments/round25_c4_chain2cert.py results/round28_finiteness_bridge_e59_explain.txt certificates/round28_finiteness_e59_escape
python3 -B experiments/round24_coordinator_acverify.py certificates/round28_finiteness_e59_escape_0.json
python3 -B experiments/round24_coordinator_chirality_replay.py certificates/round28_finiteness_e59_escape_0_elem.json
python3 -B experiments/round28_finiteness_bridgecheck.py certificates/round28_finiteness_e59_escape_0.json       # -> results/round28_finiteness_bridge_e59.txt
python3 -B experiments/round28_finiteness_bridgecheck.py certificates/round27_newcand_{r436,r48,v21,v23}_escape_coord.json  # -> ..._bridge_r27escapes.txt
./r25orb --source xxxYYYY,xyxyxyxYXYXYXY --cap 30 --store 32 --prodcap 42 --ref '0,1,1,0;-1,0,0,-1' --maxorbits 2500000 \
   --timelimit 300 --stop-infinite --explain 3 > results/round28_finiteness_bridge_e120_explain.txt      # E120
./r25orb --source xxyXXyXXy,xxxxxYYYYYYYY --cap 32 --store 34 --prodcap 44 --ref '-1,0,0,-1' --maxorbits 2500000 \
   --timelimit 300 --stop-infinite --explain 3 > results/round28_finiteness_bridge_e334_explain.txt      # E334
#   then round25_c4_chain2cert.py, the two coordinator checkers and bridgecheck exactly as for E59
# E-class skeletons: r26skel --source <pair> --Lt 100 --ref none  -> results/round28_finiteness_bridge_skel_E*.txt
# Lean
export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 10 lake env lean ACResearch/Round28/FinitenessTwist.lean
```

`r25orb`, `r26skel` and `r27gbar` are the Round 25/26/27 engines (`experiments/round25_c4_orbit.cpp`, the Round 26 skeleton source and the Round 27 twisted engine), compiled with `g++ -O2`.

**Files (all new).**
- Experiments: `experiments/round28_finiteness_{fp,gsol,lengthlemma,tmtest,bridgecheck}.py`.
- Results: `results/round28_finiteness_*`.
- Certificates: `certificates/round28_finiteness_{e59_escape_0,e120_escape_0,e334_escape_0,e334_escape_1,e334_escape_2}{,_elem}.json` (5 escapes, each in coordinator and elementary format).
- Lean: `lean/ACResearch/Round28/FinitenessTwist.lean`.

## Leads for Round 29

1. **Prove Theorem A_m (m ≥ 3) and transfer R27 Theorem 4.6 to T(m,·) partners.** This makes every torus junction of a family a finite computation and closes layer (L1). The obstacle is the (c4) step, where the Involution Lemma has no analogue for g²h^m. The data show the bound is attained for Q = 2, so the statement is sharp.
2. **Bridges (layer L3).** All certified bridge escapes (E59, E120, E334) leave a T(3,4) family. Determine whether a frozen T(2,·) family can be the endpoint of a bridge at all. Concretely: enumerate the low-complexity non-torus words in the partner classes of U₁₈ᵃ's and V20a's two families, and look for a second torus family containing them. That is the first step of every bridge. For the three certified bridges, `bridgecheck` lists the bridge families. Then formulate the bridge lemma (B) for classes whose torus families are all T(2,·) with order-12 D. By Theorem 1.1 it is the last missing piece for V20a and U₁₈ᵃ. Also certify E279's apparent AC-triviality.
3. **C4's layer (L2):** a uniform description of the T(5,·)/T(2,·) chain and of the T(3,4) family's connection, which has no T(2,·) junction at any length, so it hangs on T(m,·) junctions or bridges. With Lead 1 this would reduce Ŝ(C4) = D₆ to the bridge lemma alone.
