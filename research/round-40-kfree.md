# Round 40, track `kfree`: the remaining collapse questions by K-free SL(2) curves and exact sub-families, and Theorem S1 in Lean

No disproof is claimed. No elimination is claimed. Nothing here shows that Ŝ is finite.

In short:

* Theorem S1 (both shape-1 questions, every `K ≥ 2`) and question Q54 (shape 261, every `K ≥ 2`) are now in Lean.
* 115 of the 120 remaining questions are separated for every `K ≥ 2`:
  * 79 by certified real arcs (9 of them also need one `PERM` line);
  * 36 by exact algebra on two degenerate sub-families (8 of them also need one `PERM` line).
* Q76 is separated for every `K ≥ 3`.
* Q8, Q9, Q85, Q107 are SL(2)-blind.
* Question 3 has no elimination candidate.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Theorem S1 in Lean, both shape-1 questions.** `KFreeS1.S1_sep (K) (hK : 2 ≤ K) : ¬ QC (toF2 K s1_W) (toF2 K s1_T0) (toF2 K s1_T2)` and `KFreeS1C2.S1_sep_C1C2 (K) (hK : 2 ≤ K) : ¬ QC (toF2 K s1_W) (toF2 K s1_T2) (toF2 K s1_T24)`: in `G_K` (shape 1), `C0 ≁ C1^{±1}` and `C1 ≁ C2^{±1}` for every `K ≥ 2`. These are the two shape-1 questions; `C0`/`C2` is not separated by this family (`tr C2 = tr C0` on it). With `S1_sep_of_QC`, `S1_sep_C1C2_of_QC` and Round 39's Lean memberships this covers all shape-1 cases of both questions for every `K ≥ 2`. Every step is in Lean, the analytic step included (`ν = exp(iπK/(2K−1))`, explicit cosine bounds). Both files compile with 0 errors and 0 warnings; no `sorry`, no `native_decide`; axioms of all four theorems: `propext, Classical.choice, Quot.sound`. | Lean (`KFreeS1.S1_sep`, `S1_sep_of_QC`, `KFreeS1C2.S1_sep_C1C2`, `S1_sep_C1C2_of_QC`) |
| 2 | **Question 1, tally: 115 of the 120 questions are separated for every `K ≥ 2`** (218 of 225 cases). 70 by a certified real arc (row 3); 9 by a certified arc plus one `PERM` line at the single `K` the arc leaves open; 28 by exact algebra (27 of shape 7, row 4, and Q54, row 5); 8 of shape 7 by exact algebra plus one `PERM` line at a single `K`. **Not closed:** the 4 SL(2)-blind questions Q8 (shape 77), Q9 (shape 78), Q85 (shape 7), Q107 (shape 66), and Q76 (shape 7 `C3/C4`) at `K = 2` only (closed for every `K ≥ 3`; no quotient of index ≤ 14 separates it at `K = 2`). Table in §1.5. | per row 3–5; `PERM` lines: computed (coordinator checker `ALL OK`) |
| 3 | **Rigorous arc certification** (79 questions: 70 for every `K ≥ 2`, 9 for every `K ≥ 2` but one). A parametric Krawczyk test on slanted boxes, in rigorous affine arithmetic, along a short sub-arc gives a continuous branch with `tr u ≠ tr v`; the IVT on `Kθ − φ(θ)` covers every `K ≥ K₀` (`K₀` from 8 to 131); each `K < K₀` is covered by a crossing on the same piece or by an mpmath interval Krawczyk solve at `φ = Kθ`. Second checks: the certificate file is replayed alone, boxes, gluing, `K₀`, crossings and K-mode solves (`round40_kfree_replay.py --kmode`: 79/79 OK), and `K₀, K₀+1, K₀+2` are re-certified by the independent K-mode code. | computed (`results/round40_kfree_cert.txt`, `certificates/round40_kfree_arcs.jsonl.gz`, `results/round40_kfree_replay.txt`) |
| 4 | **Shape 7 (37 questions) on the S1 sub-family.** With `C = diag(ν, ν⁻¹)`, `A = −C²`, `ν^{2K−1} = (−1)^K` (so `A^K = C`) and `P = B⁻²A⁻¹B²`, the shape-7 relator becomes `W = −(CP)²`, so `W = I ⟺ tr(CB⁻²C⁻²B²) = 0`: **one** equation in `B`. On the real locus this is a 2-dimensional component (`φ = θ/2 + π/2`), which is why all 36 arc attempts failed (singular Jacobian). A resultant in `b₁` and a cyclotomic divisibility test give: 27 questions separated for every `K ≥ 2`; 9 for every `K ≥ 2` except one `K` (then closed by `PERM`, except Q76 at `K = 2`); Q85 has `tr u ≡ tr v` on the family. | proved (exact computer algebra, `experiments/round40_kfree_s7.py`); second check: computed, floating point, `K ≤ 40` (`round40_kfree_s7check.py`) — `results/round40_kfree_s7.txt` |
| 5 | **Q54 (shape 261) for every `K ≥ 2`.** With `c = e^{3πi/4}`, `C = diag(c, c̄)`, `T = ((1+i)/2, 1; −1/2, (1−i)/2)`, the relator holds for **every** `A = diag(a, a⁻¹)`, and `tr u − tr v = −2i(a−1)(a+1)/a`. Take `a^K = c`; then `a ≠ ±1`. (This one-parameter family with `(φ, b)` constant also defeats the arc test.) | **Lean** (`KFreeQ54.Q54_sep`, `Q54_sep_of_QC`; axioms `propext, Classical.choice, Quot.sound`); also exact sympy and a floating-point check, `K ≤ 40` (`results/round40_kfree_q54.txt`) |
| 6 | **Numerical K-free scan of all 120 questions** (63 framed, 57 unframed): 100 have a numerical separating crossing for every `K ∈ [2, 60]`, 16 miss one or two small `K`, 4 have `tr u = tr v` on every real arc found. | heuristic (`results/round40_kfree_scan.txt`) |
| 7 | **Why Round 39's arc certification failed.** First-order affine arithmetic overestimates the second-order term of `F` along the tangent line by about 4600× (`rem ≈ 5800 h²` against a true deviation of `2.6 h²`, shape 22). Both scale as `h²`, so halving the step never helped. The fix: small steps (`h ≈ 6·10⁻⁵` at the start) with boxes of radius up to `65536 · dev`, glued by the previous Krawczyk image. | computed, diagnostic (one box family on Q1 = shape 22; the numbers are indicative) |
| 8 | **Question 3 (new cross-family cases).** V20b bwl 26 (1,430 open cases): 669 fall in an existing question, 433 have a template that is not yet in the identity list (320 in shape 0, 106 in shape 1, 7 in shapes 73, 75, 88, 106, 170), 328 have a shape outside the 93. F₃ bwl 21 (916): 185 in an existing question, 731 with a new shape. **0 cases have both sides in one component**, so there is no elimination candidate. | computed (`results/round40_kfree_classify.txt`) |

