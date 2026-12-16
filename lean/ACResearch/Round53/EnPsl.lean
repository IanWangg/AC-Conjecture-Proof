import Mathlib

/-!
# Round 53, track en: PSL(2, p) separation of frozen-family candidates (research/round-53-en.md §1)

Setting.  For a frozen relator `W` of the closure Cl(9, 0) of E(9), a node partner `s` and a candidate torus partner `t`,
the state `(W, t)` lies in the family `Fam(W, [s])` iff `t` is conjugate to `s` or `s⁻¹` in `G_W = ⟨x, y | W⟩`, i.e. iff
`t * (c * s ^ e * c⁻¹)⁻¹ ∈ normalClosure {W}` in the free group for some `c` and some `e = ±1` (Round 30 Lemma D).

* `trace_sep` (soundness of the PSL(2, ·) test): if `ρ : F → SL(2, R)` (any commutative ring `R`) sends `W` to `±1`,
  then every such `t` has `tr ρ t = ± tr ρ s`.  Hence `tr ρ t ∉ {tr ρ s, -tr ρ s}` proves that `(W, t)` is NOT in the
  family.  (Conjugates have equal trace; `ρ(normalClosure {W}) ⊆ {±1}` because `{±1}` is a central, hence normal,
  subgroup; `tr (g⁻¹) = tr g` in `SL(2, R)`.)
* `Q`, `evalW`, `toFG`, `evalW_toMat`: a word in the letters `x, X, y, Y` is evaluated on explicit 2 × 2 matrices over
  `ZMod p` (4-tuples, so that `decide` can run); `evalW_toMat` identifies this with `ρ (toFG w)` for
  `ρ = FreeGroup.lift ![A, B]`.
* `not_conj_k` (k = 1 … 10): ten of the 5,104 decisive pairs of Round 52 (frozen types F, N, A₊, A₋; primes 13 … 103),
  each separated by the certificate of `certificates/round53_en_pslsep_n9c0.txt.gz`, checked here by the kernel
  (`decide` on the explicit evaluations).  The full list of 5,673 certificates is checked by two independent programs
  (`experiments/round53_en_pslcheck.py` and a GAP script, see the report).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round53.EnPsl

open Matrix

/-! ## Soundness of the trace test -/

section Sound

variable {R : Type*} [CommRing R] {α : Type*}

