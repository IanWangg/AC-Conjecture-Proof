# Round 50 — track `exact`: the arc lemma and the ring lemma for σ = 3 shell diagrams; 111 of the 175 open V20b bwl 27 pairs certified (20 more conditional); joins first on the remaining closures; V20b bwl 25 / 26 λ₃ = 5: 316 of 381 and 344 of 424 pairs exact at 26; V22 bwl 24 and E562 bwl 32: 39 of R49's 46 and 27 of its 34 open σ_max = 3 pairs certified

No disproof is claimed. Nothing here contradicts the Andrews–Curtis conjecture: every result is a proof that certain candidate
words have no diagram of a given kind (so that certain closure pairs are exact at their cap), a computed check that some closure
lines have no σ ≤ 2 partner other than u, or a list of what is still open. No Dehn-reduced partner outside the families was found
(the ring check is a filter: it can only rule candidates out, it cannot exhibit a partner).

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Lemma V (vertices).** In a reduced annular diagram for (u, v) with exactly three v-shells and no singular part (W C(7), not P3, 2P₂ < n; u strongly reduced; v Dehn-reduced; 2 g_max < n), every vertex has degree 3, except at most one vertex of degree 4. | proved (§1.2); arithmetic Lean (`vertex_degree_le_four`, `at_most_one_degree_four`) |
| 2 | **Lemma A (arc lemma).** Let Γ be the inner boundary path of the v-layer (inner sides of the v-tiles, with the two side edges at a wild junction). Its *attachment points* (vertices with an edge leaving Γ downwards) are: the internal vertices of a B tile's inner side, the inner ends of the two side edges at a wild junction, the ends of Γ at a column, and possibly the unique degree-4 vertex. Between two consecutive attachment points the region below Γ is one region, so every arc of Γ between them is a subword (length ≤ n − 1) of a cyclic relator word. A closed Γ has at least one attachment point. | proved (§1.3) |
| 3 | **Lemma R (ring lemma, three shells, no other tile).** (I) All three junctions of degree 3: exactly one spoke end w_j has degree 4, its fourth edge f has the same region R on both sides, and either (I.A) R is interior with ρ_R = Γ_j f k₁k₂ f⁻¹ (f, k₁, k₂ pieces) and the region Q below k₁k₂ is flat with ρ_Q = k₁⁻¹k₂⁻¹ g u′ g⁻¹, or (I.B) ρ_R = Γ_j f u′ f⁻¹ (u′ a cyclic rotation of u^{±1}, Γ_j the ring M₁M₂M₃ read from w_j). (II) One wild junction: ρ_R = Γ-arc · η₃ u_R η₁⁻¹, ρ_P = A₃⁻¹B₁⁻¹ η₁ u_P η₃⁻¹ with u = u_P u_R cyclically, u_P, u_R nonempty. This is R49's sketched ring lemma, made exact (the sketch's "R interior, i(R) = 7" is case I.A; case I.B and case II were missing). | proved (§1.4); arithmetic Lean (`ringI_interior`, `ringI_Q_flat`, `ringI_touch`, `ringII`, `ringII_P_not_interior`) |
| 4 | **Lemma Col (column sides).** A column whose side is a single edge, at a degree-3 junction with a non-column neighbour, has a vertex of degree ≥ 4 (doubled cost + 4) at the lower end of that edge; a flat column between two such neighbours is impossible. | proved (§1.5); Lean (`column_side_penalty`, `flat_column_between_noncolumns`, `column_cost_budget`) |
| 5 | **Lemma 1L (one layer at full budget).** If the tiling's doubled cost is 6, then below Γ every region touches u in one run and has i = 4, the down-paths are single edges from the attachment points to u, there are no further regions ("wedges"), and — unless the region below some arc is a v-tile ("fold": checked by two escapes) — the regions below the arcs satisfy ρ_j = ω_j g_{j+1} μ_j g_j⁻¹ with u = μ_{t−1}⋯μ₀ (closed Γ), resp. the sector identity with the columns' u-arcs (open Γ). | proved on paper (§1.6), proof less detailed than rows 1–4 and not independently checked; Lean for the counts (`full_budget_*`, `wedge_count`, `wedge_impossible`, `wedge_is_two_site`) |
| 6 | **The finite check** (`round50_exact_ring.py`): for a candidate v, enumerate every non-singular T₃ tiling with every explicit edge choice and apply rows 1–5. Positive control: on R46's 16 applicable genuine σ = 2 partners (strips, wrap-strips) every one stays open, and the sector / two-layer DP finds a decomposition consistent with u in all 16. The enumeration is checked by an independent re-enumeration (from R49's transition system without memo): identical tiling sets for all 455 candidates. | computed; second checks as stated (§2) |
| 7 | **The 455 T₃ survivors of R49 (V20b bwl 27, λ₃ ∈ {3, 6}; 175 pairs / 594 lines).** 349 candidates die by rows 1, 2, 4 alone (level A), 4 more need the ring lemma (B), 41 more need Lemma 1L (C); 9 keep a non-singular tiling; 52 also have a singular (bead) T₃ tiling, not treated. **111 pairs / 422 lines are now exact at L = 27** (level A; with R48–49: **3,683 of the 3,818 λ₃ ∈ {3, 6} pairs, 9,376 of 9,665 lines**). 20 pairs / 26 lines are exact if Lemma 1L holds. 44 pairs / 146 lines stay open. | computed (§2); rests on R49's Theorem G and Lemma NP and on rows 1, 2, 4 (level A) |
| 8 | **Joins first (Question 2), DR₂^full on the remaining closures** (`dr2only --full --noc3 --maxsig 4`): E562 bwl 32 σ_max = 4 (13 pairs / 58 lines): all EXACT1. V20b bwl 25 σ_max = 4 (31 / 180), V20b bwl 26 σ_max = 4 (32 / 456), E562 bwl 34 σ_max = 4 (55 / 221), V20b bwl 25 λ₃ = 5 (381 / 740), V20b bwl 26 λ₃ = 5 (424 / 2,115): complete; E562 bwl 34 λ₃ = 7 partial (43 of 185 pairs); the λ₃ ∈ {1, 2, 4} files not reached. The only DR₂^full word ≤ L other than u (one pair, in both V20b bwl 25 and 26) is joined to u at cap 24 (excess 1). **No non-exact line found**; "EXACT1" here only says that the σ ≤ 2 part has no partner other than u. | computed (§3); partial |
| 8b | **V20b bwl 25 and bwl 26, σ_max = 3, λ₃ = 5 (L = 26; 381 pairs / 740 lines and 424 / 2,115), full pipeline** DR₂^full → weak C3 → T₃ → ring check → bead test. bwl 25: 5 pairs have no weak C3 candidate, T₃ certifies 212 (475 lines), the ring check (level A, no bead tiling) 99 more (170 lines); bwl 26: 6, 230 (1,445), 108 (376). One pair in each has the further DR₂^full word of row 8 (joined at cap 24). **316 pairs / 650 lines (bwl 25) and 344 pairs / 1,827 lines (bwl 26) are exact at 26**; 6 / 6 and 6 / 10 more if Lemma 1L holds; open: 38 / 60 and 53 / 253, plus 21 U3SITE pairs in each (24 and 25 lines). | computed (§3.2; tiling enumeration rechecked on a random sample of 80 candidates, all identical); rests on Theorem G, Lemma NP, Theorem S′, weak C3 and rows 1, 2, 4 |
| 8c | **R49's open σ_max = 3 pairs at V22 bwl 24 (L = 28; 46 pairs / 47 lines, 118 candidates) and E562 bwl 32 (L = 32; 34 pairs / 89 lines, 49 candidates)**: every one of the 167 candidates (T₃-tileable, not separated by S_k, k ≤ 8) dies in the ring check (148 level A, 2 B, 17 C); one has a bead tiling. **V22 bwl 24: 39 pairs / 40 lines now exact at 28** (38 level A, 1 level B), the other 7 / 7 if Lemma 1L holds — so with R49 1,162 of the 1,169 σ_max = 3 pairs (1,179 of 1,186 lines), and all of them if Lemma 1L holds. **E562 bwl 32: 27 pairs / 80 lines now exact at 32** (level A), 6 / 8 more if Lemma 1L holds, 1 / 1 open (bead tiling) — with R49 550 of 557 pairs (961 of 970 lines). | computed (§3.4; tiling enumeration rechecked on all 167, identical); rests on R49's T₃, S_k certificates, Theorem G, Lemma NP and rows 1–4 (row 3 for the level-B pair) |
| 9 | **The shape of R49's three non-exact F₃ lines** (u = x^a y (x^b y)³ t, a > b ≥ 3, \|t\| ≤ 6, up to rotation, inversion and signed letter permutations): among all 30,751 σ_max ≥ 3 lines of the seven closures exactly three lines have this shape — the three non-exact F₃ pairs. So the shape describes them exactly but predicts nothing elsewhere. | computed (§3.3); heuristic as an explanation |
| 10 | σ = 4 (missing T₄ case, λ₃ = 9 generator) and the U3SITE pairs (u-shell flips): not done. | open (§4) |

