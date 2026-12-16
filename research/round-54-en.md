# Round 54 — track en: the E(n) family, larger slices and the R_k survivors

**No disproof is claimed.** Nothing below eliminates E(9) or E(10), and nothing proves that any presentation is not
AC-trivial. All separations are finite computations with line-checkable certificates (some also kernel-checked in Lean);
every slice result is a statement about the slice (lengths, torus orbits and closure classes named), never about Ŝ(E(n)).

Labels: **Lean** (theorem name; `#print axioms` = [propext, Classical.choice, Quot.sound]) / **proved** (argument written
here, one author) / **computed** (reproduction command + independent second check) / **conjectured** / **heuristic** /
**open**.

## Summary

| # | Result | Label | § |
|---|---|---|---|
| 1 | **Cl(9, 0) at 49 ≤ \|t\| ≤ 56** (Aut·x⁵y² ∪ Aut·x¹⁷y², 460 new torus words): 25,438 candidates in 1,916 classes, **all separated** (PSL(2, p ≤ 37): 24,664; S₅–S₇: 257; PSL 41–73: 513; S₈: 3; PSL(2, 103): 1); 758 of them decisive | computed (`round53_en_pslcheck.py` 25,178 / 0 failed, `round52_en_permcheck.py` 260 / 0; GAP sample) | 1.2 |
| 2 | **Cl(10, 2)** (8,047 classes, Aut·x⁵y² ∪ Aut·x¹⁹y², \|t\| ≤ 50): 321,628 candidates, **every decisive candidate separated** (9,398 decisive pairs open after PSL ≤ 37, 0 at the end); **22 survivors, all R ∈ D**, all P = 5, t ∈ {XXXYxxY, XXXyxxy, XYXYYXYXYxyyxyxyyxY, XYxYxYYxYxYXyyXyXyy} (Round 53's four words); SL(3, 5) separates none of the 15 new ones; positive controls 0 / 1,111 separated | computed (checkers 316,047 + 5,559 verified, 0 failed; GAP 3,041 / 3,041) | 1.3 |
| 3 | **Cl(10, 4)** (22,670 class words not in Cl(10, 2), \|t\| ≤ 50): 886,159 candidates, **every decisive candidate separated** (22,892 decisive pairs open after PSL ≤ 37, 0 at the end; the last stage, PSL(2, 79 … 139), run on the decisive pairs only); 39 pairs open, all R ∈ D | computed (checkers 873,002 + 13,118 verified, 0 failed; GAP 1,000 / 1,000) | 1.3 |
| 4 | Cl(9, 6): 75,068 new classes, 2,676,510 candidates built and split into four resumable segments; **not run** (one heavy job at a time) | — | 1.5 |
| 5 | **Round 53's survivors: 35 of 37 separated** by tools other than SL(2): SL(3, 5) (14), SL(3, 3) (1), epimorphisms onto A₁₀ (2), M₁₁ (7), M₁₂ (6), J₁ (4, one by orbital counts), Sz(8) (1, by pair-orbital counts); **all six Cl(9, 0) survivors, both other Cl(9, 2) survivors, all 16 other-T(2, P) survivors and all 6 Cl(9, 4) survivors are separated**; open: 2 of Cl(10, 0) | computed (own SL(3) checker 15 / 0, GAP 14 / 14; `round52_en_permcheck.py` 17 / 0 and 1 / 0; `round54_en_orbcheck.py` 2 / 0, negative tests rejected) + **Lean** for all six Cl(9, 0) survivors (`EnSl3.not_conj3_1`, `not_conj3_3`, `EnPerm.not_conjP_1` … `_4`) and (W₁, R₄⁻¹) (`not_conj3_2`) | 3 |
| 6 | Hence (with Rounds 52–53): **in Cl(9, 0) every candidate torus partner of length ≤ 56 in Aut·x⁵y² ∪ Aut·x¹⁷y², and every candidate of length ≤ 48 in the other T(2, P) orbits (P odd ≤ 45), is separated** — on these slices the torus states of Fam(W, [s]) are exactly the closure's end states; the same holds for all of Cl(9, 4) in Round 53's range (\|t\| ≤ 48) | computed (slice statement) | 3.3 |
| 7 | **SL(2) only sees Ḡ_W = ⟨x, y \| W, ν(W)⟩** (ν: x ↦ x⁻¹, y ↦ y⁻¹): for ρ: F₂ → SL(2, R) with det(AB − BA) a unit, ρ(νg) = C ρ(g) C⁻¹ (C = AB − BA); so ρ(W) = ±1 ⇒ ρ(νW) = ±1, and tr ρ(νg) = tr ρ(g) | **Lean** `Round54.EnSl3.comm_intertwines`, `nu_relator`, `nu_trace` | 2.1 |
| 8 | **Round 53's conjecture holds in characteristic 0:** the irreducible SL(2, ℂ)-characters of G_{W₁} (W₁ = x⁸yX⁷y³xy³xYXY³) are 16 points (8 with W = +I, 8 with W = −I), and on all of them tr x ∈ {±1, ±√3}: x has order 3 or 6 in PSL(2, ℂ) | computed (Singular Gröbner bases over ℚ; second check: brute-force count of irreducible F_p-points = prediction for 11 primes) | 2.2 |
| 9 | **Trace blindness is exact:** for 8 survivor relators (all 7 pairs (W₁, R_k⁻¹) included), tr t ≡ ±tr s identically on every irreducible component, so no SL(2, ℂ) and (up to finitely many p) no SL(2, F̄_p) separates them; all 21 of these blind pairs are nevertheless separated by other groups (§3) | computed (Singular) | 2.3 |
| 10 | **Blindness is not conjugacy in Ḡ_W:** 5 of the separating SL(3, p) representations also send νW to a scalar, so they separate t from s^{±1} even in Ḡ_W; one of these pairs (a Cl(9, 0) survivor) is exactly SL(2)-blind. So "t ~ s^{±1} in Ḡ_W" (which would explain blindness) is false for it | computed (`round54_en_nucheck.py`) | 2.4 |
| 10a | **Blindness is not reversal:** tr ρ(νw) = tr ρ(w) for every SL(2)-representation (so t ~ ν(s)^{±1} would force blindness), but for 33 separated survivors (20 of the 21 exactly blind pairs) t ≁ ν(s)^{±1} in G_W | proved (identity) + computed (`round54_en_revcheck.py`; control with s) | 2.5 |
| 11 | **Dihedral blindness:** if H₁(G_W) = ℤ and φ(t) = ±φ(s) is odd, no reducible and no binary-dihedral SL(2)-representation separates t from s^{±1} | proved | 4.2 |
| 12 | Soundness of the SL(n) test with W ↦ cube-root scalar, and of the fixed-point test for permutation images | **Lean** `central_sep`, `central_sep_trace`, `not_conj_of_eval3`, `EnPerm.not_conj_of_perm` | 3 |
| 13 | **Question 3: "R ∉ D ⇒ PSL(2)-trace mismatch" is false.** The relator W* = x¹⁰yX⁹yxy³xy³xYXY³XY (Cl(10, 2); Round 53's open Cl(10, 0) survivor relator) has **no irreducible SL(2, ℂ)-representation**, so no SL(2)-trace separates any of its candidates, yet 23 of them are decisive (e.g. t = XYXYXYXYxY, R = [[1, 0], [5, −1]] ∉ D) and are separated by S₇ / S₈. Every other decisive pair tested is PSL(2)-separable (256 / 256 in Cl(9, 0) 49–56, 5,144 / 5,167 in Cl(10, 2) among those that fell to S_d only); every decisive candidate of Rounds 52–54 (≈ 2.7 M candidates) is separated by PSL(2, p ≤ 139) or S_d (d ≤ 8) | computed (Singular J₊₁ = J₋₁ = (1); brute force over F_p, p ≤ 31; pipeline p ≤ 139; checkers 256 / 0, 5,144 / 0); the S₇ separation of (W*, XYXYXYXYxY) is **Lean** `EnPerm.not_conjP_5` | 4.1a |

## 1. Larger slices

### 1.1 Pipeline (Round 52/53 tests, new driver)

For a closure signature (class word W = frozen relator, node partner s) and a torus-orbit list, Round 52's
`round52_en_famcand.py SIG ORBITS OUT` writes the candidates (W, t) with det(ab W, ab t) = ±1 that the closure did not
meet (and the met ones as positive controls). `experiments/round54_en_pipe.sh TAG SIG` then runs five stages, each on what
the previous one left open: PSL(2, p) for p ≤ 37 (`round53_en_pslsep.cpp`), S₅–S₇ (`round52_en_permsep.cpp`), PSL(2, p)
for 41 ≤ p ≤ 73, S₈, PSL(2, p) for 79 ≤ p ≤ 139, and finally Round 52's `candrefl` (input by `round53_en_mkrefl.py`) on
the pairs open after the first stage and on the final survivors (decisive ⟺ hidden reflection R = F·loc(t)·F⁻¹ ∉ D).
Tallies: `experiments/round54_en_tally.py DIR TAG`. Soundness: Round 53's Lean `trace_sep` (PSL lines) and cycle types
(permutation lines).

### 1.2 Cl(9, 0) with 49 ≤ |t| ≤ 56 (computed)

Orbit list `round52_en_torusorbit.py 56 17`: 1,210 words of Aut·x⁵y² and 242 of Aut·x¹⁷y² of length ≤ 56 (its ≤ 48 part
is Round 53's list); the 460 words of length 49–56 against the 1,921 classes of Cl(9, 0) (signature
`en48/rerun/r17_n9_und_b3dbc9b1`) give 25,438 candidates in 1,916 classes (no end state of the closure has |t| ≥ 49, so
this range has no positive control).

| stage | separated | open after (decisive / R ∈ D) |
|---|---|---|
| PSL(2, p), p ≤ 37 | 24,664 | 774 (758 / 16) |
| S₅–S₇ | 257 | 517 (505 / 12) |
| PSL(2, p), 41–73 | 513 | 4 (4 / 0) |
| S₈ | 3 | 1 (1 / 0) |
| PSL(2, p), 79–139 | 1 (p = 103) | **0** |

Decisive pairs open after stage 1 by orbit: P = 5: 586, P = 17: 172. Separating stage of the 758: S₅ 47, S₆ 54, S₇ 152,
S₈ 3, p = 41: 137, 43: 126, 47: 61, 53: 26, 59: 18, 61: 18, 67: 83, 71: 13, 73: 19, 103: 1. Wall clock 75 s.
**No candidate of length 49–56 survives.** The 256 decisive pairs separated by S_d only (pipeline order) were afterwards run
through PSL(2, p), 41 ≤ p ≤ 139: **all 256 are PSL(2)-separable as well** (least prime 41: 98, 43: 41, 47: 31, 53: 15,
59: 25, 61: 8, 67: 3, 71: 21, 73: 5, 79: 3, 83: 5, 89: 1; `certificates/round54_en_pslsep_decSd_n9c0L56.txt`, checker
256 / 0). So every decisive candidate of this slice has a PSL(2, p)-trace mismatch with p ≤ 103 (§4.1).

Certificates `certificates/round54_en_pslsep_n9c0L56.txt.gz` (25,178 PSL lines), `round54_en_permsep_n9c0L56.txt.gz` (260
permutation lines), `round54_en_candrefl_n9c0L56.txt.gz` (reflections of the 774); candidates
`results/round54_en_cand_n9c0L56.txt.gz`. `python3 experiments/round53_en_pslcheck.py certificates/round54_en_pslsep_n9c0L56.txt.gz`
→ 25,178 verified, 0 failed; `round52_en_permcheck.py` → 260 verified, 0 failed; 25,178 + 260 = all 25,438 candidates.

### 1.3 Cl(10, 2) and Cl(10, 4) (computed)

Orbit list `round52_en_torusorbit.py 50 19` (942 words of Aut·x⁵y², 146 of Aut·x¹⁹y² = the T(2, 19) orbit of R₁₀; length
≤ 50, Round 53's range for n = 10). Signatures `en48/rerun/r27_n10_undd2_b066da8d` (Cl(10, 2), 8,047 classes) and
`en48/rerun/r28_n10_undd4_b066da8d` (Cl(10, 4), 30,716 classes — Round 53's law 30,716 + 1,138(n − 10) at n = 10; 22,670
class words not among those of Cl(10, 2)).

**Cl(10, 2)** (all 8,047 classes; 321,628 candidates, 8,791 positive controls; 30 min):

| stage | separated | open after (decisive / R ∈ D) |
|---|---|---|
| PSL(2, p), p ≤ 37 | 311,062 | 10,566 (9,398 / 1,168) |
| S₅–S₇ | 5,386 | 5,180 (4,387 / 793) |
| PSL(2, p), 41–73 | 4,945 | 235 (184 / 51) |
| S₈ | 173 | 62 (28 / 34) |
| PSL(2, p), 79–139 | 40 | **22 (0 / 22)** |

Decisive pairs open after stage 1: P = 5: 8,879, P = 19: 519; separating stages: S₅ 1,340, S₆ 1,092, S₇ 2,579, S₈ 156,
p = 41: 1,796, 43: 976, 47: 488, 53: 247, 59: 356, 61: 121, 67: 84, 71: 88, 73: 47, 79: 10, 83: 13, 97: 2, 101: 1, 107: 1,
113: 1. **Every decisive candidate of Cl(10, 2) (|t| ≤ 50) is separated.** The 22 survivors (all R ∈ D, P = 5; list in
`results/round54_en_summary.txt`) have t = XXXYxxY (15), XYXYYXYXYxyyxyxyyxY (5), XXXyxxy (1), XYxYxYYxYxYXyyXyXyy (1) —
Round 53's four survivor words again; the relators are the n = 10 analogues (x⁹ / x¹⁰ prefixes) of Round 53's, and the 7
Cl(10, 0) survivors of Round 53 are among them (§3.3). Certificates `certificates/round54_en_pslsep_n10c2.txt.gz` (316,047
lines), `round54_en_permsep_n10c2.txt.gz` (5,559), `round54_en_candrefl_n10c2.txt.gz`; checkers 316,047 / 0 and 5,559 / 0
(sum 321,606 = 321,628 − 22). Positive controls (soundness check of the programs): 1,000 classes drawn at random (seed 54)
from the 7,979 control classes (end states of the closure, i.e. known members t ~ s^{±1}; 1,111 pairs): **0 separated** by
PSL(2, p ≤ 37) and 0 by S₅–S₇ (the full control set of 8,791 pairs was not run).

**Cl(10, 4)** (the 22,670 class words of Cl(10, 4) that are not class words of Cl(10, 2); 886,159 candidates; 41 min):

| stage | separated | open after (decisive / R ∈ D) |
|---|---|---|
| PSL(2, p), p ≤ 37 | 860,432 | 25,727 (22,892 / 2,835) |
| S₅–S₇ | 12,983 | 12,744 (10,756 / 1,988) |
| PSL(2, p), 41–73 | 12,531 | 213 (152 / 61) |
| S₈ | 135 | 78 (39 / 39) |
| PSL(2, p), 79–139, **decisive pairs only** | 39 | **39 (0 / 39)** |

To keep to one heavy job at a time, the pipeline was stopped after S₈ and the last stage was run on the 39 decisive pairs
only (all separated: p = 79: 13, 83: 11, 89: 7, 97: 3, 103: 1, 107: 2, 109: 1, 113: 1); the 39 R ∈ D pairs open after S₈
were not run at 79–139. The reflections were computed for all 25,727 pairs open after stage 1 (as in the pipeline). Decisive
pairs open after stage 1: P = 5: 21,597, P = 19: 1,295; separating stages: S₅ 2,870, S₆ 2,989, S₇ 6,277, S₈ 113,
p = 41: 3,878, 43: 2,766, 47: 1,235, 53: 994, 59: 720, 61: 418, 67: 348, 71: 160, 73: 85, then the eight above. **Every
decisive candidate of the 22,670 new classes of Cl(10, 4) (|t| ≤ 50) is separated.** The 39 open pairs (38 classes; all
R ∈ D, P = 5) have node partner s = xyXYYYXYYYXyxyyy or its mirror (16 pairs) or s = x¹⁰yX⁹y or its mirror x¹⁰YX⁹Y (23), and
t ∈ {XXXYxxY, XXXyxxy, XYXYYXYXYxyyxyxyyxY, XYxYxYYxYxYXyyXyXyy} with one exception: (x¹⁰yxYx²y³xy³xYXY³X¹⁰yXYXy,
XYYYXYYYXyxyyyxy) with s = x¹⁰yX⁹y, where t is a rotation of the other node partner xyXYYYXYYYXyxyyy. Certificates
`certificates/round54_en_pslsep_n10c4.txt.gz` (stages 1, 3, 5), `round54_en_permsep_n10c4.txt.gz` (stages 2, 4),
`round54_en_candrefl_n10c4.txt.gz` (reflections of the 25,727); checkers: `round53_en_pslcheck.py` 873,002 verified,
0 failed; `round52_en_permcheck.py` 13,118 verified, 0 failed (sum 886,120 = 886,159 − 39); GAP second check of 1,000
random PSL lines (seed 54): 1,000 / 1,000. No positive controls were run for this slice.

### 1.4 Second checks

* The line checkers use the other evaluation convention (transposed / right-to-left) than the C++ programs.
* GAP's own GF(p) arithmetic (`experiments/round54_en_gapcheck.py N SEED OUT.g CERTS`, words multiplied left to right as
  GAP matrices, `DeterminantMat`, `TraceMat`; 'pslc' lines: exactly one of t, s maps to ±I): 3,000 random lines of the
  n9c0L56 and n10c2 PSL certificates (seed 54) and all 41 lines with p ≥ 79: **3,041 / 3,041 accepted**; 1,000 random
  lines of the n10c4 certificate: **1,000 / 1,000**.

### 1.5 Cl(9, 6) (not run)

Signature `en52/capr/rerun/c6_n9` (104,618 classes, 75,068 not classes of Cl(9, 4)); against the ≤ 48 list 3,749,686
candidates, 2,676,510 in the new classes, split into four segments of ≈ 670 k pairs (17,413 / 19,408 / 19,767 / 18,480
classes). With one heavy job at a time it did not fit after Cl(10, 4). Regeneration: `python3
experiments/round52_en_famcand.py SIG t48 n9c6all` (t48 = the ≤ 48 part of `round52_en_torusorbit.py 56 17`), keep the
classes not in Cl(9, 4), split by class, run `experiments/round54_en_pipe.sh n9c6segNN SIG` per segment.

## 2. What SL(2) can see

### 2.1 SL(2)-representations only see Ḡ_W (Lean)

Let ν be the automorphism x ↦ x⁻¹, y ↦ y⁻¹ of F₂ (the hyperelliptic involution; ν(W_E) is a rotation of W_E⁻¹). For
2 × 2 matrices over any commutative ring, C = AB − BA satisfies C·A = adj(A)·C, C·B = adj(B)·C, C·adj(A) = A·C,
C·adj(B) = B·C (Cayley–Hamilton; `comm_mul_left/right`, `comm_adj_left/right`), so C·ρ(g) = ρ(νg)·C for every g
(`comm_intertwines`, induction on g). det C = 2 − tr[A, B]; if it is a unit (over a field: ρ irreducible),
ρ(νg) = Cρ(g)C⁻¹ (`nu_conj`), hence

* `nu_relator`: ρ(W) = ±1 ⇒ ρ(νW) = ±1 — every irreducible SL(2)-representation of G_W factors through
  **Ḡ_W = ⟨x, y | W, νW⟩**;
* `nu_trace`: tr ρ(νg) = tr ρ(g).

Consequence (proved from these and Round 53's remark that reducible representations never separate when H₁(G_W) = ℤ and
φ(t) = ±φ(s)): if t ~ s^{±1} in Ḡ_W, no SL(2)-representation over a field separates t from s. So the trace test is a test
in Ḡ_W. §2.4 shows that the converse fails.

### 2.2 The irreducible character variety of G_{W₁} (computed)

Fricke trace polynomials (`experiments/round54_en_trpoly.py`: a word's trace as a polynomial in a = tr x, b = tr y,
c = tr xy, by x^m = U_{m−1}(a)x − U_{m−2}(a)I and the trace recursion on cyclic syllable keys; `--check` compares with random
exact SL(2, ℚ) matrices). For an irreducible pair, W(A, B) = εI iff tr W = 2ε, tr Wx = εa, tr Wy = εb, tr Wxy = εc. Singular
(`experiments/round54_en_charvar.py` writes the script): J_ε = I_ε : (κ − 2)^∞ with κ − 2 = a² + b² + c² − abc − 4 =
tr[A, B] − 2 (zero exactly on reducible pairs).

For W₁ = xxxxxxxxyXXXXXXXyyyxyyyxYXYYY, J₊₁ and J₋₁ are zero-dimensional of vector-space dimension 8,
(a² − 1)(a² − 3) ∈ J_ε, and the minimal associated primes are

| ε | prime | points | tr x |
|---|---|---|---|
| +1 | c² − c − 1, b − c, a − bc + c | 2 | 1 |
| +1 | c² + c − 1, b + c, a − bc + c | 2 | −1 |
| +1 | 25c⁴ − 117c² + 81, 27b − 25c² + 45, a − bc + c | 4 | ±√3 |
| −1 | c² − c − 1, b + c, a − bc − c | 2 | −1 |
| −1 | c² + c − 1, b − c, a − bc − c | 2 | 1 |
| −1 | 25c⁴ − 117c² + 81, 27b + 25c² − 45, a − bc − c | 4 | ±√3 |

So **every irreducible SL(2, ℂ)-character of G_{W₁} has tr x ∈ {±1, ±√3}, i.e. x has order 3 or 6 in PSL(2, ℂ)** — Round
53's conjecture (its §1.6.4) in characteristic 0 (computed); over F̄_p the same holds for all but finitely many p. Second
check (`experiments/round54_en_fpcount.py`, independent of Singular: brute force over all (a, b, c) ∈ F_p³ with κ ≠ 2 and an
explicit pair): the number of irreducible F_p-points with W₁ = ±I equals the number predicted from the six primes for p = 7,
11, 13, 17, 19, 23, 29, 31, 37, 41, 43 (0, 16, 8, 0, 8, 4, 8, 8, 0, 8, 0), and tr x² ∈ {1, 3} on all of them. Round 53's
"number of homomorphisms grows like p" is the reducible locus.

*Corollary (proved, given the computation).* On every irreducible SL(2, ℂ)-character of G_{W₁}, x⁶ ↦ ±I (tr x = ±1:
order 3 or 6; tr x = ±√3: order 12), so R_{k+6}⁻¹ = X^{k+6}Yx^{k+5}Y ↦ ±R_k⁻¹; reducible characters never separate. Hence
whether (W₁, R_k⁻¹) is SL(2)-blind depends only on k mod 6, which is Round 53's observed pattern (open exactly for
k ≡ 3, 4 mod 6) — §2.3 confirms that the pairs with k ≡ 3, 4 are exactly blind.

### 2.3 Exact blindness of the survivors (computed)

For a survivor (W, t) the script also tests whether tr t² − tr s² vanishes on V(J_ε) (J_ε : (tr t² − tr s²)^∞ = (1)), and
with which sign. Results (Singular, 240 s limit per relator; outputs in `results/round54_en_summary.txt`):

| relator (s = xyXYYYXYYYXyxyyy or its mirror) | J₊₁: dim / vdim | t's tested | blind |
|---|---|---|---|
| W₁ = xxxxxxxxyXXXXXXXyyyxyyyxYXYYY | 0 / 8 | the 7 R_k⁻¹ (k = 3, 4, 10, 15, 16, 21, 22) | all 7 |
| xxxxxxxxxyXXXXXXXXYxyyyxyyyxYXYYYXy | **1** | XXXYxxY | yes |
| xxxxxxxxxyxYYYxYYYxyXyyyXYXXXXXXXXY | 0 / 50 | XXXyxxy | yes |
| xxxxxxxxxyXXXXXXXXYYXYYYXYxyyyxyyyxyy | 0 / 20 | 3 | all 3 |
| xxxxxxxxxyxyyyxyyyxYXYYYXYXXXXXXXXy | 0 / 20 | 3 | all 3 |
| xxxxxxxyxyyyxyyXYxyyxYYXYYYXYXXXXXXXY | 0 / 87 | XYXYYXYXYxyyxyxyyxY | yes |
| xxxxxxxxxyXXXXXXXXyyXYYYXYxyyyxyyyxYY | 0 / 65 | XXXYxxY | yes |
| xxxxxxxxxyXXXXXXXXyxyyyxyyyxYXYYYXY | 0 / 4 | 4 | all 4 |

(one relator, xxxxxxxxxyXXXXXXXXyyyxyyyxyyyxYXYYYXYYY, exceeded 240 s; 15 relators not run.) Every tested survivor is
**exactly SL(2)-blind**: tr t = ±tr s as functions on the irreducible character variety, so the failure of the PSL(2, p)
search of Rounds 52–53 (p ≤ 139) is not a search limit and no larger prime helps. Nevertheless **all 21 pairs are separated by other groups** (§3; the sixth row by J₁ in the third GAP run) —
SL(2)-blindness does not imply conjugacy, also not when the irreducible locus is 1-dimensional (second row; separated by
A₁₀).

### 2.4 Blindness is not conjugacy in Ḡ_W (computed)

`experiments/round54_en_nucheck.py` evaluates νW on every separating representation of §3. For 5 of the 35 the image of νW
is again a cube-root scalar (SL(3, p)), so the representation factors through Ḡ_W modulo the centre and t ≁ s^{±1} **in
Ḡ_W** (same argument as `central_sep` with the normal closure of {W, νW}; proved):
(xxxxxxxxxyXXXXXXXXYYXYYYXYxyyyxyyyxyy, XXXYxxY) and (…, X²⁰Yx¹⁹Y), (xxxxxxxxxyXXXXXXXXXyxyyyxyXYYYXYY, X²⁰Yx¹⁹Y),
(xxxxxxxyXXXXXXXyyXyyyXyxYxYYxyXyXYxYYYxYY, XYxYxYYxYxYXyyXyXyy), (xxxxxxxxxyXXXXXXXXYxYXYYYXYYxyyyyxyyyxyXy, XXXYxxY).
The first is a Cl(9, 0) survivor whose blindness is exact (§2.3, row 4). So **exact SL(2)-blindness is not explained by
conjugacy in Ḡ_W** (the explanation suggested by §2.1 is false for this pair); it is a trace identity on X^irr(Ḡ_W) of
Horowitz type. For W₁ itself the separating SL(3, 5) representation does not kill νW₁, and in every finite quotient of
Ḡ_{W₁} tried (the 11 subgroups of index ≤ 7, epimorphisms onto PSL(2, 11) and PSL(2, 13)) R₃⁻¹ is conjugate to s and to
s⁻¹ (GAP); whether R₃⁻¹ ~ s^{±1} in Ḡ_{W₁} is open.

### 2.5 Blindness is not reversal either (proved + computed)

*Remark (proved).* For every ρ: F₂ → SL(2, R) (R commutative) and every word w, tr ρ(rev w) = tr ρ(w), where rev reverses
the order of the letters: (rev w)(A, B) = w(Aᵀ, Bᵀ)ᵀ, and (Aᵀ, Bᵀ) has the same Fricke coordinates as (A, B)
(tr AᵀBᵀ = tr BA = tr AB), so every word has the same trace on both pairs. Since ν(w) = (rev w)⁻¹ and tr M⁻¹ = tr M in
SL(2), **tr ρ(νw) = tr ρ(w) for every ρ** (the trace half of §2.1 without the unit hypothesis). Hence t ~ ν(s)^{±1} in
G_W would already make (W, t) exactly SL(2)-blind, even when t ≁ s^{±1}.

*Test (computed).* `experiments/round54_en_revcheck.py` compares the image of t with that of ν(s)^{±1} under each of the
35 separating maps of §3 (SL(3, p): characteristic polynomials of t(A, B) and z·ν(s)(A, B)^{±1}, z³ = 1; permutations:
cycle types). On all 33 lines whose invariant separates t from s^{±1} (control: the same comparison with s reproduces all
33 separations), it separates t from ν(s)^{±1} as well; the two orbital-count lines (J₁, Sz(8)) are inconclusive (cycle
types equal for s, too). So for these 33 pairs, **t is conjugate to neither ν(s) nor ν(s)⁻¹ in G_W**, among them 20 of the
21 exactly blind pairs of §2.3 (all but the J₁ orbital-count pair of row 8). Together with §2.4: the
exact blindness of the survivors is explained neither by conjugacy in Ḡ_W nor by the reversal symmetry; it is a trace
identity on X^irr(G_W) of Horowitz type ("trace-equivalent but not conjugate").

## 3. The survivors with tools other than SL(2)

### 3.1 SL(3, p) (Lean soundness, computed search)

If ρ: F₂ → SL(n, R) maps W to a scalar u·1 with u³ = 1 (a central subgroup `cub`) and t ≡ c s^e c⁻¹ mod ⟨⟨W⟩⟩, then
ρ(t) = u′·ρ(c s^e c⁻¹) with u′³ = 1 (`central_sep`); so tr ρ(t) = u′ tr ρ(s^e) (`central_sep_trace`) and, applied to t⁻¹,
tr ρ(t⁻¹) = u″ tr ρ(s^{−e}). `not_conj_of_eval3` turns an explicit separating pair (A, B) of 3 × 3 matrices over ZMod p into
the theorem `¬ ∃ c e, (e = 1 ∨ e = −1) ∧ t·(c s^e c⁻¹)⁻¹ ∈ normalClosure {W}`.

Search `experiments/round54_en_sl3sep.cpp` (`sl3sep p < pairs`): A runs over the companion matrices of λ³ − aλ² + bλ − 1
(p² of them: every class containing a cyclic matrix) plus the non-cyclic classes diag(α, α, α⁻²) (α³ ≠ 1) and α·(I + E₁₂)
(α³ = 1); B over all of SL(3, p) (372,000 elements for p = 5); (A, B) is kept when W(A, B) is a cube-root scalar; a pair is
separated when no cube root z and e = ±1 give (tr T, tr T⁻¹) = (z tr S^e, z⁻¹ tr S^{−e}). Checker
`experiments/round54_en_sl3check.py` (transposed evaluation, full characteristic polynomials, primality, det = 1, W scalar
with w³ = 1; compares characteristic polynomials of t(A, B) and z·s(A, B)^{±1}); a corrupted certificate is rejected. GAP
second check (`CharacteristicPolynomial`, and `IsConjugate` in GL(3, 5) of t(A, B) with every z·s(A, B)^{±1}): 14 / 14
non-conjugate.

**Results.** p = 5 on all 37 survivors: **14 separated** — all seven (W₁, R_k⁻¹) by the single representation
A = [[0,0,1],[1,0,2],[0,1,1]], B = [[4,2,4],[3,2,2],[3,2,0]] (W₁(A, B) = I), and seven more; p = 3 on the 23 left: 1 more.
Positive control: the end states XYYYXYYYXyxyyyxy and XXXXXXXXXYxxxxxxxxY of W₁'s component (known members) stay open at
p = 3 and 5. Lean: `not_conj3_1` ((W₁, R₃⁻¹) = (W₁, XXXYxxY)), `not_conj3_2` ((W₁, R₄⁻¹)) and `not_conj3_3`
((xxxxxxxxxyXXXXXXXXYYXYYYXYxyyyxyyyxyy, XXXYxxY)) are kernel-checked. This answers Round 53's "cheapest decisive
sub-question" from the other side: (W₁, R₄⁻¹) is **not** a family member (whether ⟨x, y | W₁, R₄⟩ is trivial was not
decided). Certificates `certificates/round54_en_sl3sep_survivors.txt` (`python3 experiments/round54_en_sl3check.py FILE` →
15 verified, 0 failed).

