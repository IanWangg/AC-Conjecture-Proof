# Round 29 — track `dimzero`: Hopf algebras with dim H = 0 = λ(1). No disproof

**No disproof is claimed.** Every result below points towards blindness. Z_H(P) = λ^{⊗n}∘W_P∘Λ^{⊗n} is the invariant of Rounds 27–28. H is a unimodular cocommutative Hopf algebra, and λ, Λ are two-sided integrals with λΛ = 1. "Blind" means Z_H(P) = 1 for every balanced presentation P of the trivial group. O = H^∨ is the commutative dual, I = ker ε_O, and δ = λ^∨ is the integral of O, so λ(1) = ε(δ).

Labels: **proved**, **computed** (with a reproduction command and a second check), **external** (with citation), **conjectured**, **heuristic**, **open**. No Lean file was produced this round.

## 0. Summary

| # | Statement | Label |
|---|---|---|
| R | **Reduction theorem.** Let C be pre-Tannakian and J = I^∞ the stable power of the augmentation ideal of O. If δ ∉ J (equivalently, λ does not vanish on the infinitesimal Hopf subalgebra H° = (O/J)^∨, or Ann_O(J) ⊄ I), then H is blind. So a non-blind H needs δ ∈ I^∞, and then Ann_O(I^∞) is a **nilpotent** ideal containing δ. The core case is I = I² with ε(δ) = 0. | proved (§1), relying on Round 27 Steps 4–6 |
| C | **Delannoy constraints.** If H ≠ 1 and dim H = 0, then dim Hom(1,H) ≥ 2, H ≅ H^∨, and the length of H is ≡ 0 (mod 4). The objects of minimal length 4 are exactly **1⊕1⊕L_λ⊕L_{λ^∨}** with ℓ(λ) odd. The smallest is 1⊕C(ℝ) = 1⊕1⊕L_•⊕L_∘. | proved (§2.1), using HSS |
| D | **1⊕C(ℝ) carries no unimodular cocommutative Hopf structure with λ(1) = 0, over any field.** All 222 axiom equations in 33 gauge-fixed unknowns, together with λ(1) = 0, have Gröbner basis {1} over ℚ, F₂, F₃, F₅ and F₇, **and over ℤ**. With Theorem G (λ(1) ≠ 0 ⇒ blind), **every** such Hopf algebra on the minimal candidate object is blind. | computed (§2.3); engine checked by an independent second implementation (0 mismatches in 192,342 coefficients) |
| D′ | The contradiction needs the bialgebra axiom. It survives dropping, one at a time, associativity, coassociativity, cocommutativity, the antipode, or the Λ-integral axioms. Cocommutative coassociative reduced coproducts on C(ℝ) form 7 components, and associative products form 40. | computed (§2.4) |
| K | **Char-p Rep(S_t), t transcendental over F_p:** V and 1⊕V carry no unimodular cocommutative Hopf structure for p = 2, 3 (Gröbner basis {1} over F_p(t)). Both have nonzero dimension, so they were blind anyway by Theorem G. The dimension-0 objects (V⊕V and 1⊕1⊕X⊕X at p = 2, V^{⊕3} at p = 3) were not computed (≥ 90 unknowns). | computed (§3); open for dimension 0 |
| O | Other targets: sVec with sdim H = 0 is blind (Round 26 Thm 3.6(b)). Non-semisimple Deligne categories at special t are blind (Round 28 D1, D4). Karoubian categories with traces of nilpotents ≠ 0 are open when dim H = 0, because Theorem R needs an abelian category. | proved / external / open (§4) |

**Net effect on the remaining gap.** Before this round, the open configuration was "dim H = 0 = λ(1)". It is now narrower: δ ∈ I^∞ (Theorem R) in a non-MN category, with ≥ 2 trivial summands, self-dual, of length ≡ 0 (mod 4) in Delannoy. The minimal Delannoy object has been excluded (D).

---

## 1. The reduction theorem

**Setting.** C is pre-Tannakian over a field k: abelian, objects of finite length, rigid symmetric, End(1) = k. H ∈ C is a unimodular cocommutative Hopf algebra. O = H^∨ is commutative, ε = ε_O, I = ker ε, and δ: 1 → O is the integral (fδ = ε(f)δ), dual to λ. The cointegral ∫ = Λ^∨: O → 1 satisfies ∫δ = λΛ = 1.

