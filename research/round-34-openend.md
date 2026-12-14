# Round 34, track `openend`: the open-end closure with hub-family teleport and torus re-entry; E334's second escape is a frame coincidence of one hub family

2026-12-13. **No disproof is claimed.** No candidate is eliminated. Nothing below shows that Ŝ(U) is finite for any candidate. Every "nothing found" statement is for an explicitly bounded search, and the bound is stated.

Labels: **Lean** (theorem name), **proved**, **computed** (command + independent second check), **conjectured**, **heuristic**, **external**, **open**.

Notation as in research/round-33-bridge4.md (open-end closure, R_U(t), frames, D) and research/round-33-e977.md (H(A,B,e) = x^A y x^B y^{−e}, Lemma-S partners t = x^a y⁻¹x^{−B}y⁻¹ of type T(2,a+B) and t′ = x^{a+A}y^{−(e+1)}, (e−1)(a−B) − 2(A+B) = ±1). Fam(W,[s]) is the frozen family; by Lemma D it is the set of states (W, s′) with s′ conjugate to s^{±1} in G_W = ⟨x,y | W⟩.

## 0. Summary

| # | Result | Label |
|---|---|---|
| 1 | `experiments/round34_openend_open.cpp` extends the Round 33 open-end closure with four additions: hub-family teleport (Lemma-S partners of every frozen class with a reading H(A,B,e), \|e\| ≥ 2, tested against D and decided by membership search, by an exact Ḡ syllable test, or left as HUBOPEN), torus re-entry, an exact skip of explored components, and seeding by r25orb closures. Regression against Round 33 (V22 run a): identical counts. | computed |
| 2 | Controls. E334 escape 1 is found at its hub o8 (two HUBESC, R = h₁ = [[6,5],[−7,−6]]). E977's import R = [[13,24],[−7,−13]] is found by the open-end closure seeded with the plain cap-34 closure (L 28, depth 4), two caps below the plain search (cap 36). Not found from the base-family teleports (L 24–30, depth 3–7, not both maxima at once) or from the cap-30/32 closures. Correction to Round 33: key test H alone does not fire below cap 36. | computed |
| 3 | E334's second escape h₂ = [[−7,−6],[13,11]] is a frame coincidence of one frozen family of the hub o7 = x²yx²y⁻²: both visits lie in Fam(o7, ·) (explicit 6-move frozen path), and g = h₂⁻¹. Within L ≤ 30 the family contains exactly one T(2,·) relator (R = h₁), so h₂ is not a product of the family's reflections. o7's own Lemma-S partners are separated from the family by A₅ and PSL(2,7). | computed / proved (separations) |
| 4 | The coincidence test finds h₂⁻¹ from the o7 node at family depth 4 (L 24), against 16 families along the certificate. From the escape-1 hub node it finds h₁h₂^{±1}h₁ at the same bounds. | computed (two runs; no certificate) |
| 5 | For classes whose R(U) has an element of order 3 or 6 (the six candidates and E562), a loop escape implies a T(2,·) reflection outside D (R28 Theorem 1.1). So the reflection test remains complete in principle there; the coincidence test may reach an escape earlier. | proved (from R28 Thm 1.1) |
| 6 | Six candidates and E562, runs A (base-family teleports, L 26, depth 5/4, and again with depth 20) and C (closure-seeded, L 26, depth 3/2): **no escape, no coincidence outside D, no HUBESC.** With depth 20 the closures of E562, V22, V20a and V20c *close* (no new node after depth 4, 15, 8, 14), so within their wl/bwl/L/budget bounds they are exhaustive at every family depth. They close again at L 30 (E562, V20a) and L 28 (V22); V22 at L 30 and V20c at L 28 did not finish in 300 s. F₃ closes without torus re-entry. All 6,295 torus-hub tests with R ∉ D are separated exactly in Ḡ. All 10 distinct non-torus HUBOPEN cases (V22 3, V20b 3, F₃ 4) are separated by explicit finite quotients (PSL(2,25), PSL(2,11), A₇, A₅). Exact bounds in §4. U₁₈ᵃ had BFS budget hits (18 in run A, 6 in run C). | computed (bounded) / proved (separations) |
| 7 | V22, V20b and F₃ share a hub H_k = x^{k+1}yx^{−k}y^{−4} (k = 6, 5, 3) with family partner xy⁻¹xy⁻⁶; all its Lemma-S partners are separated. | computed (3 instances) |

Nothing here eliminates a candidate or proves finiteness of any Ŝ(U). The negative results ("no escape") are checked in two ways. On a shared run the program reproduces Round 33 exactly, and it finds the known escapes of E334 and E977 (controls). There is no independent re-implementation of the closure. The positive separations (HUBSEP, HUBOPEN) are checked independently.

## 1. The extended closure (`experiments/round34_openend_open.cpp`)

The program is `experiments/round33_bridge4_open.cpp` with four additions. The word code, Whitehead canonical form, torus test, frozen BFS, frames and the reflection test are unchanged.

