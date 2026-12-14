# Round 42, track `kfree`: Q8, Q9 and Q107 are separated for every K, and 17 of the 18 NOSHAPE families (SU(3) K-free surfaces)

No disproof is claimed. Nothing here is an elimination. The main result is a **separation**: for each of the
three remaining SL(2)-blind collapse questions Q8, Q9 and Q107, and for every `K ≥ 2`, `u` is conjugate neither
to `v` nor to `v⁻¹` in `G_K`. The proof is computer-assisted. It uses rigorous floating-point enclosures and one
topological lemma. For `K ≥ K0` (33 or 34) it rests on one implementation. Every `K < K0` has a second,
independent interval check. The same pipeline separates 17 of the 18 lifted NOSHAPE family questions of Round 41's
Question 3 for every `K ≥ 2` (§4); family 9 stays open.

Notation as in Rounds 39–41. `G_K = ⟨x, y | W_K⟩`, with tokens `z = x^K`, `Z = x^-K`, `t = y`, `T = y⁻¹` (capitals
are inverses). `QC W a b` means `a` is conjugate to `b` or `b⁻¹` modulo `W` (`ACResearch.Round39.CollapseIds.QC`).
The question data is `Q.json`, from `python3 experiments/round40_kfree_questions.py --json Q.json`. "Qn" is entry
`n` of that list, counted from 0.

| Question | `W_K` | `u` | `v` |
|---|---|---|---|
| Q8 (shape 77, `C1/C2`) | `zTTXtttZxTT` | `tzXTTTTZ` | `tzXTTTxTTTTZx` |
| Q9 (shape 78, `C1/C2`) | `zTTZxTTXttt` | `TZxTTXTzX` | `TZxTTTTTTz` |
| Q107 (shape 66, `C1/C2`) | `zTZxtttXXTT` | `ttXTTzTzx` | `tttXTTzzXX` |

## Summary

| # | Result | Label |
|---|---|---|
| 1 | **Q8, Q9 and Q107 are separated for every `K ≥ 2`.** For each `K` there is `ρ : G_K → SU(3)` with `ρ(x)` diagonal and `tr ρ(u) ∉ {tr ρ(v), conj tr ρ(v)}`. The exceptions are Q8 and Q9 at `K = 2`, where a finite permutation quotient is used. Coverage: Q8 uses PERM at `K = 2`, points for `3 ≤ K ≤ 33` and the grid for `K ≥ 34`. Q9 uses PERM at `K = 2`, points for `3 ≤ K ≤ 32` and the grid for `K ≥ 33`. Q107 uses points for `2 ≤ K ≤ 33` and the grid for `K ≥ 34`. | **computed** (§1). Large `K` uses a grid certificate plus a Poincaré–Miranda lemma, which is proved on paper (§1.2). The certificates are replayed by `experiments/round42_kfree_pmcheck.py`. Small `K` uses point certificates, checked twice: by the jet arithmetic and by an independent mpmath interval checker, `ALL OK`. `K = 2` uses PERM lines checked by `experiments/round36_coord_sepcheck.py`, `ALL OK`. Coverage is checked by `experiments/round42_kfree_coverage.py`. |
| 2 | **Trace obstruction.** Take `ρ : F₂ → U(3)` with `ρ(W) = 1`. If `tr ρ(a) ≠ tr ρ(b)` and `tr ρ(a) ≠ conj tr ρ(b)`, then `¬ QC W a b`. More generally, any class function `χ` with `χ(g⁻¹) = conj χ(g)` works. This turns the certificates' numerical output into the non-conjugacy statement. | **Lean** `ACResearch.Round42.KFreeTrace.not_QC_of_trace`, `not_QC_tokens`, `QC_classfn` |
| 3 | **Q8 and Q9 are periodically blind at both residues.** If `ρ(x)^K = 1`, then `ρ(u_Q8) ~ ρ(v_Q8)⁻¹`. If `ρ(x)^K = ρ(x)`, then `ρ(u_Q9) ~ ρ(v_Q9)⁻¹`. In both cases the specialised relator is `BS(3,4)` and the conjugator is `y⁻⁴¹`. Together with Round 41: in a quotient where the order of `x` divides `L`, both questions are blind at every `K ≡ 0` and every `K ≡ 1 (mod L)`. This explains why the separating representations in item 1 need `ρ(x)` of infinite order, or of order growing with `K`. | **Lean** `ACResearch.Round42.KFreePeriodic2.Q8_periodic0`, `Q9_periodic1`, `Q8_blind_mod0`, `Q9_blind_mod1`, `Q8_K0_conj`, `Q9_K1_conj` |
| 4 | **The eight two-K NOSHAPE shapes** (Round 41 §5, 18 cases). Each case is lifted to a token family `(W_K, u_K, v_K)`. Every lift reproduces its case at the case's `K`, in the canonical frame. The §1 pipeline then proves **17 of the 18 lifted families separated for every `K ≥ 2`** (families 0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17). For shapes 1–7 every lifted family is separated; shape 0 has 2 of its 3. Family 9 (shape 0, case `K = 4`) stays open (§4). | Lifts: **computed** (exact free-group check). Separations: **computed** (grid certificate plus Poincaré–Miranda for `K ≥ K0`; points checked by `ivcheck` below `K0`; same caveats as item 1). Others: **open** (the scan's separating points are heuristic). |
| 5 | Shape-7 theorem in Lean (HNN/Britton/Collins), and Lean ports of Theorems U and S2. | **not done** this round (open) |

