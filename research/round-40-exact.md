# Round 40 — track `exact`: a sharper exact partner cap under P3 (Theorem 3), a packed ball enumerator, undirected reruns with every FAMOPEN case separated, E562 without the spawn cap

**No disproof is claimed.** Nothing here is a counterexample to Andrews–Curtis; every closure below ends with all end states in the
local group D (|D| = 12) and no reflection outside D. Finite searches are never a disproof.

Labels: **proved** (proof written here), **computed** (reproduction command in §5 plus an independent second check), **Lean**
(theorem name), **external**, **open**.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Theorem 3.** Let W be cyclically reduced, not a proper power, with P3. If s, s′ are cyclically reduced, s ≠ 1 in G_W and s′ ~ s^{±1}, then s′ lies in the undirected ball of s of cap max(\|s\|, \|s′\|) + E\*(W), E\* = max(2m, 2P₄ + 2m − \|W\|), where P_k is the longest product of k pieces inside an element of R. Always E\* ≤ E(W) (Theorem 2) and, for \|W\| ≥ 3 (then m ≥ 1), **E\* ≤ 4m − 1**, so Round 38's cap +4m−1 holds for every P3 class, not only C′(1/6). The 7-term form of E\* (§1.2) is what the peeling count gives for any ladder or brick wall; P3 is used only in Steps 1–4. | proved (§1.2); arithmetic part Lean (§1.6) |
| 2 | **Caps drop sharply.** F₃ bwl 21 (81,020 component lines): the 18,307 P3-not-C′(1/6) lines had caps 38–>60 (1,309 above 60); with E\* all are 32–49. V20b bwl 25 (212,740 lines): the 58,057 P3-not-C′(1/6) lines had caps 40–>60 (7,127 above 60); now 34–57. C′(1/6) lines also drop (F₃ 30–37 → 30–37 with most lines lower; V20b 32–41 → 32–41, 23,208 lines at 41 → 965). Every P3 line now has a proved cap ≤ 60: 26,416 lines of F₃ (32.6 %), 82,669 of V20b (38.9 %). The C++ and an independent Python implementation of (m, P₂, P₃, P₄, E, E\*) agree on all 77,727 + 174,745 classes. | computed |
| 3 | **Packed ball enumerator** `ball_packed` (128-bit keys, open addressing, no per-word allocation, windowed forward moves): same word set as Round 38's `frozen_family_sym` on 170 test balls (139,830 words, caps 11–39, 0 mismatches), about 3 times faster on balls of 10⁴–10⁵ words. | computed |
| 4 | **Exact inside the closure (Q1)** (Theorem 3 + `--p3scan`: the cap-26 component equals the partner set found at the Theorem 3 cap). F₃ bwl 21: 18,147 of the 18,227 P3-not-C′(1/6) pairs scanned (all caps 32–44, part of 45), **all SAME**, 0 DIFFERENT, 0 budget → 18,227 more exact component lines; exact share **10.0 % → 32.5 %**. V20b bwl 25: 37,573 of 74,325 P3 pairs (C′(1/6) included; caps 32–38, part of 39), **all SAME** → 41,175 exact lines, **0 → 19.4 %**. A falsification test of Theorem 3 (7,585 partner words, 330 test lines) finds 0 violations and observed excess 0 throughout. | proved (Thm 3) + computed |
| 5 | **Undirected reruns (Q2)** of V20a (bwl 22, L 32), V20c (bwl 22, L 28 and L 30), U₁₈ᵃ (bwl 22, L 28 and bwl 20, L 30) with `--symbfs --symconnect --descend`: classes, states and end states identical to the directed Round 36 runs (new-not-old 0, old-not-new 0 in all five); all end states T(2,·) with reflection in D; 0 outside D; INFSTAB 0; HUBOPEN 0. | computed |
| 6 | **Every FAMOPEN case separated**: 12 + 53 + 53 + 128 + 53 cases; certificates `certificates/round40_exact_*_sep.txt`, `round36_coord_sepcheck.py` **ALL OK** on all five. The two U₁₈ᵃ cases open since Round 35 (no SL(2,p)/PSL/GL(2,p) separation with p ≤ 43 and no permutation separation of degree ≤ 8) now have line-checkable PERM certificates of degrees 40 and 10, obtained from Round 36's abelian-cover invariant (§2.3); the image groups are C₅ ≀ S₈ (order 15,750,000,000) and a group of order 320, (C₂)⁴ ⋊ (C₅ ⋊ C₄). | computed (sepcheck + GAP) |
| 7 | **E562 without the 120-letter spawn cap (Q3)**: at bwl 30 (L 32) and bwl 32 (L 32) the signatures are byte-identical to the capped Round 39 runs; the 17 resp. 134 states that the cap used to skip all fall into already-known exact torus families (spawns into a known family 17,153 → 17,170 and 89,179 → 89,313). So the cap lost nothing. bwl 34 at L 32 is byte-identical to bwl 32 (bwl > L does not bind). bwl 34 at L 34: partial run (node cap 350,000, not a closure): 165,545 end states, all in D; FAMOPEN 0, HUBOPEN 0. | computed |
| 8 | **All 133 Round 36 'cover' separations** converted into PERM lines (`certificates/round40_exact_coverperm_r36.txt`, sepcheck ALL OK, GAP check 133/133): every separation line of the Round 36 F₃ certificates now has a form that sepcheck checks (the cover lines were the only exception). | computed |
| 9 | Q4: census only — of the lines without P3, C(7) holds for 30,178 (F₃, 37 %) and 81,843 (V20b, 38 %); no theorem. V20b bwl 27: not attempted (time). | open |