## 1. Question 1: the 120 questions on the K-free real curve

### 1.1 Setup (as in Round 39, Theorems U, S1 and S2)

Frame `t = y`, `z = x^K`. Replace `x^K` by a matrix `C` that commutes with `x`:

* `A = diag(e^{iθ}, e^{−iθ})`
* `C = diag(e^{iφ}, e^{−iφ})`
* `T = (b 1; |b|²−1 b̄)`

For `|b| ≠ 1`, `T` is conjugate into SU(2) or SU(1,1) by the same diagonal matrix that fixes `A` and `C`. So every word has a real trace. The relator `W(A, C, T)` is then the identity iff `(Re w₁₂, Im w₁₂, Im w₁₁) = 0` and `Re w₁₁ > 0`. That is three real equations in `(θ, φ, Re b, Im b)`, so the solutions form real curves.

On a continuous arc of solutions with `tr u ≠ tr v`, suppose `h_K(θ) = Kθ − φ(θ)` passes a multiple of `2π`. Then `C = A^K` there, so the representation factors through `G_K` and separates `u` from `v^{±1}`. This holds because traces are class functions and `tr M⁻¹ = tr M` in SL(2).

If the arc spans `θ ∈ [θ₀, θ₁]`, this happens for every `K ≥ K₀ = (2π + sup φ(θ₁) − inf φ(θ₀)) / (θ₁ − θ₀)`.

### 1.2 Numerical scan (heuristic)

`experiments/round40_kfree_questions.py` lists the 120 questions:

* 63 framed: OPEN in `results/round39_collapse_models.txt`, without shapes 1 and 2;
* 57 unframed: shapes 7, 63, 66, 138, 162, 166, 170, 188, 241, 259, 265, 269, 279.

Each question is a pair `(u, v)` of component roots, with the relator in token form.

`experiments/round40_kfree_scan.py` works as follows:

1. It finds the real arcs: Newton solutions at 10 fixed `θ` (600 random seeds each), each continued in `θ`.
2. It records `d = tr u − tr v` along each arc.
3. For each `K ∈ [2, 60]` it looks for a numerical crossing `φ = Kθ (mod 2π)` with `|d| > 10⁻³`.

Results (`results/round40_kfree_scan.txt`):

* **100 / 120** questions: every `K ∈ [2, 60]` has such a crossing.
* **16** questions miss one or two small `K` (mostly `K = 2`; also 3, 4 or 5): Q39 (shape 219), Q56/57 (shape 271), Q65, 67, 73, 76, 78, 80, 83, 96 (shape 7), Q102 (shape 63), Q105/106 (shape 66), Q109 (shape 162), Q118 (shape 269).
* **4** questions have `max |d| < 10⁻³` on every arc, i.e. `tr u ≡ tr v` on the real K-free curve:
  * Q8: shape 77 `C1/C2`, `u = tzXTTTTZ`, `v = tzXTTTxTTTTZx`
  * Q9: shape 78 `C1/C2`
  * Q85: shape 7 `C2/C5`
  * Q107: shape 66 `C1/C2`

  These **resist** the method (§1.4).

### 1.3 Rigorous certification (computed)

**Method** (`experiments/round40_kfree_cert.py`, `round40_kfree_affine.py`, `round40_kfree_iv.py`, driver
`round40_kfree_certrun.py`).

1. Sub-arcs of length at most 0.6 (0.12 for Q1 and Q3, from a first run) with `|d| > 0.05` and one sign of `d` are
   taken from the numerical arcs. They are ranked by `min(min |d|, 0.5) · length / (1 + max|b|)² / (1 + slope)`, damped
   near `θ = 0, π`, so well-conditioned pieces come first. In the first run the pieces were ranked by large `|d|`;
   that picked steep pieces with `|b| ≈ 5`, where certification failed or was slow.
2. `certify_piece` covers a sub-arc by slanted boxes `{θ = θ_m + h e, p = m + v h e + q, |q_k| ≤ r_k}` (`e ∈ [−1, 1]`,
   `v` the numerical tangent). On each box, a parametric Krawczyk test runs in complex affine arithmetic with
   forward-mode derivatives and explicit rounding allowances: `EPS = 10⁻¹⁵` per operation, `10⁻¹⁴` per `exp`, growth
   factor `1 + 10⁻¹²`. It proves that for every `θ` in the slice there is exactly one zero in the box, and all
   Jacobians are nonsingular. The same arithmetic encloses `Re w₁₁` (> 0), `|b|² − 1` (≠ 0) and `tr u − tr v`
   (0 not in the enclosure).
3. Consecutive boxes share an endpoint `θ`, and the Krawczyk image of the previous box at that `θ` lies in the next
   box, so the zeros form one continuous branch.
   * Steps start at `1.2·10⁻⁴`, grow by a factor 1.25 after each success, and halve after a failure. On
     well-conditioned pieces they reach about `4·10⁻³`.
   * The box radius is `max(f · dev, 1.25 · gluing radius)`, trying `f = 4, 64, 1024, 16384, 65536`. Here `dev` is the
     numerical distance of the curve from its tangent line at the two ends (§0, row 7).
