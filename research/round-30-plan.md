# Research round 30 plan

2026-12-13. This is the seventh disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 29 synthesis](round-29.md).

## What Round 29 settled

- **Chirality.**
  - Theorem A_m (proved; group steps in Lean) makes T(m,·) junctions an exact computation. U₁₈ᵃ, V20a/b/c, V22 and R325 have no T(m,·) (m ≥ 3) or primitive junctions. Their torus skeletons are exactly the known families and junctions, all inside the finite reference groups.
  - So, by Round 28 Proposition 1.2 and Theorem 1.1, **Ŝ(U₁₈ᵃ), Ŝ(V20a/b/c), Ŝ(V22) are finite iff the bridge lemma (B) holds for them**: every state of the AC class that carries a torus relator lies in a translate g𝔗₀ with g ∈ Stab(𝔗₀). A finite Ŝ(U) proves U is not AC-trivial, which would disprove ordinary AC.
  - Bridge anatomy: all five certified bridges (E59, E120, E334) leave and re-enter a T(3,4) family through simple relators (Whitehead length 7–13, hubs X^aY^bx^{a−1}y). Escapes appear at caps base+4, base+7, base+9. Non-torus orbits are 17–87 % in escaping classes, but 0.26 % (U₁₈ᵃ) and 0.19 % (V20a). Conjecture B (bridges appear within base+K) is open.
  - F(4,1,c+1,c): uniform T(2,·) layer inside D₆ (exact for c ≤ 40 and more); Theorems W, F and D₆ ⊆ Ŝ(F_c) in Lean; no T(m,·) partner of length ≤ 150 for c ≥ 3.
- **Quotients of AK(3).** Level 3 is closed for L20_5 and L22_3: a certified flip witness, a cyclic cokernel ⟨x,y | Wc, c³⟩ (coset enumeration) and TH05. Theorem S: the fixed-v conjugacy test fails for all five orbits. 18 of 21 new length-24 orbits close at m = 2. Obstruction at level m is exactly a violation of the Borovik–Lubotzky–Myasnikov generalised AC conjecture by Q_m; no finite or finitely generated soluble quotient can obstruct.
- **Hopf invariants.** Theorem R: blind unless δ ∈ I^∞ in a non-MN pre-Tannakian category (or the category is not abelian). The minimal Delannoy candidate 1⊕C(ℝ) has no λ(1) = 0 structure over any field.
- **Null sectors.** The null sector of every point is the state sum of a pure-null solution (proved). Conjecture 2.5 (every connected pure-null solution is a refined fusion null sector) is the remaining structural gap. A new sign-twisted Fib5 ⊠ VecZ2 component (p = 5) gives Y7 = B³ but is unidentified.

## Round 30 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `bridgelemma` | The bridge lemma for torus-dominated classes (theory) | Prove (B) for U₁₈ᵃ or V20a, or find a bridge. In their closed components every short state keeps a frozen T(2,·) relator, and they have no T(3,4) family. Classify the low-complexity non-torus relators adjacent to T(2,P) families, and use the Ḡ-geometry of Theorems A and A_m (frozen-relator quotients ℤ/P∗ℤ/2) to bound excursions. A proof of (B) for one candidate disproves ordinary AC; a certified bridge with a reflection outside D eliminates the candidate. |
| `conjb` | Conjecture B and the escape calibration (computation) | Find as many certified escapes through non-torus states as possible (order-4 survivors and other censuses), and record base length, minimal cap and K for each. Push the closed searches of U₁₈ᵃ and V20a to larger caps with non-torus density by length. Find a computable property that separates escaping classes from U₁₈ᵃ and V20a, and test whether any class with only T(2,·) families ever escapes through a bridge. |
| `levels` | Tower levels: certify level 3, levels m ≥ 4, open orbits | Turn Theorem L3 into a certificate and a Lean theorem (explicit derivation of c = 1 in ⟨x,y \| Wc, c³⟩, then `pair_metabelian_cokernel`). Decide whether ⟨x,y \| RX, X^m⟩ (L22_3) and ⟨x,y \| RY, Y^m⟩ (L20_5) are cyclic for m ≥ 4, uniformly if possible. Attack level 3 of L22_2, L22_4, L22_5 with enlarged witness sets, and level 2 of L24_6, L24_14, L24_53. A T_m proved non-AC-trivial in Q_m would be an obstruction. |
| `family` | C4 and the D₆ family: layers (L1) and (L2) | Add cusp-class lifting to the exact T(m,·) enumerator and decide all T(m,·) junctions of C4's 57 families and of F(4,1,c+1,c). Prove (E_c) for all c (B_c's key has fixed length 10). Give a uniform description of C4's infinitely many families (progressions, T(5,·)/T(2,·) chains) and their junctions. Search for bridges on F₃ = R107 and F₅ = V20b. |
| `nullsector` | The twisted null sector and Conjecture 2.5 | Identify the sign-twisted Fib5 ⊠ VecZ2 component: prove the twist preserves all state sums, or realise it as a non-product ℤ/2-extension of Fib5, or find a special polyhedron where it differs from the product. Evaluate it, and the other pure-null components, on special spines of balanced presentations of the trivial group (AK(3), C4, U₁₈ᵃ, …) against B³. Attack Conjecture 2.5. Any state sum separating a contractible special polyhedron from B³ disproves stable AC. |

## Tools now available

Everything listed in the [Round 29 plan](round-29-plan.md), plus the following.
- Lean: `lean/ACResearch/Round29/BridgesAm.lean` (group steps of Theorem A_m), `FamilyW.lean` (Theorem W for every m), `FamilyF.lean` (Theorem F, uniform D₆, second junctions).
- Engines:
  - `experiments/round29_bridges_mslopes.cpp` (fixed exact per-slope T(m,·) engine), `round29_bridges_{tmsol,primcheck,amtest,anatomy,ckptlist}.py`;
  - `experiments/round29_levels_{tc.py,m3screen.g,gflip.cpp,flipcert.py,flipcert2.py,l24.py,sepcheck.py}`;
  - `experiments/round29_family_{gsol_batch.py,bonly.sh,skeletons.sh,wlean.py,keys.py}`;
  - `experiments/round29_dimzero_{delannoy,hopfsys,check}.py`;
  - `experiments/round29_fourlabel_{gen,dchart,comps,points,twist,twistrule,refcomp,liftcert,bconst}.py`.
- Certificates: `certificates/round29_levels_*` (Theorem L3 witnesses, length-24 m = 2 closures), `certificates/round29_fourlabel_gb.tar.gz`.
