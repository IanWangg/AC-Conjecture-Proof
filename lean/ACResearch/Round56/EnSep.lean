import Mathlib

/-!
# Round 56, track en: level-1 separations of the open R ∈ D pairs of Round 55 (research/round-56-en.md §1.3)

Setting as in `ACResearch.Round54.EnPerm` and `ACResearch.Round55.EnSolv`: `(W, t)` lies in `Fam(W, [s])` iff
`t * (c * s ^ e * c⁻¹)⁻¹ ∈ normalClosure {W}` for some `c` and `e = ±1` (Round 30 Lemma D).  The criterion
`not_conj_of_perm` and its helpers are copied verbatim from `ACResearch.Round55.EnSolv` (which copies them from
`ACResearch.Round54.EnPerm`), so that this file only imports Mathlib.  Lean permutations act on the left, so each generator
is stored as `⟨inverse of the right-action list, right-action list⟩`.

Round 55 left 13 pairs with the hidden reflection in `D` open (3 of Cl(9, 6), 10 of Round 54's survivors; all
level-3 quotients over bases of order ≤ 1344 failed).  The theorems below separate ten of them by a single epimorphism
onto `M₁₁` (degree 11), `PSL(3, 3)` (degree 13) or `PSL(2, 25)` (degree 26) found by GAP's `GQuotients`
(`experiments/round56_en_epimods.g`); the other three (and these ten again) are separated by level-3 quotients through
irreducible components (`experiments/round56_en_twfox.py`, checker `round56_en_twcheck.py`), which are not formalised.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round56.EnSep

/-! ## §0: infrastructure (copied from `ACResearch.Round55.EnSolv`) -/

/-- letters: 0 = x, 1 = X, 2 = y, 3 = Y -/
def parse : List Char → List (Fin 4)
  | [] => []
  | c :: w => (if c = 'x' then (0 : Fin 4) else if c = 'X' then 1 else if c = 'y' then 2 else 3) :: parse w

def letter : Fin 4 → FreeGroup (Fin 2)
  | 0 => FreeGroup.of 0
  | 1 => (FreeGroup.of 0)⁻¹
  | 2 => FreeGroup.of 1
  | 3 => (FreeGroup.of 1)⁻¹

/-- the free group element of a letter list -/
def toFG (w : List (Fin 4)) : FreeGroup (Fin 2) := (w.map letter).prod

/-- evaluation of a letter list on explicit permutations -/
def evalP {K : ℕ} (a b : Equiv.Perm (Fin K)) : List (Fin 4) → Equiv.Perm (Fin K)
  | [] => 1
  | l :: w => (match l with
      | 0 => a | 1 => a⁻¹ | 2 => b | 3 => b⁻¹) * evalP a b w

/-- the homomorphism `x ↦ a, y ↦ b` -/
def repP {K : ℕ} (a b : Equiv.Perm (Fin K)) : FreeGroup (Fin 2) →* Equiv.Perm (Fin K) :=
  FreeGroup.lift (fun i => if i = 0 then a else b)

theorem evalP_eq {K : ℕ} (a b : Equiv.Perm (Fin K)) (w : List (Fin 4)) : repP a b (toFG w) = evalP a b w := by
  induction w with
  | nil => simp [toFG, evalP]
  | cons l w ih =>
    have e1 : toFG (l :: w) = letter l * toFG w := by simp [toFG]
    rw [e1, map_mul, ih]
    simp only [evalP]
    congr 1
    fin_cases l <;> simp [letter, repP]

/-- number of fixed points -/
def nfix {K : ℕ} (g : Equiv.Perm (Fin K)) : ℕ := (Finset.univ.filter (fun i => g i = i)).card

theorem nfix_conj {K : ℕ} (c g : Equiv.Perm (Fin K)) : nfix (c * g * c⁻¹) = nfix g := by
  unfold nfix
  rw [← Fintype.card_subtype, ← Fintype.card_subtype]
  refine Fintype.card_congr (Equiv.subtypeEquiv c⁻¹ ?_)
  intro i
  simp only [Equiv.Perm.mul_apply]
  exact Equiv.Perm.eq_inv_iff_eq.symm

theorem nfix_inv {K : ℕ} (g : Equiv.Perm (Fin K)) : nfix g⁻¹ = nfix g := by
  unfold nfix
  congr 1
  apply Finset.filter_congr
  intro i _
  rw [Equiv.Perm.inv_eq_iff_eq]
  exact eq_comm

