# Round 41 — track `exact`: Dehn-reduced partner certificates make every P3 line exact; the excess-0 observation explained and refuted; V20b at bwl 27

**No disproof is claimed.** Nothing here is a counterexample to Andrews–Curtis. Every closure below ends with all end states in the
local group D (|D| = 12) and no reflection outside D. Finite searches are never a disproof.

Labels: **proved** (proof written here), **computed** (reproduction command in §4 plus an independent second check), **Lean**
(theorem name), **external**, **open**, **conjectured**, **heuristic**.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Theorem DR (exactness by Dehn-reduced partners).** Let W be P3 and not a proper power, s cyclically reduced, s ≠ 1 in G_W, C ≥ max(L, \|s\|). (a) The undirected ball of cap C of s contains every partner of length ≤ L iff it contains every *Dehn-reduced* partner of length ≤ L. (b) The set DR(s) of Dehn-reduced partners is the set of Dehn-reduced inner boundary words of the one-layer diagrams (annular ladders, chains of ladder beads, brick walls) on one fixed Dehn reduction u of s, and these are enumerated exactly by a finite label search (`round41_exact_dr.py`). So exactness needs no large ball: only the cap-L ball (the closure's own family) and the enumeration of DR(s). | proved (§1.2); abstract core Lean `ACResearch.Round41.ExactDR.exact_iff_dr` |
| 2 | **Validation of the enumeration** against the Theorem 3 balls (which contain every partner of length ≤ L): on 698 lines (300 random closure lines, 80 closure lines with two Dehn-reduced partners, 240 synthetic lines with long relator subwords, 78 synthetic brick walls; caps 13–44, 1.78 million ball words for the 80 closure lines alone) the Dehn-reduced words of the ball equal the enumerated DR(s) restricted to length ≤ L: **0 mismatches in either direction**; the planted brick-wall partner was found by the ball and by the brick enumeration in 78/78 cases. | computed |
| 3 | **Every P3 component line is exact** (all certificates EXACT, none MISSING): F₃ bwl 21 L 26: 26,416 lines (26,271 pairs; the 80 lines left by Round 40 included): exact share **32.5 % → 32.6 %**; V20b bwl 25: 82,669 lines (74,325 pairs) **19.4 % → 38.9 %**; V20b bwl 26: 145,991 lines (123,472 pairs) **0 → 38.5 %**; V22 bwl 24 L 28: 1,306 lines **2.3 % → 10.9 %**; E562 bwl 32 L 32: 70,042 lines (66,438 pairs) **0 → 67.9 %**; V20b bwl 27 L 27 (this round's run, incomplete, §3): in a random sample of 30,000 component lines, 16,023 lines are P3 (15,923 pairs), all EXACT. The closure's component equals the certified ball (or the ball plus the start word) on every line not stopped by the closure's own BFS budget. | proved (Thm DR) + computed |
| 4 | **Excess 0 explained.** If DR(s) has one element, every partner t of s of *any* length lies in the ball of cap max(\|s\|, \|t\|) of s (excess 0, for every L). This holds for **26,197 of the 26,271** F₃ P3 pairs (99.7 %) and **74,319 of the 74,325** V20b bwl 25 pairs; every other pair has \|DR(s)\| = 2. | proved (Lean `excess_zero_of_unique`) + computed |
| 5 | **Excess 0 is false in general, also inside the closures.** F₃ bwl 21 contains P3 pairs whose Dehn-reduced partners need detours: W = xxyxyXyXYxYYXYXyxYXXY (\|W\| = 21, m = 4, E\* = 11), u = XYxYXyXYxYxyXy (14 letters) has a partner v = XXYxYXyxYXXYxyxY (16 letters) that lies in the undirected ball of u of cap 19 but not of cap 18 (the cap-18 ball is {u}): **excess 3**. Of the 80 F₃ / V20b closure pairs with two Dehn-reduced partners, 64 have excess 0, 10 excess 1, 6 excess 3; E562 bwl 32 has pairs with excess up to 6; synthetic P3 ladders reach excess 9 (m = 5). No observed excess exceeds 2m − 1. The least caps were computed by the C++ packed balls and recomputed by an independent Python search (80/80 agree). | computed |
| 6 | **Exactness thresholds.** For every pair with \|DR(s)\| ≥ 2 the cap-L family is exact for every L ≥ the least cap K joining the Dehn-reduced partners (Lean `exact_of_dr_connected`): K ≤ 21 for F₃ bwl 21 and V20b bwl 25, K ≤ 29 for E562 bwl 32 (\|DR\| = 1 for 99.9 % of its 66,438 pairs); so these P3 lines are exact for every L ≥ 26 (E562: L ≥ 29), not only for the L of their closure. | proved + computed |
| 7 | **V20b bwl 27 L 27** (undirected, `--symbfs --symconnect --descend`, Round 40's program): the BFS expanded all 2,366,492 nodes in 87 min and wrote its signature (1,574,991 component lines; every class of the bwl 26 run present), then hit the 3 GB limit (`std::bad_alloc`) in its final phase, so the family test, HUBOPEN and INFSTAB outputs are lost: **not a completed closure**, no certificate. In the signature all 1,318,360 end states are T(2,5) or T(2,11) and every reflection lies in D (0 outside). | computed (partial run; signature rechecked by an independent Python script) |
| 8 | Q2 (caps beyond P3): no theorem. Lemma G and the annular classification hold for C(7) classes with "Dehn-reduced" replaced by "3-reduced" (no subword that is the complement of ≤ 3 pieces), but descent to a 3-reduced word can increase the length (§2). | open |

## 1. Question 1: exact at scale

### 1.1 Why a new method

Round 40 made P3 lines exact by comparing the cap-26 ball with the ball of the Theorem 3 cap max(26, \|s\|) + E\* (32–57). The latter
balls have 10³–10⁶ words (a cap-45 ball: 1,075,534 words, against 49 words at cap 26), so 80 F₃ lines and 36,752 V20b pairs were left.
The observation behind this round: on almost every line the Dehn-reduced partner is unique, and partners of length ≤ L can only fail to
be in the cap-L ball through a *Dehn-reduced* partner.

### 1.2 Theorem DR (proved)

Notation as in Rounds 38–40: R = the distinct rotations of W and W⁻¹, a piece is a common prefix of two distinct elements of R, m the
longest piece, P_k the longest product of k pieces inside an element of R, P3: 2P₃ < \|W\|. A cyclic word is *Dehn-reduced* if no cyclic
subword of length > \|W\|/2 is a subword of an element of R. A *partner* of s is a cyclically reduced t with t ~ s^{±1} in G_W; B_C(s)
is the undirected ball of cap C (forward moves in both directions; Round 38 Lemma 1: neighbours = forward moves and B-moves).

**Theorem DR.** Let W be cyclically reduced, not a proper power, with P3; s cyclically reduced, s ≠ 1 in G_W; u a Dehn-reduced word
reached from s by Dehn descent; L ≤ C and \|s\| ≤ C.

(a) Every partner t of s with \|t\| ≤ L lies in B_C(s) iff every Dehn-reduced partner v of s with \|v\| ≤ L lies in B_C(s).

(b) DR(s) = {u} ∪ Lad(u) ∪ Brick(u) (as cyclic words up to inversion), where
- Lad(u) = Dehn-reduced words cyc(c₁⋯c_n) (with common arcs γ copied) for all cyclic decompositions u = a₁⋯a_n (with common arcs)
  and words f₀, …, f_n = f₀ such that every a_i f_i c_i⁻¹ f_{i−1}⁻¹ is an element of R read from the first letter of a_i, each f_i is
  empty or a piece, 1 ≤ \|a_i\|, \|c_i\| ≤ \|W\|/2, and a common arc only stands between two empty sides (annular ladders and chains of
  ladder beads);
- Brick(u) = GL_in(GL_out(u)), where GL_out(z) is the set of words cyc(b₁⋯b_n) for the decompositions z = a₁⋯a_n with columns
  a_i s_i b_i⁻¹ s_{i−1}⁻¹ ∈ R, nonempty pieces s_i, \|W\| − P₄ ≤ \|a_i\| ≤ \|W\|/2, 2 ≤ \|b_i\| ≤ P₂ (the outer bricks: bottom b_i = h_{i−1}g_i),
  and GL_in(M) the same with 2 ≤ \|a_i\| ≤ P₂ and \|W\| − P₄ ≤ \|b_i\| ≤ \|W\|/2 (the inner bricks: top g_i h_i), restricted to Dehn-reduced words.

*Proof.* (a) "Only if" is trivial. Let t be a partner with \|t\| ≤ L. Dehn descent (Round 38 Step 1: replace a cyclic subword a,
\|a\| > \|W\|/2, of an element ab of R by b⁻¹, a forward move that shortens the word) gives t = t₀ → t₁ → ⋯ → t_k = v with v
Dehn-reduced; each step is a conjugation in G_W, so v is a partner of s, and all t_i have length ≤ \|t\| ≤ L ≤ C. If v ∈ B_C(s), then
t ∈ B_C(s) (the edges are undirected). The argument is the abstract statement `exact_iff_dr` (Lean, §1.6).

(b) "⊇" (soundness): from the label identities, a_i = f_{i−1} c_i f_i⁻¹ in G_W, so u = a₁⋯a_n = f₀ (c₁⋯c_n) f₀⁻¹ (common arcs are
copied between empty sides and do not disturb the telescoping); for the brick layers u ~ M ~ v in the same way. So every enumerated word
is conjugate to u. "⊆" (completeness): let v be a Dehn-reduced partner. If v = u^{±1} as cyclic words (or u, v are conjugate in the free
group, hence equal as cyclic words) then v ∈ {u}. Otherwise, after replacing v by v⁻¹ if necessary, there is a reduced annular diagram
with outer label u and inner label v (Lyndon–Schupp V.5.2, external). By Steps 2–4 of Theorem 1 of Round 38 under P3 (Theorem 2 of
Round 39, with Lemma G in place of Greendlinger's lemma) it is a pure ladder, a pure brick wall, or a cyclic chain of beads each of which
is a ladder from corner to corner, joined by arcs common to u and v; every vertex not at a corner has degree 3; every interior edge is a
piece (≤ m) because the diagram is reduced. Read each region's boundary label from the start of its arc on u (an element of R). For a
ladder column the two boundary arcs are subwords of u resp. v, hence of length ≤ \|W\|/2 (both Dehn-reduced) and ≥ 1; consecutive
columns share their side edge, a piece, which is empty exactly at a corner of a bead; this is a configuration counted in Lad(u).
For a brick wall (outer bricks O_k with ∂O_k = a_k s_k g_k⁻¹ h_{k−1}⁻¹ s_{k−1}⁻¹ and inner bricks I_k with
∂I_k = g_k h_k t_k c_k⁻¹ t_{k−1}⁻¹, all interior edges nonempty pieces, Round 40 §1.2 notation) the four interior edges of a brick are
consecutive on its boundary, so \|a_k\|, \|c_k\| ≥ \|W\| − P₄, the arcs are ≤ \|W\|/2, and the two middle edges of each brick are
consecutive, so 2 ≤ \|h_{k−1}g_k\|, \|g_k h_k\| ≤ P₂. The middle curve M = h₀g₁h₁g₂⋯ is cyclically reduced (consecutive edges of one
region), the outer bricks form a configuration of GL_out(u) with bottoms h_{k−1}g_k, and the inner bricks one of GL_in(M) with tops
g_k h_k. So v ∈ Brick(u). The program enumerates, for every start position and every element r of R, every split of r compatible with
the previous side (pure label search, no other pruning), so it lists every such configuration. ∎

*Remarks.* (1) Nothing in (a) uses P3; (b) is where P3 enters, through the annular classification. (2) The enumeration is finite and small:
an arc of a ladder column has length ≥ \|W\|/2 − 2m, of a brick ≥ \|W\| − P₄, and every side is a piece. (3) For a line of a closure, s is
the component's word in the signature (the start word or its descended word), u its Dehn reduction (u ∈ B_C(s) since \|u\| ≤ \|s\|), and
B_C(s) is computed by Round 40's `ball_packed` (validated against `frozen_family_sym`, 0 mismatches on 170 balls).

### 1.3 Validation (computed)

`open41 --ballwords` (new mode of `experiments/round41_exact_open.cpp`, a copy of Round 40's program) prints the words of length ≤ L of a
packed ball. For a line `W s CAP BUDGET L` with CAP = max(L, \|s\|) + E\* (the Theorem 3 cap) the ball contains every partner of length
≤ L, so its Dehn-reduced words must be exactly the enumerated DR(s) ∩ {length ≤ L} (`round41_exact_dr.py validate`, which recomputes
canonical forms and Dehn-reducedness in Python, independently of the C++ code):

| test set | lines | caps | Dehn-reduced partners (ball) | enumerated | mismatches |
|---|---|---|---|---|---|
| random F₃ bwl 21 P3 lines (Thm 3 cap ≤ 37) | 150 | 32–37 | 150 | 150 | 0 |
| random V20b bwl 25 P3 lines (cap ≤ 36) | 150 | 32–36 | 150 | 150 | 0 |
| closure pairs with two Dehn-reduced partners (F₃ 74, V20b 6) | 80 | 32–43 | 160 | 160 (all ladder/beads) | 0 |
| synthetic: u from 1–3 long relator subwords (F₃, V20b classes) | 240 | 13–38 | 252 | 252 | 0 |
| synthetic brick walls (planted inner layer, u from the outer layer) | 78 | 17–41 | 234 | 234 (156 also by a brick wall) | 0 |

In the brick-wall tests the planted partner v (built from 1 or 2 inner bricks with nonempty piece sides) was found in the Theorem 3 ball
and by the brick enumeration in all 78 cases. So both directions of (b) agree with Theorem 3 on 698 lines.

### 1.4 Certification of the closures (proved + computed)

`round41_exact_dr.py lines SIG L` lists the distinct (W, s) of the P3 component lines (not proper powers, \|s\| ≤ 60) with
CAP = max(L, \|s\|); `open41 --ballwords` computes the balls; `round41_exact_dr.py certify` enumerates DR(s) and checks DR(s) ∩ {≤ L} ⊆ ball.
EXACT means that the ball is the exact set of partners of length ≤ L (Theorem DR). The closure's recorded component size was compared
with the certified ball for every line (`round41_exact_sizecmp.py`).

| closure | component lines | P3 lines | distinct pairs | EXACT | MISSING | component = ball | = ball + start word | closure budget-full | exact share before → now |
|---|---|---|---|---|---|---|---|---|---|
| F₃ bwl 21 L 26 (R39 `f3x.sig`) | 81,020 | 26,416 | 26,271 | 26,271 | 0 | 25,881 | 242 | 293 | 32.5 % → **32.6 %** |
| V20b bwl 25 L 26 (R39 undirected) | 212,740 | 82,669 | 74,325 | 74,325 | 0 | 69,260 | 13,409 | 0 | 19.4 % → **38.9 %** |
| V20b bwl 26 L 26 (R39 undirected) | 378,975 | 145,991 | 123,472 | 123,472 | 0 | 117,252 | 28,739 | 0 | 0 → **38.5 %** |
| V22 bwl 24 L 28 (R39 undirected) | 12,002 | 1,306 | 1,306 | 1,306 | 0 | 1,305 | 1 | 0 | 2.3 % → **10.9 %** |
| E562 bwl 32 L 32 (R39 undirected) | 103,131 | 70,042 | 66,438 | 66,438 | 0 | 66,381 | 3,661 | 0 | 0 → **67.9 %** |
| V20b bwl 27 L 27 (this round, incomplete run; random sample of 30,000 lines) | 1,574,991 (sample 30,000) | 16,023 | 15,923 | 15,923 | 0 | 14,564 | 1,459 | 0 | sample: 53.4 % of the lines P3, all exact |

The 293 budget-full F₃ lines are C′(1/6) components where the closure's own BFS stopped at 20,000 words (Round 39); the certificate
shows that the full cap-26 ball is the exact partner set, as Round 38's scan did. Time: F₃ 40 s (balls) + 82 s (certificates); V20b bwl 25
158 s + 222 s — instead of hours of balls of 10⁵–10⁶ words.

### 1.5 The excess: why it is usually 0, and that it is not always 0

**Proposition E0 (proved).** If W is P3 (not a proper power) and DR(s) = {u}, then every partner t of s lies in B_{max(\|s\|, \|t\|)}(s).
More generally, if all Dehn-reduced partners are pairwise joined inside cap K, every partner t lies in B_{max(K, \|s\|, \|t\|)}(s), so the
cap-L family of s is exact for every L ≥ K. *Proof.* Dehn descent joins s to some v ∈ DR(s) inside cap \|s\| and t to some v′ ∈ DR(s)
inside cap \|t\|; v = v′ = u, resp. v and v′ are joined inside cap K. ∎ (Lean: `excess_zero_of_unique`, `exact_of_dr_connected`; the
abstract hypotheses are Dehn descent and the uniqueness resp. connectivity of DR(s).)

So the "observed excess 0" of Round 40 (7,585 partner words, 330 test lines) is explained: on those lines DR(s) was a single word.
The full (length-unrestricted) DR sets of the closure pairs (`round41_exact_drfull.py`): F₃ bwl 21: \|DR\| = 1 for 26,197 pairs, 2 for 74;
V20b bwl 25: 1 for 74,319, 2 for 6; E562 bwl 32: 1 for 66,384 of 66,438 (99.9 %), 2 for 45, 3 for 9; no pair has a brick-wall partner. For the 80 pairs with two Dehn-reduced words u₀ (shortest)
and v, `open41 --mincap` computes the least cap c with v ∈ B_c(u₀), and an independent Python search with forward moves only (valid
because c < \|z\| + \|W\| + 2 for every word z of these balls, so no B-move fits) recomputes it: **80/80 agree**.

| observed excess c − max(\|u₀\|, \|v\|) | 0 | 1 | 2 | 3 | 5 | 6 | largest least cap c |
|---|---|---|---|---|---|---|---|
| F₃ bwl 21 (74 pairs) | 59 | 9 | 0 | 6 | 0 | 0 | 21 |
| V20b bwl 25 (6 pairs) | 5 | 1 | 0 | 0 | 0 | 0 | 21 |
| E562 bwl 32 (63 pairs, 54 classes) | 29 | 12 | 6 | 12 | 2 | 2 | 29 |

(E562: 63/63 least caps also agree with the independent Python search.)

**Counterexample to "excess 0" (computed).** W = xxyxyXyXYxYYXYXyxYXXY (\|W\| = 21, m = 4, P₂ = 7, P₃ = 10, P₄ = 12, E\* = 11), a class
of F₃ bwl 21. u = XYxYXyXYxYxyXy (14 letters) is Dehn-reduced; its undirected balls of caps 14–18 are {u}; the ball of cap 19 is
{u, v, w} with v = XXYxYXyxYXXYxyxY (16 letters, a Dehn-reduced partner through a two-column ladder) and w of length 19 (the ladder's
intermediate word). So v needs cap max(\|u\|, \|v\|) + 3. Five more F₃ classes behave the same way (excess 3; \|u\| = 14 or 15, \|v\| = 16 or 17). On
synthetic P3 ladders (`mc_val`) the observed excess reaches 9 (W = xxxxyXYYxyXXyxYXXyxyy, m = 5, u = XXYxyXXYxy, v = XXYYXYXXYYXY,
least cap 21); among all 393 tested pairs (closures and synthetic) the observed excess never exceeds 2m − 1 (the closest: 9 at m = 5,
synthetic; 5 at m = 5 in E562; 3 at m = 3 in F₃) and every positive excess comes from a ladder (the ladder stages of Theorem 3 have
excess ≤ 2m, so this is the expected size). A geodesic-type statement (excess 0) is therefore false;
what is true and sufficient for exactness is Proposition E0, and the per-line threshold K. Whether E\* = 2m holds for brick walls stays
open (no brick-wall pair occurs in the closures).

**Consequence (proved + computed).** For every certified pair with \|DR\| ≥ 2 the threshold K (the largest least cap from a shortest
Dehn-reduced word to the others) is ≤ 21 (F₃ bwl 21, V20b bwl 25) resp. ≤ 29 (E562 bwl 32). So the families of all P3 lines of these
closures are exact for *every* L ≥ 26 (E562: L ≥ 29), and an enlarged closure (larger L, same classes) needs no new exactness check on
these classes: their caps are L-independent.

### 1.6 Lean

`lean/ACResearch/Round41/ExactDR.lean` (check: `lake env lean ACResearch/Round41/ExactDR.lean`; no `sorry`, no `native_decide`):
- `ACResearch.Round41.ExactDR.exact_iff_dr` — Theorem DR (a) for any graph with a length function and a descent hypothesis
  (`#print axioms`: no axioms);
- `excess_zero_of_unique` — Proposition E0, unique Dehn-reduced partner (axioms: propext);
- `exact_of_dr_connected` — Proposition E0, connected Dehn-reduced partners within cap K (axioms: propext).
The diagram part (Theorem DR (b)) is on paper only.

## 2. Question 2: caps beyond P3 (open)

No theorem. What the DR method needs for a C(7) class is (i) a structure theorem for the annular diagrams between "reduced" words and
(ii) a descent to such words that does not raise the length. Lemma G (Round 39) and Steps 2–4 hold verbatim for C(7) with "Dehn-reduced"
replaced by "3-reduced" (no cyclic subword that is the complement, in an element of R, of a product of ≤ 3 pieces): a region with one
boundary arc and ≤ 3 interior edges would have a 3-reducible arc. So (i) holds and the 3-reduced partners of a C(7) class are again
enumerable by ladders, beads and brick walls. But (ii) fails: a Dehn-reduced word can be 3-reducible only by a step that lengthens it
by up to 2P₃ − \|W\| (Round 40 §4); the class of Round 40 with observed excess 3 (W = x⁴yx⁻¹y⁻²xy²x⁴y², s = (x³y)⁴xy) is of this kind.
A bound on the number of lengthening 3-reductions (or a C(7) analogue of Proposition E0 with the 3-reduced partners) would extend
Theorem DR to the 37–38 % of the lines that are C(7) but not P3.

## 3. Question 3: V20b at bwl 27 (computed, partial: not a closure)

Run (step `b27`): `WD=. TO=5400 bash experiments/round39_undirected_run.sh ./open40 v20b_b27_L27_u v20b 27 27 --symbfs --symconnect --descend`,
i.e. Round 40's `round40_exact_open.cpp` unchanged, with the settings of `round39_undirected_run.sh` for V20b and bwl = L = 27 (seeds
v20b_f0_c28 + v20b_f1_c28: 7,154 seeds, seed reflections outside D: 0; 1,681 start nodes), under `ulimit -v 3000000`, 90-minute timeout.

What happened: the BFS expanded all 2,366,492 nodes in about 87 minutes (`--maxnodes 3000000` not reached; no component stopped by the
20,000-word budget) and wrote the signature (521 MB, md5 d84f9bb771bb5921625499e8e897f36b; it ends with a complete E line, in the
same C / N / E layout as the Round 39 signatures) and the class dump. In the following phase (family test `--famtest 31 100000`, INFSTAB)
the process exceeded the 3 GB address-space limit (`std::bad_alloc`, exit 134). Its summary lines (family test, HUBOPEN counts) were
still in the stdout buffer and are lost, and the INFSTAB file was not written. A rerun did not fit in the remaining time (one heavy job
of ≤ 90 minutes). So **this is not a completed closure**, and no FAMOPEN / INFSTAB certificate was produced this round.

What the signature shows (`experiments/round41_exact_sigcheck.py`, a streaming Python check independent of the C++ program; step
`b27check`):
- 1,574,991 component lines (1,327,794 classes with a component) and 2,366,492 nodes; all 269,358 classes of the bwl 26 L 26 run are
  present;
- 1,318,360 end states: T(2,5) 1,301,902 and T(2,11) 16,458; reflections (1,3,0,−1) × 1,301,873, (1,0,−1,−1) × 16,458,
  (2,3,−1,−2) × 29, all in D = ⟨REF, −I⟩ (\|D\| = 12 checked): **0 reflections outside D**;
- DR certificates (step `b27sample`) for a random sample of 30,000 component lines (`shuf` seed 27): 16,023 are P3 (53.4 %, against
  38.5 % at bwl 26), 15,923 distinct pairs, **all EXACT**; the component equals the certified ball on 14,564 lines and the ball plus the
  start word on 1,459.

So nothing outside D appeared among the end states the bwl 27 run recorded, but its family and hub questions are unanswered. The BFS
itself fits (about 2.25 GB resident near its end); the phase after it (family test at cap 31, INFSTAB) is what exceeded 3 GB.

## 4. Files and reproduction

Written this round (track exact only; nothing else was edited):
- `research/round-41-exact.md` (this report);
- `experiments/round41_exact_open.cpp`: copy of `round40_exact_open.cpp` plus `--ballwords FILE` (words of length ≤ LMAX of a packed
  undirected ball) and `--mincap FILE` (least cap joining two words); without these options it behaves as Round 40's program. Build:
  `g++ -O2 -march=native -std=c++17 -o open41 experiments/round41_exact_open.cpp`;
- `experiments/round41_exact_dr.py`: the DR enumeration (Dehn descent, ladder / bead / brick-wall label search) with modes `lines`,
  `validate`, `certify`, `mincheck` (independent Python least-cap check), `info`;
- `experiments/round41_exact_gentest.py`, `round41_exact_genbrick.py` (synthetic validation lines), `round41_exact_drfull.py` (full DR sets,
  `--mincap` input), `round41_exact_sizecmp.py` (closure component sizes against certified balls);
- `experiments/round41_exact_sigcheck.py` (streaming check of a closure signature: end-state reflections in D, classes of an older
  signature contained), `experiments/round41_exact_collect.sh` (assembles the three results files);
- `experiments/round41_exact_process.sh` (FAMOPEN / INFSTAB / HUBOPEN pipeline of Round 40 with certificates named round41_exact_*;
  not run this round, see §3), `experiments/round41_exact_runs.sh` (every step: `build validate certify drfull b27 b27check b27sample
  b27sep b27cert lean collect`; `b27sep` and `b27cert` were not run in Round 41);
- `lean/ACResearch/Round41/ExactDR.lean` (§1.6);
- `results/round41_exact_runs.txt` (run summaries, validation and certificate summaries, least caps, md5 sums),
  `results/round41_exact_cert.txt.gz` (one CERT line per certified pair of every closure: W, s, L, cap, ball size, u, number of
  Dehn-reduced partners, EXACT), `results/round41_exact_mincap.txt` (all `--mincap` and `mincheck` lines);
- no certificate file: the bwl 27 run did not complete (§3). Its signature (521 MB) and class dump (45 MB) are too large for the
  repository and stay in the scratch directory; their md5 sums are in `results/round41_exact_runs.txt` (Part 5).

Second checks: the Theorem 3 balls (C++, Round 40's validated `ball_packed`) against the Python enumeration (§1.3, 698 lines, both
inclusions); the least caps by C++ balls and by an independent Python search (80/80); closure component sizes against the certified balls
(every line); md5 sums of the Round 39 input signatures against `results/round39_undirected_runs.txt` (all five match); the bwl 27
signature by `round41_exact_sigcheck.py` (Python) against the C++ program that wrote it.

## 5. Leads for Round 42

1. **Finish V20b bwl 27 in two phases.** The BFS fits (87 min, about 2.25 GB); move the family test and INFSTAB into a separate pass
   that reads the class dump (or frees each family after testing it), then run `b27sep` (FAMOPEN / HUBOPEN certificate, checked with
   `round24_coordinator_acverify.py` / `round24_coordinator_chirality_replay.py`) and `b27cert` (about 840,000 P3 lines, 53.4 % of the sample; the
   bwl 26 rate gives about 40 minutes). Building the DR certificate into the closure program would certify P3 lines on the fly and, by
   Proposition E0, with L-independent caps.
2. **Theorem DR beyond P3 (C(7)).** The annular classification holds for 3-reduced words (§2); what is missing is control of the
   lengthening 3-reductions. Test first: compare the enumerated 3-reduced partners with large balls on random C(7)∖P3 closure lines
   (the §1.3 protocol); a C(7) Proposition E0 would extend exactness to the lines that are C(7) but not P3 (37–38 % of the
   F₃ / V20b lines, §2).
3. **Excess for ladders ≤ 2m − 1, and brick walls.** The observed excess never exceeds 2m − 1 and reaches it (synthetic, m = 5);
   \|DR(s)\| ≥ 2 occurs for 0.01–0.3 % of the pairs and no brick-wall partner occurs in any closure. A proof of the bound for
   ladders (and a size bound that excludes brick walls for these \|W\|) would make every P3 line exact for all L with an explicit cap,
   i.e. a statement about infinitely many lengths, and would leave the non-C(7) lines as the only place where a component could still
   be incomplete.
