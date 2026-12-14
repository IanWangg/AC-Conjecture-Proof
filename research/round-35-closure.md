# Round 35 — track `closure`: stabilisation, higher-cap seeding, cycle search, and a peak-reduction framework for the frozen-family graph

**No disproof is claimed.** Every closure below is a bounded computation. "Closed at bounds (wl, bwl, L)" means that the
closure has no unexplored node inside those bounds. It does not mean that Ŝ(U) is finite. §6 states the bridge lemma
that is still missing and proves the reduction from it.

Notation is as in Rounds 28–34: Ŝ(U) = μ({σ ∈ Aut F₂ : σU ~AC U}) ⊆ GL₂(ℤ). D is the order-12 group of the candidate. A *state* is a pair
(W, s): W is the frozen cyclic word, s the partner, and the state carries a frame F (frame(ψS) = frame(S)·μ(ψ)⁻¹, defined up to
left multiplication by Ŝ). Fam(W,[s]) = {(W, s') : s' ~ s^{±1} in G_W} (R30 Lemma D). WL is the Whitehead-minimal length. *bwl* bounds the WL of a
new frozen relator at a switch, *wl* bounds the WL of the start partners, and *L* bounds the length of the frozen words inside a family BFS.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | `experiments/round35_closure_open.cpp` extends the Round 34 open-end closure. It adds an exact incremental Whitehead canonicaliser (every stabiliser matrix is re-checked against its word), a WL prefilter, per-component bookkeeping (`--sig`), a cross-component family test (`--famtest`) and chain export (`--chains`, `--chaing`). Regression: identical results to Round 33 (V22) and Round 34 (E562 run Z; V22 at depth 20 against the Round 34 binary). | computed |
| 2 | All three positive controls are found again: E334 escape 1 (HUBESC, R = (6,5,−7,−6)); E977 seeded by its plain cap-34 closure (3 ESCAPE + 2 HUBESC, R = (13,24,−7,−13)); and the new family test on E334's two loop states (FAMESC, g = (7,6,−13,−11)). | computed |
| 3 | E334's depth-4 loop turned into an explicit AC certificate: 163 coordinator moves (3188 elementary), automorphism matrix [[−7,−6],[13,11]] ∉ D. Both coordinator verifiers pass. | computed + verified |
| 4 | **E562 stabilisation grid**, bwl ∈ {22,24,26,28} × L ∈ {26,…,34}, depth limit 40. Every closure closes, with no budget hit, no escape, no coincidence outside D, and no family-test triple with g ∉ D. Largest closed bounds: **bwl 28, L 34** (10,823 nodes, 3,733 classes, 3,877 T(2,·) end states, maximum depth 11) and **bwl 30, L 32** (59,734 nodes, 19,086 classes, 19,563 T(2,·) end states all with R ∈ D, maximum depth 20, 589.6 million family-test triples all with g ∈ D, 143 s). | computed |
| 5 | **No stabilisation in bwl, but the low layers stabilise.** At L 34 the closure has 26 / 108 / 715 / 3,733 classes at bwl 22/24/26/28, and 19,086 at bwl 30 (L 32): ×4–6 per +2. The classes of WL ≤ 26 are identical at bwl 28 and bwl 30 (L 32), and those of WL ≤ 23 are identical from bwl 26 on. **In L, each bwl saturates late.** bwl 22 is constant from L 26, bwl 24 from L 30, bwl 26 from L 30, and bwl 28 is still growing at L 34 (3,719 / 3,723 / 3,733 classes at L 30/32/34). | computed |
| 6 | **WL peaks are necessary, with small excess.** Raising bwl from b to b+2 adds classes of WL ≤ b: 1 for b = 22, 24 for b = 24, 42 for b = 26, 32 for b = 28 (L 32). The largest excess observed is 4 (a WL-24 class first found at bwl 28). Within frozen length 34 (32 for b = 28), each of them is reachable from the seeds only through a non-torus frozen relator of WL > b. So the monotonicity "WL ≤ b is reachable through WL ≤ b" fails in E562's data. | computed |
| 7 | **Frame rigidity in E562.** In every grid run each class lies in a single double coset D·F·μ(Stab W), and F μ(Stab W) F⁻¹ ⊆ D for every class. At bwl 28 this is 22.7 million (component pair, τ) triples. | computed |
| 8 | **Higher-cap seeding** (plain closures 2 and 4 caps above Round 30's, then the E977 control mode: L 28, bwl 26, depth 4, re-entry, hub): see §4. | computed |
| 9 | **Cross-family (cycle) test.** V22, V20a, V20b, U₁₈ᵃ and F₃ all have frozen relators that are met in two or more families with frames in different double cosets (E562 has none). The BFS coincidence test cannot see these cases. The family test (Lemma D across components) finds **0 connections**. **All 673 undecided cases of V22, V20a, V20b and U₁₈ᵃ are separated by finite quotients** (10 runs, including V22 caps 30/32). One U₁₈ᵃ case needed an index-9 coset action onto S₉. Each separation is re-checked by an independent permutation computation. **F₃: 76 undecided cases, of which 13 are separated, 3 are not separated by the list and 60 are unprocessed (GAP timeout). These 63 are open.** | computed / proved (separations) / open (F₃) |
| 10 | **Bridge-lemma framework (§6).** Proposition A gives a labelling criterion for Ŝ = D. Theorem R: a *local peak-reduction property* PR(c, c₀), plus an exhaustive and consistent closure of the region c ≤ c₀, implies Ŝ(U) = D. Its combinatorial core is Lean-checked (`ACResearch.Round35.ClosurePeak.peak_reduction`, `label_eq_of_peakReduction`). Data test: the simplest WL-led complexity fails relative to the program's seeds (row 6). The data is consistent with a peak reduction with additive slack ≤ 4. PR itself is open. | proved (A, R) / Lean (core) / computed (tests) / open (PR) |
| 11 | **Non-closing classes.** Without torus re-entry, V20b closes at depth 27 (Round 34 stopped at depth 20 with 19 new nodes). U₁₈ᵃ at a 5× budget still has 16 budget hits, all in one torus family, Fam(x⁹y², [·]). F₃ and V20b with re-entry do not finish in 300 s. In all three, what blocks closure is torus re-entry, not growth of non-torus frozen relators. A torus-family key from R30 Theorem T plus amalgam normal forms is proposed (§7). | computed |

## 1. The program and its exactness

`experiments/round35_closure_open.cpp` is a copy of `experiments/round34_openend_open.cpp` with these changes:

- **Canonicaliser.** The Whitehead level search keeps a matrix for every level word. The stabiliser matrix is formed before its word,
  the word is built only for new matrices, and every word is re-checked: `seq_mat(word) == matrix`, else the program aborts. Elements and
  order are the same as in Round 34, but stabiliser-heavy classes are much faster.
- **WL prefilter.** Greedy Whitehead reduction runs before the full canonicaliser at switches and seeds. Only states whose minimal length is above bwl (or wl)
  are discarded, so the decision is the same as before.
- **`--sig FILE`** writes the *signature* of a run: every component (class W, start partner, size, D-coset of the frame, and the
  double coset D·F·μ(Stab W)), every node (kind, depth, class, partner, coset, component, parent), and every T(2,·) end state
  (class | torus word, type, R). `experiments/round35_closure_sigcmp.py` compares signatures.
- **`--famtest Lc B`** is the cross-component family test (Lemma D across components, §5). For every class, every pair of its components (c₁, c₂)
  (including c₁ = c₂) and every τ in the explicit group μ(Stab W) (≤ 96 elements, each with a word), it forms g = F₂ μ(τ) F₁⁻¹. If
  g ∉ D, a bidirectional frozen BFS (cap Lc, budget B) looks for τ(s₁) ~ s₂^{±1} in G_W. A connection is an exact escape (FAMESC).
  Otherwise the triple is FAMOPEN, which means undecided. `--famshow N` prints up to N FAMOPEN lines.
- **`--famshow N`** was added after the E562 grid and the first higher-cap runs. Those runs used the binary built before this output-only option. Rebuilding from the final source reproduces them.
- **`--chains K`, `--chaing g`** dump, for coincidences (optionally only those with element g or g⁻¹), the two node chains with full
  automorphism sequences. `experiments/round35_closure_chaincert.py` turns a chain into an AC certificate (§3).

**Regression** (computed; `results/round35_closure_regression_controls.txt`):
- E562 run Z (depth 20, L 26) is identical to Round 34: 51 nodes (12/25/13/1), 26 classes, 40 BFS, 418 states, 28 end states.
- The Round 33 V22 mode is identical: 710 nodes, 457 classes, 491 BFS, 219 skips, 9,106 recorded states.
- V22 at depth 20 matches the Round 34 final binary `open34`. The two outputs differ only in the program name and timings: 2,742 nodes, 1,273 classes, 2,273 BFS, 1,349 end states.

## 2. Controls (decisive question 1)

All computed; `results/round35_closure_regression_controls.txt`.
- **E334 escape 1** (hub mode): 2 HUBESC with R = (6,5,−7,−6), 2.2 s.
- **E977** seeded by its plain cap-34 closure (2,118 start states, L 28, bwl 26, depth 4, re-entry, hub): 3 ESCAPE + 2 HUBESC with
  R = (13,24,−7,−13), 31,000 nodes, 48 s. As in Round 34, E977 is found only in this seeding mode.
- **Family-test control.** The two states of E334's escape-2 loop, (YxYxxYxYXyX, xYxxYYYYYYxYxyXyXy) and
  (yXyyXyxYY(xYY)⁵xyXyyX, XyyXyxYY(xYY)³xyXyyX), are two components of the class xxyxxYY. At L 19 and L 20 the family test (cap 24) connects them at
  distance 6 with g = (7,6,−13,−11) = −h₂ (FAMESC). At L 22 the two components merge and the BFS coincidence test reports g = (11,6,−13,−7)
  directly. So the family test sees a loop whose closing frozen run is longer than the BFS cap, which the plain coincidence test misses.

## 3. E334's loop as an explicit certificate (decisive question 2)

`experiments/round35_closure_chaincert.py` reads a CHAIN block. For each node it recomposes the automorphism (root → node) from the
printed sequences and asserts every printed word and frame. It obtains each frozen path with `open35 --connect` and checks every frozen
step by exhaustive search. It simulates every strict AC move on the actual pair. The output is path B, then a swap adjustment, then φ applied to the reversed path A.
φ = Δ_B⁻¹∘Δ_A is checked against the coincidence element. With `--prefix CERT` it prepends the replay of an existing certificate.

- Chains: `open35 --ref 1,0,0,1 --node 'YxYxxYxYXyX,xYxxYYYYYYxYxyXyXy,1,0,0,1' --wl 16 --bwl 18 --L 24 --budget 100000 --depth 4 --chains 3 --chaing 11,6,-13,-7`.
  This is the E334 o7 depth-4 run of Round 34 §3: 1,125 nodes, 645 classes, coincidences h₁ ×6,091 and (11,6,−13,−7) ×3.
- `certificates/round35_closure_e334_loop.json` (coordinator format) starts at E334 = (xxyXXyXXy, xxxxxYYYYYYYY). It is 34 moves of
  `certificates/round28_finiteness_e334_escape_2.json` to the loop root, 3 glue moves, the 89-move loop and φ(prefix⁻¹): 163 moves in total, peak total length 519.
  The automorphism matrix is **[[−7,−6],[13,11]] = h₂ ∉ D**. `_elem.json` is the same certificate in elementary moves (3,188 moves).
- `round24_coordinator_acverify.py`: `"ok": true`. `round24_coordinator_chirality_replay.py` (elementary file): `OK … matrix [[-7, -6], [13, 11]]`,
  failures 0. Chains 2 and 3 give 166- and 167-move certificates that also pass both verifiers (scratch, not kept).
- This checks the loop-to-certificate pipeline end to end. It re-proves E334's elimination by a route independent of Round 28's certificate, apart from the shared prefix.

## 4. Stabilisation and higher-cap seeding (decisive questions 1 and 2)

### 4.1 E562 grid (computed; `results/round35_closure_grid_e562.txt`)

Command: `open35 --ref E562REF --wl 22 --bwl b --L L --budget 20000 --depth 40 --hub --hslack 4 --hbudget 30000 --reenter --twl 40
--sig … --famtest L+4 100000 e562_A_c30.seeds e562_B_c29.seeds`. Here E562REF is the Round 33 frame list of D:
`-2,-1,3,1;-2,-1,3,2;-1,-1,0,1;-1,-1,3,2;-1,0,0,-1;-1,0,3,1;1,0,-3,-1;1,0,0,1;1,1,-3,-2;1,1,0,-1;2,1,-3,-2;2,1,-3,-1`.
The seeds are those of Round 34.

Each cell gives classes / nodes / T(2,·) end states / maximum depth. Every run is closed: no node at the depth limit and no budget hit. No run has an escape, a coincidence outside D, a HUBESC, or a family-test triple with g ∉ D.

| bwl \ L | 26 | 28 | 30 | 32 | 34 |
|---|---|---|---|---|---|
| 22 | 26 / 51 / 28 / 4 | same | same | same | same (5,867 states) |
| 24 | 107 / 273 / 116 / 6 | 107 / 273 / 116 / 6 | 108 / 275 / 117 / 6 | same | same (23,431 states) |
| 26 | 680 / 1,801 / 737 / 10 | 713 / 1,897 / 767 / 10 | 715 / 1,902 / 769 / 10 | same | same (94,763 states, 37 s) |
| 28 | (= bwl 26) | 3,623 / 10,398 / 3,768 / 12 | 3,719 / 10,779 / 3,863 / 11 | 3,723 / 10,794 / 3,867 / 11 | 3,733 / 10,823 / 3,877 / 11 (229,527 states, 101 s) |
| 30 | | | | **19,086 / 59,734 / 19,563 / 20** (348,283 states, 143 s) | not run |

Readings:
- The closure stops changing in L at L = 26 (bwl 22), L = 30 (bwl 24, bwl 26), and not yet by L = 34 (bwl 28). At L = 26, bwl 28 equals
  bwl 26: a frozen word of length ≤ L has WL ≤ L, so the effective switch bound is min(bwl, L).
- In bwl the closure grows by ×4–6 per +2 and does not stabilise. Classes by WL at L 34, bwl 28: 7:1, 9:1, 19:1, 20:3, 21:8,
  22:13, 23:52, 24:55, 25:233, 26:390, 27:1,040, 28:1,936.
- No class is lost when bounds grow. Common classes never change double coset. No class has more than one double coset (§5).
- **Peaks (row 6 of §0).** `experiments/round35_closure_peak.py` lists, for each pair of runs (b, b+2), the classes of WL ≤ b that
  are present only in the larger run. The smaller run is closed and exhaustive at its bounds: same seeds, same torus re-entry up to length 40, no budget hit. So such a class has no chain from the seeds whose non-torus frozen relators all have WL ≤ b and whose frozen words stay ≤ 34.
  The first example is xxxyxyxyXYXXXyyyxyXYYY (WL 22), reached by the chain 19 → 22 → **23** → 22. For b = 24, the 24 new classes have chain
  peaks 25–26. For b = 26, the 42 new classes have peaks 27 (19 classes) and 28 (23 classes).
- **bwl 30 (L 32).** Classes by WL: …, 26:390, 27:1,057, 28:1,941, 29:5,558, 30:9,773. Compared with bwl 28 at L 32, the new classes of WL ≤ 28 are 32 (WL 27: 17, WL 28: 15), with chain peaks 29 (17) and 30 (15). Every class of WL ≤ 26 is unchanged. Again no class is lost and no double coset changes.
  The minimum WL of a new class is 22, 23, 24, 27 for b = 22, 24, 26, 28, so the excess (bwl needed − WL) is at most 4 so far.

### 4.1b V20a, V22, V20c (computed; `results/round35_closure_grid_others.txt`)

Same command with the Round 34 run-A seeds (wl 21), depth limit 40, re-entry, hub and family test (cap L+4). Timeouts were 200–240 s.

| class | bwl | L | result |
|---|---|---|---|
| V20a | 22 | 28 | closes at depth 8: 1,823 nodes, 706 classes, 791 distinct end states (= Round 34 runL28) |
| V20a | 22 | 30 | closes at depth 8: 1,844 nodes, 716 classes, 801 distinct end states (= Round 34 runL30) |
| V20a | 22 | 32 | not finished in 200 s |
| V20a | 24 | 28 | **closes at depth 10**: 8,659 nodes, 3,182 classes, 3,385 distinct end states (new) |
| V22 | 22 | 28 | closes at depth 15: 3,287 nodes, 1,447 classes, 1,446 distinct end states (= Round 34 runL28) |
| V22 | 22 | 30 | not finished in 200 s (Round 34: not in 300 s) |
| V22 | 24 | 26 | **closes at depth 25**: 14,956 nodes, 6,302 classes, 6,243 distinct end states (new) |
| V20c | 22 | 28, 30 | not finished in 200 s (Round 34: not in 300 s) |

All finished runs have no escape, no coincidence outside D and no HUBESC. They reproduce the Round 34 L 28/L 30 closures exactly. Unlike E562, V20a and V22
**still change with L** at bwl 22 (V20a 691 → 706 → 716 classes at L 26/28/30; V22 1,273 → 1,447 at L 26/28). So the largest closed bounds are:
V20a (bwl 22, L 30) and (bwl 24, L 28); V22 (bwl 22, L 28) and (bwl 24, L 26); V20c (bwl 22, L 26) only (Round 34).
These plain closures already contain classes in two double cosets: V20a 12 (bwl 22) and 22 (bwl 24); V22 9 (bwl 22) and 28 (bwl 24). Round 34 never tested them.
Family tests: §5.

### 4.2 Higher-cap seeding (computed)

Mode: the Round 30 teleport seeds are closed with `r25orb --cap c --store c+2 --prodcap c+12` at c = Round 30's cap + 2 (and + 4),
exported with `round34_openend_ckpt2nodes.py`, then run with `open35 --nodes … --wl 40 --bwl 26 --L 28 --budget 20000 --depth 4 --reenter
--hub --hslack 4 --hbudget 30000 --sig …`. This is the mode in which the E977 control is found.

| class | cap | plain closure (stored / expanded, outside D) | start states | nodes | classes | T(2,·) end states (outside D) | coincidences outside D | HUBESC / HUBOPEN | time |
|---|---|---|---|---|---|---|---|---|---|
| V22 | 30 | 9,636 / 1,813, 0 | 3,626 | 117,461 | 45,194 | 55,735 (0) | 0 | 0 / 3 (the known PSL(2,25) cases) | 215 s |
| V22 | 32 | 76,421 / 14,325, 0 | 28,650 | 149,394 | 51,853 | 64,381 (0) | 0 | 0 / 3 (same) | 253 s |
| V20c | 30 | 12,091 / 2,219, 0 | 4,438 | not finished (stopped after 13 min with no progress line; Round 34 found V20c at L 28 too slow as well) | | | | | |
| E562 | 34 | 1,289 / 311, 0 | 622 | 2,234 (depth 4); **closes at depth 8** with depth limit 40: 2,262 | 732; 740 at depth 40 | 827; 835 (0) | 0 | 0 / 0 (804 torus-hub partners with R ∉ D, all separated exactly in Ḡ) | 2 s |
| E562 | 36 | 7,768 / 1,564, 0 | 3,128 | 4,621 (**closes at depth 3**) | 1,573 | 1,829 (0) | 0 | 0 / 0 (1,706 separated in Ḡ) | 4 s |
| V20a | 34 | 19,596 / 4,618, 0 | 9,236 | 46,493 | 14,619 | 17,034 (0) | 0 | 0 / 0 (8,461 separated in Ḡ) | 126 s |

All plain closures stay finite (group generated by D and the recovered matrices has size 12, no coincidence outside D). Full output is in
`results/round35_closure_hicap.txt`.
- **E562 (computed).** Seeding two and four caps higher closes, at depth 8 (cap 34) and depth 3 (cap 36), with no escape, no coincidence
  outside D, no HUBESC, and no family-test triple with g ∉ D (966,445 and 4,065,151 triples). Cap 34 ⊆ cap 36 (classes). The cap-36 closure contains all
  715 classes of the bwl-26 grid closure and 1,500 of the 3,733 classes at bwl 28. Its 73 extra classes are start classes of WL 28–29, allowed by wl 40.
  So the E977-mode seeding gives nothing new for E562 at caps 34 and 36.
- **V22 (caps 30, 32) and V20a (cap 34)** reach the depth limit 4, so these runs are bounded-depth runs (as in Round 34 run C), not
  closures. They find no escape, no coincidence outside D, and no HUBESC. The only HUBOPEN cases are V22's 3 known PSL(2,25)-separated hub cases. They are
  the runs in which the cross-family test finds work (§5).
- Not run: V20c cap 32 and V20a cap 36 (time). V20c cap 30 did not finish.

## 5. Cross-family test (cycle search beyond BFS-tree coincidences)

**Why it is needed (proved, R30 Lemma D).** The BFS coincidence test compares frames only when *the same state* is reached twice.
Suppose a class W is met in two different components (W, s₁) [frame F₁] and (W, s₂) [frame F₂], and τ ∈ Stab(W) (τ(W) ~ W^{±1}) satisfies
τ(s₁) ~ s₂^{±1} in G_W. Then (W, s₂) and τ(W, s₁) lie in one frozen family, and g = F₂ μ(τ) F₁⁻¹ ∈ Ŝ(U) (Lemma D(b)). If g ∉ D, Ŝ(U) is infinite.
Conversely, if every such τ(s₁) is separated from s₂^{±1} in G_W (for instance by a finite quotient), the pair gives no element of Ŝ.
This is the exact form of "a family met twice with frames in different D-cosets". It also covers the same-component case c₁ = c₂, where
τ ranges over stabiliser elements of W that preserve the family. That case is the vertex condition of §6.

**E562 (computed).** In all 20 grid runs, every class lies in exactly one double coset, and every (component pair, τ) triple has g ∈ D.
So F μ(Stab W) F⁻¹ ⊆ D for all 3,733 classes at bwl 28, L 34 (22,739,444 triples). No loop of this type can give an escape inside the explored region.

**V22 and V20a (computed + proved).** With higher-cap seeding (§4.2), V22 and V20a meet classes in two or more double cosets:
66 classes at V22 cap 30 (72 at cap 32), and 63 at V20a cap 34. These are mostly WL 23–25. Many pair a torus-type partner with a hub-type partner. For example, W = x⁷yxyx⁻⁷yx⁻¹y⁻²
has the partners x⁷yx⁻⁶y (a T(2,13) relator) and x⁷yx⁻⁶y⁻⁴ (the Round 34 hub H₆ of V22) in different double cosets. The family test
(cap L + 4, budget 100,000) gives:

| run | (component pair, τ) triples | with g ∉ D | FAMESC | FAMOPEN (distinct cases) | separated by a finite quotient (GAP) | independent permutation check |
|---|---|---|---|---|---|---|
| V22 cap 30 | 2,650,607,433 | 178 | 0 | 178 (178) | **178 / 178** | 178 True, 0 False |
| V20a cap 34 | 213,432,452 | 83 | 0 | 83 (82) | **82 / 82** | 82 True, 0 False |
| V20a bwl 22, L 28 / L 30 (plain closures) | 120,251 / 114,514 | 12 / 12 | 0 | 12 / 12 | **12 / 12** each | all True |
| V20a bwl 24, L 28 | 8,122,255 | 29 | 0 | 29 (29) | **29 / 29** | 29 True |
| V22 bwl 22, L 28 | 1,800,199 | 16 | 0 | 16 (16) | **16 / 16** | 16 True |
| V22 bwl 24, L 26 | 63,703,033 | 56 | 0 | 56 (40) | **40 / 40** | 40 True |
| V20b no re-entry, depth 60 | 9,239 | 57 | 0 | 57 (57) | **57 / 57** | 57 True |
| U₁₈ᵃ re-entry, depth 40 | 14,060 | 53 | 0 | 53 (53) | **52 / 53** by the list, the last one by an index-9 coset action (S₉; orders of u, v: 10 and 6) | 53 True |
| V22 cap 32 | 4,232,142,469 | 194 | 0 | 194 (194) | **194 / 194** | 194 True |
| F₃ no re-entry, depth 40 (= Round 34 run Z: 6,804 nodes, 3,838 classes) | 4,567 | 76 | 0 | 76 (76) | 13 separated, 3 not by the list, 60 not reached (600 s GAP timeout) | 13 True |

The elements g that would have arisen are reflections and their products. For V22: (1,−2,0,−1) ×92, (1,−2,−1,3) ×48, and others. For V20a: (1,0,6,−1) ×63, and others.
Any one of them together with D would generate an infinite group. The separating quotients are PSL(2,q) for q ≤ 32, A₅, A₇, PSL(3,3) and PSU(3,3)
(`experiments/round33_e977_quotsep.g`, unchanged, with the case files written by `experiments/round35_closure_famcases.py`). Each
separation is re-checked by `experiments/round33_e977_permcheck.py`, which recomputes W(a,b) = 1 for the printed permutations and the
conjugacy class of u by closure. Output: `results/round35_closure_famsep.txt`.
So **none of the 673 cross-family loop candidates of V22, V20a, V20b and U₁₈ᵃ gives an element of Ŝ** (proved for each case by its quotient). **F₃ is open:** 63 of its 76 cases are undecided. The three that resist the list pair two torus-type T(2,7) words. One example is W = x³yx⁻¹y⁻³xyx⁻³y², s₁ = x⁴y⁻¹x⁻³y⁻¹, s₂ = x⁴yx⁻³y. A connection there would eliminate F₃, and a separation is needed to keep it. This is the most urgent item for Round 36. The hardest case was U₁₈ᵃ's W = x³yx⁻²yx²y⁻¹x⁻³yxy⁻², s₁ = x³yx⁻²yxy⁻¹x²y⁻¹x⁻³y⁻¹, s₂ = x⁶yxyx⁻¹y⁻¹x³yx⁻¹y⁻¹, with g = (1,0,−9,1) of infinite order. Frozen BFS does not connect them up to cap 44. None of the 40 groups of the list separates them, but `experiments/round35_closure_lowindex.g` (coset actions of the subgroups of index ≤ 9) does.

*Convention check.* For τ ∈ Stab(W), τ(W, s₁) is AC-equivalent to (W, τ(s₁)) with frame F₁μ(τ)⁻¹, so a common family gives F₂ ∈ Ŝ·F₁μ(τ)⁻¹,
that is, g = F₂μ(τ)F₁⁻¹ ∈ Ŝ. The program uses the same `seq_mat` for frames and for μ(τ). The sign and frame conventions are validated by the E334 control (FAMESC with
the known element) and by the verified certificate of §3.

**Reading.** The cross-family test is exactly the "loop through a family met twice" of decisive question 2. In V22 and V20a it is
busy, while in E562 it is empty (frame rigidity). Every case met so far is separated by small quotients, the same pattern as the Round 34
hub cases.

## 6. Towards a bridge lemma: what would make a bounded closure complete

### 6.1 The frozen-family graph

Let 𝒜 be the AC class of U, and 𝒪 = Aut(F₂)·𝒜. Every state (r, s) lies in exactly two frozen families, Fam(r,[s]) (r frozen) and
Fam(s,[r]) (s frozen). An elementary move on s stays in the first; a move on r (or a conjugation or inversion of r) stays in the second.
Let Γ be the graph whose vertices are families and whose edges are states, each state joining its two families. Aut(F₂) acts on Γ, and 𝒜 is
one connected component (as a set of states). A path in Γ is exactly an AC path cut at its switches (R34 §1). Frames are constant on
families, because a family is AC-connected.

**Proposition A (proved).** Assume D ⊆ Ŝ(U). Then Ŝ(U) = D iff there is a labelling Φ of the families in 𝒪 by right cosets D·F
with (i) Φ(X₀) = D for the family X₀ of U, (ii) Φ(X) = Φ(Y) whenever X and Y share a state, and (iii) Φ(ψX) = Φ(X)·μ(ψ)⁻¹ for ψ ∈ Aut F₂.

*Proof.* (⇒) Take Φ = the frame. If Ŝ = D, frames are D-cosets, constant on families and equivariant. (⇐) Let σU ~AC U. Then
σX₀ and X₀ are joined by a path in Γ (𝒜 is connected), so Φ(σX₀) = Φ(X₀) = D by (ii). By (iii), Φ(σX₀) = D·μ(σ)⁻¹. Hence μ(σ) ∈ D. ∎

In Γ̄ = Γ/Aut, condition (iii) at a vertex X = Fam(W,[s]) requires the **vertex condition** F μ(τ) F⁻¹ ∈ D for every τ in the stabiliser
{τ : τ(W) ~ W^{±1}, τ(s) ~ s^{±1} in G_W}. Condition (ii) around closed walks requires the **cycle condition**: every closed walk of Γ̄ at X₀ lifts to a path
from X₀ to σX₀ with μ(σ) ∈ D. The closure checks both conditions on a finite subgraph. The BFS coincidence test checks cycle conditions
through shared states. The family test (§5) checks the vertex condition and the cross-family cycles. R28 Theorem 1.1 adds that, once the
torus layers are closed, only cycles through T(2,·) end states matter (hidden reflections).

### 6.2 Theorem R (reduction to a local peak-reduction property)

Let Γ⁺ be the incidence graph of Γ. Its vertices are the families and the states, and each family is adjacent to its states, so a path
in Γ⁺ is an AC path cut at its switches. Let c be an Aut-invariant complexity on the vertices of Γ⁺ with values in ℕ, and let c₀ be such that the
region K = {c ≤ c₀} is finite modulo Aut.

- **PR(c, c₀)** (local peak reduction). Let x be a vertex with c(x) > c₀, y₁ a neighbour with c(y₁) < c(x), and y₂ a neighbour with
  c(y₂) ≤ c(x). Then there is a path in Γ⁺ from y₁ to some z with c(z) < c(x), all of whose vertices have complexity < c(x), and such that z = y₂ or z is
  adjacent to y₂. This uses the *same* vertices of Γ⁺, not only the same Aut-orbits.
- **Closure(K)** (computable). A finite computation lists K modulo Aut with frames: every family and state of complexity ≤ c₀
  reachable from X₀ inside K, all edges between them, and the stabiliser of each family of K. It finds every vertex condition and every cycle
  condition of §6.1 satisfied mod D. Equivalently, the equivariant lift Φ of its frame labelling to K ⊆ Γ⁺ is constant along the
  edges of K.

**Lean.** `ACResearch.Round35.ClosurePeak.peak_reduction` (`lean/ACResearch/Round35/ClosurePeak.lean`) proves, for any relation
and any ℕ-valued complexity: under PR(c, c₀), two vertices of complexity ≤ c₀ that are joined by a path are joined by a path inside
c ≤ c₀. `label_eq_of_peakReduction` proves: a labelling that is constant along the edges of the region c ≤ c₀ takes equal values at any two
such vertices joined by a path. `#print axioms` gives propext, Classical.choice and Quot.sound only. There is no sorry and no native_decide.

**Theorem R (proved; the combinatorial step is Lean-checked; conditional on PR).** PR(c, c₀) and Closure(K) imply Ŝ(U) = D.

*Proof.* Choose c₀ ≥ c(X₀). Let σU ~AC U. X₀ and σX₀ both have complexity ≤ c₀, since c is Aut-invariant, and they are joined in Γ⁺ because 𝒜 is
connected. By `label_eq_of_peakReduction`, applied to the lift Φ of the closure's labelling (constant along the edges of K by
Closure(K); extended arbitrarily outside K, which the lemma never uses), Φ(σX₀) = Φ(X₀) = D. Φ is equivariant (it is lifted from K/Aut by Φ(ψX) = Φ(X)μ(ψ)⁻¹), and it is well defined on K because
the vertex conditions hold. So Φ(σX₀) = D·μ(σ)⁻¹. Hence μ(σ) ∈ D. ∎

Theorem R is the precise sense in which a bounded closure can be complete. The open-end closure at (bwl, L) computes Closure(K) for
K = {families with WL(W) ≤ bwl; states with frozen word ≤ L}, provided there are no budget hits, the depth is not binding, and the stabiliser lists are complete
(the family test checks the vertex condition only for the stabiliser elements it lists. The canonicaliser computes μ(Stab W) from the loops of the Whitehead level set of W, McCool-style. Its completeness for the program's generator set is assumed here, not re-proved). The missing
piece is PR for a complexity whose low region is such a K.

*Caveat (implementation).* K must be Aut-invariant. With c(W, s) = min over τ ∈ Stab(W) of |τ(s)| it is, but the program's frozen balls use one canonical frame per class. A literal Closure(K) therefore also needs the balls of the Stab(W)-images of each start partner. Today these are reached only through the family test's τ-images. This is a finite, mechanical extension.

### 6.3 Tests of PR on E562's data (computed)

- **The simplest candidate fails (relative to the program's seeds).** Take c = WL of the non-torus frozen relator, with low region the program's K(b, 34): seeds, torus re-entry up to length 40, frozen words ≤ 34. The proof of Theorem R shows that PR(c, b) would make every family of K(b, 34) reachable from the seeds also reachable inside K(b, 34). The grid refutes this for b = 22, 24 and 26 (§4.1): some families of WL ≤ b are reached only through WL b+1 or b+2. A complexity for which PR holds must therefore rank these peaks below the new low classes, or allow frozen words longer than 34. This is the "long partner" phenomenon: the frozen relator is fixed in a family, but the switch to a short new relator passes through a family of larger WL.
- **Bounded excess (conjectured from 4 steps).** In every step b → b+2 (b = 22, 24, 26, 28) the new low classes have WL ≥ b − 2, and the excess (bwl needed − WL of the class) is ≤ 4. A *peak reduction with additive slack*, "every family of WL ≤ w reachable at all is reachable through WL ≤ w + 4", is consistent with all data (open). On its own it would not make a closure complete. Theorem R needs a complexity with exact PR, and slack-PR only says that the closure at bwl b + 4 contains every family of WL ≤ b. That suffices only if, in addition, the frames (or R) of the families above every bound are forced by those below.
- **The L-direction behaves better.** For fixed bwl the closure stops changing at L ≈ bwl + 4 … bwl + 6 (bwl 22, 24, 26). bwl 28 is not yet stable at L 34.
  This is consistent with a statement "switches to WL ≤ b need frozen words ≤ b + O(1)" (conjectured from 3 bounds, open).
- **The family graph is not finite at any tried bound.** The class count grows geometrically with bwl (26 → 108 → 715 → 3,733), so Γ̄
  restricted to E562's class has no visible finite core (heuristic). A proof must therefore be a reduction like PR, not an enumeration.
- **What holds everywhere in the data:** the vertex condition (frame rigidity, §5), and D-consistency of all cycles found.
- **External caution.** For general balanced presentations of the trivial group, AC paths can need very large intermediate lengths
  (Bridson, "The complexity of balanced presentations and the Andrews–Curtis conjecture", 2015; Lishak 2017; cited, not re-checked here). So no
  length-based PR can hold uniformly over all presentations. PR would have to use the special structure of U's class.

### 6.4 What remains (open)

1. A complexity c and a proof of PR(c, c₀) for E562 (or any candidate). Natural attempts are (WL(W), minimal partner length in a Whitehead-reduced frame),
   a two-sided version using both relators' WL, or a peak reduction inside G_W for the frozen-family moves (Dehn or small-cancellation
   arguments do not apply directly: E562's relators are far from C′(1/6), since x⁴ already contains the piece x³).
2. The vertex condition outside the explored region. Frame rigidity F μ(Stab W) F⁻¹ ⊆ D holds for all 3,733 explored classes. An
   intrinsic reason (for instance a frame invariant read off W, as in R28 Prop. 1.4(a)) would remove the stabiliser part of the problem.
3. The cross-family cycles (§5). Every FAMOPEN case needs an exact decision in G_W. All 673 cases of V22, V20a, V20b and U₁₈ᵃ are separated. F₃ has 63 undecided cases, and any larger run will produce new ones.
4. *Remark (proved from Lemma D; external context).* Deciding the edges and vertex stabilisers of Γ is exactly the conjugacy problem, up to inversion, in the one-relator groups G_W. W is never a proper power here: for a balanced presentation of the trivial group, ab(W) is a primitive row. So G_W is torsion-free, and the conjugacy problem for torsion-free one-relator groups is open in general (see e.g. the survey by Baumslag, Fine and Rosenberger, *One-relator groups: an overview*, 2019; cited, not re-checked). A bridge lemma must therefore either use the special shape of the frozen relators met (for instance torus-like words x^a y x^b y^c), or avoid deciding the families. Theorem R needs only the closure's finitely many decisions plus PR.

## 7. Non-closing classes (decisive question 4)

All computed; `results/round35_closure_nonclosing.txt`.

| class | run | result | what blocks closure |
|---|---|---|---|
| V20b | no re-entry, wl 21, bwl 22, L 26, depth limit 60 | **closes at depth 27**: 11,976 nodes, 7,413 classes, 7,666 T(2,·) end states all with R ∈ D, no coincidence outside D, no budget hit, 36 s | depth only. The deepest chain is a 27-step corridor of classes of WL 21–22 with partners of length 19–25, alternating WL 21/22 (period 4 for 18 steps). Frozen relators do not grow. |
| V20b | with re-entry (twl 30), depth 60 | not finished in 300 s | torus re-entry (Round 34: re-entered torus families hit the BFS budget) |
| U₁₈ᵃ | re-entry, budget 100,000 (×5), depth 40 | closes at depth 12 except for 16 budget hits (Round 34: 19 at budget 20,000). R ∈ D for all 2,086 end states, 243 s | **all 16 budget hits are one torus family**, Fam(x⁹y², [x³y⁻¹x³y⁻¹xyx⁻³yxy]), re-entered 16 times. Its frozen ball at L 26 has more than 10⁵ states. |
| F₃ | with re-entry, depth 40 | not finished in 300 s | torus re-entry (F₃ closes without re-entry at depth 6, Round 34) |

So **none of the three is blocked by growth of non-torus frozen relators.** Each is blocked by torus re-entry, and V20b also by the depth limit 20 of Round 34.
For U₁₈ᵃ this is now pinned to a single family, whose frozen relator is the torus word x⁹y² (a T(2,9) relator).

**Proposed change of key for torus families (design, not implemented).** A BFS inside a torus family is unnecessary in principle: by
R30 Theorem T, the states of the Aut-orbit of a torus family are exactly the pairs with the right key, whatever the frozen path length.
Switching out of a torus family to a non-torus relator s' of WL ≤ bwl then means: s' ~ s^{±1} in G = ⟨x, y | x^P y^Q⟩ = ⟨x⟩ ∗_{x^P = y^{−Q}} ⟨y⟩. In an
amalgamated free product this can be decided and enumerated with cyclically reduced normal forms (conjugacy theorem for free
products with amalgamation; external, standard). Replacing the torus BFS by this enumeration would remove the budget problem for U₁₈ᵃ, V20b and F₃.
U₁₈ᵃ also has 21 classes in two or more double cosets, and V20b's no-re-entry closure has 28. Their family tests give 53 and 57 undecided triples, all separated (§5).

## 8. Bounds not reached

- E562: bwl 30 at L ≥ 34; bwl ≥ 32; L ≥ 36 for bwl 28; the family test cap beyond L + 4.
- V20a: L ≥ 32 at bwl 22, bwl ≥ 26. V22: L ≥ 30 at bwl 22, bwl ≥ 26. V20c: L ≥ 28 (200 s timeouts here, 300 s in Round 34).
- Higher-cap seeding: V20c cap 32 and V20a cap 36 were not run (time).
- V20b with torus re-entry; U₁₈ᵃ without budget hits.

## 9. Files

- `experiments/round35_closure_open.cpp`: the program (§1).
- `experiments/round35_closure_chaincert.py`: chain → AC certificate (§3).
- `experiments/round35_closure_sigcmp.py`, `round35_closure_peak.py`, `round35_closure_multidc.py`: signature analysis (§4, §5).
- `experiments/round35_closure_famcases.py`: FAMOPEN lines → GAP case file for `experiments/round33_e977_quotsep.g` (§5).
- `experiments/round35_closure_lowindex.g`: separation by coset actions of low-index subgroups, plus larger PSL(2,q) (§5).
- `lean/ACResearch/Round35/ClosurePeak.lean`: abstract peak reduction (§6.2).
- `certificates/round35_closure_e334_loop.json`, `certificates/round35_closure_e334_loop_elem.json` (§3).
- `results/round35_closure_regression_controls.txt`, `results/round35_closure_grid_e562.txt`, `results/round35_closure_grid_others.txt`,
  `results/round35_closure_hicap.txt`, `results/round35_closure_famsep.txt`, `results/round35_closure_nonclosing.txt`.

## 10. Leads for Round 36

1. **Exact torus-family re-entry (§7).** Replace the BFS inside torus families by R30 Theorem T plus the conjugacy theorem for
   ⟨x⟩ ∗_{x^P = y^{−Q}} ⟨y⟩, enumerating the non-torus partners of WL ≤ bwl in a torus family's conjugacy class. This removes the only
   obstruction found for U₁₈ᵃ (one family, Fam(x⁹y², ·)), V20b and F₃. It probably also removes the slowness of V20c at L ≥ 28 and of V22 at L 30.
2. **A peak-reduction statement for E562 (§6).** The reduction (Theorem R, Lean core) is in place. What is missing is a complexity c with PR(c, c₀).
   The grid's peak data is a ready test bed: 67 classes whose only chains have WL peaks 1–3 above them, chains in
   `results/round35_closure_grid_e562.txt`. A first target is a restricted PR for frozen relators of the torus-like shapes that dominate
   the corridors (x^a y x^b y^c …), and an intrinsic proof of E562's frame rigidity F μ(Stab W) F⁻¹ ⊆ D.
0. **Decide F₃'s 63 open cross-family cases (§5)**, with frozen BFS at larger caps, low-index coset actions, and quotients beyond PSL(2,q). A connection eliminates F₃. Each case is listed in `results/round35_closure_famsep.txt`, Part 3.
3. **Make the cross-family test standard and decide its cases intrinsically (§5).** 673 cases fall to small quotients, one of which needed an index-9 coset action. A uniform separation argument for the recurring pairs (torus partner vs hub partner of one W, e.g.
   x⁷yx⁻⁶y vs x⁷yx⁻⁶y⁻⁴ in V22) would close the cycle condition for those families at every bound. Larger runs (E562 bwl 30, V22 cap 32)
   need the test as a routine step.