## 1. Question 1: P3 caps usable at scale

### 1.1 Notation

W cyclically reduced, not a proper power; R = all rotations of W and W⁻¹; a *piece* is a common prefix of two distinct elements of R;
pieces are closed under subwords (a subword q of a piece xqy is a common prefix of the two rotations by \|x\|). m = longest piece,
P_k = longest subword of an element of R that is a product of k pieces (P₁ = m). By closure under subwords the greedy choice (longest
piece at each step) is optimal: if e(p) is the end of the longest piece starting at position p, then p ≤ p′ implies e(p) ≤ e(p′)
(if e(p) > p′, then [p′, e(p)) is a subword of a piece), so any decomposition into k pieces ends no later than the greedy one.
P_k ≤ P_{k−1} + m. **P3**: 2P₃ < \|W\|. C′(1/6) ⇒ P3 ⇒ C(7) (Round 39).

### 1.2 Theorem 3 (proved)

**Theorem 3.** Let W be cyclically reduced and not a proper power. Put

E\*(W) = max(2m, P₂, 2P₄ − \|W\|, 2P₄ + 2P₃ − 2\|W\|, 2P₄ + 2m − \|W\|, 2P₄ + 2P₃ + 2m − 2\|W\|, 2P₄ + 2P₂ + 2m − 2\|W\|).

If W satisfies P3, s, s′ are cyclically reduced, s ≠ 1 in G_W = ⟨x, y | W⟩ and s′ ~ s^{±1} in G_W, then s′ lies in the undirected
ball of s of cap max(\|s\|, \|s′\|) + E\*(W). Under P3, E\*(W) = max(2m, 2P₄ + 2m − \|W\|) ≤ E(W), and E\*(W) ≤ 4m − 1 if \|W\| ≥ 3, where
E(W) = max(2m, 10m − \|W\|, 16m − 2\|W\|) is the excess of Theorems 1′/2.

*Proof.* Theorem 2 (Round 39, round-39-undirected.md §4.2) shows that Steps 1–4 of the proof of Theorem 1 (Round 38,
round-38-coverage.md §2) hold under P3, and that Step 5 (peeling) uses no hypothesis on W beyond "interior edges are pieces". So the
annular diagram between the Dehn-reduced words u (reached from s) and v (reached from s′) is either a ladder (nonsingular, or a cyclic
chain of beads, each a ladder) or a pure brick wall, and it remains to recount Step 5. Removing a region whose intersection with the
current boundary is one arc is a forward move, and Round 38 checked that every intermediate boundary word is cyclically reduced; we keep
the peeling orders of Round 38 and only bound the lengths more carefully.

