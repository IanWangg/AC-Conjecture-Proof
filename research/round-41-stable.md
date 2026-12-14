# Round 41 — `stable` track: every contractible special polyhedron with at most five vertices 3-deforms to a point; R107's `tw = 2` type is not an invariant; Conjecture 4.1 through V = 5 and on 1,233 classes with V = 6

**No disproof is claimed.** Nothing here separates a candidate from B³ in the stable (3-deformation) sense, and
nothing eliminates a candidate.

**Summary.**

* **Q1, the 2,379 contractible V = 5 classes outside B³'s cap-6 component (§1; computed, certificates checked by
  independent Python code).** They are listed here for the first time (census minus a V ≤ 5 dump of B³'s cap-6
  BFS). **Every one of them 3-deforms to a point**: 197 are untwisted (spines of B³), 2,148 have a free orbifold group
  (freeness certificates), and the other 34 are certified non-free but are one N move (33 classes, cap 6) or six moves
  (one class, X\*, only at cap 7) away from a free class (move paths confirmed step by step in both directions). With
  Round 40's census this gives:

  > **Every contractible special polyhedron with at most 5 vertices 3-deforms to a point** (computed; modulo the
  > external theorems behind round-36-orbifold Theorem 1.3′ and Perelman). So no new stable-AC candidate exists among
  > special polyhedra with V ≤ 5.

  X\* (V = 5, `tw = 5`) is the smallest known class where the cap matters: its whole cap-6 component has 17 classes,
  all certified non-free, and none untwisted. The 2,379 classes fall into 1,802 small cap-6 components
  (4–441 classes each).
* **Q2, R107's `Γ₂` and the moves (§2; computed, with proved parts).**
  * `Γ₂` has a 3-generator presentation with relators of lengths 8, 10 and 11. Its subgroups of index ≤ 4 have exactly
    the abelianisations of `ℤ/2 * ℤ/2`. It has 13 / 6 / 15 / 20 / 0 / 59 epimorphism classes (up to automorphisms of the
    target) onto A₅, PSL(2,7), A₆, PSL(2,8), PSL(2,11), PSL(2,13).
  * Its orientation double cover `π₁(P̃) = ker w` has `H₁ = ℤ` and Alexander polynomial **Δ₁ = 1**, on the core and on
    12 random walk members. Python Fox calculus, with GAP agreeing at `t = −1` for all 11 types below.
  * **The A₅ count is not a 3-deformation invariant, so 1,816 does not separate R107 from B³.** B³'s cap-6 component
    alone has `tw = 2` members of **nine types** `(|Hom(Γ, A₅)|, Δ₁)`, from (256, 1) (free) to (2,296, Φ₁₅²). Every Δ₁
    found is a perfect square.
  * Moves: T preserves Γ. N always changes the twist by an odd number (proved). The twist-preserving L̃ moves kept the
    A₅ count in 115 of 115 tests.
  * R107's type (1,816, 1) and C4's (2,056, Φ₁₀²) do not occur among the 238,176 `tw = 2` members of B³'s cap-6
    component. This is a bound, not a separation.
