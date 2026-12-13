# Round 28, track `towers`: all five open F₂″ tower orbits close at m = 2 (Lean), by an "R ↦ R⁻¹ flip" in a coordinate pair (three found by relator-targeted BFS, two by a new targeted flip search); a BS(3,4)-type Baumslag coordinate with Lemma B″ (Lean); no elliptic image in 13 Baumslag-type frames; C4/P1/P2 coordinate census; a relative simple-homotopy no-go for obstruction invariants

2026-12-13. **No disproof is claimed.** Labels follow the Round 24 plan: **Lean** (theorem name; no `sorry`, no `native_decide`, `#print axioms` = [propext, Classical.choice, Quot.sound]), **proved** (by hand here), **computed** (command in the Reproduction section, with an independent second check), **conjectured**, **heuristic**, **external** (with citation), **open**.

Notation as in Round 27: x, y, X = x⁻¹, Y = y⁻¹; AK(3) = (x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹); Q_m(R) = ⟨x,y | Rᵐ⟩; φ obstructs U if φ(U) ≁AC φ(x,y) in Q. The five open Aut-orbits of Round 27 §7 have representatives

| name | R |
|---|---|
| L20_5 | XXYYxyyxYXXyxYYXyxxy |
| L22_2 | XXXYYxxyyxYXYXXyyxxYxy |
| L22_3 | XXXYYxyXyxxxYXXYXyxxxy |
| L22_4 | XXXYYxyxyxYXXYXyyxxYxy |
| L22_5 | XXXYYxyyxxYXXYXyyxYxxy |

## Summary

1. **All five orbits closed at m = 2 (Lean + computed).**
   - **L20_5:** φ(AK(3)) ~AC φ(x,y) in Q₂(L20_5). Lean: `ACResearch.Round28.TowersL205m2Cert.acEquiv`. Certificate `certificates/round28_towers_ak3_L20_5_m2.json` (130 moves, 1 relator substitution), replayed OK by all three checkers (`round24_coordinator_quotient_replay.py`, `round24_quotients_verify.py`, `round24_quotients_replay3.py`). Found by the relator-targeted BFS at cap 26 (HIT after 424 s, 14 steps). Round 27 ran the same configuration for only 240 s.
   - **L22_2:** the same for Q₂(L22_2). Lean: `ACResearch.Round28.TowersL222m2Cert.acEquiv`. Certificate `certificates/round28_towers_ak3_L22_2_m2.json` (165 moves, 1 substitution), triple-replayed OK. HIT at cap 26 after 332 s.
   - **L22_5:** the same for Q₂(L22_5). Lean: `ACResearch.Round28.TowersL225m2Cert.acEquiv`. Certificate `certificates/round28_towers_ak3_L22_5_m2.json` (155 moves, 1 substitution), triple-replayed OK. HIT at cap 26 after 380 s.
   - **L22_3:** the same for Q₂(L22_3). Lean: `ACResearch.Round28.TowersL223m2Cert.acEquiv`. Certificate `certificates/round28_towers_ak3_L22_3_m2.json` (266 moves, 1 substitution), triple-replayed OK. The relator-targeted BFS did **not** find it (INCOMPLETE after 601 s + 901 s, 6,320,061 states, depth 18). It was found by the **targeted flip search** of §1.4 (`round28_towers_flipsearch.py`, 50 s), which looks directly for the flip shape of item 2.
   - **L22_4:** the same for Q₂(L22_4). Lean: `ACResearch.Round28.TowersL224m2Cert.acEquiv`. Certificate `certificates/round28_towers_ak3_L22_4_m2.json` (310 moves, 1 substitution), triple-replayed OK. The BFS was INCOMPLETE after 600 s (4,190,173 states, depth 15); the flip search found it.
   - By the Aut-closure of AK(3)'s class (Round 27, Lean `CokernelAutCert`), all five closures hold for **every** automorphic image of R (proved, §1.3). So **at m = 2 none of the five open orbits obstructs AK(3)**. Together with Round 27 §7 (whose other F₂″ classes of length ≤ 22, in the enumeration `results/round27_cokernel_f2pp_orbits.txt`, are closed for every m), every F₂″ class of length ≤ 22 in that enumeration is now closed at m = 2.
   - All five orbits remain **open for every m ≥ 3**. Closure at m = 2 says nothing about m = 4, 6, …, because Q_{2k} maps onto Q₂, not conversely.

2. **The mechanism: an R ↦ R⁻¹ flip (computed; proved consequences).** Each certificate has exactly one relator substitution, so it splits into two free AC paths. For R = L20_5:
   - AK(3) ~AC (yRX, v) **in F₂**, with v = xxyXyXY;
   - (yR⁻¹X, v) ~AC (x, y) **in F₂**.
   
   Since R = R⁻¹ in Q₂, this closes Q₂. L22_2 and L22_5 have the same shape:
   - L22_2: AK(3) ~AC (W x⁻¹, YXXyyx) in F₂, with W a cyclic conjugate of R⁻¹, and (W⁻¹x⁻¹, YXXyyx) is AC-trivial in F₂;
   - L22_5: AK(3) ~AC (W x, XYYxxy), with W a cyclic conjugate of R, and (W⁻¹x, XYYxxy) is AC-trivial.
   - L22_3 and L22_4 (§1.4) have this shape by construction: W = xyXyxxxYXXYXyxxxyXXXYY, c = xy, v = XXYxyxy for L22_3, and W = XXYXyyxxYxyXXXYYxyxyxY, c = y, v = XYXyyxY for L22_4.
   - For every m, AK(3) ~AC (W^{1−m}c, v) in Q_m (proved). Moves u ← u·g v^{±1} g⁻¹ (v fixed) shorten W^{1−m}c to explicit pairs T_m:
     - L20_5, m = 3: T₃ = (XYXYxyxYXYXyyxy, xxyXyXY), total length 22;
     - L22_2, m = 3: T₃ = (XXYxyXXyxYYxy, YXXyyx), total length 19;
     - L22_5, m = 3: T₃ = (XYxYYXyyXYxyy, XYYxxy), total length 19. It is AC-equivalent in F₂ to T₃(L22_2): the two lie in the same free component already at cap 22 (computed).
   - The T_m are periodic in m (computed for m ≤ 5), and each presents the trivial group (GAP).
   - **Hence the tower is obstructed at m iff T_m is not AC-trivial in Q_m.**
   - The relator-targeted BFS (cyclic-product moves) finds no trivialization of T₃ with states of total length ≤ 34 for L20_5 or ≤ 28 for L22_2/L22_5 (computed; components exhausted; inconclusive). Within those components T₃ is also not connected to T₄ or to the m = 2 pair.
   - The targeted flip search in mode M = 3, which tests (W⁻²c, v) in place of (W⁻¹c, v), found no witness for any of the five orbits (computed, §1.4; inconclusive).

3. **Lemma B″ (Lean, `TowersBaumslagPQ.baumslag_pq`).** If c⁻¹aᵖc = aᵖ⁺¹, c = g aʲ g⁻¹ and a has finite order, then a = 1. The arithmetic core is n ∣ (p+1)ⁿ − pⁿ ⇒ n = 1 (`eq_one_of_dvd_succ_pow_sub_pow`). For p = 1 this is Round 27's Lemma B′. The hypothesis q = p + 1 is needed: c⁻¹ac = a³ admits ord(a) = 2 (2 ∣ 3² − 1).