## 1. Q8, Q9, Q107 for every K (computed)

### 1.1 The K-free surface

Put `x ↦ A(θ) = diag(e^{iθ₁}, e^{iθ₂}, e^{-i(θ₁+θ₂)})`, `z ↦ C(φ) = diag(e^{iφ₁}, e^{iφ₂}, e^{-i(φ₁+φ₂)})` and
`y ↦ Y ∈ SU(3)`. The equation `W(A, C, Y) = I` does not involve `K`. Up to conjugation by the diagonal torus, it
cuts out a real 2-dimensional surface, parametrised by `θ`. At a point of this surface with `φ ≡ Kθ (mod 2π)` we
have `C = A^K`, so `x ↦ A`, `y ↦ Y` is a representation of `G_K`. Then if `tr ρ(u) ∉ {tr ρ(v), conj tr ρ(v)}`,
`u` is not conjugate to `v^{±1}` in `G_K` (item 2, Lean). In `SU(3)`, `tr(g⁻¹) = conj tr g`.

The question is therefore: does the surface carry a piece on which the traces are separated, and on which, for
every large `K`, there is a point with `Kθ − φ(θ) ∈ 2πℤ²`?

Numerical scans found separating SU(3) points for all three questions (`experiments/round42_kfree_su3scan.py`,
`round42_kfree_find.py`). Many other components are blind (`tr u = conj tr v` along the whole component). The
chosen seeds are in `certificates/round42_kfree_seeds.json`.

Coordinates near a seed: `Y = exp(S₀) exp(Σₖ sₖ Gₖ)`, with `Gₖ` an exact basis of `su(3)` (entries `0, ±1, ±i`). The
unknowns are `ξ = (φ₁, φ₂, s₀, …, s₇) ∈ ℝ¹⁰`. There are 10 equations:

* 8 equations: the coordinates of the traceless anti-Hermitian part of `W(A, C, Y)`.
* 2 equations: linear gauge rows `t·s = 0`, which fix the torus conjugation.

The 8 coordinates are `Re`/`Im` of `P₀₁`, `P₀₂`, `P₁₂` with `P = (W − W*)/2`, together with `Im P₀₀ − Im P₁₁` and
`Im P₁₁ − Im P₂₂`. If they vanish and `Re tr W > 2.5`, then `W = I`. Here is why. The eigenvalues of the unitary `W`
all have the same imaginary part. `Re tr W > 2.5` forces every eigenvalue to have real part `> 1/2`, so they are all
equal. Then `W` is a scalar `e^{iα}` with `cos α > 1/2`, and `det W = 1` gives `α = 0`.

`det W = 1` holds exactly: `A` and `C` are in `SU(3)` by construction. `S₀` and `Σ sₖGₖ` are exactly traceless and
anti-Hermitian, because the enclosures contain the exact matrices built from the stored floating-point
coefficients.

### 1.2 Poincaré–Miranda lemma (proved)

Let `R = [a₁, b₁] × [a₂, b₂]` and let `φ : R → ℝ²` be continuous. Put `w_j = b_j − a_j`. Let `lo₁` be the minimum of
`φ₁` on the face `θ₁ = a₁` and `hi₁` the maximum of `φ₁` on the face `θ₁ = b₁`; define `lo₂`, `hi₂` the same way on the
faces `θ₂ = a₂`, `θ₂ = b₂`. Suppose `K w_j ≥ 2π + hi_j − lo_j` for `j = 1, 2`. Then some `θ ∈ R` satisfies
`Kθ − φ(θ) ∈ 2πℤ²`.

*Proof.* Choose integers `m_j` with `K a_j − lo_j ≤ 2π m_j ≤ K b_j − hi_j`. Such `m_j` exist because that interval
has length at least `2π`. Then `f(θ) = Kθ − φ(θ) − 2πm` has `f_j ≤ 0` on the face `θ_j = a_j` and `f_j ≥ 0` on the
face `θ_j = b_j`. By the Poincaré–Miranda theorem, `f` has a zero in `R`. ∎

So it suffices to certify three things:

* a continuous solution branch `ξ(θ)` over a rectangle `R`;
* enclosures of `φ` on the four faces;
* the trace separation and `Re tr W > 2.5` on the whole branch.

Then every `K ≥ K0 = max_j ⌈(2π + hi_j − lo_j)/w_j⌉` is covered.

### 1.3 Grid certificates (computed)

Each rectangle is `θ_seed + [−0.1, 0.1]²`, cut into 32 × 32 cells. Each cell is covered by a parametric Krawczyk
box: `θ ∈ θc + [−h, h]²` with `h = 1/320 (1 + 10⁻⁹)`, and `ξ ∈ ξc + V(θ − θc) + [−r, r]`, a box slanted along
the numerical tangent `V`.

* **Arithmetic.** The arithmetic uses second-order Taylor models ("affine jets") of `3 × 3` complex matrices in
  spectral-norm balls, in numpy. Remainders are third order. Rounding is covered by explicit allowances: `10⁻¹⁵`
  relative per operation, radii inflated by `1 + 10⁻¹²`, and generous `exp`/`cos`/`sin` error terms. This is the
  same standard as Round 40's certified arcs. It does not use IEEE directed rounding.
* **Krawczyk test.** The image `−C·G(Θ) + (I − C·J(box))·[−r, r]` must lie strictly inside `(−r, r)`. Here
  `G(Θ)` encloses `F(θ, ξc + V(θ − θc))` over the θ-box. This proves that for every `θ` in the box there is exactly
  one zero `ξ_b(θ)` in the slanted box. By the implicit function theorem, `ξ_b` is continuous.
