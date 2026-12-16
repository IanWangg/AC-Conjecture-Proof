import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum
import Mathlib.Data.List.GetD

/-!
# Round 51, track en: run-locality and the pumping count (research/round-51-en.md §1)

Syllables of `Q = ℤ/5 ∗ ℤ/2`: `k ∈ {1,2,3,4}` is `a^k`, `5` is `b` (the encoding of `experiments/round51_en_*.py`);
weights `|a^k| = min(k, 5 − k)`, `|b| = 1`.  Letter images `x ↦ a³ba²ba³b`, `X ↦ ba²ba³ba²`, `y ↦ ba²`, `Y ↦ a³b`.
A stack is a list with its top first; `red` is the left-to-right stack reduction.

* `loss_xy`, `loss_XY`, `loss_yx`, `loss_YX`, `free_xY`, `free_Xy`, `free_Yx`, `free_yX`: the junction losses
  (6, 6, 6, 6, 0, 0, 0, 0) of the eight mixed letter pairs.
* `xX_cancels`, `Xx_cancels`: a fully cancelled letter costs exactly `18` (its own 9 and the partner's 9).
* `image_merge_loss`: an image `a`-syllable merging with any `a`-syllable loses `≥ 1`.
* `merge_loss`, `group_merge_loss`, `free_merge`: two image `a`-syllables merge with loss `≥ 3`; a group of `m ≥ 2` image
  `a`-syllables merged into one syllable loses `≥ 2` (a single merge of two merged syllables can be free: `a · a = a²`).
* `budget_identity`: `9C − K = 221` for `C = 2n + 22`, `K = 18n − 23`; `key_weight`: `K = 9(n−2) + 10 + 9(n−3) + 12`.
* `run_locality`: with cyclic loss `Λ ≤ 221 − 6f`, `f ≥ 2`, the fully cancelled letters of all runs satisfy
  `18(l + r) ≤ Λ ⇒ l + r ≤ 11`; `reach_le_12`: a junction reaches at most `11 + 1 = 12` periods into a run.
* `one_bridge`: two bridges cost `≥ 2 · 126 > 221` (minimal bridge cost 126 from `results/round51_en_bridge.txt`).
* `chain_sumset`: `{a + s : a ≤ k, s ≤ c} = {0, …, k + c}` (a chain of `c + 1` profiles grows by one per pump step).
* `eplus_x`, `eplus_X` (§1.7): with Round 50's tables `costx`, `costX` and the bridge table, for `n ≥ 12` no word of
  `S(n)` can have all its c-literal `x` (resp. `X`) in runs with only one c-literal letter.
* `count_formula`: summing `|P_i| + k` over 500 chains and `|P_i|` over the other configurations gives `4904 + 500 k`.

All proofs use `decide`, `omega`, `simp` (kernel-checked; no `sorry`, no `native_decide`).
-/

namespace ACResearch.Round51.EnRun

/-- weight of a syllable (`5` = `b`) -/
def wt (s : Nat) : Nat := if s = 5 then 1 else min s (5 - s)

/-- push one syllable onto a stack (top first): `b·b = 1`, `a^h a^s = a^{h+s}` -/
def push (st : List Nat) (s : Nat) : List Nat :=
  match st with
  | [] => [s]
  | h :: tl =>
    if (h = 5) = (s = 5) then
      (if s = 5 then tl else (if (h + s) % 5 = 0 then tl else ((h + s) % 5) :: tl))
    else s :: h :: tl

/-- left-to-right stack reduction -/
def red (l : List Nat) : List Nat := l.foldl push []

def weight (l : List Nat) : Nat := (l.map wt).sum

def imx : List Nat := [3, 5, 2, 5, 3, 5]
def imX : List Nat := [5, 2, 5, 3, 5, 2]
def imy : List Nat := [5, 2]
def imY : List Nat := [3, 5]

theorem w_imx : weight imx = 9 := by decide
theorem w_imX : weight imX = 9 := by decide
theorem w_imy : weight imy = 3 := by decide
theorem w_imY : weight imY = 3 := by decide

theorem loss_xy : weight (red (imx ++ imy)) = 12 - 6 := by decide
theorem loss_XY : weight (red (imX ++ imY)) = 12 - 6 := by decide
theorem loss_yx : weight (red (imy ++ imx)) = 12 - 6 := by decide
theorem loss_YX : weight (red (imY ++ imX)) = 12 - 6 := by decide
theorem free_xY : weight (red (imx ++ imY)) = 12 := by decide
theorem free_Xy : weight (red (imX ++ imy)) = 12 := by decide
theorem free_Yx : weight (red (imY ++ imx)) = 12 := by decide
theorem free_yX : weight (red (imy ++ imX)) = 12 := by decide

/-- a fully cancelled letter costs exactly 18 -/
theorem xX_cancels : red (imx ++ imX) = [] := by decide
theorem Xx_cancels : red (imX ++ imx) = [] := by decide

/-- the powers of a letter are reduced: no loss inside a run -/
theorem run_xx : weight (red (imx ++ imx ++ imx)) = 27 := by decide
theorem run_XX : weight (red (imX ++ imX ++ imX)) = 27 := by decide

/-- merging two image `a`-syllables (`a²` or `a³`) loses at least 3 -/
theorem merge_loss : ∀ h s : Fin 5, (h.val = 2 ∨ h.val = 3) → (s.val = 2 ∨ s.val = 3) →
    min ((h.val + s.val) % 5) (5 - (h.val + s.val) % 5) + 3 ≤ min h.val (5 - h.val) + min s.val (5 - s.val) := by
  decide

/-- an image `a`-syllable (`a²`, `a³`) merging with any `a`-syllable loses at least 1: partial interactions of a run
letter cost `≥ 1` -/
theorem image_merge_loss : ∀ h s : Fin 5, h.val ≠ 0 → (s.val = 2 ∨ s.val = 3) →
    min ((h.val + s.val) % 5) (5 - (h.val + s.val) % 5) + 1 ≤ min h.val (5 - h.val) + min s.val (5 - s.val) := by
  decide

/-- a group of `m ≥ 2` image `a`-syllables (weight 2 each) merged into one syllable `a^r` loses `2m − |a^r| ≥ 2`
(merges of two merged syllables can be free, e.g. `a · a = a²`, so losses are counted per group) -/
theorem group_merge_loss (m : Nat) (r : Fin 5) (hm : 2 ≤ m) : min r.val (5 - r.val) + 2 ≤ 2 * m := by
  have : min r.val (5 - r.val) ≤ 2 := by
    rcases r with ⟨v, hv⟩
    interval_cases v <;> simp
  omega

/-- the free merge `a · a = a²` (so the per-group count above is needed) -/
theorem free_merge : min ((1 + 1) % 5) (5 - (1 + 1) % 5) = min 1 (5 - 1) + min 1 (5 - 1) := by decide

theorem budget_identity (n : Int) : 9 * (2 * n + 22) - (18 * n - 23) = 221 := by ring

theorem key_weight (n : Int) : 9 * (n - 2) + 10 + 9 * (n - 3) + 12 = 18 * n - 23 := by ring

/-- run-locality arithmetic: `18 (l + r) ≤ Λ ≤ 221 − 6 f` with `f ≥ 2` forces `l + r ≤ 11` -/
theorem run_locality (l r f Λ : Nat) (hf : 2 ≤ f) (hΛ : Λ + 6 * f ≤ 221) (h : 18 * (l + r) ≤ Λ) : l + r ≤ 11 := by
  omega

theorem reach_le_12 (l f Λ : Nat) (hf : 2 ≤ f) (hΛ : Λ + 6 * f ≤ 221) (h : 18 * l ≤ Λ) : l + 1 ≤ 12 := by
  omega

/-- runs of length ≥ 15 keep at least two literal letters (non-literal ≤ (l+1) + (r+1) ≤ 13) -/
theorem two_literal (len l r : Nat) (hlr : l + r ≤ 11) (hlen : 15 ≤ len) : 2 ≤ len - (l + 1) - (r + 1) := by
  omega

/-- at most one bridge: two bridges cost at least `2 · 126 > 221` -/
theorem one_bridge (c₁ c₂ : Nat) (h₁ : 126 ≤ c₁) (h₂ : 126 ≤ c₂) : ¬ (c₁ + c₂ ≤ 221) := by
  omega

/-- a chain of `c + 1` profiles pumped `k` times in two directions gives `k + c + 1` profiles -/
theorem chain_sumset (k c : Nat) :
    ((Finset.range (k + 1) ×ˢ Finset.range (c + 1)).image (fun p : Nat × Nat => p.1 + p.2)) = Finset.range (k + c + 1) := by
  ext s
  simp only [Finset.mem_image, Finset.mem_product, Finset.mem_range, Prod.exists]
  constructor
  · rintro ⟨a, b, ⟨ha, hb⟩, rfl⟩
    omega
  · intro hs
    refine ⟨min s k, s - min s k, ⟨by omega, by omega⟩, by omega⟩

theorem chain_card (k c : Nat) :
    ((Finset.range (k + 1) ×ˢ Finset.range (c + 1)).image (fun p : Nat × Nat => p.1 + p.2)).card = k + c + 1 := by
  rw [chain_sumset, Finset.card_range]

/-- the count: 500 chains grow by one per step, all other configurations are fixed -/
theorem count_formula (A : Finset Nat) (g : Nat → Nat) (B : Finset Nat) (h : Nat → Nat) (k : Nat)
    (hA : A.card = 500) (hsum : (∑ i ∈ A, g i) + (∑ j ∈ B, h j) = 4904) :
    (∑ i ∈ A, (g i + k)) + (∑ j ∈ B, h j) = 4904 + 500 * k := by
  rw [Finset.sum_add_distrib, Finset.sum_const_nat (fun _ _ => rfl), hA]
  omega


/-! ### E⁺(n) for n ≥ 12: the arithmetic of §1.7

`costx`, `costX` are Round 50's minimal-cost tables (`ACResearch.Round50.EnAlign.costx`, `costX`, copied verbatim; computed
by `experiments/round50_en_xfree.cpp`, `results/round50_en_xfree.txt`), `bridgeCost j` the minimal bridge cost with
`N(B) = P^j` (`results/round51_en_bridge.txt`, budget 215; `216` stands for "> 215"). -/