4. **A BS(3,4)-type Baumslag coordinate (Lean).**
   - AK(3) ~AC (sBS34, tBS34) in F₂, with sBS34 = yXYxYYYYXyxyy and tBS34 = yXYXyx. This is an 11-move certificate (`TowersBS34Cert.acEquiv_BS34`; also `certificates/round28_towers_ak3_bs34type.json`, accepted by `round24_coordinator_acverify.py`).
   - Modulo sBS34, C = x⁻¹y⁻¹x satisfies C⁻¹y³C = y⁴ (`TowersBS34.bs34_relation`).
   - **Theorem BS34 (Lean, `TowersBS34.not_obstructs_of_bs34type_torsion`).** If the image of y in Q/⟨⟨φ(sBS34)⟩⟩ has finite order, φ does not obstruct AK(3).
   - The cokernel is an HNN extension of BS(4,3) with Δ = 1 that is not residually finite, so it escapes both barriers of Round 27 (proved/computed, §3).
   - New necessary condition **(S7)**: for every α ∈ Aut(F₂), φα(y) has infinite order in Q/⟨⟨φα(sBS34)⟩⟩.
   - The census holds six more such coordinates, of types (2,3) and (3,4) (computed, §3.3).

5. **Ellipticity (computed; negative).**
   - 13 generalized Baumslag-type frames: k ∈ {1, 2}; (p,q) ∈ {(1,2), (2,3), (3,4)}; several j.
   - Every automorphic image of all five words, up to Aut-depth 6 (202–362 images per word, length ≤ 52), is hyperbolic (not conjugate into the vertex group), so Theorems BG′/Y2′/W-type arguments do not apply in these frames.
   - Structural reason in the census frame (§4.2): each word is A·x₂ᵉ·B·x₂⁻ᵉ with A, B ∈ F(x₀,x₁) (proved by rewriting), an alternating word of syllable length 4 in the span-1 amalgam. The normal-form test confirms that this shape is never reduced away (computed).
   - A GAP batch with the 7 new (2,3)/(3,4) coordinates against 164 automorphic images (depth 2) per word, m = 2, coset limit 10⁵, gave 1,148 enumerations and no index 1 (inconclusive).

6. **C4, P1, P2 coordinate census (computed).** Exhausted free cyclic-AC components at caps 22–28:
   - C4 has no BS-type (two Magnus–Moldavanskii syllables) and no generalized Baumslag-type coordinate up to cap 28.
   - P1 has 15 Baumslag-type coordinates: 12 of type (2,3), 2 of type (3,2) and 1 of type (2,1).
   - P2 has 36: 18 of type (1,2), 3 of (2,1), 12 of (2,3), 2 of (3,2) and 1 of (3,4).
   - Theorem V was not generalized to C4 (open).

7. **Direction 3: a no-go for homotopy-type invariants (proved, §6).**
   - For any two unimodular pairs U, U′ that normally generate Q = ⟨x,y | Rᵐ⟩ with R ∈ F₂′, the 2-complexes X_U = K_Q ∪_U e² ∪ e² and X_{U′} are simple-homotopy equivalent **rel K_Q**.
   - Hence the free crossed module π₂(X_U, K_Q) → Q, the relation module, Fox-Jacobian/Whitehead-torsion data over ℤQ, and every other invariant of the relative (simple) homotopy type are constant on such pairs, and are provably useless as obstructions.
   - An obstruction must detect 3-deformation rel K_Q, which is the AC question itself.

## 0. Files

| File | Content |
|---|---|
| `lean/ACResearch/Round28/TowersBaumslagPQ.lean` | Lemma B″: `eq_one_of_dvd_succ_pow_sub_pow`, `conj_pow_pq`, `baumslag_pq`, `baumslag_qp` |
| `lean/ACResearch/Round28/TowersBS34Cert.lean` | generated: `acEquiv_BS34` (AK(3) ~ (sBS34, tBS34) in F₂, 11 moves) |
| `lean/ACResearch/Round28/TowersBS34.lean` | `bs34_relation`, `not_obstructs_of_bs34type_torsion` |
| `lean/ACResearch/Round28/TowersL205m2Cert.lean` | generated (round26_qn_lean_gen.py, namespace renamed): `acEquiv` for Q₂(L20_5) |
| `lean/ACResearch/Round28/TowersL222m2Cert.lean`, `TowersL225m2Cert.lean` | the same for Q₂(L22_2) and Q₂(L22_5) |
| `lean/ACResearch/Round28/TowersL223m2Cert.lean`, `TowersL224m2Cert.lean` | the same for Q₂(L22_3) and Q₂(L22_4) (from the flip-search certificates) |
| `lean/ACResearch/Round28/TowersL22{3,4}{A,B}Cert.lean` | generated (round28_towers_cert.py): the two F₂ halves of each flip closure, `acEquiv_L223A`, `acEquiv_L223B`, `acEquiv_L224A`, `acEquiv_L224B` |
| `certificates/round28_towers_ak3_L20_5_m2.json`, `..._L22_2_m2.json`, `..._L22_3_m2.json`, `..._L22_4_m2.json`, `..._L22_5_m2.json` | round24-quotient-ac-v1 certificates (all five orbits, m = 2) |
| `certificates/round28_towers_ak3_L22_{3,4}_flipA.json`, `round28_towers_L22_{3,4}_flipB.json` | coordinator-ac-v1 F₂ certificates: the two halves of each flip closure |
| `certificates/round28_towers_ak3_bs34type.json` | coordinator-ac-v1 certificate AK(3) → (sBS34, tBS34) |
| `experiments/round28_towers_flip.py` | replays a one-substitution certificate, extracts (W c, v), checks the flip, builds T_m |
| `experiments/round28_towers_cert.py` | literal F₂ certificate + Lean file from a census path (any start pair) |
| `experiments/round28_towers_ellipticity.py` | ellipticity test in the 13 generalized Baumslag frames (Britton/amalgam normal forms) |
| `experiments/round28_towers_bgpq.py` | generalized Baumslag-type pattern search in a census queue |
| `experiments/round28_towers_census.py`, `round28_towers_mm.py` | census with Magnus–Moldavanskii syllable classification |
| `experiments/round28_towers_gapbatch.py` | GAP batch generator (index of ⟨p⟩ in ⟨x,y | s, α(R)ᵐ⟩) |
| `experiments/round28_towers_pqbfs.py` | tiny AC BFS used for `TowersBS34.movesPQ` |
| `experiments/round28_towers_inqueue.py` | membership of given pairs in an exhausted BFS component |
| `experiments/round28_towers_flipsearch.py` | targeted flip search (§1.4); mode M ≥ 3 tests W^{1−M}c |
| `experiments/round28_towers_flipcert.py` | explicit, re-verified cyclic-AC paths AK(3) → (Wc, v) and (W⁻¹c, v) → basis for a flip witness |
| `experiments/round28_towers_flipq.py` | assembles the quotient certificate (Round 27 Aut moves + F₂ half A + alignment + QSUB + F₂ half B) |
| `experiments/round28_towers_flip_gap.g` | GAP: the reduced pairs T_m present the trivial group |
| `results/round28_towers_*` | search logs, ellipticity tables, GAP output, census outputs (see Reproduction) |

## 1. Closures at m = 2

### 1.1 Searches

All searches used `experiments/round26_qn_bfs.cpp` (unmodified; `g++ -O2 -march=native -std=c++17`), from AK(3), symmetry `auto`, plain cap (Δ = 0), single-threaded, under `ulimit -v 3000000`. A hit is a new state whose new coordinate is primitive and whose exponent matrix is unimodular. The builder finishes such a pair in F₂ by explicit moves.