**Facts used.**
1. **[external]** In a rigid abelian braided category, the object of integrals Int(A) = Ann_A(ker ε) of a finite Hopf algebra A is invertible. Sources: Takeuchi, J. Pure Appl. Algebra 138 (1999); Bespalov–Kerler–Lyubashenko–Turaev, J. Pure Appl. Algebra 148 (2000). Round 27 uses the same fact.
2. **[proved, Round 27 §2, Remark 2]** Steps 4–6 of Round 27's Theorem A hold in every pre-Tannakian category. Let Ō be a finite commutative Hopf algebra with nilpotent augmentation ideal and Int(Ō) ≅ 1. Then the word-map endomorphism ρ̄_P^* of Ō^{⊗n} acts on the socle Int(Ō)^{⊗n} by det(E_P)^{N₁}, with N₁ even.
3. **[proved, Round 28 Thm G]** For P presenting the trivial group, ρ_P^*(δ^{⊗n}) = Z_H(P)·δ^{⊗n}. This is the dual of λ^{⊗n}W_P = Zλ^{⊗n}, via Round 27 Lemma 1.4.

**Theorem R [proved].** Let J := I^M for M ≫ 0; this exists by finite length, and J² = J. If δ ∉ J, then Z_H(P) = 1 for every balanced presentation P of the trivial group.

*Proof.*
1. *J is a Hopf ideal.* Δ is multiplicative and Δ(I) ⊂ I⊗O + O⊗I. Hence Δ(I^{2M}) ⊂ Σ_{a+b=2M} I^a⊗I^b ⊂ I^M⊗O + O⊗I^M, and I^{2M} = I^M = J. Also ε(J) = 0 and S(J) = J. Here I^a⊗I^b denotes the image in O⊗O; ⊗ is exact. So Ō := O/J is a Hopf algebra with augmentation ideal Ī = I/J, and Ī^M = 0.
2. *The image δ̄ of δ in Ō spans Int(Ō).* δ̄·Ī = 0, so δ̄ factors through Int(Ō), which is invertible (Fact 1), hence simple. Since δ̄ ≠ 0, Int(Ō) = im δ̄ ≅ 1.
3. *Passing to Ō^{⊗n}.* Let I_n = ker ε^{⊗n} and J_n = Σ_i O^{⊗(i−1)}⊗J⊗O^{⊗(n−i)}. Then J_n ⊂ I_n^∞, and by pigeonhole I_n^{nM} ⊂ J_n, so I_n^∞ = J_n and O^{⊗n}/J_n = Ō^{⊗n}. Since ρ_P(e) = e, ρ_P^*(I_n) ⊂ I_n, so ρ_P^* preserves I_n^M = J_n. It therefore induces an endomorphism of Ō^{⊗n}. Because O → Ō is a Hopf map, this endomorphism is the word map ρ̄_P^* of Ō.
4. Reducing Fact 3 modulo J_n gives ρ̄_P^*(δ̄^{⊗n}) = Z·δ̄^{⊗n}, and δ̄^{⊗n} ≠ 0 because ⊗ is faithful on non-zero maps out of 1.
5. By Fact 2 applied to Ō (Int(Ō) ≅ 1 by step 2), Z = det(E_P)^{N₁} with N₁ even. Since det E_P = ±1, Z = 1. ∎

**Equivalent forms [proved].** Put ⟨f, g⟩ = ∫(fg). This pairing is non-degenerate (O is Frobenius), so J ↦ J^⊥ = Ann(J) is an inclusion-reversing involution on ideals.
- δ ∈ J ⟺ ⟨δ, Ann J⟩ = 0 ⟺ ε(Ann J)·∫δ = 0 ⟺ **Ann(J) ⊂ I**.
- On the H side, J^⊥ ⊂ H is the Hopf subalgebra H° = Ō^∨ (distributions at e), and δ ∈ J ⟺ **λ|_{H°} = 0**.
- Classically, H = H° ⋊ kπ₀ and λ|_{H°} ≠ 0, which is why finite group schemes never reach the bad case.

