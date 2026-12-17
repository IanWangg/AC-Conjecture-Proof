import Mathlib

/-!
# Round 57, track en: block-translation separations of two Cl(9, 8) survivors (research/round-57-en.md §2.2)

Same criterion as `ACResearch.Round57.EnBlockTr` (`not_conj_of_blockTr`, copied with its infrastructure, only the namespace in four `simpa` calls adapted, so
that this file only imports Mathlib): `G_W` acts on `Fin (n * l) = Fin n × ZMod l` by block translations built from a
cocycle of the permutation module `F_l^n` of a degree-`n` image; a fibre fixed by `s'^k` whose translation no fibre fixed
by `t^k` has shows that `t` is not conjugate to `s'`.  Sign-specific, so each sign gets its own action.

Segment 00 of the partial Cl(9, 8) candidates (519,992 pairs) left 4 pairs with the hidden reflection in `D` after the
five-stage pipeline.  The two with level-3 certificates only and no small affine fixed-point separation:
* `c98_001` (`R = (2, -1, 3, -2)`): over GAP's `GQuotients` image `S₈` (degree 8): `e = +1` with `l = 3`, squares
  (24 points); `e = -1` with `l = 5`, squares (40 points);
* `c98_002` (`R = (1, 0, 3, -1)`): over the `GQuotients` image `PSL(2, 13)` (degree 14) with `l = 2` (28 points, both
  signs).
Data found by `experiments/round57_en_blocksearch.py` and checked by `experiments/round57_en_blocklean.py`
(spec lines in `certificates/round57_en_blocktr_specs_c98.txt`).  No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round57.EnBlockTrCl98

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


/-! ## §1: block translations -/

/-- `g` maps two points of one fibre to two points of one fibre and preserves their difference. -/
def BlockTr {K : ℕ} (fib : Fin K → ℕ) (dif : Fin K → Fin K → ℕ) (g : Equiv.Perm (Fin K)) : Prop :=
  ∀ p q : Fin K, fib p = fib q → fib (g p) = fib (g q) ∧ dif (g p) (g q) = dif p q

theorem BlockTr.mul {K : ℕ} {fib : Fin K → ℕ} {dif : Fin K → Fin K → ℕ} {g h : Equiv.Perm (Fin K)}
    (hg : BlockTr fib dif g) (hh : BlockTr fib dif h) : BlockTr fib dif (g * h) := by
  intro p q hpq
  obtain ⟨h1, h2⟩ := hh p q hpq
  obtain ⟨g1, g2⟩ := hg (h p) (h q) h1
  exact ⟨g1, g2.trans h2⟩

/-- if the two generators and their inverses are block translations, so is every element of the image -/
theorem BlockTr.repP {K : ℕ} {fib : Fin K → ℕ} {dif : Fin K → Fin K → ℕ} (a b : Equiv.Perm (Fin K))
    (ha : BlockTr fib dif a) (hb : BlockTr fib dif b) (ha' : BlockTr fib dif a⁻¹) (hb' : BlockTr fib dif b⁻¹)
    (c : FreeGroup (Fin 2)) : BlockTr fib dif (repP a b c) := by
  induction c with
  | one =>
    intro p q h
    simp only [map_one, Equiv.Perm.one_apply]
    exact ⟨h, trivial⟩
  | of i =>
    fin_cases i
    · simpa [ACResearch.Round57.EnBlockTrCl98.repP] using ha
    · simpa [ACResearch.Round57.EnBlockTrCl98.repP] using hb
  | inv_of i _ =>
    fin_cases i
    · simpa [ACResearch.Round57.EnBlockTrCl98.repP] using ha'
    · simpa [ACResearch.Round57.EnBlockTrCl98.repP] using hb'
  | mul x y hx hy =>
    rw [map_mul]
    exact BlockTr.mul hx hy