* **Q3, Conjecture 4.1 and V = 6 (§3).**
  * **Conjecture 4.1 holds for V ≤ 5** (computed). The census's all-twisted contractible classes are exactly B³'s, and
    Rounds 38–39 certified those non-free.
  * Proved: a handle description of the double cover, `M̃(P) = H_{2k−1} ∪ k` two-handles along ι-invariant curves.
    Freeness is the question whether these curves form a primitive set (Gordon's criterion, external). The homological
    part of primitivity always holds.
  * Computed: an all-twisted enumerator (a closed-face cut and a search partition). It reproduces the census exactly
    for V ≤ 5. Two V = 6 runs, one a complete 2% sample of the search tree, found **1,233 all-twisted contractible
    V = 6 classes, all certified non-free**.
  * **370 of these 1,233 lie outside B³'s cap-6 component**; each reaches a free class at cap 7 (certificates). So none
    is a candidate.
  * The full V = 6 census (about 1.5–3 × 10¹⁰ search nodes) was not run. Conjecture 4.1 is **open**.

Labels: **Lean**, **proved**, **computed** (command + independent second check), **conjectured**, **heuristic**,
**external**, **open**. Scratch directory `S=/tmp/claude-0/s/481689775154/scratchpad/stable41` (everything there can
be regenerated, §5). Notation as in [round-40-stable](round-40-stable.md): P a special polyhedron with V vertices and
`V + 1` cells (when `χ = 1`), `tw` twisted cells, `Γ(P) = ⟨non-tree edges | untwisted cell words, (twisted cell
words)²⟩`, "free" means `Γ ≅ (ℤ/2)^{*tw}`, `w: Γ → ℤ/2` the orientation character, P̃ the double cover of P branched at the centres of the twisted cells and `M̃(P)` its thickening, the orientation double cover of the orbifold `O(P)` (`ker w = π₁(P̃) = π₁(M̃(P))`). B³'s cap-c
component is the component of Bing's house among special polyhedra with ≤ c vertices under T^{±1}, N^{±1}.

## 1. The contractible V = 5 classes outside B³'s cap-6 component (Q1)

### 1.1 The list (computed)

`resid39 bfs b3.txt Bing 6 T,Tinv,N,Ninv` (Round 39's BFS, rerun here; dump of every class with V ≤ 5) gives exactly
Round 39's table (1,795,452 classes, the same counts and residual-0 counts for every (V, tw)). Its classes with
V = 5 are 109,080 canonical codes. All of them occur in Round 40's census (`enum_v5.txt`, 111,459 contractible
classes after removing line 111,460, the spine of the Poincaré sphere). The difference is **2,379 classes**
(`tw` 0: 197, 1: 582, 2: 783, 3: 586, 4: 208, 5: 23, 6: 0), exactly Round 40's counts by twist. The same dump
confirms Round 40's V ≤ 4 statement directly: the 4,934 census codes with V ≤ 4 and the V ≤ 4 codes of the
component are the same set (symmetric difference 0). List: `results/round41_stable_q1_outside.lt.gz`.

### 1.2 Every one of them 3-deforms to a point (computed, certificates)

Moves T^{±1}, N^{±1} (and L̃^{±1}) are 3-deformations, so a class 3-deforms to a point as soon as one member of its
3-deformation class is:
* **untwisted**: its thickening is a contractible 3-manifold, a ball (Perelman), so `P ↗ B³ ↘ pt`;
* or **free**: then `P ↗ O(P) ↘ pt` (round-36-orbifold Theorem 1.3′, Corollary 1.4).

The pipeline:
1. **Residual.** The greedy residual (`resid39 resid`) of the 2,182 twisted outsiders is 0 for 2,148 of them
   (`tw` 1: 582/582, 2: 778/783, 3: 574/586, 4: 196/208, 5: 18/23).
2. **Freeness certificates.** The Python prover (`round38_stable_freeproof.py --budget 30`) proves all 2,148 free,
   in 3 s in all.
3. **Non-free classes.** The other 34 are all certified non-free by the battery (`exact37 test --kv4 8 --ka5 0
   --ks4 6 --k3 9`, all at index 2).
4. **Move paths.** For each of the 34, `round41_stable_reach.cpp` searches breadth-first for the nearest untwisted or
   residual-0 class and writes the shortest path.
   * At cap 6, **33 of the 34 reach a free class by a single N move** (V 5 → 6).
   * The 34th, X\*, does not (§1.3). At cap 7 it reaches a free class (V, tw) = (7, 3) in six moves:
     `T T Tinv T Ninv N`.
   * The prover certifies all 34 end classes free.

| outsiders | untwisted | free (FREECERT) | non-free (battery), path to a free class |
|---|---|---|---|
| 2,379 | 197 | 2,148 | 34: 33 one N move at cap 6, 1 (X\*) six moves at cap 7 |

**Checks (computed, independent code).** `experiments/round41_stable_q1check.py` reads a manifest with one line per
outsider (UNTW, FREE or PATH):
* UNTW: it recomputes "untwisted" with Round 25's `Poly`, χ = 1 with Round 27's `SP`, and π₁ = 1 by Tietze.
* FREE: it replays the FREECERT with `round38_stable_freecheck.check`.
* PATH: it confirms every step of the path in both directions with Round 25/32's Python moves and canonical form, as
  `round33_stable_pathverify.py` does. It validates every polyhedron on the way (χ = 1, `H_* = 0`), matches the
  start code with the outsider and the end code with an accepted FREECERT.

Result on the packaged files: **2,379 of 2,379 lines accepted** (UNTW 197, FREE 2,148, PATH 34; 2,182 of 2,182
FREECERTs accepted). The negative control accepts 0 lines: certificates lose their first step, paths their last
step, and UNTW lines are tested on the next twisted class. `round38_stable_freecheck.py` accepts 2,182/2,182 (0
under `--negctl`); `round37_stable_certcheck.py` accepts the 51 non-freeness certificates (the 34 and X\*'s
component, below), 0 under `--negctl`.

> **Theorem (computed, certificates; modulo Perelman and the external inputs of Theorem 1.3′).** Every contractible
> special polyhedron with at most 5 vertices 3-deforms to a point.
> * For V ≤ 4, and for 109,080 of the 111,459 classes with V = 5: membership in B³'s cap-6 component (BFS,
>   reproduced: Rounds 39 and 41 give identical tables).
> * For the other 2,379: the certificates above.
>
> In particular every balanced presentation of the trivial group whose presentation complex 3-deforms to a special
> polyhedron with ≤ 5 vertices is stably AC-trivial (Wright), and there is **no stable-AC candidate with V ≤ 5**.

This answers decisive question 1: no class stays separate, so no new candidate.

### 1.3 X\*: the cap matters at V = 5 (computed)

