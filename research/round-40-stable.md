# Round 40 — `stable` track: the census of small contractible special polyhedra, Conjecture 4.1 up to V = 5, and R107's final test

**No disproof is claimed.** Nothing here separates a candidate from B³ in the stable (3-deformation) sense, and
nothing eliminates a candidate.

**Summary.**

* **Census (§1; computed, enumerator proved correct and validated by brute force for V ≤ 2, GAP for the undecided
  groups).** All special polyhedra with V ≤ 5 vertices: 11 / 173 / 5,929 / 405,607 / 39,115,002 classes for
  V = 1–5, of which 2 / 17 / 239 / 4,676 / 111,459 are contractible. All 4,934 contractible classes with V ≤ 4 lie in
  B³'s cap-6 component; **2,379 contractible classes with V = 5 do not** (the twisted ones among them are open).
* **Conjecture 4.1 holds for V ≤ 5 (§1.4; computed, 1,931 line certificates).** Every all-twisted contractible
  special polyhedron with V ≤ 5 (2 + 13 + 156 + 1,760; none with V = 1) has a finite quotient contradicting
  `Γ ≅ (ℤ/2)^{*(V+1)}` (index 2: 1,611, index 3: 293, S₄: 27); all certificates accepted, negative controls 0.
  Equivalently, `♮^k cone(RP²)` has no special spine with `k − 1` vertices for k ≤ 6. The conjecture is **open**.
* **Theory (§2; proved).** If Γ is free, the double cover `P̃` is a special spine of the handlebody `H_V` with 2V
  vertices and an involution of a rigid kind (Proposition 2.1); handlebodies have such spines (`H_1`: 3 with 2
  vertices, `H_2`: 12 with 3 and 907 with 4 vertices; computed), so the vertex count is no obstruction. The Whitehead
  graph of the cell words is always cubic and 3-edge-connected (proved for every special polyhedron), and Euler
  characteristic, orbifold Gauss–Bonnet, Lefschetz and the counting data are automatically satisfied — none of these
  can decide the conjecture; what is left is the involution (superadditivity of special complexity, §2.4, heuristic).
* **R107's final test is complete (§3; computed, certificates).** All 113,369 untested classes are certified
  non-free (battery 49,691; a new uncapped A₅ stage with Lemma 1.1 at degree 5 for every k: 63,678); Round 39's
  2,334 uncertified A₅-count verdicts now have line certificates. All 136,671 `tw ≤ 4` classes of R107's walk carry
  accepted line certificates. Nothing reaches the prover; nothing eliminates R107.
* **One degree-5 family across R107's class (§4; computed on samples, conjectured beyond).** All 500 sampled
  `tw = 2` members have `|Hom(Γ, A₅)| = 1,816`, and all 100 profiled ones the same 26 epimorphism classes onto A₅,
  each violating Lemma 1.1 at p = 3: one family certifies every sampled member. It reappears in 34 of 40 `tw = 3`
  members (as `Γ₂ * ℤ/2`, heuristically). B³'s `tw = 2` members are not uniform.
* **Residual floor (§5; computed).** The lookahead prover proves **313 of 313** positive-residual free classes of B³
  free, but never goes below the candidates' floors (R107 23, C4 20, V22 32, E562 50) — forced, since those classes are
  certified non-free. All 17 R107 floor members reduce to one 3-generator presentation, whose A₅-count (1,816, second
  check by direct enumeration) is the walk's.

Labels: **Lean**, **proved**, **computed** (command + independent second check), **conjectured**, **heuristic**,
**external**, **open**. Scratch directory `S=/tmp/claude-0/s/481689775154/scratchpad/stable40` (everything there can
be regenerated, §6). Notation as in [round-39-stable](round-39-stable.md): P a special polyhedron with V vertices,
`F` cells, `tw = tw(P)` twisted cells, `Γ = Γ(P) = ⟨non-tree edges | untwisted cell words, (twisted cell words)²⟩`,
"free" means `Γ ≅ (ℤ/2)^{*tw}`; P is contractible iff `F = V + 1` and `π₁(P) = 1`. "All-twisted" means
`tw = F = V + 1`. `k = tw`.

## 1. A census of all contractible special polyhedra with V ≤ 5 (Q1, evidence)

### 1.1 The enumerator (proved correct; computed; validated)

`experiments/round40_stable_enum.cpp` lists every connected special polyhedron with V vertices up to isomorphism, in
the slot encoding of Rounds 25/33 (a pairing of the 4V half-edges and, per pair, one of the 6 bijections of the other
three slots = sheets). Generation is orderly over BFS codes: from a start vertex with a labelling of its four slots,
the BFS code lists, vertex by vertex in BFS order and slot by slot, the partner (BFS index and slot) and the sheet
bijection; a newly met vertex gets the next index and the labelling induced by the edge. Every BFS code is generated
once, position by position, and a structure is kept iff its code is the minimum over all 24V (start, labelling)
pairs; partial structures are cut as soon as an alternative code is smaller on a prefix where both are determined.
The BFS code from a fixed start and labelling determines the labelled structure, and the minimum over starts and
labellings is an isomorphism invariant, so **each isomorphism class is output exactly once** (proved). Output codes
are Round 35's canonical codes (`round35_stable_mm.cpp`, `canon`), so they can be compared with every earlier list.
For each class the program traces the cells, computes the twist of each cell by Round 33/34 side transport (the
loop of `faces_info`), and for `χ = 1` (`F = V + 1`) builds the cellular presentation of `π₁` (BFS spanning tree,
non-tree edges), computes `|det|` of the exponent matrix (`H₁ = 0` iff 1) and runs Tietze eliminations; status `T`
means `π₁ = 1` by Tietze (so P is contractible: `χ = 1`, `π₁ = 1`, `H₂ = 0`), `U` means undecided (then GAP:
`round40_stable_census_gap.py`, Todd–Coxeter on the trivial subgroup, else low-index subgroups and quotients onto
A₅, PSL(2,7), A₆).

