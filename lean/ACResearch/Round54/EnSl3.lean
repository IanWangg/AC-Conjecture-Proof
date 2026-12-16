import Mathlib

/-!
# Round 54, track en: what SL(2) cannot see, and SL(3, p) separations (research/round-54-en.md §§2–3)

Setting (as in `ACResearch.Round53.EnPsl`).  For a frozen relator `W`, a node partner `s` and a candidate torus partner `t`,
the state `(W, t)` lies in the family `Fam(W, [s])` iff `t * (c * s ^ e * c⁻¹)⁻¹ ∈ normalClosure {W}` in the free group
for some `c` and `e = ±1` (Round 30 Lemma D).

* **The hyperelliptic involution** (§2).  For any two 2 × 2 matrices `A, B` over a commutative ring, `C = AB - BA` satisfies
  `C * A = adj A * C` and `C * B = adj B * C` (`comm_mul_left`, `comm_mul_right`; Cayley–Hamilton, no hypothesis).  Hence for
  `ρ : F(x, y) → SL(2, R)` and the automorphism `ν : x ↦ x⁻¹, y ↦ y⁻¹` of the free group, `C * ρ g = ρ (ν g) * C` for every
  `g` (`comm_intertwines`).  If `det C` is a unit (for a field: the pair is irreducible, `det C = 2 - tr [A, B]`) then
  `ρ (ν g) = C ρ g C⁻¹`: so `ρ W = ±1` forces `ρ (ν W) = ±1` (`nu_relator`), and `tr ρ (ν g) = tr ρ g` (`nu_trace`).
  Consequence: every absolutely irreducible `SL(2)`-representation of `G_W = ⟨x, y | W⟩` with `W ↦ ±1` factors through
  `Ḡ_W = ⟨x, y | W, ν W⟩`; the trace test cannot separate pairs that are conjugate in `Ḡ_W`.
* **Soundness of the SL(n, ·) test** (§3).  `cub` is the central subgroup of scalar matrices `u • 1` with `u ^ 3 = 1`.  If
  `ρ W ∈ cub` and `t ≡ c s^e c⁻¹` modulo `normalClosure {W}`, then `ρ t = u • ρ (c s^e c⁻¹)` with `u ^ 3 = 1`
  (`central_sep`), so `tr ρ t = u * tr ρ (s ^ e)` (`central_sep_trace`).  Applied to `t` and to `t⁻¹`, this gives the
  criterion `not_conj_of_eval3` for explicit 3 × 3 matrices over `ZMod p`.
* `not_conj3_1`, `not_conj3_2`, `not_conj3_3`: three pairs left open by every PSL(2, p) (Round 53), separated by SL(3, 5) and
  checked here by the kernel (`decide`): `(W₁, R₃⁻¹)`, `(W₁, R₄⁻¹)` with `W₁ = x⁸yX⁷y³xy³xYXY³`, `s = W_E`, and
  `(xxxxxxxxxyXXXXXXXXYYXYYYXYxyyyxyyyxyy, R₃⁻¹)`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round54.EnSl3

open Matrix

/-! ## The hyperelliptic involution in SL(2) -/

section Nu

variable {R : Type*} [CommRing R]

theorem comm_mul_left (A B : Matrix (Fin 2) (Fin 2) R) :
    (A * B - B * A) * A = adjugate A * (A * B - B * A) := by
  rw [adjugate_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.sub_apply] <;> ring

theorem comm_mul_right (A B : Matrix (Fin 2) (Fin 2) R) :
    (A * B - B * A) * B = adjugate B * (A * B - B * A) := by
  rw [adjugate_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.sub_apply] <;> ring

theorem comm_adj_left (A B : Matrix (Fin 2) (Fin 2) R) :
    (A * B - B * A) * adjugate A = A * (A * B - B * A) := by
  rw [adjugate_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.sub_apply] <;> ring

theorem comm_adj_right (A B : Matrix (Fin 2) (Fin 2) R) :
    (A * B - B * A) * adjugate B = B * (A * B - B * A) := by
  rw [adjugate_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.sub_apply] <;> ring

