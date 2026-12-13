# Round 32 — `stable`: Ver₁₇⁺ and Ver₁₉⁺ on C4, a complete census of dimension-0 fusion rings of rank ≤ 5, group type is blind, and R107's spine simplified from 12 to 10 vertices by Matveev moves. No disproof

2026-12-13. Track `stable` of the [Round 32 plan](round-32-plan.md). Conventions, the disproof standard and the labels (**Lean**, **proved**, **computed**, **conjectured**, **heuristic**, **external**, **open**) are those of the [Round 24 plan](round-24-plan.md). Notation follows [round-31-spines](round-31-spines.md), [round-30-nullsector](round-30-nullsector.md) and [round-29-fourlabel](round-29-fourlabel.md): points (V, w, t) in King's normalisation, Fib5, Ver_p⁺, B³ references V2_2_thick, Bing, abalone.

**No disproof is claimed.** Every state sum evaluated here takes the B³ value on every spine it was evaluated on. The move search simplified R107's spine (12 → 10 vertices) but reached no B³ spine, so nothing was eliminated either.

## 0. Summary

1. **Ver₁₇⁺ and Ver₁₉⁺ take the B³ value 1 on the C4 spine** [computed; four evaluators: VE on two readings, two backtracking sums], and **Ver₁₇⁺ takes it on R107** (the same four evaluators on the new 10-vertex spine, item 2; the 12-vertex spine was out of memory); Ver₁₉⁺ on R107 ran out of memory even on the 10-vertex spine. With Round 31, every Ver_p⁺, p ≤ 19, is blind on C4. Ver₁₇⁺ passes all 3·8⁶ U/T1/L̃ template equations and 20 000 random T-equations.
2. **R107's certified 12-vertex spine 3-deforms to a 10-vertex special spine** [computed; every move re-checked by the opposite-direction code, and every stage end certified independently by Round 31's presentation certifier]. This is the new smallest known spine in R107's class; it is **not** an elimination (no B³ spine reached; a Matveev path is a stable, not an AC, certificate). C4 and R107 are locally minimal (no T⁻¹, N⁻¹, L̃⁻¹ site); with moves T^{±1}, N^{±1}, C4 admits no simplification at slack 1 (exhaustive, 166 states) or at slack 2 (exhaustive: 16 422 isomorphism classes with ≤ 10 vertices, none with < 8), also with the lune moves L̃^{±1} (the same 16 422 classes) [computed bounds].
3. **Census of dimension-0 fusion rings, complete for rank ≤ 5 and all primes** [proved + computed]: 13 (ring, p, dimension function) triples, every prime ≤ 37 (a determinant criterion bounds p).
4. **Two new five-label charts have no King solution** (near-group (ℤ/2)² + 1 at p = 17, which has no categorification over ℂ, and a ring with FP dimension (1 + √13)/2 at p = 13; strict unit) [computed, one CAS]. (Fib ⊠ Fib)^{ℤ/2} at p = 5 (Singular did not finish in 25 min), the (1, 6, 5, 5, 5) ring at p = 7 and the cubic ring at p = 37 (not run) are **undecided**.
5. **Group type is blind** (Proposition 3.3) [proved, given one-CAS Gröbner bases]: every point of the Rep(S₃) (p = 3), Rep(D₅) (p = 5) and Rep(D₇) (p = 7) charts specialises from characteristic 0 with B = |G|. All 4 + 16 + 128 points were also evaluated: B³ value on C4 and R107 (and the value 1 on the acyclic, not simply connected controls F₄, F₇ for the first two) [computed].
6. **Grading reduction for all abelian gradings, perfect core** (§3.1) [proved]: pointed, Tambara–Yamagami and Deligne products with a non-null factor are blind on contractible polyhedra.
7. **(L₅)**: the twisted-cell sign is reduced to a choice of square root of the twist; one choice gives exactly King's t(j) = (−1)^j for every p. Which choice Turaev's shadow formula needs is **open** (§4).

No new pure-null solution was found. Conjecture 2.5_AC remains open and consistent with all computations here.

## 1. Higher Verlinde points on the C4 and R107 spines (question 2) [computed]

`experiments/round32_stable_verp.py` builds Ver_p⁺ with Round 27's `verp_point(p)` (classical SU(2) 6j-symbols mod p at the integer spins 0, …, (p−3)/2, w_j = 2j + 1, t_j = (−1)^j, over F_{p²}) and evaluates it by Round 31's variable elimination on two independent readings of each polyhedron (Round 27 `SP` arcs and twistedness; Round 30 `FacePairing` vertex cells and twistedness), and on C4 also by the two backtracking evaluators (Round 27 `statesum`, Round 30 `FacePairing.statesum`).

| point | labels | Σw², B on support | King's equations | V2_2_thick, Bing, abalone | C4 (8 vertices, 4 twisted cells): VE(SP) / VE(FP) / BT / FP-BT |
|---|---|---|---|---|---|
| Ver₁₇⁺ | 8 | 0, {0} (54 supported triads) | U, T1, L̃ templates: 3 × 262 144 equations, 0 violated; T (2–3 move): 20 000 random equations, 0 violated | 1, 1, 1 | 1 / 1 / 1 / 1 |
| Ver₁₉⁺ | 9 | 0, {0} (72 supported triads) | U, T1, L̃: 3 × 4 000 random equations, T: 4 000, 0 violated | 1, 1, 1 | 1 / 1 / 1 / 1 |

