# Round 38, track `uniform`: uniform separation families for the recurring relator shapes (Lean-first)

**No disproof is claimed.** This track gives uniform separations (proofs that cross-family cases are *not*
eliminations) for whole relator families. Lean covers the locality lemma, the largest shape for K ≥ 13, a set of
conjugacies on W2_k, and the separation of P(m,±) from P(m+30,±) in G_3 for every m. Nothing here eliminates a candidate or shows that Ŝ is finite.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Pool and shapes.** Adding the Round 37 exact certificates (F₃ bwl 22: 641 new cases; V20b bwl 25: 699 new) to the Round 37 pool gives **3,022** distinct cross-family cases. They have 871 relator shapes; 93 shapes occur at ≥ 2 values of K and cover 1,226 cases. Top shapes: shape 0 (504 cases, K = 3, 5, 6; 389 of them new), shape 1 (173; it is the Round 37 "47-case" shape), shape 2 (86), shape 3 (65, K = 4 only), W2 (61), shape 7 (46), shape 8 (45), shape 15 (27). | computed (`round38_uniform_classify.py`, `results/round38_uniform_classify.txt`) |
| 2 | **Lemma L in Lean, for every q-block model.** A general theorem for "local permutation + shift on ZMod (q·s) ⊕ Fin f". If a word's near trajectories pass a finite check in the infinite local model, then it acts as in the local model for every block length s above an explicit bound. This gives: relator killed for every s, a fixed point kept for every s, and no fixed point for every s. `sep_of_local` turns one model plus finite checks into a separation theorem for every K. | **Lean** `ACResearch.Round38.UniformLocal.Geo.kill_of_local`, `fix_of_local`, `nofix_of_local`, `sep_of_local`, `sep_of_fix` |
| 3 | **Round 37 model A ported.** For every k ≥ 12, modulo W2_k, T⁺ is conjugate to neither T⁻ nor (T⁻)⁻¹. | **Lean** `UniformLocal.modelA_sep_TpTm` |
| 4 | **Shape 0 closed for every K (504 cases).** Shape 0 is W_K = x^K y⁻¹x⁻¹y⁻¹xy x^{−(K−1)} y². One model works for every K: S0, of degree 2K+1. In the frame y = x⁻¹t, x is the shift on ℤ/2K fixing o, and t = (1, K+1, o). It kills W_K for every K. Every partner template has cycle type (1, 2K) or (K, K+1); one template has (K−2, K+3). All 462 observed pair templates (504 cases) are separated for **every K ≥ 3**. | **Lean** for K ≥ 13: `ACResearch.Round38.UniformShape0.S0_sep_all` (t-frame) and `S0_sep_orig` (original generators, modulo W_K). They cover 53 × 17 template pairs, which contain 460 of the 462 observed pair templates (502 of the 504 cases). **Computed** for all K ≥ 3 and all 462: Lemma L symbolic plus direct evaluation for 3 ≤ K ≤ 40. The 504 real cases have **504 PERM certificates**, and the coordinator checker reports ALL OK. |
| 5 | **Shapes 8 and 15, partial.** Two q = 4 models per shape separate 24/29 pair templates of shape 8 (34/45 cases) and 12/15 of shape 15 (22/27 cases), for every K ≥ 3. Five resp. three pair templates are left uncovered. | **computed** (Lemma L symbolic and a direct check; `results/round38_uniform_models.txt`). The 56 real cases have PERM certificates (coordinator checker ALL OK) |
| 6 | **Shapes 1 and 2 (173 and 86 cases): no model.** No t kills the shape-1 relator in any of 56 q-block geometries (support ≤ 10 points, offsets around the relator's window), so none can separate. The same holds for shape 2 in 42 geometries, using the K-dependent frame y = x^{1−K}t. | computed (negative, only for this model class) |
| 7 | **W2_k partner families collapse.** For every k and every m ∈ ℤ, modulo W2_k: P(m,+) ~ P(m+3,−), Q ~ P(0,+), Q′ ~ P(0,−), T⁻ ~ P(0,+)⁻¹ and T⁺ ~ P(0,−)⁻¹. These come from free-group identities, e.g. P(m,+) = W2_k · y⁻² P(m+3,−) y². So every partner met on W2_k is, in G_k, conjugate to P(a,+)^{±1} for one a. The 61 real W2_k cases reduce to 15 questions P(a,+) vs P(b,+)^{±1} with a, b ∈ {−8, −5, −3, 0, 2, 5}. None of the 61 pairs two partners with the same a, which is consistent with their separations. | **Lean** `ACResearch.Round38.UniformW2Conj.P_conj`, `Q_conj`, `Qp_conj`, `Tm_conj`, `Tp_conj`. The reduction of the 61 cases is computed |
| 8 | **All m at once (question 3).** U1, A, B and B′ see (m mod 30, ε) and give 20 joint classes on the 60 residue–sign pairs plus T^±, Q, Q′. Item 7 explains part of the coincidences. An exhaustive search over 186 q-block geometries (support ≤ 10) finds W2_k models only with ord(y) ∈ {3, 5, 6}, so no model of that kind splits P(m,ε) from P(m+30,ε). **SL(2,p) does split them.** For **k = 3** one SL(2,41) quotient has ord(x) = 42 and ord(y) = 20. In it, P(m,+) is conjugate neither to P(m+30,+) nor to its inverse, for **every m ∈ ℤ**. Since P(m,−) ~ P(m−3,+), the same holds for ε = −, and by periodicity for every k ≡ 3 (mod 42). For k = 6 the split holds for every m ≢ 15 (mod 63) (SL(2,17) with ord(y) = 9, SL(2,43) with ord(y) = 21). For k = 5 it holds for every m ≢ 1419 (mod 2871) (SL(2,19), SL(2,59), SL(2,67) with ord(y) = 9, 29, 33). The rest is **open**. No conjugacy P(m,ε) ~ P(m+30,ε) was found, so there is nothing to certify as an elimination. | k = 3: **Lean** `ACResearch.Round38.UniformW2SL2.sep_P30` and `sep_P30_minus` (SL(2,41) explicit matrices, every m ∈ ℤ). Also 20 MAT certificates, one per residue m mod 20 (`certificates/round38_uniform_w2m_sl2.txt`, coordinator checker 20/20 OK). k = 5, 6 and the q-block search: computed (`round38_uniform_w2m.py`, `round38_uniform_sl2m.py`) |

## 1. Classification of the enlarged pool (question 1)

`experiments/round38_uniform_classify.py` reuses Round 37's pool builder and adds the Round 37 exact certificate
files: `certificates/round37_exact_f3b21_sep.txt`, `…_f3b22_sep.txt` and `…_v20b25_sep.txt`. The case keys are W up to
rotation and inversion, and {u, v} up to rotation and inversion. Each case is put into the canonical frame of its
relator, a signed generator permutation φ with the longest x-power first. Its shape is the syllable pattern of φ(W)
with the longest x-power replaced by K. Top shapes ("x-K-1" means x^{−(K−1)}):

| shape | cases | K | candidates | new from R37 exact | relator |
|---|---|---|---|---|---|
| 0 | 504 | 3, 5, 6 | F3, V20b, r35 | 389 | x^K y⁻¹ x⁻¹ y⁻¹ x y x^{−(K−1)} y² |
| 1 | 173 | 4, 6, 7 | F3, V20b, r35 | 126 | x^K y⁻¹ x⁻¹ y x⁻¹ y⁻¹ x^{−(K−1)} y² |
| 2 | 86 | 4, 6 | F3, V20B, V20b | 21 | x^K y⁻¹ x^{−(K−1)} y x⁻¹ y⁻² x^{−(K−1)} y |
| 3 | 65 | 4 | F3 | 25 | x^K y⁻¹ x⁻¹ y² x^K y⁻¹ x^{−(K−1)} y |
| 4 (W2) | 61 | 3, 5, 6 | F3, V20b, r35 | 0 | x^K y⁻¹ x⁻¹ y³ x y⁻¹ x^{−K} y⁻² |
| 7 | 46 | 5, 6 | V20c, r35 | 0 | x^K y⁻² x⁻¹ y² x^{−(K−1)} y⁻² x⁻¹ y² |
| 8 | 45 | 4, 6, 7 | F3, V20b, r35 | 0 | x^K y⁻¹ x y³ x⁻¹ y⁻¹ x^{−K} y⁻² |
| 15 | 27 | 4, 6, 7 | F3, V20b, r35 | 0 | x^K y⁻¹ x y⁻² x⁻¹ y⁴ x^{−K} y⁻² |

The full list, with the 93 multi-K shapes, is in `results/round38_uniform_classify.txt`.

**Frames.** Shapes 0 and 1 have exponent sums (1, 1) and (−1, 1). The substitution y = x^c t (c = −1 for shape 0,
c = +1 for shape 1) makes the relator's x-exponent sum 0. In that frame every partner then has x-exponent sum ±1, by
the abelianisation. Shapes 4, 8 and 15 already have x-sum 0 (c = 0). Words are then tokenised K-free over
{x, X, t, T, z, Z} with z = x^K (`round38_uniform_models.py: subst, tokenize`). Partner words become finitely many
*templates*:
- shape 0: 70 templates, 462 observed pair templates;
- shape 8: 12 templates, 29 pair templates;
- shape 15: 6 templates, 15 pair templates;
- shape 1: 36 templates, 161 pair templates.

## 2. Lemma L in Lean (question 2)

`lean/ACResearch/Round38/UniformLocal.lean` (about 850 lines; no sorry, no native_decide). It imports only
`Round24.Chirality` and Mathlib.

**Setting.**
- A geometry `G : Geo q f` has blocks q, a defect d, support points in `LP q f = (ZMod q × ℤ) ⊕ Fin f`, and a
  permutation σ of the support.
- Local model: x(j,a) = (j,a+1), z(j,a) = (j+1,a−d), t = σ on the support.
- Finite model at block length s, on `ZMod (q·s) ⊕ Fin f`: x is the shift by 1, z the shift by s − d (so z = x^K with
  K = s − d), and t is σ transported along the chart ι(j,a) = j·s + a (`Equiv.Perm.viaFintypeEmbedding`).

**Theorem (Lemma L).** Let u be a word with prefix x-offsets in [−R, R] whose near trajectories stay in the band
[omin − M, omax + M]. Both conditions are Bool checks that `decide` evaluates. Then for every s with
omax − omin + 2M < s:
1. the finite model acts on the chart image of the near region exactly as the local model (`near_equiv`);
2. a far point (j, a) is moved to (j + zsum, a + esum) (`far_run`).

Consequences, each Lean:
- `kill_of_local`: if zsum = esum = 0 and the local model fixes the near region, then u acts trivially.
- `fix_of_local`: a local fixed point stays fixed.
- `nofix_of_local`: if zsum = 0, esum = ±1 and there is no local fixed point in the near region, then u has no fixed
  point.

Together with `sep_of_fix`, a conjugacy-invariance lemma for any ρ : F₂ →* Perm α, this gives `Geo.sep_of_local`. For
every K with s = K + d above the bound, a relator W killed locally, a template u with a local fixed point and a
template v without one: u is conjugate to neither v nor v⁻¹ modulo W. The free-group words are `toF2 K` of the token
lists, so the theorem holds for every K at once. The Lean left action is matched to the right action by
ρ(x) = (xF)⁻¹ and ρ(t) = (tF)⁻¹.

**Model A (Round 37) ported.** In Lean, `modelA` is a `Geo 1 2` with d = −1 and the 5-cycle on {0, 2, 1, a, b}. Then
`modelA_sep_TpTm`: for k ≥ 12, T⁺ ≁ (T⁻)^{±1} modulo W2_k. `#print axioms` gives
[propext, Classical.choice, Quot.sound] for `kill_of_local`, `fix_of_local`, `nofix_of_local`, `sep_of_local` and
`modelA_sep_TpTm`. Build: `lake build ACResearch.Round38.UniformLocal` (about 1 min).

Of the permutation invariants, only fixed points are in Lean. Separations by other cycle types (models B, B′; class B vs the "other"
template in shape 0) are proved by Lemma L plus the symbolic cycle-type computation `Model.lemmaL_cycles` in Python
(computed). The symbolic and direct computations agree: 0 mismatches over models A and B, 25 block lengths per word
(`round38_uniform_models.py selftest`).

## 3. Shape 0: one model for every K (question 1, the 504-case shape)

**Relator.** W_K = x^K y⁻¹x⁻¹y⁻¹xy x^{−(K−1)} y². With ψ: y ↦ x⁻¹t,
ψ(W_K) = x^K t⁻² x t x^{−K} t x⁻¹ t (`W0L = z T T x t Z t X t`, exactly, no rotation).

**Model S0** (found by `round38_uniform_msearch.c`, geometry q = 2, d = 0, O = {1}, f = 1). On ℤ/2K ⊔ {o}:
- x is the shift fixing o;
- Z = x^K is the half-turn;
- T = t is the 3-cycle 1 → K+1 → o → 1, so y = x⁻¹t.

**Proof that S0 kills W_K for every K ≥ 2** (by hand; Lean for K ≥ 13 through Lemma L; direct check for
2 ≤ K ≤ 59).
- T³ = 1, Z² = 1, XZ = ZX and TZT = Z: Z swaps 1 and K+1 and fixes o.
- So ρ(ψ W_K) = Z T⁻² X T Z T X⁻¹ T = Z T X (TZT) X⁻¹ T = Z T X Z X⁻¹ T = Z T Z T = Z (TZT) = Z² = 1.

This is the permutation group of Round 37's U1 and of Round 36's Lemma R (ρ_k): X = the shift on ℤ/2K ⊔ {o} and T a
3-cycle (o, j, j+K), up to conjugation by the shift. U1 and ρ_k send y ↦ T; S0 sends y ↦ X⁻¹T, i.e. it is the same
representation seen in the frame y = x⁻¹t. So three recurring relator families (W2_k, Lemma R's W_k and shape 0) are
killed by one degree-(2K+1) family of pairs (X, T).

**Partners.** By Lemma L (symbolic), each of the 70 templates has, for all K above its bound (≤ 6), either:
- cycle type (1, 2K): class A, 53 templates, with a fixed point; or
- cycle type (K, K+1): class B, 16 templates; or
- cycle type (K−2, K+3): one template, `TTxtZtxTXXzzTxZZtz`.

Of the 462 observed pair templates, 460 pair a class-A template with a class-B one. The other two pair the
(K−2, K+3) template with class B, and their cycle types differ for every K. Direct evaluation for 3 ≤ K ≤ 40 confirms
every class, apart from the one template in the "other" class (at K = 3 its type is (1, 6)). So all 462 pair templates
are separated for every K ≥ 3 (computed: `round38_uniform_cover.py`, Lemma L bound ≤ 6 and direct check 3 ≤ K ≤ 6;
`round38_uniform_shape0.py 40`).

**Lean** (`lean/ACResearch/Round38/UniformShape0.lean`, about 12 s, imports `UniformLocal`).
- `S0_sep_all (K ≥ 13) (i : Fin 53) (j : Fin 17) (g)`: modulo ψ(W_K), the class-A template `A0 i` is conjugate to
  neither the fixed-point-free template `B0 j` nor its inverse.
- `S0_sep_orig`: the same modulo W_K itself, in the original generators (t = xy). It goes through
  ψ_W0 : ψ(W_K) = toF2 K W0L and the pull-back of normal closures.

The data are checked by `decide +kernel` (`A0_ok`, `B0_ok`; local fixed points, band conditions, no local fixed
point). `#print axioms`: [propext, Classical.choice, Quot.sound]. The Lean bound K ≥ 13 is cruder than the symbolic
bound because it uses one band M = 6 for all templates.

**Real cases.** `certificates/round38_uniform_sep.txt` has one PERM line per case. S0 is evaluated at the case's own K
(3, 5 or 6), pulled back to the case's original generators and restricted to the orbit of 0. Independent checks:
- `python3 experiments/round36_coord_sepcheck.py certificates/round38_uniform_sep.txt` gives **560 PERM OK, ALL OK**
  (504 shape-0 lines and the 56 lines of §4);
- `experiments/round38_uniform_verify0.py` evaluates the original words with y = x⁻¹t, without tokens or Lemma L:
  504/504 separated, and W_K is killed for 2 ≤ K ≤ 59.

These 504 cases were already separated by Round 36/37 certificates. What is new is that one model and one proof
cover the whole family for every K. So shape 0 gives no element of Ŝ outside D at any bound, for any candidate,
as long as the partners stay in these 70 templates.

## 4. Shapes 8 and 15 (partial), shape 1 (negative)

`experiments/round38_uniform_cover.py` gives the Lemma L classes, a per-pair threshold and a direct check below it
(`results/round38_uniform_models.txt`).

- **Shape 8** (x^K y⁻¹ x y³ x⁻¹ y⁻¹ x^{−K} y⁻², y = t). Models S8a and S8b: q = 4, d = 0, O = {0, 1}, f = 0, with
  t-images [0,3,6,1,2,7,4,5] and [0,3,4,1,6,7,2,5] on (block, offset) = (0,0), (0,1), (1,0), …. Both kill the relator
  for every s ≥ 5. They separate 24 of 29 pair templates (34 of 45 cases) for every K ≥ 3. Uncovered:
  - TTTTTTTTXtZtz / TTTXtZtz (1 case)
  - TTTTTXtZtz / TTTTTZtztx (3)
  - TTTTTXtZtz / TTZTzTx (3)
  - TTTTTZTzTx / TTTZtztx (1)
  - TTXTZTz / TTZTzTx (3)
- **Shape 15** (x^K y⁻¹ x y⁻² x⁻¹ y⁴ x^{−K} y⁻², y = t). Models S15a and S15b: q = 4, d = 1, O = {0, 1}, f = 0. They
  separate 12 of 15 pair templates (22 of 27 cases) for every K ≥ 3. Uncovered:
  - TTTTTTTTXtZtz / TTTTZxtz (1)
  - TTTTTTTTXtZtz / TTTXtZtz (1)
  - TTTTZxtz / TTTXtZtz (3)
- The 34 + 22 real cases covered have PERM lines in `certificates/round38_uniform_sep.txt` (checker OK). The other
  11 + 5 keep their Round 36/37 certificates.
- **Shape 1** (the Round 37 "47-case" shape, now 173 cases; y = x t; relator in translates
  t_K⁻¹ t_{K−1} t_{K−2}⁻¹ t_{−1} t_0). 56 geometries were searched exhaustively:
  - q ≤ 8;
  - offsets {0,1}, {0,1,2}, {−1,0,1}, {−1,0,1,2}, …;
  - f ≤ 4, support ≤ 10.

  No t kills the relator in any of them (`results/round38_uniform_models.txt`, batch logs). This is only a negative
  result for the model class; shape 1 remains without a uniform family.
- **Shape 2** (86 cases; exponent sums (1 − K, −1)). It needs the K-dependent frame y = x^{1−K} t = x z⁻¹ t, which
  is K-free in tokens; `round38_uniform_models.py` supports it as shape index 2. In that frame:
  - the relator is `TZxtXTzXTZxtz`;
  - there are 23 partner templates (all with z-sum 0 and e = ±1) and 84 pair templates.

  No t kills the relator in any of 42 geometries (q ≤ 8, support ≤ 10; batch 3 in `results/round38_uniform_models.txt`).
  This is again a negative result for the model class only.
- **Shapes 3 and 7 (not attempted; frame remarks).**
  - Shape 7 (46 cases) has exponent sums (−1, 0). No frame makes the generator carrying x^K a shift with relator
    exponent 0, so Lemma L-type models cannot kill it at all.
  - Shape 3 (65 cases) occurs only at K = 4.

## 5. W2_k: the partner families collapse, and "all m at once" (question 3)

**Conjugacies (Lean, `lean/ACResearch/Round38/UniformW2Conj.lean`, about 4 s).** With W2_k = x^k y x⁻¹ y⁻³ x y x^{−k} y²
and P(m, ε) = x^k y^ε x⁻¹ y^m x^{−k} y^ε, the following are free-group identities, proved by `group`:
- `P_identity`: P(m,+) = W2_k · y⁻² P(m+3,−) y².
- `Q_identity`: Q P(0,+)⁻¹ = c W2_k⁻¹ c⁻¹ with c = x^k y x⁻¹ x^{−k} y².
- `Qp_identity`: Q′ P(0,−)⁻¹ = c′ W2_k c′⁻¹ with c′ = x^k y⁻¹ x⁻¹ x^{−k}.
- `Tm_identity`: T⁻ = y P(0,+)⁻¹ y⁻¹; `Tp_identity`: T⁺ = y⁻¹ P(0,−)⁻¹ y.

Hence `P_conj`, `Q_conj`, `Qp_conj`, `Tm_conj` and `Tp_conj` (conjugacy modulo W2_k, every k, every m ∈ ℤ).
`#print axioms`: [propext, Classical.choice, Quot.sound].

In G_k every partner of the Round 37 shapes is conjugate to P(a,+)^{±1}:
- T⁺ ↦ P(−3,+)⁻¹, T⁻ ↦ P(0,+)⁻¹;
- Q ↦ P(0,+), Q′ ↦ P(−3,+);
- P(m,−) ↦ P(m−3,+).

The 61 real W2_k cases of Round 37 reduce to 15 distinct questions {a, b} ⊂ {−8, −5, −3, 0, 2, 5}. None has a = b.
The three Round 37 cases that only the small-k certificates separate are P(−2,−)/P(2,+), P(2,+)/P(−5,+) and
P(5,−)/P(−5,+). All three are the single question P(2,+) vs P(−5,+). These conjugacies are where an elimination could
come from. Suppose a frozen-family exploration meets W2_k with two partners of the same a on frames outside D, e.g.
P(m,+) and P(m+3,−), T⁻ and Q (a = 0), or T⁺ and Q′ (a = −3). Then u ~ v^{±1} holds with a Lean proof, and the
candidate is eliminated once the frames and the closure are certified by the coordinator verifiers. **No such case is
known**, so no certificate was built.

**Residue classification (computed, `results/round38_uniform_w2m.txt`).**
- In U1, A, B and B′ the cycle type of P(m, ε) for large k depends only on (m mod ord y, ε), with ord y = 3, 5, 6.
- The 60 pairs (m mod 30, ε), together with T^±, Q and Q′, fall into 20 joint classes. For example:
  - {P(0,−), P(27,+), T⁺, Q′};
  - {P(0,+), P(3,−), P(24,+), P(27,−), T⁻, Q};
  - {P(14,+), P(17,−), P(19,+), P(20,+), P(22,−), P(23,−), P(25,+), P(28,−)}.
- Two partners are split by some model, for all k ≥ 7, iff their joint classes differ. The Lemma L bound is k ≥ 7;
  different labels differ for all k ≥ 6.
- Every class contains each P(m,+) together with P(m+3,−), which the Lean conjugacy explains. The remaining
  coincidences (e.g. P(0,+)/P(−6,+), P(2,+)/P(7,+), P(1,+)/P(−4,+)) are open.

**A model with y of order 7 or 8 (computed, negative).** `round38_uniform_w2m.py search` searched exhaustively over
186 q-block geometries for W2_k: q ≤ 8, offsets up to width 4, f ≤ 6, support ≤ 10. All 878 solutions that pass
Lemma L have ord(y) ∈ {3, 5, 6} (590 / 254 / 34). No model of this class splits P(m,ε) from P(m+30,ε).

**SL(2,p) (computed, `round38_uniform_sl2m.py`, `results/round38_uniform_sl2m.txt`).**
- For fixed k, every pair (A, B) ∈ SL(2,p)² was tested, with B a class representative of order not dividing 30 and
  (A, B) irreducible (tr[A,B] ≠ 2). Primes p ≤ 47 were used for k = 3, 5, 6; a second run for k = 5, 6 used
  53 ≤ p ≤ 67.
- For such a rep, tr P(m,+) depends only on m mod n, n = ord(B). P(m,+) is conjugate neither to P(m+30,+) nor to its
  inverse whenever tr P(m,+) ≠ tr P(m+30,+), because traces are class invariants and tr U⁻¹ = tr U. The residues
  split by several reps are combined modulo the lcm of their orders.
- **k = 3:** one rep in SL(2,41) (A = (1,7;22,32) with ord 42; B = (0,1;40,3) with ord 20) splits all 20 residues.
  So in G_3, P(m,+) ≁ P(m+30,+)^{±1} for every m ∈ ℤ. Since W2_k(A,B) and P(m,+)(A,B) depend only on k mod 42, the
  same holds for every k ≡ 3 (mod 42).
  - Certificates: 20 MAT lines (`certificates/round38_uniform_w2m_sl2.txt`), one per residue m mod 20 with u = P(m,+)
    and v = P(m+30,+).
  - The coordinator checker `round36_coord_sepcheck.py` reports 20 MAT OK, ALL OK.
  - The group is SL(2,41), given by explicit matrices; no GAP image is involved.
  - **Lean:** `lean/ACResearch/Round38/UniformW2SL2.lean` (about 12 s). It defines ρ : F₂ →* GL(2, ZMod 41) with
    x ↦ A, y ↦ B (the unit group of 2×2 matrices; A and B have determinant 1), and proves ρ(W2_3) = 1 and B^20 = 1 by `decide +kernel`. The 20 trace inequalities `trace_check`
    are also by `decide +kernel`; trace invariance comes from `Matrix.trace_mul_cycle`. Theorems:
    - `sep_P30 (m : ℤ) (g)`: g P(m,+) g⁻¹ P(m+30,+)^{∓1} ∉ ⟨⟨W2_3⟩⟩;
    - `sep_P30_minus`: the same for the sign −, through `P_conj`.

    `#print axioms`: [propext, Classical.choice, Quot.sound].
- **k = 6:** SL(2,17) with ord(y) = 9 and SL(2,43) with ord(y) = 21 split every m ≢ 15 (mod 63).
- **k = 5:** SL(2,19), SL(2,59) and SL(2,67), with ord(y) = 9, 29 and 33, together split every m ≢ 1419 (mod 2871).
  SL(2,19) alone splits every m ≢ 6 (mod 9).
- Reps with ord(y) = 7 (k = 6; p = 13, 29) split nothing: in them tr P(m,+) does not depend on m.
- So "P(m,ε) ~ P(m+30,ε)?" is **answered negatively for k = 3**: for every m and both signs (Lean), and by
  periodicity of the same quotient for every k ≡ 3 (mod 42) (computed). For k = 5 and 6 it is answered negatively
  outside one residue class. It is open for m ≡ 1419 (mod 2871) at k = 5, for m ≡ 15 (mod 63) at k = 6, and uniformly
  in k. Since P(m,−) ~ P(m−3,+), the sign ε = − reduces to ε = +.

## 6. What is and is not shown

**Shown.**
- Lean: Lemma L for arbitrary q-block geometries; model A for k ≥ 12; shape 0 for K ≥ 13 (460 of 462 observed pair
  templates, 502 of 504 cases); the W2_k collapse conjugacies; P(m,±) ≁ P(m+30,±)^{±1} in G_3 for every m.
- Computed with an independent check (coordinator checker on 560 PERM lines; direct evaluation; Lemma L symbolic vs
  direct):
  - shape 0, all 462 pair templates for every K ≥ 3;
  - shapes 8 and 15, 24/29 and 12/15 pair templates for every K ≥ 3.
- In particular the largest recurring shape (504 of 3,022 cases, F₃/V20b/V22) gives no elimination at any bound
  through its observed partner templates.

**Not shown.**
- No disproof, no elimination, no Ŝ finiteness.
- Shapes 1, 2, 3, 7, and the uncovered pairs of 8 and 15, have no uniform family.
- New partner templates at larger bounds need their own check. For shape 0 a new template is covered as soon as its
  S0 class differs from its partner's.
- The W2_k question P(a,+) vs P(b,+)^{±1} for a ≡ b (mod 30), apart from the SL(2,p) splits above (complete only for b = a + 30
  at k = 3, and k ≡ 3 mod 42).
- In Lean only the fixed-point invariant (q-block models) and the SL(2,41) trace invariant (k = 3) are used.
  Cycle-type separations (B, B′, the "other" template) and small K rest on computation and certificates.

## 7. Reproduction and files

All heavy jobs ran as `nice -n 10 bash -c 'ulimit -v 3000000; …'`. Each took under 2 minutes, except the SL(2,p)
runs: about 5 min for p ≤ 47 and about 13 min for 53 ≤ p ≤ 67.
1. `python3 experiments/round38_uniform_classify.py --top 20 > results/round38_uniform_classify.txt`
2. `gcc -O2 -o msearch38 experiments/round38_uniform_msearch.c`. The search driver
   `python3 experiments/round38_uniform_models.py search SHAPE q d f O` expects the binary at
   `/tmp/claude-0/s/481689775154/scratchpad/uniform38/msearch38` (path in `search()`). Also `… words SHAPE` and
   `… selftest`.
3. `python3 experiments/round38_uniform_shape0.py 40 --lean FILE` writes `results/round38_uniform_shape0.txt` and the
   Lean data block of `UniformShape0.lean`.
4. `python3 experiments/round38_uniform_cover.py` writes the first part of `results/round38_uniform_models.txt`. The
   search logs of shapes 1, 8, 15 (batches 1, 2) and of shape 2 (batch 3) are appended below it.
5. `python3 experiments/round38_uniform_certs.py > certificates/round38_uniform_sep.txt`, then
   `python3 experiments/round36_coord_sepcheck.py certificates/round38_uniform_sep.txt` (560 PERM OK, ALL OK).
6. `python3 experiments/round38_uniform_w2m.py classify` and `… search` write `results/round38_uniform_w2m.txt`.
7. `python3 experiments/round38_uniform_sl2m.py fixed 3,5,6 13,17,19,23,29,31,37,41,43,47 --cert FILE` writes
   `results/round38_uniform_sl2m.txt` and the k = 3 MAT lines (`certificates/round38_uniform_w2m_sl2.txt`). Then
   `python3 experiments/round36_coord_sepcheck.py certificates/round38_uniform_w2m_sl2.txt` reports 20 MAT OK.
   Second run (k = 5, 6): `… fixed 5,6 17,19,43,53,59,61,67`; its output is appended to `results/round38_uniform_sl2m.txt`.
8. Lean:
   ```
   export PATH=$HOME/.elan/bin:$PATH; cd lean
   lake build ACResearch.Round38.UniformLocal
   lake env lean ACResearch/Round38/UniformShape0.lean
   lake env lean ACResearch/Round38/UniformW2Conj.lean
   lake build ACResearch.Round38.UniformW2Conj
   lake env lean ACResearch/Round38/UniformW2SL2.lean
   ```

**Files.**
- Experiments: `experiments/round38_uniform_{classify.py, msearch.c, models.py, shape0.py, cover.py, certs.py, verify0.py,
  w2m.py, sl2m.py}`.
- Results: `results/round38_uniform_{classify, shape0, models, w2m, sl2m}.txt`.
- Certificates: `certificates/round38_uniform_sep.txt` (560 PERM) and `certificates/round38_uniform_w2m_sl2.txt` (20 MAT).
- Lean: `lean/ACResearch/Round38/{UniformLocal, UniformShape0, UniformW2Conj, UniformW2SL2}.lean`.

## 8. Leads for Round 39

1. **The U1/ρ_k family against every shape and frame.** One degree-(2K+1) representation kills W2_k, Lemma R's W_k and
   shape 0. Test x ↦ shift on ℤ/2K ⊔ {o} with y ↦ x^c·(3-cycle) or x^c·(other local permutations), for all
   frames c, against all 93 multi-K shapes. Port the hits to Lean with `sep_of_local`, which needs only data and
   `decide`.
2. **Mine conjugacy identities like `P_identity`.** For each multi-K shape, search for free-group identities
   u = W·(g v g⁻¹) between partner templates, e.g. by short conjugators. They collapse families: on W2_k everything
   reduces to P(a,+). They are also the only route to an elimination here. A case pairing P(m,+) with P(m+3,−), T⁻
   with Q, or T⁺ with Q′ on frames outside D would be a Lean-proved conjugacy.
3. **Shapes 1 and 2, and the W2 residue gaps.** Shapes 1 and 2 (259 cases) resist every q-block model tried. Try
   SL(2,p) traces per K (Round 36 found SL(2) separations for almost all cases) and the k-free SL(2,ℂ) curve. For
   W2_k, aim for k-uniform SL(2,p) families. One SL(2,41) rep already covers every k ≡ 3 (mod 42); covering all
   residues of k mod ord(x) with finitely many reps would settle P(m,ε) vs P(m+30,ε) for every k. The residual classes
   are m ≡ 1419 (mod 2871) at k = 5 and m ≡ 15 (mod 63) at k = 6.