### 3.2 Finite simple quotients (GAP `GQuotients`)

For each relator with open pairs, `experiments/round54_en_gq.g` computes all epimorphisms G_W → H for H = PSL(3, 3),
PSL(2, 8), PSL(2, 16), PSU(3, 3), M₁₁, PSL(3, 4), PSp(4, 3), PSL(2, 25), PSL(2, 27), M₁₂, A₁₀, PSL(2, 32), PSL(2, 49),
PSU(3, 4), Sz(8), PSL(3, 5) and (second run) PSU(3, 5), J₁ (`PrimitiveGroup(266, 1)`), M₂₂ (A₁₁ was too slow and dropped),
each in the permutation representation GAP returns (orders checked: 5,616 … 443,520), and tests `IsConjugate(H, t, s^{±1})`.
Separations are converted by `experiments/round54_en_gq2cert.py` into Round 52's permutation format (0-based images of
x, y) and verified by `round52_en_permcheck.py` (W(a, b) = id, cycle types of t and s differ; s and s⁻¹ have the same
cycle type). The group used is the image of the epimorphism in that representation: A₁₀ natural (degree 10), M₁₁ (11),
M₁₂ (12), J₁ (266).

Results: 19 separations, all certified; **17 with different cycle types** (`certificates/round54_en_gqsep_survivors.txt`, permcheck 17 / 0:
A₁₀ 2, M₁₁ 7, M₁₂ 6, J₁ 2); two with equal cycle types (Galois-conjugate classes): J₁ 10A / 10B for
(xxxxxxxxxyXXXXXXXXyxyyyxyyyxYXYYYXY, XXXXYxxxY) and Sz(8) 7A / 7B for the Cl(10, 0) pair
(xxxxxxxxxxyXXXXXXXXXYxyyyxyyyxYXYYYXy, XXXYxxY). Galois-conjugate classes have the same cycle type in every permutation
action, so these need a finer class function: `experiments/round54_en_orbcheck.py` computes the orbitals D of H = ⟨a, b⟩
(orbits on ordered pairs of points) and c_D(g) = #{i : (i, g i) ∈ D}, a class function of H (h maps (i, g i) to
(h i, (hgh⁻¹)(h i))); for J₁ the vectors of t² and s^{±2} differ ((6, 0, 180, 15, 65) against (6, 30, 90, 5, 135)), so
t² ≁ s^{±2} and t ≁ s^{±1}. Sz(8) is 2-transitive on 65 points, so mode `orb2` uses the action on the 4,160 ordered pairs
of distinct points instead (the checker builds H by closure, |H| = 29,120, a transversal and the stabiliser of (0, 1), and
compares the multisets of orbits of (i, j, g i, g j)); they differ for t against s and s⁻¹. Both are certified
(`certificates/round54_en_orbsep_survivors.txt`, 2 / 0); replacing t by s or the power by 5 is rejected.

