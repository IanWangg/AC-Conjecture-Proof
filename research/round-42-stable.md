# Round 42 — `stable` track: cap growth around C4 and R107; the double cover of a `tw = 2` polyhedron is a strongly positive amphicheiral knot exterior (Δ₁ = F², proved); index-2 covers are F₂-blind

**No disproof is claimed.** Nothing here separates a candidate from B³ in the stable (3-deformation) sense, and
nothing eliminates a candidate.

## Summary

1. **Cap growth (Q1; computed).** C4's cap-11 component (= V + 2 for its V = 9 floor members) is exhausted:
   1,801,776 classes (Round 35's number, rechecked with Round 35's engine), no untwisted class, no class with greedy
   residual 0 among the 479,503 with `tw ≤ 5`, least residual still 20; with Round 35's certificates no class with
   `tw ≤ 3` is free. R107small's cap-13 component (= V + 2 for R107's V = 11 floor members) is exhausted as well:
   **17,850,245 classes** (674 times its cap-12 size; one engine, validated on C4 at cap 11 and on R107small at cap
   12), no untwisted class, no class with greedy residual 0 among the 957,445 with `tw ≤ 4`, least residual still 23.
   Caps V + 3 (C4: 12, about 2 × 10⁸ classes; R107: 14, probably beyond 10⁹) are out of reach here (**open**). No
   candidate is removed.
   **R107 is not rigid** (computed, two independent A₅ counters): its cap-13 component has `tw = 2` classes with
   eight A₅ counts (1,816, 1,216, 976, 2,416, 736, 1,696, 1,336, 2,056) and seven Alexander modules, against the
   single count 1,816 of Rounds 35–41 (cap-12 component, walk samples); its classes with (1,696, Φ₁₀) match B³'s
   type 1,696 in both, but not in King's T-invariant normal form. Like C4, R107 offers no `tw = 2` type that is
   constant on its class.
2. **The double cover of a `tw = 2` polyhedron (Q2; proved, computed).** Theorem 2.1: for every contractible P with
   `tw = k`, `H₂(P̃; F₂) = 0`, `H₁(M̃) = ℤ^{k−1} ⊕ (odd)`, ι = −1 rationally, `∂M̃` connected of genus `k − 1`, and every
   index-2 subgroup of Γ has the F₂-homology of the free case. Theorem 2.2: for `tw = 2` the Alexander module of
   `ker w → ℤ` is `N ⊕ N` up to a cyclotomic part of odd order, so `Δ₁ = F²` whenever `H₁(ker w) = ℤ`; then `M̃` is the
   exterior of a strongly positive amphicheiral knot in a homology sphere. Computed on 1,415 classes (B³'s nine types,
   R107, C4 and their islands) and 155 L̃-children: all paired; F = 1 for R107's core, Φ₁₀ for C4's core, five F-types
   in C4's island and seven in R107small's cap-13 component, seven among B³'s nine types. C4's cap-11 island contains `tw = 2` classes that agree with B³'s type 1,456 in every
   group invariant tested (A₅ count, module, PSL(2,7), S₅, S₄ quotients, subgroups of index ≤ 4) but not in King's
   T-invariant normal form. T preserves the knot, twist-preserving L̃ moves preserved the module in 155 of 155
   cases (conjectured in general), N changes the twist by an odd number; the structure is not a 3-deformation
   invariant and separates nothing.
3. **Conjecture 4.1 (Q3).** The V = 6 census was not run (compute rules). Theorem 2.1(4) explains why every index-2
   non-freeness certificate is at an odd prime; Conjecture 4.1 is equivalent to the complexity bound `c_s(♮^k cone(RP²))
   ≥ k` (proved equivalence; true for k ≤ 6 by the census). **Open.**


Labels: **Lean**, **proved**, **computed** (command + independent second check), **conjectured**, **heuristic**,
**external**, **open**. Scratch directory `S=/tmp/claude-0/s/481689775154/scratchpad/stable42`. Notation as in
[round-41-stable](round-41-stable.md): P a special polyhedron with V vertices, `tw` twisted cells,
`Γ(P) = ⟨non-tree edges | untwisted cell words, (twisted cell words)²⟩`, `w: Γ → ℤ/2` the orientation character,
P̃ the double cover of P branched at the centres of the twisted cells, ι its deck involution, `M̃ = M̃(P)` the
thickening of P̃ (the orientation double cover of the orbifold `O(P)`, `π₁(M̃) = ker w`), "free" means
`Γ ≅ (ℤ/2)^{*tw}`. The cap-c component of a class is its component among special polyhedra with ≤ c vertices under
T^{±1}, N^{±1}.

## 1. Cap growth around C4 and R107 (Q1)

### 1.1 Setting and engine

X\* (round-41-stable §1.3) showed that a non-free plateau at cap V + 1 can dissolve one vertex up. The candidates'
smallest members and floors are (Round 39 data, re-read here):
* **C4**: start V = 8 (`tw = 4`); its complete cap-10 component has 16,422 classes, min V = 8; the `tw = 2` floor
  members (greedy residual 20, the walk floor) appear at **V = 9** (4 of the 6 `tw = 2` classes with V = 9) and V = 10.
* **R107** (as R107small): start V = 10 (`tw = 5`); complete cap-12 component 26,479 classes, min V = 10; the
  `tw = 2` floor members (residual 23) appear at **V = 11** (23 of the 35 `tw = 2` classes with V = 11) and V = 12.

So caps V + 2 and V + 3 from the floor members are 11, 12 (C4) and 13, 14 (R107). Every class of the cap-10 (cap-12)
component lies in the cap-11 (cap-13) component, so one exhaustive breadth-first search from the start covers all floor
members and the whole island at once. Round 35 had already exhausted C4's cap-11 component (1,801,776 classes, least
`tw = 2`) and certified all its 8,268 `tw = 2` and 41,356 `tw = 3` members non-free (round-35-stable §2.3); R107small
had been exhausted only at cap 12. The cap growth factor is 110 for C4 (cap 10 → 11) and 674 for R107 (cap 12 → 13, §1.3), so caps 12 (C4, about
2 × 10⁸ classes) and 14 (R107, probably beyond 10⁹) are out of reach of an exhaustive search here.

`experiments/round42_stable_capbfs.cpp` (new) is Round 39's `resid39 bfs` / Round 41's `reach41 reach` with compact
storage: a class is its canonical BFS code (Round 35's `canon`, without the 12 invariant bytes, which are a function
of the structure) packed into `1 + 6V` bytes, in a fixed-stride arena with an open-addressing hash table, parent
pointers, move kinds and BFS depths. Every class met is tested: untwisted (`tw = 0`: a spine of B³, Perelman) or
greedy residual 0 (`Γ` free, then `P ↗ O(P) ↘ pt` by round-36-orbifold Theorem 1.3′); the first hit stops the search
and its move path is written in the slot format of `round41_stable_q1check.py`. Option `--residmaxtw T` computes the
residual only for classes with `tw ≤ T` (every class is still tested for `tw = 0`).

