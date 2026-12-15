# Round 44 — track `exact`: shells beyond P3 (DR₁ is incomplete: double caps), the lines that are not C(7), and E562 bwl 34 L 34 certified

**No disproof is claimed.** Nothing below eliminates a candidate or proves Ŝ(U) finite. Finite searches, bounded caps and the closure
are computed bounds, not finiteness statements.

Notation as in Rounds 38–43 (research/round-43-exact.md §2): W cyclically reduced, not a proper power, n = |W|, R = the rotations of W
and W⁻¹, a *piece* is a common prefix of two distinct elements of R, m = the longest piece, P_k = the longest product of k pieces inside
an element of R (greedy factorisation is optimal because subwords of pieces are pieces). C(k) ⇔ P_{k−1} < n; P3 ⇔ 2P₃ < n.
A word is *Dehn-reduced* if no cyclic subword longer than n/2 is a subword of an element of R; a *k-site* of a cyclic word z is a
cyclic subword a with a·p ∈ R for a product p of ≤ k pieces; z is *strongly reduced* if it is Dehn-reduced and has no 3-site.
DR(s) = the Dehn-reduced partners (conjugates of s^{±1} in G_W, as cyclic words); DR₁(u) = {u} ∪ Lad(u) ∪ Brick(u) is Round 41's
one-layer enumeration (u = the Dehn reduction of s). A component line is *exact at cap L* if every partner of length ≤ L is
connected to s inside the cap-L undirected ball.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Proposition B (one attached layer is impossible when 2P₂ < n).** C(7), 2P₂ < n, u strongly reduced, v Dehn-reduced: no reduced non-singular annular diagram between u and v consists of a shell-free core (ladder or brick wall) plus regions attached along single arcs of the core's inner word. For 2P₂ ≥ n every attached region straddles at most one junction of the core (a 2-shell). (§1.2) | proved; counting core Lean (`ACResearch.Round44.ExactShell.attached_region_needs_two_junctions`, `exists_consecutive_inside`, `arc_gt_half`) |
| 2 | **Peeling set-up and covering lemma.** Shells of a diagram with strongly reduced u lie on v; peeling them terminates in a shell-free core; no core region can have its whole inner edge covered by one peeled region; a disc component Y of the peeled part has #(regions of Y without a v-arc) ≤ #(δ-shells of Y) when 2P₂ < n. (§1.3) | proved on paper (sketch for the Y-count: hypotheses listed); arithmetic Lean (`disc_shell_count`, `disc_component_bound`) |
| 3 | **The double cap is curvature-neutral.** Two adjacent 3-shells over one fully covered ladder column contribute +1 +1 + 0 − 1 − 1 = 0 to the curvature identity, so no argument that uses only the curvature identity, shell counts and Dehn-reducedness can bound the peeling depth for C(7) ∖ P3. **Theorem DR for C(7) ∖ P3 remains open.** (§1.3) | proved (obstruction to the method); Lean `double_cap_balance` |
| 4 | **DR₁ is incomplete for C(7) ∖ P3 classes with 2P₂ ≥ n.** 65 explicit pairs (u, v) in 15 of 123 random classes with 2P₂ ≥ n (n = 24–27): v Dehn-reduced, conjugate to u, v ∉ DR₁(u) (one relator move from a two-column ladder); all 65 joined to u at cap max(\|u\|,\|v\|) + 0…5 (`open42 --mincap`), all 65 joining caps confirmed by an independent Python BFS. E.g. W = xxxxxxxxxxxyyyXYXXYYYYYYY, u = YYxxxxxxxxxx, v = yyyyxxyxYYYXyyyXYXXYYxxyx. In 300 random closure lines with 2P₂ ≥ n (V20b bwl 27) no partner of length ≤ 27 appears between cap 27 and cap min(60, 27 + 2m + 4) (235 complete comparisons, 65 partial at the ball budget). (§1.4) | computed (construction in Python; joining caps by two programs; the 300-line comparison: cap-27 balls by two programs, the bigger balls by open42 only) |
| 5 | **Conjecture C7-DR is false: double caps exist for 2P₂ < n, so DR₁ is incomplete there too.** A targeted search builds double caps from their inner vertex and closes them with two-column ladders: in 6 of 2,000 random V20b bwl 27 classes with 2P₂ < n it finds 18 pairs (u strongly reduced, v Dehn-reduced, v ∉ DR₁(u)), all joined at cap max(\|u\|, \|v\|) + 0…5 (`open42 --mincap`; 18 of 18 confirmed by an independent Python BFS; word properties re-checked from the definitions by a third program). E.g. W = xxxxxxxxxxyxxyxyyXXyXXXXY (n 25, m 9, P₂ 12, P₃ 15), u = yxyyXXyXXXyyXXyXX, v = yxxyxyyXXyXXyxyyXXyXXXXYYXX (\|v\| = 27, joined only at cap 28). None in 2,000 E562 bwl 34 classes or in the 196 classes of the earlier searches; none of the 18 pairs lies in a closure component. (The first, random double-cap search was vacuous: all 2,182,758 discs trivial.) (§1.5) | computed (search in Python; joining caps by two programs, word properties by a third) |
| 6 | **Census of all closures by piece structure** (F₃ bwl 21, V20b bwl 25/26/27, V22 bwl 24, E562 bwl 32): non-C(7) lines are 5.2–40.7 % of the lines (C(6) 3.6–28.5 %, C(5) 0.8–10.6 %, C(4) ≤ 1.3 %, C(3) ≤ 0.4 %, C(2): 5 + 3 lines); C(7) ∖ P3 with 2P₂ ≥ n: 0.4–1.1 %. P3 counts agree with Rounds 41–42. (§2.1) | computed (two implementations agree on 300 classes) |
| 7 | **Where exactness fails.** All 495 lines (251 components) of F₃ bwl 21 that Round 38 found not exact at cap 26 are **non-P3**: 487 non-C(7) (120 with a start word > 26), 5 C(7) ∖ P3 with 2P₂ < n (3 distinct; explained by \|DR₁\| = 2, ball = DR₁), 3 with 2P₂ ≥ n. Every argument fails on the non-C(7) lines. The first (smallest n) is F₃ C(4) W = xxxyXXYxxyy (n 11), s = xyxyxyxyxY: a partner t of length 26 joins s only at cap 27. The most extreme is the C(2) class W = xxxxxyXXyxxxxxyXXyy (n 19, m 10 > n/2, W a product of two pieces), s = xxxyxxxyXXyxxYXXXYXyxyxxy: partners of length ≤ 26 join only at cap 30 (excess 5). On the 134 recomputed non-exact components the joining cap exceeds max(\|s\|, \|t\|) by at most 2m (largest excess 14, m = 11). (§2.2–2.3) | computed (Round 38's scan reclassified; balls + `--mincap`) |
| 8 | **Non-C(7) sample** (300 random lines of V20b bwl 27 / F₃ bwl 21, cap L vs L + 2m + 4): no partner ≤ L only in the bigger ball; \|DR in the big ball\| = 1 on 293 lines, ≥ 2 on 6 (E0 fails), 0 on 1 (budget). (§2.2) | computed (bounded) |
| 9 | **E562 bwl 34 L 34 is a certified closure** (the next closure; chosen over V20b bwl 28 by a size estimate): two checkpointed segments (40 + 12 min), 1,283,358 nodes, 543,586 components, 549,833 T(2,P) end states **all in D** (C++ and an independent Python check), frame/torus-key coincidences outside D 0, HUBESC/HUBOPEN 0, FAMESC 0, FAMOPEN 0, INFSTAB empty; all 385,863 P3 pairs exact at L = 34 (382,893 with \|DR\| = 1, the rest joined at K ≤ 31, so no `--capcls` iteration is needed); contains every class of E562 bwl 32. No elimination candidate. Finite parameters: **not a disproof**. (§3) | computed (C++ BFS + Python sigcheck + determinism vs Round 40; certificate lines checked by two programs) |

## 1. Question 1: Theorem DR for C(7) ∖ P3 via shells

### 1.1 Set-up

Let M be a reduced annular diagram with outer label u and inner label v, non-singular (the singular case is the bead chain of Round 41
§2), with degree-2 vertices deleted; e(D), i(D) = boundary and interior edges of a region D. Round 43's Proposition A: the curvature
identity Σ_v (6 − 2d(v)) + Σ_D (6 − i(D) − 2e(D)) = 0; interior regions have i ≥ 7 (C(7)); a *shell* (e = 1, i ≤ 3) has an arc that is
an i-site of u or v; with no shell M is a ladder or a brick wall (all vertices of degree 3, regions (2,2) or (1,4)).

If u is strongly reduced it has no 3-site, so **every shell of every such diagram lies on v**. Removing a shell D with arc δ ⊂ v
replaces δ by the complementary path π (a product of i(D) ≤ 3 pieces); the result is again a reduced annular diagram with outer label u,
whose shells again lie on the inner side. Peeling terminates (the area drops) in a shell-free core N between u and a word w; N is a
ladder or a brick wall (Proposition A (4)). The peeled regions form the *peeled part* P = M ∖ N. A *junction* is a point of w where an
interior edge of N ends.

### 1.2 Proposition B (proved; Lean counting core)

**Proposition B.** Let W be C(7), u strongly reduced, v Dehn-reduced, and M = N ∪ D₁ ∪ … ∪ D_k as above where every region D_j of the
peeled part meets N along one arc π_j ⊂ w, has one boundary arc δ_j ⊂ v (e(D_j) = 1), and no two D_j share an edge.
(a) If 2P₂ < n then k = 0, i.e. M = N is a ladder or a brick wall and v ∈ DR₁(u).
(b) If 2P₂ ≥ n then every π_j contains at most one junction in its interior (D_j is a 2-shell straddling one junction, or a 1-shell).

*Proof.* In M the vertices strictly inside π_j are exactly the junctions of N inside π_j (other points of w have degree 2), and the two
ends of π_j have degree 3. So i(D_j) = 1 + k_j with k_j = #(junctions inside π_j), and π_j is a product of i(D_j) pieces (interior
edges of a reduced diagram are pieces), |π_j| ≤ P_{1+k_j}. The boundary label of D_j is in R, so |π_j| + |δ_j| = n; δ_j is a subword of
v and of an element of R, so |δ_j| ≤ n/2 (v Dehn-reduced) and |π_j| ≥ n/2. If k_j ≤ 1 then |π_j| ≤ P₂ < n/2 when 2P₂ < n, a
contradiction; hence k_j ≥ 2 (Lean `attached_region_needs_two_junctions`, with `arc_gt_half`). Two junctions inside π_j give two
*consecutive* junctions z < z′ inside π_j (Lean `exists_consecutive_inside`), so the edge c of w between z and z′ lies inside π_j; it is
the inner edge of one region C of N, and in M it is one edge, shared by C and D_j alone (the π_j are disjoint). If C is a ladder column
((e, i) = (2, 2) in N, outer arc a ⊂ u), in M it has (e, i) = (1, 3): a·(three pieces) ∈ R, a 3-site of u — impossible. If C is an
inner brick ((1, 4) in N, its only boundary arc c on w), in M it is an interior region with 5 piece edges — impossible by C(7).
Outer bricks do not meet w. So no D_j exists. For (b) the same covering argument excludes k_j ≥ 2. ∎

