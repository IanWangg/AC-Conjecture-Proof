# Round 36 — track `torus`: exact torus-family re-entry; U₁₈ᵃ, V20b and F₃ close

2026-12-14. **No disproof is claimed.** No candidate is eliminated. Every closure below is a bounded computation: "closes at
(wl, bwl, L)" means that the open-end closure has no unexplored node and no budget hit inside those bounds. It does not mean that
Ŝ(U) is finite.

Labels: **Lean** (theorem name), **proved**, **computed** (reproduction command + independent second check), **conjectured**,
**heuristic**, **external** (citation), **open**. Notation as in [round-35-closure.md](round-35-closure.md): Ŝ(U), D (order 12),
states (W, s) with frozen W, frames F, Fam(W,[s]) = {(W, s′) : s′ ~ s^{±1} in G_W} (R30 Lemma D), WL = Whitehead-minimal length,
bounds wl / bwl / L as in Round 35 (L = largest partner length inside a frozen family, in the frame where the frozen word is canonical).

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Enumeration lemma (Lemma E, §1).** For a torus state (x^P y^Q, s), the partners s′ ~ s^{±1} in G = ⟨x, y \| x^P y^Q⟩ are exactly the cyclic concatenations of x-blocks and y-blocks with the values of the Ḡ-normal form N(s) and total χ = χ(s). With Lemma N (χ(s) = ±1 forces \|N(s)\| ≥ 2) and the key criterion of Lemma K this gives an exact, complete enumerator of the family slice {s′ : \|s′\| ≤ L}. | proved (E, N); Lean: Lemma K (R30 `isConj_of_isConj_quotient`), core of N and the key step (`ACResearch.Round36.TorusEnum.lemmaN_core`, `min_involution_eq_iff`) |
| 2 | **Validation.** Exact slice = brute force on 4 families (0 missing, 0 extra); independent Python key check: 0 mismatches on 3,862 words; BFS ball ⊆ exact slice in every family; explicit frozen paths for 122/125 sampled slice words outside the ball; and complete word-for-word agreement of the slice with the explicit-path BFS ball below the cap (x⁹y² to length 19, x⁵y² 17, x⁴y³ 18, x⁷y² 16). | computed |
| 3 | **Regression.** Default mode gives the Round 35 output (identical apart from the program name and timings) on 8 runs. Exact mode finds all three positive controls again (E334 escape 1, E334 FAMESC, E977 cap-34: 3 ESCAPE + 2 HUBESC, R = (13,24,−7,−13)); E562 unchanged; V22 strict superset. | computed |
| 4 | **U₁₈ᵃ, V20b and F₃ close** with exact re-entry (no budget hit, no unprocessed node, nothing outside D). Largest closed bounds: U₁₈ᵃ (bwl 20, L 30) and (bwl 22, L 28); V20b (bwl 22, L 28) and (bwl 24, L 26); F₃ (bwl 18, L 28) and (bwl 20, L 26) (the latter's one infinite-stabilizer class, skipped by the program's family test, is decided by hand in §4.2). | computed |
| 5 | **V20c, V22 and V20a close at bounds where Round 35 timed out** (exact mode): V20c (bwl 22, L 28) and (bwl 22, L 30); V22 (bwl 22, L 30) and (bwl 24, L 28); V20a (bwl 22, L 32). Nothing outside D. In every closure each base torus word carries at most two reflection classes, both in D (§3.4). | computed |
| 6 | **Only the two base torus families are ever entered** (every torus state met has one of the two seed keys, frames consistent mod D); a proved lower bound λ for partner lengths explains where the Round 35 budget hits came from and shows that exact re-entry adds no torus partner to E562's closures for L < 40. | computed (keys) / proved (λ bound) |
| 7 | **Growth.** In L the closures grow slowly (classes per step of 2: U₁₈ᵃ +2 %, V20c +1 %, F₃ +5 %, V20b +28 %), in bwl fast (×5–6 per step of 2). | computed |
| 8 | **Cross-family tests.** FAMESC 0 everywhere. FAMOPEN pairs are Round 35 cases (V20a, V22, U₁₈ᵃ at bwl 20: all separated there) or new; of the new cases 145 are separated by explicit finite quotients (GAP, re-checked by permcheck), 23 have no separation in the 21-group list, and 300 (V20b, F₃) were not processed in the time budget; 323 new undecided cases (U₁₈ᵃ 9, V20c 9, V20b 161, F₃ 144) and 63 open Round 35 F₃ cases are listed exactly. F₃ (bwl 20) has one class with infinite stabilizer, decided by hand (§4.2, row 10). | computed |
| 9 | **No element of Ŝ(U) outside D** in any run; no candidate eliminated; nothing to certify. Finiteness of Ŝ(U) is not shown (bounded computation; the bridge lemma is open). | computed / open |
| 10 | **F₃ class W₀ with infinite stabilizer: decided** (bwl 20). Stab(W₀) = ⟨φ₁⟩ with φ_k : y ↦ yx^k (McCool). G_{W₀} is an HNN extension of A ≅ F₆ ⋊_α ℤ, and α has no root-of-unity eigenvalue on H₁. Hence no twist φ_k (k ≠ 0) fixes a component, and the only cross relations are φ₋₁(s₁) = s₃ and φ₃(s₁) ~ s₂⁻¹. All of them give g = I ∈ D: no element of Ŝ(F₃) outside D from this class (§4.2). | proved (computed inputs: McCool level graph, cyclotomic test, homology classes, one exact identity in F₆ ⋊ ℤ) |

## 1. The enumeration lemma (decisive question 1)

Throughout, G = ⟨x, y | x^P y^Q⟩ with P, Q ≥ 2, z = x^P = y^{−Q} (central), Ḡ = G/⟨z⟩ = ℤ/P ∗ ℤ/Q, and χ = Q·e_x − P·e_y : G → ℤ
(well defined, χ(z) = PQ ≠ 0). For a cyclic word w over {x, X, y, Y}, N(w) is the cyclically reduced normal form of its image in Ḡ
(alternating syllables x^a, y^b with 0 < a < P, 0 < b < Q), up to rotation.

*External input (standard).* In a free product, every element is conjugate to a cyclically reduced one, and two cyclically reduced
elements of length ≥ 2 are conjugate iff their normal forms are cyclic permutations of each other (Magnus–Karrass–Solitar,
*Combinatorial Group Theory*, Thm 4.2; Lyndon–Schupp, *Combinatorial Group Theory*, IV.1.4). Every word can be reduced to its
normal form by the two moves "multiply two adjacent letters of the same factor" and "delete a letter equal to 1"; for cyclic words
the same holds with cyclic adjacency.

**Lemma K (R30; Lean `ACResearch.Round30.BridgeLemmaKey.isConj_of_isConj_quotient`).** s ~ s′ in G iff s̄ ~ s̄′ in Ḡ and
χ(s) = χ(s′). (The converse direction is trivial: χ is a class function and conjugacy passes to quotients.) So with
key(s) = min{(N(s), χ(s)), (N(s⁻¹), −χ(s))}: **two states (x^P y^Q, s₁), (x^P y^Q, s₂) lie in the same frozen family iff key(s₁) = key(s₂)**
(proved: the two pairs are exchanged by the involution k ↦ k̃ = (inverse necklace, −χ), so equal minima mean equal unordered pairs).

**Lemma N (proved).** If (x^P y^Q, s) is a state in the AC class of a balanced presentation of the trivial group, then χ(s) = ±1 and N(s) has length ≥ 2.