/-- **Permutation separation criterion.** -/
theorem not_conj_of_perm {K : ℕ} (a b : Equiv.Perm (Fin K)) (W s t : List (Fin 4)) (k : ℕ)
    (hW : evalP a b W = 1) (hk : nfix (evalP a b t ^ k) ≠ nfix (evalP a b s ^ k)) :
    ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
      toFG t * (c * toFG s ^ e * c⁻¹)⁻¹ ∈ Subgroup.normalClosure ({toFG W} : Set (FreeGroup (Fin 2))) := by
  rintro ⟨c, e, he, hmem⟩
  have hle : Subgroup.normalClosure ({toFG W} : Set (FreeGroup (Fin 2))) ≤ (repP a b).ker := by
    apply Subgroup.normalClosure_le_normal
    intro w hw
    rw [Set.mem_singleton_iff] at hw
    subst hw
    rw [SetLike.mem_coe, MonoidHom.mem_ker, evalP_eq, hW]
  have h1 := hle hmem
  rw [MonoidHom.mem_ker, map_mul, map_inv, mul_inv_eq_one, map_mul, map_mul, map_inv, map_zpow, evalP_eq,
    evalP_eq] at h1
  apply hk
  rw [h1, conj_pow, nfix_conj]
  rcases he with he | he <;> subst he
  · rw [zpow_one]
  · rw [zpow_neg_one, inv_pow, nfix_inv]