def costx (l : ℕ) : ℕ :=
  if l ≤ 12 then 0 else
  [48, 60, 60, 70, 70, 70, 84, 94, 94, 94, 106, 106, 120, 130, 130, 130, 142, 142, 156, 166, 166, 166, 178, 178,
   192, 202, 202, 202, 214, 214].getD (l - 13) 222

def costX (l : ℕ) : ℕ :=
  if l ≤ 12 then 0 else
  [12, 60, 60, 68, 68, 68, 68, 92, 92, 92, 92, 104, 104, 128, 128, 128, 128, 140, 140, 164, 164, 164, 164, 176, 176,
   200, 200, 200, 200, 212, 212].getD (l - 13) 222

def bridgeCost (j : ℕ) : ℕ := if j = 0 then 144 else if j ≤ 2 then 126 else if j = 3 then 162 else if j = 4 then 198 else 216

theorem costx_big (l : ℕ) (h : 43 ≤ l) : costx l = 222 := by
  unfold costx
  have h1 : ¬ l ≤ 12 := by omega
  simp only [h1, ite_false]
  rw [List.getD_eq_default]
  simp only [List.length_cons, List.length_nil]
  omega

theorem costX_big (l : ℕ) (h : 44 ≤ l) : costX l = 222 := by
  unfold costX
  have h1 : ¬ l ≤ 12 := by omega
  simp only [h1, ite_false]
  rw [List.getD_eq_default]
  simp only [List.length_cons, List.length_nil]
  omega

