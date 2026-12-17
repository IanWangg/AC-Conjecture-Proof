import Mathlib

/-!
# Round 57, track en: two Round 56 level-3-only separations of Cl(10, 6) as Lean theorems (research/round-57-en.md §3)

Round 56 (research/round-56-en.md §2) separated four R ∈ D survivors of Cl(10, 6) only at level 3 (twisted Fox
certificates `s00_001`, `s00_002`, `s04_005`, `s04_006`).  Two of them are separated by fixed points in the AFFINE
permutation action `v ↦ ρ(g) v + f(g)` of `G_W` defined by a module and cocycle of their Round 56 certificate
(`experiments/round57_en_afflean.py`; see `ACResearch.Round57.EnTwFox` §2 for why this is an action of `G_W`):
* `s00_002`: base `M₁₁` (GQuotients image), 5-dimensional module over `F_3`, 243 points: `nfix t = 0`, `nfix s = 3`;
* `s04_005`: base `S₇`, 6-dimensional module over `F_2`, 64 points: `nfix t = 0`, `nfix s = 8`.
Here the two generators are simply given as permutations; that `W` acts trivially is checked by `decide`.
(`s04_006` is separated in a transitive affine action of degree 16384 only; `s00_001` in none of its certificate
modules: there `t` and `s` have the same fixed-point counts.)

The criterion `not_conj_of_perm` and its helpers are copied verbatim from `ACResearch.Round56.EnSep`.
No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round57.EnSepCl106r56

-- the `by decide` proofs of the 64- and 243-point generators need a deeper recursion limit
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