Third run (`round54_en_gq.g`, groupsA = PSU(3, 5), J₁, M₂₂ and groupsB = PSL(3, 7), PSp(4, 4), PSL(4, 3), J₂ (degree 100,
order 604,800), M₂₃, PSL(3, 8); 360 s limit) on the open pairs: the Cl(9, 2) pair (xxxxxxxyxyyyxyyXYxyyxYYXYYYXYXXXXXXXY,
XYXYYXYXYxyyxyxyyxY) — exactly SL(2)-blind by §2.3 — has 5 epimorphisms onto J₁ (none onto PSU(3, 5)), and under one of
them t has cycle type 19¹⁴ and s cycle type 1¹2²3³6⁴² on 266 points (`certificates/round54_en_gqsep_run3.txt`, permcheck
1 / 0); the run stopped in PSL(3, 7) on the first Cl(10, 0) pair.

Lean (`lean/ACResearch/Round54/EnPerm.lean`): `nfix_conj`, `nfix_inv` (fixed-point numbers are conjugation- and
inversion-invariant), `evalP_eq` (explicit evaluation = `FreeGroup.lift`), `not_conj_of_perm` (if x ↦ a, y ↦ b kills W and
t^k, s^k have different numbers of fixed points, then t ≁ s^{±1} modulo ⟨⟨W⟩⟩), and the kernel-checked certificates
`not_conjP_1` … `not_conjP_4` for the four Cl(9, 0) survivors separated by A₁₀, A₁₀, M₁₂, M₁₁ (k = 1; Lean multiplies
permutations as functions, so the generators are the inverses of the certificate's). A negative test (t replaced by a
word with the same fixed-point number) is rejected by `decide`.