4. `K₀ = min K` with `K (θ₁ − θ₀) ≥ 2π + sup φ(θ₁) − inf φ(θ₀)`, checked in mpmath interval arithmetic. Every
   `K ≥ K₀` is then covered by the IVT.
5. Each `2 ≤ K < K₀` is covered in one of two ways. Either the certified piece has a crossing for that `K`, by the IVT
   between junction enclosures (`covered_by_piece`). Or a separate mpmath interval Krawczyk test (`certify_K`) proves
   a solution of the 3×3 system with `φ = Kθ` fixed, with `Re w₁₁ > 0`, `|b| ≠ 1` and `tr u ≠ tr v`.
6. Second check: `certify_K` also certifies `K₀, K₀+1, K₀+2`. This is an independent code path (mpmath `iv`,
   standard Krawczyk) for `K` that the arc argument covers. `experiments/round40_kfree_replay.py` re-runs every stored
   box, the gluing, `K₀` and the arc crossings from the certificate file alone. Result (`results/round40_kfree_replay.txt`): all 79 records with
   boxes replay OK (70 for every `K ≥ 2`, 9 with their single open `K`), 0 failures, 3.4 min. A second replay with
   `--kmode` also re-runs the K-mode solve for every `K` listed as K-mode: again 79 OK, 0 failures (7.8 min).

A question marked **ALLK** below is separated, for **every** `K ≥ 2`, by a representation `G_K → SL(2, ℂ)` with
`tr u ≠ tr v`. So `u ≁ v^{±1}` in `G_K` for every `K ≥ 2`, and with Round 39's Lean memberships, all cases of that
question are separated for every `K ≥ 2`.

Label: computed. This is interval and affine arithmetic in our own implementation; it is not in Lean. The analytic
facts used are the Round 39 reduction of `W = I` to three real equations on the torus locus, and the IVT.

### 1.4 Resisting questions

* **SL(2)-blind pairs** (4 questions: Q8 shape 77 `C1/C2`, Q9 shape 78 `C1/C2`, Q85 shape 7 `C2/C5`, Q107 shape 66
  `C1/C2`). `tr u − tr v` vanishes on every real arc found (scan). It also vanishes at 180–261 random points of the
  **complex** K-free variety (`A = diag(a, a⁻¹)`, `C = diag(c, c⁻¹)`, `T = (t₁ 1; t₁t₄−1 t₄)`, `W = I`):
  `max |tr u − tr v| ≤ 3·10⁻¹⁰`. The control Q1 gives 185 (`experiments/round40_kfree_complexblind.py`).
  Every representation of `G_K` in which `ρ(x)` is diagonalizable and `ρ(y)` is not triangular in the same basis lies
  on this variety, so traces in SL(2, ℂ) do not separate these pairs (heuristic). The pairs are not cyclic reversals
  of each other in `F₂` (K = 4..7), so Horowitz's reversal identity does not explain the coincidence directly.
  In 20 random SL(2, ℂ) representations of `F₂` (K = 4, 5, 6) the traces differ by 10³ to 10⁷. So the coincidence
  is caused by the relator, not by a free-group trace identity. Conjectured: a trace identity in `G_K`, for example
  `v ~ rev(u)^{±1}` in `G_K`.
* **The four SL(2)-blind questions are not conjugacies at the K of their cases (computed, coordinator checker).**
  `certificates/round40_kfree_blind_sep.txt` has 75 `PERM` lines (GAP `LowIndexSubgroupsFpGroup`, index ≤ 9). They
  separate the component roots of Q8, Q9, Q85 and Q107 at 75 of the 96 pairs (question, K ∈ [2, 25]). Included are
  the case values: Q8 and Q9 at K = 4 (index 9 and 8), Q85 at K = 5, 6 (index 8, 9), Q107 at K = 5, 6 (index 7, 9).
  Check: `python3 experiments/round36_coord_sepcheck.py certificates/round40_kfree_blind_sep.txt` gives
  `75 PERM OK, ALL OK`.

  None of these four pairs is therefore an elimination candidate at the K of its cases. These cases were already
  separated at fixed K by Round 39's certificates; what is new is the separation of the roots.

  Residue extension (proved; `experiments/round40_kfree_residues.py`): if `x` has order `o` in the quotient, the same
  permutations separate the question for every `K' ≡ K (mod o)`. The classes found cover all residues except:
  * Q8: 29 of 120
  * Q9: 28 of 120
  * Q85: 18 of 105
  * Q107: 100 of 420

  So no uniform separation yet. The leftover classes (e.g. Q8 at K = 7, 11, 16, 17, 23, 25) need larger quotients
  (open).
* **Q76 at `K = 2`** (shape 7 `C3/C4`): closed for every `K ≥ 3` (§1.6), but at `K = 2` the shape-7 family gives
  nothing (`m_2 = ν³ − 1` divides `g`) and no permutation quotient of index ≤ 14 separates `u` from `v^{±1}` (§1.8).
  Open; possibly `u ~ v^{±1}` in `G_2`. `K = 2` is not the `K` of Q76's case.
* **Why the arc test failed on 37 questions** (36 of shape 7, and Q54 of shape 261): there the real K-free locus
  contains a component of the wrong dimension (a surface for shape 7; a curve with `(φ, b)` constant for Q54), so
  the zero in `(φ, b)` is not isolated for fixed `θ`. These questions are closed by exact algebra instead
  (§1.6, §1.7).

### 1.5 Results by shape, all methods (arcs: `results/round40_kfree_cert.txt`)

Columns:

* **arc (all K)**: status ALLK in `results/round40_kfree_cert.txt` (§1.3), computed.
* **arc + PERM at one K**: status PARTIAL with exactly one open `K`; that `K` is separated by a `PERM` line of
  `certificates/round40_kfree_smallK_sep.txt` (§1.8), computed.
* **exact (all K)**: shape 7 (§1.6) or Q54 (§1.7), proved by exact computer algebra.
* **exact + PERM at one K**: shape 7 with one BAD `K` (§1.6), separated there by a `PERM` line (§1.8).
* **not closed**: SL(2)-blind (§1.4), or one `K` still open.

