import Mathlib

/-!
# Round 57, track en: block-translation separations (research/round-57-en.md §3.3)

**Criterion.** Let `G_W` act on `Fin (n * l) = Fin n × ZMod l` (point `l * i + z`) so that every element maps the fibre
over `i` to the fibre over `π(g) i` by a translation `z ↦ z + d`.  Such actions come from a cocycle `f` of the
permutation module `F_l^n` of a degree-`n` image `π` of `G_W`: `g · (i, z) = (π(g) i, z + f(g)(π(g) i))` (equivalently,
from a homomorphism of a point stabiliser to `ZMod l`: Shapiro's lemma).  If `t = c s' c⁻¹` modulo `W`, then `c` carries
a fibre fixed by `s'^k` to a fibre fixed by `t^k` with the same translation.  So if some fibre fixed by `s'^k` has a
translation that no fibre fixed by `t^k` has, then `t` is not conjugate to `s'` (`not_conj_of_blockTr`).  The test is
sign-specific (it does not exclude `s'⁻¹`), and the two signs may use different actions.

It formalises the three R ∈ D pairs of Round 56 that had level-3 certificates only and no fixed-point separation in a
small action:
* `c11` (Cl(9, 6) segment 3; Round 56 c11): `e = +1` over the `GQuotients` image `S₈` (degree 8, `l = 3`, 24 points);
  `e = -1` by the exponent sum of `y` mod 3 (`n = 1`, 3 points);
* `s00_001` (Cl(10, 6) segment 0): over the low-index image `C₅ ⋊ C₄` (degree 5): `e = +1` with `l = 3` (15 points),
  `e = -1` with `l = 13` (65 points);
* `s04_006` (Cl(10, 6) segment 4): `e = +1` over `A₇` (degree 7, `l = 3`, squares `t², s²`, 21 points); `e = -1` over
  `PSL(2, 13)` (degree 14, `l = 5`, 70 points).
The data are found and checked by `experiments/round57_en_blocklean.py`.  The infrastructure (`parse`, `toFG`,
`evalP`, `repP`, `evalP_eq`) is copied verbatim from `ACResearch.Round56.EnSep`.  No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round57.EnBlockTr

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
    · simpa [ACResearch.Round57.EnBlockTr.repP] using ha
    · simpa [ACResearch.Round57.EnBlockTr.repP] using hb
  | inv_of i _ =>
    fin_cases i
    · simpa [ACResearch.Round57.EnBlockTr.repP] using ha'
    · simpa [ACResearch.Round57.EnBlockTr.repP] using hb'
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

-- the `by decide` proofs of the 65- and 70-point generators need a deeper recursion limit
set_option maxRecDepth 100000

/-- `c11p`, sign `+1`: block translations of `Fin 8 × ZMod 3` (24 points) from a cocycle of the
permutation module `F_3^8` of a degree-8 image (generators: right-action lists `x = [2, 4, 1, 7, 5, 0, 3, 6]`, `y = [1, 2, 3, 4, 0, 6, 5, 7]`;
`β = [2, 2, 1, 0, 0, 1, 0, 0, 2, 0, 0, 0, 0, 0, 0, 1]`) -/
def a_c11p : Equiv.Perm (Fin 24) := ⟨![16, 17, 15, 7, 8, 6, 2, 0, 1, 18, 19, 20, 5, 3, 4, 12, 13, 14, 21, 22, 23, 9, 10, 11], ![7, 8, 6, 13, 14, 12, 5, 3, 4, 21, 22, 23, 15, 16, 17, 2, 0, 1, 9, 10, 11, 18, 19, 20], by decide, by decide⟩
def b_c11p : Equiv.Perm (Fin 24) := ⟨![12, 13, 14, 2, 0, 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 18, 19, 20, 15, 16, 17, 22, 23, 21], ![4, 5, 3, 6, 7, 8, 9, 10, 11, 12, 13, 14, 0, 1, 2, 18, 19, 20, 15, 16, 17, 23, 21, 22], by decide, by decide⟩

/-- `c11m`, sign `-1`: block translations of `Fin 1 × ZMod 3` (3 points) from a cocycle of the
permutation module `F_3^1` of a degree-1 image (generators: right-action lists `x = [0]`, `y = [0]`;
`β = [0, 1]`) -/
def a_c11m : Equiv.Perm (Fin 3) := ⟨![0, 1, 2], ![0, 1, 2], by decide, by decide⟩
def b_c11m : Equiv.Perm (Fin 3) := ⟨![1, 2, 0], ![2, 0, 1], by decide, by decide⟩

/-- `s00_001p`, sign `+1`: block translations of `Fin 5 × ZMod 3` (15 points) from a cocycle of the
permutation module `F_3^5` of a degree-5 image (generators: right-action lists `x = [0, 3, 4, 1, 2]`, `y = [1, 4, 0, 3, 2]`;
`β = [1, 2, 2, 0, 0, 1, 0, 0, 1, 0]`) -/
def a_s00_001p : Equiv.Perm (Fin 15) := ⟨![1, 2, 0, 9, 10, 11, 12, 13, 14, 5, 3, 4, 8, 6, 7], ![2, 0, 1, 10, 11, 9, 13, 14, 12, 3, 4, 5, 6, 7, 8], by decide, by decide⟩
def b_s00_001p : Equiv.Perm (Fin 15) := ⟨![6, 7, 8, 1, 2, 0, 12, 13, 14, 10, 11, 9, 3, 4, 5], ![5, 3, 4, 12, 13, 14, 0, 1, 2, 11, 9, 10, 6, 7, 8], by decide, by decide⟩

/-- `s00_001m`, sign `-1`: block translations of `Fin 5 × ZMod 13` (65 points) from a cocycle of the
permutation module `F_13^5` of a degree-5 image (generators: right-action lists `x = [0, 3, 4, 1, 2]`, `y = [1, 4, 0, 3, 2]`;
`β = [10, 5, 11, 6, 4, 10, 9, 0, 5, 10]`) -/
def a_s00_001m : Equiv.Perm (Fin 65) := ⟨![10, 11, 12, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 45, 46, 47, 48, 49, 50, 51, 39, 40, 41, 42, 43, 44, 56, 57, 58, 59, 60, 61, 62, 63, 64, 52, 53, 54, 55, 18, 19, 20, 21, 22, 23, 24, 25, 13, 14, 15, 16, 17, 37, 38, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36], ![3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 0, 1, 2, 47, 48, 49, 50, 51, 39, 40, 41, 42, 43, 44, 45, 46, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 52, 53, 20, 21, 22, 23, 24, 25, 13, 14, 15, 16, 17, 18, 19, 35, 36, 37, 38, 26, 27, 28, 29, 30, 31, 32, 33, 34], by decide, by decide⟩
def b_s00_001m : Equiv.Perm (Fin 65) := ⟨![26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 10, 11, 12, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 62, 63, 64, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 44, 45, 46, 47, 48, 49, 50, 51, 39, 40, 41, 42, 43, 22, 23, 24, 25, 13, 14, 15, 16, 17, 18, 19, 20, 21], ![16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 13, 14, 15, 56, 57, 58, 59, 60, 61, 62, 63, 64, 52, 53, 54, 55, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 47, 48, 49, 50, 51, 39, 40, 41, 42, 43, 44, 45, 46, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 26, 27, 28], by decide, by decide⟩

/-- `s04_006p`, sign `+1`: block translations of `Fin 7 × ZMod 3` (21 points) from a cocycle of the
permutation module `F_3^7` of a degree-7 image (generators: right-action lists `x = [1, 4, 6, 5, 3, 2, 0]`, `y = [1, 2, 3, 4, 0, 5, 6]`;
`β = [1, 2, 1, 0, 2, 1, 2, 2, 0, 0, 2, 1, 1, 1]`) -/
def a_s04_006p : Equiv.Perm (Fin 21) := ⟨![20, 18, 19, 1, 2, 0, 16, 17, 15, 14, 12, 13, 5, 3, 4, 9, 10, 11, 7, 8, 6], ![5, 3, 4, 13, 14, 12, 20, 18, 19, 15, 16, 17, 10, 11, 9, 8, 6, 7, 1, 2, 0], by decide, by decide⟩
def b_s04_006p : Equiv.Perm (Fin 21) := ⟨![13, 14, 12, 2, 0, 1, 3, 4, 5, 6, 7, 8, 11, 9, 10, 16, 17, 15, 19, 20, 18], ![4, 5, 3, 6, 7, 8, 9, 10, 11, 13, 14, 12, 2, 0, 1, 17, 15, 16, 20, 18, 19], by decide, by decide⟩

/-- `s04_006m`, sign `-1`: block translations of `Fin 14 × ZMod 5` (70 points) from a cocycle of the
permutation module `F_5^14` of a degree-14 image (generators: right-action lists `x = [1, 3, 10, 8, 12, 2, 11, 6, 7, 13, 4, 0, 9, 5]`, `y = [11, 0, 4, 9, 5, 1, 10, 13, 7, 8, 3, 12, 2, 6]`;
`β = [0, 2, 2, 0, 0, 0, 0, 0, 4, 4, 1, 1, 0, 3, 1, 3, 1, 1, 2, 2, 3, 3, 4, 0, 2, 4, 1, 0]`) -/
def a_s04_006m : Equiv.Perm (Fin 70) := ⟨![56, 57, 58, 59, 55, 0, 1, 2, 3, 4, 25, 26, 27, 28, 29, 7, 8, 9, 5, 6, 51, 52, 53, 54, 50, 68, 69, 65, 66, 67, 35, 36, 37, 38, 39, 44, 40, 41, 42, 43, 15, 16, 17, 18, 19, 60, 61, 62, 63, 64, 12, 13, 14, 10, 11, 30, 31, 32, 33, 34, 20, 21, 22, 23, 24, 49, 45, 46, 47, 48], ![5, 6, 7, 8, 9, 18, 19, 15, 16, 17, 53, 54, 50, 51, 52, 40, 41, 42, 43, 44, 60, 61, 62, 63, 64, 10, 11, 12, 13, 14, 55, 56, 57, 58, 59, 30, 31, 32, 33, 34, 36, 37, 38, 39, 35, 66, 67, 68, 69, 65, 24, 20, 21, 22, 23, 4, 0, 1, 2, 3, 45, 46, 47, 48, 49, 27, 28, 29, 25, 26], by decide, by decide⟩
def b_s04_006m : Equiv.Perm (Fin 70) := ⟨![8, 9, 5, 6, 7, 27, 28, 29, 25, 26, 61, 62, 63, 64, 60, 52, 53, 54, 50, 51, 11, 12, 13, 14, 10, 22, 23, 24, 20, 21, 65, 66, 67, 68, 69, 44, 40, 41, 42, 43, 45, 46, 47, 48, 49, 16, 17, 18, 19, 15, 33, 34, 30, 31, 32, 1, 2, 3, 4, 0, 59, 55, 56, 57, 58, 38, 39, 35, 36, 37], ![59, 55, 56, 57, 58, 2, 3, 4, 0, 1, 24, 20, 21, 22, 23, 49, 45, 46, 47, 48, 28, 29, 25, 26, 27, 8, 9, 5, 6, 7, 52, 53, 54, 50, 51, 67, 68, 69, 65, 66, 36, 37, 38, 39, 35, 40, 41, 42, 43, 44, 18, 19, 15, 16, 17, 61, 62, 63, 64, 60, 14, 10, 11, 12, 13, 30, 31, 32, 33, 34], by decide, by decide⟩


/-! ## §3: the three separations -/

set_option maxRecDepth 100000 in
/-- **c11**: Round 56 c11 (Cl(9, 6) segment 3).
`t = XYXYYXYXYxyyxyxyyxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`, `W = xxxxxxxxyXXXXXXXXyyxYYXYYYXYxYXXyxyyyxyyXYY`. -/
theorem not_conj_c11 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYYXYXYxyyxyxyyxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyXXXXXXXXyyxYYXYYYXYxYXXyxyyyxyyXYY".toList)} : Set (FreeGroup (Fin 2))) := by
  rintro ⟨c, e, he, hmem⟩
  rcases he with he | he <;> subst he
  · rw [zpow_one] at hmem
    exact not_conj_of_blockTr (fibL 3) (difL 3) a_c11p b_c11p (by unfold BlockTr; decide)
      (by unfold BlockTr; decide) (by unfold BlockTr; decide) (by unfold BlockTr; decide) (parse "xxxxxxxxyXXXXXXXXyyxYYXYYYXYxYXXyxyyyxyyXYY".toList)
      (by decide) (toFG (parse "xyXYYYXYYYXyxyyy".toList)) (parse "XYXYYXYXYxyyxyxyyxY".toList) 1 6
      (by rw [evalP_eq]; decide) (by rw [evalP_eq]; decide) ⟨c, hmem⟩
  · rw [zpow_neg_one] at hmem
    exact not_conj_of_blockTr (fibL 3) (difL 3) a_c11m b_c11m (by unfold BlockTr; decide)
      (by unfold BlockTr; decide) (by unfold BlockTr; decide) (by unfold BlockTr; decide) (parse "xxxxxxxxyXXXXXXXXyyxYYXYYYXYxYXXyxyyyxyyXYY".toList)
      (by decide) (toFG (parse "xyXYYYXYYYXyxyyy".toList))⁻¹ (parse "XYXYYXYXYxyyxyxyyxY".toList) 1 0
      (by rw [map_inv, evalP_eq]; decide) (by rw [map_inv, evalP_eq]; decide) ⟨c, hmem⟩

set_option maxRecDepth 100000 in
/-- **s00_001**: Round 56 s00_001 (Cl(10, 6) segment 0).
`t = XYXYYXYXYxyyxyxyyxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`, `W = xxxxxxxxxyXXXXXXXXyyyxyyyyxyyyxyXYYYXYYYYXYYY`. -/
theorem not_conj_s00_001 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYYXYXYxyyxyxyyxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyXXXXXXXXyyyxyyyyxyyyxyXYYYXYYYYXYYY".toList)} : Set (FreeGroup (Fin 2))) := by
  rintro ⟨c, e, he, hmem⟩
  rcases he with he | he <;> subst he
  · rw [zpow_one] at hmem
    exact not_conj_of_blockTr (fibL 3) (difL 3) a_s00_001p b_s00_001p (by unfold BlockTr; decide)
      (by unfold BlockTr; decide) (by unfold BlockTr; decide) (by unfold BlockTr; decide) (parse "xxxxxxxxxyXXXXXXXXyyyxyyyyxyyyxyXYYYXYYYYXYYY".toList)
      (by decide) (toFG (parse "xyXYYYXYYYXyxyyy".toList)) (parse "XYXYYXYXYxyyxyxyyxY".toList) 1 12
      (by rw [evalP_eq]; decide) (by rw [evalP_eq]; decide) ⟨c, hmem⟩
  · rw [zpow_neg_one] at hmem
    exact not_conj_of_blockTr (fibL 13) (difL 13) a_s00_001m b_s00_001m (by unfold BlockTr; decide)
      (by unfold BlockTr; decide) (by unfold BlockTr; decide) (by unfold BlockTr; decide) (parse "xxxxxxxxxyXXXXXXXXyyyxyyyyxyyyxyXYYYXYYYYXYYY".toList)
      (by decide) (toFG (parse "xyXYYYXYYYXyxyyy".toList))⁻¹ (parse "XYXYYXYXYxyyxyxyyxY".toList) 1 52
      (by rw [map_inv, evalP_eq]; decide) (by rw [map_inv, evalP_eq]; decide) ⟨c, hmem⟩

set_option maxRecDepth 100000 in
/-- **s04_006**: Round 56 s04_006 (Cl(10, 6) segment 4).
`t = XXXYxxY` is conjugate to neither `s = xyXYYYXYYYXyxyyy` nor `s⁻¹` in `G_W`, `W = xxxxxxxxxxyXXXXXXXXXYYYYYxyyyxyyyxYXYYYXyyyyy`. -/
theorem not_conj_s04_006 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXYYYYYxyyyxyyyxYXYYYXyyyyy".toList)} : Set (FreeGroup (Fin 2))) := by
  rintro ⟨c, e, he, hmem⟩
  rcases he with he | he <;> subst he
  · rw [zpow_one] at hmem
    exact not_conj_of_blockTr (fibL 3) (difL 3) a_s04_006p b_s04_006p (by unfold BlockTr; decide)
      (by unfold BlockTr; decide) (by unfold BlockTr; decide) (by unfold BlockTr; decide) (parse "xxxxxxxxxxyXXXXXXXXXYYYYYxyyyxyyyxYXYYYXyyyyy".toList)
      (by decide) (toFG (parse "xyXYYYXYYYXyxyyy".toList)) (parse "XXXYxxY".toList) 2 3
      (by rw [evalP_eq]; decide) (by rw [evalP_eq]; decide) ⟨c, hmem⟩
  · rw [zpow_neg_one] at hmem
    exact not_conj_of_blockTr (fibL 5) (difL 5) a_s04_006m b_s04_006m (by unfold BlockTr; decide)
      (by unfold BlockTr; decide) (by unfold BlockTr; decide) (by unfold BlockTr; decide) (parse "xxxxxxxxxxyXXXXXXXXXYYYYYxyyyxyyyxYXYYYXyyyyy".toList)
      (by decide) (toFG (parse "xyXYYYXYYYXyxyyy".toList))⁻¹ (parse "XXXYxxY".toList) 1 25
      (by rw [map_inv, evalP_eq]; decide) (by rw [map_inv, evalP_eq]; decide) ⟨c, hmem⟩

#print axioms BlockTr.repP
#print axioms not_conj_of_blockTr
#print axioms not_conj_c11
#print axioms not_conj_s00_001
#print axioms not_conj_s04_006

end ACResearch.Round57.EnBlockTr
