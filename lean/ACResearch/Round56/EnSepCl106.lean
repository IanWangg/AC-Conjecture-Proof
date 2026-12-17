import Mathlib

/-!
# Round 56, track en: level-1 separations of R ∈ D survivors of Cl(10, 6) (research/round-56-en.md §2)

Setting as in `ACResearch.Round56.EnSep`: `(W, t)` lies in `Fam(W, [s])` iff
`t * (c * s ^ e * c⁻¹)⁻¹ ∈ normalClosure {W}` for some `c` and `e = ±1` (Round 30 Lemma D).  The criterion
`not_conj_of_perm` and its helpers are copied verbatim from `ACResearch.Round56.EnSep` (which copies them from
`ACResearch.Round55.EnSolv`), so that this file only imports Mathlib.  Lean permutations act on the left, so each
generator is stored as `⟨inverse of the right-action list, right-action list⟩`.

The five-stage pipeline left 3 + 1 + 2 + 7 pairs with the hidden reflection in `D` in segments 0, 1, 2, 4 of the
new Cl(10, 6) classes.  All 13 are separated by level-1 or level-3 certificates (`experiments/round56_en_twfox.py`,
checker `round56_en_twcheck.py`).  The theorems below formalise the nine that have a fixed-point separation in an
image found by GAP's `GQuotients` (`experiments/round56_en_l3drive.sh`; generator `experiments/round56_en_lev1lean.py`):
`M₁₁` of degree 11, `PSL(3, 3)` of degree 13, and GAP's permutation group `PSU(3, 3)` of degree 91 for `s01_001`.
`s00_001`, `s00_002`, `s04_005` and `s04_006` are separated at level 3 only.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round56.EnSepCl106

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


