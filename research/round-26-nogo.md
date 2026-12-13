# Round 26, track `nogo`: a stabilisation no-go for numerical state sums on special polyhedra — over fields of characteristic 0 every solution on every component we computed (two labels; King's full system for {−1,0,1}; four three-label patterns) depends only on (π₁, χ); the only solutions outside the no-go are "dimension-zero" components in characteristic 2, 3, 5, 7 (group type, plus Verlinde type: the Fibonacci data mod 5, which is the setting of Bobtcheva–Quinn), and they are homological on every χ = 1 test polyhedron — no disproof

2026-12-13. Researcher slug `nogo`. **No disproof is claimed and no separation of contractible polyhedra was found.** Below, "computed" means an exact computation in a finite field or over Q, with the command given in §8. It does not mean "proved for all polyhedra".

## Summary

1. **The bubble move and Theorem 1, the stabilisation sector decomposition [proved].** Inserting a theta-sphere on an edge of a special polyhedron P gives a special polyhedron 3-deformation equivalent to P ∨ S² (Lemma 1.1). Any local state sum then acts on the colours of that edge's wings by multiplication with a computable *bubble weight* B(τ) = Σ_{x,y,z} w(x)w(y)w(z)V(τ,x,y,z)² (Lemma 1.2; checked on 438 instances). Consequence (Theorem 1): for every numerical solution of the local move equations, Z splits into 3-deformation-invariant sectors Z_β, one for each value β of B. Every sector with β ≠ 0 depends only on (π₁, χ). So two contractible special polyhedra with ≥ 2 vertices can be told apart only by the **null sector** Z₀ (the triads with B(τ) = 0).
   * *Corollaries [proved]:* real solutions with positive face weights (in particular unitary ones) never separate. A solution that specialises from a non-degenerate one (any characteristic) never separates. **Component criterion:** if every minimal prime of the move ideal is of *type (i)* (B ∉ 𝔭 on supported triads), then every solution over a field of characteristic 0 depends only on (π₁, χ).
2. **Two labels over Q: statesum's Conjecture 6 [proved, given the computed decomposition].** The 29 minimal primes of the two-label ideal form ten explicit families (Zero, M0, M1, D, label-blind, Z/2-even, Z/2-odd and three sums). They give the closed formula of Theorem 4.3: Z(P) is a combination of w-powers in χ and of |H₂(P;F₂)|. The twist factors drop out by **Lemma 4.1 [proved]**: every mod-2 2-cycle contains an even number of twisted 2-cells.
3. **Every characteristic-0 component computed is of type (i) [computed].** This covers:
   * two labels (29 primes);
   * four three-label admissibility patterns (Ising, Rep S₃, a Fibonacci-type pattern and SO(3)₅: 28, 44, 70 and 72 primes);
   * oriented labels {a, a*} (all components);
   * oriented labels {0, 1, 1*} = King's F = {−1, 0, 1}: all four t-sign components, 1 + 3 + 4 + 16 primes, i.e. King's full system.

   On these varieties every solution over a field of characteristic 0 depends only on (π₁, χ) on **all** special polyhedra with ≥ 2 vertices, not only on test polyhedra. This upgrades round-25-kingtv's result for F = {−1, 0, 1} from 41 test polyhedra to all polyhedra. In particular such a solution cannot see Y7's two twisted 2-cells or any orientation data on them.
4. **Oriented labels: automatic equations, two independent checks [computed].** The local equations for labels with an involution are read off from generic move instances. They coincide exactly, move by move, with round-25-kingtv's ideal, which was hand-coded from King's relations in a separate implementation: 121, 50 and 1954 generators for {0,1}, {a,a*} and {0,1,1*}. They are also satisfied by the Z/3 Dijkgraaf–Witten (cycle-counting) point, which gives Z = |H₂(P;Z/3)| on 329 polyhedra, with bubble weight 3.
5. **The gap is real, in positive characteristic only [computed].**
   * **Over F₅ the two-label ideal has 31 minimal primes, two of type (ii)** (exchanged by the label swap). They are the **Fibonacci fusion data reduced mod 5**: d(τ) = 3 ≡ golden ratio, global dimension 1 + 3² = 10 ≡ 0, t(τ) = −1, with values in F₂₅. We verified them exactly against all 140 automatically derived and all 704 round-25 template equations, and B ≡ 0 on the support.
   * Over F₂ there are 5 type (ii) components (Z/2 type); over F₃, F₇, F₁₁ and F₁₃ there are none.
   * In the three-label patterns there are type (ii) components over F₂, F₃ (Rep S₃ type), F₅ (Fibonacci again) and **F₇ (dimensions 1, 3, 5: the Verlinde category Ver₇⁺)**.
   * In every case the global dimension of the supported labels vanishes in the field. This is consistent with Etingof–Nikshych–Ostrik (dim ≠ 0 for fusion categories in characteristic 0): solutions of fusion type cannot be of type (ii) over Q, and no type (ii) solution of any kind was found over Q.
6. **What the characteristic-5 solution computes [computed on the sample; external theorem].**
   * The value is the same, Z = 2, on all 72 acyclic χ = 1 polyhedra of the sample. These are the enumerated ones with H_*(P;Z) = 0 and trivial counts of homomorphisms to Z/2, Z/3, S₃, A₄, together with Y7, Bing's house, the abalone and the FQW surfaces (acyclic over F₂, F₃, F₅, F₇).
   * On all χ = 1 test polyhedra with finite H₁, Z = 2·(|H₁|/5), with (·/5) the Legendre symbol. Z = 0 when b₁ > 0 and for χ ≥ 2.
   * For χ ≤ 0 it takes different values on polyhedra with the same homology. On the 224 enumerated polyhedra with χ ≤ 1, every such difference comes with non-isomorphic π₁, told apart by Alexander polynomials.
   * This is the profile Bobtcheva–Quinn proved for the mod-p reductions of quantum invariants: determined by homology when χ ≥ 1, finer than homology for χ < 1 (so(3) at a 5th root of unity). That theorem is external, and our solution is identified with it only by these matching properties.
   * Contractible complexes have χ = 1, so this sector cannot detect an AC counterexample either.
7. **Conclusion.** For local state sums on special polyhedra:
   * In characteristic 0 a separating numerical solution would have to sit on a type (ii) component. None exists among those computed, and there is a structural reason (ENO) why fusion-type solutions cannot be such.
   * In characteristic p the null sector exists, and is realised by Verlinde-type data, which are the setting of Bobtcheva–Quinn's χ ≥ 1 homology theorem (their theorem itself is stated for reductions of quantum invariants).
   * Whether **every** null-sector solution is homological on χ = 1 is the precise remaining question (§9).

## 0. Setting and conventions

Special polyhedra, colourings, the state sum Z(P) = Σ_c Π_f w(c_f) t(c_f)^{tw(f)} Π_v V(c|v) [Π_e E(c|e)], the move equations (T, U, T1, L̃) and their twist factors are exactly those of [round-25-statesum](round-25-statesum.md) §0–§1 (trivial involution) and, for labels with an involution, of King's Habilitation as encoded in [round-25-kingtv](round-25-kingtv.md) §1 (U = King's N; §6 shows that the two encodings agree). A *numerical solution* is an assignment of values in a field k to all variables that satisfies the local equations. By King's Theorem 13 (external; Matveev's generation theorem for 3-deformations of special polyhedra with ≥ 2 true vertices by T, N, L̃), Z is then an invariant of 3-deformation for special polyhedra with ≥ 2 true vertices.

