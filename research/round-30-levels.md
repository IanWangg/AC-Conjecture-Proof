# Round 30, track `levels`: Theorem L3 in Lean, levels 2 and 3 of L24_6 and L24_14 closed in Lean, and the first non-cyclic cokernels at levels 5 and 6

2026-12-13. **No disproof is claimed.** Labels follow the Round 24 plan:
- **Lean** (theorem name; no `sorry`, no `native_decide`; `#print axioms` = [propext, Classical.choice, Quot.sound] or fewer);
- **proved**, **computed** (with a reproduction command and an independent second check), **conjectured**, **open**.

Notation as in Rounds 28–29: AK(3) = (x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹), Q_m(R) = ⟨x,y | R^m⟩, and M_m(W,c) = ⟨x,y | Wc, c^m⟩ is the flip cokernel. By Round 29 Corollary D2 (TH05 Theorem 1⁺ = Lean `pair_metabelian_cokernel`), if AK(3) ~AC (Wc, v) in F₂ and M_m(W,c) is cyclic, then level m is closed.

## 0. Results at a glance

| # | statement | label |
|---|---|---|
| 1 | **Theorem L3 is now a Lean theorem.** For R = L22_3 and R = L20_5, for *every* group Q and surjection φ: F₂ ↠ Q with φ(R)³ = 1, φ(AK(3)) ~AC φ(x,y). In particular AK(3) is AC-trivial in ⟨x,y \| R³⟩. | **Lean** `Round30.LevelsL3.level3_L223`, `level3_L205`, `level3_L223_Q3`, `level3_L205_Q3` |
| 2 | **Explicit derivations of c = 1 in M₃.** L22_3: R ∈ ⟨⟨x³⟩⟩ in F₂, so c = X is a product of 5 conjugates of Wc and c³. L20_5: Reidemeister–Schreier gives y_{i+2} = [y_i, y_{i+1}] (y_i = x^i y x^{-i}). Then (y₁,y₂) generate a quotient of Γ = ⟨B,C \| B³, C³, (CB)³, [B,C]³⟩, which has order 81, and Γ kills y₅ = [y₃,y₄]. This gives c = Y as a product of 89 conjugates. | **proved**; derivations **computed** and checked twice (Python free reduction, GAP free-group arithmetic) and in Lean (`deriv_ok`) |
| 3 | **Levels 2 and 3 are closed for L24_6 and L24_14**, two of the three "new first open cases" of Round 29. Both words lie in ⟨⟨y²⟩⟩ and in ⟨⟨x³⟩⟩ of F₂, so M₂(W, y^{±1}) and M₃(W, x^{±1}) are cyclic for every cyclic conjugate W of R^{±1}. Side-B witnesses AK(3) ~AC (Wc, v) exist in AK(3)'s cap-24 component; no side-A condition is needed. | **Lean** `Round30.LevelsL24.level2_L246_Q`, `level2_L2414_Q`, `level3_L246_Q`, `level3_L2414_Q` (plus general versions for any φ with φ(R)^m = 1); F₂ certificates pass `round24_coordinator_acverify.py` |
| 4 | **Trivially-cyclic criterion** (R ∈ ⟨⟨c^m⟩⟩ for a primitive c) across all open orbits, using Aut-images of length ≤ 56: L22_3 (m = 3), L20_5, L22_2, L22_5 (m = 2 only), L24_6, L24_14 (m = 2 and 3); **no hit** for L22_4 or L24_53, and none for any orbit at m ∈ {4,…,10, 12}. | computed (bounded search; absence is not a theorem) |
| 5 | **The Theorem L3 witnesses fail at levels 5 and 6.** M₅ and M₆ are *not* cyclic for (R, Y) (L20_5) and for (R, X) (L22_3). There are quotients of order 120 and 40320 (L20_5) and of order 60 and 20160 (L22_3) in which c ≠ 1. So by Lemma D1 these witnesses cannot close any level divisible by 5 or 6. This is **not** an obstruction (BLM: finite quotients never obstruct). | computed (GAP LowIndexSubgroups; independent Python check of the permutations) |
| 6 | Levels 4 and 7 for these witnesses: no quotient with c ≠ 1 from subgroups of index ≤ 9. The m = 4 analogue of Γ (forward relations in the frame (y₁,y₂)) does not close at 4·10⁵ cosets. | open |
| 7 | Generic Lean tools: a derivation checker (`LevelsDeriv.map_eq_one_of_foldA`), a generic closure theorem from any flip witness with a cyclic cokernel (`LevelsL24.level_of_witness`, any exponent n, W = g⁻¹R^{±1}g), and a word-level exponent-sum evaluator (`LevelsL24.ev_mk`). | **Lean** |

