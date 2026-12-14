import ACResearch.Round38.UniformW2Conj

/-!
# Round 38, track uniform: `P(m,+)` and `P(m+30,+)` are not conjugate in `G_3`, for every `m` (Lean)

Report: `research/round-38-uniform.md` §5.

`G_3 = ⟨x, y | W2_3⟩`, `W2_3 = x³ y x⁻¹ y⁻³ x y x⁻³ y²`, `P(m, +) = x³ y x⁻¹ y^m x⁻³ y`.  The representation
`x ↦ A = (1 7; 22 32)`, `y ↦ B = (0 1; 40 3)` in `SL(2, 41)` (found by `experiments/round38_uniform_sl2m.py`) kills
`W2_3`; `B` has order 20 and `30 ≡ 10 (mod 20)`.  For each of the 20 residues `r = m mod 20`, the traces of
`P(m,+)` and of `P(m+30,+)^{±1}` differ (a finite check by `decide +kernel`).  Traces are invariant under
conjugation, so `P(m,+)` is conjugate neither to `P(m+30,+)` nor to its inverse modulo `W2_3`, for every `m ∈ ℤ`
(`sep_P30`).  With `P_conj` (`P(m,−) ~ P(m−3,+)`) the same holds for the sign `−` (`sep_P30_minus`).
The coordinator-format certificate of the same quotient is `certificates/round38_uniform_w2m_sl2.txt` (20 MAT lines).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round38.UniformW2SL2

open ACResearch.Round24.Chirality ACResearch.Round38.UniformLocal ACResearch.Round38.UniformW2Conj

abbrev M41 := Matrix (Fin 2) (Fin 2) (ZMod 41)

def Am : M41 := !![1, 7; 22, 32]
def Ai : M41 := !![32, 34; 19, 1]
def Bm : M41 := !![0, 1; 40, 3]
def Bi : M41 := !![3, 40; 1, 0]

theorem hA1 : Am * Ai = 1 := by decide
theorem hA2 : Ai * Am = 1 := by decide
theorem hB1 : Bm * Bi = 1 := by decide
theorem hB2 : Bi * Bm = 1 := by decide

def uA : M41ˣ := ⟨Am, Ai, hA1, hA2⟩
def uB : M41ˣ := ⟨Bm, Bi, hB1, hB2⟩

@[simp] theorem val_uA : (uA : M41) = Am := rfl
@[simp] theorem val_uB : (uB : M41) = Bm := rfl
@[simp] theorem val_uA_inv : ((uA⁻¹ : M41ˣ) : M41) = Ai := rfl
@[simp] theorem val_uB_inv : ((uB⁻¹ : M41ˣ) : M41) = Bi := rfl

theorem val_inv_pow (u : M41ˣ) (n : ℕ) : (((u ^ n)⁻¹ : M41ˣ) : M41) = ((u⁻¹ : M41ˣ) : M41) ^ n := by
  rw [← inv_pow, Units.val_pow_eq_pow_val]

/-- the representation `x ↦ A`, `y ↦ B` -/
def ρ : F2 →* M41ˣ := FreeGroup.lift (fun i => if i = 0 then uA else uB)

@[simp] theorem ρ_gx : ρ gx = uA := by simp [ρ, gx]
@[simp] theorem ρ_gy : ρ gy = uB := by simp [ρ, gy]

theorem ρ_W2 : ρ (W2 3) = 1 := by
  apply Units.ext
  simp only [W2, map_mul, map_inv, map_pow, ρ_gx, ρ_gy, Units.val_mul, Units.val_pow_eq_pow_val, val_inv_pow,
    val_uA, val_uB, val_uA_inv, val_uB_inv, Units.val_one]
  decide +kernel

theorem uB_20 : uB ^ 20 = 1 := by
  apply Units.ext
  rw [Units.val_pow_eq_pow_val, val_uB, Units.val_one]
  decide +kernel