theorem px215 : ∀ l1 < 43, ∀ l2 < 43, costx l1 + costx l2 ≤ 215 → l1 + l2 ≤ 54 := by decide
theorem px89 : ∀ l1 < 43, ∀ l2 < 43, costx l1 + costx l2 ≤ 89 → l1 + l2 ≤ 31 := by decide
theorem px53 : ∀ l1 < 43, ∀ l2 < 43, costx l1 + costx l2 ≤ 53 → l1 + l2 ≤ 25 := by decide
theorem px17 : ∀ l1 < 43, ∀ l2 < 43, costx l1 + costx l2 ≤ 17 → l1 + l2 ≤ 24 := by decide
theorem pX215 : ∀ l1 < 44, ∀ l2 < 44, costX l1 + costX l2 ≤ 215 → l1 + l2 ≤ 55 := by decide
theorem pX89 : ∀ l1 < 44, ∀ l2 < 44, costX l1 + costX l2 ≤ 89 → l1 + l2 ≤ 32 := by decide
theorem pX53 : ∀ l1 < 44, ∀ l2 < 44, costX l1 + costX l2 ≤ 53 → l1 + l2 ≤ 26 := by decide
theorem pX17 : ∀ l1 < 44, ∀ l2 < 44, costX l1 + costX l2 ≤ 17 → l1 + l2 ≤ 25 := by decide