The same covering argument gives the **covering lemma** used below: *no region of N can have its whole inner edge covered by a single
region of the peeled part* (it would become a (1,3) column, a 3-site of u, or a 5-piece interior brick). A region of N whose inner
edge is covered by two regions of P becomes (1, 4) (a 4-site of u, allowed) — this is the double cap.

### 1.3 Several peeled regions: disc components and the double cap

Proposition B treats a peeled part of disjoint single regions. In general the components Y of P (regions joined by shared edges) are
discs attached to N along an arc π_Y ⊂ w with the rest of their boundary δ_Y on v (a component going all the way round would be an
annular diagram between w and v; then the same question recurs with u replaced by w, which need not be strongly reduced). Counting the
curvature inside Y (Euler characteristic 1: total 6): vertex terms ≤ 0; a region of Y with no edge on δ_Y is interior in M, so i_M ≥ 7,
and by the covering lemma each of its π-arcs contains at most one junction, which leaves i_Y ≥ 5 for one π-arc (and ≤ −1 in general):
term ≤ −1; a *δ-shell* (one arc, on δ_Y, i ≤ 3) has i = 3 when 2P₂ < n (i ≤ 2 would give an arc > n/2 on v): term + 1; the regions
at the two corners of Y have terms ≤ cc ≤ 3; all others ≤ 0. Hence (Lean `disc_shell_count`, the arithmetic; the diagram facts are
the ones just listed, on paper)

  #(regions of Y without an edge on v) + 6 ≤ #(δ-shells of Y) + Σ_{corner regions} cc,