| R | m | cap | result | states | steps | time |
|---|---|---|---|---|---|---|
| L20_5 | 2 | 26 | **HIT** | 1,778,787 | 14 | 424 s |
| L22_2 | 2 | 26 | **HIT** | 4,384,293 | 16 | 332 s |
| L22_5 | 2 | 26 | **HIT** | 4,377,938 | 16 | 380 s |
| L22_3 | 2 | 26 | INCOMPLETE | 4,392,693 | — | 601 s |
| L22_3 (`--resume`) | 2 | 26 | INCOMPLETE | 6,320,061 (depth 18) | — | +901 s |
| L22_4 | 2 | 26 | INCOMPLETE | 4,190,173 (depth 15) | — | 600 s |

L22_3 and L22_4 were closed instead by the targeted flip search (§1.4). A resumed L22_4 run was stopped after about 2 minutes once §1.4 had succeeded.

Logs: `results/round28_towers_search_<R>_m2_cap26.{txt,err}`; the L22_3 resume is in `results/round28_towers_search_L22_3_m2_cap26_resume.{txt,err}`.

### 1.2 Certificates and Lean

- `round24_quotients_cert_gen.py` compiled the three BFS hits.
- L20_5 gives 130 moves (INV 34, RMUL 35, CONJ 60, QSUB 1; raw peak total length 37).
- L22_2 gives 165 moves (INV 32, RMUL 43, CONJ 89, QSUB 1; peak 55).
- L22_5 gives 155 moves (INV 36, RMUL 41, CONJ 77, QSUB 1; peak 53).
- Each QSUB is a single conjugate of R^{±2}: u⁻¹w = h R^{±2} h⁻¹ freely. The Lean file supplies the witness h explicitly, so the Lean proof does not depend on Newman's spelling theorem or on the Dehn algorithm.
- All three independent checkers replay all three certificates from AK(3) exactly to (x, y).
- `round26_qn_lean_gen.py` translated them to Lean. The `QnCert.qcheck` kernel `decide` checks them, and `qcheck_sound` gives `ACEquiv (π rel ∘ decode start) (π rel ∘ decode target)` with rel = R² as a word, start = AK(3) and target = (x, y). That is exactly φ(AK(3)) ~AC φ(x,y) in Q₂(R).
- Each file compiles in about 2 s, and `#print axioms` shows the standard three.
- L22_3 and L22_4 (§1.4) give 266 moves (INV 32, RMUL 49, CONJ 184, QSUB 1; peak 79) and 310 moves (INV 34, RMUL 57, CONJ 218, QSUB 1; peak 55). They pass the same three checkers, and their Lean files `TowersL223m2Cert.lean`, `TowersL224m2Cert.lean` come from the same generator and compile with the standard axioms.

### 1.3 Aut-invariance (proved)

Let α ∈ Aut(F₂) and Q_α = ⟨x,y | α(R)²⟩. α induces an isomorphism ᾱ: Q₂(R) → Q_α that carries π(w) to π_α(α(w)). So the closure gives π_α(α(AK(3))) ~AC π_α(α(x), α(y)). Now:
- α(AK(3)) ~AC AK(3) in F₂ (Aut-closure, Round 27, Lean `CokernelAutCert`);
- (α(x), α(y)) is Nielsen-equivalent, hence AC-equivalent, to (x, y).

AC moves in F₂ map to AC moves in Q_α, so π_α(AK(3)) ~AC π_α(x, y). Hence the m = 2 closure holds for the whole Aut-orbits of L20_5, L22_2 and L22_5.

### 1.4 The targeted flip search: L22_3 and L22_4 (computed + Lean)

§2 shows that the three BFS certificates all have one shape: AK(3) ~AC (Wc, v) in F₂, (W⁻¹c, v) ~AC (x, y) in F₂, W a rotation of R^{±1}, v of length 6–7, c of length ≤ 2. `experiments/round28_towers_flipsearch.py` searches for this shape directly. For each rotation W of R^{±1} (2|R| of them), each v in the 12 cyclic classes of signed-letter images of the three known v's, and each c of length ≤ 2 with det[exp(c); exp(v)] = ±1 (4,224 triples), it tests:
- **(A)** Shorten W⁻¹c by Lemma F1 moves u ← cyc(rot(u)·rot(v^{±1})) (v fixed; best-first, 12 expansions). Accept if the result a is primitive (Whitehead reduction to length 1) and v maps to a generator of F₂/⟨⟨a⟩⟩ ≅ ℤ. Then (W⁻¹c, v) ~AC (x, y) in F₂ by the argument used for P(W⁰) in §2.2 (proved).
- **(B)** Shorten Wc the same way to b. Accept if (b, v), up to the 8 signed letter permutations, lies in AK(3)'s exhausted free cyclic-AC component at cap 24 (197,870 orbits; the queue `AK3_24` built here with the Round 27 census configuration, see Reproduction). Then (b, v) ~AC AK(3) in F₂, by the Aut-closure of AK(3)'s class.

If both hold, the tower closes at m = 2, since Wc = W⁻¹c in Q₂. Output for all five orbits: `results/round28_towers_flipsearch_m2.txt`. The search rediscovers flips for the three orbits closed by BFS, which serves as a sanity check.

| R | triples | (A) | (A)+(B) = closures | time |
|---|---|---|---|---|
| L20_5 (sanity check; closed in §1.1) | 3,840 | 256 | 60 | 45 s |
| L22_2 (sanity check; closed in §1.1) | 4,224 | 100 | 24 | 50 s |
| L22_5 (sanity check; closed in §1.1) | 4,224 | 142 | 42 | 50 s |
| L22_3 | 4,224 | 40 | **14** | 50 s |
| L22_4 | 4,224 | 182 | **74** | 50 s |

**Witnesses used (computed).**
- **L22_3:** W = xyXyxxxYXXYXyxxxyXXXYY (R rotated by 5), c = xy, v = XXYxyxy.
  - Wc reduces in 5 Lemma F1 moves to b = XYxYXyy; (b, v) is 6 moves from AK(3) in the census queue.
  - W⁻¹c reduces in 7 moves to a = Xyy, which is primitive with v ↦ y (x = y²).
  - Here W·c is a 24-letter subword of R^∞, so the engine's Dehn rule (K₀ = 23) would perform the flip. But (Wc, v) has total length 31 > 26, which plausibly explains why the cap-26 BFS missed it (heuristic).
- **L22_4:** W = XXYXyyxxYxyXXXYYxyxyxY, c = y, v = XYXyyxY. b = XXyxYxy (a queue path of 6 moves from AK(3), then 2 Lemma F1 moves); a = XXy (8 Lemma F1 moves).

**Certificates.** `experiments/round28_towers_flipcert.py` writes both chains as explicit cyclic-AC paths and re-verifies every step. `experiments/round28_towers_cert.py` (unchanged from §3) turns them into literal F₂ certificates in coordinator-ac-v1 format, each accepted by `round24_coordinator_acverify.py` and each also a Lean theorem:

| piece | file | Lean |
|---|---|---|
| L22_3: (xxxyyyy, xYxyXy) ~AC (Wc, v) up to rotation/inversion, 49 moves | `certificates/round28_towers_ak3_L22_3_flipA.json` | `TowersL223ACert.acEquiv_L223A` |
| L22_3: (W⁻¹c, v) ~AC (X, Y), 37 moves | `certificates/round28_towers_L22_3_flipB.json` | `TowersL223BCert.acEquiv_L223B` |
| L22_4: (YYYXXXX, YxYXyX) ~AC (Wc, v), 34 moves | `certificates/round28_towers_ak3_L22_4_flipA.json` | `TowersL224ACert.acEquiv_L224A` |
| L22_4: (W⁻¹c, v) ~AC (Y, X), 44 moves | `certificates/round28_towers_L22_4_flipB.json` | `TowersL224BCert.acEquiv_L224B` |

