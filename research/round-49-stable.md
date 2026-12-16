# Round 49 — `stable` track: the tw = V layer is decided for V ≤ 6; exact freeness decisions inside the candidates' 3-deformation classes (no free member, no tw = 0 member, in the explored regions); every certificate found is an affine fixed-point obstruction of dimension ≤ 2; the checker's pullback count in Lean

No disproof is claimed. No candidate is eliminated as a stable counterexample and none is separated from B³'s class.
This round (1) finishes the open tw = V = 6 rows, so the tw = V layer of Fagan–Qiu–Wang's tables is decided for every
V ≤ 6; (2) searches the 3-deformation classes of AK3, C4, F₃ = R107, U₁₈ᵃ, V20b, V22 and E562 with an engine that
decides freeness of Γ(P′) exactly for every class it meets (a proof of non-freeness for each, or Theorem D for the
rest); (3) shows that every non-freeness certificate met so far is an affine fixed-point obstruction of dimension ≤ 2
and formalises the combinatorial side of Theorem D.

Labels: **Lean** (theorem name), **proved**, **computed** (command + independent second check), **conjectured**,
**heuristic**, **external** (citation), **open**. Scratch `S=/tmp/claude-0/s/481689775154/scratchpad/stable49`.
Notation as in [round-48-stable](round-48-stable.md): P a contractible special polyhedron with V vertices and
k = tw(P) twisted cells, G its singular graph, Γ = Γ(P) = ⟨non-tree edges | untwisted cell words, squared twisted
cell words⟩, Σ = ∂N(P) (the 4V truncation triangles), H_Σ ≤ Γ the image of π₁(Σ); "free" means Γ ≅ (ℤ/2)^{*k}.
Theorem D (Round 48): for k ≥ 1, Γ is free iff H_Σ = Γ. Corollary 1.4 (Round 36): a candidate is stably AC-trivial iff
its 3-deformation class contains a P′ with Γ(P′) free.

## 0. Summary

1. **Q2 — the tw = V layer is decided for V ≤ 6 (computed).** Rows 10,001–24,393 of the open V = 6 list: 52 free
   (Theorem D, index 1; all 52 also free by the independent kernel test), 14,341 non-free with boundary certificates
   of degree 3 (12,390) or 4 (1,951), **0 open**; all 14,341 certificates accepted by Round 48's checker. With Round
   48: at V = 6 the 182,585 contractible tw = V rows are 58,828 free and 123,757 non-free (§1).