* **Separation and `W = I`.** On the whole box: `|tr u − tr v| > 0`, `|tr u − conj tr v| > 0` and `Re tr W > 2.5`.
* **Gluing.** On every shared edge, the Krawczyk image of one box, which contains its solution, lies inside the
  other box. Uniqueness then gives `ξ_a = ξ_b` on the edge, so the pieces form one continuous branch over `R`. The
  certificates first failed gluing on a few edges. `round42_kfree_repair.py` enlarged the receiving boxes and
  re-certified them: 12 boxes for Q8, 23 for Q9 and 330 for Q107.

Results (`results/round42_kfree_pmcheck.txt`):

| Q | rectangle `θ₁ × θ₂` | boxes | min trace separation | worst gluing ratio | `φ₁`: lo, hi | `φ₂`: lo, hi | `K0` |
|---|---|---|---|---|---|---|---|
| Q8 | `[−1.2093, −1.0093] × [0.7952, 0.9952]` | 1024 OK | ≥ 1.115 | 0.9996 | 1.7398, 2.1148 | −1.0651, −0.9039 | **34** |
| Q9 | `[−2.6413, −2.4413] × [−1.3526, −1.1526]` | 1024 OK | ≥ 0.4956 | 0.9992 | 0.1745, 0.3052 | −1.7304, −1.5166 | **33** |
| Q107 | `[−2.7814, −2.5814] × [1.6748, 1.8748]` | 1024 OK | ≥ 0.9864 | 0.9999 | 1.2146, 1.5937 | −1.0525, −0.7121 | **34** |

A gluing ratio below 1 is the required inclusion. Each ratio already includes a `10⁻¹²` slack on top of the
rigorous `Km`/`Kr` bounds.

**Certificate format** (`certificates/round42_kfree_q*_grid.json`, about 1.1 MB each). Top-level fields:

* `qi`, `W`, `u`, `v`: the question index and its token words;
* `s0`: the 8 coefficients of `S₀`;
* `t`: the 2 × 8 gauge rows;
* `e1`, `e2`: the cell edges;
* `nb`: the number of cells per side;
* `boxes`: a list of 1024 entries, each with `i`, `j`, `thc`, `h`, `xic` (10), `V` (10 × 2), `r` (10), plus
  informational `ok`, `d1`, `d2`.

The checker recomputes everything else: Krawczyk images, separation, `Re tr W`, gluing, `φ`-ranges and `K0`.
`pmcheck` also asserts that each box covers its cell.

### 1.4 Small K: point certificates (computed, two independent checks)

For each `2 ≤ K ≤ 40`, `round42_kfree_pointsolve.py` (400 random starts) searches for an SU(3) representation of
`G_K` itself: `x ↦ diag(e^{iθ})`, `z ↦ diag(e^{iKθ})`, so `C = A^K` holds exactly. The search requires trace
separation. Each solution is certified by a point Krawczyk box (radius `10⁻¹⁰`–`10⁻⁶`).

* Q8: certified for every `3 ≤ K ≤ 40`. Not found at `K = 2`.
* Q9: certified for every `3 ≤ K ≤ 40`. Not found at `K = 2`.
* Q107: certified for every `2 ≤ K ≤ 40`.

Each certificate is checked twice:

1. `round42_kfree_pointcheck.py` replays it with the jet arithmetic. With the rounding fix of §1.8: `ALL OK`,
   115 lines.
2. `round42_kfree_ivcheck.py` is an independent checker. It is separate code using mpmath interval arithmetic
   (`iv`, 120 bits) and a plain interval Krawczyk test. Result: `ALL OK`, 115 lines.

Smallest certified separations: `|tr u − tr v| ≥ 0.026` (Q9, `K = 20`) and `|tr u − conj tr v| ≥ 0.055`
(Q107, `K = 33`).

**K = 2 for Q8 and Q9.** These use Round 40's permutation quotients, copied verbatim into
`certificates/round42_kfree_perm.txt`. The Q8 line has degree 9, the Q9 line degree 8. Check:
`python3 experiments/round36_coord_sepcheck.py certificates/round42_kfree_perm.txt` prints `2 PERM OK`, `ALL OK`.
Their `W, u, v` are exactly the `K = 2` expansions of the token words; the coverage script checks this.

### 1.5 Spot checks of the uniform part (computed, independent check at sampled K)

`round42_kfree_spot.py` uses the grid to locate, for a given `K`, the predicted point `Kθ ≡ φ(θ)`. It then
solves the `K`-specific system there and certifies the point. This was done for these `K`:

* Q8 and Q107: `34 ≤ K ≤ 60`
* Q9: `33 ≤ K ≤ 60`
* all three: `K ∈ {10², 10³, 10⁴, 10⁵, 10⁶}`

All 97 spot certificates pass the independent mpmath checker (`round42_kfree_ivcheck.py`, `ALL OK (97 lines)`,
`results/round42_kfree_spot.txt`). The jet replay (`round42_kfree_pointcheck.py`) passed all 97 before the rounding
fix of §1.8. After it, it passes 96: Q9 at `K = 10⁶` fails (contraction 1.27). At
`K = 10⁶` the separation lower bounds `|tr u − tr v|`, `|tr u − conj tr v|` are 1.665/1.645 (Q8),
0.779/2.647 (Q9) and 1.239/1.221 (Q107). Each spot point lies in the box where the grid predicts it, with the
lattice vector `m` of §1.2; for example Q8 at `K = 10⁶` has `m = (−192464, 126560)`.