**Corollary R1 (shape of the bad case) [proved].** If δ ∈ J, then Ann(J) ⊂ I. Hence Ann(J)^M ⊂ I^M = J, and since Ann(J)·J = 0, **Ann(J)^{M+1} = 0**. So δ lies in the nilpotent ideal Ann(J), and Ann(J) ≅ (O/J)^∨ = H° as objects. In particular ε(δ) = 0, and dim H = 0 by G2.

**Corollary R2 (core case) [proved].** The smallest bad configuration has H° = 1, i.e. I = I², together with ε(δ) = 0. In an MN category it cannot occur: Round 27 Step 3 (which uses Coulembier's results) splits O = O_e × O′ with nilpotent augmentation ideal in O_e; if I = I², that ideal is 0, so O_e = k, δ ∈ O_e and ε(δ) ≠ 0. A non-blind H in a pre-Tannakian category therefore needs a commutative Frobenius Hopf algebra whose augmentation ideal satisfies J = J² without an idempotent generator, with δ ∈ J. *Heuristic:* through the coinvariants B = O^{co Ō} = "O(G/G°)", the general bad case should reduce to this core case for B, but the faithful flatness O ≅ B⊗Ō needed for that is not proved here (**open**).

---

## 2. The Delannoy category

Reference **[external]**: Harman–Snowden–Snyder, *The Delannoy category*, Duke Math. J. 173 (2024), arXiv:2211.15392 (HSS). G = Aut(ℝ,<). The principal measure is μ(I₁^{(n₁)}×⋯×I_r^{(n_r)}) = (−1)^{Σn_i} (§3.2). The category is semisimple in every characteristic. Its simples are L_λ for words λ in {•,∘}, with dim L_λ = (−1)^{ℓ(λ)} (Thm 4.3, Cor 5.7). Further facts used:
- C(ℝ) = 1⊕L_•⊕L_∘ (Ex. 4.8);
- L_λ^∨ = L_{λ^∨}, where ∨ swaps • and ∘ (Prop. 4.16);
- the tensor rule by ruffles (Thm 7.2), e.g. L_•⊗L_• = 2L_{••}⊕L_•;
- Rep_f(G) is the Karoubi envelope of the permutation category Perm(G), whose Hom spaces have the orbit basis (§1.1, Cor. 3.6).

### 2.1 Constraints on H

**Lemma C [proved].** Let H ≠ 1 be unimodular cocommutative in any k-linear symmetric category with End(1) = k.
- (a) Λ ∉ kη, so dim Hom(1, H) ≥ 2; dually, dim Hom(H, 1) ≥ 2. *Proof:* if Λ = cη, then for h ∈ ker ε, 0 = ε(h)Λ = hΛ = ch, so c = 0, contradicting λΛ = 1.
- (b) H ≅ H^∨ (Round 28 Lemma F).

In the Delannoy category, suppose moreover dim H = 0. By (b), mult(L_λ) = mult(L_{λ^∨}), and λ^∨ ≠ λ for λ ≠ ∅. So constituents of positive length come in dual pairs, and #odd is even. Since dim H = #even − #odd = 0 (the 1's count as even), the length is 2·#odd ≡ 0 (mod 4). By (a), mult(1) ≥ 2. **So the objects of minimal length 4 are exactly 1⊕1⊕L_λ⊕L_{λ^∨} with ℓ(λ) odd. For ℓ(λ) = 1 this is 1⊕C(ℝ)**, the only length-4 candidate with ℓ(λ) = 1 (1⊕1⊕L_•⊕L_• is not self-dual). For ℓ(λ) = 3 there are three classes up to the line reversal σ: {•••,∘∘∘}, {••∘,∘∘•} ~ {•∘∘,∘••}, and {•∘•,∘•∘}.

### 2.2 The orbit-basis engine (two implementations)

`experiments/round29_dimzero_delannoy.py` models Perm(G).
- Objects are words in {pt, ℝ}; C(ℝ^a)⊗C(ℝ^b) = C(ℝ^{a+b}).
- A morphism C(ℝ^A) → C(ℝ^B) is a combination of G-orbits on ℝ^A×ℝ^B, i.e. **weak orders** on the labelled coordinates.
- **Composition [proved].** For orbits O_f on A∪B and O_g on B∪C, the fibre over (a,c) is a union of G(a,c)-orbits, one for each weak order T on A∪B∪C restricting to O_f, O_g and the orbit of (a,c). Such a T is **unique** when it exists, because a weak order is determined by its restrictions to pairs. Its measure is (−1)^{#T-blocks containing only B-points}. This is the weak-order form of HSS's path rule ε(p₁,p₂,p₃) = (−1)^{ℓ(q)+ℓ(p₃)}.
- Tensor products are sums over ruffles. Identity and symmetry are diagonal sums over weak orders.

Checks [computed]:
- *27 self-tests* (`--test`):
  - E_<² = −E_<, E_<E_> = −Σ(orbits);
  - the idempotents e₁ = ab, e₂ = 1−b, e₃ = 1−a have traces (1, −1, −1);
  - zigzag identities, dim C(ℝ) = −1;
  - associativity, the interchange law and naturality of the symmetry on random morphisms;
  - the HSS fusion facts dim End(L_•⊗L_•) = 5, dim Hom(L_•⊗L_•, L_•) = 1, dim Hom(L_•⊗L_•, 1 or L_∘) = 0, dim End(L_•⊗L_∘) = 5, dim Hom(L_•⊗L_∘, 1) = 1.
- *Independent second implementation* (`round29_dimzero_check.py`). It does not use amalgamation: it evaluates kernels at numeric points and integrates by brute-force cell decomposition with compactly supported Euler characteristic. It agrees on **45,312 composition coefficients** (random orbit pairs on every shape used by the Hopf systems, up to four middle coordinates) and **147,030 tensor coefficients**, with **0 mismatches**.
- *Positive controls*: object 1 gives k; object 1⊕1 gives k[ℤ/2], and in characteristic 2 also u(torus) and u(α₂). The solution set has the expected dimension 2 (gauge plus integral scaling).

### 2.3 The decisive computation: H = 1⊕C(ℝ)

**Gauge (Lemma 2.1) [proved].** Hom(1,X) = k² and Hom(X,1) = k², and GL₂ acts on the multiplicity space of 1 in X = 1_pt⊕C(ℝ). Given εη = 1, choose g with columns (η, w), where 0 ≠ w ∈ ker ε. Then g⁻¹η = ι_pt and εg = π_pt. So WLOG η = ι_pt and ε = π_pt. The unit and counit axioms, ε∘μ = ε⊗ε, ε∘S = ε and S∘η = η then force:
- μ(1⊗h) = h = μ(h⊗1) and μ(H̄⊗H̄) ⊂ H̄;
- Δ(h) = h⊗1 + 1⊗h + Δ̄(h);
- S = id ⊕ S̄,

with H̄ = C(ℝ). Unknowns: μ̄ (13), Δ̄ (13), S̄ (3), Λ (2), λ (2), **33 in all**. All axioms give **222 distinct equations** (`round29_dimzero_hopfsys.py 1R`).

**Structure lemma [proved].** Write u for the constant function, so Hom(1,H̄) = ku, and ∫ for integration, so Hom(H̄,1) = k∫.
- Λ = L0·η + L1·u. The integral property forces L1 ≠ 0 and u·h = h·u = c·h on H̄, with c = −L0/L1.
- λ = l0·ε + l1·∫ with l1 ≠ 0, and (id⊗∫)Δ̄ = (∫⊗id)Δ̄ = −(l0/l1)·id.
- **λ(1) = l0.**

So Theorem G disposes of l0 ≠ 0, and the only case that matters is **l0 = 0**.

**Theorem D [computed].** The 222 equations together with l0 = 0 have reduced Gröbner basis {1}:
- over ℚ, F₂, F₃, F₅ and F₇ (Singular 4.3.2, about 1 s each);
- **over ℤ** (`ring integer`, 20 s), so 1 lies in the ideal over ℤ and the system has no solution over any field of any characteristic.

Hence **1⊕C(ℝ) carries no unimodular cocommutative Hopf structure with λ(1) = 0 over any field, and every unimodular cocommutative Hopf algebra on 1⊕C(ℝ) is blind** (Theorem G for λ(1) ≠ 0). Second checks:
- the engine check of §2.2 (implementation 2 reproduces every composition and tensor coefficient the system is built from);
- consistency over five fields and ℤ;
- the controls.

Outputs: `results/round29_dimzero_1R_lambda0.txt` and `results/round29_dimzero_1R_lambda0_Z.txt`.

No example exists, so there is nothing to evaluate on AK(3), P1 or C4 (Z_H = 1 on them for every structure on this object, by G1).

### 2.4 Further computations on 1⊕C(ℝ) [computed]

- **Which axioms are needed** (char 0, with l0 = 0):
  - the contradiction persists without associativity, without coassociativity, without cocommutativity, without the antipode, or without the Λ-integral axioms;
  - it disappears without the bialgebra axiom (dimension 6);
  - it also disappears with only the coalgebra and integral axioms (dimension 15), or with algebra, coalgebra and integral axioms but no bialgebra or antipode axiom (dimension 9).

  So the bialgebra compatibility is essential (`results/round29_dimzero_1R_axiom_subsets.txt`).
- **Stages.** The cocommutative coassociative reduced coproducts Δ̄ on C(ℝ) — dually, the commutative non-unital algebra structures on I_O ≅ C(ℝ) — form **7** minimal primes (dimensions 2–3, matching torus orbits). The associative products μ̄ form **40** (`results/round29_dimzero_1R_stages.txt`).
- **Full classification with λ(1) ≠ 0 (not needed for blindness).** Splitting along the 7 coalgebra primes, components 1 and 2 are empty. Components 3–7 did not finish within the budget (`results/round29_dimzero_1R_split_partial.txt`). Whether 1⊕C(ℝ) carries any unimodular cocommutative Hopf structure at all is therefore **open**; any such structure is blind.

### 2.5 What is open in Delannoy

- The length-4 candidates 1⊕1⊕L_λ⊕L_{λ^∨} with ℓ(λ) = 3 (three σ-classes).
  - For λ = •••, the fusion multiplicities among {1, L, L^∨} coincide with those for λ = • (13 unknowns for μ̄, by the ruffle rule). The 6j-data differ.
  - The orbit-basis method is out of reach here: the bialgebra axiom passes through C(ℝ^{(3)})^{⊗4}, i.e. weak orders on up to 18 points.
  - A fusion-data implementation (6j-symbols of the Delannoy category) would be needed.
- Length ≥ 8.

---

## 3. Characteristic-p Rep(S_t), t ∉ F_p

- **[computed]** The Round 28 partition solver was run with `ring (p,t)`, which is generic t, i.e. t transcendental over F_p (`results/round29_dimzero_partition_charp.txt`). For V and for 1⊕V, the full system has Gröbner basis {1} over F₂(t) and over F₃(t), in 0.04 s, 0.13 s, 29 s and 23 s. Clearing denominators gives a non-zero polynomial D_p(t) in the ideal, so solutions could exist only at the finitely many algebraic roots of D_p. Since dim V = t and dim(1⊕V) = 1 + t are non-zero, these objects were blind anyway.
- **Dimension 0 [proved].** For t transcendental, dim(1^a⊕V^b) = a + bt vanishes iff p | a and p | b. The smallest dimension-0 word objects are therefore V^{⊕p} and 1^{⊕p}. 1^{⊕p} gives only kΓ ⊂ Vec, which is blind.
  - At p = 2, V⊕V = 1⊕1⊕X⊕X, where X = X_{(1)} has dim t − 1. This has the same shape as the Delannoy minimal candidate.
  - Lemma C applies: Hom(1,H) ≥ 2, H ≅ H^∨.
  - These systems have ≥ 90 unknowns and were not run. **Open.**
- Theorem R does not apply: Karoubian Rep_k(S_t), t ∉ F_p, is not abelian (Etingof–Harman–Ostrik, arXiv:1510.04339 **[external]**). Only Theorem G (dim ≠ 0 ⇒ blind) is available there.

## 4. Other symmetric categories with zero-dimensional objects

- **sVec, sdim H = 0:** blind, by Round 26 Theorem 3.6(b) (finite supergroup schemes, any (s)dimension, even integral) **[proved earlier]**.
- **Non-semisimple Deligne categories at special t, char 0:** blind, by Round 28 D1 (Karoubian, all t) and D4 (abelian envelopes, S_t and GL_t) **[proved earlier / external]**.
- **Karoubian categories with traces of nilpotents ≠ 0:** Theorem G covers dim H ≠ 0. For dim H = 0, Theorem R needs kernels and images (an abelian category) and is unavailable. **Open.**
- **Every pre-Tannakian category:** Theorem R reduces non-blindness to δ ∈ I^∞. In MN categories Round 27's Step 3 gives δ ∉ I^∞ (Corollary R2), so Theorem R contains Round 27 Theorem A; the new content is that outside MN categories only the configuration δ ∈ I^∞ remains.

## 5. Assessment

- Theorem R isolates the precise algebraic object a counterexample needs: a commutative Frobenius Hopf algebra whose integral lies in the stable power of the augmentation ideal (Corollary R1: inside a nilpotent ideal Ann(I^∞)).
- In the one Delannoy object where this can first happen, the bialgebra axiom forbids it in every characteristic.
- *Heuristic:* in Delannoy, the natural non-split commutative algebras are unitalisations of non-unital subalgebras of C(ℝ^{(n)}), such as 1⊕L_• = span{1, 1_{(−∞,p]}}. These are not Frobenius (Ann(I) = 0 at the function level). That suggests the core case cannot occur there, but this is **not proved**.

---

## Reproduction

All commands run from `/home/user/ac-conjecture-proof/experiments`, single-threaded, under `nice -n 10` and `ulimit -v 3000000`. `bash round29_dimzero_run.sh` runs steps 1–6 and 8 below.
1. Engine self-tests (6 s): `python3 -B round29_dimzero_delannoy.py --test`. Output: `results/round29_dimzero_selftest.txt` (27/27).
2. Independent implementation (11 min): `python3 -B round29_dimzero_check.py 120`. Output: `results/round29_dimzero_check.txt` (0 mismatches).
3. Controls: `python3 -B round29_dimzero_hopfsys.py 11 /tmp/o11.sing 0,2,3; Singular -q /tmp/o11.sing`. Output: `results/round29_dimzero_controls.txt`.
4. Decisive system: `python3 -B round29_dimzero_hopfsys.py 1R /tmp/o.sing 0,2,3,5,7`. Then insert `I = I + ideal(l31);` before each `std` (l31 = λ(1)) and run Singular (5 s). Output: `results/round29_dimzero_1R_lambda0.txt`.
5. Integer certificate: the same ideal in `ring rz = integer,(…),dp` (20 s); the driver script builds it. Output: `results/round29_dimzero_1R_lambda0_Z.txt` (GB = {1}).
6. Stages: `python3 -B round29_dimzero_stages.py 1R C|A /tmp/s.sing 0` (seconds). Output: `results/round29_dimzero_1R_stages.txt`.
7. Optional and slow (incomplete): `round29_dimzero_split.py`. The isotypic-coordinate helpers `round29_dimzero_iso.py` and `round29_dimzero_isomap.py` give the bases in which the gauge torus acts diagonally; they were used only for exploration.
8. Char p: Round 28's `round28_deligne_partition.py V|1V`, with `ring rq = (p,t)` and the elimination part removed (driver step 8). Output: `results/round29_dimzero_partition_charp.txt`.

## Leads for Round 30

1. **The core case of Theorem R.** Prove that a commutative Frobenius Hopf algebra B in a pre-Tannakian category with I_B = I_B² has ε(δ_B) ≠ 0, i.e. a Hopf–Frobenius Nakayama lemma, or construct one. Then prove the faithful flatness O ≅ B⊗Ō that reduces the general bad case to the core case. Together these would make every pre-Tannakian category (Delannoy, all oligomorphic categories, char-p abelian envelopes) blind.
2. **Delannoy, ℓ(λ) = 3 and length 8.** Implement the Delannoy category through fusion data (6j-symbols from HSS's projectors, Prop. 5.6) instead of orbit bases. Rerun the λ(1) = 0 test, which took 4 s for 1⊕C(ℝ), on 1⊕1⊕L_λ⊕L_{λ^∨} for the three length-3 classes. A conceptual proof that the bialgebra axiom kills λ(1) = 0 for every H = 1⊕u⊕L⊕L^∨ with dim Hom(1,H̄) = 1 would settle all length-4 candidates in every category at once.
3. **Char-p Rep(S_t), dimension 0.** Run V⊕V = 1⊕1⊕X⊕X at p = 2 with the gauge η = constant function of the first copy and ε = t⁻¹∫ on it (GL₂ argument as in Lemma 2.1), plus the condition λ(η) = 0. This is the exact analogue of the decisive Delannoy computation.