/-- the subgroup `{1, -1}` of `SL(2, R)` (as matrices) -/
def pm : Subgroup (Matrix.SpecialLinearGroup (Fin 2) R) where
  carrier := {g | (g : Matrix (Fin 2) (Fin 2) R) = 1 ∨ (g : Matrix (Fin 2) (Fin 2) R) = -1}
  mul_mem' := by
    intro a b ha hb
    change (a : Matrix (Fin 2) (Fin 2) R) = 1 ∨ (a : Matrix (Fin 2) (Fin 2) R) = -1 at ha
    change (b : Matrix (Fin 2) (Fin 2) R) = 1 ∨ (b : Matrix (Fin 2) (Fin 2) R) = -1 at hb
    change ((a * b : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) = 1 ∨
      ((a * b : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) = -1
    rw [Matrix.SpecialLinearGroup.coe_mul]
    rcases ha with ha | ha <;> rcases hb with hb | hb <;> simp [ha, hb]
  one_mem' := by
    change ((1 : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) = 1 ∨
      ((1 : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) = -1
    left; exact Matrix.SpecialLinearGroup.coe_one
  inv_mem' := by
    intro a ha
    change (a : Matrix (Fin 2) (Fin 2) R) = 1 ∨ (a : Matrix (Fin 2) (Fin 2) R) = -1 at ha
    change ((a⁻¹ : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) = 1 ∨
      ((a⁻¹ : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) = -1
    rw [Matrix.SpecialLinearGroup.coe_inv]
    rcases ha with ha | ha
    · left; rw [ha, adjugate_one]
    · right; rw [ha, adjugate_fin_two]; ext i j; fin_cases i <;> fin_cases j <;> simp

theorem mem_pm (g : Matrix.SpecialLinearGroup (Fin 2) R) :
    g ∈ pm ↔ ((g : Matrix (Fin 2) (Fin 2) R) = 1 ∨ (g : Matrix (Fin 2) (Fin 2) R) = -1) := Iff.rfl

theorem pm_normal : (pm (R := R)).Normal := by
  constructor
  intro n hn g
  rw [mem_pm] at hn ⊢
  rw [Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul]
  have hg : (g : Matrix (Fin 2) (Fin 2) R) * ((g⁻¹ : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) = 1 := by
    rw [← Matrix.SpecialLinearGroup.coe_mul, mul_inv_cancel, Matrix.SpecialLinearGroup.coe_one]
  rcases hn with hn | hn
  · left; rw [hn, Matrix.mul_one, hg]
  · right; rw [hn, Matrix.mul_neg, Matrix.mul_one, Matrix.neg_mul, hg]

theorem trace_inv (g : Matrix.SpecialLinearGroup (Fin 2) R) :
    trace ((g⁻¹ : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) = trace (g : Matrix (Fin 2) (Fin 2) R) := by
  rw [Matrix.SpecialLinearGroup.coe_inv, adjugate_fin_two, trace_fin_two, trace_fin_two]
  simp [add_comm]

theorem trace_conj (c g : Matrix.SpecialLinearGroup (Fin 2) R) :
    trace ((c * g * c⁻¹ : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R)
      = trace (g : Matrix (Fin 2) (Fin 2) R) := by
  simp only [Matrix.SpecialLinearGroup.coe_mul]
  rw [trace_mul_comm, ← Matrix.mul_assoc, ← Matrix.SpecialLinearGroup.coe_mul, inv_mul_cancel, Matrix.SpecialLinearGroup.coe_one,
    Matrix.one_mul]

/-- **Soundness of the PSL(2, ·) family test.**  If `ρ W = ±1` and `t ≡ c s^e c⁻¹` modulo the normal closure of `W`
(`e = ±1`), then `tr ρ t = ± tr ρ s`. -/
theorem trace_sep (ρ : FreeGroup α →* Matrix.SpecialLinearGroup (Fin 2) R) (W s t c : FreeGroup α) (e : ℤ)
    (he : e = 1 ∨ e = -1)
    (hW : ((ρ W : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) = 1 ∨
      ((ρ W : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) = -1)
    (hmem : t * (c * s ^ e * c⁻¹)⁻¹ ∈ Subgroup.normalClosure ({W} : Set (FreeGroup α))) :
    trace ((ρ t : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R)
        = trace ((ρ s : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) ∨
      trace ((ρ t : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R)
        = -trace ((ρ s : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) := by
  have : (Subgroup.comap ρ pm).Normal := Subgroup.Normal.comap pm_normal ρ
  have hle : Subgroup.normalClosure ({W} : Set (FreeGroup α)) ≤ Subgroup.comap ρ pm := by
    apply Subgroup.normalClosure_le_normal
    intro w hw
    rw [Set.mem_singleton_iff] at hw
    subst hw
    rw [SetLike.mem_coe, Subgroup.mem_comap, mem_pm]
    exact hW
  have h1 := hle hmem
  rw [Subgroup.mem_comap, mem_pm] at h1
  have ht : t = (t * (c * s ^ e * c⁻¹)⁻¹) * (c * s ^ e * c⁻¹) := by group
  have hconj : ρ (c * s ^ e * c⁻¹) = ρ c * ρ s ^ e * (ρ c)⁻¹ := by
    rw [map_mul, map_mul, map_inv, map_zpow]
  have htr : trace ((ρ (c * s ^ e * c⁻¹) : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R)
      = trace ((ρ s : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) := by
    rw [hconj, trace_conj]
    rcases he with he | he <;> subst he
    · rw [zpow_one]
    · rw [_root_.zpow_neg, zpow_one]; exact trace_inv _
  have hmul : ((ρ t : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R)
      = ((ρ (t * (c * s ^ e * c⁻¹)⁻¹) : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R)
        * ((ρ (c * s ^ e * c⁻¹) : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) := by
    rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, ← ht]
  rcases h1 with h1 | h1
  · left; rw [hmul, h1, Matrix.one_mul, htr]
  · right; rw [hmul, h1, Matrix.neg_mul, Matrix.one_mul, trace_neg, htr]

end Sound

/-! ## Explicit evaluation over `ZMod p` -/

/-- a 2 × 2 matrix over `ZMod p`, row major -/
structure Q (p : ℕ) where
  a : ZMod p
  b : ZMod p
  c : ZMod p
  d : ZMod p
deriving DecidableEq

namespace Q
variable {p : ℕ}
def mul (m n : Q p) : Q p :=
  ⟨m.a * n.a + m.b * n.c, m.a * n.b + m.b * n.d, m.c * n.a + m.d * n.c, m.c * n.b + m.d * n.d⟩
def inv (m : Q p) : Q p := ⟨m.d, -m.b, -m.c, m.a⟩
def one : Q p := ⟨1, 0, 0, 1⟩
def negOne : Q p := ⟨-1, 0, 0, -1⟩
def tr (m : Q p) : ZMod p := m.a + m.d
def det (m : Q p) : ZMod p := m.a * m.d - m.b * m.c
def toMat (m : Q p) : Matrix (Fin 2) (Fin 2) (ZMod p) := !![m.a, m.b; m.c, m.d]

theorem toMat_mul (m n : Q p) : (m.mul n).toMat = m.toMat * n.toMat := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [mul, toMat, Matrix.mul_apply, Fin.sum_univ_two]
theorem toMat_one : (one : Q p).toMat = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [one, toMat]
theorem toMat_negOne : (negOne : Q p).toMat = -1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [negOne, toMat]
theorem tr_toMat (m : Q p) : trace m.toMat = m.tr := by simp [toMat, tr, trace_fin_two]
theorem det_toMat (m : Q p) : Matrix.det m.toMat = m.det := by simp [toMat, Q.det, Matrix.det_fin_two]

/-- the element of `SL(2, ZMod p)` of a 4-tuple with determinant 1 -/
def toSL (m : Q p) (h : m.det = 1) : Matrix.SpecialLinearGroup (Fin 2) (ZMod p) := ⟨m.toMat, by rw [det_toMat, h]⟩

theorem coe_toSL (m : Q p) (h : m.det = 1) :
    ((toSL m h : Matrix.SpecialLinearGroup (Fin 2) (ZMod p)) : Matrix (Fin 2) (Fin 2) (ZMod p)) = m.toMat := rfl

theorem adj_toMat (m : Q p) : adjugate m.toMat = m.inv.toMat := by
  rw [toMat, adjugate_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;> simp [inv, toMat]

theorem inv_toMat (m : Q p) (h : m.det = 1) :
    (((toSL m h)⁻¹ : Matrix.SpecialLinearGroup (Fin 2) (ZMod p)) : Matrix (Fin 2) (Fin 2) (ZMod p)) = m.inv.toMat := by
  rw [Matrix.SpecialLinearGroup.coe_inv, coe_toSL, adj_toMat]
end Q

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

/-- evaluation of a letter list on explicit matrices -/
def evalW {p : ℕ} (A B : Q p) : List (Fin 4) → Q p
  | [] => Q.one
  | l :: w => (match l with
      | 0 => A | 1 => A.inv | 2 => B | 3 => B.inv).mul (evalW A B w)

/-- the representation `x ↦ A, y ↦ B` -/
def rep {p : ℕ} (A B : Q p) (hA : A.det = 1) (hB : B.det = 1) :
    FreeGroup (Fin 2) →* Matrix.SpecialLinearGroup (Fin 2) (ZMod p) :=
  FreeGroup.lift (fun i => if i = 0 then Q.toSL A hA else Q.toSL B hB)

theorem evalW_toMat {p : ℕ} (A B : Q p) (hA : A.det = 1) (hB : B.det = 1) (w : List (Fin 4)) :
    ((rep A B hA hB (toFG w) : Matrix.SpecialLinearGroup (Fin 2) (ZMod p)) : Matrix (Fin 2) (Fin 2) (ZMod p))
      = (evalW A B w).toMat := by
  induction w with
  | nil => simp [toFG, evalW, Q.toMat_one]
  | cons l w ih =>
    have e1 : toFG (l :: w) = letter l * toFG w := by simp [toFG]
    rw [e1, map_mul, Matrix.SpecialLinearGroup.coe_mul, ih]
    simp only [evalW]
    rw [Q.toMat_mul]
    congr 1
    fin_cases l <;> simp [letter, rep, Q.coe_toSL, Q.adj_toMat]

/-- **Separation criterion in explicit form.**  If `det A = det B = 1`, `W(A, B) = ±1` and `tr t(A, B) ≠ ± tr s(A, B)`,
then `t` is conjugate to neither `s` nor `s⁻¹` in `⟨x, y | W⟩`. -/
theorem not_conj_of_eval {p : ℕ} (A B : Q p) (hA : A.det = 1) (hB : B.det = 1) (W s t : List (Fin 4))
    (hW : evalW A B W = Q.one ∨ evalW A B W = Q.negOne)
    (hst : (evalW A B t).tr ≠ (evalW A B s).tr ∧ (evalW A B t).tr ≠ -(evalW A B s).tr) :
    ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
      toFG t * (c * toFG s ^ e * c⁻¹)⁻¹ ∈ Subgroup.normalClosure ({toFG W} : Set (FreeGroup (Fin 2))) := by
  rintro ⟨c, e, he, hmem⟩
  have hW' : ((rep A B hA hB (toFG W) : Matrix.SpecialLinearGroup (Fin 2) (ZMod p)) : Matrix (Fin 2) (Fin 2) (ZMod p)) = 1 ∨
      ((rep A B hA hB (toFG W) : Matrix.SpecialLinearGroup (Fin 2) (ZMod p)) : Matrix (Fin 2) (Fin 2) (ZMod p)) = -1 := by
    rw [evalW_toMat]
    rcases hW with h | h
    · left; rw [h, Q.toMat_one]
    · right; rw [h, Q.toMat_negOne]
  have := trace_sep (rep A B hA hB) (toFG W) (toFG s) (toFG t) c e he hW' hmem
  rw [evalW_toMat, evalW_toMat, Q.tr_toMat, Q.tr_toMat] at this
  rcases this with h | h
  · exact hst.1 h
  · exact hst.2 h

/-! ## Ten decisive pairs of Cl(9, 0), kernel-checked

Each `not_conj_k` says: in `G_W = ⟨x, y | W⟩`, `t` is conjugate to neither `s` nor `s⁻¹`, so `(W, t) ∉ Fam(W, [s])`.
`W` is a frozen relator of Cl(9, 0), `s` its node partner, `t` a decisive candidate of Round 52 (hidden reflection
outside D). -/

set_option maxRecDepth 200000 in
/-- type N, p = 103: `W = xxxxxxxxyXXXXXXXXyxYXYYYXYYYXyxyyyxyy`, `s = xyXYYYXYYYXyxyyy`, `t = XXYXXYXYXXYXXYxyxyxxyxxyxyxY` -/
theorem not_conj_1 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXYXXYXYXXYXXYxyxyxxyxxyxyxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyXXXXXXXXyxYXYYYXYYYXyxyyyxyy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_eval (p := 103) ⟨0, 102, 1, 3⟩ ⟨74, 13, 3, 59⟩ (by decide) (by decide) _ _ _
    (by decide) (by decide)

set_option maxRecDepth 200000 in
/-- type F, p = 89: `W = xxxxxxxxyxyXXXXXXXXYYYxYYYxyXyyyXyyXXy`, `s = xxxxxxxxxYXXXXXXXXY`, `t = XYxYYYYxYXyyyyXyyyy` -/
theorem not_conj_2 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYxYYYYxYXyyyyXyyyy".toList) * (c * toFG (parse "xxxxxxxxxYXXXXXXXXY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyxyXXXXXXXXYYYxYYYxyXyyyXyyXXy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_eval (p := 89) ⟨0, 88, 1, 4⟩ ⟨25, 58, 2, 83⟩ (by decide) (by decide) _ _ _
    (by decide) (by decide)

set_option maxRecDepth 200000 in
/-- type F, p = 31: `W = xxxxxxxxxyxxyyxyXYYYXYYYXyXXXXXXXXYXXy`, `s = xxxxxxxxxyXXXXXXXXy`, `t = XYYYYXYYYYXyxyyyyxy` -/
theorem not_conj_3 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYYYYXYYYYXyxyyyyxy".toList) * (c * toFG (parse "xxxxxxxxxyXXXXXXXXy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyxxyyxyXYYYXYYYXyXXXXXXXXYXXy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_eval (p := 31) ⟨0, 30, 1, 3⟩ ⟨20, 29, 1, 17⟩ (by decide) (by decide) _ _ _
    (by decide) (by decide)

set_option maxRecDepth 200000 in
/-- type N, p = 31: `W = xxxxxxxxyXXXXXXXXyyXyyyXyxYYxYYYxYY`, `s = xyXyyyXyxYYYxYYY`, `t = XXYXYXXYXYXYXXYXYXXYxyxyxyxxyxyxxyxyxyxY` -/
theorem not_conj_4 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXYXYXXYXYXYXXYXYXXYxyxyxyxxyxyxxyxyxyxY".toList) * (c * toFG (parse "xyXyyyXyxYYYxYYY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyXXXXXXXXyyXyyyXyxYYxYYYxYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_eval (p := 31) ⟨0, 30, 1, 10⟩ ⟨16, 7, 1, 16⟩ (by decide) (by decide) _ _ _
    (by decide) (by decide)

set_option maxRecDepth 200000 in
/-- type A+, p = 31: `W = xxxxxxxxyXXXXXXXXYxyXyyyXyyxYYxYYYxYY`, `s = xyXyyyXyxYYYxYYY`, `t = XYXYXYXYXYXYXYXYXyxyxyxyxyxyxyxyxy` -/
theorem not_conj_5 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYXYXYXYXYXYXYXyxyxyxyxyxyxyxyxy".toList) * (c * toFG (parse "xyXyyyXyxYYYxYYY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyXXXXXXXXYxyXyyyXyyxYYxYYYxYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_eval (p := 31) ⟨0, 30, 1, 9⟩ ⟨16, 10, 1, 22⟩ (by decide) (by decide) _ _ _
    (by decide) (by decide)

set_option maxRecDepth 200000 in
/-- type A-, p = 31: `W = xxxxxxxxyyXXXXXXXyyxyxyyxYXYXYY`, `s = xxxxxxxxxyXXXXXXXXy`, `t = XYxYxYxYxYxYxYxYxYXyXyXyXyXyXyXyXy` -/
theorem not_conj_6 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYxYxYxYxYxYxYxYxYXyXyXyXyXyXyXyXy".toList) * (c * toFG (parse "xxxxxxxxxyXXXXXXXXy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyyXXXXXXXyyxyxyyxYXYXYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_eval (p := 31) ⟨0, 30, 1, 13⟩ ⟨12, 27, 1, 23⟩ (by decide) (by decide) _ _ _
    (by decide) (by decide)

set_option maxRecDepth 200000 in
/-- type F, p = 17: `W = xxxxxxxxyxyXyyXYxYxYYXXXXXXXXyyXYxYXXy`, `s = xxxxxxxxxYXXXXXXXXY`, `t = XYYXYYXyxyyxy` -/
theorem not_conj_7 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYYXYYXyxyyxy".toList) * (c * toFG (parse "xxxxxxxxxYXXXXXXXXY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyxyXyyXYxYxYYXXXXXXXXyyXYxYXXy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_eval (p := 17) ⟨0, 16, 1, 7⟩ ⟨15, 10, 1, 3⟩ (by decide) (by decide) _ _ _
    (by decide) (by decide)

set_option maxRecDepth 200000 in
/-- type N, p = 29: `W = xxxxxxxxyxYYXXXXXXXXyyXyyyXYxYYYxYYXy`, `s = xxxxxxxxxYXXXXXXXXY`, `t = XYYYYYYYYYYYYYXYYYYYYYYYYYYYXyxyyyyyyyyyyyyyxy` -/
theorem not_conj_8 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYYYYYYYYYYYYYXYYYYYYYYYYYYYXyxyyyyyyyyyyyyyxy".toList) * (c * toFG (parse "xxxxxxxxxYXXXXXXXXY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyxYYXXXXXXXXyyXyyyXYxYYYxYYXy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_eval (p := 29) ⟨0, 28, 1, 12⟩ ⟨1, 11, 3, 5⟩ (by decide) (by decide) _ _ _
    (by decide) (by decide)

set_option maxRecDepth 200000 in
/-- type A+, p = 13: `W = xxxxxxxxxyxYYYXYYYXyxyyyxyyXXXXXXXXyXy`, `s = xxxxxxxxxyXXXXXXXXy`, `t = XYXYYXYXYYXYYXYXYYXYXYxyyxyyxyxyyxyxyyxyyxY` -/
theorem not_conj_9 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYYXYXYYXYYXYXYYXYXYxyyxyyxyxyyxyxyyxyyxY".toList) * (c * toFG (parse "xxxxxxxxxyXXXXXXXXy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyxYYYXYYYXyxyyyxyyXXXXXXXXyXy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_eval (p := 13) ⟨0, 12, 1, 6⟩ ⟨0, 12, 1, 5⟩ (by decide) (by decide) _ _ _
    (by decide) (by decide)

set_option maxRecDepth 200000 in
/-- type N, p = 43: `W = xxxxxxxxxyXXXXXXXXyxyXYYYXYYYXyxyyy`, `s = xyXYYYXYYYXyxyyy`, `t = XYxYYYYYYYYYYYYxYXyyyyyyyyyyyyXyyyyyyyyyyyy` -/
theorem not_conj_10 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYxYYYYYYYYYYYYxYXyyyyyyyyyyyyXyyyyyyyyyyyy".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyXXXXXXXXyxyXYYYXYYYXyxyyy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_eval (p := 43) ⟨0, 42, 1, 20⟩ ⟨1, 5, 3, 16⟩ (by decide) (by decide) _ _ _
    (by decide) (by decide)

#print axioms trace_sep
#print axioms evalW_toMat
#print axioms not_conj_of_eval
#print axioms not_conj_1
#print axioms not_conj_2
#print axioms not_conj_3
#print axioms not_conj_4
#print axioms not_conj_5
#print axioms not_conj_6
#print axioms not_conj_7
#print axioms not_conj_8
#print axioms not_conj_9
#print axioms not_conj_10

end ACResearch.Round53.EnPsl