* So **Ver₁₇⁺ and Ver₁₉⁺ take the B³ value 1 on C4**, by four evaluations that share only the disk words and the point data. Together with Round 31 (Fib5, Ver₇⁺, Ver₁₁⁺, Ver₁₃⁺), every Verlinde point Ver_p⁺ with p ≤ 19 takes the B³ value on C4.
* The "derived points" (refinements, Deligne products with Fib5 or VecZ2, grading twists) need no separate evaluation on contractible polyhedra: refinements have the same state sum (Round 29 Lemma 2.4), grading twists preserve every state sum (Round 30 Theorem 1.3), products multiply (Round 30 §1.4), and graded products reduce to their degree-0 part (Round 30 Lemma 1.6, §3 below).
* Ver₁₇⁺ on R107's certified 12-vertex spine (13 2-cells) exceeded the 3 GB memory cap in the variable elimination (the greedy order has scope 12; Round 31 had the same failure for Ver₁₁⁺ at V20b). On the 10-vertex spine of R107 found in §2 (11 2-cells; certified 3-deformation equivalent to R107's presentation complex by Round 31's certifier), **Ver₁₇⁺ = 1, the B³ value**, by VE on both readings (scope 10, 45 s; `results/round32_stable_verp17_R107small.{txt,json}`) and by the two backtracking evaluators (Round 27 `statesum`, Round 30 `FacePairing.statesum`, 99 s; `results/round32_stable_verp17_R107small_bt.{txt,json}`). King's state sums are invariant under the moves T^{±1}, N^{±1} of §2, so this is the value of Ver₁₇⁺ on R107's 12-vertex spine, as far as Ver₁₇⁺ satisfies King's equations: U, T1, L̃ were verified on all 3·8⁶ equations, T only on 20 000 random ones. Ver₁₉⁺ on the 10-vertex spine exceeded the 3 GB cap (VE scope 10 with 9 labels; `results/round32_stable_verp19_R107small.txt` ends with the MemoryError).
* Ver₁₉⁺ for the full templates (3 × 531 441 equations) was replaced by random spot checks to keep within the one-heavy-job rule; the full U/T1/L̃ check was run for p = 17.
* Logs: `results/round32_stable_verp17.{txt,json}` (the txt ends with the R107 MemoryError), `results/round32_stable_verp19.{txt,json}`.

## 2. Matveev-move searches from the C4 and R107 spines (question 3)

**Moves and why they suffice in principle.** By Matveev's theorem [external: Matveev, *Algorithmic Topology and Classification of 3-Manifolds*, Thm 1.3.8, as used in Round 25], two special polyhedra with ≥ 2 vertices are 3-deformation equivalent iff they are related by T^{±1} (2 ↔ 3 vertices) and U^{±1}, which is Round 25's N (1 → 2 vertices, creating a twisted bigon) and its inverse. King's L̃ (a lune move at a vertex, 1 → 3 vertices) is also a 3-deformation. A path of such moves from C4 (or R107) to a spine of B³ with ≥ 2 vertices is, by Wright's theorem [external], a stable AC-trivialisation, i.e. an elimination of the candidate. A path to a polyhedron with fewer vertices is a "simplification".

**Implementation [computed].** `experiments/round32_stable_moves.py` adds to Round 25's forward moves (`move_T`, `move_N`, `move_L`, generic `replace`):
* the inverse moves T⁻¹, N⁻¹, L̃⁻¹: every embedding of the right-hand side of a move (Round 25 patterns `T_NEW`, `N_NEW`, `L_NEW` with their internal edges) into P is found by matching corners along internal edges, with consistency of the sheet names, and replaced by the left-hand side;
* a canonical form of special polyhedra (breadth-first relabelling from every start corner at a vertex with the lexicographically smallest corner invariant, minimum code), so the search works on isomorphism classes;
* forward N and L̃ moves only for coset representatives of the slot orderings that give isomorphic results (stabiliser orders 8 and 4: 3 orderings per vertex for N, 6 for L̃; checked on Y7, C4 and R107 to give the same isomorphism classes as all 24 orderings);
* a breadth-first search over isomorphism classes with a vertex cap V(P₀) + slack (`search`; "exhaustive" means the whole component of P₀ among special polyhedra with ≤ V(P₀) + slack vertices was listed), an iterated descent (`round32_stable_descent.py`), and a re-validation of every reported path by Round 27's independent `SP` reading (V, F, χ, H₁, H₂, twistedness, Fib5 and Ver₇⁺ values must stay those of a contractible polyhedron).

Self-test (`round32_stable_moves.py test`): on abalone, Bing, V2_2_thick and Y7, every forward T, N, L̃ result admits the inverse move back to P (Y7: T 14/14, N 60/60, L̃ 60/60), and each T-move site gives one isomorphism class for all 12 slot orderings.

**Local minimality [computed].** Neither spine admits any inverse move:

| spine | V, F, twisted cells | T sites (distinct) | N sites | L̃ sites | T⁻¹ | N⁻¹ | L̃⁻¹ |
|---|---|---|---|---|---|---|---|
| C4 | 8, 9, 4 | 16 (16) | 24 (24) | 48 (48) | 0 | 0 | 0 |
| R107 | 12, 13, 2 | 24 (24) | 36 (36) | 72 (72) | 0 | 0 | 0 |

(C4 has no 2-cell with < 4 sides, so no T⁻¹ or N⁻¹ configuration can exist.) Every simplification therefore has to pass through larger polyhedra.

**R107 simplifies: its 12-vertex spine 3-deforms to a 10-vertex special spine [computed; certificate re-checked move by move].** `experiments/round32_stable_descent.py` runs the breadth-first search with slack 1 (then 2) and target V − 1, and restarts from every improvement:

| stage | from V | slack | states searched | moves | to V |
|---|---|---|---|---|---|
| 0 | 12 | 1 | 88 | T, T⁻¹, T⁻¹ | 11 |
| 1 | 11 | 1 | 1 093 | T, T⁻¹, T, T⁻¹, T, T⁻¹, N⁻¹ | 10 |
| (2) | 10 | 1 | 147 (exhaustive) | none | — |
| (2) | 10 | 2 | 24 949 (400 s cap) | none | — |