2. **Q1 — exact decisions inside the candidates' classes (computed; no disproof).** A new engine (`walk49`, §2)
   decides non-freeness of Γ(P′) for every class it meets by a cascade of proofs (Theorem C, dihedral defects,
   exhaustive Γ-sets of size 4, 5, 6 with Theorem D) and was calibrated on the complete V = 3, 4 layers (its
   survivors are exactly the free rows) and on B³'s class (77 % of the classes with V ≤ 5 survive; 300/300 sampled
   survivors free by Theorem D). In the classes of AK3 (new certified spine, V = 7), C4, R107, U18a, V20b, V22 and
   E562 it met 2,439,316 classes (2,302,249 in BFS regions with V ≤ V₀ + 2 … 4, 137,067 in anneals) (§3): **no class with tw = 0 and no class with free Γ**; every class is proved non-free except 10,042 classes of R107 at tw = 2 (a
   stratified sample of 2,000 of R107's 12,042 survivors is proved non-free by degree-5 certificates). V22's region
   (V ≤ 15, tw ≤ 8) was exhausted: all 52,842 classes non-free. No BFS ever went below the starting spine's V,
   whereas the AK(2) control (AC-trivial, same builder) reaches V = 2 and meets free Γ within the same cap V₀ + 4 (39 of 100 sampled cascade survivors at V = 7, 9 are free by Theorem D). These are computed bounds about explored regions,
   not obstructions.
3. **Q3 — which actions suffice.** (proved) Every finite certificate of Theorem D linearises to an affine
   fixed-point obstruction (Prop. 4.1, 4.3): H_Σ fixes a point of an affine F_p-space on which Γ has none; degree-3
   certificates are exactly Round 48's D₃ test, degree-4 ones are affine over F₂² (S₄ = AGL(2, 2), Lean), and for
   tw = 2 any non-dihedral finite quotient proves non-freeness (Prop. 4.4). (computed) On the tw = V layer the
   cascade {Theorem C, Δ₃, Δ₅, Δ₇, Γ-sets of size ≤ 4} separates free from non-free on all rows at V ≤ 4, on all
   24,393 open V = 6 rows and on all others tested except 7 rows with a π-angle structure, which need S₅ in degree 5;
   with degree ≤ 5 every tested row is decided. Every degree-4 certificate found (≈ 11,000) is S₄ with ρ(H_Σ) a
   point stabiliser. Inside R107's, AK3's and C4's classes (V = 11–16) thousands of tw = 2, 3 classes need degree-5
   certificates with image A₅ or S₅ (non-affine in degree 5; affine only in dimension 4 or 9). Whether every
   non-free Γ(P) has a finite certificate is equivalent to profinite non-density of H_Σ and is **open**.
4. **Lean.** `ACResearch.Round49.StableD`: the checker's pullback count — under "π₁(Σ) → Γ onto" the Σ-pullback has
   at most as many components as the Γ-pullback (`card_le_of_onto`), so an accepted certificate refutes ontoness
   (`not_onto_of_cert`); S₃ = AGL(1, 3) and S₄ = AGL(2, 2) (`perm_F3_affine`, `perm_F2sq_affine`) (§5).

## 1. The open V = 6 rows: the tw = V layer is decided for V ≤ 6 (Q2)

`experiments/round48_stable_bdry.py` (Round 48's program, unchanged: GAP coset enumeration of H_Σ in Γ with at most
5,000 cosets, then `LowIndexSubgroupsFpGroup(Γ, H_Σ, 4)`) was run on rows 10,001–24,393 of Round 47's `open6.lt`
(the tw = V = 6 rows without a π-angle structure and with Whitehead residual > 0), in three segments of 5,000, 5,000
and 4,393 rows (`experiments/round49_stable_runs.sh q2`; each segment took 5–6 minutes). Verdicts:
`results/round49_stable_bdry_open6_10001-24393.ver`.

**Every row is decided (computed).**

| rows | FREE (H_Σ = Γ, index 1) | NONFREE, degree 3 | NONFREE, degree 4 | OPEN |
|---|---|---|---|---|
| 10,001–15,000 | 52 | 4,130 | 818 | 0 |
| 15,001–20,000 | 0 | 4,352 | 648 | 0 |
| 20,001–24,393 | 0 | 3,908 | 485 | 0 |
| **10,001–24,393** | **52** | **12,390** | **1,951** | **0** |
| with Round 48 (rows 1–10,000) | 732 | 19,593 | 4,068 | 0 |

* **Certificates:** all 14,341 new BCERT lines are accepted by Round 48's line checker
  `experiments/round48_stable_bcheck.py` (no GAP; it re-traces the faces, checks that ρ is a homomorphism of Γ, and
  counts orbits and Σ-pullback components): 4,948 + 5,000 + 4,393 accepted, 0 rejected
  (`certificates/round49_stable_bcert_open6_10001-24393.txt.gz`).
* **Independent check of the FREE verdicts:** the kernel test `experiments/round48_stable_kerfree.py`
  (Reidemeister–Schreier for ker w, Tietze, own Whitehead reduction; it uses neither Σ nor Theorem D) gives
  FREE_KER_PRIM on all 52 rows: ker w ≅ F₅, so Γ is free by Round 36's Theorem 1.3′ (i) ⇒ (ii).
* A third, independent decision of all 24,393 rows by the C++ cascade of §2 (own homomorphism enumeration into S₄,
  own pullback count, no GAP) is in §4.2.

**Corollary (computed; with Rounds 45–48).** The tw = V layer of Fagan–Qiu–Wang's tables is decided for every V ≤ 6.
At V = 6 its 182,585 contractible rows split as **58,828 free** (58,096 with Whitehead residual 0, Round 39/47; 732 by
Theorem D) and **123,757 non-free** (100,096 with a π-angle structure, Corollary A′; 23,661 with a boundary
certificate). Together with Round 48's table for V ≤ 5: free / non-free = 4 / 2 (V = 2), 40 / 22 (V = 3),
349 / 402 (V = 4), 4,267 / 7,175 (V = 5), 58,828 / 123,757 (V = 6).

## 2. An engine that decides freeness exactly along a walk (`walk49`)

`experiments/round49_stable_walk.cpp` (binary `walk49`) re-uses Round 35/36's move code (moves T, T⁻¹, N, N⁻¹, L,
L⁻¹, canonical codes, decoding; `round36_orbifold_mm.cpp` is included in a namespace, nothing of it is changed) and
classifies every special polyhedron P′ it meets by the following cascade. Every verdict except TW0 and SURV is a
**proof of non-freeness** of Γ(P′) (with the cited theorem); SURV means "not decided by the cascade".

| verdict | test | why it proves Γ(P′) not free |
|---|---|---|
| TW0 | tw(P′) = 0 | (not a non-freeness verdict: a tw = 0 member is a spine of a homotopy ball, Γ = 1, and would itself make the candidate stably trivial; never met in a candidate class) |
| THMC | tw ≥ 1 and every untwisted cell even | Theorem C (Round 47) |
| D3, D5, D7 | dihedral defect Δ_p = Σ_χ (dim Z¹(Γ; F_p^χ) − \|J_χ\|) > 0, p = 3, 5, 7 (2^k characters χ, exact Gaussian elimination mod p; J_χ = twisted cells with χ(∂f) = −1) | Round 36 Prop. 5.2 (\|Hom(Γ, D_p)\| > (1+p)^k) |
| B4 | some homomorphism ρ: Γ → S₄ (exhaustive enumeration, first free generator fixed to a conjugacy-class representative) whose Σ-pullback has more components than ρ(Γ) has orbits | Theorem D (iv′) (Round 48); the BCERT line is re-checked by `round48_stable_bcheck.py` |
| B5, B6 | the same with S₅, S₆ (option `--degn 6`) | the same |

Leaf caps: 3·10⁶ leaves per row and degree (`SURV_B4LIM` if hit; it never was). Freeness itself is not decided by
the engine; SURV rows go to Round 48's GAP program (Theorem D, index-1 coset enumeration of H_Σ).