and since Y has two corners with cc ≤ 3: **#(regions of Y without an edge on v) ≤ #(δ-shells of Y)** (2P₂ < n; Lean
`disc_component_bound`). This bounds the
area of P linearly in |v| (δ-shells have arcs ≥ n − P₃ on v), as Proposition A already bounds the area of M, but it does not force
P = ∅ (equality holds for the double cap below: no region without a v-edge, no δ-shell, two corner regions with term 3 each).
The smallest configuration that survives all these counts is the **double cap**: on a ladder from u to w with columns C_j, C_{j+1}, C_{j+2} (inner edges c_j, c_{j+1} = q₂q₄, c_{j+2}), two shells
  D′ = q₁ q₂ q₃ d′⁻¹,  D″ = q₄ q₅ d″⁻¹ q₃⁻¹  (in R),  q₁ a terminal part of c_j, q₅ an initial part of c_{j+2},
with v = w[q₁q₂q₄q₅ → d′d″], |d′|, |d″| ≤ n/2. The curvature terms are +1, +1 (D′, D″: (1,3)), 0 (C_{j+1}: (1,4), u-arc a 4-site),
−1, −1 (C_j, C_{j+2}: (2,3)), all vertices of degree 3: **total 0** (Lean `double_cap_balance`). The configuration violates none of
C(7), strong reducedness of u (C_{j+1} gives only a 4-site), Dehn-reducedness of v (needs 2P₃ ≥ n, i.e. exactly the non-P3 case) or the
covering lemma. So a proof of "DR(s) = DR₁(s)" (or of any finite multi-layer enumeration DR_k) for C(7) ∖ P3 must use the words
themselves (which pieces can be adjacent), not only the curvature identity. At the word level the double cap is rare but real: it
closes with a two-column ladder in 6 of 2,000 random V20b bwl 27 classes with 2P₂ < n and gives Dehn-reduced partners outside DR₁
(§1.5, computed). **So DR₁ is not the set of Dehn-reduced partners for C(7) ∖ P3 even when 2P₂ < n, and Theorem DR for C(7) ∖ P3
is open**; Proposition B is its one-layer case, and a complete enumeration must contain at least the double caps.

### 1.4 2P₂ ≥ n: the one-layer enumeration is incomplete (computed)

`experiments/round44_exact_shell.py twolayer SEED NSPLIT CLSFILE` builds two-column ladders u = a₁a₂, w = c₁c₂ from random splits
r₁ = a₁ f₁ c₁⁻¹ f₀⁻¹, r₂ = a₂ f₀ c₂⁻¹ f₁⁻¹ (f₀, f₁ pieces), keeps u Dehn-reduced and not a proper power, applies every single relator move
to w (a cyclic subword π with π·q ∈ R replaced by q⁻¹) and reports v Dehn-reduced, v ≠ u, v ∉ DR₁(u) (DR₁ = `round41_exact_dr.Rel.DR`).
Run 1 (100 classes, 50 with 2P₂ < n and 50 with 2P₂ ≥ n, from the C(7) ∖ P3 classes of the closures; 300 splits each; 111,460
ladders, 49,632 with u Dehn-reduced): **27 distinct pairs, in 6 classes, all with 2P₂ ≥ n** (26 with u strongly reduced), **none with
2P₂ < n**. Every v found has 3-sites. Checks: `open42 --mincap` (C++ undirected balls) on all 27 pairs: v lies in the
ball of u at cap max(|u|, |v|) + 1…5 (balls of 4–42 words), so v really is a Dehn-reduced partner outside DR₁; an independent
Python ball computation (`round44_exact_shell.py pycheck`, relator moves on cyclic words, no shared code with open42) confirms all 27
joining caps (v not in the ball at cap K − 1, in the ball at cap K). Run 2 (250 random classes, 31 of them also in run 1; seed 46, 200 splits; it stopped in
class 210 on a bug of the random split generator — `randint` with an empty range when F₀ + F₁ ≥ n − 1 — fixed by skipping such
splits, which leaves the random sequence of classes 1–209 unchanged; the stopping point was located by replaying the random
sequence) and run 2b (classes 208–250 with the fixed program, seed 46): **17 + 21 further pairs in 6 + 4 classes, again all with
2P₂ ≥ n** (n = 24–27; one class also gave pairs in run 1), none in the 150 classes with 2P₂ < n; all 38 joined (cap max(|u|, |v|) + 0…5, balls of 4–196 words), 38 of 38
confirmed by the Python BFS. Run 2b's counters: 94,902 relator moves gave a Dehn-reduced v, 92,801 of them in DR₁(u), none equal to u.
In total **65 distinct pairs in 15 of the 123 distinct tested classes with 2P₂ ≥ n**. Examples
(results/round44_exact_twolayer.txt has all 65 with w and the 3-sites of v):

| W (n, m, P₂, P₃) | u | v | joining cap |
|---|---|---|---|
| xxxxxxxxxxxyyyXYXXYYYYYYY (25, 10, 16, 18) | YYxxxxxxxxxx | yyyyxxyxYYYXyyyXYXXYYxxyx | 26 = max + 1 |
| xxxxxxyxYYYYxyXYYYYxyXXYYXY (27, 7, 14, 17) | XXXXXyxyXXXXXXy | XYXXXXXXyxyyxYYYYxyXXYxYYYYxyX | 31 = max + 1 |
| xxxxxxyxYYYYxyXYYYYxyXXYYXY | YXYxxxxxxxxxxxx | XYYXYxxxxxxyxxYXyyyyyyxxYXyyyy | 31 = max + 1 |

So for these classes the one-layer enumeration cannot certify anything; a two-layer enumeration (ladder + 2-shells straddling one
junction, as Proposition B (b) allows) is the natural next object. Effect on earlier claims: none (Rounds 41–43 certified only P3 lines;
the classes with 2P₂ ≥ n carry 5,673 lines (4,368 pairs) of V20b bwl 27). The 12 lines with 2P₂ ≥ n among Round 43's 136 distinct 3-site lines
have short partners only (ball = DR₁ there).