*Proof.* The abelianisation of ⟨x, y | x^P y^Q, s⟩ is trivial, so det [[P, Q], [e_x(s), e_y(s)]] = −χ(s) = ±1 (R30 Lemma P). If N(s) had
length ≤ 1, s̄ would be conjugate in Ḡ to x^a, y^b or 1, hence s conjugate in G to x^{a+kP}, y^{b−kQ} or z^k; then χ(s) is
Q(a + kP), −P(b − kQ) or kPQ, a multiple of Q or of P, never ±1. ∎

A *block of type x and value a* (a ≢ 0 mod P) is a freely reduced word that begins and ends with a letter x^{±1} and represents
x^a in Ḡ; blocks of type y are defined in the same way.

**Lemma E (enumeration lemma; proved).** Let N(s) = (x^{a₁}, y^{b₁}, …, x^{aₙ}, y^{bₙ}) (a fixed rotation), n ≥ 1. A cyclically reduced
cyclic word s′ satisfies s′ ~ s in G iff s′ is, as a cyclic word, a concatenation B₁B₂⋯B₂ₙ with B₂ᵢ₋₁ a block of type x and value aᵢ,
B₂ᵢ a block of type y and value bᵢ, and Σ χ(Bᵢ) = χ(s).

*Proof.* (⇐) Consecutive blocks meet at an x-letter/y-letter boundary (cyclically too), so the concatenation is cyclically reduced.
Its image in Ḡ is the cyclically reduced word x^{a₁}y^{b₁}⋯y^{bₙ}, so N(s′) = N(s), and χ is additive, so χ(s′) = χ(s). Lemma K gives s′ ~ s.

(⇒) By Lemma K, N(s′) = N(s) (length 2n ≥ 2) and χ(s′) = χ(s). Reduce the cyclic word s′ in Ḡ by the two moves. Every letter either
*survives* (it is merged into one of the 2n final letters; the set of letters merged into a final letter is its *group*) or is *deleted*
(it belongs to a group whose product became 1 and was deleted). Two letters merge only when they are adjacent, i.e. when everything
between them has already been deleted. Hence (i) the span of each surviving group (from its first to its last letter) contains, besides the
group, only deleted letters, whose product is 1; (ii) the spans of the 2n surviving groups are disjoint, alternate in type around the
circle (they read N), and the gap Mᵢ between consecutive spans consists of deleted letters only, so Mᵢ represents 1 as a linear word.

*Arches.* A nonempty word M representing 1 is a product M = A₁⋯A_r of *arches* (subwords representing 1 that begin and end with
letters of the same type), consecutive arches of different types. (Induction: the group of the first letter of M ends at some letter
of the same type; the prefix up to it represents 1; merge consecutive arches of equal type.)

Now cut the circle: the gap Mᵢ between a span of type x (group i) and a span of type y (group i+1) is split before its first arch of type y.
The part before it is empty or a single arch of type x (arches alternate) and goes to block i; the rest goes to block i+1. Gaps between a
span of type y and one of type x are split in the same way with the types exchanged. Each block then begins and ends with a letter of its
type (its own span, or an arch of its type), it is a subword of a cyclically reduced word (so freely reduced), and its image in Ḡ is the
product of its group, i.e. the syllable of N, because every arch and every deleted stretch represents 1. Re-indexing the blocks so that
B₁ belongs to the syllable x^{a₁} of the fixed rotation gives s′ = B₁⋯B₂ₙ, and Σχ(Bᵢ) = χ(s′) = χ(s). ∎

**Corollary (exact family slice).** For a state (x^P y^Q, s) of the AC class of a trivial-group presentation, the set
{s′ : |s′| ≤ L, s′ ~ s^{±1} in G} (cyclic words up to inversion) is the set of canonical forms of the concatenations of Lemma E with
total length ≤ L (s′ ~ s⁻¹ iff s′⁻¹ ~ s, and the canonical cyclic form identifies a word with its inverse). By Lemma N the hypothesis
n ≥ 1 always holds; the program aborts if it ever fails.

**The enumerator** (`torus_exact_family` in `experiments/round36_torus_open.cpp`).
- Blocks of each needed (type, value) are generated by a depth-first search over freely reduced words with the exact Ḡ syllable stack.
  A branch is cut when the stack cannot be brought back to the single syllable within the remaining letters. The bound used is
  Σ_{syllables above the bottom} min(r, m − r) plus the distance of the bottom residue to the target. It is a valid lower bound: each
  stacked syllable must be cancelled by letters of its own type, each changes its residue by ±1, and different syllables use different letters.
- A block of value r has length ≥ min(r, m − r). So block i never exceeds L − Σ_{j≠i} min(rⱼ, mⱼ − rⱼ), and generating blocks up to this length loses nothing.
- Concatenations B₁⋯B₂ₙ are enumerated depth-first with an exact reachability table reach[i][ℓ][χ] (the blocks i..2n can have total
  length ℓ and total χ). The search therefore never enters a dead branch and is complete for total length ≤ L and Σχ = χ(s).
- Output: canonical cyclic words (2-bit packed), deduplicated (one word can arise from several block decompositions). The start word
  itself is always included, as in the Round 35 BFS.

**Exact torus re-entry in the closure (`--exacttorus`).** For every node whose frozen class is a torus word x^P y^Q (re-entry nodes and
given start states), the frozen-family BFS is replaced by the exact slice above. Every word of the slice is processed exactly as a BFS state
is processed in Round 35: T(2,·) end states get the reflection test, T(2,P) partners with P + 2 ≤ twl are re-entered, and non-torus
partners of WL ≤ bwl are switched to (depth < limit). In addition:
- torus families are identified by key (Lemma K). A node whose family key was enumerated before is an explored component: its frame is
  compared with the recorded frame (a different D-coset would be an exact escape, g = F·F_rec⁻¹ ∈ Ŝ(U) by Lemma D, printed as
  `COINCIDENCE (torus family key ...)`) and the node is skipped. A switch into a known torus family does the same. The coincidence test inside
  torus families is therefore complete. Round 34 noted that it could miss coincidences there, since torus states were recorded by their
  cyclic form only;
- Lemma-S hub partners of a torus hub are decided exactly by key: member (HUBESC if R ∉ D) or separated. This replaces the Ḡ
  syllable-length test and the bounded membership BFS;
- the cross-family test decides torus classes exactly by key (no FAMOPEN case can come from a torus class);
- the torus test on slice words uses the greedy Whitehead reduction plus a precomputed table of the minimal levels of all x^P y^Q,
  P + Q ≤ 60. This gives exactly the answer of the Round 35 `torus_info`, by Whitehead's theorem and the symmetry of the level graph.
  Every positive answer is re-checked by `torus_info` (abort on disagreement; none occurred).

What a run exhausts (exact mode): every chain of at most `depth` frozen families from a seed state, with non-torus frozen runs inside
the length-L ball (frame where the frozen word is canonical, BFS budget reported) and **torus families taken whole: every state
(x^P y^Q, s′) of the family with |s′| ≤ L, whatever the length of the frozen path between them**; switches only to non-torus relators of
WL ≤ bwl, re-entry into T(2,P) families with P + 2 ≤ twl. Non-torus families are still searched by BFS inside the length-L ball, which is not exact.

## 2. Validation and regression (decisive question 1)

All computed; outputs in `results/round36_torus_validation.txt` and `results/round36_torus_regression.txt`.

**Enumerator against brute force.** `open36 --torusbrute P,Q,s,L` enumerates every cyclically reduced cyclic word of length ≤ L and keeps
those with the family key (Lemma K). The exact slice agrees word for word: (9,2, x³Yx³YxyX³yxy, 16) 10 = 10; (5,2, xyxyxY, 13) 185 = 185;
(7,2, x²yXy, 14) 935 = 935; (4,3, x²yX²y²Xy, 13) 76 = 76 (0 missing, 0 extra). This checks the block construction against the key; the
key itself is checked next.