### 3.3 Status of the 37 survivors (computed)

`python3 experiments/round54_en_survstatus.py` (reads Round 53's list from `results/round53_en_summary.txt` and the
certificate files):

| slice (Round 53) | survivors | separated | by | open |
|---|---|---|---|---|
| Cl(9, 0) | 6 | **6** | SL(3, 5) ×2, A₁₀ ×2, M₁₂, M₁₁ (all six also in Lean) | 0 |
| Cl(9, 2) ∖ Cl(9, 0) | 2 | **2** | M₁₁, J₁ (third run) | 0 |
| Cl(9, 0), other T(2, P) | 16 | **16** | SL(3, 5) ×9, M₁₂ ×4, J₁ ×3 | 0 |
| Cl(10, 0) | 7 | 5 | M₁₁ ×2, SL(3, 5) ×2, Sz(8) | xxxxxxxxxxyXXXXXXXXXyxyyyxyyyxYXYYYXY, xxxxxxxxxxyXXXXXXXXXyyxyyyxyyyxYXYYYXYY (both t = XXXYxxY) |
| Cl(9, 4) ∖ Cl(9, 2) | 6 | **6** | M₁₁ ×3, M₁₂, SL(3, 5), SL(3, 3) | 0 |

**Consequences (computed, slice statements, with Rounds 52–53).** (i) Every candidate of Cl(9, 0) with |t| ≤ 56 in
Aut·x⁵y² ∪ Aut·x¹⁷y² is separated (68,655 of length ≤ 48 in Rounds 52–53 plus these six, 25,438 of length 49–56 in §1.2):
on this slice the torus states of Fam(W, [s]) are exactly the end states of Cl(9, 0) — Round 52's question 2 restricted to
the slice holds without exception, and every such state transports into f₁ / f₀ with frame in D (Round 52). (ii) The same
for Cl(9, 0) against the other T(2, P) orbits (P odd ≤ 45, P ≠ 5, 17, |t| ≤ 48). (iii) The same for all of Cl(9, 4) in
Round 53's range (|t| ≤ 48): its 14 survivors (Cl(9, 2): 8, new classes of Cl(9, 4): 6) are all separated. (iv) In
Cl(10, 0) two pairs are open, (x¹⁰yX⁹yxy³xy³xYXY³XY, XXXYxxY) and (x¹⁰yX⁹y²xy³xy³xYXY³XY², XXXYxxY).