Checks (**computed**): (a) a brute-force enumeration of all labelled structures with `canon()` of Round 35
(`round40_stable_bruteval.cpp`) gives V = 1: 108 labelled → **11** classes, V = 2: 124,416 labelled → **173**
classes, equal to the enumerator's counts; (b) the output codes (all classes with `χ = 1`, `|det| = 1`: 2 / 17 / 239 /
4,676 / 111,460) are distinct within each V (`sort -u`); (c) every one of the 4,735 classes
with V ≤ 4 of B³'s cap-5 component (Round 38/39 BFS by T^{±1}, N^{±1} moves from Bing's house, an independent
generator) occurs in the census, with identical code; (d) the numbers of contractible classes per (V, tw) for V ≤ 4
equal those of B³'s cap-6 component (Round 39's BFS table, `b3cap6_bfs.out`), and the 1,760 all-twisted classes
with V = 5 are exactly the 1,760 `(5, 6)` classes of that component (codes compared); (e) at V = 5 the only
acyclic non-contractible class is a spine of the **Poincaré homology sphere** (GAP: `π₁` of order 120, untwisted),
in accordance with the known complexity 5 of `S³/P₁₂₀` [external: Matveev's tables]; (f) the twist computed by the
handlebody variant from `w(e)` (§2.2) agrees with the side transport on every class it saw.

| V | classes | `χ = 1` | `|det| = 1` | contractible: Tietze + GAP | time |
|---|---|---|---|---|---|
| 1 | 11 | 5 | 2 | 2 + 0 | 0 s |
| 2 | 173 | 51 | 17 | 17 + 0 | 0 s |
| 3 | 5,929 | 740 | 239 | 239 + 0 | 0.1 s |
| 4 | 405,607 | 16,092 | 4,676 | 4,667 + 9 | 7 s |
| 5 | 39,115,002 | 428,156 | 111,460 | 111,225 + 234 (+1: Poincaré sphere) | 507 s |

(V = 4: all 9 undecided classes are trivial by coset enumeration in GAP. V = 5: of the 235 undecided classes, 234
are trivial by coset enumeration and one (untwisted) has `π₁` of order 120. 39,115,002 classes at V = 5,
334,628,199 search nodes.)

### 1.2 Contractible classes by (V, tw) (computed)

| V \ tw | 0 | 1 | 2 | 3 | 4 | 5 | 6 = V + 1 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | **0** (all-twisted) | | | | |
| 2 | 3 | 6 | 6 | **2** | | | |
| 3 | 20 | 55 | 89 | 62 | **13** | | |
| 4 | 128 | 610 | 1,468 | 1,563 | 751 | **156** | |
| 5 | 1,297 | 8,159 | 24,170 | 36,109 | 28,522 | 11,442 | **1,760** |

(The bold entries are the all-twisted layers.) There is **no all-twisted contractible special polyhedron with one
vertex**: both one-vertex contractible classes have an untwisted cell (the abalone, and the `tw = 1` class, which is
free: `O ≅ cone(RP²)`, Round 35).

### 1.3 Comparison with B³'s components (computed)

* V ≤ 4: the census has 4,934 contractible classes; 4,735 of them form the V ≤ 4 part of B³'s cap-5 component; the
  other **199** (all with V = 4: `tw` 0: 35, 1: 64, 2: 60, 3: 32, 4: 8; none all-twisted) are not reached from Bing's
  house by T^{±1}, N^{±1} moves through polyhedra with ≤ 5 vertices, but **all 4,934 are in B³'s cap-6 component**
  (the census is complete, the component's classes are contractible, and the counts per (V, tw) coincide), i.e.
  every contractible special polyhedron with V ≤ 4 3-deforms to a point through polyhedra with ≤ 6 vertices.
* **The all-twisted classes with V ≤ 4 (2 + 13 + 156 = 171) are exactly the all-twisted classes of B³'s cap-5
  component**; Round 38 certified them non-free. They were re-certified here from the census itself (§1.4).
* V = 5: the census has 111,459 contractible classes, B³'s cap-6 component 109,080 of them (Round 39's table:
  1,100 / 7,577 / 23,387 / 35,523 / 28,314 / 11,419 / 1,760 at tw 0–6). So **2,379 contractible classes with V = 5
  are not reached at cap 6** (tw 0: 197, 1: 582, 2: 783, 3: 586, 4: 208, 5: 23, 6: **0**). The untwisted ones are
  spines of B³ (their thickening is a contractible 3-manifold, a ball by Perelman), hence T-equivalent to the
  abalone by Matveev's theorem [external]; for the twisted ones membership in B³'s class is **open** (§8).
* **Every all-twisted contractible class with V ≤ 5 lies in B³'s cap-6 component** (2 + 13 + 156 + 1,760).

### 1.4 The all-twisted layers are non-free (computed, certificates)

The battery `round37_stable_exact test --kv4 7 --ka5 0 --ks4 6 --k3 9` on the 171 all-twisted classes with V ≤ 4:
**index 2: 146, index 3: 25, flagged 0**; all 171 line certificates are accepted by `round37_stable_certcheck.py`
(0 under `--negctl`), and their codes are exactly the 171 census codes
(`certificates/round40_stable_alltwisted_V1to4.txt`). The same battery on the 1,760 all-twisted classes with V = 5:
**index 2: 1,465, index 3: 268, S₄ (index 4): 27, flagged 0** (4 s); all 1,760 certificates accepted by
`round37_stable_certcheck.py`, 0 of the first 1,000 under `--negctl`, codes exactly the 1,760 census codes
(`certificates/round40_stable_alltwisted_V5.txt.gz`). (Round 39 had certified the same 1,760 classes as part of B³'s
cap-6 component; these certificates come from the census and are independent of the BFS.)

> **Conjecture 4.1 holds for every contractible special polyhedron with at most 5 vertices** (computed,
> certificates): no all-twisted contractible special polyhedron with V ≤ 5 has `Γ ≅ (ℤ/2)^{*(V+1)}`. Equivalently
> (Theorem 1.3′), `♮^k cone(RP²)` has no special spine with `k − 1` vertices for `k ≤ 6`.

This is a finite check, not a proof of the conjecture.

## 2. Conjecture 4.1: reformulations, and what does not decide it (Q1, theory)

Throughout, P is a contractible special polyhedron with V vertices and all `k = V + 1` cells twisted. Recall
(round-35-stable §1.1) `O(P) = H(P) ∪ (orbifold 2-handles h_f)`, where `H(P)` is the 3-thickening of the singular
graph (a handlebody of genus `2V − V + 1 = k`; non-orientable here, because `w(∂f) = 1` for every cell), and
`Γ(P) = ⟨x_1, …, x_k | W_1², …, W_k²⟩` with `x_j` the non-tree edges and `W_i` the cell words. No proof of
Conjecture 4.1 was found; the conjecture is **open**. What follows are two reformulations (proved), the facts that
any proof must respect (proved or computed), and the approaches that cannot work, with the reason.

### 2.1 The double cover is a special spine of a handlebody with 2g vertices (proved, modulo Theorem 1.3′)

**Proposition 2.1.** If Γ(P) is free, then `M̃(P) ≅ H_V` (the orientable handlebody of genus `g = V`), and the
branched orientation double cover `P̃` is a special spine of `H_V` with `2V = 2g` vertices and `V + 1 = g + 1` cells;
the deck involution ι of `M̃(P)` is orientation-reversing, has exactly `g + 1` fixed points (one at the centre of
every cell of `P̃`), is free on `S(P̃)`, and maps every cell of `P̃` to itself by a half-turn.

*Proof.* By Theorem 1.3′, `O(P) ≅ ♮^{k} cone(RP²)`, and `M̃(P) → O(P)` is the double cover branched at the k cone
points (round-35-stable §1.1). The branched double cover of `cone(RP²) = (D² × [−1,1])/ι₀` is `D² × [−1,1] ≅ B³`. A
boundary connected sum along a disc D away from the cone points lifts to a gluing along the two lifts of D, so
`cover(A ♮ B) ≅ cover(A) ♮ cover(B) ♮ (S¹ × D²)` (orientable: `M̃(P)` is orientable); by induction the cover of
`♮^k cone(RP²)` is `♮^k B³ ♮^{k−1} (S¹ × D²) = H_{k−1} = H_V`. `M̃(P)` is the thickening of the untwisted special
polyhedron `P̃` (2V vertices), so `M̃(P) ↘ P̃`. A twisted cell lifts to one cell (the branched double cover of a
disc), so `P̃` has `k` cells. The statements on ι are round-35-stable §1.1. ∎

So a counterexample to Conjecture 4.1 with V vertices is a special spine of `H_V` with `2V` vertices carrying an
involution of this kind. (Conversely, such a pair (Q, ι) with `Q/ι` simply connected gives a counterexample: `Q/ι` is
contractible and all-twisted, `π₁(P̃) = π₁(Q) = F_V` is free, and Theorem 1.3′ (i) ⇒ (ii) applies.)

### 2.2 The vertex count alone is not an obstruction (computed)

Proposition 2.1 would prove Conjecture 4.1 if special spines of `H_g` needed more than `2g` vertices. They do not.
The enumerator of §1 with a third argument G lists the untwisted classes with `χ = 1 − G` whose thickening is
orientable and whose `π₁` is free of rank G by Tietze eliminations alone (no relator lost on the way); each such class
is a special spine of `H_G` (**proved**, modulo Perelman and Kneser–Milnor: the thickening M is compact, orientable,
`π₁(M) = F_G`, `H₂(M) = H₂(P) = 0` because `χ(P) = 1 − G`, so `∂M` is connected and M has no `S¹ × S²` summand,
hence `M ≅ H_G`). The orientation test uses `w(e) = [φ_e even]` (`φ_e` the slot permutation of the gluing along e;
`w = w₁(H(P))` by round-34-stable Lemma 1.1), checks `w(∂f) = twist(f)` against the side transport on every class it
sees (no mismatch occurred), and requires w to be a coboundary on `S(P)`.

| G | V = 1 | V = 2 | V = 3 | V = 4 |
|---|---|---|---|---|
| 1 (solid torus) | 0 | **3** (`= 2G`) | 51 | 762 |
| 2 | 0 | 0 | **12** (`< 2G`) | **907** (`= 2G`) |

(**computed**: `enum40 V out.txt G`, §6; lower bounds, since Tietze eliminations alone may miss free groups.) So
`H_1` and `H_2` have special spines with `2g` vertices (and `H_2` even with 3). Any proof through Proposition 2.1
must use the involution (free on the singular graph, a half-turn on every cell), not the vertex count. For g = 1 the
involution is what fails: there is no all-twisted contractible special polyhedron with one vertex at all (§1.2).

### 2.3 Facts any proof must respect

* **Sharpness** (Round 39, computed, certificates): free members with `tw = V` exist for every V ≤ 8. A proof must
  distinguish "no untwisted cell" from "one untwisted cell".
* **The Whitehead graph of the cell words is a splice of tetrahedra** (proved). Contracting a spanning tree of
  `S(P)` turns the link of the remaining vertex into the Whitehead graph of `{W_i}` with respect to the basis of
  non-tree edges; it is obtained from the V vertex links (each `K₄`) by splicing along the `V − 1` tree edges
  (delete the two edge-ends, join the three dangling edges by the sheet bijection). Splicing preserves "cubic and
  3-edge-connected" (if a cut C of the splice with `|C| ≤ 2` splits both sides, put the deleted vertex `v_2` on
  either side of the induced cut of `G_2`: both cuts have ≥ 3 edges, so `2|C ∩ E(G_2)| + 3 ≥ 6`, i.e.
  `|C ∩ E(G_2)| ≥ 2`, likewise for `G_1`, so `|C| ≥ 4`; if C does not split a side it induces a cut of `G_1` or
  `G_2`), so the Whitehead graph is cubic, 3-edge-connected, in particular without cut vertex. By Whitehead's
  cut-vertex lemma [external: Stallings, *Whitehead graphs on handlebodies*, 1999] the cell words are never separable
  (no free splitting of `F_k` puts each `W_i` into a factor) — but this holds for **every** special polyhedron, free
  members with `tw ≤ V` included, so cut-vertex and Stallings-type arguments cannot decide Conjecture 4.1. (The Round
  38 prover reaches free members by moves in the groups `H_I = ⟨alive | x_i², i ∈ I⟩` — absorptions of twisted roots,
  Whitehead automorphisms with involution letters — which are not automorphisms of `F_k`.)