`experiments/round28_towers_flipq.py` assembles one round24-quotient-ac-v1 certificate from AK(3), in this order:
1. the Round 27 moves from AK(3) to its signed-letter image (`CokernelAutCert.moves_invy`; for L22_4, `moves_invy` followed by `moves_swap` transported by invy);
2. certificate A;
3. explicit INV/CONJ alignment moves to the literal pair (Wc, v);
4. one QSUB, Wc → W⁻¹c, where (Wc)⁻¹W⁻¹c = c⁻¹W⁻²c is a single conjugate of R^{∓2};
5. certificate B;
6. finishing moves to (x, y).

The result is `certificates/round28_towers_ak3_L22_{3,4}_m2.json`. All three quotient checkers accept it (`results/round28_towers_cert_checks.txt`), and `round26_qn_lean_gen.py` turns it into `ACResearch.Round28.TowersL22{3,4}m2Cert.acEquiv` (standard axioms). So the Lean statement for L22_3 and L22_4 is the same as for the other three, φ(AK(3)) ~AC φ(x,y) in Q₂(R), and it is self-contained.

**Flip search at m = 3 (computed; see §7).** The same search with W^{−2}c in place of W⁻¹c in (A) (in Q₃, W = W⁻²), 40 expansions: **no witness for any of the five orbits.**

| R | triples | (B) | (B)+(A) |
|---|---|---|---|
| L20_5 | 3,840 | 244 | 0 |
| L22_2 | 4,224 | 160 | 0 |
| L22_3 | 4,224 | 68 | 0 |
| L22_4 | 4,224 | 140 | 0 |
| L22_5 | 4,224 | 164 | 0 |

Output: `results/round28_towers_flipsearch_m3.txt`. A failure here only says that this narrow family contains no m = 3 flip closure.

## 2. The flip, and what it says about m ≥ 3

### 2.1 Structure of the three certificates (computed; `round28_towers_flip.py`)

Each certificate contains exactly one QSUB, and every other move is an AC move in F₂.
- Replaying up to the QSUB shows the start pair is AC-equivalent **in F₂** to the pre-substitution pair.
- The post-substitution pair is AC-equivalent **in F₂** to (x, y).

The script checks the shape of both pairs.

- **L20_5:** pre = (u, v) = (yXXYYxyyxYXXyxYYXyxxyX, xxyXyXY), with u = y·R·x⁻¹ literally. Post = (XXYxyyXYxxyXYYXyyx, v), whose first word is freely conjugate to R⁻¹·x⁻¹y.
- **L22_2:** pre = (W·X, YXXyyx), with W = XYYXXyyxxxYXyXXYYxxyxy a cyclic conjugate of R⁻¹. Post = (YXYXXyyxxYxyXXXYYxxyy, YXXyyx), conjugate to W⁻¹·X.
- **L22_5:** pre = (W·x, XYYxxy), with W = xyyxxYXXYXyyxYxxyXXXYY a cyclic conjugate of R. Post = (yyxxxYXXyXYYxyxxyXXYY, XYYxxy), conjugate to W⁻¹·x.

So, writing P(Z) = (Z·c, v):

  AK(3) ~AC P(W) in F₂,  P(W⁻¹) ~AC (x, y) in F₂,  and W = W⁻¹ in Q₂.

### 2.2 Consequences for every m (proved)

**Lemma F1 (proved; its core is Round 24 Lean `ACEquiv.mul_right_mem_normalClosure_single`).** If ū and ū′ are conjugate in G_v = F₂/⟨⟨v⟩⟩, then (u, v) ~AC (u′, v) in F₂.

*Proof.* Write u′ = g u g⁻¹ n with n a product of conjugates of v^{±1}. Each factor h v^{±1} h⁻¹ is appended by the moves: conjugate v by h, invert it if needed, multiply u by it, then undo the operations on v. A final conjugation of u by g finishes. ∎

**Corollary F2.** For every m ≥ 2: AK(3) ~AC P(W^{1−m}) in Q_m(R). So AK(3) is obstructed in Q_m(R) iff P(W^{1−m}), or any pair obtained from it by Lemma F1, is not AC-trivial in Q_m(R).

*Proof.* AK(3) ~ P(W) in F₂, hence in Q_m, and W = W^{1−m} in Q_m. ∎

**The reduced pairs T_m (computed).** Best-first reduction by Lemma F1 moves (v fixed) gives:

| tower | m | length of W^{1−m}c | reduced T_m (first word; v as above) | total length |
|---|---|---|---|---|
| L20_5 | 3 | 36 | XYXYxyxYXYXyyxy | 22 |
| L20_5 | 4 | 56 | XYXYxyxYXYXyyxy·XYXYxyyxy | 31 |
| L20_5 | 5 | 76 | XYXYxyxYXYXyyxy·(XYXYxyyxy)² | 40 |
| L22_2 | 3 | 41 | XXYxy·XXyxYYxy | 19 |
| L22_2 | 4 | 63 | XXYxy·(XXyxYYxy)² | 27 |
| L22_2 | 5 | 85 | XXYxy·(XXyxYYxy)³ | 35 |
| L22_5 | 3 | 35 | XYxYYXyyXYxyy | 19 |
| L22_5 | 4 | 57 | XXYxYYXyyXYxyyXYxxYxy | 27 |
| L22_5 | 5 | 79 | XXYxYYXyyXYxyyXYxYYxyyXYxxYxy | 35 |

- The m = 2 analogues are (XYxYXyy, xxyXyXY), (XXYxy, YXXyyx) and (XYXyy, XYYxxy), all AC-trivial in F₂ (computed: free BFS reaches a primitive pair in 3, 2 and 1 steps).
- GAP enumerates the trivial subgroup of every T_m for m = 2, 3, 4 with index 1 (computed, `results/round28_towers_flip_gap.txt`). So each T_m is a balanced presentation of the trivial group.
- The tower question at m is the AC-triviality of the explicit pair T_m in Q_m.
- In F₂, the T_m (m ≥ 3) form two explicit one-parameter families of balanced presentations of the trivial group. Each family member closes one tower level if it is AC-trivial in F₂.
- For L22_2 the family is exactly F_k = (A·Bᵏ, v₂), with A = XXYxy, B = XXyxYYxy and v₂ = YXXyyx (computed for k ≤ 3), and F_k ≈ P(W^{−(k+1)}):
  - F₋₁ = (A B⁻¹, v₂) ~ (X, v₂) is trivial;
  - F₀ is trivial;
  - P(W) itself reduces, with v fixed, to (XXYxxYXyy, YXXyyx), a cyclic conjugate of A B⁻². So **F₋₂ ~AC AK(3) in F₂** (computed).