## 1. The arc and ring lemmas

### 1.1 Setting

Notation of Rounds 45–49 (R47 §1.1–1.4, R49 §1.1): W C(7), not P3, 2P₂ < n; u strongly reduced (no 3-site, so a region with one
run on u has i ≥ 4); v Dehn-reduced, |v| ≤ L; M a reduced annular diagram for (u, v) with exactly σ = 3 v-shells;
g_max = |v| − 3(n − P₃) and 2 g_max < n (true for all 455 candidates). Curvature: κ(x) = 6 − 2d(x) for every vertex (boundary
vertices included: boundary runs are single edges, so Σκ = 6χ), κ(D) = 6 − i(D) − 2e(D). **Non-singular** means that the v-layer
has no bead: R49's tiles are then only S (shell: e = 1, i = 3, κ = +1), B (e = 1, inner side a product of k ≥ 2 pieces = k edges,
i = k + 2, doubled cost 2(k − 2)) and C (column: one run on v and one on u, sides of i₁, i₂ edges, doubled cost 2(i₁ + i₂ − 2)),
with junctions of degree 3 (consecutive tiles share one edge, the *spoke*, from v into M; cost 0) or wild (the junction vertex q on
v has degree 4: the two side edges A_k, B_{k+1} bound a region P that meets v only in q; doubled cost 4). Lemma NP (R49) excludes
pocket tiles. In the non-singular case every vertex and every non-shell region has κ ≤ 0 (R49 Theorem G), so, since Σκ = 0 and
the three shells give +3, **the non-shell defects −κ sum to exactly 3** (doubled: the budget 6).