/-- the automorphism `x ↦ x⁻¹, y ↦ y⁻¹` of the free group (the hyperelliptic involution) -/
def nu : FreeGroup (Fin 2) →* FreeGroup (Fin 2) := FreeGroup.lift (fun i => (FreeGroup.of i)⁻¹)

/-- `C = AB - BA` intertwines `ρ` and `ρ ∘ ν`. -/
theorem comm_intertwines (ρ : FreeGroup (Fin 2) →* Matrix.SpecialLinearGroup (Fin 2) R) (g : FreeGroup (Fin 2)) :
    let A : Matrix (Fin 2) (Fin 2) R := (ρ (FreeGroup.of 0) : Matrix (Fin 2) (Fin 2) R)
    let B : Matrix (Fin 2) (Fin 2) R := (ρ (FreeGroup.of 1) : Matrix (Fin 2) (Fin 2) R)
    (A * B - B * A) * (ρ g : Matrix (Fin 2) (Fin 2) R) = (ρ (nu g) : Matrix (Fin 2) (Fin 2) R) * (A * B - B * A) := by
  intro A B
  induction g using FreeGroup.induction_on with
  | one => simp
  | of i =>
    have hnu : nu (FreeGroup.of i) = (FreeGroup.of i)⁻¹ := by simp [nu]
    rw [hnu, map_inv, Matrix.SpecialLinearGroup.coe_inv]
    fin_cases i
    · exact comm_mul_left A B
    · exact comm_mul_right A B
  | inv_of i =>
    have hnu : nu (FreeGroup.of i)⁻¹ = FreeGroup.of i := by simp [nu]
    rw [hnu, map_inv, Matrix.SpecialLinearGroup.coe_inv]
    fin_cases i
    · exact comm_adj_left A B
    · exact comm_adj_right A B
  | mul g h ihg ihh =>
    rw [map_mul, map_mul, map_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul,
      ← Matrix.mul_assoc, ihg, Matrix.mul_assoc, ihh, Matrix.mul_assoc]

/-- If `det (AB - BA)` is a unit, `ρ (ν g)` is the conjugate of `ρ g` by `C = AB - BA`. -/
theorem nu_conj (ρ : FreeGroup (Fin 2) →* Matrix.SpecialLinearGroup (Fin 2) R) (g : FreeGroup (Fin 2))
    (hC : IsUnit ((ρ (FreeGroup.of 0) : Matrix (Fin 2) (Fin 2) R) * (ρ (FreeGroup.of 1) : Matrix (Fin 2) (Fin 2) R)
      - (ρ (FreeGroup.of 1) : Matrix (Fin 2) (Fin 2) R) * (ρ (FreeGroup.of 0) : Matrix (Fin 2) (Fin 2) R)).det) :
    let C := (ρ (FreeGroup.of 0) : Matrix (Fin 2) (Fin 2) R) * (ρ (FreeGroup.of 1) : Matrix (Fin 2) (Fin 2) R)
      - (ρ (FreeGroup.of 1) : Matrix (Fin 2) (Fin 2) R) * (ρ (FreeGroup.of 0) : Matrix (Fin 2) (Fin 2) R)
    (ρ (nu g) : Matrix (Fin 2) (Fin 2) R) = C * (ρ g : Matrix (Fin 2) (Fin 2) R) * C⁻¹ := by
  intro C
  have h := comm_intertwines ρ g
  simp only at h
  rw [h, Matrix.mul_assoc, Matrix.mul_nonsing_inv _ hC, Matrix.mul_one]