- In Q_m, P(W^j) depends only on j mod m, so F_k ~AC F_{k+m} there. Hence AK(3) ~ F₋₂ ~ F_{m−2} = T_m in Q_m, and the m-th tower is closed iff T_m is AC-trivial in Q_m.
- For L20_5 and L22_5 the analogous reductions of P(W) give (XYYXyxy, xxyXyXY) and (XXyxYxYxy, XYYxxy), of total length 14 and 15, which are AC-equivalent to AK(3) in F₂ (computed).
- **T₃(L22_2) ~AC T₃(L22_5) in F₂** (computed: the second lies in the exhausted cap-22 component of the first, 248 orbits; the components at caps 22–28 coincide). The shortest pairs in that component have total length 17, e.g. (YXXyyxxx, YYXyxyyxx). So the m = 3 towers of L22_2 and L22_5 reduce to the same F₂-class of balanced presentations of the trivial group, evaluated in different quotients.
- **P(W⁰) = (c, v) is AC-trivial for the three BFS towers (proved).** In each case c is primitive (c = Xy, X, x), and v maps to a generator of F₂/⟨⟨c⟩⟩ ≅ ℤ: for L20_5, y ↦ x sends v = xxyXyXY to x; for L22_2 and L22_5, v ↦ y^{±1}. Complete c to a basis (c, d). Then v = d^{±1}·n with n ∈ ⟨⟨c⟩⟩, so (c, v) ~AC (c, d^{±1}) by the Lemma F1 move (with the roles of the two coordinates swapped), and that pair is a basis. So in F₂ the family k ↦ P(Wᵏ) has P(W⁻¹) and P(W⁰) AC-trivial and P(W¹) ~AC AK(3). A sufficient test for closing level m is therefore: W^{1−m}c is conjugate to c or to W⁻¹c in ⟨x, y | v, R^m⟩.
- **AK(3) is not in the cap-28 component of T₃(L22_2) (computed).** None of the eight signed-permutation images of AK(3) occurs among its 622,732 orbits (`round28_towers_inqueue.py`). So no path of the engine's moves through pairs of total length ≤ 28 connects T₃(L22_2) to AK(3) in F₂. This says nothing about longer paths.

**Searches from T₃ (computed; inconclusive).** These are plain BFS, exhausted:
- L20_5, T₃: caps 24, 26, 28, 30, 32, 34 give components of 29; 254; 1,528; 9,150; 53,632; 312,085 orbits, with NOHIT and no Dehn firing.
- L22_2, T₃: caps 22, 24, 26, 28 give 248; 1,597; 10,238; 622,732 orbits, NOHIT.
- L22_5, T₃: the same counts (the same component), NOHIT.

The relator-targeted search at m = 3 can only use Q₃ (runs of length > 3|R|/2) at peak length ≥ 31 (L20_5) or ≥ 34 (L22_2).

**Why m = 2 is special (heuristic).** In Q₂ the substitution W → W⁻¹ preserves length, so it can be made inside a pair of moderate length, and here it happens to land in the trivial class. For m ≥ 3, W → W^{1−m} lengthens the word. After the Lemma F1 reductions one gets T_m, whose length grows linearly in m, and these data show no uniform pattern in m.

## 3. Lemma B″ and the BS(3,4)-type coordinate

### 3.1 Lemma B″ (Lean)

`TowersBaumslagPQ.baumslag_pq`: in any group, c⁻¹aᵖc = aᵖ⁺¹, c = g aʲ g⁻¹ and aⁿ = 1 (n > 0) imply a = 1.

*Proof.*
- Iterating gives c⁻ᵏ a^{pᵏ} cᵏ = a^{(p+1)ᵏ} (`conj_pow_pq`).
- Let N = ord(a). Then c^N = g a^{jN} g⁻¹ = 1, so a^{p^N} = a^{(p+1)^N}, and N ∣ (p+1)^N − p^N.
- Suppose N > 1 and let r be the least prime factor of N. Then r divides neither p nor p+1.
- So u = (p+1)p⁻¹ ∈ (ℤ/r)^× satisfies u^N = 1 and u^{r−1} = 1. Since gcd(N, r−1) = 1, u = 1, i.e. r ∣ 1. Contradiction.
- Hence N = 1. ∎

`baumslag_qp` handles the orientation c⁻¹aᵖ⁺¹c = aᵖ. The file also records `2 ∣ 3² − 1`, which shows that the hypothesis q = p+1 cannot be dropped as stated.

### 3.2 Theorem BS34 (Lean)

- `TowersBS34Cert.acEquiv_BS34`: AK(3) ~AC (sBS34, tBS34) in F₂ (11 literal moves). The certificate was generated by `round28_towers_cert.py` from a 3-move cyclic census path; the coordinator verifier accepts it with peak total length 29.
- `bs34_relation`: for every ρ: F₂ → M with ρ(sBS34) = 1, C = ρ(x)⁻¹ρ(y)⁻¹ρ(x) satisfies C⁻¹ρ(y)³C = ρ(y)⁴.
- `not_obstructs_of_bs34type_torsion`: let φ be surjective and let the image of φ(y) in M = Q/⟨⟨φ(sBS34)⟩⟩ have finite order.
  - Lemma B″ applies with a = ȳ, c = C̄, g = x̄⁻¹, j = −1, so ȳ = 1 and M is cyclic, generated by x̄.
  - TH05 Theorem 1⁺ (`pair_metabelian_cokernel`) with (p, q) = (y⁻¹, x⁻¹y) gives (sBS34, tBS34) ~ (y⁻¹, x⁻¹y) in Q. The basis (y⁻¹, x⁻¹y) is AC-equivalent to (x, y) by the 4-move path `movesPQ`, found with `round28_towers_pqbfs.py`.
  - With the certificate, φ(AK(3)) ~AC φ(x,y).
- By Aut-closure, the condition must hold in every automorphic frame. This gives (S7) of the Summary.

**Why it is new (proved/computed).**
- The Magnus–Moldavanskii form of sBS34 is a₀³a₁⁻¹a₀⁻⁴a₁ with a_i = x⁻ⁱyxⁱ (`round28_towers_mm.py`). So G = F₂/⟨⟨sBS34⟩⟩ is an HNN extension, with stable letter x, of V = ⟨a₀, a₁ | a₁⁻¹a₀⁴a₁ = a₀³⟩ ≅ BS(4,3), along ⟨a₀⟩ → ⟨a₁⟩ (both infinite cyclic).
- V embeds in G, and BS(4,3) is not residually finite (external: Baumslag–Solitar 1962; Meskin 1972), so G is not residually finite.
- Δ_s = 1 (computed, `round27_cokernel_coord_census.alexander`), so G′ = G″ is perfect. It is nontrivial since V is non-abelian, hence not free.
- So G escapes barriers (a) and (b) of Round 27, as BG does. The earlier BS(3,4) coordinates r₂ and C′ (cokernel BS(3,4), with G″ free) do not.

### 3.3 Six more generalized Baumslag coordinates (computed)

`round28_towers_bgpq.py` on AK(3)'s cap-24 cyclic-AC component (153,580 relators) found 19 census relators of the form (g xʲ g⁻¹)⁻¹ xᵖ (g xʲ g⁻¹) x^{−q}, or an automorphic image (depth ≤ 2) of one (`results/round28_towers_bgpq_AK3_c24.txt`). Eleven are Round 27's (1,2)/(2,1) types and their images; one is an image of a (3,4) type (XXYXYXYXYxyyxyxyxY). The seven new literal ones are:
- (3,4): XXXXYXyxxxYxy (= sBS34 up to D₈), XXXXYXXyxxxYxxy, XXXXYXXXyxxxYxxxy, XXXXYYXyyxxxYYxyy;
- (2,3): XXXYXXyxxYxxy, XXXYYXyyxxYYxyy, XXXYYXXyyxxYYxxyy.

All have Δ = 1 and are non-ascending (computed). Each gives a necessary condition of the same form via Lemma B″ (p = 2 or 3; proved by the argument of §3.2) once a literal path from AK(3) is extracted. Only sBS34 has a literal certificate and a Lean theorem in this round.

## 4. Ellipticity

### 4.1 The test (computed; `round28_towers_ellipticity.py`)

For s = c⁻¹xᵖcx^{−q} with c = yᵏxʲy⁻ᵏ and x_i = y⁻ⁱxyⁱ, the relation is x_{i−k}^{−j} x_i^p x_{i−k}^j = x_i^q.
- For k = 1, G = HNN(V, y) with V = BS(p,q)⟨a = x₁, w = x₀ʲ⟩ *_{w = x₀ʲ} ⟨x₀⟩.
- For k = 2, ker(y-exponent) = E * O.