/-- **Block-translation separation criterion.**  Suppose `W` acts trivially, the generators and their inverses act by
block translations, `s'^k` maps `p₀` into its own fibre, and no point `q` is moved by `t^k` inside its own fibre by the
difference `dif (s'^k p₀) p₀`.  Then `t` is not conjugate to `s'` modulo `W`. -/
theorem not_conj_of_blockTr {K : ℕ} (fib : Fin K → ℕ) (dif : Fin K → Fin K → ℕ) (a b : Equiv.Perm (Fin K))
    (ha : BlockTr fib dif a) (hb : BlockTr fib dif b) (ha' : BlockTr fib dif a⁻¹) (hb' : BlockTr fib dif b⁻¹)
    (W : List (Fin 4)) (hW : evalP a b W = 1) (s' : FreeGroup (Fin 2)) (t : List (Fin 4)) (k : ℕ) (p₀ : Fin K)
    (hfib : fib ((repP a b s' ^ k) p₀) = fib p₀)
    (hsep : ∀ q : Fin K, ¬ (fib ((evalP a b t ^ k) q) = fib q ∧
      dif ((evalP a b t ^ k) q) q = dif ((repP a b s' ^ k) p₀) p₀)) :
    ¬ ∃ c : FreeGroup (Fin 2),
      toFG t * (c * s' * c⁻¹)⁻¹ ∈ Subgroup.normalClosure ({toFG W} : Set (FreeGroup (Fin 2))) := by
  rintro ⟨c, hmem⟩
  have hle : Subgroup.normalClosure ({toFG W} : Set (FreeGroup (Fin 2))) ≤ (repP a b).ker := by
    apply Subgroup.normalClosure_le_normal
    intro w hw
    rw [Set.mem_singleton_iff] at hw
    subst hw
    rw [SetLike.mem_coe, MonoidHom.mem_ker, evalP_eq, hW]
  have h1 := hle hmem
  rw [MonoidHom.mem_ker, map_mul, map_inv, mul_inv_eq_one, map_mul, map_mul, map_inv, evalP_eq] at h1
  have key : (evalP a b t ^ k) (repP a b c p₀) = repP a b c ((repP a b s' ^ k) p₀) := by
    rw [h1, conj_pow]
    simp [Equiv.Perm.mul_apply]
  obtain ⟨f1, f2⟩ := BlockTr.repP a b ha hb ha' hb' c ((repP a b s' ^ k) p₀) p₀ hfib
  apply hsep (repP a b c p₀)
  rw [key]
  exact ⟨f1, f2⟩

/-- fibres of `Fin (n * l) = Fin n × ZMod l` (point `l * i + z`) and the difference of two points of a fibre -/
def fibL (l : ℕ) {K : ℕ} (p : Fin K) : ℕ := p.val / l
def difL (l : ℕ) {K : ℕ} (p q : Fin K) : ℕ := (p.val % l + l - q.val % l) % l
/-! ## §2: the actions -/

set_option maxRecDepth 100000

/-- `c98_001p`, sign `+1`: block translations of `Fin 8 × ZMod 3` (24 points) from a cocycle of the
permutation module `F_3^8` of a degree-8 image (generators: right-action lists `x = [0, 3, 6, 2, 7, 4, 5, 1]`, `y = [1, 2, 3, 4, 5, 0, 6, 7]`;
`β = [1, 0, 1, 0, 0, 2, 0, 1, 0, 2, 2, 0, 0, 2, 1, 1]`) -/
def a_c98_001p : Equiv.Perm (Fin 24) := ⟨![1, 2, 0, 22, 23, 21, 9, 10, 11, 3, 4, 5, 17, 15, 16, 18, 19, 20, 7, 8, 6, 12, 13, 14], ![2, 0, 1, 9, 10, 11, 20, 18, 19, 6, 7, 8, 21, 22, 23, 13, 14, 12, 15, 16, 17, 5, 3, 4], by decide, by decide⟩
def b_c98_001p : Equiv.Perm (Fin 24) := ⟨![17, 15, 16, 0, 1, 2, 5, 3, 4, 8, 6, 7, 9, 10, 11, 12, 13, 14, 19, 20, 18, 22, 23, 21], ![3, 4, 5, 7, 8, 6, 10, 11, 9, 12, 13, 14, 15, 16, 17, 1, 2, 0, 20, 18, 19, 23, 21, 22], by decide, by decide⟩

/-- `c98_001m`, sign `-1`: block translations of `Fin 8 × ZMod 5` (40 points) from a cocycle of the
permutation module `F_5^8` of a degree-8 image (generators: right-action lists `x = [0, 3, 6, 2, 7, 4, 5, 1]`, `y = [1, 2, 3, 4, 5, 0, 6, 7]`;
`β = [4, 1, 2, 4, 0, 3, 1, 0, 3, 0, 2, 1, 4, 3, 3, 4]`) -/
def a_c98_001m : Equiv.Perm (Fin 40) := ⟨![4, 0, 1, 2, 3, 35, 36, 37, 38, 39, 19, 15, 16, 17, 18, 6, 7, 8, 9, 5, 28, 29, 25, 26, 27, 31, 32, 33, 34, 30, 12, 13, 14, 10, 11, 20, 21, 22, 23, 24], ![1, 2, 3, 4, 0, 19, 15, 16, 17, 18, 33, 34, 30, 31, 32, 11, 12, 13, 14, 10, 35, 36, 37, 38, 39, 22, 23, 24, 20, 21, 29, 25, 26, 27, 28, 5, 6, 7, 8, 9], by decide, by decide⟩
def b_c98_001m : Equiv.Perm (Fin 40) := ⟨![28, 29, 25, 26, 27, 3, 4, 0, 1, 2, 5, 6, 7, 8, 9, 12, 13, 14, 10, 11, 16, 17, 18, 19, 15, 24, 20, 21, 22, 23, 33, 34, 30, 31, 32, 39, 35, 36, 37, 38], ![7, 8, 9, 5, 6, 10, 11, 12, 13, 14, 18, 19, 15, 16, 17, 24, 20, 21, 22, 23, 26, 27, 28, 29, 25, 2, 3, 4, 0, 1, 32, 33, 34, 30, 31, 36, 37, 38, 39, 35], by decide, by decide⟩

/-- `c98_002p`, sign `+1`: block translations of `Fin 14 × ZMod 2` (28 points) from a cocycle of the
permutation module `F_2^14` of a degree-14 image (generators: right-action lists `x = [1, 8, 11, 12, 6, 9, 0, 2, 10, 3, 13, 5, 7, 4]`, `y = [13, 0, 7, 1, 12, 3, 9, 10, 5, 2, 4, 8, 6, 11]`;
`β = [1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 1]`) -/
def a_c98_002p : Equiv.Perm (Fin 28) := ⟨![13, 12, 1, 0, 15, 14, 19, 18, 27, 26, 22, 23, 9, 8, 24, 25, 3, 2, 10, 11, 17, 16, 4, 5, 7, 6, 21, 20], ![3, 2, 17, 16, 22, 23, 25, 24, 13, 12, 18, 19, 1, 0, 5, 4, 21, 20, 7, 6, 27, 26, 10, 11, 14, 15, 9, 8], by decide, by decide⟩
def b_c98_002p : Equiv.Perm (Fin 28) := ⟨![2, 3, 7, 6, 19, 18, 11, 10, 21, 20, 16, 17, 24, 25, 5, 4, 23, 22, 13, 12, 14, 15, 27, 26, 9, 8, 0, 1], ![26, 27, 0, 1, 15, 14, 3, 2, 25, 24, 7, 6, 19, 18, 20, 21, 10, 11, 5, 4, 9, 8, 17, 16, 12, 13, 23, 22], by decide, by decide⟩

/-- `c98_002m`, sign `-1`: block translations of `Fin 14 × ZMod 2` (28 points) from a cocycle of the
permutation module `F_2^14` of a degree-14 image (generators: right-action lists `x = [1, 8, 11, 12, 6, 9, 0, 2, 10, 3, 13, 5, 7, 4]`, `y = [13, 0, 7, 1, 12, 3, 9, 10, 5, 2, 4, 8, 6, 11]`;
`β = [1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 1]`) -/
def a_c98_002m : Equiv.Perm (Fin 28) := ⟨![13, 12, 1, 0, 15, 14, 19, 18, 27, 26, 22, 23, 9, 8, 24, 25, 3, 2, 10, 11, 17, 16, 4, 5, 7, 6, 21, 20], ![3, 2, 17, 16, 22, 23, 25, 24, 13, 12, 18, 19, 1, 0, 5, 4, 21, 20, 7, 6, 27, 26, 10, 11, 14, 15, 9, 8], by decide, by decide⟩
def b_c98_002m : Equiv.Perm (Fin 28) := ⟨![2, 3, 7, 6, 19, 18, 11, 10, 21, 20, 16, 17, 24, 25, 5, 4, 23, 22, 13, 12, 14, 15, 27, 26, 9, 8, 0, 1], ![26, 27, 0, 1, 15, 14, 3, 2, 25, 24, 7, 6, 19, 18, 20, 21, 10, 11, 5, 4, 9, 8, 17, 16, 12, 13, 23, 22], by decide, by decide⟩

/-! ## §3: the two separations -/

set_option maxRecDepth 100000 in
/-- **c98_001**: Cl(9, 8) segment 00 survivor (R ∈ D).
`t = XYXYYXYXYxyyxyxyyxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`, `W = xxxxxxxxyXXXXXXXyyyyxyyyxyyyyxyXYYYYXYYYXYYYY`. -/
theorem not_conj_c98_001 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYYXYXYxyyxyxyyxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyXXXXXXXyyyyxyyyxyyyyxyXYYYYXYYYXYYYY".toList)} : Set (FreeGroup (Fin 2))) := by
  rintro ⟨c, e, he, hmem⟩
  rcases he with he | he <;> subst he
  · rw [zpow_one] at hmem
    exact not_conj_of_blockTr (fibL 3) (difL 3) a_c98_001p b_c98_001p (by unfold BlockTr; decide)
      (by unfold BlockTr; decide) (by unfold BlockTr; decide) (by unfold BlockTr; decide) (parse "xxxxxxxxyXXXXXXXyyyyxyyyxyyyyxyXYYYYXYYYXYYYY".toList)
      (by decide) (toFG (parse "xyXYYYXYYYXyxyyy".toList)) (parse "XYXYYXYXYxyyxyxyyxY".toList) 2 6
      (by rw [evalP_eq]; decide) (by rw [evalP_eq]; decide) ⟨c, hmem⟩
  · rw [zpow_neg_one] at hmem
    exact not_conj_of_blockTr (fibL 5) (difL 5) a_c98_001m b_c98_001m (by unfold BlockTr; decide)
      (by unfold BlockTr; decide) (by unfold BlockTr; decide) (by unfold BlockTr; decide) (parse "xxxxxxxxyXXXXXXXyyyyxyyyxyyyyxyXYYYYXYYYXYYYY".toList)
      (by decide) (toFG (parse "xyXYYYXYYYXyxyyy".toList))⁻¹ (parse "XYXYYXYXYxyyxyxyyxY".toList) 2 10
      (by rw [map_inv, evalP_eq]; decide) (by rw [map_inv, evalP_eq]; decide) ⟨c, hmem⟩

set_option maxRecDepth 100000 in
/-- **c98_002**: Cl(9, 8) segment 00 survivor (R ∈ D).
`t = XYxYxYYxYxYXyyXyXyy` is conjugate to neither `s = xyXyyyXyxYYYxYYY` nor `s⁻¹` in `G_W`, `W = xxxxxxxxyXXXXXXXXyyXYxYYYxYXyyyXYYxyXyyyXyxYY`. -/
theorem not_conj_c98_002 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYxYxYYxYxYXyyXyXyy".toList) * (c * toFG (parse "xyXyyyXyxYYYxYYY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyXXXXXXXXyyXYxYYYxYXyyyXYYxyXyyyXyxYY".toList)} : Set (FreeGroup (Fin 2))) := by
  rintro ⟨c, e, he, hmem⟩
  rcases he with he | he <;> subst he
  · rw [zpow_one] at hmem
    exact not_conj_of_blockTr (fibL 2) (difL 2) a_c98_002p b_c98_002p (by unfold BlockTr; decide)
      (by unfold BlockTr; decide) (by unfold BlockTr; decide) (by unfold BlockTr; decide) (parse "xxxxxxxxyXXXXXXXXyyXYxYYYxYXyyyXYYxyXyyyXyxYY".toList)
      (by decide) (toFG (parse "xyXyyyXyxYYYxYYY".toList)) (parse "XYxYxYYxYxYXyyXyXyy".toList) 1 14
      (by rw [evalP_eq]; decide) (by rw [evalP_eq]; decide) ⟨c, hmem⟩
  · rw [zpow_neg_one] at hmem
    exact not_conj_of_blockTr (fibL 2) (difL 2) a_c98_002m b_c98_002m (by unfold BlockTr; decide)
      (by unfold BlockTr; decide) (by unfold BlockTr; decide) (by unfold BlockTr; decide) (parse "xxxxxxxxyXXXXXXXXyyXYxYYYxYXyyyXYYxyXyyyXyxYY".toList)
      (by decide) (toFG (parse "xyXyyyXyxYYYxYYY".toList))⁻¹ (parse "XYxYxYYxYxYXyyXyXyy".toList) 1 14
      (by rw [map_inv, evalP_eq]; decide) (by rw [map_inv, evalP_eq]; decide) ⟨c, hmem⟩

#print axioms not_conj_of_blockTr
#print axioms not_conj_c98_001
#print axioms not_conj_c98_002

end ACResearch.Round57.EnBlockTrCl98