Further runs. (a) SL(3, 5) on the 15 new Cl(10, 2) survivors of §1.3 (those that are not Round 53's): **none separated**
(85 – 18,741 representations per relator with W ↦ scalar; output in the summary) — unlike n = 9, where SL(3, 5) separated
14 of 37. (b) The third GAP run (§3.2) separated the Cl(9, 2) pair and stopped (360 s limit) in PSL(3, 7) on the first
Cl(10, 0) pair; the two Cl(10, 0) pairs remain open.

## 4. A uniform reason? (the PSL(2) form is false)

### 4.1 Reformulation

By §2.1, Round 53's remark and Lemma 4.1, a candidate (W, t) (H₁(G_W) = ℤ, φ(t) = ±φ(s) = ±1) can be separated by
SL(2, F̄_p) for infinitely many p iff tr t² − tr s² does not vanish identically on the non-dihedral part of the
irreducible character variety X^irr(Ḡ_W). A uniform reason would be the implication **R ∉ D ⇒ tr t² − tr s² ∉ √J₊₁ ∩
√J₋₁**. Data: across Rounds 52–54 every decisive candidate of every slice is separated (least separating prime ≤ 113 or
S_d, d ≤ 8); in the pipeline S₅–S₈ run before the larger primes, so a decisive pair separated by S_d only is not yet a test
of the implication — for the 256 such pairs of §1.2 the test was made, and all 256 have a PSL(2, p)-trace mismatch with
41 ≤ p ≤ 89 (§1.2); every survivor has R ∈ D, and every survivor tested is exactly blind (§2.3). §2.4 shows that the blindness of
R ∈ D survivors is not a group-theoretic conjugacy in Ḡ_W, so a proof of the implication would have to use the trace
identity itself, not a conjugacy. §4.1a shows that the implication is false.

### 4.1a Counterexample to the PSL(2) form (computed, two independent methods)

The same test on Cl(10, 2): the 5,167 decisive pairs that the pipeline separated by S_d only were run through PSL(2, p),
41 ≤ p ≤ 139 (`certificates/round54_en_pslsep_decSd_n10c2.txt`, checker 5,144 verified / 0 failed / 23 open): **5,144 have
a PSL(2, p)-trace mismatch** (least prime 41: 2,063, 43: 996, 47: 575, 53: 493, 59: 236, 61: 219, 67: 195, 71: 54,
73: 58, 79: 18, 83: 207, 89: 16, 97: 8, 101: 2, 103: 1, 107: 2, 109: 1), and **23 have none for any p ≤ 139**. The 23
are all the decisive candidates of one class,

  W* = x¹⁰yX⁹yxy³xy³xYXY³XY = xxxxxxxxxxyXXXXXXXXXyxyyyxyyyxYXYYYXY (node partner s = xyXYYYXYYYXyxyyy),

which is Round 53's open Cl(10, 0) survivor relator: its 24 candidates are all open after PSL(2, p ≤ 37); 19 fall to S₇,
4 to S₈, and (W*, XXXYxxY) (R ∈ D) survives everything (§3.3).

**G_{W*} has no irreducible SL(2, ℂ)-representation.** Singular (`round54_en_charvar.py`, §2.2 method): J₊₁ = J₋₁ = (1),
i.e. there is no irreducible pair (A, B) ∈ SL(2, ℂ)² with W*(A, B) = ±I; hence the same over F̄_p for all but finitely many
p (those dividing denominators of the Gröbner certificate; not computed). Second check (`experiments/round54_en_fpempty.py`,
brute force over all trace triples with κ ≠ 2, explicit pairs): no absolutely irreducible pair with W* = ±I over F_p for
p = 7, 11, 13, 17, 19, 23, 29, 31 (control: W₁ gives 16 and 8 points at p = 11, 13, as in §2.2); third, the pipeline found
no PSL(2, p)-separation of any candidate of W* for p ≤ 139. By Round 53's remark (reducible representations never separate
when H₁ = ℤ and φ(t) = ±φ(s)) **no SL(2, ℂ)-representation separates any candidate of W***, whatever its reflection.

