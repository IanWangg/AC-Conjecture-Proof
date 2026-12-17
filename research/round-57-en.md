# Round 57, track en: Cl(10, 6) finished, a checkpointed closure engine and Cl(9, 8), the twisted Fox test in Lean

No disproof is claimed. No family member with a hidden reflection outside D was found, and no conjugacy t ~ s^{±1}
was found for any decisive pair.

**Cl(10, 6), new classes, is finished.** Segment 3 (640,014 pairs, 16,734 classes) was run. Every decisive pair is
separated by the five level-1 stages, as in Round 56's segments 0, 1, 2 and 4. Its 4 R ∈ D survivors are separated
at level 3, and all 4 are Lean theorems. Over the whole slice (3,014,511 pairs, 78,180 classes) every pair is now
separated. **All 17 R ∈ D survivors of the slice are Lean theorems** (Round 56: 9; this round: the 4 of segment 3 and
Round 56's 4 level-3-only pairs).

**Cl(9, 8) is not finished (PARTIAL).** The closure engine now checkpoints and resumes, with byte-identical results
(validated). Segment 1 of Cl(9, 8) ran 35 minutes: 174,176 of 376,701 known nodes processed (Round 52 stopped at
143,000). It found 118,459 frozen classes, 65,249 of them new (not in Cl(9, 6)), and no T(2, P) end state,
frame coincidence or family element outside D. The new classes give 2,458,599 candidate pairs. None of the 65,249 new
relators is SL(2)-blind. The pipeline on the 519,992 pairs of the SL(2)-poorest 13,599 new classes separates every decisive pair (26,001 decisive pairs open after PSL(2, p ≤ 37)); 4 R ∈ D pairs survive the five stages. All 4 survivors are separated at level 3 (12 twisted Fox certificates, independent checker: all valid; c98_004 also at level 1) and all 4 are Lean theorems (`not_conj_c98_001` … `not_conj_c98_004`).

**Lean:** Round 56's Lemma 1 (the twisted Fox test) is now a Lean theorem, together with the affine action that turns
a Fox cocycle into a permutation representation of G_W. With it, the level-3-only pairs c02 and c04 of Round 56 are
Lean theorems. c11 has no small fixed-point separation (GAP and Python: equal fixed-point counts in every action tried,
although t ≁ s^{±1} in its level-3 quotient F₃⁷ ⋊ S₈). It is separated by a new, sign-specific **block-translation
criterion** (Lean, `not_conj_of_blockTr`): cocycles of permutation modules F_ℓ[M/M_p], i.e. homomorphisms of a point
stabiliser of a small image to ℤ/ℓ, acting on n·ℓ points. The same criterion proves the last two Cl(10, 6) pairs.
**So all 13 open pairs of Round 55/56 (c01–c13) and all 17 R ∈ D survivors of Cl(10, 6) are Lean theorems.**

Labels as in earlier rounds:

* **Lean**: theorem name given; kernel-checked, no `sorry`, no `native_decide`, `#print axioms` = [propext,
  Classical.choice, Quot.sound] or fewer.
* **proved**: the argument is written out here.
* **computed**: reproduction command plus an independent second check.
* **heuristic**, **conjectured**, **open**.

Notation as in Rounds 52–56:

* s = W_E = xyXY³XY³Xyxy³ (node partner).
* A candidate t is **decisive** if its hidden reflection R lies outside the local group D (order 12). A decisive t with
  t ~ s^{±1} in G_W = ⟨x, y | W⟩ would eliminate the candidate. **R ∈ D** pairs are harmless either way.
* "Separated" means t is conjugate to neither s nor s⁻¹ in G_W (Round 30 Lemma D: (W, t) ∉ Fam(W, [s])).

| # | Result | Label | § |
|---|---|---|---|
| 1 | **Cl(10, 6) segment 3** (640,014 pairs): PSL(2, p ≤ 37) leaves 20,107 pairs (18,000 decisive); S₅–S₇, PSL(2, 41 … 73), S₈ and PSL(2, 79 … 139) separate all decisive ones. 4 R ∈ D pairs survive (all t = XXXYxxY, P = 5, R = (1, −1, 0, −1)) | computed (`round53_en_pslcheck.py` 628,925 verified / 0 failed, `round52_en_permcheck.py` 11,085 / 0; 628,925 + 11,085 + 4 = 640,014) | 1.1 |
| 2 | **The 4 survivors are separated.** Level 3 (twisted Fox) over A₇, S₇, A₈, S₈, PSL(2, 13/17/19/23/31), PSL(3, 3), PSU(3, 3), M₁₁; level 1 for two of them (M₁₁ of degree 11; PSU(3, 3) of degree 91) | computed (`round56_en_twcheck.py`: "certificates in file 38 all valid") | 1.2 |
| 3 | **All 4 are Lean theorems** `not_conj_s03_001` … `not_conj_s03_004`. The two level-3-only pairs are separated by fixed points of the affine action of G_W on F₂⁴ (16 points, base A₇) and on F₂⁶ (64 points, base S₇) | **Lean** (`ACResearch.Round57.EnSepCl106s3`) | 1.3 |
| 4 | **Cl(10, 6) is finished**: 3,014,511 pairs in 78,180 new classes (Round 56: segments 0, 1, 2, 4; this round: segment 3), every pair separated; no decisive pair survives level 1; 17 R ∈ D survivors, all separated, **all 17 Lean theorems**. Round 56's four level-3-only pairs: `not_conj_s00_002` (affine action of degree 243 over M₁₁), `not_conj_s04_005` (degree 64 over S₇), `not_conj_s00_001` and `not_conj_s04_006` (block translations, §3.4) | computed / **Lean** (`ACResearch.Round57.EnSepCl106r56`, `ACResearch.Round57.EnBlockTr`) | 1.4 |
| 5 | **Checkpointed closure engine.** `--ckpt / --stopafter / --stopmem / --resume` save and restore the complete closure state between segments. Validated: Cl(9, 0) cut into 6 timed segments and into 11 memory-triggered segments, and Cl(9, 2) cut into 11 segments, give byte-identical signatures and class dumps (and identical summary lines) to the uninterrupted runs | computed (validation runs, §2.1) | 2.1 |
| 6 | **Cl(9, 8), segment 1 (PARTIAL, not a closure)**: 174,176 of 376,701 known nodes processed in 2,100 s. 118,459 frozen classes (65,249 not in Cl(9, 6)); T(2, P) end states 123,437, all with reflection in D; no frame coincidence and no family-test element outside D. Candidate pairs in the new classes: 2,458,599. SL(2)-blind new relators (no absolutely irreducible SL(2, F_p)-point, 7 ≤ p ≤ 103): **none**. Pipeline on the SL(2)-poorest 519,992 pairs (13,599 classes): every decisive pair separated (26,001 open after PSL(2, p ≤ 37)); 4 R ∈ D survivors. All 4 survivors are separated at level 3 (12 twisted Fox certificates, independent checker: all valid; c98_004 also at level 1) and all 4 are Lean theorems (`not_conj_c98_001` … `not_conj_c98_004`). The other 1,938,607 pairs were not tested | computed (engine output; checks §2.2); **Lean** for the 4 survivors (`EnSepCl98s0`, `EnBlockTrCl98`) | 2.2 |
| 7 | **Lemma 1 of Round 56 in Lean** (`twisted_fox`, `twisted_fox_sep`), and the affine action of a cocycle (`affine_mul`, `affine_ker`) | **Lean** (`ACResearch.Round57.EnTwFox`) | 3.1 |
| 8 | **c02 and c04 of Round 56** (level-3-only pairs) are Lean theorems: fixed points of the affine actions on F₂⁴ (16 points, base A₈ ≅ GL(4, 2)) and on F₂⁶ (64 points, base S₈) separate t from s and s⁻¹ at once (Round 56's certificates needed a second module for the second sign) | **Lean** (`not_conj_c02`, `not_conj_c04`) | 3.2 |
| 9 | **Block-translation criterion** (Lean: `not_conj_of_blockTr`). Let G_W act on Fin n × ℤ/ℓ so that each element maps fibres to fibres by translations (from a cocycle of the permutation module F_ℓ^n of a degree-n image; Shapiro: a homomorphism of a point stabiliser to ℤ/ℓ). If a fibre fixed by s^k has a translation that no fibre fixed by t^k has, then t ≁ s. Sign-specific; no transporter case analysis | **Lean** (`ACResearch.Round57.EnBlockTr`) | 3.4 |
| 10 | **c11, s00_001, s04_006 are Lean theorems** by block translations: c11 over S₈ (24 points) and the y-exponent mod 3 (3 points); s00_001 over C₅ ⋊ C₄ (15 and 65 points); s04_006 over A₇ (21 points, squares) and PSL(2, 13) (70 points). Fixed points cannot do c11 in small degree: in its level-3 quotient F₃⁷ ⋊ S₈ (order 88,179,840) t ≁ s^{±1} and ⟨t⟩ ≁ ⟨s⟩, yet t and s have equal fixed-point counts in the 2187- and 17,496-point actions | **Lean** (`not_conj_c11`, `not_conj_s00_001`, `not_conj_s04_006`) / computed (GAP, Python) | 3.3, 3.4 |
| 11 | **The sign** (proved, general): H₁(G_W) ≅ ℤ fixes the sign e = ε_t ε_s of a possible conjugacy t ~ s^e for every candidate pair, so only one sign needs a non-abelian argument | proved | 3.3 |
| 12 | **Uniform statement: not found.** New data: the separating stages of segment 3 are spread as in Round 56. Every R ∈ D pair met so far (34: c01–c13, the 17 of Cl(10, 6) and the 4 of Cl(9, 8) segment 00) is separated by fixed points or block translations in an action of degree ≤ 256 built from an image of degree ≤ 91 | computed (data) / heuristic / open | 4 |

## 1. Cl(10, 6), segment 3, and the end of the slice

### 1.1 The five stages (computed)

Input: Round 56's segment file `en56/fam/n10c6seg03.cand` (16,734 classes, 640,014 pairs; md5
5ba8ffc67440c1520d237fc4de8cf6c2). The segment contains the 324 pairs of Round 56's SL(2)-poor slice that lie in it
(they were separated there). It is re-tested here with the rest. Command (35 minutes, 04:35–05:09):

    EN57=$SCRATCH nice -n 10 bash -c "ulimit -v 3000000; experiments/round57_en_pipe.sh n10c6seg03 fam/n10c6seg03.cand \
        en52/capr/rerun/c6_n10/runs/sig_en10_undd6.txt"

(`round57_en_pipe.sh` is `round56_en_pipe.sh` with the Round 57 scratch directory.) Tally
(`python3 experiments/round54_en_tally.py fam n10c6seg03`):

| stage | separated | open | open decisive | open R ∈ D |
|---|---|---|---|---|
| PSL(2, p), p ≤ 37 | 619,907 | 20,107 | 18,000 | 2,107 |
| S₅, S₆, S₇ | 10,834 | 9,273 | 7,808 | 1,465 |
| PSL(2, 41 … 73) | 8,926 | 347 | 292 | 55 |
| S₈ | 251 | 96 | 66 | 30 |
| PSL(2, 79 … 139) | 92 | **4** | **0** | 4 |

The 18,000 decisive pairs open after stage 0 have P = 5 (17,016) or P = 19 (984). Their separating stage: S₅ 2,769,
S₆ 2,367, S₇ 5,056, S₈ 226, PSL(2, 41) 3,074, 43: 1,335, 47: 1,202, 53: 691, 59: 608, 61: 261, 67: 244, 71: 60,
73: 41, 79: 3, 83: 5, 89: 12, 97: 1, 101: 1, 107: 38, 113: 1, 137: 5.

Checks (independent line checkers of Rounds 52–53, on the bundled certificates):

* `python3 experiments/round53_en_pslcheck.py certificates/round57_en_pslsep_n10c6seg03.txt.gz`: "certificates
  verified 628925, failed 0, open lines 20458".
* `python3 experiments/round52_en_permcheck.py certificates/round57_en_permsep_n10c6seg03.txt.gz`: "certificates
  verified 11085, failed 0, open lines 9369".
* 628,925 + 11,085 + 4 = 640,014: every pair but the 4 survivors has a checked level-1 certificate.

Hidden reflections of the 4 survivors (`certificates/round57_en_candrefl_n10c6seg03.txt.gz`, last 4 lines): P = 5,
inD 1, outD 0, R = (1, −1, 0, −1). All four have s = xyXYYYXYYYXyxyyy and t = XXXYxxY:

| tag | W |
|---|---|
| s03_001 | xxxxxxxxxxyXXXXXXXXXYYYYYXYYYXYxyyyxyyyxyyyyy |
| s03_002 | xxxxxxxxxxyXXXXXXXXXyyyyyxyyyxyyyxYXYYYXYYYYY |
| s03_003 | xxxxxxxxxxyXXXXXXXXXyyXyxyyyxyyyyxYYXYYYXYxYY |
| s03_004 | xxxxxxxxxxyXXXXXXXXXYYxYXYYYXYYxyyyyxyyyxyXyy |

### 1.2 Level 1 and level 3 on the survivors (computed)

`EN56=$SCRATCH experiments/round56_en_l3drive.sh fam/n10c6seg03.final.in s03` (GQuotients onto A₇, S₇, A₈, S₈,
PSL(2, 11 … 31), PSL(3, 3), PSU(3, 3), M₁₁; composition factors of the permutation modules over F₂, F₃, F₅, F₇;
`round56_en_twfox.py` on t and on the control t = s; 6 minutes):

| tag | level 1 (GQuotients image with nfix(t^k) ≠ nfix(s^k)) | level-3 bases with a certificate |
|---|---|---|
| s03_001 | M₁₁, degree 11 (2 images) | S₇, A₈ (3), S₈, PSL(2, 13), M₁₁ (3) |
| s03_002 | none | A₇ (4), S₇ (2), S₈ (3), PSU(3, 3) (2), M₁₁ |
| s03_003 | PSU(3, 3), degree 91 | S₇, PSL(2, 13), PSL(2, 17), PSL(3, 3), PSU(3, 3), M₁₁ |
| s03_004 | none | S₇ (2), S₈, PSL(2, 17), PSL(2, 19) (2), PSL(2, 23), PSL(2, 31) (2), PSL(3, 3), PSU(3, 3) |

The control t = s is never separated (as it must not be). All certificates are in
`certificates/round57_en_twfox_n10c6seg03.txt` (38 certificates). The independent checker
`python3 experiments/round56_en_twcheck.py certificates/round57_en_twfox_n10c6seg03.txt` prints "certificates in file
38 all valid".

### 1.3 Lean (Lean)

`lean/ACResearch/Round57/EnSepCl106s3.lean` (imports Mathlib only; criterion `not_conj_of_perm` copied verbatim from
`ACResearch.Round56.EnSep`): `not_conj_s03_001` (M₁₁, degree 11, nfix t = 2, nfix s = 1), `not_conj_s03_003` (degree 91,
order 6048: GAP's `PSU(3,3)` image found by `GQuotients`; nfix t = 3, nfix s = 0), and the two level-3-only pairs through
the affine action of §3.2: `not_conj_s03_002` (base A₇, module 4-dim over F₂, 16 points, nfix t = 2, nfix s = 0) and
`not_conj_s03_004` (base S₇, 6-dim over F₂, 64 points, nfix t = 2, nfix s = 0). `#print axioms`: [propext,
Classical.choice, Quot.sound] for all four. Compile time 60 s.

Each theorem states
`¬ ∃ c e, (e = 1 ∨ e = -1) ∧ t * (c * s ^ e * c⁻¹)⁻¹ ∈ Subgroup.normalClosure {W}` in `FreeGroup (Fin 2)`.

### 1.4 The whole Cl(10, 6) slice

| part | pairs | decisive open after PSL(2, p ≤ 37) | R ∈ D survivors | separated by |
|---|---|---|---|---|
| SL(2)-poor slice (Round 56) | 900 | 838 | 0 | level 1 |
| segment 0 (Round 56) | 640,008 | 16,714 | 3 | level 3 (s00_001, s00_002), level 1 (s00_003) |
| segment 1 (Round 56) | 640,013 | 16,912 | 1 | level 1 |
| segment 2 (Round 56) | 640,002 | 16,084 | 2 | level 1 |
| segment 3 (this round) | 640,014 | 18,000 | 4 | level 1 (2), level 3 (4) |
| segment 4 (Round 56) | 454,474 | 12,468 | 7 | level 1 (5), level 3 (s04_005, s04_006) |

Segments 0–4 (3,014,511 pairs, 78,180 classes) are the whole new-class part of Cl(10, 6); the SL(2)-poor slice lies
inside them. **Every pair is separated** (computed: level-1 certificates checked by `round53_en_pslcheck.py` and
`round52_en_permcheck.py`, level-3 certificates by `round56_en_twcheck.py`). No decisive pair survived level 1.

**Two of Round 56's four level-3-only pairs become Lean theorems** through the affine action of §3.2
(`lean/ACResearch/Round57/EnSepCl106r56.lean`): `not_conj_s00_002` (W = x⁹yX⁸y⁴xy³xyXYxy³xYXY³XY⁴, base M₁₁ from
GQuotients, 5-dim module over F₃, 243 points: nfix t = 0, nfix s = 3) and `not_conj_s04_005` (W =
x¹⁰yxy²Xy³XyxYxYXYxY³xY²XYX⁹Y, s = xyXy³XyxY³xY³, t = XXXyxxy; base S₇, 6-dim over F₂, 64 points: nfix t = 0,
nfix s = 8). Axioms [propext, Classical.choice, Quot.sound]; compile time 4.5–5 minutes (the 243-point case).
The other two have no small fixed-point separation: s04_006 is separated by fixed points only in a transitive affine
action of degree 16,384 (bases A₈ and PSL(2, 13), 14-dim modules over F₂; too large for `decide`), and s00_001 (base
C₅ ⋊ C₄, 4-dim over F₁₃, 28,561 points) has equal fixed-point counts there. Both are separated by block translations
(§3.4): `not_conj_s00_001` and `not_conj_s04_006` in `lean/ACResearch/Round57/EnBlockTr.lean`.

So **all 17 R ∈ D survivors of Cl(10, 6) are Lean theorems** (Round 56: 9 of segments 0, 1, 2, 4; this round:
s03_001 … s03_004, s00_002, s04_005, s00_001, s04_006).

## 2. Cl(9, 8): checkpointed closure

### 2.1 Checkpoint / resume (computed)

`experiments/round57_en_ckpt.py` patches the guarded engine (`round48_en_guard.py` output of `round40_en_open.cpp`,
the engine of all raised-cap closures since Round 48). Every substitution is count-checked. New options:

* `--ckpt FILE`: where the checkpoint goes (written to FILE.tmp, then renamed).
* `--stopafter SEC`: at the start of a node iteration, after SEC seconds, write the complete state and leave the loop.
* `--stopmem MB`: the same once the address space exceeds MB megabytes (checked every 256 nodes). Under
  `ulimit -v 3000000` the engine would otherwise die on a failed allocation.
* A file FILE.stop also stops the segment.
* `--resume FILE`: after the deterministic seeding, replace the whole state by the checkpoint and continue at the saved
  node. The engine parameters stored in the checkpoint must equal the current ones.

The state saved is: nodes, classes, D-coset names, the visited-state hash tables, node keys, exact torus keys,
components, end states, hub data, all loop counters and all global counters. Pure caches are not saved. The closure
loop itself is unchanged. A stopped segment still writes its signature, class dump and family test, marked PARTIAL,
and exits with code 7.

Driver: `experiments/round57_en_closure.sh BIN n c SEG STOPSEC [RESUMEFILE]` (env `STOPMEM`). It uses exactly the flags
of Round 52's raised-cap runs (`round40_en_run.sh` mode `und`): wl = bwl = 2n + 20 + c, L = 2n + 22 + c, family test
at L + 4, `--symbfs --symconnect --descend --mcap 2000`, seeds `en{n}_s12.seeds`.

Validation (scratch `en57/clotest*`; `results/round57_en_summary.txt` §E):

* Cl(9, 0) uninterrupted: 2,791 nodes, 1,921 classes, 12 s (as in Round 52).
* Cl(9, 0) in 6 segments of 2 s, and again in 11 memory-triggered segments (`STOPMEM=1`, so a checkpoint every 256
  nodes): signature and class dump byte-identical to the uninterrupted run.
* Cl(9, 2) uninterrupted (11,789 nodes, 8,047 classes, 61 s, as in Round 52) vs 11 segments of 7 s: signature and class
  dump byte-identical. All summary lines are identical (node count, T(2, ·) counts, signature, family, torus, hub, exact
  torus and Round 37–39 lines; timings stripped).
* The stop file works: a segment stops at node 256 when `ck_en9_undd0.bin.stop` exists.

### 2.2 Cl(9, 8) (computed, PARTIAL)

Engine: `python3 experiments/round57_en_ckpt.py SRC_G48.cpp SRC_CK.cpp; g++ -O2 -march=native -std=c++17 -o open40ck2
SRC_CK.cpp`, where SRC_G48.cpp = `python3 experiments/round48_en_guard.py experiments/round40_en_open.cpp …` (identical
to Round 52's `g48` source). Segment 1:

    STOPMEM=2400 nice -n 10 bash -c "ulimit -v 3000000; timeout 4000 experiments/round57_en_closure.sh clo/open40ck2 9 8 1 2100"

(wl = bwl = 46, L = 48, family test at 52; 05:17–05:53, load average about 12; address space 796 MB at 1,604 s, the
last reading). Output `runs/run_en9_undd8_seg1.txt` (in `results/round57_en_summary.txt` §F):

* CHECKPOINT at node 174,176 of 376,701 known (frontier 202,525) after 2,100 s. The checkpoint (222 MB,
  `en57/clo/runs/ck_en9_undd8.bin`) is the starting point for Round 58.
* Nodes by depth 1: 4, 2: 1,389, 3: 6,555, 4: 39,439, 5: 98,789, 6: 28,000; torus re-entry nodes 956 (T(2, 17): 4,
  T(2, 5): 952). Torus states met: T(2, 17) 105,868, T(2, 5) 17,569.
* Components 118,475; frozen classes with a component 118,459.
* **T(2, P) end states: reflection in D 123,437, OUTSIDE D 0. Frame coincidences outside D 0. Family test: no
  (component pair, τ) with g outside D.** Hub (the class of x⁵y²): one Lemma-S T(2, ·) partner test with R outside D,
  separated exactly (exact torus family keys differ; HUBSEP line), as in Round 52.
* No node was refused by the node cap; no family-test budget was hit.

This is a PARTIAL closure: every node, class and end state reported is genuine, but the frontier (202,525 nodes) is
not explored. So **no family statement about Cl(9, 8) is claimed.**

Candidates (`en57/sh/c98cand.sh 1`): `round52_en_famcand.py` with Round 54's ≤ 48 torus-orbit list (`t48`, 992 words)
on the partial signature; classes already in Cl(9, 6) are dropped.

* 118,459 classes: 53,210 in Cl(9, 6), **65,249 new**.
* Candidate pairs (det(ab W, ab t) = ±1, t not met by the closure) in the new classes: **2,458,599**.
* SL(2)-blind search first (`irrcount any 7,11,…,103` on the 65,249 new class words): **no new class is SL(2)-blind.**
  First prime with an absolutely irreducible point: 7 (39,982 classes), 11 (17,140), 13 (3,972), 17 (1,469), 19 (881),
  23 (668), 29 (418), 31 (247), 37 (171), 41 … 61 (286), > 61 (15 classes, 684 pairs).

Pipeline on the SL(2)-poorest part first: segment 00 = the 13,599 new classes with the largest first prime (all
classes with first prime ≥ 13 and 5,472 with first prime 11; 519,992 pairs), five stages as in §1.1:

| stage | separated | open | open decisive | open R ∈ D |
|---|---|---|---|---|
| PSL(2, p), p ≤ 37 | 491,603 | 28,389 | 26,001 | 2,388 |
| S₅, S₆, S₇ | 15,406 | 12,983 | 11,776 | 1,207 |
| PSL(2, 41 … 73) | 12,705 | 278 | 255 | 23 |
| S₈ | 147 | 131 | 118 | 13 |
| PSL(2, 79 … 139) | 127 | 4 | 0 | 4 |

* The 26,001 decisive pairs open after PSL(2, p ≤ 37) (P = 5: 24,391; P = 17: 1,610) are separated by S₅ (3,531),
  S₆ (2,975), S₇ (7,719), S₈ (137) and PSL(2, p) for p = 41 (4,101), 43 (3,011), 47 (1,419), 53 (1,163), 59 (478),
  61 (620), 67 (335), 71 (296), 73 (98), 79 (9), 83 (90), 89 (12), 97 (3), 101 (3), 107 (1). **No decisive pair
  survives.**
* Certificates (computed; independent checkers): `round53_en_pslcheck.py` on
  `certificates/round57_en_pslsep_n9c8p1seg00.txt.gz`: 504,435 verified, 0 failed; `round52_en_permcheck.py` on
  `certificates/round57_en_permsep_n9c8p1seg00.txt.gz`: 15,553 verified, 0 failed; 504,435 + 15,553 + 4 = 519,992.

**The 4 survivors** (all R ∈ D, T(2, 5) end state; level 1/3 by `round56_en_l3drive.sh`, GAP's `GQuotients` onto
A₇, S₇, A₈, S₈, PSL(2, q ≤ 31), PSL(3, 3), PSU(3, 3), M₁₁ and composition factors of the permutation modules over
F₂, F₃, F₅, F₇; the control t = s is never separated):

| pair | W | s, t | level 1 | level 3 (bases with a certificate) | Lean |
|---|---|---|---|---|---|
| c98_001 | x⁸yX⁷y⁴xy³xy⁴xyXY⁴XY³XY⁴ | s = W_E, t = XYXY²XYXYxy²xyxy²xY, R = (2, −1, 3, −2) | none | S₈ | `not_conj_c98_001` (block translations over S₈: ℓ = 3 and 5, squares; 24 and 40 points) |
| c98_002 | x⁸yX⁸y²XYxY³xYXy³XY²xyXy³XyxY² | s = xyXy³XyxY³xY³, t = XYxYxY²xYxYXy²XyXy², R = (1, 0, 3, −1) | none | PSL(2, 13), PSL(2, 17) (two images), PSL(3, 3) | `not_conj_c98_002` (block translations over PSL(2, 13) of degree 14, ℓ = 2; 28 points) |
| c98_003 | x¹⁰yX⁹Y²XY³XY³Xyxyxy³xy³xy² | s = W_E, t = XXXYxxY | no epimorphism onto any of the 16 targets | second target list (A₅ … S₆, PSL(2, 7), PGL(2, 7), PSL(2, 8), PSL(2, 16), PSL(3, 4), PSL(2, 37 … 53), A₉): PGL(2, 7) and PSL(2, 16) | `not_conj_c98_003` (affine action on F₂⁸ over PGL(2, 7), 256 points, nfix t = 0, nfix s = 2) |
| c98_004 | x⁹yx²YXYxyX⁸yXY³XY³XYxy³xy³Xy | s = x⁹yX⁸y, t = XXXYxxY | PSL(2, 25) (degree 26), PSU(3, 3) (degree 91) | A₇, A₈, S₈, PSL(2, 25), PSU(3, 3) | `not_conj_c98_004` (affine action on F₂⁶ over A₇, 64 points, nfix t = 4, nfix s = 0) |

The 12 level-3 certificates are in `certificates/round57_en_twfox_n9c8p1seg00.txt`; `round56_en_twcheck.py`:
"certificates in file 12 all valid" (computed). Lean (Lean): `lean/ACResearch/Round57/EnSepCl98s0.lean`
(`not_conj_c98_003`, `not_conj_c98_004`; 86 s) and `lean/ACResearch/Round57/EnBlockTrCl98.lean` (`not_conj_c98_001`,
`not_conj_c98_002`; 15 s); `#print axioms` = [propext, Classical.choice, Quot.sound] for all four. Block-translation
data: `certificates/round57_en_blocktr_specs_c98.txt` (checked by `round57_en_blocklean.py` before printing Lean).
All four also have small block-translation separations (computed, `round57_en_blocksearch.py`): c98_003 over PGL(2, 7)
(degree 8, ℓ = 3, k = 1, both signs), c98_004 over A₇ (degree 7, ℓ = 2, k = 3).

So in the tested part of Cl(9, 8) (segment 00) every pair is separated; the other 1,938,607 candidate pairs of the
partial closure and the unexplored frontier remain open.

## 3. The twisted Fox test in Lean

### 3.1 Lemma 1 (Lean)

`lean/ACResearch/Round57/EnTwFox.lean`, section `Lemma1`. G is any group, K a field, V a K-module,
ρ : G →* Module.End K V, and f : G → V a cocycle: f(gh) = f(g) + ρ(g) f(h).

* `fox_one`, `fox_inv`: f(1) = 0, f(g⁻¹) = −ρ(g⁻¹) f(g).
* `foxKer`: {g : ρ g = 1 ∧ f g = 0} is a subgroup, and it is normal (`foxKer_normal`).
* **`twisted_fox`**: suppose every r ∈ R has ρ r = 1 and f r = 0, t · (c s c⁻¹)⁻¹ ∈ normalClosure R, and λ : V →ₗ K
  is fixed by ρ(t) (λ ∘ ρ(t) = λ). Then λ(f t) = λ(ρ(c) f(s)).
* **`twisted_fox_sep`**: let ρ = ρ' ∘ π for a base π : G →* M. If for every m ∈ M with m π(s) m⁻¹ = π(t) there is a
  λ_m fixed by ρ'(π t) with λ_m(f t) ≠ λ_m(ρ'(m) f(s)), then there is no c with t (c s c⁻¹)⁻¹ ∈ normalClosure R.

These are Round 56's Lemma 1 (with Round 55's Fox calculus replaced by the cocycle). In the applications G is the free
group, R = {W}, and f(w) = ρ(∂w/∂x) β₁ + ρ(∂w/∂y) β₂. Here ρ(∇W) β = 0 is exactly f(W) = 0. Axioms:
`twisted_fox`, `twisted_fox_sep` [propext, Classical.choice, Quot.sound]; `foxKer_normal` [propext, Quot.sound].

### 3.2 The affine action (Lean) and c02, c04 (Lean)

**Lemma (Lean: `affine_mul`, `affine_ker`).** g ↦ (v ↦ ρ(g) v + f(g)) is an action of G on V. g acts trivially iff
ρ(g) = 1 and f(g) = 0. So, for a finite field and finite-dimensional V, a cocycle with ρ(W) = 1, f(W) = 0 gives a
permutation representation of G_W of degree ℓ^d. The criterion `not_conj_of_perm` (nfix(t^k) ≠ nfix(s^k)) then applies.
It excludes s and s⁻¹ at once, because fixed-point counts are inversion-invariant.

**What the affine action sees (proved).** g has a fixed point iff f(g) ∈ Im(1 − ρ(g)), i.e. iff the class of f(g) in the
coinvariants V/(1 − ρ(g))V vanishes. Then nfix(g) = |ker(1 − ρ(g))|. So affine fixed points separate t from s exactly
when one of f(t), f(s) is a coboundary for its own cyclic group and the other is not, or the fixed spaces differ. This
needs no transporter (no case analysis over m), unlike twisted_fox_sep.

`experiments/round57_en_afflean.py NAME l d X Y β W s t k` builds the two affine permutations from a certificate's
module and cocycle. It checks in Python that W acts trivially and prints the Lean definitions. In Lean, `W` acting
trivially and the fixed-point counts are checked by `decide`.

* **`not_conj_c02`** (W = x⁹yxy³xy⁴xY²XY³XYX⁸y, s = W_E, t = XXXYxxY): base A₈ (GQuotients image; A₈ ≅ GL(4, 2)),
  4-dim module over F₂ (Round 56 certificate `epi1_A8`, module m3). Affine action on 16 points: nfix t = 2,
  nfix s = 0. Round 56's certificate used m3 for one sign and a 20-dim module for the other.
* **`not_conj_c04`** (W = x¹⁰yX¹⁰y²xy³xyXY²XY³XY², s = W_E, t = XYXYYXYXYxyyxyxyyxY): base S₈ (`epi5_S8`, m1), 6-dim over
  F₂, 64 points: nfix t = 2, nfix s = 0.

Compile time of `EnTwFox.lean` about 25 s. Axioms of `not_conj_c02`, `not_conj_c04`: [propext, Classical.choice,
Quot.sound].

### 3.3 c11: why fixed points fail (computed), and the sign (proved)

c11: W = x⁸yX⁸y²xY²XY³XYxYX²yxy³xy²XY², s = W_E, t = XYXYYXYXYxyyxyxyyxY. Round 56's certificate over the GQuotients
image S₈ (`epi1_S8`) uses a 7-dim F₃-module m5 for e = +1 and the trivial module m4 with β = (0 | 1) for e = −1.

* **The sign (proved, general).** If ab(W) is primitive, H₁(G_W) ≅ ℤ by u ↦ det(ab W, ab u). Every candidate has
  det(ab W, ab t) = ±1, and so does s. So t ↦ ε_t, s ↦ ε_s ∈ {±1}, and t ~ s^e forces e = ε_t ε_s. **Exactly one sign
  survives the abelianisation, for every pair.** c11's e = −1 block is this. With the trivial module and β = (0 | 1),
  f(w) is the y-exponent of w mod 3: f(t) = −1 ≠ −f(s) = +1.
* **The other sign.** Q = image of G_W in AGL(7, 3) through m5 (`gap/c11_m5.g`: generators = the two affine
  permutations of F₃⁷). |Q| = 88,179,840 = 3⁷ · 8!. GAP: `IsConjugate(Q, t, s)` = false,
  `IsConjugate(Q, t, s^-1)` = false, no k prime to 30 with t ~ s^k, and ⟨t⟩, ⟨s⟩ are not conjugate. So m5 alone
  separates both signs, and Q/⟨s⟩ (degree 2,939,328) separates by fixed points. But the 2187-point affine action
  (nfix t^k = nfix s^k for k ≤ 24) and the 17,496-point action on F₃⁷ × {1, …, 8} (transitive; equal counts for
  k ≤ 30) do not. No smaller separating action was found by fixed points.

Earlier searches this round (scratch `py/affsearch.py`, `py/affsearch2.py`): all cocycles of all GAP modules in c11's
three certificates with ℓ^d ≤ 3000, and orbit restrictions up to 2200 points, give no fixed-point separation.

### 3.4 Block translations (Lean): c11, s00_001, s04_006

**Criterion (Lean: `not_conj_of_blockTr`).** Let a, b be permutations of Fin K, fib : Fin K → ℕ and dif : Fin K → Fin K
→ ℕ, and suppose a, b, a⁻¹, b⁻¹ are *block translations*: p, q in one fibre ⇒ g p, g q in one fibre and dif(g p, g q)
= dif(p, q). Then every element of the image of x ↦ a, y ↦ b is a block translation (`BlockTr.repP`, induction on the
free group). Suppose W acts trivially, s'^k maps p₀ into its own fibre, and no q is moved by t^k inside its own fibre
by the difference dif(s'^k p₀, p₀). Then t (c s' c⁻¹)⁻¹ ∉ ⟨⟨W⟩⟩ for all c.

*Proof.* If t = c s' c⁻¹ in the image, then t^k (c p₀) = c (s'^k p₀). The block translation c keeps (s'^k p₀, p₀) in one
fibre with the same difference, so q = c p₀ contradicts the hypothesis. ∎

**Where the actions come from.** For a degree-n image π of G_W and a cocycle f of the permutation module F_ℓ^n
(ρ(m)v = v ∘ m⁻¹; f(W) = 0, found as the nullspace of the Fox Jacobian), g · (i, z) = (π(g) i, z + f(g)(π(g) i)) is an
action on Fin n × ℤ/ℓ by block translations (the wreath product ℤ/ℓ ≀ S_n). By Shapiro's lemma such cocycles are the
homomorphisms H → ℤ/ℓ of a point stabiliser H. A fibre i fixed by π(g) is translated by f(g)(i). The test is
sign-specific: it compares translation amounts, not fixed-point counts, so it is not inversion-invariant.

`experiments/round57_en_blocksearch.py W s t EPIFILE` searches the GQuotients / low-index images of a pair (primes 2 … 13,
powers k ≤ 12). `experiments/round57_en_blocklean.py certificates/round57_en_blocktr_specs.txt OUT` rebuilds the
actions, checks all hypotheses with Lean's conventions and writes the Lean definitions:

| pair | e | image (degree n) | ℓ | k | points | s^e on its fixed fibre | t^k on its fixed fibres |
|---|---|---|---|---|---|---|---|
| c11 | +1 | S₈ (GQuotients, 8) | 3 | 1 | 24 | fibre 2: +1 | fibre 6: +2 |
| c11 | −1 | trivial (1): y-exponent mod 3 | 3 | 1 | 3 | +1 | +2 |
| s00_001 | +1 | C₅ ⋊ C₄ (low index, 5) | 3 | 1 | 15 | +1 | +2 |
| s00_001 | −1 | C₅ ⋊ C₄ (5) | 13 | 1 | 65 | +6 | +5 |
| s04_006 | +1 | A₇ (GQuotients, 7) | 3 | 2 | 21 | +1 | +2 |
| s04_006 | −1 | PSL(2, 13) (GQuotients, 14) | 5 | 1 | 70 | 0 | +3 |

`lean/ACResearch/Round57/EnBlockTr.lean`: `not_conj_c11`, `not_conj_s00_001`, `not_conj_s04_006`, each stated as
`¬ ∃ c e, (e = 1 ∨ e = -1) ∧ t * (c * s ^ e * c⁻¹)⁻¹ ∈ Subgroup.normalClosure {W}`. Everything concrete (W trivial,
block translations of the generators and their inverses, the fibre conditions) is checked by `decide`. Axioms
[propext, Classical.choice, Quot.sound]; compile time 1.5–2 minutes.

With this, **all 13 pairs c01–c13 left open by Round 55 are Lean theorems** (Round 56: 10; this round: c02, c04, c11).

## 4. Question 2: a uniform statement "R ∉ D ⇒ separated" (Theorem U⁺; open)

No uniform statement "R ∉ D ⇒ separated" was proved, and no decisive pair resisted the finite quotients. New data:

* Segment 3 behaves like segments 0, 1, 2, 4 (§1.1): decisive pairs open after PSL(2, p ≤ 37) are separated by S₅–S₈
  (58 %) and PSL(2, 41 … 137) (42 %). No single quotient family separates all of them.
* Every R ∈ D pair met so far (c01–c13 of Rounds 54–55, the 17 of Cl(10, 6) and the 4 of Cl(9, 8) segment 00) is
  now separated by one of two elementary invariants of a small image π: M (degree ≤ 91), both Lean-checkable:
  (i) fixed points of t^k and s^k in π or in an affine action F_ℓ^d ⋊ π of degree ≤ 256 (s03_002: 16, s03_004: 64,
  s00_002: 243, s04_005: 64, c02: 16, c04: 64, c98_004: 64, c98_003: 256 points); or
  (ii) block translations: the translation of a fixed fibre in ℤ/ℓ ≀ π (c11: degree 8, ℓ = 3; s00_001: degree 5,
  ℓ = 3 and 13; s04_006: degree 7 and 14, ℓ = 3 and 5; c98_001: degree 8, ℓ = 3 and 5; c98_002: degree 14, ℓ = 2).
  Both are level-1 invariants of a finite-index subgroup: (i) counts fixed points on cosets, (ii) evaluates a
  homomorphism H → ℤ/ℓ of a point stabiliser H (Shapiro). So "level 3" is, in all 34 cases, "level 1 in a larger
  finite quotient". The twisted Fox test is strictly stronger than fixed points in the same quotient (c11, §3.3), but
  not stronger than block translations here.
* Proved (§3.3): for every candidate pair one sign is excluded by H₁(G_W) ≅ ℤ. A uniform theorem only has to handle
  the sign e = ε_t ε_s.
* The three pairs whose Lean proofs use large actions also have small block-translation separations (computed,
  `round57_en_blocksearch.py`, `results/round57_en_summary.txt` §C6): s03_003 (Lean: degree 91) by S₇ (degree 7, ℓ = 3)
  for e = +1 and PSL(2, 13) (degree 14, ℓ = 2, k = 7) for e = −1; s01_001 (Lean: degree 91) by S₇ (degree 7, ℓ = 3,
  k = 3 and 4); s00_002 (Lean: 243 points) by S₇ (degree 7, ℓ = 3, k = 4) and PSL(2, 17) (degree 18, ℓ = 3).
* Heuristic, not proved: "every candidate pair (W, t) with t ≁ s^{±1} is separated by fixed points or block
  translations of an image of degree ≤ 26". All 34 R ∈ D pairs satisfy it (the largest degree needed is PSL(2, 25) on
  26 points in Round 56's theorems). The decisive pairs were all separated by fixed points (cycle types) of PSL(2, p)
  and S₅–S₈ images, which is the same kind of invariant. A proof of "R ∉ D ⇒ separated" would have to explain why the
  hidden reflection forces a difference in such a finite-index invariant; no mechanism is known.

Not attempted this round: whether x³⁰ is central in Ḡ_{W₁} (R₂₂⁻¹ stays open, as in Round 56).

## 5. Files

* `experiments/round57_en_pipe.sh`: the five-stage pipeline (Round 56's, Round 57 scratch directory).
* `experiments/round57_en_ckpt.py`: checkpoint / resume / stop-on-memory patch of the guarded closure engine.
* `experiments/round57_en_closure.sh`: driver for one resumable segment of Cl(n, c).
* `experiments/round57_en_afflean.py`: Lean definitions of the affine permutation action from a module and cocycle.
* `experiments/round57_en_blocksearch.py`, `experiments/round57_en_blocklean.py`: search for block-translation
  separations; Lean data for them (checks every hypothesis of `not_conj_of_blockTr` first).
* `experiments/round57_en_affperm.py` (fixed points in affine actions), `round57_en_prodorb.py` (c11 on F₃⁷ × {1..8}),
  `round57_en_gapaff.py` (GAP script of an affine quotient), `round57_en_c11perm.py`, `round57_en_c11wr.py` (c11
  permutation-module cocycles; 24- and 3-point checks), `round57_en_c98cand.sh` (Cl(9, 8) candidates): copies of the
  scratch scripts behind `results/round57_en_summary.txt` §C, §F.
* `certificates/round57_en_{pslsep,permsep,candrefl}_n10c6seg03.txt.gz`: level-1 certificates and reflections of
  segment 3.
* `certificates/round57_en_twfox_n10c6seg03.txt`: the 38 level-3 certificates of the 4 survivors.
* `lean/ACResearch/Round57/EnTwFox.lean`: Lemma 1, affine action, c02, c04.
* `lean/ACResearch/Round57/EnSepCl106s3.lean`: the 4 survivors of segment 3.
* `lean/ACResearch/Round57/EnSepCl106r56.lean`: s00_002 and s04_005 of Round 56.
* `lean/ACResearch/Round57/EnBlockTr.lean`: the block-translation criterion; c11, s00_001, s04_006.
* `certificates/round57_en_blocktr_specs.txt`: the block-translation data (image, ℓ, k, cocycle) of the six sign cases.
* `certificates/round57_en_{pslsep,permsep,candrefl}_n9c8p1seg00.txt.gz`: level-1 certificates and reflections of
  Cl(9, 8) segment 00; `certificates/round57_en_twfox_n9c8p1seg00.txt`: the 12 level-3 certificates of its 4
  survivors; `certificates/round57_en_blocktr_specs_c98.txt`: block-translation data of c98_001, c98_002.
* `lean/ACResearch/Round57/EnSepCl98s0.lean` (c98_003, c98_004: affine actions) and
  `lean/ACResearch/Round57/EnBlockTrCl98.lean` (c98_001, c98_002: block translations).
* `results/round57_en_lean_axioms.txt`: compile log and `#print axioms` of the six Lean files.
* `results/round57_en_summary.txt`: raw outputs (logs, tallies, checker outputs, GAP output, axioms).

## 6. Reproduction

Scratch directory `$E = /tmp/claude-0/s/481689775154/scratchpad/en57` (binaries `bin/{pslsep,permsep,candrefl,irrcount}`
built with `g++ -O2 -std=c++17` from `experiments/round52_en_pslsep.cpp`, `round52_en_permsep.cpp`,
`round52_en_candrefl.cpp`, `round55_en_irrcount.cpp`, as in Rounds 52–56).

* §1.1: `EN57=$E nice -n 10 bash -c "ulimit -v 3000000; experiments/round57_en_pipe.sh n10c6seg03 $E/fam/n10c6seg03.cand
  en52/capr/rerun/c6_n10/runs/sig_en10_undd6.txt"` (segment file from Round 56's scratch, md5 above); tally
  `python3 experiments/round54_en_tally.py fam n10c6seg03`; checks `python3 experiments/round53_en_pslcheck.py
  certificates/round57_en_pslsep_n10c6seg03.txt.gz`, `python3 experiments/round52_en_permcheck.py
  certificates/round57_en_permsep_n10c6seg03.txt.gz`.
* §1.2: `EN56=$E experiments/round56_en_l3drive.sh $E/fam/n10c6seg03.final.in s03`; `python3
  experiments/round56_en_twcheck.py certificates/round57_en_twfox_n10c6seg03.txt`.
* §1.3, §1.4, §3: `python3 experiments/round56_en_lev1lean.py l3/s03_cases.txt "{tag}.epi" OUT` (level 1);
  `python3 experiments/round57_en_afflean.py NAME l d "X" "Y" "β" W s t 1` with the module and cocycle of the named
  certificate block (affine); `python3 experiments/round57_en_blocksearch.py W s t EPIFILE` and
  `python3 experiments/round57_en_blocklean.py certificates/round57_en_blocktr_specs.txt OUT` (block translations).
  Lean: `cd lean; lake env lean ACResearch/Round57/EnTwFox.lean` (and `EnSepCl106s3`, `EnSepCl106r56`, `EnBlockTr`);
  each file imports only Mathlib.
* §2.1: `python3 experiments/round57_en_ckpt.py G48.cpp CK.cpp; g++ -O2 -march=native -std=c++17 -o open40ck2 CK.cpp`;
  validation: `WD=… experiments/round57_en_closure.sh open40ck2 9 0 full 0` vs a loop of
  `STOPMEM=1 … round57_en_closure.sh open40ck2 9 0 mK 0 runs/ck_en9_undd0.bin` until exit code 0; `cmp` of the
  signature and class-dump files.
* §2.2: closure command above; candidates `bash $E/sh/c98cand.sh 1` (famcand + filter + irrcount); segment 00 =
  classes sorted by first SL(2) prime (descending), first 519,992 pairs; pipeline as in §1.1 with the partial signature.
  Survivors: `EN56=$E experiments/round56_en_l3drive.sh $E/fam/n9c8p1seg00.final.in c98`; for c98_003 the same with
  the second target list (`$E/l3/c98_003x.g`, listed in `results/round57_en_summary.txt` §F3); `python3
  experiments/round56_en_twcheck.py certificates/round57_en_twfox_n9c8p1seg00.txt`; Lean data:
  `round57_en_afflean.py c98_004 2 6 … 1` (module m1 of the A₇ block), `round57_en_afflean.py c98_003 2 8 … 1` (module
  m2 of the PGL(2, 7) block), `round57_en_blocklean.py certificates/round57_en_blocktr_specs_c98.txt OUT`; Lean:
  `lake env lean ACResearch/Round57/EnSepCl98s0.lean`, `… EnBlockTrCl98.lean`.
* Round 58 resume: `STOPMEM=2400 nice -n 10 bash -c "ulimit -v 3000000; timeout 5300 experiments/round57_en_closure.sh
  $E/clo/open40ck2 9 8 2 4800 runs/ck_en9_undd8.bin"` (the checkpoint is in scratch; if it is gone, rerun segment 1).

## 7. Leads for Round 58

1. **Finish Cl(9, 8) from the checkpoint.** Resume with `round57_en_closure.sh open40ck2 9 8 2 4800
   runs/ck_en9_undd8.bin` (one 80-minute segment per step; memory was 0.8 GB at 377 k known nodes, so the 3 GB
   limit allows roughly 1.3 M known nodes). Run the pipeline on the rest of the 2,458,599 candidates of the new classes
   (segments 01–04 by descending first SL(2) prime) and on the new classes of each later segment.
2. **Block translations as a pipeline stage and as the uniform tool.** The criterion `not_conj_of_blockTr` is cheap
   (one nullspace per image and prime) and sign-specific. Add it after S₈ in the pipeline, with the GQuotients images
   of the survivors. Test the heuristic of §4 ("fixed points or block translations of an image of degree ≤ 26 separate
   every non-conjugate pair") on a random sample of decisive pairs. A proof of "R ∉ D ⇒ separated" could start from
   the index-P subgroup visible in the T(2, P) end states (P = 5, 17, 19): its abelianisation is exactly what block
   translations test.
3. **The x^n y X^m … relators.** 14 of the 17 Cl(10, 6) survivors (all 4 of segment 3) and 3 of the 4 Cl(9, 8)
   survivors (c98_001–003) have W = x^n y X^m … with m ∈ {n − 1, n}; for Cl(10, 6) s = W_E and
   t ∈ {XXXYxxY, XYXYYXYXYxyyxyxyyxY}. A structural proof that t ≁ s^{±1} for this whole
   family (for instance with block translations over images of degree 7 and ℓ = 3, which separate s00_002, s01_001,
   s03_003 and s04_006 for e = +1) would replace case-by-case certificates.