These spot checks confirm the grid's conclusion at 97 values of `K` with independent arithmetic. They are not an
independent proof of the statement for all `K ≥ K0`.

### 1.6 Coverage

`python3 experiments/round42_kfree_coverage.py Q.json results/round42_kfree_pmcheck.txt certificates/round42_kfree_points.jsonl certificates/round42_kfree_perm.txt results/round42_kfree_ivcheck.txt`
checks two things. First, the words in every certificate are the question's words. Second, the grid `K0`, the
point certificates and the PERM lines together cover every `K ≥ 2`. Output (`results/round42_kfree_coverage.txt`):

```
Q8: grid for every K >= 34; SU(3) point certificates at K = [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33]; PERM at K = [2]; uncovered K >= 2: none
Q9: grid for every K >= 33; SU(3) point certificates at K = [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32]; PERM at K = [2]; uncovered K >= 2: none
Q107: grid for every K >= 34; SU(3) point certificates at K = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33]; PERM at K = -; uncovered K >= 2: none
COVERED: every K >= 2 for Q8, Q9, Q107
```

### 1.7 Reproduction

```
python3 experiments/round40_kfree_questions.py --json Q.json
# uniform part (about 1 minute per certificate)
python3 experiments/round42_kfree_pmcheck.py certificates/round42_kfree_q8_grid.json
python3 experiments/round42_kfree_pmcheck.py certificates/round42_kfree_q9_grid.json
python3 experiments/round42_kfree_pmcheck.py certificates/round42_kfree_q107_grid.json
# small K, two checks
python3 experiments/round42_kfree_pointcheck.py certificates/round42_kfree_points.jsonl
python3 experiments/round42_kfree_ivcheck.py certificates/round42_kfree_points.jsonl
python3 experiments/round36_coord_sepcheck.py certificates/round42_kfree_perm.txt
# spot checks (mpmath)
python3 experiments/round42_kfree_ivcheck.py certificates/round42_kfree_spot.jsonl
```

To regenerate the certificates (about 4 minutes per question):

```
python3 experiments/round42_kfree_grid.py Q.json 8 certificates/round42_kfree_seeds.json 0.1 32 g8.json
python3 experiments/round42_kfree_repair.py g8.json q8_grid.json
python3 experiments/round42_kfree_pointsolve.py Q.json 8 2,3,...,40 400 pts.jsonl
```

The same commands apply to questions 9 and 107. The seeds are random-start solutions from
`round42_kfree_find.py Q.json qi STARTS SEED out.npy`, with found indices 0 (Q8), 0 (Q9) and 6 (Q107). They are
stored in `certificates/round42_kfree_seeds.json`. Nothing in the checks depends on how the seeds were found.
`pointsolve` appends to its output file and uses a fixed random seed (`1000 + qi`).

### 1.8 Caveats

* **The uniform part (`K ≥ K0`) rests on one implementation** of the enclosure arithmetic (`round42_kfree_aj.py`,
  `round42_kfree_cert3.py`, `round42_kfree_chart.py`). Its independent confirmation consists of the 115 point
  certificates and the spot certificates. The same jet code produced all of them, and all agree with the
  independent mpmath checker. A full independent replay of the 3 × 1024 grid boxes, for example in mpmath or Arb,
  was not done. It is the first lead below.
* **Sampled soundness test of the jet arithmetic** (`round42_kfree_jetsample.py`, independent mpmath evaluation at
  40 digits; `results/round42_kfree_jetsample.txt`). Setup: 6 random boxes per grid and 5 points per box (4 box
  corners and 1 random point). At each point the exact `F`, the 12 partial derivatives `∂F/∂d_p` (central
  differences in 40 digits) and the traces of `W, u, v` were compared with the jet claims. Every value lies inside
  its enclosure. The worst ratios of exact deviation to claimed remainder are:
  * `F`: 0.06, 0.03, 0.05 (Q8, Q9, Q107);
  * `∂F`: 0.14, 0.07, 0.07;
  * traces (`|exact − centre|/radius`): at most 0.89.

  This tests the enclosure code. It is not a proof.
* **A rounding gap in the jet point check, found and closed this round.** In a point certificate the centre of the
  `z`-angles is `φ = fl(K·θ)`, a rounded float product. `aj_expi_diag` allowed `2·10⁻¹⁵ + 4·10⁻¹⁶·|angle|` for each
  of the three angles. That covers the rounding of `φ₁, φ₂`, but not always the third angle `−(φ₁ + φ₂)`: under
  cancellation its error can reach `2⁻⁵³(|φ₁| + |φ₂|)`, for example about `10⁻¹⁴` at `K = 40`. The allowance now
  adds this term (`cerr` in `round42_kfree_aj.aj_expi_diag`, set by `round42_kfree_cert3.point_box`). Grid
  certificates are not affected: their angle centres are exact floats and do not involve `K`, and the grid code
  path is unchanged (re-running `pmcheck` on the Q9 grid after the change gives identical output). No point result depended on the gap: every point certificate is also checked by `ivcheck`,
  which computes `Kθ` in 120-bit interval arithmetic. The jet replays were re-run with the fix. All 115 point certificates pass (`ALL OK`,
  `results/round42_kfree_pointcheck.txt`). 96 of the 97 spot certificates pass. The exception is Q9 at `K = 10⁶`,
  which now fails the jet replay (contraction 1.27) and rests on `ivcheck` alone (`results/round42_kfree_spot.txt`).