**Calibration on the complete tw = V layers (computed).** `walk49 dtest` on all 62 rows at V = 3 and all 751 rows at
V = 4 (reference: Round 48's GAP verdicts; comparison `experiments/round49_stable_q3cmp.py`):

| layer | SURV | THMC | D3 | D5 | D7 | B4 | SURV = the free rows? |
|---|---|---|---|---|---|---|---|
| V = 3 (62) | 40 | 7 | 11 | 2 | 0 | 2 | yes (40 free) |
| V = 4 (751) | 349 | 201 | 159 | 11 | 3 | 28 | yes (349 free) |

(V = 5 and V = 6 in §4.2.) Independent second checks (computed):
* **Δ_p against Round 36's homomorphism counter.** Round 36's cascade (`orbmm3 orbtest`, backtracking count of
  |Hom(Γ, S₃)|, |Hom(Γ, D₅)|, ... on the raw cell words) on V = 4: Δ₃ = 0 ⇔ |Hom(Γ, S₃)| = 4^k on 751/751 rows,
  Δ₅ = 0 ⇔ |Hom(Γ, D₅)| = 6^k on the 433 rows where it computed the D₅ count. `walk49 hcheck` repeats this check
  (S₃, D₅, D₇ = `make_fgroup("D7")` counts against (1+p)^k) on every sampled class of the searches (§3.4).
* **THMC and tw** are recomputed from the canonical code by `experiments/round49_stable_recheck.py` (own decoding and
  face tracing in Python, Round 34's `decode`/`faces`): no mismatch (§3.4).
* **B4/B5/B6 certificates**: every line is re-checked by Round 48's line checker (§3.4).

**Positive control: the class of B³ (computed).** BFS from Bing's house (V = 2) over T, T⁻¹, N, N⁻¹ with V ≤ 5,
tw ≤ 4: exhausted, 51,597 classes: 498 TW0, 39,598 SURV, 11,501 non-free (THMC 1,674, D3 7,401, D5 750, D7 211,
B4 1,465). Round 48's GAP program on 300 random SURV classes (`random.seed(49)`, `random.sample`): **300/300
FREE_THM_D**. So in B³'s class most classes near the minimal spine have free Γ, and the engine sees them.

## 3. Theorem D inside the candidates' classes (Q1)

### 3.1 Spines

* **AK3 (new).** AK(3) = ⟨x, y | x³ = y⁴, xyx = yxy⟩ (relators xyxYXY, xxxYYYY). `experiments/round49_stable_spines.py`
  registers it in Round 31's builder with the trefoil substitution φ: x ↦ v⁻¹u, y ↦ u⁻¹v² (an automorphism of
  F(u, v) with φ(xyxYXY) ~ u²v⁻³, P = 3) and runs Round 31's builder and certifier (cellular presentation re-read,
  Tietze-reduced to two generators, conjugacy checked in ⟨u, v | u² = v³⟩): **strips 0102120, V = 7, 8 cells, χ = 1,
  H = 0, tw = 2, verified** (computed; Round 31's certifier is the second check). Status of AK(3): an earlier claim
  that AK(3) is stably AC-trivial is recorded in the repository's README (primary-literature cautions: Lisitsa's
  corrected paper, 2025, doi:10.1016/j.jaca.2025.100041) as depending on an incorrect theorem; here AK(3) is a stable
  candidate, as in earlier rounds (external).
* **Control AK2 (new).** AK(2) = ⟨x, y | x² = y³, xyx = yxy⟩ is AC-trivial (external: A. D. Miasnikov 1999; the
  repository's AK(2) positive control, research/research-v.md), so its spine is in the class of B³. Same builder, same φ: strips 01020, V = 5, 6 cells, tw = 2, verified (computed).
* C4 (V = 8), R107small (= F₃, V = 10), U18asmall (V = 10), V20bsmall (V = 14), V22small (V = 13), E562small
  (V = 20): Round 35/36's certified spines (`spines.txt`, `r107s.txt`, `small.txt`, `e562.txt` of Round 36's scratch).

### 3.2 Searches and verdicts

BFS (`walk49 dsearch`, moves T, T⁻¹, N, N⁻¹, which generate 3-deformations of special polyhedra with ≥ 2 vertices,
Matveev; as in Round 36): every class with V ≤ cap and tw ≤ maxtw reached from the spine, in BFS order, is
classified by §2's cascade; anneals (`walk49 danneal`, moves also L, L⁻¹): Metropolis walk on the energy
E = Δ₃ + Δ₅ + 2[THMC] + 0.5[Δ₇ > 0] + [B4] + μ·tw + λ·max(0, V − V₀), μ = 0.2, λ = 0.3, temperature 1 (TW0 has
E = −100). Option `--degn 6` adds the S₅/S₆ boundary test for SURV classes. (computed; reproduction
`bash experiments/round49_stable_runs.sh q1 S` and `q1b`, `q1ctl`; all outputs `results/round49_stable_q1_runs.txt`)

