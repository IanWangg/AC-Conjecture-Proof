# Round 43, track `kfree`: independent replay of the K-free grids; NOSHAPE family 9, shape 106 and the small-K gaps of Round 39 closed; the W = I and Poincaré–Miranda steps and the Britton step of shape 7 in Lean

No disproof is claimed. Nothing here is an elimination. Every result is a **separation** (`u` is conjugate neither
to `v` nor to `v⁻¹` in `G_K`) or a Lean formalisation of a step of one.

Notation as in Rounds 39–42: `G_K = ⟨x, y | W_K⟩`, tokens `z = x^K`, `Z = x^-K`, `t = y`, `T = y⁻¹`;
`QC W a b` = `a` is conjugate to `b` or `b⁻¹` modulo `W` (`ACResearch.Round39.CollapseIds.QC`). Qn is entry `n` of
`python3 experiments/round40_kfree_questions.py --json Q.json` (counted from 0). NOSHAPE family `i` is entry `i` of
`certificates/round42_kfree_ns_questions.json`. The method is Round 42's (§1 there): a branch of the K-free SU(3)
surface `θ ↦ (φ(θ), Y(θ))` over a rectangle, certified box by box, plus a Poincaré–Miranda argument for `K ≥ K0`,
and SU(3) point certificates for `2 ≤ K < K0`.

## Summary

| # | Result | Label |
|---|---|---|
| 1 | **Independent replay of every Round 42 grid certificate: all 8960 boxes pass, nothing to repair or withdraw.** A new checker (own code; it imports no Round 42 module) re-verifies the 20 grids (Q8, Q9, Q107 and 17 NOSHAPE families) box by box: Krawczyk (existence and uniqueness of the branch over each box), trace separations and `Re tr W > 5/2` over each box, gluing on all interior edges (exact rationals), Poincaré–Miranda face bounds and `K0` (exact rationals). Every `K0` equals Round 42's (Q8 34, Q9 33, Q107 34; NOSHAPE table §1.3). The large-`K` halves of Round 42's separations now rest on two independent implementations. | **computed** (§1). Reproduction: `experiments/round43_kfree_replay.sh`; second check: Round 42's `round42_kfree_pmcheck.py` (the original implementation). Per-box results: `results/round43_kfree_replay_perbox.jsonl.gz` |
| 2 | **NOSHAPE family 9 is separated for every `K ≥ 2`** (shape 0, case `K = 4`; `W = zTXTXtzXTTxtZxt`, `u = zTXTXtZxtZxt`, `v = zXTzXTXtXTXtzXTTxtZxtxT`). A new surface search found a far more regular seed than Round 42's. Its standard 32 × 32 grid (rectangle ±0.1) certifies `K ≥ 33` with wide margins. SU(3) point certificates cover `2 ≤ K ≤ 32`. **All 18 lifted NOSHAPE families are now separated for every `K ≥ 2`.** | **computed** (§2). Grid: `round42_kfree_pmcheck.py` and `round43_kfree_ballcheck.py` (two implementations), both "every `K ≥ 33`". Points: Round 42's jet certification and the independent `round42_kfree_ivcheck.py`, `ALL OK (31 lines)`. Coverage: `experiments/round43_kfree_coverage.py`, `COVERAGE OK` |
| 3 | **Shape 106, `C0/C1`, is separated for every `K ≥ 2`.** It is a uniform question from Round 41's NEWTEMP table that was only partly covered: "Round 39 fixed-point model for `K ≥ 6`; `K = 5` by its own certificate". (`W = zTXTXtZTxttxTxtt`, `u = tZxTxttzx`, `v = TXTXTXTZTxttz`.) The grid gives `K ≥ 32` and points give `2 ≤ K ≤ 31`. | **computed** (§2.3), with the same two checks per part; `COVERAGE OK` |
| 3b | **The 103 collapse questions that Round 39 separated only for `K ≥ K0` (local permutation models, `K0 ≤ 8`) are now covered for every `2 ≤ K < K0` as well**, so they are separated for every `K ≥ 2`. That is 353 pairs (question, `K`): 324 by SU(3) point certificates and 29 by PERM lines. The PERM lines cover all 14 shape-0 questions at `K = 2`, and degree ≤ 8 suffices. | **computed** (§2.4). Points: jet certification plus the independent `ivcheck`, `ALL OK (324 lines)`. PERM: GAP plus the coordinator checker `round36_coord_sepcheck.py`, `29 PERM OK, ALL OK`. `experiments/round43_kfree_gapcoverage.py`: `GAP COVERAGE OK`. The `K ≥ K0` part is Round 39's (computed by Lemma L; Round 39 §3.2 puts its 70 canonical-frame fixed-point separations in Lean). Shape 106 (item 3) is one of the 103 |
| 4 | **Lean: the W = I criterion** (Round 42 §1.1, previously proved only on paper). If `W ∈ SU(3)` satisfies the 8 real certificate equations `F = 0` and `Re tr W > 5/2`, then `W = 1`. Every SU(3) point and grid certificate rests on this step. | **Lean** `ACResearch.Round43.KFreeWI.W_eq_one_of_F` (also `W_eq_one_of_skew_scalar`, `cayley_hamilton_three`, `eq_one_of_cube`) |
| 5 | **Lean: the Poincaré–Miranda step and the whole large-`K` deduction**, modulo one explicitly stated topological lemma. `PoincareMiranda2` is the 2-dimensional Poincaré–Miranda theorem, which is not in Mathlib. It is a hypothesis, never an axiom. The final theorem takes exactly the certified quantities as hypotheses: continuous `φ`, `det Y = 1`, `F = 0`, `Re tr W > 5/2`, the trace separations, the face bounds and `K0 w_j ≥ 2π + hi_j − lo_j`. Its conclusion is `¬ QC` in `G_K` for every `K ≥ K0`. | **Lean** `ACResearch.Round43.KFreePM.{pm_lattice, U_lattice, kfree_sep, kfree_sep_ge}`, `ACResearch.Round43.KFreeChain.kfree_sep_F` |
| 6 | **Lean: the Britton step of the shape-7 theorem, with no hypothesis left.** It includes Britton pinches in any HNN extension, derived from Mathlib's Britton lemma. Then the case analysis of `t^j g t^-j = h` (`g, h` in the base, `A ⊓ B = ⊥`) and its specialisation to `HNN(H, w : c ↦ b)`. Then the torus-knot relation `c^K = b c^(K−1) b ⇔ (b c^(K−1))² = c^(2K−1)`, and the factorisation of the shape-7 relator. Finally, for Round 41's group `H_K = ⟨c, b \| c^K = b c^(K−1) b⟩` (a `PresentedGroup`) and every `K ≥ 2`: `⟨c⟩ ∩ ⟨b⟩ = 1`, `b` and `c` have infinite order, `c^k ↦ b^k` is an isomorphism `φ`, and so the Britton step holds in `HNN(H_K, φ)` unconditionally. The proof uses an explicit representation `H_K → ℤ × Perm(ℤ × ZMod (2K−1))`. | **Lean** `ACResearch.Round43.KFreeBritton.{britton_pinch, conj_tpow_eq_one, conj_tpow_cases, shape7_conj_cases, torus_rel_iff, W_shape7_factor, toF2_shape7}`, `ACResearch.Round43.KFreeTorus.{zpowers_inf, c_infinite_order, b_infinite_order, phi_c, shape7_conj_cases_H}` |
| 7 | Not in Lean for shape 7: the presentation isomorphisms (`G_K ≅ G' *_{⟨y²⟩} ⟨y⟩`, `G' ≅ HNN(H_K, …)`) and the amalgam conjugacy theorem (Magnus–Karrass–Solitar 4.6 / Collins). Not in Lean anywhere: `PoincareMiranda2` and the floating-point enclosures. | **open** (shape 7 is proved on paper in Round 41 §2 with two computed checks) |