* The arithmetic is floating point with explicit rounding allowances, not directed rounding. Margins are large
  compared with the `10⁻¹⁵`-level rounding:
  * trace separations ≥ 0.49 on the grids and ≥ 0.026 for the point certificates;
  * gluing ratios at most 0.9999, an absolute slack of about `10⁻⁸`.
* Item 1 is a separation. It does not touch the AC conjecture's elimination question for these cases. It closes the
  last three "collapse" questions left open in Round 41.

## 2. Lean: the trace obstruction (`KFreeTrace.lean`)

`lean/ACResearch/Round42/KFreeTrace.lean` contains three theorems:

* `QC_classfn`. Let `G` be any group and `ρ : F₂ →* G` with `ρ W = 1`. Let `χ` be a class function with
  `χ(g⁻¹) = star (χ g)`. Then `QC W a b` implies `χ(ρ a) = χ(ρ b) ∨ χ(ρ a) = star (χ(ρ b))`.
* `not_QC_of_trace`. Take `ρ : F₂ →* Matrix.unitaryGroup (Fin 3) ℂ` with `ρ W = 1`. If the two trace
  inequalities hold, then `¬ QC W a b`.
* `not_QC_tokens`. The same statement for token words `toF2 K Wt`, `toF2 K ut`, `toF2 K vt`.

Compile: `nice -n 5 lake env lean ACResearch/Round42/KFreeTrace.lean` (10 s). All three theorems depend only on
`[propext, Classical.choice, Quot.sound]`. There is no `sorry` and no `native_decide`
(`results/round42_kfree_trace_lean_compile.txt`). The numerical certificates supply exactly the `ρ`, `hW`, `h1` and
`h2` of `not_QC_tokens`, so in item 1 only the *existence* of `ρ` is computed.

## 3. Lean: periodic blindness at the other residues (`KFreePeriodic2.lean`)

Round 41 proved two blindness statements: Q8 is blind when `x^K = x`, and Q9 when `x^K = 1`. In both cases the
specialised group is `BS(1,2)`. The two other specialisations are also blind:

* **Q8 with `x^K = 1`.** The relator `zTTXtttZxTT` becomes `y⁻²x⁻¹y³xy⁻²`, i.e. `x⁻¹y³x = y⁴` (`BS(3,4)`).
* **Q9 with `x^K = x`.** The relator `zTTZxTTXttt` becomes `xy⁻⁴x⁻¹y³`, the same relation.

In `BS(3,4)`, `y^{4m} x⁻¹ y^a y^{−4m} = x⁻¹ y^{3m} y^a y^{−4m} = x⁻¹ y^{a−m}`, so all `x⁻¹y^a` are
conjugate. In both cases `u ~ v⁻¹`, with conjugator `y⁻⁴¹`.

Theorems: `Q8_periodic0` (any `ρ` with `ρ(W_K) = 1` and `ρ(x)^K = 1`), `Q9_periodic1` (with `ρ(x)^K = ρ(x)`),
`Q8_blind_mod0`, `Q9_blind_mod1` (`K = Lm` and `K = Lm + 1` when `ρ(x)^L = 1`), and `Q8_K0_conj`, `Q9_K1_conj`
(`QC` in `G_0`, `G_1`). Compile time 17 s (last run). The axioms are `[propext, Quot.sound]`, plus `Classical.choice` for the two
`QC` theorems (`results/round42_kfree_periodic2lean_compile.txt`).

Consequence (proved): a finite quotient with `ord(x) = L` is blind for Q8 and Q9 at every `K ≡ 0, 1 (mod L)`.
Only `ρ(x)` of infinite order, as in §1, or of order growing with `K` can separate uniformly. Only the residues
`κ = 0, 1` give two-term (Baumslag–Solitar) collapses. Other residues were not examined in Lean.

## 4. The eight two-K NOSHAPE shapes (Question 3 of Round 41)

`experiments/round42_kfree_noshape8.py`, run from the repository root, extracts the 18 cases of the eight shapes
from the two Round 39 certificate files. Each case gives its shape and its pair templates, in Round 38's canonical
frame (`round39_collapse_lib.load_classification`). `experiments/round42_kfree_nslift.py` lifts each case to a token
family:

* the relator comes from the shape, using `x+K-1 = K−1` and `x-K-1 = −(K−1)` as in `shape_word`;
* `u, v` come from the pair templates;
* the only literal large exponent, `x-11` in the eight `K = 6` cases, is lifted as `x^{−2K+1}` (`ZZx`).

Check (computed, exact): at the case's `K`, every lifted relator expands to the frame-transformed case relator, up
to cyclic permutation and inversion. Every lifted pair expands to the case pair, up to the same moves and a swap.
18/18 lift correctly (`results/round42_kfree_noshape.txt`).

The `K = 4` and `K = 6` cases of one shape have *different* pair templates. So a shape gives two (or three)
different family questions, not one question at two `K`s. In total there are 18 family questions (numbered 0–17
below, in `nsQ.json` order). Families 10 and 15 have the same pair `(u, v)` but different relators (shapes 0 and 1).

**SU(3) K-free scan (heuristic).** Command: `python3 experiments/round42_kfree_nsscan.py nslift.json 120 5`, with
120 random starts per family. The scan finds **separating points with a regular chart for all 18 families**.