* **Counting data of the presentation do not obstruct** (proved). The all-twisted presentations have k relators
  `W_i²`, `Σ|W_i| = 3k` (each generator occurs exactly three times), and `⟨x | W_i⟩ = 1`. These data admit free Γ:
  `k = 2`, `W_1 = x_1`, `W_2 = x_2 x_1 x_2 x_1⁻¹ x_2⁻¹` (each generator three times; `⟨x | W⟩ = 1`), and
  `⟨x_1, x_2 | x_1², (x_2 x_1 x_2 x_1⁻¹ x_2⁻¹)²⟩ = ⟨x_1, x_2 | x_1², x_2²⟩` (the second relator is
  `x_2 x_1 x_2² x_1 x_2⁻¹` modulo `x_1²`). No special polyhedron realises it (V would be 1, and §1.2 shows that no
  all-twisted contractible one-vertex polyhedron exists); the obstruction, if there is one, lies in the vertex links.
* **Euler characteristics, curvature and the boundary surface are automatically consistent** (proved).
  `χ^{orb}(O(P)) = 1 − k/2 = χ^{orb}((ℤ/2)^{*k})`; `χ(∂O(P)) = 2 − k` for every contractible P with `tw = k`, so the
  boundary is `#^k RP²` whenever it is connected, as for `♮^k cone(RP²)`. In the dual "triangulation" (V tetrahedra,
  k edges, every edge folded, i.e. identified with its reverse, angle sum π around a folded edge) the total angle
  count `Σ_T 2(a_T + b_T + c_T) = kπ` is exactly Gauss–Bonnet on the vertex link `∂O(P)` (`χ = 2 − k`), so any
  curvature count is identically satisfied.