**How often does this reach the closure lines?** (step `ge`; computed, bounded.) 300 random lines of V20b bwl 27 with C(7) ∖ P3
and 2P₂ ≥ n (the GE lines of results/round44_exact_samples.txt): the words of length ≤ 27 in the component at cap 27 versus at cap
min(60, 27 + 2m + 4) (`open42 --ballwords`, budget 300,000 words). **No line gains a partner of length ≤ 27 at the bigger cap**
(0 NONEXACT lines); 65 of the bigger balls stopped at the budget (13 of them before reaching every cap-27 word), so for those 65
lines the comparison is partial. 298 components contain one Dehn-reduced word of length ≤ 27 and 2 contain two, already joined at
cap 27 (e.g. W = xxxxxxyxxxxxyXXXXXYXXyXyxYY: XXXXXXXXXXYxY and XXXXXXyyXYxYXXYXXyXyxYYxY). Second check: `round44_exact_shell.py
ballpy` (Python, the forward moves of `pycheck`, no shared code with open42) reproduces all 300 cap-27 balls word for word; of the
bigger balls it can check only 1 (the others have more than 3,000 words or a cap at which other moves can stay under the cap), so
the bigger caps rest on open42 alone. This says that the pairs above are rare among the closure lines, not that those lines are
exact: it is a comparison of two finite caps.

### 1.5 2P₂ < n: searches for a counterexample (computed; the targeted search finds 18 pairs)

* `twolayer`: the 196 distinct classes with 2P₂ < n (run 1: 50, run 2: 150, 4 in both): **0 findings**. Not vacuous: in run 1
  (rerun with counters, output otherwise identical) 100,820 relator moves on the 50 classes gave a Dehn-reduced v (84,254 with u
  strongly reduced), every one in DR₁(u). One relator move on a ladder cannot produce a double cap, which is why these searches missed
  the counterexamples found below.
* `doublecap SEED NSPLIT CLSFILE`: on the same ladders, every two-region disc attached along π = P·Q of w with r′ = P q₃ d′⁻¹,
  r″ = Q d″⁻¹ q₃⁻¹ ∈ R (q₃ a piece, |d′|, |d″| ≤ n/2), v = w[π → d′d″]; contains the double caps of §1.3. 200 entries (the 196
  classes with 2P₂ < n of the `twolayer` runs; seed 48, 60 splits): 62,629 ladders, 28,473 with u Dehn-reduced (27,197 strongly
  reduced): 0 Dehn-reduced v outside DR₁(u). **But the denominators** (counters added afterwards; the rerun reproduces the output line
  for line): 2,182,758 discs were attached and **every one gave v = u** — the disc is just the two ladder columns read from the inside.
  So no non-trivial double cap (or any other non-trivial two-region disc) occurs on random two-column ladders, and this search does
  not test the double cap at all.
* **Targeted double caps** (`capvertex CLSFILE`): build the double cap from its inner vertex x, where q₂ (D′|C_{j+1}), q₃ (D′|D″) and
  q₄ (D″|C_{j+1}) meet. Reading every region counterclockwise (w left to right, v above w), the necessary word conditions are
  r′ = q₁q₂q₃e′, r″ = q₃⁻¹q₄q₅e″, r_C = q₄⁻¹q₂⁻¹·g·a·h ∈ R with q₁, …, q₅, g, h pieces (g, h the rungs f_j, f_{j+1}),
  1 ≤ |e′|, |e″|, |a| ≤ n/2, d′d″ = e′⁻¹e″⁻¹ without a subword > n/2 of a relator (v Dehn-reduced), a not a 3-site (u strongly
  reduced); and at the outer vertices y (g, q₁, q₂) and z (h, q₄, q₅) the regions on the far side of the rungs must read g⁻¹q₁⁻¹ and
  q₅⁻¹h⁻¹, so both words must be relator subwords — whatever the core is. Results:

  | classes | realisations of x (classes) | y possible | z possible | y and z | two-column closures, u strongly reduced, v Dehn-reduced | v ∉ DR₁(u) |
  |---|---|---|---|---|---|---|
  | 196 with 2P₂ < n (the `twolayer` classes) | 1,206 (17) | 85 | 85 | 0 | 0 | 0 |
  | 2,000 random with 2P₂ < n, E562 bwl 34 | 4,446 (20) | 207 | 207 | 168 | 0 (168 closures, u never strongly reduced) | 0 |
  | 2,000 random with 2P₂ < n, V20b bwl 27 | 8,296 (119) | 2,958 | 2,958 | 2,206 | 202 | 198 = **18 distinct pairs in 6 classes** |
  | 123 with 2P₂ ≥ n (the `twolayer` classes) | 12,816 (48) | 4,975 | 4,975 | 2,622 | 320 | 320 = **17 distinct pairs in 3 classes** |

  Closing with a two-column ladder means C_j = C_{j+2}: u = a·a_j, v = d′d″c′ with r_j = g⁻¹q₁⁻¹c′⁻¹q₅⁻¹h⁻¹a_j ∈ R. **All 35 pairs are
  genuine**: `open42 --mincap` joins v to u at cap max(|u|, |v|) + 0…5 (2P₂ < n) resp. + 1…3 (2P₂ ≥ n), and `pycheck` confirms all
  35 joining caps; none of them is among the 65 one-move pairs of §1.4. For the 18 pairs with 2P₂ < n a third program written from
  the definitions (`experiments/round44_exact_indep.py`: pieces by pairwise prefixes, P_k by dynamic programming, Dehn-reducedness and
  3-sites by brute force) confirms C(7), not P3, 2P₂ < n, u strongly reduced and not a proper power, v Dehn-reduced (18 of 18); only
  "v ∉ DR₁(u)" rests on Round 41's enumeration alone. The 6 classes with 2P₂ < n (C(7), not P3, not proper powers) are xxxxxxxxxxyxxyxyyXXyXXXXY, xxxxxxxxxxyyXXXYXXXYYXyyy, xxxxxxxxxyXYYXXYYYxyxYxyXYY,
  xxxxxxxxxyxYYYYYXYXYYxyyyXY, xxxxxxyxxyXyxyXyyXYYXYxYXXY, xxxxxyxxyxxyXXXYxyyyyXyyXy. Examples:

  | W (n, m, P₂, P₃) | u | v | joining cap |
  |---|---|---|---|
  | xxxxxxxxxxyxxyxyyXXyXXXXY (25, 9, 12, 15) | yxyyXXyXXXyyXXyXX | yxxyxyyXXyXXyxyyXXyXXXXYYXX | 28 = max + 1 |
  | xxxxxyxxyxxyXXXYxyyyyXyyXy (26, 6, 11, 14) | XXXYxyyyyXyXyxxxYXX | yyyyXyyXyxxxYXXXXXYxYYxYXyy | 29 = max + 2 |
  | xxxxxxxxxxyyXXXYXXXYYXyyy (25, 9, 12, 16) | xxxYYXXXXXXXY | YXXXYYXyyyXYYYxyyxxxYXyyyxxxx | 34 = max + 5 |
  | xxxxxxxxxxxyyyXYXXYYYYYYY (25, 10, 16, 18) | YXXYYYYYYYXXyyyyyyyx | yyyxxyxYYYXXyyyXYXXYYYYX | (2P₂ ≥ n) |

  In the first row DR₁(u) = {u}: Proposition E0 applied to DR₁ would declare the component of u exact for every L, but the partner v
  (|v| = 27) is joined to u only at cap 28, so the cap-27 component of u is **not** exact at L = 27 — the certificate that Conjecture
  C7-DR would have licensed is wrong on this line (computed: `open42 --mincap` and `pycheck`).
  Each of the 6 classes has exactly one component line in V20b bwl 27, and no DR₁ of those lines contains a u or v above, so these
  pairs do not make a closure line non-exact; but in the first two rows (and one more pair) a component of u at cap 27 would miss the
  partner v of length ≤ 27 — exactly the situation in which an escape could hide in a closure that contains u's conjugacy class.