*Ladder.* After j steps the boundary is c₁⋯c_j f_j a_{j+1}⋯a_n f₀ (singular case: the f's at corners absent), of length
\|u\| + Σ_{i≤j}(\|c_i\| − \|a_i\|) + \|f_j\| + \|f₀\|. With the cycle lemma (below) the partial sums are ≤ max(0, \|v\| − \|u\|), so the
excess is ≤ 2m.

*Brick wall, notation.* Outer bricks O₁, …, O_n (arcs a_k on u), inner bricks I₁, …, I_n (arcs c_k on v), indices mod n. Interior
edges: s_k = O_k ∩ O_{k+1}, t_k = I_k ∩ I_{k+1}, g_k = O_k ∩ I_k, h_k = I_k ∩ O_{k+1}. Then, as cyclic sequences of edges,
∂O_k = a_k s_k g_k h_{k−1} s_{k−1} and ∂I_k = c_k t_k h_k g_k t_{k−1}; the four interior edges of each brick are consecutive on its
boundary, so any j consecutive ones have total length ≤ P_j, and \|a_k\|, \|c_k\| ≥ \|W\| − P₄. Also \|u\| = Σ\|a_k\|, \|v\| = Σ\|c_k\|.

*Peeling order and stages* (Round 38): O₁, O₂, I₁, O₃, I₂, …, O_n, I_{n−1}, I_n. For n ≥ 3 the boundary words are
- S1 (after O₁): s_n h_n g₁ s₁ a₂⋯a_n, length \|u\| + \|W\| − 2\|a₁\|;
- S2 (after O₂): s_n h_n g₁ · h₁ g₂ s₂ · a₃⋯a_n, length \|u\| − \|a₁\| − \|a₂\| + \|s_n h_n g₁\| + \|h₁ g₂ s₂\| (two triples of consecutive edges of O₁ resp. O₂);
- S3_j (after O₁..O_{j+1}, I₁..I_j; 1 ≤ j ≤ n − 2): [s_n h_n t_n] c₁⋯c_j [t_j g_{j+1} s_{j+1}] a_{j+2}⋯a_n;
- S4_j (after also O_{j+2}; 1 ≤ j ≤ n − 3): [s_n h_n t_n] c₁⋯c_j [t_j g_{j+1} h_{j+1} g_{j+2} s_{j+2}] a_{j+3}⋯a_n;
- S5 (after O_n): c₁⋯c_{n−2} t_{n−2} g_{n−1} h_{n−1} g_n h_n t_n;
- S6 (after I_{n−1}): c₁⋯c_{n−1} t_{n−1} g_n h_n t_n, length \|v\| + \|W\| − 2\|c_n\|; then I_n gives v.

*The weighted cycle lemma.* Put φ(k) = \|t_{k−1}\| + \|g_k\| + \|s_k\| and x_i = \|c_i\| − \|a_{i+1}\| + φ(i+1) − φ(i) (i mod n). The x_i
sum to \|v\| − \|u\| (φ telescopes). By the cycle lemma we may relabel the bricks cyclically so that every partial sum
D′_j = Σ_{i≤j} x_i (1 ≤ j ≤ n) is ≤ max(0, \|v\| − \|u\|) (start right after a maximal prefix sum; Lean `cycle_lemma`, §1.6). The
relabelling changes nothing else in the argument. Now, using \|s₁\| + \|g₁\| + \|h_n\| + \|s_n\| = \|W\| − \|a₁\|:
- S3_j = \|u\| − \|a₁\| + D′_j + φ(1) + \|s_n\| + \|h_n\| + \|t_n\| = \|u\| + D′_j + \|W\| − 2\|a₁\| + 2\|t_n\|
  ≤ max(\|u\|, \|v\|) + 2P₄ + 2m − \|W\|;
- S4_j = S3_j − \|a_{j+2}\| − \|s_{j+1}\| + \|h_{j+1}\| + \|g_{j+2}\| + \|s_{j+2}\| = S3_j − \|W\| + 2\|s_{j+2} g_{j+2} h_{j+1}\|
  ≤ max(\|u\|, \|v\|) + 2P₄ + 2m + 2P₃ − 2\|W\| (three consecutive edges of O_{j+2});
- S5 = \|u\| − 2\|a₁\| + D′_{n−2} + 2(\|g_n\| + \|h_{n−1}\| + \|t_n\|) ≤ max(\|u\|, \|v\|) + 2P₄ + 2P₂ + 2m − 2\|W\|
  (g_n h_{n−1} are consecutive on ∂O_n);
- S1 ≤ \|u\| + 2P₄ − \|W\|, S2 ≤ \|u\| + 2P₄ + 2P₃ − 2\|W\|, S6 ≤ \|v\| + 2P₄ − \|W\| (I_n's four interior edges).

(Each identity is a direct substitution of the stage length in the definitions of D′_j and φ; e.g. for S3_j,
Σ_{i≤j}\|c_i\| − Σ_{i=2}^{j+1}\|a_i\| = D′_j − φ(j+1) + φ(1) and \|t_j g_{j+1} s_{j+1}\| = φ(j+1).)

*Small n.* n = 1: u → (the middle loop g₁h₁, two consecutive edges of O₁, length ≤ P₂) → v (Round 38: two forward moves, the second of
type (D′)). n = 2: order O₁, O₂, I₁, I₂; the stages are S1, then the zigzag h₂g₁h₁g₂ of length ≤ 2P₂ ≤ \|u\| + 2P₄ + 2P₂ − 2\|W\|
(as \|u\| = \|a₁\| + \|a₂\| ≥ 2\|W\| − 2P₄), then c₁t₁g₂h₂t₂ of length \|v\| + \|W\| − 2\|c₂\| ≤ \|v\| + 2P₄ − \|W\|.

So every intermediate word has length ≤ max(\|u\|, \|v\|) + E\*(W) ≤ max(\|s\|, \|s′\|) + E\*(W) (Step 1: u, v are reached from s, s′
through words no longer than s, s′). Under P3, 2P₃ − \|W\| < 0, P₂ ≤ P₃ and P₂ ≤ 2m, so the maximum reduces to
max(2m, 2P₄ + 2m − \|W\|). Since P₄ ≤ 4m, E\* ≤ max(2m, 10m − \|W\|) ≤ E(W). Since P₄ ≤ P₃ + m and 2P₃ ≤ \|W\| − 1,
2P₄ + 2m − \|W\| ≤ 4m − 1; and 2m ≤ 4m − 1 as m ≥ 1 when \|W\| ≥ 3 (W ≠ 1 is not conjugate to W⁻¹ in the free group, so R has
2\|W\| ≥ 6 elements and two of them begin with the same letter). ∎

*Sanity check of the algebra (computed, not part of the proof).* `experiments/round40_exact_stagecheck.py` builds 20,000 random brick
walls (n = 3–9, piece lengths 1–m, arcs = \|W\| − the four interior edges), takes P_j as the largest sum of j consecutive interior edges
of one brick, relabels by the weighted cycle lemma and evaluates every stage word S1–S6 of the list above: 219,760 stage lengths,
0 above max(\|u\|, \|v\|) + E\*.

*Remarks.* (1) Compared with Round 38's count, the gain comes from not bounding the six edges of S3_j separately: φ moves the three
edges of the moving bracket into the cycle-lemma sequence, and the three fixed edges s_n, h_n (with s₁, g₁) recombine with a₁ into
\|W\| − \|a₁\|. (2) For C′(1/6) classes E\* can be smaller than Theorem 1′'s E (e.g. F₃, m = 3, \|W\| = 19: E = 11, E\* ∈ {6, 7, 9, 11}).
(3) Whether 2m suffices for brick walls is still open. (4) As before, nothing uses that s is a state of an AC class.

**Corollary (proved).** For every P3 class (not a proper power) the undirected ball of cap max(L, \|s\|) + E\*(W), in particular of cap
max(L, \|s\|) + 4m − 1, contains every partner of s of length ≤ L. If that ball and the cap-L ball have the same words of length ≤ L,
the closure's cap-L component of s is the exact set of partners of length ≤ L.

### 1.3 Implementation and validation (computed)

`experiments/round40_exact_open.cpp` (copy of `round39_undirected_open.cpp`; header lists the changes):
- `piece_info(W)`: m, P₂, P₃, P₄ (sorted R, longest common prefixes with neighbours, greedy), flags, E, E\*. `--pieceinfo FILE`.
  Independent check: `experiments/round40_exact_p3caps.py` (string prefix counting, a different algorithm), mode `check`:
  **0 mismatches** on the 77,727 F₃ bwl 21 classes and the 174,745 V20b bwl 25 classes. The Python census also asserts on every P3
  class E\* ≤ E, E\* = max(2m, 2P₄ + 2m − \|W\|) and E\* ≤ 4m − 1 (all hold).
- `ball_packed(W, s, cap, budget)`: the undirected ball (forward moves, B-moves, (D′) moves). Words ≤ 60 letters are 128-bit keys
  (2 bits per letter, length in the top byte); open-addressing set; the BFS queue stores keys; canonical form = least rotation of the
  word and of its inverse on doubled arrays. *Windowed forward moves*: z → cyc(rot_i(z) · rot_j(W^e)) has length
  \|z\| + \|W\| − 2k where k is the cancellation, so length ≤ cap needs a common segment of length ≥ need = ⌈(\|z\| + \|W\| − cap)/2⌉
  between z and (W^e)⁻¹; only alignments with such a segment are examined (an index of the need-length segments of (W^e)⁻¹; full
  loop if need ≤ 0 or need ≥ 32). B-moves (q Z q⁻¹ v) by an explicit DFS over q.
- Validation `--ballcheck`: 158 balls (caps 11–30, short relators with many B-moves and F₃ classes; 30,699 words) and 12 F₃ balls at
  caps 35–39 (109,131 words): ball_packed and frozen_family_sym give identical word sets, **0 mismatches**. Speed: 1.24 s against
  3.91 s on the second set; windowing cut the examined (word, alignment) pairs on a cap-41 test from 174.1 M to 2.3 M.

### 1.4 Census (computed, `round40_exact_p3caps.py census`)

Component lines (C lines of the closure signature), cap = max(L₀, \|s\|) + excess, L₀ = 26:

| | F₃ bwl 21 (Round 39 `f3x.sig`) | V20b bwl 25 (Round 39 undirected) |
|---|---|---|
| lines / classes | 81,020 / 77,727 | 212,740 / 174,745 |
| C′(1/6) lines | 8,109 | 24,612 |
| P3, not C′(1/6), lines | 18,307 | 58,057 |
| no proved cap | 54,604 | 130,071 |
| P3 lines, caps with E (Thm 2) | 38:229, 40:319, 42:22, 44:8, 48:14,029, 50:1,078, 52:1,273, 54:19, 56:21, >60:1,309 | 40:41, 42:5,157, 44:8,252, 46:744, 48:1,384, 50:43, 52:47, 56:28,039, 58:2,660, 60:4,563, >60:7,127 |
| P3 lines, caps with E\* (Thm 3) | 32:13, 33:38, 34:208, 35:1,062, 36:395, 37:5,833, 38:715, 39:7,738, 40:78, 41:1,835, 42:5, 43:268, 44:1, 45:94, 47:8, 49:16 | 34:642, 35:1,170, 36:2,478, 37:5,782, 38:2,868, 39:12,448, 40:2,128, 41:17,188, 42:783, 43:8,928, 44:176, 45:2,413, 46:57, 47:622, 48:17, 49:260, 50:1, 51:46, 52:1, 53:32, 55:2, 57:15 |
| C′(1/6) lines, caps E → E\* | 30:6, 32:4, 33:2, 35:4,585, 36:1,214, 37:2,298 → 30:6, 32:245, 33:2,059, 34:544, 35:3,810, 36:591, 37:854 | 32:866, 33:427, 34:44, 35:40, 36:8, 37:19, 41:23,208 → 32:895, 33:417, 34:1,836, 35:7,930, 37:8,438, 39:4,131, 41:965 |
| lines with a proved cap ≤ 60 | 26,416 (32.6 %; before: 25,107) | 82,669 (38.9 %; before: 75,542) |

### 1.5 Exact inside the closure (proved + computed, `--p3scan`)

For each distinct (W, s) of a component line with P3 and cap ≤ 60, the scan computes the packed balls of caps L₀ = 26 and CAP (Theorem
3) and compares their words of length ≤ 26. SAME (equal, both balls complete) means: by Theorem 3 the closure's component (its words of
length ≤ 26; the closure's family is the undirected cap-26 ball) is the exact partner set. Lines are processed in order of increasing
cap, under a time limit.

**F₃ bwl 21** (P3-not-C′(1/6) pairs only: the C′(1/6) components of `f3x.sig` are exact already, Round 39 §5.2). Input: the 18,227
distinct pairs of the 18,307 P3 lines, sorted by cap. The scan ran in two parts: the first was stopped after about 12 minutes (8,701
pairs, to free the machine for the V20b scan and E562), the second resumed on the remaining 9,526 pairs with a time limit of 2,258 s
(`round40_exact_runs.sh scanf3rest`; the outputs are concatenated in `results/round40_exact_scan_f3.txt.gz`):

| cap | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 | 45 | 47 | 49 | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pairs scanned / in the input | 13/13 | 38/38 | 206/206 | 1,050/1,050 | 394/394 | 5,799/5,799 | 715/715 | 7,712/7,712 | 78/78 | 1,830/1,830 | 5/5 | 268/268 | 1/1 | 38/94 | 0/8 | 0/16 | 18,147/18,227 |

**All 18,147 pairs SAME, 0 DIFFERENT, 0 budget hits** (cap-26 balls 463,396 words in all; cap-CAP balls 460.4 million words; 2,967 s of
ball time). These pairs are 18,227 component lines (all but 80 of the 18,307 P3 lines; that this equals the number of input pairs is a
coincidence); for 18,113 of them the closure's component size equals the cap-26 ball, for 114 it is
the ball plus one word (a partner longer than 26: the node's start word, recorded as an extra state; see the V20b paragraph), and
none hit the closure's budget. So the closure's components on these lines are the exact partner sets (Theorem 3 + scan).

| F₃ bwl 21 component lines | lines | share | status |
|---|---|---|---|
| C′(1/6) | 8,109 | 10.0 % | exact (Round 39: Theorem 1′ cap in the closure, or Round 38's scan) |
| P3-not-C′(1/6), scanned SAME | **18,227** | **22.5 %** | exact (Theorem 3 + scan) |
| P3-not-C′(1/6), not scanned (time) | 80 | 0.1 % | proved cap 45–49; scan not run |
| neither | 54,604 | 67.4 % | no proved cap |

So the exact share of F₃ bwl 21 rises from 10.0 % (Round 39) to **32.5 %**, and the 80 remaining P3 lines have proved caps 45–49
(Round 39: 14,029 P3 lines at cap 48, 1,309 above 60).

**Falsification test of Theorem 3 (computed, `--thm3check`).** For a P3 class and a start word s, the ball B of cap
\|s\| + E\* + EXTRA is computed; every t ∈ B is a partner of s, so Theorem 3 predicts t ∈ ball(s, max(\|s\|, \|t\|) + E\*); this is
checked for every t ∈ B with max(\|s\|, \|t\|) + E\* below B's cap (balls of every intermediate cap). 300 random classes (150 F₃, 150
V20b, EXTRA 12): 574 words tested; 30 F₃ classes with the largest partner sets (caps 15–34, e.g. m = 3, \|W\| = 16, E\* = 8 where
Theorem 2 has E = 16): 7,011 words tested. **0 violations**, 0 budget hits. The test also records the *observed* excess
c_min(t) − max(\|s\|, \|t\|), c_min(t) = least cap whose ball contains t: it is **0 for every tested word** (all 330 test lines; 2m = 6–14,
E\* = 6–20, caps 13–46). So on these classes every partner t is reached through words no longer than max(\|s\|, \|t\|); the excess E\* is
needed by the proof, not by the data (consistent with the scans: no partner of length ≤ 26 appears only at a larger cap).

**V20b bwl 25** (all P3 pairs, C′(1/6) included; Round 39 did not use exact caps on V20b). Input: 74,325 distinct pairs (22,999
C′(1/6), 51,326 P3-not-C′(1/6)), sorted by cap; time limit 600 s:

| cap | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40–57 | total |
|---|---|---|---|---|---|---|---|---|---|---|
| pairs scanned / in the input | 832/832 | 345/345 | 2,341/2,341 | 8,327/8,327 | 2,322/2,322 | 12,494/12,494 | 2,714/2,714 | 8,198/14,582 | 0/30,368 | 37,573/74,325 |

**All 37,573 pairs SAME, 0 DIFFERENT, 0 budget hits** (53.0 million ball words, 586 s). They are 41,175 component lines (22,443
C′(1/6), 18,732 P3-not-C′(1/6)); for 35,328 the closure's component equals the cap-26 ball, for 5,847 it is the ball plus one word, and
none hit the closure's budget. (The extra word is a partner longer than 26 — the node's start word: a partner of length ≤ 26 outside
the cap-26 ball would lie in the cap-CAP ball by Theorem 3 and make the line DIFFERENT.) So **19.4 % of the V20b bwl 25 component lines
are now exact** (Round 39: none were certified exact); 41,494 further P3 lines have a proved cap ≤ 57 but were not scanned.

### 1.6 Lean (§1.2 arithmetic)

`lean/ACResearch/Round40/ExactCaps.lean` (check: `lake env lean ACResearch/Round40/ExactCaps.lean`; no `sorry`, no `native_decide`;
`#print axioms`: propext, Classical.choice, Quot.sound):
- `ACResearch.Round40.ExactCaps.cycle_lemma` — an n-periodic integer sequence has a start k < n whose partial sums of length ≤ n are all
  ≤ max(0, total);
- `estar_collapse` — under 2P₃ < n (with P₂ ≤ P₃, P₂ ≤ 2m, m ≥ 0) the seven-term E\* equals max(2m, 2P₄ + 2m − n);
- `estar_le_four_m` — with m ≥ 1, P₄ ≤ P₃ + m and 2P₃ < n: max(2m, 2P₄ + 2m − n) ≤ 4m − 1;
- `estar_le_eold` — with P₄ ≤ 4m: max(2m, 2P₄ + 2m − n) ≤ max(2m, 10m − n, 16m − 2n).
The diagram part of Theorem 3 (Steps 1–5) is not formalised.

## 2. Question 2: undirected reruns at the Round 36–37 bounds

### 2.1 Runs (computed)

`WD=. TO=2400 experiments/round39_undirected_run.sh ./open39 TAG CLASS BWL L --symbfs --symconnect --descend` (binary built from
`experiments/round39_undirected_open.cpp`; seeds = Round 39's, sha256 checked), then
`experiments/round40_exact_process.sh TAG` (separation pipeline of Round 37/39, reusing earlier certificates) and
`experiments/round38_coverage_sigcompare.py` against the directed Round 36 signatures.

| run | nodes | classes | components (directed) | T(2,·) end states | outside D | FAMOPEN lines / cases | certificate lines | HUBOPEN | INFSTAB | time |
|---|---|---|---|---|---|---|---|---|---|---|
| V20a bwl 22 L 32 | 1,817 | 755 | 768 (768) | 840 | 0 | 12 / 12 | 12 FTHREE | 0 | 0 | 22 s |
| V20c bwl 22 L 28 | 3,919 | 1,670 | 1,722 (1,722) | 1,716 | 0 | 53 / 53 | 3 FTHREE, 45 MAT, 5 PERM | 0 | 0 | 9 s |
| V20c bwl 22 L 30 | 3,968 | 1,685 | 1,733 (1,733) | 1,730 | 0 | 53 / 53 | 3 FTHREE, 45 MAT, 5 PERM | 0 | 0 | 28 s |
| U₁₈ᵃ bwl 22 L 28 | 27,579 | 12,740 | 12,979 (12,989) | 12,716 | 0 | 129 / 128 | 51 FTHREE, 74 MAT, 3 PERM | 0 | 0 | 97 s |
| U₁₈ᵃ bwl 20 L 30 | 4,576 | 2,082 | 2,132 (2,135) | 2,123 | 0 | 53 / 53 | 51 FTHREE, 2 PERM | 0 | 0 | 213 s |

`sigcompare` (directed Round 36 vs undirected Round 40): classes, states and T(2,·) end states new-not-old 0 and old-not-new 0 in all
five runs; 0 end states with reflection outside D. The undirected search only merges components (U₁₈ᵃ: 10 resp. 3 fewer). The
undirected family test (`--symconnect`) connected none of the FAMOPEN pairs (as in Round 39).

**INFSTAB**: 0 classes with Stab(W) infinite/large in all five runs — nothing to decide. **HUBOPEN**: 0 lines in all five — nothing to
classify.

### 2.2 FAMOPEN separation (computed; checker `round36_coord_sepcheck.py`)

Every FAMOPEN case (W, u, v) is a claim "u is conjugate to neither v nor v⁻¹ in G_W", certified by a line that the checker verifies
from scratch: MAT (a, b ∈ SL(2,p)/GL(2,p) with W(a, b) = I or ±I, exact conjugacy test), PERM (a transitive permutation
representation with W trivial and different cycle types, or brute force), or FTHREE (a reference to a verified line of the Round 36 F₃
certificates). Reuse: earlier Round 37–39 certificates; new cases by `round36_coord_sepsearch` (p ≤ 43; V20c: 41 new cases, all
separated). Every FAMOPEN case of every run has a line (checked by key), and **sepcheck prints ALL OK on all five certificates**:
`certificates/round40_exact_{v20a_b22_L32, v20c_b22_L28, v20c_b22_L30, u18a_b22_L28, u18a_b20_L30}_sep.txt`.

### 2.3 The two cases open since Round 35 (computed + proved construction)

1. W = x⁵yx⁻⁴y²x⁻²y⁻³ (xxxxxyXXXXyyXXYYY), u = xxxxYxxxyyxYY, v = xxxxxxxxxxyyyxYY;
2. W = xxxyXXyxxYXXXyxYY, u = xxxyXXyxYxxYXXXY, v = xxxxxxyxyXYxxxyXY.

No SL(2,p)/PSL/GL(2,p) separation with p ≤ 43 (`sepsearch`), and the 21 transitive representations of degree 3–8 (low-index search)
give equal cycle types; brute-force conjugacy in all 21 image groups finds u conjugate to v^{±1} there. Round 36 separated them with
the abelian-cover invariant (`certificates/round36_fthree_r35_famsep.txt`, lines `SEP r35_other_famopen_349 cover 8 5 …` and
`… _393 cover 5 2 …`; checked by `round36_fthree_covercheck.g`), which `sepcheck` cannot read.

`experiments/round40_exact_coverperm.py` converts a cover line into a PERM line. Let ρ be the transitive representation of degree n,
H = Stab(0), M = H^ab ⊗ F_ℓ (Reidemeister–Schreier: edges (c, g) of the coset graph, BFS tree edges set to 0, relators = W read from
every coset). For a linear form φ: M → F_ℓ define on F_ℓ × {0..n−1}: (a, c)·g = (a + φ[e(c, g)], c·g). This is a permutation
representation of G_W (reading W from (a, c) adds φ of the relator row of c, which is 0, and returns to c), transitive when φ ≠ 0.
If w has a cycle of length k through c with class I = [t_c w^k t_c⁻¹] ∈ M, then over that cycle w has ℓ cycles of length k when
φ(I) = 0 and one cycle of length kℓ otherwise (proved: w^k acts on the fibre over c as translation by φ(I)). For both cases a φ with
different cycle types exists:
- case 1: n = 8, ℓ = 5, dim M = 2, φ = (0, 1): degree 40; u has cycle type 15 + 20 + 1⁵, v has 5 + 15 + 20;
- case 2: n = 5, ℓ = 2, dim M = 2, φ = (0, 1): degree 10; u has 2 + 8, v has 4 + 4 + 1².

The PERM lines replace the two `# UNDECIDED` lines in both U₁₈ᵃ certificates; sepcheck verifies them (permutations, W trivial,
transitive, cycle types of u and v differ — v and v⁻¹ have the same cycle type). Second check in GAP (`results/round40_exact_runs.txt`):
W(a, b) = (), transitive, `CycleStructurePerm` of u and v differ. The image groups (GAP `Size`, `StructureDescription`): case 1
C₅ × ((C₅)⁷ ⋊ S₈) ≅ C₅ ≀ S₈, order 5⁸·8! = 15,750,000,000 (the 8-point image is S₈); case 2 (C₂)⁴ ⋊ (C₅ ⋊ C₄), order 320.

**All Round 36 cover separations made line-checkable (computed).** The same conversion applied to every `cover` line of
`certificates/round36_fthree_*_famsep.txt` (133 lines: f3 12, f3b20 13, f3b21 66, f3re 12, r35 30) gives 133 PERM lines (ℓ = 2, 3, 5, 7, dim M = 2–5,
degrees nℓ = 10–49; a separating linear form exists in every case), `certificates/round40_exact_coverperm_r36.txt`: sepcheck **ALL OK**
(133 PERM OK), and GAP confirms W trivial, transitivity and different cycle structures for all 133. So every separation line of the Round 36
F₃ certificates now has a form that `round36_coord_sepcheck.py` checks (the cover lines were the only exception).

## 3. Question 3: larger bounds

**E562 without the spawn cap (computed).** The Round 40 program in default mode reproduces Round 39's E562 bwl 30 L 32 signature
byte for byte (md5 713b1cb57630f75032641551d4bb12c3; checked with the binary used for the runs and again with a build of the final
source). With `--mcap 100000`:

| run | nodes | classes | components | end states (all T(2,·), in D) | outside D | skipped by the cap | FAMOPEN | HUBOPEN | INFSTAB | time |
|---|---|---|---|---|---|---|---|---|---|---|
| bwl 30 L 32, cap 120 (= Round 39) | 42,663 | 19,124 | 19,557 | 20,095 | 0 | 17 | 0 | 0 | 0 | 75 s |
| bwl 30 L 32, no cap | 42,663 | 19,124 | 19,557 | 20,095 | 0 | 0 | 0 | 0 | 0 | 73 s |
| bwl 32 L 32, no cap | 226,714 | 95,167 | 103,131 | 104,905 | 0 | 0 | 0 | 0 | 0 | 434 s |

Both uncapped signatures are byte-identical to the capped ones (bwl 32: identical to Round 39's `sig_e562_b32_L32_u.txt`); the
formerly skipped states (17 resp. 134) are spawns into already-known exact torus families (counter 17,153 → 17,170 and
89,179 → 89,313). No node has a start word longer than 120 letters; the 2 hub partner tests are separated exactly (torus W).

**E562 bwl 34, L 32 (computed).** Byte-identical to bwl 32, L 32 apart from the header line (226,714 nodes, 95,167 classes, 104,905
end states in D, FAMOPEN 0, HUBOPEN 0, INFSTAB 0; 576 s). Reason (from the code): bwl bounds the minimal length (`wcanon`) of
the partner word s₁ that becomes the frozen relator of a spawned node, and the partner words of a family have length ≤ L (apart from
start words, none of which mattered here); so bwl > L does not bind, and the E562 closure at L = 32 is saturated in bwl. Raising bwl
needs raising L.

**E562 bwl 34, L 34, no spawn cap — partial (computed; NOT a closure).** A run without node cap grew too fast for the time budget
(10,500 nodes processed and 118,000 queued after 67 s: half the node rate and 1.5 times the queue of the L 32 run at the same time;
projected > 1 h), so it
was stopped and rerun with `--maxnodes 350000` (an explicit deviation from the usual 3,000,000, to obtain a complete summary inside the
time budget): 350,000 nodes (by depth 1: 12, 2: 22,320, 3: 162,640, 4: 165,028 — every node of depth ≤ 3 and part of depth 4; BFS order), 162,683 classes, 163,851 components,
1,474,106 states, **165,545 T(2,·) end states, all with reflection in D, 0 outside D**, 0 frame coincidences outside D, FAMOPEN 0,
HUBOPEN 0 (the 2 hub partner tests separated exactly), INFSTAB 0, no start word longer than 120 letters (2 greedy descent steps on
words longer than 60; one start word longer than 60 handled by the directed fallback); 682,056 states not expanded because of the node
cap; 752 s. So the E562 closure at bwl 34, L 34 is **not** complete; its first 350,000 nodes contain nothing outside D.

**V20b bwl 27**: not attempted. Estimate from Round 39 (bwl 25: 565 s, bwl 26: 873 s and 1,424 FAMOPEN, 526 of them new): a run of
20–40 min plus several hundred new FAMOPEN separations, which did not fit next to Q1.

## 4. Question 4 (census only)

No theorem for non-P3 families was attempted. Census (computed, `round40_exact_p3caps.py ccensus`; C(k) means that no element of R
is a product of fewer than k pieces, i.e. P_{k−1} < \|W\|, computed with the same greedy P_k):

| component lines | P3 | not P3, C(7) | C(6) | C(5) | C(4) | C(3) | C(2) |
|---|---|---|---|---|---|---|---|
| F₃ bwl 21 (81,020) | 26,416 | 30,178 | 17,610 | 5,866 | 808 | 137 | 5 |
| V20b bwl 25 (212,740) | 82,669 | 81,843 | 33,949 | 11,342 | 2,795 | 142 | 0 |

The largest non-P3 group is C(7) without P3 (37 % of the F₃ lines, 38 % of the V20b lines). There the curvature count (as in Lemma G) still yields boundary regions with at
most three interior edges, but their outer arc (the complement of ≤ 3 pieces, length ≥ \|W\| − P₃) may be shorter than half the relator, so Dehn
reduction must be replaced by "3-reduction" (replace a complement of ≤ 3 pieces by the ≤ 3 pieces), which can lengthen the word by up
to 2P₃ − \|W\| per step; bounding the number of such steps is the open point (§6, lead 2).

*Heuristic datum (computed, `THM3_ANY=1 open40 --thm3check`, no theorem involved).* For 120 random non-P3 F₃ classes (start word = the
component's least word, balls up to cap 30), the observed excess c_min(t) − max(\|s\|, \|t\|) is 0 for 119 classes (17,951 partner
words); for one class, W = x⁴yx⁻¹y⁻²xy²x⁴y² (\|W\| = 17, m = 8, not P3) and s = (x³y)⁴xy (\|s\| = 18), the undirected ball of cap
26 is {s}, but 11 partners of length ≤ 26 appear at higher caps: 1 of length 24 and 7 of length 26 at cap 27, 3 of length 25 at cap 28
(observed excess up to 3; by length and cap, from `--p3scan` with L₀ = 18..30: the balls of caps 24–30 have 1, 1, 1, 25, 36, 41, 49
words, and `--ballcheck` gives the same word sets with `frozen_family_sym`). So a cap-26 family search from s misses partners of length
≤ 26 (the closure's components of this class have 2–3 states). In contrast with the 330 P3 test lines (§1.5), non-P3 classes do need
detours above max(\|s\|, \|t\|), at least occasionally.

## 5. Files and reproduction

Written this round (track exact only):
- `research/round-40-exact.md` (this report);
- `experiments/round40_exact_open.cpp` (closure program; new: `piece_info`, `ball_packed`, `--pieceinfo`, `--ballcheck`, `--p3scan`,
  `--thm3check`, `--p3exact`, long-word descent counters), `experiments/round40_exact_p3caps.py` (independent piece data, census, scan
  input, check), `experiments/round40_exact_coverperm.py` (cover → PERM certificates), `experiments/round40_exact_stagecheck.py` (stage algebra
  sanity check), `experiments/round40_exact_process.sh`
  (separation/INFSTAB/HUBOPEN pipeline, certificate names round40_exact_*), `experiments/round40_exact_runs.sh` (every step:
  `build q2 q2sep q2cmp hard2 e562 census piececheck ballcheck scanf3 scanf3rest scanv20b thm3check nonp3 coverall ccensus`);
- `certificates/round40_exact_{v20a_b22_L32, v20c_b22_L28, v20c_b22_L30, u18a_b22_L28, u18a_b20_L30}_sep.txt` and
  `certificates/round40_exact_coverperm_r36.txt` (check: `python3 experiments/round36_coord_sepcheck.py FILE` → ALL OK);
- `results/round40_exact_runs.txt` (run summaries, sigcompare, separation logs, sepcheck, GAP checks, E562, census, piece check,
  ballcheck, thm3check, scan summaries), `results/round40_exact_scan_f3.txt.gz`, `results/round40_exact_scan_v20b25.txt.gz`;
- `lean/ACResearch/Round40/ExactCaps.lean` (§1.6).

Second checks: piece data C++ vs Python (0 mismatches); balls packed vs `frozen_family_sym` (0 mismatches); certificates by
`round36_coord_sepcheck.py` (independent of the search programs) and the two new PERM lines also in GAP; sigcompare re-reads both
signatures and re-checks every reflection against D; E562 regression by md5 against Round 39.

## 6. Leads for Round 41

1. **Make every P3 line exact.** The remaining 80 F₃ P3 lines (caps 45–49) and 41,494 V20b P3 lines (caps 39–57) are within reach of
   the packed enumerator (≈ 10⁵ words/s; the scans here did 18,147 + 37,573 pairs in about an hour); or run the closures with
   `--p3exact` (implemented, not yet exercised) so that P3 components are exact by construction. Then extend to E562 and V22.
2. **Non-P3 classes (Q4).** 37 % of the F₃ lines are C(7) without P3. A bounded-annular-diagram theorem there needs a replacement for
   Dehn descent ("3-reduction" can lengthen words by 2P₃ − \|W\| per step); alternatively look for a C(7) class whose partner sets
   genuinely need growing caps (the `--thm3check` machinery measures observed excesses directly).
3. **Is the excess 0 in practice / 2m in theory?** Every tested partner was reached through words no longer than max(\|s\|, \|t\|)
   (observed excess 0 on 7,585 words, 330 test lines). Proving even E\* = 2m for brick walls (a different peeling order) would lower the
   F₃ P3 caps from 32–49 to L + 2m = 32–38 (m = 3–6; mostly 34); the observed-excess data suggest looking for a geodesic-type statement.
4. Larger closures: V20b bwl 27 (not attempted; estimate 20–40 min plus several hundred new FAMOPEN cases) and E562 beyond bwl 34.
5. The cover → PERM conversion makes abelian-cover separations sepcheck-checkable; future pipelines can add the abelian-cover search as a
   standard step after `sepsearch` and the low-index search.