## 1. Theorem L3, certified

### 1.1 The derivations (proved; computed and checked)

**L22_3** (W = R = XXXYYxyXyxxxYXXYXyxxxy, c = X). The x-syllable exponents of R are −3, 1, −1, 3, −2, −1, 3. In ⟨x,y | x³⟩ the word collapses to 1, as one checks by hand: delete x^{±3}, cancel yY, use XXX = 1, and so on. So R ∈ ⟨⟨x³⟩⟩_{F₂}, and X = R⁻¹·(RX) is an explicit product of 5 conjugates of (RX)^{±1} and (X³)^{±1}. The structural reason: with A = y⁻²xy², B = y⁻¹xy, C = x, R = [C⁻³, AB⁻¹]·[A, B⁻³].

**L20_5** (W = R = XXYYxyyxYXXyxYYXyxxy, c = Y; M₃ = ⟨x,y | RY, y³⟩).
1. Reducing y-exponents mod 3 turns RY into U = XXyxYxYXXyxyXyxx. Literally in F₂, U = y₋₂ y₋₁⁻¹ y₀⁻¹ y₋₂ y₋₁ y₋₂ with y_i = x^i y x^{−i}. Hence, modulo y³, the relation is y_{i+2} = [y_i, y_{i+1}] (with [a,b] = aba⁻¹b⁻¹) for all i.
2. Then (y₂y₁)³ = (y₀y₁y₀⁻¹)³ = 1 and y₃³ = 1 with y₃ = [y₁,y₂]. So ⟨y₁,y₂⟩ is a quotient of Γ = ⟨B,C | B³, C³, (CB)³, [B,C]³⟩.
3. |Γ| = 81 (GAP). Γ is a 3-group, so iterated commutators die. In Γ, y₅(B,C) = [[B,C],[C,[B,C]]] = 1. In fact this already holds in the Euclidean triangle group Δ(3,3,3), where [B,C] and C[B,C]C⁻¹ are commuting translations.
4. Hence y₅ = 1 in M₃, and y = x⁻⁵y₅x⁵ = 1. ∎

A proof-producing Todd–Coxeter (`experiments/round30_levels_deriv.py`: HLT with Holt coincidences; every table entry carries a derivation; self-tested on S₃, A₄, A₅) gives a 9-atom derivation of y₅(B,C) in Γ. Composing it with the Reidemeister–Schreier identities, tracking errors exactly (class `Elt`), gives c = Y as a product of 89 conjugates of (RY)^{±1} and (Y³)^{±1}, with unreduced expansion length 3559.
- Checks: Python free reduction (`verify`); GAP free-group arithmetic (`experiments/round30_levels_derivcheck_gap.py`, output `true` for both orbits and for the Γ derivation); Lean `deriv_ok` (kernel `decide`).

### 1.2 Lean