/-! ## §1: level-1 separations of R ∈ D survivors of Cl(10, 6) -/

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [1, 4, 2, 10, 6, 9, 5, 8, 7, 3, 0]`, `y = [0, 10, 4, 2, 7, 1, 5, 8, 3, 6, 9]` -/
def a_s00_003 : Equiv.Perm (Fin 11) := ⟨![10, 0, 2, 9, 1, 6, 4, 8, 7, 5, 3], ![1, 4, 2, 10, 6, 9, 5, 8, 7, 3, 0], by decide, by decide⟩
def b_s00_003 : Equiv.Perm (Fin 11) := ⟨![0, 5, 3, 8, 2, 6, 9, 4, 7, 10, 1], ![0, 10, 4, 2, 7, 1, 5, 8, 3, 6, 9], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- R ∈ D survivor `s00_003` of Cl(10, 6) segment 0 (Round 56 §2.2): `t = XXXYxxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxxyXXXXXXXXXyyxYXYYYXYYxyyyyxyyyxyXYY`: in the `M11` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_s00_003 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXyyxYXYYYXYYxyyyyxyyyxyXYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s00_003 b_s00_003 _ _ _ 1 (by decide) (by decide)

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [2, 7, 8, 9, 3, 10, 6, 4, 5, 1, 0]`, `y = [0, 10, 6, 4, 1, 9, 8, 3, 5, 2, 7]` -/
def a_s02_001 : Equiv.Perm (Fin 11) := ⟨![10, 9, 0, 4, 7, 8, 6, 1, 2, 3, 5], ![2, 7, 8, 9, 3, 10, 6, 4, 5, 1, 0], by decide, by decide⟩
def b_s02_001 : Equiv.Perm (Fin 11) := ⟨![0, 4, 9, 7, 3, 8, 2, 10, 6, 5, 1], ![0, 10, 6, 4, 1, 9, 8, 3, 5, 2, 7], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- R ∈ D survivor `s02_001` of Cl(10, 6) segment 2 (Round 56 §2.4): `t = XYXYYXYXYxyyxyxyyxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxxyXXXXXXXXXXyyyxyyyxyXYYXyxYXYYYXYYY`: in the `M11` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_s02_001 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYYXYXYxyyxyxyyxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXXyyyxyyyxyXYYXyxYXYYYXYYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s02_001 b_s02_001 _ _ _ 1 (by decide) (by decide)

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [2, 6, 10, 8, 3, 9, 1, 5, 0, 7, 4]`, `y = [6, 7, 9, 10, 0, 8, 4, 2, 5, 3, 1]` -/
def a_s02_002 : Equiv.Perm (Fin 11) := ⟨![8, 6, 0, 4, 10, 7, 1, 9, 3, 5, 2], ![2, 6, 10, 8, 3, 9, 1, 5, 0, 7, 4], by decide, by decide⟩
def b_s02_002 : Equiv.Perm (Fin 11) := ⟨![4, 10, 7, 9, 6, 8, 0, 1, 5, 2, 3], ![6, 7, 9, 10, 0, 8, 4, 2, 5, 3, 1], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- R ∈ D survivor `s02_002` of Cl(10, 6) segment 2 (Round 56 §2.4): `t = XYXYYXYXYxyyxyxyyxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxyXXXXXXXXXyxyxYYXYYYXYYXyxyyyxyyXYXY`: in the `M11` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_s02_002 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYYXYXYxyyxyxyyxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyXXXXXXXXXyxyxYYXYYYXYYXyxyyyxyyXYXY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s02_002 b_s02_002 _ _ _ 1 (by decide) (by decide)

set_option maxRecDepth 100000 in
/-- `PSU(3,3)` image of `G_W` (GQuotients, degree 91); right-action images `x = [14, 23, 68, 77, 59, 86, 32, 41, 50, 1, 36, 3, 22, 38, 84, 61, 46, 69, 80, 43, 60, 19, 8, 76, 35, 66, 83, 54, 89, 47, 21, 78, 55, 72, 40, 6, 34, 13, 18, 0, 17, 11, 10, 15, 16, 12, 64, 79, 24, 90, 4, 48, 29, 44, 58, 51, 82, 25, 67, 45, 74, 62, 30, 9, 2, 31, 27, 57, 53, 42, 88, 73, 65, 56, 39, 26, 28, 70, 5, 81, 49, 87, 75, 71, 20, 52, 33, 85, 7, 63, 37]`, `y = [79, 22, 15, 72, 53, 37, 86, 30, 8, 56, 60, 18, 31, 82, 47, 3, 23, 39, 71, 45, 87, 13, 6, 68, 46, 20, 35, 57, 16, 52, 1, 70, 43, 61, 25, 88, 34, 7, 55, 67, 42, 12, 36, 26, 50, 83, 89, 66, 49, 59, 33, 38, 27, 9, 10, 28, 2, 85, 54, 62, 69, 21, 11, 41, 48, 44, 58, 29, 90, 14, 24, 64, 4, 77, 74, 76, 75, 73, 80, 0, 78, 81, 65, 32, 40, 17, 5, 84, 19, 63, 51]` -/
def a_s01_001 : Equiv.Perm (Fin 91) := ⟨![39, 9, 64, 11, 50, 78, 35, 88, 22, 63, 42, 41, 45, 37, 0, 43, 44, 40, 38, 21, 84, 30, 12, 1, 48, 57, 75, 66, 76, 52, 62, 65, 6, 86, 36, 24, 10, 90, 13, 74, 34, 7, 69, 19, 53, 59, 16, 29, 51, 80, 8, 55, 85, 68, 27, 32, 73, 67, 54, 4, 20, 15, 61, 89, 46, 72, 25, 58, 2, 17, 77, 83, 33, 71, 60, 82, 23, 3, 31, 47, 18, 79, 56, 26, 14, 87, 5, 81, 70, 28, 49], ![14, 23, 68, 77, 59, 86, 32, 41, 50, 1, 36, 3, 22, 38, 84, 61, 46, 69, 80, 43, 60, 19, 8, 76, 35, 66, 83, 54, 89, 47, 21, 78, 55, 72, 40, 6, 34, 13, 18, 0, 17, 11, 10, 15, 16, 12, 64, 79, 24, 90, 4, 48, 29, 44, 58, 51, 82, 25, 67, 45, 74, 62, 30, 9, 2, 31, 27, 57, 53, 42, 88, 73, 65, 56, 39, 26, 28, 70, 5, 81, 49, 87, 75, 71, 20, 52, 33, 85, 7, 63, 37], by decide, by decide⟩
set_option maxRecDepth 100000 in
def b_s01_001 : Equiv.Perm (Fin 91) := ⟨![79, 30, 56, 15, 72, 86, 22, 37, 8, 53, 54, 62, 41, 21, 69, 2, 28, 85, 11, 88, 25, 61, 1, 16, 70, 34, 43, 52, 55, 67, 7, 12, 83, 50, 36, 26, 42, 5, 51, 17, 84, 63, 40, 32, 65, 19, 24, 14, 64, 48, 44, 90, 29, 4, 58, 38, 9, 27, 66, 49, 10, 33, 59, 89, 71, 82, 47, 39, 23, 60, 31, 18, 3, 77, 74, 76, 75, 73, 80, 0, 78, 81, 13, 45, 87, 57, 6, 20, 35, 46, 68], ![79, 22, 15, 72, 53, 37, 86, 30, 8, 56, 60, 18, 31, 82, 47, 3, 23, 39, 71, 45, 87, 13, 6, 68, 46, 20, 35, 57, 16, 52, 1, 70, 43, 61, 25, 88, 34, 7, 55, 67, 42, 12, 36, 26, 50, 83, 89, 66, 49, 59, 33, 38, 27, 9, 10, 28, 2, 85, 54, 62, 69, 21, 11, 41, 48, 44, 58, 29, 90, 14, 24, 64, 4, 77, 74, 76, 75, 73, 80, 0, 78, 81, 65, 32, 40, 17, 5, 84, 19, 63, 51], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- R ∈ D survivor `s01_001` of Cl(10, 6) segment 1 (Round 56 §2.3): `t = XYXYYXYXYxyyxyxyyxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxxyxyyyxyyyxyXYYXYYYXYYYXYXXXXXXXXXXy`: in the `PSU(3,3)` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_s01_001 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYYXYXYxyyxyxyyxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyxyyyxyyyxyXYYXYYYXYYYXYXXXXXXXXXXy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s01_001 b_s01_001 _ _ _ 1 (by decide) (by decide)


/-- `PSL(3,3)` image of `G_W` (GQuotients, degree 13); right-action images `x = [1, 9, 12, 6, 3, 2, 0, 11, 5, 8, 4, 10, 7]`, `y = [2, 0, 3, 1, 4, 12, 8, 6, 11, 7, 5, 10, 9]` -/
def a_s04_001 : Equiv.Perm (Fin 13) := ⟨![6, 0, 5, 4, 10, 8, 3, 12, 9, 1, 11, 7, 2], ![1, 9, 12, 6, 3, 2, 0, 11, 5, 8, 4, 10, 7], by decide, by decide⟩
def b_s04_001 : Equiv.Perm (Fin 13) := ⟨![1, 3, 0, 2, 4, 10, 7, 9, 6, 12, 11, 8, 5], ![2, 0, 3, 1, 4, 12, 8, 6, 11, 7, 5, 10, 9], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- R ∈ D survivor `s04_001` of Cl(10, 6) segment 4 (Round 56 §2.5): `t = XYxYxYYxYxYXyyXyXyy` is conjugate to neither `s = xyXyyyXyxYYYxYYY` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxyxyXyyyXyyxYXyyXYYxYYYxYXYXXXXXXXXXY`: in the `PSL(3,3)` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_s04_001 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYxYxYYxYxYXyyXyXyy".toList) * (c * toFG (parse "xyXyyyXyxYYYxYYY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyxyXyyyXyyxYXyyXYYxYYYxYXYXXXXXXXXXY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s04_001 b_s04_001 _ _ _ 1 (by decide) (by decide)

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [0, 6, 8, 5, 10, 3, 2, 9, 7, 4, 1]`, `y = [5, 6, 7, 0, 2, 8, 3, 4, 1, 10, 9]` -/
def a_s04_002 : Equiv.Perm (Fin 11) := ⟨![0, 10, 6, 5, 9, 3, 1, 8, 2, 7, 4], ![0, 6, 8, 5, 10, 3, 2, 9, 7, 4, 1], by decide, by decide⟩
def b_s04_002 : Equiv.Perm (Fin 11) := ⟨![3, 8, 4, 6, 7, 0, 1, 2, 5, 10, 9], ![5, 6, 7, 0, 2, 8, 3, 4, 1, 10, 9], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- R ∈ D survivor `s04_002` of Cl(10, 6) segment 4 (Round 56 §2.5): `t = XYXYYXYXYxyyxyxyyxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxxxyXXXXXXXXXXXyxyyyxyyXYYXyxYYXYYYXY`: in the `M11` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_s04_002 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYYXYXYxyyxyxyyxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxxyXXXXXXXXXXXyxyyyxyyXYYXyxYYXYYYXY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s04_002 b_s04_002 _ _ _ 1 (by decide) (by decide)

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [2, 9, 4, 3, 7, 8, 0, 10, 5, 6, 1]`, `y = [0, 10, 9, 4, 8, 2, 5, 6, 7, 3, 1]` -/
def a_s04_003 : Equiv.Perm (Fin 11) := ⟨![6, 10, 0, 3, 2, 8, 9, 4, 5, 1, 7], ![2, 9, 4, 3, 7, 8, 0, 10, 5, 6, 1], by decide, by decide⟩
def b_s04_003 : Equiv.Perm (Fin 11) := ⟨![0, 10, 5, 9, 3, 6, 7, 8, 4, 2, 1], ![0, 10, 9, 4, 8, 2, 5, 6, 7, 3, 1], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- R ∈ D survivor `s04_003` of Cl(10, 6) segment 4 (Round 56 §2.5): `t = XYXYYXYXYxyyxyxyyxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxxyXXXXXXXXXXyxYYXYYYXYxYXXyxyyyxyyXY`: in the `M11` image `nfix(t^2) ≠ nfix(s^2)`. -/
theorem not_conj_s04_003 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYYXYXYxyyxyxyyxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXXyxYYXYYYXYxYXXyxyyyxyyXY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s04_003 b_s04_003 _ _ _ 2 (by decide) (by decide)