/-- **SL(2) sees `ν W`.**  If `ρ W = ±1` and `det (AB - BA)` is a unit, then `ρ (ν W) = ±1`. -/
theorem nu_relator (ρ : FreeGroup (Fin 2) →* Matrix.SpecialLinearGroup (Fin 2) R) (W : FreeGroup (Fin 2))
    (hC : IsUnit ((ρ (FreeGroup.of 0) : Matrix (Fin 2) (Fin 2) R) * (ρ (FreeGroup.of 1) : Matrix (Fin 2) (Fin 2) R)
      - (ρ (FreeGroup.of 1) : Matrix (Fin 2) (Fin 2) R) * (ρ (FreeGroup.of 0) : Matrix (Fin 2) (Fin 2) R)).det)
    (hW : (ρ W : Matrix (Fin 2) (Fin 2) R) = 1 ∨ (ρ W : Matrix (Fin 2) (Fin 2) R) = -1) :
    (ρ (nu W) : Matrix (Fin 2) (Fin 2) R) = 1 ∨ (ρ (nu W) : Matrix (Fin 2) (Fin 2) R) = -1 := by
  have h := nu_conj ρ W hC
  simp only at h
  rw [h]
  rcases hW with hW | hW
  · left; rw [hW, Matrix.mul_one, Matrix.mul_nonsing_inv _ hC]
  · right; rw [hW, Matrix.mul_neg, Matrix.mul_one, Matrix.neg_mul, Matrix.mul_nonsing_inv _ hC]

/-- The trace cannot tell `g` from `ν g` (when `det (AB - BA)` is a unit). -/
theorem nu_trace (ρ : FreeGroup (Fin 2) →* Matrix.SpecialLinearGroup (Fin 2) R) (g : FreeGroup (Fin 2))
    (hC : IsUnit ((ρ (FreeGroup.of 0) : Matrix (Fin 2) (Fin 2) R) * (ρ (FreeGroup.of 1) : Matrix (Fin 2) (Fin 2) R)
      - (ρ (FreeGroup.of 1) : Matrix (Fin 2) (Fin 2) R) * (ρ (FreeGroup.of 0) : Matrix (Fin 2) (Fin 2) R)).det) :
    trace (ρ (nu g) : Matrix (Fin 2) (Fin 2) R) = trace (ρ g : Matrix (Fin 2) (Fin 2) R) := by
  have h := nu_conj ρ g hC
  simp only at h
  rw [h, Matrix.trace_mul_cycle, Matrix.nonsing_inv_mul _ hC, Matrix.one_mul]

end Nu

/-! ## Soundness of the SL(n, ·) test with a central image of `W` -/

section Sound

variable {R : Type*} [CommRing R] {n : Type*} [Fintype n] [DecidableEq n] {α : Type*}

/-- scalar matrices `u • 1` with `u ^ 3 = 1`, a central subgroup of `SL(n, R)` -/
def cub : Subgroup (Matrix.SpecialLinearGroup n R) where
  carrier := {g | ∃ u : R, u ^ 3 = 1 ∧ (g : Matrix n n R) = u • (1 : Matrix n n R)}
  mul_mem' := by
    rintro a b ⟨u, hu, ha⟩ ⟨v, hv, hb⟩
    refine ⟨u * v, by rw [mul_pow, hu, hv, one_mul], ?_⟩
    rw [Matrix.SpecialLinearGroup.coe_mul, ha, hb, smul_mul_smul_comm, Matrix.one_mul]
  one_mem' := ⟨1, by simp, by simp⟩
  inv_mem' := by
    rintro a ⟨u, hu, ha⟩
    refine ⟨u ^ 2, by rw [← pow_mul, mul_comm, pow_mul, hu, one_pow], ?_⟩
    have hm : (a : Matrix n n R) * ((a⁻¹ : Matrix.SpecialLinearGroup n R) : Matrix n n R) = 1 := by
      rw [← Matrix.SpecialLinearGroup.coe_mul, mul_inv_cancel, Matrix.SpecialLinearGroup.coe_one]
    rw [ha, Matrix.smul_mul, Matrix.one_mul] at hm
    calc ((a⁻¹ : Matrix.SpecialLinearGroup n R) : Matrix n n R)
        = (u ^ 3) • ((a⁻¹ : Matrix.SpecialLinearGroup n R) : Matrix n n R) := by rw [hu, one_smul]
      _ = (u ^ 2) • (u • ((a⁻¹ : Matrix.SpecialLinearGroup n R) : Matrix n n R)) := by rw [smul_smul]; congr 1; ring
      _ = (u ^ 2) • (1 : Matrix n n R) := by rw [hm]