A word is **elliptic** if it is conjugate into V with one of the three torsion-transferring forms in the script's docstring. Each step of the test is an equality or a conjugation in G. Normal forms are Britton (with coset representatives) for BS(p,q) and reduced amalgam syllables for V.

Calibration reproduces Round 27:
- in the BG frame, [x,y] is elliptic and the length-14 class is conjugate to a, but [x²,y²] is not elliptic;
- in the sY2 frame, [x²,y²] is elliptic with w-exponent 2, and L20_3 is elliptic after x ↔ y.

**Result.** For the 13 frames (k,j,p,q) ∈ {(1,−1..−3,1,2), (2,−1..−3,1,2), (1,−2,2,3), (2,−1,2,3), (2,−2,2,3), (1,−1..−3,3,4), (2,−1,3,4)} and all five words:
- depth 4 (length ≤ 44) gives no elliptic image;
- depth 6 (length ≤ 52; 290, 300, 202, 362 and 322 images for L20_5, L22_2, …, L22_5) gives no elliptic image; every image is hyperbolic.

Outputs: `results/round28_towers_ellipticity_d4.txt`, `_d6.txt`. This is a finite search, not a proof of non-ellipticity.

### 4.2 Structure (proved by rewriting)

In the frame x_i = y⁻ⁱxyⁱ, the five words are cyclically:

| R | x_i-word | form A·x₂ᵉ·B·x₂⁻ᵉ |
|---|---|---|
| L20_5 | x₀⁻²x₂x₀x₁⁻²x₀x₂⁻¹x₁² | A = x₁²x₀⁻², B = x₀x₁⁻²x₀, e = 1 |
| L22_2 | x₀⁻³x₂²x₀x₁⁻¹x₂⁻²x₀²x₁ | A = x₀²x₁x₀⁻³, B = x₀x₁⁻¹, e = 2 |
| L22_3 | x₀⁻³x₂x₁⁻¹x₀³x₁⁻²x₂⁻¹x₁³ | A = x₁³x₀⁻³, B = x₁⁻¹x₀³x₁⁻², e = 1 |
| L22_4 | x₀⁻³x₂x₁x₀x₁⁻²x₂⁻¹x₀²x₁ | A = x₀²x₁x₀⁻³, B = x₁x₀x₁⁻², e = 1 |
| L22_5 | x₀⁻³x₂x₀²x₁⁻²x₂⁻¹x₀x₁² | A = x₀x₁²x₀⁻³, B = x₀²x₁⁻², e = 1 |

In each case B ≡ A⁻¹ in K^ab, with K = ker(y-exponent), which is why R ∈ F₂″.

In a k = 1 frame the relevant part of K is V₀ *_{⟨x₁⟩} V₁, with V_i generated by x_i, x_{i+1}. There R = [A][x₂ᵉ][B][x₂⁻ᵉ] is an alternating word of syllable length 4. It is cyclically reduced, hence not conjugate into a vertex group, unless A or B lies in the edge group ⟨x₁⟩ of V₀, or x₂ᵉ lies in it in V₁. The normal-form test of §4.1 checks exactly this. It confirms hyperbolicity in all 13 frames, for the identity image and for all automorphic images up to depth 6 (computed).

### 4.3 GAP (computed; inconclusive)

`round28_towers_gapbatch.py results/round28_towers_coords_new7.txt 2 40 2 100000 <5 words>`: 7 coordinates × 164 images = 1,148 enumerations of ⟨x,y | s, α(R)²⟩ over ⟨y⟩, with no index 1 and 1,148 failures at 10⁵ cosets (`results/round28_towers_gap_new7_d2.txt`). L20_5 and L22_2 close at m = 2 anyway (§1), by the flip of §2 rather than through any of these cokernels.

## 5. C4, P1, P2 (computed)

Free cyclic-AC components, D₈ symmetry (`round26_qn_bfs.cpp --R xyXY --m 12/15`, cap below K₀ so no Dehn firing), all exhausted:

| pair | orbits at caps 22 / 24 / 26 / 28 | distinct relators at cap 28 |
|---|---|---|
| C4 = (xxxxyXy, xyyyxYY) | 634 / 3,492 / 19,275 / 108,455 | 104,476 |
| P1 = (XyyxYYY, xYXXyxx) | 2,738 / 17,600 / 108,123 / 680,700 | 645,360 |
| P2 = (XyyxYYY, xyXXyxx) | 3,186 / 21,814 / 326,912 / 1,880,041 | 1,681,855 |

- **C4:**
  - no relator with two Magnus–Moldavanskii syllables (no BS(p,±q) cokernel) up to cap 28;
  - no generalized Baumslag-type relator, with patterns (p,q) ∈ {(1,2), (2,3), (3,4)} and reverses, |g| ≤ 6, |j| ≤ 4, Aut-depth 2;
  - Δ = 1 for 527 relators (322 ascending, 205 non-ascending) at cap 28.
  - So the census method finds no BS- or BG-type coordinate for C4, and Theorem V was **not** generalized to C4 (open).
- **P1:** 15 generalized Baumslag-type relators: 12 of type (2,3), 2 of (3,2) and 1 of (2,1), e.g. XXXYXyxxYxy (length 11; g = y, j = −1, type (2,3)). All 15 have Δ = 1 and are non-ascending.
- **P2:** 36: 18 of type (1,2) (e.g. XXYXXyxYxxy, and XXYYXyyxYYxyy with the sY2 shape), 3 of (2,1), 12 of (2,3), 2 of (3,2) and 1 of (3,4).
- Caveats:
  - the AC classes of C4, P1, P2 are not known to be Aut(F₂)-closed, so a coordinate gives a condition only in its literal frame;
  - literal paths were not extracted (`round27_cokernel_census_path.py` assumes start = AK(3)).

Outputs: `results/round28_towers_census_C4_c28.txt`, `results/round28_towers_bgpq_{C4,P1,P2}_c28.txt`, and the BFS logs `results/round28_towers_census_logs.txt`. The table's orbit counts are the final NOHIT counts of the original runs; the saved stderr logs show the last completed depth.

## 6. Direction 3: relative simple-homotopy no-go (proved)

Let Q = ⟨x,y | S⟩ with S = Rᵐ ∈ [F₂,F₂], and let K_Q be its presentation complex. For a pair U = (u₁,u₂) whose images normally generate Q and whose exponent matrix is unimodular, put X_U = K_Q ∪_{φ(u₁)} e² ∪_{φ(u₂)} e².

**Proposition H.** For any two such pairs U, U′ there is a simple homotopy equivalence X_U → X_{U′} that is the identity on K_Q and is a homotopy equivalence under K_Q.

*Proof.*
- (i) π₁(X_U) = Q/⟨⟨φ(U)⟩⟩ = 1.
- (ii) Cellular chains: ∂(e_S) = ev(S) = 0, and ∂ restricted to the two new cells is the unimodular exponent matrix. So H₁(X_U) = 0, and H₂(X_U) ≅ ℤ is generated by e_S, i.e. by the image of [K_Q] ∈ H₂(K_Q).
- (iii) Extend id_{K_Q} over the two new cells of X_U. Their attaching words are null-homotopic in the simply connected X_{U′}. The resulting f sends the generator e_S to e_S, so it is an isomorphism on H₂. By Hurewicz and Whitehead, f is a homotopy equivalence.
- (iv) A homotopy equivalence between spaces under a cofibration K_Q ↪ X that restricts to the identity is a homotopy equivalence under K_Q (external: R. Brown, *Topology and Groupoids*, 7.4.2; tom Dieck, *Algebraic Topology*, Prop. 5.1.10).
- (v) Wh(π₁ X_U) = Wh(1) = 0, so f is simple. ∎