X\* is the outsider with code `5 4 1 4 1 4 1 5 0 8 1 8 1 1 0 1 2 3 …` (`results/round41_stable_q1.txt`), with
V = 5 and `tw = 5`. Its one untwisted cell has the word `x₂⁻¹x₅⁻¹` in the non-tree edges, so one Tietze step (`x₂ = x₅⁻¹`) gives
`Γ(X*) = ⟨x₁, x₃, x₄, x₅, x₆ | (x₁x₅⁻¹x₆x₄⁻¹x₃x₁)², (x₃x₅)², x₆², (x₄x₁⁻¹)², (x₅x₄⁻¹x₅x₆⁻¹x₃⁻¹)²⟩`, residual 19.
* **Its cap-6 component has only 17 classes**: (V, tw) = (5, 5): 1, (6, 4): 9, (6, 5): 7. This is the same with L̃
  moves added, and was checked by two engines (`reach41 comp`, `mm35 search`).
* All 17 are certified non-free (index 2; 17 accepted certificates) and none is untwisted. So at cap 6 X\* is an
  island with no witness of triviality.
* At cap 7 the six-move path above leaves the island.

Among the outsiders' cap-6 components (`reach41 comp`, 1,802 components, 47,658 classes, sizes 4–441, median 21,
`results/round41_stable_q1_comp6.txt.gz`), X\*'s is the only one without a residual-0 class. 160 of them contain
untwisted classes. So at cap 6, the contractible classes with V = 5 lie in one giant component (B³'s, 1,795,452
classes) and in 1,802 small islands that are separate from it. 1,801 islands contain a free member; X\*'s contains
none and reaches a free class only at cap 7. **Heuristic:** this is the candidates' plateau picture at a smaller
scale.

## 2. R107's `Γ₂`, the Alexander polynomial of the double cover, and the moves (Q2)

### 2.1 `Γ₂` (computed)

The R107 floor core of round-40-stable §5,
`Γ₂ = ⟨a, b, c | b a b⁻¹ c⁻¹ a c a⁻¹ c⁻¹ a⁻¹ c a, (c⁻² a c b⁻¹)², (c⁻¹ b c a)²⟩`, which every sampled `tw = 2`
member presents, was studied in GAP (`q2/g2.g`).
* `Γ₂^{ab} = (ℤ/2)²`. TzGoGo keeps 3 generators and relators of lengths 8, 10, 11 (the two roots squared and the
  untwisted relator).
* `Γ₂` has 28 conjugacy classes of subgroups of index ≤ 5.
  * The 8 of index ≤ 4 have exactly the indices and abelianisations of the 8 of `ℤ/2 * ℤ/2 = D_∞`: `(ℤ/2)²` six
    times, and `ℤ` at index 2 (`ker w`) and index 4. This is why the battery sees nothing below A₅.
  * At index 5, `D_∞` has one class (`(ℤ/2)²`) and `Γ₂` has 20, with abelianisations `(ℤ/2)²`, `(ℤ/2)⁴`,
    `(ℤ/2)⁵`, `(ℤ/2)⁴ ⊕ ℤ/3`, `(ℤ/2)⁴ ⊕ ℤ/15`, `(ℤ/2)² ⊕ ℤ/15`, `ℤ ⊕ (ℤ/2)²`, `ℤ ⊕ (ℤ/2)² ⊕ ℤ/3` and
    `ℤ ⊕ (ℤ/2)⁴`.
* Epimorphism classes up to automorphisms of the target (GAP `GQuotients`):

| group | A₅ | PSL(2,7) | A₆ | PSL(2,8) | PSL(2,11) | PSL(2,13) | S₅ | PSL(2,7):2 |
|---|---|---|---|---|---|---|---|---|
| `Γ₂` (R107) | 13 | 6 | 15 | 20 | 0 | 59 | 6 | 32 |
| C4's core | 13 | 2 | 15 | 2 | 30 | 7 | | |
| `D_∞` (free) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

(13 = 26/2: the 26 A₅-conjugacy classes of round-40-stable §4 up to the outer automorphism.)

### 2.2 Another invariant: the Alexander polynomial of `ker w` (computed)

For contractible P with `tw = 2`, `χ(P̃) = 0` and `M̃(P)` is a compact orientable 3-manifold with an
orientation-reversing involution ι with two fixed points; free ⇔ `M̃ ≅` solid torus. When `H₁(ker w) = ℤ`, the first
elementary ideal of the Alexander module of `ker w` has a gcd `Δ₁(t)`, an invariant of the group `ker w`.
`experiments/round41_stable_alexander.py` computes it:
1. Tietze eliminations;
2. w from `w(U) = 0`, `w(W) = 1`;
3. Reidemeister–Schreier for `ker w`;
4. the Smith form for `H₁`;
5. Fox calculus, with rows normalised by powers of t, and the gcd of the `(n−1)`-minors in `ℤ[t]`.

Controls (`round41_stable_alexander.py controls`): `(knot group) × ℤ/2` with `w` on the ℤ/2 factor, so that
`ker w` is the knot group, gives `t² − t + 1` for the trefoil and `t² − 3t + 1` for the figure-eight, in two
generator orders each. `D_∞` gives 1.

* **R107:** core: `H₁(ker w) = ℤ`, **Δ₁ = 1**. 12 random members of R107's walk (seed 41; V = 11–15; Tietze leaves
  3–4 generators) all give `H₁ = ℤ`, Δ₁ = 1.