theorem pairx (B b : ℕ) (hB : B ≤ 215)
    (hfin : ∀ l1 < 43, ∀ l2 < 43, costx l1 + costx l2 ≤ B → l1 + l2 ≤ b) (l1 l2 : ℕ)
    (h : costx l1 + costx l2 ≤ B) : l1 + l2 ≤ b := by
  by_cases h1 : 43 ≤ l1
  · rw [costx_big l1 h1] at h; omega
  by_cases h2 : 43 ≤ l2
  · rw [costx_big l2 h2] at h; omega
  exact hfin l1 (by omega) l2 (by omega) h

theorem pairX (B b : ℕ) (hB : B ≤ 215)
    (hfin : ∀ l1 < 44, ∀ l2 < 44, costX l1 + costX l2 ≤ B → l1 + l2 ≤ b) (l1 l2 : ℕ)
    (h : costX l1 + costX l2 ≤ B) : l1 + l2 ≤ b := by
  by_cases h1 : 44 ≤ l1
  · rw [costX_big l1 h1] at h; omega
  by_cases h2 : 44 ≤ l2
  · rw [costX_big l2 h2] at h; omega
  exact hfin l1 (by omega) l2 (by omega) h

/-- **E⁺, x side (§1.7).** For `n ≥ 12` the stretch region `M₊` (`6(n−2)+5` syllables) cannot be covered by (0) one piece
without an intact `x`, (1) one intact `x` and two end pieces, or (2) two intact `x` joined by a bridge with `N(B) = P₊^j` and
two end pieces, within the budget 215. -/
theorem eplus_x (n l1 l2 j : ℕ) (hn : 12 ≤ n) :
    ¬ (costx (6 * (n - 2) + 5) ≤ 215) ∧
    (6 * (n - 2) + 5 ≤ l1 + l2 + 6 → ¬ (costx l1 + costx l2 ≤ 215)) ∧
    (6 * (n - 2) + 5 ≤ l1 + l2 + 12 + 6 * j → ¬ (costx l1 + costx l2 + bridgeCost j ≤ 215)) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [costx_big _ (by omega)]; omega
  · intro hl h; have := pairx 215 54 le_rfl px215 l1 l2 h; omega
  · intro hl h
    by_cases hj : j ≤ 4
    · interval_cases j <;> simp only [bridgeCost] at h <;> norm_num at h
      · have := pairx 89 31 (by norm_num) px89 l1 l2 (by omega); omega
      · have := pairx 89 31 (by norm_num) px89 l1 l2 (by omega); omega
      · have := pairx 89 31 (by norm_num) px89 l1 l2 (by omega); omega
      · have := pairx 53 25 (by norm_num) px53 l1 l2 (by omega); omega
      · have := pairx 17 24 (by norm_num) px17 l1 l2 (by omega); omega
    · have : bridgeCost j = 216 := by
        unfold bridgeCost; split_ifs <;> omega
      omega

/-- **E⁺, X side (§1.7).** The same for `M₋` (`6(n−3)+9` syllables). -/
theorem eplus_X (n l1 l2 j : ℕ) (hn : 12 ≤ n) :
    ¬ (costX (6 * (n - 3) + 9) ≤ 215) ∧
    (6 * (n - 3) + 9 ≤ l1 + l2 + 6 → ¬ (costX l1 + costX l2 ≤ 215)) ∧
    (6 * (n - 3) + 9 ≤ l1 + l2 + 12 + 6 * j → ¬ (costX l1 + costX l2 + bridgeCost j ≤ 215)) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [costX_big _ (by omega)]; omega
  · intro hl h; have := pairX 215 55 le_rfl pX215 l1 l2 h; omega
  · intro hl h
    by_cases hj : j ≤ 4
    · interval_cases j <;> simp only [bridgeCost] at h <;> norm_num at h
      · have := pairX 89 32 (by norm_num) pX89 l1 l2 (by omega); omega
      · have := pairX 89 32 (by norm_num) pX89 l1 l2 (by omega); omega
      · have := pairX 89 32 (by norm_num) pX89 l1 l2 (by omega); omega
      · have := pairX 53 26 (by norm_num) pX53 l1 l2 (by omega); omega
      · have := pairX 17 25 (by norm_num) pX17 l1 l2 (by omega); omega
    · have : bridgeCost j = 216 := by
        unfold bridgeCost; split_ifs <;> omega
      omega

