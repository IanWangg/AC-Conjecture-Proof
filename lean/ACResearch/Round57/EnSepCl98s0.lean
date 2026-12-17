import Mathlib

/-!
# Round 57, track en: two R ∈ D survivors of the partial Cl(9, 8), segment 00 (research/round-57-en.md §2.2)

Setting as in `ACResearch.Round56.EnSep`: `(W, t)` lies in `Fam(W, [s])` iff
`t * (c * s ^ e * c⁻¹)⁻¹ ∈ normalClosure {W}` for some `c` and `e = ±1` (Round 30 Lemma D).  The criterion
`not_conj_of_perm` and its helpers are copied verbatim from `ACResearch.Round56.EnSep`, so that this file only imports
Mathlib.  Lean permutations act on the left, so each generator is stored as
`⟨inverse of the right-action list, right-action list⟩`.

Segment 00 of the new Cl(9, 8) classes (519,992 candidate pairs of the partial closure) left 4 pairs after the
five-stage pipeline, all with the hidden reflection in `D`.  Two of them (`t = XXXYxxY`) are separated here through
the AFFINE permutation action `v ↦ ρ(g) v + f(g)` of `G_W` on `F_ℓ^d`, where `ρ` is a composition factor of a
permutation module of a finite image of `G_W` and `f` the Fox cocycle of the level-3 certificate
(`certificates/round57_en_twfox_n9c8p1seg00.txt`, generator `experiments/round57_en_afflean.py`; that this is an
action is `ACResearch.Round57.EnTwFox.affine_mul`, but here the two generators are simply given as permutations and
`W` is checked to act trivially by `decide`):
* `c98_004` (`W = x⁹yx²YXYxyX⁸yXY³XY³XYxy³xy³Xy`, `s = x⁹yX⁸y`): base GAP's `AlternatingGroup(7)`, `F_2^6`, 64 points,
  `nfix t = 4`, `nfix s = 0`;
* `c98_003` (`W = x¹⁰yX⁹Y²XY³XY³Xyxyxy³xy³xy²`, `s = xyXY³XY³Xyxy³`): base GAP's `PGL(2, 7)` (degree 8), `F_2^8`,
  256 points (one orbit), `nfix t = 0`, `nfix s = 2`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round57.EnSepCl98s0

-- the `by decide` proofs of the 64- and 256-point generators need a deeper recursion limit (and the 256-point
-- relator check a larger heartbeat budget, set on that theorem only)
set_option maxRecDepth 200000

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


/-! ## §1: the two separations -/

/-- affine action of `G_W` on `F_2^6` (64 points): `x . v = ρ(x) v + b₁`, `y . v = ρ(y) v + b₂` -/
def a_c98_004 : Equiv.Perm (Fin 64) := ⟨![32, 35, 34, 33, 46, 45, 44, 47, 52, 55, 54, 53, 58, 57, 56, 59, 48, 51, 50, 49, 62, 61, 60, 63, 36, 39, 38, 37, 42, 41, 40, 43, 16, 19, 18, 17, 30, 29, 28, 31, 4, 7, 6, 5, 10, 9, 8, 11, 0, 3, 2, 1, 14, 13, 12, 15, 20, 23, 22, 21, 26, 25, 24, 27], ![48, 51, 50, 49, 40, 43, 42, 41, 46, 45, 44, 47, 54, 53, 52, 55, 32, 35, 34, 33, 56, 59, 58, 57, 62, 61, 60, 63, 38, 37, 36, 39, 0, 3, 2, 1, 24, 27, 26, 25, 30, 29, 28, 31, 6, 5, 4, 7, 16, 19, 18, 17, 8, 11, 10, 9, 14, 13, 12, 15, 22, 21, 20, 23], by decide, by decide⟩
def b_c98_004 : Equiv.Perm (Fin 64) := ⟨![2, 3, 13, 12, 26, 27, 21, 20, 22, 23, 25, 24, 14, 15, 1, 0, 38, 39, 41, 40, 62, 63, 49, 48, 50, 51, 61, 60, 42, 43, 37, 36, 6, 7, 9, 8, 30, 31, 17, 16, 18, 19, 29, 28, 10, 11, 5, 4, 34, 35, 45, 44, 58, 59, 53, 52, 54, 55, 57, 56, 46, 47, 33, 32], ![15, 14, 0, 1, 47, 46, 32, 33, 35, 34, 44, 45, 3, 2, 12, 13, 39, 38, 40, 41, 7, 6, 8, 9, 11, 10, 4, 5, 43, 42, 36, 37, 63, 62, 48, 49, 31, 30, 16, 17, 19, 18, 28, 29, 51, 50, 60, 61, 23, 22, 24, 25, 55, 54, 56, 57, 59, 58, 52, 53, 27, 26, 20, 21], by decide, by decide⟩