- `LevelsDeriv.lean`: atoms (g, j, e) mean g·r_j^{±1}·g⁻¹. `foldA` multiplies atoms with free reduction after each one. `map_eq_one_of_foldA`: every homomorphism killing r₀ and r₁ kills w whenever `foldA r₀ r₁ [] L = reduce w`. Controls are included: a wrong derivation is rejected.
- `LevelsL223Cert.lean` and `LevelsL205Cert.lean` (generated by `experiments/round30_levels_lean_gen.py`) contain:
  - `acEquiv_wit`: AK(3) ~AC (Wc, v′) in F₂. These are the 405 and 256 moves before the QSUB of the Round 29 certificates `round29_levels_*_m3wit_m2.json`, checked in 4 segments; the endpoint is literally (red(Wc), v′).
  - `acEquiv_pq`: (p,q) ~AC (x,y).
  - `deriv_ok`.
- `LevelsL3.lean`:
  - `level3_of_witness` is generic: hypotheses are the F₂ witness, the basis, Wc = R·c, the derivation, the exponent sums, generation, and φ(R)³ = 1. In Q/⟨⟨s⟩⟩ it gets c = R⁻¹, hence c³ = 1, hence c = 1 by the derivation. The cokernel is then generated by one element, hence abelian, and `pair_metabelian_cokernel` applies.
  - The instances are `level3_L223` and `level3_L205`, and the specialisations to F₂/⟨⟨R³⟩⟩ are `level3_L223_Q3` and `level3_L205_Q3`.
  - All `#print axioms`: [propext, Classical.choice, Quot.sound].

Statement read: `level3_L223_Q3 : ACEquiv (πw (R223^3) ∘ decode ak3) (πw (R223^3) ∘ basis 2)`, where `R223 = FreeGroup.mk [X,X,X,Y,Y,x,y,X,y,x,x,x,Y,X,X,Y,X,y,x,x,x,y]` and `πw w : F₂ → F₂ ⧸ normalClosure {w}`.

## 2. Levels 2 and 3 of L24_6 and L24_14 (Lean)

**Criterion (proved).** Let c be primitive with R ∈ ⟨⟨c^m⟩⟩_{F₂}. Then for every cyclic conjugate W of R^{±1}, Wc = 1 and c^m = 1 imply W = 1, so c = 1. Thus M_m(W,c) = ⟨x,y | c⟩ ≅ ℤ. By Corollary D2, it suffices that AK(3) ~AC (Wc, v) in F₂ for some v with det[ev c; ev v] = ±1. The Round 28 side-A condition (W⁻¹c, v) ~ basis is **not needed**.

**Search** (`experiments/round30_levels_autpow.py`: BFS over Aut-images up to length 56; a word R′ lies in ⟨⟨x^m⟩⟩ iff its normal form in ℤ/m ∗ ℤ is empty). Results are in `results/round30_levels_autpow.txt`. L24_6 and L24_14 lie in ⟨⟨y²⟩⟩ and ⟨⟨x³⟩⟩.

**Side B** (`experiments/round30_levels_sideb.py`; Round 28 `reduce_fixed_v` plus lookup in AK(3)'s exhausted cap-24 component, 197,870 orbits, 94 v's):

| orbit | m | c | side-B hits | certified witness (W, c, v) |
|---|---|---|---|---|
| L24_6 | 2 | y^{±1} | 32 | (xyxYXXXyyxxxYXYxyyXXXYYx, Y, XYXyxy) |
| L24_14 | 2 | y^{±1} | 42 | (xyyXYxxxyXXYYXyyxxxYXXXY, y, XXyyxyy) |
| L24_6 | 3 | x^{±1} | 42 | (YXXXyyxxxYXYxyyXXXYYxxyx, X, XYYXy) |
| L24_14 | 3 | x^{±1} | 74 | (YXyxxxyXXXYYxyyxxYXXXyxY, X, XYXyy) |

- F₂ certificates `certificates/round30_levels_L24_*_m*_sideB.json` (`experiments/round30_levels_sidebcert.py`, using the flipcert2 method) all give `"ok": true` in `round24_coordinator_acverify.py`. They have 41–72 moves and start at σ(AK(3)) for a signed-letter σ.
- In Lean the generator `experiments/round30_levels_lean_gen24.py` prepends the Round 27 `CokernelAutCert` paths AK(3) → σ(AK(3)), letter-mapped and composed for composite σ.
- Derivations `certificates/round30_levels_L24_*_m*_deriv.json` have 5–9 atoms.
- `LevelsL24.lean` proves `level2_L246`, `level2_L2414`, `level3_L246`, `level3_L2414`. Each holds for every φ: F₂ ↠ Q with φ(R)^m = 1. The `_Q` versions are for ⟨x,y | R^m⟩.