Status labels: **[proved]** (proof in this report), **[computed]** (exact computation; command in §8), **[external]** (citation), **[conjectured]**. Nothing in this report is Lean-checked.

## 1. The bubble move (proved; checked by computer)

**Construction.** Let e be a triple edge of a special polyhedron P, with wing occurrences o₁, o₂, o₃ on 2-cells W₁, W₂, W₃ (not necessarily distinct). Cut a short segment out of e and replace it by a *theta-sphere*: new true vertices v₁, v₂ on e, three parallel edges g, h, k_m from v₁ to v₂, and three new bigons

  X = (g, −h),  Y₁ = (k_m, −g),  Y₂ = (k_m, −h).

The wing W₁ is rerouted along g, W₂ along h, and W₃ runs along the inner segment k_m; the outer segments k_a, k_b of e keep the triad of e. Call the result P' = bub(P, e). In disk words: every occurrence +e becomes (k_a, z, k_b) and −e becomes (−k_b, −z, −k_a), with z = g, h, k_m on o₁, o₂, o₃ (`move_bubble` in `experiments/round26_nogo_bubble.py`).

**Lemma 1.1 (proved).**
* (a) P' is special: at v₁ and v₂ the four ends are k_a (resp. k_b), g, h, k_m and the six sheets are W₁, W₂, W₃, X, Y₁, Y₂, so the link is K₄.
* (b) χ(P') = χ(P) + 1.
* (c) P' ∖ int X = P, and ∂X = g·h⁻¹ bounds the embedded disk Y₁ ∪_{k_m} Y₂ ⊂ P. Hence P' = P ∪_γ D² with γ null-homotopic, and **P' is 3-deformation equivalent to P ∨ S²**.
* (d) The bubble changes the twistedness of no 2-cell, and X, Y₁, Y₂ are untwisted.

*Proof.*
* (a) At v₁ the corners are {k_a,g} (W₁), {k_a,h} (W₂), {k_a,k_m} (W₃), {g,h} (X), {g,k_m} (Y₁), {h,k_m} (Y₂): every pair of the four ends occurs exactly once.
* (b) The move adds 2 vertices, 4 edges (e is replaced by k_a, k_b, and g, h, k_m are new) and 3 2-cells.
* (c) Removing the open disk X leaves W₁ ∪_g Y₁ = W₁, W₂ ∪_h Y₂ = W₂, W₃ and e = k_a ∪ k_m ∪ k_b, i.e. P. Attaching a 2-cell along a null-homotopic loop is 3-deformation equivalent to attaching it along a constant loop, because homotopic attaching maps give 3-deformation equivalent complexes ([external] Hog-Angeloni–Metzler–Sieradski (HAMS), *Two-dimensional homotopy and combinatorial group theory*, LMS LN 197, Ch. I §2; Wright, Trans. AMS 208 (1975)).
* (d) By Lemma 2 of round-25-statesum, the twist parity change of each sheet through the modified region is a constant of the template, so one instance decides it. The program checks it on 438 instances (polyhedra with 0 and 3 twisted 2-cells, and Y7), all with zero change. ∎

**Lemma 1.2 (bubble weight; proved from locality, checked by computer).** For every state-sum datum (V, w, t[, E]) and every colouring c of P,

  Z(P') = Σ_c W_P(c) · B(c|_e),  B(a,b,c) := Σ_{x,y,z∈L} w(x) w(y) w(z) · V(a,b,c,x,y,z)² [· E(a,b,c) E(a,x,y) E(b,x,z) E(c,y,z)].

Here W_P(c) is the weight of c in Z(P), and V(a,b,c,x,y,z) is the vertex weight of the K₄-colouring whose arcs 01, 02, 03, 12, 13, 23 are coloured a, b, c, x, y, z (node 0 carries the triad (a,b,c) of e). The bracket is present only with edge weights. B is a symmetric function of the triad (a,b,c). For labels with an involution the two bubble vertices carry mirror colourings, and B is read off from a generic instance (§6).

*Proof.* Locality (round-25-statesum, Lemma 1) together with Lemma 1.1(d). The new region contributes:
* two vertices with the same K₄-colouring (the mirror vertex has the same S₄-orbit);
* the three bigon weights w(x)w(y)w(z), for the colours x = c(X), y = c(Y₁), z = c(Y₂);
* no twist factor;
* the edges k_a, k_b, g, h, k_m.

Symmetry: the configuration is symmetric under permuting the pairs (W₁,g), (W₂,h), (W₃,k_m). ∎

*Check [computed].* `python3 -B experiments/round26_nogo_bubble.py` grows test polyhedra from the abalone and Bing's house by random T/U moves and inserts the bubble on every edge in three wing orders. It compares Z(P') computed from scratch with Σ_c W_P(c)B(c|_e) at random values modulo 1000003. Result: 438 instances (|L| = 2 with and without edge weights, |L| = 3, and Y7 for |L| = 2), **0 mismatches**. It also asserts (a)–(d) on every instance.

*Calibration.*
* For the Z/2 cycle-counting solution (V = 1/w on even colourings, w₀ = w₁ = w), B ≡ 2w.
* For the Z/3 cycle-counting solution of §6, B = 3 on supported triads.
* For the Fibonacci Turaev–Viro data over Q(√5), which solve T but not U, B(000) = 1 + φ² = B(011), the global dimension.
* In general, for the tetrahedrally normalised 6j-symbols of a spherical fusion category, the orthogonality relation gives B(τ) = dim 𝒞 on every admissible triad (§3.3).

## 2. Theorem 1: the stabilisation sector decomposition (proved)

Fix a field k and a k-valued solution of the local equations with finite label set L (trivial involution, or an involution as in §6; nothing below uses which). For a special polyhedron P with ≥ 2 true vertices and a triple edge e of P define the **triad measure**

  μ_{P,e}(τ) = Σ_{c : c|_e = τ} W_P(c)   (τ a triad, i.e. the colours of the three wings of e),

so that Z(P) = Σ_τ μ_{P,e}(τ). Let P^{(n)} be P with n bubbles inserted on n disjoint segments of e. Each bubble leaves the triad of the outer segments equal to τ, so applying Lemma 1.2 n times gives

  (2.1)  Z(P^{(n)}) = Σ_τ μ_{P,e}(τ) B(τ)^n.

By Lemma 1.1(c), P^{(n)} ~₃ P ∨ nS². So Z(P^{(n)}) depends only on the 3-deformation type of P and on n (not on e, nor on where the bubbles sit). Write z_n(P) := Z(P^{(n)}).

Let Supp ⊆ L³ be the set of triads that occur as a node triad of some K₄-colouring K with V(K) ≠ 0. Every edge of P ends at a true vertex, so μ_{P,e}(τ) = 0 for τ ∉ Supp. Let β₁, …, β_r be the distinct values of B on Supp.

**Theorem 1 [proved].**
1. (*Sectors.*) For each β ∈ {β₁, …, β_r}, the number Z_β(P) := Σ_{τ: B(τ)=β} μ_{P,e}(τ) does not depend on e and is an invariant of 3-deformation (special polyhedra with ≥ 2 true vertices). Moreover Z = Σ_β Z_β and Z_β(P ∨ S²) = β · Z_β(P).
2. (*Stable sectors see only π₁ and χ.*) If β ≠ 0 and π₁(P) ≅ π₁(P''), then β^{−χ(P)} Z_β(P) = β^{−χ(P'')} Z_β(P''). In particular Z_β(P) = Z_β(P'') for any two contractible special polyhedra P, P'' with ≥ 2 true vertices.
3. (*No-go.*) If B(τ) ≠ 0 for every τ ∈ Supp, then Z(P) depends only on (π₁(P), χ(P)). In particular Z takes the same value on all contractible special polyhedra with ≥ 2 true vertices: on Y7, on Bing's house and on every special spine of B³. In general, for contractible P, P'': Z(P) − Z(P'') = Z₀(P) − Z₀(P''), where Z₀ is the **null sector** (Z₀ := 0 if 0 ∉ B(Supp)).

*Proof.*

(1) Let p_β(X) = Π_{β'≠β}(X − β')/(β − β') be the Lagrange polynomial for the β's. By (2.1), Σ_n (p_β)_n z_n(P) = Σ_τ μ_{P,e}(τ) p_β(B(τ)) = Z_β(P). The left side is a fixed linear combination of the 3-deformation invariants z_n, so Z_β is one and does not depend on e. Σ_β p_β = 1 gives Z = Σ_β Z_β. Finally Z_β(P ∨ S²) = Σ_n (p_β)_n z_{n+1}(P) = Σ_τ μ_{P,e}(τ) B(τ) p_β(B(τ)) = β Z_β(P).

(2) *Topological input.*
* (i) [external, Tietze; HAMS Ch. I] If π₁(K₁) ≅ π₁(K₂) for connected 2-complexes, then K₁ ∨ aS² ~₃ K₂ ∨ bS² for some a, b ≥ 0, and then χ(K₁) + a = χ(K₂) + b. Reason: Tietze moves are 3-deformations together with adding or deleting a relator that is a consequence of the others. Such a relator is null-homotopic, so adding it is ∨S² up to 3-deformation, by the homotopic-attaching-map lemma.
* (ii) For the contractible case the argument is explicit. P ~₃ K_Π for a balanced presentation Π = ⟨x₁..x_n | r₁..r_n⟩ of the trivial group. Each x_i lies in the normal closure of the r_j. In K_Π ∨ nS² = K_{⟨x | r, 1,…,1⟩}, the i-th empty relator can therefore be turned into x_i by multiplying it by conjugates of r_j^{±1} (AC-moves, which are 3-deformations). Then every r_j can be reduced to the empty word by multiplying by conjugates of x_i^{±1}. Finally the generators x_i with relators x_i are removed. Hence **K_Π ∨ nS² ~₃ ∨ⁿS²**. For contractible P, P'' and N ≥ max(n, n''), this gives P^{(m)} ~₃ ∨^m S² ~₃ P''^{(m)} for all m ≥ N.

*Algebra.*
* Contractible case: z_m(P) = z_m(P'') for all m ≥ N, i.e. Σ_τ δ(τ) B(τ)^m = 0 for m ≥ N, with δ = μ_{P,e} − μ_{P'',e''}. Put c_j = Σ_{B(τ)=β_j} δ(τ) over the non-zero values β_j. The terms with B(τ) = 0 vanish for m ≥ 1, so Σ_j c_j β_j^{N+i} = 0 for i = 0, …, r−1. The matrix (β_j^{N+i}) = Vandermonde(β_j^i)·diag(β_j^N) is invertible, so every c_j = Z_{β_j}(P) − Z_{β_j}(P'') vanishes.
* General case: by (i), P^{(a+m)} ~₃ P''^{(b+m)} for all m ≥ 0, so Σ_τ μ_{P,e}(τ) B(τ)^{a+m} = Σ_τ μ_{P'',e''}(τ) B(τ)^{b+m}. The same Vandermonde argument gives β^a Z_β(P) = β^b Z_β(P'') for β ≠ 0. This is the claim, since a − b = χ(P'') − χ(P).

(3) If 0 ∉ B(Supp), then Z = Σ_{β≠0} Z_β and (2) applies to every sector, giving Z(P) = Σ_β β^{χ(P)}·φ_β(π₁(P)). The last sentence follows from (1) and (2). ∎

**Remarks.**
* (a) Nothing beyond 3-deformation invariance of Z and the multiplicative form (2.1) of one stabilisation was used. Any invariant of special polyhedra on which P ↦ P ∨ S² acts on a finite "edge state space" by a diagonalisable operator obeys the same decomposition. For a local state sum the operator is multiplication by B on k^{Supp}, so it is always diagonalisable with finitely many eigenvalues.
* (b) Theorem 1 is the state-sum form of the remark of Bobtcheva–Messia (AGT 3 (2003), Introduction): a multiplicative invariant can detect an AC counterexample only if its value on S² is not a unit. Here no multiplicativity is assumed. A state sum is *sector-wise* multiplicative, and the sectors with invertible eigenvalue are exactly the ones that cannot see anything beyond π₁ and χ.
* (c) The null sector is genuinely unconstrained by stabilisation. A contractible P is never 3-deformation equivalent to some Q ∨ S², since then π₁(Q) = 1 and H₂(Q) would have rank −1. And Z₀(P ∨ S²) = 0 for every P.

## 3. Corollaries

**Corollary 3.1 (positivity/unitarity) [proved].** Let k = ℝ (or any ordered field) and suppose all face weights w(a) > 0 (and all edge weights E > 0, if present). Then B(τ) > 0 for every τ ∈ Supp. Hence every real state sum with positive face weights that satisfies the local move equations is a function of (π₁, χ), and is constant on contractible special polyhedra.

*Proof.* B(τ) = Σ w(x)w(y)w(z)V(τ,x,y,z)² (times positive E-factors) is a sum of non-negative terms. τ ∈ Supp means some V(τ, x, y, z) ≠ 0 (S₄-symmetry lets us put the node carrying τ at position 0). ∎

(A "unitary" vertex weight satisfies V(K̄) = conj V(K) for the mirror colouring. Since S₄ contains the reflections, K̄ is in the orbit of K and V is real. So Corollary 3.1 covers the unitary case: it is the state-sum analogue of the Khovanov–Krushkal–Nicholson unitarity statement, proved here directly.)

**Theorem 3.2 (specialisation) [proved].** Let A be an integral domain with fraction field K, and φ an A-valued solution of the local equations such that φ_K satisfies the hypothesis of Theorem 1(3) over K. Then for every ring homomorphism ψ: A → k into a field (any characteristic), the specialised solution ψ∘φ satisfies Z(P) = Z(P'') whenever π₁(P) ≅ π₁(P'') and χ(P) = χ(P''). In particular it is constant on contractible special polyhedra with ≥ 2 true vertices.

*Proof.* Z_{φ_K}(P) = Z_{φ_K}(P'') by Theorem 1. Both are images of Z_φ(P), Z_φ(P'') ∈ A under the injection A ↪ K, so they agree in A and after ψ. ∎

**Corollary 3.3 (component criterion) [proved].** Let I ⊂ Q[variables] be the ideal of the local equations and 𝔭 a minimal prime of I. Call 𝔭 *of type (i)* if B(τ) ∉ 𝔭 for every triad τ that is supported at the generic point (some vertex variable with node triad τ is ∉ 𝔭); otherwise call it *of type (ii)*. If every minimal prime of I is of type (i), then two things hold:
* **every numerical solution over a field of characteristic 0** is a function of (π₁, χ), hence constant on contractible special polyhedra;
* so is every specialisation (in any characteristic) of a point of some V(𝔭 ∩ Z[variables]).

*Proof.* Apply Theorem 3.2 with A = Z[variables]/(𝔭 ∩ Z[variables]) ⊆ Q[variables]/𝔭. Over Q̄, a geometric component 𝔮 ⊇ 𝔭 ⊗ Q̄ is again of type (i): if a rational polynomial lies in 𝔮, it lies in every Galois conjugate of 𝔮, hence in their intersection 𝔭 ⊗ Q̄. Apply this to B(τ) and to the vertex variables. Every Q̄-point lies on some 𝔮, and every point over a field of characteristic 0 becomes a Q̄-point after embedding its field of definition. ∎

So a separating numerical state sum must live in one of two places:
* on a **type (ii) component** (in characteristic 0);
* or on a component that exists only in positive characteristic and is not a specialisation of a type (i) one.

§5–§7 show that the second kind exists (characteristic 2, 3, 5, 7) and the first kind was not found.

**3.3 Fusion-category data (remark; external input).**
* For tetrahedrally normalised 6j-symbols of a spherical fusion category 𝒞 (labels = simple objects, w = quantum dimensions), orthogonality Σ_x d_x {a b x; c d e}{a b x; c d f} = δ_{ef}/d_e (admissible triads) holds. Summing over x and then over y, z gives B(τ) = (1/d_c) Σ_{y,z} N_{c y}^{z} d_y d_z = Σ_y d_y² = dim 𝒞 for every admissible τ.
* If such data also satisfy the U-equations, Theorem 1 applies whenever dim 𝒞 ≠ 0. This is automatic in characteristic 0 ([external] Etingof–Nikshych–Ostrik, Ann. Math. 162 (2005), Theorem 2.3).
* The case dim 𝒞 = 0 occurs in positive characteristic: for example the Verlinde category Ver_p, p ≥ 5, whose global dimension Σ_{n=1}^{p−1} n² ≡ 0 mod p (so is that of its half Ver_p⁺ = ⟨L_n, n odd⟩, e.g. 1 + 3² = 10 for p = 5 and 1 + 3² + 5² = 35 for p = 7).
* §7 finds exactly these in the move ideals.

## 4. Two labels: proof of statesum's Conjecture 6 (over Q)

Notation of round-25-statesum §3:
* vertex variables V000000 (no arc coloured 1), V000001 (one arc), V000011 (two adjacent), V001100 (two opposite), V000111 (triangle), V001011 (star), V001101 (path), V001111 (triangle + pendant), V011110 (4-cycle), V011111 (all but one), V111111 (all six);
* w0, w1, t0, t1;
* I_TU = the ideal of the T- and U-equations plus t_i² − 1 (93 + 2 generators, 15 variables).

### 4.1 A lemma: twisting is invisible on mod-2 cycles

**Lemma 4.1 [proved].** Let P be a special polyhedron, τ ∈ C²(P; F₂) the cochain of twisted 2-cells and c ∈ C₂(P; F₂) a mod-2 2-cycle. Then ⟨τ, c⟩ = 0: every mod-2 2-cycle contains an even number of twisted 2-cells.

*Proof.*
* At each edge an even number (0 or 2) of the three wings lie in c. So at each true vertex, the arcs of the link K₄ that belong to cells of c form an even subgraph: empty, a triangle or a 4-cycle.
* For a cell f of c and an edge of ∂f, exactly one of the two other wings lies in c ("in") and one does not ("fin"). This labelling depends only on the edge.
* The twistedness of f is the holonomy of the transport of the two other wings around ∂f. At a corner X→Y of f the transport sends the wing {X,Z} to {Y,Z} (round-25-statesum §0; `Poly.twisted`).
* At a vertex whose c-subgraph is the triangle XYZ, "in" = {X,Z} goes to {Y,Z} = "in".
* At a vertex whose c-subgraph is a 4-cycle X–Y–Z–W–X, "in" = {X,W} goes to {Y,W}, which is not in c: the transport exchanges in and fin.
* Since the in/fin labelling is intrinsic, f is twisted iff ∂f has an odd number of corners at 4-cycle vertices.
* Summing over the cells of c, ⟨τ, c⟩ ≡ Σ_{4-cycle vertices v} (number of corners of c at v) = Σ 4 ≡ 0. ∎

*Check [computed].* `python3 -B experiments/round26_nogo_families.py` verifies ⟨τ, c⟩ = 0 for a basis of Z₂(P; F₂) of every polyhedron in the sample of §4.3: 280 basis vectors, 56 of which contain twisted cells, 0 violations. Lemma 4.1 explains why the twist variables never occur in the two-label normal forms (round-25-statesum §3.3). It also makes kingtv's hypothesis (H_ε) unnecessary for the Z/2 sector.

### 4.2 The 29 components are ten explicit families

The 29 minimal primes of I_TU over Q (round-25-statesum `run2.out`, recomputed here by `round26_nogo_btype.py 2 none`) all contain three common generators:
* V001100 − V000011²w0t0 − V001011²w1t1;
* V001101 − V001011V001111w1t0 − V000011V000111w0t1;
* V011110 − V000111²w0t0 − V001111²w1t1.

Reading off the remaining generators, each prime is one of the following families. Here s, s' ∈ {±1} are *edge-gauge signs*: multiplying V(K) by Π_{nodes ν of K} σ(triad(ν)), for any σ: triads → {±1}, does not change any state sum, since each edge has two ends with the same triad.

| family | primes | non-zero vertex weights | other conditions | state sum Z(P) |
|---|---|---|---|---|
| Zero | 1, 5, 9, 23 | none | t arbitrary | 0 |
| M0 (only colour 0) | 4, 22 | V000000 = 1/w0 | t0 = 1 | w0^χ |
| M1 (only colour 1) | 8, 29 | V111111 = 1/w1 | t1 = 1 | w1^χ |
| D (M0 ⊕ M1) | 28 | V000000 = 1/w0, V111111 = 1/w1 | t = (1,1) | w0^χ + w1^χ |
| Tr ("trivial", label-blind) | 24–27 | every V = ±v with v = 1/(w0+w1); signs = edge gauge in s(011), s(111) | t = (1,1) | (w0+w1)^χ |
| E (Z/2, even) | 2, 3, 10, 11 | V000000 = V011110 = 1/w, V000111 = ±1/w | w0 = w1 = w, t0 = 1, t1 = −1 (2, 3) or 1 (10, 11) | 2^{h₂} w^χ |
| O (Z/2, odd) | 6, 7, 20, 21 | V111111 = V001100 = 1/w, V001011 = ±1/w | w0 = w1 = w, t1 = 1, t0 = −1 (6, 7) or 1 (20, 21) | 2^{h₂} w^χ |
| E ⊕ M1 | 18, 19 | E-weights and V111111 = 1/w | w0 = w1, t = (1,1) | (2^{h₂} + 1) w^χ |
| O ⊕ M0 | 14, 17 | O-weights and V000000 = 1/w | w0 = w1, t = (1,1) | (2^{h₂} + 1) w^χ |
| E ⊕ O | 12, 13, 15, 16 | E- and O-weights | w0 = w1, t = (1,1) | 2^{h₂+1} w^χ |

Here h₂ = dim H₂(P; F₂) and χ = χ(P). All statements are for connected special polyhedra with at least one true vertex (no invariance is used).

**Proposition 4.2 [proved].** The state sums in the last column are correct.

*Proof.* Throughout, a colouring c contributes Π_f w(c_f)t(c_f)^{tw f} Π_v V(c|v). With every V equal to ±1/W on its support and every cell weight equal to W, a contributing colouring contributes W^{F−V}·(gauge signs)·(twist signs) = W^χ·(twist signs); the gauge signs cancel in pairs along edges. The singular graph of a connected special polyhedron is connected (each 2-cell is attached along a closed curve in it), and every 2-cell meets a vertex.
- *Zero, M0, M1, D.* In M0 a contributing colouring is all-0 at every vertex, hence c ≡ 0; and t0 = 1. In D, at each vertex the colouring is monochromatic, and two vertices joined by an edge have the same colour (the edge's three wings carry it); connectivity gives c constant.
- *Tr.* Every colouring contributes; Σ_c Π_f w(c_f) = (w0+w1)^F, times v^V.
- *E.* V is supported on the colourings whose 1-coloured arcs form an even subgraph of K₄ at every vertex, i.e. on c ∈ Z₂(P; F₂) (at each edge an even number of wings is coloured 1). The sign of V000111 is the gauge σ(011) = −1. The twist factor is t1^{⟨τ,c⟩} = 1 by Lemma 4.1. Z₂ = H₂ (there are no 3-cells), so Z = |H₂(P;F₂)| w^χ.
- *O.* V is supported on colourings with an odd number of 1's at every edge-end, and c ↦ 1 − c is a bijection onto Z₂(P;F₂) (each edge has three wings). The sign of V001011 is the gauge σ(001) = −1. The twist factor is t0^{#twisted cells with c_f = 0} = t0^{⟨τ, 1−c⟩} = 1 by Lemma 4.1.
- *Sums.* In E ⊕ M1, O ⊕ M0 and E ⊕ O the two supports share no node triad (even vs odd, or all-0 vs all-1). By connectivity a contributing colouring therefore lies entirely in one of them, and Z is the sum. ∎

**Theorem 4.3 (Conjecture 6 of round-25-statesum, over Q) [proved, given the computed decomposition].** For every connected special polyhedron P with at least one true vertex,

  TV(P) ≡ V000000·w0^{χ+1} + V011111·[(w0+w1)^{χ+1} − w0^{χ+1} − w1^{χ+1}] + V111111·w1^{χ+1} + (2^{h₂} − 1)(V001100 + V011110 − 2V011111)·w1^{χ+1}  (mod I_TU ⊗ Q).

*Proof.* I_TU ⊗ Q is radical with the 29 minimal primes above [computed: Singular `radical` and `minAssGTZ`, round-25-statesum §3.1, re-run here]. So it suffices to show that the difference D(P) of the two sides vanishes at the generic point of every prime. At the generic point of each family the right-hand side evaluates to the state sum of Proposition 4.2:
* on Zero all its variables vanish;
* on M0/M1/D the bracket terms vanish, and V000000w0^{χ+1} = w0^χ, V111111w1^{χ+1} = w1^χ;
* on Tr (V000000 = V011111 = V111111 = V001100 = V011110 = v) it is v(w0+w1)^{χ+1} = (w0+w1)^χ;
* on E (V000000 = V011110 = 1/w, the others 0, w0 = w1 = w) it is w^χ + (2^{h₂}−1)w^χ, and on O (V111111 = V001100 = 1/w) the same;
* on E ⊕ M1 and O ⊕ M0 it is (1 + 1 + 2^{h₂} − 1)w^χ;
* on E ⊕ O it is (2 + 2(2^{h₂} − 1))w^χ. ∎

*Second check [computed].* `round26_nogo_families.py` evaluates TV(P) numerically, modulo a large prime, at random points of each of the ten families, including random gauge signs and twist signs. The sample is all 306 enumerated polyhedra of round-25-statesum §3.3, plus Y7, Bing's house, the abalone, the FQW test surfaces and moved/bubbled versions (438 polyhedra). It compares with the table and with the closed formula: 4380 evaluations, **0 mismatches**. The same script checks that the points of all ten families also satisfy the T1- and L̃-equations (all 704 equations of round-25-statesum, 3 random points per family). So, family by family, V(I_TU) ⊗ Q coincides with the variety of King's full system.

**Consequences.**
* (a) Over every field of characteristic 0, every two-label numerical solution of T + U gives Z(P) = a₀ + a₁·|H₂(P;F₂)|, with a₀, a₁ depending only on χ(P). It sees neither π₁ beyond H₁(P;F₂) nor the twisting.
* (b) All 29 components are of type (i) ([computed] `round26_nogo_btype.py 2 none`: bubble weights w0, w1, 2w1, w0 + w1 on the supported triads). So Theorem 1 gives the same blindness on contractible polyhedra by a route that does not use the family table.

## 5. Three labels (trivial involution)

The full three-label ideal (66 vertex classes; round-25-kingtv found its Gröbner basis out of reach within the compute limits) was **not** decomposed. What was done is to decompose four admissibility ansätze completely (round-25-statesum's `admissible` construction: V := 0 on every K₄-colouring with a node triad outside the list; T- and U-equations; `round26_nogo_btype.py 3 <triads>`):

| ansatz (admissible triads) | char 0 | F₂ | F₃ | F₅ | F₇ |
|---|---|---|---|---|---|
| Ising (000, 011, 022, 112) | 28 primes, all type (i) | 4 / **2 type (ii)** | 28 / 0 | 28 / 0 | 28 / 0 |
| Rep S₃ (000, 011, 022, 122, 222) | 44, all (i) | 8 / **4** | 44 / **2** | 46 / **2** | 46 / 0 |
| Fib2 (000, 011, 022, 111, 122) | 70, all (i) | 12 / **8** | 70 / 0 | 72 / **2** | 70 / 0 |
| SO(3)₅ (000, 011, 022, 111, 112, 122) | 72, all (i) | 12 / **8** | 72 / **2** | 74 / **2** | 78 / **4** |

(entries: number of minimal primes / number of type (ii) primes; [computed], `results/round26_nogo_typetests.txt`.)

* *Characteristic 0.* All 214 components are of type (i). The bubble weights on supported triads are w₀, w₁, 2w₁, 2w₂, 3w₂, 6w₂, w₀ + w₁ (the pattern |G|·w of group-type solutions). By Corollary 3.3, every characteristic-0 solution satisfying one of these four ansätze depends only on (π₁, χ). This is a statement about all special polyhedra, not about a test set.
* *Positive characteristic: identification of the type (ii) primes* (`results/round26_nogo_typetests.txt` lists their short generators).
  * F₇, SO(3)₅ ansatz: w₀ : w₁ : w₂ = 1 : 3 : 5 and t = (1, −1, 1). These are **the dimensions of Ver₇⁺ = ⟨L₁, L₃, L₅⟩**, the Verlinde category in characteristic 7 (the mod-7 shadow of SO(3)₅). Global dimension 35 ≡ 0, and V111222 needs √3 ∉ F₇.
  * F₅, ansätze Rep S₃ / Fib2 / SO(3)₅: the two-label Fibonacci-mod-5 point of §7, with the third label unsupported.
  * F₃, Rep S₃ ansatz: w = (1, 1, −1) = the Rep S₃ dimensions (1, 1, 2), global dimension 6 ≡ 0.
  * F₃, SO(3)₅ ansatz: w = (1, −1, 1), Σ w² = 3 ≡ 0.
  * F₂: in every case w₀ = w₁ (= w₂).
* *Observation [computed, all cases above and §7].* On every type (ii) prime found, Σ_{supported a} w(a)² = 0 once w(0) is normalised to 1, i.e. the "global dimension" vanishes. This matches §3.3.

## 6. Labels with an involution (oriented sheets)

**Conventions.**
* Every 2-cell carries the orientation of its disk word. A colouring assigns c_f ∈ L, and the cell read against its word carries c_f*.
* A corner of f running from edge-end X to edge-end Y colours the ordered pair (X,Y) by c_f and (Y,X) by c_f*.
* V is a function on S₄-orbits of such oriented K₄-colourings. No chirality is imposed: an abstract special polyhedron has no orientation at a vertex, and S₄ contains the reflections.
* w(a) = w(a*) and t(a) = t(a*), forced by independence of the choice of disk orientation.

These are King's conventions (round-25-kingtv §1).

**Automatic derivation [computed].** `experiments/round26_nogo_oriented.py` finds *generic* instances of each move inside actual polyhedra: all sheets through the region lie on distinct 2-cells. It grows them from Y7 and Bing's house by random T/U moves. For each move it reads off the local equation for every colouring of the boundary cells:
* the old vertices on one side;
* on the other side, the new vertices, the new cells' w t^{tw}, and t^{δ} for boundary cells whose twistedness changes.

No template is typed in. Equations of non-generic instances are specialisations of the generic ones (sheets on equal cells get equal or dual colours; t-factors multiply, and t² = 1).

**Validation.**
* (a) Trivial involution, two labels: the automatic T+U set equals round-25-statesum's hand-template set exactly (93 = 93 generators, identical up to sign).
* (b) **Independent second implementation:** `experiments/round26_nogo_kingcmp.py` maps King's S₄-classes to ours and compares generator sets with `round25_kingtv_core.king_ideal`, which was hand-coded from King's relations (BE, N, L̃). They are **identical up to sign, move by move**:

  | label set | T ↔ BE | U ↔ N | L̃ ↔ L̃ | total |
  |---|---|---|---|---|
  | {0,1}, trivial involution | | | | 121 = 121 |
  | {a, a*} | | | | 50 = 50 |
  | {0, 1, 1*} | 1661 | 101 | 192 | 1954 = 1954 |

  These counts are kingtv's 123, 51 and 1956 minus the t² − 1 generators.
* (c) The Z/3 Dijkgraaf–Witten point (labels 0, 1, −1 = 1*; V = 1 iff Σ_{j≠s} col(s→j) ≡ 0 mod 3 at every node; w = t = 1) violates none of the 2056 equations (T, U, T1, L̃). It gives **Z(P) = |H₂(P;Z/3)| on all 329 test polyhedra**, which equals |H¹(P;Z/3)| when χ(P) = 1.
* (d) Its bubble weight, computed from a generic bubble instance, is B = 3 on the four supported head triads 000, 012, 111, 222, and 0 elsewhere.

**Type tests [computed]** (`round26_nogo_ocomp.py`, per CRT component t := ε, weights kept as variables, over Q, `minAssChar`):

| label set | component (t-signs) | minimal primes | supported triads, bubble weights | type |
|---|---|---|---|---|
| {a, a*} | t = + | 2 | all four triads, B = 2w (prime 1); none (prime 2) | (i) |
| {a, a*} | t = − | 1 | none (all V vanish) | (i) |
| {0, 1, 1*} | (t₀, t₁) = (−, −) | 1 | none (all V vanish) | (i) |
| {0, 1, 1*} | (−, +) | 3 | B = 4w₁ on {001, 002, 111, 112, 122, 222}; none; B = 2w₁ on {111, 112, 122, 222} | (i) |
| {0, 1, 1*} | (+, −) | 4 | none; B = w₀ on {000}; B = 4w₁ on {000, 011, 012, 022} (twice) | (i) |
| {0, 1, 1*} | (+, +) | 16 | B ∈ {w₀, 2w₁, 3w₁ (Z/3 type), 4w₁, w₀ + 2w₁ (label-blind)} on the supported triads of each prime; nowhere 0 | (i) |

The test list is Y7, the abalone and nine FQW surfaces, all with χ = 1 and acyclic over F₂, F₃, F₅, F₇; one of them, `5.28.136`, is marked non-contractible in the FQW data. On every prime computed, TV(X) − TV(Bing) reduces to 0 for every X in the list. So on these components nothing separates the test polyhedra.

**Consequence (Corollary 3.3).** King's full system for F = {−1, 0, 1} has only type (i) minimal primes over Q (24 in total, by the CRT splitting t = ±1). So **every numerical solution of King's equations for F = {−1, 0, 1} over a field of characteristic 0 is a function of (π₁, χ) on all special polyhedra with ≥ 2 true vertices.** It is constant on contractible ones; in particular it takes the same value on Y7 and on the B³ spines. Round-25-kingtv established equality on 41 test polyhedra (and for TV(Y7) = TV(B³) in the full quotient). The present statement covers every special polyhedron, but only numerical solutions: nilpotent structure of the quotient is not addressed by Theorem 1. kingtv found the quotient reduced wherever it was computed. This rests on Singular's `minAssChar` (one CAS). The input ideal is cross-checked by two implementations (check (b)), and the Gröbner basis sizes of the components agree with kingtv's independent runs (42 for (−,−)).

**Y7's twisted 2-cells.**
* On every type (i) component, Theorem 1 shows that no local state sum, oriented or not, can see any feature of Y7 beyond π₁(Y7) = 1 and χ(Y7) = 1. In particular it cannot see its two twisted 2-cells or orientation data on them.
* For the Z/3 point the twisted cells enter only through t ≡ 1.
* For the two-label families they drop out by Lemma 4.1.

A twisted-cell or orientation effect on a contractible polyhedron would therefore require a type (ii) (null-sector) component. None was found in characteristic 0.

## 7. The null sector: where a separating state sum would have to live

### 7.1 Two labels in positive characteristic [computed]

The Singular input of §4 (I_TU, B, supports) was re-run over F_p (`ring r = p`):

| p | 2 | 3 | 5 | 7 | 11 | 13 |
|---|---|---|---|---|---|---|
| minimal primes | 10 | 29 | **31** | 29 | 29 | 29 |
| type (ii) | **5** | 0 | **2** | 0 | 0 | 0 |

A partial elimination over Z, J = I_TU + (B(τ)) + (u·V_s − 1) with u a new variable, gives J ∩ Z ∋ 10, 5, 1, 10, 5, 1 for the pairs (τ, s) = (000, V000000), (000, V000001), (000, V000011), (000, V000111), (001, V000001), (001, V000011). So these pairs admit B-degenerate supported points only in characteristic 2 or 5. The remaining 14 pairs exceeded 3 GB.

### 7.2 The characteristic-5 solution: Fibonacci data mod 5 [computed, verified twice]

Prime 30 over F₅ (prime 21 is its image under 0 ↔ 1) consists of:
* t₀ = 1, t₁ = −1, w₀ = 2w₁;
* V111111 = V000000 = −2/w₁, V011111 = V011110 = 2·V111111, V000111² = 2·V111111²;
* all other V = 0.

With w₁ = 1 this is w = (2, 1); V111111 = V000000 = 3, V011111 = V011110 = 1, V000111 = 3s with s² = 2, so s ∈ F₂₅ ∖ F₅.

* *Fusion rules.* The admissible triads are 000, 011, 111. These are the Fibonacci fusion rules with 0 = 𝟙 and 1 = τ.
* *Dimensions.* d(τ) = w₁/w₀ = 3, and 3 is the double root of x² − x − 1 ≡ (x − 3)² mod 5 (the golden ratio mod 5).
* *Global dimension.* 1 + d(τ)² = 10 ≡ 0.

These are the Fibonacci (Yang–Lee) data reduced at the prime (√5) of Z[φ], the Verlinde category Ver₅⁺. Over Q(√5) the Fibonacci data solve T but not U (they are not among the 29 primes). Mod 5 they solve U as well, with t(τ) = −1.

*Verification.*
* `python3 -B experiments/round26_nogo_charp.py check`: for both primes, both signs of s and all w₁ ∈ F₅*, the point satisfies **all 140 automatically derived equations (T, U, T1, L̃) and all 704 hand-template equations of round-25-statesum, exactly in F₂₅**. These are two independent derivations.
* B = 0 on the three supported triads.
* Z is unchanged along random T/U/T1/L̃ move sequences, and Z(bubbled P) = 0, as Theorem 1(1) predicts for the null sector.

*Values* (`python3 -B experiments/round26_nogo_charp.py table`; full output in `results/round26_nogo_charp_eval.txt`):
* **On all 72 χ = 1 polyhedra of the sample that are acyclic** — enumerated ones with H_*(P;Z) = 0 and trivial counts of homomorphisms to Z/2, Z/3, S₃, A₄, and the others (Y7, Bing's house, the abalone, FQW surfaces, moved and bubbled versions) acyclic over F₂, F₃, F₅, F₇ — **Z = 2**. 64 of these polyhedra have ≥ 2 vertices.
* On all χ = 1 polyhedra of the sample with finite H₁:

  Z(P) = 2·(|H₁(P;Z)| / 5),  with (·/5) the Legendre symbol.

  Observed values: trivial ↦ 2, Z/2 ↦ −2, Z/3 ↦ −2, Z/4 ↦ 2, Z/5 ↦ 0, Z/6 ↦ 2, Z/7 ↦ −2, Z/8 ↦ −2, (Z/2)² ↦ 2.
* Z = 0 on all χ ≥ 2 polyhedra of the sample.
* For χ ∈ {0, −1}, Z takes several values within classes of equal homology. For example, on χ = 0, H₁ = Z it takes the values 0, 1, 2, 3, 4.

*Is it a function of π₁?*
* `round26_nogo_pi1.py` computes, with GAP, for all 224 enumerated polyhedra with χ ≤ 1:
  * abelian invariants;
  * numbers of subgroups of index 2–5;
  * numbers of epimorphism classes onto D₁₀, F₂₀, A₅, SL(2,5), PSL(2,7).
* These invariants split the 224 polyhedra into 39 classes. Z is constant on 37 of them.
* In the two others (χ = 0, H₁ = Z) the sub-classes with different Z have **non-isomorphic π₁**:
  * {Z = 1: π₁ ≅ Z (GAP simplifies to one generator, no relator)} vs {Z = 0: ⟨a,b | a⁻¹b³a⁻²b⁻¹⟩}. The latter has Alexander polynomial 1 − t + t³ − t⁴ + t⁵ ≠ 1 (Fox calculus: Δ = gcd of the two Fox derivatives for a 2-generator 1-relator presentation with H₁ = Z), so it is not Z. Consistently, its relator is not primitive: b occurs with exponents of both signs (Cohen–Metzler–Zimmermann).
  * {Z = 3: Alexander polynomial 1 − t + t³} vs {Z = 2: 1 − t + t³ − t⁴ + t⁶}.

So on this sample Z is a function of the computed π₁-data. **No pair with isomorphic π₁ and equal χ but different Z was found** [computed].

*Relation to Bobtcheva–Quinn ([external]).*
* I. Bobtcheva and F. Quinn, *The reduction of quantum invariants of 4-thickenings*, Fund. Math. 188 (2005) 21–43 (arXiv math/0012212): the 0-term of the Ohtsuki-type expansion of a quantum invariant at a prime root of unity gives Quinn's mod-p invariant of 2-complexes.
* That invariant depends only on homology when χ ≥ 1, and not in general when χ < 1.
* The so(3) invariant at a 5th root of unity distinguishes complexes with the same homology when χ < 1.
* The characteristic-5 solution has exactly this profile (Fibonacci = so(3) at a 5th root of unity): homology-determined at χ = 1 (Legendre symbol of |H₁|), finer than homology at χ ≤ 0.
* **[conjectured]** It is BQ's reduced so(3)₅ invariant up to normalisation. If so, BQ's theorem shows that it is constant on contractible complexes, which have χ = 1.

### 7.3 Characteristic 2 [computed]

The five type (ii) primes over F₂ all have t = 1 and w₀ = w₁, and their vertex weights are 0/1-valued (generators in `results/round26_nogo_typetests.txt`). These are reductions of the Z/2-type families, whose B = 2w ≡ 0. On all enumerated polyhedra their values are determined by dim H₂(P;F₂): (Z₁,…,Z₅) = (1,0,0,0,1) if H₂(P;F₂) = 0 and (0,0,1,1,0) otherwise (`round26_nogo_charp.py char2`).

### 7.4 Summary of the null sector

Every type (ii) component found has vanishing global dimension in its characteristic. There are two kinds:
* *group type*: Z/2 in characteristic 2, Rep S₃ in characteristic 3. These are homomorphism counts mod p, hence functions of π₁.
* *Verlinde type*: Ver₅⁺ in characteristic 5, Ver₇⁺ in characteristic 7. These are BQ-type invariants: homological at χ = 1 on every test polyhedron (p = 5), and not homology-determined below.

This matches the classification of symmetric fusion categories:
* characteristic 0: Rep(G) and super-Tannakian ones (Deligne);
* characteristic p: everything fibres over Ver_p (Ostrik, arXiv 1503.01492).

**[conjectured]** The U-equation (King's N) forces the underlying category to be symmetric, and all solutions with invertible B come from symmetric fusion categories. For the AC conjecture the question is then whether *every* null-sector solution is homological at χ = 1. For quantum-group reductions, BQ answer yes.

## 8. Computations and reproduction

All commands run from the repository root with `python3 -B` (no `__pycache__`). Heavy Singular/GAP runs used `nice -n 10` and `ulimit -v 3000000`. Scratch directory: /tmp/claude-0/s/481689775154/scratchpad/nogo.

* **Bubble move:** `python3 -B experiments/round26_nogo_bubble.py` → 438 instances, 0 mismatches (`results/round26_nogo_checks.txt`).
* **Two-label families, Lemma 4.1, Theorem 4.3 check:** `python3 -B experiments/round26_nogo_families.py` (needs the FQW data of round-25-statesum for the FQW surfaces; otherwise they are skipped).
* **Type tests, trivial involution:**
  * `python3 -B experiments/round26_nogo_btype.py 2 none D`, then `cd D && Singular -q bt_run.sing`.
  * Three labels: `python3 -B experiments/round26_nogo_btype.py 3 000,011,022,112 D` (Ising); likewise `000,011,022,122,222` (Rep S₃), `000,011,022,111,122` (Fib2), `000,011,022,111,112,122` (SO(3)₅).
  * Over F_p: `sed -i 's/ring r = 0,/ring r = p,/' D/bt_ring.sing` before running Singular.
  * Each run takes seconds. Outputs: `results/round26_nogo_typetests.txt`.
* **Oriented labels:**
  * `python3 -B experiments/round26_nogo_oriented.py validate` (checks (a), (c), (d) of §6);
  * `python3 -B experiments/round26_nogo_kingcmp.py` (check (b));
  * `python3 -B experiments/round26_nogo_oriented.py singular inv3 D` (also `inv2`; default moves T, U, L̃), then `python3 -B experiments/round26_nogo_ocomp.py D -- -+ +- ++`. Here the first `--` is read as the sign pattern (−,−); use `minAssChar`, since `minAssGTZ` overflows in `hilb`.
  * (−,−), (−,+), (+,−) take 13–15 s each; (+,+) takes 826 s.
* **Characteristic 5:** `python3 -B experiments/round26_nogo_charp.py check`, `… table`, `… char2`. Then:
  * `python3 -B experiments/round26_nogo_pi1.py pi1.g pi1_recs.json && gap -q pi1.g > pi1.txt` (about 25 min);
  * `python3 -B experiments/round26_nogo_pi1.py analyse pi1_recs.json pi1.txt`;
  * `python3 -B experiments/round26_nogo_pi1.py alex pi1_recs.json 12,13,14,144,145,146,117,119,120,121,122,24`.

  Outputs: `results/round26_nogo_charp_eval.txt` (it includes the raw GAP output).
* **Integer elimination** (partial): Singular over `integer` on J = I_TU + (B(τ)) + (u V_s − 1); log in `results/round26_nogo_typetests.txt`.

Files created:
* `experiments/round26_nogo_{bubble,families,btype,oriented,kingcmp,ocomp,charp,pi1}.py`;
* `results/round26_nogo_{typetests,checks,charp_eval}.txt`;
* this report.

## 9. What remains open

1. **Characteristic 0, larger label sets.** We do not know whether a type (ii) component exists for the full three-label ideal with trivial involution (only four admissibility patterns were done) or for |L| ≥ 4. Theorem 1 reduces the question to a finite algebraic one per label set: does B(τ) vanish on some component where τ is supported? By ENO it cannot happen for solutions coming from spherical fusion categories. A characteristic-0 type (ii) solution would have to be non-fusion-like (e.g. with non-invertible "F-matrices").
2. **Null sector at χ = 1.** We have not proved that every characteristic-p null-sector solution is homological on χ = 1 polyhedra. This is the exact remaining gap for state sums on special polyhedra; BQ prove it for reductions of quantum invariants.
3. **Is the characteristic-5 solution BQ's invariant?** We identified it only through matching properties. The Legendre-symbol formula for χ = 1 is conjectured from the sample, not proved.
4. **χ ≤ 0.** Do the Verlinde-type solutions distinguish polyhedra with isomorphic π₁ and equal χ (homotopy-equivalent or simple-homotopy-equivalent pairs)? This is relevant to the generalised AC conjecture, not to AC itself.
5. **Lean.** Nothing here is formalised. The algebra of Theorem 1 (Vandermonde) and Lemma 4.1 are good small targets.

## Leads for Round 27

1. **Close the null sector at χ = 1 (highest value).** Prove, in state-sum language, that a solution with B ≡ 0 on its support (global dimension 0) is homology-determined on χ = 1 special polyhedra. Two routes: BQ's argument, or a "half-bubble" (punctured S²) relation together with Theorem 1. Together with Theorem 1 this would close *all* local state sums on special polyhedra with labels on 2-cells, in every characteristic, as tools for AC. The alternative outcome is a null-sector solution that is not of quantum-group type, which would be the only remaining candidate for a separation.
2. **Type tests instead of full invariants.** Corollary 3.3 needs only the minimal primes and B. Run it for the full three-label ideal with trivial involution (66 classes; sector J-tests J = I + (B(τ)) + (uV_s − 1) over Q, one CRT component at a time, are cheaper than decompositions) and for oriented four-label sets such as {0, 1, 1*, 2}, and for |L| = 4 admissibility patterns of dimension-zero categories (Ver₇, Ver₁₁⁺, Rep G in characteristic p | |G|). Evaluate the Ver₇⁺ point of §5 on the sample to test the BQ profile at p = 7.
3. **χ ≤ 0 separations with the same π₁.** Evaluate the characteristic-5 and characteristic-7 null-sector solutions on pairs of special polyhedra with isomorphic π₁ and equal χ ≤ 0 that are not known to be 3-deformation equivalent. Examples: punctured spines of the homotopy-equivalent lens spaces L(7,1), L(7,2), and 2-complexes with π₁ ≅ Z built from balanced presentations of the trivial group by adding a free generator. A difference with equal π₁ would be the first state-sum invariant of 2-complexes beyond homotopy type in this programme. It would bear on the generalised AC conjecture, not on AC itself.

## References

* [external] R. King, *Habilitationsschrift* (Frankfurt) on Turaev–Viro-type invariants of 2-complexes, and arXiv math/0509187; as encoded in round-25-kingtv (Theorem 13: T, N, L̃ generate 3-deformation of special polyhedra with ≥ 2 vertices).
* [external] S. Matveev, *Algorithmic Topology and Classification of 3-Manifolds*, Springer (2nd ed. 2007), Ch. 1 (special polyhedra, moves).
* [external] C. Hog-Angeloni, W. Metzler, A. Sieradski (eds.), *Two-dimensional homotopy and combinatorial group theory*, LMS Lecture Notes 197 (1993), Ch. I; P. Wright, Trans. AMS 208 (1975).
* [external] I. Bobtcheva, F. Quinn, *The reduction of quantum invariants of 4-thickenings*, Fund. Math. 188 (2005) 21–43, doi:10.4064/fm188-0-2 (preprint arXiv math/0012212, "Relation between quantum invariants of 3-manifolds and 2-dimensional CW-complexes"): homology determination for χ ≥ 1; the so(3) invariant at a 5th root of unity distinguishes complexes with equal homology for χ < 1. https://www.impan.pl/en/publishing-house/journals-and-series/fundamenta-mathematicae/all/188/0/89004/the-reduction-of-quantum-invariants-of-4-thickenings , https://arxiv.org/abs/math/0012212
* [external] I. Bobtcheva, M. G. Messia, *HKR-type invariants of 4-thickenings of 2-dimensional CW complexes*, Algebr. Geom. Topol. 3 (2003) 33–87 (arXiv math/0206307).
* [external] M. Khovanov, V. Krushkal, J. Nicholson, arXiv 2312.07429 (unitary/semisimple TQFTs and AC).
* [external] P. Etingof, D. Nikshych, V. Ostrik, *On fusion categories*, Ann. Math. 162 (2005) 581–642 (dim 𝒞 ≠ 0 in characteristic 0).
* [external] V. Ostrik, *On symmetric fusion categories in positive characteristic*, arXiv 1503.01492 (Ver_p); P. Deligne, *Catégories tensorielles*, Mosc. Math. J. 2 (2002).
* [external] M. Cohen, W. Metzler, A. Zimmermann, *What does a basis of F(a,b) look like?*, Math. Ann. 257 (1981) 435–445 (primitive elements of F₂).
* [external] Fagan–McCammond (AK(3) fake surface Y7), FQW enumeration of fake surfaces (arXiv 2412.12293 and data), as used in round 25.
* Round 25 reports: [round-25-statesum](round-25-statesum.md), [round-25-kingtv](round-25-kingtv.md), [round-25](round-25.md); round 24: [round-24-deformation](round-24-deformation.md).