| run | start (V₀) | region | status | classes | V | tw | TW0 | THMC | D3 | D5 | D7 | B4 | B5 | SURV |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| b3_c5 | Bing (2) | BFS V ≤ 5, tw ≤ 4 | exhausted | 51,597 | 1-5 | 0-4 | 498 | 1,674 | 7,401 | 750 | 211 | 1,465 | 0 | 39,598 |
| b3_ann | Bing (2) | anneal V ≤ 9, tw ≤ 5, 60 s | anneal | 7,655 | – | – | 3,140 | 39 | 562 | 143 | 21 | 19 | 0 | 3,731 |
| ak2_c9 | AK2 (5) | BFS V ≤ 9, tw ≤ 6 | timelimit | 392,020 | 2-9 | 2-6 | 0 | 4,178 | 382,640 | 351 | 553 | 4,190 | 0 | 108 |
| ak3_c11 | AK3 (7) | BFS V ≤ 11, tw ≤ 6 | timelimit | 938,516 | 7-11 | 2-6 | 0 | 3,864 | 606,609 | 321,683 | 5,934 | 426 | 0 | 0 |
| ak3_ann | AK3 (7) | anneal V ≤ 14, tw ≤ 8, 150 s | anneal | 4,955 | – | – | 0 | 32 | 3,884 | 377 | 400 | 78 | 184 | 0 |
| c4_c12 | C4 (8) | BFS V ≤ 12, tw ≤ 6 | timelimit | 487,332 | 8-12 | 2-6 | 0 | 660 | 476,239 | 10,363 | 45 | 25 | 0 | 0 |
| c4_ann | C4 (8) | anneal V ≤ 15, tw ≤ 8, 150 s | anneal | 17,035 | – | – | 0 | 62 | 10,907 | 5,814 | 0 | 238 | 14 | 0 |
| r107_c14 | R107small (10) | BFS V ≤ 14, tw ≤ 6 | timelimit | 189,609 | 10-14 | 2-6 | 0 | 23 | 157,574 | 1,440 | 17,523 | 1,007 | 0 | 12,042 |
| r107_ann | R107small (10) | anneal V ≤ 16, tw ≤ 8, 150 s | anneal | 2,212 | – | – | 0 | 1 | 1,543 | 25 | 633 | 0 | 10 | 0 |
| u18a_c14 | U18asmall (10) | BFS V ≤ 14, tw ≤ 6 | timelimit | 335,883 | 10-14 | 3-6 | 0 | 57 | 331,804 | 4,022 | 0 | 0 | 0 | 0 |
| u18a_ann | U18asmall (10) | anneal V ≤ 16, tw ≤ 8, 150 s | anneal | 59,919 | – | – | 0 | 122 | 50,416 | 7,799 | 612 | 970 | 0 | 0 |
| v20b_c17 | V20bsmall (14) | BFS V ≤ 17, tw ≤ 6 | timelimit | 272,468 | 14-17 | 3-6 | 0 | 6 | 59,989 | 212,392 | 81 | 0 | 0 | 0 |
| v20b_ann | V20bsmall (14) | anneal V ≤ 20, tw ≤ 8, 150 s | anneal | 33,448 | – | – | 0 | 5 | 25,929 | 7,407 | 0 | 107 | 0 | 0 |
| v22_c15 | V22small (13) | BFS V ≤ 15, tw ≤ 8 | exhausted | 52,842 | 13-15 | 3-8 | 0 | 79 | 48,065 | 4,632 | 0 | 66 | 0 | 0 |
| v22_ann | V22small (13) | anneal V ≤ 19, tw ≤ 9, 150 s | anneal | 15,801 | – | – | 0 | 7 | 15,655 | 139 | 0 | 0 | 0 | 0 |
| e562_c22 | E562small (20) | BFS V ≤ 22, tw ≤ 9 | timelimit | 25,599 | 20-22 | 4-9 | 0 | 1 | 25,598 | 0 | 0 | 0 | 0 | 0 |
| e562_ann | E562small (20) | anneal V ≤ 26, tw ≤ 10, 150 s | anneal | 3,697 | – | – | 0 | 0 | 3,697 | 0 | 0 | 0 | 0 | 0 |

(B³'s anneal used the first energy, without the B4 term. "classes" = distinct canonical classes classified; BFS and
anneal sets of one candidate may overlap. R107's 12,042 BFS survivors: §3.3. The AK2 row is the positive control
of §3.1: its 108 survivors lie at V = 7–9, and 39 of 100 random ones are **free** by Theorem D (GAP, index-1 coset
enumeration; 61 undecided by GAP at index ≤ 4) — `results/round49_stable_ak2ctl.txt`.)

### 3.3 The R107 survivors: degree-5 certificates with image A₅ or S₅

In R107's BFS region every one of the 11,814 tw = 2 classes and 228 of the 336 tw = 3 classes have Δ₃ = Δ₅ = Δ₇ = 0,
an odd untwisted cell and no Γ-set of size ≤ 4 certifying non-freeness: 12,042 survivors of the cascade
(`results/round49_stable_r107_survivors.txt.gz`). These are exactly the P′ the plan asked to prefer (no dihedral
obstruction, odd untwisted cell).

* **No affine certificate of dimension 1 (computed).** Round 48's dihedral boundary program (Corollary D.2,
  p ∈ {2, 3, 5, 7, 11, 13}) on 330 random survivors (`shuf --random-source=<(yes 49)` 30 and
  `--random-source=<(yes 4950)` 300): NO_DIHEDRAL_OBSTRUCTION on all 330. B4 is exhaustive, so there is no
  certificate of degree ≤ 4 (in particular none affine over F₃ or F₂²) on any of the 12,042.
* **Degree 5 decides the sample (computed).** `walk49 dtest --degn 6` on a stratified sample of 2,000 survivors
  (all 228 at tw = 3 and 1,772 random at tw = 2, `random.seed(4949)`; `results/round49_stable_r107_sample2000.*`):
  **2,000/2,000 proved non-free, every one by a degree-5 certificate** (B5; B6 never needed); all 2,000 certificates
  accepted by Round 48's checker. Images and boundary images (certstat): S₅ with ρ(H_Σ) of orbit type (2, 3) and
  order 12 (= S₂ × S₃) 1,105; S₅, (1, 2, 2), order 4: 672; S₅, (1, 4), order 24 (a point stabiliser): 11;
  A₅, (2, 3), order 6: 163; A₅, (1, 4), order 4: 25; A₅, (1, 1, 3), order 3: 24.
* **Second proof for tw = 2 (proved + computed).** For the tw = 2 classes the image ρ(Γ) is A₅ or S₅, not dihedral,
  so Γ ≇ D_∞ by Proposition 4.4 — a proof that uses neither Theorem D nor Σ (the image is recomputed from the
  certificate by `round49_stable_certstat.py`, independently of the C++ engine).
* The other 10,042 tw = 2 survivors are **undecided** (not run for lack of time: ≈ 0.35 s each, about an hour); by
  the sample they are expected to be non-free (heuristic).

The same phenomenon occurs in the anneals: AK3 (184 tw = 2 classes, all B5 with image S₅), C4 (14 tw = 3 classes,
B5: S₅ or A₅) and R107 (10 classes at tw = 3, 4, B5: A₅ or S₅) — all decided.

### 3.4 Second checks

