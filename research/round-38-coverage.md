# Round 38 — track `coverage`: the coverage gap is a directedness artefact; an exact partner bound for C′(1/6) classes

2026-12-14. **No disproof is claimed.** Nothing below gives an element of Ŝ(U) outside D. Every closure is a bounded computation
(fixed wl, bwl, L); "closes" never means that Ŝ(U) is finite.

Labels: **proved** (argument written here), **computed** (reproduction command + independent second check), **external**
(literature, hypotheses not re-checked), **heuristic**, **conjectured**, **open**. No Lean file was written this round.

Notation as in [round-37-exact.md](round-37-exact.md). W is a frozen cyclically reduced word, G_W = ⟨x, y | W⟩, and a *forward move*
is the move of every closure program since Round 33: z ↦ cyc(rot_i(z) · rot_j(W^{±1})), the cyclic reduction of a rotation of z times a
rotation of W^{±1}. The *directed ball* B→_C(s) is what `frozen_family` returns: everything reachable from s by forward moves through
cyclic words of length ≤ C. Words are cyclic words up to inversion, as in the programs.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **The forward move is not symmetric, and this is the coverage gap.** If a forward move X → z swallows the whole relator, z → X is in general not a forward move: X = q Z q⁻¹ v (Z a rotation of z, v a rotation of W^{±1}, q ≠ 1) has length \|z\| + \|W\| + 2\|q\|, more than any forward move from z can reach. Lemma 1 lists the inverse moves exactly: they are forward moves or such "B-moves". So the programs searched a directed graph, while the family is the component of an undirected one. | proved (§1.1) |
| 2 | **The undirected search** (`frozen_family_sym`: forward moves plus B-moves) returns the connected component of s in the undirected move graph inside the cap. Brute-force check over all cyclic words of length ≤ cap in 8 short-relator families (B-moves add words in 7 of them): the ball is closed under forward moves and contains every word with a forward move into it (0 missing). | proved (Lemma 1) + computed |
| 3 | **All four gap families of Round 37 are explained.** At cap 26, the undirected ball contains exactly the partners of length ≤ 26 that the directed search finds only at cap 32–33: 1,226 / 470 / 466 (the three C′(1/6) families of R37 §2.2, directed cap 26: 554 / 215 / 211) and 2,786 (the WL-11 family of R37 §2.3, directed cap 26: 2,248). Example: xxxxyXy reaches the length-25 partner xxxxxxyXyXXYYXyxxxyXXyyxY in one B-move (\|q\| = 2), while the directed search needs words of length 33. | computed |
| 4 | **Theorem 1 (exact partner bound for C′(1/6)).** Let W be C′(1/6), not a proper power, with longest piece m. If s, s′ are cyclically reduced and s′ ~ s^{±1} in G_W, then s′ lies in the undirected ball of s of cap max(\|s\|, \|s′\|) + 4m − 1. So the undirected ball of cap L + 4m − 1 contains every partner of length ≤ L. The Round 37 "refutation" of the one-layer bound was a refutation of the directed search, not of the bound. | proved (§2; external: annular van Kampen diagrams and Greendlinger's lemma, Lyndon–Schupp V) |
| 5 | **Refinement (Theorem 1′).** The same proof gives the per-class cap max(\|s\|, \|s′\|) + E(W), E(W) = max(2m, 10m − \|W\|, 16m − 2\|W\|) ≤ 4m − 1 (for \|W\| = 21, m = 3: E = 9 instead of 11). | proved (§2) |
| 6 | **Undirected F₃ bwl 21 closure at L 26** (`--symbfs`, Round 37's flags and seeds): completes (321 s, no budget hit, no node cap, depth ≤ 25), 137,991 nodes, 77,725 classes, 81,015 frozen-family searches (78,425 distinct components: a long start word whose neighbours lie in an explored component re-explores it). It contains **every** state of Round 37's closure and adds **39 states** (39 new classes). Their 39 T(2,·) end states are all T(2,5) with reflection [[1,−3],[0,−1]] ∈ D (program check, and an independent check of every new end state against D). OUTSIDE D 0, frame coincidences outside D 0. | computed |
| 7 | Same run: **916 FAMOPEN, all separated** (912 by Round 36/37 F₃ certificates, 4 new by explicit PSL(2,5)/GL(2,5) matrices; `round36_coord_sepcheck.py`: ALL OK); **4 INFSTAB classes**, identical to Round 37's up to numbering, all `DECIDED: no element outside D`, second check ALL CHECKS PASSED, 8 frozen paths; **17 HUBOPEN**, all classified (14 tenth hub, 3 Lemma H, 0 uncovered). | computed (certificates checker-verified) |
| 8 | **Round 37's 64 coverage states.** 36 are in the undirected closure. The other 28 are exactly what Round 37's 9 parent nodes give under its L = 30 reprocessing rule; under the L = 26 rule (children only from words of length ≤ 26), even with undirected balls of cap 30 or 34, the same parents give only **3** of them, which are real L = 26 misses of the cap-26 search. The other 25 arise only through words of length 27–30. They come from a non-C′(1/6) family (W = xxxyXXYxxyy, m = 3: one more partner of length ≤ 26 at caps 28–34) and from a start word of length 35. Processed under the closure's rules they have no end state, no coincidence, no family-test element and no children. | computed |
| 9 | **Exact on C′(1/6) components:** for all 8,106 C′(1/6) component lines of the undirected closure (8,044 distinct components, 8,033 classes), the undirected ball of the exact cap of Theorem 1′ (caps 30–37) has the same partners of length ≤ 26 as the cap-26 ball: 0 differences, 0 budget hits. So on these components the closure processes the exact frozen family (all partners of length ≤ 26). | proved (Thm 1′) + computed |
| 10 | **Not exact (open):** (a) 72,909 non-C′(1/6) component lines with no proved bound; (b) 230 components whose start word is longer than 26 (27–58 letters) are singletons inside cap 26, and their partners of length ≤ 26 are not searched (one has 649 at cap 30). Reprocessed with cap-30 balls they give 276 end states, all in D, 41 family-test cases, all separated (checker ALL OK), and 6 new states without end states or children. | open; partial check computed |
| 11 | **Coverage test on all 81,015 component lines** (undirected, cap 30 vs 26): 495 lines (0.6 %; 251 distinct components; Round 37's directed test: 1.6 % of its sampled lines) gain partners of length ≤ 26, none C′(1/6). Reprocessed and closed under the closure's rules: 278 states, 558 end states, all in D; 27 new states, none with an end state; 86 family-test cases, all separated (checker ALL OK). On Round 37's own 2,500-component sample: 9 components (12 lines) instead of 41. **No new state ends outside D.** | computed |

## 1. The directedness gap

### 1.1 Lemma 1 (inverse moves)

Let X be cyclically reduced and z = cyc(A·w) a forward move, A = rot_i(X), w = rot_j(W^e). Let k₁ be the cancellation at the junction
A|w and k₂ the cancellation at the cyclic junction (end of w | start of A) afterwards.

**Lemma 1 (proved).** Exactly one of the following holds.
- (N) k₁ < min(\|A\|, \|w\|) and k₂ < min(\|A\| − k₁, \|w\| − k₁). Then z = A[k₂ .. \|A\|−k₁) w[k₁ .. \|w\|−k₂) as written, and **z → X is a forward move**.
- (D) the rotation w is cancelled completely. Then X = Y·w⁻¹ as a cyclic word, with Y = q Z q⁻¹ freely reduced, Z = a rotation of z.
  If q = 1, z → X is a forward move (append w⁻¹ to Z, no cancellation). If q ≠ 1, X is a **B-move** of z:
  B(z) = {q Z q⁻¹ v : Z a rotation of z, q ≠ 1, q Z q⁻¹ freely reduced, v a rotation of W^{±1}, cyclically reduced as written},
  of length \|z\| + 2\|q\| + \|W\| > \|z\| + \|W\|, so not a forward move of z.
- (D′) X is cancelled completely (\|X\| < \|W\|). Then X⁻¹ is a proper prefix u of a rotation uY of W^e, z = cyc(Y), Y = q Z q⁻¹, and
  **z → X is a forward move**: Z · (Z⁻¹ q⁻¹ u⁻¹ q) cancels to q⁻¹ u⁻¹ q, whose cyclic reduction is u⁻¹ = X (the junctions are reduced
  because uY is cyclically reduced).

*Proof.* A and w are freely reduced (rotations of cyclically reduced words). In case (N) the free reduction of A·w stops after k₁
letters, and the cyclic reduction after k₂ letters, by maximality; the two pieces are subwords of freely reduced words, so nothing
else cancels. Reverse: rotate z to w[k₁..\|w\|−k₂)·A[k₂..\|A\|−k₁) and multiply by the rotation w[k₁..\|w\|−k₂)⁻¹ w[0..k₁)⁻¹ w[\|w\|−k₂..)⁻¹ of
w⁻¹; the w-part cancels, and w[0..k₁)⁻¹ = A's last k₁ letters, w[\|w\|−k₂..)⁻¹ = A's first k₂ letters, so the product is a rotation of A,
already cyclically reduced. If (N) fails, either k₁ = min(\|A\|, \|w\|) or k₂ reaches its bound; in each sub-case one of the two words is used
up, which gives (D) (w used up: the letters of X that cancelled it form w⁻¹ as a cyclic subword, and the rest Y of X reduces to Z by
stripping a conjugator q) or (D′) (X used up). The forward move from Z in (D′) is the case k₁ = \|Z\| of the general cyclic reduction. ∎

So the undirected graph (edges = forward moves, both directions) has neighbourhoods N(z) = F(z) ∪ B(z), where F(z) are the forward
moves. Every edge is an AC move (forward moves are; B-moves are inverses of forward moves), so every word in the undirected component of
s is a partner of s, as before.

**Implementation** (`frozen_family_sym` in `experiments/round38_coverage_open.cpp`): breadth-first search with F(z) (same code as the
fast forward search) and B(z) for all q of length ≤ ⌊(C − \|z\| − \|W\|)/2⌋ (only short z have B-moves). The (D′) moves are added from
a table as well (they are forward moves, so this is only a safety net; it never added a word).

### 1.2 Validation (computed)

- **Fast forward search** (`frozen_family_fast`: the same moves, order and deduplication as Round 37's `frozen_family`, but a move is
  built only when its reduced length can be ≤ C): `--bfscheck` on 318 balls (300 random components of F₃ bwl 21 at caps 26 and 30, the
  four gap families at caps 26–33): identical word lists in the same order, 0 mismatches, 7.7× faster.
- **Regression:** the F₃ bwl 21 closure of Round 37 (default mode, same seeds, md5 98ce2843… and 17e1accb…) rerun with the fast forward
  search gives a byte-identical signature file (md5 54be6f7e3b4ea5a9027cf71085344411, = Round 37's), an identical INFSTAB file and identical
  output lines (137,952 nodes, 77,686 classes, 926 FAMOPEN); closure time 290 s instead of 715 s. Rerun with the build with compact keys
  and flat hash maps (349 s on the loaded machine) and once more with the final build used for every Round 38 run (256 s): each time
  byte-identical signature and INFSTAB files and output identical up to the timing fields.
- **Undirected search, brute force** (`--symcheck W,s,C`): over all cyclically reduced cyclic words of length ≤ C, the undirected ball S
  is closed under forward moves and contains every word that has a forward move into S. 8 families with short relators (W = xxyxY twice,
  xxyXYY, xyXYxY, xxxyXYxyy, xxyyXY, xxyXyy, xxxyy; caps 11–12), balls of 82–2,464 words; in 7 of them B-moves add 8–22 words to the
  directed ball (69–281 words are first reached by a B-move): 0 missing, 0 leaving. Plus 5 larger families at caps 13–15 (no B-moves within
  those caps): 0 missing. Outputs: `results/round38_coverage_runs.txt` Part 10 (`experiments/round38_coverage_validate.sh`).

### 1.3 The Round 37 gap families (computed, `--symballs`)

| W (\|W\|, m) | s | directed cap 26 | directed cap 32/33 | **undirected cap 26** | in directed-33 but not in undirected-26 |
|---|---|---|---|---|---|
| xxxyXYYXyxxYY (13, 2) | xYxYxYxYxy | 215 | 470 (cap 32) | **470** | 0 |
| xxxyXXyxYYxyy (13, 2) | xyxyxyxyxY | 211 | 466 (cap 32) | **466** | 0 |
| xxxyXXyyxYYYXy (14, 2) | xxxxyXy | 554 | 1,226 (cap 33) | **1,226** | 0 |
| xxxxyXXYxyy (11, 3, not C′(1/6)) | xyxyxyxyxY | 2,248 | 2,786 (cap 32) | **2,786** (also at cap 28) | 0 |

The directed search finds 672 = 1,226 − 554 of the partners of xxxxyXy of length ≤ 26 (140 of length 23, 532 of length 25) only at caps
27–33; all of them are in the undirected ball of cap 26. The ones `--capdiff` prints (e.g. xxxxxxyXyXYYYXyxxxyXXyy, length 23) are
joined to xxxxyXy by a single move in the reverse direction, i.e. a B-move.

## 2. Theorem 1: an exact partner bound for C′(1/6) classes

Let W be cyclically reduced, not a proper power, R the symmetrised closure (all rotations of W and W⁻¹), m the longest piece (common
prefix of two distinct elements of R), and assume C′(1/6): 6m < \|W\|. A cyclic word is *Dehn-reduced* if no cyclic subword is a subword
of an element of R of length > \|W\|/2.

**Theorem 1 (proved).** If s, s′ are cyclically reduced, s ≠ 1 in G_W (true for every state: s normally generates G_W ≠ 1), and
s′ ~ s^{±1} in G_W, then s′ lies in the undirected ball of s of cap
max(\|s\|, \|s′\|) + 4m − 1. In particular the undirected ball of cap L + 4m − 1 contains every partner of s of length ≤ L
(for \|s\| ≤ L), and the undirected ball of cap L contains them all as soon as it equals the ball of cap L + 4m − 1 in words of length ≤ L.

*Proof.*

**Step 1 (Dehn descent).** If z is not Dehn-reduced, a rotation of z is γa with a a subword of some r = ab⁻¹ ∈ R, \|a\| > \|W\|/2. The
forward move γa · (a⁻¹b) gives cyc(γb), of length < \|z\|. Iterating, s and s′ are joined by forward moves through words of length
≤ \|s\| resp. ≤ \|s′\| to Dehn-reduced words u, v; the path from v back to s′ uses these edges backwards, which is why the undirected
graph is needed. If u = v^{±1} as cyclic words we are done; if u, v are conjugate in F they are equal as cyclic words. Otherwise there is a
reduced annular R-diagram M with outer label u and inner label v (external: Lyndon–Schupp V, Lemma 5.2 and §5). In a reduced diagram
every interior edge is a piece (length < \|W\|/6).

**Step 2 (no pinched discs).** M has no disc attached at a single vertex and no spur: a spur contradicts cyclic reducedness; a pinched disc
has boundary label a cyclic subword of u or v that is 1 in G_W, which by Greendlinger's lemma (C′(1/6); external, LS V.4.5) contains
more than half of an element of R, contradicting Dehn-reducedness. So either u and v are disjoint simple cycles (M *nonsingular*), or M is
a cyclic chain of *beads* (discs with boundary α_iβ_i⁻¹, α_i ⊂ u, β_i ⊂ v) joined by arcs common to u and v.

**Step 3 (curvature, nonsingular case).** Merge vertices of degree 2. With i(D), e(D) the numbers of interior edges and of boundary arcs
of a region D, Euler's formula for the annulus (χ = 0) gives (as in LS V.3)
0 = Σ_v (6 − 2d(v)) + Σ_D (6 − i(D) − 2e(D)).
Every vertex has d ≥ 3; an interior region has ≥ 7 edges (pieces < \|W\|/6); a region with one boundary arc has i ≥ 4 (otherwise its
arc, the complement of ≤ 3 pieces, is longer than \|W\|/2); a region with e ≥ 2 arcs has i ≥ e. So every term is ≤ 0, hence every term
is 0: there are no interior regions, every vertex has degree 3, and every region is a *brick* (e, i) = (1, 4) or a *column* (2, 2).
A column's two arcs lie on different boundary components: if D had two arcs on u, choose such D enclosing a minimal disc P between u and
an interior edge f of D; the region D′ of P along f touches u at both ends of f (degree 3), so D′ has two arcs on u and encloses a smaller
disc, unless P = D′, whose arc would then be the complement of one piece, longer than \|W\|/2. A column's side edge joins u to v, and the
region on its other side touches u and v at its ends (degree 3), so it is a column too. Hence M is a **pure ladder** (all regions
columns D_1, …, D_n, D_i ∩ D_{i+1} one piece f_i) or a **pure brick wall** (outer bricks O_1, …, O_n meeting u in arcs a_i, inner bricks
I_1, …, I_n meeting v in arcs c_i; O_k is adjacent to O_{k±1}, I_{k−1}, I_k, and I_k to I_{k±1}, O_k, O_{k+1}).

**Step 4 (beads).** The same formula for a bead (χ = 1, the two corners α∩β kept as vertices) reads 6 = Σ_v(…) + Σ_D(…). Only the
corners (+2 each, when they lie inside a region's arc) and the regions containing a corner (2 − i) can be positive, and a region not
containing a corner has i ≥ 4 because α and β are Dehn-reduced. So 4 + Σ(2 − i) ≥ 6 over at most two corner regions: either the bead is one
region, or both corner regions have i = 1 and all other terms vanish. Then the interior edge of a corner region joins α to β, the next
region touches α and β (degree 3) and is a column, and so on: **every bead is a ladder** from corner to corner.

**Step 5 (peeling).** Removing a region D whose intersection with the current boundary is one connected arc α (∂D = αβ⁻¹, a rotation of
W^{±1}) replaces α by β; this is the forward move rot(z)·(α⁻¹β). In each order below every junction of the new boundary path is between two
consecutive edges of one region's boundary (checked case by case: e.g. in the brick wall, side(O_n,O_1)|e(O_1,I_n) on ∂O_1,
e(O_1,I_n)|side(I_n,I_1) on ∂I_n, c_j|side(I_j,I_{j+1}) on ∂I_j, side(I_j,I_{j+1})|e(O_{j+1},I_{j+1}) on ∂I_{j+1}, …), and consecutive
letters of an element of R never cancel, so every intermediate boundary word is cyclically reduced and is exactly the result of the forward
move. Write p for a piece (\|p\| ≤ m).
- *Ladder* (nonsingular, or the rungs of all beads in cyclic order): remove D_1, D_2, …, D_n. After j steps the boundary is
  c_1⋯c_j f_j a_{j+1}⋯a_n f_0 (singular case: the f's at corners are absent), of length \|u\| + Σ_{i≤j}(\|c_i\| − \|a_i\|) + 2m at most.
- *Brick wall*: remove O_1, O_2, I_1, O_3, I_2, …, O_n, I_{n−1}, I_n. After O_1..O_{j+1}, I_1..I_j the boundary is
  [side(O_n,O_1) e(O_1,I_n) side(I_n,I_1)] c_1⋯c_j [side(I_j,I_{j+1}) e(O_{j+1},I_{j+1}) side(O_{j+1},O_{j+2})] a_{j+2}⋯a_n,
  of length \|u\| − \|a_1\| + D_j + 6p, D_j = Σ_{i≤j}(\|c_i\| − \|a_{i+1}\|); after also O_{j+2} (which replaces side(O_{j+1},O_{j+2}) a_{j+2}
  by e(O_{j+2},I_{j+1}) e(O_{j+2},I_{j+2}) side(O_{j+2},O_{j+3})) it is \|u\| − \|a_1\| − \|a_{j+2}\| + D_j + 8p; the first two stages are
  \|u\| − \|a_1\| + 4p and \|u\| − \|a_1\| − \|a_2\| + 6p, the stage after O_n is \|u\| − \|a_1\| − \|a_n\| + D_{n−2} + 6p, and the last stage
  is \|v\| − \|c_n\| + 4p. (If n = 1 the brick wall is O_1, I_1 with O_1 and I_1 each glued to itself along one side; then u → cyc(middle loop)
  → v are two forward moves through a word of length ≤ 2m, the second of type (D′) in Lemma 1.)
By the cycle lemma, choosing the first region right after the maximum of the prefix sums of the cyclic sequence (\|c_i\| − \|a_i\|)
(resp. (\|c_i\| − \|a_{i+1}\|)), whose total is \|v\| − \|u\|, all partial sums are ≤ max(0, \|v\| − \|u\|). Every brick arc is the
complement of 4 pieces, so it has length ≥ \|W\| − 4m ≥ 2m + 1. So every intermediate word has length at most
max(\|u\|, \|v\|) + max(2m, 6m − (2m+1), 8m − 2(2m+1), 4m − (2m+1)) = max(\|u\|, \|v\|) + 4m − 1 ≤ max(\|s\|, \|s′\|) + 4m − 1
(the maximum is attained only at the 6-piece stages of a brick wall). ∎

*Remarks.* (1) The bound is uniform in L and needs only m. For the classes met here m ∈ {2, 3}, so the exact caps are L + 7 and L + 11.
(2) Round 37 §2.2 tested the one-layer bound with the directed search; the three families "needing cap 32–33" need cap 26 in the
undirected graph (§1.3), so their data do not refute the bound, and Theorem 1 holds with 4m − 1 in place of 2m. Whether 2m suffices
for brick walls is open (no counterexample is known). (3) Nothing here uses that s is a state of an AC class.

**Theorem 1′ (proved, same proof).** Under the hypotheses of Theorem 1, s′ lies in the undirected ball of s of cap
max(\|s\|, \|s′\|) + E(W) with E(W) = max(2m, 10m − \|W\|, 16m − 2\|W\|). *Proof.* Step 5 with the exact stage counts: ladder stages
have excess ≤ 2m (two rungs); in a brick wall every arc has length ≥ \|W\| − 4m, so the 4-piece stages have excess ≤ 8m − \|W\|, the
6-piece stages ≤ 6m − (\|W\| − 4m) = 10m − \|W\| (after O_1, O_2 and after O_n even ≤ 14m − 2\|W\|), the 8-piece stages
≤ 8m − 2(\|W\| − 4m) = 16m − 2\|W\|, and the case n = 1 ≤ 2m. ∎ Since \|W\| ≥ 6m + 1, E(W) ≤ 4m − 1. For the classes met here:
m = 2 and \|W\| ∈ {13, 14, 18}: E ∈ {4, 7}; m = 3 and \|W\| = 19, 20, 21: E = 11, 10, 9.

## 3. Question 1: the coverage gap on F₃ bwl 21

### 3.1 The undirected closure (computed)

Command (`experiments/round38_coverage_run.sh OPEN u26`): Round 37's F₃ bwl 21 command (`--wl 16 --bwl 21 --L 26 --budget 20000
--depth 60 --hub --hslack 4 --hbudget 30000 --twl 40 --famtest 30 100000 --famtestmax 20000 --famshow 100000 --hubshow 100000
--maxnodes 3000000`, seeds f3_A_c28 / f3_B_c30) with `--symbfs`: every non-torus frozen family is the undirected component inside cap 26.
(Round 37's run had `--depth 40` and no `--maxnodes`; neither bound binds here: depth ≤ 25, 137,991 nodes. `--hubshow` only prints.)

| | Round 37 (directed) | Round 38 u26 (undirected) |
|---|---|---|
| nodes / classes | 137,952 / 77,686 | 137,991 / 77,725 |
| frozen-family searches (components) | 81,435 | 81,015 (components merge) |
| family states / recorded states | 3,867,737 / 2,453,731 | 3,640,562 / 2,589,091 |
| states first reached by a B-move | — | 510,935 |
| budget hits, node cap, nodes not processed | 0, 0, 0 | 0, 0, 0 |
| T(2,·) end-state checks in D / outside D | 77,162 / 0 | 76,679 / 0 |
| frame coincidences outside D | 0 | 0 |
| (class, double coset) states; distinct end states | 78,064; 74,159 | 78,103; 74,198 |
| FAMOPEN / HUBOPEN / INFSTAB | 926 / 17 / 4 | 916 / 17 / 4 |
| closure time | 715 s (290 s with the fast search) | 321 s |

`experiments/round38_coverage_sigcompare.py` (Round 37 signature vs u26): classes, states and end states new-not-old 39 each, old-not-new
0 each; the 39 new end states are T(2,5) with R = [[1,−3],[0,−1]] (the script checks each against D, the closure of the three
reference generators and −I, \|D\| = 12: 0 outside). So the directedness gap changes the closure by 39 states, none harmful.

Certificates and decisions of the run:
- **FAMOPEN:** 916 cases; 912 have the canonical keys of a SEP line of a Round 36 fthree certificate (`FTHREE`), 4 are new and were
  separated by `round36_coord_sepsearch.c` (two in PSL(2,5), i.e. a, b ∈ SL(2,5) with W(a,b) = ±I, two in GL(2,5); matrices in
  the certificate). `certificates/round38_coverage_f3b21u_sep.txt`; `python3 experiments/round36_coord_sepcheck.py …` → 912 FTHREE OK,
  4 MAT OK, ALL OK. So every family-test element outside D is between components that are not conjugate in G_W.
- **INFSTAB:** the 4 blocks are Round 37's, line by line, up to component and node numbers. `experiments/round37_exact_infstab_pipeline.sh`
  on them: all four `DECIDED: no element outside D`, second check ALL CHECKS PASSED, 8 explicit frozen paths.
- **HUBOPEN:** 17 lines; `round36_fthree_hubcheck.py`: 14 tenth hub (covered by `hub10_sep_general`), 3 Lemma H, 0 not covered.

### 3.2 Round 37's 64 coverage states (computed)

Round 37 found 64 states (45 from reprocessing sampled nodes at cap 30, 19 more by iteration) missing from its closure. Against u26
(`results/round38_coverage_runs.txt` Parts 4–5):
- 36 are in u26 (they include all 36 of their end states).
- 28 are not. Round 37 reprocessed its 9 parent nodes with `--L 30`, so family words of length 27–30 were swapped and children with
  start words up to 30 kept; 6 of the 28 even have start words of length 27–30. Reprocessing the same 9 parents under the L = 26 rule
  (children only from family words of length ≤ 26) but with undirected balls of cap 30 or 34 yields 2,452 states, all in u26 except
  **3**; under the L = 30 rule (undirected) the same parents yield exactly the 28. So 25 of the 28 come from these parents only through
  words of length 27–30, outside the L = 26 rule (whether some other path reaches them under the L = 26 rule is not tested).
- The 3 L = 26 misses: (xxxyXYYxYxyxxYYXXyyXY, xyxYYxyyXYY), (xxxyxYxxyyxxxYXyXXYxy, xxyxYxyXYXyxYxy), (xxxyxxYXyyXYXXyxYXXXy,
  xyxYXyXYxyxYXY). Their parents: W = xxxyXXYxxyy (\|W\| = 11, m = 3, not C′(1/6)), s = xyxyxyxyxY, with 2,649 partners of length
  ≤ 26 in the undirected cap-26 ball and 2,650 at caps 28, 30, 32, 34 (one partner needs a detour through length 27–28 even
  undirected); and W = xxxyyxYXXYxyy (m = 4) with a start word of length 35, which has no partner within cap 26 of it but 649 partners
  of length ≤ 26 at caps 30 and 34. Processing the 3 states under the closure's rules (`round37_exact_coverage_iterate.py … --symbfs
  --bfscap 30`): no T(2,·) end state, no coincidence, no family-test element outside D, no new child; closed after one round.

(The answer to question 1 is at the end of §3.4.)

### 3.3 Round 37's coverage sample, rerun undirected (computed)

Round 37's second coverage sample (seed 5151, 2,500 components of its signature; reconstructed with its script's calls, and all 14
NODE components of its output are in the reconstruction) with undirected balls of caps 26 and 30 (`--symbfs --famballs2`): **12 of
2,500 lines (9 distinct components) gain partners of length ≤ 26 at cap 30, against 41 for the directed search.** One of the 9 has a
start word of length 30. Reprocessing the 9 with cap-30 balls (iterate script, `--symbfs --bfscap 30`): 39 T(2,·) end states, all in D;
no coincidence; no new child (every child state is already in u26); one family-test case with g outside D, covered by a Round 36 F₃
certificate (`certificates/round38_coverage_sampleB_sep.txt`, checker ALL OK). `results/round38_coverage_runs.txt` Part 12.

### 3.4 Coverage test on all 81,015 component lines at cap 30 (computed)

Every component of u26 (W, minimal word s), undirected balls of caps 26 and 30, partners of length ≤ 26 compared (`--symbfs
--famballs2`, input shuffled, 13.5 min, budget hit 0; `results/round38_coverage_scan30.txt`): **495 of 81,015 lines (251 distinct
components, 0.6 %) gain partners at cap 30**; none of them is C′(1/6) (as §4 requires), 120 are long-start components.
Follow-up (`experiments/round38_coverage_scanfollow.sh`): the 251 reprocessed under the L = 26 rule with cap-30 balls and closed under
the closure's rules (iterate script): 3 rounds, 278 states processed, **558 T(2,·) end states, all in D, 0 outside**; frame coincidences
outside D 0; 27 new children (states absent from u26), none with an end state; 86 family-test cases with g outside D, FAMESC 0, all
separated: 42 by Round 36 F₃ certificates, 7 copied from earlier certificates, 35 new matrix certificates and 2 new permutation
certificates (degree 8) (`certificates/round38_coverage_scan30_sep.txt`, checker: 42 FTHREE OK, 42 MAT OK, 2 PERM OK, ALL OK).

**Cap 34 on a random sample** (the first 4,000 lines of the shuffled input, caps 26 vs 34; `results/round38_coverage_runs.txt` Part 15):
21 lines grow at cap 34 against 20 at cap 30. The one extra line is a long-start component (W = xxxyyxYXXYxyy, start word of length 42,
no partner within cap 30 of it, 649 partners of length ≤ 26 at cap 34). No component with a start word of length ≤ 26 in the sample
gains a partner between caps 30 and 34 (computed; evidence, not a bound). The 24 long-start lines of that class (all with the same
frame) closed under the closure's rules with cap-34 balls: 22 end states, all in D; no coincidence, family-test case or new child.

*Second checks:* end states of new states are checked against D by the program and, for the u26 comparison, again by
`round38_coverage_sigcompare.py`; every separation line is re-verified by `round36_coord_sepcheck.py` (independent of the search).

Two remarks on what this covers. (i) Merging: a larger cap can merge two components of a class. Every pair of components of a class
whose relative frame is outside D is a family-test case of u26 (FAMESC 0, all FAMOPEN separated, §3.1), i.e. certified non-conjugate. So a
merge only joins components with relative frame in D and cannot create a frame coincidence outside D. (ii) As in Round 37's test,
states are compared as (class, frame double coset) pairs; a new component of a known class with a known double coset is not reprocessed.

**Answer to question 1 (computed, bounded):** after the undirected search, the full cap-30 coverage test and the follow-ups, no new
state ends outside D. That covers the 39 states added by the undirected search, the 3 L = 26 states of §3.2, the long-start
reprocessing (§3.5) and the 278 states of the cap-30 follow-up. Every family-test case met has a checker-verified separation
certificate, and there is nothing to turn into a chain certificate. The closure is still not exact (§3.5): cap 30 is not a bound.

### 3.5 What is still not exact (open)

- **Non-C′(1/6) classes.** 72,909 of the 81,015 component lines are not C′(1/6) (longest piece 3–12). For them the cap-26 undirected search
  has no proved bound, and the W = xxxyXXYxxyy family shows that cap 26 can miss a partner of length ≤ 26.
- **Long start words.** 230 component lines have a start word longer than 26 (27–58 letters: a seed or child word in its new frame). The
  closure searches inside cap 26, so each of them is the start word alone; the W = xxxyyxYXXYxyy example has 649 partners of length ≤ 26
  that the closure does not see. These states are not "missing" by the closure's rule (the family is the component of s inside the cap),
  but they are not exact families either. A Dehn-type descent of the start word before the search would fix this for C′(1/6) classes
  (Theorem 1 applies to the descended word); none of the 230 is C′(1/6).
  **Partial check (computed; overlaps §3.4, where 120 of them gain partners at cap 30):** the 230 reprocessed under the L = 26 rule with undirected balls of cap 30 (`round37_exact_coverage_iterate.py
  … long230.nodes --symbfs --bfscap 30`, `results/round38_coverage_runs.txt` Part 11): 276 T(2,·) end states, all in D; no coincidence;
  41 family-test cases with g outside D, all separated (34 reuse Round 36 F₃ certificates, 7 new matrices in PSL(2,7), PSL(2,11), SL(2,5),
  GL(2,5); `certificates/round38_coverage_long230_sep.txt`, checker ALL OK); 6 new children, namely the 3 states of §3.2 and 3 more
  ((xxxxxxyxYxYxyxyyXXYXy, xyxYxyxYxyyXY), (xxxxxyxYYxyxxYYXyyyXy, xyxYxyxYxyyXY), (xxxxxyyxYYYxyXXYXXyy, xyxYxyxYXyyxY)); processed in
  turn they have no end state, no coincidence, no family-test case and no child. So at cap 30 the long start words add nothing outside D.
  A cap of 30 is not a bound for them (start words up to 58).

## 4. Question 2: exact caps (proved + computed)

Theorem 1 / 1′ give exact caps for C′(1/6) classes: an undirected ball of cap max(L, \|s\|) + E(W) contains every partner of length ≤ L.
Census of the u26 signature (`experiments/round38_coverage_symscan.py runs/u26.sig 26 c16r > scan_c16r_u26.in`; no class is a proper power): 8,106 C′(1/6) component lines (8,044 distinct
components; 10 lines with m = 2, 8,096 with m = 3), all with start words of length ≤ 26; classes 10 + 8,023. Exact caps (Theorem 1′), in lines: 30 (6), 32 (2), 33 (2),
35 (4,585, \|W\| = 21), 36 (1,214, \|W\| = 20), 37 (2,297, \|W\| = 19).

**Scan** (`OPEN --symbfs --famballs2 scan_c16r_u26.in`, budget 3,000,000 per ball): for each component, partners of length ≤ 26 in the
undirected balls of cap 26 and of the exact cap. **Result: 8,106 lines, partner sets different 0, budget hit 0** (23 min;
54.4 million words in the exact-cap balls, the largest 41,855; `results/round38_coverage_c16scan.txt`, every line kept).

*Second check:* the scan uses the same program as the closure. Its undirected search is checked independently only by the brute-force
`--symcheck` runs of §1.2 (short relators, caps ≤ 12) and by `--symballs` against the directed search; an independent reimplementation
of the scan was not done.

What this proves about the closure: for a C′(1/6) component, the set the closure processes (the words of length ≤ 26 in the
undirected cap-26 component) is then the exact set of all partners of length ≤ 26 of its start word (Theorem 1′ + the scan), so every
child and end state the exact family would give is in the closure. Rerunning the closure with `--c16exact` (per-class exact caps in the
closure itself; implemented) would give the same signature; it was not rerun for lack of time.

For the other 72,909 component lines no bound is proved. The Round 37 fit L + ⌊\|W\|/2⌋ is not a theorem; for free-by-cyclic G_W a
conjugator-length bound would be the natural route (open).

## 5. Question 3 (not attempted)

V20b bwl 26, E562 bwl 32 and F₃ bwl 23 were not run this round: the time went to the directedness gap and the exact scans.
The pipeline is ready: `round38_coverage_open.cpp` is Round 37's program plus `--symbfs`, `--c16exact`, `--bfscap`, the fast forward
search and smaller visited tables (the default mode reproduces Round 37 byte for byte).

## 6. Files and reproduction

- `experiments/round38_coverage_open.cpp`: Round 37's `round37_exact_open.cpp` plus `frozen_family_fast`, `frozen_family_sym`
  (`--symbfs`), `--bfscap`, `--c16exact` (Theorem 1 caps), `--bfscheck`, `--famballs2`, `--symballs`, `--symcheck`, `--capdiff`, compact
  keys and flat hash maps. Build: `g++ -O2 -march=native -std=c++17 -o open38 experiments/round38_coverage_open.cpp`.
- `experiments/round38_coverage_run.sh` (the u26 run), `experiments/round38_coverage_validate.sh` (§1.2–1.3 checks),
  `experiments/round38_coverage_scanfollow.sh` (reprocess the components of a scan that grow; separation of their family-test cases),
  `experiments/round38_coverage_sigcompare.py` (signature comparison with an independent D check of new end states),
  `experiments/round38_coverage_symscan.py` (scan input lines).
- `results/round38_coverage_runs.txt` (all run summaries, comparisons, the 64/28/3 analysis, INFSTAB, separation, HUBOPEN, validation),
  `results/round38_coverage_validation_inputs.txt`, `results/round38_coverage_c16scan.txt` (the exact-cap scan),
  `results/round38_coverage_scan30.txt` (the cap-30 scan of all components).
- `certificates/round38_coverage_f3b21u_sep.txt` (916 separation lines), `certificates/round38_coverage_long230_sep.txt` (41 lines),
  `certificates/round38_coverage_sampleB_sep.txt` (1 line), `certificates/round38_coverage_scan30_sep.txt` (86 lines): all pass `round36_coord_sepcheck.py` (ALL OK).
- Round 37 pipelines reused unchanged: `round37_exact_sep.py`, `round37_exact_sep_pipeline.sh` steps, `round37_exact_infstab_pipeline.sh`,
  `round37_exact_coverage_iterate.py`, `round36_coord_sepcheck.py`, `round36_fthree_hubcheck.py`.

## 7. Leads for Round 39

1. **Long start words and non-C′(1/6) classes.** Descend every start word (length-decreasing moves) before the frozen search, and
   find a bound for the remaining classes: 52,406 of the 72,909 non-C′(1/6) component lines satisfy the piece condition C′(1/4), so
   C′(1/4)–T(4) annular diagrams (Lyndon–Schupp V.5; T(4) to be checked per class) or a conjugator-length bound for free-by-cyclic
   G_W is the next target. Then rerun F₃ bwl 21 exactly.
2. **Use the undirected search everywhere.** Rerun V20b bwl 26 and E562 bwl 32 (question 3) with `--symbfs --c16exact`, and make the
   family test's `frozen_connect` undirected too (it is a directed bidirectional search; FAMOPEN cases are separated anyway).
3. **Sharpen Theorem 1′** (is 2m enough for brick walls?) and formalise Lemma 1 in Lean (a finite statement about free reduction).
