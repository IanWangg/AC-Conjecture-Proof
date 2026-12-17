import Mathlib

/-!
# Round 57, track en: the four R ∈ D survivors of Cl(10, 6) segment 3 (research/round-57-en.md §1)

Setting as in `ACResearch.Round56.EnSep`: `(W, t)` lies in `Fam(W, [s])` iff
`t * (c * s ^ e * c⁻¹)⁻¹ ∈ normalClosure {W}` for some `c` and `e = ±1` (Round 30 Lemma D).  The criterion
`not_conj_of_perm` and its helpers are copied verbatim from `ACResearch.Round56.EnSep`, so that this file only imports
Mathlib.  Lean permutations act on the left, so each generator is stored as
`⟨inverse of the right-action list, right-action list⟩`.

Segment 3 of the new Cl(10, 6) classes (640,014 candidate pairs) left 4 pairs, all with the hidden reflection in `D`
and all with `s = xyXYYYXYYYXyxyyy`, `t = XXXYxxY`.  All four are separated:
* `s03_001`: GAP's `GQuotients` image `M₁₁` of degree 11 (`nfix t = 2`, `nfix s = 1`);
* `s03_003`: GAP's permutation group `PSU(3, 3)` of degree 91 (`nfix t = 3`, `nfix s = 0`);
* `s03_002`, `s03_004`: separated by level-3 (twisted Fox) quotients only; here they are separated through the AFFINE
  permutation action `v ↦ ρ(g) v + f(g)` of `G_W` on `F_2^4` (base `A₇`, 16 points) and on `F_2^6` (base `S₇`,
  64 points), where `ρ` is a composition factor of a permutation module of the base and `f` the Fox cocycle of the
  certificate (`experiments/round57_en_afflean.py`; that this is an action is `ACResearch.Round57.EnTwFox.affine_mul`,
  but here the two generators are simply given as permutations and `W` is checked to act trivially by `decide`).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round57.EnSepCl106s3

-- the `by decide` proofs of the 64- and 91-point generators need a deeper recursion limit
set_option maxRecDepth 100000

/-! ## §0: infrastructure (copied from `ACResearch.Round56.EnSep`) -/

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


/-! ## §1: the four separations -/

/-- `M11` image of `G_W` (GQuotients, degree 11); right-action images `x = [0, 7, 8, 1, 10, 2, 5, 4, 9, 6, 3]`, `y = [6, 8, 3, 0, 7, 4, 10, 5, 1, 2, 9]` -/
def a_s03_001 : Equiv.Perm (Fin 11) := ⟨![0, 3, 5, 10, 7, 6, 9, 1, 2, 8, 4], ![0, 7, 8, 1, 10, 2, 5, 4, 9, 6, 3], by decide, by decide⟩
def b_s03_001 : Equiv.Perm (Fin 11) := ⟨![3, 8, 9, 2, 5, 7, 0, 4, 1, 10, 6], ![6, 8, 3, 0, 7, 4, 10, 5, 1, 2, 9], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- open R ∈ D pair `s03_001` of Round 57 (Cl(10, 6) segment 3): `t = XXXYxxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxxyXXXXXXXXXYYYYYXYYYXYxyyyxyyyxyyyyy`: in the `M11` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_s03_001 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXYYYYYXYYYXYxyyyxyyyxyyyyy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s03_001 b_s03_001 _ _ _ 1 (by decide) (by decide)