The 9 PARTIAL questions and their open `K`: Q34 (2), Q56 (2), Q57 (2), Q102 (5), Q104 (6), Q105 (3), Q106 (3),
Q109 (2), Q112 (5). The 9 shape-7 BAD `K`: Q65 (4), Q67 (2), Q73 (3), Q76 (2), Q78 (2), Q80 (3), Q83 (5), Q96 (4),
Q99 (6). Several of these `K` are the `K` of the question's own cases (Q83, Q99, Q102, Q104, Q112). Plausibly (heuristic) the
cases are exactly those that earlier SL(2)-based filters at that `K` did not separate.

`K₀` of the certified arcs ranges from 8 to 131 (median 13). Every record also lists, for `K < K₀`, which `K` come
from a crossing on the piece and which from the K-mode solver.


| shape | kind | questions | arc (all K) | arc + PERM at one K | exact (all K) | exact + PERM at one K | not closed | cases closed / total |
|---|---|---|---|---|---|---|---|---|
| 7 | unframed | 37 | 0 | 0 | 27 | 8 | 2 (Q76 open K [2], Q85 blind) | 43 / 46 |
| 15 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 1 / 1 |
| 22 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 17 / 17 |
| 24 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 63 | unframed | 5 | 3 | 2 | 0 | 0 | 0 | 6 / 6 |
| 66 | unframed | 3 | 0 | 2 | 0 | 0 | 1 (Q107 blind) | 4 / 6 |
| 72 | framed | 3 | 3 | 0 | 0 | 0 | 0 | 5 / 5 |
| 73 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 5 / 5 |
| 75 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 5 / 5 |
| 77 | framed | 1 | 0 | 0 | 0 | 0 | 1 (Q8 blind) | 0 / 1 |
| 78 | framed | 1 | 0 | 0 | 0 | 0 | 1 (Q9 blind) | 0 / 1 |
| 83 | framed | 2 | 2 | 0 | 0 | 0 | 0 | 4 / 4 |
| 88 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 4 / 4 |
| 96 | framed | 3 | 3 | 0 | 0 | 0 | 0 | 4 / 4 |
| 97 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 98 | framed | 3 | 3 | 0 | 0 | 0 | 0 | 4 / 4 |
| 105 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| 118 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 119 | framed | 2 | 2 | 0 | 0 | 0 | 0 | 3 / 3 |
| 138 | unframed | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| 139 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| 162 | unframed | 2 | 1 | 1 | 0 | 0 | 0 | 3 / 3 |
| 164 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| 166 | unframed | 2 | 1 | 1 | 0 | 0 | 0 | 3 / 3 |
| 168 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| 169 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| 170 | unframed | 1 | 1 | 0 | 0 | 0 | 0 | 3 / 3 |
| 179 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 180 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 187 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 188 | unframed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 191 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 192 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 196 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 198 | framed | 1 | 0 | 1 | 0 | 0 | 0 | 2 / 2 |
| 202 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 205 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 209 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 214 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 219 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 220 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 221 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 222 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 237 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 239 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 240 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 241 | unframed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 242 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 243 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 244 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 246 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 249 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 250 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 251 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 252 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 259 | unframed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 261 | framed | 1 | 0 | 0 | 1 | 0 | 0 | 2 / 2 |
| 265 | unframed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 266 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 269 | unframed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 271 | framed | 2 | 0 | 2 | 0 | 0 | 0 | 2 / 2 |
| 273 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 275 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 276 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 278 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 279 | unframed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| 281 | framed | 1 | 1 | 0 | 0 | 0 | 0 | 2 / 2 |
| **all** | | **120** | **70** | **9** | **28** | **8** | **5** | **218 / 225** |

At the level of cases: Q76's own case (`K = 5`) is separated by §1.6, and the 6 cases of the SL(2)-blind questions
(Q8, Q9 at `K = 4`; Q85, Q107 at `K = 5, 6`) are separated at their `K` by the `PERM` lines of §1.4. So every one of
the 225 cases is separated at its own `K` by a certificate of this round, and 218 of them by an argument that is
uniform in `K`.


### 1.6 Shape 7 by exact algebra on the S1 sub-family (proved, computer algebra)

Shape 7 is `W = zTTXttZxTTXtt`, i.e. `W = C·P·C⁻¹·A·P` with `P = B⁻²A⁻¹B²` (`x ↦ A`, `z ↦ C`, `y ↦ B`). It has 37
of the 120 questions (Q63–Q99). The arc certification failed on all 36 attempted (Q85 is SL(2)-blind), within 2–3 s each.

**Why.** Diagnostics on Q63 (Newton points and tangents of `round40_kfree_cert.num_point`, `tangent`): along every candidate arc, `φ' = 0.5000` and
`φ − θ/2 = π/2`, i.e. `C² = −A`. On that sub-family `C⁻¹A = −C`, so

    W = C P (C⁻¹A) P = −(CP)²,   and by Cayley–Hamilton (M² = tr(M)·M − I)   W = I  ⟺  tr(CP) = 0.

That is **one** real equation, so on the real torus locus the solutions form a 2-dimensional component. The three
equations `(Re w₁₂, Im w₁₂, Im w₁₁)` have rank 2 there, and the Krawczyk test, which needs an isolated zero in
`(φ, b)` for fixed `θ`, cannot succeed.

