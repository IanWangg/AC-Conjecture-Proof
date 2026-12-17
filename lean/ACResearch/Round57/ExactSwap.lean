import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Order.Basic
import Mathlib.Tactic

/-!
# Round 57, track exact (research/round-57-exact.md §§1, 2, 4)

**Part 1 (§1): the arithmetic of the swapped tiling test.**  A reduced annular diagram `M` for a U3SITE pair `(u, v)` with `σ`
v-shells and `τ ≤ 1` u-shells is read with the two boundary components exchanged (`z ↦ 1/z`): the outer word is `u^{±1}` with
`σ' = τ` shells, the inner word is `v^{∓1}` with `τ' = σ` shells.  Proposition G^{U,O} (Round 55 §5.2) holds in this reading for
`σ' ≤ 2`, `τ' ≤ 2`, because each of its exclusions is "a disc cut off on one side needs at least three positive cells of that side":
pockets (`2 + k ≥ 3`, `swap_pocket`, `swap_two_run`), discs hanging off the inner word (`6 ≤ 2 + 1 + τ'`, `swap_hang`), bead
regions holding both corners (`2 + i ≤ s`, `swap_corner`).  The doubled budget is `2σ' + 2τ' ≤ 6` (`swap_budget`); `cases_cover`
is the case split of the certification (τ = 0 by DR₂ with the U3SITE stop removed, τ = 1 and σ ≤ 2 by the swapped test, σ = 3 by
weak C3 and separation).  Lemma W (a degree-3 junction between an S or B tile and a one-edge side of a C, DL or DR tile forces an
inner vertex of degree ≥ 3 + k, not a corner): `lemmaW_defect`, `lemmaW_run`, `lemmaW_budget2`.  `shapes_ok`: the twenty
`(n, m, P₂, P₃, L)` shapes of the 112 U3SITE pairs (independent recomputation `round57_exact_check.py`) have `2P₂ < n` and
`σ_max = 3` (`3(n − P₃) ≤ L < 4(n − P₃)`).

**Part 2 (§§1, 2): four permutation certificates.**  For `W` and the pairs `(u, v)` below, `x ↦ X`, `y ↦ Y` (permutations of
`Fin k`, points acted on from the right, letters read left to right, as `round48_exact_sepcheck.py`) satisfies `W ↦ id`
(`relW_*`), and `u^e`, `v^e` have different numbers of fixed points (`fix_*`, `e ∈ {1, 3}`).  That number is a class function of
`S_k` and is the same for `g⁻¹`, so `v` is conjugate neither to `u` nor to `u⁻¹` in `⟨x, y | W⟩` (that step is on paper).
Certificates a–c: the three weak-C3 words of the V20b bwl 25 / 26 U3SITE pairs that PSL(2, p), p ≤ 151, does not separate;
certificate d: the E562 bwl 34 word that PSL(2, p), p ≤ 61, does not separate (§2).
No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round57.ExactSwap

/-- Swapped budget: `σ' = τ ≤ 1` outer shells (on `u`), `τ' = σ ≤ 2` inner shells (on `v`): doubled budget `2σ' + 2τ' ≤ 6`. -/
theorem swap_budget (σ' τ' : ℕ) (h1 : σ' ≤ 1) (h2 : τ' ≤ 2) : 2 * σ' + 2 * τ' ≤ 6 := by
  omega

/-- A pocket cut off on either side by a path of `k ≥ 1` interior edges carries curvature `2 + k ≥ 3`, all from shells of that
side; in the swapped reading a side has at most `2` shells. -/
theorem swap_pocket (S k : ℕ) (hS : S ≤ 2) (hk : 1 ≤ k) (h : S = 2 + k) : False := by
  omega

/-- Round 54's two-run identity `6 = S + 4 − k` (`k ≥ 1`, `u3_two_urun`) with `S ≤ 2` in place of `S ≤ 1`. -/
theorem swap_two_run (S k : ℤ) (hS : S ≤ 2) (hk : 1 ≤ k) (h : 6 = S + 4 - k) : False := by
  omega