/-- **E⁺ with the doubly checked bridge bounds (§1.7, remark after Theorem 1.13).** For `n ≥ 15` it suffices that a bridge
with `N(B) = P₊^j` costs `≥ 126` for `j ≤ 2`, `≥ 162` for `3 ≤ j ≤ 7` (both found by two independent exhaustive searches) and
`≥ c̄₊(6j)` for `j ≥ 8` (Round 50's table: `φ(B)` is one of its segments). -/
theorem eplus_x_weak (n l1 l2 j b : ℕ) (hn : 15 ≤ n)
    (h1 : j ≤ 2 → 126 ≤ b) (h2 : 3 ≤ j → j ≤ 7 → 162 ≤ b) (h3 : 8 ≤ j → costx (6 * j) ≤ b) :
    6 * (n - 2) + 5 ≤ l1 + l2 + 12 + 6 * j → ¬ (costx l1 + costx l2 + b ≤ 215) := by
  intro hl h
  by_cases hj : j ≤ 2
  · have := h1 hj
    have := pairx 89 31 (by norm_num) px89 l1 l2 (by omega); omega
  by_cases hj7 : j ≤ 7
  · have := h2 (by omega) hj7
    have := pairx 53 25 (by norm_num) px53 l1 l2 (by omega); omega
  · have h3' := h3 (by omega)
    rw [costx_big _ (by omega)] at h3'
    omega

/-- The same for `X` and `M₋`. -/
theorem eplus_X_weak (n l1 l2 j b : ℕ) (hn : 15 ≤ n)
    (h1 : j ≤ 2 → 126 ≤ b) (h2 : 3 ≤ j → j ≤ 7 → 162 ≤ b) (h3 : 8 ≤ j → costX (6 * j) ≤ b) :
    6 * (n - 3) + 9 ≤ l1 + l2 + 12 + 6 * j → ¬ (costX l1 + costX l2 + b ≤ 215) := by
  intro hl h
  by_cases hj : j ≤ 2
  · have := h1 hj
    have := pairX 89 32 (by norm_num) pX89 l1 l2 (by omega); omega
  by_cases hj7 : j ≤ 7
  · have := h2 (by omega) hj7
    have := pairX 53 26 (by norm_num) pX53 l1 l2 (by omega); omega
  · have h3' := h3 (by omega)
    rw [costX_big _ (by omega)] at h3'
    omega

end ACResearch.Round51.EnRun

#print axioms ACResearch.Round51.EnRun.loss_xy
#print axioms ACResearch.Round51.EnRun.xX_cancels
#print axioms ACResearch.Round51.EnRun.merge_loss
#print axioms ACResearch.Round51.EnRun.group_merge_loss
#print axioms ACResearch.Round51.EnRun.image_merge_loss
#print axioms ACResearch.Round51.EnRun.budget_identity
#print axioms ACResearch.Round51.EnRun.run_locality
#print axioms ACResearch.Round51.EnRun.reach_le_12
#print axioms ACResearch.Round51.EnRun.two_literal
#print axioms ACResearch.Round51.EnRun.one_bridge
#print axioms ACResearch.Round51.EnRun.chain_sumset
#print axioms ACResearch.Round51.EnRun.chain_card
#print axioms ACResearch.Round51.EnRun.count_formula
#print axioms ACResearch.Round51.EnRun.eplus_x
#print axioms ACResearch.Round51.EnRun.eplus_X
#print axioms ACResearch.Round51.EnRun.eplus_x_weak
#print axioms ACResearch.Round51.EnRun.eplus_X_weak