* **Angle structures cannot work as they stand** (computed). A strict angle structure on the dual triangulation of
  `P̃` (hyperbolic truncation type) would make `∂M̃(P)` incompressible, contradicting `M̃(P) ≅ H_V` — but a twisted
  monogon (cell of length 1) forces an angle π at one corner, and **1,756 of the 1,931 all-twisted classes with
  V ≤ 5 have a twisted monogon** (142 of 171 with V ≤ 4, 1,614 of 1,760 with V = 5; `round40_stable_cellstats.py`). The monogon blob (a vertex, its loop edge, the monogon) is a
  `cone(RP²)` piece, but not a ♮-summand: the two strands that run through the loop edge are reversed relative to
  the third, so the obvious induction "remove a twisted monogon" changes the twisting of the cells through it.
* **Abelian invariants, Smith theory, Lefschetz** (Round 39): automatically satisfied
  (`L(ι) = 1 + b₁(P̃) − b₂(P̃) = 1 + V = k` = number of fixed points for every all-twisted P).

### 2.4 Status

Conjecture 4.1 is **open**. It is now **verified for every contractible special polyhedron with V ≤ 5** (§1,
computed, certificates), not only on B³'s components. In complexity language: if `c_sp(O)` is the least number of
vertices of a special polyhedron P with `O(P) ≅ O`, Conjecture 4.1 together with Round 39 says
`c_sp(♮^k cone(RP²)) = k` (computed for k ≤ 6, upper bound for k ≤ 8). An additivity theorem
`c_sp(A ♮ B) ≥ c_sp(A) + c_sp(B)` for orbifolds A, B each with at least one cone point would prove it
(`c_sp(cone(RP²)) = 1`); additivity fails without the cone-point hypothesis (`c_sp(B³ ♮ B³) = c_sp(B³) = 1`), and
Matveev's additivity proofs use almost-simple spines, for which `♮^k cone(RP²)` has complexity 0 (k copies of RP²
joined by arcs). This is the most natural route to a proof (**heuristic**, §8).

## 3. R107's final test, completed (Q3)

Round 39's walk of R107's class (`results/round39_stable_starts.tar.gz`, `round39_stable_runs.sh … R107`, the
`tw ≤ 4` classes of its dump, 136,671 classes: `tw = 2` 80,222, `tw = 3` 5,567, `tw = 4` 50,882) had been tested on
23,302 classes. Here the remaining **113,369** classes (`tw = 2` 57,669, `tw = 3` 5,118, `tw = 4` 50,582) were tested:

* **Battery without the A₅ stage** (`round37_stable_exact test --ks4 6 --ka5 0 --k3 9 --kv4 8`, the options of
  `round39_stable_final.sh` except A₅): `tw = 4`: index 2 **44,822**, index 3 **4,339**, flagged 1,421 (1,846 s);
  `tw = 3`: index 2 **530**, flagged 4,588 (547 s); `tw = 2`: the first 14,393 classes were all flagged (they have
  the free counts at index 2, S₃, V₄ and S₄), and the battery was stopped there for time — the A₅ stage below
  certifies every `tw = 2` class directly.
* **A₅ stage, uncapped** (`experiments/round40_stable_a5.cpp`, new): every homomorphism `Γ → A₅` is enumerated —
  `--tietze 1` enumerates through a Tietze-reduced presentation (eliminate a generator occurring once in an
  untwisted relator, repeatedly; enumerate the remaining generators; evaluate the eliminated ones in reverse order;
  every homomorphism is re-checked on all original relators), 17× (`tw = 2`) and 86× (`tw = 3`) faster, giving exactly the
  same counts (checked on 20 classes: 1,816 homomorphisms and 28 transitive classes each, both ways); for each
  transitive homomorphism (one per A₅-conjugacy class) Lemma 1.1 of round-37-stable is tested at degree 5 for every k
  (Round 37's battery did so only for `k ≤ 3`, and stopped at `16^k` homomorphisms with an uncertified "countA5"
  verdict); the first deviation is written as an `idx5` line certificate in the battery format.

Results (**computed**; certificates re-checked, §3.1):

| twist | untested classes | battery: index 2 | index 3 | flagged → A₅ stage: idx5 | open |
|---|---|---|---|---|---|
| 4 | 50,582 | 44,822 | 4,339 | 1,421 → **1,421** (`--tietze 0`; 488 of them in 81 s) | 0 |
| 3 | 5,118 | 530 | 0 | 4,588 → **4,588** (34 s) | 0 |
| 2 | 57,669 | (not run; 14,393 checked: all flagged) | – | 57,669 → **57,669** (196 s) | 0 |
| Round 39's "countA5" verdicts | 2,334 (`tw = 2`: 2,329, `tw = 4`: 5) | – | – | → **2,334** (5 s) | 0 |

So **all 113,369 untested classes are certified non-free** (battery: 49,691; A₅ stage: 63,678; open: 0), and Round
39's 2,334 uncertified A₅-count verdicts are replaced by `idx5` line certificates. Together with Round 39's 20,993 line
certificates for its other tested classes, **every one of the 136,671 `tw ≤ 4` classes of R107's walk dump now has an
accepted line certificate of non-freeness** (computed). No member reaches the prover. This neither eliminates R107 nor
separates it from B³: B³'s class also has non-free members (§4). (For `tw = 4`, `--tietze 0` was used, which is faster
there; the run on the 1,421 flagged classes was stopped at class 934, whose uncapped enumeration is very long, and the
remaining 488 classes were run with `--maxcount 300000`; every one of them got its certificate before the cap.)

At `tw = 3`, 4,588 of the 5,118 untested classes (90%) pass every test of index ≤ 4 (they have the free counts
`|Hom(Γ, S₃)| = 4³`, `|Hom(Γ, S₄)| = 10³`) and fail only at A₅ — the same picture as Round 39 found at `tw = 2`;
at `tw = 4`, 97% fail already at index 2 or 3.

### 3.1 Certificate checks

Every certificate of §3 is accepted by `round37_stable_certcheck.py` (the independent Python checker of Round 37,
which recomputes Γ from the code and re-checks the representation and the homology dimension): battery `tw = 4`
49,161 (idx2 44,822, idx3 4,339), `tw = 3` 530; idx5: 933 + 488 (`tw = 4`), 4,588 (`tw = 3`), 57,669 (`tw = 2`),
2,334 (Round 39's countA5 classes). Negative controls (`--negctl`, the first ≤ 1,000 lines of each file, codes
paired with the wrong data) accept 0. The certificate codes are exactly the 113,369 untested codes (sorted-set
comparison: 0 missing, 0 extra) and the 2,334 countA5 codes. Deviating prime of the `idx5` certificates: p = 2 for
52,260, p = 3 for 13,751, p = 5 for 1. Files: `certificates/round40_stable_r107_battery.txt.gz` (49,691 lines),
`certificates/round40_stable_r107_idx5.txt.gz` (66,012 lines; `zcat` first, the checker does not read gzip),
`results/round40_stable_r107_final.txt`. The packaged repository files were checked once more after packaging
(`zcat` → `round37_stable_certcheck.py`): 49,691 of 49,691 and 66,012 of 66,012 lines accepted; likewise the
all-twisted certificates of §1.4 (171 of 171, 1,760 of 1,760).

## 4. One degree-5 family across R107's class? (Q3)

`round40_stable_a5 --countonly` counts `Hom(Γ, A₅)` and the transitive A₅-conjugacy classes by image order;
`--profile` describes every transitive class: image order o, the number dt of twisted cells whose boundary maps to a
non-trivial element (a double transposition), Lemma 1.1's prediction (r, a) and the defects
`def_p = dim H₁(stabiliser; F_p) − prediction` at p = 2, 3, 5 (any non-zero defect is a non-freeness certificate).
Random samples (fixed seeds, §6) of R107's walk and, for comparison, of B³'s cap-5 component (**computed**):