/-- `PSU(3,3)` image of `G_W` (GQuotients, degree 91); right-action images `x = [0, 8, 7, 6, 3, 1, 4, 9, 5, 2, 81, 76, 77, 80, 79, 73, 75, 74, 78, 65, 66, 64, 68, 72, 71, 69, 70, 67, 61, 60, 62, 55, 56, 59, 58, 63, 57, 33, 35, 34, 29, 30, 36, 32, 31, 28, 13, 14, 18, 16, 15, 11, 10, 12, 17, 44, 43, 42, 39, 37, 40, 45, 41, 38, 82, 83, 84, 85, 86, 87, 88, 89, 90, 50, 54, 49, 51, 53, 48, 47, 46, 52, 21, 19, 20, 27, 22, 25, 26, 24, 23]`, `y = [54, 77, 55, 38, 13, 88, 30, 5, 71, 24, 14, 8, 76, 35, 60, 19, 43, 66, 83, 23, 34, 80, 12, 65, 9, 87, 37, 58, 68, 84, 78, 56, 7, 44, 10, 31, 25, 86, 64, 74, 40, 16, 57, 3, 26, 33, 32, 20, 73, 4, 89, 15, 67, 61, 39, 50, 49, 0, 52, 48, 47, 53, 51, 46, 41, 62, 79, 69, 28, 85, 21, 11, 2, 59, 42, 75, 82, 22, 70, 29, 6, 17, 1, 18, 81, 27, 45, 36, 63, 90, 72]` -/
def a_s03_003 : Equiv.Perm (Fin 91) := ⟨![0, 5, 9, 4, 6, 8, 3, 2, 1, 7, 52, 51, 53, 46, 47, 50, 49, 54, 48, 83, 84, 82, 86, 90, 89, 87, 88, 85, 45, 40, 41, 44, 43, 37, 39, 38, 42, 59, 63, 58, 60, 62, 57, 56, 55, 61, 80, 79, 78, 75, 73, 76, 81, 77, 74, 31, 32, 36, 34, 33, 29, 28, 30, 35, 21, 19, 20, 27, 22, 25, 26, 24, 23, 15, 17, 16, 11, 12, 18, 14, 13, 10, 64, 65, 66, 67, 68, 69, 70, 71, 72], ![0, 8, 7, 6, 3, 1, 4, 9, 5, 2, 81, 76, 77, 80, 79, 73, 75, 74, 78, 65, 66, 64, 68, 72, 71, 69, 70, 67, 61, 60, 62, 55, 56, 59, 58, 63, 57, 33, 35, 34, 29, 30, 36, 32, 31, 28, 13, 14, 18, 16, 15, 11, 10, 12, 17, 44, 43, 42, 39, 37, 40, 45, 41, 38, 82, 83, 84, 85, 86, 87, 88, 89, 90, 50, 54, 49, 51, 53, 48, 47, 46, 52, 21, 19, 20, 27, 22, 25, 26, 24, 23], by decide, by decide⟩
def b_s03_003 : Equiv.Perm (Fin 91) := ⟨![57, 82, 72, 43, 49, 7, 80, 32, 11, 24, 34, 71, 22, 4, 10, 51, 41, 81, 83, 15, 47, 70, 77, 19, 9, 36, 44, 85, 68, 79, 6, 35, 46, 45, 20, 13, 87, 26, 3, 54, 40, 64, 74, 16, 33, 86, 63, 60, 59, 56, 55, 62, 58, 61, 0, 2, 31, 42, 27, 73, 14, 53, 65, 88, 38, 23, 17, 52, 28, 67, 78, 8, 90, 48, 39, 75, 12, 1, 30, 66, 21, 84, 76, 18, 29, 69, 37, 25, 5, 50, 89], ![54, 77, 55, 38, 13, 88, 30, 5, 71, 24, 14, 8, 76, 35, 60, 19, 43, 66, 83, 23, 34, 80, 12, 65, 9, 87, 37, 58, 68, 84, 78, 56, 7, 44, 10, 31, 25, 86, 64, 74, 40, 16, 57, 3, 26, 33, 32, 20, 73, 4, 89, 15, 67, 61, 39, 50, 49, 0, 52, 48, 47, 53, 51, 46, 41, 62, 79, 69, 28, 85, 21, 11, 2, 59, 42, 75, 82, 22, 70, 29, 6, 17, 1, 18, 81, 27, 45, 36, 63, 90, 72], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- open R ∈ D pair `s03_003` of Round 57 (Cl(10, 6) segment 3): `t = XXXYxxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`,
`W = xxxxxxxxxxyXXXXXXXXXyyXyxyyyxyyyyxYYXYYYXYxYY`: in the `PSU(3,3)` image `nfix(t^1) ≠ nfix(s^1)`. -/
theorem not_conj_s03_003 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXyyXyxyyyxyyyyxYYXYYYXYxYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s03_003 b_s03_003 _ _ _ 1 (by decide) (by decide)