**Independent key check.** `experiments/round36_torus_keycheck.py` (own Ḡ reduction by run-length syllables and fixed-point merging, own
necklace comparison) on 3,862 sample words of four slices: every sampled slice word and a one-letter mutation of it, labelled by membership
in the C++ slice. 1,931 members and 1,931 non-members, **0 mismatches**.

**Explicit frozen paths.** For exact-slice words outside the length-L BFS ball, `frozen_connect` with cap L + 4 finds an explicit frozen path
(an AC certificate of membership that does not use Lemma K) for 37/40 (x⁹y², L 20), 40/40 (x⁵y², L 16), 40/40 (x⁷y², L 18) and 5/5 (x⁴y³, L 16).
The other three need a larger cap; their membership rests on Lemma K.

**Complete agreement below the cap (explicit frozen paths, no Lemma K).** The BFS ball at cap L′ restricted to words of length ≤ L₀
equals the exact slice at L₀, word for word, in all four families: x⁹y² (L′ 26) up to L₀ = 19 (150 words); x⁵y² (L′ 20) up to L₀ = 17
(7,594 words); x⁴y³ (L′ 20) up to L₀ = 18 (5,965 words); x⁷y² (L′ 21) up to L₀ = 16 (5,733 words). So every slice word up to L₀ is
joined to the start word by an explicit frozen path (an AC certificate), and the BFS reaches no word outside the slice. Above L₀ the ball
misses slice words that need longer intermediate words (x⁹y², length 20: 946 of 971). Command: `./open36 --torusfam P,Q,s,L′,budget`
(scratch `valbfs.sh`; output appended to the validation file).

**Exact slice against the BFS ball** (`--torusfam`). In every family tested, the BFS ball is contained in the exact slice. The ball is much smaller,
because many partners are joined only through words longer than L:

| family (U₁₈ᵃ's budget family: x⁹y², s = x³Yx³YxyX³yxy) | L 20 | L 22 | L 24 | L 26 |
|---|---|---|---|---|
| exact slice (words) | 1,121 | 9,139 | 71,656 | 540,996 (0.7 s) |
| BFS ball (complete, budget 3·10⁶) | 13 | 273 | 14,917 | 137,705 (10.9 s) |
| non-torus partners of WL ≤ 20 | 1,120 | 1,621 | 1,819 | 2,004 |
| T(2,·) words | 1 | 1 | 1 | 2 |

So the "more than 10⁵ states" of Round 35 (budget 100,000) is a complete ball of 137,705 states at L 26. The family itself has 540,996
states of length ≤ 26, and 403,291 of them are not reachable inside the ball. The other slices: x⁵y² (xyxyxY, L 16) 3,132 vs 2,519;
x⁷y² (x²yXy, L 18) 35,415 vs 25,642; x⁴y³ (L 16) 1,038 vs 1,033.

**Regression (default mode).** Without `--exacttorus`, `round36_torus_open` is identical to `round35_closure_open` (diff of the outputs
apart from the program-name line and timings) on the Round 33 V22 mode (710 nodes), E562 run Z (51 nodes), V22 at depth 20 (2,742 nodes),
the three E334 family controls (L 19, 20, 22), E334 escape 1 and the E977 control (31,000 nodes).

**Positive controls in exact mode** (all three found again):
- E334 escape 1: 2 ESCAPE + 2 HUBESC, R = (6,5,−7,−6), unchanged (no torus family involved).
- E334 family control: FAMESC g = (7,6,−13,−11) at L 19 and L 20; at L 22 the direct COINCIDENCE (11,6,−13,−7). Unchanged.
- E977 seeded by its plain cap-34 closure (L 28, bwl 26, depth 4, re-entry, hub): **3 ESCAPE + 2 HUBESC with R = (13,24,−7,−13)**, as in
  Round 35. The exact run has 24,439 nodes and 12,185 classes (Round 35: 31,000 and 12,180). It enumerates only 3 torus families: 881
  re-entries are recognised as known families, and 6,567 switches into known torus families create no node.

**E562 and V22 in exact mode (same commands as the regression).**
- E562 run Z: 26 classes and 28 T(2,·) end states, the same as Round 35, and the same nodes apart from one re-entry node that is now
  recognised as a known family (50 nodes instead of 51). Its two torus families have no partner of length ≤ 26 other than the start word:
  the minimal length of the Ḡ-necklace exceeds L.
- V22 at depth 20: the exact closure is larger. It has 1,418 classes (Round 35: 1,273), 1,458 T(2,·) end states (1,349) and maximum depth 13 (15).
  Its torus part is just **two** torus families (1,753 words): 537 re-entries and 531 switches are recognised as known families (Round 35
  made 919 separate re-entry nodes). Every Round 35 class and every Round 35 T(2,·) end state (class, word) occurs in the exact closure,
  plus 145 new classes and 145 new end states. It still closes, with no escape, no coincidence outside D and the same 3 HUBOPEN cases.
  FAMOPEN: 20 (Round 35: 17). 19 of them are Round 35 cases, all separated there; the new one is separated in §4.
  So the regression requirement "identical results" holds in the default mode. In exact mode it holds for E562 and the controls. For V22
  the exact closure is a strict superset of the Round 35 closure, which is what exactness should give.

## 3. Closures with exact torus re-entry (decisive question 2)

All computed. Command as in §8 (depth limit 60, re-entry with twl 40, hub with hslack 4, BFS budget 20,000 for non-torus families,
family test at cap L + 4); seeds: the two seed files of each class (Round 30 teleport seeds; F₃ and E562 as in Round 35). Full summaries,
torus families, reflection tables and the hub lines are in `results/round36_torus_closures.txt`. "Closed" means: complete output, no
BFS budget hit, no node left unprocessed (the depth limit 60 is never reached), no reflection outside D, no frame or torus-key coincidence
outside D, and no ESCAPE/HUBESC/FAMESC/COINCIDENCE. Times are CPU seconds of the closure (family test excluded) on the shared machine.
Second checks: every reflection class is re-checked against D by `round36_torus_dcheck.py`; the family keys of the enumerated torus
families are compared with the seed keys (`experiments/round36_torus_runkeys.py`, output in the closures file); the enumerator itself is validated in §2.

### 3.1 Results

| class | wl / bwl / L | status | nodes | classes | max depth | words in the two torus families | T(2,·) end states (distinct) | HUBOPEN | FAMOPEN | time |
|---|---|---|---|---|---|---|---|---|---|---|
| U₁₈ᵃ | 20 / 20 / 26 | **closed** | 4,464 | 1,995 | 11 | x⁵y²: 787; x⁹y²: 540,996 | 2,033 | 0 | 53 | 18 s |
| U₁₈ᵃ | 20 / 20 / 28 | **closed** | 4,514 | 2,031 | 11 | x⁵y²: 23,218; x⁹y²: 3,996,990 | 2,072 | 0 | 53 | 71 s |
| U₁₈ᵃ | 20 / 20 / 30 | **closed** | 4,576 | 2,082 | 7 | x⁵y²: 385,375; x⁹y²: 29,087,765 | 2,123 | 0 | 53 | 354 s |
| U₁₈ᵃ | 20 / 22 / 26 | **closed** | 26,872 | 12,313 | 14 | x⁵y²: 787; x⁹y²: 540,996 | 12,281 | 0 | 129 | 75 s |
| U₁₈ᵃ | 20 / 22 / 28 | **closed** | 27,579 | 12,740 | 14 | x⁵y²: 23,218; x⁹y²: 3,996,990 | 12,716 | 0 | 129 | 150 s |
| V20b | 21 / 22 / 26 | **closed** | 18,122 | 9,497 | 9 | x⁵y²: 44,221; x¹¹y²: 3,738 | 9,453 | 3 | 59 | 30 s |
| V20b | 21 / 22 / 28 | **closed** | 22,943 | 12,144 | 8 | x⁵y²: 425,294; x¹¹y²: 46,411 | 12,092 | 3 | 80 | 170 s |
| V20b | 21 / 24 / 26 | **closed** | 99,812 | 48,734 | 16 | x⁵y²: 44,221; x¹¹y²: 3,738 | 48,218 | 3 | 234 | 156 s |
| F₃ | 16 / 18 / 26 | **closed** | 11,683 | 5,830 | 9 | x⁵y²: 5,907,893; x⁷y²: 1,058,533 | 5,669 | 4 | 130 | 105 s |
| F₃ | 16 / 18 / 28 | **closed** | 12,010 | 6,126 | 9 | x⁵y²: 44,568,622; x⁷y²: 8,114,974 | 5,965 | 4 | 129 | 466 s |
| F₃ | 16 / 20 / 26 | **closed** (†) | 75,999 | 35,922 | 12 | x⁵y²: 5,907,893; x⁷y²: 1,058,533 | 35,030 | 8 | 391 | 391 s |
| V20c | 21 / 22 / 28 | **closed** | 3,919 | 1,670 | 13 | x⁵y²: 1; x¹¹y²: 226,894 | 1,716 | 0 | 53 | 21 s |
| V22 | 21 / 22 / 30 | **closed** | 4,205 | 2,527 | 6 | x⁵y²: 215,216; x¹³y²: 18,147 | 2,533 | 3 | 19 | 58 s |
| V20c | 21 / 22 / 30 | **closed** | 3,968 | 1,685 | 13 | x⁵y²: 1; x¹¹y²: 1,931,981 | 1,730 | 0 | 53 | 52 s |
| V22 | 21 / 24 / 28 | **closed** | 20,698 | 11,562 | 22 | x⁵y²: 18,448; x¹³y²: 1,061 | 11,516 | 3 | 53 | 53 s |
| V20a | 21 / 22 / 32 | **closed** | 1,817 | 755 | 7 | x⁷y²: 85; x⁹y²: 1,013,652 | 840 | 0 | 12 | 44 s |

(†) Closed as a closure. The program's family test skipped one frozen class with infinite stabilizer; it is decided by hand in §4.2 (nothing outside D).

**Largest closed bounds** (computed): U₁₈ᵃ (bwl 20, L 30) and (bwl 22, L 28); V20b (bwl 22, L 28) and (bwl 24, L 26); F₃ (bwl 18, L 28)
and (bwl 20, L 26); V20c (bwl 22, L 28) and (bwl 22, L 30); V22 (bwl 22, L 30) and (bwl 24, L 28); V20a (bwl 22, L 32). In Round 35 none of these closed: U₁₈ᵃ had 16 budget hits;
V20b closed only without re-entry (depth 27); F₃ with re-entry, V20c at L 28/30, V22 at L 30 and V20a at L 32 timed out (200–300 s).
Every listed closure has no escape, no coincidence outside D and no reflection outside D. HUBOPEN cases: V20b's 3, V22's 3 and F₃'s 4
are the 10 Round 34 cases, all separated there by explicit quotients; F₃ at bwl 20 has 4 more (same hub x⁶y²xy², other family
partners), all separated by A₅ here (permcheck True; `results/round36_torus_f3stab.txt` §4).

### 3.2 Growth

Growth of the closed closures (computed; same seeds, wl and parameters within a class):

| class | step | classes | nodes | distinct T(2,·) end states | FAMOPEN | max depth |
|---|---|---|---|---|---|---|
| U₁₈ᵃ, bwl 20 | L 26 → 28 → 30 | 1,995 → 2,031 → 2,082 | 4,464 → 4,514 → 4,576 | 2,033 → 2,072 → 2,123 | 53 → 53 → 53 | 11 → 11 → 7 |
| U₁₈ᵃ, bwl 22 | L 26 → 28 | 12,313 → 12,740 | 26,872 → 27,579 | 12,281 → 12,716 | 129 → 129 | 14 → 14 |
| U₁₈ᵃ, L 26 / L 28 | bwl 20 → 22 | ×6.2 / ×6.3 | ×6.0 / ×6.1 | ×6.0 / ×6.1 | 53 → 129 | |
| V20b, bwl 22 | L 26 → 28 | 9,497 → 12,144 | 18,122 → 22,943 | 9,453 → 12,092 | 59 → 80 | 9 → 8 |
| V20b, L 26 | bwl 22 → 24 | 9,497 → 48,734 (×5.1) | 18,122 → 99,812 | 9,453 → 48,218 | 59 → 234 | 9 → 16 |
| F₃, bwl 18 | L 26 → 28 | 5,830 → 6,126 | 11,683 → 12,010 | 5,669 → 5,965 | 130 → 129 | 9 → 9 |
| F₃, L 26 | bwl 18 → 20 | 5,830 → 35,922 (×6.2) | 11,683 → 75,999 | 5,669 → 35,030 | 130 → 391 | 9 → 12 |
| V20c, bwl 22 | L 28 → 30 | 1,670 → 1,685 | 3,919 → 3,968 | 1,716 → 1,730 | 53 → 53 | 13 → 13 |
| V22 | (bwl 22, L 30) vs (bwl 24, L 28) | 2,527 vs 11,562 | 4,205 vs 20,698 | 2,533 vs 11,516 | 19 vs 53 | 6 vs 22 |

- **In L the closures grow slowly** (classes per step of 2 in L: U₁₈ᵃ +1.8 % and +2.5 %; F₃ +5.1 %; V20c +0.9 %; V20b +28 %). The torus slices themselves grow by a
  factor of about 7–10 per step of 2 (U₁₈ᵃ's x⁹y² family: 0.54·10⁶ → 4.0·10⁶ → 29.1·10⁶ words), but almost all their words are
  long non-torus partners of WL > bwl, which are not switched to.
- **In bwl they grow fast** (×5–6 per step of 2), as in Round 35: the switch bound bwl, not L, is what limits the closures.
- **Comparison with Round 35** (class sets compared through the signature files). U₁₈ᵃ (bwl 20, L 26) had 16 budget hits in the
  x⁹y² family (Round 35, budget 10⁵). It now closes with 1,995 classes, a strict superset of the 1,975 classes Round 35 reached
  (0 Round-35-only classes, 20 new; T(2,·) end states 2,013 ⊂ 2,033). V20b without re-entry needed depth 27 (Round 35: 7,413 classes).
  With exact re-entry it closes at depth 9 with 9,497 classes, again a strict superset (0 Round-35-only, 2,084 new classes; end states
  7,372 ⊂ 9,453). The only difference between the two runs is torus re-entry, so the new classes are reached through the two torus
  families, and re-entry shortens the paths. F₃ with re-entry did not finish in 300 s (Round 35); it now closes in 105 s.

### 3.3 Only the two base torus families are ever entered

**Computed.** In every exact-mode closure of §3.1 the program enumerates exactly **two** torus families, and their keys are the keys of
the two seed families of the class (SEEDKEY lines in the validation file). (In 13 of the 16 runs the keys are printed and compared by `experiments/round36_torus_runkeys.py`; the three runs made with the first build, U₁₈ᵃ bwl 20 L 26, V20b bwl 22 L 26 and F₃ bwl 18 L 26, print only the count, 2.) Every other torus state that the closure meets has one of
these two keys: it is recognised as a known family and creates no node. Examples: U₁₈ᵃ (bwl 22, L 28) recognises 4,724 re-entries and
6,153 switches; V20b (bwl 24, L 26) 14,167 re-entries and 32,364 switches. Each of these states has its frame in the recorded D-coset
(otherwise the program prints COINCIDENCE; this never happened). The T(2,P) relators met have exactly the two base values of P
(U₁₈ᵃ: 5 and 9; V20b and V20c: 5 and 11; F₃: 5 and 7; V22: 5 and 13; V20a: 7 and 9), so the re-entry bound twl 40 never binds. Within the bounds, a closure is therefore a graph
of non-torus frozen families hanging between two fixed torus families, with frames consistent mod D. This is lead 1 of §9.

**Minimal partner length (proved bound, computed values).** A block of value r has length ≥ min(r, m − r) (m = P or Q). So every partner
in Fam(x^P y^Q, [s]) has length ≥ λ(s) = Σ min(r, m − r) over the syllables of N(s), and the exact slice is empty for L < λ (except for the
start word itself, which the closure always keeps):

| class | seed family f0: x^P y², λ | seed family f1: x^P y², λ |
|---|---|---|
| U₁₈ᵃ | x⁵y², 25 | x⁹y², 16 |
| V20b | x⁵y², 22 | x¹¹y², 22 |
| F₃ | x⁵y², 14 | x⁷y², 16 |
| V20c | x⁵y², 31 | x¹¹y², 19 |
| V22 | x⁵y², 26 | x¹³y², 25 |
| V20a | x⁷y², 32 | x⁹y², 24 |
| E562 | x⁷y², 40 | x⁵y², 49 |

This explains the Round 35 picture. U₁₈ᵃ's x⁹y² family (λ = 16) is the one whose BFS hit the budget; F₃'s two families (λ = 14, 16)
are the largest slices (5.9·10⁶ and 1.1·10⁶ words at L 26). E562's families have no partner shorter than 40, so the Round 35 E562 grid
(L ≤ 34) is unaffected by exact re-entry.

### 3.4 T(2,·) end states and their reflection classes

Every T(2,·) end state of a closure is one E line of its signature file (class, T(2,P) relator, reflection R_U(t) ∈ GL₂(ℤ)); the
E lines of the largest closed runs of each class are in `results/round36_torus_endstates.txt.gz`. Grouped by (torus word, R_U), at the largest
closed bounds (computed; each R_U re-checked to lie in D by `round36_torus_dcheck.py`; D is the group of order 12 generated by the REF
matrices, listed in the closures file):

| class (bounds) | T(2,P) | reflection R_U (a,b,c,d) = [[a,b],[c,d]] | end states |
|---|---|---|---|
| U₁₈ᵃ (bwl 22, L 28) | T(2,9) | (1,0,3,−1) / (2,−1,3,−2) | 7,621 / 2 |
| | T(2,5) | (1,−1,0,−1) / (2,−1,3,−2) | 5,092 / 1 |
| U₁₈ᵃ (bwl 20, L 30) | T(2,9) | (1,0,3,−1) | 1,231 |
| | T(2,5) | (1,−1,0,−1) / (2,−1,3,−2) | 891 / 1 |
| V20b (bwl 24, L 26) | T(2,5) | (1,3,0,−1) / (2,3,−1,−2) | 46,668 / 8 |
| | T(2,11) | (1,0,−1,−1) | 1,542 |
| V20b (bwl 22, L 28) | T(2,5) | (1,3,0,−1) / (2,3,−1,−2) | 11,710 / 3 |
| | T(2,11) | (1,0,−1,−1) | 379 |
| F₃ (bwl 18, L 28) | T(2,5) | (1,−3,0,−1) / (2,−3,1,−2) | 5,372 / 3 |
| | T(2,7) | (1,0,1,−1) | 590 |
| F₃ (bwl 20, L 26) | T(2,5) | (1,−3,0,−1) / (2,−3,1,−2) | 31,911 / 6 |
| | T(2,7) | (1,0,1,−1) | 3,113 |
| V20c (bwl 22, L 28) | T(2,5) | (1,1,0,−1) / (2,1,−3,−2) | 891 / 3 |
| | T(2,11) | (1,0,−3,−1) | 822 |
| V20c (bwl 22, L 30) | T(2,5) | (1,1,0,−1) / (2,1,−3,−2) | 891 / 3 |
| | T(2,11) | (1,0,−3,−1) | 836 |
| V22 (bwl 22, L 30) | T(2,5) | (1,3,0,−1) / (2,3,−1,−2) | 2,435 / 6 |
| | T(2,13) | (1,0,−1,−1) | 92 |
| V22 (bwl 24, L 28) | T(2,5) | (1,3,0,−1) / (2,3,−1,−2) | 11,172 / 2 |
| | T(2,13) | (1,0,−1,−1) | 342 |
| V20a (bwl 22, L 32) | T(2,9) | (1,0,−3,−1) | 485 |
| | T(2,7) | (1,1,0,−1) / (2,1,−3,−2) | 354 / 1 |

**No T(2,·) end state has a reflection outside D** in any run, and there is no T(m,n) end state with m, n ≥ 3. For each base torus word
almost all end states carry the same element of D, and a handful carry a second one. By R28 Theorem 1.1, a reachable T(2,n) relator with hidden reflection ∉ D would make Ŝ(U) infinite; within the bounds there
is none.

## 4. Cross-family tests (decisive question 3)

Every closure of §3 was run with `--famtest L+4 100000`. Torus classes are decided exactly by key, so no FAMOPEN pair comes from a torus
class. **No run has a FAMESC.** A FAMOPEN pair is a class with two components and g ∉ D that the program could not connect within the
family-test cap (undecided by the program). The pairs were split by `experiments/round36_torus_famnew.py` into pairs already listed in
`results/round35_closure_famsep.txt` and new pairs. The new pairs were sent through the Round 35 pipeline: GAP quotient separation (first
pass with 21 target groups of order ≤ 7,800, `experiments/round36_torus_quotsep.g`), then the independent permutation re-check
`experiments/round33_e977_permcheck.py`, which recomputes W(a, b) = 1 and the conjugacy class of u by closure. A separation proves
that τ(s₁) is not conjugate to s₂^{±1} in G_W, so the pair gives no element of Ŝ(U) (R30 Lemma D). Computed; full lists, GAP outputs and
permcheck outputs in `results/round36_torus_famsep.txt`.

### 4.1 Status of the FAMOPEN cases

Cases are counted up to cyclic permutation and inversion of W, u, v (`experiments/round36_torus_famstatus.py`). "Round 35 case": the same
(W, u, v) is listed in `results/round35_closure_famsep.txt`, with the status recorded there. Every "separated" entry below passed the
independent permutation re-check (permcheck: separated True; no permcheck failure occurred).

| class (runs) | distinct FAMOPEN | Round 35 cases (status in Round 35) | new | new: separated (GAP + permcheck) | new: no separation in the 21-group list | new: not processed (time budget) |
|---|---|---|---|---|---|---|
| U₁₈ᵃ, bwl 20 (L 26, 28, 30) | 53 | 53 (all separated) | 0 | — | — | — |
| U₁₈ᵃ, bwl 22 (L 26, 28) | 129 | 53 (all separated) | 76 | 67 | 9 | 0 |
| V20b (bwl 22, L 26/28; bwl 24, L 26) | 224 | 57 (all separated) | 167 | 6 | 0 | 161 |
| F₃ (bwl 18, L 26/28; bwl 20, L 26) | 243 | 76 (13 separated, 3 no separation, 60 not processed) | 167 | 23 | 5 | 139 |
| V22, depth-20 regression run (exact mode) | 20 | 19 (all separated) | 1 | 1 (PSL(2,8)) | 0 | 0 |
| V22 (bwl 22, L 30; bwl 24, L 28) | 53 | 49 (all separated) | 4 | 4 (PSL(2,8), A₇, PSL(2,16), SL(2,9)) | 0 | 0 |
| V20c (bwl 22, L 28, 30) | 53 | 0 | 53 | 44 | 9 | 0 |
| V20a (bwl 22, L 32) | 12 | 12 (all separated) | 0 | — | — | — |

Separating groups of the new cases: U₁₈ᵃ SL(2,5) 20, A₅ 15, SL(2,7) 10, SL(2,9) 4, PSL(2,11) 3, PSL(2,23) 3, A₆ 3, SL(2,11) 2,
PSL(2,7) 2, PSL(2,17), A₇, PSL(2,19), PSL(2,8), PSL(2,16) 1 each; V20b SL(2,13) 4, PSL(2,13) 1, PSL(2,37) 1; F₃ PSL(2,11) 8, SL(2,11) 8,
PSL(2,8) 2, SL(2,5) 2, SL(2,7) 2, PSL(2,7) 1; V20c SL(2,5) 27, PSL(2,23) 9, A₅ 4, SL(2,9), PSL(2,7), SL(2,13), PSL(2,13) 1 each;
V22 PSL(2,8), A₇, PSL(2,16), SL(2,9) (the regression case: PSL(2,8)). In total 145 distinct new cases separated; the results file has
162 permcheck verdicts "separated: True" (including one case checked twice and the 16 HUBOPEN/§4.2 checks), none False.
The GAP pass was run on case files with fixed timeouts (60–1,200 s per file), one job at a time: U₁₈ᵃ all 76 new cases, V20c all 53,
V22 all 4, V22 regression 1 of 1, V20b 26 of 167 (files of the runs bwl 22 L 26 and L 28), F₃ 57 of 167 (three files); a final file
`cases_rest.g` with the 372 cases not yet reached (ordered V20c, U₁₈ᵃ, V20b, F₃) ran for 1,200 s and finished the V20c and U₁₈ᵃ cases. The files
`cases_v20b_L26.g` and `cases_f3_first17.g` were run with the full Round 33 list (`experiments/round33_e977_quotsep.g`), the others with
the fast 21-group list. "Not processed" means not reached or not sent within the time budget; it is a compute limit, not a failure of
separation. The groups are tried in a fixed order (A₅, SL(2,5), S₅, PSL(2,7), SL(2,7), ...) and the
first separating group is reported; a case separated by SL(2,q) was therefore not separated by PSL(2,q) for the same q.

**Undecided cases (recorded exactly).** Every FAMOPEN case that is neither separated nor a separated Round 35 case is undecided:
it is listed with W, u, v and the run as an `UNDECIDED` line in `results/round36_torus_famsep.txt` (section "Status of every distinct
FAMOPEN case"). Counts: U₁₈ᵃ 9 (no separation in the 21-group list); V20c 9 (no separation); V20b 161 (not processed); F₃ 144 new
(5 no separation, 139 not processed) plus the 63 Round 35 cases still open (3 no separation, 60 not processed; listed in
`results/round35_closure_famsep.txt`). 323 `UNDECIDED` lines in all. E562, V20a and V22
have no undecided case at the bounds of §3. An undecided case is a pair (τ(s₁), s₂) whose conjugacy in G_W is not decided; a positive answer
would put g ∉ D into Ŝ(U). None of them was found to be conjugate by the family BFS up to cap L + 4.

### 4.2 A frozen class with infinite stabilizer (F₃, bwl 20): decided

F₃'s closure at (bwl 20, L 26) contains the frozen class W₀ = x³yx⁻¹y⁻¹xyxy⁻¹x⁻²yx⁻¹y⁻¹x⁻¹yx⁻¹y⁻¹ (WL 19) with three components:
s₁ = xyxy⁻¹xyx⁻¹y⁻¹x⁻¹yxy⁻²,  s₂ = xyxy⁻¹xyx⁻¹y⁻¹x⁻¹y²xy⁻¹,  s₃ = xyxy⁻¹xyx⁻¹y⁻¹x⁻¹yxy⁻¹xy⁻¹, with D-coset representatives of
their frames F₁ = [[1,0],[0,−1]], F₂ = [[1,−3],[0,−1]], F₃ = [[1,1],[0,−1]] (C lines of the signature file). The program's family test
skipped this class: the closure of its stabilizer generators in GL₂(ℤ) exceeds 96 elements, and finite subgroups of GL₂(ℤ) have order
≤ 12. This is the first such class met in the programme's closures (none in Rounds 33–35); it does not occur at bwl 18. The class is
decided here by hand. **Result: it contributes no element of Ŝ(F₃) outside D.** Proved, with computed inputs; reproduction
`python3 experiments/round36_torus_w0_twist.py`, output in `results/round36_torus_f3stab.txt` §6.

1. **The stabilizer (computed; external: McCool's algorithm).** The level graph of W₀ (cyclic words of length 19 joined by length-preserving
   Whitehead moves, words identified with their inverses, same generators and matrix convention as the program) has 8 vertices. Its loops
   give exactly the matrices [[1, ±1], [0, 1]]. Since Out(F₂) ≅ GL₂(ℤ), Stab(W₀) = ⟨φ₁⟩ in Out(F₂), where φ_k : x ↦ x, y ↦ yx^k
   (μ(φ_k) = [[1, k], [0, 1]]). Each φ_k fixes the word W₀: with x₀ = x and x₁ = yxy⁻¹, W₀ = x₀³x₁⁻¹x₀x₁x₀⁻²x₁⁻¹x₀⁻¹x₁⁻¹, and φ_k fixes
   x₀ and x₁. So the triples to decide are (s_i, s_j, φ_k): is φ_k(s_i) ~ s_j^{±1} in G_{W₀}, and if so, is g = F_j μ(φ_k) F_i⁻¹ in D?
2. **Structure (proved).** G_{W₀} is the HNN extension of A = ⟨x₀, x₁ | W₀′⟩ with stable letter y, y x₀ y⁻¹ = x₁ (Magnus–Moldavanskii;
   ⟨x₀⟩, ⟨x₁⟩ ≅ ℤ). In A put t = x₁, c = x₀x₁⁻², c_i = t^i c t^{−i}. The relator becomes c₀c₂c₄c₅c₆⁻¹c₄⁻¹c₁⁻¹. Both c₀ and c₆ occur
   once, so the base group B = ⟨c₀, …, c₆ | c₀c₂c₄c₅c₆⁻¹c₄⁻¹c₁⁻¹⟩ is free on c₁, …, c₆ and also free on c₀, …, c₅. Both associated
   subgroups are therefore all of B, and **A ≅ F₆ ⋊_α ℤ** with α(c_i) = c_{i+1} (i ≤ 5) and α(c₆) = c₅⁻¹c₂⁻¹c₁c₃c₅c₆. The script checks
   that W₀′ maps to 1 under x₀ ↦ (c₀, t²), x₁ ↦ t. On H₁(F₆) = ℤ⁶, α acts with characteristic polynomial t⁶ − t⁵ − t² + t − 1 (the
   Alexander polynomial of A). It has no cyclotomic factor (computed), so **no eigenvalue of α_* is a root of unity**, and α^n_* − I is
   invertible over ℚ for every n ≠ 0.
3. **Reduction (proved).** The components have HNN length 1: s₁ = a₁y⁻¹, s₃ = a₁x₀y⁻¹ and s₂ ~ a₂y, with a₁ = x₀x₁x₀x₁⁻¹x₀⁻¹x₁ and
   a₂ = x₁x₀x₁x₀x₁⁻¹x₀⁻¹. Moreover φ_k(s₁) = a₁x₀^{−k}y⁻¹, φ_k(s₂) ~ a₂x₁^k y and φ_k(s₃) = a₁x₀^{1−k}y⁻¹. Since G_{W₀}^{ab} ≅ ℤ via e_y,
   with e_y(s₁) = e_y(s₃) = −1 and e_y(s₂) = +1, only the pairs (s, s), (s₁, s₃) and (s₁ or s₃, s₂⁻¹) can be conjugate. Collins' lemma
   handles elements of y-length 1: conjugation by x₀^m or x₁^m, where the H-case needs x₀^m ∈ ⟨x₁⟩. That is impossible for m ≠ 0,
   because the F₆-part of x₀^m has homology class (Σ_{j<m} α^{2j}_*)[c₀], which is nonzero: [c₀] ≠ 0 and the sum is invertible by
   step 2. Then φ_k(s₁) ~ s₁ iff a₁x₀^k a₁⁻¹ = x₁^{2k} in A, i.e. (vt²)^k = t^{2k} with vt² := a₁x₀a₁⁻¹. The same equation decides s₃,
   since a₁x₀ conjugates x₀ like a₁. For s₂ the equation is (v₂t²)^k = t^{2k} with v₂t² := a₂⁻¹x₀a₂.
4. **No twist fixes a component (proved).** If (vt²)^k = t^{2k} with k ≠ 0, then vt² commutes with t^{2k}, so α^{2k}(v) = v and
   (α^{2k}_* − I)[v] = 0, hence [v] = 0. But [v] = [v₂] = (1, −3, 2, 1, −2, 1) ≠ 0 (computed). So K_s = {k : φ_k(s) ~ s^{±1}} = {0} for
   s₁, s₂ and s₃. This also settles the multiples of 6 that no finite quotient could separate (below). Second checks by hand: the Fox
   derivative of c₀c₂c₄c₅c₆⁻¹c₄⁻¹c₁⁻¹ gives 1 − t + t² + t⁵ − t⁶, the characteristic polynomial up to sign (and p(±1) = −1); [v] computed by
   hand from a₁ = (c₀c₃c₂⁻¹)t³ agrees with the machine value. For each pair (s_i, s_j^{±1}) there
   is therefore at most one k with φ_k(s_i) ~ s_j^{±1}: two solutions k, k′ would give φ_{k−k′}(s_i) ~ s_i.
5. **Cross pairs (computed, exact).** φ_{−1}(s₁) = s₃ letter for letter. φ₃(s₁) ~ s₂⁻¹, because a₁x₀⁻³a₂ = 1 holds exactly in F₆ ⋊ ℤ
   (the homology test over |k| ≤ 60 singles out k = 3, and the exact check confirms it). Independent check: `--fconnect` finds an explicit frozen path of length 1 from φ₃(s₁) to s₂⁻¹ in the family of W₀ (`results/round36_torus_f3stab.txt` §7). Hence φ₄(s₃) ~ s₂⁻¹. By step 4 these are all the
   relations. Their elements are g = F₃μ(φ₋₁)F₁⁻¹ = F₂μ(φ₃)F₁⁻¹ = F₂μ(φ₄)F₃⁻¹ = I ∈ D: the frames are consistent, and the three components
   form one orbit of ⟨φ₁⟩ up to the frame. No element of Ŝ(F₃) outside D arises from this class. F₃'s family test at (bwl 20, L 26)
   is thus complete for this class; F₃'s other FAMOPEN cases (§4.1) remain undecided.

Earlier partial checks, consistent with this result:
- For each component, the 82 transitive coset actions of G_{W₀} of index ≤ 9 separate φ_k(s) from s for every k with 0 < |k| ≤ 60 and
  6 ∤ k (`experiments/round36_torus_f3stab.g`). PSL(2,7) separates k = ±1, ±2 (permcheck True). In these actions x has order 6, so
  they cannot see multiples of 6.
- Every irreducible representation G_{W₀} → SL₂(ℂ) sends x to an element of order 3 (Singular, `experiments/round36_torus_w0_sl2.sing`,
  `results/round36_torus_f3stab.txt` §5). On the slice X = [[a, −1], [1, 0]], Y = [[0, z], [−z⁻¹, b]], which meets every conjugacy
  class of irreducible pairs with tr X ≠ ±2, the ideal saturated by tr[X, Y] − 2 is 0-dimensional with elimination ideal ⟨a + 1⟩. There
  is no irreducible representation with X = ±[[1, 1], [0, 1]]. So rank-2 traces cannot decide the question; the free-by-cyclic structure can.
- a₁ ≠ x₁³ and a₃ ≠ x₁⁵ in A (coset actions of index 8, PSL(2,7)), so the components are cyclically reduced of y-length 1 as used above.

## 5. Escapes (decisive question 4)

None. No run in exact mode reports an ESCAPE, HUBESC, FAMESC, COINCIDENCE or a T(2,·) reflection outside D, apart from the three positive
controls of §2, which are the known eliminations of E334 and E977. So there is nothing to certify (computed: summary lines of every run in
`results/round36_torus_closures.txt`; the reflection classes are re-checked against D by `experiments/round36_torus_dcheck.py`, which closes
the generators of D to a group of order 12 and tests every E line of the signature files). The one place where an element of infinite
order in Ŝ(F₃) could have come from the closures computed here, the class W₀ of §4.2 (twists φ_k, k ≠ 0), gives nothing outside D (proved, §4.2).

## 6. Lean

`lean/ACResearch/Round36/TorusEnum.lean` (compiles with `lake env lean`; no `sorry`, no `native_decide`):
- `ACResearch.Round36.TorusEnum.chi_isConj`: a homomorphism to ℤ is constant on conjugacy classes. `#print axioms`: [propext, Quot.sound].
- `ACResearch.Round36.TorusEnum.mul_ne_one_of_two_le`: no multiple of an integer Q ≥ 2 equals ±1. `#print axioms`: [propext, Classical.choice, Quot.sound].
- `ACResearch.Round36.TorusEnum.lemmaN_core`: if χ x = Q, χ y = −P with P, Q ≥ 2 and s is conjugate to a power of x or of y, then
  χ s ≠ ±1. This is the group-theoretic core of Lemma N (the case "N(s) has length ≤ 1"; the central case z^k is the same with Q·P).
  `#print axioms`: [propext, Classical.choice, Quot.sound].
- `ACResearch.Round36.TorusEnum.min_involution_eq_iff`: for an involution f of a linear order, min(a, f a) = min(b, f b) iff b = a or
  b = f a. This is the "equal keys ⟺ same family" step of §1, with f = (inverse necklace, −χ). `#print axioms`: [propext].

Lemma K itself is the Round 30 Lean theorem `ACResearch.Round30.BridgeLemmaKey.isConj_of_isConj_quotient`. Lemma E (the arch
decomposition) and the conjugacy theorem for free products are not formalised (proved on paper / external).

## 7. Assessment

- **What exact re-entry settles.** Inside torus families the closure is no longer a bounded BFS: every partner of length ≤ L is
  enumerated (Lemma E + Lemma K, proved; enumerator validated in §2), torus families are identified by key, and the frame coincidence test
  inside them is complete. This removes the obstruction named in Round 35 §7 ("what blocks closure is torus re-entry"): U₁₈ᵃ, V20b and F₃
  now close.
- **What it does not settle.** (i) Non-torus frozen families are still searched by a length-L BFS, which is not exact (the same phenomenon
  as in torus families: partners joined only through longer words are missed). (ii) Switches are cut at WL ≤ bwl, and the closures grow
  fast in bwl (§3): WL peaks are needed (Round 35 §4.1). (iii) The FAMOPEN pairs of §4 that no quotient separates are undecided.
  (iv) Classes with infinite stabilizer are skipped by the program's family test. The one met here (F₃, bwl 20) was decided by hand
  (§4.2: McCool stabilizer, A ≅ F₆ ⋊ ℤ, homology obstruction); larger closures will need this step automated.
  A closed closure therefore proves nothing about Ŝ(U) beyond the bounds; finiteness of Ŝ(U) still needs a bridge lemma (peak reduction,
  Round 35 Theorem R), which is open.
- **Regression.** The default mode is the Round 35 program. In exact mode the controls are unchanged. E562's two torus families have no
  partner shorter than 40 (§3.3), so for L < 40 exact re-entry changes E562's closure only through family recognition and the hub
  decisions made by key; at the regression bounds it is unchanged (§2). V22 grows (strict superset).

## 8. Files and reproduction

- `experiments/round36_torus_open.cpp`: the Round 35 program plus `--exacttorus` (exact torus re-entry, §1), `--torusfam P,Q,s,L[,budget]`
  (exact slice against the BFS ball, with the environment variables SAMPLES, CONNECTN, CONNECTSLACK), `--torusbrute P,Q,s,L` (brute force)
  and SEEDKEYS=1 (family key of each seed file). Without `--exacttorus` it is the Round 35 program. Build:
  `g++ -O2 -march=native -std=c++17 -o open36 experiments/round36_torus_open.cpp`. (The closure runs used the build of 03:30 UTC; the
  final source only adds the line "BFS ball by length" to the `--torusfam` validation output and the option `--fconnect W,a,b,L[,budget]`,
  a frozen-path search between two partners, used in §4.2.)
- `experiments/round36_torus_keycheck.py`: independent membership check (Ḡ normal form, necklace, χ) for sample lines.
- `experiments/round36_torus_summarize.py`: run summaries, closure status, torus families, reflection-class tables, growth table.
- `experiments/round36_torus_dcheck.py`: independent check that every reflection class lies in D.
- `experiments/round36_torus_famnew.py`: splits FAMOPEN cases into Round 35 cases and new cases, and writes the GAP case file.
- `experiments/round36_torus_runkeys.py`: compares the torus families enumerated in each run with the seed-family keys.
- `experiments/round36_torus_famstatus.py`: status of every distinct FAMOPEN case (Round 35 case / separated with permcheck / no
  separation / not processed) and the `UNDECIDED` list of §4.1.
- `experiments/round36_torus_w0_twist.py`: the decision of the class W₀ (§4.2): McCool level graph and Stab(W₀), the model A ≅ F₆ ⋊ ℤ
  with exact arithmetic, characteristic polynomial and cyclotomic test, the homology classes [v], [v₂], [c₀], the cross-pair homology test
  and the exact identity a₁x₀⁻³a₂ = 1, and the frame products g.
- `experiments/round36_torus_w0_sl2.sing`: the SL₂(ℂ) representations of G_{W₀} (§4.2).
- `experiments/round36_torus_f3stab.g`, `experiments/round36_torus_f3stab_pinch.g`: the coset-action tests of §4.2 (twists φ_k for
  |k| ≤ 60 over the 82 transitive actions of index ≤ 9; the check a₁ ≠ x₁³). Output: `results/round36_torus_f3stab.txt`.
- `experiments/round36_torus_quotsep.g`: copy of `round33_e977_quotsep.g` with 21 small targets, the small SL(2,q), S₅, S₆, PGL(2,q)
  moved forward (fast first pass; `FULLTARGETS`
  restores the full list of 40); same output format, so `round33_e977_permcheck.py` re-checks every separation.
- `results/round36_torus_validation.txt`, `results/round36_torus_regression.txt`, `results/round36_torus_closures.txt`,
  `results/round36_torus_famsep.txt`, `results/round36_torus_seeds.tar.gz` (the seed files that are not yet in the repository: E562 A/B,
  F₃ A/B (md5 98ce2843… as in Round 35), E977 A/B and the E977 cap-34 node file; the U₁₈ᵃ, V20a, V20b, V20c and V22 seeds are byte-identical
  to those in `results/round30_bridgelemma_seeds.tar.gz`),
  `results/round36_torus_endstates.txt.gz` (every T(2,·) end state, with its reflection, of the largest closed runs of each class).
- `lean/ACResearch/Round36/TorusEnum.lean`.

Closure command (scratch script `run.sh`; REF, WL and the seed files per class are listed in `results/round36_torus_closures.txt`):
```
nice -n 10 bash -c 'ulimit -v 3000000; ./open36 --exacttorus --ref REF --wl WL --bwl BWL --L L --budget 20000 --depth 60 --hub --hslack 4 \
  --hbudget 30000 --reenter --twl 40 --sig SIG --famtest $((L+4)) 100000 --famtestmax 5000 --famshow 200 --dumpclasses CLS SEED_f0 SEED_f1'
```
Separation of new FAMOPEN cases: `python3 experiments/round36_torus_famnew.py results/round35_closure_famsep.txt new.g RUN.txt`, then
`gap -q -o 2g -c 'CASEFILE := "new.g";' experiments/round33_e977_quotsep.g < /dev/null > sep.out` and
`python3 experiments/round33_e977_permcheck.py sep.out new.g` (independent permutation re-check of every separation).

## 9. Leads for Round 37

1. **Automate classes with infinite stabilizer, and push F₃ and V20b to larger bwl.** The program skips such classes in its family
   test. §4.2 decides the first one by a general method: McCool stabilizer; HNN splitting G_W = A ∗_{x₀ ~ x₁}; free-by-cyclic structure of
   A when both associated subgroups of its Moldavanskii splitting are the whole base; homology obstruction α^n_*[v] ≠ [v] when the Alexander
   polynomial has no cyclotomic factor; at most one twist per component pair. All steps are algorithmic, so the program can do them.
   Classes with infinite stabilizer appear at bwl 20 for F₃, and more will appear at larger bwl, where the closures grow ×5–6 per step.
2. **Prove base-family uniqueness.** In every exact closure, every torus state met lies in one of the two seed torus families, with a
   frame in the recorded D-coset (§3.3, computed). Conjecture: the AC class of each candidate meets exactly two torus families
   (x^{P₀}y², [s₀]) and (x^{P₁}y², [s₁]), up to frames in D. With Lemma K this is a statement about which s with χ(s) = ±1 and
   ⟨x, y | x^P y², s⟩ = 1 are AC-reachable. A proof would reduce the bridge lemma to non-torus bridges between two fixed torus families.
3. **Exact slices for non-torus families, and peak reduction in WL.** The only non-exact family search left is the length-L BFS in non-torus
   families, which misses partners joined only through longer words, as the torus BFS did (§2: 403,291 of 540,996 states). For frozen
   words with explicit conjugacy solutions (small cancellation; HNN/Magnus–Moldavanskii splittings as in §4.2), Lemma-E-type enumerations
   would make the closure exact in L. The closures grow slowly in L but ×5–6 per step of bwl (§3.2), so the missing statement is a WL
   peak-reduction lemma (Round 35 Theorem R). The undecided FAMOPEN pairs of §4 are the first test cases.