**Theorem (shape 7; proved by exact computer algebra).** For `K ≥ 2` let `ν` be a root of
`m_K = ν^{2K−1} − (−1)^K`, and put `C = diag(ν, ν⁻¹)`, `A = −C²`, `B = (b₁ 1; b₁b₄−1 b₄)`. Then
`A^K = (−1)^K C^{2K} = C`, so whenever `E := tr(C B⁻² C⁻² B²) = 0`, `x ↦ A, y ↦ B` is a representation of `G_K`
(this is the sub-family of Theorem S1). Let `D = tr u − tr v`, `R(ν, b₄) = Res_{b₁}(E, D)` and `L` the leading
coefficient of `E` in `b₁` (`E` has degree 3 in `b₁`, `L = b₄(ν²−1)²(ν²+1)` up to a power of `ν`). If `R(ν, ·)` and
`L(ν, ·)` are not identically zero, choose `b₄` with `R(ν, b₄)·L(ν, b₄) ≠ 0` and a root `b₁` of `E(ν, ·, b₄)`; then
`D ≠ 0` there. The bad `ν` are the roots of `g = content_{b₄}(R) · content_{b₄}(L)`. Since `m_K` is squarefree, some
root of `m_K` is good unless `m_K | g`, which is impossible for `2K − 1 > deg g`; for smaller `K` it is checked by
polynomial division. `experiments/round40_kfree_s7.py` does this in sympy for every shape-7 question (0.1–0.7 s each;
`deg g ≤ 80`) and also checks `W + (CP)² = 0` identically. Result (`results/round40_kfree_s7.txt`):

* **27 questions: `u ≁ v^{±1}` in `G_K` for every `K ≥ 2`** (Q63, 64, 66, 68–72, 74, 75, 77, 79, 81, 82, 84, 86–95,
  97, 98).
* **9 questions for every `K ≥ 2` except one** (BAD `K`, where `m_K | g`): Q65 (4), Q67 (2), Q73 (3), Q76 (2), Q78 (2),
  Q80 (3), Q83 (5), Q96 (4), Q99 (6). 8 of these `K` are separated by `PERM` lines (§1.8); Q76 at `K = 2` is not
  (no separating quotient up to index 14).
* Q85 (`C2/C5`): `D ≡ 0` on the family, consistent with its SL(2)-blindness (§1.4).

Second check (computed, floating point, independent code: `experiments/round40_kfree_s7check.py`). For `K = 2..40`,
all roots `ν` of `m_K` and random `b₄`, it solves the cubic for `b₁` by interpolation, then evaluates the
**K-expanded** words (`z → x^K`, the power taken by repeated multiplication) at `A, B`. It requires `|W − I| < 10⁻⁸`
and `|tr u − tr v| > 10⁻³`. The failures are exactly the BAD `K` above, and every `K` for Q85. For the 27 questions closed for all `K`, the best
`|tr u − tr v|` is at least 0.42 at every `K ≤ 40`.

### 1.7 Q54 (shape 261) by an A-free family (proved, exact; Lean in §2d)

For Q54 (`W = zTZTTTXttzTZxtt`, `u = TZxTz`, `v = TZxttttttttz`) every numerical arc has `φ = 3π/4` and
`b = (1+i)/2` constant while `θ` varies. Indeed, with `c = e^{3πi/4}`, `C = diag(c, c⁻¹)` and
`T = ((1+i)/2, 1; −1/2, (1−i)/2)` (det 1), sympy gives `W(A, C, T) = I` identically in `a` (`A = diag(a, a⁻¹)`), and
`tr u − tr v = −2i(a − 1)(a + 1)/a`. For `K ≥ 2` take `a` with `a^K = c`. Then `A^K = C`, `a ≠ ±1` (else
`a^K = ±1 ≠ c`), so `tr u ≠ tr v`: **Q54 is separated for every `K ≥ 2`** (proved; in Lean as `KFreeQ54.Q54_sep`,
§2d, which uses only `c² = −i`). Second check: the K-expanded
words at all `K`-th roots `a` of `c`, `K = 2..40`: `max |W − I| = 1.3·10⁻¹³`, `min |tr u − tr v| = 0.081`
(`results/round40_kfree_q54.txt`).

The arc test fails here for the same reason as in shape 7: the solution set is not locally a curve parametrized by
`θ` with an isolated zero in `(φ, b)`.

### 1.8 `PERM` lines at the single open K (computed, coordinator checker)

`certificates/round40_kfree_smallK_sep.txt` has 17 `PERM` lines (GAP `LowIndexSubgroupsFpGroup`, index 4–9), one for
each open `K` of the 9 PARTIAL questions and for 8 of the 9 shape-7 BAD `K`.
`python3 experiments/round36_coord_sepcheck.py certificates/round40_kfree_smallK_sep.txt` gives `17 PERM OK`,
`ALL OK`. GAP needed 6 s for all 18 pairs. Q76 (shape 7 `C3/C4`) at `K = 2` has no separating quotient of index
≤ 14 (`round40_kfree_permsep.py Q.json 76:2 --index 14` prints `# NONE Q76_K2 up to index 14`; 5 min; index ≤ 12 took 17 s). This `K` is not the `K` of Q76's case (`K = 5`, covered by §1.6), so it matters only for the uniform statement.

## 2. Question 2: Lean — Theorem S1 for both shape-1 questions, and Q54 (`lean/ACResearch/Round40/KFree*.lean`)

The file is generated by `experiments/round40_kfree_s1lean.py`. It reads the Singular `lift` certificates
`results/round40_kfree_s1cert.json` (from `experiments/round40_kfree_s1cert.py`) and
`results/round40_kfree_s1cert2.json` (from `experiments/round40_kfree_s1cert2.py`). It imports
`Round39.CollapseIds` (`s1_W`, `s1_T0`, `s1_T2`, `QC`, `QC_congr`) and `Round32.ConjSL2` (`trace_conj`,
`trace_inv`).

Main theorems (namespace `ACResearch.Round40.KFreeS1`):

* `S1_sep (K) (hK : 2 ≤ K) : ¬ QC (toF2 K s1_W) (toF2 K s1_T0) (toF2 K s1_T2)`
* `S1_sep_of_QC (K) (hK : 2 ≤ K) (ha : QC W a T0) (hb : QC W b T2) : ¬ QC W a b`, which covers every template pair
  of the two components.

Structure of the proof, all in Lean:

1. `mA_pow`, `sA_pow`: with `ν^{2K−1} = (−1)^K`, `A = diag(−ν², −ν⁻²)` satisfies `A^K = C = diag(ν, ν⁻¹)`.
2. `rel_half`: four entrywise ideal memberships, each a `linear_combination` with Singular coefficients. `rho_W` turns
   them into `ρ(W) = 1` with `group`.