1. **Hub-family teleport (`--hub`).**
   - For every frozen class W met, the program lists all readings W ≅ H(A,B,e) with |e| ≥ 2. It does a BFS over the Whitehead-minimal level of W and tests the 4-syllable shape on every rotation of every level word and of its inverse.
   - The automorphism ψ with ψ(H(A,B,e)) ~ W^{±1} is re-checked by substitution. The count of failed re-checks is printed; it was 0 in every run.
   - For each reading it computes the unimodular Lemma-S partners t, and t′ when t′ is of type T(2,·) (|a+A| = 2, Corollary S′), as words in W's coordinates.
   - For a node (W, s) with frame F, the reflection the partner *would* carry is R = F μ(φ_t)⁻¹ B₀ μ(φ_t) F⁻¹. If (W, t) lies in Fam(W, [s]), then R ∈ Ŝ(U) (Lean `hidden_mem_stab`, as in Round 33 §2.1).
   - If R ∉ D, membership is decided positively by the node's own BFS ball, or by a bidirectional frozen BFS (partner cap max(|s|,|t|) + `--hslack`, budget `--hbudget`). A positive answer is an explicit chain, hence an exact escape (**HUBESC**).
   - When W is a torus word x^P y^Q, the program applies an exact negative test: the cyclic syllable lengths of s and t in Ḡ = ℤ/P ∗ ℤ/Q must agree, since conjugate elements of G_W, or an element and its inverse, have equal cyclic length there (**HUBSEP**; proved, elementary).
   - The extra search is skipped when it cannot help: the node's BFS explored the whole component of s among words of length ≤ L, and the partner cap is ≤ L. This skip is exact.
   - Every other case is printed as **HUBOPEN** (W, s, t, R), to be separated by finite quotients.
2. **Re-entry into torus families (`--reenter`, `--redepth`, `--twl`).**
   - Every T(2,P) relator t met in a state (W, t) with frame F becomes a new node with t frozen: (x^P y², ν(W)) with frame F μ(ν)⁻¹, where ν(t) = x^P y². This covers end states and hub partners shown to be members.
   - Its family is searched like any other. So new T(2,·) families met on the way (E72's t₁₉ family is one) are continued, not ended.
3. **Exact skip of explored components.**
   - A node whose start word was already visited by an earlier BFS of the same class lies in an explored component of the length-≤ L graph.
   - Its frame is compared with the recorded frame (a difference is a frame coincidence), and its BFS is skipped.
   - Regression on V22 run a of Round 33 (wl 21, L 26, depth 3): **identical** node counts by depth (337/298/75), classes (457) and recorded states (9106). The new code does 491 BFS instead of 710. The end-state counts drop from 670 to 474 only because repeated components are no longer counted twice. **computed**
4. **Seeding by closures (`--nodes FILE`).**
   - `experiments/round34_openend_ckpt2nodes.py` exports every stored orbit (w₁, w₂, F) of an r25orb checkpoint as two start states, (W, s) = (w₁, w₂) and (w₂, w₁).
   - Plain or teleport closures (exhaustive by canonical length) thereby become the start set of the open-end closure (exhaustive by frozen runs). The two searches cover different states, and this mode combines them.

`--connect W a b L budget` runs one bidirectional frozen BFS and prints the path.
`--notorusgiven` skips given start states whose frozen relator is a torus word (used for V20b run C, §4).

**What a run exhausts.** Fix the parameters (seeds, wl, bwl, L, budget, depth, re-entry depth, hslack, hbudget). A run covers every chain of at most `depth` frozen families (plain switches, torus re-entries, hub-partner re-entries) that starts at a seed state, keeps each frozen run inside the length-L ball (in the frame where its frozen relator is canonical) and switches only to non-torus relators of WL ≤ bwl (T(2,P) relators with P + 2 ≤ twl for re-entry). Along such chains:
- every T(2,·) relator met has its R_U tested against D;
- every state met twice has its two frames compared;
- every Lemma-S partner of every hub met is tested as above.

This holds provided no BFS hit its budget; budget hits are reported. Two further limits:
- States of torus re-entry families are recorded by their cyclic normal form only, without the stabiliser normalisation used for other classes. A coincidence inside a torus family can therefore be missed. This makes the coincidence test less complete there; it cannot create a false coincidence.
- The torus test inside the program stops after 400 words of a Whitehead level. The largest such level of a torus word x^P y^Q with P, Q ≤ 41 has 84 words, so every torus class of Whitehead length ≤ 43 is recognised (computed with `LEVELCHECK=1`); the runs only meet classes of Whitehead length ≤ 40. Runs print how often the cap stopped the test ("torus tests stopped at the level cap"); the count was 0 wherever it is printed. The run-A runs of V22, V20a, V20c and U₁₈ᵃ were made before the cap was introduced, with the uncapped search.

Nothing is claimed beyond these bounds.

## 2. Controls (computed)

All control outputs are in `results/round34_openend_e977.txt`, `results/round34_openend_e334.txt` and `results/round34_openend_controls.txt`.

### 2.1 E334 escape 1 at its hub (o8)

- Start state: the certificate state 86 of `certificates/round28_finiteness_e334_escape_1.json`, i.e. (xYxYxyXyXyXXyXy, yXyx…XX) with frame I. Its frozen relator is in the class o8 = xxxyxxYY = H(3,2,2).
- With `--hub` (depth 1, L 24) the hub teleport fires twice (**HUBESC**). The Lemma-S partners T(2,15) = x¹³YX²Y ((A,B,e,a) = (3,2,2,13)) and T(2,17) ((−2,−3,2,−14)) both lie in the BFS ball of the family and give R = [[6,5],[−7,−6]] = h₁. This is the certified escape-1 element.
- The other two partners (T(2,13), and T(2,15) of the second reading) carry R = [[4,3],[−5,−4]] and stay HUBOPEN (partner cap 25, budget 100,000).
- From E334's base-family teleports (A c28: 712 lines, B c28: 14 lines; wl 18, L 26, depth 2), h₁ appears already at family length 2 in the family of the hub o7 = xxyxxYY. There the T(2,15) relator is x¹²YX³Y, which is *not* a Lemma-S partner of o7 (o7's partners are x¹¹YX²Y and x⁹YX²Y; see §3).