So of Round 29's three new first open cases, **only L24_53 remains open at level 2**. It has no trivially-cyclic c (search above), and its Round 29 flip search had 0 hits.

## 3. Levels m ≥ 4 for L20_5 and L22_3 (computed / open)

- Reidemeister–Schreier for general m:
  - L20_5 witness: y_{i+2} = [y_i, y_{i+1}^{−2}] with y_i^m = 1. For m = 2 this gives y_{i+2} = 1 (indeed R ∈ ⟨⟨y²⟩⟩); for m = 3 it gives §1.
  - L22_3 witness: C⁴ = AB⁻¹C³B⁻²A⁻¹B³ with (A,B,C) = (x_i, x_{i+1}, x_{i+2}) and x_i = y^i x y^{−i}.
- **Non-cyclic** (computed: GAP `LowIndexSubgroupsFpGroup` up to index 9; independent check `experiments/round30_levels_permcheck.py` recomputes Wc = 1, c^m = 1, c ≠ 1 and the image order from the exported permutations; `results/round30_levels_mm_noncyclic.txt`):
  - L20_5 (R,Y): M₅ (image of order 120, degree 6) and M₆ (order 40320, degree 8).
  - L22_3 (R,X): M₅ (order 60) and M₆ (order 20160).
  - By Lemma D1 and M_{km} ↠ M_m, Corollary D2 with these witnesses fails at every m divisible by 5 or 6.
- **Undecided**: M₄ and M₇ for both witnesses (no c ≠ 1 at index ≤ 9). In the frame (y₁,y₂), the m = 4 forward-relation groups (B⁴, C⁴, (CB²)², [B,C²]⁴, …, and the analogous L22_3 relations) do not close at 4·10⁵ cosets. There is no visible 2-group collapse, so a uniform-in-m argument of the §1 type does not exist for these witnesses.
- Consequence: a closure of levels 4, 5, 7 for L20_5/L22_3 needs other witnesses or another mechanism. Since M₅ is non-cyclic for the only witnesses known to work at m = 3, level 5 is the cleanest next test.

## 4. Honest limits

- Item 4 (Aut-image search) is bounded: up to length 56, with letters only after an automorphism. "No hit" for L22_4, L24_53 or for m ≥ 4 is not a theorem.
- Items 5–6 concern only the two Theorem L3 witnesses. Nothing here separates AC classes. Corollary B2 (BLM) shows that no finite quotient can obstruct.
- Level 3 for L22_2, L22_4 and L22_5 was **not attacked** with new witness sets this round (time). The criterion of §2 gives nothing there at m = 3 within the search bounds.
- Question 5 of the plan (infinite non-soluble quotients with computable AC orbits) was not attempted.

## 5. Files

| file | content |
|---|---|
| `experiments/round30_levels_deriv.py` | free-group derivations, error tracking (`Elt`), proof-producing Todd–Coxeter |
| `experiments/round30_levels_m3deriv.py` | derivations of c = 1 in M₃ for the Theorem L3 witnesses → `certificates/round30_levels_{L22_3,L20_5}_m3deriv.json` |
| `experiments/round30_levels_derivcheck_gap.py` | independent GAP check of derivation certificates |
| `experiments/round30_levels_lean_gen.py`, `…_lean_gen24.py` | Lean certificate generators |
| `experiments/round30_levels_autpow.py` | search for primitive c with R ∈ ⟨⟨c^m⟩⟩ |
| `experiments/round30_levels_sideb.py`, `…_sidebcert.py` | side-B-only witness search and literal F₂ certificates |
| `experiments/round30_levels_permcheck.py` | independent check of non-cyclic quotients |
| `certificates/round30_levels_*` | derivations (`round30-derivation-v1`), side-B F₂ certificates (`coordinator-ac-v1`) |
| `results/round30_levels_{autpow,mm_noncyclic,sideb_certs,sideb_L24_6_m3,sideb_L24_14_m3}.txt` | logs |
| `lean/ACResearch/Round30/LevelsDeriv.lean`, `LevelsL3.lean`, `LevelsL24.lean`, `Levels{L223,L205,L246m2,L2414m2,L246m3,L2414m3}Cert.lean` | Lean |