Along the path every polyhedron is re-read by Round 27's independent `SP` code (χ = 1, H₁ = H₂ = 0, Fib5 = 2, Ver₇⁺ = 1; the number of twisted cells is 2 until the N⁻¹ step and 5 after it). `experiments/round32_stable_pathcheck.py` re-runs each stage from the stored Matveev code, reproduces the stored end polyhedron, validates every polyhedron as special, and confirms every step by the code path of the opposite direction (a T⁻¹ or N⁻¹ step P → Q by finding P among all forward Round 25 moves of Q, all slot orderings, up to isomorphism; a T step by finding P among the inverse moves of Q). The Matveev codes of the start, every stage end and the final spine are in `results/round32_stable_descent_R107.json`.

*Second check, independent of the move code.* `experiments/round32_stable_reverify.py` applies Round 31's certifier `verify_spine` (cellular presentation read off the disk words by Round 27's `SP`, Q\*\*-Tietze reduction to two generators, Whitehead reduction of one relator to u²v⁻⁵, conjugacy of the other to φ(r₂)^{±1} in ⟨u, v | u² = v⁵⟩; Round 31 Proposition 1.3) to the start and to every stage end: all are certified 3-deformation equivalent to the presentation complex of R107 (`results/round32_stable_reverify_R107.txt`).