/-- Round 55's (U4) in the swapped reading: a disc hanging off the inner word needs `6 ≤ 2 + 1 + τ'` (attachment vertex `≤ 2`,
the region at it `≤ 1`, inner shells `≤ τ'`), impossible for `τ' ≤ 2`. -/
theorem swap_hang (τ' : ℕ) (h : τ' ≤ 2) (h6 : 6 ≤ 2 + 1 + τ') : False := by
  omega

/-- Round 55's (U2) in the swapped reading: a bead region holding both corners has `i ≥ 1` interior edges; the disc cut off by
a path of them needs `2 + i` positive cells on its side (`u3_corner_u_side` with `τ ≤ 2`). -/
theorem swap_corner (s i : ℕ) (hs : s ≤ 2) (hi : 1 ≤ i) (h : 2 + i ≤ s) : False := by
  omega

/-- The case split of the certification of a U3SITE pair (`σ ≤ σ_max = 3`, `τ ≤ τ_max = 1`). -/
theorem cases_cover (σ τ : ℕ) (hs : σ ≤ 3) (ht : τ ≤ 1) :
    (σ ≤ 2 ∧ τ = 0) ∨ (σ ≤ 2 ∧ τ = 1) ∨ σ = 3 := by
  omega

/-- Lemma W: a non-corner inner vertex of degree `d ≥ 3 + k` has doubled defect `2(d − 3) ≥ 2k`, which no tile charge counts. -/
theorem lemmaW_defect (d k : ℕ) (h : 3 + k ≤ d) : 2 * k ≤ 2 * (d - 3) := by
  omega

/-- Lemma W: if the forced vertex were a corner, or two forced edges met at a vertex of degree 4, the S or B region would have one
outer run and at most two interior edges, so its run would be `≥ n − P₂ > n/2` (`2P₂ < n`): not Dehn-reduced. -/
theorem lemmaW_run (n P2 run : ℕ) (h2 : 2 * P2 < n) (hrun : n - P2 ≤ run) (hD : 2 * run ≤ n) : False := by
  omega

/-- Lemma W at doubled budget `2 = 2·1 + 2·0` (`σ' = 1`, `τ' = 0`): one forced wild vertex (`+4`) does not fit. -/
theorem lemmaW_budget2 (c : ℕ) (hc : 4 ≤ c) : ¬ (c ≤ 2 * 1 + 2 * 0) := by
  omega

/-- The `(n, m, P₂, P₃, L)` shapes of the 70 + 21 + 21 U3SITE pairs (`round57_exact_check.py`, `results/round57_exact_check.txt`). -/
def shapes : List (ℕ × ℕ × ℕ × ℕ × ℕ) :=
  [(21, 5, 9, 14, 26), (21, 5, 9, 14, 27), (21, 6, 8, 14, 26), (21, 6, 8, 14, 27), (23, 7, 10, 16, 26), (23, 7, 10, 16, 27),
   (23, 7, 9, 16, 26), (23, 7, 9, 16, 27), (25, 6, 12, 17, 27), (25, 7, 10, 17, 27), (25, 7, 11, 17, 27), (25, 8, 10, 18, 26),
   (25, 8, 10, 18, 27), (27, 7, 13, 19, 27), (27, 8, 11, 19, 27), (27, 8, 12, 19, 27), (27, 9, 11, 20, 27), (27, 9, 12, 19, 27),
   (27, 9, 12, 20, 27), (27, 9, 13, 20, 27)]

/-- Every shape has `m ≤ P₂`, `2P₂ < n`, and `σ_max = 3`: three disjoint shell runs of length `≥ n − P₃` fit in `L`, four do not. -/
theorem shapes_ok : shapes.all (fun s => decide (s.2.1 ≤ s.2.2.1) && decide (2 * s.2.2.1 < s.1) &&
    decide (3 * (s.1 - s.2.2.2.1) ≤ s.2.2.2.2) && decide (s.2.2.2.2 < 4 * (s.1 - s.2.2.2.1))) = true := by
  decide

end ACResearch.Round57.ExactSwap

namespace ACResearch.Round57.ExactPerm

/-! Certificate a: `W = xxxxxxyXXXXXyXYXYYYXY`, `u = xyxyxyxyxyyy`, `v = XXYXYYYXYXXYXYYYXYxyXYXYYY`, `k = 10`, power 3 -/
def X_a : Fin 10 → Fin 10 := ![0, 3, 6, 7, 1, 4, 2, 9, 5, 8]
def Xi_a : Fin 10 → Fin 10 := ![0, 4, 6, 1, 5, 8, 2, 3, 9, 7]
def Y_a : Fin 10 → Fin 10 := ![1, 5, 0, 2, 9, 7, 8, 6, 3, 4]
def Yi_a : Fin 10 → Fin 10 := ![2, 0, 3, 8, 9, 1, 7, 5, 6, 4]
def step_a (j : Fin 10) (c : Fin 4) : Fin 10 := if c = 0 then X_a j else if c = 1 then Xi_a j else if c = 2 then Y_a j else Yi_a j
def act_a (w : List (Fin 4)) (i : Fin 10) : Fin 10 := w.foldl step_a i
def W_a : List (Fin 4) := [0, 0, 0, 0, 0, 0, 2, 1, 1, 1, 1, 1, 2, 1, 3, 1, 3, 3, 3, 1, 3]
def u_a : List (Fin 4) := [0, 2, 0, 2, 0, 2, 0, 2, 0, 2, 2, 2]
def v_a : List (Fin 4) := [1, 1, 3, 1, 3, 3, 3, 1, 3, 1, 1, 3, 1, 3, 3, 3, 1, 3, 0, 2, 1, 3, 1, 3, 3, 3]
theorem inv_a : (∀ i, Xi_a (X_a i) = i) ∧ (∀ i, Yi_a (Y_a i) = i) := by decide
theorem relW_a : ∀ i, act_a W_a i = i := by decide
set_option maxRecDepth 20000 in
theorem fix_a : (Finset.univ.filter (fun i => act_a (u_a ++ u_a ++ u_a) i = i)).card = 0 ∧
    (Finset.univ.filter (fun i => act_a (v_a ++ v_a ++ v_a) i = i)).card = 6 := by decide

/-! Certificate b: `W = xxxxxxyXXXXXyXYYYXYXY`, `u = xyxyxyxyxyyy`, `v = XXYXYYYXYXXYYYXYXYxyXYYYXY`, `k = 9`, power 1 -/
def X_b : Fin 9 → Fin 9 := ![0, 2, 4, 1, 5, 7, 3, 6, 8]
def Xi_b : Fin 9 → Fin 9 := ![0, 3, 1, 6, 2, 4, 7, 5, 8]
def Y_b : Fin 9 → Fin 9 := ![1, 0, 4, 5, 8, 2, 6, 3, 7]
def Yi_b : Fin 9 → Fin 9 := ![1, 0, 5, 7, 2, 3, 6, 8, 4]
def step_b (j : Fin 9) (c : Fin 4) : Fin 9 := if c = 0 then X_b j else if c = 1 then Xi_b j else if c = 2 then Y_b j else Yi_b j
def act_b (w : List (Fin 4)) (i : Fin 9) : Fin 9 := w.foldl step_b i
def W_b : List (Fin 4) := [0, 0, 0, 0, 0, 0, 2, 1, 1, 1, 1, 1, 2, 1, 3, 3, 3, 1, 3, 1, 3]
def u_b : List (Fin 4) := [0, 2, 0, 2, 0, 2, 0, 2, 0, 2, 2, 2]
def v_b : List (Fin 4) := [1, 1, 3, 1, 3, 3, 3, 1, 3, 1, 1, 3, 3, 3, 1, 3, 1, 3, 0, 2, 1, 3, 3, 3, 1, 3]
theorem inv_b : (∀ i, Xi_b (X_b i) = i) ∧ (∀ i, Yi_b (Y_b i) = i) := by decide
theorem relW_b : ∀ i, act_b W_b i = i := by decide
theorem fix_b : (Finset.univ.filter (fun i => act_b (u_b) i = i)).card = 3 ∧
    (Finset.univ.filter (fun i => act_b (v_b) i = i)).card = 1 := by decide

/-! Certificate c: `W = xxxxxxyXXXXXyXYYYXYXY`, `u = xyxyxyxyxyyy`, `v = XXYYYXYXYXXYYYXYXYxyXYYYXY`, `k = 10`, power 1 -/
def X_c : Fin 10 → Fin 10 := ![0, 2, 4, 1, 8, 7, 5, 3, 9, 6]
def Xi_c : Fin 10 → Fin 10 := ![0, 3, 1, 7, 2, 6, 9, 5, 4, 8]
def Y_c : Fin 10 → Fin 10 := ![1, 0, 5, 3, 9, 7, 2, 8, 6, 4]
def Yi_c : Fin 10 → Fin 10 := ![1, 0, 6, 3, 9, 2, 8, 5, 7, 4]
def step_c (j : Fin 10) (c : Fin 4) : Fin 10 := if c = 0 then X_c j else if c = 1 then Xi_c j else if c = 2 then Y_c j else Yi_c j
def act_c (w : List (Fin 4)) (i : Fin 10) : Fin 10 := w.foldl step_c i
def W_c : List (Fin 4) := [0, 0, 0, 0, 0, 0, 2, 1, 1, 1, 1, 1, 2, 1, 3, 3, 3, 1, 3, 1, 3]
def u_c : List (Fin 4) := [0, 2, 0, 2, 0, 2, 0, 2, 0, 2, 2, 2]
def v_c : List (Fin 4) := [1, 1, 3, 3, 3, 1, 3, 1, 3, 1, 1, 3, 3, 3, 1, 3, 1, 3, 0, 2, 1, 3, 3, 3, 1, 3]
theorem inv_c : (∀ i, Xi_c (X_c i) = i) ∧ (∀ i, Yi_c (Y_c i) = i) := by decide
theorem relW_c : ∀ i, act_c W_c i = i := by decide
theorem fix_c : (Finset.univ.filter (fun i => act_c (u_c) i = i)).card = 0 ∧
    (Finset.univ.filter (fun i => act_c (v_c) i = i)).card = 1 := by decide

/-! Certificate d: `W = xxxyxxxyXXYYYXyXXXYXXXyyxYxxyyXYY`, `u = xyyyxYY`, `v = XXYYYXyyXXYYYXyyXXYYYXyyxYxyyyXXyy`, `k = 10`, power 3 -/
def X_d : Fin 10 → Fin 10 := ![0, 3, 4, 1, 7, 2, 5, 9, 8, 6]
def Xi_d : Fin 10 → Fin 10 := ![0, 3, 5, 1, 2, 6, 9, 4, 8, 7]
def Y_d : Fin 10 → Fin 10 := ![1, 3, 0, 4, 6, 8, 2, 7, 9, 5]
def Yi_d : Fin 10 → Fin 10 := ![2, 0, 6, 1, 3, 9, 4, 7, 5, 8]
def step_d (j : Fin 10) (c : Fin 4) : Fin 10 := if c = 0 then X_d j else if c = 1 then Xi_d j else if c = 2 then Y_d j else Yi_d j
def act_d (w : List (Fin 4)) (i : Fin 10) : Fin 10 := w.foldl step_d i
def W_d : List (Fin 4) := [0, 0, 0, 2, 0, 0, 0, 2, 1, 1, 3, 3, 3, 1, 2, 1, 1, 1, 3, 1, 1, 1, 2, 2, 0, 3, 0, 0, 2, 2, 1, 3, 3]
def u_d : List (Fin 4) := [0, 2, 2, 2, 0, 3, 3]
def v_d : List (Fin 4) := [1, 1, 3, 3, 3, 1, 2, 2, 1, 1, 3, 3, 3, 1, 2, 2, 1, 1, 3, 3, 3, 1, 2, 2, 0, 3, 0, 2, 2, 2, 1, 1, 2, 2]
theorem inv_d : (∀ i, Xi_d (X_d i) = i) ∧ (∀ i, Yi_d (Y_d i) = i) := by decide
theorem relW_d : ∀ i, act_d W_d i = i := by decide
set_option maxRecDepth 20000 in
theorem fix_d : (Finset.univ.filter (fun i => act_d (u_d ++ u_d ++ u_d) i = i)).card = 1 ∧
    (Finset.univ.filter (fun i => act_d (v_d ++ v_d ++ v_d) i = i)).card = 4 := by decide

end ACResearch.Round57.ExactPerm

#print axioms ACResearch.Round57.ExactPerm.inv_a
#print axioms ACResearch.Round57.ExactPerm.relW_a
#print axioms ACResearch.Round57.ExactPerm.fix_a
#print axioms ACResearch.Round57.ExactPerm.inv_b
#print axioms ACResearch.Round57.ExactPerm.relW_b
#print axioms ACResearch.Round57.ExactPerm.fix_b
#print axioms ACResearch.Round57.ExactPerm.inv_c
#print axioms ACResearch.Round57.ExactPerm.relW_c
#print axioms ACResearch.Round57.ExactPerm.fix_c
#print axioms ACResearch.Round57.ExactPerm.inv_d
#print axioms ACResearch.Round57.ExactPerm.relW_d
#print axioms ACResearch.Round57.ExactPerm.fix_d
#print axioms ACResearch.Round57.ExactSwap.swap_budget
#print axioms ACResearch.Round57.ExactSwap.swap_pocket
#print axioms ACResearch.Round57.ExactSwap.swap_two_run
#print axioms ACResearch.Round57.ExactSwap.swap_hang
#print axioms ACResearch.Round57.ExactSwap.swap_corner
#print axioms ACResearch.Round57.ExactSwap.cases_cover
#print axioms ACResearch.Round57.ExactSwap.lemmaW_defect
#print axioms ACResearch.Round57.ExactSwap.lemmaW_run
#print axioms ACResearch.Round57.ExactSwap.lemmaW_budget2
#print axioms ACResearch.Round57.ExactSwap.shapes_ok