* Round 43's 136 distinct lines with a 3-site in u (124 with 2P₂ < n): Dehn-reduced ball words = DR₁ on all (Round 43 §2.2).
* The 3 C(7) ∖ P3 lines with 2P₂ < n among Round 38's non-exact F₃ lines (§2.2): ball (cap 38–40, budget 400,000) Dehn-reduced words
  of length ≤ 26 = DR₁ (\|DR₁\| = 2 on all three: the second Dehn-reduced partner is a ladder partner that needs a cap above 26).
* Synthetic test words (relator-rich products of long R-subwords, 300 words, `gen` + `compare`): 0 ball-only words (weak: small balls).

**Conjecture C7-DR** ("for C(7) classes with 2P₂ < n, DR(s) = DR₁(s) when the Dehn reduction u is strongly reduced", formulated at
the start of this round from Proposition B and the one-move searches) **is false** by the 18 pairs above (computed, two programs).
What survives is Proposition B (one layer of single attached regions is impossible) and the curvature balance; the next candidate is
DR₂(u) = DR₁(u) ∪ {double caps on the ladders and brick walls of u} (∪ larger caps?), whose completeness is open. Proposition E0 can
therefore not be applied to C(7) ∖ P3 lines on the basis of \|DR₁\| = 1 (the conditional step `c7dr1` was not run).
**No C(7) ∖ P3 line is certified in this round.**

## 2. Question 2: the lines that are not C(7)

### 2.1 Census (computed)

`experiments/round44_exact_pk.cpp` computes m, P₂, …, P₇ for every class of a closure (greedy factorisation; m, P₂, P₃, P₄ agree
with `round41_exact_dr.Rel` on 300 E562 classes; the P3 line counts agree with Rounds 41–42 for every closure). Lines (with
multiplicity) by piece structure:

| closure | lines | P3 | C(7)∖P3, 2P₂<n | C(7)∖P3, 2P₂≥n | C(6) | C(5) | C(4) | C(3) | C(2) |
|---|---|---|---|---|---|---|---|---|---|
| F₃ bwl 21 L 26 | 81,020 | 32.6 % | 36.9 % | 0.4 % (288) | 21.7 % | 7.2 % | 1.0 % (808) | 0.2 % (137) | 5 |
| V20b bwl 25 L 26 | 212,740 | 38.9 % | 38.1 % | 0.4 % (881) | 16.0 % | 5.3 % | 1.3 % | 0.1 % | 0 |
| V20b bwl 26 L 26 | 378,975 | 38.5 % | 38.6 % | 0.5 % (1,708) | 15.8 % | 5.4 % | 1.2 % | 0.1 % | 0 |
| V20b bwl 27 L 27 | 1,574,993 | 55.9 % | 31.1 % | 0.4 % (5,673) | 9.1 % | 2.8 % | 0.7 % | 550 | 3 |
| V22 bwl 24 L 28 | 12,002 | 10.9 % | 47.3 % | 1.1 % (128) | 28.5 % | 10.6 % | 1.2 % | 0.4 % | 0 |
| E562 bwl 32 L 32 | 103,131 | 67.9 % | 26.4 % | 0.5 % (514) | 3.6 % | 0.8 % | 0.8 % | 0 | 0 |

(No class is a proper power.) The C(2) classes are W = xxxxxyXXyxxxxxyXXyy, xxxxyXXXYxxxxyXXXYY (F₃) and xxxxxxxyXXXXyxxxxxxxyXXXXyy,
xxxxxxyXXXXXYxxxxxxyXXXXXYY (V20b): W = A·A′ with a piece of length m = 10 (n = 19) resp. 14 (n = 27) > n/2, so W is a product of two
pieces; two elements of R then share more than half their length, so even Dehn reduction is ambiguous (a long subword can be
replaced in two ways).

For non-C(7) classes there is no curvature argument at all: interior regions may have i ≤ 6, Proposition A fails, and the set of
Dehn-reduced partners need not be finite. So Proposition E0 ("a unique Dehn-reduced partner makes the component exact for every L")
is still valid as an implication but its hypothesis cannot be verified by any enumeration we have.

### 2.2 Which lines are not exact (computed)

* **Round 38's full scan of F₃ bwl 21** (`results/round38_coverage_scan30.txt`: every component line, cap 30 vs 26) found 495 lines
  (251 components) that gain partners of length ≤ 26 at cap 30 (Round 38 reprocessed them: nothing outside D). Classified here by piece
  structure (`pk` + `round41_exact_dr.Rel`):

