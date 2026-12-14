# Round 42 — track `exact`: V20b bwl 27 L 27 — post-BFS checks certified, 2 P3 components found non-exact, 1 % of the BFS checks missing; ladders attain excess 2m; Proposition E0 certificates without balls

**No disproof is claimed.** Nothing here is a counterexample to Andrews–Curtis. V20b bwl 27 L 27 is **not yet a certified closure**:
the family test and its consequences are certified (every end state in the local group D, \|D\| = 12; no connected family escape,
FAMESC 0; a separation certificate for all 2,432 FAMOPEN cases; HUBOPEN covered by Lean; INFSTAB decided), but two gaps remain: the
frame-coincidence checks of the last 23,992 BFS nodes (1.0 %) did not fit into this round's 90-minute limit, and the new ball-free DR
certification shows that 2 P3 components miss a Dehn-reduced partner of length ≤ 27 that is joined to them only at cap 28, so the
closure at L = 27 is not exact there. Finite searches are never a disproof.

Labels: **proved** (proof written here), **computed** (reproduction command in §4 plus an independent second check), **Lean**
(theorem name), **external**, **open**, **conjectured**, **heuristic**.
Groups used: PSL(2,p) ("P p"), SL(2,p) ("S p"), GL(2,p) ("G p") as 2×2 matrices over F_p (`round36_coord_sepsearch.c` / its batched
copy); transitive permutation representations of degree ≤ 8 (`round33_bridge4_lowindex.cpp`); no GAP.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Two-phase closure engine.** `round42_exact_open.cpp --famfromsig SIG CLS` runs the family test and the INFSTAB output of Round 40's program from a finished signature and class dump, without the BFS. Using coset representatives r = dF in place of the frames F changes g = F₂ μ(τ) F₁⁻¹ into d₂ g d₁⁻¹, so g ∈ D is decided identically (§1.1). Validation on two Round 39 closures: V22 bwl 24 L 28 and V20b bwl 26 L 26 give the same numbers (11,562 / 269,358 classes; 14,129 / 2,286,786 triples; 53 / 1,424 FAMOPEN, 0 FAMESC) and the **same FAMOPEN cases in the same order** as the one-pass runs. | computed |
| 2 | **V20b bwl 27 L 27, family test** (phase 2 on Round 41's signature, md5 d84f9bb7… rechecked): 1,327,794 classes, 7,140,683 (component pair, τ) triples, 2,432 with g ∉ D: **FAMESC 0, FAMOPEN 2,432**, skipped 0; one class with infinite stabiliser (INFSTAB); 112 s, 727 MB (the one-pass run had died at 3 GB). | computed |
| 3 | **Separation certificate for all 2,432 FAMOPEN cases** (`certificates/round42_exact_v20b27_sep.txt`): 57 FTHREE, 2,372 MAT (PSL/SL/GL(2,p), p ≤ 41), 3 PERM (degree 8), **undecided 0**; `round36_coord_sepcheck.py`: ALL OK; independent re-check `round42_exact_sepcheck2.py` (GL-conjugacy invariants, explicit SL(2,p) conjugator search, permutation cycle types): ALL OK. | computed (certificate) |
| 4 | **The INFSTAB class** W = xxxyXYxyxYxyxYXXyXYXyXYXyXY (\|W\| = 27, Stab ⊇ ⟨[[1,1],[0,1]]⟩, free-by-cyclic, Alexander polynomial without cyclotomic factors) is **decided: no τ gives g outside D** (3 solutions, all g = I); `round37_exact_infstab_check.py`: ALL CHECKS PASSED; the solution of the pair (0,1) is realised by a connecting path of length 3. | computed |
| 5 | **Phase 1 (BFS) rerun with line-buffered output** — the same computation as Round 41 (3,082 progress checkpoints identical), stopped by the 90-minute limit after node 2,342,499: **99.0 % of the nodes processed** (all 2,334,780 of depth ≤ 10, 7,720 of the 11,547 of depth 11), under load 4–7 about 4.6 % slower than Round 41 (5,398 s vs 5,161 s at that node). Output of the processed nodes: 3 HUBOPEN (node 1528), **no COINCIDENCE, ESCAPE, HUBESC or HUBSEP**. Missing: the frame-coincidence checks of the remaining 23,992 nodes (depth 11–33) and the post-BFS summary counts; an output-size bound on Round 41's lost 4,096-byte stdout buffer leaves room for **at most one** event line of those nodes (indirect). | computed |
| 6 | **HUBOPEN list complete: 3 lines, all covered by Lean.** The rerun found 3 HUBOPEN lines (node 1528: W = x⁶yx⁻⁵y⁻⁴, s = xy⁻¹xy⁻⁶; Lemma H, k = 5) and no HUBESC / HUBSEP; the new `--hubtail` analysis of the signature (validated on bwl 26: same hub classes and the same nodes with R ∉ D as the one-pass run) shows that no node outside the rerun's range has a Lemma-S partner with R ∉ D, so no further hub test exists. | Lean `ACResearch.Round35.FamilyHub.hub_sep` + computed |
| 7 | **DR certification without balls** (Proposition E0 + Theorem DR (b)): all 808,468 distinct P3 pairs (W, s) of the bwl 27 signature: \|DR(s)\| = 1 for 808,037 (certified for every L), = 2 for 430, = 3 for 1; no brick-wall partner. Least joining caps of the 432 partner pairs of the others (`--mincap`; Python mincheck agrees 432/432): K ≤ 27 for 430, but **K = 28 > L for 2 pairs**: in 2 P3 classes a Dehn-reduced partner v of length ≤ 27 is joined to s only through words of length 28, and the class has no other component in the closure, so **the bwl 27 L 27 closure misses these partners** (and everything they would spawn). | proved + computed |
| 8 | **"Excess ≤ 2m − 1 for ladders" is false; 2m is attained.** On 1,814 two-column balanced ladders (1,525 pairs, 244 random P3 classes, \|W\| = 18–26) the least joining cap is **exactly max(\|u\|, \|v\|) + \|f₀\| + \|f₁\|** in every case (C++ undirected balls; the independent Python search agrees 1,814/1,814); 32 lines (24 pairs, 15 classes) have excess **2m**, e.g. W = YXYYYxxYYXYXXyxYXX (m = 3, P₃ = 8 < 9), u = XXyxYXyyXXyy, v = yXXyyyXyxYXX: v ∉ B₁₇(u) = {u}, v ∈ B₁₈(u) (excess 6 = 2m; rechecked by a from-scratch 30-line search). Theorem 3's ladder bound 2m is therefore sharp. | computed (+ independent check) |
| 9 | **Proposition L′ (when 2m − 1 suffices).** For a ladder (or bead) between Dehn-reduced partners u, v with sides of length ≤ m, peeling from the *first* maximiser of the prefix sums of x_i = \|c_i\| − \|a_i\| keeps every stage within max(\|u\|, \|v\|) + 2m − 1 unless \|u\| = \|v\| and the prefix-sum maximum is attained at two cut positions both carrying sides of length exactly m; all 24 excess-2m pairs are of this exceptional kind (\|u\| = \|v\|, two cuts with sides of length m). | proved; combinatorial core Lean `ACResearch.Round42.ExactLadder.strict_cycle_lemma`, `strict_cycle_pos`, `strict_cycle_unique`, `ladder_excess_strict` |
| 10 | **Brick walls: no size bound at the closures' \|W\|.** A brick wall needs 2P₄ ≥ \|W\|; this holds for 740,611 of the 808,239 P3 classes of V20b bwl 27 (91.6 %), 96.7–99.9 % of the P3 classes of V20b bwl 25/26, V22 and F₃, and 86.5 % of E562. So no class-level size bound excludes brick walls there; Theorem 3's brick term 2P₄ + 2m − \|W\| ≤ 2m − 1 iff 2P₄ < \|W\|. What excludes them in the closures is the per-pair enumeration (Brick(u) is part of DR(s)): none of the 808,468 P3 pairs of bwl 27 has a brick-wall partner (§1.6). | computed (census); per-pair: proved (Thm DR) + computed |
| 11 | **Theorem DR beyond P3 (C(7) ∖ P3): no theorem.** Validation of the one-layer enumeration against undirected balls of cap max(L, \|s\|) + 2m on 360 random C(7) ∖ P3 lines (V20b bwl 26: 60, bwl 27: 300; caps 34–47): the Dehn-reduced ball words of length ≤ L equal the enumerated words on all 360 lines (0 mismatches either way), and every Dehn reduction u is 3-reduced. The caps used are not proved to be large enough, so this is evidence only. | heuristic; the theorem is open |

## 1. Question 1: V20b bwl 27 as a certified closure

### 1.1 Why two phases, and why the split is exact (proved + computed)

Round 41's one-pass run (`round40_exact_open.cpp`) finished the BFS of V20b bwl 27 L 27 (2,366,492 nodes, 87 min, about 2.25 GB) and
wrote its signature (521 MB) and class dump (45 MB), then died with `std::bad_alloc` in the family test; its stdout was fully buffered,
so the per-node lines (ESCAPE, COINCIDENCE, HUBOPEN, …) and the summaries were lost.

The family test needs only: the classes in creation order (class dump), for every component its class, start node, size and
budget flag (C lines), and for every node its state s, the D-coset of its frame, depth and kind (N lines). `round42_exact_open.cpp`
(a copy of Round 41's program) adds `--famfromsig SIG CLS`: it reads these, rebuilds every class exactly as `get_class` does
(`wcanon`, stabiliser elements conjugated into the canonical frame and checked), recomputes Stab(W) (≤ 96 elements, uncached, so memory
stays bounded), sorts the components of each class as the BFS created them, and runs the *same* triple loop as the one-pass program:
for components c₁, c₂ of a class and τ ∈ Stab(W) with τ(s₁) in the family of s₂, it forms g = F₂ μ(τ) F₁⁻¹ and, if g ∉ D, runs the
same undirected `frozen_connect` at cap `--famtest` (FAMESC if connected, FAMOPEN otherwise); a class with infinite or large stabiliser
is written as an INFSTAB block. The only difference: the signature stores the canonical representative r = dF of the coset DF, not F.
With rᵢ = dᵢFᵢ (dᵢ ∈ D), r₂ μ(τ) r₁⁻¹ = d₂ g d₁⁻¹, which lies in D iff g does; so the set of triples with g ∉ D, and every connection
search (which depends only on the words), is unchanged. *Validation* (computed): phase 2 on the Round 39 signatures of V22 bwl 24 L 28
and V20b bwl 26 L 26 reproduces the one-pass counts of `results/round39_undirected_runs.txt` (Part 9 for bwl 26: 269,358 classes,
2,286,786 triples, 1,424 FAMOPEN, 0 FAMESC) and the FAMOPEN cases (W, s₁, τ, τ(s₁), s₂) line by line in the same order (only the printed
g differs, by elements of D).

### 1.2 Phase 2 on bwl 27 (computed)

Input: Round 41's signature and class dump (md5 d84f9bb771bb5921625499e8e897f36b, 8b35f18687be25a2cf8d950ff5f5c9c3, as recorded in
`results/round41_exact_runs.txt`). Command (step `p2` of `experiments/round42_exact_runs.sh`):
`open42 --exacttorus --ref '1,3,0,-1;-1,0,1,1;-1,0,0,-1' --wl 21 --bwl 27 --L 27 --famtest 31 100000 --famtestmax 20000 --famshow 100000
--infstab inf.txt --symbfs --symconnect --famfromsig SIG CLS`. Output: components 1,574,991, nodes 2,366,492, end states 1,318,360,
classes 1,327,794; triples 7,140,683; g ∉ D: 2,432, **all not connected at cap 31 (FAMOPEN 2,432, FAMESC 0)**; torus classes separated
exactly 0; 612 classes with \|Stab(W)\| > 1; one INFSTAB class; 112 s, peak RSS 727 MB.

### 1.3 Separation of the 2,432 FAMOPEN cases (computed, certificate)

Pipeline of Round 37 (`round37_exact_sep.py` cases / reuse / perm / assemble): 2,432 distinct cases; 57 are F₃-type (FTHREE lines,
covered by Round 36's checked list), 488 reuse earlier MAT/PERM certificates (486 MAT, 2 PERM; the bwl 26 cases), 1,887 new cases
(717 distinct W). The new cases were run through `round42_exact_sepbatch.c`, a batched copy of `round36_coord_sepsearch.c`
(same groups, same search order, same output; the solutions (a, b) with W(a, b) = ±I are enumerated once per (W, group) instead of
once per case). *Equality with the original (computed)*: on Round 39's 526 bwl 26 cases the output of `round42_exact_sepbatch.c` is byte-identical to that of `round36_coord_sepsearch.c` (`cmp`: IDENTICAL; 1 min). Result: 1,886 separated (G5 933,
P11 275, S5 254, P7 96, P5 89, G7 61, G11 42, G13 40, P13 18, P17 16, S7 14, P19/P23/P29 9 each, S11 8, P37 6, P31 5, P41 2), 1 not found
(W = xxxxxyXyxyXXXyXYYYYXyyyyxYY), separated by a transitive permutation representation of degree 8
(a ↦ (0,2,4,1,6,5,3,7), b ↦ (1,0,5,6,2,7,4,3) as images of 0..7). The assembled certificate has 57 FTHREE + 2,372 MAT + 3 PERM lines,
undecided 0. Checks: `python3 experiments/round36_coord_sepcheck.py certificates/round42_exact_v20b27_sep.txt` → 57 FTHREE OK,
2372 MAT OK, 3 PERM OK, ALL OK; `python3 experiments/round42_exact_sepcheck2.py` (written this round, shares no code with the former:
for MAT it checks W(a, b) ∈ {I, −I} as required, and non-conjugacy of s(a, b) and t(a, b)^{±1} by GL(2,p) invariants (trace,
determinant, scalar) or, where these agree, by an explicit search over SL(2,p) conjugators (PSL: up to sign); for PERM, W ↦ id and
different cycle types) → MAT OK 2,372 (2,351 by invariants, 21 by the SL search), PERM OK 3, ALL OK.

A FAMOPEN case is a pair of states (W, s) whose frames differ by g ∉ D; a separation shows s ≁ t^{±1} in G_W, so the two families are
different conjugacy classes and the coincidence g cannot be realised by an AC path through these states. No case is an escape, so
nothing has to pass `round24_coordinator_acverify.py` / `round24_coordinator_chirality_replay.py` (those check escapes, of which there
are none).

### 1.4 The INFSTAB class (computed)

`round37_exact_infstab_pipeline.sh` on the INFSTAB block: W = xxxyXYxyxYxyxYXXyXYXyXYXyXY (WL 27, 2 components, McCool generators
[[1,1],[0,1]], [[1,−1],[0,1]]), A = ⟨x₀, x₁ \| W″⟩ free-by-cyclic (M = 9), Alexander polynomial −t⁹ + t⁸ − t⁷ + t⁵ + t² − t + 1 with no
cyclotomic factor, so K(s₀) = K(s₁) = {0} by the Alexander obstruction; exactly 3 solutions (pairs (0,0), (0,1), (1,1)), each with
g = I ∈ D: **DECIDED, no element outside D**. `round37_exact_infstab_check.py` (independent recomputation of the characteristic
polynomial and the obstructions): ALL CHECKS PASSED. The (0,1) solution (τ = φ₋₅) is realised by an explicit path of length 3 (fpaths).

### 1.5 Phase 1: the BFS rerun with line-buffered output (computed)

The per-node lines of the BFS (COINCIDENCE, ESCAPE, HUBOPEN, HUBESC, HUBSEP) are printed while the BFS runs, so they need the BFS.
Step `p1` reruns Round 41's command (same source, md5 713d2ff4…, same options) with `stdbuf -oL` (every line written at once) and
without `--famtest` / `--infstab` (now phase 2), under the usual limits (`nice -n 10`, `ulimit -v 3000000`, 90 minutes).

*Determinism (computed).* The rerun's progress lines `# node i / queue length` agree with Round 41's at every common checkpoint
(3,082 of them, the last at node 2,342,500), and so does its one diagnostic line (`# slow node 157787 …`): the BFS is the same computation, node by node.

*Coverage (computed).* The rerun was stopped by `timeout 5400` at 5,398 s, after node 2,342,499 (last progress line
`# node 2342500 / 2351335, 5398s`): 2,342,500 of the 2,366,492 nodes (99.0 %) were processed, namely all 2,334,780 nodes of depth ≤ 10
and 7,720 of the 11,547 nodes of depth 11. Round 41 had reached the same node after 5,161 s and finished the BFS after about 5,220 s;
under this round's load (4–7, four other tracks) the same computation ran 4.6 % slower and needed about one more minute than the limit.

*Output of the processed nodes (computed).* After the seeds line the rerun printed 900 bytes: the 3 HUBOPEN lines of node 1528 and
two `# exact torus family` lines (13,041 and 111,013 words); **no COINCIDENCE, ESCAPE, HUBESC or HUBSEP line for nodes 0–2,342,499**.
Since the BFS is the same computation, this is also what Round 41's lost output contained for these nodes.

*Hub tests of the nodes not processed (computed).* The BFS runs a Lemma-S test for a node of a hub class only for partners whose
reflection R = F loc F⁻¹ lies outside D, and this depends only on the class and the D-coset of the frame (the signature stores
r = dF, and r loc r⁻¹ = d R d⁻¹). The new mode `open42 --hubtail SIG NMIN` computes `hub_partners` (the BFS's own function) for the
class of every node with index ≥ NMIN and reports the partners with R ∉ D. Validation on the Round 39 bwl 26 signature (all nodes):
the same 4 hub classes as the one-pass run, and exactly the 4 nodes with R ∉ D partners (3 partners each) that produced its 9 HUBOPEN
lines (nodes 1528, 262544, 262545; node 59002 lies in the explored component of 1528). On bwl 27, nodes ≥ 1,400,000 (966,492
nodes, 728,012 classes): one hub class (xxxxxxxyXXXXyyyy, 2 nodes, depth 5), **no partner with R ∉ D**. So no hub test is pending in
the unprocessed part, and the HUBOPEN list of the closure is complete: the 3 lines at node 1528 (W = x⁶yx⁻⁵y⁻⁴, s = xYxYYYYYY;
t = x⁵y⁻¹x⁻⁴y⁻¹, x²y⁻⁵, x⁷y⁻¹x⁻⁶y⁻¹), all of Lemma H type with k = 5, covered by Lean `ACResearch.Round35.FamilyHub.hub_sep`
(`round36_fthree_hubcheck.py`: Lemma-H type 3, not covered 0). The six depth-3 HUBOPEN lines of bwl 26 (states of length 27) do not
recur: at L = 27 those states lie in the family of node 1528.

*What the rerun could not check.* The tests made while processing nodes 2,342,500–2,366,491 (23,992 nodes: 3,827 of depth 11 and
all 20,165 of depth 12–33): the frame-coincidence tests of their frozen families (COINCIDENCE lines), and the post-BFS summary counts
(states skipped by the 120-letter frame cap, torus tests stopped at the level cap). End states need no rerun (the signature has all of
them), hub tests need none (above).
*Indirect bound (computed; it assumes glibc's 4,096-byte full buffering of the redirected stdout).* Round 41's stdout file ends with the
seeds line, after which the program never called `fflush`, and the process aborted (no flush on `abort`); so at most 4,096 bytes were
put into its stdout buffer after the seeds line. They contain the 900 bytes of the processed nodes, the summary block printed between
the class dump and the signature (both files are complete), which needs ≥ 2,291 bytes given the counts the signature fixes (e.g.
1,574,991 component searches, 12,095,308 states, 791,501 skipped nodes, 1,318,360 end states, time ≥ 5,216 s), and every event line of
the tail nodes, each ≥ 790 bytes because it ends with the node's chain of ≥ 11 frames (`round42_exact_outbound.py`, step `outbound`).
So **at most one** COINCIDENCE or ESCAPE line can belong to the 23,992 nodes — not zero, so this does not close the gap.

### 1.6 DR certification of the P3 lines without balls (proved + computed)

Round 41 certified a P3 line by computing the cap-L ball and checking DR(s) ∩ {≤ L} ⊆ ball. Proposition E0 makes the ball unnecessary
when \|DR(s)\| = 1: every partner t then lies in B_{max(\|s\|,\|t\|)}(s) ⊆ B_L(s) for \|t\| ≤ L (\|s\| ≤ L), so the closure's component
of s, which contains B_L(s), is the exact partner set for every L. `round42_exact_drcert.py` enumerates the full (length-unrestricted)
DR(s) for every distinct P3 pair (W, s) (Theorem DR (b): ladders, beads, brick walls) and writes `--mincap` lines for the pairs with
\|DR(s)\| ≥ 2.

*Result for V20b bwl 27 L 27 (computed).* `round42_exact_drcert.py` on all 808,468 distinct P3 pairs (808,239 P3 classes; 4 random chunks, 32 minutes): \|DR(s)\| = 1 for 808,037 pairs — the closure's component is the exact partner set for every L (Proposition E0); \|DR(s)\| = 2 for 430 and 3 for 1 pairs; every partner of these is a ladder/bead partner (**no brick-wall partner**). Their 432 (u₀, v) pairs (u₀ a shortest partner) went through `open42 --mincap` (least cap K at which v ∈ B_K(u₀)); the independent Python search `round41_exact_dr.py mincheck` (forward moves) agrees on 432/432. K − max(\|u₀\|, \|v\|) ∈ {0 (412), 1 (15), 2 (2), 3 (3)} (Theorem 3 allows up to E\*). K ≤ 27 for 430 pairs, so those components contain every partner of length ≤ 27. **2 pairs have K = 28 > L = 27 although both words have length ≤ 27:**

- W = xxxyXYYXYXXyXyxYYxyyxYxxyyy (\|W\| = 27): component minimal word s = xxxxxyyyxxxxxyyyxxxyXYYXyy (26; Dehn reduction
  XXXXXYYYXXXXXYYxyyxYXXXYYY); ladder/bead partner t = XXyXyxYYYXXyXyxYYxyyyxYYY (**25 letters**), joined only at K = 28 (B₂₈ has 4 words).
- W = xxxxxyxYXyyyXXXXXYYXYXyxyXy (\|W\| = 27): s = xxxxxYYYxyXYYYYxyXYYYYxyXy (26; Dehn reduction XXXXXYxYXyyyyxYXyyyyxYXyyy);
  ladder/bead partner t = XXXXYxYXYxyxyxYXYxyxyxYXYxy (27 letters), joined only at K = 28 (B₂₈ has 4 words).

In each of these classes the signature has a single component (2 states), so t and the states it would spawn are not in the closure: the bwl 27 L 27 closure is **not exact** at these 2 P3 lines, independently of the BFS gap of §1.5. Round 40's `--p3exact` (P3 components searched at cap max(L, \|s\|) + E\*), or a cap of 28 for exactly these classes followed by the BFS of what they spawn, removes the gap.

### 1.7 What is certified

| item | status for V20b bwl 27 L 27 | evidence |
|---|---|---|
| BFS complete (no node cap, no budget-full component) | yes | Round 41 run: all 2,366,492 nodes expanded, `--maxnodes 3000000` not reached; signature: budget-full 0 |
| end states | all 1,318,360 recorded end states have their reflection in D | `round41_exact_sigcheck.py` (Round 41), independent of the C++ program |
| family test | FAMESC 0; all 2,432 FAMOPEN cases separated | phase 2 (§1.2); certificate + two checkers (§1.3) |
| infinite stabiliser | the one INFSTAB class decided, no element outside D | §1.4 |
| hub tests | complete: 3 HUBOPEN, covered by Lean `hub_sep`; no HUBESC | rerun (§1.5) + `--hubtail` |
| P3 components = exact partner sets at L = 27 | 808,037 pairs with \|DR\| = 1 (every L); 430 of the 432 other partner pairs joined at cap ≤ 27; **2 not** (joined only at cap 28) | DR (§1.6) |
| frame coincidences during the BFS | checked for nodes 0–2,342,499 (99.0 %, all of depth ≤ 10): none; **not checked** for the 23,992 nodes 2,342,500–2,366,491 (depth 11–33; at most one event line by the output-size bound) | rerun (§1.5) |
| run summary counts (states skipped by the 120-letter frame cap, torus tests stopped at the level cap) | **unknown** (printed only after the BFS; 0 in every Round 39 run) | — |

So V20b bwl 27 L 27 is **not yet a certified closure**: 2 P3 components are not exact at L = 27 (§1.6), and of the BFS-time checks only the
frame-coincidence checks of the nodes not reached by the rerun (and the two summary counts) are missing. Within the explored states an escape could only hide
behind such a coincidence: the signature keeps, for every end state, the reflection of the frame with which it was last met, all of
these lie in D, and meeting one state with frames from two different cosets is exactly a frame coincidence. Finishing step `p1` (about 87 minutes on a quiet machine) and making the 2 components exact (lead 1) completes the closure; its certificate files are then
`certificates/round42_exact_v20b27_sep.txt` (FAMOPEN), Lean `hub_sep` (HUBOPEN) and the INFSTAB decision.

## 2. Question 2: Theorem DR beyond P3 (open; heuristic evidence)

No theorem. The obstruction is the one of Round 41 §2: for a C(7) class that is not P3, a Dehn-reduced word z can be 3-reducible
(a cyclic subword a, \|W\| − P₃ ≤ \|a\| ≤ \|W\|/2, that is the complement in an element of R of a product of ≤ 3 pieces), and the
3-reduction a → (p₁p₂p₃)⁻¹ changes the length by up to 2P₃ − \|W\| ≥ 0. The one-layer classification of annular diagrams between
*3-reduced* words holds verbatim (Round 41 §2), so what is missing is a descent from an arbitrary partner to a 3-reduced one inside a
controlled cap.

Test (the §1.3 protocol of Round 41, `experiments/round42_exact_c7test.py`): random component lines whose class is C(7) (P₆ < \|W\|), not
P3 and not a proper power; balls of cap max(L, \|s\|) + 2m (`open42 --ballwords`, budget 400,000, none truncated); comparison of the
Dehn-reduced ball words of length ≤ L with the enumerated DR(s) (Round 41's enumerator applied outside its proved range):

| sample | lines | caps | lines with 1 / 2 Dehn-reduced partners ≤ L | ball ⊆ enumeration | enumeration ⊆ ball | u 3-reduced |
|---|---|---|---|---|---|---|
| V20b bwl 26 L 26 | 60 | 34–44 | 60 / 0 | 60 | 60 | 60 |
| V20b bwl 27 L 27 (Round 41 sample) | 300 | 35–47 | 299 / 1 | 300 | 300 | 300 |

So on these lines the enumeration behaves as under P3, and no 3-reducible Dehn reduction occurs. This is **heuristic** support for a
"Theorem DR₃" (Dehn-reduced replaced by 3-reduced plus a lengthening bound), not a proof: the cap max(L, \|s\|) + 2m has no proof of
sufficiency outside P3. Plan (§5): prove that a 3-reducible Dehn-reduced word w has a partner of length ≤ \|w\| reached within cap
\|w\| + 2P₃ − \|W\|, by applying the 3-reduction and then Dehn descent (the new word contains the subword (p₁p₂p₃)⁻¹ adjacent to the
rest of w; C(7) forces a Dehn-reducible subword there unless w was already minimal), and certify C(7) lines by enumerating 3-reduced
partners.

## 3. Question 3: the excess

### 3.1 The ladder excess reaches 2m (computed)

Round 41 observed excess ≤ 2m − 1 on 393 pairs and asked for a proof. It is false. `experiments/round42_exact_ladder2.py` builds
two-column ladders with balanced columns: for random P3 words W (not proper powers) and every split r₁ = a₁ f₁ c₁⁻¹ f₀⁻¹ of an element of
R with f₀, f₁ nonempty pieces and \|a₁\| = \|c₁\|, and every r₂ = a₂ f₀ c₂⁻¹ f₁⁻¹ ∈ R with \|a₂\| = \|c₂\|, it takes u = a₁a₂, v = c₁c₂
(then u = f₀ v f₀⁻¹ in G_W), keeping u, v cyclically reduced, Dehn-reduced, distinct. The natural path u → f₀c₁f₁⁻¹a₂ → v has cap
\|u\| + \|f₀\| + \|f₁\|. Least caps (`open42 --mincap`, undirected balls) on all 1,814 lines: **always exactly \|u\| + \|f₀\| + \|f₁\|**, never
less; Python recomputation (`round41_exact_dr.py mincheck`, forward moves, valid as cap < \|z\| + \|W\| + 2): 1,814/1,814 agree.
Excess distribution (m, excess: lines): (2,2) 12, (2,4) 2, (3,2) 500, (3,3) 180, (3,4) 160, (3,5) 24, (3,6) 20, (4,2) 380, (4,3) 258,
(4,4) 110, (4,5) 32, (4,6) 22, (4,8) 10, (5,2) 46, (5,3) 34, (5,4) 16, (5,5) 6, (5,6) 2. Excess 2m: 32 lines.

Examples with u, v not proper powers (all P3; each rechecked by a from-scratch Python ball search with forward moves):

| W | n | m | u | v | f₀, f₁ | least cap | excess |
|---|---|---|---|---|---|---|---|
| YXYYYxxYYXYXXyxYXX | 18 | 3 | XXyxYXyyXXyy | yXXyyyXyxYXX | yxy, XYX | 18 (cap-17 ball = {u}) | 6 = 2m |
| xyxxyXYXXXYxxyyXYYXy | 20 | 3 | XYXXXYxyxyxxyX | YXYxyyxxYYXXyx | length 3, 3 | 20 (cap-19 ball = {u}) | 6 = 2m |
| yxyyXXXyyyxxyxYXyX | 18 | 2 | XYXXYYYYYYxxxY | yXyxyyXyxYXyXy | length 2, 2 | 18 (cap-17 ball = {u}) | 4 = 2m |
| XYxyyyyyXyXYYXyyyxxY | 20 | 4 | (xYxYYY)² | (yyxxYX)² | length 4, 4 | 20 | 8 = 2m |

The full table is `results/round42_exact_ladder.txt.gz`.

### 3.2 Proposition L′ (proved; Lean core)

**Proposition L′.** Let W be P3, not a proper power, and u, v Dehn-reduced partners joined by a ladder or a chain of beads with columns
a_i \| c_i (i ∈ ℤ/n) and sides f_i (\|f_i\| ≤ m), x_i = \|c_i\| − \|a_i\|, S = Σx_i = \|v\| − \|u\| ≥ 0 (else swap u, v). Peel the
columns from the first maximiser k of the prefix sums Q(j) = x₁ + ⋯ + x_j (0 ≤ j < n). Then every intermediate word has length
≤ max(\|u\|, \|v\|) + 2m − 1, unless S = 0, the maximum of Q is attained at a second position k + j, and \|f_k\| = \|f_{k+j}\| = m; in that
case the bound is 2m and it is attained by the examples of §3.1.

*Proof.* Theorem 3 (Round 40) peels column k+1, …, k+j and the intermediate word after j columns has length
\|u\| + (x_{k+1} + ⋯ + x_{k+j}) + \|f_k\| + \|f_{k+j}\| (the cut runs along the sides f_k and f_{k+j}). By the strict cycle lemma
(`strict_cycle_lemma`: for the first maximiser k every proper partial sum from k is ≤ S, with equality only if S = 0 and k + j is
another maximiser), the partial sum is ≤ S − 1 if S > 0 (`strict_cycle_pos`; then the length is ≤ \|v\| + 2m − 1, `ladder_excess_strict`),
and ≤ −1 if S = 0 and the maximiser is unique (`strict_cycle_unique`). In the remaining case the partial sum is ≤ 0 = S with equality
only at another maximiser, so the length is ≤ \|u\| + \|f_k\| + \|f_{k+j}\| ≤ \|u\| + 2m, with 2m only if both sides have length m. ∎
In the examples of §3.1, n = 2, x₁ = x₂ = 0 (both cut positions are maximisers) and \|f₀\| = \|f₁\| = m. The diagrammatic part is
Theorem 3's proof (on paper); the Lean file proves the combinatorics.

Consequence: E\* = 2m cannot be lowered to 2m − 1 for ladders; for the certification the per-pair least cap K (§1.6) is what is used.

### 3.3 Brick walls (computed census; no size bound)

A brick wall needs outer arcs of length ≥ \|W\| − P₄ that are ≤ \|W\|/2 (u Dehn-reduced), i.e. 2P₄ ≥ \|W\|. Census of the P3 classes
(not proper powers) of the closures (`open42 --pieceinfo`):

| closure | P3 classes | 2P₄ ≥ \|W\| (brick walls possible) |
|---|---|---|
| V20b bwl 27 L 27 | 808,239 | 740,611 (91.6 %) |
| V20b bwl 26 L 26 | 123,441 | 119,890 (97.1 %) |
| V20b bwl 25 L 26 | 74,300 | 71,814 (96.7 %) |
| V22 bwl 24 L 28 | 1,304 | 1,303 |
| E562 bwl 32 L 32 | 66,438 | 57,500 (86.5 %) |
| F₃ bwl 21 L 26 | 26,232 | 26,012 (99.2 %) |

So a class-level size bound does not exclude brick walls at these \|W\| (and Theorem 3's brick-wall term 2P₄ + 2m − \|W\| exceeds 2m − 1
exactly when bricks are possible). Brick walls are excluded per pair, by the enumeration Brick(u) ⊆ DR(s) of Theorem DR (b): Round 41
found no brick-wall partner in any closure; for bwl 27 see §1.6.

## 4. Files and reproduction

Written this round (track exact only; nothing else was edited):
- `research/round-42-exact.md` (this report);
- `experiments/round42_exact_open.cpp`: copy of `round41_exact_open.cpp` plus `--famfromsig SIG CLS` (phase 2: family test and INFSTAB
  output from a finished signature and class dump, §1.1) and `--hubtail SIG NMIN` (Lemma-S partners with R ∉ D of the signature's
  nodes ≥ NMIN, §1.5); without them the program behaves as Round 41's. Build:
  `g++ -O2 -march=native -std=c++17 -o open42 experiments/round42_exact_open.cpp`;
- `experiments/round42_exact_sepbatch.c`: batched copy of `round36_coord_sepsearch.c` (same groups, order and output; solutions
  enumerated once per (W, group)); `experiments/round42_exact_sepcheck2.py`: independent checker of MAT / PERM separation lines;
- `experiments/round42_exact_drcert.py`: full DR(s) for every distinct P3 pair (Proposition E0 certificates without balls, §1.6);
- `experiments/round42_exact_outbound.py`: the output-size bound on Round 41's lost stdout buffer (§1.5);
- `experiments/round42_exact_ladder2.py`: two-column balanced ladders (§3.1); `experiments/round42_exact_c7test.py`: the C(7) ∖ P3
  test (§2);
- `experiments/round42_exact_runs.sh`: every step (`build p1 p2val p2 sep infstab hub hubtail outbound drcert ladder c7test census lean`);
- `certificates/round42_exact_v20b27_sep.txt`: separation certificate of the bwl 27 closure (the 2,432 FAMOPEN cases; the 3 HUBOPEN lines are covered by Lean `hub_sep` and need no line);
- `results/round42_exact_runs.txt`: run summaries, validations, checker outputs, md5 sums; `results/round42_exact_ladder.txt.gz`:
  the 1,814 ladder lines with least caps and the Python check; `results/round42_exact_drcert.txt`: the DR certification of bwl 27 (counts, all DRFULL lines, all MINCAP lines, mincheck);
- `lean/ACResearch/Round42/ExactLadder.lean` (§3.2; `lake env lean ACResearch/Round42/ExactLadder.lean`, 8.5 s; no `sorry`, no
  `native_decide`; `#print axioms` of all four theorems: propext, Classical.choice, Quot.sound).

Large intermediate files stay in the scratch directory (regenerable with the steps above): the bwl 27 signature (521 MB) and class dump
(45 MB) — Round 41's files, md5 as in `results/round41_exact_runs.txt`; phase-2 output (FAMOPEN lines); the sepbatch output; the DR
chunk outputs.

Second checks: phase 2 against the one-pass Round 39 runs (two closures, counts and FAMOPEN lists identical); sepbatch against
sepsearch (526 cases, byte-identical output); both separation checkers; the INFSTAB second check; the phase-1 rerun's progress lines against Round 41's
(identical node counts at every checkpoint, so the BFS is the same computation); least caps by C++ balls and by the independent Python
search (1,814/1,814) and by a from-scratch search (3 examples); the census and the P3 class list recomputed by `awk` from the
`--pieceinfo` output.

## 5. Leads for Round 43

1. **Close the two gaps of V20b bwl 27 L 27.** The family test, the 2,432 separations, INFSTAB and HUBOPEN (Lean) are certified,
   and the rerun checked 99.0 % of the nodes (§1.5); missing are the frame-coincidence checks of nodes 2,342,500–2,366,491 with the
   summary counts, and the exactness of 2 P3 components (§1.6). The BFS needs about 87 minutes on a
   quiet machine (Round 41) and 91–92 minutes under this round's load. Either rerun step `p1` when the machine is quiet (deterministic:
   its progress lines reproduce Round 41's), or make it resumable: dump NODES / CL / the recorded-state table at a node index and
   restart from the dump. In the same run, make the 2 non-exact P3 components of §1.6 exact: Round 40's `--p3exact` (cap
   max(L, \|s\|) + E\* for P3 components), or cap 28 for exactly these classes; then repeat phase 2 and the separations for whatever
   the new states add.
2. **Theorem DR for C(7) ∖ P3 by an area bound.** Proposition E0 does not use P3; only the enumeration of DR(s) does. In a reduced
   C(7) annular diagram between Dehn-reduced words, interior regions have negative curvature, which must be paid for by boundary
   regions with ≤ 3 interior edges, each of which has a boundary arc of length ≥ \|W\| − P₃ on u or v. So the area is bounded by a
   linear function of \|u\| + \|v\|, and the Dehn-reduced partners of length ≤ L are finitely enumerable by multi-layer label search.
   Implement this (two layers first), validate it with the §2 protocol on lines whose Dehn reduction has a 3-site (none in the 360-line
   sample: scan all C(7) ∖ P3 lines for them first), and certify the C(7) lines (37–38 % of the lines of F₃ / V20b).
3. **Brick walls and the excess.** Ladders are settled (2m, sharp, §3). For brick walls Theorem 3 gives 2P₄ + 2m − \|W\|, and brick walls
   are possible for 87–100 % of the P3 classes of the closures (§3.3), yet none has occurred as a partner. Build synthetic brick-wall
   pairs (Round 41's `genbrick`) and measure their least caps with `--mincap`: either E* = 2m holds for brick walls too, or a brick-wall
   pair with excess > 2m exists; together with the per-pair K this would give explicit L-independent caps for every P3 line.