## 1. Independent replay of the uniform part (computed)

### 1.1 What the checker verifies

`experiments/round43_kfree_ballcheck.py` was written from scratch this round. It reads only the certificate data:
the token words, the chart `s0`, the gauge rows `t`, the cell edges `e1`, `e2`, and per box `i, j, thc, xic, V, r`.
It imports no Round 42 module. It re-implements the system of Round 42 §1.1:

* `x ↦ A(θ) = diag(e^{iθ1}, e^{iθ2}, e^{−i(θ1+θ2)})`, `z ↦ C(φ)` of the same form, `y ↦ exp(S0) exp(Σ s_k G_k)`;
* unknowns `ξ = (φ1, φ2, s0..s7)`;
* 10 equations: the 8 coordinates of the anti-Hermitian traceless part of `W`, and the 2 gauge rows.

For each certificate it checks the following.

* **(K) Krawczyk, per box.**
  * Each cell `[e1[i], e1[i+1]] × [e2[j], e2[j+1]]` is covered by `S × S` θ-sub-boxes; the covering is checked in
    exact rationals.
  * For each sub-box, with `ξ = xic + V(θ − thc) + η` and `|η| ≤ r`, the parametric Krawczyk image
    `−C G + (I − C J)[−r, r]` must lie strictly inside `(−r, r)`.
  * `C` is the inverse of the midpoint Jacobian at the sub-box centre, so each sub-box has its own preconditioner.
  * `G` encloses `F(θ, xic + V(θ − thc))` over the sub-box by a second-order Taylor form.
  * `J` encloses `∂F/∂η` over the sub-box × `[−r, r]` by a mean-value form.
  * Conclusion: for every θ of the sub-box there is exactly one zero of `F(θ, ·)` in the slanted box, and it lies
    in the Krawczyk image.
* **(S) separation, per box.** On the whole sub-box × `[−r, r]` (first-order mean-value form):
  * `|tr u − tr v| > 0`;
  * `|tr u − conj tr v| > 0`;
  * `Re tr W > 5/2`.

  With `F = 0` this gives `W = I` (item 4, now in Lean).
* **(G) gluing.** On every interior edge, for every sub-box of one side that touches the edge, its solution
  enclosure must lie strictly inside the neighbour's slanted box.
  * The test is exact rational arithmetic at the end points of each edge piece; it is affine in θ.
  * Uniqueness then glues the local solutions into one continuous branch over the rectangle.
  * Boxes next to a failing edge are re-checked with a finer sub-division. In the replay every grid passed gluing in
    pass 1. The shape-106 grid of §2.3 needed one refinement pass.
* **(PM) face bounds and `K0`.**
  * The face ranges `lo_j`, `hi_j` of `φ_j` are computed in exact rationals from the Krawczyk images.
  * `K0 = max_j ⌈(2π + hi_j − lo_j)/w_j⌉`, with a rational upper bound of `2π`.