So the smallest known special spine in the 3-deformation class of the R107 presentation (x⁴yXy, y⁴xY³x) now has 10 vertices (Round 31: 12). This is **not** an elimination: no B³ spine was reached, and a Matveev-move path is a 3-deformation (stable AC-equivalence by Wright's theorem), not yet an AC-certificate of the kind the coordinator verifiers check. From the 10-vertex spine no further simplification was found: none at slack 1 (exhaustive, 147 states) and none among 24 949 states at slack 2 (400 s cap) [computed bound]. (The plain breadth-first search from the 12-vertex spine at slack 1 was stopped by me after 330 s, at 20 136 states and minimum V = 11, when the descent was started: `results/round32_stable_moves_R107_s1.txt`.) The 10-vertex spine has 11 2-cells of lengths 4, 4, 4, 5, 5, 5, 5, 7, 7, 7, 7 and 5 twisted cells; its Matveev code is `final_faces` in the JSON.

**C4 [computed; bounds only].** No vertex-reducing move exists at C4. The breadth-first search over isomorphism classes with moves T^{±1}, N^{±1} is **exhaustive** at slack 1 (166 classes with ≤ 9 vertices: 5 with 8, 161 with 9) and at **slack 2: all 16 422 isomorphism classes of special polyhedra reachable from C4 through polyhedra with ≤ 10 vertices have ≥ 8 vertices** (193 s; `results/round32_stable_descent_C4.{txt,json}`, `results/round32_stable_moves_C4_s1.{txt,json}`). With the lune moves L̃^{±1} added (`results/round32_stable_moves_C4_s2L.{txt,json}`, 239 s) the component is the same: exactly 16 422 classes (5 with 8 vertices, 454 with 9, 15 963 with 10), none with fewer than 8 vertices. So **C4 cannot be simplified, let alone eliminated, by T^{±1}, N^{±1}, L̃^{±1} moves that never exceed 10 vertices** [computed bound; the two runs use different drivers and agree on the count].

These are computed bounds, not obstructions: a simplification may need more slack than searched, and Matveev's theorem gives no bound on the slack.

## 3. Other fusion categories, the grading reduction, and new pure-null candidates (questions 1, 2)

### 3.1 Which King solutions can still see a contractible polyhedron

Collecting what is proved (Round 26 Theorems 1 and 3.2, Round 29 Lemmas 2.1, 2.4 and Theorem 2.3, Round 30 Theorem 1.3 and Lemma 1.6), a point (V, w, t) of King's equations over a field can give two contractible special polyhedra with ≥ 2 vertices different values only through a triad component V_i with
* (a) bubble weight 0 on its support (pure-null; components with B ≠ 0 depend only on (π₁, χ));
* (b) a non-trivial ℤ/2-*perfect core*: put L⁽⁰⁾ = labels of V_i and let L⁽ᵏ⁺¹⁾ ⊆ L⁽ᵏ⁾ be the labels of degree 0 for every ℤ/2-grading of the restriction of V_i to L⁽ᵏ⁾; by Lemma 1.6, applied repeatedly (each step only uses that colourings of non-zero weight define ℤ/2-cycles, not that the restriction is a solution), Z_{V_i}(P) = Z_{V_i|L⁽∞⁾}(P) whenever H₂(P; F₂) = 0;
* (c) no lift to a characteristic-0 point with B ≠ 0 on its support (else Round 26 Theorem 3.2 applies).

**Lemma 3.1 [proved].** If the perfect core is L⁽∞⁾ = {0} (only the unit label), then for every special polyhedron P with H₂(P; F₂) = 0, Z_V(P) = w(0)^{χ(P)}·(w(0)V(0⁶))^{V(P)}. Since Z is invariant under the T-move, which changes V(P) by one and preserves contractibility, w(0)V(0⁶) ∈ {0, 1} or w(0) = 0 for any point with Z ≢ 0, and Z is constant on contractible special polyhedra.

*Proof.* Only the colouring with every 2-cell coloured 0 survives the reduction; its weight is w(0)^F V(0⁶)^V = w(0)^{F−V}(w(0)V(0⁶))^V. ∎

**Corollary 3.2 [proved].** The following are AC-blind on contractible special polyhedra (any characteristic, any King point with this support):
* *pointed supports* Vec_A (A an elementary abelian 2-group, every triad (a, b, a + b)): the characters A → ℤ/2 are gradings whose kernels meet in {0};
* *Tambara–Yamagami supports* TY(A, χ, τ) (A elementary abelian 2-group; triads (a, b, a + b), (a, m, m)): the grading deg m = 1 reduces to Vec_A, then as above. TY has global dimension 2|A|, so in odd characteristic p it is pure-null only if p divides |A|, which is impossible for |A| a power of 2. Either way it is blind;
* *ℤ/2-graded Verlinde categories*: Ver_p (all spins) reduces to its even half Ver_p⁺ (the half-integer spins form the odd part), which is evaluated in §1 and Round 31;
* *every Deligne product* C ⊠ D with D non-null (B ≠ 0): the product formula gives Z_C·Z_D and Z_D is constant on contractible polyhedra, so the product reduces to C.

With labels carrying an involution (oriented 2-cells, Round 26 §6), the same argument works for any finite abelian grading group A, with the A-valued 2-cycle Σ deg(c_f)·f in place of the ℤ/2-cycle; H₂(P; A) = 0 for contractible P. This covers Vec_{ℤ/n}^ω and TY(A, χ, τ) for every finite abelian A [proved, not used below].

### 3.2 Group type: Rep(S₃) in characteristic 3 is a specialisation of a characteristic-0 solution [computed (one CAS) + proved]

Round 26 found type (ii) (pure-null) primes of the Rep S₃ ansatz over F₃ and called them "homomorphism counts mod p, hence functions of π₁" without proof. `experiments/round32_stable_ngchart.py` writes King's equations (Round 25 templates U, T1, L̃ and T) on the support of a fusion ring, with w fixed to a dimension function, t₁, …, t_{m−1} unknown (t_i² = 1) and the unit made strict by inverting all "theta" classes (classes with a 0-coloured arc) with one Rabinowitsch variable. For the Rep(S₃) ring (labels 0, std, sgn; non-unit triads 111, 112; w = (1, 2, 1)):
* over Q: zero-dimensional, vdim 4, t = (+, +, −), and the reduced Gröbner basis has coefficients in ℤ[1/2] (e.g. 2·V112211 = 1, 2·V000111² = 1); the bubble weight reduces to **B = 6 on every supported triad**;
* over F₃: the same basis with every coefficient reduced mod 3 (vdim 4, t = (+, +, −)), and B = 0 on every supported triad.

So the four F₉-points are the reductions of the four characteristic-0 points, which are defined over the domain A = ℤ[1/2, √2] (V000111 = ±1/√2, V000222 = ±1) and have B = 6 ≠ 0 on their whole support. By Round 26 Theorem 3.2 (specialisation), **the characteristic-3 Rep(S₃) solution depends only on (π₁, χ); in particular it is constant on contractible special polyhedra with ≥ 2 vertices** [proved, given the Gröbner bases, one CAS]. This turns Round 26's remark into a proof for the strict-unit ansatz. The calibration runs of the same program reproduce Fib5 (p = 5, t₁ = −1, vdim 2) and Ver₇⁺ (p = 7, t = (+, −, +), vdim 8).

### 3.3 A census of dimension-0 fusion rings of rank ≤ 5 and King's equations on the new ones [computed]

Conjecture 2.5_AC predicts that a connected pure-null solution is, up to gauge, grading twists and refinement, a multiplicity-free 6j-system of global dimension 0 with a unit, so its face weights form a dimension function of a fusion ring with Σ d_a² = 0. `experiments/round32_stable_rings.py` lists every multiplicity-free, self-dual, commutative fusion ring of rank r ≤ 5 (unit 0, triads (0, a, a) always, associativity checked; up to relabelling: 2, 3, 6 and 10 rings for r = 2, 3, 4, 5), and for every odd prime p ≤ 199 every d: L → F_p^× with d₀ = 1, d_a d_b = Σ_c N_ab^c d_c and Σ d_a² = 0 (d_a ranges over the roots of the characteristic polynomial of the fusion matrix N_a; every equation is then checked). Hits (`results/round32_stable_rings{,199}.{txt,json}`):

| rank | ring (non-unit triads) | p | dims mod p | identification | ℤ/2-graded | King chart (w = dims, strict unit, t free) |
|---|---|---|---|---|---|---|
| 2 | 111 | 5 | (1, 3) | Fib5 | no | solution (calibration; t₁ = −1, vdim 2) |
| 3 | 111 112 | 3 | (1, 2, 1) | Rep(S₃) | no | solution, specialisation of a char-0 solution with B = 6 (§3.2) |
| 3 | 111 112 122 | 7 | (1, 3, 5) | Ver₇⁺ | no | solution (calibration; t = (+, −, +), vdim 8) |
| 4 | 111 122 123 | 5 | (1, 3, 2, 4), (1, 3, 3, 1) | Fib ⊠ ℤ/2 | yes | reduces to Fib5 (Round 30) |
| 4 | 112 113 122 223 | 5 | (1, 2, 2, 1) | Rep(D₅) (group type) | no | vdim 16, all 16 points over F₂₅; reduction of the char-0 chart (vdim 16, **B = 10**): blind (proved); all 16 points give the B³ value on C4, R107, F4ctl, F7ctl |
| 4 | 111 112 113 123 222 333 | 5 | (1, 4, 3, 3) | Fib ⊠ Fib | no | known (Round 29); Z = Z_Fib5² |
| 5 | 111 112 113 114 234 | 17 | (1, 9, 1, 1, 1) | near-group (ℤ/2)² + 1, d = (1 + √17)/2 (not categorifiable over ℂ: Siehler, Evans–Gannon) | no | **unit ideal**: no solution |
| 5 | 111 112 123 133 134 222 224 233 | 13 | (1, 7, 2, 7, 1) | ring with FP dims (1, (1 + √13)/2, 2, (1 + √13)/2, 1) | no | **unit ideal**: no solution |
| 5 | 111 112 113 114 122 123 133 222 233 234 | 5 | (1, 1, 4, 4, 1) | (Fib ⊠ Fib)^{ℤ/2} (swap equivariantisation; label 1 = 1⊠τ + τ⊠1 (d = 2φ ≡ 1), labels 2, 3 = (τ⊠τ)^± (d = φ² ≡ 4), label 4 = the sign (d = 1)) | no | **undecided**: Singular did not finish in 25 min (82 classes, 2 335 generators, 87 variables) |
| 5 | 111 … 344 (13 triads) | 11 | (1, 5, 7, 3, 9) | Ver₁₁⁺ | no | known (Round 27) |
| 5 | 112 113 124 144 223 224 344 | 7 | (1, 2, 2, 1, 2) | Rep(D₇) (group type) | no | vdim 128, all 128 points over F₄₉; reduction of the char-0 chart (vdim 128, **B = 14**): blind (proved); all 128 points give the B³ value on C4 and R107 |
| 5 | 111 112 113 114 123 124 134 222 223 244 333 334 444 | 7 | (1, 6, 5, 5, 5) | ring with dims (1, 2 + √2, 1 + √2 (×3)), a ℤ/3 symmetry permuting the three | no | not run (time; 105 classes, 3 254 generators, 110 variables) |
| 5 | 111 112 113 122 123 124 133 222 223 233 334 | 37 | (1, 28, 28, 24, 1) | dims in the cubic field of discriminant 148 = 4·37 (x³ − 3x² − x + 1), not abelian, so no fusion category in characteristic 0 has these dimensions | no | not run (time) |

**Completeness in p [proved + computed].** For such a ring let M be the matrix of multiplication by x = Σ_a a² (M = Σ_a N_a²). Over ℚ̄, det M = Π_χ χ(x)^{m_χ} over the characters χ of R (with multiplicities m_χ ≥ 1), and χ(x) = Σ_a χ(a)². A dimension function d: R → F̄_p is the reduction of some character χ (R is a finite free ℤ-algebra, so its F̄_p-points lift), so Σ_a d_a² = 0 forces p | det M. `experiments/round32_stable_ringdet.py` computes det M exactly for all 21 rings of rank ≤ 5: every prime factor is ≤ 37 (e.g. 4352 = 2⁸·17, 9360 = 2⁴·3²·5·13, 9472 = 2⁸·37, 19208 = 2³·7⁴), and the exact search at each odd prime factor returns exactly the hits above (`results/round32_stable_ringdet.txt`). So **the table lists every dimension-0 function, for every odd prime p, of every self-dual commutative multiplicity-free fusion ring of rank ≤ 5 with all d_a ≠ 0.**

Notes on the table.
* "Unit ideal" means: King's equations U, T1, L̃, T on this support, with w = the listed dimension function, t_i² = 1 and every theta class invertible (strict unit), have no solution over any field of characteristic p [computed (one CAS): Singular `std`, `redSB`; each took < 1 s]. The near-group ring (ℤ/2)² + 1 has no categorification over ℂ [external: Siehler; Evans–Gannon: a near-group with multiplicity m ≠ |G| − 1 needs |G| | m], so it was a candidate for a pure-null solution that is not a reduction of a characteristic-0 one. The p = 13 ring has Frobenius–Perron dimensions (1, (1 + √13)/2, 2, (1 + √13)/2, 1) (global dimension 13 + √13, norm 156 = 12·13); whether it is categorifiable over ℂ was not determined. Neither chart has a solution with a strict unit.
* Characters of the open rings (numerical, `numpy`): the p = 37 ring has FP dimensions (1, 3.2143, 3.2143, 2.9032, 1) in a non-Galois cubic field, so no fusion category over ℂ realises it [external: Etingof–Nikshych–Ostrik, dimensions are cyclotomic]; the (1, 6, 5, 5, 5) ring at p = 7 has FP dimensions (1, 2 + √2, 1 + √2, 1 + √2, 1 + √2), and its dimension function mod 7 is also the reduction (ζ₇ ≡ 1) of the character (1, −1, −2cos(6π/7), −2cos(4π/7), −2cos(2π/7)) with Σ d² = 7.
* Group type (Rep(S₃) at p = 3, Rep(D₅) at p = 5, Rep(D₇) at p = 7). Proposition 3.3 below shows that every point is the specialisation of a characteristic-0 point with B = |G| ≠ 0. Independently of that proof, all chart points were extracted (`round32_stable_chartpoints.py`: backtracking over F_{p²} on the reduced basis; the number of points equals vdim and they are distinct, so the charts are reduced and all points are F_{p²}-rational), the first point of each chart passes Round 27's full U/T1/L̃ template check (3·m⁶ equations) and 20 000 random T-equations, and every point takes the B³ value 1 on C4 and R107 (and, for Rep(S₃) and Rep(D₅), on the controls F4ctl and F7ctl) in both readings of Round 31's variable elimination.
* The two charts with the most equations, (Fib ⊠ Fib)^{ℤ/2} at p = 5 (82 classes, 2 335 generators, 87 variables) and the (1, 6, 5, 5, 5) ring at p = 7 (105 classes, 3 254 generators, 110 variables), are the remaining five-label candidates; see §3.4 for what was obtained.

**Proposition 3.3 [proved, given the Gröbner bases (one CAS)].** Let (R, p) be (Rep(S₃), 3), (Rep(D₅), 5) or (Rep(D₇), 7). Every point over F̄_p of King's equations on the support of R with w = (dims of R) mod p and a strict unit is the specialisation of a point over a number field with B(τ) = |G| on every supported triad τ. Hence (Round 26 Theorem 3.2) its state sum depends only on (π₁, χ), and it is constant on contractible special polyhedra with ≥ 2 vertices.

*Proof.* Let I₀ ⊂ ℚ[x] and I_p ⊂ F_p[x] be the two chart ideals; by construction (same program, same integer generators) I_p is generated by the reductions of the generators of I₀. Singular's reduced Gröbner basis G₀ of I₀ has p-integral coefficients and leading coefficients prime to p, and its reduction mod p is the reduced Gröbner basis of I_p (checked element by element by `experiments/round32_stable_cmpgb.py`: 17, 42 and 92 elements, no mismatch). Since all leading coefficients of G₀ are units of ℤ_(p), the division of the S-polynomials of G₀ by G₀ over ℚ (which gives remainder 0) takes place in ℤ_(p)[x], so G₀ is a Gröbner basis over ℤ_(p) and A = ℤ_(p)[x]/(G₀) is a free ℤ_(p)-module on the standard monomials, with A ⊗ ℚ = ℚ[x]/I₀ and A ⊗ F_p = F_p[x]/I_p. A point A → F̄_p factors through A/𝔪 for a maximal ideal 𝔪 over p; 𝔪 contains a minimal prime 𝔮, which lies over (0) because A is torsion-free; the integral closure of A/𝔮 in its fraction field (a number field) has a maximal ideal over 𝔪, and the localisation there is a discrete valuation ring O. So the point is the specialisation of the characteristic-0 point A → O. At this point B(τ) = |G|, because the normal form of B(τ) modulo G₀ is the constant |G| (Singular `reduce`, the `BUBBLES` lines: 6, 10, 14). ∎

This extends §3.2 to the two dihedral groups and makes Round 26's remark ("homomorphism counts mod p") a theorem for these three groups with the strict-unit ansatz.

### 3.4 What remains of questions 1 and 2

**Question 2 (other small fusion categories).** On contractible special polyhedra with ≥ 2 vertices:
* components with B ≠ 0 (all non-pure-null categories, in any characteristic) see only (π₁, χ) (Round 26 Theorem 1) [proved, Round 26];
* ℤ/2-graded categories reduce to their perfect core (§3.1); pointed and Tambara–Yamagami supports are blind (Corollary 3.2), and with oriented labels so is every grading by a finite abelian group [proved];
* group type in characteristic p | |G|: blind for G = S₃, D₅, D₇ (Proposition 3.3) [proved, given the bases], and every chart point takes the B³ value on C4 and R107 [computed];
* Ver_p⁺ (p ≤ 19) takes the B³ value on C4, and Ver₁₇⁺ also on R107 (§1, Round 31) [computed]; here no proof is available, because the characteristic-0 SO(3)_{p−2} point is not a King solution (Round 27 §3.3: it satisfies T, T1 and L̃ but fails some U-equations, which hold only modulo the prime above p), so Theorem 3.2 does not apply. (L_p) (§4) would explain it.

So no small fusion category of these kinds gives an AC-sensitive King solution beyond Round 30's Corollary 1.7. The only sources left are pure-null, ℤ/2-perfect points that are not specialisations of characteristic-0 points with B ≠ 0: Fib5, Ver_p⁺ (p ≥ 7) and their products (all evaluated: B³ values), and possible exotic solutions.

**Question 1 (new pure-null solutions without grading).** The census of §3.3 is complete for rank ≤ 5 (self-dual, commutative, multiplicity-free, all primes). Of its 13 (ring, p, d) entries: 5 are known (Fib5, Ver₇⁺, Ver₁₁⁺, Fib ⊠ Fib, graded Fib ⊠ ℤ/2), 3 are group type (blind, Proposition 3.3), 2 carry no King solution with a strict unit (near-group at p = 17, ring at p = 13), and 3 are open: (Fib ⊠ Fib)^{ℤ/2} at p = 5 (Singular did not finish in 25 minutes, nor in 20 s for any of the 16 fixed t-sign patterns, while the two unit ideals took < 1 s), the cubic ring at p = 37 and the (1, 6, 5, 5, 5) ring at p = 7 (not run for lack of time; the latter is the largest chart, 110 variables). The p = 37 ring has no categorification over ℂ at all (§3.3, by the cyclotomicity of dimensions [external: ENO]), so a solution there would be a pure-null point that cannot come from characteristic 0 by Theorem 3.2's route. **No new pure-null King solution was found**, so no new state sum was available to evaluate on C4 and R107 beyond those listed above. Conjecture 2.5_AC is consistent with every computation here; it remains open.

Not covered: rings of rank ≥ 6; non-commutative or non-self-dual rings (labels with an involution, Round 26 §6); multiplicities (King's V is multiplicity-free, refinement (Round 29 Lemma 2.4) covers some cases); points whose unit is not strict (some theta class vanishes); face weights w that are not a dimension function of the support ring.

## 4. (L_p) for p = 5 (question 4) [partial; heuristic]

Not proved. What was established:
* *Vertex and face weights [computed, exact].* With w normalised to w₀ = 1, the Fib5 point of Round 27 has V(0⁶) = V(1⁶) = 1, V011111 = V011110 = 2, V000111 = ±√2 over F₂₅, w = (1, 3), t = (+, −) (the chart calibration of §3.2 recovers exactly these values). These are the mod-𝔭 reductions (q = e^{πi/5} ≡ −1, φ ≡ 3) of the tetrahedrally normalised Fibonacci 6j-symbols {τττ;τττ} = −φ⁻² ≡ 1, {0ττ;τττ}-type = φ⁻¹ ≡ 2, the "bigon" class 1/d_τ ≡ 2 and the "triangle" class φ^{−1/2} ≡ √2, and of the dimensions (1, φ). So on untwisted cells (L₅) holds with gleam 0, as Round 27 found.
* *The twisted-cell factor [heuristic].* Turaev's shadow sum weights a region of colour c and gleam g by v_c^{2g}, where v_c is a chosen square root of the twist θ_c. In Kauffman–Lins normalisation θ_c = (−1)^c A^{c(c+2)} (A² = q, colour c = 2j). The square root v_c = i^c A^{c(c+2)/2} gives, for SO(3) colours c = 2j, v_{2j} = (−1)^j q^{j(j+1)} ≡ (−1)^j mod 𝔭, because q ≡ −1 and j(j+1) is even. With gleam ½ on every twisted cell and 0 elsewhere (a valid gleam: Turaev's ℤ/2-gleam is ½ exactly on King's twisted cells) the shadow phase is then (−1)^j = King's t(j) on every twisted cell, for every p (so also for Ver_p⁺). The other square root, −v_c, gives the constant phase +1 that Round 31 found to mismatch.
* *What is missing.* Whether Turaev's shadow formula (|X, gl| = unit × τ(∂W(X, gl))) holds with v_c = i^c A^{c(c+2)/2}. For integer gleams only v_c² = θ_c matters. For half-integer gleams the sign matters: changing v on a label set S multiplies each colouring by (−1)^{#twisted cells coloured in S}, which is invisible exactly when S is the odd part of a ℤ/2-grading (Round 30 Corollary 1.4), and SO(3)_{p−2} has no grading. We expect (not proved) that only one sign is compatible with the shadow moves. Deciding which is a finite check (one shadow move with half-integer gleams, in exact arithmetic over ℚ(ζ₂₀) for p = 5). It was not done. If i^c A^{c(c+2)/2} is the admissible one, (L₅) holds with u = 1 up to the normalisation of Proposition 5.2 of Round 31, and with it the BQ law for Fib5 on ℤ-acyclic special polyhedra. **open.**

## 5. Status of the claims

| claim | label | reproduction | second check |
|---|---|---|---|
| Ver₁₇⁺, Ver₁₉⁺ = B³ value on C4; Ver₁₇⁺ = B³ value on R107 (10-vertex spine) | computed | `python3 -B experiments/round32_stable_verp.py --primes 17 --spines C4,R107 --templates --bt C4` (p = 19: `--spot 4000`) | four evaluators (VE on SP and FP readings, two backtracking sums); King's equations checked |
| C4, R107 admit no vertex-reducing move | computed | `python3 -B experiments/round32_stable_moves.py sites --spine C4` (resp. R107) | C4 has no 2-cell with < 4 sides (Round 31 face lengths) |
| C4: no simplification at slack 1 | computed (bound) | `... search --spine C4 --slack 1 --moves T,Tinv,N,Ninv` | same result with all 24 slot orderings for N (before the coset reduction) |
| R107's spine 3-deforms to a 10-vertex special spine | computed | `python3 -B experiments/round32_stable_descent.py --spine R107 --json results/round32_stable_descent_R107.json` | `python3 -B experiments/round32_stable_pathcheck.py results/round32_stable_descent_R107.json` (each move confirmed by the opposite-direction code; Round 27 SP re-reading of every polyhedron) and, independently of the moves, `python3 -B experiments/round32_stable_reverify.py results/round32_stable_descent_R107.json` (Round 31 certifier, Prop. 1.3) |
| C4: no simplification at slack 2 (exhaustive, 16 422 classes; also with L̃^{±1}) | computed (bound) | `python3 -B experiments/round32_stable_descent.py --spine C4 --tl1 120 --tl2 500 --json results/round32_stable_descent_C4.json`; `... search --spine C4 --slack 2 --moves T,Tinv,N,Ninv,L,Linv` | the two runs (different drivers and move sets) give the same 16 422 classes; one implementation of the moves |
| census of dimension-0 rings, rank ≤ 5, all p | proved (divisibility) + computed | `python3 -B experiments/round32_stable_rings.py --rmax 5 --pmax 199`, `python3 -B experiments/round32_stable_ringdet.py` | the determinant criterion and the direct search agree |
| near-group p = 17, ring p = 13: unit ideal | computed (one CAS) | `experiments/round32_stable_charts.sh ng17 r5p13` | none |
| Proposition 3.3 (group type blind) | proved, given Gröbner bases (one CAS) | `experiments/round32_stable_charts.sh reps3 reps3_q repd5 repd5_q repd7 repd7_q`; `python3 experiments/round32_stable_cmpgb.py` | all chart points evaluated on C4, R107 by Python (Round 27/30/31 code): B³ values; King's equations of the first point re-checked with Round 27's templates |
| Lemma 3.1, Corollary 3.2 | proved | — | — |
| (L₅) | open (partial, heuristic) | — | — |

## 6. Reproduction

```
# §1
python3 -B experiments/round32_stable_verp.py --primes 17 --spines C4,R107 --templates --bt C4 --json results/round32_stable_verp17.json
python3 -B experiments/round32_stable_verp.py --primes 19 --spines C4 --spot 4000 --bt C4 --json results/round32_stable_verp19.json
# §2
python3 -B experiments/round32_stable_moves.py test
python3 -B experiments/round32_stable_moves.py sites --spine C4        # and --spine R107
python3 -B experiments/round32_stable_moves.py search --spine C4 --slack 1 --moves T,Tinv,N,Ninv --json results/round32_stable_moves_C4_s1.json
python3 -B experiments/round32_stable_moves.py search --spine R107 --slack 1 --moves T,Tinv,N,Ninv --timelimit 800   # log: results/round32_stable_moves_R107_s1.txt (stopped at 330 s)
python3 -B experiments/round32_stable_descent.py --spine R107 --tl1 240 --tl2 400 --json results/round32_stable_descent_R107.json
python3 -B experiments/round32_stable_pathcheck.py results/round32_stable_descent_R107.json
python3 -B experiments/round32_stable_reverify.py results/round32_stable_descent_R107.json
python3 -B experiments/round32_stable_descent.py --spine C4 --tl1 120 --tl2 500 --json results/round32_stable_descent_C4.json
python3 -B experiments/round32_stable_moves.py search --spine C4 --slack 2 --moves T,Tinv,N,Ninv,L,Linv --timelimit 600 --json results/round32_stable_moves_C4_s2L.json
python3 -B experiments/round32_stable_verp.py --primes 17 --spines R107small --inp results/round32_stable_spines_R107small.json --json results/round32_stable_verp17_R107small.json
python3 -B experiments/round32_stable_verp.py --primes 19 --spines R107small --inp results/round32_stable_spines_R107small.json --json results/round32_stable_verp19_R107small.json
python3 -B experiments/round32_stable_verp.py --primes 17 --spines R107small --inp results/round32_stable_spines_R107small.json --bt R107small --json results/round32_stable_verp17_R107small_bt.json
# §3
python3 -B experiments/round32_stable_rings.py --rmax 5 --pmax 199 --json results/round32_stable_rings199.json
python3 -B experiments/round32_stable_ringdet.py --rmax 5
experiments/round32_stable_charts.sh fib ver7 reps3 reps3_q repd5 repd5_q > results/round32_stable_ngchart_small.txt
experiments/round32_stable_charts.sh repd7 repd7_q        # results/round32_stable_ngchart_repd7.txt
experiments/round32_stable_charts.sh ng17 r5p13 r5p5      # r5p5 heavy (stopped at 1500 s); results/round32_stable_ngchart_big.txt
python3 experiments/round32_stable_cmpgb.py Q.txt P.txt p   # char-0 vs char-p bases (sections cut from the logs)
python3 -B experiments/round32_stable_chartpoints.py results/round32_stable_ngchart_small.txt --section repd5 --m 4 --p 5 --dims 1,2,2,1 --spines C4,R107,F4ctl,F7ctl
python3 -B experiments/round32_stable_chartpoints.py results/round32_stable_ngchart_repd7.txt --section repd7 --m 5 --p 7 --dims 1,2,2,1,2 --spines C4,R107
python3 -B experiments/round32_stable_chartpoints.py results/round32_stable_ngchart_small.txt --section reps3 --m 3 --p 3 --dims 1,2,1 --spines C4,R107,F4ctl,F7ctl
```
Heavy jobs were run as `nice -n 10 bash -c 'ulimit -v 3000000; …'`.

## 7. Files written

* `experiments/round32_stable_verp.py`, `round32_stable_moves.py`, `round32_stable_descent.py`, `round32_stable_pathcheck.py`, `round32_stable_reverify.py`, `round32_stable_rings.py`, `round32_stable_ringdet.py`, `round32_stable_ngchart.py`, `round32_stable_charts.sh`, `round32_stable_cmpgb.py`, `round32_stable_chartpoints.py`
* `results/round32_stable_verp17.{txt,json}`, `round32_stable_verp19.{txt,json}`, `round32_stable_verp17_R107small.{txt,json}`, `round32_stable_verp19_R107small.{txt,json}`, `round32_stable_verp17_R107small_bt.{txt,json}`, `round32_stable_moves_C4_s1.{txt,json}`, `round32_stable_moves_C4_s2L.{txt,json}`, `round32_stable_moves_R107_s1.txt`, `round32_stable_descent_{R107,C4}.{txt,json}`, `round32_stable_pathcheck_R107.txt`, `round32_stable_reverify_R107.txt`, `round32_stable_spines_R107small.json`, `round32_stable_rings.{txt,json}`, `round32_stable_rings199.{txt,json}`, `round32_stable_ringdet.txt`, `round32_stable_ngchart_small.txt`, `round32_stable_ngchart_repd7.txt`, `round32_stable_ngchart_big.txt`, `round32_stable_chartpoints_{reps3,repd5,repd7}.{txt,json}`
* no Lean file, no certificate (no elimination was found).

## 8. Leads for Round 33

1. **Push the descent.** R107's spine went from 12 to 10 vertices with slack ≤ 2 and T^{±1}, N^{±1} only. Next: larger slack with L̃^{±1}, bidirectional search (from the B³ spines abalone and Bing upward, meeting the R107 and C4 balls), and the same descent for R137, U₁₈ᵃ, V20a/b/c, V22, F₈ (in the family F_c = F(4,1,c+1,c), C4 = F₂ has 8 vertices and R107 = F₃ now 10, while the Round 31 spines of V20b = F₅, V22 = F₆, F₈ have 18, 23, 29). A path to a B³ spine would make the candidate stably AC-trivial; it would then have to be turned into an AC-certificate (Wright's correspondence) that the coordinator verifiers accept. Smaller spines also make heavier state sums feasible (Ver₁₇⁺ on R107 ran out of memory on the 12-vertex spine and took 45 s on the 10-vertex one).
2. **Decide the three open five-label charts** ((Fib ⊠ Fib)^{ℤ/2} at p = 5, the (1, 6, 5, 5, 5) ring at p = 7, the cubic ring at p = 37). Each could carry a pure-null solution not covered by anything proved here (the p = 37 ring cannot come from characteristic 0 at all). Singular's `std` did not finish (25 min; and 20 s for each of the 16 fixed t-sign patterns of the first). Try modular/F4 methods (msolve), elimination of the t-variables by the U-equations first, or sub-charts by the triad components of Round 29. Every solution found must be evaluated on C4 and the small R107 spine.
3. **(L₅).** One exact shadow-move check with half-integer gleams over ℚ(ζ₂₀) decides which square root of the twist Turaev's formula needs (§4). With the right sign, Proposition 5.2 of Round 31 gives the BQ law for Fib5 on ℤ-acyclic polyhedra, which explains every Fib5 evaluation on the candidates; the same check for p = 7 covers Ver₇⁺.