theorem uB_zpow (m : ℤ) : uB ^ m = uB ^ (m % 20).toNat := by
  have h0 : 0 ≤ m % 20 := Int.emod_nonneg m (by norm_num)
  have h1 : ((m % 20).toNat : ℤ) = m % 20 := Int.toNat_of_nonneg h0
  calc uB ^ m = uB ^ (m % 20 + 20 * (m / 20)) := by congr 1; omega
    _ = uB ^ (m % 20) * (uB ^ (20 : ℤ)) ^ (m / 20) := by rw [zpow_add, zpow_mul]
    _ = uB ^ (m % 20) := by rw [show uB ^ (20 : ℤ) = 1 by rw [zpow_ofNat, uB_20], one_zpow, mul_one]
    _ = uB ^ (((m % 20).toNat : ℕ) : ℤ) := by rw [h1]
    _ = uB ^ (m % 20).toNat := zpow_natCast _ _

/-- the matrix of `P(m,+)` for `m ≡ r (mod 20)` -/
def matP (r : ℕ) : M41 := Am ^ 3 * Bm * Ai * Bm ^ r * Ai ^ 3 * Bm

/-- the matrix of `P(m,+)⁻¹` for `m ≡ r (mod 20)` -/
def matPi (r : ℕ) : M41 := Bi * Am ^ 3 * Bi ^ r * Am * Bi * Ai ^ 3

theorem ρ_P (m : ℤ) : ((ρ (P 3 m 1) : M41ˣ) : M41) = matP (m % 20).toNat := by
  simp only [P, map_mul, map_inv, map_pow, map_zpow, ρ_gx, ρ_gy, zpow_one, uB_zpow m, Units.val_mul,
    Units.val_pow_eq_pow_val, val_inv_pow, val_uA, val_uB, val_uA_inv, matP]

theorem ρ_P_inv (m : ℤ) : (((ρ (P 3 m 1))⁻¹ : M41ˣ) : M41) = matPi (m % 20).toNat := by
  simp only [P, map_mul, map_inv, map_pow, map_zpow, ρ_gx, ρ_gy, zpow_one, uB_zpow m, mul_inv_rev, inv_inv,
    Units.val_mul, Units.val_pow_eq_pow_val, val_inv_pow, val_uA, val_uA_inv, val_uB_inv, matPi, mul_assoc]

/-- the finite check: for every residue `r`, the traces differ -/
theorem trace_check : ∀ r : ℕ, r < 20 →
    Matrix.trace (matP r) ≠ Matrix.trace (matP ((r + 10) % 20)) ∧
      Matrix.trace (matP r) ≠ Matrix.trace (matPi ((r + 10) % 20)) := by
  decide +kernel

theorem mem_ker (x : F2) (h : x ∈ Subgroup.normalClosure ({W2 3} : Set F2)) : ρ x = 1 := by
  have hle : Subgroup.normalClosure ({W2 3} : Set F2) ≤ ρ.ker := by
    apply Subgroup.normalClosure_le_normal
    intro w hw
    rw [Set.mem_singleton_iff] at hw
    subst hw
    exact ρ_W2
  exact hle h

theorem trace_conj (a b : M41ˣ) : Matrix.trace ((a * b * a⁻¹ : M41ˣ) : M41) = Matrix.trace (b : M41) := by
  rw [Units.val_mul, Units.val_mul, Matrix.trace_mul_cycle, Units.inv_mul, one_mul]

