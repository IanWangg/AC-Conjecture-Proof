# Round 43 — track `exact`: V20b bwl 27 L 27 certified (resumable BFS + cap 28 for two P3 components); area bound for C(7) annular diagrams; under P3 brick walls need less than 2m (E* = 2m)

**No disproof is claimed.** Nothing here is a counterexample to Andrews–Curtis. Finite searches, bounded caps and quotient
separations are never a disproof; "no escape up to cap c" is a computed bound.

Labels: **proved** (proof written here), **computed** (reproduction command in §4 plus an independent second check), **Lean**
(theorem name), **external**, **open**, **conjectured**, **heuristic**.
Groups used for separations: PSL(2,p) ("P p"), SL(2,p) ("S p"), GL(2,p) ("G p") as 2×2 matrices over F_p
(`round42_exact_sepbatch.c`); no GAP.

## 0. Results

| # | result | label |
|---|---|---|
| Q1 | checkpoint/resume and `--capcls` validated on V22: two- and three-segment runs reproduce the one-pass md5s; `--capcls` = `--capclsinline` (§1.1) | computed |
| Q1 | V20b bwl 27 L 27 BFS run to the end in 2 segments (60 + 27 min, each < 90): all 3,124 progress lines = Round 41's, signature and class dump **byte-identical to Round 41's** (§1.2) | computed (reproduces Round 41's run bit for bit) |
| Q1 | complete event list: **COINCIDENCE 0, ESCAPE 0, HUBESC 0, HUBSEP 0**, HUBOPEN 3 (Round 42's, Lean `hub_sep`); end states outside D 0; frame-cap skips 0; level-cap stops 0 (§1.2) | computed |
| Q1 | cap 28 for the 2 non-exact P3 components (segment 3): one new word each (Round 42's partner), 2 new non-P3 components, no event (§1.3) | computed |
| Q1 | phase 2 on the extended signature: FAMESC 0, the same 2,432 FAMOPEN cases (all separated by Round 42's certificate), identical INFSTAB block (decided); all 808,468 P3 pairs exact at L = 27 (§1.4) | computed + certificate (Round 42) |
| Q1 | **V20b bwl 27 L 27 is a certified closure** (every check of Round 42 §1.7 passes; no elimination candidate) (§1.5) | computed; finite parameters, **not a disproof** |
| Q2 | **Proposition A**: in a reduced non-singular annular C(7) diagram, #interior regions ≤ Σ_shells (4 − i(D)); between Dehn-reduced words Area ≤ \|u\| + \|v\| + (4 − i₀)σ; with no shell the diagram is a ladder or a brick wall (§2.1) | proved; Lean counting core `ExactC7.interior_le_shells` etc. |
| Q2 | 142 C(7) ∖ P3 lines whose Dehn reduction has a 3-site (12 of 50,000 random lines, 130 of the first 150,000): Dehn-reduced ball words ≤ 27 = one-layer enumeration on all 142 (caps 41–55) (§2.2) | computed; heuristic for the theorem |
| Q2 | Theorem DR for C(7) ∖ P3 (a cap or a finite enumeration of the Dehn-reduced partners) | **open** (Proposition A bounds the area, not the peeling lengths) |
| Q3 | **Theorem 3′**: under P3 every brick wall between Dehn-reduced partners has excess ≤ 2m − 1 (\|M\| ≤ min(\|u\|, \|v\|) − k and the two-ladder peeling u → M → v); hence **E\* = 2m for every P3 class** (ladders: 2m, sharp by Round 42) (§3.1) | proved; Lean arithmetic core `ExactBrick.column_shortens`, `outer_stage_le`, `middle_lt_outer`, `inner_stage_le` |
| Q3 | 245 synthetic brick-only pairs (215 with 2P₄ − n ≥ 3, 30 with P₂ + P₄ > n): least caps give excess ≤ 3, max(excess − 2m) = −3; \|M\| < min(\|u\|, \|v\|) in all (§3.2) | computed (`--mincap`; Brick(u) completeness check) |

## 1. Question 1: V20b bwl 27 L 27 with a resumable BFS

### 1.1 The checkpoint (proved by construction + computed validation)

`experiments/round43_exact_open.cpp` is Round 40's closure engine (`round40_exact_open.cpp`, the program of Rounds 41/42) with three
options. `--ckptfile F --ckpttime S` (or `--ckptnode N`) writes, before the first node index divisible by 500 reached after S seconds
(resp. before node N), the complete BFS state to F and exits: the node list (all fields), the classes (word, WL, stabiliser
generators, torus flag), the recorded-state table VIS and the raw-word table VISRAW (open-addressing tables dumped slot by slot, so the
restored tables are bit-identical, including their iteration order), interned D-coset names, components, the node→component map, end
states, exact torus family keys, hub caches, every counter (local and global) and the elapsed time. `--resume F` skips the seed
processing, restores the state (refusing a file written with different options) and continues the BFS at the saved node index.
`--ckptend` writes the state when the queue is exhausted (before the post-BFS output). Caches that only change speed (reverse-move
tables, torus blocks) are not saved. `--capcls FILE` (lines "W CAP") re-explores, after the queue is exhausted, every component of the
listed classes at cap CAP: each new word of length ≤ L joins the component and is processed as one of its states (record, torus test,
spawn), and the BFS continues with what these states spawn (node kind 4, "extracap").

*Validation on V22 bwl 24 L 28 (computed, `round43_exact_runs.sh test`).*
- one pass with the new binary: signature md5 85ec7cf5…, class dump 749f14ee… = Round 39's recorded md5s;
- checkpoint before node 10,000 + resume: the same two md5s; stdout identical except times and the two Round-43 lines; every progress
  line `# node i / q` identical;
- three segments (checkpoint after 5 s before node 1,500; resume and end checkpoint; resume with `--capcls`): segment B gives the
  one-pass md5s, segment C the md5s of a one-pass `--capcls` run (signature 46b6b24f…, class dump 8036ac5e…);
- `--capcls` (re-exploration after the BFS) against the independent `--capclsinline` (the listed classes use the larger cap for every
  ball *during* the BFS) on 3,000 random classes at cap 32 (`results/round43_exact_v22_sel32.txt`): 3,010 re-explorations, 8 new
  words; both runs have 12,006 components, 11,565 classes, 11,600 states, 11,516 end states; `round38_coverage_sigcompare.py`: no
  class, state or end state in one and not the other; the multisets of component lines (class, minimal word, size, D-coset) and the end
  state lines are equal (the node order differs, as expected).

### 1.2 The segmented run (computed)

Command: Round 41's closure command (Round 42's step `p1`: `--exacttorus --ref REF --wl 21 --bwl 27 --L 27 --budget 20000 --depth 60
--hub --hslack 4 --hbudget 30000 --reenter --twl 40 --show 30 --hubshow 100000 --maxnodes 3000000 --symbfs --symconnect --descend`, seeds
v20b_f0/f1_c28, line-buffered stdout, no family test) with the checkpoint options (`round43_exact_runs.sh seg1`, `seg2`).
The segments ran with a binary built from an earlier revision of `round43_exact_open.cpp` (md5 of the binary 87b0f5cd…); the final
source adds only `--capclsinline` (validation), the skip of torus classes / warning for hub classes in `--capcls` (the two listed
classes are neither: the 5 hub classes are listed in segment 2's stdout), the memory fix of the count line (§1.3) and comments; its
binary reproduces the V22 md5s of §1.1 and, resumed from the same checkpoint, segment 3's files (§1.3).

- **Segment 1** (Dec 14, 18:59:37–19:59:47 UTC): checkpoint (`--ckpttime 3600`) before node 1,751,000 of 2,028,050 (queue length at that
  time): 943,033,250 bytes, written in 3.7 s (classes 1,063,143, recorded states 4,283,514, components 1,044,872, end states 857,960).
- **Segment 2** (Dec 14, 19:59:49–20:26:24 UTC): resumed (file read in 10.4 s), BFS to the end of the queue, end checkpoint
  (`--ckptend`) before node 2,366,492 of 2,366,492 (1,224,100,759 bytes, 3.5 s; cumulative BFS time 5,168 s), then the post-BFS output.

*Determinism (computed, `determ`).* All 3,124 progress lines `# node i / q` of segments 1 + 2 equal Round 41's (3,124 common node indices, 0 different) and all 3,082 of Round 42's rerun (0 different); the signature and the class dump written by segment 2 are **byte-identical to Round 41's** (md5 d84f9bb771bb5921625499e8e897f36b, 8b35f18687be25a2cf8d950ff5f5c9c3). So the segmented run is the Round 41 BFS, now with its complete stdout.

*Events of the complete BFS (stdout of both segments).* The stdout of segments 1 and 2 is the complete event list of the BFS (2,366,492 nodes): **COINCIDENCE 0, ESCAPE 0, HUBESC 0, HUBSEP 0**, HUBOPEN 3 — the three lines of node 1528 already found by Round 42 (W = x⁶yx⁻⁵y⁻⁴, s = xy⁻¹xy⁻⁶; Lemma H, k = 5, covered by Lean `ACResearch.Round35.FamilyHub.hub_sep`), plus the two exact torus family lines. The 23,992 nodes 2,342,500–2,366,491 that Round 42 could not check produced no event line.

*Summary counts (printed after the BFS; unknown until now).* From segment 2's stdout: T(2,P) end states met 1,561,798, all with reflection in D (**OUTSIDE D 0**), T(m,n) end states 0, **frame coincidences outside D 0**, distinct coincidence elements 0; **new frozen states skipped by the 120-letter frame cap 0**; **torus tests stopped at the level cap 0**; states not expanded because of the node cap 0; hub classes 5, hub nodes 10, Lemma-S partner tests 26 (R ∈ D 23, R ∉ D 3 → HUBESC 0, HUBOPEN 3); torus-key coincidences outside D 0. Nodes by kind: plain 2,234,969, torus re-entry 131,523; depths 1–33. Segment 2 then wrote and closed the signature and the class dump and stopped with `std::bad_alloc` (exit 134) while building the string sets of the `# signature:` count line under the 3 GB limit (Round 41's one-pass run also ended with `std::bad_alloc` after writing both files); the final source computes that line without string sets (§1.3), and the counts are also read back from the file in §1.4.

### 1.3 The cap-28 extension of the two non-exact P3 components (computed)

Segment 3 (`round43_exact_runs.sh seg3`, Dec 15, 16:58:52–16:59:16 UTC) resumed from the end checkpoint with `--capcls q1caps.txt`
(the two classes of Round 42 §1.6, cap 28). Output (complete in results Part 3):

- class xxxxxyxYXyyyXXXXXYYXYXyxyXy, component 304062 (start xxxxxYYYxyXYYYYxyXYYYYxyXy): the cap-28 ball has 4 words, 2 of
  them already in the component, **1 new word ≤ 27: xxxxYXyxyXYXYXyxyXYXYXyxyXy** (27 letters; Round 42's partner t up to
  rotation/inversion); 
- class xxxyXYYXYXXyXyxYYxyyxYxxyyy, component 613136 (start xxxxxyyyxxxxxyyyxxxyXYYXyy): ball 4 words, **1 new word:
  xxyyyXYxYxxyyyXYYYXyyXYxY** (25 letters, Round 42's t up to rotation/inversion; it becomes the component's minimal word);
- no new word lies in another component. Processing the two new states (torus tests, spawns) gave 2 new BFS nodes, both in
  classes already present and both non-P3 (`--pieceinfo`: xxxxyXXyyXYYXyyXYYXyyXY, xxxxyXXXYXYYxyXXXYXYYxyXy), which form 2
  new components (size 8: the minimal word xyxYxYxYxY and D-coset of two existing components of its class; size 1: a 32-letter start
  word, like the 2,416 components of Round 41's signature whose minimal word is longer than L); 1 more T(2,5) end state met
  (reflection in D), no new distinct end state, **no event line** (COINCIDENCE / ESCAPE / HUB*: 0), frame coincidences outside D 0.
- Signature: 1,574,993 components (2 new; 2 changed: sizes 2 → 3), 2,366,496 nodes (2 of kind 4 "extracap", 2 plain), 1,318,360 distinct
  end states, 1,327,794 classes (none new, none lost). md5: signature 6caf52ac836ba8a69c72a0596776f5a4, class dump
  8c9176f1f20bc95f3441d8e04724d681.

Segment 3 stopped with the same `std::bad_alloc` after writing both files. The same resume with the final source (memory fix: the
count line without string sets, no Stab cache entry for classes with trivial stabiliser; validated on V22: Round 39's md5s and the same
count line) gives byte-identical files, reads the checkpoint written by the older binary, and ends normally with
`# signature: components 1574993 (budget-full 0), classes with a component 1327794, (class, double coset D F Stab(W)) pairs 1328762,
distinct T(2,.) end states 1318360, nodes not processed (depth/maxnodes) 0` (exit 0; 19 s).

### 1.4 Phase 2, separations, INFSTAB, DR (computed)

Phase 2 on the segment-3 signature (`round43_exact_runs.sh p2`: Round 42's `open42 --famfromsig` command, 94 s):
signature read: 1,574,993 components, 2,366,496 nodes, 1,318,360 end states, 1,327,794 classes (= class dump). Family test (cap 31,
budget 100,000): 7,140,694 (component pair, τ) triples (11 more than Round 42), 2,432 with g ∉ D: **FAMESC 0, FAMOPEN 2,432**; all
non-comment output lines (the 2,432 FAMOPEN lines and the INFSTAB line) are **byte-identical to Round 42's phase 2**, and the INFSTAB
file is identical (md5 7ae8ae6cdcd279175541845f2758dfc6), so Round 42's decision of that class (no element outside D; checked by
`round37_exact_infstab_check.py`) applies unchanged.

- *Separations* (`sep`): `round37_exact_sep.py reuse` against `certificates/round42_exact_v20b27_sep.txt`: FTHREE 57 + copied
  MAT/PERM 2,375 = 2,432 cases, **new 0**. Every FAMOPEN case is separated by a line of Round 42's certificate (which passes
  `round36_coord_sepcheck.py` and `round42_exact_sepcheck2.py`: groups PSL(2,p), SL(2,p), GL(2,p) as 2×2 matrices over F_p, plus
  3 PERM lines); no new certificate is needed.
- *End states* (`sigcheck`, the streaming Python check of Round 41, independent of the C++ program): 1,318,360 E lines, no reflection
  outside D (reflections 1,0,−1,−1: 16,458; 1,3,0,−1: 1,301,873; 2,3,−1,−2: 29); every class of Round 41's signature present.
- *DR* (`drnew`): no class is new; the distinct P3 pairs (W, minimal word) are 808,468 as in Round 42, with 1 changed pair: class
  xxxyXYYXYXXyXyxYYxyyxYxxyyy with its new minimal word xxyyyXYxYxxyyyXYYYXyyXYxY. `round42_exact_drcert.py`: \|DR(s)\| = 2
  (u = XXyXyxYYYXXyXyxYYxyyyxYYY and the ladder/bead partner v = XXXXXYYYXXXXXYYxyyxYXXXYYY), least joining cap K = 28 by
  `open42 --mincap` and by the Python `round41_exact_dr.py mincheck` (agree) — the cap at which segment 3 explored this component.
  The other re-explored class keeps its pair (Round 42: \|DR\| = 2, K = 28 = its new cap). With Round 42 §1.6 (808,037 pairs with
  \|DR\| = 1, exact for every L by Proposition E0; the other pairs joined at K ≤ 27) **every P3 component of the extended closure is the
  exact set of partners of length ≤ 27**: its words of length ≤ 27 are reached from s by Dehn reduction (lengths ≤ \|s\|), the joining
  path of cap K ≤ its exploration cap, and inverse Dehn reduction (lengths ≤ \|t\|).

### 1.5 What is certified

| item | status for V20b bwl 27 L 27 with the cap-28 extension (segments 1–3) | evidence |
|---|---|---|
| BFS complete | yes: 2,366,492 nodes + 4 of the extension; node cap not reached; frozen-family searches hitting the budget 0; budget-full components 0 | stdout of segments 1–3; count line of the final source |
| frame coincidences / escapes during the BFS | checked at **every** node: COINCIDENCE 0, ESCAPE 0, frame coincidences outside D 0, torus-key coincidences outside D 0 | §1.2, §1.3 (Round 42 lacked nodes 2,342,500–2,366,491) |
| summary counts | frame-cap skips 0, torus tests stopped at the level cap 0, node-cap skips 0 | §1.2 (unknown in Round 42) |
| end states | all 1,318,360 have their reflection in D | C++ count + `round41_exact_sigcheck.py` |
| hub tests | 26 Lemma-S tests: R ∈ D 23; R ∉ D 3 = the 3 HUBOPEN lines, covered by Lean `hub_sep`; HUBESC 0 | §1.2; Round 42 §1.5 |
| family test | FAMESC 0; FAMOPEN 2,432 = Round 42's cases, all separated | `certificates/round42_exact_v20b27_sep.txt` + two checkers |
| infinite stabiliser | the one INFSTAB class (identical block) decided: no element outside D | Round 42 §1.4 |
| P3 components exact at L = 27 | all 808,468 pairs (808,037 with \|DR\| = 1; the others joined at K ≤ 27, two at K = 28 = their exploration cap) | §1.4 + Round 42 §1.6 |

**So V20b bwl 27 L 27 (with the two P3 components explored at cap 28) is a certified closure in the sense of Round 42 §1.7**: every
check listed there now passes, the BFS is reproduced bit for bit, and no event, end state or family case gives an elimination
candidate (no end state outside D, no FAMESC, no ESCAPE/HUBESC), so nothing has to go through `round24_coordinator_acverify.py` /
`round24_coordinator_chirality_replay.py`. This is a statement about one finite computation with fixed parameters (wl ≤ 21, bwl ≤ 27,
L = 27, caps 27/28/31, budgets as in the command): it is not a disproof, and it says nothing about larger L or bwl. The non-P3
components are the cap-27 balls that the closure definition asks for; whether they are exact partner sets is Question 2 (open).

## 2. Question 2: Theorem DR for C(7) ∖ P3

Notation of Rounds 38–42: R = the rotations of W and W⁻¹ (W cyclically reduced, not a proper power), n = \|W\|, a piece is a common
prefix of two distinct elements of R, P_k = the longest product of k pieces inside an element of R; C(7) ⇔ P₆ < n (no element of R is a
product of ≤ 6 pieces); P3 ⇔ 2P₃ < n. A *k-site* of a cyclic word z is a cyclic subword a of z with r = a·p ∈ R for a product p of
at most k pieces; *3-reduced* = no 3-site. Under P3 every 3-site has length ≥ n − P₃ > n/2, so Dehn-reduced ⇒ 3-reduced; for C(7) ∖ P3
a Dehn-reduced word may have 3-sites (of length between n − P₃ and n/2).

### 2.1 Proposition A (area bound; proved)

**Proposition A.** Let W be C(7) and M a reduced annular diagram over R with at least one region, non-singular (a closed annulus),
with boundary labels u (outer) and v (inner). Delete the vertices of degree 2; for a region D let e(D) and i(D) be the numbers of its
boundary edges and interior edges along ∂D. Call D a *shell* if e(D) = 1 and i(D) ≤ 3. Then

1. the boundary arc of a shell D is an i(D)-site of u or of v;
2. #{interior regions} ≤ Σ_{shells D} (4 − i(D));
3. if u and v are Dehn-reduced, every shell has 2P_{i(D)} ≥ n and an arc of length in [n − P_{i(D)}, n/2]; with
   i₀ = min{i : 2P_i ≥ n} (i₀ ≤ 3 for C(7) ∖ P3; no shells at all under P3) and σ = #shells ≤ ⌊\|u\|/(n − P₃)⌋ + ⌊\|v\|/(n − P₃)⌋:
   #interior regions ≤ (4 − i₀)·σ and Area(M) ≤ \|u\| + \|v\| + (4 − i₀)·σ;
4. if M has no shell (in particular if u and v are 3-reduced), M has no interior region, every vertex has degree 3 and every region
   has (e, i) = (2, 2) or (1, 4): M is an annular ladder or a brick wall, i.e. one of the shapes enumerated by Lad(u) ∪ Brick(u) of
   Theorem DR (b) (Round 41), whose enumeration uses only these shapes and the Dehn-reducedness of u and v.

*Proof.* After deleting degree-2 vertices every boundary circle still carries a vertex of degree ≥ 3: otherwise one region D would
contain a whole boundary circle C in ∂D with no branching, so ∂D = C (impossible: the region on the annulus side of C would be an
annulus) or ∂D passes C and leaves it at a vertex of C, which then has degree ≥ 3. So every vertex has degree d(v) ≥ 3. Euler's formula
for the annulus (V − E + F = 0) with Σ d(v) = 2E and Σ_D (i(D) + e(D)) = 2E − E_∂, Σ_D e(D) = E_∂ gives the curvature identity
Σ_v (6 − 2d(v)) + Σ_D (6 − i(D) − 2e(D)) = 0. In a reduced diagram every interior edge is labelled by a piece (two distinct elements of
R, also when a region meets itself, as W is not a proper power), so an interior region has i ≥ 7 by C(7): its term is ≤ −1. Vertex
terms are ≤ 0. If e(D) ≥ 2, two boundary edges of D are never consecutive along ∂D (their common vertex would have degree 2, or lie on
both boundary circles, which a non-singular annulus excludes), so i(D) ≥ e(D) and 6 − i − 2e ≤ 6 − 3e ≤ 0. If e(D) = 1 the term is
4 − i(D), positive only for shells. This gives 2. For 1: ∂D reads an element of R as (arc)·(i(D) interior edges), each a piece, and the
arc lies on one boundary circle. For 3: the arc is a subword of an element of R lying in u or v; a Dehn-reduced word has no such subword
longer than n/2, so the complementary product of i(D) pieces has length ≥ n/2, i.e. 2P_{i(D)} ≥ n and i(D) ≥ i₀; arcs of different
shells are disjoint and have length ≥ n − P₃; every region that is not interior has a boundary edge, and boundary edges are disjoint
and nonempty, so there are at most \|u\| + \|v\| of them. For 4: with no shells all terms are ≤ 0 and sum to 0, so all vanish:
no interior region, d(v) = 3, and e = 1 ⇒ i = 4, e = 2 ⇒ i = 2, e ≥ 3 impossible. These are the ladder columns and bricks of
Round 38's Steps 2–4, read as in the proof of Theorem DR (b) (Round 41 §1.2). ∎

The counting part (the curvature identity from the three counting equations, the signs of the terms, and "interior regions ≤ shell
curvature") is in Lean: `ACResearch.Round43.ExactC7.curvature_identity`, `region_term_nonpos`, `interior_term_le`, `shell_term`,
`interior_le_shells`; the topology (that a reduced non-singular annular diagram satisfies the hypotheses) is on paper.

*Consequences.* (a) For C(7) the one-layer enumeration DR₁(s) = {u} ∪ Lad(u) ∪ Brick(u) contains every Dehn-reduced partner v of s that
has a non-singular reduced annular diagram with u without shells (the singular case, chains of beads, as in Round 41 §2). (b) What is
missing for a Theorem DR beyond P3 is exactly the Dehn-reduced partners all of whose diagrams with u have a shell. Peeling a shell from
v replaces its arc a (\|a\| ≤ n/2) by the complementary ≤ 3 pieces, a move that lengthens v by n − 2\|a\| ≤ 2P₃ − n; Proposition A bounds
the number of shells of one diagram (σ ≤ 2 for \|v\| ≤ 27 as soon as n − P₃ ≥ 10) and the area, but peeling can create new shells and
no bound on the accumulated lengthening is proved. So Proposition A does **not** yet give a cap or a finite enumeration for C(7) ∖ P3
lines: **Theorem DR for C(7) ∖ P3 remains open.** The area bound alone gives an enumeration by diagrams of area ≤ \|u\| + \|v\| + 3σ,
which is finite but far too large to run.

### 2.2 Lines whose Dehn reduction has a 3-site (computed; heuristic for the theorem)

Round 42 compared the one-layer enumeration with large balls on 360 C(7) ∖ P3 lines, all with a 3-reduced Dehn reduction u. Here the
lines with a 3-site in u were searched for (`round43_exact_c7.py scan`, 50,000 random component lines of Round 41's bwl 27 signature):
15,643 are C(7) ∖ P3 (not proper powers), **12 have a Dehn reduction with a 3-site** (11 of them lengthening: complement longer than
the arc; e.g. W = xxxxyXXXYxyxYxYYYxxxxYY (n = 23, m = 6, P₂ = 12, P₃ = 16), u = xyxYxYxYxY with the 3-site of length 7 at position 9
whose complement has 16 letters). For each, the undirected ball of u at cap max(27, \|s\|) + 2m + 4 (41–49; `open42 --ballwords`,
budget 400,000) was compared with DR₁(s) (`compare`): **Dehn-reduced ball words of length ≤ 27 = enumerated words on all 12 lines**
(\|DR₁\| = 1 on 10 lines, 2 on 2; 0 ball-only, 0 enumerated-only; 2 balls reached the budget). A second pass at cap + 6 (47–55,
budget 3,000,000) gives the same: 0 ball-only words on all 12 lines (8 balls complete, 4 at the budget).
To get more such lines, the first 150,000 component lines of the signature were scanned (`scanall`, with the prefilter "a
3-site of length ≥ 6 needs a cyclic subword of length 6 shared with W^{±1}", exact here: the 11,593 lines it removes include
4,908 C(7) ∖ P3 lines, all with n − P₃ ≥ 6, and for them u = s, so they have no 3-site: `round43_exact_c7.py prefcheck`): 47,216 prefiltered C(7) ∖ P3 lines,
**130 with a 3-site in u**. Balls at cap max(27, \|s\|) + 2m + 4 (41–49, budget 400,000): **Dehn-reduced ball words of length ≤ 27 =
enumerated words on all 130 lines** (\|DR₁\| = 1 on 120 lines, 2 on 10; 0 ball-only, 0 enumerated-only; 121 balls complete, 9 at the
budget). With Round 42's 360 lines (3-reduced u) that makes 502 C(7) ∖ P3 lines, 142 of them with a 3-site, and no Dehn-reduced
partner outside the one-layer enumeration. The caps are not proved sufficient (Proposition A gives no cap), so this is heuristic evidence; **no C(7) ∖ P3
line is certified.**

## 3. Question 3: brick walls

### 3.1 Theorem 3′: under P3 brick walls need less than 2m, so E\* = 2m (proved; arithmetic core Lean)

**Theorem 3′.** Let W be P3 (2P₃ < n = \|W\|) and not a proper power, and let u, v be Dehn-reduced partners joined by a brick wall
with k ≥ 1 outer bricks O_j (arcs a_j on u, sides s_{j−1}, s_j, bottom h_{j−1}g_j on the middle curve M) and k inner bricks I_j (arcs
c_j on v, sides t_j, t_{j+1}, top g_jh_j on M; notation of Round 40 §1.2). Then \|M\| ≤ min(\|u\|, \|v\|) − k, and v lies in the
undirected ball of u of cap **max(\|u\|, \|v\|) + 2m − 1**. Consequently, for every P3 class, **Theorem 3 holds with E\*(W) replaced
by 2m**: every partner s′ of s lies in the undirected ball of s of cap max(\|s\|, \|s′\|) + 2m (ladders need up to 2m, which is sharp
by Round 42 §3.1; brick walls need at most 2m − 1). The brick term 2P₄ + 2m − n of Round 40's E\* is never needed.

*Proof.* (i) Column inequality. The boundary of O_j reads, cyclically, a_j, s_j, g_j, h_{j−1}, s_{j−1}, and has length n. The two
triples (s_j, g_j, h_{j−1}) and (g_j, h_{j−1}, s_{j−1}) are three consecutive interior edges of one region, i.e. products of three
consecutive pieces, so each has length ≤ P₃. Adding them,
\|h_{j−1}g_j\| − \|a_j\| = (\|s_j\| + \|g_j\| + \|h_{j−1}\|) + (\|g_j\| + \|h_{j−1}\| + \|s_{j−1}\|) − n ≤ 2P₃ − n ≤ −1.
In the same way \|g_jh_j\| − \|c_j\| ≤ 2P₃ − n ≤ −1 for every inner brick (triples (t_j, g_j, h_j), (g_j, h_j, t_{j+1})). Summing,
\|M\| ≤ \|u\| − k and \|M\| ≤ \|v\| − k. (Empty edges only shorten the triples.)
(ii) Outer ladder u → M. Peel O₁, O₂, …, O_k in order (any start brick). After j steps the boundary of the remaining diagram is
h₀g₁⋯h_{j−1}g_j · s_j · a_{j+1}⋯a_k · s₀⁻¹ of length \|u\| + Σ_{i≤j}(\|h_{i−1}g_i\| − \|a_i\|) + \|s_j\| + \|s₀\| ≤ \|u\| − j + 2m
(sides are pieces, ≤ m); after k steps it is M. Each step replaces the subword s_{j−1}a_j (for j = 1: a₁) of the current word by its complement in
the relator ∂O_j, i.e. it is one forward move ρ·z (Round 41 §1.2); every stage word is cyclically reduced (each junction joins two letters
that are consecutive on the boundary of one region, on u or on M).
(iii) Inner ladder M → v. Peel I₁, …, I_k from M: after j steps the length is \|M\| + Σ_{i≤j}(\|c_i\| − \|g_ih_i\|) + \|t_{j+1}\| + \|t₁\|
= \|v\| − Σ_{i>j}(\|c_i\| − \|g_ih_i\|) + \|t_{j+1}\| + \|t₁\| ≤ \|v\| − (k − j) + 2m.
So every intermediate stage (0 < j < k in (ii) and (iii), plus M itself) has length ≤ max(\|u\|, \|v\|) + 2m − 1 (and for k = 1 the path is
u → M → v with \|M\| < min(\|u\|, \|v\|): excess 0). With Theorem 3's ladder case (excess ≤ 2m) this gives the consequence. ∎

Lean (arithmetic core; the diagram part — that these are the stage words and their lengths — is on paper, as for Round 40's Theorem 3):
`ACResearch.Round43.ExactBrick.column_shortens` (2P₃ < n, a + s + x + s′ = n, s + x ≤ P₃, x + s′ ≤ P₃ ⇒ x − a ≤ −1),
`outer_stage_le` (U + Σ_{i<j}(x_i − a_i) + s_j + s₀ ≤ U − j + 2m), `middle_lt_outer` (\|M\| + k ≤ \|u\|), `inner_stage_le`
(\|M\| + Σ_{i<j}(c_i − y_i) + t_j + t₀ ≤ \|v\| − (k − j) + 2m), `two_ladder_le_two_m`; `#print axioms`: propext, Classical.choice,
Quot.sound.

*Remarks.* (a) The first draft of this section (kept in the Lean file as `middle_minus_outer_le`, `brick_excess_two_m`, `brick_lengths`)
used one triple of two pieces and one of four, giving \|M\| − \|u\| ≤ k(P₂ + P₄ − n) and E\* = 2m only when P₂ + P₄ ≤ n (97.1 % of the
P3 classes with 2P₄ > n at V20b bwl 27 — 708,102 of 729,318 — and 89.7–98.1 % in the other closures); splitting the five boundary
edges as 3 + 3 (the two middle edges counted twice) removes the condition. (b) The stage analysis of Round 40's interleaved order
(Lean `brick_term_lt`, `stage_S1_lt`, `stage_S2_lt`, `stage_S6_lt`, `stage_S3_le`, `stage_S3_le_two_m`) shows where the brick term
came from: only the stages S3–S5 of a start brick with a short arc and a long side can exceed 2m; the two-ladder order avoids them.
(c) Consequence for the certified closures: the ball caps max(\|s\|, \|s′\|) + E\* of Proposition E0 / Theorem DR (Rounds 41–42,
`--p3exact`) can be lowered to max(\|s\|, \|s′\|) + 2m for P3 classes; the brick term was up to 2m + 7 in the bwl 27 data.

### 3.2 Synthetic brick walls through `--mincap` (computed)

`round43_exact_brick.py gen` builds brick walls on P3 classes with d = 2P₄ − n ≥ 3 (classes from the piece data of the F₃, V20b
bwl 25/26, V22 and E562 closures): closed chains of k = 1–4 random inner bricks (nonempty piece sides, arcs n − P₄ … n/2) give M and
v, the outer layer GL(M) gives u (k is the chain length before the cyclic reduction of M and v; cancellation can merge bricks, so
the reduced wall between u and v may have fewer bricks); kept are pairs with u, v cyclically reduced, Dehn-reduced and distinct, and v **not** a ladder/bead
partner of u ("brick only", so Theorem 3's ladder case does not apply). `open42 --mincap` (exact least cap by increasing undirected
balls, up to max(\|u\|, \|v\|) + E\* + 1) gives the excess.

- 3,583 classes with \|W\| ≤ 19 → 91 pairs; 8,000 classes with \|W\| = 20–22 → 124 pairs (up to 4 pairs per class);
  **215 pairs** (k = 1: 110, 2: 85, 3: 16, 4: 4; \|W\| 15–21; m = 3 (60), 4 (140), 5 (15); d = 3 (86), 4 (20), 5 (105), 7 (4);
  max(\|u\|, \|v\|) = 7–30). Every pair is found by Brick(u) of Theorem DR (b) (completeness check) and is brick-only.
- **Excess: 0 (118 pairs), 1 (81), 2 (2), 3 (14); max(excess − 2m) = −3**: no excess > 2m, far below Theorem 3's 2m + d
  (chains with k = 1: excess 0 always; excess 3 only for k = 2, 3).
- Middle curves (`mid`: the least \|M\| over the middle curves of the walls u → M → v found by Brick(u)): \|M\| < min(\|u\|, \|v\|)
  in all 215 pairs (min(\|u\|, \|v\|) − \|M\| ≥ 1, = 1 in 18 pairs) and in all 30 pairs of the regime below, as Theorem 3′ (i) predicts.
- "Tight" walls (every brick with arc exactly n − P₄, the case where Theorem 3's brick term is attained): on 1,595 classes with
  \|W\| ≤ 22 and d ≥ 5 the random generator found **no** tight brick wall between Dehn-reduced words (random chains only: no
  non-existence claim).

- The regime P₂ + P₄ > \|W\| (not covered by the first draft's Corollary, covered by Theorem 3′): all 1,099 such classes with \|W\| ≤ 22 (they have d = 7–11) → **30
  pairs** (k = 1: 16, 2: 10, 3: 3, 4: 1; m = 4–6, d = 7 or 9): excess 0 (16) or 1 (14), max(excess − 2m) = −7, and
  \|M\| ≤ max(\|u\|, \|v\|) − 3 in every pair.

So: **every brick wall of a P3 class has excess ≤ 2m − 1 (Theorem 3′, proved), hence E\* = 2m for all P3 classes**; the samples
(245 pairs) reach excess 3 at most (max(excess − 2m) = −3), so 2m − 1 is not attained there (open whether it is sharp). In the closures
themselves brick-wall partners do not occur at all (Round 42 §1.6: none among the 808,468 P3 pairs of bwl 27).

## 4. Files and reproduction

- `experiments/round43_exact_open.cpp` — Round 40's closure engine + checkpoint/resume (`--ckptfile`, `--ckptnode`, `--ckpttime`,
  `--ckptend`, `--resume`), the extra-cap pass `--capcls` and its validation mode `--capclsinline`, and the memory fix of the
  `# signature:` count line (§1.3).
- `experiments/round43_exact_runs.sh` — every step (build, test, seg1–seg3, determ, p2, sep, drnew, sigcheck, brick, c7, lean).
- `experiments/round43_exact_brick.py` — synthetic brick walls (`gen`, optional `tight`), `table` (excess against 2m and E\*), `mid`
  (middle curves, Theorem 3′ (i)).
- `experiments/round43_exact_c7.py` — C(7) ∖ P3 lines with a 3-site in the Dehn reduction (`scan`, `scanall`, `prefcheck`), `sites`,
  `compare`.
- `lean/ACResearch/Round43/ExactC7.lean` — `curvature_identity`, `region_term_nonpos`, `interior_term_le`, `shell_term`,
  `interior_le_shells` (Proposition A, counting core; no `sorry`, no `native_decide`).
- `lean/ACResearch/Round43/ExactBrick.lean` — `brick_term_lt`, `stage_S1_lt`, `stage_S2_lt`, `stage_S6_lt`, `stage_S3_le`,
  `stage_S3_le_two_m`, `two_ladder_le_two_m`, `brick_lengths`, `two_ladder_small_d`, `middle_minus_outer_le`, `brick_excess_two_m`,
  and Theorem 3′: `column_shortens`, `outer_stage_le`, `middle_lt_outer`, `inner_stage_le` (no `sorry`, no `native_decide`; `#print axioms`: propext, Classical.choice, Quot.sound).
- `results/round43_exact_runs.txt` — all run summaries, md5 sums and checks; `results/round43_exact_v22_sel32.txt` (the 3,000 V22
  classes of the `--capcls` validation); `results/round43_exact_brick_pairs.txt` (the brick pairs with metadata and least caps);
  `results/round43_exact_c7_sites.txt` (the 3-site lines and the ball comparisons); `results/round43_exact_brickcls.txt` (the class lists of the brick generator, tags le19 / 2022 / tight / open).
- No new certificate: every FAMOPEN case of the extended closure is covered by `certificates/round42_exact_v20b27_sep.txt` (§1.4).

Working directory: `WD=/path bash experiments/round43_exact_runs.sh STEP` with seeds/, runs/, test/, sep/, q2/, q3/ as described in
the script header.

## 5. Leads for Round 44

1. **Certified closures beyond bwl 27 with caps 2m.** Theorem 3′ makes the P3 ball cap max(|s|, |s′|) + 2m (no brick term). Put it into
   `--p3exact` / `round42_exact_drcert.py` and let the engine apply `--capcls` automatically to every P3 class whose DR certificate
   needs a cap above L (iterating until no new non-exact component appears); then run the next closure (V20b bwl 28 L 28 or E562
   bwl 30 L 32) in checkpointed segments of < 90 minutes, with phase 2, separations, INFSTAB and DR on the final signature.
2. **Theorem DR for C(7) ∖ P3 via shells.** Proposition A reduces the gap to Dehn-reduced partners whose diagrams with u all have a
   shell (an arc of length in [n − P₃, n/2] whose complement is ≤ 3 pieces). Prove that peeling shells is bounded (e.g. that the
   inner word after peeling one shell layer is again Dehn-reduced or has only shells of the old arcs), giving a two-layer enumeration
   DR₂(s) and a cap; validate on the 142 lines with a 3-site (results/round43_exact_c7_sites.txt), then certify C(7) lines.
3. **The non-P3 lines are the remaining uncertified part of every closure.** With Theorem 3′ every P3 component is an exact partner set
   (for all L once DR and the joining caps are checked); the C(7) ∖ P3 lines (37–38 % of the lines of F₃ / V20b) and the non-C(7)
   lines are exact only up to their cap-L balls. Besides lead 2, measure how many of the non-P3 lines of bwl 27 have \|DR₁(s)\| = 1 and a
   3-reduced u (where Proposition A (4) already gives the one-layer shapes), and test whether a Proposition-E0-type argument (partners
   within max(\|s\|, \|t\|) + 2m) extends to them.