Hence, for example, (W*, XYXYXYXYxY) has hidden reflection R = [[1, 0], [5, −1]] ∉ D (decisive), is separated by S₇
(x ↦ (0 1 2 3 4 5 6), y ↦ [1, 4, 6, 0, 5, 2, 3] in the right-action format of `certificates/round54_en_permsep_n10c2.txt.gz`;
permcheck, and kernel-checked in Lean as `EnPerm.not_conjP_5`: t has 4 fixed points, s none), and is invisible to every SL(2, ℂ)-trace and every
PSL(2, p)-trace with p ≤ 139. So **"R ∉ D ⇒ PSL(2)-trace mismatch" is false** (the answer to question 3 as posed is
negative): a uniform reason for the separation of decisive candidates, if there is one, cannot be an SL(2)-trace argument.
What the data of Rounds 52–54 do support (computed, not proved) is the weaker statement "R ∉ D ⇒ (W, t) is separated by
PSL(2, p ≤ 139) or by S_d, d ≤ 8". For W* the five separating maps found by the pipeline have images A₇ (two
epimorphisms, separating 17 and 4 of the 23 by cycle type), PSL(2, 7) on 8 points (two; 11 and 9) and A₈ (15); none of
them alone separates all 23 (computed from the certificate lines). (The other open Cl(10, 0) relator, x¹⁰yX⁹y²xy³xy³xYXY³XY², does have irreducible F_p-points:
2 + 2 at p = 7, 8 + 8 at p = 13.)