For a non-column tile X_k write its complement as c_k = A_k M_k B_k: A_k is the side edge at its right junction, M_k its inner
side (one edge for a shell, k ≥ 2 edges for a B tile), B_k the side edge at its left junction. A side edge is a single edge (a
vertex on the common boundary of two regions has degree 2).

### 1.2 Lemma V

A vertex of degree d has defect 2d − 6. Two vertices of degree ≥ 4 have defect ≥ 4 > 3 and one of degree ≥ 5 has defect ≥ 4; so
every vertex has degree 3 except at most one of degree 4. In particular a tiling with a wild junction (whose vertex q has degree 4)
has no other vertex of degree ≥ 4, and a vertex of degree 4 is affordable only if the tiling's doubled cost is ≤ 2. ∎

### 1.3 Γ and Lemma A

Γ (read counterclockwise, i.e. as the regions below read their boundaries) is Γ = ∏_k M_k⁻¹ J_k with J_k = w_k (the lower end of
the spoke, at a degree-3 junction) or J_k = a_k A_k⁻¹ q_k B_{k+1}⁻¹ b_{k+1} (wild junction: up the side edge of X_k to q_k and down
the side edge of X_{k+1}). A column ends Γ (an open segment ends at the column's side) and a new segment starts after it.

*Vertices of Γ.* (i) w_k has the three edges spoke, last edge of M_k, first edge of M_{k+1} unless it is the degree-4 vertex; then
the three faces around it are X_k, X_{k+1} and one face Y below, so the region below M_k's last edge and below M_{k+1}'s first edge
is the same, and ∂Y runs through w_k. (ii) q_k has the four edges v, v, A_k, B_{k+1}; the faces are X_k, P, X_{k+1} and the outside,
so ∂P runs A_k⁻¹ B_{k+1}⁻¹ through q_k. (iii) An internal vertex of a B tile's inner side has degree ≥ 3 and its third edge cannot
enter X_k: it goes down. (iv) a_k (b_{k+1}) has the edges M_k's last edge, A_k and a third edge, which goes down. (v) Inner
vertices of a shell's inner side or of a side edge do not exist (single edges). *Attachment points* are the vertices of types
(iii), (iv), the ends of an open segment, and w_k if it is the degree-4 vertex.

**Lemma A.** If a, a′ are consecutive attachment points (or ends of an open segment) then the arc α of Γ from a to a′ is a
contiguous part of the boundary of one region Y (the face below its first edge), so α is a subword of a cyclic relator word, and
|α| ≤ n − 1 because ∂Y also contains the edge leaving Γ at a (or the column side). *Proof:* by (i), (ii), (v) the face below Γ does
not change at non-attachment vertices. ∎

**Corollary (ring).** A closed Γ has an attachment point: otherwise the face below Γ would contain the closed essential curve Γ in
its boundary and lie between Γ and u, i.e. it would be an annulus. ∎

The check uses Lemma A with every attachment-point option (the degree-4 upgrade of one w_k only when there is no wild junction and
the tiling's doubled cost is ≤ 2), orientation-free (subwords of W and W⁻¹). Adding cut points only weakens the test, so treating
a_k, b_{k+1} as attachment points is safe even when the faces on both sides happen to coincide.

### 1.4 Lemma R (the ring lemma)

Shape SSS (three shells, no B or C tile). Two wild junctions cost 8 > 6.

*(I) All junctions of degree 3.* Γ = M₁⁻¹ w₁ M₂⁻¹ w₂ M₃⁻¹ w₃ has no attachment point of types (iii), (iv), so by the Corollary
some w_j has degree 4 (exactly one, Lemma V); it uses defect 2, leaving 1. Let f be its fourth edge. The faces at w_j below Γ are
on the two sides of f; going round Γ through the other two w's (degree 3, (i)) they are the same region R. So ∂R = Γ_j f K f⁻¹,
with K the closed path of ∂R at the lower end z of f (f is not a loop: w_j would have degree 5), and i(R) = 3 + 2 + |K| ≥ 5.
- (I.A) R interior: C(7) gives i(R) ≥ 7, the budget 2 + (i − 6) ≤ 3 gives i(R) = 7, |K| = 2 (`ringI_interior`), K = k₁k₂ with
  vertices z, z′, and all other defects are 0. z has degree 3 (edges f, k₁, k₂), so the face below k₁ and k₂ is one region Q; at z′
  the third edge g goes down and Q is on both sides of g, so ∂Q = k₁⁻¹k₂⁻¹ g L′ g⁻¹ (read from z′). Q is flat; it is not interior
  (defect ≥ 1), so it touches u, and i(Q) ≥ 4 with i + 2e = 6 gives i(Q) = 4, e(Q) = 1 (`ringI_Q_flat`): L′ is all of u. The edges
  f, k₁, k₂, g are pieces.
- (I.B) R touches u: i(R) ≥ 5, e ≥ 1, defect i + 2e − 6 ≤ 1 gives i = 5, e = 1 (`ringI_touch`): K is all of u, ∂R = Γ_j f u′ f⁻¹.

*(II) One wild junction* (say between X₃ and X₁; q₃ is the degree-4 vertex, defect 2, so all other vertices have degree 3).
Γ = M₁⁻¹ w₁ M₂⁻¹ w₂ M₃⁻¹ a A₃⁻¹ q₃ B₁⁻¹ b: two attachment points a, b, two arcs. The region R below M₁M₂M₃ (one region, through w₁, w₂)
and the region P below A₃⁻¹B₁⁻¹ share the down-edges η₃ at a and η₁ at b (η₃ ≠ η₁: a single edge from a to b would make P an interior
region with i = 3). So i(R) ≥ 5 and R has defect ≥ 1 (interior: i ≥ 7; touching u: i + 2e − 6 ≥ 1); hence P has defect 0, P is not
interior (`ringII_P_not_interior`), i(P) ≥ 4, e(P) ≥ 1 give i(P) = 4, e(P) = 1 (`ringII`): ∂P = A₃⁻¹B₁⁻¹ η₁ u_P η₃⁻¹ with η's single
edges ending on u at h₁, h₃. R has defect exactly 1. The part of ∂R from h₃ to h₁ is a u-run: otherwise h₃ would have the four
edges η₃, the u-edges on both sides and an edge of ∂R (degree 4, but q₃ is the only one). u_R and u_P are nonempty (else R or P
would be interior with i = 5 or 4 < 7). So ∂R = M-arc η₃ u_R η₁⁻¹ and u = u_P u_R. ∎

R49's sketch had only (I.A) (with "everything between K and u flat"); (I.B) and (II) are the other two cases, and (II) is in fact
the more frequent SSS shape among the survivors (of their 2,063 non-singular tilings, 284 are SSS with one wild junction and 15 are
SSS with three degree-3 junctions).

### 1.5 Lemma Col

Let a column C have a side consisting of one edge E, at a degree-3 junction, with a non-column neighbour X. E is the spoke: it runs
from v to a vertex t on u, with C on one side and X on the other. X's inner side starts at t with an interior edge (X has no run on
u), and the face between that edge and u is a third region. So t has the four edges E, X's first inner edge and the two u-edges:
degree ≥ 4, doubled cost ≥ 4 (`column_side_penalty`). The two lower ends of a flat column (i₁ = i₂ = 1) between two such neighbours
are the two ends of its nonempty u-arc, so the flat column costs 0 + 4 + 4 > 6 (`flat_column_between_noncolumns`). The check adds
these penalties to R49's column cost 2(i₁ + i₂ − 2) (minimised over the R49-feasible (i₁, i₂)). ∎

### 1.6 Lemma 1L (one layer at full budget) and the two escapes

Assume the tiling (with its explicit edges, B splits, column sides and penalties) has doubled cost exactly 6. Then everything not
charged by the tiling is flat (`full_budget_no_interior`, `full_budget_no_degree_four`): no interior region (C(7): defect ≥ 1),
every vertex not charged has degree 3, and every region below Γ is a region touching u with i + 2e = 6:
- a region with two runs on u would cut off a disc Z between it and u; the pocket count of R47/R49 (Σ_Z κ_M = 2 + k > 0) needs
  positive curvature in Z, and Z contains no shell (u has no 3-site): impossible; so e = 1 and i = 4 (`full_budget_u_tile_flat`);
- **no wedge**: the down edge at an attachment point a_j ends on u. Otherwise its lower end x has degree 3 and the third face F below
  x is a region between D_{j−1} and D_j (the regions below the two arcs at a_j); F cannot reach Γ (the strip between D_{j−1} and D_j
  meets Γ only in a_j), so the regions below x form a disc ("wedge") bounded by k_L ≥ 1 edges of D_{j−1}, k_R ≥ 1 edges of D_j and a
  u-arc, all of them flat (i = 4, e = 1) with all vertices of degree 3. Counting (Euler: E_in = F_w + V_w − 1; edge ends:
  2E_in = 3V_w + (k_L − 1) + (k_R − 1) + (F_w − 1); sides: 4F_w = k_L + k_R + 2E_in) gives k_L + k_R = 0 (`wedge_count`), a contradiction
  (`wedge_impossible`; the smallest case is `wedge_is_two_site`: one wedge region with i = 2, a 2-site of u);
- **distinct arcs, distinct regions**: a region on both sides of a down edge g encloses, at the lower end of g, a disc (a pocket
  without shells, impossible) unless the closed path there is all of u (closed Γ with one attachment point: ρ = Γ_a g u′ g⁻¹, which
  the DP includes as t = 1); a region below two non-consecutive arcs would enclose the regions between them away from u.

So the regions D_j below the arcs ω_j satisfy ρ_j = ω_j g_{j+1} μ_j g_j⁻¹ (g's the single down edges, μ_j nonempty u-runs) and
u_cw = μ_{t−1} ⋯ μ₀ (closed Γ), resp. for a sector between consecutive columns C, C′ (path Π = up C's right side below its
junction, along Γ, down C′'s left side) ρ₀ = ω₀ g₁ μ₀, ρ_j = ω_j g_{j+1} μ_j g_j⁻¹, ρ_t = ω_t μ_t g_t⁻¹, and u_cw = a′(C₀) M(s_{r−1})
a′(C_{r−1}) ⋯ a′(C₁) M(s₀) with M(s) = μ_t ⋯ μ₀ and a′(C) the column's u-arc in its explicit split c = S₂ a′ S₁ —
**provided no region below an arc is a v-tile** ("fold"). Folds are not excluded by curvature (a v-tile below an arc cuts off a disc
with Σ κ_M = k′ ≥ 2 that can hold two shells; two columns meeting below a group of shells cut off a disc with Σ κ_M = k₁ + k₂; a
column can even wrap round u with its own side edge f on both sides). The check therefore *escapes* (keeps the tiling) whenever a
fold is possible:
- (non-column v-tile X below α): then α with one interior edge of X on each side is a run of consecutive interior edges of X, so α
  is a concatenation of consecutive edges of X's inner side; escape if α or α⁻¹ is such a word (interior arcs; end arcs of a sector
  touch u along an edge, so their region is not a non-column v-tile);
- (column C below α): α's edges are consecutive side edges of C, so α or α⁻¹ is a subword of C's side word S₂ or S₁ in the explicit
  split; escape if this holds for some column, other than the occurrence formed by α's own letters (for every arc, end arcs included).

This part is a proof on paper with the steps above; it is less detailed than §1.2–1.5 and has not been checked independently, so
results that use it are labelled "conditional on Lemma 1L".

### 1.7 The finite check

`round50_exact_ring.py test SURVFILE`: for each candidate (W, u, v), (1) enumerate every non-singular T₃ tiling (R49's tile types and
costs, shells' inner sides one nonempty piece, B splits into 2–6 pieces, explicit side-edge lengths at wild junctions, every closure
edge; canonical anchor = the shell with the smallest start); (2) for every explicit choice: tile options with Col penalties, cost ≤ 6
(else *cost*); (3) Lemma A on Γ (else *arc*); (4) SSS with three degree-3 junctions: (I.A) or (I.B) must hold (else *ringI*); SSS
with one wild junction: the t = 2 identity of (II) (else *ringII*); (5) cost exactly 6 and columns: the sector identity over all
explicit column splits with exact total cost 6, with both escapes (else *sector*); cost exactly 6, closed: the two-layer identity
with the non-column escape (else *twolayer*). A tiling dies if every explicit choice dies; a candidate dies if every tiling dies.
Candidates with a singular (bead) T₃ tiling (`round50_exact_singular.py`: R49's filter accepting only tilings with a bead corner)
are left open. Levels: **A** = only *edge*, *cost*, *arc* used; **B** = also *ringI* / *ringII*; **C** = also *sector* /
*twolayer*.

## 2. The 455 survivors (Question 1)

Input: `results/round49_exact_s3_lam36_survivors.txt` (455 candidates, 175 open pairs / 594 lines, 173 distinct W, |u| 7–13,
|v| 22–27). Per candidate (`results/round50_exact_ring455.txt`; candidate lines and a per-pair table with the R49 line counts):

| | candidates | pairs (lines) |
|---|---|---|
| level A (edge / cost with Col / arc) | 349 | **111 (422) certified** |
| level B (+ ring lemma) | 4 | — (their pairs also contain level-C or open candidates) |
| level C (+ Lemma 1L) | 41 | 20 (26) certified **if Lemma 1L holds** |
| a non-singular tiling survives | 9 | 44 (146) open |
| v has a singular (bead) T₃ tiling | 52 | (included in the 44) |

Kills by reason (over explicit choices of dead tilings): cost 452,711, edge 22,790, arc 6,504, sector 124, ringI 4, ringII 0,
twolayer 0. The surviving non-singular tilings are SSSC (11), SSSCC (4), SSCS (3), SCSS (1), SSSB (1): all but one have a column
(survival means: some explicit choice passes the arc test and has cost < 6, or has cost 6 and passes the sector / two-layer DP,
possibly through one of its escapes). The SSS shapes (all three junction
patterns) are all killed (the ring lemma kills 4 candidates outright; elsewhere the arc test already does it).

**So 111 more pairs (422 lines) of V20b bwl 27 are exact at L = 27** (computed; rests on R49's Theorem G and Lemma NP — through the
tiling — and on Lemmas V, A, Col). With R48–R49: 3,683 of the 3,818 λ₃ ∈ {3, 6} pairs (9,376 of 9,665 lines) are exact at 27; open
at λ₃ ∈ {3, 6}: 135 pairs / 289 lines — the 44 / 146 here with a candidate that survives or has a bead tiling, the 20 / 26
conditional on Lemma 1L, and R49's 70 U3SITE pairs and 1 pair at the DR₂ step budget.

**Second checks.**
1. *Enumeration*: `round50_exact_tilecheck.py` re-enumerates all non-singular T₃ tilings from R49's Python transition system
   (`round49_exact_gapfilter.search` without its state memo, every shell as anchor, every closure edge) and compares the sets of
   (start, type, rotation, length, edge) tilings: **455 / 455 identical** (`results/round50_exact_tilecheck455.txt`).
2. *Positive control*: `round50_exact_controls.py` runs the same check at σ = 2 on R46's validated genuine partners (C(7), not P3,
   2P₂ < n): 16 / 16 applicable stay open (2 not applicable: 2 g_max ≥ n), and in each of them the sector DP (15) or the two-layer
   DP (1) finds an explicit decomposition consistent with u (`results/round50_exact_controls.txt`). This tests Lemma A, Col and the
   DPs on real diagrams; the SSS-specific branches (Lemma R) have no σ = 3 positive control (no σ = 3 partner is known).
3. Consistency (not independent): an earlier version of the program, without the DPs and the escapes, had 401 RING-DEAD candidates,
   among them all 353 level A / B candidates; the singular-tiling flags and tiling counts of `round50_exact_singular.py` agree with
   a first scratch survey on all 455 candidates.

No candidate gives a partner: the check is a necessary condition, and the 9 + 52 open candidates remain unseparated, unjoined words
(R49: no S_k, k ≤ 8, separation; cap-32 components of u complete without v).

## 3. Joins first (Question 2)

### 3.1 DR₂^full and mincap

`dr2only --full --noc3 --maxsig 4 certify3 FILE L` (R49's `round49_exact_noc3.py` build of R48's `round48_exact_dr3`; DR₂^full of
every pair, no C3 step; "EXACT1" = DR₂^full ∩ {≤ L} = {u}, i.e. no σ ≤ 2 partner other than u; the σ ≥ 3 part is not examined).
Split files of R49 (`round49_exact_split.py`).

| closure (L) | part | pairs (lines) in file | processed pairs | EXACT1 pairs (lines) | MULTI | SKIP-BUDGET | U3SITE |
|---|---|---|---|---|---|---|---|
| E562 bwl 32 (32) | σ_max = 4 | 13 (58) | 13 (all) | 13 (58) | 0 | 0 | 0 |
| V20b bwl 25 (26) | σ_max = 4 | 31 (180) | 31 (all) | 22 (119) | 0 | 3 (23) | 6 (38) |
| V20b bwl 26 (26) | σ_max = 4 | 32 (456) | 32 (all) | 22 (362) | 0 | 4 (40) | 6 (54) |
| E562 bwl 34 (34) | σ_max = 4 | 55 (221) | 55 (all) | 53 (218) | 0 | 2 (3) | 0 |
| V20b bwl 25 (26) | σ_max = 3, λ₃ = 5 | 381 (740) | 381 (all) | 359 (715) | 1 (1) | 0 | 21 (24) |
| V20b bwl 26 (26) | σ_max = 3, λ₃ = 5 | 424 (2115) | 424 (all) | 402 (2089) | 1 (1) | 0 | 21 (25) |
| E562 bwl 34 (34) | σ_max = 3, λ₃ = 7 | 185 (443) | 43 (partial) | 43 (236) | 0 | 0 | 0 |
| V20b bwl 25 (26) | σ_max = 3, λ₃ = 2 | 1462 (2445) | not run | | | | |
| V20b bwl 26 (26) | σ_max = 3, λ₃ = 2 | 1591 (5209) | not run | | | | |
| E562 bwl 34 (34) | σ_max = 3, λ₃ = 4 | 963 (2598) | not run | | | | |
| E562 bwl 34 (34) | σ_max = 3, λ₃ = 1 | 1340 (2664) | not run | | | | |

(E562 bwl 34 λ₃ = 7 was stopped after 43 of 185 pairs at the end of the round; the four λ₃ ∈ {1, 2, 4} files, 5,356 pairs, were not
reached.)

There is exactly one DR₂^full word ≤ L other than u in the processed files, for one pair that occurs in both V20b bwl 25 and
V20b bwl 26 at λ₃ = 5: W = xxxxxxyXXXXXYXXXXXYYYXyXy, u = x¹¹y² (|u| = 13), v = XXXXXXXYxYxyyXXXXXYYYXy (|v| = 23, tagged
ladder / beads by `dr2only`). `open42g --mincap`: joined to u at cap 24 (excess 1, ball 5); independent check with R36's
`round36_peak_frozen.connect`: not joined at cap 23, joined by 2 moves at cap 24 (and at 26). So **no non-exact
line was found** in the processed files; the SKIP-BUDGET pairs (DR₂ step budget 2·10⁸) and the U3SITE pairs are undecided at the
DR₂ level. Weak C3 + T₃ (+ the ring check) was run on V20b bwl 25 and bwl 26 at λ₃ = 5 only (§3.2), and the ring check on R49's remaining
V22 bwl 24 / E562 bwl 32 candidates (§3.4); the other files, new S_k separations and T₃ on F₃ λ₃ = 5 were not reached.

For each line: the published closure conclusions (R46: exactness of the σ_max ≤ 2 lines) are not touched — all lines here are
SKIP-SIGMA lines of R46 (σ_max ≥ 3), not covered by any published "exact at L" claim, and none needs an exception.

### 3.2 V20b bwl 25 and bwl 26, λ₃ = 5: weak C3 → T₃ → ring check

The two remaining-closure files whose DR₂^full is complete and that have σ_max = 3 (L = 26; every partner of length ≤ 26 has
σ ≤ 3), through the whole pipeline (`round50_exact_runs.sh pipe [SPLIT]`; `results/round50_exact_b25lam5.txt.gz`,
`results/round50_exact_b26lam5.txt.gz`):

| step | tool | V20b bwl 25 (381 pairs / 740 lines) | V20b bwl 26 (424 pairs / 2,115 lines) |
|---|---|---|---|
| DR₂^full + weak C3 | R48 `round48_exact_dr3 --full certify3` | 9 min: 5 EXACT1 (5 lines), 21 U3SITE (24), 355 CAND3 (711) with 71,526 candidates | 6 min: 6 EXACT1 (6), 21 U3SITE (25), 397 CAND3 (2,084) with 75,946 candidates |
| T₃ | R49 `round49_exact_tile test` + `round49_exact_tally.py` | 4 min: 70,037 dropped, 1,489 kept; 212 pairs (475 lines) certified, 143 (236) open | 4.5 min: 74,366 dropped, 1,580 kept; 230 pairs (1,445 lines) certified, 167 (639) open |
| ring check | `round50_exact_ring.py test` | 4 min: 1,447 level A, 2 level B, 37 level C, 3 survive | 5 min: 1,508 level A, 2 level B, 60 level C, 10 survive |
| bead test | `round50_exact_singular.py --singonly` on the candidates of pairs whose candidates all die | 1,433 candidates, 44 with a bead T₃ tiling | 1,514 candidates, 56 with a bead T₃ tiling |
| verdict (pairs (lines)) | `round50_exact_pipetally.py` | EXACT1 5 (5), CERT-T3 212 (475), **CERT-A 99 (170)**, CERT-C 6 (6), OPEN 38 (60), U3SITE 21 (24) | EXACT1 6 (6), CERT-T3 230 (1,445), **CERT-A 108 (376)**, CERT-C 6 (10), OPEN 53 (253), U3SITE 21 (25) |

In each file one CERT-A pair has the further DR₂^full word of §3.1 (joined to u at cap 24 < 26). So **316 of the 381 pairs (650 of
740 lines) of V20b bwl 25 and 344 of the 424 pairs (1,827 of 2,115 lines) of V20b bwl 26 at σ_max = 3, λ₃ = 5 are exact at
L = 26** (computed; rests on R49's Theorem G and Lemma NP, R48's Theorem S′ and weak C3, and Lemmas V, A, Col); 6 pairs (6 lines)
resp. 6 pairs (10 lines) more if Lemma 1L holds. Open: 38 pairs / 60 lines resp. 53 pairs / 253 lines, plus 21 U3SITE pairs in
each. The ring check took the T₃-open pairs from 143 to 38 (+ 6 conditional) and from 167 to 53 (+ 6): level A alone removes
1,447 of 1,489 resp. 1,508 of 1,580 T₃-tileable candidates (95–97 %; at V20b bwl 27 it removed 349 of 455, 77 %, most of the rest
having bead tilings). Second check of the tiling enumeration on these files: `round50_exact_tilecheck.py` on a random sample (seed 50) of 40 + 40
T₃-tileable candidates gives identical tiling sets for all 80 (`results/round50_exact_tilecheck_pipe.txt`); the verdict counts
add up with the T₃ tallies (CERT-A + CERT-C + OPEN = T₃-open pairs, in pairs and in lines).

### 3.3 The shape of the non-exact F₃ lines

R49's three non-exact F₃ bwl 21 pairs have u = x⁶y·Xy·(x⁴y)³, x⁵y(x³y)³XXy, x⁵y(x⁴y)³XYxyy: one block x^a y, three equal blocks
x^b y (a > b ≥ 3) and a tail of ≤ 6 letters. Scanning every σ_max ≥ 3 line of the seven closures of R49's split (30,751 lines:
V22 bwl 24, F₃ bwl 21, E562 bwl 32 / 34, V20b bwl 25 / 26 / 27) for this shape (all rotations of u^{±1} and all 8 signed
permutations of {x, y}; `round50_exact_shape.py`, `results/round50_exact_shape.txt`): **exactly 3 lines match, the three known
non-exact pairs.** Loosening to a ≠ b, b ≥ 2 gives 852 matches (204 in F₃ bwl 21, 648 in the other closures); none of the 201 extra
F₃ lines has a DR₂ word that is not joined inside the cap (R49 joined all other F₃ DR₂ words), and the 41 loose matches among the DR₂^full lines processed here (V20b bwl 25 / 26) are all EXACT1. So the strict shape
singles out the known examples exactly but predicts no further non-exact line; whether it forces excess 3 remains open (heuristic:
the DR₁ partners of all three are bead words XXyXY… built from the three equal blocks).

### 3.4 R49's remaining σ_max = 3 candidates at V22 bwl 24 and E562 bwl 32

R49 (§4) left 46 pairs / 47 lines of V22 bwl 24 (L = 28) and 34 pairs / 89 lines of E562 bwl 32 (L = 32) open, with 118 and 49
candidates that have a T₃ tiling and no separating homomorphism to S_k, k ≤ 8 (UNSEP in `certificates/round49_exact_sep_k8.txt`,
`certificates/round49_exact_sep_k8_e562.txt`). The ring check on these 167 candidates (`round50_exact_runs.sh others`,
`round50_exact_othtally.py`, `results/round50_exact_others.txt`; 1 min): all 167 die (148 level A, 2 level B, 17 level C); the bead
test finds one candidate with a bead T₃ tiling (E562 bwl 32, W = xxxyxxyyXXyXXYYxxYYXXYXXyyyxYXYY, u = xyyyxYY,
v = XYYYXYYYXyyxyXYYYXyyxyXYYYXyyxy). Second check: `round50_exact_tilecheck.py` gives identical non-singular tiling sets for all
167. Per pair (a pair is certified when each of its unseparated candidates dies at that level with no bead tiling; its other
candidates were removed by R49):

| closure (L) | R49 open | CERT-A | CERT-B | CERT-C (if Lemma 1L) | open |
|---|---|---|---|---|---|
| V22 bwl 24 (28) | 46 (47) | 38 (39) | 1 (1) | 7 (7) | 0 |
| E562 bwl 32 (32) | 34 (89) | 27 (80) | 0 | 6 (8) | 1 (1) |

So **V22 bwl 24: 1,162 of 1,169 σ_max = 3 pairs (1,179 of 1,186 lines) are exact at 28, all of them if Lemma 1L holds; E562 bwl 32:
550 of 557 pairs (961 of 970 lines) exact at 32, 556 if Lemma 1L holds, one pair (one line) open** (computed; rests on R49's T₃
and S_k certificates, Theorem G, Lemma NP and Lemmas V, A, Col, and Lemma R for the level-B pair). The σ_max = 4 lines of these
closures and their U3SITE / SKIP-BUDGET pairs are not covered.

## 4. σ = 4 and the U3SITE pairs (Question 3): not done

Not attempted this round (time went to Lemma 1L, the folds and the pipeline of §3.2). Plan unchanged from R49 §5–6: (i) T₄ needs
the case of a pocket region holding a bead corner; Lemma V's analogue at σ = 4 (defect budget 4: at most two vertices of degree 4,
or one of degree 5) and Lemma A (which does not use the budget) carry over and would give a first σ = 4 arc filter; (ii) u-shell
flips for the U3SITE pairs (13 + 70 of R48, 266 of R47, and the 21 + 21 U3SITE pairs of V20b bwl 25 / 26 λ₃ = 5 found here).