/-- affine action of `G_W` on `F_3^5` (243 points): `x . v = ρ(x) v + b₁`, `y . v = ρ(y) v + b₂` -/
def a_s00_002 : Equiv.Perm (Fin 243) := ⟨![165, 228, 210, 92, 155, 110, 25, 61, 43, 134, 89, 152, 31, 13, 76, 198, 180, 216, 64, 46, 1, 240, 195, 177, 140, 122, 104, 23, 59, 41, 163, 226, 208, 96, 159, 114, 205, 187, 223, 129, 84, 147, 29, 11, 74, 135, 117, 99, 71, 53, 8, 238, 193, 175, 94, 157, 112, 18, 54, 36, 170, 233, 215, 33, 15, 78, 203, 185, 221, 127, 82, 145, 236, 191, 173, 142, 124, 106, 66, 48, 3, 172, 235, 190, 105, 141, 123, 5, 68, 50, 111, 93, 156, 38, 20, 56, 214, 169, 232, 80, 35, 17, 220, 202, 184, 144, 126, 81, 0, 63, 45, 179, 242, 197, 103, 139, 121, 212, 167, 230, 109, 91, 154, 42, 24, 60, 151, 133, 88, 75, 30, 12, 218, 200, 182, 101, 137, 119, 7, 70, 52, 174, 237, 192, 40, 22, 58, 207, 162, 225, 116, 98, 161, 222, 204, 186, 149, 131, 86, 73, 28, 10, 188, 224, 206, 85, 148, 130, 9, 72, 27, 118, 100, 136, 51, 6, 69, 194, 176, 239, 57, 39, 21, 227, 209, 164, 160, 115, 97, 16, 79, 34, 183, 219, 201, 83, 146, 128, 189, 171, 234, 125, 107, 143, 49, 4, 67, 158, 113, 95, 55, 37, 19, 231, 213, 168, 87, 150, 132, 14, 77, 32, 181, 217, 199, 47, 2, 65, 196, 178, 241, 120, 102, 138, 229, 211, 166, 153, 108, 90, 62, 44, 26], ![108, 20, 226, 80, 205, 87, 175, 138, 50, 168, 161, 43, 131, 13, 219, 64, 189, 101, 57, 212, 94, 182, 145, 27, 124, 6, 242, 170, 160, 42, 130, 12, 221, 63, 191, 100, 59, 211, 93, 181, 144, 29, 123, 8, 241, 110, 19, 225, 79, 204, 89, 174, 140, 49, 58, 210, 95, 180, 146, 28, 125, 7, 240, 109, 18, 227, 78, 206, 88, 176, 139, 48, 169, 159, 44, 129, 14, 220, 65, 190, 99, 107, 70, 195, 40, 165, 158, 216, 128, 10, 239, 121, 3, 91, 54, 209, 33, 188, 151, 47, 172, 135, 232, 114, 26, 84, 77, 202, 238, 120, 5, 90, 56, 208, 35, 187, 150, 46, 171, 137, 231, 116, 25, 86, 76, 201, 106, 69, 197, 39, 167, 157, 218, 127, 9, 45, 173, 136, 233, 115, 24, 85, 75, 203, 105, 71, 196, 41, 166, 156, 217, 126, 11, 237, 122, 4, 92, 55, 207, 34, 186, 152, 148, 30, 185, 0, 236, 118, 215, 97, 60, 199, 81, 74, 141, 53, 178, 23, 229, 111, 16, 222, 134, 192, 104, 67, 155, 37, 162, 198, 83, 73, 143, 52, 177, 22, 228, 113, 15, 224, 133, 194, 103, 66, 154, 36, 164, 147, 32, 184, 2, 235, 117, 214, 96, 62, 17, 223, 132, 193, 102, 68, 153, 38, 163, 149, 31, 183, 1, 234, 119, 213, 98, 61, 200, 82, 72, 142, 51, 179, 21, 230, 112], by decide, by decide⟩
def b_s00_002 : Equiv.Perm (Fin 243) := ⟨![0, 162, 81, 228, 147, 66, 132, 51, 213, 237, 156, 75, 114, 33, 195, 9, 171, 90, 123, 42, 204, 18, 180, 99, 219, 138, 57, 113, 32, 194, 17, 179, 98, 236, 155, 74, 26, 188, 107, 218, 137, 56, 122, 41, 203, 227, 146, 65, 131, 50, 212, 8, 170, 89, 223, 142, 61, 118, 37, 199, 22, 184, 103, 127, 46, 208, 4, 166, 85, 232, 151, 70, 13, 175, 94, 241, 160, 79, 109, 28, 190, 193, 112, 31, 97, 16, 178, 73, 235, 154, 106, 25, 187, 55, 217, 136, 202, 121, 40, 64, 226, 145, 211, 130, 49, 88, 7, 169, 60, 222, 141, 198, 117, 36, 102, 21, 183, 207, 126, 45, 84, 3, 165, 69, 231, 150, 93, 12, 174, 78, 240, 159, 189, 108, 27, 83, 2, 164, 68, 230, 149, 215, 134, 53, 77, 239, 158, 197, 116, 35, 92, 11, 173, 206, 125, 44, 101, 20, 182, 59, 221, 140, 143, 62, 224, 38, 200, 119, 185, 104, 23, 47, 209, 128, 167, 86, 5, 152, 71, 233, 176, 95, 14, 161, 80, 242, 29, 191, 110, 163, 82, 1, 148, 67, 229, 52, 214, 133, 157, 76, 238, 34, 196, 115, 172, 91, 10, 43, 205, 124, 181, 100, 19, 139, 58, 220, 30, 192, 111, 177, 96, 15, 153, 72, 234, 186, 105, 24, 135, 54, 216, 39, 201, 120, 144, 63, 225, 48, 210, 129, 168, 87, 6], ![0, 191, 136, 121, 66, 176, 242, 106, 51, 15, 206, 151, 127, 72, 182, 221, 85, 30, 21, 212, 157, 115, 60, 170, 227, 91, 36, 134, 79, 186, 216, 83, 28, 13, 201, 149, 113, 58, 165, 231, 98, 43, 19, 207, 155, 119, 64, 171, 237, 104, 49, 7, 195, 143, 229, 93, 41, 26, 214, 159, 108, 56, 163, 235, 99, 47, 5, 193, 138, 123, 71, 178, 223, 87, 35, 11, 199, 144, 129, 77, 184, 2, 190, 135, 120, 68, 175, 241, 105, 53, 17, 205, 150, 126, 74, 181, 220, 84, 32, 23, 211, 156, 114, 62, 169, 226, 90, 38, 133, 78, 188, 218, 82, 27, 12, 203, 148, 112, 57, 167, 233, 97, 42, 18, 209, 154, 118, 63, 173, 239, 103, 48, 6, 197, 142, 228, 95, 40, 25, 213, 161, 110, 55, 162, 234, 101, 46, 4, 192, 140, 125, 70, 177, 222, 89, 34, 10, 198, 146, 131, 76, 183, 1, 189, 137, 122, 67, 174, 240, 107, 52, 16, 204, 152, 128, 73, 180, 219, 86, 31, 22, 210, 158, 116, 61, 168, 225, 92, 37, 132, 80, 187, 217, 81, 29, 14, 202, 147, 111, 59, 166, 232, 96, 44, 20, 208, 153, 117, 65, 172, 238, 102, 50, 8, 196, 141, 230, 94, 39, 24, 215, 160, 109, 54, 164, 236, 100, 45, 3, 194, 139, 124, 69, 179, 224, 88, 33, 9, 200, 145, 130, 75, 185], by decide, by decide⟩