| class type | lines (distinct) with start ≤ 26 | lines (distinct) with start > 26 |
|---|---|---|
| P3 | 0 | 0 |
| C(7) ∖ P3, 2P₂ < n | 5 (3) | 0 |
| C(7) ∖ P3, 2P₂ ≥ n | 3 (3) | 0 |
| C(6) | 34 (26) | 14 (14) |
| C(5) | 122 (47) | 85 (85) |
| C(4) | 109 (27) | 18 (18) |
| C(3) | 97 (20) | 3 (3) |
| C(2) | 5 (5) | 0 |

  So non-exactness at the closure cap is concentrated in the non-C(7) classes (98.4 % of the lines), and **no P3 line is non-exact**,
  as Theorems 3′/DR predict. The 3 C(7) ∖ P3 lines with 2P₂ < n are explained by DR₁ (\|DR₁\| = 2; §1.5).
  **Is the Theorem 3′ cap max(|s|, |t|) + 2m still enough on these lines?** Recomputing the 251 components (balls of s at cap
  max(26, |s|) and max(30, |s|), budget 300,000; `open42 --ballwords`) gives a new partner t of length ≤ 26 on 134 of them (the others
  are long-start components, whose small ball already has cap |s| > 26, or differ only through the budget); the joining cap of s and
  the shortest new t (`open42 --mincap`) exceeds max(|s|, |t|) by 1–6 on 132 components and by 14 on the two lines of the C(4)
  class W = xxxxxyXYYXyXYYXyXYYXy (n 21, m 11 > n/2; s = xyxyxyxYXyXYYXyy, t = xyxyxyxyyXYYXyXY, joining cap 30), and by **at most 2m
  on all 134** (C(2) 5, C(3) 20, C(4) 29, C(5) 48, C(6) 26, C(7) ∖ P3 6; closest to 2m: W = xxyxYYXyyXYXyxYY, s = xyxYYXyxYYY,
  t = xxxxyxYYxYXXyyXYXXXyxYY, excess 6, 2m = 10). So on every non-exact line measured, the failure is a cap above L, not a partner beyond max + 2m (computed, bounded:
  one t per component, caps ≤ 30).
* **Random non-C(7) sample** (150 lines each of V20b bwl 27 (L 27) and F₃ bwl 21 (L 26), the lines are in
  results/round44_exact_samples.txt): undirected balls at cap L and at cap min(60, L + 2m + 4), budget 300,000 (`open42 --ballwords`):
  no partner of length ≤ L appears only in the bigger ball (115 + 109 of the big balls are complete; 9 + 30 big balls at the budget miss
  words of the small ball). Dehn-reduced words of length ≤ L in the big ball: 1 on 293 lines, 2 on 4, ≥ 3 on 2, 0 on 1 (budget). Lines with several
  Dehn-reduced partners (where E0 cannot apply): V20b C(5) W = xxxxxxxxyxYxxxxyy (n 17), C(6) W = xxxxxxxxxxyXXXXXYYXXXXyyy, F₃ C(5)
  W = xxxxxxxxxyXXYYYYXyyyy, xxxxxxxyxYYxyxYXyy (4 Dehn-reduced partners of lengths 17–19), xxxxxxyxYxyyxYXyXY, xxxxxxxxxyxYxyyxYxyXY;
  all exact up to the bigger cap.
* **The C(2) lines** (8 lines): cap L vs cap L + 2m + 4 (50 / 59): the two F₃ lines of W = xxxxxyXXyxxxxxyXXyy with
  s₁ = xxxyxxxyXXyxxYXXXYXyxyxxy and s₂ = xxxxxyxxxyxxyxyXYXXXXXy are **not exact at cap 26**: 3 resp. 10 partners of length ≤ 26
  join only at cap 30 (s₁, excess 5 over max(|s|,|t|)) resp. 28 (`open42 --mincap`), and they are partners of the third component
  of the same class (s₀ = xxxYXYxyXXyy): the three cap-26 components of this class are one family. This is one of Round 38's 495
  lines (reprocessed there at cap 30 with nothing outside D). The three V20b C(2) lines are exact up to cap 59 (balls at budget).

### 2.3 The first lines where every argument fails

Ordered by the strength of the available argument:
1. P3: certified (Theorem 3′ + Theorem DR + E0; Rounds 41–43).
2. C(7) ∖ P3 with 2P₂ < n: Proposition B proves the one-layer case, but DR₁ is incomplete (closed double caps, §1.5); full DR open.
   Non-exact lines seen in a closure: 3 components, all explained by DR₁. Three double-cap pairs of §1.5 (both words ≤ 27, joined
   only at caps 28–29) would make a cap-27 component non-exact if the closure contained their conjugacy class (V20b bwl 27 does not:
   each of their classes has one component line there, of another conjugacy class).
3. C(7) ∖ P3 with 2P₂ ≥ n: DR₁ provably incomplete (§1.4); a two-layer enumeration is needed.
4. Not C(7): no area bound, no enumeration; E0's hypothesis is not checkable. **The first line where every argument fails** (smallest
   n among lines that are actually not exact at their cap): F₃ C(4) W = xxxyXXYxxyy (n 11, m 3), s = xyxyxyxyxY — 2,649 partners of
   length ≤ 26 at cap 26, 2,650 at cap 30; the extra partner t = xxxyxyXXYXYYXXYXXyxYXYXYXy (|t| = 26) joins s only at cap 27
   (`open42 --mincap`); and the C(5) line W = xxxyXXyyXXY, s = xyXyXyXyxY (2,617 → 2,623 partners; t = xxxyxyXXyXXXyyXyXYxYxYXYxY joins
   at cap 27). The most extreme: the C(2) class W = xxxxxyXXyxxxxxyXXyy above (three components, one family, joined at caps 28–30).
   All 251 non-exact F₃ components were reprocessed by Round 38 at cap 30: no end state outside D; cap 30 is not a bound.

## 3. Question 3: the next closure, E562 bwl 34 L 34

### 3.1 Choice (size estimate)

V20b bwl 27 L 27 (2,366,492 nodes, 1,574,993 component lines, end checkpoint 1.2 GB) already ran into the 3 GB limit in Round 43
(`std::bad_alloc` before a memory fix); the growth bwl 25 → 26 → 27 (×1.8, ×4.2 in lines, L 26 → 27 in the last step) puts bwl 28 L 28
at roughly 4× bwl 27 (≈ 9 M nodes), far beyond the 3 GB limit. E562 bwl 32 L 32 had 226,675 nodes (434 s, Round 40) and Round 40's
aborted bwl 34 L 34 run processed 350,000 nodes in 752 s without anything outside D; the node rate and the memory per node (≈ 1 KB)
put the full bwl 34 L 34 run at 1–2 M nodes, ≈ 1.5–2.5 GB. So E562 bwl 34 L 34 was chosen.

### 3.2 The segmented run (computed)