/-- **In `G_3`, `P(m,+)` is conjugate neither to `P(m+30,+)` nor to its inverse, for every `m ∈ ℤ`.** -/
theorem sep_P30 (m : ℤ) (g : F2) :
    g * P 3 m 1 * g⁻¹ * (P 3 (m + 30) 1)⁻¹ ∉ Subgroup.normalClosure ({W2 3} : Set F2) ∧
      g * P 3 m 1 * g⁻¹ * P 3 (m + 30) 1 ∉ Subgroup.normalClosure ({W2 3} : Set F2) := by
  obtain ⟨c1, c2⟩ := trace_check (m % 20).toNat (by omega)
  have hr : ((m + 30) % 20).toNat = ((m % 20).toNat + 10) % 20 := by omega
  constructor
  · intro h
    have h1 := mem_ker _ h
    rw [map_mul, map_mul, map_mul, map_inv, map_inv] at h1
    have h2 : ρ (P 3 (m + 30) 1) = ρ g * ρ (P 3 m 1) * (ρ g)⁻¹ := (mul_inv_eq_one.mp h1).symm
    apply c1
    have h3 := congrArg (fun u : M41ˣ => Matrix.trace (u : M41)) h2
    simp only [trace_conj] at h3
    rw [ρ_P, ρ_P, hr] at h3
    exact h3.symm
  · intro h
    have h1 := mem_ker _ h
    rw [map_mul, map_mul, map_mul, map_inv] at h1
    have h2 : (ρ (P 3 (m + 30) 1))⁻¹ = ρ g * ρ (P 3 m 1) * (ρ g)⁻¹ := (mul_eq_one_iff_eq_inv.mp h1).symm
    apply c2
    have h3 := congrArg (fun u : M41ˣ => Matrix.trace (u : M41)) h2
    simp only [trace_conj] at h3
    rw [ρ_P_inv, ρ_P, hr] at h3
    exact h3.symm

/-- the sign `−` as well: `P(m,−)` is conjugate neither to `P(m+30,−)` nor to its inverse in `G_3` -/
theorem sep_P30_minus (m : ℤ) (g : F2) :
    g * P 3 m (-1) * g⁻¹ * (P 3 (m + 30) (-1))⁻¹ ∉ Subgroup.normalClosure ({W2 3} : Set F2) ∧
      g * P 3 m (-1) * g⁻¹ * P 3 (m + 30) (-1) ∉ Subgroup.normalClosure ({W2 3} : Set F2) := by
  -- P(m,−) ~ P(m−3,+) and P(m+30,−) ~ P(m+27,+) (P_conj); conjugacy modulo W2_3 is an equivalence relation
  obtain ⟨a, ha⟩ := P_conj 3 (m - 3)
  obtain ⟨b, hb⟩ := P_conj 3 (m - 3 + 30)
  have e1 : m - 3 + 3 = m := by ring
  have e2 : m - 3 + 30 + 3 = m + 30 := by ring
  rw [e1] at ha
  rw [e2] at hb
  obtain ⟨s1, s2⟩ := sep_P30 (m - 3) (b * g * a⁻¹)
  set N := Subgroup.normalClosure ({W2 3} : Set F2)
  have hN : N.Normal := Subgroup.normalClosure_normal
  set p := P 3 (m - 3) 1
  set p' := P 3 (m - 3 + 30) 1
  set q := P 3 m (-1)
  set q' := P 3 (m + 30) (-1)
  constructor
  · intro h
    apply s1
    have key : b * g * a⁻¹ * p * (b * g * a⁻¹)⁻¹ * p'⁻¹ =
        ((b * g * a⁻¹) * (a * q * a⁻¹ * p⁻¹)⁻¹ * (b * g * a⁻¹)⁻¹) * (b * (g * q * g⁻¹ * q'⁻¹) * b⁻¹) *
          (b * q' * b⁻¹ * p'⁻¹) := by group
    rw [key]
    exact N.mul_mem (N.mul_mem (hN.conj_mem _ (N.inv_mem ha) _) (hN.conj_mem _ h _)) hb
  · intro h
    apply s2
    have key : b * g * a⁻¹ * p * (b * g * a⁻¹)⁻¹ * p' =
        ((b * g * a⁻¹) * (a * q * a⁻¹ * p⁻¹)⁻¹ * (b * g * a⁻¹)⁻¹) * (b * (g * q * g⁻¹ * q') * b⁻¹) *
          (p'⁻¹ * (b * q' * b⁻¹ * p'⁻¹)⁻¹ * p'⁻¹⁻¹) := by group
    rw [key]
    exact N.mul_mem (N.mul_mem (hN.conj_mem _ (N.inv_mem ha) _) (hN.conj_mem _ h _))
      (hN.conj_mem _ (N.inv_mem hb) _)

end ACResearch.Round38.UniformW2SL2

#print axioms ACResearch.Round38.UniformW2SL2.sep_P30
#print axioms ACResearch.Round38.UniformW2SL2.sep_P30_minus