/-- affine action of `G_W` on `F_2^4` (16 points): `x . v = ρ(x) v + b₁`, `y . v = ρ(y) v + b₂` -/
def a_s03_002 : Equiv.Perm (Fin 16) := ⟨![3, 4, 5, 2, 8, 15, 14, 9, 6, 1, 0, 7, 13, 10, 11, 12], ![10, 9, 3, 0, 1, 2, 8, 11, 4, 7, 13, 14, 15, 12, 6, 5], by decide, by decide⟩
def b_s03_002 : Equiv.Perm (Fin 16) := ⟨![8, 12, 3, 7, 15, 11, 4, 0, 6, 2, 13, 9, 1, 5, 10, 14], ![7, 12, 9, 2, 6, 13, 8, 3, 0, 11, 14, 5, 1, 10, 15, 4], by decide, by decide⟩

set_option maxRecDepth 100000 in
theorem not_conj_s03_002 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXyyyyyxyyyxyyyxYXYYYXYYYYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s03_002 b_s03_002 _ _ _ 1 (by decide) (by decide)

/-- affine action of `G_W` on `F_2^6` (64 points): `x . v = ρ(x) v + b₁`, `y . v = ρ(y) v + b₂` -/
def a_s03_004 : Equiv.Perm (Fin 64) := ⟨![8, 13, 46, 43, 12, 9, 42, 47, 54, 51, 16, 21, 50, 55, 20, 17, 60, 57, 26, 31, 56, 61, 30, 27, 2, 7, 36, 33, 6, 3, 32, 37, 40, 45, 14, 11, 44, 41, 10, 15, 22, 19, 48, 53, 18, 23, 52, 49, 28, 25, 58, 63, 24, 29, 62, 59, 34, 39, 4, 1, 38, 35, 0, 5], ![62, 59, 24, 29, 58, 63, 28, 25, 0, 5, 38, 35, 4, 1, 34, 39, 10, 15, 44, 41, 14, 11, 40, 45, 52, 49, 18, 23, 48, 53, 22, 19, 30, 27, 56, 61, 26, 31, 60, 57, 32, 37, 6, 3, 36, 33, 2, 7, 42, 47, 12, 9, 46, 43, 8, 13, 20, 17, 50, 55, 16, 21, 54, 51], by decide, by decide⟩
def b_s03_004 : Equiv.Perm (Fin 64) := ⟨![4, 6, 0, 2, 5, 7, 1, 3, 52, 54, 48, 50, 53, 55, 49, 51, 36, 38, 32, 34, 37, 39, 33, 35, 20, 22, 16, 18, 21, 23, 17, 19, 28, 30, 24, 26, 29, 31, 25, 27, 44, 46, 40, 42, 45, 47, 41, 43, 60, 62, 56, 58, 61, 63, 57, 59, 12, 14, 8, 10, 13, 15, 9, 11], ![2, 6, 3, 7, 0, 4, 1, 5, 58, 62, 59, 63, 56, 60, 57, 61, 26, 30, 27, 31, 24, 28, 25, 29, 34, 38, 35, 39, 32, 36, 33, 37, 18, 22, 19, 23, 16, 20, 17, 21, 42, 46, 43, 47, 40, 44, 41, 45, 10, 14, 11, 15, 8, 12, 9, 13, 50, 54, 51, 55, 48, 52, 49, 53], by decide, by decide⟩

set_option maxRecDepth 100000 in
theorem not_conj_s03_004 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXYYxYXYYYXYYxyyyyxyyyxyXyy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s03_004 b_s03_004 _ _ _ 1 (by decide) (by decide)


#print axioms not_conj_s03_001
#print axioms not_conj_s03_002
#print axioms not_conj_s03_003
#print axioms not_conj_s03_004
#print axioms not_conj_of_perm

end ACResearch.Round57.EnSepCl106s3