| sample | `|Hom(Γ, A₅)|` (classes) | transitive classes: image A₅ + image D₅ |
|---|---|---|
| R107, `tw = 2`, 300 of 80,222 (+ 200 earlier, first lines of the untested list) | **1,816** (all 500) | **26 + 2** (all) |
| R107, `tw = 3`, 40 of 5,567 | **29,056 = 16 · 1,816** (34), 7,696 (3), 23,536 (2), 33,376 (1) | 454 + 18 (the 34) |
| B³ cap 5, `tw = 2`, 150 of 12,669 | 256 = 16² (141: the free count), 1,456 (8), 1,696 (1) | 0 + 2; 18 + 2; 20 + 6 |

* **At `tw = 2` one degree-5 family certifies every sampled member.** All 100 profiled `tw = 2` classes have the
  *same* profile: the 2 dihedral classes have no defect, and **each of the 26 classes of epimorphisms onto A₅
  deviates at p = 3** (`def₃ = 1` for 24 of them, `def₃ = 2` for 2), with `(def₂, def₃, def₅)` distributed as
  (0,1,1)×4, (1,1,1)×4, (1,2,1)×2, (2,1,0)×6, (2,1,1)×6, (3,1,1)×4 — identical in all 100. Note
  `1,816 = 136 + 28 · 60`, where 136 is the number of non-transitive homomorphisms of `(ℤ/2) * (ℤ/2)` (the free
  count is `256 = 136 + 2 · 60`): the excess over the free count is exactly the 26 A₅-epimorphism classes.
* **At `tw = 3` the family persists through the N move.** 34 of 40 members have `|Hom| = 16 · 1,816`, and their
  profiles (all 34 identical) contain exactly 26 A₅-classes with `dt = 2` whose defects are those of the 26 `tw = 2`
  classes: what `Γ₃ ≅ Γ₂ * ℤ/2` (a new cone point split off as a ♮-summand `cone(RP²)`; the 26 classes are the
  ones killing the new involution) predicts. The other 6 have other counts (7,696, 23,536, 33,376), and every one of
  the 40 has deviating A₅-classes.
* **B³'s `tw = 2` members are not uniform**: free ones (256) and two kinds of non-free ones (18 and 20 A₅-classes) —
  never 1,816. So `|Hom(Γ, A₅)|` at fixed twist is not an invariant of a 3-deformation class in general.
* **C4 behaves like R107** (computed, §5): 19 of 20 random `tw = 2` members of C4's walk have `|Hom(Γ, A₅)| = 2,056`
  (26 A₅-classes + 6 D₅-classes), the 20th 1,576 (22 + 2).

Answer (**computed** on the samples; **conjectured** beyond): along R107's walk, Γ looks the same at `tw = 2`
(constant A₅-count and A₅-profile on 500 resp. 100 random members, while T moves preserve Γ and the walk mixes T and
N moves), and one family — the 26 epimorphism classes onto A₅, each with a 3-defect — certifies non-freeness
uniformly. Whether every `tw = 2` member of R107's whole class has this Γ is **open**; it would be a stable invariant
only together with a description of how N and L̃ act on Γ (the `tw = 3` data suggest "free product with ℤ/2" for most
N moves). Heuristic reading: the walk has found a single orbifold `O₂` with two cone points in R107's class, and
`π₁^{orb}(O₂)` has 26 A₅-quotients that `♮² cone(RP²)` does not have.

## 5. The residual floor (Q2)

Round 39's *residual* (total length of the relators left by a greedy Tietze phase — untwisted relators and twisted
roots — plus the alive non-involution generators; 0 means Γ proved free) has a floor along every candidate's walk
(C4 20, R107 23, V22 30–32, E562 40–50), while 313 free classes of B³'s cap-5 component also have a positive greedy
residual (14–35). Is the floor an artefact of the greedy phase, and is there a walk-constant feature behind it?

**Method.** `experiments/round40_stable_lookahead.py` runs Round 38's prover `round38_stable_freeproof.prove`
unchanged (eliminations and absorptions, total-length Whitehead descent with a plateau search, depth-first
single-relator reductions, root introduction) with a budget of 3 s per class and records the least residual over all
states it visits; with `--core 1` it also prints that state (the *core*) and a hash of its canonical form under
renaming and inverting generators and cyclically permuting and inverting relators (exhaustive over renamings). Every
state presents Γ (the prover makes only Tietze moves and Nielsen automorphisms).

**Calibration (computed).** On **all 313** free classes of B³'s cap-5 component with positive greedy residual
(14–35, median 19) the lookahead proves Γ free in **313 of 313** cases (79 s in all, at most 1.4 s per class). So in
B³'s component a positive greedy residual is an artefact of the greedy order, and the lookahead removes it.

**Candidates (computed; random samples with fixed seeds, §6; `results/round40_stable_q2_lookahead.txt`):**

| sample | greedy residual min / median / max | lookahead least residual min / median / max | at the floor | canonical cores at the floor |
|---|---|---|---|---|
| R107 `tw = 2`, 30 | 23 / 23 / 39 | 23 / 23 / 39 | 17 | **1** (all 17) |
| C4 `tw = 2`, 20 | 20 / 20 / 41 | 20 / 20.5 / 28 | 10 | 2 (9 + 1) |
| V22 `tw = 3`, 15 | 32 / 33 / 41 | 32 / 33 / 50 | 6 | 4, one shape |
| E562 `tw = 4`, 15 | 50 / 54 / 78 | 50 / 57 / 75 | 2 | 1 |

(R107: 26 unproved + 4 timeouts; C4: 20 unproved; V22, E562: all 30 time out at 3 s. The lookahead improves single
classes by up to 12–26 but sometimes ends above the greedy value, since it starts from another elimination order.)