* **C4:** core: `Δ₁ = (t⁴ − t³ + t² − t + 1)² = Φ₁₀²`.

### 2.3 The A₅ count is not a 3-deformation invariant: nine `tw = 2` types inside B³'s class (computed)

`resid39 bfs … --dumplo 2 --dumphi 2` lists the 238,176 `tw = 2` classes of B³'s cap-6 component. 226,586 of them
have residual 0, so they are free, with `|Hom(Γ, A₅)| = 256 = 16²`. For the other 11,590, `a5_40t --countonly 1
--tietze 1` gives the count, and `round41_stable_alexander.py` gives Δ₁ on 4 random V = 6 classes of each count (36
classes, all `H₁(ker w) = ℤ`):

| `|Hom(Γ, A₅)|` | classes (residual > 0) | Δ₁ (all 4 samples agree) | epimorphism classes onto A₅, PSL(2,7), A₆, PSL(2,8), PSL(2,11), PSL(2,13) (one sample) |
|---|---|---|---|
| 256 | 1,232 | 1 | 0, 0, 0, 0, 0, 0 |
| 496 | 6 | 1 | 2, 3, 0, 6, 3, 8 |
| 616 | 1,057 | 1 | 3, 2, 1, 2, 0, 7 |
| 856 | 41 | `(2t² − 3t + 2)²` | 5, 3, 8, 15, 27, 16 |
| 1,096 | 165 | `(t² − 3t + 1)²` | 5, 8, 14, 18, 12, 58 |
| 1,216 | 37 | `(t⁴ − t² + 1)² = Φ₁₂²` | 8, 4, 4, 16, 6, 46 |
| 1,456 | 7,824 | `(t² − t + 1)²` | 9, 0, 0, 18, 0, 54 |
| 1,696 | 1,127 | `(t⁴ − t³ + t² − t + 1)² = Φ₁₀²` | 10, 0, 15, 0, 30, 0 |
| 2,296 | 101 | `Φ₁₅²` | 17, 0, 30, 0, 70, 0 |
| *R107* (walk) | – | 1 | 13, 6, 15, 20, 0, 59 |
| *C4* (core) | – | Φ₁₀² | 13, 2, 15, 2, 30, 7 |

Second checks:
* **Counts.** The Python enumeration `round40_stable_corecount.py` on the Tietze-reduced presentation of one class per
  count reproduces all 9 counts.
* **Δ₁ at `t = −1`, by GAP.** For each of the 11 types (one class each), GAP computes `H₁(Γ′)` of the derived
  subgroup (index 4; `Γ′` is the index-2 subgroup of `ker w` over which `φ` is even). Since `t − 1` acts invertibly
  on the Alexander module A, `H₁(Γ′) = ℤ ⊕ A/(t + 1)A`. Its torsion has order `|Δ₁(−1)|` when A has a square
  presentation matrix, as knot modules do.
  * GAP gives `ℤ` for R107, 256, 496, 616, 1,216 and 2,296 (prediction `|Δ₁(−1)| = 1`).
  * It gives `ℤ ⊕ (ℤ/3)²` for 1,456 (prediction 9), `ℤ ⊕ (ℤ/7)²` for 856 (prediction 49), and `ℤ ⊕ (ℤ/5)²` for
    1,096, 1,696 and C4 (prediction 25).
  * So all 11 agree, with GAP's own Reidemeister–Schreier, independently of the Python Fox calculus.
  * The groups are `(ℤ/p)²`, not `ℤ/p²`. This is consistent with the module itself being a square `A₀ ⊕ A₀`, not
    only its order.
* **Coverage.** B³'s classes with V ≤ 5 show 8 of the 9 types (no 496). The Δ₁ of 3 classes of each of these 8 types
  agrees with the table.

Consequences:
1. **Decisive question 2 is answered: `|Hom(Γ, A₅)|` is not invariant under the moves inside a 3-deformation
   class** (computed). All these classes lie in B³'s component, connected by T^{±1}, N^{±1} moves through polyhedra
   with ≤ 6 vertices, and their counts take nine values at `tw = 2` alone. So the count 1,816, the 26-class A₅
   profile, and even the isomorphism type of `Γ` of a `tw = 2` member do not separate R107 from the trivial class.
   The same holds for Δ₁. The normalised count `|Hom|/16^{tw}` is not invariant either (it is 1 on free members
   and > 1 on the others).
2. **Bound (computed):** R107's type (1,816, Δ₁ = 1) and C4's (2,056, Φ₁₀²) do not occur among the 238,176 `tw = 2`
   members of B³'s cap-6 component. B³'s Δ₁ = 1 types there have counts 256, 496, 616, and its Φ₁₀² type has count
   1,696. This says nothing about larger caps.