### 2.2 E977 (computed; corrects a reading of Round 33)

| search | bound | E977's escape found? |
|---|---|---|
| plain closure (r25orb, store c+2, prodcap c+12) | caps 30, 32, 34, 35 | no; finite (4) |
| plain closure | cap 36 | yes (INFINITE; as in Round 32) |
| key test H (Round 33 script) on the plain closure | caps 32, 34, 35 (all orbits) | no: 24 / 48 / 100 hub-relator occurrences, every partner reflection in D |
| teleport-seeded closure (base families at cap 30, 266 lines) + key test H | caps 30, 32, 34 | no (the same orbit counts as the plain closure) |
| open-end closure from the base-family teleports, with hub teleport | wl 19, bwl 19–24, L 24–30, depth 3–7, re-entry at L 26/28 (depth 6) | no: the hub families of o10 = xxxxyxxxYY and o9 are never entered (up to 3,232 classes and 114,276 BFS states) |
| open-end closure seeded by the plain cap-30 or cap-32 closure (126 / 540 start states) | wl 40, bwl 26, L 28, depth 4 and 6, re-entry, hub | no |
| **open-end closure seeded by the plain cap-34 closure** (1059 orbits, 2118 start states) | wl 40, bwl 26, **L 28, depth 4**, re-entry, hub (59 s) | **yes**: 5 escapes, all with R = [[13,24],[−7,−13]]: 3 T(2,21)/T(2,23) end states with R ∉ D (two in Fam(o10, ·), one in the family of x⁴yx⁴y⁻²) and 2 HUBESC at the o10 node (Lemma-S partners x¹⁸YX³Y, (A,B,e,a) = (4,3,2,18), and x¹⁹YX⁴Y, (−3,−4,2,−19), both in the BFS ball) |

- The matrix [[13,24],[−7,−13]] is exactly the matrix of Round 33's two certified reflection imports (`certificates/round33_e977_refl_t21.json`, `_t23.json`).
- The chain has 4 frozen families. It starts at a stored orbit of the cap-34 closure: xxxyxyxYxxYXXXyXYY → xxxyxYxxYXXXyxyXXyXYY → xxxyxxxYXXXyXYXXXyXYY → o10. The frames are [[2,1],[−1,0]], [[2,1],[−1,0]], [[2,3],[−1,−2]] and [[2,9],[−1,−4]].
- So the extended closure detects E977 at plain cap 34 plus open-end bounds (L 28, depth 4), two below the plain cap 36.
- **Correction.** Round 33 said key test H "fires at canonical length 26–27 while the plain search needs cap 36". The hub orbits of length 26–27 (orbits 13796, 13824, 13979 of the cap-36 closure) are reached by the closure only through states of length 36. At cap 35 the closure holds a single orbit of length 26, and key test H finds no outside-D partner at caps ≤ 35. So key test H alone does not lower the cap. The open-end continuation from the cap-34 closure is what lowers it.
- The partner classes of the hub orbits (xxxxyyxxxYYYY, xxxyXXXyxxxYYY, xxxxyyyXyXyyy) are reached from the cap-34 closure at depth 3–4. They are never met from the base-family teleports. In the open-end closure E977's import therefore sits behind the plain closure, not behind the base families.

## 3. E334's second escape: a frame coincidence of one hub family (decisive question 3)

Certificate `certificates/round28_finiteness_e334_escape_2.json`: h₂ = [[−7,−6],[13,11]], hyperbolic. Round 33 located the frame change between two visits of the hub class o7 = x²yx²y⁻² = H(2,2,2): states 37–49 and 133–166.