3. `trace_T0`, `trace_T2`: the traces of the two roots are explicit polynomials. `ρ` is evaluated on `F₂` products
   through `rho_coe_mul/inv/pow` and then `mul_fin_two`.
4. `core_ne`: `tr C0 = tr C1` on the family forces `P(ν) = 0`. This is one large `linear_combination`
   (pseudo-division by the quadratic `G₂` in `b₄`), followed by a second elimination of `b₄`.
5. `f8_id`, `g8_id`, `f24_id`: the three cyclotomic-type factors equal `w^k · (real polynomial in cos θ)`.
   `nu_exists` then shows `P(ν) ≠ 0` and that the leading coefficient of `G₂` is non-zero, using `θ = π/(2K−1)`,
   `cos θ = 1/2` (K = 2) or `cos θ ≥ cos(π/5) ≥ 4/5` (K ≥ 3, `Real.cos_pi_div_five`), and `nlinarith` on
   `Q(−2+t) > 0` for `t ∈ [0, 2/5]`.
6. `S1_sep`: `b₄` is a root of `G₂`, from `exists_quadratic_eq_zero` and `IsAlgClosed.isSquare`. Then
   `not_QC_of_trace` applies.

So no cyclotomic theory and no interval arithmetic is needed; Round 39's S1 proof had used neither for this step either.
### 2a. Compile status