theorem cub_normal : (cub (n := n) (R := R)).Normal := by
  constructor
  rintro g ⟨u, hu, hg⟩ c
  refine ⟨u, hu, ?_⟩
  rw [Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul, hg, Matrix.mul_smul, Matrix.mul_one,
    Matrix.smul_mul, ← Matrix.SpecialLinearGroup.coe_mul, mul_inv_cancel, Matrix.SpecialLinearGroup.coe_one]

/-- **Soundness, SL(n).**  If `ρ W` is a scalar `u • 1` with `u ^ 3 = 1` and `t ≡ c s^e c⁻¹` modulo the normal closure of
`W`, then `ρ t` is a scalar multiple `u • ρ (c s^e c⁻¹)` with `u ^ 3 = 1`. -/
theorem central_sep (ρ : FreeGroup α →* Matrix.SpecialLinearGroup n R) (W s t c : FreeGroup α) (e : ℤ)
    (hW : ρ W ∈ cub) (hmem : t * (c * s ^ e * c⁻¹)⁻¹ ∈ Subgroup.normalClosure ({W} : Set (FreeGroup α))) :
    ∃ u : R, u ^ 3 = 1 ∧ (ρ t : Matrix n n R) = u • (ρ (c * s ^ e * c⁻¹) : Matrix n n R) := by
  have : (Subgroup.comap ρ cub).Normal := Subgroup.Normal.comap cub_normal ρ
  have hle : Subgroup.normalClosure ({W} : Set (FreeGroup α)) ≤ Subgroup.comap ρ cub := by
    apply Subgroup.normalClosure_le_normal
    intro w hw
    rw [Set.mem_singleton_iff] at hw
    subst hw
    exact hW
  obtain ⟨u, hu, h1⟩ := hle hmem
  refine ⟨u, hu, ?_⟩
  have ht : t = (t * (c * s ^ e * c⁻¹)⁻¹) * (c * s ^ e * c⁻¹) := by group
  rw [ht, map_mul, Matrix.SpecialLinearGroup.coe_mul, h1, Matrix.smul_mul, Matrix.one_mul]

theorem trace_conjSL (c g : Matrix.SpecialLinearGroup n R) :
    trace ((c * g * c⁻¹ : Matrix.SpecialLinearGroup n R) : Matrix n n R) = trace (g : Matrix n n R) := by
  simp only [Matrix.SpecialLinearGroup.coe_mul]
  rw [trace_mul_comm, ← Matrix.mul_assoc, ← Matrix.SpecialLinearGroup.coe_mul, inv_mul_cancel,
    Matrix.SpecialLinearGroup.coe_one, Matrix.one_mul]

/-- trace form of `central_sep` -/
theorem central_sep_trace (ρ : FreeGroup α →* Matrix.SpecialLinearGroup n R) (W s t c : FreeGroup α) (e : ℤ)
    (hW : ρ W ∈ cub) (hmem : t * (c * s ^ e * c⁻¹)⁻¹ ∈ Subgroup.normalClosure ({W} : Set (FreeGroup α))) :
    ∃ u : R, u ^ 3 = 1 ∧ trace (ρ t : Matrix n n R) = u * trace (ρ (s ^ e) : Matrix n n R) := by
  obtain ⟨u, hu, h⟩ := central_sep ρ W s t c e hW hmem
  refine ⟨u, hu, ?_⟩
  rw [h, trace_smul, smul_eq_mul, map_mul, map_mul, map_inv, trace_conjSL]

/-- the inverse of a family relation is a family relation -/
theorem mem_inv_rel {W s t c : FreeGroup α} {e : ℤ}
    (hmem : t * (c * s ^ e * c⁻¹)⁻¹ ∈ Subgroup.normalClosure ({W} : Set (FreeGroup α))) :
    t⁻¹ * (c * s ^ (-e) * c⁻¹)⁻¹ ∈ Subgroup.normalClosure ({W} : Set (FreeGroup α)) := by
  have hN := Subgroup.normalClosure_normal (s := ({W} : Set (FreeGroup α)))
  have h2 := hN.conj_mem _ (Subgroup.inv_mem _ hmem) ((c * s ^ e * c⁻¹)⁻¹)
  have : t⁻¹ * (c * s ^ (-e) * c⁻¹)⁻¹ = (c * s ^ e * c⁻¹)⁻¹ * (t * (c * s ^ e * c⁻¹)⁻¹)⁻¹ * ((c * s ^ e * c⁻¹)⁻¹)⁻¹ := by
    group
  rw [this]; exact h2