### 4.2 Dihedral blindness (proved)

**Lemma 4.1.** Let H₁(G_W) = ℤ with φ: G_W → ℤ, and let φ(t) = ±φ(s) be odd. If ρ: G_W → SL(2, F) (F a field) has
reducible image, or binary-dihedral image (contained in the normaliser N of a maximal torus T, not in T), then
tr ρ(t) = ±tr ρ(s).
*Proof.* Reducible: the semisimplification is diagonal and factors through H₁ = ℤ, so tr ρ(g) = λ^{φ(g)} + λ^{−φ(g)}, the
same for φ(g) and −φ(g). Dihedral: G_W → N/T = ℤ/2 is a homomorphism to an abelian group, so it factors through H₁ = ℤ and
is φ mod 2 (non-trivial since the image is not in T); elements of odd degree land in N ∖ T, whose elements have trace 0
(they are anti-diagonal in a basis diagonalising T). So tr ρ(t) = 0 = tr ρ(s). ∎

All candidates have φ(t) = ±1, so only non-dihedral irreducible characters can ever separate. (For W₁ this removes nothing:
tr x = 0 on dihedral characters since φ(x) = 3 is odd, while tr x ∈ {±1, ±√3} on all irreducible ones.)

### 4.3 What a uniform argument would need (heuristic)

By §4.1a it cannot be an SL(2)-trace argument: for W* every SL(2, ℂ)-representation is reducible, and the 23 decisive
candidates are told apart from s only by permutation representations of degree 7 and 8. A uniform argument for
"R ∉ D ⇒ t ≁ s^{±1} in G_W" would have to come from an invariant that sees the frame change F·loc(t)·F⁻¹ on H₁(F₂) —
e.g. finite quotients that factor through a fixed small group for a whole class, or twisted Alexander invariants — rather
than from traces. Not attempted beyond this outline. Theorem U⁺ (symbolic closures at c ≥ 4) was not attempted.

## 5. Lean

* `lean/ACResearch/Round54/EnSl3.lean` (22 s): `comm_mul_left`, `comm_mul_right`, `comm_adj_left`, `comm_adj_right`,
  `comm_intertwines`, `nu_conj`, `nu_relator`, `nu_trace` (§2.1); `cub`, `cub_normal`, `central_sep`, `trace_conjSL`,
  `central_sep_trace`, `mem_inv_rel` (§3.1); 3 × 3 matrices over ZMod p (`Q3`), word parser and evaluator (`evalW_toMat`,
  `evalW_inv_toMat`), `not_conj_of_eval3`, kernel-checked certificates `not_conj3_1`, `not_conj3_2`, `not_conj3_3`.
* `lean/ACResearch/Round54/EnPerm.lean` (7 s): `evalP_eq`, `nfix_conj`, `nfix_inv`, `not_conj_of_perm`, kernel-checked
  certificates `not_conjP_1` … `not_conjP_4` (§3.2) and `not_conjP_5` (the decisive, SL(2)-blind pair of §4.1a).

No sorry, no native_decide; `#print axioms` for every main theorem: [propext, Classical.choice, Quot.sound]
(`results/round54_en_lean_axioms.txt`). Together `not_conj3_1`, `not_conj3_3`, `not_conjP_1` … `_4` cover all six Cl(9, 0)
survivors of Round 53.

## 6. Files and reproduction