set_option maxRecDepth 100000 in
theorem not_conj_c98_004 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xxxxxxxxxyXXXXXXXXy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyxxYXYxyXXXXXXXXyXYYYXYYYXYxyyyxyyyXy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_c98_004 b_c98_004 _ _ _ 1 (by decide) (by decide)

/-- affine action of `G_W` on `F_2^8` (256 points): `x . v = ρ(x) v + b₁`, `y . v = ρ(y) v + b₂` -/
def a_c98_003 : Equiv.Perm (Fin 256) := ⟨![226, 240, 199, 213, 130, 144, 167, 181, 66, 80, 103, 117, 34, 48, 7, 21, 228, 246, 193, 211, 132, 150, 161, 179, 68, 86, 97, 115, 36, 54, 1, 19, 98, 112, 71, 85, 2, 16, 39, 53, 194, 208, 231, 245, 162, 176, 135, 149, 100, 118, 65, 83, 4, 22, 33, 51, 196, 214, 225, 243, 164, 182, 129, 147, 180, 166, 145, 131, 212, 198, 241, 227, 20, 6, 49, 35, 116, 102, 81, 67, 178, 160, 151, 133, 210, 192, 247, 229, 18, 0, 55, 37, 114, 96, 87, 69, 52, 38, 17, 3, 84, 70, 113, 99, 148, 134, 177, 163, 244, 230, 209, 195, 50, 32, 23, 5, 82, 64, 119, 101, 146, 128, 183, 165, 242, 224, 215, 197, 61, 47, 24, 10, 93, 79, 120, 106, 157, 143, 184, 170, 253, 239, 216, 202, 59, 41, 30, 12, 91, 73, 126, 108, 155, 137, 190, 172, 251, 233, 222, 204, 189, 175, 152, 138, 221, 207, 248, 234, 29, 15, 56, 42, 125, 111, 88, 74, 187, 169, 158, 140, 219, 201, 254, 236, 27, 9, 62, 44, 123, 105, 94, 76, 107, 121, 78, 92, 11, 25, 46, 60, 203, 217, 238, 252, 171, 185, 142, 156, 109, 127, 72, 90, 13, 31, 40, 58, 205, 223, 232, 250, 173, 191, 136, 154, 235, 249, 206, 220, 139, 153, 174, 188, 75, 89, 110, 124, 43, 57, 14, 28, 237, 255, 200, 218, 141, 159, 168, 186, 77, 95, 104, 122, 45, 63, 8, 26], ![89, 30, 36, 99, 52, 115, 73, 14, 254, 185, 131, 196, 147, 212, 238, 169, 37, 98, 88, 31, 72, 15, 53, 114, 130, 197, 255, 184, 239, 168, 146, 213, 113, 54, 12, 75, 28, 91, 97, 38, 214, 145, 171, 236, 187, 252, 198, 129, 13, 74, 112, 55, 96, 39, 29, 90, 170, 237, 215, 144, 199, 128, 186, 253, 117, 50, 8, 79, 24, 95, 101, 34, 210, 149, 175, 232, 191, 248, 194, 133, 9, 78, 116, 51, 100, 35, 25, 94, 174, 233, 211, 148, 195, 132, 190, 249, 93, 26, 32, 103, 48, 119, 77, 10, 250, 189, 135, 192, 151, 208, 234, 173, 33, 102, 92, 27, 76, 11, 49, 118, 134, 193, 251, 188, 235, 172, 150, 209, 121, 62, 4, 67, 20, 83, 105, 46, 222, 153, 163, 228, 179, 244, 206, 137, 5, 66, 120, 63, 104, 47, 21, 82, 162, 229, 223, 152, 207, 136, 178, 245, 81, 22, 44, 107, 60, 123, 65, 6, 246, 177, 139, 204, 155, 220, 230, 161, 45, 106, 80, 23, 64, 7, 61, 122, 138, 205, 247, 176, 231, 160, 154, 221, 85, 18, 40, 111, 56, 127, 69, 2, 242, 181, 143, 200, 159, 216, 226, 165, 41, 110, 84, 19, 68, 3, 57, 126, 142, 201, 243, 180, 227, 164, 158, 217, 125, 58, 0, 71, 16, 87, 109, 42, 218, 157, 167, 224, 183, 240, 202, 141, 1, 70, 124, 59, 108, 43, 17, 86, 166, 225, 219, 156, 203, 140, 182, 241], by decide, by decide⟩
def b_c98_003 : Equiv.Perm (Fin 256) := ⟨![16, 17, 18, 19, 38, 39, 36, 37, 1, 0, 3, 2, 55, 54, 53, 52, 224, 225, 226, 227, 214, 215, 212, 213, 241, 240, 243, 242, 199, 198, 197, 196, 246, 247, 244, 245, 192, 193, 194, 195, 231, 230, 229, 228, 209, 208, 211, 210, 6, 7, 4, 5, 48, 49, 50, 51, 23, 22, 21, 20, 33, 32, 35, 34, 46, 47, 44, 45, 24, 25, 26, 27, 63, 62, 61, 60, 9, 8, 11, 10, 222, 223, 220, 221, 232, 233, 234, 235, 207, 206, 205, 204, 249, 248, 251, 250, 200, 201, 202, 203, 254, 255, 252, 253, 217, 216, 219, 218, 239, 238, 237, 236, 56, 57, 58, 59, 14, 15, 12, 13, 41, 40, 43, 42, 31, 30, 29, 28, 72, 73, 74, 75, 126, 127, 124, 125, 89, 88, 91, 90, 111, 110, 109, 108, 184, 185, 186, 187, 142, 143, 140, 141, 169, 168, 171, 170, 159, 158, 157, 156, 174, 175, 172, 173, 152, 153, 154, 155, 191, 190, 189, 188, 137, 136, 139, 138, 94, 95, 92, 93, 104, 105, 106, 107, 79, 78, 77, 76, 121, 120, 123, 122, 118, 119, 116, 117, 64, 65, 66, 67, 103, 102, 101, 100, 81, 80, 83, 82, 134, 135, 132, 133, 176, 177, 178, 179, 151, 150, 149, 148, 161, 160, 163, 162, 144, 145, 146, 147, 166, 167, 164, 165, 129, 128, 131, 130, 183, 182, 181, 180, 96, 97, 98, 99, 86, 87, 84, 85, 113, 112, 115, 114, 71, 70, 69, 68], ![9, 8, 11, 10, 50, 51, 48, 49, 77, 76, 79, 78, 118, 119, 116, 117, 0, 1, 2, 3, 59, 58, 57, 56, 68, 69, 70, 71, 127, 126, 125, 124, 61, 60, 63, 62, 6, 7, 4, 5, 121, 120, 123, 122, 66, 67, 64, 65, 52, 53, 54, 55, 15, 14, 13, 12, 112, 113, 114, 115, 75, 74, 73, 72, 196, 197, 198, 199, 255, 254, 253, 252, 128, 129, 130, 131, 187, 186, 185, 184, 205, 204, 207, 206, 246, 247, 244, 245, 137, 136, 139, 138, 178, 179, 176, 177, 240, 241, 242, 243, 203, 202, 201, 200, 180, 181, 182, 183, 143, 142, 141, 140, 249, 248, 251, 250, 194, 195, 192, 193, 189, 188, 191, 190, 134, 135, 132, 133, 233, 232, 235, 234, 210, 211, 208, 209, 173, 172, 175, 174, 150, 151, 148, 149, 224, 225, 226, 227, 219, 218, 217, 216, 164, 165, 166, 167, 159, 158, 157, 156, 221, 220, 223, 222, 230, 231, 228, 229, 153, 152, 155, 154, 162, 163, 160, 161, 212, 213, 214, 215, 239, 238, 237, 236, 144, 145, 146, 147, 171, 170, 169, 168, 36, 37, 38, 39, 31, 30, 29, 28, 96, 97, 98, 99, 91, 90, 89, 88, 45, 44, 47, 46, 22, 23, 20, 21, 105, 104, 107, 106, 82, 83, 80, 81, 16, 17, 18, 19, 43, 42, 41, 40, 84, 85, 86, 87, 111, 110, 109, 108, 25, 24, 27, 26, 34, 35, 32, 33, 93, 92, 95, 94, 102, 103, 100, 101], by decide, by decide⟩

set_option maxHeartbeats 2000000 in
set_option maxRecDepth 200000 in
theorem not_conj_c98_003 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXYYXYYYXYYYXyxyxyyyxyyyxyy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_c98_003 b_c98_003 _ _ _ 1 (by decide) (by decide)

#print axioms not_conj_c98_004
#print axioms not_conj_c98_003
#print axioms not_conj_of_perm

end ACResearch.Round57.EnSepCl98s0