set_option maxRecDepth 100000 in
theorem not_conj_s00_002 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyXXXXXXXXyyyyxyyyxyXYxyyyxYXYYYXYYYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s00_002 b_s00_002 _ _ _ 1 (by decide) (by decide)

/-- affine action of `G_W` on `F_2^6` (64 points): `x . v = ρ(x) v + b₁`, `y . v = ρ(y) v + b₂` -/
def a_s04_005 : Equiv.Perm (Fin 64) := ⟨![46, 38, 14, 6, 47, 39, 15, 7, 44, 36, 12, 4, 45, 37, 13, 5, 42, 34, 10, 2, 43, 35, 11, 3, 40, 32, 8, 0, 41, 33, 9, 1, 62, 54, 30, 22, 63, 55, 31, 23, 60, 52, 28, 20, 61, 53, 29, 21, 58, 50, 26, 18, 59, 51, 27, 19, 56, 48, 24, 16, 57, 49, 25, 17], ![27, 31, 19, 23, 11, 15, 3, 7, 26, 30, 18, 22, 10, 14, 2, 6, 59, 63, 51, 55, 43, 47, 35, 39, 58, 62, 50, 54, 42, 46, 34, 38, 25, 29, 17, 21, 9, 13, 1, 5, 24, 28, 16, 20, 8, 12, 0, 4, 57, 61, 49, 53, 41, 45, 33, 37, 56, 60, 48, 52, 40, 44, 32, 36], by decide, by decide⟩
def b_s04_005 : Equiv.Perm (Fin 64) := ⟨![0, 3, 5, 6, 9, 10, 12, 15, 17, 18, 20, 23, 24, 27, 29, 30, 33, 34, 36, 39, 40, 43, 45, 46, 48, 51, 53, 54, 57, 58, 60, 63, 1, 2, 4, 7, 8, 11, 13, 14, 16, 19, 21, 22, 25, 26, 28, 31, 32, 35, 37, 38, 41, 42, 44, 47, 49, 50, 52, 55, 56, 59, 61, 62], ![0, 32, 33, 1, 34, 2, 3, 35, 36, 4, 5, 37, 6, 38, 39, 7, 40, 8, 9, 41, 10, 42, 43, 11, 12, 44, 45, 13, 46, 14, 15, 47, 48, 16, 17, 49, 18, 50, 51, 19, 20, 52, 53, 21, 54, 22, 23, 55, 24, 56, 57, 25, 58, 26, 27, 59, 60, 28, 29, 61, 30, 62, 63, 31], by decide, by decide⟩

set_option maxRecDepth 100000 in
theorem not_conj_s04_005 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXyxxy".toList) * (c * toFG (parse "xyXyyyXyxYYYxYYY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyxyyXyyyXyxYxYXYxYYYxYYXYXXXXXXXXXY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_s04_005 b_s04_005 _ _ _ 1 (by decide) (by decide)


#print axioms not_conj_s00_002
#print axioms not_conj_s04_005
#print axioms not_conj_of_perm

end ACResearch.Round57.EnSepCl106r56