3. **Observation and heuristic reading.**
   * Every Δ₁ computed is a perfect square `f(t)²`: 74 classes of 11 types, namely the two cores, 12 R107 walk
     members, and 24 + 36 B³ classes.
   * The f's are Alexander polynomials of knots: 1, `3₁`, `4₁`, `5₁ = T(2,5)` (`Φ₁₀`), `5₂`, `T(3,5)` (`Φ₁₅`), and
     `Φ₁₂ = t⁴ − t² + 1`, e.g. the (2,1)-cable of `3₁`. With these K, the GAP groups are exactly `H₁(Σ₂(K))²` (`Σ₂` the
     branched double cover), as for `K # K*`.
   * For knots, square Alexander polynomials are Hartley–Kawauchi's theorem [external, as recalled: R. Hartley and
     A. Kawauchi, *Polynomials of amphicheiral knots*, Math. Ann. 243 (1979); to be checked]: a strongly positive
     amphicheiral knot (an orientation-reversing involution of S³ with two fixed points off the knot) has square
     Alexander polynomial.
   * The natural reading (**heuristic**, not proved): `M̃(P)` for `tw = 2` behaves like the exterior of such a knot,
     e.g. `K # K*`. Then `O(P)` would be a knot complement in `S³/(−id) = ΣRP²`, and the free case is the unknot.
   * B³'s class then contains the "knots" 3₁#3₁\*, 4₁#4₁\*, 5₁#5₁\*, 5₂#5₂\*, …, and R107's `tw = 2` members look like
     one knot of this kind with Δ = 1.
   * Every `K # K*` is ribbon, and B³'s class realises several of them, so nothing in this reading points to an
     obstruction.

### 2.4 How the moves act (proved / computed)

* **T** preserves Γ (round-35-stable).
* **N changes the twist by an odd number** (**proved**). By round-36-orbifold Prop. 2.1(a), N flips exactly the cells
  with an odd number of corners at v and adds one twisted bigon. Since `Σ_f c_v(f) = 6`, the number of flipped cells
  is even. So `Δtw = 1 + Σ(±1)` over an even number of terms, which is odd.
  * Hence `tw = 2 → tw = 2` needs at least two N moves.
  * From 4 R107 `tw = 2` members every N move gives `tw` 5, 7 or 9 (30, 78, 57 moves; never 3).
* **L̃** changes the twist by 0 or 2.
  * The 44 twist-preserving L̃ moves from these 4 members all give `tw = 2` classes with count 1,816.
  * The 71 twist-preserving L̃ moves from 16 B³ classes (2 of each of 8 types) all keep the count, for every type.
  * So the count changed in 0 of 115 such moves (computed). **Conjectured:** a twist-preserving L̃ move preserves Γ
    (the new involution y should take over the role of the twisted root of the flipped cell through corner c).
* Hence at fixed `tw = 2`, Γ changes only along paths that leave `tw = 2` (through N, or through L̃ with `Δtw = 2`).
  This is consistent with R107's walk showing one `tw = 2` type in 500 of 500 samples, and with B³'s class showing
  nine.

**Answer to decisive question 2.**
* `Γ₂` is described in §2.1. The Alexander polynomial of its double cover is trivial, so it adds nothing.
* T preserves Γ, N changes the twist by an odd number, and twist-preserving L̃ moves preserve the A₅ count in every
  test.
* The A₅ count is **not** invariant under the moves of a 3-deformation class: B³'s class has nine `tw = 2` types. So
  it does **not** separate R107 from the trivial class.
* The remaining question is the old one: whether R107's class contains a free member.

## 3. Conjecture 4.1 and V = 6 (Q3)

**Conjecture 4.1 holds for V ≤ 5** (computed; census of Round 40, certificates of Rounds 38–39).
* The all-twisted contractible classes with V = 1, …, 5 number 0, 2, 13, 156 and 1,760 (census; §3.2 reproduces
  them).
* For V ≤ 4 they lie in B³'s cap-6 component (§1.1). At V = 5 their 1,760 codes are exactly the codes of Round 39's
  1,760 certified `(5, 6)` classes (`certificates/round39_stable_b3cap6_alltwisted_nonfree.txt.gz`; symmetric
  difference 0, checked here).
* All of them are certified non-free (Rounds 38–39).

### 3.1 A handle description of the double cover (proved; the primitivity criterion is external)

Let P be contractible and all-twisted, `k = V + 1`.
* `H(P)`, the thickening of the singular graph, is a non-orientable handlebody of genus k with `w₁ = w`. Its
  orientation double cover `H̃` is an orientable handlebody of genus `2k − 1`.
* Each orbifold 2-handle `h_f` is attached along a Möbius band `A_f`. Its preimage in `M̃(P)` is one ordinary 2-handle
  (the branched double cover of `h_f`), attached along the annulus `Ã_f` covering `A_f`, with core `c_f` (the
  connected lift of `(∂f)²`).
* So **`M̃(P) = H̃[c_1, …, c_k]`**: `H_{2k−1}` with k 2-handles along disjoint ι-invariant curves, on each of which ι
  is a half-turn. For untwisted cells there would be two 2-handles, along the two lifts of `∂f`.