| # | shape | case `K` | `W_K` | `u` | `v` | surface pts | separating | regular | best |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 2 | 6 | `zTXtXtzXttxTZxT` | `zTZttxTZxT` | `ZZxTT` | 7 | 6 | 5 | 0.352 |
| 1 | 0 | 6 | `zTXTXtzXTTxtZxt` | `zXTzXTXTXtzXTTxt` | `ZZxtt` | 12 | 12 | 7 | 0.385 |
| 2 | 3 | 6 | `zTXtXtxttzXTZxT` | `zTXtXtxttzXXtzXT` | `ZZxTT` | 14 | 10 | 4 | 0.549 |
| 3 | 4 | 6 | `zTXTXtxTTzXtZxt` | `zXTzXTXTXtxTTzXt` | `ZZxtt` | 10 | 9 | 2 | 0.259 |
| 4 | 5 | 6 | `zTZxTXtXtzXttxT` | `zTZxTZttxT` | `ZZxTT` | 11 | 11 | 5 | 0.347 |
| 5 | 1 | 6 | `zTXTXtZxtzXTTxt` | `zTXTXtzXTzXXTTxt` | `ZZxtt` | 10 | 9 | 4 | 0.686 |
| 6 | 6 | 6 | `zTzXttxtXtXTZxT` | `zXTzXttxtXtXTzXt` | `ZZxTT` | 8 | 7 | 3 | 0.542 |
| 7 | 7 | 6 | `zTzXttxTZxTXtXt` | `zTzXtttzXTXtXt` | `ZZxTT` | 7 | 6 | 3 | 0.307 |
| 8 | 2 | 4 | `zTXtXtzXttxTZxT` | `zTXtXtzXtttzXT` | `zTXtXtZxTZxT` | 13 | 13 | 12 | 0.875 |
| 9 | 0 | 4 | `zTXTXtzXTTxtZxt` | `zTXTXtZxtZxt` | `zXTzXTXtXTXtzXTTxtZxtxT` | 9 | 9 | 2 | 0.317 |
| 10 | 0 | 4 | `zTXTXtzXTTxtZxt` | `zTXTXtZxtZxt` | `zXTzXTXttZxT` | 6 | 5 | 4 | 0.412 |
| 11 | 3 | 4 | `zTXtXtxttzXTZxT` | `zTZXXttzXTZxT` | `zTXtXtZxTZxT` | 14 | 14 | 6 | 0.417 |
| 12 | 4 | 4 | `zTXTXtxTTzXtZxt` | `zTXTXtZxtZxt` | `zXTzXTZxttXT` | 14 | 11 | 4 | 0.407 |
| 13 | 5 | 4 | `zTZxTXtXtzXttxT` | `zTZxTZttxT` | `zTZxTXtXtZxT` | 7 | 7 | 6 | 0.664 |
| 14 | 1 | 4 | `zTXTXtZxtzXTTxt` | `zTXTXtZxtZxt` | `zXTzXTXtXTXtZxtzXTTxtxT` | 17 | 12 | 7 | 0.446 |
| 15 | 1 | 4 | `zTXTXtZxtzXTTxt` | `zTXTXtZxtZxt` | `zXTzXTXttZxT` | 16 | 11 | 3 | 0.343 |
| 16 | 6 | 4 | `zTzXttxtXtXTZxT` | `zTzXttZXXTZxT` | `zTZxtXtXTZxT` | 8 | 8 | 3 | 0.941 |
| 17 | 7 | 4 | `zTzXttxTZxTXtXt` | `zTZxTZxTXtXt` | `zXtzXtXTTZxt` | 21 | 19 | 12 | 0.694 |

"Regular" means the smallest singular value of the 10 × 10 Jacobian exceeds 0.05. "best" is the largest
`min(separation, smallest singular value)` found.

**Full pipeline (computed where it finished).** `experiments/round42_kfree_nsrun.sh` runs the whole §1 pipeline
with the repository scripts, in a work directory that holds `nsQ.json` (= `certificates/round42_kfree_ns_questions.json`).
The steps, in order:

1. `find` (150 random starts);
2. `nsseed` chooses the seed: rank 0 is the best score; if the grid fails, ranks 1 and 2 are tried;
3. `grid` on the rectangle `θ_seed ± L` with `n × n` boxes, then `repair`, then `pmcheck`, which gives `K0`;
4. `pointsolve` for `2 ≤ K < K0` (200 starts), then `ivcheck`;
5. `ptfix` for every `K` that `ivcheck` rejects. It tries new starts and accepts a point only if the jet box
   (radius at most `3·10⁻¹⁰`) and `ivcheck` both pass. Then `ivcheck` runs again on the whole file;
6. for each small `K` still without an SU(3) point, a GAP low-index search (`round42_kfree_permsearch.py`,
   index ≤ 8), whose PERM lines are checked by `round36_coord_sepcheck.py`.

Families 0 and 8 used `L = 0.1`, `n = 32` (`NS_GRID='0.1 32' NS_RANKS=0`). That setting failed on families 1 and 9
(Newton failure at a box corner) and on family 2 (36 failed boxes in one corner). All later families therefore
used the defaults `L = 0.05`, `n = 16`: the same box size, but `K0` about 65 instead of about 35.

In the eight families where the rejected records were kept (2, 3, 5, 6, 10, 11, 13, 16), every `ivcheck`
rejection was a point whose jet box needed radius `10⁻⁸` or `10⁻⁶`, that is, an ill-conditioned point. There the
entrywise interval arithmetic of `ivcheck` wraps too much. For families 1, 14 and 15 (retry pass) the rejected
records were not kept; their Krawczyk ratios in `ivcheck` were 1.2–71. Rejected points were replaced, never used.