## 5. Files and reproduction

Written this round (all under the track's patterns):

- `experiments/round50_exact_ring.py` — the ring / arc check (§1.7): `test SURVFILE [K NCH]` (one RING-DEAD / RING-OPEN line per
  candidate with the tilings' shapes and the kill reasons used), `one W u v` (details).
- `experiments/round50_exact_tilecheck.py` — independent re-enumeration of the non-singular T₃ tilings (second check of step 1).
- `experiments/round50_exact_singular.py` — which survivors have a singular (bead) T₃ tiling (R49's filter, bead tilings only).
- `experiments/round50_exact_ringtally.py` — candidate levels A / B / C, pair verdicts with R49's line counts.
- `experiments/round50_exact_controls.py` — positive controls (R46's genuine σ = 2 partners).
- `experiments/round50_exact_shape.py` — the shape scan of §3.3.
- `experiments/round50_exact_pipetally.py` — per-pair verdicts of the pipeline DR₂^full → weak C3 → T₃ → ring → bead test (§3.2).
- `experiments/round50_exact_runs.sh` — reproduction (`ring`, `tilecheck`, `controls`, `dr2`, `mincap`, `pipe`, `shape`, `lean`).
- `results/round50_exact_ring455.txt` — per candidate: level and ring output; per pair: verdict, lines, candidate levels.
- `results/round50_exact_singular455.txt`, `results/round50_exact_tilecheck455.txt`, `results/round50_exact_controls.txt`,
  `results/round50_exact_shape.txt` — the bead survey, the second check, the controls, the shape scan (§3.3).
- `experiments/round50_exact_othtally.py` — §3.4: extraction of R49's unseparated candidates and per-pair verdicts.
- `results/round50_exact_others.txt` — §3.4: verdicts, ring, bead test and tiling recheck of the 167 candidates.
- `results/round50_exact_dr2.txt` — §3.1: the certify3 status lines of every processed DR₂^full file and the mincap lines.
- `results/round50_exact_b25lam5.txt.gz`, `results/round50_exact_b26lam5.txt.gz` — §3.2: per-pair verdicts, certify3 lines
  (candidates counted), T₃ tally, ring and bead test outputs; `results/round50_exact_tilecheck_pipe.txt` — the sample second check.
- `lean/ACResearch/Round50/ExactRing.lean` — the arithmetic of Lemmas V, R, Col and 1L (16 theorems; no `sorry`, no
  `native_decide`; `#print axioms`: propext, Classical.choice, Quot.sound only). Check: `nice -n 5 lake env lean
  ACResearch/Round50/ExactRing.lean` (4 s).

Scratch (not in the repository): `/tmp/claude-0/s/481689775154/scratchpad/exact50` (binaries built from R42 / R48 / R49 sources as
in `round49_exact_runs.sh build`, R49's split files, raw outputs).

## 6. Leads for Round 51

1. **Singular (bead) tilings and the 9 surviving non-singular candidates (44 pairs / 146 lines at V20b bwl 27).** 52 survivors
   have a bead T₃ tiling; Lemma A extends to them (Γ then passes the bead corners; the copy segment of a bead is an arc whose region
   below is the bead region), and Lemma V gives the corner degrees. Most surviving non-singular tilings have a column and survive
   through the column-fold escape: a sharper fold analysis (e.g. the disc cut off by two columns meeting below a group of shells
   has Σκ_M = k₁ + k₂, so it holds k₁ + k₂ ≤ 3 shells and little else) should remove most of them.
2. **Lemma 1L in full** (wedge count, distinct regions, the two fold escapes), checked independently: it would add 20 pairs /
   26 lines at V20b bwl 27, 6 + 6 pairs at V20b bwl 25 / 26 λ₃ = 5, 7 at V22 bwl 24 (closing its σ_max = 3 part) and 6 at E562
   bwl 32 (level C). The same one-layer DP gave the right u on all 16 genuine σ = 2 partners, so it is the natural σ = 2 / σ = 3
   reconstruction tool.
3. **The pipeline DR₂^full → weak C3 → T₃ → ring check on the remaining closures** (cheap: 20 min for V20b bwl 26 λ₃ = 5;
   still to do: V20b bwl 25 / 26 λ₃ = 2, E562 bwl 34, F₃ bwl 21 λ₃ = 5 / 2, E562 bwl 32 σ ≥ 3 parts of σ_max = 4 lines), and σ = 4: Lemma A holds verbatim at σ = 4
   and Lemma V becomes "at most two vertices of degree 4, or one of degree 5" (defect budget 4, doubled 8), so an arc filter for R49's 1,069 weak C4
   candidates at V20b bwl 27 is a direct extension of `round50_exact_ring.py` (tile set: Lemma NP's σ = 4 pocket tiles added).