end Sound

/-! ## Explicit evaluation over `ZMod p`, 3 × 3 -/

/-- a 3 × 3 matrix over `ZMod p`, row major -/
structure Q3 (p : ℕ) where
  a : ZMod p
  b : ZMod p
  c : ZMod p
  d : ZMod p
  e : ZMod p
  f : ZMod p
  g : ZMod p
  h : ZMod p
  i : ZMod p
deriving DecidableEq

namespace Q3
variable {p : ℕ}
def mul (m n : Q3 p) : Q3 p :=
  ⟨m.a * n.a + m.b * n.d + m.c * n.g, m.a * n.b + m.b * n.e + m.c * n.h, m.a * n.c + m.b * n.f + m.c * n.i,
   m.d * n.a + m.e * n.d + m.f * n.g, m.d * n.b + m.e * n.e + m.f * n.h, m.d * n.c + m.e * n.f + m.f * n.i,
   m.g * n.a + m.h * n.d + m.i * n.g, m.g * n.b + m.h * n.e + m.i * n.h, m.g * n.c + m.h * n.f + m.i * n.i⟩
/-- the adjugate (the inverse when the determinant is 1) -/
def adj (m : Q3 p) : Q3 p :=
  ⟨m.e * m.i - m.f * m.h, -(m.b * m.i) + m.c * m.h, m.b * m.f - m.c * m.e,
   -(m.d * m.i) + m.f * m.g, m.a * m.i - m.c * m.g, -(m.a * m.f) + m.c * m.d,
   m.d * m.h - m.e * m.g, -(m.a * m.h) + m.b * m.g, m.a * m.e - m.b * m.d⟩
def one : Q3 p := ⟨1, 0, 0, 0, 1, 0, 0, 0, 1⟩
def scal (u : ZMod p) : Q3 p := ⟨u, 0, 0, 0, u, 0, 0, 0, u⟩
def tr (m : Q3 p) : ZMod p := m.a + m.e + m.i
def det (m : Q3 p) : ZMod p :=
  m.a * m.e * m.i - m.a * m.f * m.h - m.b * m.d * m.i + m.b * m.f * m.g + m.c * m.d * m.h - m.c * m.e * m.g
def toMat (m : Q3 p) : Matrix (Fin 3) (Fin 3) (ZMod p) := !![m.a, m.b, m.c; m.d, m.e, m.f; m.g, m.h, m.i]

theorem toMat_mul (m n : Q3 p) : (m.mul n).toMat = m.toMat * n.toMat := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [mul, toMat, Matrix.mul_apply, Fin.sum_univ_three]
theorem toMat_one : (one : Q3 p).toMat = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [one, toMat]
theorem toMat_scal (u : ZMod p) : (scal u).toMat = u • (1 : Matrix (Fin 3) (Fin 3) (ZMod p)) := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [scal, toMat]
theorem tr_toMat (m : Q3 p) : trace m.toMat = m.tr := by simp [toMat, tr, trace_fin_three]
theorem det_toMat (m : Q3 p) : Matrix.det m.toMat = m.det := by
  simp [toMat, Q3.det, Matrix.det_fin_three]
theorem adj_toMat (m : Q3 p) : adjugate m.toMat = m.adj.toMat := by
  rw [toMat, adjugate_fin_three]
  ext i j; fin_cases i <;> fin_cases j <;> simp [adj, toMat]

/-- the element of `SL(3, ZMod p)` of a 9-tuple with determinant 1 -/
def toSL (m : Q3 p) (h : m.det = 1) : Matrix.SpecialLinearGroup (Fin 3) (ZMod p) := ⟨m.toMat, by rw [det_toMat, h]⟩

theorem coe_toSL (m : Q3 p) (h : m.det = 1) :
    ((toSL m h : Matrix.SpecialLinearGroup (Fin 3) (ZMod p)) : Matrix (Fin 3) (Fin 3) (ZMod p)) = m.toMat := rfl