`round44_exact_runs.sh seg1` (Dec 15, 19:39:15–20:19:23 UTC, time checkpoint after 2,401 s before node 1,012,500 of 1,112,551;
`runs/ck1.bin`, 530,889,145 bytes) and `segR 1` (20:19:34–20:31:15, resumed in 4.8 s, queue exhausted at 3,092 s cumulative; end
checkpoint `runs/ck2.bin`, 633,268,388 bytes, md5 186b7d1b…). Options: Round 40/41's E562 options (`--wl 22 --bwl 34 --L 34
--budget 20000 --depth 60 --hub --hslack 4 --hbudget 30000 --reenter --twl 40 --symbfs --symconnect --descend --mcap 100000`, seeds
e562_A_c30 / e562_B_c29, the 12-element REF), node cap 8,000,000 (not reached), ulimit 3 GB (RSS 1.47 GB at the end of the queue). Result:

* **1,283,358 nodes, all processed** (depth ≤ 21; 21,472 torus re-entry nodes), 495,568 classes, **543,586 components (budget-full 0)**,
  3,023,029 recorded states;
* **T(2,P) end states: 549,833, reflection in D for all, OUTSIDE D 0**; 499,260 distinct end states (T(2,7) 424,812, T(2,5) 74,448);
  T(m,n) with m, n ≥ 3: 0; **frame coincidences outside D 0**; torus-key coincidences outside D 0;
* hubs: the 2 hub classes xxxxxyy, xxxxxxxyy, both Lemma-S partners with R ∉ D **separated exactly** (family keys differ, Lemma K;
  the same two HUBSEP lines as Rounds 39–40); HUBESC 0, HUBOPEN 0; no other event line;
* signature `runs/sig_e562_b34_L34_s2.txt` (260,733,698 bytes, md5 f2b7399a74bd1793dc52ee1018b70609), class dump
  `runs/cls_e562_b34_L34_s2.txt` (md5 d1f01a64b8653e40997d182f60bf538f).

Second checks: (i) `experiments/round44_exact_sigcheck.py` (independent Python, D generated from REF and −I, |D| = 12 checked) reads
the signature: 499,260 E lines, **0 outside D** (3 distinct reflections), 543,586 C lines, 1,283,358 N lines, and **all 95,167 classes
of E562 bwl 32 L 32** (Round 39's signature, md5 080a304e…) are classes of the new closure. (ii) Determinism: the progress trace
("node k / discovered") agrees line by line with Round 40's run with `--maxnodes 350000` up to the point where that run hit its node
cap (340 common progress points; the 228 differences all come after Round 40's discovered count reached 350,000).

Piece census of the new closure (`pk`): 543,586 lines: **P3 75.7 %** (411,631 lines, 385,863 distinct pairs), C(7) ∖ P3 21.0 %
(2P₂ < n 20.6 %, 2P₂ ≥ n 0.4 % = 2,114 lines), not C(7) 3.3 % (C(6) 2.3 %, C(5) 0.5 %, C(4) 0.5 %).

### 3.3 Phase 2, INFSTAB, separations (computed)

`round44_exact_runs.sh p2` (`open42 --famfromsig`, family test cap 38, budget 100,000; 51 s): 2,330,324 (component pair, τ) triples,
**with g outside D: 0** — FAMESC 0, FAMOPEN 0, nothing skipped; Stab(W) infinite or large: 0 classes (334 classes with a finite
|Stab(W)| > 1, 672 elements, handled inside the double cosets), so **INFSTAB is empty** and no separation is needed.

### 3.4 DR certification of the P3 pairs (computed; Theorem DR + Theorem 3′ + Proposition E0)

`round44_exact_runs.sh dr` takes the 385,863 distinct P3 pairs (W, s) of the closure (s = the minimal word of the component; 411,631
lines) and runs Round 42's certificate `round42_exact_drcert.py` (DR(s) = the Dehn reduction u of s with its ladder, bead and brick
partners; complete for P3 by Theorem DR, Rounds 41–43) in 4 chunks (20:33–20:50 UTC):

| \|DR(s)\| | 1 | 2 | 3 |
|---|---|---|---|
| pairs | 382,893 | 2,951 | 19 |

Every second partner is a ladder/bead partner (2,989 partner lines; no brick partner). The 382,893 pairs with \|DR\| = 1 are exact
partner sets for every L (Proposition E0). For the 2,989 pairs (u, v) of the other 2,970 components, `open42 --mincap` (6 s) gives the
least joining cap K: K = 14 (148), 16 (2,696), 21 (4), 25 (3), 26 (4), 27 (14), 28 (9), 29 (43), 30 (15), 31 (53); **all joined, max K =
31 ≤ 34**; the excess K − max(\|u\|, \|v\|) is 0 on 2,896 pairs, at most 7, and **at most 2m on every pair** (as Theorem 3′ requires:
E\* = 2m). So **no P3 class needs a cap above L = 34**: the Theorem 3′ cap iteration (`--capcls` for every P3 class whose certificate
needs a cap above L) stops at step 0, the end checkpoint `runs/ck2.bin` is final, and **every P3 component of the closure is the exact
set of partners of length ≤ 34** (words of length ≤ 34 reach u or v by Dehn reduction, u and v are joined inside cap K ≤ 34). Second
check of the joining caps: `round41_exact_dr.py mincheck` (independent Python BFS) on 400 random MINCAP lines: **400 of 400 agree**
(there is no line with K > 34 to add).

Long start words: 5 components have a start word longer than 60 letters (the engine's packing limit), all of size 1: 2 are singleton
balls by the length argument (\|s\| > L + \|W\|), 3 went to the directed fallback and found no neighbour of length ≤ 34. For those 3
the undirected component is also {s}: by Round 38's Lemma 1 an undirected neighbour of s that is not a forward neighbour lies in
B(s) (length \|s\| + 2\|q\| + \|W\| > \|s\|) or C(s) (empty, since \|s\| > \|W\|) — proved, so these 3 components are exact cap-34 balls.

### 3.5 What is certified

| item | E562 bwl 34 L 34 (segments 1–2) | evidence |
|---|---|---|
| BFS complete | 1,283,358 nodes, all processed; node cap 8,000,000 not reached; frozen-family searches 543,586 (hit budget 0); budget-full components 0 | `runs/seg2.txt` (cumulative counters) |
| frame coincidences / escapes | checked at every node: frame coincidences outside D 0, torus-key coincidences outside D 0, coincidence elements 0, no ESCAPE / COINCIDENCE line | §3.2 |
| summary counts | frame-cap skips 0, torus tests at the level cap 0, node-cap skips 0, start words > 120 letters 0 | §3.2 |
| end states | 549,833 (499,260 distinct), all with reflection in D | C++ count + `round44_exact_sigcheck.py` (Python) |
| hub tests | 2 Lemma-S tests, both R ∉ D separated exactly (HUBSEP, Lemma K); HUBESC 0, HUBOPEN 0 | §3.2 |
| family test | FAMESC 0, FAMOPEN 0 (2,330,324 triples), nothing skipped | phase 2 (§3.3) |
| infinite stabiliser | INFSTAB empty | phase 2 (§3.3) |
| P3 components exact at L = 34 | all 385,863 pairs (382,893 with \|DR\| = 1; the others joined at K ≤ 31) | §3.4 |
| non-P3 components (24.3 % of the lines) | cap-34 undirected balls as the closure definition asks; **exactness not certified** (Questions 1–2) | — |

**So E562 bwl 34 L 34 is a certified closure in the sense of Round 42 §1.7** (P3 components exact; non-P3 components are the cap-34
balls): no end state outside D, no FAMESC, no ESCAPE/HUBESC, no INFSTAB class, hence **no elimination candidate**, and nothing has to go
through `round24_coordinator_acverify.py` / `round24_coordinator_chirality_replay.py`. This is a statement about one finite computation
with fixed parameters (wl ≤ 22, bwl ≤ 34, L = 34, the budgets of the command): it is **not a disproof** and says nothing about larger L
or bwl; "every end state in D" is a computed bound, not a finiteness statement.

## 4. Lean

`lean/ACResearch/Round44/ExactShell.lean` (namespace `ACResearch.Round44.ExactShell`; no `sorry`, no `native_decide`; `lake env lean`
4 s, no warnings; md5 c830dce1dbf9cb19489bc1e5cec9f5e7): `exists_consecutive_inside`, `arc_gt_half`, `attached_region_needs_two_junctions`, `disc_shell_count`, `disc_component_bound`
(axioms propext, Classical.choice, Quot.sound) and `double_cap_balance` (propext). They are the counting cores of §1.2–1.3; the diagram topology
(which regions and vertices exist, which edges are pieces) is on paper, as in Round 43.

## 5. Files and reproduction

Written this round (track exact only; no other file was edited):
- `research/round-44-exact.md` (this report);
- `experiments/round44_exact_runs.sh`: every step (`build`, `census`, `r38`, `nonc7`, `c2`, `twolayer`, `ge`, `capvertex`, `doublecap`,
  `seg1`, `segR K`, `capseg K FILE`, `sigcheck`, `p2`, `dr`, `caps TAG L`, `lean`; `c7dr1` is kept but not run);
  `WD=dir SIGS=dir bash experiments/round44_exact_runs.sh STEP`;
- `experiments/round44_exact_shell.py`: strongly reduced words, 3-sites, DR₁ comparisons (`compare`), the searches `twolayer`,
  `doublecap` and `capvertex` (targeted double caps), synthetic words (`gen`), census / Round 38 classification / ball comparisons
  (`census`, `r38`, `nccmp`, `ballin`, `newpairs`), the independent joining-cap check `pycheck` and the Python ball recomputation
  `ballpy`;
- `experiments/round44_exact_indep.py`: third check of the closed double caps with 2P₂ < n, written from the definitions (pieces by
  pairwise prefixes, P_k by dynamic programming, Dehn-reducedness and 3-sites by brute force);
- `experiments/round44_exact_pk.cpp`: m, P₂, …, P₇ and proper-power flag of every class (greedy factorisation);
- `experiments/round44_exact_sigcheck.py`: end states of a signature in D for any REF (|D| = 12 checked), class containment;
- `results/round44_exact_runs.txt`: commands, outputs, md5 sums, timings; `results/round44_exact_samples.txt`: the sampled lines and
  class lists; `results/round44_exact_twolayer.txt`: the Dehn-reduced partners outside DR₁ (one-move pairs and closed double caps) with both
  joining-cap checks;
  `results/round44_exact_e562b34.txt`: the E562 bwl 34 L 34 summary (segment logs, event lines, DR certificate lines);
- `lean/ACResearch/Round44/ExactShell.lean`.

The E562 bwl 34 L 34 signature, class dump and checkpoints are in the scratch directory only (sizes and md5 in the results file);
`seg1` + `segR 1` regenerate them (the BFS is deterministic: its progress trace agrees with Round 40's capped run up to that run's
node cap, §3.2).

## 6. Leads for Round 45

1. **DR₂ = DR₁ ∪ double caps for all of C(7) ∖ P3.** Conjecture C7-DR is false (§1.5): double caps close in 6 of 2,000 V20b
   classes with 2P₂ < n. Enumerate double caps on the ladders and brick walls of u (from the inner vertex, as `capvertex` does, then
   close with k-column ladders, not only k = 2), search for caps of three regions the same way, and compare DR₂ with large balls on
   the 35 witnesses and on Round 43's 142 3-site lines (136 distinct); a curvature argument that a cap layer over a double cap is impossible would make DR₂
   finite and complete, and then Proposition E0 certifies the C(7) ∖ P3 lines with \|DR₂\| = 1 (21–47 % of all lines).
2. **A two-layer enumeration for 2P₂ ≥ n.** Proposition B (b) says single attached regions are 2-shells straddling one junction;
   the 65 one-move witnesses of §1.4 are of this form, and the 17 closed double caps of §1.5 show that 3-shell caps occur too. Enumerate ladder + one layer of such 2-shells (finite: one junction per shell, arcs
   ≤ n/2) together with the double caps of lead 1, prove completeness for single-region components, and certify the 0.4–1.1 % of lines with 2P₂ ≥ n.
3. **Non-C(7) lines: a coverage scan of the certified V20b bwl 27 closure.** Round 38 scanned F₃ (495 non-exact lines, 98.4 % of them
   non-C(7), none P3); V20b bwl 27 has 199,000 non-C(7) lines and was never scanned. Run Round 38's cap L vs L + 4 scan on them
   (or on its non-C(7) classes with `--capcls` from Round 43's end checkpoint) and reprocess every non-exact component; then do the
   same for E562 bwl 34 (its non-C(7) share is small, 3.3 %).
