import Mathlib

/-!
# Round 54, track en: permutation separations of Round 53's Cl(9, 0) survivors (research/round-54-en.md §3.2)

Setting (as in `ACResearch.Round53.EnPsl` and `ACResearch.Round54.EnSl3`).  For a frozen relator `W`, a node partner `s` and
a candidate torus partner `t`, `(W, t)` lies in the family `Fam(W, [s])` iff `t * (c * s ^ e * c⁻¹)⁻¹ ∈ normalClosure {W}`
in the free group for some `c` and `e = ±1` (Round 30 Lemma D).

* `nfix_conj`, `nfix_inv`: the number of fixed points of a permutation is invariant under conjugation and inversion.
* `not_conj_of_perm`: if `x ↦ a, y ↦ b` (permutations of `Fin K`, multiplied as functions) kills `W` and the `k`-th powers of
  the images of `t` and `s` have different numbers of fixed points, then `t` is conjugate to neither `s` nor `s⁻¹` modulo
  `normalClosure {W}`.
* `not_conjP_1` … `not_conjP_4`: four of Round 53's six Cl(9, 0) survivors, every one of them invisible to SL(2)
  (research/round-54-en.md §2.3), separated by images in A₁₀, A₁₀, M₁₂, M₁₁ found with GAP's `GQuotients`
  (`certificates/round54_en_gqsep_survivors.txt`; there the permutations act on the right, so the generators below are the
  inverses of the certificate's `a, b`).  The other two survivors are `EnSl3.not_conj3_1` and `EnSl3.not_conj3_3`.
* `not_conjP_5` (§4.1a): the decisive candidate `(W*, XYXYXYXYxY)`, `W* = x¹⁰yX⁹yxy³xy³xYXY³XY`, separated in `S₇`; `G_{W*}`
  has no irreducible `SL(2, ℂ)`-representation (computed), so this decisive pair is invisible to every SL(2)-trace.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round54.EnPerm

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

/-! ## Four Cl(9, 0) survivors (Round 53), s = W_E = xyXYYYXYYYXyxyyy (or its mirror for the second) -/

/-- A₁₀ image (degree 10) -/
def a1 : Equiv.Perm (Fin 10) := ⟨![0, 1, 2, 9, 6, 5, 4, 8, 3, 7], ![0, 1, 2, 8, 6, 5, 4, 9, 7, 3], by decide, by decide⟩
def b1 : Equiv.Perm (Fin 10) := ⟨![8, 0, 1, 2, 3, 4, 5, 6, 7, 9], ![1, 2, 3, 4, 5, 6, 7, 8, 0, 9], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- `W = xxxxxxxxxyXXXXXXXXYxyyyxyyyxYXYYYXy` (type F, rank 26), `t = XXXYxxY` -/
theorem not_conjP_1 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyXXXXXXXXYxyyyxyyyxYXYYYXy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a1 b1 _ _ _ 1 (by decide) (by decide)

/-- A₁₀ image (degree 10) -/
def a2 : Equiv.Perm (Fin 10) := ⟨![0, 1, 2, 6, 3, 5, 9, 4, 8, 7], ![0, 1, 2, 4, 7, 5, 3, 9, 8, 6], by decide, by decide⟩
def b2 : Equiv.Perm (Fin 10) := ⟨![6, 0, 1, 2, 3, 4, 5, 9, 7, 8], ![1, 2, 3, 4, 5, 6, 0, 8, 9, 7], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- `W = xxxxxxxxxyxYYYxYYYxyXyyyXYXXXXXXXXY` (type F, rank 28), mirrored `s = xyXyyyXyxYYYxYYY`, `t = XXXyxxy` -/
theorem not_conjP_2 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXyxxy".toList) * (c * toFG (parse "xyXyyyXyxYYYxYYY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyxYYYxYYYxyXyyyXYXXXXXXXXY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a2 b2 _ _ _ 1 (by decide) (by decide)

/-- M₁₂ image (degree 12) -/
def a3 : Equiv.Perm (Fin 12) :=
  ⟨![2, 0, 11, 8, 3, 1, 6, 4, 9, 7, 10, 5], ![1, 5, 0, 4, 7, 11, 6, 9, 3, 8, 10, 2], by decide, by decide⟩
def b3 : Equiv.Perm (Fin 12) :=
  ⟨![9, 7, 10, 4, 11, 5, 2, 3, 8, 0, 1, 6], ![9, 10, 6, 7, 3, 5, 11, 1, 8, 0, 2, 4], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- `W = xxxxxxxxxyxyyyxyyyxYXYYYXYXXXXXXXXy` (type F, rank 24), `t = XXXYxxY` -/
theorem not_conjP_3 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyxyyyxyyyxYXYYYXYXXXXXXXXy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a3 b3 _ _ _ 1 (by decide) (by decide)

/-- M₁₁ image (degree 11) -/
def a4 : Equiv.Perm (Fin 11) :=
  ⟨![0, 3, 7, 9, 10, 1, 5, 2, 4, 8, 6], ![0, 5, 7, 1, 8, 6, 10, 2, 9, 3, 4], by decide, by decide⟩
def b4 : Equiv.Perm (Fin 11) :=
  ⟨![9, 4, 8, 6, 10, 0, 2, 1, 5, 7, 3], ![5, 7, 6, 10, 1, 8, 3, 9, 2, 0, 4], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- `W = xxxxxxxxxyXXXXXXXXyyXYYYXYxyyyxyyyxYY` (type F, rank 30), `t = XXXYxxY` -/
theorem not_conjP_4 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyXXXXXXXXyyXYYYXYxyyyxyyyxYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a4 b4 _ _ _ 1 (by decide) (by decide)

/-- `x ↦ a5`, `y ↦ b5` in `S₇` (inverses of the certificate's right-action images `1,2,3,4,5,6,0` and `1,4,6,0,5,2,3`,
`certificates/round54_en_permsep_n10c2.txt.gz`) kills `W* = x¹⁰yX⁹yxy³xy³xYXY³XY`. -/
def a5 : Equiv.Perm (Fin 7) :=
  ⟨![6, 0, 1, 2, 3, 4, 5], ![1, 2, 3, 4, 5, 6, 0], by decide, by decide⟩
def b5 : Equiv.Perm (Fin 7) :=
  ⟨![3, 0, 5, 6, 1, 4, 2], ![1, 4, 6, 0, 5, 2, 3], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- Round 54 en §4.1a: the decisive candidate `(W*, XYXYXYXYxY)` (hidden reflection `[[1, 0], [5, -1]] ∉ D`) is not a
family member: `t` is conjugate to neither `s` nor `s⁻¹` modulo `⟨⟨W*⟩⟩` (`t` has 4 fixed points in `S₇`, `s` none).
`G_{W*}` has no irreducible `SL(2, ℂ)`-representation (Singular, computed), so no `SL(2)`-trace sees this. -/
theorem not_conjP_5 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYXYXYxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXyxyyyxyyyxYXYYYXY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a5 b5 _ _ _ 1 (by decide) (by decide)

#print axioms nfix_conj
#print axioms nfix_inv
#print axioms evalP_eq
#print axioms not_conj_of_perm
#print axioms not_conjP_1
#print axioms not_conjP_2
#print axioms not_conjP_3
#print axioms not_conjP_4
#print axioms not_conjP_5

end ACResearch.Round54.EnPerm