`python3 experiments/round42_kfree_nscollect.py WORK REPO` copies the certified grids and the checked points into
`certificates/` and prints the coverage table. A family counts as separated only if all three hold:

* its `pmcheck` output names exactly the family's words and says CERTIFIED;
* its point file passes `ivcheck` (`ALL OK`);
* every `2 ≤ K < K0` has a point or a checked PERM line.

Results (`results/round42_kfree_noshape.txt`):

| # | shape | case `K` | grid (`L`, `n`, seed rank) | `K0` | point certificates (`ivcheck`) | replaced by `ptfix` | status |
|---|---|---|---|---|---|---|---|
| 0 | 2 | 6 | 0.1, 32, 0 | 35 | 33 for `2 ≤ K < 35` (ALL OK (33 lines)) | - | **separated for every `K ≥ 2`** (computed) |
| 1 | 0 | 6 | 0.025, 16, 0 | 129 | 127 for `2 ≤ K < 129` (ALL OK (127 lines)) | K = 38, 71, 73, 74, 80, 108, 109, 110 | **separated for every `K ≥ 2`** (computed) |
| 2 | 3 | 6 | 0.05, 16, 0 | 67 | 65 for `2 ≤ K < 67` (ALL OK (65 lines)) | K = 65 | **separated for every `K ≥ 2`** (computed) |
| 3 | 4 | 6 | 0.05, 16, 2 | 66 | 64 for `2 ≤ K < 66` (ALL OK (64 lines)) | K = 23 | **separated for every `K ≥ 2`** (computed) |
| 4 | 5 | 6 | 0.025, 16, 1 | 128 | 126 for `2 ≤ K < 128` (ALL OK (126 lines)) | - | **separated for every `K ≥ 2`** (computed) |
| 5 | 1 | 6 | 0.05, 16, 0 | 64 | 62 for `2 ≤ K < 64` (ALL OK (62 lines)) | K = 62 | **separated for every `K ≥ 2`** (computed) |
| 6 | 6 | 6 | 0.05, 16, 0 | 66 | 64 for `2 ≤ K < 66` (ALL OK (64 lines)) | K = 54 | **separated for every `K ≥ 2`** (computed) |
| 7 | 7 | 6 | 0.05, 16, 2 | 65 | 63 for `2 ≤ K < 65` (ALL OK (63 lines)) | - | **separated for every `K ≥ 2`** (computed) |
| 8 | 2 | 4 | 0.1, 32, 0 | 33 | 31 for `2 ≤ K < 33` (ALL OK (31 lines)) | - | **separated for every `K ≥ 2`** (computed) |
| 9 | 0 | 4 | tried: 0.1/32 rank 0; 0.05/16 not run; 0.025/16 ranks 0, 1 | - | - | - | no certified grid: **open** |
| 10 | 0 | 4 | 0.05, 16, 0 | 64 | 62 for `2 ≤ K < 64` (ALL OK (62 lines)) | K = 58, 62 | **separated for every `K ≥ 2`** (computed) |
| 11 | 3 | 4 | 0.05, 16, 1 | 66 | 64 for `2 ≤ K < 66` (ALL OK (64 lines)) | K = 5, 45, 50, 63 | **separated for every `K ≥ 2`** (computed) |
| 12 | 4 | 4 | 0.05, 16, 0 | 65 | 63 for `2 ≤ K < 65` (ALL OK (63 lines)) | - | **separated for every `K ≥ 2`** (computed) |
| 13 | 5 | 4 | 0.05, 16, 0 | 64 | 62 for `2 ≤ K < 64` (ALL OK (62 lines)) | K = 28 | **separated for every `K ≥ 2`** (computed) |
| 14 | 1 | 4 | 0.025, 16, 0 | 128 | 126 for `2 ≤ K < 128` (ALL OK (126 lines)) | K = 55, 77, 101 | **separated for every `K ≥ 2`** (computed) |
| 15 | 1 | 4 | 0.025, 16, 0 | 128 | 126 for `2 ≤ K < 128` (ALL OK (126 lines)) | K = 116, 122, 126 | **separated for every `K ≥ 2`** (computed) |
| 16 | 6 | 4 | 0.05, 16, 1 | 64 | 62 for `2 ≤ K < 64` (ALL OK (62 lines)) | K = 30 | **separated for every `K ≥ 2`** (computed) |
| 17 | 7 | 4 | 0.05, 16, 1 | 64 | 62 for `2 ≤ K < 64` (ALL OK (62 lines)) | - | **separated for every `K ≥ 2`** (computed) |

In the table, "status" uses the three conditions above. `L = 0.025`, `n = 16` (`NS_GRID='0.025 16' NS_RANKS='0 1'`)
was a last retry for families whose `L = 0.05` grids failed (`K0` about 130). Every `ptfix` replacement passed `ivcheck`.
No family needed a PERM line
(`certificates/round42_kfree_ns_perm.txt` holds only its header).

**Status.** 17 of the 18 family questions (families 0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17) have a certified grid and complete small-`K` coverage by
points that pass `ivcheck`. These are separated for every `K ≥ 2` (computed), *as lifted families*, with the same
caveats as item 1 (the grids rest on one implementation; there were no spot checks for these grids). By shape:

* every lifted family separated: shape 1 (families 5, 14, 15); shape 2 (families 0, 8); shape 3 (families 2, 11); shape 4 (families 3, 12); shape 5 (families 4, 13); shape 6 (families 6, 16); shape 7 (families 7, 17);
* some lifted families separated: shape 0 (families 1, 9, 10);
* no lifted family separated: no shape.