*Validation (computed).* C4 at cap 10: 16,422 classes and the same (V, tw) table as Round 39's `mm35 search`, minimum
residual 20 at `tw = 2` (Round 39: 20); X\* at cap 6: 17 classes, (5,5): 1, (6,4): 9, (6,5): 7, no hit (Round 41);
X\* at cap 7: the first hit is a free `(V, tw) = (7, 3)` class at path length 6 (Round 41: six moves to a free (7, 3)
class).

### 1.2 C4 at cap 11 (= V + 2 for the V = 9 floor members): exhausted, no hit (computed)

`capbfs42 capbfs spines.txt C4 11 T,Tinv,N,Ninv --residmaxtw 5` (part `q1c4` of `experiments/round42_stable_runs.sh`;
656 s): **EXHAUSTED, 1,801,776 classes, no hit.** By V: 8: 8, 9: 708, 10: 49,189, 11: 1,751,871; BFS depth
(distance from C4 in the cap-11 move graph) up to 65. Second check: Round 35's `mm35 search spines.txt C4 11
T,Tinv,N,Ninv --tw0 1`, rerun this round (200 s; different storage and search loop, same `canon` and move code), gives
`status=exhausted states=1801776` with the identical (V, tw) table (32 entries), and Round 35's table records the same
total.

| tw | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| classes | 8,268 | 41,356 | 153,445 | 276,434 | 359,583 | 417,655 | 299,885 | 169,796 | 61,570 | 12,542 | 1,242 |
| least greedy residual | 20 | 20 | 21 | 22 | – | – | – | – | – | – | – |

* No class has `tw ≤ 1`: **no untwisted class** in the cap-11 component (every class tested).
* **No class with `tw ≤ 5` has greedy residual 0** (479,503 classes tested; the classes with `tw ≥ 6` were tested for
  `tw = 0` only). The least residual is 20, attained at `tw = 2` (V = 9, 10, 11) and `tw = 3` (V = 11): **the floor
  of cap 10 does not move at cap 11.**
* With Round 35's finite-quotient certificates (all 8,268 `tw = 2` and all 41,356 `tw = 3` classes of this component
  non-free, round-35-stable §2.3), the cap-11 component contains **no free class with `tw ≤ 3`** (certified) and no
  class that the greedy prover finds free with `tw ≤ 5` (search bound: residual 0 is sufficient, not necessary).
* Cap 12 (= V + 3) was not attempted: with the growth factor 110 of cap 10 → 11 it has about 2 × 10⁸ classes, about
  15–20 GB in this storage, beyond the 3 GB per-job limit. Whether the C4 island dissolves at cap 12 is **open**.

The 8,268 `tw = 2` classes with their residuals are in `results/round42_stable_c4c11_tw2.lt.gz` ("tw V resid code").

### 1.3 R107 at cap 13 (= V + 2 for the V = 11 floor members): exhausted, no hit (computed)

`capbfs42 capbfs r107s.txt R107small 13 T,Tinv,N,Ninv --residmaxtw 4 --timelimit 4200 --check r107walk_v13.lt` (part
`q1r107`; 3,733 s, about 1.75 GB): **EXHAUSTED, 17,850,245 classes, no hit.** R107small is Round 32's 10-vertex spine
of R107 (certified 3-deformation equivalent to R107's presentation complex, round-32-stable §2), so the whole component
lies in R107's class. By V: 10: 44, 11: 5,403, 12: 424,166, 13: 17,420,632; BFS depth up to 147 (20 at cap 12). The
breadth-first front nearly closed twice (14.44 million classes after 3,160 s, 16.06 million after 3,390 s) before new
regions opened. Growth from cap 12 (26,479 classes; Rounds 35, 37, 39): a factor 674. (Round 33's cap-13 search had
stopped at its memory cap with ≥ 6.70 million classes; Round 36's pruned one, which dropped `tw > 5`, at 770,878.)

| tw | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| classes | 65,957 | 81,955 | 809,533 | 1,164,943 | 2,388,440 | 3,883,557 | 3,438,245 | 3,227,798 | 1,809,419 | 686,597 | 261,529 | 27,504 | 4,768 |
| least greedy residual | 23 | 23 | 23 | – | – | – | – | – | – | – | – | – | – |

* **No untwisted class** in the cap-13 component (every class tested; least `tw` = 2).
* **No class with `tw ≤ 4` has greedy residual 0** (957,445 classes tested; `tw ≥ 5` tested for `tw = 0` only). The
  least residual is 23, at `tw = 2` (V = 11, 12 and 13), 3 and 4: **R107's floor of cap 12 does not move at cap 13.**
* **R107's `tw = 2` classes are not of one type** (computed; `a5_40t a5 --countonly 1 --tietze 1`, Round 40's
  enumerator). All 3,086 with V ≤ 12: V = 11: 1,816 (42), 1,216 (24), 976 (5), 2,416 (1); V = 12: 1,816 (1,736),
  1,216 (862), 976 (285), 2,416 (121), 736 (10). Every 20th with V = 13 in BFS order (3,143 classes): 1,816 (1,736),
  1,216 (914), 976 (333), 2,416 (138), 736 (16), 1,696 (3), 1,336 (2), 2,056 (1). None is the free value 256. In BFS
  order the first 1,778 `tw = 2` classes with V ≤ 12 all have 1,816 (as all 941 of the cap-12 component, Round 35, and
  the walk samples of Rounds 40–41); the other counts come later. On every class where both were computed, one count
  goes with one module (§2.3): 1,816 ↔ F = 1; 2,416 ↔ Φ₁₀; 1,216 ↔ Φ₁₈; 976 ↔ the Salem quartic q; 736 ↔ `f₁₂`
  (degree 12); 1,696 ↔ Φ₁₀; 1,336 ↔ an irreducible `f₂₈` (degree 28, Mahler measure 1.283…); 2,056 ↔ Φ₂₄ = t⁸ − t⁴ + 1.
  **The pair (1,696, Φ₁₀) is that of B³'s type 1,696** (as C4's (1,456, Φ₆) is that of B³'s type 1,456, §2.3); King's
  T-invariant normal form again separates: the three R107 classes have two normal forms, neither equal to that of B³'s
  type-1,696 class nor to any of the 21 of B³'s `tw = 2` classes at cap 4 (`round36_orbifold_tvtclass.py`,
  `…_nfcompare.py`). The counts 1,336 and 2,056 are C4's (§2.3), but with other modules (C4: s and Φ₁₀).
  Second checks: the independent recount `round42_stable_a5check.py` (calibrated on B³'s nine types, all nine counts
  reproduced) on 4 classes per count of the V ≤ 12 run, on the 6 classes with 1,696, 1,336, 2,056 and on the 16 `f₁₂`
  classes of §2.3 (736; also by `a5_40t`): all agree; and on every 100th line of the first run's input (151 classes, 45
  of them also reached by `a5_40t`: all agree). (That first run used a 12,000-class `shuf` selection for V = 13 and
  was stopped after 1,408 of them, all 1,816: the selection is concentrated on early BFS layers, §2.3.)
* **Walk membership** (`--check`; Round 39's walk of R107's class, moves T^{±1}, N^{±1}, L̃^{±1}, caps 13–25, its
  20,046 `tw ≤ 4` classes with V ≤ 13 from `results/round40_stable_r107_walk_tw4.lt.gz`): all 2,008 walk members
  with V ≤ 12 lie in R107small's cap-13 component; of the 18,038 with V = 13, 16,720 do and 1,318 do not (`tw = 2`:
  1,250 of 14,203; `tw = 3`: 4 of 505; `tw = 4`: 64 of 3,330). So R107's class meets at least two cap-13 components;
  the union of the others (part `q1walk`) was prepared but not run.
* Second check of the size: the engine reproduced Round 35's complete (V, tw) table for C4 at cap 11 (§1.2) and
  R107small's cap-12 component (26,479 classes, 941 with `tw = 2`, 54 with `tw = 3`, least residual 23: Rounds 35,
  37, 39; 6 s). An `mm35` rerun of the cap-13 search was not made (its string storage exceeds the 3 GB per-job
  limit), so the count 17,850,245 rests on one engine. The `tw = 2` classes with residuals are in
  `results/round42_stable_r107c13_tw2.lt.gz` ("tw V resid code", BFS order).

## 2. The double cover of a `tw = 2` polyhedron (Q2)

### 2.1 Homology of the orientation double cover, for every twist (proved)

**Theorem 2.1 (proved; external inputs: the Smith sequence, transfer, Lefschetz duality).** Let P be a contractible
special polyhedron with `tw(P) = k ≥ 1`. Then:
1. `H₂(P̃; F₂) = 0` and `H₁(P̃; F₂) ≅ F₂^{k−1}`. Hence `H₂(P̃; ℤ) = 0`, `b₂(M̃) = 0`, and
   `H₁(M̃; ℤ) = H₁(ker w) ≅ ℤ^{k−1} ⊕ T` with `|T|` odd.
2. ι acts as −1 on `H₁(M̃; ℚ)`.
3. `∂M̃` is connected, of genus `k − 1`; ι is free and orientation-reversing on it, so
   `∂O(P) = ∂M̃/ι ≅ #^k RP²` (for `k = 2`: `∂M̃` is a torus and `∂O(P)` a Klein bottle). `H₁(∂M̃; ℚ) → H₁(M̃; ℚ)` is onto.
