# Round 33, track `bridge4`: validated bridge tests — why the family-length-3 test cannot see E72, an exact open-end test that does, and scaled runs on the six candidates

2026-12-13. **No disproof is claimed.** Nothing below shows that Ŝ(U) is finite for any candidate. Every "nothing found" statement is for an explicitly bounded search and says what was exhausted.

Notation as in research/round-30-bridgelemma.md (states, frames, Theorem T, Lemma D), research/round-28-finiteness.md (Ŝ(U), D, Theorem 1.1) and research/round-32-bridge3.md (family-length-2/3 test, halves).

## 0. Summary

| # | Statement | Label |
|---|---|---|
| 1 | **The family-length-2/3 test of Rounds 31–32 cannot re-find E72's escape at any teleport cap.** That test only joins two teleport states *of the seed (base) families*. E72's half-bridge ends at (t₁₉, o14), which lies in a T(2,3) family with a different key (Round 32 mech2 §1.3). In the frame where o14 is canonical, t₁₉ has length 9, so this end state has canonical length ≤ 14 + 9 = 23; yet o14 is not a partner class of the cap-23 teleport of either base family. So the end state is not in a base family at all, and raising the cap to 27–28 (the Round 32 diagnosis) cannot help. FL3 "no candidate" statements of Round 32 are therefore statements about seed-to-seed chains only, and E72-type reflection imports were never tested by them. | **computed** (certificate replay + normalisation; class dump of the cap-23 teleport; key difference from Round 32 mech2) |
| 2 | **New exact test: the open-end frozen closure** (`experiments/round33_bridge4_open.cpp`). Starting at every teleport seed, it walks frozen families by breadth-first search (exact AC moves), switches the frozen relator to any non-torus word met (family length +1), and tests (a) the hidden reflection R_U(t) = F μ(φ_t)⁻¹ [[1,−P],[0,−1]] μ(φ_t) F⁻¹ of **every** T(2,P) relator t met, against D (Round 28 Theorem 1.1), and (b) every frame coincidence. It needs no quotient filters and produces no candidates: a hit is an escape by an explicit chain, a miss is a bounded statement. | **proved** (the reflection lemma, §2.1) + implementation **computed** |
| 3 | **Controls: the open-end closure re-finds the certified escapes of E72, E334 and E59.** E72: the reflection [[37,19],[−72,−37]] of Round 30's certificate (Round 32: ρ_{t₁₉}), at family length 1 (through the fake-torus family o9), 2 (o9 → o14) and 3 (o11 → o15′ → o14, the frozen relators of the certificate). E334: exactly the certified escape element h₁ = [[6,5],[−7,−6]] (a T(2,15) reflection), already at family length 2 (through the hub x²yx²y⁻²) instead of the certificate's 12 families. E59: the two bridge matrices [[1,1],[−1,−2]], [[2,1],[−1,−1]] of Rounds 31–32 as frame coincidences. Every seed's own reflection lies in D (convention check on all seeds). | **computed**; E72's FL1 hit re-checked independently: the frozen path by `round33_bridge4_pathcheck.py`, the local reflection by Round 32's GAP verifier `round32_mech2_reflverify.py` |
| 4 | **Candidates: no escape and no frame coincidence outside D** in the open-end closure of U₁₈ᵃ, V20a, V20b, V20c, V22 and F₃: family length ≤ 4, frozen words of length ≤ 28, first frozen relators of WL ≤ 20–21 (F₃: 16), 0.1–1.9 million frozen states per candidate (§4). A sample of 36 end states (6 per candidate) was re-checked independently: GAP computed the local reflection, and Python formed F M F⁻¹ and tested membership in D; all 36 agree. | **computed** (finite search; nothing beyond the stated bounds) |
| 5 | **The SL(2,p) filter was already saturated.** Normalising ρ(W) = −I to +I (Lemma 1.1) inside the C++ filter, so that exact traces are used, gives *the same* 5910 V22 candidates as Round 32, and the same 4 verified E59 chains (§5.1). | **computed** |
| 6 | **Low index inside the C++ filter**: `round33_bridge4_lowindex.cpp` (Sims' algorithm) agrees with GAP's `LowIndexSubgroupsFpGroup` (subgroup-class counts, index ≤ 10) and runs at about GAP's speed, so it replaces GAP but does not accelerate it (§5.3). | **computed** (checked against GAP) |
| 7 | **FL1-open, a new filter test for E72-type imports at family length 1 with frozen runs of any length** (§5.2, §6.1). The E72 control re-finds the escape. **V20c and V20a: every one of the 9 + 6 candidate halves is refuted by a separation certificate** (independent checkers), so neither class has a family-length-1 import with partner WL ≤ 21 and end word of length ≤ 30, whatever the length of the frozen run. **Survivors after separation:** V22 107 of 862 halves, V20b 156 of 2206, U₁₈ᵃ 37 of 980, F₃ 138 of 1655. They sit on 16 / 13 / 7 / 17 frozen relators of Baumslag–Solitar-like shape (x⁹yx⁻³yxy², x⁴yx⁻²yxy², …), whose groups have very few finite quotients. Metabelian and nilpotent quotients cannot separate them at all (§6.1). No OPEN1 half was verified by a frozen search: |s| ≤ 26 for all of them, and |s| ≤ 32 (bidirectional, budget 300,000) for the 60 shortest survivors. | filter **computed**; refutations **proved** per half (certificates); survivors **open** |
| 8 | FL2-open (`--open2`, the E72 shape at family length 2) is implemented, but with the current filters it is not selective: 1.58 million open candidates on E72. It was not run on the candidates (§6.2). | **computed** (control only) |

## 1. Why the seed-to-seed family-length-3 test cannot see E72 (decisive question 1)

### 1.1 The end state of E72's half-bridge (computed)

`experiments/round33_bridge4_replay.py` replays Round 30's certificate `certificates/round30_conjb_e72_escape_0.json` (115 moves), and `round33_bridge4_open --pairs` normalises each relator by the Whitehead canonical form of Rounds 31–32 and prints the length of the other relator in that frame:

| states | frozen relator (canonical class, WL) | moving relator in the frozen frame |
|---|---|---|
| 4–6 | o11 = xxxyxYYXyXY (11) | t₀ (T(2,3)), length 9 |
| 7–10 | o9 = xxxyyxxyy (9) | o11, length 14 (in o11's frame, o9 has length 23) |
| 11–14 | o9 | o15′ = xxxxxyXYXXXXyXY (WL 15), length 13 |
| 15–18 | o9 | o14 = xxxxxxyxYxyyXY (WL 14), length 13 |
| 19–21 | o14 | **t₁₉ (T(2,3)), length 9** (in o14's frame, o9 has length 25) |

So the end state (t₁₉, o14) of the half-bridge has canonical length at most 14 + 9 = **23**.

### 1.2 It is not in a base family (computed)

- The cap-23 teleports of E72's two base families (`famenum` with the Round 32 specs `3,2,XyxxyxyxyxxyXYXYXYXXYXYXXYXYXY,-1,1,0,1` and `4,3,yxxyxxyXYXYX,-1,2,3,-5`; 2592 + 560 states, 11 s) contain, by Theorem T, every state of the two Aut-orbits with |r| + |s| ≤ 23 (one representative per signed permutation of r).
- Their non-torus partner classes of WL ≤ 15 (`round32_bridge3_fl2 --dumpclasses`) are 141 classes. o11 and o9 are among them; **o14 is not**.
- If (t₁₉, o14) lay in the Aut-orbit of a base family, its normal form (o14 canonical, t₁₉ of length 9; total 23) would be listed, and o14 would be a partner class. Hence it lies in neither base family, at any cap. This agrees with Round 32 mech2 §1.3: the coarse key of Fam(t₁₉, [o14]) has necklace length 38, the base T(2,3) family 26.
- The Round 31/32 engine (`round32_bridge3_fl2.cpp`, with or without `--fl3`) enumerates only chains whose two end states are teleport states of the seed files, i.e. of the base families. E72's bridge is not such a chain, so the engine cannot return it, whatever the teleport cap. The Round 32 explanation ("o14 is not a partner class at caps ≤ 25; teleport at cap 27–28") is therefore not the obstruction, and the cap-27 teleports were not run (they would cost about 25 min each and cannot change this).
- Consequence: Round 32's family-length-3 statements ("no FL3 candidate survives" for U₁₈ᵃ and V20a) concern chains between two base-family states. They never tested an E72-type import, where the chain ends in a *new* T(2,·) family whose hidden reflection leaves D. By Round 28 Theorem 1.1 that is exactly the event that decides finiteness for the candidates. Section 2 tests it directly.

## 2. The open-end frozen closure (method)

### 2.1 The reflection test (Lean lemma + arithmetic)

Let t be a T(2,P) relator in a state S = (t, s) with frame F (γ(S) ~AC U, μ(γ) = F), and φ ∈ Aut F₂ with φ(t) conjugate to (x^P y²)^{±1}. Put β: x ↦ x, y ↦ x^{−P} y^{−1} (Round 24's `betaN P`). Round 24's Lean lemma `ACResearch.Round24.Chirality.hidden_mem_stab` says that φ⁻¹βφ stabilises S up to AC equivalence. Hence F μ(φ⁻¹βφ) is a second frame of S, and

  R_U(t) = F · μ(φ)⁻¹ · [[1,−P],[0,−1]] · μ(φ) · F⁻¹ ∈ Ŝ(U).

For the six candidates D is a maximal finite subgroup of GL₂(ℤ) (order 12), so R_U(t) ∉ D implies that Ŝ(U) is infinite; by Round 28 Theorem 1.1 this is also the only way Ŝ(U) can be infinite. For the controls (D of order 2 or 4) the program also reports whether ⟨D, R⟩ is infinite. For a teleport seed (frame Φ μ(φ), `famenum`) R_U = Φ B₀ Φ⁻¹ is the family's own reflection; the program checks it lies in D for every seed (a convention check on μ and on the frames; it passed on all seeds of all runs below).

### 2.2 The closure (exact)

`experiments/round33_bridge4_open.cpp` reuses the word code, Whitehead canonical form, torus test and frozen-family search of `round32_bridge3_fl2.cpp` verbatim.
- **Nodes** are states (W, s) with W the canonical representative of a non-torus Aut-class (frozen) and s a cyclic word, with a frame F.
- **Start nodes**: every teleport seed (r, s) with s non-torus and WL(s) ≤ `--wl`, normalised to (W_s, β(r)) with frame F μ(β)⁻¹.
- **Processing a node** is a breadth-first search of the frozen family Fam(W, [s]): moves s → cyc(rot(s)·rot(W^{±1})), words of length ≤ `--L`, at most `--budget` states. Every state found has the frame F.
  - A torus word t of type T(2,P) is an **end state**: R_U(t) is computed and compared with D.
  - Every state is **recorded** with the D-coset of its frame, after canonicalising s under Stab(W) (frame adjusted). Meeting a recorded state with a different D-coset is a **frame coincidence**: g = F′F⁻¹ ∈ Ŝ(U) \ D. The seed states are recorded first, so every seed-to-seed bridge whose frozen runs stay below L is a coincidence.
  - A non-torus word s′ with WL(s′) ≤ `--bwl` gives a new node (W_{s′}, δ(W)) with frame F μ(δ)⁻¹, where δ(s′) = W_{s′} is canonical (family length + 1, up to `--depth`).
- Every hit is a chain of explicit frozen paths, hence an exact escape (no candidates, no separation step).
- **What a run exhausts.** Parameters (wl, bwl, L, budget, depth): every chain of at most `depth` frozen non-torus families that starts at a seed state with first frozen relator of WL ≤ wl, has later frozen relators of WL ≤ bwl, and keeps each frozen run inside the length-L ball (in the frame where its frozen relator is canonical) — provided no search hits the budget (reported; it never did below). It covers both E72-type imports (end in any T(2,·) family) and short seed-to-seed bridges. It does **not** cover frozen runs that must pass through words longer than L. The family-length-2/3 test of Rounds 31–32 covers those (via conjugacy filters), but only between base-family states, so the two tests complement each other.

### 2.3 Independent checks

- `experiments/round33_bridge4_pathcheck.py` (pure Python, written separately) checks a frozen path step by step: each word is, up to rotation and inversion, the cyclic reduction of rot(previous)^{±1}·rot(W)^{±1}. Negative control: a path with a step removed is rejected.
- Local hidden reflections are re-checked with Round 32's GAP verifier `experiments/round32_mech2_reflverify.py`. Python proposes ψ, and GAP checks ψψ⁻¹ = id, ψ(x^P y²) ~ t^{±1} and ρ(t) ~ t^{±1}, then computes μ(ψβψ⁻¹). It is run on a zero-move "certificate" whose start state is the end state, so the result is the local matrix μ(φ)⁻¹B₀μ(φ).

## 3. Controls (computed)

All runs use the teleport seeds of the base families and the reference groups of Rounds 30–32. "R" is the reflection R_U(t) of an end state, "g" a coincidence element F′F⁻¹. In every run, every seed's own T(2,·) reflection lies in D, and no frozen-family search hit its budget.

| class (D) | seeds | bounds (wl, bwl, L, depth) | nodes / BFS states / time | result |
|---|---|---|---|---|
| **E72** (order 4: ±I, ±[[1,1],[0,−1]]) | T(2,3) c23 (2592) + T(3,4) c23 (560) | 14, 15, 25, 3 | 360 / 168,444 / 28 s | 181 T(2,3) end states: 171 with R ∈ D, **10 with R ∉ D**: R = [[37,19],[−72,−37]] (×7), the certified escape matrix of Round 30 up to sign (Round 32: ρ_{t₁₉}), and its D-conjugate [[35,17],[−72,−35]] (×3); ⟨D, R⟩ infinite |
| **E334** (±I) | T(3,4) c28 (712) + T(5,8) c28 (14) | 18, 18, 26, 3 / 4 | 559 / 341,481 / 55 s; 1337 / 597,162 / 91 s | 12 (depth 3) and 49 (depth 4) T(2,15)/T(2,17) end states, **all with R = [[6,5],[−7,−6]] = h₁**, the certified escape 1 element (Round 28 certificate; Round 32 mech2 §2.1); depth 4: 45,590 coincidences, all g = h₁; ⟨±I, h₁⟩ has order 4. Escape 2 (hyperbolic, a 27-run non-torus cycle) is beyond depth 4. Also met: one T(3,16) relator. |
| **E59** (order 4) | c20 seeds of Round 30 | 12, 12, 22, 3 | 76 / 65,913 / 10 s | 19,173 coincidences, **g ∈ {[[2,1],[−1,−1]], [[1,1],[−1,−2]]}**, exactly the matrices of the verified family-length-2 bridges of Rounds 31–32; group infinite |
| **E120** (±I, ±[[0,1],[1,0]]) | c25 seeds of Round 30 | 14, 14, 24, 3 | 77 / 34,059 / 10 s | coincidences with **g ∈ {[[1,1],[1,0]], [[0,1],[1,−1]]}**; [[1,1],[1,0]] is the Round 31 bridge matrix; group infinite |
| E977 | — | not run | | its escape is a 41-run cycle through 39 non-torus families (Round 32 mech2 §5); far beyond any depth reachable here |

**E72 in detail.**
- The shortest hit has family length 1. The seed state (t, o9) with o9 = x³y²x²y² (the fake T(2,5) relator of Round 32), t = xxyxyxyxxyXYXYXYXYXy (T(2,3)) and frame F = [[4,−5],[−7,9]] is joined inside Fam(o9) by 4 frozen moves (path re-checked by `round33_bridge4_pathcheck.py`: valid) to t′ = xyxyxyxyxyXYYXYXYXYXYYXy, also T(2,3).
- Local reflections, both confirmed by the GAP verifier (RESULT true true true):
  - t: [[8,−9],[7,−8]], so R_U(t) = [[1,1],[0,−1]] = ρ_{t₀} ∈ D;
  - t′: [[−10,9],[−11,10]], so R_U(t′) = F[[−10,9],[−11,10]]F⁻¹ = [[37,19],[−72,−37]].
- ρ_{t₀}·R_U(t′) = [[−35,−18],[72,37]] is parabolic, as in Round 32 mech2 §1.2. So the closure recovers E72's escape with a family-length-1 import through the fake-torus family o9.
- The certificate's own route is also found:
  - family length 2: (o9 seed) → o14 = xxxxxxyxYxyyXY → T(2,3) word xxYXyXyXY;
  - family length 3: o11 → o15′ = xxxxxyXYXXXXyXY → o14 → xxYXyXyXY. These are the frozen relators and the length-9 end word of §1.1.
- This is a re-discovery of a known escape. No new certificate was written, since E72 is already eliminated by Round 30's certificate.

So the open-end closure passes four positive controls: two reflection imports (E72, E334) and two seed-to-seed bridges (E59, E120). The Round 31/32 family-length-2/3 engine finds only the second kind.

## 4. The six candidates in the open-end closure (decisive question 3; computed)

Seeds: Round 30 teleports (U₁₈ᵃ f0 c30 + f1 c32, V20a f0 c30 + f1 c32, V20b/V20c/V22 f0 c28 + f1 c28; `results/round30_bridgelemma_seeds.tar.gz`). For F₃, `famenum` was run here: A₃ = `5,2,xyxyxyxyxYXYXY,1,-1,0,1` at cap 28 (190,630 states, md5 98ce2843…, byte-identical to the Round 31/32 file) and B₃ = `7,2,xxxyxxxyxxxyxxxyxYXX,0,1,1,-3` at cap 30 (39,892 states, the count of Round 32's cap-30 run). Reference groups D (order 12) as in Round 32: U₁₈ᵃ "1,−1,0,−1; −1,0,−3,1"; V20a, V20c "1,1,0,−1; −1,0,3,1; −1,0,0,−1"; V20b, V22 "1,3,0,−1; −1,0,1,1; −1,0,0,−1"; F₃ "1,−3,0,−1; −1,0,−1,1; −1,0,0,−1". Every seed's own reflection lies in D (all seeds of every run).

### 4.1 Run a: family length ≤ 3, L = 26

Parameters: wl = bwl = 18 (U₁₈ᵃ) or 21 (V's: every partner class of the seeds), L = 26, budget 20,000 (never hit), depth 3.

| class | start nodes (classes) | nodes by family length 1/2/3 | BFS states | T(2,·) end states (all with R ∈ D) | coincidences outside D | time |
|---|---|---|---|---|---|---|
| U₁₈ᵃ | 363 (313) | 363 / 340 / 17 | 82,447 | T(2,5) 373, T(2,9) 384 | 0 | 16 s |
| V20a | 405 (337) | 405 / 465 / 44 | 27,156 | T(2,7) 468, T(2,9) 508 | 0 | 6 s |
| V20b | 1681 (1681) | 1681 / 2837 / 511 | 166,272 | T(2,5) 4464, T(2,11) 280 | 0 | 36 s |
| V20c | 368 (368) | 368 / 875 / 94 | 63,185 | T(2,5) 986, T(2,11) 309 | 0 | 14 s |
| V22 | 337 (337) | 337 / 298 / 75 | 16,406 | T(2,5) 618, T(2,13) 52 | 0 | 4 s |

No T(m,n) relator with m, n ≥ 3 was met in any candidate run (E334's run meets T(3,4), T(5,8) and one T(3,16)).

### 4.2 Run b: family length ≤ 4, L = 28

Parameters: wl = 21 (V's: every partner class) or 20 (U₁₈ᵃ: 1729 classes), bwl = 22 (V's) or 20 (U₁₈ᵃ), L = 28, budget 20,000 (never hit), depth 4; F₃ with wl = 16, bwl = 18.

| class | start nodes | nodes by family length 1/2/3/4 | classes met | BFS states | T(2,·) end states (all R ∈ D) | coincidences outside D | time |
|---|---|---|---|---|---|---|---|
| V20a | 405 | 405 / 872 / 64 / 28 | 626 | 76,271 | T(2,7) 733, T(2,9) 712 | 0 | 30 s |
| V20b | 1681 | 1681 / 7202 / 2558 / 522 | 7169 | 746,584 | T(2,5) 11,059, T(2,11) 527 | 0 | 225 s |
| V20c | 368 | 368 / 1851 / 266 / 56 | 1177 | 216,048 | T(2,5) 1972, T(2,11) 534 | 0 | 98 s |
| V22 | 337 | 337 / 1132 / 367 / 40 | 1276 | 99,287 | T(2,5) 1686, T(2,13) 91 | 0 | 37 s |
| U₁₈ᵃ | 1835 (1729 classes) | 1835 / 2316 / 120 / 14 | 1921 | 504,388 | T(2,5) 2186, T(2,9) 2066 | 0 | 121 s |
| F₃ (wl 16, bwl 18) | 896 (854 classes) | 896 / 3880 / 1825 / 199 | 3840 | 1,901,514 | T(2,5) 5322, T(2,7) 895 | 0 | 411 s |

Also run (wl = 20, bwl = 20, L = 26, depth 3) for U₁₈ᵃ: 1835 start nodes (1729 classes), 4266 nodes (1835 / 2311 / 120), 253,313 BFS states, T(2,5) 2185 and T(2,9) 2056 end states all with R ∈ D, no coincidence (83 s).

**What is exhausted** (each row): all chains of at most 4 frozen non-torus families starting at a seed state whose partner has WL ≤ wl, later frozen relators of WL ≤ bwl, each frozen run made of moves s → cyc(rot(s)·rot(W^{±1})) through words of length ≤ 28 in the frame where W is canonical; along them every T(2,·) relator met has its hidden reflection in D, and no state is met with two frames in different D-cosets. Not covered: longer frozen runs, frozen relators of larger WL, family length ≥ 5, and states outside the seed caps that are reached only through torus families other than the base ones (the closure does not re-enter torus families).

### 4.3 Independent re-check of sampled end states (computed)

`round33_bridge4_open --dumpends 6 --dumpevery k` prints every k-th T(2,·) end state (W, t, F, R) of a run. `experiments/round33_bridge4_endcheck.py` then re-checks each printed state independently of the C++ code:
- it writes a zero-move certificate with start state (t, W) and runs Round 32's GAP verifier, which checks ψψ⁻¹ = id, ψ(x^P y²) ~ t^{±1} and ρ(t) ~ t^{±1}, and computes the local reflection M;
- it forms R′ = F M F⁻¹ in Python and compares R′ with ±R and with D.

Samples were taken from these runs:

| class | run | k |
|---|---|---|
| V22 | run a | 111 |
| U₁₈ᵃ | run a | 97 |
| V20a | run a | 123 |
| V20c | run a | 163 |
| V20b | depth 2, L 26 | 577 |
| F₃ | wl 16, depth 2, L 24 (1779 end states) | 211 |

**36 of 36 agree, and all lie in D** (results/round33_bridge4_candidates.txt, last section). Every sampled reflection is one of the two base-family reflections that generate D together with −I. For example, U₁₈ᵃ gives [[1,−1],[0,−1]] (4 of 6) and [[−1,0],[−3,1]] (2 of 6). This checks the reflection arithmetic and the frames at the end states. Frame transport through family changes is checked by the controls instead: E72 at family length 2 and 3 reproduces the certified matrix.

## 5. The family-length-2 filter (decisive question 2)

### 5.1 Lemma 1.1 normalisation inside the C++ filter (computed)

`experiments/round33_bridge4_fl2.cpp` is `round32_bridge3_fl2.cpp` with one change. When an SL(2,p) pair has ρ(W) = −I for a class word W, the program flips, for that class, the sign of X or Y, choosing a generator with odd exponent sum in W (one exists, since ab(W) is primitive). Then ρ′(W) = +I, ρ′ is a homomorphism G_W → SL(2,p), and the **exact** trace is the invariant (research/round-32-conj.md, Lemma 1.1). Round 32 used the trace up to sign in this case. Since the new condition is also necessary, nothing is lost.

Check against Round 32 (V22, λ = 21, ℓ = 24, S_n with n ≤ 6, SL(2,p) with p ≤ 61, Round 32's exact parameters):
- 16,364 (class, pair) combinations were normalised;
- the candidate set is **identical** to Round 32's (5910 lines; set comparison of (W_d, u, t₁, W_c, t₂, h));
- all 15 open V22 candidates of `results/round33_coord_open_fl2.txt` survive;
- E59 control (Round 31 parameters): the same 4 verified chains.

So the lost sign cost nothing in practice. The SL(2,p) part of the filter was already as strong as exact traces make it, and the bottleneck of the family-length-2 test is the low-index separation step (GAP), not the C++ filter. A C++ low-index enumerator (Sims' algorithm, degree ≤ 10 per frozen relator) was not written this round. The existing `--lis` route (GAP-precomputed representations per class, Round 31) and `--nmax 7` are the available substitutes.

### 5.2 A filter-based open end at family length 1 (FL1-open; new)

The closure of §2 sees only frozen runs below L. The FL2 engine handles long frozen runs through conjugacy filters, but only between base-family states. `round33_bridge4_fl2.cpp --open Lt` combines the two ideas at family length 1.
- **Enumeration.** All T(2,P) cyclic words t′ with |t′| ≤ Lt (P odd), by a length-bounded Whitehead BFS from x^P y², which reaches every orbit element of length ≤ Lt (peak reduction, as for the u-orbits of the engine). The BFS records ψ with ψ(x^P y²) = t′, hence the local reflection M(t′) = μ(ψ)B₀μ(ψ)⁻¹. This is cross-checked against the Whitehead normaliser on 400 words per run: 0 mismatches.
- **Filter.** For every class W_d with seed partners (t₁, F₁), every t′ with det(ab t′, ab W_d) = ±1 is tested with (C1′) "t′ ~ t₁^{±1} in G_{W_d}" on the same homomorphisms as the FL2 engine (S_n with n ≤ 6, SL(2,p) with exact traces after the Lemma 1.1 flip). If it passes, R = F₁M(t′)F₁⁻¹ is computed.
- **Output.** R ∉ D gives an **OPEN1 candidate**. It is an escape iff the half (W_d, t′, t₁) is a true conjugacy, which is then decided exactly: positively by the frozen search `--decide`, negatively by separating the half.
- **Control (E72, seeds c23, wl 15, Lt = 30, p ≤ 31, `--decide 26`).** 2202 T(2,P) words; 2518 (seed, word) pairs pass (C1′); 253 have R ∈ D and 2265 are OPEN1 candidates. **One is verified** by a 4-move frozen path: W_d = o9, t₁ = xxyxyxyxxyXYXYXYXYXy, t′ = xyxyxyxyxyXYYXYXYXYXYYXy, R = [[37,19],[−72,−37]]. This is the escape of §3, found again by an independent route through the filter machinery. The other 2264 are undecided (not separated here; E72 is a control).

### 5.3 Transitive representations of small index inside the C++ filter (computed)

`experiments/round33_bridge4_lowindex.cpp` lists, for each class word W, one transitive permutation representation of G_W = ⟨x, y | W⟩ per conjugacy class of subgroups of index 3..N. It uses Sims' low-index algorithm: standardized coset tables, relator scans for deductions, and a minimality test over base points (details in the file header). The output has the format of `round31_bridge2_lis.g`, so the engine reads it with `--lis`. The engine checks W ↦ 1 again for every representation and drops abelian images.
- **Check against GAP.** GAP's `LowIndexSubgroupsFpGroup` gives the same number of subgroup classes for every index ≤ 8 on 8 E72 class words, and for every index ≤ 10 on 3 of them. For example, xxxxxxxyyxxyy has 1, 1, 2, 3, 7, 19, 14, 23, 334, 1021 classes of index 1, …, 10. Sanity check: xyXY gives σ(n) for n ≤ 7.
- **Speed.** About the same as GAP: at index ≤ 10, 0.7 s per class here and 0.5–1.1 s in GAP. So the program removes the GAP step from the pipeline but does not make it faster. Going from index ≤ 8 to index ≤ 9 costs about 20 times more (0.03 s to 0.5 s per class for WL ≈ 20). The candidate runs therefore use index ≤ 9 for V22, V20c, V20a and index ≤ 8 for V20b, U₁₈ᵃ, F₃ (1681, 1729 and 854 classes).
- **Effect (E72 control, FL1-open of §5.2).** With index ≤ 9 in the filter, the OPEN1 candidates drop from 2265 to 842. The verified escape survives, as it must.

### 5.4 Not done this round

The scaled seed-to-seed runs of decisive question 3 were **not** run:
- family-length-2 for U₁₈ᵃ at λ = 20, V20a at λ = 21–22 and V20b at λ = 21;
- family-length-3 for V20b, V22 and F₃.

The time went instead to the open-end tests, at λ = 20 (U₁₈ᵃ) and 21 (the V's), which cover the E72-type imports that the seed-to-seed test cannot see (§1). The closure's coincidence test (§2.2) covers seed-to-seed chains only when every frozen run stays inside length 28. For long frozen runs between base-family states, nothing here goes beyond Round 32.

## 6. Open-end filter tests on the candidates

### 6.1 FL1-open (computed)

**Setting.**
- Seeds and reference groups as in §4. Partner classes W_d of WL ≤ λ: λ = 21 for the V's (all partner classes), 20 for U₁₈ᵃ, 16 for F₃.
- All 2202 T(2,P) cyclic words t′ of length ≤ 30.
- Filter: S_n (n ≤ 6); SL(2,p) (p ≤ 61, exact traces after the Lemma 1.1 flip); transitive representations of index ≤ 9 (V22, V20c, V20a) or ≤ 8 (V20b, U₁₈ᵃ, F₃) from §5.3.
- Positive decision: frozen search with |s| ≤ 26 and budget 100,000. It verified **none** of the OPEN1 candidates on any candidate.
- Exact separation of the OPEN1 halves (W_d, t₁, t′):
  - transitive representations of index ≤ 10 or 11 of the frozen relators involved (`round33_bridge4_lowindex` + `round33_bridge4_permsep.py`; certificate lines checked by Round 31's independent `round31_bridge2_check.py sep`);
  - SL(2,p) with p up to 199 (`round32_conj_sl2sep.cpp`; lines checked by `round32_conj_sl2check.py`).

| class | λ | (class, t′) pairs with det ±1 | (seed, t′) pairs passing (C1′) | R ∈ D | OPEN1 (R ∉ D) | separated by permutation representations (degree) | separated by SL(2,p) | survivors |
|---|---|---|---|---|---|---|---|---|
| V20c | 21 | 46,917 | 462 | 453 | 9 | 7 (10) | 2 (p = 67) | **0** |
| V20a | 21 | 44,409 | 585 | 579 | 6 | 6 (10) | 0 | **0** |
| V22 | 21 | 31,809 | 1435 | 573 | 862 | 327 (10) + 221 (11, R32 list) + 20 (11, here) | 187 (3 ≤ p ≤ 199, stopped at 15 min; all at p = 67 or 79) | **107** |
| V20b | 21 | 176,320 | 4568 | 2362 | 2206 | 1512 (9: 1029, 10: 483) + 302 (11, R32 list) + 11 (11, here) | 225 (67 ≤ p ≤ 131, stopped at 7 min) | **156** |
| U₁₈ᵃ | 20 | 187,344 | 3451 | 2471 | 980 | 874 (9: 534, 10: 340) + 49 (11–13, R31/R32 lists) | 20 (67 ≤ p ≤ 131, complete) | **37** |
| F₃ | 16 | 87,920 | 3209 | 1554 | 1655 | 881 (11: 769, 12: 112; R31/R32 lists) + 636 (9: 455, 10: 181) | 0 (67 ≤ p ≤ 131, complete) | **138** |

"R32 list" / "R31/R32 lists" means transitive representations of degree 11–13 taken from the permutation certificate lines of `certificates/round31_bridge2_sep_*.txt` and `certificates/round32_bridge3_sep_*.txt`: 112 distinct (W, representation) pairs, re-checked here (W ↦ 1) before use. Every separation line written here passes the independent checker (`round31_bridge2_check.py sep`: 0 invalid; `round32_conj_sl2check.py`: 0 invalid). The certificates are in `certificates/round33_bridge4_open1_sep_perm.txt` and `certificates/round33_bridge4_open1_sep_sl2.txt`.

**What is exhausted, and what it means.**
- For V20c and V20a the result is a statement about frozen runs of **unbounded length**. Take any teleport seed state (t₁, W_d) with WL(W_d) ≤ 21 and any T(2,P) word t′ of length ≤ 30, in the frame where W_d is canonical, whose reflection R lies outside D. Then t′ is not conjugate to t₁^{±1} in G_{W_d}. For pairs removed by the filter this is computed; for the OPEN1 halves it is proved by the certificate lines. So no state (t′, W_d) of this kind lies in Fam(W_d, [t₁]) (Lemma D(a)). The closure of §4 covers short frozen runs and every end word; this test covers every run length but only end words of length ≤ 30 and family length 1.
- The 107 V22 survivors sit on 16 frozen relators, all of Baumslag–Solitar-like shape x^a y x^{−b} …. The most frequent are:
  - x⁹yx⁻³yxy² (38 halves). G_W has no non-abelian transitive representation of degree ≤ 10 (one subgroup class of each index ≤ 10, the cyclic one) and three subgroup classes of index 11.
  - x⁷yx⁻⁵y⁻¹xy² (11 halves).
  - x⁶yx⁻¹y⁻²x⁻⁴yx²y⁻² (9 halves).
  - x⁸yx⁻⁵y³ (9 halves).

  Index 11 (Round 32's lists plus this round's) removed 241 of the 348 halves left after index 10. So index 12–14 should remove many more, and fast low index is lead 3.
- The other candidates behave the same way. The 37 U₁₈ᵃ survivors include x⁴yxy²x³y⁻²x⁻⁴y⁻² (18 halves). The 138 F₃ survivors include Round 32's short open relator x⁴yx⁻²yxy² (57 halves) and x⁴yx⁻¹yx²y² (20 halves).
- **Why abelian-by-cyclic quotients cannot refute these halves** (proved; elementary). In every half, both elements map to a generator of G_W^ab ≅ ℤ. Write G = G_W and M = G′/G″, a ℤ[t^{±1}]-module.
  - The 5-term exact sequence of 1 → G′ → G → ℤ → 1 gives 0 = H₂(ℤ) → M/(t−1)M → H₁(G) → H₁(ℤ) → 0, and the last map is an isomorphism. So M/(t−1)M = 0.
  - Metabelian quotients: in G/G″ = M ⋊ ℤ, two elements (a, 1) and (b, 1) over the generator are conjugate iff b − a ∈ (t−1)M = M, i.e. always.
  - Nilpotent quotients: G′/[G, G′] is a quotient of M/(t−1)M = 0, so γ₂G = γ₃G and every nilpotent quotient of G is cyclic.

  So only quotients that are neither nilpotent nor metabelian (SL(2,p), A_n, …), or a combinatorial argument such as Britton's lemma in an HNN splitting of G_W, can refute them. A positive decision would make R_U(t′) ∉ D a hidden symmetry and **eliminate the candidate**. Such a decision is a frozen path, which here must pass through words longer than 28, since the closure of §4 explored every shorter one.
- Positive attempt: `round32_bridge3_frozen` (bidirectional, |s| ≤ 32, budget 300,000) on the 60 survivors with the smallest |t₁| + |t′| found no path in 108 s. This is computed and finite; it proves nothing either way.
- The survivors are listed in `results/round33_bridge4_open1.txt`, in sections "survivors", as lines `NOSEP W t₁ t′ …` or `NOSEP2 W t₁ t′ …`. F₁ and R are in the OPEN1 lines of the same file.

### 6.2 FL2-open (implemented; control only)

`--open2` replaces the second end state of a family-length-2 chain by an arbitrary T(2,P) word t₂ of length ≤ 30. The engine computes the frame of the far end, Fm = F₁ μ(α), and reports R = Fm M(t₂) Fm⁻¹ ∉ D. This is the E72 shape at family length 2: (t₁, W_d) → (u, W_d) → [u frozen] → (t₂, ·).
- **E72 control** (seeds c23, λ = 15, p ≤ 31, with the FL3 classes): 1,616,229 open-ended chains pass (C1′) and (C2′); 1,578,528 have R ∉ D. Among the first 100,000 printed, 356 carry the certified matrix [[37,19],[−72,−37]].
- So at these filter strengths the test is far from selective. It was not run on the candidates; it needs the low-index filter of §5.3 on both halves and an exact decision step first (lead 1).

## 7. Files written

- `research/round-33-bridge4.md` (this report).
- `experiments/round33_bridge4_open.cpp`: the open-end frozen closure (§2), plus the `--pairs` mode used in §1.
- `experiments/round33_bridge4_fl2.cpp`: the Round 32 engine with the Lemma 1.1 normalisation (§5.1), FL1-open (`--open`, `--openonly`, `--decide`; §5.2, §6.1) and FL2-open (`--open2`; §6.2).
- `experiments/round33_bridge4_lowindex.cpp`: transitive representations of small index (§5.3).
- `experiments/round33_bridge4_pathcheck.py`: independent frozen-path checker (§2.3).
- `experiments/round33_bridge4_replay.py`: replays a certificate and prints its states (§1.1).
- `experiments/round33_bridge4_endcheck.py`: independent GAP/Python re-check of end-state reflections (§4.3).
- `experiments/round33_bridge4_permsep.py`: separation of halves by permutation representations, with certificate output (§6.1).
- `results/round33_bridge4_e72_anatomy.txt` (§1), `results/round33_bridge4_controls.txt` (§3, plus the FL1/FL2-open E72 controls), `results/round33_bridge4_candidates.txt` (§4, including the end-state re-checks), `results/round33_bridge4_open1.txt` (§6.1: summaries, OPEN1 lines, survivors).
- `certificates/round33_bridge4_open1_sep_perm.txt` (4846 permutation separation lines; `round31_bridge2_check.py sep`: 4846 valid, 0 invalid) and `certificates/round33_bridge4_open1_sep_sl2.txt` (434 SL(2,p) lines; `round32_conj_sl2check.py`: 434 valid, 0 invalid). They refute 5280 of the 5718 OPEN1 halves. These are refutations of potential escapes, not eliminations of candidates.
- No escape or bridge certificate: no new escape or bridge was found. No Lean file.

## 8. Reproduction

```
E=experiments; R=results; S=scratch
g++ -O2 -march=native -std=c++17 -o $S/open    $E/round33_bridge4_open.cpp
g++ -O2 -march=native -std=c++17 -o $S/fl4     $E/round33_bridge4_fl2.cpp
g++ -O2 -march=native -std=c++17 -o $S/famenum $E/round30_bridgelemma_famenum.cpp
g++ -O2 -march=native -std=c++17 -o $S/fl3     $E/round32_bridge3_fl2.cpp
mkdir -p $S/seeds; tar xzf $R/round30_bridgelemma_seeds.tar.gz -C $S/seeds; cd $S
# Section 1: E72 certificate states and the cap-23 teleport classes
python3 $E/round33_bridge4_replay.py ../certificates/round30_conjb_e72_escape_0.json | head -25 | ./open --pairs
./famenum --fam "3,2,XyxxyxyxyxxyXYXYXYXXYXYXXYXYXY,-1,1,0,1" --cap 23 --out e72_A_c23.seeds
./famenum --fam "4,3,yxxyxxyXYXYX,-1,2,3,-5" --cap 23 --out e72_B_c23.seeds
./fl3 --ref "-1,-1,0,1;-1,0,0,-1;1,0,0,1;1,1,0,-1" --wl 15 --ulen 10 --dumpclasses cls.txt e72_A_c23.seeds e72_B_c23.seeds
grep -c xxxxxxyxYxyyXY cls.txt          # 0: o14 is not a partner class; o9 (xxxyyxxyy) and o11 (xxxyxYYXyXY) are
# Section 3: controls (open-end closure)
./open --ref "-1,-1,0,1;-1,0,0,-1;1,0,0,1;1,1,0,-1" --wl 14 --bwl 15 --L 25 --budget 20000 --depth 3 e72_A_c23.seeds e72_B_c23.seeds
./famenum --fam "4,3,xxxYXXYXXYXXYXXYXXYXXYXXY,1,-2,0,1" --cap 28 --out e334_A_c28.seeds   # specs: round31_bridge2_famspec.py xxyXXyXXy xxxxxYYYYYYYY
./famenum --fam "8,5,yyXYYXYYX,0,1,-1,0" --cap 28 --out e334_B_c28.seeds
./open --ref "1,0,0,1" --wl 18 --bwl 18 --L 26 --budget 50000 --depth 4 e334_A_c28.seeds e334_B_c28.seeds
./open --ref "1,1,0,-1;-1,0,0,-1" --wl 12 --bwl 12 --L 22 --budget 50000 --depth 3 seeds/e59_f0_c20.seeds seeds/e59_f1_c20.seeds
./open --ref "0,1,1,0" --wl 14 --bwl 14 --L 24 --budget 50000 --depth 3 seeds/e120_f0_c25.seeds seeds/e120_f1_c25.seeds
# independent checks of the E72 family-length-1 hit
python3 $E/round33_bridge4_pathcheck.py xxxyyxxyy xxyxyxyxxyXYXYXYXYXy xxyxyxyXYYXXYXYXYXYXYXy xxyxyxyxyxyxyxxyyxYXYXYxyy xxyyxYXYXYXYYXyxyxyxyxyxy xyxyxyxyxyXYYXYXYXYXYYXy
#   zero-move "certificates" with start (t', o9) and matrix [[-10,9],[-11,10]], resp. (t, o9) and the identity, then
python3 $E/round32_mech2_reflverify.py fake_end.json 0 0      # RESULT true true true [[-10,9],[-11,10]]
# Section 4: candidates (U18a shown; references and seeds as listed in Section 4)
./open --ref "1,-1,0,-1;-1,0,-3,1" --wl 18 --bwl 18 --L 26 --budget 20000 --depth 3 seeds/u18a_f0_c30.seeds seeds/u18a_f1_c32.seeds
./famenum --fam "5,2,xyxyxyxyxYXYXY,1,-1,0,1" --cap 28 --out f3_A_c28.seeds; ./famenum --fam "7,2,xxxyxxxyxxxyxxxyxYXX,0,1,1,-3" --cap 30 --out f3_B_c30.seeds
# Section 5: filter check against Round 32 (V22) and FL1-open
P61=5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61
./fl4 --ref "1,3,0,-1;-1,0,1,1;-1,0,0,-1" --wl 21 --ulen 24 --nmax 6 --primes $P61 --show 1000000 seeds/v22_f0_c28.seeds seeds/v22_f1_c28.seeds
./fl4 --ref "-1,-1,0,1;-1,0,0,-1;1,0,0,1;1,1,0,-1" --wl 15 --ulen 10 --nmax 6 --primes 5,7,11,13,17,19,23,29,31 --open 30 --openonly --decide 26 --budget 200000 e72_A_c23.seeds e72_B_c23.seeds
# Section 4: independent re-check of sampled end states (here V22; the other candidates with --dumpevery 97..577)
./open --ref "1,3,0,-1;-1,0,1,1;-1,0,0,-1" --wl 21 --bwl 21 --L 26 --budget 20000 --depth 3 --dumpends 6 --dumpevery 111 seeds/v22_f0_c28.seeds seeds/v22_f1_c28.seeds > v22_ends.txt
python3 $E/round33_bridge4_endcheck.py v22_ends.txt "1,3,0,-1;-1,0,1,1;-1,0,0,-1" 6      # ENDCHECK 6 checked, 6 agree, 6 in D
# Section 5.3: low index, check against GAP (LowIndexSubgroupsFpGroup counts per index)
g++ -O2 -march=native -std=c++17 -o $S/lowindex $E/round33_bridge4_lowindex.cpp
./lowindex 10 < words.txt > words.lis       # stderr: "# W counts c_1 .. c_10 nodes N complete"
# Section 6.1: FL1-open on a candidate (V20c shown; V22, V20a with index 9, V20b, U18a (wl 20), F3 (wl 16) with index 8)
P61=5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61; REF="1,1,0,-1;-1,0,3,1;-1,0,0,-1"; SD="seeds/v20c_f0_c28.seeds seeds/v20c_f1_c28.seeds"
./fl4 --ref "$REF" --wl 21 --ulen 10 --dumpclasses cls.txt $SD; ./lowindex 9 < cls.txt > cls.lis
./fl4 --ref "$REF" --wl 21 --ulen 10 --nmax 6 --primes $P61 --lis cls.lis --open 30 --openonly --decide 26 --budget 100000 $SD > v20c_open1.txt
grep ^OPEN1 v20c_open1.txt > h.txt; awk '{print $5}' h.txt | sort -u > wd.txt; ./lowindex 11 < wd.txt > wd.lis
python3 $E/round33_bridge4_permsep.py h.txt wd.lis > sep.txt; python3 $E/round31_bridge2_check.py sep sep.txt
grep ^NOSEP sep.txt > ns.txt; ./csep --pmin 3 --pmax 199 ns.txt > csep.txt; python3 $E/round32_conj_sl2check.py csep.txt
#   degree 11-13 representations reused from the Round 31/32 permutation certificates ("R31/R32 lists"):
grep -h "^SEP" ../certificates/round31_bridge2_sep_*.txt ../certificates/round32_bridge3_sep_*.txt | awk '$5>=11 && $5<=16 {n=$5; printf "%s %s", $2, n; for(i=6;i<6+2*n;i++) printf " %s", $i; printf "\n"}' | sort -u > big.lis
python3 $E/round33_bridge4_permsep.py ns.txt big.lis > sepbig.txt; python3 $E/round31_bridge2_check.py sep sepbig.txt
#   positive attempt on the 60 shortest survivors ("W t1 t'" lines):
g++ -O2 -march=native -std=c++17 -o $S/frozen $E/round32_bridge3_frozen.cpp; ./frozen 32 300000 < surv_short.txt   # 60 NOTFOUND
# Section 6.2: FL2-open control on E72
./fl4 --ref "-1,-1,0,1;-1,0,0,-1;1,0,0,1;1,1,0,-1" --wl 15 --ulen 15 --nmax 6 --primes 5,7,11,13,17,19,23,29,31 --fl3 22 --fl3wl 15 --fl3budget 20000 --open 30 --open2 --show 100000 e72_A_c23.seeds e72_B_c23.seeds
```

## 9. Leads for Round 34

1. **Decide the FL1-open survivors: V22 107, V20b 156, U₁₈ᵃ 37, F₃ 138 halves (`results/round33_bridge4_open1.txt`). A single positive decision eliminates that candidate.** Each survivor asks whether a T(2,P) word t′ (|t′| ≤ 30) is conjugate to the seed's t₁^{±1} in G_W for a Baumslag–Solitar-like W. If it is, the frozen path makes R_U(t′) ∉ D a hidden symmetry, so Ŝ(U) is infinite. Metabelian and nilpotent quotients cannot refute them (§6.1). The tools are:
   - Britton's lemma in the Magnus–Moldavanskii HNN splitting (W has the shape x^a y x^{−b} …);
   - non-solvable quotients beyond SL(2,p ≤ 199) and index 10, e.g. PSL(2,q) for prime powers q, or A_n and S_n of degree 11–14 through a faster low-index search;
   - bidirectional frozen searches with |s| ≥ 30 on the shortest pairs (e.g. W = x⁹yx⁻³yxy², t₁ = (x²y)⁵(xy)², t′ = xy²xy⁻¹, R = [[1,−3],[0,−1]]).

   F₃'s survivors include Round 32's short open relators (x⁴yx⁻²yxy²: 57 halves), so the same tools apply to the 63 open family-length-2 candidates of the `collins` track.
2. **Make the open-end formulation the main test.** Round 32's seed-to-seed family-length-2/3 engine cannot see E72-type imports (§1); the open-end closure (§2) and FL1-open (§5.2) can. Next steps:
   - FL2-open with low index on both halves, plus an exact decision step (§6.2);
   - closures that teleport *new* T(2,·) families met on the way, i.e. re-enter torus families instead of ending there;
   - L ≥ 30 and depth ≥ 5 for U₁₈ᵃ and F₃, where the closure is cheapest per class.

   E334's escape 2 (a 27-run non-torus cycle) and E977 (41 runs) are the controls that need depth well beyond 4; a coincidence (hash) detector over many families is the natural tool.
3. **Speed up low index, the remaining bottleneck.** The SL(2,p) part of the family-length-2 filter is saturated (§5.1), and the C++ low-index code only matches GAP (§5.3). To reach index 12–14 in bulk:
   - canonical-augmentation pruning of non-minimal partial coset tables (as in modern low-index implementations);
   - per-class caching, and sharing across classes related by Aut F₂.

   This is what Round 32's lead 3 (U₁₈ᵃ λ = 20, V20b λ = 21) needs. It was not reached this round.