/-! ## §1: level-1 separations of open R ∈ D pairs -/

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [2, 7, 1, 8, 10, 0, 4, 5, 6, 9, 3]`, `y = [5, 10, 4, 0, 2, 3, 7, 8, 9, 1, 6]` -/
def a_c01 : Equiv.Perm (Fin 11) := ⟨![5, 2, 0, 10, 6, 7, 8, 1, 3, 9, 4], ![2, 7, 1, 8, 10, 0, 4, 5, 6, 9, 3], by decide, by decide⟩
def b_c01 : Equiv.Perm (Fin 11) := ⟨![3, 9, 4, 5, 2, 0, 10, 6, 7, 8, 1], ![5, 10, 4, 0, 2, 3, 7, 8, 9, 1, 6], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- open R ∈ D pair `c01` of Round 55: `t = XXXYxxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxyXXXXXXXXyyyxyyyxYXYYY`: in the `M11` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_c01 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyXXXXXXXXyyyxyyyxYXYYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_c01 b_c01 _ _ _ 1 (by decide) (by decide)

/-- `PSL(3,3)` image of `G_W` (GQuotients, degree 13); right-action images `x = [1, 5, 8, 11, 10, 4, 7, 9, 6, 12, 2, 0, 3]`, `y = [2, 0, 1, 3, 4, 8, 12, 6, 7, 11, 5, 9, 10]` -/
def a_c03 : Equiv.Perm (Fin 13) := ⟨![11, 0, 10, 12, 5, 1, 8, 6, 2, 7, 4, 3, 9], ![1, 5, 8, 11, 10, 4, 7, 9, 6, 12, 2, 0, 3], by decide, by decide⟩
def b_c03 : Equiv.Perm (Fin 13) := ⟨![1, 2, 0, 3, 4, 10, 7, 8, 5, 11, 12, 9, 6], ![2, 0, 1, 3, 4, 8, 12, 6, 7, 11, 5, 9, 10], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- open R ∈ D pair `c03` of Round 55: `t = XYXYYXYXYxyyxyxyyxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxxyXXXXXXXXXXyxyyyxyyXYYYXYYYXY`: in the `PSL(3,3)` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_c03 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYYXYXYxyyxyxyyxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXXyxyyyxyyXYYYXYYYXY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_c03 b_c03 _ _ _ 1 (by decide) (by decide)

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [1, 3, 4, 6, 10, 7, 9, 2, 0, 5, 8]`, `y = [9, 2, 7, 0, 4, 5, 3, 10, 8, 6, 1]` -/
def a_c05 : Equiv.Perm (Fin 11) := ⟨![8, 0, 7, 1, 2, 9, 3, 5, 10, 6, 4], ![1, 3, 4, 6, 10, 7, 9, 2, 0, 5, 8], by decide, by decide⟩
def b_c05 : Equiv.Perm (Fin 11) := ⟨![3, 10, 1, 6, 4, 5, 9, 2, 8, 0, 7], ![9, 2, 7, 0, 4, 5, 3, 10, 8, 6, 1], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- open R ∈ D pair `c05` of Round 55: `t = XXXyxxy` is conjugate to neither `s = xxxxxxxxxxYXXXXXXXXXY` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxyxxYxyXYxYxYYxYxYXyXXXXXXXXXYYYYXXy`: in the `M11` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_c05 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXyxxy".toList) * (c * toFG (parse "xxxxxxxxxxYXXXXXXXXXY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyxxYxyXYxYxYYxYxYXyXXXXXXXXXYYYYXXy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_c05 b_c05 _ _ _ 1 (by decide) (by decide)

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [0, 2, 10, 8, 6, 9, 5, 4, 3, 1, 7]`, `y = [2, 6, 3, 8, 7, 4, 9, 1, 10, 0, 5]` -/
def a_c06 : Equiv.Perm (Fin 11) := ⟨![0, 9, 1, 8, 7, 6, 4, 10, 3, 5, 2], ![0, 2, 10, 8, 6, 9, 5, 4, 3, 1, 7], by decide, by decide⟩
def b_c06 : Equiv.Perm (Fin 11) := ⟨![9, 7, 0, 2, 5, 10, 1, 4, 3, 6, 8], ![2, 6, 3, 8, 7, 4, 9, 1, 10, 0, 5], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- open R ∈ D pair `c06` of Round 55: `t = XXXyxxy` is conjugate to neither `s = xxxxxxxxxxYXXXXXXXXXY` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxxyxYxyXXXXXXXXXXyXYXYYxYXyyyXyyyXY`: in the `M11` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_c06 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXyxxy".toList) * (c * toFG (parse "xxxxxxxxxxYXXXXXXXXXY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyxYxyXXXXXXXXXXyXYXYYxYXyyyXyyyXY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_c06 b_c06 _ _ _ 1 (by decide) (by decide)

/-- `PSL(2,25)` image of `G_W` (GQuotients, degree 26); right-action images `x = [2, 25, 3, 24, 15, 19, 6, 7, 1, 0, 23, 20, 9, 14, 22, 13, 11, 10, 12, 18, 5, 4, 17, 8, 16, 21]`, `y = [0, 1, 19, 24, 9, 14, 20, 5, 21, 22, 23, 25, 2, 6, 7, 8, 10, 3, 11, 12, 13, 15, 4, 16, 17, 18]` -/
def a_c07 : Equiv.Perm (Fin 26) := ⟨![9, 8, 0, 2, 21, 20, 6, 7, 23, 12, 17, 16, 18, 15, 13, 4, 24, 22, 19, 5, 11, 25, 14, 10, 3, 1], ![2, 25, 3, 24, 15, 19, 6, 7, 1, 0, 23, 20, 9, 14, 22, 13, 11, 10, 12, 18, 5, 4, 17, 8, 16, 21], by decide, by decide⟩
def b_c07 : Equiv.Perm (Fin 26) := ⟨![0, 1, 12, 17, 22, 7, 13, 14, 15, 4, 16, 18, 19, 20, 5, 21, 23, 24, 25, 2, 6, 8, 9, 10, 3, 11], ![0, 1, 19, 24, 9, 14, 20, 5, 21, 22, 23, 25, 2, 6, 7, 8, 10, 3, 11, 12, 13, 15, 4, 16, 17, 18], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- open R ∈ D pair `c07` of Round 55: `t = XXXyxxy` is conjugate to neither `s = xyXyyyXyxYYYxYYY` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxyXXXXXXXXYxYYYxYYXyyyyXyyyXyxYXXXy`: in the `PSL(2,25)` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_c07 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXyxxy".toList) * (c * toFG (parse "xyXyyyXyxYYYxYYY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyXXXXXXXXYxYYYxYYXyyyyXyyyXyxYXXXy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_c07 b_c07 _ _ _ 1 (by decide) (by decide)

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [1, 8, 5, 9, 10, 3, 2, 6, 4, 0, 7]`, `y = [8, 5, 10, 9, 6, 0, 3, 1, 2, 7, 4]` -/
def a_c08 : Equiv.Perm (Fin 11) := ⟨![9, 0, 6, 5, 8, 2, 7, 10, 1, 3, 4], ![1, 8, 5, 9, 10, 3, 2, 6, 4, 0, 7], by decide, by decide⟩
def b_c08 : Equiv.Perm (Fin 11) := ⟨![5, 7, 8, 6, 10, 1, 4, 9, 0, 3, 2], ![8, 5, 10, 9, 6, 0, 3, 1, 2, 7, 4], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- open R ∈ D pair `c08` of Round 55: `t = XXXyxxy` is conjugate to neither `s = xxxxxxxxxxYXXXXXXXXXY` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxyXyxyXXXXXXYXyyyXyyyXYxYYYXXXyXXyy`: in the `M11` image `nfix(t^2) ≠ nfix(s^2)`. -/
theorem not_conj_c08 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXyxxy".toList) * (c * toFG (parse "xxxxxxxxxxYXXXXXXXXXY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyXyxyXXXXXXYXyyyXyyyXYxYYYXXXyXXyy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_c08 b_c08 _ _ _ 2 (by decide) (by decide)

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [1, 9, 8, 4, 7, 5, 0, 2, 3, 10, 6]`, `y = [4, 1, 7, 5, 10, 3, 9, 6, 0, 8, 2]` -/
def a_c09 : Equiv.Perm (Fin 11) := ⟨![6, 0, 7, 8, 3, 5, 10, 4, 2, 1, 9], ![1, 9, 8, 4, 7, 5, 0, 2, 3, 10, 6], by decide, by decide⟩
def b_c09 : Equiv.Perm (Fin 11) := ⟨![8, 1, 10, 5, 0, 3, 7, 2, 9, 6, 4], ![4, 1, 7, 5, 10, 3, 9, 6, 0, 8, 2], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- open R ∈ D pair `c09` of Round 55: `t = XXXYxxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxxxyXXXXXXXXXXyyxyyyxyXyxyxYXYYYXYY`: in the `M11` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_c09 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxxyXXXXXXXXXXyyxyyyxyXyxyxYXYYYXYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_c09 b_c09 _ _ _ 1 (by decide) (by decide)

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [1, 3, 9, 6, 2, 10, 5, 0, 7, 8, 4]`, `y = [7, 3, 5, 1, 9, 6, 8, 2, 4, 0, 10]` -/
def a_c10 : Equiv.Perm (Fin 11) := ⟨![7, 0, 4, 1, 10, 6, 3, 8, 9, 2, 5], ![1, 3, 9, 6, 2, 10, 5, 0, 7, 8, 4], by decide, by decide⟩
def b_c10 : Equiv.Perm (Fin 11) := ⟨![9, 3, 7, 1, 8, 2, 5, 0, 6, 4, 10], ![7, 3, 5, 1, 9, 6, 8, 2, 4, 0, 10], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- open R ∈ D pair `c10` of Round 55: `t = XXXYxxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxxyXXXXXXXXXYXYYYYXYYYXyxyyyxyXyxyy`: in the `M11` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_c10 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXYXYYYYXYYYXyxyyyxyXyxyy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_c10 b_c10 _ _ _ 1 (by decide) (by decide)

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [0, 1, 3, 10, 2, 7, 5, 9, 8, 6, 4]`, `y = [3, 4, 8, 1, 7, 10, 6, 2, 9, 0, 5]` -/
def a_c12 : Equiv.Perm (Fin 11) := ⟨![0, 1, 4, 2, 10, 6, 9, 5, 8, 7, 3], ![0, 1, 3, 10, 2, 7, 5, 9, 8, 6, 4], by decide, by decide⟩
def b_c12 : Equiv.Perm (Fin 11) := ⟨![9, 3, 7, 0, 1, 10, 6, 4, 2, 8, 5], ![3, 4, 8, 1, 7, 10, 6, 2, 9, 0, 5], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- open R ∈ D pair `c12` of Round 55: `t = XXXYxxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxyXXXXXXXXYYxYXYYYXYYxyyyyxyyyxyXyy`: in the `M11` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_c12 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyXXXXXXXXYYxYXYYYXYYxyyyyxyyyxyXyy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_c12 b_c12 _ _ _ 1 (by decide) (by decide)

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [0, 5, 1, 7, 10, 9, 8, 4, 6, 3, 2]`, `y = [2, 7, 8, 6, 5, 9, 1, 0, 4, 10, 3]` -/
def a_c13 : Equiv.Perm (Fin 11) := ⟨![0, 2, 10, 9, 7, 1, 8, 3, 6, 5, 4], ![0, 5, 1, 7, 10, 9, 8, 4, 6, 3, 2], by decide, by decide⟩
def b_c13 : Equiv.Perm (Fin 11) := ⟨![7, 6, 0, 10, 8, 4, 3, 1, 2, 5, 9], ![2, 7, 8, 6, 5, 9, 1, 0, 4, 10, 3], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- open R ∈ D pair `c13` of Round 55: `t = XXXYxxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxyXXXXXXXXyyyyyXYYYXYxyyyxyyyxYYYYY`: in the `M11` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_c13 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyXXXXXXXXyyyyyXYYYXYxyyyxyyyxYYYYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_c13 b_c13 _ _ _ 1 (by decide) (by decide)

#print axioms not_conj_c01
#print axioms not_conj_c03
#print axioms not_conj_c05
#print axioms not_conj_c06
#print axioms not_conj_c07
#print axioms not_conj_c08
#print axioms not_conj_c09
#print axioms not_conj_c10
#print axioms not_conj_c12
#print axioms not_conj_c13
#print axioms not_conj_of_perm

end ACResearch.Round56.EnSep