4. More generally, for every epimorphism `φ: Γ → ℤ/2`, `dim H₁(ker φ; F₂) = 2k − m − 1`, where m is the number of
   twisted cells f with `φ(∂f) = 1`. This is exactly the value for `Γ ≅ (ℤ/2)^{*k}`, where
   `ker φ ≅ (ℤ/2)^{*2(k−m)} * F_{m−1}`.

*Proof.* (1) P̃ is a finite 2-complex; after subdivision ι is simplicial, `P̃/ι = P`, and `Fix(ι) = F` is the set of
the k centres of the twisted cells (ι is free on the singular graph `S(P̃)`, rotates each lifted twisted cell by π, and
swaps the two lifts of each untwisted cell). The F₂ Smith sequence of the involution [external: Bredon, *Introduction
to compact transformation groups*, III.3, with `H^σ_*(P̃) ≅ H_*(P, F)` for p = 2] contains
`H₂(P, F) ⊕ H₂(F) → H₂(P̃) → H₂(P, F)`. P is F₂-acyclic and F is finite, so `H₂(P, F; F₂) = H₂(P; F₂) = 0`, and
`H₂(P̃; F₂) = 0`. Then `χ(P̃) = 2χ(P) − k = 2 − k` gives `dim H₁(P̃; F₂) = k − 1`. `H₂(P̃; ℤ)` is free abelian (P̃
is 2-dimensional) and injects into `H₂(P̃; F₂)`, so it is 0, and the universal coefficient theorem leaves only odd
torsion in `H₁(P̃; ℤ)`, of rank `k − 1` by χ. `M̃ ≃ P̃`.
(2) Transfer: `H₁(P̃; ℚ)^ι ≅ H₁(P; ℚ) = 0`.
(3) Lefschetz duality: `0 = H₂(M̃; ℚ) ≅ H¹(M̃, ∂M̃; ℚ)`, which contains the cokernel of `H⁰(M̃) → H⁰(∂M̃)`; so
`∂M̃ ≠ ∅` is connected. `χ(∂M̃) = 2χ(M̃) = 2(2 − k)` gives the genus. The fixed points of ι are interior, and ι
reverses the orientation of M̃ and preserves the outward normal, hence reverses that of `∂M̃`. So `∂M̃/ι` is a closed
non-orientable surface with `χ = 2 − k`. The image of `H₁(∂M̃; ℚ)` has dimension `genus = k − 1 = b₁(M̃)` (half lives,
half dies).
(4) φ defines an orbifold double cover `O_φ → O(P)`, i.e. the special polyhedron `P_φ` (the double cover of P branched
at the m centres with `φ(∂f) = 1`), and `ker φ = Γ(P_φ)` (round-35-stable Lemma 1.1 for `P_φ`). The Smith argument of
(1) for `(P_φ, F_φ)`, `|F_φ| = m`, gives `H₂(P_φ; F₂) = 0` and `dim H₁(P_φ; F₂) = m − 1`. `H₂ = 0` means that the
mod-2 relation matrix of *all* cells of `P_φ` in the non-tree edges has full row rank (a 2-chain whose boundary lies in
a tree is a cycle, hence 0). The twisted cells of `P_φ` are the `2(k − m)` lifts of the twisted cells with
`φ(∂f) = 0`; in `Γ(P_φ)` their relators are squares and vanish mod 2. So
`dim H₁(Γ(P_φ); F₂) = #gens − (#cells − 2(k − m)) = (m − 1) + 2(k − m)`. ∎

For `φ = w` (m = k), (4) is (1). **Consequence:** no index-2 non-freeness certificate can ever be at p = 2, and the
orientation cover is homologically indistinguishable from the free case over F₂ and over ℚ. Non-freeness of an
all-twisted class must be seen at odd primes, or beyond homology of index-2 subgroups.