## Reproduction

```
cd /home/user/ac-conjecture-proof
python3 -B experiments/round30_levels_deriv.py                       # TC self-test (S3, A4, A5)
python3 -B experiments/round30_levels_m3deriv.py certificates          # derivations, 89 and 5 atoms
python3 -B experiments/round30_levels_derivcheck_gap.py certificates/round30_levels_L2*_m3deriv.json
python3 -B experiments/round30_levels_autpow.py XXXYYxxxyXYXXyyxxxYYXyxy 56 2,3,4,5,6,7,8,9,10,12
g++ -O2 -std=c++17 -o qbfs experiments/round26_qn_bfs.cpp
./qbfs --R xyXY --m 12 --cap 24 --symm D8 --dir AK3_24 --time 240 --expect 2
python3 -B experiments/round29_levels_dump.py AK3_24/queue.bin 24 /dev/null vlist7.txt 7
python3 -B experiments/round30_levels_sideb.py AK3_24/queue.bin 24 XXXYYxxxyXYXXyyxxxYYXyxy y,Y vlist7.txt 12
python3 -B experiments/round30_levels_sidebcert.py AK3_24/queue.bin 24 R W c v OUT.json
python3 -B experiments/round24_coordinator_acverify.py certificates/round30_levels_L24_6_m2_sideB.json
python3 -B experiments/round30_levels_lean_gen.py L22_3 L223 X y ".inv 0" lean/ACResearch/Round30/LevelsL223Cert.lean
python3 -B experiments/round30_levels_lean_gen24.py L24_6 2 R W Y L246m2      # etc.
cd lean && lake build ACResearch.Round30.LevelsDeriv ACResearch.Round30.LevelsL223Cert ACResearch.Round30.LevelsL205Cert \
  ACResearch.Round30.LevelsL246m2Cert ACResearch.Round30.LevelsL2414m2Cert ACResearch.Round30.LevelsL246m3Cert ACResearch.Round30.LevelsL2414m3Cert
lake env lean ACResearch/Round30/LevelsL3.lean ; lake env lean ACResearch/Round30/LevelsL24.lean
```

## Leads for Round 31

1. **Level 5 for L20_5 and L22_3.** The known witnesses fail there (M₅ is non-cyclic). Screen all Round 28 witnesses and new side-B witnesses for cyclic M₅. The side-B-only search is much cheaper than the flip search, so pair it with a cokernel test (coset enumeration, or the Γ-type collapse argument of §1).
2. **Side-B-only searches everywhere.** Corollary D2 needs only AK(3) ~ (Wc, v) plus a cyclic M_m. Run side B for all c of length ≤ 3 on L22_2, L22_4, L22_5 at m = 3 and on L24_53 at m = 2, then test M_m of every hit. Proof-producing Todd–Coxeter plus `level_of_witness` turn any index-1 enumeration into Lean directly.
3. **A structural route to cyclic M_m.** §1 shows that M₃(L20_5) collapses because the Reidemeister–Schreier recursion y_{i+2} = [y_i, y_{i+1}] forces nilpotent (Δ(3,3,3)) structure. Classify witnesses whose recursion forces a nilpotent or Euclidean frame group at a given m. That would give level-m closures without coset enumeration, and it is the natural place to look for (or rule out) a uniform-in-m mechanism.