| # | Statement | Label |
|---|---|---|
| 1 | **The two o7 visits lie in one frozen family.** Normalise the certificate states 37 (o7-class relator YxYxxYxYXyX, frame I) and 133 (yXyyXyxYYxYYxYYxYYxYYxYYxYYxyXyyX, frame I) with the program's own Whitehead normal form. This gives (xxyxxYY, xxxxYXXyXXyXXyXXyXXyXYY) with frame [[1,2],[−1,−1]], and (xxyxxYY, xxxxxxxxYXXyXXXyXXY) with frame [[1,8],[−2,−15]]. These frames are N₁⁻¹ and N₂⁻¹ of Round 33 up to ±I. A 6-move frozen path joins the two partners inside Fam(o7, ·), through words of length ≤ 23. | **computed** (`--connect`; path re-checked by the independent `round33_bridge4_pathcheck.py`: valid; the end words equal Round 33's hub-coordinate partners as cyclic words) |
| 2 | **h₂ is the frame coincidence of that family.** The closure started at the two normalised states (L 24) reports exactly one coincidence, g = F₂F₁⁻¹ = [[11,6],[−13,−7]] = h₂⁻¹. So escape 2 is a loop of 15 non-torus families (o12, o13, o12, o15, o14, o15, o32, o17, o15, o14, o13, o12, o11, o8, o13) that leaves the o7 family and comes back to it with a hyperbolic frame change. It is the coincidence test of the open-end closure, at family depth 16. | **computed** (two independent derivations: from the certificate words, and from Round 33's normalisers) |
| 3 | **h₂ is not a product of reflections of T(2,·) relators of this family**, within words of length ≤ 30. BFS of the family component (complete, budget not hit): 6,857 states at L 24, 274,649 at L 28 and 1,683,869 at L 30. It contains **exactly one** T(2,·) relator, x¹²YX³Y (T(2,15)), with R_U = h₁ = [[6,5],[−7,−6]]. The reflections available in this ball generate ⟨±I, h₁⟩ (order 4), which does not contain the hyperbolic h₂. | **computed** (bounded) |
| 4 | **o7's own Lemma-S partners are not in the family.** x¹¹YX²Y (T(2,13); R = h₁) is separated from the family's partner by A₅: images of order 5 in different classes. x⁹YX²Y (T(2,11)) is separated by PSL(2,7): orders 7 and 4. The T(2,15) member x¹²YX³Y is correctly not separated (control). | **proved** (explicit epimorphisms; GAP `round33_e977_quotsep.g`, independent permutation check `round33_e977_permcheck.py`: both separated) |
| 5 | h₂ has determinant 1 and trace 4, so it is hyperbolic and lies in no finite subgroup of GL₂(ℤ); in particular h₂ ∉ ⟨±I, h₁⟩. For the record, h₂h₁ = [[0,1],[1,−1]]. | computed (arithmetic) |

**What this means.**
- (proved, from R28 Theorem 1.1) For a class whose reflection group R(U) contains an element of order 3 or 6 (all six candidates and E562), Ŝ(U) is finite iff R(U) ⊆ D. So a hub-family loop with monodromy g ∉ D can only exist in such a class if some T(2,·) relator of the class has R_U ∉ D. For the candidates the loop mechanism is therefore never the *only* witness: the reflection test of the closure stays complete in principle.
- E334 can escape by a pure loop only because its local group {±I} has no element of order 3 or 6.
- The key test for this mechanism is the coincidence test of the open-end closure: a frozen family met twice with frames in different D-cosets. It is exact and already part of every run below. Along the certificate the two visits are 16 families apart, but the closure finds h₂ from the o7 node at family depth 4 (§5).

## 4. The six candidates and E562 (decisive questions 1 and 2)

Every run below uses `--hub` (hub teleport with Lemma-S partners), budget 20,000 states per frozen BFS, `--hslack 4`, `--hbudget 30000`, and L = 26 (all frozen runs inside the length-26 ball of the frame in which the frozen relator is Whitehead-minimal).

- **Run A (from the base-family teleports).**
  - Seeds: the Round 30 teleport seed files (`results/round30_bridgelemma_seeds.tar.gz`: u18a f0 c30 / f1 c32, v20a f0 c30 / f1 c32, v20b, v20c, v22 f0 c28 / f1 c28), the Round 33 F₃ seeds (f3 A c28 / B c30), and E562 seeds made with `round30_famenum` (A c30, B c29).
  - Depth 5 (F₃: 4). Torus re-entry (`--reenter --twl 40`, unlimited re-entry depth) for V22, V20a, V20c, U₁₈ᵃ and E562. V20b and F₃ ran without re-entry (§6).
- **Run C (closure-seeded, the mode that found E977 in §2.2).**
  - Start states: every orbit of the Round 30 teleport closures, both orderings (`round34_openend_ckpt2nodes.py`). The closures are V22 c28, V20a c32, V20b c28, V20c c28, U₁₈ᵃ c30 (orbits of canonical length ≤ 28 only), and E562 c32 (Round 33).
  - wl 40, bwl 24, depth 3 (U₁₈ᵃ: 2). Torus re-entry with `--redepth 2` for V22 and E562; none for the others.

| class | run | wl / bwl | start nodes | nodes (by depth) | classes | frozen BFS (budget hits) | Lemma-S tests: R ∈ D / Ḡ-separated / HUBOPEN | T(2,·) end states (all R ∈ D) | time |
|---|---|---|---|---|---|---|---|---|---|
| V22 | A | 21 / 22 | 337 | 2554 (337/978/905/287/47), 827 re-entry | 1198 | 2101 (0) | 773 / 0 / 3 | 1268 | 6 s |
| V20a | A | 21 / 22 | 405 | 1724 (405/869/338/51/61), 299 re-entry | 675 | 994 (0) | 0 / 161 / 0 | 799 | 7 s |
| V20b | A, no re-entry | 21 / 22 | 1681 | 11208 (1681/6489/2481/404/153) | 6688 | 7046 (0) | 5 / 0 / 3 | 6922 | 50 s |
| V20c | A | 21 / 22 | 368 | 3504 (368/1899/1041/180/16), 717 re-entry | 1257 | 1981 (0) | 0 / 492 / 0 | 1445 | 155 s |
| U₁₈ᵃ | A | 20 / 20 | 1835 | 4456 (1835/2311/190/94/26), 96 re-entry | 1966 | 2115 (**18**) | 0 / 36 / 0 | 2067 | 137 s |
| F₃ | A, no re-entry, depth 4 | 16 / 18 | 896 | 6757 (896/3837/1812/212) | 3802 | 3940 (0) | 9 / 0 / 4 | 3694 | 126 s |
| E562 | A | 22 / 22 | 12 | 51 (12/25/13/1), 16 re-entry | 26 | 40 (0) | 0 / 16 / 0 | 28 | 0 s |
| V22 | C | 40 / 24 | 2412 | 9947 (2412/5127/2408), 68 re-entry | 5300 | 7402 (0) | 1166 / 0 / 3 | 6131 | 15 s |
| V20a | C | 40 / 24 | 3996 | 8950 (3996/4350/604) | 2911 | 4934 (0) | 0 / 1641 / 0 | 3276 | 12 s |
| V20c | C | 40 / 24 | 3816 | 19433 (3816/12279/3338) | 7076 | 9352 (0) | 0 / 1904 / 0 | 7588 | 36 s |
| E562 | C | 40 / 24 | 564 | 832 (564/266/2), 82 re-entry | 285 | 652 (0) | 0 / 365 / 0 | 377 | 1 s |
| V20b | C, `--notorusgiven` | 40 / 24 | 7309 (7311 torus start states skipped) | 64362 (7309/38072/18981) | 33272 | 40161 (0) | 5 / 0 / 3 | 39371 | 103 s |
| U₁₈ᵃ | C (orbits ≤ 28), depth 2 | 40 / 24 | 3614 | 55379 (3614/51765) | 36554 | 38395 (**6**) | 0 / 1680 / 0 | 36339 | 138 s |

**Results of runs A and C** (computed, bounded as stated; reproduction in §7):

- **No escape.** No T(2,·) end state with R_U ∉ D, no frame coincidence outside D, and no hub partner shown to be a member with R ∉ D (HUBESC 0) in any run. All seed reflections are in D as well.
- **Torus hubs.** In V20a, V20c, U₁₈ᵃ and E562 every hub test with R ∉ D comes from a torus hub (x⁵y² or x⁷y², with the T(2,3) partner xyxyxY or its analogue). Every one of these tests is separated exactly in Ḡ (HUBSEP; 6,295 tests in total). The printed HUBSEP lines (the first 20 per run, 156 lines) were recomputed by the independent script `experiments/round34_openend_gbarcheck.py`: all confirmed.
- **Non-torus hubs.** All non-torus hubs with R ∉ D left 10 distinct undecided cases (HUBOPEN): 3 in V22, 3 in V20b, 4 in F₃ (runs A and C give the same cases for V22 and V20b). All 10 are **separated by explicit finite quotients** (proved: GAP `round33_e977_quotsep.g` with the case files written by `experiments/round34_openend_hubcases.py`, then the independent permutation check `round33_e977_permcheck.py`, which recomputes H(a,b) = 1 and the conjugacy class of u by closure):

| class | hub W | family partner s | Lemma-S partner t | separating quotient (orders of s, t) |
|---|---|---|---|---|
| V22 | x⁷yx⁻⁶y⁻⁴ = H(7,−6,4) | xy⁻¹xy⁻⁶ | x⁶y⁻¹x⁻⁵y⁻¹ (T(2,11)), x²y⁻⁵ (t′, T(2,5)), x⁸y⁻¹x⁻⁷y⁻¹ (T(2,15)) | PSL(2,25), order 7800 (13, 13; different classes) |
| V20b | x⁶yx⁻⁵y⁻⁴ = H(6,−5,4) | xy⁻¹xy⁻⁶ | x⁵y⁻¹x⁻⁴y⁻¹ (T(2,9)), x²y⁻⁵ (t′), x⁷y⁻¹x⁻⁶y⁻¹ (T(2,13)) | PSL(2,11) (3, 11) |
| F₃ | x⁴yx⁻³y⁻⁴ = H(4,−3,4) | xy⁻¹xy⁻⁶ | x³y⁻¹x⁻²y⁻¹ (T(2,5)), x²y⁻⁵ (t′), x⁵y⁻¹x⁻⁴y⁻¹ (T(2,9)) | A₇ (3, 7) |
| F₃ | x⁶y²xy² | x²yx²yx²yx²yx²yxyxy | xy²xy⁻¹ (T(2,3)) | A₅ (5, 1) |

- **A uniform hub in three candidates (observed, 3 instances).** V22, V20b and F₃ all meet the hub H_k = x^{k+1}yx^{−k}y^{−4} (k = 6, 5, 3) with the same family partner xy⁻¹xy⁻⁶. Its Lemma-S partners are x^k y⁻¹x^{1−k}y⁻¹ (T(2,2k−1)), x^{k+2}y⁻¹x^{−k−1}y⁻¹ (T(2,2k+3)) and t′ = x²y⁻⁵. In all three classes all three partners are separated from the family. So this hub is not an escape route at any of the three, although R ∉ D for each partner.
- **What the runs exhaust.** These are the chains described in §1 ("What a run exhausts") with the parameters in the table. Exceptions:
  - U₁₈ᵃ: 18 frozen BFS in run A and 6 in run C hit the budget of 20,000 states, so those families are incomplete;
  - V20b and F₃ run A: the torus families were not re-entered;
  - V20b run C: the 7,311 start states with a torus frozen relator were skipped;
  - U₁₈ᵃ run C: only the 1,807 closure orbits of canonical length ≤ 28 were used, at depth 2.

### 4.1 Run A with depth 20: four of the closures close

Run A was repeated with `--depth 20` (all other parameters unchanged; final binary). A closure **closes** when some depth below 20 creates no new node. Then every chain of frozen families of *any* length that stays inside the bounds has been followed.

| class | re-entry | depth reached | nodes | classes | frozen BFS (budget hits) | Lemma-S tests: in D / Ḡ-separated / HUBOPEN | T(2,·) end states (all in D) | closed? |
|---|---|---|---|---|---|---|---|---|
| E562 | yes | 4 | 51 | 26 | 40 (0) | 0 / 16 / 0 | 28 | **yes** |
| V22 | yes | 15 | 2742 (919 re-entry) | 1273 | 2273 (0) | 863 / 0 / 3 | 1349 | **yes** |
| V20a | yes | 8 | 1799 (355 re-entry) | 691 | 1068 (0) | 0 / 161 / 0 | 815 | **yes** |
| V20c | yes | 14 | 3595 (757 re-entry) | 1287 | 2052 (0) | 0 / 525 / 0 | 1490 | **yes** |
| F₃ | no | 6 | 6804 | 3838 | 3980 (0) | 9 / 0 / 4 | 3734 | yes, but without torus re-entry |
| U₁₈ᵃ | yes | 12 | 4502 (129 re-entry) | 1975 | 2159 (**19**) | 0 / 44 / 0 | 2078 | no: budget hits |
| V20b | no | 20 (19 new nodes at depth 20) | 11899 | 7339 | 7714 (0) | 5 / 0 / 3 | 7591 | no |

- In every run: no reflection outside D, no coincidence outside D, no HUBESC, and no state skipped for length (the "longer than 120" counter is 0). The HUBOPEN cases are the same 10 cases already separated in §4.
- **Larger L (depth 30, other parameters as in run A).** Every finished run closes again, with no escape, no coincidence outside D, no HUBESC, no budget hit, and the same HUBOPEN cases:

| class | L | depth reached | nodes | classes | BFS states | T(2,·) end states (all in D) | time |
|---|---|---|---|---|---|---|---|
| E562 | 30 | 4 | 51 | 26 | 3018 | 28 | 1 s |
| V20a | 28 | 8 | 1823 | 706 | 49997 | 859 | 11 s |
| V20a | 30 | 8 | 1844 | 716 | 395215 | 864 | 69 s |
| V22 | 28 | 15 | 3287 (1007 re-entry) | 1447 | 85016 | 1552 | 21 s |
| V22 | 30 | not finished: stopped by the 300 s limit after 500 of at least 1741 nodes | | | | | |
| V20c | 28 | not finished: stopped by the 300 s limit after 3500 of at least 3663 nodes | | | | | |

- **Statement (computed, bounded).** For E562, V22, V20a and V20c, the open-end closure from the base-family teleports is finite and contains no escape within these bounds:
  - start partners of Whitehead length ≤ wl;
  - switches to non-torus relators of Whitehead length ≤ bwl;
  - frozen runs inside the length-L ball, with L = 30 for E562 and V20a, L = 28 for V22 and L = 26 for V20c;
  - re-entry into T(2,P) families with P + 2 ≤ 40;
  - BFS budget 20,000, never hit.
  
  The same holds for F₃ without torus re-entry.
- These are bounds on wl, bwl and L, not on depth. So at these bounds more depth cannot help for these four classes; only larger wl, bwl or L, or other seeds, can. This is a computed bound, not finiteness of Ŝ(U). It also does not cover states outside the open-end closure, for example those reached only through a plain closure (run C) or through families whose frozen relator exceeds bwl.

## 5. E334: the coincidence test finds h₂ at family depth 4 (decisive question 3, continued)

Start: the o7 node of §3 (certificate state 37 of escape 2, frame I), D = {±I}; wl 16, bwl 18, L 24, budget 100,000 per frozen BFS, depth 4, no hub tests, every coincidence printed (41 s).

| # | Statement | Label |
|---|---|---|
| 1 | The run is complete within its bounds: 1125 nodes (1/55/523/546 by depth), 645 classes, 744 frozen BFS, no budget hit. | computed |
| 2 | It reports 6094 frame coincidences outside D and 99 T(2,·) end states with R ∉ D (all R = h₁). The coincidence elements are exactly two: h₁ = [[6,5],[−7,−6]] (6091 times) and **h₂⁻¹ = [[11,6],[−13,−7]] (3 times, up to sign)**. | computed (one run; the element equals the certified h₂⁻¹ of §3 row 2) |
| 3 | The three h₂⁻¹ coincidences are met at depth 4, on chains o7 → o8 (frame [[1,8],[−1,−9]]) → third family → fourth family. Each reaches a state recorded by an earlier node of depth ≤ 4 with a frame in a different D-coset (detected through the exact component skip of §1). So the loop through o7 has at most 8 families, against 16 along the certificate. | computed |
| 4 | **Second derivation.** The same test from the escape-1 hub node (certificate state 86 of escape 1, frame I; same bounds, 15 s; complete, 1169 nodes, no budget hit) gives exactly three coincidence elements: h₁ (24,580 times), [[1,1],[−6,−5]] = −h₁h₂⁻¹h₁ (9 times) and [[5,1],[−6,−1]] = h₁h₂h₁ (3 times). So a different start state from a different certificate yields conjugates of h₂^{±1} by the certified h₁. | computed (arithmetic of the identities checked) |
| 5 | An earlier run of the o7 node with hub tests and depth 5 was stopped by its time limit (420 s) during depth 5. Its print cap (30 lines) was reached, and all 23 coincidences it printed are h₁. This run is superseded by row 2. | computed (partial) |

- So E334's hyperbolic escape is found by the coincidence test of the open-end closure at small bounds (depth 4, L 24), from the hub family where Round 33 located it.
- This supports the coincidence test as the key test for the loop mechanism. Every candidate run of §4 includes it, and none reported a coincidence outside D.
- **Not done:** the depth-4 loops were not turned into AC certificates. Their checks are the agreement with the certified h₂⁻¹ and the second derivation (row 4); neither is a verifier replay. E334 is already eliminated by the Round 28 certificates, so this is a control, not a new result about E334.

## 6. What was not done, and the exact bounds reached

- **FL2-open (`--open2`) made selective with the Round 33 filters:** not done. FL2-open lives in `experiments/round33_bridge4_fl2.cpp` (Round 33 §6.2: 1.58 million open candidates on E72 with the current filters). It was not ported into the open-end program and not run.
- **L ≥ 28 for the candidates:** reached only in run A for V22 (L 28), V20a (L 30) and E562 (L 30), where the closures close (§4.1). V22 at L 30 and V20c at L 28 did not finish in 300 s. U₁₈ᵃ, V20b and F₃ stayed at L 26, and run C used L 26 with depth 3 (U₁₈ᵃ: 2). A V22 run at L 30, depth 7 did not finish in 10 minutes and was stopped. Frozen words of length 32–34 were not reached anywhere; the largest L used is 30 (the E334 family ball of §3 and E977's controls).
- **Torus re-entry for V20b and F₃:** not done in run A. In V20b many re-entered torus families hit the BFS budget, and the run did not finish in 20 minutes, even after the speed fixes in the program (stab-orbit recording off for torus families, torus level search capped at 400 words: the largest Whitehead-minimal level of x^P y^Q with P, Q ≤ 41 has 84 words). In run C of V20b the start states with a torus frozen relator were skipped (`--notorusgiven`) for the same reason.
- **Run C at higher closure caps:** not done. The candidate closures used are the Round 30 teleport closures at caps 28–32. For E977 the closure-seeded open-end run needed the plain cap-34 closure; cap 30 and cap 32 were not enough (§2.2). The corresponding cap for each candidate is unknown.
- **No Lean file** was written in this track. No new certificate was needed: the only escapes found are the known E977 import and the known E334 escapes, which are already certified (Round 33 and Round 28).

## 7. Files and reproduction

Files written by this track:
- `research/round-34-openend.md` (this report).
- `experiments/round34_openend_open.cpp`: the open-end closure with hub teleport, torus re-entry, exact component skip, closure seeding, `--connect`, `--notorusgiven`.
- `experiments/round34_openend_ckpt2nodes.py`: exports the orbits of an r25orb checkpoint as start states.
- `experiments/round34_openend_hubcases.py`: collects and deduplicates HUBOPEN lines into GAP case files.
- `experiments/round34_openend_gbarcheck.py`: independent check of the exact Ḡ separations (HUBSEP).
- `results/round34_openend_e977.txt`, `results/round34_openend_e334.txt`, `results/round34_openend_candidates.txt`, `results/round34_openend_controls.txt`.

Reproduction (from the repository root; scratch directory for binaries and checkpoints):

```
g++ -O2 -std=c++17 -o open34 experiments/round34_openend_open.cpp
# regression against Round 33 (V22 run a): identical node and state counts
./open34 --ref "1,3,0,-1;-1,0,1,1;-1,0,0,-1" --wl 21 --bwl 21 --L 26 --budget 20000 --depth 3 v22_f0_c28.seeds v22_f1_c28.seeds
# E334 escape 1 at the hub o8 (certificate state 86)
./open34 --ref 1,0,0,1 --node 'xYxYxyXyXyXXyXy,yXyxYxYxYxYxyXyXyXyXyXyXyxYxYxYXyXyXX,1,0,0,1' --L 24 --budget 3000000 --depth 1 --hub
# E334 escape 2: the two o7 visits and their coincidence (certificate states 37 and 133)
./open34 --ref 1,0,0,1 --node 'YxYxxYxYXyX,xYxxYYYYYYxYxyXyXy,1,0,0,1' --node 'yXyyXyxYYxYYxYYxYYxYYxYYxYYxyXyyX,XyyXyxYYxYYxYYxYYxyXyyX,1,0,0,1' --L 24 --budget 3000000 --depth 1
# E977 found by the closure-seeded open-end run (plain closure at cap 34 as in results/round34_openend_e977.txt)
python3 experiments/round34_openend_ckpt2nodes.py e977_plain_c34.ckpt 99 > e977_c34_nodes.txt
./open34 --ref "<E977 D>" --nodes e977_c34_nodes.txt --wl 40 --bwl 26 --L 28 --budget 20000 --depth 4 --reenter --hub
# candidates: run A, run C, run A with depth 20 and run A at L 28/30: commands and parameters in results/round34_openend_candidates.txt
```

The exact E977 command line, with its reference group, is in `results/round34_openend_e977.txt`. The r25orb closures (plain and teleport) are made by the commands of research/round-30-bridgelemma.md §7 and results/round34_openend_e977.txt. Run times are for the shared 4-vCPU machine, under `nice -n 10` and `ulimit -v 3000000`.

## 8. Leads for Round 35

1. **Closure-seeded open-end runs from higher-cap closures (heuristic, with a positive control).** E977's escape appeared when the open-end closure (L 28, depth 4) was seeded by the plain cap-34 closure. Cap 30 and cap 32 were not enough. For the candidates only the Round 30 teleport closures at caps 28–32 were used. The next step is to extend each candidate's closure by 2–4 caps, starting with the smaller classes V22, V20a and V20c, and to seed run C from it with L 28, depth 4 and re-entry.
2. **Push the bounds of the closed closures (heuristic).** The run-A closures of V22, V20a, V20c and E562 close at L 26, so depth is no longer the limit there; wl, bwl and L are. Rerun them with depth 30 at L 28–30 and bwl 24–26, and check again that each closes. V22 at L 30 with depth 7 did not finish in 10 minutes, so this needs the family-level bookkeeping below.
   - Record states per frozen-family component, so that each component is identified once and switches between components carry frames.
   - Search the resulting family graph for cycles whose monodromy lies outside D. E334's hyperbolic escape appears as such a cycle at family depth 4 (§5).
   - Turn the E334 depth-4 loop into an AC certificate, as a check of the coincidence path (not done here).
3. **A uniform separation lemma for the hub H_k = x^{k+1}yx^{−k}y^{−4} with partner xy⁻¹xy⁻⁶ (open).** In V22, V20b and F₃ this is the only non-torus hub whose partner reflections lie outside D, and every partner is separated by a finite quotient (PSL(2,25), PSL(2,11), A₇). A proof that the family partner is never conjugate to x^k y⁻¹x^{1−k}y⁻¹, x^{k+2}y⁻¹x^{−k−1}y⁻¹ or x²y⁻⁵ (up to inversion) in G_{H_k}, for all k, would remove this hub from all three classes at every bound. The fallback is to port FL2-open with the Round 33 filters into the open-end program (§6).