Programs (`experiments/`): `round54_en_pipe.sh` (five-stage family test of a slice; header says how to build the C++
binaries), `round54_en_tally.py` (stage tallies, decisive / R ∈ D split), `round54_en_gapcheck.py` (GAP second check of PSL
certificates), `round54_en_trpoly.py` (Fricke trace polynomials; `--check`), `round54_en_charvar.py` (Singular scripts for
the irreducible character variety and the blindness test), `round54_en_fpcount.py` (brute-force F_p check of the W₁
variety), `round54_en_sl3sep.cpp` (exhaustive SL(3, p) search up to conjugacy), `round54_en_sl3check.py` (independent SL(3)
checker), `round54_en_gq.g` (GAP `GQuotients` test, the group lists of the three runs), `round54_en_gq2cert.py` (GAP output
→ permutation certificates), `round54_en_orbcheck.py` (orbital-count checker for equal cycle types),
`round54_en_nucheck.py` (which separations factor through Ḡ_W), `round54_en_revcheck.py` (is t ~ ν(s)^{±1}? §2.5),
`round54_en_survstatus.py` (status of Round 53's 37 survivors).

Certificates (`certificates/`): `round54_en_pslsep_n9c0L56.txt.gz`, `round54_en_permsep_n9c0L56.txt.gz`,
`round54_en_candrefl_n9c0L56.txt.gz` (§1.2); `round54_en_pslsep_n10c2.txt.gz`, `round54_en_permsep_n10c2.txt.gz`,
`round54_en_candrefl_n10c2.txt.gz`, `round54_en_pslsep_n10c4.txt.gz`, `round54_en_permsep_n10c4.txt.gz`,
`round54_en_candrefl_n10c4.txt.gz` (§1.3); `round54_en_pslsep_decSd_n9c0L56.txt` (§1.2, §4.1);
`round54_en_sl3sep_survivors.txt` (§3.1), `round54_en_gqsep_survivors.txt`, `round54_en_gqsep_run3.txt`,
`round54_en_orbsep_survivors.txt` (§3.2).

Results (`results/`): `round54_en_summary.txt` (all tallies and logs, the 22 Cl(10, 2) survivors, the Singular outputs,
the F_p check, the survivor status table, GAP run summaries), `round54_en_lean_axioms.txt`, `round54_en_cand_n9c0L56.txt.gz`
(the 25,438 candidates of §1.2).

Lean: `lean/ACResearch/Round54/EnSl3.lean`, `lean/ACResearch/Round54/EnPerm.lean` (independent files; `cd lean; lake env
lean ACResearch/Round54/EnSl3.lean`).

Reproduce (from the repository root; scratch paths of Rounds 48/52 for the signatures):
* §1.2: `python3 experiments/round52_en_torusorbit.py 56 17 > orb56`; keep the words of length ≥ 49 (with the two header
  lines) as `orb4956`; `python3 experiments/round52_en_famcand.py SIG9 orb4956 fam/n9c0L56`;
  `experiments/round54_en_pipe.sh n9c0L56 SIG9`; `python3 experiments/round54_en_tally.py fam n9c0L56`; checkers
  `python3 experiments/round53_en_pslcheck.py certificates/round54_en_pslsep_n9c0L56.txt.gz`,
  `python3 experiments/round52_en_permcheck.py certificates/round54_en_permsep_n9c0L56.txt.gz`.
* §1.3: the same with `round52_en_torusorbit.py 50 19` and the Cl(10, 2) / Cl(10, 4) signatures (for Cl(10, 4) keep the
  classes whose word is not a class word of Cl(10, 2)). For Cl(10, 4) the last stage was replaced by: reflections of the
  pairs open after stage 1 (`round53_en_mkrefl.py fam/n10c4.s0.psl SIG | candrefl`), the pairs open after S₈ split into
  decisive and R ∈ D, and `pslsep 79,83,…,139` on the decisive ones only. Checkers as for §1.2 on the n10c4 certificates;
  GAP sample `python3 experiments/round54_en_gapcheck.py 1000 54 chk3.g certificates/round54_en_pslsep_n10c4.txt.gz`.
* §1.2 / §4.1 (S_d-only decisive pairs): `pslsep 41,43,…,139 < pairs`; `python3 experiments/round53_en_pslcheck.py
  certificates/round54_en_pslsep_decSd_n9c0L56.txt`.
* §2.2–2.3: `python3 experiments/round54_en_charvar.py PAIRS OUTDIR` (lines 'W s t'), then `Singular -q OUTDIR/wNN.sing`;
  `python3 experiments/round54_en_fpcount.py 7 11 13 17 19 23 29 31 37 41 43`.
* §3.1: `sl3sep 5 < pairs > out; python3 experiments/round54_en_sl3check.py out`.
* §3.2: GAP with `experiments/round54_en_gq.g`; `python3 experiments/round54_en_gq2cert.py gap.out cert conj`;
  `python3 experiments/round52_en_permcheck.py certificates/round54_en_gqsep_survivors.txt`;
  `python3 experiments/round54_en_orbcheck.py certificates/round54_en_orbsep_survivors.txt`.
* §2.4, §2.5, §3.3: with C = `certificates/round54_en_sl3sep_survivors.txt certificates/round54_en_gqsep_survivors.txt
  certificates/round54_en_orbsep_survivors.txt certificates/round54_en_gqsep_run3.txt`: `python3
  experiments/round54_en_nucheck.py C`, `python3 experiments/round54_en_revcheck.py C`, `python3
  experiments/round54_en_survstatus.py certificates/round54_en_gqsep_run3.txt`.

## 7. Leads for Round 55

1. **A uniform separation of decisive candidates without SL(2).** The PSL(2) form of question 3 is false (§4.1a): W* has
   no irreducible SL(2, ℂ)-representation, yet its 23 decisive candidates fall to S₇ / S₈. Everywhere else every decisive
   pair tested is PSL(2)-separable. Find the invariant behind "R ∉ D ⇒ separated": which transitive groups of degree 7–8
   do the separating maps of W* hit, does one epimorphism separate all 23, and does "R ∉ D ⇒ separated by a quotient of
   bounded size" hold across the slices? (Conversely, every R ∈ D survivor tested is exactly SL(2)-blind, and §2.4–2.5 show
   that this blindness is neither a conjugacy in Ḡ_W nor the reversal symmetry t ~ ν(s)^{±1}.)
2. **Finish the slices and the last survivors:** Cl(9, 6) (four segments, commands in §1.5); the R ∈ D survivors of
   Cl(10, 2) and Cl(10, 4) with the SL(3, p) / `GQuotients` tools of §3 (34 of Round 53's 37 fell to them); the open pairs
   of §3.3.
3. **Is R₃⁻¹ ~ s in Ḡ_{W₁}?** All finite quotients of Ḡ_{W₁} tried say yes, and W₁'s irreducible SL(2)-characters are 16
   explicit points (§2.2). A proof (a conjugator in Ḡ_{W₁}) would make W₁ the first survivor whose blindness is explained
   by Ḡ_W; a separating quotient of Ḡ_{W₁} would make all R_k-survivors examples of pure trace identities.