/-- `PSL(3,3)` image of `G_W` (GQuotients, degree 13); right-action images `x = [0, 7, 9, 8, 10, 12, 11, 4, 5, 6, 1, 3, 2]`, `y = [1, 4, 7, 10, 0, 2, 3, 5, 8, 11, 6, 12, 9]` -/
def a_s04_004 : Equiv.Perm (Fin 13) := ⟨![0, 10, 12, 11, 7, 8, 9, 1, 3, 2, 4, 6, 5], ![0, 7, 9, 8, 10, 12, 11, 4, 5, 6, 1, 3, 2], by decide, by decide⟩
def b_s04_004 : Equiv.Perm (Fin 13) := ⟨![4, 0, 5, 6, 1, 7, 10, 2, 8, 12, 3, 9, 11], ![1, 4, 7, 10, 0, 2, 3, 5, 8, 11, 6, 12, 9], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- R ∈ D survivor `s04_004` of Cl(10, 6) segment 4 (Round 56 §2.5): `t = XXXYxxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxxyXXXXXXXXXyyyyyXYYYXYxyyyxyyyxYYYYY`: in the `PSL(3,3)` image `nfix(t^2) ≠ nfix(s^2)`. -/
theorem not_conj_s04_004 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXyyyyyXYYYXYxyyyxyyyxYYYYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s04_004 b_s04_004 _ _ _ 2 (by decide) (by decide)

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [0, 6, 10, 7, 2, 3, 1, 4, 9, 5, 8]`, `y = [2, 0, 7, 4, 9, 10, 3, 6, 8, 1, 5]` -/
def a_s04_007 : Equiv.Perm (Fin 11) := ⟨![0, 6, 4, 5, 7, 9, 1, 3, 10, 8, 2], ![0, 6, 10, 7, 2, 3, 1, 4, 9, 5, 8], by decide, by decide⟩
def b_s04_007 : Equiv.Perm (Fin 11) := ⟨![1, 9, 0, 6, 3, 10, 7, 2, 8, 4, 5], ![2, 0, 7, 4, 9, 10, 3, 6, 8, 1, 5], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- R ∈ D survivor `s04_007` of Cl(10, 6) segment 4 (Round 56 §2.5): `t = XXXYxxY` is conjugate to neither `s = xyxyXYYXYXYYXyxyxyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxyXXXXXXXyxyyxyxyyxYYXYxyyyxyyXYYXYXYYXY`: in the `M11` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_s04_007 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyxyXYYXYXYYXyxyxyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxyXXXXXXXyxyyxyxyyxYYXYxyyyxyyXYYXYXYYXY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s04_007 b_s04_007 _ _ _ 1 (by decide) (by decide)


#print axioms not_conj_s01_001
#print axioms not_conj_s00_003
#print axioms not_conj_s02_001
#print axioms not_conj_s02_002
#print axioms not_conj_s04_001
#print axioms not_conj_s04_002
#print axioms not_conj_s04_003
#print axioms not_conj_s04_004
#print axioms not_conj_s04_007
#print axioms not_conj_of_perm

end ACResearch.Round56.EnSepCl106