Family 9 (shape 0, case `K = 4`) stays open. Its grid was not certified with the seeds and box sizes tried
(0.1/32 rank 0: Newton failure at a box corner; 0.025/16 ranks 0 and 1: 51 and 36 failed boxes), although the scan
found separating regular points for it too (heuristic). A caveat for all 18: the lift is a choice. Each family
question is the natural token lift of the case's own templates. Round 41's data does not say which K-family the
coordinator intends, especially for the literal `x-11`.

**Replay of the NOSHAPE certificates.**

```
python3 experiments/round42_kfree_pmcheck.py certificates/round42_kfree_ns<i>_grid.json    # i = 0..17 except 9
python3 experiments/round42_kfree_ivcheck.py certificates/round42_kfree_ns_points.jsonl     # ALL OK (1262 lines)
python3 experiments/round42_kfree_pointcheck.py certificates/round42_kfree_ns_points.jsonl  # ALL OK (1262 lines)
```

Each `pmcheck` output starts with the family's words, which `nscollect` compared with
`certificates/round42_kfree_ns_questions.json`. The grids in `certificates/` are byte-identical to the files
`pmcheck` certified during the run (sha256 in `results/round42_kfree_noshape.txt`). The jet replay uses the
rounding fix of §1.8.

## 5. Not done this round

* The shape-7 theorem in Lean (HNN/Britton/Collins), and the Lean ports of Theorems U and S2: not started.
* An independent replay of the three grid certificates in a second arithmetic. A first attempt (plain entrywise
  mpmath intervals over a whole slanted box, first-order Krawczyk form) failed on a test box: wrapping in the
  long matrix products gave a Krawczyk ratio of 171 where the jet arithmetic gives below 1. A usable replay needs
  sub-boxes with mean-value forms, or Taylor models (lead 1). It was not published.
* SU(2,1) versions. The scans also found separating SU(2,1) points, but they were not needed.

## 6. Files

* Lean:
  * `lean/ACResearch/Round42/KFreeTrace.lean`
  * `lean/ACResearch/Round42/KFreePeriodic2.lean`
* Experiments (`experiments/round42_kfree_*.py`):
  * libraries: `aj` (affine jets), `nball` and `chart` (enclosure of `exp(S₀)`), `cert3` (Krawczyk boxes), `s3num`,
    `drive`, `scanlib`
  * scan and search: `su3scan`, `find`
  * certificate generation: `grid`, `repair`, `pointsolve`, `spot`
  * checkers: `pmcheck` (grid replay and Poincaré–Miranda), `pointcheck` (jet replay), `ivcheck` (independent
    mpmath check), `coverage`
  * NOSHAPE: `noshape8`, `nslift`, `nsscan`, `nsseed` (seed choice), `nsrun.sh` (pipeline driver), `ptfix` (replaces
    point certificates that `ivcheck` rejects), `permsearch` (GAP low-index search for small `K`), `nscollect`
    (collects certificates, coverage table)
  * `jetsample` (sampled soundness test of the jet arithmetic)
* Certificates:
  * `certificates/round42_kfree_{q8,q9,q107}_grid.json`
  * `certificates/round42_kfree_points.jsonl`
  * `certificates/round42_kfree_spot.jsonl`
  * `certificates/round42_kfree_perm.txt`
  * `certificates/round42_kfree_seeds.json`
  * NOSHAPE: `certificates/round42_kfree_ns_questions.json` (the 18 lifted family questions),
    `certificates/round42_kfree_ns<i>_grid.json` (grid of family `i`), `certificates/round42_kfree_ns_points.jsonl`,
    `certificates/round42_kfree_ns_perm.txt`
* Results:
  * `results/round42_kfree_pmcheck.txt`
  * `results/round42_kfree_pointcheck.txt`
  * `results/round42_kfree_ivcheck.txt`
  * `results/round42_kfree_spot.txt`
  * `results/round42_kfree_coverage.txt`
  * `results/round42_kfree_build.txt` (grid, repair and point-search logs)
  * `results/round42_kfree_noshape.txt` (lift check, scan, pipeline log, coverage table, replays)
  * `results/round42_kfree_jetsample.txt`
  * `results/round42_kfree_periodic2lean_compile.txt`
  * `results/round42_kfree_trace_lean_compile.txt`

## 7. Leads for Round 43

1. **Independent replay of the grid certificates.** Write an mpmath/Arb (or Lean interval) checker for the
   3 × 1024 slanted Krawczyk boxes of item 1 and the 17 NOSHAPE grids, using mean-value forms on sub-boxes. This
   would make the uniform parts fully double-checked.
2. **Finish NOSHAPE family 9 and run the SU(3) K-free pipeline on every remaining K-family question.** For family 9,
   use finer boxes (`NS_GRID='0.025 32'`) or let the grid keep only a sub-rectangle of certified boxes; then run
   `experiments/round42_kfree_nsrun.sh` on any open uniform question in the Round 38–41 tables. The pipeline is
   generic: it needs only the `(W, u, v)` token words.
3. **Lean.** Formalise the shape-7 Bass–Serre theorem. Separately, formalise the Poincaré–Miranda step of §1.2 as a
   statement about `ℝ²` (it needs a two-dimensional Brouwer-type theorem, which would have to be supplied), so that item 1 becomes "Lean modulo the
   existence of the numerical branch".