* By Proposition 2.1 of round-40-stable, Γ free ⇔ `M̃(P) ≅ H_{k−1}` ⇔ `H̃[c_1, …, c_k]` is a handlebody.
* By Gordon's theorem [external: C. McA. Gordon, *On primitive sets of loops in the boundary of a handlebody*, Topology
  Appl. 27 (1987); the multi-curve form should be checked against the paper], this holds iff `{c_i}` is a primitive
  set: there are disjoint meridian discs `D_i` with `|c_i ∩ D_j| = δ_ij`.

**The homological shadow of primitivity always holds** (proved). As a ℤ[ι]-module,
`H₁(H̃) ≅ ℤ[ℤ/2]^{k−1} ⊕ ℤ` (choose a basis of `π₁ H(P) = F_k` with `w(x₁) = 1`, `w(x_j) = 0` for j ≥ 2). The classes
`[c_i] = tr[∂f_i]` (transfer) form a basis of the invariant part `(1 + ι)ℤ[ℤ/2]^{k−1} ⊕ ℤ`, because the exponent
matrix is unimodular. This part is a direct summand of rank k. So any proof of Conjecture 4.1 must use the geometry
of the curves `c_i` and the involution, not their homology classes, consistent with Rounds 39–40. If `{c_i}` is
primitive with discs `D_i`, then `{ι D_i}` is another primitive system (ι preserves every `c_i`). Since ι is free on
`H̃`, no `D_i` is ι-invariant (Brouwer). These are the constraints a counterexample would have to meet. No
contradiction was derived; **Conjecture 4.1 is open.**

### 3.2 The all-twisted enumerator and a sample of the V = 6 census (computed)

`experiments/round41_stable_enumtw.cpp` is Round 40's orderly enumerator, with unchanged generation, canonicity test,
face tracing, presentation and Tietze test, plus a cut. At every node, every corner cycle all of whose half-edges are
paired is a face of every completion, since gluings are never changed. If such a closed face is untwisted, or more
than V + 1 faces are closed, no completion is all-twisted with χ = 1, and the node is cut. The output is exactly
Round 40's output restricted to `tw = V + 1`.

**Validation (computed).**
* For V = 1–5 the codes are identical to Round 40's census restricted to `tw = V + 1`: 0, 2, 13, 156 and 1,760
  classes, symmetric difference 0 each. At V = 5 the status letters also agree (1,759 contractible by Tietze, 1
  undecided, which Round 40 decided by GAP).
* For V ≤ 4, the outputs with and without the cut (`--cut 0`) are identical.

| V | nodes without the cut | nodes with the cut | all-twisted, `|det| = 1` | time with the cut |
|---|---|---|---|---|
| 3 | 65,123 | 28,758 | 13 | 0.0 s |
| 4 | 3,905,204 | 1,420,829 | 156 | 2.3 s |
| 5 | 334,628,199 (Round 40, 507 s) | 117,074,472 | 1,760 | 263 s |

The cut saves only a factor of about 2.3–2.9 in nodes (1.9 in time at V = 5). A closed face is detected only once
all of its edges are glued, which in BFS-code order happens late.

**Partitioning (computed).** The new option `--part R K Q` explores only the subtrees below the search nodes at
position Q whose index (in search order) is R mod K. Every complete structure has exactly one ancestor at position Q,
and the canonicity test and the cut depend only on the node, so the K parts partition the output. This was checked at
V = 4, where the three parts of K = 3 reproduce the full output for Q = 4, 8 and 12.

**Two V = 6 runs.**
* **(A)** Parts 0–9 of K = 500 at position Q = 10 (550,016 nodes there), all **complete**: 11,010 subtrees (2.0%), 2.99 × 10⁸ nodes, 7 minutes in all (28–103 s per part), 240 lines (235 contractible by Tietze, 5 undecided).
* **(B)** Part 0 of 12 at position 8 (135,930 nodes there), **stopped after 30 minutes**: 1.15 × 10⁹ nodes, 1,000 lines (992 contractible by Tietze, 8 undecided). The program's progress counters, read from the running process just before the stop, show that 1,211 of the part's 11,328 subtrees (those with index < 14,532) are complete.

**Results on the union, 1,233 distinct contractible classes (computed, certificates).**
* **Contractible.** The union has 1,234 distinct lines (6 are common to A and B). Of the 13 undecided ones, GAP proves 12 trivial (`round40_stable_census_gap.py`). The thirteenth has `H₁ = 0` but `|π₁| = 120` and is excluded: it is not contractible.
* **Non-free.** Their greedy residuals are 12–26 (median 20); none is 0. **All 1,233 are certified non-free** by the battery
  (`--ks4 7`; index 2: 1,054, index 3: 174, index 4: 5). `round37_stable_certcheck.py` accepts 1,233 of 1,233, and 0 under `--negctl`. Conjecture 4.1 holds
  for all of them.
* **In B³'s component.** 863 of them are in B³'s cap-6 component: their codes are among the codes of Round 39's
  17,637 certified `(6, 7)` classes.