The sub-division is `S = 3` for every box. A box that fails at `S = 3` is retried with `S = 4, 6, 8`.

### 1.2 Arithmetic (own implementation, different from Round 42's)

Round 42 used first-order rectangular jets (`round42_kfree_aj.py`). The new checker uses **midpoint–radius ball
arithmetic for 3 × 3 complex matrices**, with spectral-norm radii and second-order jets (value, first and second
partial derivatives in the 12 box variables). The rounding rules:

* Every word factor is exactly unitary. Value products use `‖B‖ = 1` and `‖M_A‖ ≤ 1 + ρ_A`.
* A 3 × 3 complex product in IEEE double satisfies `|fl(AB) − AB| ≤ GD |A||B|` entrywise, with
  `GD = 1e-15 ≥ √2 γ5` (Higham, *Accuracy and Stability of Numerical Algorithms*, Lemma 3.5 and Thm 3.4).
* Real dot products of length ≤ 11 use `4e-15 ≥ γ12`.
* Every computed radius is multiplied by `1 + 1e-12`.
* `e^{ic}` at float centres comes from mpmath at 100 bits (error ≤ 3e-16).
* The chart `Y0 = exp(S0)` uses mpmath interval arithmetic (`mpmath.iv`, 200 bits) with the series tail. Its
  enclosure radius is 7.7e-16 for every grid.
* `exp(S(s))` is a jet series with explicit tail bounds for the value and the first and second derivatives.
* Gluing, face ranges and `K0` use exact rational arithmetic (`fractions.Fraction`) on the float data.

A first version with first-order ball jets was too coarse: Krawczyk ratios were 2.6–3.9 on Q8 even at `S = 8`.
The second-order version is the one used.

### 1.3 Results (box by box)

Command: `nice -n 10 bash -c 'ulimit -v 3000000; experiments/round43_kfree_replay.sh REPO OUT 3'`. It took 16 min in
total on the shared machine.

* Full logs: `results/round43_kfree_replay.txt`.
* One line per box: `results/round43_kfree_replay_perbox.jsonl.gz`. Each line gives the grid, `i`, `j`, the
  sub-division, the Krawczyk ratio, both trace-separation lower bounds and the lower bound of `Re tr W`. There are
  8960 lines, 0 failing; the worst Krawczyk ratio is 0.995881.

| grid | boxes verified | sub-divisions used | worst Krawczyk ratio | min trace sep. | min Re tr W | worst gluing | K0 (R43) | K0 (R42) |
|---|---|---|---|---|---|---|---|---|
| Q8 | 1024/1024 | S=3: 1024 | 0.6874 | 1.1124 | 2.995159 | 0.796939 | 34 | 34 |
| Q9 | 1024/1024 | S=3: 1024 | 0.7946 | 0.4970 | 2.993594 | 0.925872 | 33 | 33 |
| Q107 | 1024/1024 | S=3: 1023, S=4: 1 | 0.9839 | 0.9928 | 2.983453 | 0.926055 | 34 | 34 |
| ns0 | 1024/1024 | S=3: 1024 | 0.7942 | 0.8931 | 2.991156 | 0.977912 | 35 | 35 |
| ns1 | 256/256 | S=3: 196, S=4: 58, S=6: 2 | 0.9959 | 0.4017 | 2.993182 | 0.992004 | 129 | 129 |
| ns2 | 256/256 | S=3: 255, S=4: 1 | 0.9844 | 0.4934 | 2.985645 | 0.920102 | 67 | 67 |
| ns3 | 256/256 | S=3: 256 | 0.6878 | 0.8371 | 2.996669 | 0.852195 | 66 | 66 |
| ns4 | 256/256 | S=3: 256 | 0.9279 | 1.6937 | 2.994164 | 0.997251 | 128 | 128 |
| ns5 | 256/256 | S=3: 256 | 0.3184 | 0.9665 | 2.997430 | 0.346150 | 64 | 64 |
| ns6 | 256/256 | S=3: 256 | 0.7634 | 0.4029 | 2.995802 | 0.717806 | 66 | 66 |
| ns7 | 256/256 | S=3: 256 | 0.8110 | 1.0928 | 2.996016 | 0.897632 | 65 | 65 |
| ns8 | 1024/1024 | S=3: 1024 | 0.5732 | 1.2494 | 2.995634 | 0.567518 | 33 | 33 |
| ns10 | 256/256 | S=3: 256 | 0.2723 | 0.8292 | 2.998792 | 0.363766 | 64 | 64 |
| ns11 | 256/256 | S=3: 217, S=4: 39 | 0.9418 | 0.4607 | 2.988195 | 0.962516 | 66 | 66 |
| ns12 | 256/256 | S=3: 256 | 0.7415 | 2.1440 | 2.992118 | 0.980499 | 65 | 65 |
| ns13 | 256/256 | S=3: 256 | 0.7249 | 0.4756 | 2.991080 | 0.978077 | 64 | 64 |
| ns14 | 256/256 | S=3: 256 | 0.4702 | 2.0870 | 2.998162 | 0.479583 | 128 | 128 |
| ns15 | 256/256 | S=3: 256 | 0.4930 | 0.2962 | 2.998594 | 0.492857 | 128 | 128 |
| ns16 | 256/256 | S=3: 256 | 0.3966 | 1.0116 | 2.998387 | 0.407897 | 64 | 64 |
| ns17 | 256/256 | S=3: 256 | 0.5682 | 0.2647 | 2.996504 | 0.607396 | 64 | 64 |