* **Certificates.** Every BCERT line written by the searches — 6,609 lines (4,401 of degree 4, 2,208 of degree 5),
  including the B³ control, and the 4,190 degree-4 lines of the AK2 control — is accepted by Round 48's line checker `round48_stable_bcheck.py` (independent Python:
  re-traces the cells from the canonical code, checks that ρ is a homomorphism of Γ, counts orbits and Σ-pullback
  components); 0 rejected (`results/round49_stable_q1_bcheck.txt`).
* **tw, THMC, TW0.** `round49_stable_recheck.py` (Round 34's Python decoder and face tracer, not the C++ engine) on
  the 1,758 classes sampled (rate 0.005) from 30-second prefixes of the seven candidate BFS runs (`q1sample`) and
  the 976 classes sampled from an AK3 test run (V ≤ 9): tw and every THMC / non-THMC verdict reproduced, 0
  mismatches.
* **Δ₃, Δ₅, Δ₇.** `walk49 hcheck` (Round 36's backtracking homomorphism counter on the raw cell words, a different
  algorithm from the F_p linear algebra of the cascade) on the same samples: 976 + 459 + 387 + 177 + 398 + 263 + 63 + 13 =
  2,736 lines checked (AK3 test run, AK3, C4, R107, U18a, V20b, V22, E562), **all agree**; 6 lines skipped by the
  counter's node limit (1 V20b, 5 E562); D₇ counted for tw ≤ 5 only (`--maxtw7 5`)
  (`results/round49_stable_q1_checks.txt`).
* **SURV verdicts.** In B³'s class 300/300 sampled survivors are free by GAP (Theorem D, index 1; §2); in AK(2)'s
  class (positive control) 39 of 100 random survivors are free by GAP (Theorem D), 61 undecided by GAP at index ≤ 4.

### 3.5 What is proved about each class, and the explored region

**Proved non-free (computed, with Theorem C / Round 36 Prop. 5.2 / Theorem D as cited per verdict).** Every class
met with verdict THMC, D3, D5, D7, B4, B5 or B6. No class met has tw = 0. Per candidate (BFS + anneal; the two sets
may overlap):

| candidate | classes met | proved non-free | undecided | tw = 0 | free |
|---|---|---|---|---|---|
| AK3 | 938,516 + 4,955 | all | 0 | 0 | 0 |
| C4 | 487,332 + 17,035 | all | 0 | 0 | 0 |
| R107 | 189,609 + 2,212 | all but 10,042 | 10,042 (tw = 2, cascade survivors) | 0 | 0 found |
| U18a | 335,883 + 59,919 | all | 0 | 0 | 0 |
| V20b | 272,468 + 33,448 | all | 0 | 0 | 0 |
| V22 | 52,842 (exhausted) + 15,801 | all | 0 | 0 | 0 |
| E562 | 25,599 + 3,697 | all | 0 | 0 | 0 |

**Explored region (exact).** BFS: the classes listed, in `walk49`'s deterministic BFS order, from the spine in the
graph whose vertices are the special polyhedra with V ≤ cap and tw ≤ maxtw and whose edges are the moves T^{±1},
N^{±1} (table of §3.2), up to the time limit (the number of classes is the count printed by the run); for V22 the
whole connected component of V22small in that graph (V ≤ 15, tw ≤ 8): **every one of its 52,842 classes has
non-free Γ** (computed). Anneals: the classes visited by the seeded walk (seeds 492–498) within 150 s. Nothing is
claimed about other members of the classes: these are computed bounds on explored regions, not obstructions, and
"no free member found" is not "no free member".

**A difference from the controls (heuristic).** No BFS of a candidate ever reached a class with fewer vertices
than its starting spine (V ranges in §3.2 start at V₀), and none met a free Γ; from B³'s spine and from the AK(2)
spine (AC-trivial, built by the same builder, same cap V₀ + 4) the search reaches smaller spines and free Γ
(Bing: V ≤ 5 region 77 % survivors, all 300 sampled free; AK2: within V ≤ V₀ + 4 = 9 the BFS reaches V = 2 and
meets free Γ at V = 7 and 9, 39 of 100 sampled survivors). This is consistent with the candidates being stably non-trivial, but it is only a statement about
explored regions.

## 4. Which actions suffice? (Q3)

Theorem D reduces non-freeness to "π₁(Σ) → Γ is not onto"; a *finite certificate* is a finite Γ-set X on which H_Σ
has more orbits than Γ (the checker's "more Σ-pullback components than Γ-orbits"; Round 48 §1, Lean §5).

### 4.1 Affine certificates (proved)

**Proposition 4.1 (affine boundary test).** Let k ≥ 1, W a finite-dimensional vector space over a finite field F,
and ρ: Γ → AGL(W), ρ(g)w = A(g)w + c(g) (A: Γ → GL(W), c ∈ Z¹(Γ; W_A)). If H_Σ fixes a point of W and Γ fixes
none — equivalently, after translating the fixed point to 0, [c] ≠ 0 in H¹(Γ; W_A) but c|H_Σ = 0 — then Γ is not
free.

*Proof.* If Γ were free, H_Σ = Γ (Theorem D) would fix the point. As a finite certificate: on the Γ-orbit O of the
H_Σ-fixed point w₀ (|O| ≥ 2) the group H_Σ has the orbit {w₀} and at least one more. ∎

* The dihedral boundary test of Round 48 (Corollary D.2) is the case W = F_p, A = χ a character (image in
  F_p ⋊ {±1} = D_p).
* Cohomologically: every non-injective restriction H¹(Γ; W) → H¹(H_Σ; W) (for a finite F_pΓ-module W) is an
  obstruction; for free Γ the restriction is an isomorphism (H_Σ = Γ).

**Proposition 4.2 (degree ≤ 4 certificates are affine).** (i) Every permutation of F₃ and of F₂² is affine:
Sym(F₃) = AGL(1, 3), Sym(F₂²) = AGL(2, 2) (**Lean** `perm_F3_affine`, `perm_F2sq_affine`: every permutation
preserves the affine combinations −x−y on F₃ and x+y+z on F₂²). So every Γ-set of size 3 or 4 is an affine action.
(ii) H₁(Γ) ≅ (ℤ/2)^k (the cell boundary matrix of a contractible P is unimodular), so the image of Γ in any group
has elementary abelian 2-group abelianisation; ℤ/3, ℤ/4 and A₄ never occur as ρ(Γ). Hence a transitive certificate
of degree 3 has ρ(Γ) = S₃ = D₃ and ρ(H_Σ) intransitive, i.e. with a fixed point: **every degree-3 certificate is a
D₃ certificate of Corollary D.2**. A transitive certificate of degree 4 has ρ(Γ) ∈ {S₄, D₄, V₄}. (iii) In degree 5
the possible transitive images are D₅, A₅ and S₅ (ℤ/5 and AGL(1, 5) are excluded by (ii)); A₅ and S₅ are not affine
in degree 5.

*Proof of (ii).* Γ^ab = ℤ^{V+1}/⟨rows M_f (f untwisted), 2M_f (f twisted)⟩ with M ∈ GL_{V+1}(ℤ) the cell boundary
matrix (H₁(P) = H₂(P) = 0), so Γ^ab ≅ (ℤ/2)^k. The rest is the list of transitive groups of degree ≤ 5. ∎

**Proposition 4.3 (every finite certificate linearises).** (i) If X is a transitive Γ-set of size n, x₀ ∈ X is fixed
by H_Σ and not by Γ, and p | n, then the affine hyperplane W₁ = {Σ a_x x : Σ a_x = 1} ⊂ F_p[X] (over the
augmentation module W₀, dim n − 1) carries an affine Γ-action in which H_Σ fixes x₀ and Γ fixes no point (a
Γ-invariant vector of F_p[X] is a multiple of Σ_x x, whose coefficient sum n·a is 0 ≠ 1). So a fixed-point
certificate of degree n gives an affine certificate (Prop. 4.1) of dimension n − 1 over F_p for every p | n.
(ii) Any finite certificate ρ: Γ → Sym(X) gives a fixed-point certificate of degree [ρ(Γ) : ρ(H_Σ)] (the coset space
ρ(Γ)/ρ(H_Σ)). (iii) A finite certificate exists iff H_Σ is not dense in the profinite topology of Γ (iff
H_Σ·N ≠ Γ for some normal subgroup N of finite index). ∎ (proved; elementary)

**Proposition 4.4 (tw = 2).** If k = 2 and Γ is free, Γ ≅ ℤ/2 ∗ ℤ/2 = D_∞, so every finite quotient of Γ is
generated by two involutions, i.e. dihedral (including ℤ/2 and V₄). Hence any homomorphism of Γ onto a
non-dihedral group (S₄, A₅, S₅, …) proves that Γ is not free, without Theorem D and without Σ. ∎ (proved)

So Theorem D's finite certificates are exactly the affine obstructions of Prop. 4.1 (over all finite fields and
dimensions). **Open:** whether every non-free Γ(P) has a finite certificate. It would follow from subgroup
separability of the finitely generated subgroup H_Σ (e.g. if Γ were LERF); a proper but profinitely dense H_Σ would
be invisible to every finite test, and then only an infinite argument (or a proof that the class has no free member
at all, which is the candidate's stable non-triviality) could decide.

### 4.2 What the certificates actually are, and where the small ones stop (computed)

Certificate statistics (`experiments/round49_stable_certstat.py`: image ρ(Γ) recomputed as the group generated by the
holonomies of closed walks, orbit partition of ρ(H_Σ) on the fibre; no GAP; `results/round49_stable_certstat.txt`):

| certificate files | degree 3 | degree 4 | degree 5 | degree 7 |
|---|---|---|---|---|
| tw = V layer, V ≤ 4 (Round 48 GAP, 424) | 336: S₃, ρ(H_Σ) = ⟨transposition⟩ | 81: S₄, ρ(H_Σ) = point stabiliser S₃ | 7: S₅, ρ(H_Σ) fixes a point (\|ρ(H_Σ)\| = 24 or 8) | – |
| V = 5 structureless without dihedral obstruction (Round 48, 128) | – | 128: S₄, point stabiliser | – | – |
| dihedral certificates V ≤ 5 (Round 48, 1,419) | 1,394: D₃ = S₃ | – | 21: D₅, point stabiliser | 4: D₇ |
| open V = 6 rows (Round 48 + this round, 23,661) | 19,593: S₃, ⟨transposition⟩ | 4,068: S₄, point stabiliser | – | – |
| candidates' classes, B4 (this round, 2,917; B³ control 1,484) | – | all: S₄, point stabiliser | – | – |
| candidates' classes, B5 (this round) | – | – | 2,208: image S₅ 1,993, A₅ 215; ρ(H_Σ) with a fixed point 742, of orbit type (2, 3) 1,466 | – |
| tw = V layers, this round's C++ cascade (B4 2,263; B5 7) | – | 2,263: S₄, point stabiliser | 7: S₅; (1, 4) 5, (2, 3) 2 | – |

* **Every degree-4 certificate met in this round or Round 48 (2,917 in the candidates' classes, 1,484 in B³'s,
  2,263 + 4,277 on the layers) has image S₄ and ρ(H_Σ) = a full point stabiliser**: an affine fixed-point
  certificate over F₂² whose boundary image has linear part all of GL₂(F₂) — never D₄ or V₄, never orbits (2, 2).
* Every degree-3 certificate is S₃ = D₃ with ρ(H_Σ) of order 2 (Prop. 4.2), every degree-7 one D₇.

**The cascade on complete layers and samples** (`walk49 dtest`, no GAP; reference: the decisions of Rounds 47–49;
`experiments/round49_stable_q3cmp.py`, `results/round49_stable_q3_*.dt`, `results/round49_stable_q3cmp.txt`):

| rows (tw = V) | SURV | THMC | D3 | D5 | D7 | B4 | SURV = the free rows? | the rest, with degree 5 |
|---|---|---|---|---|---|---|---|---|
| V = 3, all 62 | 40 | 7 | 11 | 2 | 0 | 2 | yes (40) | – |
| V = 4, all 751 | 349 | 201 | 159 | 11 | 3 | 28 | yes (349) | – |
| V = 5, all 11,442 | 4,273 | 3,340 | 2,692 | 294 | 86 | 757 | no: 4,267 free + 6 structured | 6/6 B5 (S₅) |
| V = 6, all 24,393 open rows | 732 | 9,812 | 12,007 | 600 | 35 | 1,207 | yes (732) | – |
| V = 6, 3,000 random structured rows (seed 4906) | 1 | 1,500 | 1,087 | 108 | 35 | 269 | no: 1 structured | 1/1 B5 (S₅) |
| V = 6, 300 random residual-0 rows (seed 4906) | 300 | 0 | 0 | 0 | 0 | 0 | yes (300) | – |

All 2 + 28 + 757 + 1,207 + 269 B4 and 7 B5 certificates are accepted by Round 48's checker. The V = 6 open-row
line is a third, GAP-free decision of §1's rows (it agrees with the GAP verdicts on all 24,393).

So on the tw = V layer **{Theorem C, Δ₃, Δ₅, Δ₇, Γ-sets of size ≤ 4} separates free from non-free on every row
tested except 7 rows with a π-angle structure** (6 of the 5,989 structured rows at V = 5, 1 of the 3,000 sampled
structured rows at V = 6; non-free by Corollary A′). Those 7 have no dihedral obstruction for p ≤ 19 (Round 48's
program) and no Γ-set of size ≤ 4, and each has a degree-5 certificate with image S₅ (accepted by the checker).
**With Γ-sets of size ≤ 5 the cascade decides every row tested** (all 62 + 751 + 11,442 rows at V = 3, 4, 5, all
24,393 open rows and 3,300 sampled rows at V = 6) — computed. On the rows without π-angle structure (the rows that
needed certificates in Rounds 48–49) every non-free row has an affine certificate of dimension ≤ 2.

**Where it stops.** Inside the classes of R107, AK3 and C4 (V = 11–16) the tw = 2, 3 classes left by the cascade
(no Γ-set of size ≤ 4; sampled: no dihedral obstruction for p ≤ 13) all received degree-5 certificates with image
A₅ or S₅ (§3.3) — the same S₅ phenomenon as the 7 structured layer rows, but now for thousands of classes. In
degree 5 these are not affine; by Prop. 4.3 they linearise only in dimension 4 over F₅ (point-stabiliser type) or 9
over F₂ or F₅ (type (2, 3): a fixed point on the 10 two-element subsets). So **the family that decides the tw = V
rows without π-angle structure for V ≤ 6 (affine actions of dimension ≤ 2, with Theorem C and Δ_p) does not decide
the candidates' classes; Γ-sets of size ≤ 5 decided every class they were run on** (all classes met except the
10,042 untested R107 survivors; computed). Whether one finite family of actions suffices for each V, or a uniform one for all V, is **open**; Prop. 4.3 (iii) says that a
finite certificate exists for a non-free Γ exactly when H_Σ is not profinitely dense.

## 5. Lean: the checker's pullback count (Theorem D, combinatorial side)

`lean/ACResearch/Round49/StableD.lean` (namespace `ACResearch.Round49.StableD`; no `sorry`, no `native_decide`;
`lake env lean` 17 s). Setting: two graphs whose arcs carry permutations of a finite set X — the singular graph G
(nodes `Vtx`, arcs `RG u v σ`) and the triangle graph of Σ (nodes `B`, arcs `RS b b' σ`) lying over G (`p : B → Vtx`)
with the same labels and with inverse arcs; `WalkHol R u w f`: a walk from u to w with holonomy f; `Step R`: one
step (u, x) → (v, σx) of the pullback graph on N × X.

| theorem | statement | axioms |
|---|---|---|
| `reach_iff` | reachability in the pullback graph ⇔ a walk with the right holonomy | Quot.sound |
| `eqvGen_iff_reach` | with inverse arcs, components of the pullback = reachability classes | (used below) |
| `WalkHol.append`, `.reverse`, `.proj` | concatenation, reversal, projection of walks | (used below) |
| `lift_of_onto` | if every closed G-walk holonomy at p b₀ is a closed Σ-walk holonomy at b₀ ("onto") and Σ is connected, every G-walk p b → p b′ lifts with the same holonomy to a Σ-walk b → b′ | propext, Classical.choice, Quot.sound |
| `card_le_of_onto` | under "onto": Nat.card (components over Σ) ≤ Nat.card (components over G) | propext, Classical.choice, Quot.sound |
| `not_onto_of_cert` | the checker's acceptance condition (more components over Σ than over G) refutes "onto" | propext, Classical.choice, Quot.sound |
| `perm_F2sq_affine` | ∀ σ ∈ Sym(F₂²), σ(x+y+z) = σx + σy + σz (S₄ = AGL(2, 2)), by `decide` | propext, Classical.choice, Quot.sound |
| `perm_F3_affine` | ∀ σ ∈ Sym(F₃), σ(−x−y) = −σx − σy (S₃ = AGL(1, 3)), by `decide` | propext, Classical.choice, Quot.sound |

Not formalised: the identification of the G-pullback components with the Γ-orbits and of the Σ-holonomy with
ρ(H_Σ) (covering theory, Round 48 §1), and Theorem D's topological direction.

## 6. Files and reproduction

Programs (all new, this round):
* `experiments/round49_stable_walk.cpp` — the engine `walk49` (§2): modes `dsearch`, `danneal`, `dtest`, `hcheck`.
* `experiments/round49_stable_spines.py` — AK(3) and AK(2) spines with Round 31's builder and certifier.
* `experiments/round49_stable_recheck.py` — independent Python re-check of tw / THMC / TW0 verdicts on samples.
* `experiments/round49_stable_certstat.py` — degree, image ρ(Γ), orbit partition of ρ(H_Σ) for BCERT lines.
* `experiments/round49_stable_q1table.py` — summary of `dsearch` / `danneal` outputs.
* `experiments/round49_stable_q3cmp.py` — cascade verdicts against the reference decisions.
* `experiments/round49_stable_runs.sh` — every command: `build`, `q2`, `q1`, `q1b`, `q1sample`, `q1check`, `q3`,
  `q1ctl` (`bash experiments/round49_stable_runs.sh STEP S`, S an absolute scratch directory; the R47 / O36 inputs
  are Round 47's tw = V tables and Round 35/36's spine files).
* `lean/ACResearch/Round49/StableD.lean` (§5).

Results and certificates:
* `results/round49_stable_bdry_open6_10001-24393.ver` (GAP verdicts, §1), `results/round49_stable_bcheck_open6_10001-24393.txt`,
  `results/round49_stable_kerfree_open6_10001-24393.txt`; `certificates/round49_stable_bcert_open6_10001-24393.txt.gz`
  (14,341 BCERT lines).
* `results/round49_stable_q1_runs.txt` (every `dsearch` / `danneal` output of §3 and the summary table),
  `certificates/round49_stable_q1_bcert.txt.gz` (every B4 / B5 / B6 certificate of §3),
  `results/round49_stable_q1_bcheck.txt`, `results/round49_stable_q1_checks.txt` (hcheck / recheck),
  `results/round49_stable_q1_samples.txt.gz` (the sampled classes with verdicts),
  `results/round49_stable_r107_survivors.txt.gz` (the 12,042 R107 survivors), `results/round49_stable_r107_sample2000.lt`
  and `.dt` (the stratified sample and its verdicts), `results/round49_stable_r107_dihedral.txt` (Corollary D.2 on 330),
  `results/round49_stable_b3ctl_sample300.ver` (GAP on 300 B³ survivors), `results/round49_stable_ak2ctl.txt` (AK2
  control), `results/round49_stable_spines_ak.txt` (AK3 and AK2 spines, slot encoding).
* `results/round49_stable_q3_{v3,v4,v5,open6,v6struct3000,v6free300}.dt`, `results/round49_stable_q3cmp.txt`,
  `certificates/round49_stable_q3_b4cert.txt.gz`, `results/round49_stable_q3_structured_b5.lt` and
  `certificates/round49_stable_q3_b5cert.txt` (the 7 structured layer rows left by degree ≤ 4 and their degree-5
  certificates), `results/round49_stable_certstat.txt` (§4.2).

Second-check commands not in the runs script (scratch S as above): `walk49 hcheck FILE.smp --maxtw7 5`;
`python3 -B experiments/round49_stable_recheck.py *.smp`; `python3 -B experiments/round48_stable_dihedral.py
r107_300.surv OUT --primes 2,3,5,7,11,13` (330 R107 survivors) and `... --primes 2,3,5,7,11,13,17,19` (the 7
structured rows); `walk49 dtest results/round49_stable_q3_structured_b5.lt --degn 6 --cert OUT`;
`python3 -B experiments/round48_stable_bcheck.py` on every certificate file.

## 7. Leads for Round 50

1. **The A₅ / S₅ boundary obstructions in R107's (and AK3's, C4's) class.** Every tested tw = 2 class of R107's
   region maps onto A₅ or S₅ with H_Σ intransitive on 5 points (and, for tw = 2, is non-free already by Prop. 4.4).
   Decide the remaining 10,042 survivors (≈ 1 h of `walk49 dtest --degn 6`), then ask whether one A₅/S₅
   representation of Γ(P′) persists along T, N, L moves (T preserves Γ; N and L change it, in a way that is explicit for each move):
   a quotient that survives every move with H_Σ intransitive would be a 3-deformation invariant — exactly the shape a
   stable obstruction must have. Start with R107 = T(2,5) + T(2,7), where the (2,3,5) structure suggests A₅.
2. **Completeness of finite certificates.** Theorem D's finite certificates are exactly the affine fixed-point
   obstructions (Prop. 4.3); they are complete iff H_Σ is never a proper profinitely dense subgroup. Prove subgroup
   separability of H_Σ in Γ(P) (Γ(P) is an orbifold-type group by Round 36; LERF results for 3-orbifold groups may
   apply to the hyperbolic pieces) or find a non-free Γ(P) with dense H_Σ; and determine the smallest certificate
   degree as a function of V (≤ 5 on everything tested so far).
3. **Minimal spines of the classes.** No candidate BFS went below its starting V (AK3: 7, C4: 8, R107: 10, …), while
   B³ and AK(2) drop to V ≤ 2 at once. A downward search (V ≤ V₀ + 1, tw unrestricted, all moves) would show whether
   the spines are locally minimal; a member with V ≤ 6 would put the class into FQW's complete tables, where
   deciding all tw layers (not only tw = V, which is now done) is a finite computation of the kind done in §1 and §4.