* **Outside B³'s component.** The other **370** are outside it, so at V = 6 the classes outside B³'s cap-6
  component include all-twisted ones.
  * `reach41 reach … 7` finds for each of them a path at cap 7 to a free class (lengths 1–9: 112 of length 1, 45 of length 2, 165 of length 3, the rest longer; end classes with `tw` 2–6. The prover failed on 2 end classes (`tw` 4). For their 2 start classes, the move order `Ninv,N,Tinv,T` gives other paths of length 3, to free `tw = 5` classes).
  * The prover gives FREECERTs for all 355 end classes of the final paths.
  * `round41_stable_q1check.py` accepts all 370 PATH lines, and 0 under `--negctl`.

So **every all-twisted contractible V = 6 class found is non-free and 3-deforms to a point** (computed,
certificates). There is no candidate and no counterexample to Conjecture 4.1 among them.

**Extrapolation (heuristic).**
* **Search size.** Run (A) is a complete 2% of the subtrees at position 10, which suggests about 1.5 × 10¹⁰ nodes.
  But run (B)'s first 11% of one residue class already has 1.15 × 10⁹. Together they point to 1.5–3 × 10¹⁰ nodes for
  the full V = 6 search, 6–12 hours on one core at this machine's load.
* **Number of classes.** The count is too heavy-tailed to extrapolate directly: 240 × 50 = 12,000, but B³'s component
  alone has 17,637 all-twisted V = 6 classes. In both runs about 30% of the classes found are outside B³'s cap-6
  component (A: 74 of 240, B: 298 of 999). That suggests about 25,000 all-twisted contractible V = 6 classes in all.

**What a full census needs.** An edge-class union–find with orientation parity (as in Regina-type census algorithms),
so that a closing identification is seen at the moment of the gluing, plus a stronger bound than "at most V + 1
closed faces". Alternatively, the remaining 490 parts of run (A), 30–100 s each on one core but heavy-tailed, can run in parallel.

## 4. Discussion

* **Q1 closes the smallest open case of the stable question for special polyhedra.**
  * Through five vertices, every contractible special polyhedron is stably trivial, each by an explicit and checked
    reason.
  * The obstruction-free picture at cap 6 (1,802 islands, one of them, X\*, with no free member at all) shows how a
    bounded search can produce a false "candidate". X\* looks exactly like a miniature candidate at cap 6: non-free
    everywhere, plateau, small component. It is not one: one more vertex suffices.
  * This is the computational analogue of "no escape up to cap c" being a bound, and a warning for the candidates'
    plateaus (C4, R107, V22, E562), whose walks used caps 13–25.