Notes on the table:

* Every certificate's words `(W, u, v)` and question index were compared with the question lists: `Q.json`
  entries 8, 9, 107 and `round42_kfree_ns_questions.json` entries 0–8 and 10–17. All match.
* Two values are close to 1: the ns1 Krawczyk ratio 0.9959 and the ns4 gluing ratio 0.997251. Both are rigorous
  upper bounds below 1, and the gluing values are exact rational comparisons.
* Our face ranges agree with Round 42's to about 1e-4, and are slightly tighter. For Q8: `φ1 ∈ [1.739886, 2.114700]`
  and `φ2 ∈ [−1.065035, −0.903938]` here, against Round 42's `[1.739825, 2.114775]` and `[−1.065060, −0.903915]`.

### 1.4 Tests of the checker

* **Sampled soundness test** (`experiments/round43_kfree_ballsample.py`; `results/round43_kfree_ballsample.txt`).
  * Setup: 3 random boxes in each of 6 grids (Q8, Q107, ns1, ns4, the new ns9 and s106), `S = 2`, 2 points per
    sub-box, 144 points in all.
  * Compared at each point, against a direct 40-digit mpmath evaluation: `g(θ)`; `∂F/∂η` (by central differences
    with step `1e-18`); `tr u`, `tr v`, `tr W`.
  * Result: all values lie inside the checker's enclosures. The worst `|exact − mid|/radius` is 0.90 for `G`, 0.47
    for `J` and 0.44 for the traces, so the enclosures are tight but valid.
  * This tests the implementation; it is not a proof.
* **Regression.** After the replay, an option `--rect` (certify a sub-rectangle of cells) was added to the checker.
  The extended checker gives output identical to the replay on ns5 (timing lines excluded). `--rect` itself was
  exercised on half of ns5: 128 boxes verified, `K0 = 127`. It was not used for any claim.

### 1.5 What the replay does and does not establish

* It replaces "one implementation" by "two independent implementations" for the large-`K` parts:
  * Q8 (`K ≥ 34`), Q9 (`K ≥ 33`), Q107 (`K ≥ 34`);
  * the 17 NOSHAPE families (`K ≥ K0` as in the table).

  Round 42 had already double-checked the small-`K` parts: jet arithmetic plus `round42_kfree_ivcheck.py`, and
  PERM lines at `K = 2`.
