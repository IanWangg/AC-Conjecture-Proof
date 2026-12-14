# Round 39 — track `undirected`: undirected family test, undirected reruns and larger bounds; an exact partner bound beyond C′(1/6)

2026-12-14. **No disproof is claimed.** Nothing below gives an element of Ŝ(U) outside D. Every closure is a bounded computation
(fixed wl, bwl, L); "closes" never means that Ŝ(U) is finite.

Labels: **proved** (argument written here), **computed** (reproduction command + independent second check), **external**
(literature, hypotheses not re-checked), **heuristic**, **conjectured**, **open**, **Lean** (checked by Lean 4: Lemma T4 in an
abstract form, `lean/ACResearch/Round39/UndirT4.lean`).

Notation as in [round-38-coverage.md](round-38-coverage.md): W is the frozen cyclic word of a state (W, s), G_W = ⟨x, y | W⟩, R the
symmetrised closure of W, a *piece* a common prefix of two distinct elements of R, m the longest piece. A *forward move* is
z ↦ cyc(rot_i(z)·rot_j(W^{±1})), a *B-move* is the inverse of a forward move that swallows the whole relator (Round 38, Lemma 1), and
the *undirected ball* of cap C of s is the component of s in the graph of forward moves (both directions) on cyclic words of length ≤ C.
D is the local group (order 12) of the candidate.


## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Undirected `frozen_connect`** (`--symconnect`): bidirectional breadth-first search in the undirected graph (forward moves, B-moves, (D′) moves) for the family test and the hub membership searches. Validation: 370/370 positive pairs connected, every step of every returned path re-checked as an edge (919 steps, 0 bad); 360/360 negative pairs not connected. In the runs it connected none of the 3,313 pairs it was given. | computed |
| 2 | **V22 (bwl 24, L 28)** undirected (`--symbfs --symconnect --descend`) = directed: the same 11,562 classes, 11,597 states, 11,516 T(2,·) end states (all reflections in D). 53 FAMOPEN, all separated (49 FTHREE, 4 MAT in GL(2,13), PSL(2,29), PSL(2,31), SL(2,5)); sepcheck ALL OK. HUBOPEN 3, all Lemma H (k = 6). INFSTAB 0. | computed |
| 3 | **V20b (bwl 25, L 26)** undirected ⊋ directed: +74 classes, +74 states, +74 end states, 0 lost; all 172,535 end states T(2,5) with R ∈ D; no coincidence outside D. 901 FAMOPEN, all separated (57 FTHREE references to Round 36 certificates, 843 MAT/PERM lines copied from the Round 37 certificate, 1 new case in GL(2,5)); sepcheck ALL OK. The undirected family test connects none of the 901. HUBOPEN 3, all Lemma H (k = 5). INFSTAB 0. | computed |
| 4 | **E562 (bwl 30, L 32)** undirected ⊋ directed: +38 classes/states, +42 end states, 0 lost, all reflections in D. FAMOPEN 0, HUBOPEN 0 (2 hub tests separated exactly by family keys), INFSTAB 0. | computed |
| 5 | **Larger bounds.** E562 at bwl 32 **closes** (95,167 classes, 96,400 end states, all in D; FAMOPEN 0, HUBOPEN 0, INFSTAB 0; 134 states beyond the 120-letter cap not explored). **V20b at bwl 26 closes** (568,077 nodes, 269,358 classes, 266,544 end states, all in D; contains bwl 25, 0 lost); 1,424 FAMOPEN all separated (526 new: 525 by `sepsearch` with p ≤ 43, 1 in PSL(2,47)); 9 HUBOPEN: 3 Lemma H, 6 separated in PSL(2,11); INFSTAB 0; sepcheck ALL OK. | computed |
| 6 | **Lemma T4**: T(4) fails iff W or W⁻¹ has the three cyclic 2-letter subwords a c⁻¹, b a⁻¹, c b⁻¹ for distinct letters a, b, c. **No class met is C′(1/4)–T(4) without being C′(1/6)**: 0 of 11,562 (V22), 0 of 174,745 / 269,358 (V20b bwl 25 / 26), 0 of 19,124 / 95,167 (E562 bwl 30 / 32), 0 of 77,727 (F₃). The C′(1/4)–T(4) route is empty here. | proved + Lean (abstract form) + computed |
| 7 | **Theorem 2**: Theorem 1′ of Round 38 (exact cap max(\|s\|, \|s′\|) + E(W), E = max(2m, 10m − \|W\|, 16m − 2\|W\|)) holds under the *three-piece condition* P3 (every product of ≤ 3 pieces inside an element of R is shorter than \|W\|/2), which is weaker than C′(1/6). Greendlinger's lemma is replaced by a curvature lemma (Lemma G). | proved |
| 8 | **P3 census**: P3 holds for 1,304 of 11,562 V22 classes (V22 has no C′(1/6) class), 74,300 of 174,745 V20b classes (51,301 beyond C′(1/6)), 11,291 of 19,124 E562 classes (9,513 beyond), 26,232 of 77,727 F₃ classes (18,199 beyond). Theorem 2 caps for the classes beyond C′(1/6) are L + 12 (F₃, m = 3) or more, mostly L + 16 to L + 38. | computed |
| 9 | **`--famballs2` check of Theorem 2 caps**: 397 P3 component lines (all 277 V22 lines with cap 44; 60 random F₃ lines each with caps 38 and 40): on every line the cap-L family has the same partners of length ≤ L as the exact-cap ball (partner sets different 0, budget hit 0; balls up to 887,473 words). These 397 families are exact. None of the 495 F₃ lines whose cap-26 family grows at cap 30 (Round 38) satisfies P3. | computed |
| 10 | **Conjugator length**: linear conjugator length is proved for a family of free-by-cyclic groups (Bridson–Riley–Sale 2025) and conjectured in general. A conjugator-length bound does not bound the lengths of intermediate words, so it does not give a search cap. | external / open |
| 11 | **Descent + exact caps on F₃ bwl 21**: all 8,109 C′(1/6) components were searched at their Theorem 1′ cap inside the closure; **7,816 of 81,020 component lines (9.6 %) are exact** in this run (293 reached the 20,000-word BFS budget; they are exact by Round 38's separate scan). Descent shortened 3,155 of 3,181 long start words (3,121 to ≤ 26). The closure contains Round 38's (+2 states, 0 lost); 916 FAMOPEN all separated (ALL OK), 4 INFSTAB decided, 17 HUBOPEN covered. | computed |

No end state outside D, no ESCAPE, FAMESC, HUBESC or coincidence outside D occurred in any run of this round, so no chain certificate
was needed.

## 1. Question 1, part 1: an undirected `frozen_connect`

Round 38 made the frozen *family* search undirected (`--symbfs`: neighbourhoods N(z) = F(z) ∪ B(z) by Lemma 1 of Round 38). The family
*test* (are two components of the same class, with g = F′F⁻¹ outside D, joined by frozen moves?) and the hub membership searches still
used the directed `frozen_connect`. `experiments/round39_undirected_open.cpp` (Round 38 program plus the changes below) adds:

- `sym_neighbours(z)`: forward moves of length ≤ C, B-moves for every q of length ≤ ⌊(C − \|z\| − \|W\|)/2⌋, and the (D′) table moves,
  each reduced to a canonical cyclic key (the same neighbourhoods as `frozen_family_sym` of Round 38);
- `frozen_connect_sym`: bidirectional breadth-first search from both words in this graph (cap and budget as in the directed search),
  with parent pointers, so that a found connection comes with an explicit path; words longer than 60 letters fall back to the directed
  search (counted; the fallback never occurred);
- `--symconnect`: use `frozen_connect_sym` in the family test (a connection is printed as a FAMESC line with the path), in the hub
  membership searches and in the `--connect` diagnostic.

Every edge of the undirected graph is an AC move (Round 38, Lemma 1), so a connection found this way is still an AC path.

**Validation (computed).** `./open39 --conncheck conncheck.in` takes lines `W s C K`, builds the undirected ball of cap C of s (by the
Round 38 family search), and tests K words t of the ball, evenly spaced in search order: `frozen_connect_sym(s, t)` must connect, and
every step u′ → v′ of the returned path is re-checked by an independent brute-force edge test (v′ is a forward move of u′ or u′ one of
v′, both of length ≤ C); then K random cyclically reduced words of length ≤ C, of which those outside the ball must not connect. Input: the 7 short-relator families of Round 38's validation and the 3 Round 37
gap families (input md5 a1654a268cdf8a27f11a0b6a2eaed4e3, in `results/round39_undirected_runs.txt`). Output:
`positives 370 connected 370 (paths checked 919 steps, bad paths 0); negatives 360 not connected 360` (1 s).

**Effect (computed).** In every run of this round the undirected search connected none of the pairs it was given: V22 53 searches,
V20b 901 at bwl 25 and 1,430 at bwl 26, F₃ 929 (916 family-test pairs and 13 hub membership searches), E562 0 (at bwl 30 and 32 no
pair has g outside D); 3,313 in all. So every FAMOPEN case stays unconnected by frozen moves within the cap L + 4 and needs a quotient separation. This is
consistent: every FAMOPEN case of this round was then separated by a finite quotient (§2, §5.2), which shows that the two words are not
conjugate (up to inversion) in G_W at all, so no frozen path between them exists at any cap.

## 2. Question 1, part 2: the closures at their Round 36–37 bounds, undirected

Command (`experiments/round39_undirected_run.sh OPEN tag class bwl L [flags]`): the Round 37 flags (exact torus re-entry, `--reenter`,
`--hub`, `--famtest L+4 100000`, `--famtestmax 20000`, `--maxnodes 3000000`, `--infstab`, `--dumpclasses`, `--sig`) plus `--hubshow 100000`;
"undirected" adds `--symbfs --symconnect --descend` (§5.1). `--c16exact` was not used here: on V20b it made the closure about 20 times
slower (about 36 ms instead of 1.7 ms per node; that attempt was stopped), and V22 has no C′(1/6) class; it was used on F₃ (§5.2). Seeds as in Round 37 (V20b, V22) and Round 35 (E562). Comparison:
`python3 experiments/round38_coverage_sigcompare.py REF directed.sig undirected.sig` (which also re-checks every reflection against D).
FAMOPEN: `experiments/round39_undirected_process.sh` (Round 37 separation pipeline: reuse of earlier certificate lines, `sepsearch` on new
cases, assembly) and `python3 experiments/round36_coord_sepcheck.py` on the certificate. HUBOPEN: `experiments/round36_fthree_hubcheck.py`.

| run | nodes | classes | components | states | T(2,·) end states | outside D | FAMOPEN | HUBOPEN | INFSTAB | time |
|---|---|---|---|---|---|---|---|---|---|---|
| V22 bwl 24 L 28 directed | 20,698 | 11,562 | 12,002 | 11,597 | 11,516 | 0 | 53 | 3 | 0 | 16 s |
| V22 bwl 24 L 28 undirected | 20,698 | 11,562 | 12,002 | 11,597 | 11,516 | 0 | 53 | 3 | 0 | 30 s |
| V20b bwl 25 L 26 directed (= Round 37) | 327,856 | 174,671 | 212,958 | 174,926 | 172,461 | 0 | 901 | 3 | 0 | 267 s |
| V20b bwl 25 L 26 undirected | 328,259 | 174,745 | 212,740 | 175,000 | 172,535 | 0 | 901 | 3 | 0 | 565 s |
| E562 bwl 30 L 32 directed | 42,327 | 19,086 | 19,779 | 19,086 | 19,563 | 0 | 0 | 0 | 0 | 32 s |
| E562 bwl 30 L 32 undirected | 42,663 | 19,124 | 19,557 | 19,124 | 19,605 | 0 | 0 | 0 | 0 | 84 s |

(states = (class, double coset D F Stab(W)) pairs; times are CPU seconds of the closure on the shared machine.)

**Regression (computed).** The default (directed) mode of `round39_undirected_open.cpp` reproduces Round 37's V20b bwl 25 run exactly:
signature md5 090069603fb4f0f9a1d98108070d3d6d and class dump md5 d56c4e2345d98007550e7bb3c40bfb94, the Round 37 values. The V22 and
E562 directed runs have the Round 36 numbers (V22: 20,698 nodes, 11,562 classes, 11,516 end states; E562: 19,086 classes, 19,563 end
states, as in Round 35's grid).

**Comparisons (computed, sigcompare).**
- V22: identical (states, end states, classes: new-not-old 0, old-not-new 0), although 612 states were first reached by B-moves.
- V20b: classes, states and end states new-not-old 74 each, old-not-new 0; every new end state is T(2,5) with R = (1,3,0,−1) ∈ D;
  4,128 states first reached by B-moves. Fewer components (212,740 vs 212,958) because undirected families merge directed ones.
- E562: new-not-old 38 classes/states and 42 end states (38 T(2,7) with R = (1,1,0,−1), 4 T(2,5) with R = (2,1,−3,−2), both in D),
  old-not-new 0; 43,212 states first reached by B-moves.

**FAMOPEN (computed, checker-verified).** V22: 53 cases, 49 FTHREE and 4 new MAT, the latter found by `sepsearch` in GL(2,13), PSL(2,29),
PSL(2,31) and SL(2,5) (MAT lines as checked by sepcheck: a, b ∈ GL(2,13) resp. SL(2,5) with W(a, b) = I; for PSL(2,p), a, b ∈ SL(2,p) with
W(a, b) = ±I and U not conjugate to ±V^{±1}; conjugacy decided exactly by trace/determinant and brute force); certificate `certificates/round39_undirected_v22b24u_sep.txt`, sepcheck **ALL OK**. V20b: 901 cases; 57 are FTHREE cases (same keys as
lines of the Round 36 F₃ certificates), 843 have their MAT/PERM line copied from `certificates/round37_exact_v20b25_sep.txt`, and 1 is new
and separated in GL(2,5); certificate
`certificates/round39_undirected_v20b25u_sep.txt` (57 FTHREE, 842 MAT, 2 PERM), sepcheck **ALL OK**. E562: none.

**INFSTAB.** No class with infinite (or > 200) stabiliser had a component in any of the three undirected runs (`Stab infinite/large: 0`).

**HUBOPEN (computed, `round36_fthree_hubcheck.py`).** V20b: 3 lines, hub x⁶yx⁻⁵y⁻⁴ (Lemma H, k = 5); V22: 3 lines, hub x⁷yx⁻⁶y⁻⁴
(Lemma H, k = 6); E562: none (its 2 hub tests are separated exactly, `HUBSEP … family keys differ (exact, Lemma K)`). These are the
Round 34 cases; Lemma H is `ACResearch.Round35.FamilyHub.hub_sep` (Lean, earlier round).

**A bug found and fixed (computed).** The first version of `--descend` replaced the start word's frozen ball by the ball of the descended
word and skipped nodes whose descended word lay in an explored component. On V20b this lost 4 states and 3 end states relative to the
directed run (sigcompare old-not-new 4). The corrected version keeps the start word's own ball and adds the descended word's ball (unless
already explored); all undirected numbers in this report are from the corrected binary (the directed runs do not use `--descend`), and
the old outputs were discarded.

## 3. Question 1, part 3: larger bounds

### 3.1 E562 at bwl 32, L 32 (computed): closes

`WD=. experiments/round39_undirected_run.sh ./open39 e562_b32_L32_u e562 32 32 --symbfs --symconnect --descend`: 226,714 nodes (maximum
depth 18), 95,167 classes, 103,131 components (no BFS budget hit, no node unprocessed), 95,167 states, 96,400 T(2,·) end states, every
reflection in D (T(2,7) with R = (1,1,0,−1); T(2,5) with R = (2,1,−3,−2) or (1,0,−3,−1)); no frame or torus-key coincidence outside D;
FAMOPEN 0 (256,056 component-pair triples, none with g outside D), HUBOPEN 0 (the 2 hub tests separated exactly by family keys),
INFSTAB 0; 539 s. Against bwl 30 (sigcompare): old-not-new 0, new-not-old 76,043 classes/states and 76,795 end states (all in D), so
the closure grew five-fold from bwl 30 to 32. Descent: 8,066 nodes with a start word longer than 32, all shortened to length ≤ 32
(7,960 into explored components).

*Caveat (computed; also present in the directed bwl 30 run, which has Round 35's numbers).* When a state switches its frozen relator, the old relator rewritten in the new frame becomes
the new start word; if it is longer than 120 letters the new state is not explored (`--mcap 120`). This happened 134 times at bwl 32
(17 times at bwl 30, in the directed and undirected runs alike; 0 times in the V20b, V22 and F₃ runs). The E562 closures are complete
only up to this cap.

### 3.2 V20b at bwl 26, L 26

`WD=. TO=2369 experiments/round39_undirected_run.sh ./open39 v20b_b26_L26_u v20b 26 26 --symbfs --symconnect --descend`, started
at 11:30 UTC after the other runs, with a timeout at 12:10 UTC; it finished in 873 s. **It closes**: 568,077 nodes (maximum depth 18),
269,358 classes, 378,975 components (no BFS budget hit, no node unprocessed, node cap not reached, no state skipped at the 120-letter
cap), 269,693 states, 266,544 T(2,·) end states, every reflection in D (T(2,5) with R = (1,3,0,−1), T(2,11) with R = (1,0,−1,−1));
no coincidence outside D; INFSTAB 0. Against bwl 25 (sigcompare): old-not-new 0, new-not-old 94,613 classes, 94,693 states and
94,009 end states (×1.5; Round 37 expected ×3.3 in nodes, the actual factor is ×1.7). Descent: 125,158 nodes with a start word
longer than 26, 125,140 shortened, 124,633 to length ≤ 26 (108,928 into explored components; the plateau search was used once);
119 long start words had a one-word ball.

**FAMOPEN (computed, checker-verified).** 1,424 cases, none connected by the undirected `frozen_connect`: 57 FTHREE, 841 MAT/PERM
lines copied from the Round 37 / Round 39 bwl 25 certificates, 526 new. `sepsearch` (PSL/SL/GL(2,p), p ≤ 43) separated 525; the last
(class xxxxxyxYxYXXXXYYXyyXYXyyXy) is not separated by any of the 15 transitive permutation representations of G_W of degree 3–8, and is
separated in PSL(2,47) (a, b ∈ SL(2,47) with W(a, b) = −I). Certificate `certificates/round39_undirected_v20b26u_sep.txt`: 57 FTHREE, 1,365 + 6
MAT, 2 PERM lines, sepcheck **ALL OK**.

**HUBOPEN (computed, checker-verified).** 9 lines, all for the hub x⁶yx⁻⁵y⁻⁴ with T(2,5), T(2,9), T(2,13) partners t. Three have
the state s = xy⁻¹xy⁻⁶ of Lemma H (`round36_fthree_hubcheck.py`: Lemma-H type 3). The other six have states of length 27
(x⁶yx⁻²yx⁻⁵yx⁻¹yx⁻¹yx³y⁻⁴ and x⁵y⁻¹x³yx⁻⁵yx⁻¹yx⁻¹yx⁻³y⁴), which Lemma H does not cover; each pair (s, t) is separated in G_H by
PSL(2,11) (`sepsearch`; MAT lines hub26_4 … hub26_9 of the same certificate, ALL OK), so s is not conjugate to t^{±1} and the six
lines are decided.


## 4. Question 2: an exact partner bound beyond C′(1/6)

### 4.1 The suggested route C′(1/4)–T(4) is empty (proved + computed)

T(4) (Lyndon–Schupp V.2): for R₁, R₂, R₃ ∈ R with R₁ ≠ R₂⁻¹, R₂ ≠ R₃⁻¹, R₃ ≠ R₁⁻¹, at least one of R₁R₂, R₂R₃, R₃R₁ is reduced
without cancellation. Let P be the set of cyclic two-letter subwords of W and W⁻¹.

**Lemma T4 (proved; Lean, abstract form: `ACResearch.Round39.UndirT4.t4_fails_iff`).** T(4) fails for R iff there are pairwise distinct letters a, b, c ∈ {x, X, y, Y} with a c⁻¹, b a⁻¹, c b⁻¹ ∈ P.
Writing [uv] = {uv, v⁻¹u⁻¹}, this is: [xx]∧[xY]∧[yx], or [xx]∧[xy]∧[Yx], or [yy]∧[xY]∧[xy], or [yy]∧[yx]∧[Yx] meets P.

*Proof.* (⇒) Let R₁, R₂, R₃ violate T(4) and put a = last(R₁), b = last(R₂), c = last(R₃). Cancellation in R₁R₂, R₂R₃, R₃R₁ means
first(R₂) = a⁻¹, first(R₃) = b⁻¹, first(R₁) = c⁻¹. R₁ is a rotation of W^{±1}, so its last and first letters are cyclically adjacent:
a c⁻¹ ∈ P, and likewise b a⁻¹, c b⁻¹ ∈ P. As W is cyclically reduced, a ≠ c, b ≠ a, c ≠ b. (⇐) Cut W^{±1} between the adjacent letters
a | c⁻¹, b | a⁻¹, c | b⁻¹ to get R₁ (first letter c⁻¹, last a), R₂ (a⁻¹, b), R₃ (b⁻¹, c). Each product cancels. R₂⁻¹ begins with
b⁻¹ ≠ c⁻¹, so R₁ ≠ R₂⁻¹; R₃⁻¹ begins with c⁻¹ ≠ a⁻¹, so R₂ ≠ R₃⁻¹; R₁⁻¹ begins with a⁻¹ ≠ b⁻¹, so R₃ ≠ R₁⁻¹. The second form lists the
cyclic orders of the four 3-letter sets up to inversion of subwords. ∎

*Lean.* `lean/ACResearch/Round39/UndirT4.lean` proves the equivalence for any set R of relators with first and last letters and an
inversion satisfying first(r⁻¹) = (last r)⁻¹, all cyclically reduced (`t4_fails_iff`; `#print axioms`: no axioms; core Lean, no `sorry`,
no `native_decide`; check: `cd lean && lake env lean ACResearch/Round39/UndirT4.lean`). The step from "cyclic two-letter subword of W or
W⁻¹" to "(last letter, first letter) of a rotation" is the remark in the file header (not formalised).

Every pattern contains a square ([xx] or [yy]) and a mixed-sign pair ([xY] or [Yx]): T(4) can fail only if W contains one of x², x⁻²,
y², y⁻² and one of xy⁻¹, yx⁻¹, y⁻¹x, x⁻¹y. In particular positive words (and their images under sign changes of x, y) satisfy T(4).

**Census (computed;** `experiments/round39_undirected_t4.py`, which computes T(4) by brute force over triples of R and by Lemma T4 and
stops on any disagreement**).**

| class set | classes | C′(1/6) | C′(1/4) | T(4) | C′(1/4)–T(4) |
|---|---|---|---|---|---|
| V22 bwl 24 L 28 (`cls` dump) | 11,562 | 0 | 4,213 | 3 | **0** |
| V20b bwl 25 L 26 | 174,745 | 22,999 | 131,407 | 3 | **0** |
| E562 bwl 30 L 32 | 19,124 | 1,778 | 16,633 | 2 | **0** |
| V20b bwl 26 L 26 | 269,358 | 44,708 | 212,343 | 3 | **0** |
| E562 bwl 32 L 32 | 95,167 | 30,662 | 83,280 | 2 | **0** |
| F₃ bwl 21 L 26 (§5) | 77,727 | 8,033 | 59,668 | 6 | **0** |

Brute force and criterion agree on every class. The only T(4) classes are the positive words x⁵y² (all three), x⁷y² (E562), x¹¹y², x⁹y²x²y² (V20b), x¹³y², x⁹y²x⁴y² (V22), and six positive words in F₃ (x⁶y²xy², x⁹yx²y³, …)
— torus or near-torus words with long x-runs, hence far from C′(1/4). Round 37's census (C′(1/4)–T(4): 0 of 77,686
F₃ classes) is explained by Lemma T4: **no non-C′(1/6) line of any closure met so far is C′(1/4)–T(4)**, so that route gives nothing.
C′(1/4) alone (no T(4)) admits positively curved interior regions (degree-5 regions at degree-3 vertices), and no annular structure
theorem is available for it.

### 4.2 Theorem 2: the three-piece condition P3 suffices (proved)

**P3.** Every subword of an element of R that is a product of at most three pieces has length < |W|/2.

C′(1/6) ⇒ P3 (three pieces have length ≤ 3m < |W|/2), and P3 ⇒ C(7) (a product of at most six pieces has length < |W|). P3 is decided
per class by a greedy computation: pieces are closed under subwords, so the longest product of k pieces starting at a position takes the
longest piece at each step (`experiments/round39_undirected_p3.py`, which also checks C′(1/6) ⇒ P3 ⇒ C(7) on every class).

**Theorem 2 (proved).** Let W be cyclically reduced, not a proper power, with P3 and longest piece m. If s, s′ are cyclically reduced,
s ≠ 1 in G_W and s′ ~ s^{±1} in G_W, then s′ lies in the undirected ball of s of cap max(|s|, |s′|) + E(W),
E(W) = max(2m, 10m − |W|, 16m − 2|W|). So the undirected ball of cap max(L, |s|) + E(W) contains every partner of s of length ≤ L.

*Proof.* The proof of Theorem 1 / 1′ of Round 38 (round-38-coverage.md §2, Steps 1–5) goes through with P3 in place of C′(1/6). The
hypothesis C′(1/6) is used there only in the following places.
1. Step 2 (no pinched discs) cites Greendlinger's lemma. Under P3 it follows from Lemma G below: a pinched disc has as boundary label a
   subword of the Dehn-reduced word u or v that is 1 in G_W.
2. Step 3: interior regions have ≥ 7 edges (C(7), implied by P3); a region with one boundary arc and i ≤ 3 interior edges has an arc
   longer than |W|/2, because its i interior edges are consecutive on its boundary and their product is a product of ≤ 3 pieces, of length
   < |W|/2 by P3 — this contradicts Dehn-reducedness of u, v, so i ≥ 4; the column argument uses that the complement of one piece is
   longer than |W|/2 (P3 again).
3. Step 4 (beads): a region not containing a corner has i ≥ 4 for the same reason.
4. Step 5 (peeling) uses only that every piece has length ≤ m and that a brick arc, the complement of four pieces, has length
   ≥ |W| − 4m. These hold for every W, and the stage-by-stage count of Theorem 1′ gives the excess E(W) = max(2m, 10m − |W|, 16m − 2|W|)
   without further hypotheses. (The estimate E(W) ≤ 4m − 1 of Round 38 needs C′(1/6) and is not used.)
Steps 1 (Dehn descent) and the topological case distinction (nonsingular annulus or a cyclic chain of beads) use no hypothesis. ∎

**Lemma G (proved).** Assume P3. There is no reduced disc diagram with at least one region whose boundary label, read from a base vertex,
is a freely reduced word z without a subword of length > |W|/2 of an element of R ("Dehn-reduced").

*Proof.* Suppose M is one. The blocks of M (maximal subdiagrams without cut vertex: discs bounded by a simple closed curve, and bridge
edges) form a tree. If M is a single disc, put L = M and call the base vertex the corner. Otherwise the tree has at least two leaves, and
at most one leaf contains the base vertex other than as its attaching vertex; take a leaf B that does not. If B were a bridge edge, the
boundary walk would run along it and straight back, a cancelling pair inside z (its free end is not the base vertex), which is excluded.
So B = L is a disc; call its attaching vertex the corner. In both cases the boundary walk of M traverses ∂L once from the corner back to the
corner, so the label of ∂L read from the corner is a subword of z. If L is a single region, z contains a whole element of R, a subword of
length |W| > |W|/2: excluded. Otherwise merge all vertices of degree 2 except the corner and use the curvature formula of Round 38 for a
disc (Lyndon–Schupp V.3), 6 = Σ_v (6 − 2d(v)) + Σ_D (6 − i(D) − 2e(D)), with e(D) the number of boundary edges of D. Every vertex other
than the corner has degree ≥ 3 (term ≤ 0); the corner has degree ≥ 2 (term ≤ 2). Interior regions have i ≥ 7 by C(7) (term ≤ −1).
A region with e ≥ 2 boundary edges that are separated by interior edges has i ≥ e (term ≤ 6 − 3e ≤ 0). A region with e = 1 has as its
boundary edge a subword of z, of length ≤ |W|/2, so by P3 its i ≥ 4 interior edges give term ≤ 0. The only other region is the one
containing a degree-2 corner between two of its boundary edges; its term is 6 − i − 4 ≤ 2. So 6 ≤ 2 + 2 = 4, a contradiction. ∎

*Remarks.* (1) The cap is larger than for C′(1/6) classes: for m = 3 and |W| = 15–18, E(W) = 18, 16, 14, 12; for m = 4 and
|W| = 21–24, E(W) = 22, 20, 18, 16; for m = 5 and |W| = 21–24, E(W) = 38–32.
(2) A sharper per-class excess (using the longest products of 2, 3, 4 pieces instead of 2m, 3m, 4m) is possible but was not written out.
(3) As for Theorem 1, nothing uses that s is a state of an AC class.

### 4.3 How far Theorem 2 reaches (computed)

`python3 experiments/round39_undirected_p3.py census SIG…` (per class: C′(1/6), P3, C(7); stops if C′(1/6) ⇒ P3 or P3 ⇒ C(7) fails
on any class; it never does):

| closure (signature) | classes | C′(1/6) | P3 | P3, not C′(1/6) | C(7) |
|---|---|---|---|---|---|
| V22 bwl 24 L 28 | 11,562 | 0 | 1,304 | 1,304 | 7,047 |
| V20b bwl 25 L 26 | 174,745 | 22,999 | 74,300 | 51,301 | 143,454 |
| E562 bwl 30 L 32 | 19,124 | 1,778 | 11,291 | 9,513 | 17,720 |
| V20b bwl 26 L 26 | 269,358 | 44,708 | 123,441 | 78,733 | 229,636 |
| E562 bwl 32 L 32 | 95,167 | 30,662 | 66,438 | 35,776 | 91,012 |
| F₃ bwl 21 L 26 (§5) | 77,727 | 8,033 | 26,232 | 18,199 | 55,895 |

So Theorem 2 multiplies the number of classes with a *proved* finite cap by 3 (V20b) to 6 (E562), and gives V22 its first ones. The
caps are large, though (`p3.py scan`, cap = max(L, |s|) + E(W) per component line; the program's words are limited to 60 letters).
V22 (L 28; all with m ≥ 4): 277 component lines with cap 44, 142 with 46, 27 with 48, 25 with 50, 396 with 60 and 439 above 60.
F₃ (L 26): 229 with cap 38, 319 with 40, 22 with 42, 8 with 44 (these 578 have m = 3, |W| = 15–18), 14,029 with 48, 1,078 with 50,
1,273 with 52, 40 with 54–56 and 1,309 above 60.
V20b's P3 classes beyond C′(1/6) have (m, |W|, E) = (3, 17, 14): 1, (4, 24, 16): 4,908, (4, 23, 18): 6,357, (4, 22, 20): 673, (4, 21, 22): 714,
and the rest m ≥ 5 (E ≥ 30).

**`--famballs2` check (computed).** `./open39 --symbfs --famballs2 p3scan_v22_run.in` on 397 lines `W s L CAP 3000000`,
CAP = max(L, |s|) + E(W) from `p3.py scan` (Theorem 2): all 277 V22 component lines with cap 44 (L 28), and 60 random F₃ lines with cap 38
and 60 with cap 40 (L 26; `shuf` with a fixed random source; input md5 sums in the results file). For each line the program compares the
partners of length ≤ L in the undirected ball of cap L with those in the ball of the exact cap. Result: **partner sets different 0,
budget hit 0** (largest ball 887,473 words; 59.4 million ball words in all; 23 min). The check is consistent with Theorem 2, and it
makes these 397 families exact (the cap-L family already contains every partner of length ≤ L): for V22 that is 277 of 12,002
component lines (2.3 %), its first exact lines. The other V22 P3 lines need caps 46–60 and more (a cap-46 ball has about 10⁶ words,
cap-60 balls exceed the budget of 3·10⁶), and the F₃ P3 lines beyond cap 44 need cap 48 or more: not attempted.

Conversely (computed, `p3.py gaining results/round38_coverage_scan30.txt`): none of the 495 F₃ component lines whose cap-26 family
gains partners at cap 30 (Round 38's scan) satisfies P3; 8 satisfy C(7) and 487 not even C(7). Every family *known* to be incomplete
at cap L lies outside the reach of Theorem 2.

### 4.4 Conjugator length (external; open as a route)

Bridson, Riley and Sale, *Conjugacy in a family of free-by-cyclic groups* (arXiv:2506.01248, 2025;
https://arxiv.org/abs/2506.01248) prove that conjugator length is linear for a family of free-by-cyclic groups defined by positive
polynomially growing automorphisms; linear conjugator length is known for hyperbolic groups and is conjectured, not known, for all
free-by-cyclic groups (external; hypotheses not re-checked for G_W). Two obstacles remain even where such a bound holds: (1) G_W must be
free-by-cyclic (Round 37's census: Brown's criterion holds for 84.2 % of the F₃ bwl 21 classes), and the BRS family does not
cover general one-relator monodromies, so the linear bound itself is conjectural for our classes; (2) a bound |g| ≤ K(|s| + |s′|) on a
conjugator does not bound the lengths of the intermediate cyclic words of a frozen path. That needs an annular *filling length*
(the largest boundary length met while peeling a conjugacy diagram), which Theorems 1 and 2 control through the ladder/brick-wall
structure; a generic bound from |g| and the Dehn function gives caps far above 60 letters. **Open.**

## 5. Question 3: descent of start words, and F₃ bwl 21 with exact caps

### 5.1 Descent (`--descend`)

For a node whose start word s (the second component of a new frozen state (W, s)) is longer than L, the program first looks for a
shorter word in the same frozen family: (i) while |s| > 60, any forward move that shortens s (greedy); (ii) while |s| > L, the shortest
neighbour of s of length < |s| in the undirected graph (`sym_neighbours` with cap |s| − 1); (iii) if none is shorter, a breadth-first search in the
undirected ball of cap |s| (budget 200,000) for a strictly shorter word; repeat. Every step is an edge of the undirected graph, hence an AC
move with W fixed, so the descended word s′ is in the frozen family of s (proved, Round 38 Lemma 1). The family used by the closure is
then: s, the words of length ≤ L in the ball of s (cap max(L, cap)), and the words of length ≤ L in the ball of s′ (unless the component of
s′ was already explored, in which case only a frame comparison is made; a frame difference outside D would be printed as a COINCIDENCE
line — none occurred). Nothing is removed relative to the directed run (the comparisons in §2 confirm old-not-new 0).

| run | nodes with start word > L | shortened | to length ≤ L | landed in an explored component |
|---|---|---|---|---|
| V22 bwl 24 L 28 | 505 | 500 | 444 | 357 |
| V20b bwl 25 L 26 | 50,672 | 50,655 | 50,338 | 37,490 |
| E562 bwl 30 L 32 | 445 | 445 | 445 | 431 |
| F₃ bwl 21 L 26 | 3,181 | 3,155 | 3,121 | 2,769 |

The plateau search (iii) was used once (V20b bwl 26, §3.2); otherwise every start word longer than L that could be shortened was
shortened greedily. V20b bwl 26: 125,158 nodes, 125,140 shortened, 124,633 to length ≤ 26, 108,928 into explored components;
E562 bwl 32: 8,066, all shortened to length ≤ 32, 7,960 into explored components.

### 5.2 F₃ bwl 21 L 26 with descent and exact caps (computed)

Command: `WD=. experiments/round38_coverage_run.sh ./open39 f3x --symconnect --descend --c16exact --e1prime` (Round 38's undirected
u26 command plus the Round 39 flags). `--c16exact --e1prime`: for a component of a C′(1/6) class the frozen family is the set of words of
length ≤ L in the undirected ball of cap max(L, |s|) + E(W) (Theorem 1′), when that cap is ≤ 60; such a family is *exact* (contains every
partner of length ≤ L, proved). Other components use the cap-L ball (not proved complete).

**Closure (computed).** 137,993 nodes, 77,727 classes, 81,020 components, 78,105 states, 74,200 T(2,·) end states, every reflection in
D, no coincidence outside D; 1,478 s (Round 38's u26: 321 s; the exact-cap balls hold 49.2 million words in all). Against Round 38's
u26 (sigcompare): new-not-old 2 classes, 2 states, 2 end states (T(2,5), R = (1,−3,0,−1) ∈ D), old-not-new 0.

**Exact caps: the fraction of exact component lines (computed; program counters, checked by `p3.py fraction runs/f3x.sig`).**

| component lines of F₃ bwl 21 L 26 | lines | share | status |
|---|---|---|---|
| all | 81,020 | 100 % | |
| C′(1/6), searched in the closure at the Theorem 1′ cap (30–37), ball complete | **7,816** | **9.6 %** | exact (proved cap + complete ball) |
| C′(1/6), ball stopped at the closure's budget of 20,000 words | 293 | 0.4 % | exact by Round 38's separate scan: each has the (class word, minimal word) of a line of `results/round38_coverage_c16scan.txt` (budget 3,000,000; all 8,106 lines: same partners at cap 26 and at the exact cap, no budget hit) |
| P3, not C′(1/6) (Theorem 2 caps 38–56, or > 60 for 1,309) | 18,307 | 22.6 % | proved cap; searched at cap 26 in the closure; 120 sampled lines (caps 38, 40) checked exact in §4.3 |
| neither | 54,604 | 67.4 % | no proved cap |

So, with the C′(1/6) caps, 9.6 % of the component lines are exact inside the closure and 10.0 % with Round 38's scan; Theorem 2
raises the share with a *proved* cap to 32.6 %, but 14,029 of the P3 lines need cap 48 (m = 4, |W| = 21), out of reach of the ball
search; only the 578 lines with caps 38–44 (m = 3, |W| = 15–18) are within reach. No start word longer than L remained among the C′(1/6)
components after descent, and no C′(1/6) cap exceeded 60.

**Descent.** 3,181 nodes had a start word longer than 26; 3,155 were shortened, 3,121 to length ≤ 26, 2,769 of them into a component
explored earlier (the frames were compared there: no difference outside D). 226 components (Round 38: 230) still record no word of
length ≤ 26: their start words are partners of words of earlier components (descent) or could not be shortened (26 nodes). The plateau
search was never needed.

**FAMOPEN, INFSTAB, HUBOPEN (computed).** 916 FAMOPEN, none connected by the undirected `frozen_connect`; all 916 cases are cases of
earlier certificates (912 FTHREE, 4 MAT lines copied from `certificates/round38_coverage_f3b21u_sep.txt`): certificate
`certificates/round39_undirected_f3b21x_sep.txt`, sepcheck **ALL OK**. 4 INFSTAB classes (Round 37/38's four), each decided by the Round 37
procedure (`round37_exact_infstab_pipeline.sh`: "DECIDED: no element outside D", ALL CHECKS PASSED). 17 HUBOPEN: 14 of the tenth hub
x⁶y²xy² (`ACResearch.Round36.FThreeHub.hub10_sep_general`) and 3 Lemma H; not covered 0.

## 6. Files and reproduction

All new files of this track (nothing else was edited):
- `experiments/round39_undirected_open.cpp`: closure program = `round38_coverage_open.cpp` (md5 d7e17a11bc2e9116525bb8cb1b70e99f) plus
  `--symconnect`, `--descend`, `--e1prime`, the `--c16exact` cap max(L, |start|) + E, and `--conncheck`. Build:
  `g++ -O2 -march=native -std=c++17 -o open39 experiments/round39_undirected_open.cpp` (source md5 c1423b7b714792ef95500738d1d54942).
- `experiments/round39_undirected_run.sh` (closure runs), `experiments/round39_undirected_process.sh` (FAMOPEN → certificate + sepcheck,
  INFSTAB pipeline, HUBOPEN check), `experiments/round39_undirected_t4.py` (T(4) census, brute force and Lemma T4),
  `experiments/round39_undirected_p3.py` (modes `census`, `scan` (exact-cap scan inputs), `fraction` (§5.2 table), `gaining` (§4.3)).
- `certificates/round39_undirected_v22b24u_sep.txt`, `certificates/round39_undirected_v20b25u_sep.txt`,
  `certificates/round39_undirected_v20b26u_sep.txt`, `certificates/round39_undirected_f3b21x_sep.txt`: separation certificates
  (check: `python3 experiments/round36_coord_sepcheck.py FILE` → ALL OK).
- `lean/ACResearch/Round39/UndirT4.lean`: Lemma T4, abstract form (no axioms).
- `results/round39_undirected_runs.txt`: every run's summary lines, sigcompare outputs, descent and exact-cap counters, validation input
  and output, the famballs2 scan output, and md5 sums of signatures and class dumps.

Working directory for the runs: a directory with `seeds/` (from `results/round30_bridgelemma_seeds.tar.gz` and
`results/round36_torus_seeds.tar.gz`), `runs/`, `sep/` and the binaries `open39`, `sepsearch`, `lowindex`, `open37d` of the Round 37
pipelines. Examples: `WD=. experiments/round39_undirected_run.sh ./open39 v20b_b25_L26_u v20b 25 26 --symbfs --symconnect --descend`;
`WD=. experiments/round39_undirected_process.sh v20b25u v20b_b25_L26_u certificates/round37_exact_v20b25_sep.txt`.

## 7. Leads for Round 40

1. **Make the P3 classes exact at scale.** Theorem 2 gives a proved cap to 32.6 % of F₃'s component lines (C′(1/6) alone: 10.0 %),
   to 1,306 V22 lines (C′(1/6): none) and to 3–6 times more classes than C′(1/6) in V20b and E562, but the caps (L + 12 … L + 38) need
   balls of 10⁵–10⁷ words. Two cheap improvements: a per-class excess from the longest products of 2, 3, 4 pieces instead of 2m, 3m,
   4m (Step 5 allows it), and a dedicated packed ball enumerator with a large budget, run over the m = 3 lines (caps 38–44) and the V22
   cap-44/46 lines. Lemma G and the annular classification behind Theorem 2 are the next Lean targets (Lemma T4 is done in
   abstract form).
2. **The families known to be incomplete all fail P3; attack them separately.** All 495 F₃ components whose cap-26 family grows at
   cap 30 (Round 38) fail P3, and 487 even fail C(7). For these, either enumerate reduced annular diagrams of bounded size directly
   (C(5)/C(6) strips), or stop asking for exact families and rely on quotient separation, which decided every FAMOPEN case of this round
   (the undirected `frozen_connect` connected none of its 3,313 searches).
3. **Raise the 120-letter cap on spawned start words, then push the bounds.** E562's closures skip spawned states whose start word is
   longer than 120 letters (17 at bwl 30, 134 at bwl 32); with `--descend` such words can be shortened before they are discarded.
   V20b closed at bwl 26 in 15 minutes (×1.7 in nodes from bwl 25), so V20b bwl 27–28 and E562 bwl 34 are within reach of one
   90-minute run each.