* **Q2 rules out the A₅ route as stated.** Finite-quotient data of `tw = 2` members vary inside one 3-deformation
  class (nine types in B³'s class), so they can only separate if combined with a statement about *all* members, which
  is the original problem.
  * The new structural observation is the square Alexander polynomials and their knot-like values. It suggests
    studying `tw = 2` members through their double covers `M̃` as 3-manifolds with an involution: an orbifold knot
    theory in ΣRP².
  * What N and L̃ do to the "knot" `M̃` is the open question that replaces "how N acts on Γ".
* **Q3: the cap phenomenon is common at V = 6.**
  * About 30% of the all-twisted V = 6 classes found lie outside B³'s cap-6 component, and every one of them leaves it
    at cap 7, 112 by a single N move. So the islands of §1.3 are typical one vertex up.
  * Every all-twisted contractible class that has been decided is non-free, certified at index ≤ 4. These are all of
    them for V ≤ 5, Round 39's 17,637 at `(6, 7)`, and the 1,233 at V = 6 found here.
  * None has residual 0, including Round 39's 755 at `(7, 8)`, which are undecided.
  * Conjecture 4.1 therefore looks robust. A proof has to use the curves `c_i` of §3.1 and not only their homology.

## 5. Reproduction

```
R=/home/user/ac-conjecture-proof; S=/tmp/claude-0/s/481689775154/scratchpad/stable41
C=<Round 40 census directory with enum_v1..5.txt>       # regenerate: round40_stable_enum (round-40-stable sec. 6)
bash $R/experiments/round41_stable_runs.sh $S $C q1      # sec. 1 (BFS 5-10 min, the rest minutes)
bash $R/experiments/round41_stable_runs.sh $S $C q2      # sec. 2 (BFS 5-10 min, A5 counts 1 min, GAP and Alexander minutes;
                                                         #  writes and runs the GAP scripts q2/g2.g, q2/types.g, q2/alex2check.g)
bash $R/experiments/round41_stable_runs.sh $S $C q3      # sec. 3 (V <= 5: 5 min; V = 6: the parts of sec. 3.2, then the analysis)
# certificate checks:
T=$(mktemp -d); (cd $T && tar xzf $R/certificates/round41_stable_q1_paths.tar.gz && tar xzf $R/certificates/round41_stable_q3_v6_paths.tar.gz)
python3 -B $R/experiments/round41_stable_q1check.py $R/certificates/round41_stable_q1_manifest.txt.gz \
    $R/certificates/round41_stable_q1_free.txt.gz --base $T [--negctl]
python3 -B $R/experiments/round41_stable_q1check.py $R/certificates/round41_stable_q3_v6_manifest.txt.gz \
    $R/certificates/round41_stable_q3_v6_free.txt.gz --base $T [--negctl]
python3 -B $R/experiments/round38_stable_freecheck.py $R/certificates/round41_stable_q1_free.txt.gz [--negctl]
grep -v '^#' $R/certificates/round41_stable_q1_nonfree.txt > nf.txt; python3 -B $R/experiments/round37_stable_certcheck.py nf.txt [--negctl]
zcat $R/certificates/round41_stable_q3_v6_nonfree.txt.gz > nf6.txt; python3 -B $R/experiments/round37_stable_certcheck.py nf6.txt [--negctl]
python3 -B $R/experiments/round41_stable_alexander.py core; python3 -B $R/experiments/round41_stable_alexander.py controls
```

## 6. Files

* `experiments/round41_stable_reach.cpp`: BFS to the nearest untwisted or residual-0 class with path files (`reach`),
  cap-c components of a list of classes (`comp`), and neighbour lists by move kind (`neigh`).
* `experiments/round41_stable_q1check.py`: independent checker of a manifest of UNTW / FREE / PATH lines (with
  `--negctl`), used for Q1 and for the V = 6 classes outside B³'s component.
* `experiments/round41_stable_alexander.py`: Δ₁ of `ker w` (Tietze, w, Reidemeister–Schreier, Fox calculus), for the
  cores (`core`), the knot controls (`controls`) or lt files (`lt`).
* `experiments/round41_stable_enumtw.cpp`: the all-twisted enumerator with the closed-face cut and `--part R K Q`.
* `experiments/round41_stable_runs.sh`: the job chain (parts q1, q2, q3), with the GAP scripts.
* `results/round41_stable_q1.txt`: the BFS table, the set difference, residuals, prover, battery and reach outputs,
  X\*, the component summary. `results/round41_stable_q1_outside.lt.gz`: the 2,379 classes.
  `results/round41_stable_q1_comp6.txt.gz`: their cap-6 components.
* `results/round41_stable_q2.txt`: GAP output for `Γ₂`, the type table and the derived-subgroup check; the Alexander
  polynomials; A₅ counts of B³'s `tw = 2` classes; the L̃ and N move tests.
  `results/round41_stable_q2_b3tw2_counts.txt.gz`: the 11,590 counts with codes.
* `results/round41_stable_q3.txt`: the enumerator runs, the comparisons with Round 40, and the V = 6 runs and their
  analysis. `results/round41_stable_q3_v6.lt.gz`: the all-twisted contractible V = 6 classes found.
* Q1 certificates: `certificates/round41_stable_q1_manifest.txt.gz`, `certificates/round41_stable_q1_free.txt.gz`
  (2,182 FREECERTs), `certificates/round41_stable_q1_paths.tar.gz` (34 move paths),
  `certificates/round41_stable_q1_nonfree.txt` (51 battery certificates).
* V = 6 certificates: `certificates/round41_stable_q3_v6_nonfree.txt.gz` (battery certificates for all the classes
  found), `certificates/round41_stable_q3_v6_manifest.txt.gz`, `certificates/round41_stable_q3_v6_free.txt.gz` and
  `certificates/round41_stable_q3_v6_paths.tar.gz` (the classes outside B³'s component).

## 7. Leads for Round 42

1. **Cap growth on the candidates.** X\* shows that at V = 5 a cap of V + 1 can leave non-free islands that dissolve at
   V + 2. For the candidates' plateaus the analogous question is quantitative. From R107's and C4's `tw = 2` floor
   members, run `reach41 reach` (nearest free or untwisted class) with caps V + 2 and V + 3 around the walk's members,
   rather than long walks at a fixed cap. Any hit eliminates a candidate from the stable question, with a checkable
   certificate (FREE + PATH, §1.2).
2. **Orbifold knot theory for `tw = 2`.**
   * Prove that Δ₁(ker w) is always a square for contractible P with `tw = 2` (a Hartley–Kawauchi argument for
     `(M̃, ι)`).
   * Identify `M̃` for B³'s nine types and for R107. SnapPy is not installed, so compare `ker w` with
     `π₁(S³ − K # K*)` for small K through GAP invariants: low-index subgroups, quotients, and Alexander modules over
     `ℤ[t^{±1}]`.
   * Determine how N and L̃ change the "knot". If R107's `M̃` were, e.g., the exterior of `K # K*` for a Δ = 1 knot K,
     the question becomes whether moves can unknot it, which is closer to known 4-dimensional (ribbon) questions.
3. **Conjecture 4.1 and V = 6.**
   * Use the handle description (§3.1): show that ι-invariant curves `c_i` carrying half-turns can never form a
     primitive set, for example by an ι-equivariant version of Gordon's argument with the discs `D_i, ι D_i`.
   * Finish the V = 6 all-twisted census: the remaining 490 parts of run (A) (§3.2) in parallel, or an enumerator
     built on an edge-class union–find with orientation parity. Then run the same analysis: battery, membership in B³'s
     component, and cap-7 paths for the classes outside it.
   * Do the same for the whole V = 6 census (all twists), the V = 6 analogue of Q1.