**Consequences (proved).**
- Any functor of the pair (X_U, K_Q) up to homotopy equivalence under K_Q takes the same value on AK(3) and on (x,y) in every such Q, and so separates nothing. This covers:
  - π₂(X_U, K_Q) as a crossed Q-module (the free crossed module on φ(U));
  - its abelianization (relation-module data, Fox Jacobians modulo the ∂S-rows);
  - relative homology with any coefficients;
  - k-invariants.
- **Whitehead torsion over ℤQ is unavailable.** X_U is simply connected, so it carries no nontrivial local system, and the only torsion is in Wh(1) = 0. Raw Fox Jacobians J(U) ∈ M₂(ℤQ) are not invariants: conjugation u ↦ gug⁻¹ adds (1 − φ(gug⁻¹))∂g, which is not a row operation because φ(u) ≠ 1 in Q.
- **What is left.** AC-equivalence in Q implies a 3-deformation of X_U rel K_Q. An obstruction must therefore distinguish 3-deformation from simple homotopy rel K_Q. This is the relative form of the (generalized) AC problem, for which no invariant is known.
- **Bass–Serre/hierarchy data** (the Magnus–Moldavanskii splitting of Q, ellipticity of coordinates) are not AC-invariant. They enter only through coordinate arguments (sufficient conditions for closure), as in §3–§4 (heuristic: no invariant built from them is known).
- By Round 27's barriers and the Round 24 no-go theorems, finite, solvable and residually-finite-cokernel data also fail. Corollary F2 now adds an exact reformulation: for L20_5 and L22_2, obstruction at m is equivalent to non-triviality of the explicit pair T_m in Q_m.

## 7. Honest limits

- No obstruction of any kind was found. The m = 2 closures remove candidates; they are not obstructions.
- The T_m reformulation (§2) is exact, but every search from T₃ failed. Search failures are not obstructions.
- Ellipticity was tested only in 13 chain-type frames and to Aut-depth 6. The 693 non-ascending Δ = 1 coordinates of Round 27 were not tested for ellipticity: a general test needs Magnus-subgroup membership in their vertex groups. They were tested by GAP in Round 27 (8 frames of L20_5, m = 2: no index 1).
- The six further (2,3)/(3,4) coordinates of §3.3 have census paths but no literal certificates or Lean theorems in this round.
- Theorem V was not generalized to C4, P1 or P2.
- All five orbits remain **open for every m ≥ 3**. The m = 2 closures say nothing about m = 4, 6, …, because Q_{2k} maps onto Q₂, not conversely. The flip search in mode M = 3 found no witness for any of the five (4,224 triples per orbit, 68–244 of them passing (B), none passing (A)). That is a search failure in a narrow family, not an obstruction.
- The flip search depends on the AK(3) cap-24 queue and on a fixed list of 12 v-classes; it is a heuristic generator of candidates. Its hits are turned into certificates, and only the certificates are claimed.

## Reproduction

All commands from the repository root. Engine: `g++ -O2 -march=native -std=c++17 -o qbfs experiments/round26_qn_bfs.cpp`. Heavy jobs were run under `nice -n 10 bash -c 'ulimit -v 3000000; …'`.