1. **The lookahead never goes below the greedy floor** (23, 20, 32, 50) on any sample. This is forced, not an
   artefact: every class of these samples is certified non-free (R107: §3; C4, V22, E562: Round 39's final test), so
   no sound freeness prover can reach residual 0 on them (**proved**, given the certificates). Contrast: 313 of 313
   positive-residual free classes of B³ are proved free by the same lookahead.
2. **A walk-constant core (R107, C4).** All 17 R107 members at the floor reduce to *the same* presentation, up to
   renaming:
   `Γ ≅ ⟨a, b, c | b a b⁻¹ c⁻¹ a c a⁻¹ c⁻¹ a⁻¹ c a, (c⁻² a c b⁻¹)², (c⁻¹ b c a)²⟩` (residual 11 + 5 + 4 + 3 = 23),
   and 9 of C4's 10 floor members to `⟨a, b, c | b a⁻¹ c b⁻¹ c⁻¹ a⁻¹ b a, (b c b⁻² a)², (b a⁻¹ b⁻¹ c)²⟩`
   (8 + 5 + 4 + 3 = 20). Second check, independent of the C++ A₅ code (direct enumeration in Python,
   `experiments/round40_stable_corecount.py`): the R107 core has `|Hom(·, A₅)| = 1,816` with 1,680 = 28 · 60 transitive homomorphisms
   — the count of every sampled R107 `tw = 2` member (§4) — and the C4 core 2,056 (1,920 = 32 · 60), the count of 19
   of 20 sampled C4 `tw = 2` members.
3. V22 and E562 (V = 17–22; every run hits the time limit): the floor members share the core's shape (V22: 4
   generators, one of them an involution, one relator of length 12, roots of length 6 and 11) but not always its
   canonical form.

Answer (**computed** on the samples; the reading is **heuristic**): the floor is not a lookahead artefact; it is the
residual of a non-free group, and the walk-constant features behind it are Γ's finite quotients (§4) and, for R107
and C4, one common reduced presentation at the floor — the `tw = 2` members of each walk seem to present one group
`Γ₂` (3 generators, one relator, two twisted roots). Not a stable invariant: Γ is not invariant under the moves that
change the twist, and B³'s class contains free and non-free members.

## 6. Reproduction

```
R=/home/user/ac-conjecture-proof; S=/tmp/claude-0/s/481689775154/scratchpad/stable40; S39=.../stable39; cd $S
# libraries (as in Rounds 37-39): main() of round35_stable_mm.cpp / round37_stable_exact.cpp renamed
sed 's/^int main(int argc, char\*\* argv) {/int round35_main(int argc, char** argv) {/' $R/experiments/round35_stable_mm.cpp > round35_mm_lib.cpp
sed 's/^int main(int argc, char\*\* argv) {/int round37_main(int argc, char** argv) {/' $R/experiments/round37_stable_exact.cpp > round37_exact_lib.cpp
g++ -O2 -march=native -std=c++17 -I . -I $R/experiments -o enum40 $R/experiments/round40_stable_enum.cpp
g++ -O2 -std=c++17 -I . -I $R/experiments -o bruteval $R/experiments/round40_stable_bruteval.cpp
g++ -O2 -march=native -std=c++17 -I . -I $R/experiments -o a5_40t $R/experiments/round40_stable_a5.cpp
g++ -O2 -march=native -std=c++17 -I . -I $R/experiments -o exact37 $R/experiments/round37_stable_exact.cpp
# sec. 1: census, checks, all-twisted layers
./bruteval 1; ./bruteval 2                                   # 11 and 173 classes
for v in 1 2 3 4 5; do ./enum40 $v census/enum_v$v.txt > census/enum_v$v.log; done
python3 -B $R/experiments/round40_stable_census_gap.py census/enum_v4.txt v4.g; gap -q -o 2g v4.g < /dev/null   # same for V = 5
cat census/enum_v{1,2,3,4}.txt | awk '$1==$2+1 {printf "%s %s", $1, $2; for(i=4;i<=NF;i++) printf " %s", $i; printf "\n"}' > census/alltw_v1to4.lt
./exact37 test census/alltw_v1to4.lt --kv4 7 --ka5 0 --ks4 6 --k3 9 --cert c14.txt        # V = 5: census/alltw5_T.lt
python3 -B $R/experiments/round37_stable_certcheck.py $R/certificates/round40_stable_alltwisted_V1to4.txt [--negctl]
# comparison with B3's components: Round 39's cap-5 list ($S39/b3cap5.lt), its cap-6 BFS table ($S39/b3cap6_bfs.out)
# and its tw = 6, 7 dump ($S39/b3cap6_tw67.txt); see results/round40_stable_census.txt
# sec. 2.2: special spines of handlebodies; sec. 2.3: cell lengths of the all-twisted classes
for G in 1 2; do for v in 1 2 3 4; do ./enum40 $v hs_g${G}_v$v.txt $G | tail -1; done; done
python3 -B $R/experiments/round40_stable_cellstats.py census/alltw_v1to4.lt
# sec. 3: R107's final test (u2/u3/u4 = the untested classes of $S39/final/f_r107.lt, split by twist)
./exact37 test r107/u4.lt --ks4 6 --ka5 0 --k3 9 --kv4 8 --cert b4_cert.txt > b4_bat.txt      # same for u3, u2
./a5_40t a5 r107/b4_part1.lt --tietze 0 --cert a4.txt     # lines 1-933 of b4_flag.lt; lines 934-: --maxcount 300000
./a5_40t a5 r107/b3_flag.lt --tietze 1 --cert a3.txt
./a5_40t a5 r107/u2.lt --tietze 1 --cert a2.txt; ./a5_40t a5 r107/r39_countA5.lt --tietze 1 --cert a39.txt
python3 -B $R/experiments/round37_stable_certcheck.py <each certificate file> [--negctl]
# sec. 4: degree-5 profiles
./a5_40t a5 q3/r107_tw2_s300.lt --countonly 1 --tietze 1; ./a5_40t a5 q3/r107_tw2_s100.lt --profile prof.txt --tietze 1
# sec. 5: lookahead residuals
./resid39 resid q2/r107_tw2_s30.lt --out g.txt; python3 -B $R/experiments/round40_stable_lookahead.py q2/r107_tw2_s30.lt --budget 3 [--core 1]
python3 -B $R/experiments/round40_stable_lookahead.py q2/b3_313.lt --budget 3          # calibration: 313 FREE
# everything above, in order: bash $R/experiments/round40_stable_runs.sh $S $S39 [census r107 q3 q2]
```