* The replay does **not** test the assumptions the two implementations share:
  * the a-priori floating-point error model (IEEE double, round to nearest, numpy's 3 × 3 products);
  * mpmath's elementary functions;
  * `PoincareMiranda2`.

  The W = I criterion, the trace obstruction and the deduction from the certified quantities are in Lean (items 4
  and 5, and Round 42's `KFreeTrace`).

## 2. NOSHAPE family 9, shape 106 and the small-`K` gaps of Round 39 (computed)

### 2.1 Why Round 42 failed on family 9

Round 42 took its seeds from `round42_kfree_find.py` (150 starts, RNG seed 109).

* Rank 0 failed: a Newton failure at the 0.1/32 setting, and 51 failed boxes at 0.025/16.
* Rank 1 had `smin = 0.295` and `|V| = 2.69`. Its 0.025/16 grid failed in one corner, with contraction ≈ 41 and
  `‖I − CJ‖ ≈ 1`. Our reading (heuristic) is that a fold of the surface lies nearby.

The failure lay in the seeds, not in the method: §2.2 certifies the family with the same tools and a better seed.

### 2.2 Family 9: new seed, grid, points

1. **Surface search.** `python3 experiments/round42_kfree_find.py nsQ.json 9 300 909 found.npy` (300 starts, RNG
   seed 909) found 39 surface points. Ranked by `nsseed`, the best has `dmin = 0.810`, `smin = 0.954`,
   `|V| = 0.43`, at `θ0 = (−1.32279, 2.82653)`. It is saved as `certificates/round43_kfree_ns9_seed.json`.
2. **Grid.** `round42_kfree_grid.py nsQ.json 9 SEED 0.1 32` produced rectangle `θ0 ± 0.1` with 32 × 32 boxes and 0
   failures. `round42_kfree_repair.py` changed nothing. The certificate is `certificates/round43_kfree_ns9_grid.json`.
   * Round 42's checker `round42_kfree_pmcheck.py`: 1024 boxes, 0 failed, min trace separation 0.6866, gluing
     0.6876, `K0 = 33`, "CERTIFIED: for every K ≥ 33".
   * The Round 43 checker: 1024/1024 boxes at `S = 3`, worst Krawczyk ratio 0.3137, min trace separation 0.6867,
     `min Re tr W` 2.998754, gluing 0.415060 (pass 1). Faces: `φ1 ∈ [−1.586130, −1.446483]`,
     `φ2 ∈ [0.980333, 1.060458]`. Widths 0.2 give `K0 = 33` (`K01 = 33`, `K02 = 32`). Verdict: "INDEPENDENTLY
     VERIFIED: for every K ≥ 33". Per-box results: `results/round43_kfree_ns9_perbox.jsonl.gz`.
3. **Small `K`.** `round42_kfree_pointsolve.py nsQ.json 9 2,…,32 200` found and certified an SU(3) point for every
   `K = 2, …, 32`, with no `NOT FOUND`. The independent mpmath interval checker `round42_kfree_ivcheck.py` reports
   `ALL OK (31 lines)`. The points are in `certificates/round43_kfree_ns9_points.jsonl`.
4. **Coverage.** `experiments/round43_kfree_coverage.py` checks four things:
   * the words of the grid and of every point match family 9;
   * the points cover exactly `K = 2, …, K0 − 1`;
   * ivcheck has an OK line for each of these `K` and no FAIL;
   * both grid checkers state the same `K0`.

   It prints `COVERAGE OK`.

Logs: `results/round43_kfree_ns9.txt`. In the Round 42 tools' output there, "Q9" means entry 9 of the NOSHAPE file.

**Conclusion (computed):** family 9 is separated for every `K ≥ 2`. With Round 42, **all 18 lifted NOSHAPE families
are separated for every `K ≥ 2`.** The case of family 9 is `K = 4`, and it is covered by a point certificate.

### 2.3 Shape 106, `C0/C1`

The question comes from Round 41's NEWTEMP table:

* status there: "Round 39 fixed-point model for `K ≥ 6`; at `K = 5`, its own certificate";
* `K = 2, 3, 4` were not covered by any uniform argument;
* it is not among the 120 questions of Q.json.

The data are built from `results/round39_collapse_ids.json` (shape 106, roots `T0` of `C0` and `T1` of `C1`) and
stored in `certificates/round43_kfree_s106_question.json`:

* `W = zTXTXtZTxttxTxtt`, i.e. `x^K y⁻¹ x⁻¹ y⁻¹ x⁻¹ y x^-K y⁻¹ x y² x y⁻¹ x y²`;
* `u = tZxTxttzx`;
* `v = TXTXTXTZTxttz`.

The same pipeline was run.

1. **Surface search.** 300 starts, RNG seed 1060. The rank-0 seed has `dmin = 1.302`, `smin = 0.706`, `|V| = 0.82`.
2. **Grid.** 0.1/32 with 0 failures. Repair enlarged 11 radii. The certificate is
   `certificates/round43_kfree_s106_grid.json`.
   * pmcheck: 1024 boxes, 0 failed, min trace separation 1.0905, gluing 0.9985, "CERTIFIED: for every K ≥ 32".
   * Round 43 checker: 1024/1024 boxes (`S = 3`: 978, `S = 4`: 46), worst Krawczyk ratio 0.9840, min trace
     separation 1.0883. Gluing pass 1 had 8 edges at ratios 1.003–1.021. After re-checking 11 boxes with a finer
     sub-division, pass 2 has worst ratio 0.999239 and 0 failing edges. `K0 = 32`, "INDEPENDENTLY VERIFIED: for
     every K ≥ 32".
3. **Small `K`.** Points for `K = 2, …, 31` (`certificates/round43_kfree_s106_points.jsonl`). ivcheck reports
   `ALL OK (30 lines)`; coverage reports `COVERAGE OK`.

Logs: `results/round43_kfree_s106.txt`.

**Conclusion (computed):** shape 106 `C0/C1` is separated for every `K ≥ 2`. The Round 39 model independently covers
`K ≥ 6`.

Both new results rest on the same shared assumptions as §1.5. Round 42 listed family 9 as the only open uniform
question of the collapse tables. §2.2, §2.3 and §2.4 close family 9, shape 106 and the small-`K` gaps of Round 39's
model separations. We know of no open uniform question left in the kfree collapse tables of Rounds 38–42. This is a
statement about the tables, not a new search, and we did not re-audit the `K` ranges of Round 40's results on the
120 questions. Two kinds of item carry no uniform question: the 34 NEWTEMP cases without a template, and the
single-`K` NOSHAPE shapes.

### 2.4 The small-`K` gaps of Round 39's 103 model separations

`results/round39_collapse_models.txt` lists 103 questions with "SEP … K ≥ K0": local permutation models that
separate for every `K ≥ K0`, where `K0 ∈ {4, …, 8}`. The values `2 ≤ K < K0` were not covered uniformly; shape 106
of §2.3 is one of these questions. The questions are built exactly as in `experiments/round40_kfree_questions.py`:
`W` from `results/round39_collapse_ids.json`, and `u`, `v` the component roots. They are stored in
`certificates/round43_kfree_r39gaps_questions.json`.

The pipeline:

1. `round42_kfree_pointsolve.py` (200 starts) for every `K = 2, …, K0 − 1`. It certified 324 of the 353 pairs.
   * `round42_kfree_ivcheck.py` first rejected 2 points (entry 91, `K = 2, 5`). `round42_kfree_ptfix.py` replaced
     them.
   * The final ivcheck run reports `ALL OK (324 lines)`.
2. For the 29 pairs without an SU(3) point, `round42_kfree_permsearch.py` + GAP (`LowIndexSubgroupsFpGroup`, index
   ≤ 8) found a transitive permutation quotient separating `u` from `v^{±1}` in every case. The pairs are:
   * shape 0, all 14 questions at `K = 2`, and 3 of them at `K = 3`;
   * shapes 4, 46, 77, 78, 114 at `K = 2`;
   * shape 206 `C0/C1` at `K = 2, …, 5`.

   The coordinator checker `experiments/round36_coord_sepcheck.py` reports `29 PERM OK, ALL OK`.
3. `experiments/round43_kfree_gapcoverage.py` checks every pair (question, `K`) with `2 ≤ K < K0`. A pair counts as
   covered when either
   * a point certificate with the question's words has an ivcheck OK line, or
   * a PERM line carries the question's token words expanded at that `K`.

   Result: 353 pairs, 324 points, 29 PERM, 0 missing, `GAP COVERAGE OK`. This was run on the repository copies.

Files: `certificates/round43_kfree_r39gaps_{questions.json, points.jsonl, perm.txt}` and
`results/round43_kfree_r39gaps.txt`, which has a per-question table and all logs.

**Conclusion (computed):** with Round 39's models for `K ≥ K0`, these 103 questions are separated for every `K ≥ 2`.
Round 39's models are computed, by Lemma L symbolic, and 70 of them are in Lean (`Round39.CollapseModels`). In
particular shape 0's questions now hold at `K = 2` too. Round 38 had stated them for `K ≥ 3`.

## 3. Lean

### 3.1 The W = I criterion (`lean/ACResearch/Round43/KFreeWI.lean`)

* `W_eq_one_of_F`. Suppose `W*W = 1` and `det W = 1`. Suppose the entries `(0,1)`, `(0,2)`, `(1,2)` of `W − W*` vanish
  and `Im W₀₀ = Im W₁₁ = Im W₂₂`; together these are the 8 real equations `F = 0` of the certificates. Suppose
  `Re tr W > 5/2`. Then `W = 1`.
* The proof uses no spectral theory.
  * `F = 0` gives `W − W* = γ·1` with `Re γ = 0`. Unitarity then gives `W² = γW + 1`.
  * Cayley–Hamilton for 3 × 3 (`cayley_hamilton_three`, checked entrywise) gives `a·W + b·1 = 0` with
    `b = γ − tr W − 1`.
  * If `a = 0`, then `Re tr W = −1`, a contradiction.
  * Otherwise `W = ω·1` with `ω³ = 1` and `Re ω > 5/6`, so `ω = 1` (`eq_one_of_cube`).

### 3.2 The Poincaré–Miranda step (`KFreePM.lean`) and the chained theorem (`KFreeChain.lean`)

* `PoincareMiranda2 : Prop` is the explicitly stated topological lemma. Take a continuous `f` on a closed
  rectangle with `f₁ ≤ 0` on the left face, `f₁ ≥ 0` on the right face, `f₂ ≤ 0` on the bottom face and `f₂ ≥ 0` on
  the top face. Then `f` has a zero.
  * It is equivalent to Brouwer's fixed point theorem in dimension 2.
  * Mathlib has neither it nor Brouwer's theorem.
  * It enters only as a hypothesis `hPM`.
* `pm_lattice` (Round 42 §1.2). Suppose `φ` is continuous on `[a₁,b₁] × [a₂,b₂]` and `lo_j`/`hi_j` bound `φ_j` on
  the faces. If `2π + hi_j − lo_j ≤ K (b_j − a_j)`, then `Kθ − φ(θ) ∈ 2πℤ²` for some θ in the rectangle. The
  supporting lemma is `exists_int_window`.
* `U_lattice`: then `diag(e^{iφ}) = diag(e^{iθ})^K`.
* `lift_toF2` connects token evaluation to Round 38's `toF2`.
* `kfree_sep` and `kfree_sep_ge`: from `W = 1`, the trace separations and the face bounds, conclude
  `¬ QC (toF2 K W) (toF2 K u) (toF2 K v)` for every `K ≥ K0`. The proof goes through Round 42's
  `KFreeTrace.not_QC_tokens`.
* `KFreeChain.kfree_sep_F` replaces the hypothesis `W = 1` by what the certificates actually check: `det Y = 1`,
  `F = 0` and `Re tr W > 5/2` (`Fzero`), via `KFreeWI`. It also uses `det_U` and `det_ev`.

The remaining inputs of a large-`K` separation are therefore:

* `PoincareMiranda2`;
* the pointwise enclosed facts that §1 checks: a continuous branch `φ`, `Y ∈ SU(3)`, `F = 0`, `Re tr W > 5/2` and
  the two trace separations;
* the face bounds.

### 3.3 The Britton core of the shape-7 theorem (`KFreeBritton.lean`)

Round 41 §2 sets up the following.

* `W = x^K b⁻¹ x^(1−K) b⁻¹` with `w = y²` and `b = w⁻¹xw`.
* `G_K = G' *_{⟨w⟩ = ⟨y²⟩} ⟨y⟩`.
* `G' = HNN(H, w : c ↦ b)` with `H = ⟨c, b | c^K = b c^(K−1) b⟩ ≅ ⟨s, c | s² = c^(2K−1)⟩` (`s = b c^(K−1)`).
* The conjugacy criterion needs, for `g, h ∈ H` with `h = w^j g w^-j` in `G'`: only `j = 0` is possible, or
  `j = ±1` with `g ∈ ⟨c⟩` (resp. `⟨b⟩`).

The Lean theorems:

* `britton_pinch` holds in any `HNNExtension G A B φ`, for `u = ±1` and `n ≥ 0`. If `T^(n+1) g T^-(n+1) ∈ of.range`
  with `T = t^u`, then `g ∈ A` (for `u = 1`) or `g ∈ B` (for `u = −1`). Proof: otherwise `(u,1)^n (u,g) (−u,1)^(n+1)`
  is a Mathlib `ReducedWord`, and `HNNExtension.ReducedWord.toList_eq_nil_of_mem_of_range` (Britton's lemma) says
  its list is empty.
* `conj_tpow_eq_one`: if `A ⊓ B = ⊥` and `T^(n+2) g T^-(n+2) ∈ of.range`, then `g = 1`.
* `conj_tpow_cases`: if `A ⊓ B = ⊥` and `t^j g t^-j = h` with `g, h ∈ G`, then exactly one of these holds:
  * `j = 0` and `h = g`;
  * `g = h = 1`;
  * `j = 1`, `g ∈ A` and `h = φ g`;
  * `j = −1`, `g ∈ B` and `h = φ⁻¹ g`.
* `shape7_conj_cases` is the case `A = ⟨c⟩`, `B = ⟨b⟩`, `φ c = b`, in Mathlib's convention (stable letter `t = w⁻¹`).
  The cases become: `j = 0`, `h = g`; or `g = h = 1`; or `j = 1`, `g = c^k`, `h = b^k`; or `j = −1`, `g = b^k`,
  `h = c^k`. This is the Britton step of Round 41's criterion.
* `torus_rel_iff`: in any group, `c^K = b c^(K−1) b ⇔ (b c^(K−1))² = c^(2K−1)`.
* `W_shape7_factor` (any group) and `toF2_shape7` (the token relator `zTTXttZxTTXtt`): the relator equals
  `x^K b⁻¹ x^(1−K) b⁻¹` with `b = y⁻² x y²`.

### 3.4 `⟨c⟩ ∩ ⟨b⟩ = 1` in `H_K`, and the unconditional Britton step (`KFreeTorus.lean`)

`H K` is the `PresentedGroup` on generators `c`, `b` with the single relator `c^K (b c^(K−1) b)⁻¹`, that is,
Round 41's `H_K`. `torus_rel` checks that the relation holds in `H K`. Round 41 §2 item 4 needs two facts:
`⟨b⟩ ∩ ⟨c⟩ = 1`, and `b`, `c` have infinite order. On paper they come from `H → (ℤ/2 * ℤ/(2K−1)) × ℤ`. The Lean
proof avoids free-product normal forms and uses one explicit representation `rho : H_K → ℤ × Perm X`, where
`X = ℤ × ZMod (2K−1)`:

* on `ℤ`: `c ↦ 2`, `b ↦ 1`;
* on `X`: `c ↦ γ : (k, r) ↦ (k, r + 1)` and `b ↦ β = σ γ^-(K−1)`. Here `σ` is the involution that exchanges
  `(k, K)` and `(k + 1, 0)`; it is well defined because `K ≢ 0 (mod 2K−1)` for `K ≥ 2`.
* The relation holds: `β γ^(K−1) β = σ² γ^-(K−1) = γ^-(K−1) = γ^K`, since `γ^(2K−1) = 1` (`bet_rel`).
* `β (k, 0) = (k + 1, 0)`, so `β^n (0, 0) = (n, 0)` (`bet_pow_apply`).

The results:

* `zpowers_inf`: `zpowers c ⊓ zpowers b = ⊥` for every `K ≥ 2`. If `b^p = c^q`, the `ℤ` part gives `p = 2q`.
  Evaluating `β^(2q) = γ^q` at `(0, 0)` gives `2q = 0`.
* `c_infinite_order`, `b_infinite_order`, and the injectivity of `k ↦ c^k`, `k ↦ b^k` (`inj_c`, `inj_b`).
* `phi`: the isomorphism `zpowers c ≃* zpowers b`, `c^k ↦ b^k`, with `phi_c`: `φ c = b`.
* `shape7_conj_cases_H`: `KFreeBritton.shape7_conj_cases` in `HNNExtension (H K) (zpowers c) (zpowers b) phi`,
  for every `K ≥ 2`, with no hypothesis. This is item 4 of Round 41's criterion, in Mathlib's convention
  (`t = w⁻¹`, `t c t⁻¹ = b`). If `t^j g t^-j = h` with `g, h ∈ H_K`, then one of these holds:
  * `j = 0` and `h = g`;
  * `g = h = 1`;
  * `j = 1`, `g = c^k` and `h = b^k`;
  * `j = −1`, `g = b^k` and `h = c^k`.

Every theorem in the five files uses at most the axioms `[propext, Classical.choice, Quot.sound]`. There is no
`sorry` and no `native_decide` (`results/round43_kfree_lean_compile.txt`).

### 3.5 What is missing for a Lean proof of shape 7

1. The presentation isomorphisms `G_K ≅ G' *_{⟨y²⟩} ⟨y⟩` and `G' ≅ HNN(H_K, w : c ↦ b)`. These need Tietze moves.
   Mathlib has `PresentedGroup`, `Monoid.PushoutI` and `HNNExtension`, but no Tietze-move library.
2. The conjugacy theorem for amalgamated products (Magnus–Karrass–Solitar Thm 4.6 / Collins). Mathlib's
   `Monoid.PushoutI` has normal forms but not this theorem.
3. The normal-form computation for the 37 questions (`experiments/round41_kfree_s7bs.py`).

## 4. Reproduction

* **Replay:** `nice -n 10 bash -c 'ulimit -v 3000000; experiments/round43_kfree_replay.sh /path/to/repo OUT 3'`, then
  read `OUT/replay_summary.txt`. For one grid:
  `python3 experiments/round43_kfree_ballcheck.py certificates/round42_kfree_q8_grid.json --sub 3 --retry 4,6,8 --perbox OUT.jsonl`.
* **Family 9 / shape 106**, with `T = ns9` or `T = s106`:
  1. `python3 experiments/round42_kfree_pmcheck.py certificates/round43_kfree_T_grid.json > pm.txt`
  2. `python3 experiments/round43_kfree_ballcheck.py certificates/round43_kfree_T_grid.json --sub 3 --retry 4,6,8 > bc.txt`
  3. `python3 experiments/round42_kfree_ivcheck.py certificates/round43_kfree_T_points.jsonl > iv.txt`
  4. `python3 experiments/round43_kfree_coverage.py QFILE QI certificates/round43_kfree_T_grid.json certificates/round43_kfree_T_points.jsonl iv.txt pm.txt bc.txt`

  Here `QFILE QI` is `certificates/round42_kfree_ns_questions.json 9` for ns9, or
  `certificates/round43_kfree_s106_question.json 0` for s106. All four steps were re-run on the repository copies of
  the certificates; see §6.
* **Round 39 gaps:**
  1. `python3 experiments/round42_kfree_ivcheck.py certificates/round43_kfree_r39gaps_points.jsonl > iv.txt`
  2. `python3 experiments/round36_coord_sepcheck.py certificates/round43_kfree_r39gaps_perm.txt > sep.txt`
  3. `python3 experiments/round43_kfree_gapcoverage.py certificates/round43_kfree_r39gaps_questions.json certificates/round43_kfree_r39gaps_points.jsonl iv.txt certificates/round43_kfree_r39gaps_perm.txt sep.txt`
* **Sampled test:** `python3 experiments/round43_kfree_ballsample.py CERT.json 3 2 SEED`.
* **Lean:**
  1. `cd lean; lake build ACResearch.Round42.KFreeTrace ACResearch.Round43.KFreePM ACResearch.Round43.KFreeWI ACResearch.Round43.KFreeBritton`
  2. `lake env lean ACResearch/Round43/X.lean` for `X` in `KFreePM`, `KFreeBritton`, `KFreeWI`, `KFreeChain`,
     `KFreeTorus`.

## 5. Files

* `research/round-43-kfree.md` (this report).
* `experiments/round43_kfree_ballcheck.py`: the independent checker.
* `experiments/round43_kfree_replay.sh`: the replay driver.
* `experiments/round43_kfree_ballsample.py`: the sampled soundness test.
* `experiments/round43_kfree_coverage.py`: the coverage check.
* `experiments/round43_kfree_gapcoverage.py`: the Round 39 gap coverage check.
* `results/round43_kfree_replay.txt`, `results/round43_kfree_replay_perbox.jsonl.gz` (8960 lines).
* `results/round43_kfree_ballsample.txt`.
* `results/round43_kfree_ns9.txt`, `results/round43_kfree_ns9_perbox.jsonl.gz`.
* `results/round43_kfree_s106.txt`, `results/round43_kfree_s106_perbox.jsonl.gz`.
* `results/round43_kfree_r39gaps.txt`.
* `results/round43_kfree_lean_compile.txt`, `results/round43_kfree_finalcheck.txt`.
* `certificates/round43_kfree_ns9_{grid.json, points.jsonl, seed.json}`.
* `certificates/round43_kfree_s106_{grid.json, points.jsonl, seed.json, question.json}`.
* `certificates/round43_kfree_r39gaps_{questions.json, points.jsonl, perm.txt}`.
* `lean/ACResearch/Round43/{KFreePM, KFreeBritton, KFreeWI, KFreeChain, KFreeTorus}.lean`.

## 6. Final re-verification of the committed certificates

All four steps of §4 were re-run on the repository copies of the family-9 and shape-106 certificates
(`results/round43_kfree_finalcheck.txt`):

| question | pmcheck (Round 42) | ballcheck (Round 43) | ivcheck (points) | coverage |
|---|---|---|---|---|
| family 9 | CERTIFIED, `K ≥ 33` | INDEPENDENTLY VERIFIED, `K ≥ 33` (1024/1024, worst ratio 0.3137, gluing pass 1) | ALL OK (31 lines, `K = 2..32`) | COVERAGE OK |
| shape 106 `C0/C1` | CERTIFIED, `K ≥ 32` | INDEPENDENTLY VERIFIED, `K ≥ 32` (1024/1024, worst ratio 0.9840, gluing pass 2) | ALL OK (30 lines, `K = 2..31`) | COVERAGE OK |

## 7. Leads for Round 44

1. **Make the K-free separations Lean-complete apart from computation.** Prove `PoincareMiranda2`, for example by a
   winding-number or Sperner argument in dimension 2; Mathlib has no Brouwer theorem. Then only the enclosures
   remain outside Lean.
2. **Shape 7 in Lean.** On top of `KFreeBritton` and `KFreeTorus` (the Britton step in `HNN(H_K, c ↦ b)` is now
   unconditional), two pieces are missing:
   * Tietze isomorphisms for `G_K ≅ G' *_{⟨y²⟩} ⟨y⟩` and `G' ≅ HNN(H_K, …)`;
   * the length-2 case of the amalgam conjugacy theorem.
3. **A third, library-rounded implementation of the enclosures**, for example Arb via python-flint, if it can be
   installed. It would remove the shared a-priori floating-point model of §1.5. The SU(3) K-free pipeline could
   also go to other tracks' uniform-in-parameter questions where no finite quotient works, such as Round 42's
   Conjecture MC on `W_t`; there a representation with `ρ(x)` of infinite order is the natural tool.