```
# AK(3) free census queue (cap 24; K0 = 25 > cap, so no Dehn firing) and the BS(3,4)-type path
./qbfs --R xyXY --m 12 --cap 24 --symm D8 --dir AK3_24 --time 240 --expect 2
python3 -B experiments/round28_towers_bgpq.py AK3_24/queue.bin 24 6 4 2      # -> results/round28_towers_bgpq_AK3_c24.txt
python3 -B experiments/round27_cokernel_census_path.py AK3_24/queue.bin 24 XXXXYXyxxxYxy > results/round28_towers_path_bs34.txt
python3 -B experiments/round28_towers_cert.py results/round28_towers_path_bs34.txt XXXXYXyxxxYxy ak3_bs34type xxxYYYY xyxYXY --lean BS34
python3 -B experiments/round24_coordinator_acverify.py certificates/round28_towers_ak3_bs34type.json
# m = 2 searches (one at a time; each <= 600-3000 s; INCOMPLETE runs continued with --resume)
./qbfs --R XXYYxyyxYXXyxYYXyxxy  --m 2 --cap 26 --symm auto --start xxxYYYY xyxYXY --dir D1 --time 3000 --expect 30
./qbfs --R XXXYYxxyyxYXYXXyyxxYxy --m 2 --cap 26 --symm auto --start xxxYYYY xyxYXY --dir D2 --time 600 --expect 30
#   (likewise L22_3, L22_4, L22_5; logs results/round28_towers_search_*_m2_cap26.{txt,err})
# certificates and checks
python3 -B experiments/round24_quotients_cert_gen.py --R XXYYxyyxYXXyxYYXyxxy --m 2 \
   --path results/round28_towers_search_L20_5_m2_cap26.txt --out certificates/round28_towers_ak3_L20_5_m2.json
python3 -B experiments/round24_quotients_cert_gen.py --R XXXYYxxyyxYXYXXyyxxYxy --m 2 \
   --path results/round28_towers_search_L22_2_m2_cap26.txt --out certificates/round28_towers_ak3_L22_2_m2.json
python3 -B experiments/round24_quotients_cert_gen.py --R XXXYYxyyxxYXXYXyyxYxxy --m 2 \
   --path results/round28_towers_search_L22_5_m2_cap26.txt --out certificates/round28_towers_ak3_L22_5_m2.json
python3 -B experiments/round24_coordinator_quotient_replay.py certificates/round28_towers_ak3_L2*_m2.json
python3 -B experiments/round24_quotients_verify.py certificates/round28_towers_ak3_L2*_m2.json
python3 -B experiments/round24_quotients_replay3.py certificates/round28_towers_ak3_L2*_m2.json
python3 -B experiments/round26_qn_lean_gen.py certificates/round28_towers_ak3_L20_5_m2.json L205m2 OUT.lean
#   (then rename the namespace ACResearch.Round26.QnCert.L205m2 to ACResearch.Round28.TowersL205m2Cert; likewise L222m2, L225m2)
# flip analysis and T_m (writes the table of section 2.2)
python3 -B experiments/round28_towers_flip.py certificates/round28_towers_ak3_L20_5_m2.json XXYYxyyxYXXyxYYXyxxy 5
python3 -B experiments/round28_towers_flip.py certificates/round28_towers_ak3_L22_2_m2.json XXXYYxxyyxYXYXXyyxxYxy 5
python3 -B experiments/round28_towers_flip.py certificates/round28_towers_ak3_L22_5_m2.json XXXYYxyyxxYXXYXyyxYxxy 5
# T_3 searches (free / Q_3)
./qbfs --R XXYYxyyxYXXyxYYXyxxy --m 3 --cap 34 --symm auto --start XYXYxyxYXYXyyxy xxyXyXY --dir D3 --time 120
./qbfs --R XXXYYxxyyxYXYXXyyxxYxy --m 3 --cap 28 --symm auto --start XXYxyXXyxYYxy YXXyyx --dir D4 --time 90
./qbfs --R XXXYYxyyxxYXXYXyyxYxxy --m 3 --cap 28 --symm auto --start XYxYYXyyXYxyy XYYxxy --dir D5 --time 90
python3 -B experiments/round28_towers_inqueue.py D4/queue.bin 28 XYxYYXyyXYxyy,XYYxxy   # T_3(L22_5) in T_3(L22_2)'s component
# targeted flip search (section 1.4); AK3_24 = the AK(3) free cap-24 queue built above (~50 s per tower)
python3 -B experiments/round28_towers_flipsearch.py AK3_24/queue.bin 24 XXXYYxyyxxYXXYXyyxYxxy 12   # L22_5 sanity: 42 hits
python3 -B experiments/round28_towers_flipsearch.py AK3_24/queue.bin 24 XXXYYxyXyxxxYXXYXyxxxy 12   # L22_3: 14 hits
python3 -B experiments/round28_towers_flipsearch.py AK3_24/queue.bin 24 XXXYYxyxyxYXXYXyyxxYxy 12   # L22_4: 74 hits
#   (outputs: results/round28_towers_flipsearch_m2.txt; mode M = 3: append "3 40", results/round28_towers_flipsearch_m3.txt)
python3 -B experiments/round28_towers_flipcert.py AK3_24/queue.bin 24 XXXYYxyXyxxxYXXYXyxxxy xyXyxxxYXXYXyxxxyXXXYY xy XXYxyxy 12 L223flip
python3 -B experiments/round28_towers_cert.py L223flip_A.path xyXyxxxYXXYXyxxxyXXXYYxy ak3_L22_3_flipA xxxyyyy xYxyXy --lean L223A
python3 -B experiments/round28_towers_cert.py L223flip_B.path X L22_3_flipB yyxxxYXXXYxyxxyXXXYx XXYxyxy --lean L223B
python3 -B experiments/round28_towers_flipq.py XXXYYxyXyxxxYXXYXyxxxy xyXyxxxYXXYXyxxxyXXXYY xy XXYxyxy invy \
   certificates/round28_towers_ak3_L22_3_flipA.json certificates/round28_towers_L22_3_flipB.json certificates/round28_towers_ak3_L22_3_m2.json
python3 -B experiments/round28_towers_flipcert.py AK3_24/queue.bin 24 XXXYYxyxyxYXXYXyyxxYxy XXYXyyxxYxyXXXYYxyxyxY y XYXyyxY 12 L224flip
python3 -B experiments/round28_towers_cert.py L224flip_A.path XYXyyxxYxyXXXYYxyxy ak3_L22_4_flipA YYYXXXX YxYXyX --lean L224A
python3 -B experiments/round28_towers_cert.py L224flip_B.path X L22_4_flipB yXYXYXyyxxxYXyXXYYxyxxy XYXyyxY --lean L224B
python3 -B experiments/round28_towers_flipq.py XXXYYxyxyxYXXYXyyxxYxy XXYXyyxxYxyXXXYYxyxyxY y XYXyyxY invy+swap \
   certificates/round28_towers_ak3_L22_4_flipA.json certificates/round28_towers_L22_4_flipB.json certificates/round28_towers_ak3_L22_4_m2.json
#   (the four path files are kept as results/round28_towers_L22{3,4}flip_{A,B}.path; the start pairs of the A halves are the
#    signed-letter images of AK(3) whose literal endpoint is (Wc, v) up to rotation/inversion)
python3 -B experiments/round24_coordinator_acverify.py certificates/round28_towers_*flip*.json
python3 -B experiments/round26_qn_lean_gen.py certificates/round28_towers_ak3_L22_3_m2.json L223m2 OUT.lean   # likewise L224m2; rename namespace
# GAP: T_m present the trivial group
gap -q -o 2g experiments/round28_towers_flip_gap.g                            # -> results/round28_towers_flip_gap.txt
# GAP batch of section 4.3
python3 -B experiments/round28_towers_gapbatch.py results/round28_towers_coords_new7.txt 2 40 2 100000 \
   XXYYxyyxYXXyxYYXyxxy XXXYYxxyyxYXYXXyyxxYxy XXXYYxyXyxxxYXXYXyxxxy XXXYYxyxyxYXXYXyyxxYxy XXXYYxyyxxYXXYXyyxYxxy > b.g
gap -q -o 2g b.g                                                              # -> results/round28_towers_gap_new7_d2.txt
# ellipticity
python3 -B experiments/round28_towers_ellipticity.py --depth 6 --maxlen 52 <the five words>
# C4/P1/P2 census (free runs: --R xyXY --m 12 (cap 22) / 15 (caps 24-28) --symm D8 --start <pair> --dir <p>_<cap>)
python3 -B experiments/round28_towers_census.py C4_28/queue.bin 28                # -> results/round28_towers_census_C4_c28.txt
python3 -B experiments/round28_towers_bgpq.py <p>_28/queue.bin 28 6 4 2           # -> results/round28_towers_bgpq_<p>_c28.txt
# Lean (no ulimit)
cd lean && lake build ACResearch.Round28.TowersBS34 && for n in L205m2 L222m2 L223m2 L224m2 L225m2 L223A L223B L224A L224B; do lake env lean ACResearch/Round28/Towers${n}Cert.lean; done
```

Second checks:
- quotient certificates (all five orbits): three independent replayers, plus the Lean kernel;
- the flip halves: `round24_coordinator_acverify.py` plus Lean, and every path step re-verified in `round28_towers_flipcert.py` and again as literal moves in `round28_towers_cert.py`;
- the BS(3,4) certificate: `round24_coordinator_acverify.py` plus Lean;
- T_m triviality: two GAP methods, coset enumeration over the trivial subgroup and LowIndexSubgroups;
- the flip shape: checked inside `round28_towers_flip.py` by free-conjugacy tests, independent of the builder.

## Leads for Round 29

1. **Flips of higher order.** At m = 2 every open orbit was closed by a flip (Wc, v) → (W⁻¹c, v). At m = 3 a closure of the same kind needs (W⁻²c, v), or (W^{1+3k}c, v), to be AC-trivial in F₂ (or in Q₃), with (Wc, v) ~AC AK(3). The M = 3 flip search found none among 4,224 triples per orbit (§1.4). Next steps:
   - widen the v-list to all second coordinates of length ≤ 9 in AK(3)'s cap-24 component, and c to length ≤ 3;
   - replace criterion (A) by membership in the exhausted trivial component at a larger cap;
   - search pairs (Wc, v) where W·c is a long subword of R^∞, which is what made L22_3 work (24 letters of R^∞ against K₀ = 23).
   
   The same tool should be run on Round 27's F₂″ enumeration extended to length 24. At m = 2 the first open cases now have length ≥ 24.
2. **The T_m families.** Decide whether T₃(L20_5) = (XYXYxyxYXYXyyxy, xxyXyXY) or T₃(L22_2) = (XXYxyXXyxYYxy, YXXyyx) is AC-trivial in Q₃ (or in F₂). Approaches:
   - relator-targeted search at peak ≥ 34;
   - the run-adaptive cap;
   - analysing G_v. For v = xxyXyXY, G_v = F(a₋₂, a₋₁) ⋊ ℤ with the Fibonacci monodromy a₋₂ ↦ a₋₁, a₋₁ ↦ a₋₂a₋₁ (proved by the Magnus–Moldavanskii rewriting v = a₋₂a₋₁a₀⁻¹ with a_i = x⁻ⁱyxⁱ). By Lemma F1, a conjugacy in G_v between W^{1−m}c and the first word of a known trivial pair with the same v would close the tower at m. For elements of x-exponent −1 this is a twisted-conjugacy problem in F₂, which is decidable (external: Bogopolski–Martino–Maslakova–Ventura 2006). This is a sufficient test, not an equivalence.
   
   A non-trivial T_m would be a new, explicit candidate that is AC-equivalent to AK(3) in Q_m.
3. **(S7) and the six further Baumslag coordinates.** Extract literal certificates for the six (2,3)/(3,4) coordinates of §3.3 and test the conditions "y has finite order modulo φα(s)" for the surviving towers at m = 3. Also build the general ellipticity test for the 693 non-ascending Δ = 1 coordinates, which needs Magnus-subgroup membership in one-relator vertex groups.
