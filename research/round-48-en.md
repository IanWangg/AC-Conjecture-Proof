# Round 48 — track en (E(n) family): packing audit, a 256-bit word store, configurations of Cl^K(n, 0), the f₁ frame

**No disproof is claimed.** No frame, coincidence or family-test element outside D occurred in any closure run this round
(audit reruns, n = 13, 18–20 and 30, and the f₁-seeded closures n = 9–12); nothing is eliminated.

Notation as in Round 47: E(n) = (R_n, W_E), R_n = xⁿyx^{1−n}y, W_E = xyXYYYXYYYXyxyyy; L = 2n + 22, bwl = 2n + 20; D is the
local group of order 12; f₀ = Fam(R_n, [W_E]), f₁ = Fam(W_E, [R_n]); Cl⁺(n, 0) is the torus-ball-seeded closure and Cl^K(n, 0)
the closure that also gets the exact f₀ slice (Round 47 §3). "Consistent" means that no frame, coincidence or family-test
element outside D appears, with FAMESC = FAMOPEN = 0.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Packing audit, static.** In all eleven engines (round36_torus_open … round43_exact_open) the exact-torus start word is pushed with `pack_w` with no length check (site U1). The `--descend` de-duplication key `in.insert(pack_w(c0))` (site U2) is unguarded in round39_undirected_open and round40_en_open; round40_exact–round43 already guard it. All other `pack_w` sites are guarded (fallbacks or `exit(3)`), bounded by `L ≤ 56` (`torus_exact_family` returns early for L > 56), or in test modes. | computed (grep, `results/round48_en_audit.txt` part A; read line by line) |
| 2 | **Packing audit, stored logs.** Of 274 stored engine logs, 105 contain an exact-torus start word longer than 60 letters (up to 353 letters; 28 logs have one of ≥ 256 letters). **All 105 are E(n) closures** (Round 37 census, Rounds 40 and 44–47, and the coordinators' reproductions of them). No torus-layer closure of Rounds 36–39, no exact closure of Rounds 37–46, including the certified V20b bwl 27 L 27 (longest start word 33) and E562 bwl 34 L 34 (53), and none of the 19 repository results files with family lines (longest 59) is affected. | computed (`results/round48_en_audit.txt` part B; scanner and second check by the signature files, part C) |
| 3 | **What the overflow did.** In 96 E(n) signature files and 8 census signatures, the garbage word spawned nodes in exactly five runs: Cl(11, 4) (Round 45), Cl⁺(14, 0) (Round 46), Cl⁺(17, 0), Cl^K(14, 0), Cl^K(17, 0) (Round 47, unfixed) — in each, the same two artifact nodes (the class q = x⁷y²x⁷y²x⁷y²x⁵y³x²y² and the "third torus family" re-entry). No artifact end state anywhere. Site U2 is harmless in every stored run: descend start words have ≤ 120 letters (Round 39, MCAP 120) or ≤ 114 (the single E(n) descent node), and by `top_byte_no_collision` a corrupted key of a word of 61–255 letters never equals the key of a word of ≤ 60 letters. | computed + **Lean** `ACResearch.Round48.EnPack.{top_byte_ge, top_byte_no_collision, top_byte_mod}` |
| 4 | **Guarded builds of all eleven engines** (`experiments/round48_en_guard.py`): `pack_w` aborts with exit code 5 and a FATAL message on a word longer than 60 letters (fails loudly, never truncates); the start word is processed unpacked (full fidelity, not dropped); the descend key is guarded. All compile. | computed |
| 5 | **Reruns with the guarded engine** of every distinct affected E(n) closure (65 seed/flag combinations of Rounds 40–47, the 8 census closures of Round 37) and two torus-layer closures (control): **every consistency number and class set is identical to the stored run, except the five artifact runs**, where exactly the artifact nodes disappear. Corrected Cl(11, 4): nodes 46,784 (was 46,786), classes 31,854 (31,855), end states 34,187 (34,188), family-test triples 31,863 (31,872), still all in D. **No published conclusion changes**; the corrected numbers of Cl⁺(14, 0), Cl⁺(17, 0), Cl^K(14, 0), Cl^K(17, 0) are Round 47's. | computed (`results/round48_en_reruns.txt`) |
| 6 | **The n = 13 memory failure was the overflow** (start words of 197 and 273 letters unpacked to garbage words). With the guard, Cl⁺(13, 0) and Cl^K(13, 0) finish in 41–45 s, consistent and exactly on the affine lines. | computed |
| 7 | **256-bit word store** (`experiments/round48_en_wide.py`: `unsigned _BitInt(256)` keys, ≤ 120 letters, guard > 120): identical to the 128-bit engine at n = 9, 13, 17; **Cl⁺(n, 0) and Cl^K(n, 0) for n = 18, 19, 20 and 30 are consistent and exactly on Round 47's affine lines** (Cl^K(30, 0): nodes 11,952, classes 5,382, end states 6,650, triples 5,387; start words of up to 613 letters processed unpacked). So Cl^K(n, 0) is consistent and exactly affine for every n = 9–20 and for n = 30. | computed (bounded; not a statement for all n) |
| 8 | **Configurations of Cl^K(n, 0), n = 9–20.** With runs x^{±k}, k ≥ 3, as "long", every class is a skeleton plus a profile (its long-run lengths). There are **2,188 skeletons, all present at n = 9 and none new up to n = 20**; for every skeleton the profile sets satisfy **P(n+1) = (P(n) + e) ∪ (P(n) + e′)** with e, e′ ∈ {0,1}^m (two-sided ascent) at every step: 1,994 skeletons with e = e′ (fixed count; long runs a·n + c, a ∈ {0,1}), 86 split families (count +1 per n) and 108 ordered split families (count +1 per 2 n). The skeletons and ascent pairs of n = 9–12 alone predict the class sets of Cl^K(n, 0) exactly at n = 13, 17–20 and 30. Every class has a two-run ascent (never a one-run ascent); the two-longest-run descent has fibres of size 1 (2,355 + 140(n − 9)) and 2 (exactly 86). Node types follow the same ascent; 3,103 of 3,133 recorded spawn-edge types do (the rest are first-parent choices that depend on the seed order). | computed (bounded n-range) |
| 9 | Theorem U⁺ symbolically (spawning and the family test commute with Δ/A for all n): **not proved**; item 8 gives the configuration list and the exact statement to prove (§3.4). | open |
| 10 | **f₁ frame.** Round 47's images x ↦ a³ba²ba³b, y ↦ a²b are not simultaneous (with them W_E ↦ a non-trivial element). The simultaneous images are the conjugates by h = a²ba² of ν(x), ν(y) (Round 45 §2.1): **x ↦ a³ba²ba³b, y ↦ ba²**, both reduced of weight 9 and 3; W_E ↦ 1 and the key of R_n has weight 18n − 23 (n = 2–200). Hence every cyclic word has key weight ≤ 9e + 3f, and **every f₁-partner of length ≤ L has at most 36 letters y^{±1}, at least 2n − 14 letters x^{±1} and cancellation loss C ≤ 221, for every n**. | proved (weight subadditivity **Lean** `w5_subadd`; arithmetic **Lean** `f1_letter_count`, `f1_y_le_36`) + computed check (`experiments/round48_en_f1weights.py`) |
| 11 | **f₁ membership test** (Lemma 4.3): V is an f₁-partner iff φ(V) is conjugate in ℤ/5 ∗ ℤ/2 to φ(R_n)^ε and p − q = −ε (centre of the torus-knot group detected by H₁). | proved (+ computed checks: 2,000 random partners and Round 46's 2,106 f₁ words pass, 0 of 122,270 mutants) |
| 12 | **Seeding the known f₁ words outside the ball** (cap-raised balls: 2,106, 2,326, 2,546, 2,766 words at n = 9, 10, 11, 12, all verified by Lemma 4.3) into Cl^K(n, 0): consistent, same nodes and end states, **no new class**; the short ones replace the T(2,5) re-entry nodes one for one (126 + 10(n − 9) nodes). | computed (lower bound for the f₁ slice; n = 9–12) |
| 13 | Exact f₁ slice for n = 9–12: not done; Lemma 4.3 and the junction table (§4) are the inputs for an enumerator. | open |

## 1. Packing audit (decisive question 1)

### 1.1 The defect

All eleven engines key cyclic words by `pack_w`: letter i in bits 2i, 2i+1 of an `__uint128_t`, the length in bits 120–127.
This is exact for ≤ 60 letters. For a longer word the letter bits from position 60 on land in the length byte and beyond
(shift counts ≥ 128 wrap on x86 with GCC), so `unpack_w(pack_w(w))` is a different word u. Two places pack unbounded words:

* **U1** (all eleven engines): `torus_exact_family(P, Q, s, L, out)` starts with `out.push_back(pack_w(canon_cyc(s)))` for the
  start word s of an exact torus family; the caller then processes `unpack_w(exf[q])` for every q, so u is treated as a
  family member: its torus test, its reflection (if torus) and, if not torus, a new frozen node (W_new = u) are produced. The
  members found by the block-sequence enumeration have ≤ L ≤ 56 letters (the function returns early for L > 56) and are exact.
* **U2** (round39_undirected_open, round40_en_open): the `--descend` branch inserts `pack_w(c0)` of the start word c0 into a
  local de-duplication set that otherwise only receives words of ≤ L letters. round40_exact_open – round43_exact_open guard it
  ("no packed key for words > 60").

Everything else is safe: `frozen_family_fast`/`frozen_family_sym` (Round 38 on) fall back or `exit(3)` beyond 60 letters,
`ball_packed` (Round 40 exact on) exits, the c16 path checks `base + E ≤ 60`, and the `--torusfam` test mode is not used in
closures (`results/round48_en_audit.txt` part A lists all 351 lines).

**Lemma 1.1 (Lean `top_byte_ge`, `top_byte_no_collision`, `top_byte_mod`).** If 61 ≤ m ≤ 255, the top byte of the corrupted
key of an m-letter word is (m mod 256) ∨ t ≥ 61, so it differs from the top byte ℓ ≤ 60 of every exactly packed word.
Consequence: U2 can never drop a genuine word ≤ L from the de-duplication set when the start word has ≤ 255 letters, which
holds in every stored run (part D: Round 39 runs have MCAP 120; the only E(n) descent node, in Round 40's E(5) run, has
≤ 114 letters). U1 is not a collision problem: there the garbage word itself is processed, also for 61 ≤ m ≤ 255 (Cl(11, 4):
m = 208).

### 1.2 Which stored results are affected

Scanner (`experiments/round48_en_scanlogs.py FILELIST BASE`): every enumerated exact torus family prints its start word (no `--show` limit),
so a log's family lines list all start words of the run segment. Over the 274 engine logs in the shared scratch directory
and the 19 repository results files that contain family lines:

| group | logs | with a start word > 60 | longest |
|---|---|---|---|
| torus layers: torus36, bridge37, coverage38, undirected39, exact37 | 100 | 0 | 53 |
| exact closures exact40–exact46 (incl. certified V20b bwl 27 L 27, E562 bwl 34 L 34) | 45 | 0 | 53 |
| coordinators' reproductions of torus-layer/exact runs (r36c, r37c, r39c, r42c) | 8 | 0 | 34 |
| repository `results/*.txt` with family lines (19 files) | 19 | 0 | 59 |
| **E(n): census37, en40, en44, en45, en46, en47, coordinators' r40c, r44c, r45c, r46c, r47c** | 121 | **105** | 353 |

(Part B of `results/round48_en_audit.txt`.) So the overflow touches only E(n) closures (re-entry start words into the T(2, 2n−1) and T(2,5) families have 61–353
letters) and nothing that the certified closures or the torus-layer conclusions rest on.

### 1.3 What the overflow produced (second check, from the signature files)

For each of the 96 E(n) signature files and the 8 census signatures (`experiments/round48_en_sigartifacts.py SIG ...`): every node whose frozen word is a torus class and whose
start word has > 60 letters, the word the engine processed for it, all its descendants and the end states recorded with it
(part C). **Descendants exist in exactly five runs, two nodes each, no artifact end state anywhere**:

| run | start word | processed u | artifact nodes |
|---|---|---|---|
| Cl(11, 4) (Round 45 `capr/en11_undd4`) | 208 letters, family x⁵y² | 247 letters | q = x⁷y²x⁷y²x⁷y²x⁵y³x²y², then its T(2,5) re-entry ("family 3") |
| Cl⁺(14, 0) (Round 46 `tb`) | 293 | 247 | the same two |
| Cl⁺(17, 0) (Round 47 `tb`) | 353 | 247 | the same two |
| Cl^K(14, 0), Cl^K(17, 0) (Round 47 `sl14`, `sl17`, unfixed) | 293, 353 | 247 | the same two |

In all other affected runs the garbage word spawned no node and no end state was recorded with it (0 descendants); it only
changes the "words"/"states" counters and the printed least word of its component, and the guarded reruns (§1.4) reproduce
every consistency number and class set. Round 47 already retracted the third torus family and corrected the four Round 46/47
runs; Cl(11, 4) was still uncorrected.

### 1.4 The guarded engines and the reruns

`experiments/round48_en_guard.py SRC OUT` patches an engine:
(G1) `pack_w` (and `canon_pack_raw`/`canon_fast` where present) prints `FATAL (Round 48 guard): pack_w on a word of m letters
(the 128-bit key holds 60)` and exits with code 5 on a word longer than 60 letters — no truncation anywhere;
(F1) `torus_exact_family` does not pack a start word longer than 60 letters; the caller then processes the family as the list
[start word (unpacked, first), members ...], so the start word keeps its role as in a correct run (Round 47's fix dropped it
instead; both give the same closure at n = 17, see §2); a counter "exact torus family start words longer than 60 letters
(processed unpacked)" is printed; (F2) the descend key is inserted only for ≤ 60 letters. Compiled for all eleven engines
(`g++ -O2 -march=native -std=c++17`).

Reruns (`experiments/round48_en_rerun.sh`, comparison `experiments/round48_en_cmp.py`, census `experiments/round48_en_census.sh`;
`results/round48_en_reruns.txt`). The stored E(n) logs were grouped by (n, mode, cap, seed file hash): 65 distinct closures.

| stored closures | distinct reruns | result |
|---|---|---|
| Round 40 Cl(n, 0) (directed; directed, mcap 2000; undirected; f2 family test), n = 5–17, incl. Round 44's n = 15–17 and the coordinators' reproductions | 32 | identical (every number, class set +0 −0) |
| Round 45 Cl(n, 2), n = 9–16 (capr, c2sym, coordinator) | 8 | identical |
| Round 45 Cl(n, 4), n = 9, 10, 11, 13, 14 | 5 | identical except Cl(11, 4) (artifact) |
| Round 46 Cl⁺(n, 0) (tb, nob), n = 9–16; Cl^K(n, 0) (sl), n = 9–12; slice-seeded Cl(9, 2) | 13 | identical except Cl⁺(14, 0) (artifact) |
| Round 47 Cl⁺(n, 0), Cl^K(n, 0), n = 14–17 (tb, sl, fix, fixK, coordinator) | 7 | identical to Round 47's fixed runs |
| Round 37 census closures, n = 5–12 (guarded census engine) | 8 | identical (every number, class set) |
| torus-layer controls, Round 39 undirected v22 bwl 24 L 28 and e562 bwl 30 L 32 (guarded Round 39 engine, with `--descend`) | 2 | identical (every number and class set, including v22's 53 FAMOPEN triples, which Round 39 separated by quotients; the full logs differ only in the guard's summary line); no start word > 60 |

The five artifact runs, stored → guarded rerun (nodes / classes / T(2,·) end states / family-test triples; every outside-D count
0 before and after; the one class lost is q):

| run | stored (artifact) | guarded rerun |
|---|---|---|
| Cl(11, 4), Round 45 | 46,786 / 31,855 / 34,188 / 31,872 | 46,784 / 31,854 / 34,187 / 31,863 |
| Cl⁺(14, 0), Round 46 | 7,196 / 3,053 / 3,557 / 3,069 | 7,194 / 3,052 / 3,556 / 3,060 (= Round 47 fix14) |
| Cl⁺(17, 0), Round 47 tb | 7,994 / 3,443 / 4,043 / 3,459 | 7,992 / 3,442 / 4,042 / 3,450 (= Round 47 fix17) |
| Cl^K(14, 0), Round 47 sl14 | 7,378 / 3,143 / 3,739 / 3,156 | 7,376 / 3,142 / 3,738 / 3,147 (= Round 47 fixK) |
| Cl^K(17, 0), Round 47 sl17 | 8,236 / 3,563 / 4,285 / 3,576 | 8,234 / 3,562 / 4,284 / 3,567 (= Round 47 fixK) |

Each artifact removed 2 nodes, 1 class, 1 end state and 9 family-test triples. The guard never fired (no FATAL exit) in any
rerun, so no other site packs a word longer than 60 letters in these runs.

**Conclusion of the audit.** The only published conclusions that rested on artifact nodes were Round 45/46's third torus family
and sporadic class (retracted in Round 47). The Round 45 numbers of Cl(11, 4) change in the last digits (table above); its
consistency does not. Every other published number of an E(n) closure is reproduced exactly by the guarded engine, and the
certified closures and torus-layer results are not affected at all (no start word > 60 letters).

## 2. A 256-bit word store; n = 13 and n = 18–20

`experiments/round48_en_wide.py` turns the guarded Round 40 engine into a wide one: `typedef unsigned _BitInt(256) K128`
(clang 18), length in bits 248–255, guard at 120 letters (exit 5), four-limb hash, all 60-letter limits raised to 120 and the
`L > 56` early return of `torus_exact_family` to `L > 116`. Build: `clang++ -O2 -march=native -std=c++17 -w`.
Validation: at n = 9 (Round 46 `sl9` seeds) and n = 17 (Round 47 `fixK/fix17` seeds) the wide engine reproduces the 128-bit
closures exactly (all numbers, class sets +0 −0); at n = 13 it agrees with the guarded 128-bit engine.

Runs (`experiments/round48_en_rerun.sh`, wide binary, same flags as Rounds 46/47, `--twl 41` at n = 20 so that the
T(2, 2n−1) re-entry stays enabled as for n ≤ 19; seeds: Round 47's for n = 13, 18, 19; for n = 20 the same recipe,
`round46_en_tballseeds.py 20 62 0 -` plus the f₀ slice words outside B₀(20) from Round 47's `f0/slice_n20_C62.txt`; for n = 30
the same recipe with `--twl 61`, the dump of `experiments/round47_en_f0slice.cpp` with n = 30, C = 82 (40,358 words = 19,274 + 1,004·21, as Round 47's formula says)
and `round47_en_missing.py 30` (B₀(30) has 28,742 words, all in the slice; 11,616 = 2,376 + 440·21 slice words outside it), the
W_E-frozen ball having 8,678 words; 37,420 + 11,616 seed lines):

| n | closure | engine | nodes | classes | T(2,·) end states | family-test triples | outside D | time |
|---|---|---|---|---|---|---|---|---|
| 13 | Cl⁺(13, 0) | guarded 128-bit | 6,928 | 2,922 | 3,394 | 2,930 | 0 | 45 s |
| 13 | Cl^K(13, 0) | guarded 128-bit and 256-bit | 7,090 | 3,002 | 3,556 | 3,007 | 0 | 41 s |
| 18 | Cl⁺(18, 0) | 256-bit | 8,258 | 3,572 | 4,204 | 3,580 | 0 | 77 s |
| 18 | Cl^K(18, 0) | 256-bit | 8,520 | 3,702 | 4,466 | 3,707 | 0 | 75 s |
| 19 | Cl⁺(19, 0) | 256-bit | 8,524 | 3,702 | 4,366 | 3,710 | 0 | 86 s |
| 19 | Cl^K(19, 0) | 256-bit | 8,806 | 3,842 | 4,648 | 3,847 | 0 | 74 s |
| 20 | Cl⁺(20, 0) | 256-bit | 8,790 | 3,832 | 4,528 | 3,840 | 0 | 37 s |
| 20 | Cl^K(20, 0) | 256-bit | 9,092 | 3,982 | 4,830 | 3,987 | 0 | 38 s |
| 30 | Cl⁺(30, 0) | 256-bit | 11,450 | 5,132 | 6,148 | 5,140 | 0 | 102 s |
| 30 | Cl^K(30, 0) | 256-bit | 11,952 | 5,382 | 6,650 | 5,387 | 0 | 103 s |
Every number equals Round 47's affine prediction (Cl⁺: nodes 5,864 + 266(n − 9), classes 2,402 + 130(n − 9), end states
2,746 + 162(n − 9), triples 2,410 + 130(n − 9); Cl^K: 5,946 + 286(n − 9), 2,442 + 140(n − 9), 2,828 + 182(n − 9),
2,447 + 140(n − 9)); "outside D" counts end states, frame and seed coincidences and family-test elements outside D (all 0, and
FAMESC = FAMOPEN = 0). Time = closure phase of the engine on the shared machine.

Round 47 could not run n = 13 (`std::bad_alloc`) and n ≥ 18 (L > 56). Both obstacles are gone: n = 13 failed because the
garbage words of the 197- and 273-letter start words were processed as family members; with the guard the closures take
41–45 s (table).

## 3. Configurations of Cl^K(n, 0) (decisive question 2)

Data: the class dumps of Cl^K(n, 0), n = 9–20 (Round 46 `sl9`–`sl12`, this round's n = 13, Round 47 `fixK/fix14`, `sl15`,
`sl16`, this round's n = 17–20 with the wide engine), and the signature files of the same runs.

### 3.1 Skeletons and profiles

A class word W (canonical frozen word) is a cyclic sequence of runs. Call an x-run x^{±k} *long* if k ≥ T. The *skeleton* of
W is the run sequence with each long run replaced by its sign, up to rotation and inversion; the *profile* is the tuple of
long-run lengths read off the canonical skeleton (`experiments/round48_en_skeleton.py T n:clsfile ...`).

**Observation 3.1 (computed, n = 9–20, T = 3).** Every class of Cl^K(n, 0), n = 9–20, has one of **2,188
skeletons, all of which occur already at n = 9**. For every skeleton σ (with m long runs) and every n = 9–19 there are
e, e′ ∈ {0, 1}^m with **P_σ(n + 1) = (P_σ(n) + e) ∪ (P_σ(n) + e′)**. In 2,080 skeletons one pair works at every step: 1,994 have
e = e′ (|P_σ(n)| constant), 86 have e ≠ e′ (|P_σ(n)| = |P_σ(9)| + (n − 9)); every such e, e′ has exactly two entries 1, except
for x⁵y² (e = 0). In the other 108 skeletons the profile set is a half-interval: two pieces of lengths k and n − 1 − k + c
with k ≤ n − 1 − k + c (e.g. X* Y x* Y X Y³ X Y³ X y x y³ x y² x* Y with profiles (9, 3, 5) at n = 9, (10, 3, 6), (10, 4, 5) at
n = 10, …); there the pair alternates with the parity of n — e ≠ e′ at the steps where |P_σ| grows by one, e = e′ at the
others (54 skeletons start with each parity). Totals: 2,442 + 140(n − 9) classes (86 + 108/2 = 140). **The list is predictive: the skeletons and the ascent pairs read off n = 9–12 alone reproduce the class
sets of Cl^K(n, 0) exactly for n = 13, 17, 18, 19, 20** (`PREDICT=N:cls python3 experiments/round48_en_skeleton.py 3 …`;
`results/round48_en_config.txt` part 2), and also the 5,382 classes of Cl^K(30, 0) (parts 2′ and 2″: predicted from n = 9–20 and from n = 9–12 alone, no class missing or extra).

The three kinds are exactly the configurations that Round 47 predicted from the counts: (i) e = e′: the long runs are
a·n + c with a ∈ {0, 1} (two runs with a = 1: x^{n+c} and X^{n−1+c′}, the images of R_n's two runs); (ii) the split
families: R_n's X-run is split into X^k … X^{n−1−k+c} by an inserted f₀/f₁ piece, and P(n) is an interval in k that grows by
one per unit of n; (iii) split families in which the two pieces are ordered (k ≤ the other piece), so the interval grows every second
step. The thresholds T = 4 and 5 give the same picture with boundary effects (a split piece X^k with k < T counts as
short, so 2,468 resp. 2,898 skeletons, some first occurring only at n = 10–13); with T = 3 every skeleton is already present
at n = 9.

### 3.2 Ascent and descent

`experiments/round48_en_config.py` (literal words, n = 9–20): for every n = 9–19, **every class of Cl^K(n, 0) except x⁵y² has an
ascent into Cl^K(n + 1, 0) by lengthening exactly two x-runs by one letter, and none by lengthening one run**; every class of
Cl^K(n + 1, 0) except x⁵y² is reached. The canonical descent (shrink the two longest x-runs) maps all but 55 classes of
Cl^K(n + 1, 0) into Cl^K(n, 0), with fibres of size 1 (2,355 + 140(n − 9)) and size 2 (exactly 86 for every n), one class
(x⁵y²) not hit. The 55 classes that do not descend by this rule are split-family members in which the rule shrinks the wrong
run (e.g. x¹⁰yX⁴y³xYXY³XYxy³X⁴y at n = 10, two pieces of equal length); they do descend by the two-run rule of §3.1.

### 3.3 Nodes and spawn edges

`experiments/round48_en_edges.py 3 n:sigfile ...`: mapping each node (W, s) to (skeleton of W, D-coset of its frame, node
kind) with the profile of W, **all 2,188 node types satisfy the two-sided ascent on n = 9–20** (the second word s is not
used: which member of Fam(W, [s]) the engine stores depends on the seed order). The signature records one parent per node
(the first found); these spawn edges number 3,244 + 114(n − 9) and form 3,133 edge types, of which 3,103 follow the ascent.
Most of the other 30 occur for n ≤ 17 and not for n ≥ 18; the seed files of n ≤ 17 contain the 10 Round 40 base lines, those
of n ≥ 18 do not, and we attribute the difference to the recorded first parents (not analysed further). A statement about
edges has to be made about the full spawn relation, which the signature does not record.

### 3.4 What remains for Theorem U⁺

With item 8 the configuration list is explicit: 2,188 skeletons with base profiles at n = 9 and ascent vectors (e, e′). A
symbolic Theorem U⁺ needs, for every skeleton σ and every n ≥ 9:

1. *Spawn commutation.* The children of a state with skeleton σ and profile p (all states reachable by one spawn step: the
   frame change, the torus test, the frozen-family BFS up to L) are the states with the child skeletons and profiles
   p_child(p), where p_child is affine in p and commutes with p ↦ p + e and p ↦ p + e′. For the f₀ side this is Round 47's
   Δ/A on the f₀ slice; the open part is the frame change and the family BFS for states with an inserted piece.
2. *Family test commutation.* The family-test elements of a pair of components depend only on the skeleton (constant in n),
   as observed (all in D, 2,447 + 140(n − 9) triples).
3. *f₁ input.* The f₁ slice (§4).

None of these is proved here; the computed data (n = 9–20) are consistent with all three.

## 4. f₁: the right frame and a letter bound (decisive question 3)

### 4.1 The frame

Round 45 §2.1 gives ν ∈ Aut F₂ with ν(W_E) conjugate to (x⁵y²)⁻¹ (cyclic reduction XYYXXXX; so ⟨⟨ν(W_E)⟩⟩ = ⟨⟨x⁵y²⟩⟩), ν(x) = XXYxyxxyxxxyxxyxx, ν(y) = XXYXXYXyxx, so G_{W_E}/Z = ℤ/5 ∗ ℤ/2 =
⟨a⟩ ∗ ⟨b⟩ with a = x, b = y in the new frame. The images ν(x), ν(y) are hyperbolic, with cyclic normal forms a³ba²ba³b
(weight 9) and a²b (weight 3), as Round 47 says — but these two cyclic forms are not a simultaneous choice: with
x ↦ a³ba²ba³b, y ↦ a²b, W_E maps to a non-trivial element. Conjugating ν(x), ν(y) by the same h = a²ba² gives

  **x ↦ a³ b a² b a³ b, y ↦ b a²** (linear normal forms of weight 9 and 3),

with W_E ↦ 1 and cyclic weight K(R_n) = 18n − 23 for n = 2–200 (`experiments/round48_en_f1weights.py`; weight of a syllable
a^k is min(k, 5 − k), of b is 1).

**Lemma 4.1 (proved).** For every cyclic word w with e letters x^{±1} and f letters y^{±1}, K(w) ≤ 9e + 3f.
*Proof.* In the frame above the image of w is a product of e reduced words of weight 9 and f of weight 3; the syllable weight
is subadditive (Lean `w5_subadd`: |i + j|₅ ≤ |i|₅ + |j|₅ on ℤ/5; b·b = 1), so reduction never increases the total weight, and
the cyclically reduced weight is at most the linear one. ∎ (Checked on all cyclically reduced words of length ≤ 8.)

**Corollary 4.2 (proved; arithmetic Lean `f1_letter_count`, `f1_y_le_36`).** Every f₁-partner R′ of R_n with |R′| ≤ L has
K(R′) = 18n − 23, hence with C = 9e + 3f − K ≥ 0: 6f + C ≤ 221 and 6e ≥ 12n − 89 + C. So R′ has at most 36 letters y^{±1},
at least 2n − 14 letters x^{±1}, and loses at most 221 weight units to cancellation — bounds independent of n.

**Lemma 4.3 (proved; checked numerically).** Let p, q be the exponent sums of x and y. A word V is an f₁-partner of R_n
(V ~ R_n^ε in G = G_{W_E} for some ε = ±1) **iff φ(V) is conjugate in Q to φ(R_n)^ε and p(V) − q(V) = −ε.**
*Proof.* ν is an automorphism of F₂ (greedy Nielsen reduction of (ν(x), ν(y)) ends at (x, y), part 6 of the script) and
ν(W_E) ~ (x⁵y²)⁻¹, so ν induces G ≅ ⟨x, y | x⁵y²⟩, the (2, 5) torus-knot group; its centre Z is infinite cyclic (generated by x⁵ = y⁻²)
and G/Z = Q. The exponent sums of W_E are (−1, −1), so H₁(G) = ℤ²/⟨(1, 1)⟩ ≅ ℤ via p − q, and (p − q)(R_n^ε) = −ε. The
map Z → H₁(G) is non-zero (otherwise G → H₁(G) ≅ ℤ would factor through Q, whose abelianisation ℤ/10 is finite), hence
injective. If φ(V) = φ(k)φ(R_n)^ε φ(k)⁻¹, then V = k R_n^ε k⁻¹ z in G with z ∈ Z, and z maps to (p − q)(V) + ε in H₁(G); so
z = 1 iff (p − q)(V) = −ε. The converse is clear. ∎
So membership in f₁ is decided by a cyclic normal form in ℤ/5 ∗ ℤ/2 and one exponent sum — the acceptance test of an exact
f₁ enumerator needs no word problem in G. (`experiments/round48_en_f1weights.py` part 5 checks the "only if" direction on
2,000 random partners R_n^ε ∏ g W_E^{±1} g⁻¹, n = 9–12, 20: all pass. Independently, `experiments/round48_en_f1test.py 9`
on Round 46's 2,106 f₁ words of length ≤ 40 from the cap-42–48 balls (§4.4 there): all 2,106 pass, and 0 of their 122,270
freely reduced single-letter mutants pass.) Note that p − q = ±1 forces |V| odd.

### 4.2 Junctions

In the new frame the two-letter losses (9 or 3 per letter minus the weight of the reduced product) are 6 for xy, XY, yx, YX
and 0 for all other freely reduced pairs; losses are not additive over longer words (xyx loses 6, not 12; xyX, xyy, xYX, YYX
lose 11, …; full table in `results/round48_en_f1.txt`). With C ≤ 221 and ≤ 36 letters y^{±1}, an f₁-partner is a cyclic word
of long x-runs separated by at most 36 short junction words, and its image must spell the cyclic normal form of R_n's key up to
≤ 221 weight of cancellation. This is the input for an exact enumerator (a DFS over junction words with the target's cyclic
normal form as an automaton); not written this round.

### 4.3 Seeding the known f₁ words outside B₁(n) (a lower bound, not the slice)

Round 46 (§4.4 there) found 2,106 partners of R_9 of length ≤ 40 in the W_E-frozen balls at caps 42–48 that are not in the
cap-40 ball B₁(9); all pass Lemma 4.3. Seeded into Cl^K(9, 0) as further lines (W_E frozen, partner R′, frame I; Round 46's
`sl9` seeds + 2,106 lines; guarded engine, same flags): **consistent** — nodes 5,946 and T(2,·) end states 2,828 as in
Cl^K(9, 0), none outside D, 2,441 classes, 2,443 family-test triples, none outside D, FAMESC = FAMOPEN = 0. The node sets agree
except for 126 nodes: in Cl^K(9, 0) they are the T(2,5) re-entry nodes (W = x⁵y², reached from a 193-letter start word),
in the seeded run 126 start nodes with W = one of the 252 seeded words of length 37 take their place (2,828 start nodes
instead of 2,702; no re-entry happens), so the bookkeeping class x⁵y² and its 4 family-test triples disappear; **no new class**. (Computed;
`results/round48_en_f1.txt` part 8.)
The same for n = 10, 11, 12, with the cap-raised words computed by Round 46's `round46_en_f1grow.py n 4` (caps L … L + 8;
pipeline `results/round48_en_f1.txt` part 8):

| n | caps | words of length ≤ L in the W_E-frozen balls | extra f₁ words passing Lemma 4.3 (by length) | seeded closure: nodes / classes / end states / triples | classes vs Cl^K(n, 0) | T(2,5) re-entry nodes → start nodes | outside D |
|---|---|---|---|---|---|---|---|
| 9 | 40–48 (Round 46) | 2,798, 3,060, 3,538, 4,720, 4,904 | 2,106/2,106 (37: 252, 39: 1,854) | 5,946 / 2,441 / 2,828 / 2,443 (Cl^K: 5,946 / 2,442 / 2,828) | +0 −1 (x⁵y²) | 126 → 126 (W of length 37) | 0 |
| 10 | 42–50 | 3,078, 3,368, 3,886, 5,200, 5,404 | 2,326/2,326 (39: 272, 41: 2,054) | 6,232 / 2,581 / 3,010 / 2,583 (Cl^K: 6,232 / 2,582 / 3,010) | +0 −1 (x⁵y²) | 136 → 136 (W of length 39) | 0 |
| 11 | 44–52 | 3,358, 3,676, 4,234, 5,680, 5,904 | 2,546/2,546 (41: 292, 43: 2,254) | 6,518 / 2,721 / 3,192 / 2,723 (Cl^K: 6,518 / 2,722 / 3,192) | +0 −1 (x⁵y²) | 146 → 146 (W of length 41) | 0 |
| 12 | 46–54 | 3,638, 3,984, 4,582, 6,160, 6,404 | 2,766/2,766 (43: 312, 45: 2,454) | 6,804 / 2,861 / 3,374 / 2,863 (Cl^K: 6,804 / 2,862 / 3,374) | +0 −1 (x⁵y²) | 156 → 156 (W of length 43) | 0 |

At every n = 9–12 the seeded closure is consistent (nothing outside D, FAMESC = FAMOPEN = 0), has the nodes and end states of
Cl^K(n, 0), adds no class, and its only difference is that the 126 + 10(n − 9) T(2,5) re-entry nodes (W = x⁵y²) are replaced by
as many start nodes whose W is a seeded f₁ word of length 2n + 19 (two seeded words per node). The longer extra words (length
2n + 21 > bwl) cannot become frozen classes. The extra counts are affine in n: 2,106 + 220(n − 9) words, of which
252 + 20(n − 9) have length 2n + 19. This is evidence, not the exact slice: the cap growth has not converged (n = 10:
still +204 words from cap 48 to 50).

## 5. Files

* `experiments/round48_en_guard.py` — guarded/fixed engine sources (§1.4): `python3 experiments/round48_en_guard.py SRC.cpp OUT.cpp`.
* `experiments/round48_en_wide.py` — 256-bit store from the guarded Round 40 engine (§2).
* `experiments/round48_en_rerun.sh` — reruns from a list `label n mode tag WL L seeds stored_log [extra]` with `SC`, `BIN` set.
* `experiments/round48_en_cmp.py` — stored vs rerun comparison (all consistency numbers, class sets).
* `experiments/round48_en_census.sh` — Round 37 census closures with the guarded census engine and comparison.
* `experiments/round48_en_scanlogs.py`, `experiments/round48_en_sigartifacts.py` — the log scanner (§1.2) and the signature-file
  artifact analysis (§1.3).
* `experiments/round48_en_config.py`, `experiments/round48_en_skeleton.py`, `experiments/round48_en_edges.py` — §3.
* `experiments/round48_en_f1weights.py`, `experiments/round48_en_f1test.py` — §4 (frame, weights, Lemma 4.3 test).
* `lean/ACResearch/Round48/EnPack.lean` — `top_byte_ge`, `top_byte_no_collision`, `top_byte_mod`, `f1_letter_count`,
  `f1_y_le_36`, `w5_subadd`; no sorry, no native_decide; axioms propext, Classical.choice, Quot.sound (`w5_subadd`: none).
* `results/round48_en_audit.txt` (§1.1–1.3), `results/round48_en_reruns.txt` (§1.4, §2), `results/round48_en_config.txt` (§3),
  `results/round48_en_f1.txt` (§4), `results/round48_en_lean.txt`.

Reproduction (scratch SC with the guarded binaries built by `round48_en_guard.py`): `SC=$SC BIN=$SC/guard/round40_en_open_g48
bash experiments/round48_en_rerun.sh LIST` then `python3 experiments/round48_en_cmp.py LIST $SC`. Every heavy job ran under
`nice -n 10` and `ulimit -v 3000000`, one at a time.

## 6. Leads for Round 49

1. **Exact f₁ slice in the frame x ↦ a³ba²ba³b, y ↦ ba² (§4).** Every partner of length ≤ L has ≤ 36 letters y^{±1}, loss
   C ≤ 221 − 6f and odd length, and membership is decided exactly by Lemma 4.3 (`round48_en_f1test.py`); write the enumerator as a DFS over cyclic words with the reduced image kept as a
   stack, pruned by the loss budget and by the requirement that the stack (minus a top part of weight ≤ the remaining budget) is
   a subword of the cyclic normal form of R_n's key or its inverse; prove exhaustiveness (cut at a letter boundary not crossed by
   cancellation). Seed the f₁ words outside B₁(n) into Cl^K(n, 0) for n = 9–12 (wide engine); the cap-raised words at n = 9–12
   add no class (§4.3), so the statement to prove is: every f₁-partner of length ≤ bwl outside B₁(n) gives a state the closure
   already contains (at n = 9–12 they replace the T(2,5) re-entry nodes one for one). Any element outside D would be an
   elimination and must be certified.
2. **Symbolic Theorem U⁺ on the 2,188 skeletons (§3).** The configuration list from n = 9–12 alone predicts the class sets of
   Cl^K(n, 0) exactly for n = 13–20 (and n = 30, §3.1). Port Round 45's symbolic closure (Cl(n, 2), 23,521 symbolic spawn edges
   for n ≥ 12) to Cl^K(n, 0): represent each state by (skeleton, profile affine in n), make each spawn step and each family test
   a map on profiles, and check commutation with (e, e′) symbolically.
3. **Use only guarded engines from now on.** `round48_en_guard.py` makes every engine fail loudly beyond 60 letters, and the
   256-bit store (`round48_en_wide.py`) lifts the L ≤ 56 limit (L ≤ 116). Rerun Cl(n, 2) and Cl(n, 4) for n = 18–20 with it,
   and port the guard and the wide store to round43_exact_open for larger caps of the certified closures.
