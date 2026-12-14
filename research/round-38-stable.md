# Round 38 — `stable` track: freeness proofs close the calibration gap, low-twist searches with the index-3 score, three colours

**No disproof is claimed.** Nothing here separates a candidate from B³ in the stable (3-deformation) sense, and
nothing eliminates a candidate.

Labels: **Lean**, **proved** (argument written here; "modulo" lists external theorems), **computed** (command +
independent second check), **conjectured**, **heuristic**, **external**, **open**. Scratch directory:
`S=/tmp/claude-0/s/481689775154/scratchpad/stable38` (everything there can be regenerated, §5).
Notation as in [round-37-stable](round-37-stable.md): P special polyhedron, `k = tw(P)`, `Γ = Γ(P)` the orbifold group
(twisted relators squared), `W_1, …, W_k` the boundary words of the twisted cells, "free" means `Γ ≅ (ℤ/2)^{*k}`,
which for contractible P is the cover criterion (round-36-orbifold Theorem 1.3′; a candidate whose class contains a
free member is stably AC-trivial). "Battery" = the five exact stages of `round37_stable_exact.cpp`; "flagged" = passes
every stage that applies.

## Summary

1. **Q2, the calibration gap, is closed (computed; checked certificates).** A prover of `Γ ≅ (ℤ/2)^{*k}` with
   line certificates (Tietze eliminations, Whitehead automorphisms of the free product `⟨alive | x_i²⟩`, absorption,
   relator shortening) and an independent checker (§1.1). (a) The **19 GAP-undecided `tw = 3` classes of B³ are all
   free** (§1.2). (b) **Cap 4:** all 1,405 flagged classes are free (1,405 accepted certificates): the battery is
   exact there (§1.3). (c) **Cap 5** (the battery on the whole component for the first time: 59,901 twisted
   classes; Round 37 tested 31,521): of 41,500 flagged classes 41,473 are free (41,463 certificates, 10 by GAP /
   Whitehead primitivity) and **27 are not** — all at `tw = 5, 6`, where Round 37's S₄ stage was switched off; the
   S₄ stage extended to `k ≤ 6` certifies all 27 (accepted by Round 37's checker) and passes every free class. With
   it the battery is exact at cap 5; B³'s free members at cap 5 have `tw ≤ 5` (§1.4). Calibration of a test is not a
   statement about the candidates.
2. **Q1, low-twist searches with the index-3 score (computed; bounds).** Metropolis walks on
   `S₂ + S₃ (+ S₅) + μ·tw + λ·(V − V₀)` from V22's spine and `tw = 3` members, C4's, R107's, R137's `tw = 2` and
   U18a's `tw = 3` members, and E562's spine (§2): **no class with all scores 0 was met**, so no candidate member
   reached the battery. Lowest `S₂ + S₃` at low twist: V22 7 (`tw = 3`), C4 2 (`tw = 2`, 4), U18a 11, E562 41
   (`tw = 6`; its class reaches `tw = 5` within cap 24). The energy is blind where `S₃` is not computed (`k ≥ 7`), so
   walks from the high-twist spines stay at `tw ≥ 7`.
3. **Q3, three colours (computed).** King's state sum for the colours {1, 2, 3} modulo the BE ideal (unit rule:
   187 generators in 26 variables; King's literal weak rule: 646 in 40). The full Gröbner basis did not finish in
   600 s. With the two weights fixed (11 pairs, both rules) the invariant is still T-invariant, its 6j-part lives
   on a finite set of points, and it is **blind**: each of 51 candidate `tw = 2` normal forms (C4, R137, R107)
   equals the normal form of some B³ class; and it is **not N-invariant** (up to 4 values on B³'s cap-4
   component). No candidate 3-deformation invariant from this family at fixed weights (§3).

---

## 1. Freeness proofs: the calibration gap is closed (Q2)

### 1.1 A sufficient condition for freeness with line certificates (proved)

`experiments/round38_stable_freeproof.py` tries to *prove* `Γ ≅ (ℤ/2)^{*k}`. It keeps a presentation
`⟨alive generators | x_i² (i ∈ I), u_j = 1 (untwisted face words), W_i² = 1 (twisted face words)⟩` of Γ, starting
from the face words of P with `I = ∅`, and applies only the following moves, each of which gives an isomorphic group:

- **E x=U (Tietze).** Words are reduced and cyclically reduced in `H_I = ⟨alive | x_i², i ∈ I⟩` (cancel `x x⁻¹` and
  `x_i x_i`, read `x_i⁻¹` as `x_i`); replacing a relator by such a reduction does not change its normal closure in
  `H_I`. If an untwisted relator contains a generator `x ∉ I` exactly once, it is (a rotation of) `x^e V` with V free
  of x, so `H_I = ⟨x⟩ * H′` and `H_I/⟨⟨x^e V⟩⟩ ≅ H′` via `x ↦ V^{−e}`: delete the relator and x, substitute.
- **H a:A (automorphism).** A Whitehead automorphism `(A, a)` of the free group on the alive generators (`a ∈ A`,
  `a⁻¹ ∉ A`) such that every involution generator `x_i ≠ a^{±1}` has `x_i ∈ A ⇔ x_i⁻¹ ∈ A`. It sends each `x_i`
  (i ∈ I) to `x_i` or `a⁻¹x_i a`, so it preserves the normal closure of the `x_i²` and induces an automorphism of
  `H_I` (its inverse `(A − a + a⁻¹, a⁻¹)` satisfies the same condition); apply it to all relators.
- **A j (absorb).** A twisted relator that is a single letter `x_j^{±1}` (j alive, `j ∉ I`) contributes the relation
  `x_j² = 1`: delete it and put j into I.
- **N j=W (fallback, Tietze).** A new generator `x_j = W`, W a rotation of a twisted relator; `W² = 1` becomes
  `x_j² = 1`, so `j ∈ I`, and the untwisted relator `x_j⁻¹W` is added.
- **R a,t b,X,Y (relator shortening, Tietze; added during the cap-5 run, §1.4).** `X Y` is a cyclic rotation of an
  untwisted relator `u_a` or of its inverse with `|X| > |Y|`, so `X = Y⁻¹` in Γ; in the first cyclic occurrence of X
  in another untwisted relator, or in a twisted root `W_b` (the relator `W_b²` then changes by two such
  substitutions), X is replaced by `Y⁻¹`. The new relator set has the same normal closure (each direction is a
  product with conjugates of `u_a^{±1}`); a relator that becomes trivial is deleted.

If the process ends with no relator and every alive generator in I, then `|I| = k` and `Γ ≅ (ℤ/2)^{*k}`: **P is
free (proved)**, and if P lies in the class of a balanced presentation of the trivial group, that presentation is
stably AC-trivial (Theorem 1.3′ of round-36-orbifold and Wright). The strategy (greedy eliminations and absorptions;
Whitehead moves that shorten the total length, with a breadth-first plateau search; Whitehead moves that shorten one
chosen relator until it can be eliminated or absorbed, depth-first over the choice; then the N fallback) is a
heuristic: failure (UNPROVED, TIMEOUT) proves nothing. Without the involution generators (`I = ∅`, all words in a
free group) the method is too weak: on the 19 classes of §1.2 plain Whitehead reduction of the triple
`([W_1], [W_2], [W_3])` in `F_3` proves only 4; the other 15 triples are Whitehead-minimal of length > 3, although the
groups are free (§1.2). A typical step that needs `I ≠ ∅`: in `⟨a, b, c | b², c², (b a⁻¹ c a b a)²⟩` the
substitutions `c ↦ a c a⁻¹`, then `c ↦ b c b`, then `a ↦ c a` turn the last relator into `a²`.

**Certificates and the independent checker (computed).** A certificate is
`FREECERT k=… tree=… steps=E…;H…;A…;… code=…`. `experiments/round38_stable_freecheck.py` decodes the code with
Round 25's `Poly` (its own face tracing and twisting), checks that the given tree is a spanning tree, builds the
presentation itself (non-tree edges numbered in edge order), and replays every step, checking its side conditions
(the single occurrence and the triviality of the used relator for E, the Whitehead pair and the involution
condition for H, the single letter for A, the rotation for N, the rotation and the occurrence for R) and the end
state. Negative control `--negctl` (drop
the first step): every certificate must be rejected.

### 1.2 The 19 GAP-undecided classes of B³'s cap-4 component are free (computed, certificates)

The 19 `tw = 3` classes (17 with V = 4, 2 with V = 3) of round-37-stable §1.3 that pass the whole battery and that
GAP's Tietze routine could not decide in Round 35 (list in `results/round37_stable_calibration.txt`): **all 19 are
free**, with certificates of 8–12 steps (`certificates/round38_stable_b3cap4_undec19_free.txt`; checker: 19 / 19
accepted, 0 / 19 under the negative control). So these were not blind spots of the battery: GAP's simplification
simply did not find the isomorphism.

### 1.3 Calibration at cap 4: the battery is exact on B³'s component (computed)

On the whole cap-4 component (`round35_stable_mm search b3.txt Bing 4 T,Tinv,N,Ninv --dumptw 5`, 2,207 classes, 2,157
of them twisted; the battery reproduces Round 37's verdict table exactly) the prover was run on every flagged class:

| tw | flagged by the battery | proved free (certificate) | not proved | battery-certified non-free |
|---|---|---|---|---|
| 1 | 254 | 254 | 0 | 0 |
| 2 | 590 | 590 | 0 | 66 |
| 3 | 466 | **466** (incl. the 19) | 0 | 284 |
| 4 | 95 | **95** (new: no tw = 4 verdicts existed) | 0 | 299 |
| 5 | 0 | – | – | 103 |

All 1,405 certificates are accepted by the checker, 0 under the negative control
(`certificates/round38_stable_b3cap4_free.txt`; 1,404 of them were found before the R move was added). The last
class (V = 3, `tw = 2`; GAP-FREE in Round 35 with `π₁(P̃) ≅ ℤ`) needs the R move; its certificate (10 steps:
E, E, N, N, R, R, E, H, H, E) is the last line of the file. By hand (proved, the same argument): the untwisted cells
give `x₁ = x₂x₃`, `x₂ = x₃x₄x₃x₄⁻²`, the twisted ones `W₁ = x₁⁻¹`, `W₂ = (x₁x₂)⁻¹`; with `a = x₃`, `b = x₄`,
`x := x₁ = a b a b⁻² a` one has `x₂ = x a⁻¹`, so `Γ = ⟨a, b | x², (x² a⁻¹)²⟩ = ⟨a, b | x², a²⟩`, and modulo `a² = 1`
the word x is conjugate to `b a b⁻² ~ a b⁻¹`, so `Γ = ⟨a, b | a², (a b⁻¹)²⟩ = ℤ/2 * ℤ/2`. **So at cap 4 a class
passes the battery iff it is free: 1,405 free classes (all with checked certificates), 752 certified non-free, no
blind spot** (computed). In particular all 95 flagged `tw = 4` classes are free, which Round 37 could not say.

### 1.4 Calibration at cap 5: 27 false positives, all at `tw ≥ 5`, removed by the S₄ stage (computed)

`round37_stable_exact bfs b3.txt Bing 5 T,Tinv,N,Ninv --ka5 3`: the **whole cap-5 component** (60,399 classes,
59,901 twisted, exhausted in 788 s) goes through the battery (Round 37's time-limited run tested 31,521 of them). The battery as run applies the S₃ stage for
`k ≤ 7`, V₄ for `k ≤ 6`, S₄ for `k ≤ 4`, the A₅ count for `k ≤ 3`; it flags 41,500 classes. The prover (budget 3 s
per class; the R move was added after the first 35,097 classes, and the classes it had left were rerun) proves
**41,463** of them free; the checker accepts all 41,463 certificates and none under the negative control
(`certificates/round38_stable_b3cap5_free.txt.gz`; 177 certificates use R). The 37 classes left:

- GAP (`experiments/round38_stable_gapfree.g`, Tietze `TzGoGo`): 1 (`tw = 1`) simplifies to `⟨x | x²⟩` (FREE-GAMMA);
  6 (`tw = 3, 4`) have `π₁(P̃)` simplifying to a free group of rank `tw − 1` (FREE-COVER; free by Theorem 1.3′ of
  round-36-orbifold). For the other 30 (`tw = 5`: 7, `tw = 6`: 23) GAP leaves `π₁(P̃)` as a one-relator group on
  `tw` generators.
- Whitehead (`experiments/round38_stable_whitehead.py`; every move re-applied and replayed): for 3 (`tw = 5`) the
  relator reduces to a single letter, so it is primitive, `π₁(P̃)` is free of rank 4 and Γ is free (Theorem 1.3′).
  The other 27 relators (lengths 30–70) are **Whitehead-minimal**: no Whitehead automorphism of the second kind
  shortens them (checked by applying all 12,288, resp. 2,560, of them), so they are not primitive (Whitehead's
  theorem, external); by the classical theorem on one-relator groups (§7) this already means "not free".
- **The S₄ stage (all transitive actions of degree 4 with Lemma 1.1) extended to `k ≤ 6`** (`exact37 test … --ks4 6`)
  certifies **all 27 non-free** (`idx4`: some `h_ρ(p) > 0`, p ∈ {2, 3}); Round 37's checker accepts the 27
  certificates (`certificates/round38_stable_b3cap5_nonfree27.txt`). Run on all 1,713 flagged classes with
  `tw = 5, 6` (550 s), the extended stage fails exactly these 27 and passes the other 1,686 (all proved free) —
  a consistency check of Proposition 1.4 on 1,686 free classes.
- Control in the other direction: on 200 random battery-certified non-free classes (100 at cap 4, 100 at cap 5,
  `tw = 2–6`) the prover (budget 0.5 s) proves none free (59 UNPROVED, 141 TIMEOUT), as it must.

| tw | classes | flagged | free (prover certificate) | free (GAP / Whitehead) | flagged but not free (S₄, `k ≤ 6`) | certified by the battery |
|---|---|---|---|---|---|---|
| 1 | 4,050 | 4,050 | 4,049 | 1 | 0 | 0 |
| 2 | 12,669 | 11,879 | 11,879 | 0 | 0 | 790 |
| 3 | 19,307 | 15,238 | 15,234 | 4 | 0 | 4,069 |
| 4 | 15,813 | 8,620 | 8,618 | 2 | 0 | 7,193 |
| 5 | 6,864 | 1,690 | 1,683 | 3 | **4** | 5,174 |
| 6 | 1,198 | 23 | 0 | 0 | **23** | 1,175 |

**Conclusions (computed).** (a) The battery *as run in Round 37* is not exact: at cap 5 it has 27 false positives,
all at `tw ≥ 5`, exactly where its S₄ stage was switched off for cost; the extended S₄ stage is cheap (0.3 s per
class) and removes them. With it, **at cap 5 a class passes iff it is free: 41,473 free, 18,428 non-free, no blind
spot.** (b) B³'s free members at cap 5 have `tw ≤ 5`; none of the 1,198 `tw = 6` classes is free (Round 37 had tested
601 of them, none flagged). The 23 flagged `tw = 6` classes of the cap-5 run are all false positives. (c) Consequence for the
candidates: any flagged candidate class with `tw ≥ 5` must go through the S₄ stage with `--ks4 ≥ tw` before it counts.

---

## 2. Low-twist searches with the index-3 score (Q1)

### 2.1 Energy and engine

`experiments/round38_stable_low.cpp` (Round 37's battery included unchanged, with its `main` renamed at build time) runs
a Metropolis walk on

`E(P) = S₂(P) + S₃(P) [+ S₅(P)] + μ·tw(P) + λ·max(0, V − V₀)`,

- `S₂ = Σ_{φ ≠ 0} Σ_{p ∈ {3,5,7}} h_J(p)` (index 2; round-36-orbifold Proposition 5.2),
- `S₃ = Σ_ρ Σ_{p ∈ {2,3,5,7,11}} h_ρ(p)` over the transitive `ρ: Γ → S₃` up to conjugacy (Proposition 1.4 of
  round-37-stable: every `h_ρ(p) ≥ 0`, all vanish on free classes; computed for `k ≤ 6`, above that only `S₂` and
  the twist penalty act),
- optionally `S₅`, the same sum over the transitive degree-5 actions through `A₅` (`k ≤ 3`); it is needed because
  `S₂ + S₃` is **blind on all 941 `tw = 2` classes of R107small at cap 12** (they are non-free only through `A₅`;
  on a sample of 50, `S₅ = 110` each), while on B³'s cap-4 classes with `S₂ + S₃ = 0` it is positive exactly on the 5
  classes certified by `A₅` and zero on all free ones (computed).

Every class with `S₂ = S₃ (= S₅) = 0` goes through the full battery (limits raised to `k ≤ 9, 8, 5, 5` for the S₃,
V₄, S₄, A₅ stages); a class passing it would go to the prover of §1. Moves T^{±1}, N^{±1}, L̃^{±1}; every class met
with `tw ≤ 4` is dumped. Run sequence: `experiments/round38_stable_runs.sh`.

**Score scan of the starting regions (computed, `low38 score`).** Minimum of `S₂ + S₃` and number of classes with
`S₂ + S₃ = 0`, by twist:

| component (cap) | tw = 2 | tw = 3 | tw = 4 |
|---|---|---|---|
| B³ (4), control | 656 classes, 595 zero (590 free) | 750, 466 zero (all free) | 394, 102 zero (95 free) |
| V22small (15) | – | 210, min **19** | 135, min **5** |
| C4 (10) | 168, min 2 | 564, min 2 | – |
| R107small (12) | 941, **941 zero** (A₅-certified) | 54, min 2 | – |
| R137small (11) | 21, 3 zero | 21, min 10 | – |
| U18asmall (12) | – | 3, min 20 | – |

### 2.2 Runs (computed; 200 s each; `round38_stable_runs.sh … 200`, seeds 3801–3807; T^{±1}, N^{±1}, L̃^{±1})

Columns: steps, distinct classes evaluated, classes by twist, minimum of `S₂ + S₃` by twist, classes with all scores
0 (these go through the battery), flagged classes. `S₃` is computed for `k ≤ 6`; at `k ≥ 7` the column shows `S₂`
alone. All runs except the R137 rerun used the binary built before the restart fix described below
(the fix only adds a restart after 100,000 proposals without an accepted step).

| run (start, cap) | steps | classes | classes by tw | min `S₂ + S₃` by tw | zero-score | flagged |
|---|---|---|---|---|---|---|
| V22small spine (V = 13, tw = 7), cap 18, tw ≤ 8 | 140,000 | 31,704 | 3:2 4:5 5:45 6:1237 7:20264 8:10151 | 3:19 4:58 5:16 6:18 7:2 8:2 | – | 0 |
| V22's 210 `tw = 3` members (cap 15), cap 18 | 32,640 | 7,244 | 3:3057 4:1889 5:1404 6:894 | 3:7 4:8 5:18 6:12 | – | 0 |
| C4's 168 `tw = 2` members (cap 10), cap 13 | 140,128 | 29,544 | 2:14265 3:937 4:8795 5:4922 6:625 | 2:2 3:6 4:2 5:8 6:9 | – | 0 |
| R107small's 941 `tw = 2` members (cap 12), cap 15, + S₅ | 6,368 | 1,298 | 2:66 3:8 4:808 5:171 6:245 | 2:0 3:0 4:11 5:9 6:27 | – | 0 |
| R137small's 21 `tw = 2` members (cap 11), cap 14, + S₅ — first run (stuck, see text) | 16,525,504 | 3 | 2:2 4:1 | 2:0 4:2 | – | 0 |
| the same, rerun with the restart fix (`low38b`, same seed) | 252,672 | 5,258 | 2:134 3:147 4:2499 5:1102 6:1376 | 2:0 3:0 4:2 5:9 6:9 | – | 0 |
| U18asmall's 3 `tw = 3` members (cap 12), cap 15 | 80,960 | 12,372 | 3:6415 4:1830 5:2618 6:1509 | 3:20 4:11 5:23 6:49 | – | 0 |
| E562small spine (V = 20), cap 24, tw ≤ 12 | 40,224 | 12,101 | 5:1 6:21 7:806 8:3044 9:3086 10:1923 11:1990 12:1230 | 5:250 6:41 7:7 8:5 9:8 10:9 11:9 12:11 | – | 0 |

**Findings (computed; bounds, not obstructions).** (i) **No class with all scores 0 was met in any run**, so nothing
reached the battery and nothing was flagged; the prover of §1 had nothing to do. (ii) The lowest values of `S₂ + S₃`
at low twist: V22 7 (`tw = 3`, at V = 16–18, with `S₂ = 0`, `S₃ = 7`; at cap 15 the minimum was 19), C4 2 (`tw = 2`
and 4), U18a 11 (`tw = 4`), E562 41 (`tw = 6`; its component reaches `tw = 5` within cap 24, one class, score 250).
R107's and R137's `tw = 2, 3` classes have `S₂ + S₃ = 0` (the blind spot of §2.1) but `S₅ > 0` on every one met. For comparison,
in B³'s component at cap 5 the share of free classes is 94% at `tw = 2`, 79% at 3, 55% at 4, 25% at 5 (§1.4).
(iii) Defects of the energy, seen in the runs: `S₃` is not computed for `k ≥ 7` (cost `4^k`), so walks started at
the high-twist spines spend their time at `tw = 7, 8` (V22) or 7–12 (E562), where only `S₂` acts and is small;
the twist penalty `μ = 1.5` does not pull them down through the large `S₃` values at `tw ≤ 6`. V22's `tw = 2`
members (Round 37: 23 classes with V ≤ 18, not stored) were not reached, and E562's 100 `tw = 4` members (Round 37,
cap 22, not stored) were not regenerated: its walk started from the spine and met `tw = 5, 6` but not 4. The R137 walk got stuck after two steps at
a class with V = cap = 14 whose moves all leave the window (restarts were tied to accepted steps; fixed in
`round38_stable_low.cpp`, restart after 100,000 idle proposals; the rerun visited 5,258 classes, those with `S₂ + S₃ = 0` at `tw = 2, 3` all have `S₅ > 0`).

---

## 3. Three colours (Q3)

### 3.1 Set-up (proved as in round-36-orbifold Theorem 3.1)

`experiments/round38_stable_tv3.py` builds King's state sum for the colour set `F = {1, 2, 3}` (trivial involution)
with Round 25's core (`round25_kingtv_core`: classes of 6j-symbols, Biedenharn–Elliott (BE) relations, state sums
with the t-variables of twisted cells), in two versions:

- **unit rule** (default): colour 1 is a strict unit — a 6j-symbol with an edge-end whose two other wings are
  `(1, a, b)` with `a ≠ b` (in particular `(1, 1, a)`, `a ≠ 1`) vanishes, `|1 1 1; 1 1 1| = 1`, `w(1) = 1`. Variables:
  the 21 remaining 6j-classes `W0…W20`, the weights `w1, w2` (colours 2, 3), `t0, t1, t2` (twisted cells of colour
  1, 2, 3). **187 BE generators in 26 variables.**
- **weak rule** (`TV3RULE=weak`, King's literal assumption: only `(1, 1, a)`, `a ≠ 1`, vanishes): 35 6j-classes,
  **646 BE generators in 40 variables.** (For two colours the two rules coincide.)

Only BE relations are imposed, so the normal form modulo a Gröbner basis of `I_BE` is a T-invariant (the argument
of round-36-orbifold Theorem 3.1: the T move is local in a ball, twisted cells only carry t-factors). Nothing makes
it N- or L̃-invariant; a 3-deformation invariant can only be a functional of it that is constant along N and L̃.

### 3.2 The full ideal is out of reach; weight specializations are not (computed)

`std(I_BE)` over `F_32003` (unit rule, degree reverse lexicographic order) did **not finish in 600 s** (Singular,
about 200 MB after 4 minutes); the weak-rule ideal was not attempted. Fixing the two weights helps at once: for
`J = I_BE + (w1 − a, w2 − b) ⊇ I_BE` the normal form modulo J is still a T-invariant (it is the image of the
T-invariant under `R/I_BE → R/J`; proved). For 7 choices of `(a, b)` (unit rule) and 4 (weak rule) the basis takes
0–17 s, and `dim J = 3`: only `t0, t1, t2` are free, so in the 6j-variables the specialized BE variety is a **finite
set of points** (with nilpotent structure: e.g. `W9² ∈ J`). The normal forms are tiny, e.g. at `(a, b) = (1, 2)`,
`tw = 2`: `t0² + W10² t1² + 2 W19W20 t1² + 12 W19W20 t1t2 + 4 W19W20 t2² + 8 W20² t2²` (B³'s most common one).

Normal forms of B³'s complete cap-4 component (`tw = 1`: 254 classes; `tw = 2`: 656) and of candidate `tw = 2`
classes (C4: 20 of its 168 cap-10 classes, V = 9–10; R137small: all 21, V = 11; R107small: 10 of 941, V = 11):

| rule, `(w1, w2)` | B³ `tw = 1`: distinct NFs | B³ `tw = 2`: distinct NFs | candidates: distinct NFs (C4, R137, R107) | candidate NFs equal to one of B³'s |
|---|---|---|---|---|
| unit, (5, 7), (1, 1), (1/2, 1), (−1, 2), (3, 5) | 2 | 1 | 1, 1, 1 | 51 / 51 |
| unit, (1, 2) and (2, 1) | 2 | 4 | 1, 3, 1 | 51 / 51 |
| weak, (1, 1), (3, 5) | 2 | 1 | 1, 1, 1 | 51 / 51 |
| weak, (1, 2) and (2, 1) | 2 | 4 | 1, 3, 1 | 51 / 51 |

At `tw = 1` the V = 1 class has its own normal form and the 253 others share one; at `(1, 2)`, `tw = 2`, the four
B³ normal forms occur on 605, 29, 18 and 4 classes and R137's 21 classes realize three of them (12, 6, 3). The affine
span of B³'s four `tw = 2` normal forms at `(1, 2)` has dimension 2 (12 monomials) and contains all 51 candidate
normal forms (`round38_stable_tv3span.py`).

### 3.3 Answer to Q3 (computed + proved; for the specializations only)

* **Not N-invariant (computed).** B³'s cap-4 classes form one T^{±1}/N^{±1} component, the normal form is
  T-invariant, and it takes 2 values at `tw = 1` and up to 4 at `tw = 2`: N-moves change it. (L̃ was not tested
  separately: the cap-4 component was generated without it.)
* **Blind (computed).** Every candidate normal form met equals a normal form of some B³ class, at every
  specialization and for both rules. Hence every functional that is constant on B³'s normal forms (as a
  3-deformation invariant must be) takes the same value on all 51 candidate classes: **no candidate 3-deformation
  invariant from three colours at these weights.** The specialized invariants behave like the numerical state sums
  of Round 25 Remark F and round-37-stable Proposition 3.1.
* **Open.** The unspecialized normal form (weights as parameters), which needs the full basis (> 600 s); the
  candidates' classes beyond these samples; the weak-rule ideal's full basis.

---

## 4. Discussion

* **What the calibration buys.** On B³'s own component, where free members exist at `tw = 1–5`, "passes the battery
  (with S₄ up to `k ≤ 6`)" coincides with "free" for every one of the 2,157 + 59,901 twisted classes at caps 4 and 5, and
  "free" comes with a checked certificate in all but 10 cases (GAP / Whitehead). So the statement "no member of a
  candidate's class met so far passes the battery" can now be read, *at these sizes and for this kind of complex*, as
  "no member met is free". It remains a finite-search bound: it says nothing about members at larger caps, and the
  candidates' components differ from B³'s (heuristic).
* **Where the Round 37 battery was blind.** All 27 false positives sit at `tw = 5, 6` with `π₁(P̃)` a one-relator
  group whose relator is not primitive (Whitehead-minimal, lengths 30–70): index 2 and the S₃/V₄ stages see nothing,
  degree-4 actions with image S₄ do. This is the first time a flagged class turned out non-free; it shows that the
  stage limits (`KS4 = 4`, `KA5 = 3–5`) matter at higher twist, which is where candidate members live
  (V22: `tw ≥ 3` at cap 15, E562: `tw ≥ 4`).
* **The prover is fast.** On B³'s flagged classes it needs well under a second per class (budget 3 s; 41,463 of
  41,500 at cap 5). So a candidate member passing the battery would be settled at once in the likely case that it
  is free (and then the candidate would be stably AC-trivial).
* **Q1.** The S₃ energy did not lead any walk to a zero-score class. The walks are short (200 s each) and the energy
  has a hole at `k ≥ 7`; the lowest scores at `tw ≤ 6` stay far from 0 for V22, U18a, E562 and at 2 for C4. This is
  a bound for these runs, not evidence that the candidates have no free members (Round 37's warning applies: B³'s
  own free members thin out quickly with the twist and with the size of the starting spine).
* **Q3.** At every fixed pair of weights the three-colour invariant is numerical and blind, like two colours
  (§3); whether the weight dependence carries more is open (the full basis did not finish).

---

## 5. Reproduction (scratch `S`, repository `R = /home/user/ac-conjecture-proof`; heavy steps under `nice -n 10 bash -c 'ulimit -v 3000000; …'`)

```
cp $R/results/round37_stable_input_{b3,small,spines,r107s,e562}.txt $S/   # renamed b3.txt small.txt spines.txt r107s.txt e562.txt
g++ -O2 -march=native -std=c++17 -o exact37 $R/experiments/round37_stable_exact.cpp
g++ -O2 -std=c++17 -o mm35 $R/experiments/round35_stable_mm.cpp
sed 's/^int main(int argc, char\*\* argv) {/int round37_main(int argc, char** argv) {/' $R/experiments/round37_stable_exact.cpp > $S/round37_exact_lib.cpp
g++ -O2 -march=native -std=c++17 -I $S -I $R/experiments -o low38 $R/experiments/round38_stable_low.cpp
# §1.2-1.3 (cap 4)
./mm35 search b3.txt Bing 4 T,Tinv,N,Ninv --dumptw 5 --dumpfile b3cap4.lt
./exact37 test b3cap4.lt > b3cap4_exact.txt                         # reproduces Round 37's verdict table
paste -d'|' b3cap4.lt b3cap4_exact.txt | awk -F'|' '$2 ~ /FLAGGED/ {print $1}' > b3cap4_flag.lt
python3 -B $R/experiments/round38_stable_freeproof.py b3cap4_flag.lt --cert b3cap4_free.txt --budget 20
python3 -B $R/experiments/round38_stable_freecheck.py $R/certificates/round38_stable_b3cap4_free.txt [--negctl]
python3 -B $R/experiments/round38_stable_freecheck.py $R/certificates/round38_stable_b3cap4_undec19_free.txt [--negctl]
# §1.4 (cap 5)
./exact37 bfs b3.txt Bing 5 T,Tinv,N,Ninv --ka5 3 --timelimit 2400 --flag b3c5_flag.lt --cert b3c5_cert.txt
python3 -B $R/experiments/round38_stable_freeproof.py b3c5_flag.lt --cert b3c5_free.txt --budget 3
python3 -B $R/experiments/round38_stable_freecheck.py $R/certificates/round38_stable_b3cap5_free.txt.gz [--negctl]
python3 -B $R/experiments/round35_stable_cover.py left.lt --tw 1,2,3,4,5,6 --n "" --gap left.g    # the 37 left
echo 'OUTNAME:="left_gap.txt";; Read("left.g");; Read("'$R'/experiments/round38_stable_gapfree.g");;' | gap -q -o 2g
python3 -B $R/experiments/round38_stable_whitehead.py left_gap.txt --out left_wh.txt; ... --replay left_wh.txt
./exact37 test stuck27.lt --ks4 6 --ka5 0 --cert stuck27_cert.txt   # = certificates/round38_stable_b3cap5_nonfree27.txt
python3 -B $R/experiments/round37_stable_certcheck.py $R/certificates/round38_stable_b3cap5_nonfree27.txt
./exact37 test b3c5_flag_tw56.lt --ks4 6 --ka5 0                    # all 1,713 flagged tw = 5, 6 classes (550 s)
# §2 (start files: ./mm35 search <file> <name> <cap> T,Tinv,N,Ninv --dumptw <t> --dumpfile <x>.lt, then awk '$1==t')
./low38 score <x>.lt
bash $R/experiments/round38_stable_runs.sh ./low38 . runs38 V22 200; ... OTHERS 200; ... E562 200
# §3 (TMPDIR=. ; for the weak rule export TV3RULE=weak and use bew.sing)
python3 -B $R/experiments/round38_stable_tv3.py ideal be3u.sing; timeout 600 Singular -q be3u.sing   # does not finish
python3 -B $R/experiments/round38_stable_tv3.py sums b3c4_tw1.lt b3c4_tw1_sums.txt     # also b3c4_tw2, sums_{c4,r137,r107}_tw2
bash $R/experiments/round38_stable_tv3sweep.sh be3u.sing 1 2 a                         # one line per weight pair
python3 -B $R/experiments/round38_stable_tv3span.py --ref nf_a_b3c4_tw1.txt,nf_a_b3c4_tw2.txt --test nf_a_c4.txt,nf_a_r137.txt,nf_a_r107.txt
```

## 6. Files

* `experiments/round38_stable_freeproof.py` (prover), `experiments/round38_stable_freecheck.py` (independent
  checker), `experiments/round38_stable_gapfree.g` (GAP second method), `experiments/round38_stable_whitehead.py`
  (primitivity of one-relator covers), `experiments/round38_stable_low.cpp` (score scans and anneals),
  `experiments/round38_stable_runs.sh` (run sequence), `experiments/round38_stable_tv3.py` (three-colour state sums,
  BE ideal, normal forms), `experiments/round38_stable_tv3sweep.sh` (normal forms at fixed weights),
  `experiments/round38_stable_residual.py` (prover residual, §7),
  `experiments/round38_stable_tv3span.py` (affine-span test of normal forms).
* `certificates/round38_stable_b3cap4_undec19_free.txt` (19), `certificates/round38_stable_b3cap4_free.txt` (1,405),
  `certificates/round38_stable_b3cap5_free.txt.gz` (41,463), `certificates/round38_stable_b3cap5_nonfree27.txt` (27,
  Round 37 format), `certificates/round38_stable_b3cap5_left37_gap.txt` (GAP verdicts and one-relator covers of the
  37 classes, records `c<i>` = line i of `results/round38_stable_b3cap5_left37.lt`, counted from 0) and
  `certificates/round38_stable_b3cap5_left37_whitehead.txt` (Whitehead moves; replay:
  `round38_stable_whitehead.py <gap file> --replay <this file>`, 3 / 3).
* `results/round38_stable_calibration.txt` (tables, the 37 classes and their verdicts),
  `results/round38_stable_searches.txt` (run outputs, score scans), `results/round38_stable_tv3.txt` (Q3).

## 7. Leads for Round 39

1. **Search with the prover's residual as the energy.** The total relator length left after the prover's greedy
   phase (E, A, R moves and length-decreasing Whitehead moves, no plateau search) is defined at every twist, costs
   milliseconds per class, and is 0 exactly when a freeness certificate is found (which would make the candidate
   stably AC-trivial: Theorem 1.3′ + Wright). It would replace `S₃`, which stops at `k = 6` and leaves the walks
   from V22's and E562's spines at `tw ≥ 7` (§2.2). Quick test (computed, one run,
   `experiments/round38_stable_residual.py`): the greedy phase alone proves 1,403 of B³'s 1,405 free cap-4 classes
   (residual 0); B³'s 752 non-free cap-4 classes have residual ≥ 8 (medians 10–14 by twist); the
   candidates' low-twist members: V22 (`tw = 3`, 210 classes) min 32, C4 (`tw = 2`, 168) min 20, R137 (21) min
   27, R107 (50 of 941) min 23, U18a (3) min 35 — larger complexes, so not comparable as numbers, but cheap (1–80 ms
   per class) and defined at every twist. Natural starts: V22's `tw = 2` members (Round 37: 23 classes with
   V ≤ 18; to be regenerated), C4's `tw = 2, 4` classes with `S₂ + S₃ = 2`, V22's `tw = 3` classes with `S₂ = 0`.
2. **Final test = battery with S₄ up to `k ≤ 6`, then the prover, then GAP + Whitehead** (calibrated exact on B³'s
   component at caps 4–5, §1.4; the extended S₄ stage costs 0.3 s per class at `k = 5, 6`). When GAP simplifies
   `π₁(P̃)` to one relator, Whitehead's algorithm decides primitivity; primitive ⇒ free, and non-primitive ⇒ not
   free by the classical theorem that a one-relator group `F_n/⟨⟨r⟩⟩` is free only if r is primitive (external;
   see Lyndon–Schupp, *Combinatorial Group Theory*, Ch. II). At cap 5 all 30 such cases were decided (3 free, 27 not;
   the 27 confirmed independently by S₄ certificates). Use it in every candidate search from now on.
3. **Three colours, unspecialized** (low priority): at every fixed weight pair the three-colour normal forms of the
   candidates coincide with normal forms of B³'s classes (§3). The one remaining test in this family is the basis
   with the weights as parameters (over `F_p(w1, w2)`, or msolve / modular methods with hours of compute) on the
   same samples.