## 7. Files

* `experiments/round40_stable_enum.cpp` — orderly enumeration of all special polyhedra with V vertices (Round 35
  canonical codes), contractibility by Tietze, output of the `χ = 1`, `H₁ = 0` classes; with a third argument G:
  special spines of the genus-G handlebody (§2.2).
* `experiments/round40_stable_bruteval.cpp` — brute-force check of the class counts for V = 1, 2.
* `experiments/round40_stable_census_gap.py` — GAP decision of `π₁ = 1` for the undecided census classes.
* `experiments/round40_stable_a5.cpp` — A₅ stage without cap, Lemma 1.1 at degree 5 for every k, `idx5` line
  certificates; `--tietze 1` (Tietze-reduced enumeration), `--profile`, `--countonly`.
* `experiments/round40_stable_cellstats.py` — cell lengths / twisted monogons of the all-twisted classes.
* `experiments/round40_stable_lookahead.py` — minimum residual over the Round 38 prover's lookahead search; `--core 1`
  prints the state of least residual and a canonical-form hash.
* `experiments/round40_stable_corecount.py` — `|Hom(G, A₅)|` of a core presentation by direct enumeration (§5).
* `experiments/round40_stable_runs.sh` — the job chain of this round (§3–§5, §1 V = 5).
* `results/round40_stable_census.txt` — enumeration logs V = 1–5, the (V, tw) tables, GAP results, comparisons with
  B³'s components; `results/round40_stable_census_alltwisted.lt.gz` — the all-twisted contractible classes, V ≤ 5.
* `results/round40_stable_handlebody_spines.txt` — §2.2 counts and the codes for `(G, V) = (1, 2), (2, 3)`.
* `results/round40_stable_r107_final.txt` — §3 verdict counts by twist and stage.
* `results/round40_stable_q3_a5.txt` — §4 counts and degree-5 profiles.
* `results/round40_stable_q2_lookahead.txt` — §5 greedy vs lookahead residuals, cores, the 313-class calibration.
* `certificates/round40_stable_alltwisted_V1to4.txt`, `certificates/round40_stable_alltwisted_V5.txt.gz` — battery
  certificates of non-freeness for every all-twisted contractible class with V ≤ 5 (`round37_stable_certcheck.py`).
* `certificates/round40_stable_r107_battery.txt.gz`, `certificates/round40_stable_r107_idx5.txt.gz` — the line
  certificates of §3 (battery stage; A₅ stage).

## 8. Leads for Round 41

1. **R107's two-cone-point orbifold (§4).** Along the walk every `tw = 2` member has the same A₅-count and the same
   degree-5 profile (26 epimorphism classes onto A₅, each with a 3-defect), and most `tw = 3` members look like
   "the same group `* ℤ/2`"; the floor members of R107's (and C4's) walk reduce to one 3-generator presentation
   (§5). Identify `Γ₂` from that core (GAP: simplify, compare more finite quotients across members, e.g.
   `|Hom(Γ, PSL(2,7))|`, `|Hom(Γ, A₆)|`), and determine how each move acts: T preserves Γ; find
   the law for N and L̃ (which N moves give `Γ * ℤ/2`, and what the 6 exceptional `tw = 3` members are). A
   statement of the form "every member of R107's class has an A₅-quotient with a p-defect" would be a stable
   invariant separating R107 from B³ (whose class has free members) — the first one.
2. **Conjecture 4.1 by superadditivity of special complexity with cone points (§2.4).** Put the separating disc of
   round-36-orbifold Proposition A in normal position with respect to the dual folded triangulation of `P̃` (ι-
   equivariantly, in `M̃(P) ≅ H_V`) and cut P into two all-twisted special polyhedra with `V_1 + V_2 ≤ V − 1`
   vertices; the base case is "no all-twisted contractible one-vertex polyhedron" (§1.2). The handlebody
   reformulation (Proposition 2.1) and the §2.2 table say exactly what such an argument must use: the involution.
   Computationally, the all-twisted census could be pushed to V = 6 by an orderly generator restricted to
   all-twisted structures (twist is decided cell by cell during generation).
3. **The 2,379 contractible V = 5 classes outside B³'s cap-6 component (§1.3).** They are the smallest contractible
   special polyhedra not known to 3-deform to a point through polyhedra with ≤ 6 vertices (the 197 untwisted ones
   are T-equivalent to the abalone by Matveev's theorem [external]; the 2,182 twisted ones are open). List them
   (the V = 5 census, `round40_stable_enum 5`, minus a V = 5 dump of Round 39's cap-6 BFS), run BFS from them at
   caps 6–7, the battery and the prover: any class that does
   not join B³'s component is a new candidate with V = 5, far smaller than R107, C4 or V22.
4. **The residual floor (§5)** is explained by non-freeness and needs no better prover: the lookahead proves 313 of
   313 positive-residual free classes of B³ free and never goes below the candidates' floors. A better use of
   prover time is the opposite direction: certify, for the floor cores, that every presentation reachable by the
   prover's moves has residual ≥ the floor (a finite closure computation per core), which would make the floor a
   checkable invariant of the core rather than an observation.