end Q3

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

/-- evaluation of a letter list on explicit 3 × 3 matrices -/
def evalW {p : ℕ} (A B : Q3 p) : List (Fin 4) → Q3 p
  | [] => Q3.one
  | l :: w => (match l with
      | 0 => A | 1 => A.adj | 2 => B | 3 => B.adj).mul (evalW A B w)

/-- the representation `x ↦ A, y ↦ B` into `SL(3, ZMod p)` -/
def rep {p : ℕ} (A B : Q3 p) (hA : A.det = 1) (hB : B.det = 1) :
    FreeGroup (Fin 2) →* Matrix.SpecialLinearGroup (Fin 3) (ZMod p) :=
  FreeGroup.lift (fun i => if i = 0 then Q3.toSL A hA else Q3.toSL B hB)

theorem evalW_toMat {p : ℕ} (A B : Q3 p) (hA : A.det = 1) (hB : B.det = 1) (w : List (Fin 4)) :
    ((rep A B hA hB (toFG w) : Matrix.SpecialLinearGroup (Fin 3) (ZMod p)) : Matrix (Fin 3) (Fin 3) (ZMod p))
      = (evalW A B w).toMat := by
  induction w with
  | nil => simp [toFG, evalW, Q3.toMat_one]
  | cons l w ih =>
    have e1 : toFG (l :: w) = letter l * toFG w := by simp [toFG]
    rw [e1, map_mul, Matrix.SpecialLinearGroup.coe_mul, ih]
    simp only [evalW]
    rw [Q3.toMat_mul]
    congr 1
    fin_cases l <;> simp [letter, rep, Q3.coe_toSL, Q3.adj_toMat, Matrix.SpecialLinearGroup.coe_inv]

theorem evalW_inv_toMat {p : ℕ} (A B : Q3 p) (hA : A.det = 1) (hB : B.det = 1) (w : List (Fin 4)) :
    ((rep A B hA hB (toFG w)⁻¹ : Matrix.SpecialLinearGroup (Fin 3) (ZMod p)) : Matrix (Fin 3) (Fin 3) (ZMod p))
      = (evalW A B w).adj.toMat := by
  rw [map_inv, Matrix.SpecialLinearGroup.coe_inv, evalW_toMat, Q3.adj_toMat]

/-- **SL(3) separation criterion in explicit form.**  If `det A = det B = 1`, `W(A, B) = u • 1` with `u ^ 3 = 1`, and for
each `e = ±1` either no cube root of unity `v` has `tr t(A, B) = v · tr s(A, B)^e`, or none has
`tr t(A, B)⁻¹ = v · tr s(A, B)^{-e}`, then `t` is conjugate to neither `s` nor `s⁻¹` in `⟨x, y | W⟩`. -/
theorem not_conj_of_eval3 {p : ℕ} (A B : Q3 p) (hA : A.det = 1) (hB : B.det = 1) (W s t : List (Fin 4)) (u : ZMod p)
    (hu : u ^ 3 = 1) (hW : evalW A B W = Q3.scal u)
    (hplus : (∀ v : ZMod p, v ^ 3 = 1 → (evalW A B t).tr ≠ v * (evalW A B s).tr) ∨
      (∀ v : ZMod p, v ^ 3 = 1 → (evalW A B t).adj.tr ≠ v * (evalW A B s).adj.tr))
    (hminus : (∀ v : ZMod p, v ^ 3 = 1 → (evalW A B t).tr ≠ v * (evalW A B s).adj.tr) ∨
      (∀ v : ZMod p, v ^ 3 = 1 → (evalW A B t).adj.tr ≠ v * (evalW A B s).tr)) :
    ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
      toFG t * (c * toFG s ^ e * c⁻¹)⁻¹ ∈ Subgroup.normalClosure ({toFG W} : Set (FreeGroup (Fin 2))) := by
  rintro ⟨c, e, he, hmem⟩
  have hW' : rep A B hA hB (toFG W) ∈ cub := ⟨u, hu, by rw [evalW_toMat, hW, Q3.toMat_scal]⟩
  obtain ⟨v1, hv1, h1⟩ := central_sep_trace (rep A B hA hB) (toFG W) (toFG s) (toFG t) c e hW' hmem
  obtain ⟨v2, hv2, h2⟩ := central_sep_trace (rep A B hA hB) (toFG W) (toFG s) (toFG t)⁻¹ c (-e) hW' (mem_inv_rel hmem)
  rw [evalW_toMat, Q3.tr_toMat] at h1
  rw [evalW_inv_toMat, Q3.tr_toMat] at h2
  rcases he with he | he <;> subst he
  · rw [zpow_one, evalW_toMat, Q3.tr_toMat] at h1
    rw [_root_.zpow_neg, zpow_one, evalW_inv_toMat, Q3.tr_toMat] at h2
    rcases hplus with hp | hp
    · exact hp v1 hv1 h1
    · exact hp v2 hv2 h2
  · rw [_root_.zpow_neg, zpow_one, evalW_inv_toMat, Q3.tr_toMat] at h1
    rw [neg_neg, zpow_one, evalW_toMat, Q3.tr_toMat] at h2
    rcases hminus with hm | hm
    · exact hm v1 hv1 h1
    · exact hm v2 hv2 h2