```
export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round40/KFreeS1.lean
'ACResearch.Round40.KFreeS1.S1_sep' depends on axioms: [propext, Classical.choice, Quot.sound]
'ACResearch.Round40.KFreeS1.S1_sep_of_QC' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The file compiles with 0 errors and 0 warnings (log: `results/round40_kfree_s1lean_compile.txt`). It contains no
`sorry` and no `native_decide`. It needs about 8 minutes of wall time and about 8 GB of memory; almost all of that is
the `linear_combination` in `core_ne` (`maxRecDepth 200000`). It imports only modules whose `.olean` already exists.

The question `C0`/`C1` of shape 1 is now settled in Lean for every `K ≥ 2`. Together with Round 39's Lean memberships,
this gives the Lean statement for all 164 shape-1 `C0`/`C1` cases.

### 2b. The second shape-1 question `C1`/`C2` (`lean/ACResearch/Round40/KFreeS1C2.lean`)

The component `C2` is the single template `T24 = TXtXXtxTxtXtxTxtZTz` (9 cases). It is not in `CollapseIds`, which
lists only templates of non-trivial components, so the file defines `s1_T24`.

The file is generated by `experiments/round40_kfree_s1c2.py` and imports `KFreeS1`. It reuses `KFreeS1`'s `ν`, `b₄`,
`rho_W`, `trace_T2` and `core_ne`. Its own steps:

* `R3`, `R2`: the 19-letter trace is evaluated in three chunks, because a single `mul_fin_two` expansion would have
  2¹⁹ leaves.
* `trace_T24`: the trace of `T24` on the family.
* `tr24_eq`: on the family with `m = n⁻¹`, `n⁴² (tr C2 − tr C0) = Qc · G₂` exactly. Here `Qc` has 181 terms (exact
  division, checked by sympy), and the Lean proof is `field_simp; ring`. So `tr C2 = tr C0` on the family.

Main theorems:

* `S1_sep_C1C2 (K) (hK : 2 ≤ K) : ¬ QC (toF2 K s1_W) (toF2 K s1_T2) (toF2 K s1_T24)`
* `S1_sep_C1C2_of_QC`

### 2c. Compile status of `KFreeS1C2.lean`

```
export PATH=$HOME/.elan/bin:$PATH; cd lean; lake build ACResearch.Round40.KFreeS1   # 9 min, once
nice -n 5 lake env lean ACResearch/Round40/KFreeS1C2.lean                           # 1 min 52 s
'ACResearch.Round40.KFreeS1C2.S1_sep_C1C2' depends on axioms: [propext, Classical.choice, Quot.sound]
'ACResearch.Round40.KFreeS1C2.S1_sep_C1C2_of_QC' depends on axioms: [propext, Classical.choice, Quot.sound]
```

0 errors, 0 warnings, no `sorry`, no `native_decide` (log: `results/round40_kfree_s1c2_compile.txt`). The template
`s1_T24` is the `C2` root of the Round 39 certificates (e.g. the `COV` lines of
`certificates/round39_collapse_sl2cov.txt` with relator `zTXtXTZxtt` = `s1_W`, `u = TxTxTxTZxtz` = `s1_T2`).
The `C2` side of a case reaches `T24` by the Round 39 memberships (in Lean for the `C1` side; the `C2` component has
the single template, so its cases are conjugates of `T24`, the hypothesis `hb` of `S1_sep_C1C2_of_QC`).

So **Theorem S1 is in Lean for both shape-1 questions and every `K ≥ 2`.**

### 2d. Q54 (shape 261) in Lean (`lean/ACResearch/Round40/KFreeQ54.lean`)

The exact argument of §1.7 is short enough for Lean. The file is generated by `experiments/round40_kfree_q54lean.py`
and imports `KFreeS1` (for `SL2` and `not_QC_of_trace`) and `CollapseIds` (`s261_W`, `s261_T0`, `QC_congr`); it
defines the `C1` root `q54_v = TZxttttttttz`.

* `rq`: `x ↦ diag(a, a⁻¹)`, `y ↦ T = ((1+i)/2, 1; −1/2, (1−i)/2)`; `qA_pow`: `diag(a, b)^K = diag(a^K, b^K)`.
* `rq_W`: `ρ(W) = 1` whenever `a^K = c`, `c² = −i`. Each of the four entries is one `linear_combination` of
  `a a⁻¹ = 1`, `c⁻¹ = i c`, `c² = −i`, `i² = −1`, with coefficients from a Gröbner reduction (sympy `reduced`; the
  four leading terms `ab, d, c², i²` are pairwise coprime, so the generators are a Gröbner basis).
* `rq_tr`: `tr ρ(C0) − tr ρ(C1) = −2i(a − a⁻¹)`.
* `Q54_sep (K) (hK : 2 ≤ K) : ¬ QC (toF2 K s261_W) (toF2 K s261_T0) (toF2 K q54_v)`: `c` and `a` exist by
  `IsAlgClosed.exists_pow_nat_eq`; `a = a⁻¹` would give `a² = 1`, hence `c² = 1 ≠ −i`. `Q54_sep_of_QC` covers every
  case of the question.

```
export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round40/KFreeQ54.lean   # 5m4.099s, about 12 GB
'ACResearch.Round40.KFreeQ54.Q54_sep' depends on axioms: [propext, Classical.choice, Quot.sound]
'ACResearch.Round40.KFreeQ54.Q54_sep_of_QC' depends on axioms: [propext, Classical.choice, Quot.sound]
```

0 errors, 0 warnings, no `sorry`, no `native_decide` (log: `results/round40_kfree_q54lean_compile.txt`).

## 3. Question 3: new cross-family cases (`experiments/round40_kfree_classify.py`)

Each FAMOPEN/HUBOPEN line of the two certificate files is classified as follows:

* **QUESTION**: both sides are known templates of one of the 93 shapes, in different components. The case reduces to
  an existing question.
* **SAME**: both sides are in one component. This would be an elimination candidate.
* **NEWTEMP**: the shape is known, but a side is not among the shape's templates.
* **NOSHAPE**: the relator's shape is not among the 93.

| file | lines | QUESTION | SAME | NEWTEMP | NOSHAPE |
|---|---|---|---|---|---|
| `certificates/round39_undirected_v20b26u_sep.txt` (V20b, bwl 26) | 1,430 | 669 | **0** | 433 | 328 |
| `certificates/round39_undirected_f3b21x_sep.txt` (F₃, bwl 21) | 916 | 185 | **0** | 0 | 731 |

There is no elimination candidate (computed). The 669 + 185 QUESTION cases lie in these shapes:

* shape 0 `C0/C1`: 407
* shape 1 `C0/C1`: 137, and `C1/C2`: 9
* shape 2 `C0/C1`: 45
* the rest in shapes 4, 8, 15, 20, 22, 24, … (per-shape table in `results/round40_kfree_classify.txt`).

Shape 0 is one of the 24 shapes that Round 39 closed by local permutation models, for every `K ≥ K₀` with that
round's `K₀`. The 433 NEWTEMP cases (320 in shape 0, 106 in shape 1, 7 in shapes 73, 75, 88, 106, 170) need Round 39's
identity search at the new templates. Until then they remain open.

## 4. What is and is not shown

**Shown.**

* Lean: Theorem S1 for both shape-1 questions (`KFreeS1.S1_sep`, `S1_sep_of_QC`, `KFreeS1C2.S1_sep_C1C2`,
  `S1_sep_C1C2_of_QC`). In shape 1, `C0 ≁ C1^{±1}` and `C1 ≁ C2^{±1}` in `G_K` for every `K ≥ 2` (§2a, §2c).
* Lean: Q54 (`KFreeQ54.Q54_sep`, `Q54_sep_of_QC`): in shape 261, `C0 ≁ C1^{±1}` in `G_K` for every `K ≥ 2` (§2d).
* Proved by exact computer algebra (sympy), not in Lean: 27 shape-7 questions for every `K ≥ 2`, and 9 more
  shape-7 questions for every `K ≥ 2` but one (§1.6). Second check: floating point, independent code, `K ≤ 40`.
* Computed, by rigorous interval/affine arithmetic in our own implementation, not in Lean: 70 questions for every
  `K ≥ 2` and 9 for every `K ≥ 2` but one (§1.3, §1.5). For each, a single SL(2, ℂ) representation family separates
  `u` from `v^{±1}` in `G_K`: one certified arc for `K ≥ K₀`, plus certified crossings or K-mode solutions for
  `K < K₀`. Second checks: replay of the certificate file, K-mode solves included (79/79 OK, §1.3), and K-mode
  re-certification of `K₀ … K₀+2`.
* Computed (coordinator checker `ALL OK`): 17 `PERM` lines close the single leftover `K` of 17 of those 18
  questions (§1.8); 75 `PERM` lines separate the SL(2)-blind questions at 75 of 96 pairs `(question, K ≤ 25)`.
* So, combining these: **115 of the 120 questions are separated for every `K ≥ 2`** (218 of 225 cases), and Q76 for
  every `K ≥ 3`.
* Computed: in question 3, 0 of 2,346 new cases have both sides in one component.

**Not shown.**

* No disproof, no elimination, no Ŝ finiteness.
* The arc separations are interval/affine-arithmetic certificates, and the shape-7 separations are sympy
  computations; neither is a Lean theorem. The reduction of `W = I` to three real equations on the torus locus is
  Round 39's (proved on paper).
* Q8, Q9, Q85, Q107 (SL(2)-blind) are not separated uniformly in `K`; Q76 is open at `K = 2`.
* The 433 NEWTEMP and 1,059 NOSHAPE cases of question 3 are not classified further.
* Theorems U and S2 are not ported to Lean in this round.

## 5. Reproduction and files

All commands run from the repository root. Heavy jobs are wrapped as
`nice -n 10 bash -c 'ulimit -v 3000000; …'`.

```
python3 experiments/round40_kfree_questions.py --json Q.json            # the 120 questions (63 framed + 57 unframed)
python3 experiments/round40_kfree_scan.py Q.json all --kmax 60 --out SCAN.json        # numerical arcs (~35 min, 108 MB)
python3 experiments/round40_kfree_certrun.py Q.json SCAN.json --plen 0.6 --maxboxes 400 --budget 120 --check 3 --out C.jsonl   # ~36 min
python3 experiments/round40_kfree_replay.py Q.json certificates/round40_kfree_arcs.jsonl.gz [--kmode]
python3 experiments/round40_kfree_s7.py Q.json              # shape 7, exact (sympy), ~15 s
python3 experiments/round40_kfree_s7check.py Q.json --kmax 40   # its floating-point second check
python3 experiments/round40_kfree_q54.py Q.json             # Q54, exact + numeric check
python3 experiments/round40_kfree_permsep.py Q.json 34:2,56:2,57:2,102:5,104:6,105:3,106:3,109:2,112:5,65:4,67:2,73:3,76:2,78:2,80:3,83:5,96:4,99:6 --index 9
python3 experiments/round36_coord_sepcheck.py certificates/round40_kfree_smallK_sep.txt
python3 experiments/round40_kfree_complexblind.py Q.json 8,9,85,107,1
python3 experiments/round36_coord_sepcheck.py certificates/round40_kfree_blind_sep.txt
python3 experiments/round40_kfree_residues.py certificates/round40_kfree_blind_sep.txt Q.json
python3 experiments/round40_kfree_classify.py certificates/round39_undirected_v20b26u_sep.txt certificates/round39_undirected_f3b21x_sep.txt
python3 experiments/round40_kfree_s1cert.py; python3 experiments/round40_kfree_s1cert2.py   # Singular lift -> results/round40_kfree_s1cert*.json
python3 experiments/round40_kfree_s1lean.py; python3 experiments/round40_kfree_s1c2.py      # write the two Lean files
export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round40/KFreeS1.lean
lake build ACResearch.Round40.KFreeS1; nice -n 5 lake env lean ACResearch/Round40/KFreeS1C2.lean
cd ..; python3 experiments/round40_kfree_q54lean.py; cd lean; nice -n 5 lake env lean ACResearch/Round40/KFreeQ54.lean
```

Files written in this round:

* `research/round-40-kfree.md` (this report)
* Lean: `lean/ACResearch/Round40/KFreeS1.lean` (Theorem S1, `C0`/`C1`), `lean/ACResearch/Round40/KFreeS1C2.lean`
  (`C1`/`C2`, imports `KFreeS1`), `lean/ACResearch/Round40/KFreeQ54.lean` (Q54, imports `KFreeS1`); all generated
* experiments:
  * `round40_kfree_questions.py`, `round40_kfree_lib.py` (numpy real-locus evaluation), `round40_kfree_scan.py`
  * `round40_kfree_iv.py` (mpmath Krawczyk), `round40_kfree_affine.py` (rigorous affine arithmetic),
    `round40_kfree_cert.py`, `round40_kfree_certrun.py`, `round40_kfree_replay.py`
  * `round40_kfree_s7.py`, `round40_kfree_s7check.py`, `round40_kfree_q54.py`, `round40_kfree_q54lean.py`
  * `round40_kfree_permsep.py`, `round40_kfree_complexblind.py`, `round40_kfree_residues.py`,
    `round40_kfree_classify.py`
  * `round40_kfree_s1cert.py`, `round40_kfree_s1cert2.py`, `round40_kfree_s1lean.py`, `round40_kfree_s1c2.py`
* results:
  * `round40_kfree_scan.txt`, `round40_kfree_cert.txt`, `round40_kfree_replay.txt`
  * `round40_kfree_s7.txt`, `round40_kfree_q54.txt`
  * `round40_kfree_classify.txt`, `round40_kfree_s1cert.json`, `round40_kfree_s1cert2.json`,
    `round40_kfree_s1lean_compile.txt`, `round40_kfree_s1c2_compile.txt`, `round40_kfree_q54lean_compile.txt`
* certificates:
  * `round40_kfree_arcs.jsonl.gz`: arc boxes and K lists for every certified question (79 records with boxes,
    37 NOPIECE records)
  * `round40_kfree_smallK_sep.txt`: 17 PERM lines (coordinator checker: ALL OK)
  * `round40_kfree_blind_sep.txt`: 75 PERM lines (coordinator checker: ALL OK)

## 6. Leads for Round 41

1. **The five questions that are not closed.**
   * Q76 (shape 7 `C3/C4`) at `K = 2` only. No quotient of index ≤ 14 separates, and the shape-7 family fails
     exactly at `K = 2`. Test directly whether `u ~ v^{±1}` in `G_2` (e.g. GAP/KBMAG on `G_2`, or a conjugator
     search). A conjugacy would merge the two components at `K = 2` only; it would not touch Q76's case (`K = 5`).
   * The four SL(2)-blind questions Q8 (shape 77), Q9 (shape 78), Q85 (shape 7), Q107 (shape 66): `tr u = tr v` on
     the whole complex K-free variety (and on the shape-7 family for Q85), but not in `F₂`. Find the trace identity
     (is `v` conjugate to an image of `u` under an automorphism that fixes all characters?). For a uniform separation,
     use non-SL(2) models: index-≤ 9 quotients leave 18–100 residue classes of `K`; a K-free family in SL(3) (commuting
     diagonal `A`, `C`) has a 2-dimensional parameter space and might close them.
2. **Lean ports of the new exact arguments.** Q54 is done (§2d). Shape 7 reuses the S1 machinery already in Lean (`mA_pow`, `sA_pow`, the
   choice of `ν`); it needs a Bezout certificate `s·E + t·D = R` per question and the non-divisibility `m_K ∤ g`
   (as `nu_exists` does for S1). The generators `round40_kfree_s1lean.py` / `round40_kfree_s1c2.py` show the
   pattern; the large `linear_combination` dominates compile time (8 min, 8 GB for S1). Theorems U and S2 are the
   next ports of Round 39's results.
3. **Degenerate components as a tool.** Both new exact families came from components of the real locus on which
   the arc test fails: `C² = −A` (shape 7, the S1 sub-family) and "`W` independent of `A`" (Q54). A systematic search
   for such components (`A = ζC^j` for small `j`, or `B, C` making `W` independent of `A`) is cheap in sympy and
   could give exact, Lean-portable proofs for many of the 79 arc-certified questions, and for the new shapes of
   question 3 (433 NEWTEMP, 1,059 NOSHAPE cases), once Round 39's identity search has assigned them to components.