*Computed check (`experiments/round42_stable_h1cover.py`, independent of the proof).* `φ = w`: on all 1,931
all-twisted contractible classes with V ≤ 5 (Round 40's census), `dim H₁(ker w; F_p) = k − 1` for p = 2, 3 and over ℚ
(no excess in any class). All φ: on the 171 classes with V ≤ 4 (5,045 pairs (class, φ)), the F₂ dimension is always
`2k − m − 1`. The excess that certifies non-freeness occurs only at odd primes, in 359 pairs (least prime 3: 314, 5:
41, 7: 4; m = 1: 292, m = 2: 54, m = 3: 13). 146 classes have an index-2 excess at some p ≤ 13 and 25 have none: these
are exactly Round 40's split (index 2: 146, index 3: 25).

### 2.2 `tw = 2`: the Alexander module is a square (proved)

Let `k = 2`. By Theorem 2.1, `H₁(M̃; ℤ) ≅ ℤ ⊕ T` (`|T|` odd) and ∂M̃ is a torus. Let `X̃ → M̃` be the infinite cyclic
cover given by `H₁(M̃) → H₁(M̃)/T = ℤ = ⟨t⟩`, `Λ = ℚ[t^{±1}]`, `A = H₁(X̃; ℚ)` (a Λ-module), and
`Δ₁ = Δ₁(ker w)` the gcd of the first elementary ideal (Round 41's Δ₁; `Δ₁ ≐ ord_Λ A`).

**Theorem 2.2 (proved; external inputs: Blanchfield duality, the Wang sequence).** Let P be contractible with
`tw(P) = 2`.
1. ι lifts to involutions ι̃ of X̃ with `ι̃ t ι̃ = t⁻¹`; Γ maps onto `D_∞ = ℤ/2 * ℤ/2` extending
   `ker w → ℤ`, and X̃ is the cover of `O(P)` belonging to the kernel.
2. A is a finitely generated torsion Λ-module on which `t − 1` acts invertibly.
3. In a basis `(λ, μ)` of `H₁(∂M̃; ℤ)` with `ι(λ) = λ`, `ι(μ) = −μ` (∂O(P) is a Klein bottle), `λ ↦ 0` in
   `H₁(M̃)/T`, and μ maps to `d` times a generator, d an odd divisor of |T|. **If `T = 0` then `d = 1`.**
4. `Δ₁ ≐ g · F²` with `g | (t^d − 1)/(t − 1)` and `F = F(t⁻¹)` (up to units).
5. **If `H₁(ker w; ℤ) ≅ ℤ` (T = 0), then `A ≅ N ⊕ N` for a Λ-module `N ≅ N̄`, and `Δ₁ = ±t^a F(t)²` with
   `F ∈ ℤ[t^{±1}]`, `F(t⁻¹) ≐ F(t)`, `F(1) = ±1`.** In particular the second elementary divisor gcd satisfies
   `F | Δ₂`, with `Δ₂ = F` iff N is cyclic.

*Proof.* (1) ι acts on `H₁(M̃)/T` by −1 (Theorem 2.1(2)), so a lift ι̃ conjugates t to t⁻¹; `ι̃²` lifts the identity
and commutes with ι̃, hence `ι̃² = t^m` with `t^{−m} = t^m`, so `ι̃² = 1`. The group `⟨ι̃, t⟩ ≅ D_∞` is the deck group of
`X̃ → O(P)`; equivalently `1 → ℤ → Γ/K → ℤ/2 → 1` (K the kernel of `ker w → ℤ`) splits since
`H²(ℤ/2; ℤ_−) = 0`.
(2) Wang sequence over ℚ: `A →(t−1) A → H₁(M̃; ℚ) = ℚ → H₀(X̃) = ℚ` is onto ℚ at the end, so `A/(t − 1)A = 0`; a free
summand of A would survive, so A is torsion, and `t − 1` is invertible on it (A is a finite-dimensional ℚ-vector
space, and `t − 1` is onto).
(3) `π₁(∂O) = ⟨α, β | αβα⁻¹β⟩` with `w(α) = 1`, `w(β) = 0`; `π₁(∂M̃) = ⟨α², β⟩` and `ι = ` conjugation by α:
`α² ↦ α²`, `β ↦ β⁻¹`. The map `H₁(∂M̃) → H₁(M̃)/T = ℤ` is ι-equivariant and ι = −1 on ℤ, so `λ = α² ↦ 0` and
`μ = β ↦ d`. Lefschetz duality and Theorem 2.1(1): `H₁(M̃, ∂M̃; ℤ) ≅ H²(M̃; ℤ) ≅ Hom(H₂(M̃), ℤ) ⊕ Ext(H₁(M̃), ℤ) ≅ T`,
and `H₁(∂M̃) → H₁(M̃) → H₁(M̃, ∂M̃) → H₀(∂M̃) ≅ H₀(M̃)` shows that `H₁(M̃)/im ≅ T`; so `ℤ/d` is a quotient of the
finite group T, and d divides |T| (odd).
(4) The preimage of ∂M̃ in X̃ has d components, each `ℝ × S¹`, so `H₁(∂X̃; ℚ) = Λ/(t^d − 1)`, generated by lifts of λ;
its image `I ⊂ A` is a quotient of `Λ/((t^d − 1)/(t − 1))` (t − 1 is invertible on A). The Blanchfield pairing
`Bl: A × A → ℚ(t)/Λ` is sesquilinear (`Bl(ta, b) = t Bl(a, b) = Bl(a, t⁻¹b)`), Hermitian, and non-degenerate on `A/I`
[external: Blanchfield 1957; Levine, *Knot modules I* (1977); Hillman, *Algebraic invariants of links* — duality
`TH₁(M̃; Λ) × TH₁(M̃, ∂M̃; Λ) → ℚ(t)/Λ`, the radical of Bl being the image of the boundary]. ι̃ reverses the orientation
of X̃ and satisfies `ι̃ t = t⁻¹ ι̃`; writing `Bl(a, b) = Δ⁻¹ Σ_k (a · t^k c) t^{−k}` with `∂c = Δ b`, one gets
`Bl(ι̃a, ι̃b) = −\overline{Bl(a, b)}` (intersection numbers change sign; `ι̃ t^k = t^{−k} ι̃`). Put
`⟨a, b⟩ = Bl(a, ι̃ b)`. Then `⟨ta, b⟩ = t⟨a, b⟩ = ⟨a, tb⟩` (Λ-*bilinear*), and
`⟨b, a⟩ = \overline{Bl(ι̃a, ι̃(ι̃b))} = −Bl(a, ι̃b) = −⟨a, b⟩`, so ⟨ , ⟩ is skew-symmetric, hence alternating (2 is a
unit), and non-degenerate on `A/I` (ι̃ preserves I). **Lemma:** a finitely generated torsion module over a PID R with a
non-degenerate alternating form to `Frac(R)/R` is `≅ N ⊕ N` (the primary parts are orthogonal; in a π-primary part
take a of maximal order π^e and b with `⟨a, b⟩` of order π^e; then `Ra + Rb ≅ (R/π^e)²` is a non-degenerate summand,
split it off orthogonally and induct). So `ord(A/I) = ord(N)²`, `ord(I) | (t^d − 1)/(t − 1)`, and `N ≅ N̄` because
`A/I ≅ \overline{Hom(A/I, ℚ(t)/Λ)} ≅ \overline{A/I}` and elementary divisors are unique.
(5) If T = 0 then d = 1, `∂X̃` is connected and I = 0. Integrally: the Wang sequence over ℤ gives
`A_ℤ/(t − 1)A_ℤ = 0` for `A_ℤ = H₁(X̃; ℤ)`, so `Fitt₀(A_ℤ)` becomes the unit ideal at t = 1 and `Δ₁(1) = ±1`. Over ℚ,
`Δ₁ = c F²` with F primitive (Gauss); `c F(1)² = ±1` gives `c = ±1`. Elementary divisors of `N ⊕ N` are those of N,
doubled; `Δ₂ = ord(A)/e_max(A) = F²/e_max(N)`. ∎

**Remarks.**
* *The knot.* If T = 0, fill ∂M̃ along μ: free involutions of T² with quotient a Klein bottle are all conjugate to
  `(x, y) ↦ (x + ½, −y)` with λ the x-direction and μ the y-direction, and ι extends freely over the filling solid torus
  by `(z, θ) ↦ (z̄, θ + π)`. The result is a closed orientable `Σ = M̃ ∪_μ (D² × S¹)` with `H₁(Σ) = H₁(M̃)/⟨μ⟩ = 0`, a
  **homology sphere**, with an orientation-reversing involution with exactly two fixed points that preserves the core
  K and its orientation. So **`M̃(P)` is the exterior of a strongly positive amphicheiral knot K in a homology sphere
  Σ, and Δ₁ = Δ_K** (proved). For free P, `Σ = S³` and K is the unknot. `O(P)` ∪ (solid Klein bottle) is the quotient
  orbifold `Σ/ι`.
* For `Σ = S³` this is Hartley–Kawauchi's theorem (strongly positive amphicheiral knots have square Alexander
  polynomials) [external, as recalled: R. Hartley, A. Kawauchi, Math. Ann. 243 (1979)]. Round 41 observed the squares
  on 74 classes and read them heuristically as `K # K*`; Theorem 2.2 is the proof, and it needs no picture of K.
* D. D. Long proved that strongly positive amphicheiral knots in S³ are algebraically slice [external, as recalled:
  Math. Proc. Cambridge Philos. Soc. 95 (1984)]. If the same holds for homology spheres (**heuristic**), every
  algebraic-concordance invariant of the "knot" of a `tw = 2` member vanishes automatically, for R107 and C4 as for B³.

### 2.3 The module, computed: B³'s nine types, R107, C4 (computed)

`experiments/round42_stable_alexmod.py` computes the Smith normal form of the Fox matrix of `ker w → ℤ` over the PID
`ℚ[t]` (Euclidean algorithm with exact rational coefficients; Round 41's Tietze, w and Reidemeister–Schreier steps
reused). The invariant factors of A are its non-unit diagonal entries; Theorem 2.2(5) predicts that they come in equal
pairs. Second, independent check (sympy, no SNF): the gcds `Δ^(1)`, `Δ^(2)` of the `(n−1)`- and `(n−2)`-minors.
Controls (`… controls`): `(knot group) × ℤ/2` with w on the ℤ/2 factor gives, for the trefoil and the figure-eight, one
invariant factor (**not paired**, correctly: their exteriors carry no such involution), and for the granny knot
`3₁ # 3₁` the pair `(t² − t + 1, t² − t + 1)`.

| class | `|Hom(Γ, A₅)|` | invariant factors of A over `ℚ[t^{±1}]` | F (knot with this Δ) | `Δ^(1)`, `Δ^(2)` (minors) |
|---|---|---|---|---|
| B³ type (2 classes each) | 256, 496, 616 | none (A = 0) | 1 | 1, 1 |
| B³ type | 1,456 | `(f, f)`, `f = t² − t + 1` | `3₁` | f², f |
| B³ type | 1,096 | `(f, f)`, `f = t² − 3t + 1` | `4₁` | f², f |
| B³ type | 856 | `(f, f)`, `f = 2t² − 3t + 2` | `5₂` | f², f |
| B³ type | 1,216 | `(Φ₁₂, Φ₁₂)` | e.g. a cable of `3₁` | Φ₁₂², Φ₁₂ |
| B³ type | 1,696 | `(Φ₁₀, Φ₁₀)` | `5₁ = T(2,5)` | Φ₁₀², Φ₁₀ |
| B³ type | 2,296 | `(Φ₁₅, Φ₁₅)` | `T(3,5)` | Φ₁₅², Φ₁₅ |
| R107 core and 6 walk members (V = 12–15) | 1,816 | none (A = 0) | 1 | 1, 1 |
| C4 core | 2,056 | `(Φ₁₀, Φ₁₀)` | `5₁` | Φ₁₀², Φ₁₀ |
| C4's cap-10 component, all 168 `tw = 2` classes | – | `(Φ₁₀, Φ₁₀)`: 116; `(Φ₁₂, Φ₁₂)`: 43; `(s, s)`, `s = t⁴ − t³ − t² − t + 1`: 9 | `5₁`; –; – | (SNF only) |
| C4's cap-11 component, 1,000 selected `tw = 2` classes (of 8,268; V = 10: 43, V = 11: 957) | – | `(Φ₁₀, Φ₁₀)`: 634; `(Φ₁₂, Φ₁₂)`: 212; `(Φ₆, Φ₆)`, `Φ₆ = t² − t + 1`: 52; `(s, s)`: 51; `(s₈, s₈)`: 51 | `5₁`; –; `3₁`; –; – | (SNF only) |
| R107small's cap-13 component, 200 selected `tw = 2` classes (of 65,957; V = 11: 1, 12: 19, 13: 180) | 736 for the 16 with f₁₂ | none (A = 0): 184; `(f₁₂, f₁₂)`, `f₁₂ = t¹² − t⁸ + t⁷ − t⁶ + t⁵ − t⁴ + 1`: 16 | 1; – | (SNF only) |
| R107small's cap-13 component, 4 classes of each A₅ count (V = 11, 12) | 1,816; 2,416; 1,216; 976 | none; `(Φ₁₀, Φ₁₀)`; `(Φ₁₈, Φ₁₈)`, `Φ₁₈ = t⁶ − t³ + 1`; `(q, q)`, `q = t⁴ − 2t³ + t² − 2t + 1` | 1; `5₁`; –; – | (SNF only) |
| R107small's cap-13 component, the 6 classes with other counts among every 20th with V = 13 | 1,696 (3); 1,336 (2); 2,056 (1) | `(Φ₁₀, Φ₁₀)`; `(f₂₈, f₂₈)`; `(Φ₂₄, Φ₂₄)`, `Φ₂₄ = t⁸ − t⁴ + 1` | `5₁`; –; – | (SNF only) |

Here `s₈ = t⁸ − 2t⁷ + t⁶ − t⁵ + t⁴ − t³ + t² − 2t + 1` is irreducible (sympy), with `s₈(1) = −1`, `s₈(−1) = 11` and
one real root 1.661… outside the unit circle (a Salem polynomial, like s, whose root is 1.722…, and q, whose root is
1.883…); `f₁₂` is irreducible, with `f₁₂(1) = 1`, `f₁₂(−1) = −3` and Mahler measure 1.3159…. ("Selected" samples were
drawn with `shuf -n … --random-source=<(yes 42)`: reproducible, but this byte source makes the selection far from
uniform; e.g. 16 of R107's 200 come from the last 180 lines of the 65,957-line dump (the last BFS layers), and the
12,000 of §1.3's first A₅ run have median position 7,433 among 62,871 lines.) All 1,409 classes
(18 of B³, the two cores, 6 R107 walk members, C4's 168 and 1,000, R107small's 221 = 200 + 16 + 6 with one counted twice) and the 155 L̃-children of §2.4 have
`H₁(ker w) = ℤ`, and **every one has paired invariant factors**: `A ≅ N ⊕ N` with N cyclic, `Δ₂ = F` (the minors agree with the SNF on all 32 classes where
they were computed: B³'s 18, the cores, the 6 R107 members and 6 of C4's). This is Theorem 2.2(5),
checked independently of its proof, and it is stronger than "Δ₁ is a square" (Round 41 had the order only; its GAP
groups `H₁(Γ′) = ℤ ⊕ (ℤ/p)²` are the shadow `A/(t+1)A = (N/(t+1)N)²`).

**C4's own island has at least five F-types** (computed): its 168 `tw = 2` classes at cap 10 have F = Φ₁₀ (116), Φ₁₂
(43) and the Salem polynomial `s = t⁴ − t³ − t² − t + 1` (9); a sample of 1,000 of the 8,268 `tw = 2` classes at cap 11
adds `Φ₆ = Δ(3₁)` and the Salem octic `s₈`. Three of these (Φ₁₀, Φ₁₂, Φ₆) are also F-types of B³'s class (types 1,696,
1,216, 1,456). The A₅ count (independent recount `round42_stable_a5check.py`, 6 classes per F-type) is 2,056 for Φ₁₀,
1,576 for Φ₁₂, 1,336 for s (Round 35's three C4 counts), 1,456 for `s₈`, and 1,456 (4 classes) or 1,696 (2 classes)
for Φ₆. So **C4's island contains `tw = 2` classes with exactly the A₅ count and the Alexander module of B³'s type
1,456** (F = Φ₆, count 1,456), and the two invariants are independent of each other (Φ₆ occurs with two counts, the
count 1,456 with two F-types). This does not put C4 into B³'s class (T-classes are finer than such invariants,
round-36-orbifold Theorem 3.1), but it shows that neither invariant, nor the pair, can separate C4 from B³.
Going further (part `q2g`, computed): the six Φ₆ classes and B³'s type-1,456 class also agree in the number of
epimorphisms onto PSL(2,7) (0), S₅ (0) and S₄ (9, up to automorphisms) and in their subgroups of index ≤ 4 (1, 3, 3,
12 of index 1, 2, 3, 4; GAP), while B³'s type 1,696 differs (S₅: 15, S₄: 0). Yet Round 36's T-invariant, King's
Biedenharn–Elliott normal form (`round36_orbifold_tvtclass.py`), separates them: the six C4 classes carry four normal
forms (equal normal forms only within equal A₅ counts), none equal to that of B³'s type-1,456 class or to any of the 21
normal forms of B³'s `tw = 2` classes at cap 4. So these C4 members are not T-equivalent to those B³ members (proved
modulo the T-invariance of King's state sum, as in Round 36); whether they are 3-deformation equivalent is the open
question. Round 40 had seen one deviating A₅ count among 20 sampled C4 walk members; the module shows the
variation directly, inside a component of 16,422 classes that is connected at cap 10.

**R107's cap-13 component has at least seven F-types** (computed, §1.3): its `tw = 2` classes carry the pairs
(A₅ count, F) = (1,816, 1), (2,416, Φ₁₀), (1,216, Φ₁₈), (976, q), (736, `f₁₂`), (1,696, Φ₁₀), (1,336, `f₂₈`),
(2,056, Φ₂₄), one F per count on every class where both were computed (4 classes per count for the first four, the 16
`f₁₂` classes, the 6 with the last three counts; the two A₅ counters agree on all 38). Round 35 had found 1,816 on all
941 `tw = 2` classes of the cap-12 component and Rounds 40–41 on the walk samples, which is why R107 had looked rigid.
Against B³'s nine types: **(1,696, Φ₁₀) is the pair of B³'s type 1,696**, but King's normal form separates the three
R107 classes from that B³ class (two normal forms, neither among B³'s 21 at cap 4; §1.3), exactly as for C4's
(1,456, Φ₆) classes; the count 1,216 occurs in B³'s class with Φ₁₂, not Φ₁₈; the other counts are not among B³'s
nine. Φ₁₀ itself occurs with three counts (C4: 2,056; R107: 2,416 and 1,696; B³: 1,696).

### 2.4 How the moves act, and why this is not a stable invariant (proved / computed)

* **T** preserves the orbifold `O(P)` (it is a 2–3 move of spines inside the same thickening; round-35-stable), so it
  preserves `(M̃, ι)`, the module `(A, Bl, ι̃)` and the knot `(Σ, K)` up to equivariant homeomorphism.
* **N** changes the twist by an odd number (round-41-stable §2.4), so two `tw = 2` members are never one N move apart;
  between them a path passes through other twists, where the structure of §2.2 does not exist (for `tw = k` the
  analogue lives over `ℤ^{k−1}`, Theorem 2.1(1)). *Computed* (part `q2l`, the 27 roots below, N moves at cap V + 1):
  the children have `tw` 1–9; `tw = 3` children occur from 16 of B³'s 18 roots, from 1 of C4's 6 floor members and
  from 1 of the 3 R107 walk members (so Round 41's "never 3" for four R107 members is not a rule), and one B³ root
  (type 856, F = `5₂`) has a `tw = 1` child.
* **L̃** changes the twist by 0 or 2 (round-36-orbifold Proposition 2.1(b): it creates a twisted bigon g and flips the
  cell `f_c` through the corner c). *Computed* (part `q2l` of `experiments/round42_stable_runs.sh`): from 27 `tw = 2`
  roots (two of each of B³'s nine types, C4's six V = 9 floor members, three R107 walk members with V = 12, 13) the L̃
  moves give 155 distinct `tw = 2` classes and 984 with `tw = 4`, and **all 155 twist-preserving children have the
  module of their root** (0 changes, across the F-types 1, `3₁`, `4₁`, `5₂`, Φ₁₂, Φ₁₀, Φ₁₅). With Round 41's 115
  unchanged A₅ counts this supports the **conjecture** that a twist-preserving L̃ preserves `(Γ, w)`, hence `M̃`, ι and
  the knot; **heuristic** picture: the cone point of the twisted cell `f_c` moves into the new twisted bigon g, so
  `O(L̃P) ≅ O(P)`. Not proved here.
* **The structure changes inside one 3-deformation class** (computed): F takes the values 1, `3₁`, `4₁`, `5₁`, `5₂`,
  Φ₁₂, Φ₁₅ on B³'s cap-6 component (§2.3; Round 41's nine types), three values on C4's cap-10 island, at least
  five on its cap-11 island, and at least seven (1, Φ₁₀, Φ₁₈, q, `f₁₂`, `f₂₈`, Φ₂₄) on R107small's cap-13 component. So
  no function of `(A, Bl, ι̃)` — F, N, Δ₂, the knot type of K — is a 3-deformation invariant, and in particular none separates R107
  (F = 1, realised by B³'s types 256, 496, 616) or C4 (F = Φ₁₀, realised by B³'s type 1,696).
* What a genuine invariant would have to survive is a pair of N moves through odd twist. The knot type of K is not
  such an invariant (B³'s class contains the unknot and knots with F = `3₁`, `4₁`, …), so, like the A₅ count of Round
  41, it can only separate when combined with a statement about *all* `tw = 2` members of a class, which is the original
  problem. Long's theorem (§2.2, remark) suggests that concordance-type invariants of K vanish for every member anyway.

**Answer to decisive question 2.** Δ₁ is always a square when `H₁(ker w) = ℤ` (every computed case), and in general
`Δ₁ ≐ g F²` with g dividing a cyclotomic product of odd order (Theorem 2.2, proved); the module is `N ⊕ N`. The double
cover of a `tw = 2` member is the exterior of a strongly positive amphicheiral knot in a homology sphere (proved). For
B³'s nine types F is the Alexander polynomial of 1, `3₁`, `4₁`, `5₂`, a Φ₁₂-knot, `5₁`, `T(3,5)`; for R107 it is 1
(with Φ₁₀, Φ₁₈, Φ₂₄, the Salem quartic q, `f₁₂` and `f₂₈` elsewhere in its cap-13 component) and for C4 it is Φ₁₀
(with Φ₁₂, Φ₆ and two Salem polynomials elsewhere in C4's island). T preserves this structure, twist-preserving L̃ moves
preserved the module in all 155 tested cases (conjectured in general), N cannot connect two `tw = 2` members directly,
and the structure is not invariant under 3-deformation (paths through other twists change it): it separates nothing.

## 3. Conjecture 4.1 (Q3)

### 3.1 The V = 6 census was not finished (compute rules)

Round 41's estimate for the full V = 6 all-twisted search is 1.5–3 × 10¹⁰ nodes, 6–12 CPU hours; the remaining 490
parts of its run (A) take 30–100 s each. Under this round's rules (one heavy job at a time, ≤ 90 minutes, about
2.5 hours in all) the cap-growth runs of §1 had priority, and no further census parts were run. The 1,233 classes of
Round 41 remain the V = 6 data (all certified non-free). **The V = 6 census is open.**

### 3.2 What homology can and cannot see (proved, computed)

Theorem 2.1 applies to all-twisted P (`k = V + 1`):
* `M̃(P)` is a compact orientable 3-manifold with connected boundary of genus `g = V`, `H₂ = 0` and
  `H₁ ≅ ℤ^g ⊕ T`, |T| odd: a handlebody "up to odd torsion". Conjecture 4.1 says it is never a handlebody.
* Every index-2 subgroup `ker φ` of Γ has the F₂-homology of the free case (Theorem 2.1(4)), and the orientation cover
  also its rational homology. So no F₂-homological argument on double covers can prove Conjecture 4.1: the obstruction,
  if it exists, lives at odd primes (as all observed index-2 certificates do, §2.1) or is non-abelian (25 of the 171
  classes with V ≤ 4, and 46 of 200 sampled classes with V = 5, show no index-2 excess at any p ≤ 13). In the sample,
  the certifying φ are mostly those with `m = 1`, i.e. the double covers branched at a single cone point: there
  `ker φ ≅ (ℤ/2)^{*2(k−1)}` in the free case, so any odd torsion in `H₁(P_φ)` is a certificate.

### 3.3 An equivariant reformulation (proved) and the shape of a counterexample

By round-40-stable Proposition 2.1, a counterexample with V vertices is a special spine P̃ of the handlebody `H_g`
(`g = V`) with `2g` vertices and `g + 1` cells, with an orientation-reversing involution ι, free on the singular graph,
rotating every cell by π. Dually (special spines ↔ ideal triangulations): **an ideal triangulation of `H_g` with `2g`
tetrahedra and `g + 1` edges, with an orientation-reversing involution that permutes the tetrahedra freely and flips
every edge** (it fixes the midpoint and swaps the ends). Consequences (proved, by counting): every edge has even
valence `2ℓ_i` (ℓ_i = the length of the i-th cell of P, `Σ ℓ_i = 6g`); the truncation triangles give a triangulation of
`∂H_g` with `2(g + 1)` vertices, swapped in pairs by ι, `8g` triangles and `12g` edges, whose quotient is a
triangulation of `#^{g+1} RP²` with `g + 1` vertices of degrees `2ℓ_i`. All of these are consistent (Euler
characteristic `2 − 2g` and `1 − g`), so, as in Round 40, the counting data do not obstruct.

**Gordon's criterion and the involution.** Round 41's handle description `M̃ = H̃[c₁, …, c_k]` (`H̃ = H_{2k−1}`, the
`c_i` ι-invariant with ι a half-turn on each) makes freeness the primitivity of `{c_i}` (external: Gordon 1987). The
F₂ part of the equivariant question is now settled in the negative direction (Theorem 2.1(4): no F₂ obstruction
exists on any double cover). An equivariant Gordon argument would have to produce discs `D_i` with `|c_i ∩ D_j| = δ_ij`
and control `D_i ∩ ι D_i`; since ι is free on H̃ no disc is invariant, and the pair `{D_i, ιD_i}` meets `c_i` in two
points swapped by ι. No contradiction was derived. **Conjecture 4.1 is open.**

**A complexity form of Conjecture 4.1 (proved equivalence).** Let `O_k = ♮^k cone(RP²)` and let `c_s(O_k)` be the least
number of vertices of a contractible special polyhedron P with `O(P) ≅ O_k`. For such P, `tw(P) = k` (one twisted cell
per cone point) and P has `V + 1 ≥ tw = k` cells, so `V ≥ k − 1`, with equality iff every cell is twisted. By
round-36-orbifold Theorem 1.3′ (P free ⇔ `O(P) ≅ ♮^{tw} cone(RP²)`), **Conjecture 4.1 is equivalent to
`c_s(O_k) ≥ k` for every k ≥ 2**: the standard orbifold with k cone points has no special spine with only `k − 1`
vertices. Round 40's complete all-twisted census (V ≤ 5, all non-free) gives `c_s(O_k) ≥ k` for `k ≤ 6` (computed). A
lower bound for the complexity of `O_k`, or of the handlebody `H_{k−1}` among special spines with an involution of the
type of §3.3 (2(k − 1) vertices), would prove the conjecture; no such bound is known to us.

## 4. Discussion

* **Cap growth.** X\* (V = 5) dissolved at cap 7 = V + 2. C4 does not dissolve at its V + 2 (cap 11): its island grows
  by a factor 110 and its floor (least greedy residual 20) does not move. Nor does R107 at its V + 2 (cap 13): its
  component grows by a factor 674 to 17.85 million classes, and its floor (23) does not move. The V + 3 caps (C4: about
  2 × 10⁸ classes; R107: probably beyond 10⁹) need external-memory search. These are bounds, not separations: a component that is
  non-free at cap c can still contain a free class at a higher cap, and greedy residual 0 is only sufficient for
  freeness.
* **The double cover.** Theorems 2.1–2.2 identify the structure behind Round 41's squares exactly: a strongly positive
  amphicheiral knot in a homology sphere (for `T = 0`). But the knot is attached to a `tw = 2` member, not to the
  3-deformation class: C4's island already realises five F-types, B³'s class seven, and three of them are shared. T
  preserves the knot and twist-preserving L̃ moves preserved it in every tested case, so the knot can only change
  through classes with `tw ≠ 2` (N moves, L̃ with `Δtw = 2`), where it is not defined. An invariant built on it would
  need a rule for those passages, i.e. for how `O(P)` changes when a cone point is created or removed; this is the
  open problem in a new language, not a solution.
* **R107 versus C4.** Before this round R107's `tw = 2` members had shown one type (A₅ count 1,816, A = 0) on every
  sample, while C4's island was known to vary; a rigid type on R107's whole class would have separated R107 from B³.
  §1.3 removes this lead: R107small's cap-13 component has `tw = 2` classes of at least eight types (eight A₅ counts,
  seven F-types), four of them already at V = 11, and some match B³'s type 1,696 in both invariants. Both
  candidates now look like B³'s class: the `tw = 2` type varies inside one component, so none of these invariants of a
  single member is constant on the class, and a separation would need a statement about all `tw = 2` members
  (computed on the samples; the T-invariant King normal form, finer than all of these, was compared for C4 only).
* **Conjecture 4.1.** Index-2 subgroups cannot see non-freeness over F₂ (Theorem 2.1(4)); the observed certificates
  are odd-prime or non-abelian. The complexity form `c_s(♮^k cone(RP²)) ≥ k` (§3.3) is the cleanest statement of what
  is missing.

## 5. Reproduction

All runs: `bash experiments/round42_stable_runs.sh S PART` with an absolute scratch directory S (this round:
`/tmp/claude-0/s/481689775154/scratchpad/stable42`). Parts:
* `build` — builds `capbfs42` (and Round 35's `mm35` for the second check), copies the input spines, and runs the
  validations of §1.1 (C4 cap 10 with its `tw = 2` dump; X\* caps 6 and 7).
* `q1c4` — §1.2: C4's cap-11 component (656 s here) and the `mm35` second check (200 s).
* `q1r107` — §1.3: R107small's cap-13 component (3,733 s) with the membership check of the R107 walk, the cap-12
  validation, A₅ counts of its `tw = 2` classes (all with V ≤ 12, every 20th with V = 13), their independent recount,
  the modules per count, and King's normal forms of the (1,696, Φ₁₀) classes (needs parts `q2` and `q2g` first).
* `q1walk` — the union of the cap-13 components of the 1,318 walk members (all with V = 13) outside R107small's
  (prepared, **not run** this round for lack of time; §1.3).
* `q2` — §2.3: Alexander modules (controls, cores, B³'s nine types, R107 walk members, C4's `tw = 2` classes at caps
  10 and 11, R107's at cap 13) and A₅ counts per F-type; `q2l` — §2.4: twist-preserving L̃ moves; `q2g` — §2.3: GAP
  quotients and King normal forms of C4's Φ₆ classes against B³'s types 1,456 and 1,696.
* `q3` — §2.1, §3.2: `dim H₁(ker φ; F_p)` for all-twisted classes.

Outputs used in this report: `results/round42_stable_q1.txt` (summaries of every capbfs run, the `mm35` check, the
validations, R107's A₅ counts), `results/round42_stable_q2.txt` (every module line, the King normal forms), `results/round42_stable_q3.txt` (homology tables),
`results/round42_stable_c4c11_tw2.lt.gz` (C4's 8,268 `tw = 2` classes at cap 11 with residuals),
`results/round42_stable_r107c13_tw2.lt.gz` (R107small's 65,957 `tw = 2` classes at cap 13 with residuals, BFS order).

## 6. Files

* `research/round-42-stable.md` (this report).
* `experiments/round42_stable_capbfs.cpp` — compact exhaustive cap-c BFS with untwisted / residual-0 hit test, paths,
  dumps, membership check (`--check`).
* `experiments/round42_stable_alexmod.py` — Alexander module of `ker w → ℤ` over `ℚ[t]` (Smith normal form), pairing
  test, minors check, controls.
* `experiments/round42_stable_h1cover.py` — `dim H₁(ker φ; F_p)` for all index-2 subgroups versus the free prediction.
* `experiments/round42_stable_a5check.py` — independent recount of `|Hom(Γ, A₅)|` (pure Python backtracking).
* `experiments/round42_stable_runs.sh` — the job chain (§5).
* `results/round42_stable_q1.txt`, `results/round42_stable_q2.txt`, `results/round42_stable_q3.txt`,
  `results/round42_stable_c4c11_tw2.lt.gz`, `results/round42_stable_r107c13_tw2.lt.gz`.
* No certificate files (no hit was found, so there is nothing to certify) and no Lean file (the new theorems use
  Smith theory, duality and the Blanchfield pairing, which are not available in the project's Lean library).

## 7. Leads for Round 43

1. **V + 3 by external-memory search.** C4 at cap 12 (about 2 × 10⁸ classes) is the next test of decisive question
   1; R107 at cap 14 (growth 674 at the last step, so probably beyond 10⁹) is harder. `capbfs`'s packed codes
   (`1 + 6V` bytes) make a disk-based breadth-first search for C4 (sorted frontier files, delayed duplicate
   detection, 15–25 GB of disk) feasible in a few CPU hours; residuals only for `tw ≤ 3`.
2. **Type-changing passages and meetings with B³'s types.** R107's single `tw = 2` type is gone (§1.3): both candidates
   now show several `tw = 2` types per component, and C4's island contains classes indistinguishable from B³'s type
   1,456 by every group invariant tested (§2.3). Two concrete tasks: (a) a bidirectional search at cap ≥ 12 between
   those C4 classes and B³'s type-1,456 classes (they are not connected at cap 11, since C4's cap-11 component has no
   untwisted class); a meeting would remove C4; (b) extract (from `capbfs`'s parent pointers) the shortest move paths
   in R107small's cap-13 component from a 1,816-type `tw = 2` class to the other types (above all the (1,696, Φ₁₀)
   classes, which match B³'s type 1,696 in A₅ count and module but not in King's normal form; the same meeting
   search applies to them), and
   describe the passage `tw = 2 → (N or L̃) → … → tw = 2` locally (Proposition 2.1 of round-36-orbifold): a rule for how
   the type changes is what an invariant of the class, rather than of a member, would have to control.
3. **Conjecture 4.1 as a complexity bound.** Prove `c_s(♮^k cone(RP²)) ≥ k` (§3.3), e.g. from the m = 1 branched
   covers (where most observed certificates live, §3.2: the double cover branched at one cone point has, in the free
   case, `ker φ ≅ (ℤ/2)^{*2(k−1)}`, so odd torsion in `H₁(P_φ)` certifies) or from a lower bound for special spines of
   `H_{k−1}` with the involution of §3.3; and run the V = 6 all-twisted census (6–12 CPU hours) as a dedicated job.