/-! ## Pairs left open by every PSL(2, p), separated by SL(3, 5) (kernel-checked)

`W₁ = xxxxxxxxyXXXXXXXyyyxyyyxYXYYY` (type F, rank 28), `s = W_E = xyXYYYXYYYXyxyyy`.  Round 53 left `t = R₃⁻¹` (Cl(9, 0)) and
`t = R₄⁻¹` (Cl(9, 0) against the T(2, 7) orbit) open after all PSL(2, p), p ≤ 139, and degree-9 actions; §2 of the report
shows that no SL(2)-representation over a field of characteristic 0 can separate them.  The certificate is
`x ↦ A`, `y ↦ B` in SL(3, 5) (`certificates/round54_en_sl3sep_survivors.txt`). -/

set_option maxRecDepth 400000 in
/-- `(W₁, R₃⁻¹)`: `t = XXXYxxY` -/
theorem not_conj3_1 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyXXXXXXXyyyxyyyxYXYYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_eval3 (p := 5) ⟨0, 0, 1, 1, 0, 2, 0, 1, 1⟩ ⟨4, 2, 4, 3, 2, 2, 3, 2, 0⟩ (by decide) (by decide) _ _ _ 1
    (by decide) (by decide) (by decide) (by decide)

set_option maxRecDepth 400000 in
/-- `(W₁, R₄⁻¹)`: `t = XXXXYxxxY` -/
theorem not_conj3_2 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXXYxxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyXXXXXXXyyyxyyyxYXYYY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_eval3 (p := 5) ⟨0, 0, 1, 1, 0, 2, 0, 1, 1⟩ ⟨4, 2, 4, 3, 2, 2, 3, 2, 0⟩ (by decide) (by decide) _ _ _ 1
    (by decide) (by decide) (by decide) (by decide)

set_option maxRecDepth 400000 in
/-- a second Cl(9, 0) survivor of Round 53: `W = xxxxxxxxxyXXXXXXXXYYXYYYXYxyyyxyyyxyy` (type F, rank 23), `t = XXXYxxY` -/
theorem not_conj3_3 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXXYxxY".toList) * (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxyXXXXXXXXYYXYYYXYxyyyxyyyxyy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_eval3 (p := 5) ⟨0, 0, 1, 1, 0, 2, 0, 1, 3⟩ ⟨3, 1, 4, 1, 1, 2, 3, 4, 0⟩ (by decide) (by decide) _ _ _ 1
    (by decide) (by decide) (by decide) (by decide)

#print axioms comm_intertwines
#print axioms nu_relator
#print axioms nu_trace
#print axioms central_sep
#print axioms central_sep_trace
#print axioms evalW_toMat
#print axioms not_conj_of_eval3
#print axioms not_conj3_1
#print axioms not_conj3_2
#print axioms not_conj3_3

end ACResearch.Round54.EnSl3
