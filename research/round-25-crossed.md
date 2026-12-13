# Round 25, track `crossed`: free crossed modules over free groups are fibre products, so they carry no "non-abelian torsion"; Barmak's pair reduced to an explicit relative pair with a Magnus-type obstruction. No disproof.

2026-12-13. Researcher slug `crossed`. Stable route: is there a Q\*\*-invariant (3-deformation invariant) finer than simple homotopy type?

**No disproof is claimed. No new invariant is claimed.** The results below are negative/structural results with proofs, explicit move certificates, and exact obstructions to two natural completion strategies for Barmak's pair. Status labels: **proved** (full proof here), **Lean** (also machine-checked), **computed** (reproduction command given), **external** (citation), **conjectured**.

---

## 0. Summary

1. **Theorem A (proved; core Lean-verified).** Let `∂ : C → F` be any crossed module over a free group `F` (for example Whitehead's free crossed module `C(R) → F(X)` of a presentation `⟨X | R⟩`, with `π₂ = ker ∂`). Then `ker ∂ ∩ [C, C] = 1`, and `c ↦ (∂c, [c])` is an isomorphism of crossed modules
   `C ≅ N ×_{N^ab} C^ab`, `N = ∂(C)`.
   For a free crossed module `C^ab = ZG^m` (`G = F/N`), so a free crossed module is *the fibre product of the relator subgroup and the relation-module presentation map*. Consequences (proved): a basis is determined by its boundary tuple and its abelianization (A1); automorphisms over `id_F` form a *linear* group `{1 + δ : δ ∈ Hom_ZG(ZG^m, π₂)}` (A2); for balanced presentations of the trivial group the free crossed module is `(F, id)`, bases modulo elementary (and stabilization) moves are literally Q- (Q\*\*-) classes of presentations, and every crossed-module-valued invariant is a quotient (group-homomorphism) invariant (A3). Lean: `lean/ACResearch/Round25/CrossedFibre.lean` (no `sorry`, no `native_decide`, axioms `propext, Classical.choice, Quot.sound`).
   **Answer to mandate (1):** beyond the relator tuple and linear data (relation module, `GL_m(ZG)`/`K₁`/Whitehead-torsion-type classes) there is no additional non-abelian torsion of free crossed modules over free groups; the crossed-module reformulation of stable AC for the trivial group is tautological.
2. **Substitution pairs (proved).** For `K_ψ(P)` vs `K_ψ(std)` (Round 24) the two free crossed modules are canonically isomorphic, and the bases become `(ρ_S, θ(R))` vs `(ρ_S, θ(Y))` where `θ : F(Y) → C(S ∪ ψ(Y))`, `y_i ↦ ρ_{ψ(y_i)}`. Any crossed-module morphism that separates them yields an ordinary (Round 24) quotient obstruction for `P` itself (Prop. A4). With the identity morphism the obstruction lives in `θ(F(Y)) ≅ ψ(F(Y)) × A` with `A` central; for `|Y| = 2` (e.g. `AK(3)`), by the Round 24 Lean theorem on abelian kernels this is either `P` in `F(Y)` itself (tautological) or empty. So for *every* `Q` (Z², Z/n × Z/n, surface groups, BS groups ...) the crossed-module invariant is computable and provably does not separate the pair beyond deciding AC-triviality of `P` itself.
3. **Quinn's s-move (proved + external).** An s-move induces an isomorphism of free crossed modules whose basis change has unitriangular (elementary) abelianization, given by a non-circular Peiffer-resolved formula (Prop. B). Hence every crossed-module, linear (torsion, relation module) and quotient invariant is s-move invariant. For `m = 1` and `π₁(K)` with the Magnus property (free groups: Magnus; closed orientable surface groups: Bogopolski) an s-move is a Q-equivalence rel `K` (Prop. B2). So a Q\*\*-invariant finer than simple homotopy type must be sensitive to s-moves with `m ≥ 2` or over non-Magnus `π₁(K)`. Via Hog-Angeloni–Metzler 1990/1991 (external): no Q\*\*-invariant depending only on relators modulo a fixed derived term `N^(n)`, and no wedge-multiplicative invariant with cancellable value on the `Z/2 × Z/4` complex, can be finer than simple homotopy type (Cor. C1, C2).
4. **Barmak's pair at the Q\*\* level (computed + proved).** (a) The Cohn/Suslin factorization `Evans⁻¹ ⊕ 1 = [I + v e₃ᵀ, I + e₃ uᵀ]` is realized by 37 explicit Q-moves on `B₂ ∨ z` (checker-verified certificate); the result has exactly the linear data of `B₁ ∨ z`. (b) The naive clean-up fails: for the realized tuple `(u₁,u₂,u₃)`, `u₂ ∉ ⟨⟨u₁,u₃⟩⟩` (explicit `S₅` witness, two implementations). (c) New explicit reduction: `B₂ ∨ z ~Q* (s₁, s₂, z e)` (one Nielsen automorphism `z ↦ z e` + 13 Q-moves) and `B₁ ∨ z ~Q (s₁, s₂, z)` (stabilization of `B₁` + 7 Q-moves), with **short** words `s₁ = z⁻²·q c q⁻¹` (length 12), `s₂ = [x, z⁻¹]`, `e = YxyxYXyX`. So `B₁ ∨ z ~Q* B₂ ∨ z ⟺ (s₁,s₂,z) ~Q* (s₁,s₂,ze)`. (d) Relative obstruction: in `H = F(x,y,z)/⟨⟨s₁,s₂⟩⟩` the elements `z` and `ze` have the same normal closure but are **not conjugate up to inversion** (explicit `A₅`/`S₅` witnesses, cycle types `5` vs `2²1`), so the pair cannot be connected by moves on the third relator alone: it is a relative pair of exactly the Hog-Angeloni–Metzler 2006 type (Magnus property fails). Fernández (external) shows `B₁ ~Q** B₂`, so this family is not a counterexample source; an explicit Q\*\* certificate is still open.

---

## 1. Setting and conventions

`F = F(X)` free, `R = (R_1,…,R_m)` relators, `N = ⟨⟨R⟩⟩`, `G = F/N`. `[u,v] = u v u⁻¹ v⁻¹`, `ᵍc = g·c` the action. Q-moves: invert a relator, multiply a relator by a conjugate of another (left or right), conjugate a relator, permute. Q\*: also automorphisms of `F`. Q\*\*: also stabilization `⟨X | R⟩ ↔ ⟨X, z | R, z⟩`; Q\*\*-equivalence of standard complexes is 3-deformation (Wright; Hog-Angeloni–Metzler–Sieradski, LMS LN 197, Ch. I, XII).

**Free crossed module** (Whitehead; Brown–Huebschmann 1982): `C = C(R)` is the group generated by symbols `f·ρ_i` (`f ∈ F`) modulo the Peiffer relations; `∂(f·ρ_i) = f R_i f⁻¹`; crossed-module axioms `∂(f·c) = f ∂(c) f⁻¹`, `∂(c)·c' = c c' c⁻¹`. `π₂(K(X|R)) = ker ∂`, a `ZG`-module; `C^ab ≅ ZG^m` (free on `[ρ_i]`), and the abelianized boundary `ε : ZG^m → N^ab` is the relation-module presentation map (Fox derivatives / Lyndon). A **basis** of `C` is a family `β` such that `C` is the free crossed module on `β` (with boundary `∂|β`). **Elementary moves** on bases: `β_i ↦ β_i^{-1}`, `β_i ↦ f·β_i`, `β_i ↦ β_i (f·β_j)^{±1}` or `(f·β_j)^{±1} β_i` (`j ≠ i`). Under `∂` they are exactly Q-moves; under abelianization they act by elementary matrices `E_ij(±f̄)` and diagonal units `±f̄`.

---

## 2. Theorem A: crossed modules over free groups are fibre products

**Theorem A (proved; Lean for (a), (b), (c); (d) assembled from them by hand).** Let `∂ : C → F` be a crossed module over a free group `F` and `N = ∂(C)`.

(a) `ker ∂` is central in `C`, and `ker ∂ ∩ [C, C] = 1`.

(b) The map `Λ : C → N × C^ab`, `c ↦ (∂c, [c])` is injective.

(c) The image of `Λ` is the fibre product `N ×_{N^ab} C^ab = {(n, a) : n̄ = ∂^ab(a) in N^ab}` (this holds for any homomorphism).

(d) Hence `Λ : C ≅ N ×_{N^ab} C^ab`, an isomorphism of crossed modules over `F` when the target carries the action `f·(n, a) = (f n f⁻¹, f̄ a)` and boundary `(n, a) ↦ n`. For a free crossed module `C(R)`: `C(R) ≅ N ×_{N^ab} ZG^m` with structure map `ε`.

*Proof.* (a) If `∂a = 1` then by the Peiffer identity `a c a⁻¹ = ∂(a)·c = c`, so `ker ∂ ≤ Z(C)`. `N ≤ F` is free (Nielsen–Schreier), so the surjection `∂ : C → N` has a homomorphic section `s` (choose preimages of a free basis). For `c ∈ C` put `a_c = s(∂c)⁻¹ c ∈ ker ∂`; it is central, hence `[g, h] = [s(∂g) a_g, s(∂h) a_h] = [s(∂g), s(∂h)] = s(∂[g,h])`. Thus every commutator, hence every element of `[C, C]`, is fixed by `s∘∂`. If `x ∈ ker ∂ ∩ [C,C]` then `x = s(∂x) = s(1) = 1`.
(b) If `∂c = ∂c'` and `[c] = [c']` then `c'⁻¹c ∈ ker ∂ ∩ [C,C] = 1`.
(c) Given `(n, a)` in the fibre product, pick `c₀` with `∂c₀ = n`. Then `a [c₀]⁻¹ ∈ ker(C^ab → N^ab)`, which is the image of `∂⁻¹[N,N] = [C,C]·ker ∂` (because `∂` maps `[C,C]` onto `[N,N]`); write `a [c₀]⁻¹ = [k]` with `k ∈ ker ∂`; then `c = k c₀` has `Λ(c) = (n, a)`.
(d) `Λ` is a homomorphism, bijective by (b), (c); equivariance: `∂(f·c) = f ∂(c) f⁻¹`, `[f·c] = f̄ [c]`. ∎

*What is classical.* (a) is equivalent to the classical injectivity `π₂ ↪ C^ab = C₂(K̃)` (`π₂ = H₂(K̃)`, Brown–Huebschmann's exact sequence `0 → π₂ → ZG^m → N^ab → 0`). The fibre-product description (d) is an elementary consequence that we did not find stated in this form (it is plausibly folklore); its point here is the corollaries.

**Lean** (`lean/ACResearch/Round25/CrossedFibre.lean`, namespace `ACResearch.Round25.Crossed`):
`ker_inf_commutator_eq_bot_of_section` (split central extensions), `exists_section_of_surjective` (free targets), `ker_inf_commutator_eq_bot` (a), `fibre_injective` (b), `fibre_surjective` (c), `IsCrossedModule.ker_le_center` (Peiffer ⇒ central kernel), `IsCrossedModule.fibre_injective` ((a)+(b) from the crossed-module axioms), `family_ext` (A1), `hom_ext_of_abelianization` (A2, injectivity part). Uses Mathlib's Nielsen–Schreier instance `Subgroup.isFreeGroupOfIsFreeGroup`.

**Corollary A1 (bases; proved, Lean `family_ext`).** A family `β = (β_1,…,β_m)` in `C` is determined by `(∂β_i)_i ∈ N^m` and `([β_i])_i ∈ (C^ab)^m`. For the canonical basis of `C(R)` this is `(R, I_m)`.

**Corollary A2 (automorphisms are linear; proved, Lean for injectivity).** Let `Aut_F(C)` be the crossed-module automorphisms over `id_F`. Then `α ↦ α^ab` is an injective homomorphism `Aut_F(C(R)) → GL_m(ZG)` with image `{M ∈ GL_m(ZG) : ε M = ε} = {1 + δ invertible : δ ∈ Hom_ZG(ZG^m, π₂)}`.
*Proof.* Injectivity: `hom_ext_of_abelianization`. Image: `ε α^ab = ε` since `∂α = ∂`. Conversely for such `M`, `(n, a) ↦ (n, M a)` preserves the fibre product (`ε M a = ε a`), is an equivariant homomorphism, and has inverse `(n, a) ↦ (n, M⁻¹ a)` (`ε M⁻¹ = ε`). `M - 1` maps into `ker ε = π₂`. ∎

**Corollary A3 (trivial group; proved).** If `⟨X | R⟩` is a balanced presentation of the trivial group then `π₂ = 0` (the standard complex is contractible), so `∂ : C(R) → F` is an isomorphism: the free crossed module is the identity crossed module `(F, id)`. Bases of `(F, id)` are the tuples `R` with `⟨⟨R⟩⟩ = F` of length `|X|`; elementary moves are Q-moves; adding `(F(X), id) ↪ (F(X ⊔ z), id)` with the new basis element `z` is stabilization; automorphisms of `(F, id)` are `Aut(F)`. Therefore *bases of free crossed modules modulo elementary moves, automorphisms and stabilization are exactly Q\*\*-classes of balanced trivial-group presentations*: the crossed-module formulation of (stable) AC is a tautology, not a reduction. Moreover a crossed-module morphism `(F, id) → (D → H)` is the same as a group homomorphism `φ : F → D` (its `F`-component is forced to be `∂_D φ`, and equivariance follows from the Peiffer identity in `D`), so crossed-module-valued invariants of such presentations are quotient (homomorphism) invariants in the sense of Round 24.

**Corollary A5 (precise account of "bases modulo elementary and stabilization moves"; proved).** For general `G`: by A1 the elementary orbit of a basis is the orbit of the pair (boundary tuple, abelianization matrix) under the *coupled* action (Q-move on the tuple, the corresponding elementary matrix on the matrix). Projection to the first coordinate gives Q-classes; the fibre over a Q-class is a torsor-like set for the linear group `Aut_F(C)` of A2 modulo its subgroup realized by Q-loops (this subgroup is the Kühn–Metzler "Q-stabilizer"; Metzler, Contemp. Math. 44 (1985) 35–50, external). Stabilization is free product with the free crossed module `(F(z), id)` on `z`, and Theorem A applies at every stage. Precisely: two bases with the same boundary tuple differ by a unique `α ∈ Aut_F(C)` (extend `β_i ↦ β'_i`), so an elementary orbit of bases is the same as a pair (Q-class of the relator tuple `r`, coset of the *linear* group `Aut_F(C) ≤ GL_m(ZG)` modulo the Q-stabilizer of `r`). Stabilization only enlarges `m`. So every invariant of bases up to elementary/stabilization moves is a function of the Q\*\*-class of the relator tuple together with matrix data in a linear group. There is no further "non-abelian torsion".

---

## 3. Substitution pairs (mandate (1), second half)

Round 24 (`research/round-24-deformation.md`): `P = ⟨Y | R⟩` balanced trivial group, `Q = ⟨X | S⟩`, `ψ : F(Y) → F(X)`, `ω_i = ψ(y_i)`; `K_ψ(P) = ⟨X | S, ψ(R)⟩`, `K_ψ(std) = ⟨X | S, ω⟩`.

**Lemma A4.0 (proved).** Both have the same relator subgroup `M = ⟨⟨S, ω⟩⟩` (`y_i ∈ ⟨⟨R⟩⟩` gives `ω_i ∈ ⟨⟨ψ R⟩⟩`; `ψ R ⊂ ψ F(Y) ⊂ ⟨⟨ω⟩⟩`). Let `C₂ = C(S ∪ ω)`, basis `(ρ_S, ρ_ω)`, and `θ : F(Y) → C₂` the group homomorphism `y_i ↦ ρ_{ω_i}` (so `∂θ = ψ`). Then `C(S ∪ ψR) ≅ C₂` over `F(X)` by an isomorphism sending the canonical basis to `β_P := (ρ_S, θ(R))`; the canonical basis of `C₂` is `β_std = (ρ_S, θ(Y))`.

*Proof.* `[θ(r_i)] ∈ C₂^ab` is the image of `r_i` under the abelian homomorphism `F(Y) → C₂^ab`, i.e. `Σ_j E_ij e_{|S|+j}` with `E = (exponent sum of y_j in r_i)`, `det E = ±1` because `P` presents the trivial group. Hence `ε_{S∪ψR} = ε_{S∪ω} ∘ diag(I, E)`, and `(m, a) ↦ (m, diag(I,E) a)` is an isomorphism of the fibre products (Theorem A(d) for both). It sends `(ψ r_i, e_{|S|+i})` to the unique element with boundary `ψ r_i` and abelianization `Σ_j E_ij e_{|S|+j}`, which is `θ(r_i)` by A1. ∎

**Proposition A4 (proved).** Let `Φ : C₂ → D` be any morphism of crossed modules (over some `φ : F(X) → H`).
(i) If `Φ(β_P)` and `Φ(β_std)` are not related by elementary moves in `D`, then `θ_Φ := Φ∘θ : F(Y) → D` obstructs `P` in the sense of Round 24 (`LeanMoves.lean`, `ObstructsTriviality`): `θ_Φ(R) ≁_AC θ_Φ(Y)` in the group `θ_Φ(F(Y))`.
(ii) (Lift-independent form.) For a relator tuple `T` with `⟨⟨T⟩⟩ = M` let `S_Φ(T)` be the set of elementary classes of `Φ(β)` over all bases `β` of `C₂` with `∂β = T`; `S_Φ` is a Q-invariant of presentations. If `S_Φ(S, ψR) ≠ S_Φ(S, ω)`, then for some `α ∈ Aut_F(C₂)` the homomorphism `Φ∘α∘θ : F(Y) → D` obstructs `P`.
*Proof.* (i) Contrapositive. An AC move in the subgroup `Q_Φ = θ_Φ(F(Y)) ≤ D` applied to the last `n` entries is an elementary move in `D`: conjugation by `g ∈ Q_Φ` is the action of `∂g ∈ H` (Peiffer), products with other entries are elementary; the `S`-entries are untouched. (ii) Q-moves lift to elementary moves of bases, so `S_Φ` is a Q-invariant. Bases with boundary `T` are exactly `α(β_T)`, `α ∈ Aut_F(C₂)` (A5), and automorphisms over `id_F` preserve elementary equivalence. If `Φ(αβ_P) ~ Φ(αβ_std)` for every `α`, the two sets coincide. So some `α` has `Φ(αβ_P) ≁ Φ(αβ_std)`; now `αβ_P = (αρ_S, (αθ)(R))`, `αβ_std = (αρ_S, (αθ)(Y))` with `αθ` again a homomorphism lifting `ψ`, and (i) applies to `αθ`. ∎

**Corollary A4' (proved, using the Round 24 Lean theorem `not_obstructs_of_abelian_normal`).** For `Φ = id` (and any twist `α`), `Q = αθ(F(Y))` is a central extension `A → Q → ψ(F(Y))` with `A = Q ∩ π₂` central and `A ∩ [Q, Q] = 1` (Theorem A(a)); since `ψ(F(Y))` is free the extension splits: `Q ≅ ψ(F(Y)) × A`. If `|Y| = 2`: non-obstruction lifts through the abelian normal subgroup `A` (`P` is unimodular), so `αθ` obstructs `P` iff `F(Y) → ψ(F(Y))` does. `ψ(F(Y))` is free of rank ≤ 2. Rank 2: `F(Y) → ψ(F(Y))` is an isomorphism (Hopfian), so the obstruction is "`P` is not AC-trivial in `F(Y)`" — tautological. Rank ≤ 1: abelian target, unimodular tuples are AC-trivial there (Euclid), no obstruction. ∎

**Answer to the mandate question.** For `P = AK(3)` and any `Q` (presentations of `Z²`, `Z/n × Z/n`, surface groups, Baumslag–Solitar groups): the crossed-module invariant is computable — the two bases have identical linear parts after the `GL₂(Z)` normalization `E`, and differ exactly by `θ(R)` vs `θ(Y)` in `ψ(F(Y)) × A` — and it provably does not separate `K_ψ(AK(3))` from `K_ψ(std)` except through ordinary AC-triviality of `AK(3)` in `F(a,b)`, which is the open problem itself. No computation can do better within this class.

---

## 4. Literature: what Hog-Angeloni–Metzler prove (external)

- **HAM 1991** (C. Hog-Angeloni, W. Metzler, *Andrews–Curtis operations and higher commutators of the relator group*, JPAA 75 (1991) 37–45; zbMATH 0742.57002, review read via `api.zbmath.org`): simple-homotopy-equivalent 2-complexes 3-deform to standard complexes of presentations `⟨X | R⟩`, `⟨X | S⟩` with the **same relator subgroup `N`** and `R_i S_i⁻¹ ∈ N^(1) = [N,N]`; further AC operations achieve `R_i S_i⁻¹ ∈ N^(n)` for **every** `n` (extending Browning's method for perfect groups). The eventual vanishing of the difference terms is stated as the long-term goal; it is open (= generalized AC).
  *Interpretation via Theorem A (proved):* `R_i ≡ S_i mod [N,N]` means the two bases `(R, I)` and `(S, I)` of the *same* fibre product `N ×_{N^ab} ZG^m` have identical linear data. So the step `N^(1)` is exactly the end of linear algebra/torsion; the steps `N^(n)`, `n ≥ 2`, are purely non-abelian and have no crossed-module interpretation beyond the relator tuples.
- **Corollary C1 (proved from HAM 1991).** Let `I` be a Q\*\*-invariant of presentations which depends only on `X` and the images of the relators in `F/N^(n)` for some fixed `n`. Then `I` is a simple-homotopy invariant (for s.h.e. `K, L` choose the HAM presentations with `R_i S_i⁻¹ ∈ N^(n)`). In particular all invariants computed in quotients `F → F/N^(n)` (Fox/Alexander/metabelian-type data, solvable test quotients) are blind for stable AC.
- **HAM 1990** (*Stabilization by free products giving rise to Andrews–Curtis equivalences*, Note Mat. 10 suppl. 2 (1990) 305–314; zbMATH 0781.57001): if `K₀, L₀` are simple-homotopy equivalent compact connected 2-complexes then for large `r`, `K₀ ∨ K₁ ∨ … ∨ K_r ~3 L₀ ∨ K₁ ∨ … ∨ K_r` where the `K_i` are standard complexes of `⟨x,y | x², [x,y], y⁴⟩` (`Z/2 × Z/4`).
- **Corollary C2 (proved from HAM 1990).** If `I` is a Q\*\*-invariant with values in a monoid, multiplicative under one-point union, and `I(K_{Z/2×Z/4})` is cancellable, then `I` is a simple-homotopy invariant. For a balanced trivial-group `P`: `K(P) ∨ K_{Z/2×Z/4}^{∨r} ~3 K_{Z/2×Z/4}^{∨r}`. So e.g. any state-sum invariant that is multiplicative under `∨` and nonzero on that complex cannot detect a stable AC counterexample.
- **HAM 2006** (*Strategies towards a disproof of the general Andrews–Curtis conjecture*, Sib. Èlektron. Mat. Izv. 3 (2006) 335–337, mathnet `semr208`): relative candidates `⟨a,t | a = [t(a), a^m], T⟩` vs `⟨a,t | a, T⟩` with `T = [t(a), a^m]^m`; Q-equivalent if `T` may change; non-equivalence rel `T` reduces to `a ≠ 1` in certain groups; solvable test quotients are useless.
- **Barmak** (*An exotic presentation of Z × Z and the Andrews–Curtis conjecture*, AGT 25 (2025) 345–355): `B₁ = ⟨x,y | [x,y], 1⟩` and `B₂ = ⟨x,y | r₁, r₂⟩` are not Q\*-equivalent (Evans matrix ∉ `GE₂(Z[X^±,Y^±])`); `B₂` with one extra *trivial relator* is Q-equivalent to `B₁` with one; he records that **Fernández proved them Q\*\*-equivalent**.
- **Fernández** (*Morse theory for group presentations*, TAMS 377 (2024) 2495–2523, arXiv:1912.00115, Ex. 3.4): an acyclic matching on the barycentric subdivision reduces `B₂` to `B₁`; existence of a Q\*\*-sequence, number of stabilizations not controlled; no explicit certificate in AC format.
- **Quinn** (*Handlebodies and 2-complexes*, LNM 1167 (1985) 245–259, Def. 2.1, 2.4) and **Khovanov–Krushkal–Nicholson** (*On the universal pairing for 2-complexes*, arXiv:2312.07429, Def. 5.2, Thm 5.1, Lemma 5.3, Rem. 5.4): see §5.

---

## 5. Quinn's s-moves (mandate (3))

**Definition (external; Quinn [Q1, 2.1] as stated in KKN Def. 5.2).** Data: compact connected orientable surfaces `Σ_i` (`1 ≤ i ≤ m`) with two boundary circles `R_i, S_i`; symplectic bases `{a_ij, b_ij}`; annuli `A_ij` with `∂A_ij = a_ij ⊔ R_k`, `B_ij` with `∂B_ij = b_ij ⊔ S_l` (`k, l` depending on `i, j`); a 2-complex `K` and a map `f : Σ ∪ A ∪ B → K`. Then `L₁ = K ∪_{f(R)} mD²` and `L₂ = K ∪_{f(S)} mD²` are related by an s-move.

**Theorem (external).** (i) Two finite 2-complexes are simple-homotopy equivalent iff they are related by a 3-deformation, s-moves, and a 3-deformation (Quinn [Q1]; KKN Remark 2.1(iv)). (ii) s-moves are 4-deformations ([Q1, 2.4]). (iii) The universal pairing cannot detect s-moves: `x = L₁ − L₂` satisfies `x·x = 0` (KKN Thm 5.1, via Lemma 5.3 `L₁·L₁ = L₁·L₂ = L₂·L₂`). (iv) HAM extended the s-move algebraically to derived series (KKN Rem. 5.4).

**Algebraic form (from the definition).** With `K = K(X | T)`, after a 3-deformation `R_i, S_i ∈ F` and in `F`
`S_i = u_i ( R_i^{±} Π_j [g_ij R_k^{±} g_ij⁻¹, h_ij S_l^{±} h_ij⁻¹] ) u_i⁻¹ · t_i`,  `t_i ∈ ⟨⟨T⟩⟩`
(orientation signs and basepoint conjugations as dictated by `f`). The definition is circular in the `S`'s, which is what makes it non-elementary.

**Proposition B (proved).** In the free crossed module `C = C(T ∪ R)` put (signs suppressed)
`σ_i := u_i·( ρ_i Π_j (g_ij·ρ_k) ((h_ij S_l h_ij⁻¹ g_ij)·ρ_k)⁻¹ ) · τ_i`, with `τ_i ∈ C(T)`, `∂τ_i = t_i`,
which uses only the *words* `S_l ∈ F`, not the unknown basis elements. Then `∂σ_i = S_i`, and `(ρ_T, σ)` is a basis of `C(T ∪ R)`; the induced crossed-module isomorphism `C(T ∪ S) ≅ C(T ∪ R)` over `id_F` has block-triangular abelianization with trivial units on the diagonal: `[σ_i] = ±ū_i[ρ_i] + (T-terms)`.
*Proof.* Peiffer: `[g·ρ_k, h·σ_l] = (g·ρ_k)·(∂(h·σ_l)·(g·ρ_k)⁻¹) = (g·ρ_k)((h S_l h⁻¹ g)·ρ_k)⁻¹`, so `σ_i` is the crossed-module lift of the defining formula, and `∂σ_i = S_i`. Abelianizing, `ḡ − \overline{h S_l h⁻¹ g} = ḡ − ḡ = 0` in `ZG` because `S_l ∈ N`. The relator subgroups coincide (each commutator lies in both `⟨⟨R⟩⟩` and `⟨⟨S⟩⟩`). The morphism `C(T ∪ S) → C(T ∪ R)` defined on the basis by `ρ'_T ↦ ρ_T`, `ρ'_{S_i} ↦ σ_i` is, in fibre-product coordinates (Theorem A for both sides), `(n, a) ↦ (n, U a)` with `U` unitriangular up to units, hence bijective. ∎

So an s-move is a basis change of the same free crossed module with elementary linear part — exactly like a Q-move. **Consequence:** all crossed-module data, Whitehead torsion, relation-module data, and (by the quotient principle) quotient obstructions are s-move invariant; none of them can separate 3-deformation from simple homotopy equivalence.

**Proposition B2 (proved; inputs external).** Let `m = 1` and `Γ = π₁(K) = F/⟨⟨T⟩⟩`. `⟨⟨R⟩⟩_Γ = ⟨⟨S⟩⟩_Γ`. If `Γ` has the *Magnus property* (equal normal closures imply conjugate up to inversion) then `L₁ ~Q L₂` relative to `K` (only the last relator moves): `S = w R^{±1} w⁻¹ t'` in `F` with `t' ∈ ⟨⟨T⟩⟩`, which is conjugation, inversion and multiplication by conjugates of `T`-relators. Magnus property holds for free groups (Magnus 1930) and closed orientable surface groups (O. Bogopolski, *A surface groups analogue of a theorem of Magnus*, Contemp. Math. 372 (2005) 59–69; extended to some one-relator groups by Bogopolski–Sviridov, Geom. Topol. Monogr. 14 (2008)). ∎

**Mandate (3) conclusion.** The simplest s-moves (one disc, `π₁(K)` free or a surface group) are already 3-deformations. A Q\*\*-invariant finer than simple homotopy type would have to change under an s-move with `m ≥ 2` or over a non-Magnus `π₁(K)`, be invisible to all linear/crossed-module/quotient data (Prop. B), to fixed-depth derived quotients (Cor. C1), to the universal pairing (KKN Thm 5.1), and not be wedge-multiplicative with cancellable value on `K_{Z/2×Z/4}` (Cor. C2). We found no computable candidate. A natural "non-Magnus" test bed appeared in §6.4: the relative Barmak pair.

---

## 6. Barmak's pair at the Q\*\* level (mandate (2))

Notation (all words freely reduced; capitals are inverses):
`c = [x,y] = xyXY`, `q = y⁻¹cy = YxyX`, `p = (xy⁻¹)c⁻¹(xy⁻¹)⁻¹ = xxYXyX`, `a = pq`, `e = qp = YxyxYXyX`,
`r₁ = a²c = xxYXyXYxyxYXyXYxyyXY`, `r₂ = [x, e] = xYxyxYXyXYxyXYXy` (Barmak's relators; checked equal to the strings in the certificate),
winding polynomials `P_{r₁} = 1 − 2(X−1)Y⁻¹`, `P_{r₂} = −(X−1)²Y⁻¹` (computed two ways: Fox calculus and an independent winding-number count).

### 6.1 Explicit Suslin/Cohn E₃ step (computed)

Over `Λ = Z[X^±, Y^±]`, `Evans⁻¹ ⊕ 1 = I + v uᵀ = [A, B]`, `A = I + v e₃ᵀ`, `B = I + e₃ uᵀ`, `v = (2, X−1, 0)`, `u = ((X−1)Y⁻¹, −2Y⁻¹, 0)` (general identity: `I + v uᵀ = [I + v e₃ᵀ, I + e₃ uᵀ]` whenever `e₃ᵀv = uᵀe₃ = uᵀv = 0`; proved by expansion). Realized on `B₂ ∨ z = (r₁, r₂, z)` by 37 Q-moves (blocks `B(−1), A(−1), B(+1), A(+1)`), with relation-module coordinates `(∂_y w/(X−1), ∂_z w)` of the three relators:

| stage | row 1 | row 2 | row 3 |
|---|---|---|---|
| start (`B₂ ∨ z`) | `(1−2tY⁻¹, 0)` | `(−t²Y⁻¹, 0)` | `(0, 1)` |
| after `B(−1)` | unchanged | unchanged | `(−tY⁻¹, 1)` |
| after `A(−1)` | `(1, −2)` | `(0, −t)` | `(−tY⁻¹, 1)` |
| after `B(+1)` | `(1, −2)` | `(0, −t)` | `(0, 1)` |
| after `A(+1)` | `(1, 0)` | `(0, 0)` | `(0, 1)` |

(`t = X − 1`.) The final tuple `(u₁,u₂,u₃)` (lengths 1532, 1680, 755) has exactly the linear data of `B₁ ∨ z = (c, 1, z)`. Certificate `results/round25_crossed_barmak_e3_cert.json`; coordinator checker: `ok: true, moves 37, peak_total_length 3969`.

### 6.2 Obstruction to the naive clean-up (computed; structural description proved by hand)

The natural clean-up ("kill `u₂` using `u₁, u₃`, then reload") needs `u₂ ∈ ⟨⟨u₁, u₃⟩⟩`. **This fails:** the homomorphism `F(x,y,z) → S₅`, `x ↦ [2,5,1,3,4]`, `y ↦ [2,1,4,5,3]`, `z ↦ [4,3,1,5,2]` (images of `1..5`) sends `u₁, u₃ ↦ ()` and `u₂ ↦ (1,2,4)`. Two implementations agree (Python in `round25_crossed_barmak.py`; GAP in `round25_crossed_gapcheck.py`). Structural reason (proved by hand, not machine-checked): `F(x,y,z)/⟨⟨u₁,u₃⟩⟩ ≅ G_w = ⟨x,y,w | r₁ = y⁻¹w⁴y, w = r₂·[y⁻¹w²y, x]⟩`, where `⟨⟨w⟩⟩` is perfect (its Alexander matrix over `Λ` has determinant `−1`) but `w ≠ 1` (finite quotient `S₅`; GAP: 11 of 55 subgroups of index ≤ 7 miss `w`). This is the same phenomenon as in HAM's relative examples: a perfect normal subgroup that solvable invariants cannot see.

### 6.3 Reduction to a short relative pair (computed + proved)

Put `s₁ = z⁻² · q c q⁻¹` (length 12), `s₂ = [x, z⁻¹] = xZXz`, `w = z e` (length 9).
- **Certificate A** (8 moves = stabilization of `B₁` + 7 Q-moves, checker `ok`): `B₁ ∨ z = (c, 1, z) ~Q (s₁, s₂, z)`.
- **Certificate B** (13 Q-moves, checker `ok`): `(r₁, r₂, z e) ~Q (s₁, s₂, z e)`, using `s₁ = (ᵉw⁻¹)(^{e²}w⁻¹)(^q r₁)` and `s₂ = (^{xe}w⁻¹)(^{xex⁻¹}w) r₂`.
- `(r₁, r₂, z e)` is the image of `B₂ ∨ z` under the Nielsen automorphism `z ↦ z e` (`r₁, r₂` do not involve `z`).

**Proposition D (proved from the certificates).** `B₂ ∨ z ~Q* (s₁, s₂, z e)` and `B₁ ∨ z ~Q (s₁, s₂, z)`; hence `B₁ ∨ z ~Q* B₂ ∨ z ⟺ (s₁, s₂, z) ~Q* (s₁, s₂, z e)`. (Remark: since `e ∈ [F₂,F₂] = ⟨⟨r₁, r₂⟩⟩`, the automorphism step can be replaced by Q-moves once an explicit expression of `e` as a product of conjugates of `r₁^{±1}, r₂^{±1}` is written down, e.g. from Barmak's Lemma 6; we did not do this.)

### 6.4 Relative obstruction (computed)

`H = F(x,y,z)/⟨⟨s₁, s₂⟩⟩ = ⟨x,y,z | z² = q c q⁻¹, [x, z] = 1⟩`. `H/⟨⟨z⟩⟩ ≅ Z² ≅ H/⟨⟨ze⟩⟩` via the same map, so `z` and `ze` have the same normal closure in `H`. But **`ze` is not conjugate to `z^{±1}` in `H`**: explicit homomorphisms `H → S₅` with `s₁, s₂ ↦ ()`:
- `x ↦ [2,5,1,3,4]`, `y ↦ [1,3,4,2,5]`, `z ↦ [4,3,5,2,1]` (image `A₅`): `z ↦` 5-cycle, `ze ↦` type `2²1`;
- `x ↦ [1,2,5,3,4]`, `y ↦ [1,3,5,2,4]`, `z ↦ [2,1,5,3,4]` (image `S₅`): types `3·2` vs `4·1`.
Conjugacy classes in `S₅` are cycle types and `z, z⁻¹` have the same type, so these are complete witnesses (checked in Python, found and cross-checked in GAP: of 221 subgroups of index ≤ 6 of `H`, `e` is nontrivial in 27 coset actions and `ze ≁ z^{±1}` in 14 of them).

**Consequence (proved).** No sequence of moves that only changes the third relator (conjugation, inversion, multiplication by consequences of `s₁, s₂`) connects `(s₁,s₂,z)` to `(s₁,s₂,ze)`: the third relator always stays in `{g z^{±1} g⁻¹} · ⟨⟨s₁,s₂⟩⟩`. This is a relative pair of exactly the HAM 2006 type (same normal closure in `π₁` of the fixed part, Magnus property fails, cf. Prop. B2), now with very short words. Any Q\*\*-path must temporarily change `s₁` or `s₂` (or use more stabilizations). By Fernández (external) a Q\*\*-path exists; an explicit one remains open.

---

## 7. Computations (all from the repository root `/home/user/ac-conjecture-proof`)

| what | command | result |
|---|---|---|
| E₃ realization, winding polys, `S₅` check | `nice -n 10 python3 -B experiments/round25_crossed_barmak.py results/round25_crossed_barmak` | `all_ok: true` (exit 0); writes `results/round25_crossed_barmak_{e3_cert,summary}.json` |
| checker on E₃ certificate | `python3 experiments/round24_coordinator_acverify.py results/round25_crossed_barmak_e3_cert.json` | `ok: true`, 37 moves, peak 3969 |
| GAP second check of `u₂ ∉ ⟨⟨u₁,u₃⟩⟩` | `python3 experiments/round25_crossed_gapcheck.py results/round25_crossed_barmak_e3_cert.json` | `u1 -> (), u2 -> (1,2,4), u3 -> ()`, exit 0 |
| relative reduction + witnesses | `nice -n 10 python3 -B experiments/round25_crossed_relative.py results/round25_crossed_relative` | certificates A (8 moves) and B (13 moves) `ok: true`; `S₅` witnesses; `all_ok: true` |
| low-index searches (GAP) | `nice -n 10 gap -q -b experiments/round25_crossed_lowindex.g` | §6.2: `G_w` has abelian invariants `[0,0]`, 55 subgroups of index ≤ 7, 11 miss `w`; §6.4: 221 subgroups of index ≤ 6 of `H`, `e ≠ 1` in 27 coset actions, `ze ≁ z^{±1}` in 14. These numbers come from in-session runs of the two parts separately (same code, scratch copies); the consolidated script was started but stopped unfinished because the shared machine was saturated (several CPU-minutes per part on an idle core). The decisive witnesses are re-checked independently in Python (rows above). |
| Lean | `export PATH=$HOME/.elan/bin:$PATH; cd lean; lake env lean ACResearch/Round25/CrossedFibre.lean` | compiles; `#print axioms`: `propext, Classical.choice, Quot.sound` |

---

## 8. What remains open

1. An explicit Q\*\*-certificate `B₂ → B₁` (Fernández's theorem is existential). By §6.3 it suffices to connect `(s₁, s₂, z)` and `(s₁, s₂, ze)` (total lengths 17 and 25) by Q-moves, possibly with further stabilizations; §6.4 shows the third-relator-only route is impossible.
2. Whether Q\*\* is strictly finer than simple homotopy type for *any* group (generalized AC conjecture): unchanged. Our results eliminate crossed-module/torsion-type invariants (Theorem A, Prop. B) and fixed-depth derived invariants (Cor. C1); they do not eliminate genuinely non-linear invariants of relator tuples.
3. Whether some s-move with `m ≥ 2`, or over a non-Magnus `π₁(K)`, is not a 3-deformation.
4. The Q-stabilizer subgroup (Cor. A5) for non-trivial `G` — the only place where a non-linear "basis" invariant could hide; for the trivial group it is vacuous.

## 9. Leads for Round 26

1. **Explicit Barmak certificate via the relative pair.** Run a bidirectional AC search (cyclic-word canonicalization, length bound ~30) between `(s₁, s₂, z)` and `(s₁, s₂, ze)` in `F(x,y,z)`, allowing a second stabilization. A hit plus certificates A/B (and an explicit `e ∈ ⟨⟨r₁,r₂⟩⟩` witness to replace the automorphism) gives a fully checker-verified Q\*\*-path for Barmak's pair, closing the Round 24/25 Barmak lead.
2. **Relative AC pairs with failing Magnus property as a test bed.** The pair `(z, ze)` over `H = ⟨x,y,z | z² = qcq⁻¹, [x,z]⟩` and HAM 2006's `⟨a,t | a = [t(a), a^m], T⟩`: test the strongest available non-quotient invariants (Turaev–Viro / Quinn-type state sums *rel* the fixed subcomplex) on these, remembering Cor. C2 (wedge-multiplicative invariants with cancellable `Z/2×Z/4` value are useless) and Prop. B (all linear/crossed-module data are useless).
3. **s-moves with `m ≥ 2` / non-Magnus `π₁(K)`.** Find the smallest s-move not covered by Prop. B2 (e.g. `K` with `π₁(K)` a non-Magnus one-relator group) and attempt to express it as a 3-deformation by search; a robust failure would at least locate where a Q\*\*-invariant would have to live.
4. (Theory) Combine Theorem A with Round 24's open rank-3 obstruction case: central extensions `A → Q → Q/A` with `A ∩ [Q,Q] = 1` over infinite `Q/A` are exactly the shape `θ(F(Y)) ≅ ψ(F(Y)) × A` of Cor. A4'; for `|Y| = 3` the reduction to `ψ(F(Y))` is not available, so decide whether abelian-kernel insensitivity holds for rank 3.

## 10. Files created

- `research/round-25-crossed.md` (this report)
- `lean/ACResearch/Round25/CrossedFibre.lean` (Theorem A core, A1, A2-injectivity, fibre surjectivity, crossed-module version)
- `experiments/round25_crossed_barmak.py`, `experiments/round25_crossed_gapcheck.py`, `experiments/round25_crossed_relative.py`, `experiments/round25_crossed_lowindex.g`
- `results/round25_crossed_barmak_e3_cert.json`, `results/round25_crossed_barmak_summary.json`, `results/round25_crossed_relative_certA.json`, `results/round25_crossed_relative_certB.json`, `results/round25_crossed_relative_summary.json`

## 11. References

- J. A. Barmak, An exotic presentation of Z × Z and the Andrews–Curtis conjecture, Algebr. Geom. Topol. 25 (2025) 345–355. https://msp.org/agt/2025/25-1/agt-v25-n1-p13-p.pdf (also arXiv:1806.11493).
- X. Fernández, Morse theory for group presentations, Trans. AMS 377 (2024) 2495–2523. https://arxiv.org/abs/1912.00115
- C. Hog-Angeloni, W. Metzler, Andrews–Curtis operations and higher commutators of the relator group, J. Pure Appl. Algebra 75 (1991) 37–45, doi:10.1016/0022-4049(91)90086-H; zbMATH 0742.57002 (via https://api.zbmath.org).
- C. Hog-Angeloni, W. Metzler, Stabilization by free products giving rise to Andrews–Curtis equivalences, Note Mat. 10 suppl. 2 (1990) 305–314; zbMATH 0781.57001.
- C. Hog-Angeloni, W. Metzler, Strategies towards a disproof of the general Andrews–Curtis conjecture, Sib. Èlektron. Mat. Izv. 3 (2006) 335–337. https://www.mathnet.ru/eng/semr208 ; zbMATH 1116.57004.
- C. Hog-Angeloni, W. Metzler, A. Sieradski (eds.), Two-dimensional homotopy and combinatorial group theory, LMS Lecture Note Ser. 197 (1993), Ch. I and XII.
- M. Khovanov, V. Krushkal, J. Nicholson, On the universal pairing for 2-complexes, arXiv:2312.07429 (Bull. LMS 2025).
- F. Quinn, Handlebodies and 2-complexes, Lecture Notes in Math. 1167 (1985) 245–259.
- W. Metzler, On the Andrews–Curtis conjecture and related problems, Contemp. Math. 44 (1985) 35–50 (Q-stabilizer groups; cited via HAM 2006).
- R. Brown, J. Huebschmann, Identities among relations, LMS Lecture Note Ser. 48 (1982) 153–202.
- O. Bogopolski, A surface groups analogue of a theorem of Magnus, Contemp. Math. 372 (2005) 59–69; O. Bogopolski, K. Sviridov, A Magnus theorem for some one-relator groups, Geom. Topol. Monogr. 14 (2008), https://msp.org/gtm/2008/14/b004.xhtml
- W. Magnus, Über diskontinuierliche Gruppen mit einer definierenden Relation (Der Freiheitssatz), J. reine angew. Math. 163 (1930) 141–165.
- Round 24 project files: `research/round-24-deformation.md`, `research/round-24-lean.md`, `lean/ACResearch/Round24/LeanMoves.lean`, `experiments/round24_coordinator_acverify.py`.
