import ACResearch.Round38.UniformW2Conj

/-!
# Round 39, track collapse: `P(m,±)` and `P(m+30,±)` are not conjugate in `G_5` and `G_6`, for every `m` (Lean)

Report: `research/round-39-collapse.md` §4.2.

`G_k = ⟨x, y | W2_k⟩`, `W2_k = x^k y x⁻¹ y⁻³ x y x^{-k} y²`, `P(m, ε) = x^k y^ε x⁻¹ y^m x^{-k} y^ε` (Round 38).
Round 38 proved the separation of `P(m,+)` from `P(m+30,+)^{±1}` for every `m` at `k = 3`
(`ACResearch.Round38.UniformW2SL2`), and at `k = 5`, `6` only outside the classes `m ≡ 1419 (mod 2871)` and
`m ≡ 15 (mod 63)` (computed).  Those classes are exactly `2m + 33 ≡ 0` modulo the odd orders of `y` used there.
Here one representation with `y` of **even** order closes each `k` for every `m`:
- `k = 5`: `x ↦ (1 36; 11 65)`, `y ↦ (0 82; 1 7)` in `SL(2, 83)`, `ord y = 42`;
- `k = 6`: `x ↦ (1 16; 90 85)`, `y ↦ (0 112; 1 104)` in `SL(2, 113)`, `ord y = 14`.
Both were found by `experiments/round39_collapse_w2sl2.c`; the coordinator-format certificate is
`certificates/round39_collapse_w2m_sl2.txt` (56 MAT lines).  The proofs are those of Round 38's `sep_P30` and
`sep_P30_minus` with the numbers changed: finite trace checks by `decide +kernel`, trace invariance by
`Matrix.trace_mul_cycle`, and `P_conj` (`P(m,−) ~ P(m−3,+)`) for the sign `−`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round39.CollapseW2SL2

open ACResearch.Round24.Chirality ACResearch.Round38.UniformLocal ACResearch.Round38.UniformW2Conj

namespace K5

abbrev M83 := Matrix (Fin 2) (Fin 2) (ZMod 83)

def Am : M83 := !![1, 36; 11, 65]
def Ai : M83 := !![65, 47; 72, 1]
def Bm : M83 := !![0, 82; 1, 7]
def Bi : M83 := !![7, 1; 82, 0]

theorem hA1 : Am * Ai = 1 := by decide
theorem hA2 : Ai * Am = 1 := by decide
theorem hB1 : Bm * Bi = 1 := by decide
theorem hB2 : Bi * Bm = 1 := by decide

def uA : M83ˣ := ⟨Am, Ai, hA1, hA2⟩
def uB : M83ˣ := ⟨Bm, Bi, hB1, hB2⟩

@[simp] theorem val_uA : (uA : M83) = Am := rfl
@[simp] theorem val_uB : (uB : M83) = Bm := rfl
@[simp] theorem val_uA_inv : ((uA⁻¹ : M83ˣ) : M83) = Ai := rfl
@[simp] theorem val_uB_inv : ((uB⁻¹ : M83ˣ) : M83) = Bi := rfl

theorem val_inv_pow (u : M83ˣ) (n : ℕ) : (((u ^ n)⁻¹ : M83ˣ) : M83) = ((u⁻¹ : M83ˣ) : M83) ^ n := by
  rw [← inv_pow, Units.val_pow_eq_pow_val]

/-- the representation `x ↦ A`, `y ↦ B` into `SL(2, 83)` (as units of the matrix ring; `det A = det B = 1`) -/
def ρ : F2 →* M83ˣ := FreeGroup.lift (fun i => if i = 0 then uA else uB)

@[simp] theorem ρ_gx : ρ gx = uA := by simp [ρ, gx]
@[simp] theorem ρ_gy : ρ gy = uB := by simp [ρ, gy]

theorem det_A : Matrix.det Am = 1 := by decide +kernel
theorem det_B : Matrix.det Bm = 1 := by decide +kernel

theorem ρ_W2 : ρ (W2 5) = 1 := by
  apply Units.ext
  simp only [W2, map_mul, map_inv, map_pow, ρ_gx, ρ_gy, Units.val_mul, Units.val_pow_eq_pow_val, val_inv_pow,
    val_uA, val_uB, val_uA_inv, val_uB_inv, Units.val_one]
  decide +kernel

theorem uB_42 : uB ^ 42 = 1 := by
  apply Units.ext
  rw [Units.val_pow_eq_pow_val, val_uB, Units.val_one]
  decide +kernel

theorem uB_zpow (m : ℤ) : uB ^ m = uB ^ (m % 42).toNat := by
  have h0 : 0 ≤ m % 42 := Int.emod_nonneg m (by norm_num)
  have h1 : ((m % 42).toNat : ℤ) = m % 42 := Int.toNat_of_nonneg h0
  calc uB ^ m = uB ^ (m % 42 + 42 * (m / 42)) := by congr 1; omega
    _ = uB ^ (m % 42) * (uB ^ (42 : ℤ)) ^ (m / 42) := by rw [zpow_add, zpow_mul]
    _ = uB ^ (m % 42) := by rw [show uB ^ (42 : ℤ) = 1 by rw [zpow_ofNat, uB_42], one_zpow, mul_one]
    _ = uB ^ (((m % 42).toNat : ℕ) : ℤ) := by rw [h1]
    _ = uB ^ (m % 42).toNat := zpow_natCast _ _

/-- the matrix of `P(m,+)` for `m ≡ r (mod 42)` -/
def matP (r : ℕ) : M83 := Am ^ 5 * Bm * Ai * Bm ^ r * Ai ^ 5 * Bm

/-- the matrix of `P(m,+)⁻¹` for `m ≡ r (mod 42)` -/
def matPi (r : ℕ) : M83 := Bi * Am ^ 5 * Bi ^ r * Am * Bi * Ai ^ 5

theorem ρ_P (m : ℤ) : ((ρ (P 5 m 1) : M83ˣ) : M83) = matP (m % 42).toNat := by
  simp only [P, map_mul, map_inv, map_pow, map_zpow, ρ_gx, ρ_gy, zpow_one, uB_zpow m, Units.val_mul,
    Units.val_pow_eq_pow_val, val_inv_pow, val_uA, val_uB, val_uA_inv, matP]

theorem ρ_P_inv (m : ℤ) : (((ρ (P 5 m 1))⁻¹ : M83ˣ) : M83) = matPi (m % 42).toNat := by
  simp only [P, map_mul, map_inv, map_pow, map_zpow, ρ_gx, ρ_gy, zpow_one, uB_zpow m, mul_inv_rev, inv_inv,
    Units.val_mul, Units.val_pow_eq_pow_val, val_inv_pow, val_uA, val_uA_inv, val_uB_inv, matPi, mul_assoc]

/-- the finite check: for every residue `r` mod 42, the traces differ (`30 ≡ 30 mod 42`) -/
theorem trace_check : ∀ r : ℕ, r < 42 →
    Matrix.trace (matP r) ≠ Matrix.trace (matP ((r + 30) % 42)) ∧
      Matrix.trace (matP r) ≠ Matrix.trace (matPi ((r + 30) % 42)) := by
  decide +kernel

theorem mem_ker (x : F2) (h : x ∈ Subgroup.normalClosure ({W2 5} : Set F2)) : ρ x = 1 := by
  have hle : Subgroup.normalClosure ({W2 5} : Set F2) ≤ ρ.ker := by
    apply Subgroup.normalClosure_le_normal
    intro w hw
    rw [Set.mem_singleton_iff] at hw
    subst hw
    exact ρ_W2
  exact hle h

theorem trace_conj (a b : M83ˣ) : Matrix.trace ((a * b * a⁻¹ : M83ˣ) : M83) = Matrix.trace (b : M83) := by
  rw [Units.val_mul, Units.val_mul, Matrix.trace_mul_cycle, Units.inv_mul, one_mul]

/-- **In `G_5`, `P(m,+)` is conjugate neither to `P(m+30,+)` nor to its inverse, for every `m ∈ ℤ`.** -/
theorem sep_P30 (m : ℤ) (g : F2) :
    g * P 5 m 1 * g⁻¹ * (P 5 (m + 30) 1)⁻¹ ∉ Subgroup.normalClosure ({W2 5} : Set F2) ∧
      g * P 5 m 1 * g⁻¹ * P 5 (m + 30) 1 ∉ Subgroup.normalClosure ({W2 5} : Set F2) := by
  obtain ⟨c1, c2⟩ := trace_check (m % 42).toNat (by omega)
  have hr : ((m + 30) % 42).toNat = ((m % 42).toNat + 30) % 42 := by omega
  constructor
  · intro h
    have h1 := mem_ker _ h
    rw [map_mul, map_mul, map_mul, map_inv, map_inv] at h1
    have h2 : ρ (P 5 (m + 30) 1) = ρ g * ρ (P 5 m 1) * (ρ g)⁻¹ := (mul_inv_eq_one.mp h1).symm
    apply c1
    have h3 := congrArg (fun u : M83ˣ => Matrix.trace (u : M83)) h2
    simp only [trace_conj] at h3
    rw [ρ_P, ρ_P, hr] at h3
    exact h3.symm
  · intro h
    have h1 := mem_ker _ h
    rw [map_mul, map_mul, map_mul, map_inv] at h1
    have h2 : (ρ (P 5 (m + 30) 1))⁻¹ = ρ g * ρ (P 5 m 1) * (ρ g)⁻¹ := (mul_eq_one_iff_eq_inv.mp h1).symm
    apply c2
    have h3 := congrArg (fun u : M83ˣ => Matrix.trace (u : M83)) h2
    simp only [trace_conj] at h3
    rw [ρ_P_inv, ρ_P, hr] at h3
    exact h3.symm

/-- the sign `−` as well: `P(m,−)` is conjugate neither to `P(m+30,−)` nor to its inverse in `G_5` -/
theorem sep_P30_minus (m : ℤ) (g : F2) :
    g * P 5 m (-1) * g⁻¹ * (P 5 (m + 30) (-1))⁻¹ ∉ Subgroup.normalClosure ({W2 5} : Set F2) ∧
      g * P 5 m (-1) * g⁻¹ * P 5 (m + 30) (-1) ∉ Subgroup.normalClosure ({W2 5} : Set F2) := by
  obtain ⟨a, ha⟩ := P_conj 5 (m - 3)
  obtain ⟨b, hb⟩ := P_conj 5 (m - 3 + 30)
  have e1 : m - 3 + 3 = m := by ring
  have e2 : m - 3 + 30 + 3 = m + 30 := by ring
  rw [e1] at ha
  rw [e2] at hb
  obtain ⟨s1, s2⟩ := sep_P30 (m - 3) (b * g * a⁻¹)
  set N := Subgroup.normalClosure ({W2 5} : Set F2)
  have hN : N.Normal := Subgroup.normalClosure_normal
  set p := P 5 (m - 3) 1
  set p' := P 5 (m - 3 + 30) 1
  set q := P 5 m (-1)
  set q' := P 5 (m + 30) (-1)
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

end K5

namespace K6

abbrev M113 := Matrix (Fin 2) (Fin 2) (ZMod 113)

def Am : M113 := !![1, 16; 90, 85]
def Ai : M113 := !![85, 97; 23, 1]
def Bm : M113 := !![0, 112; 1, 104]
def Bi : M113 := !![104, 1; 112, 0]

theorem hA1 : Am * Ai = 1 := by decide
theorem hA2 : Ai * Am = 1 := by decide
theorem hB1 : Bm * Bi = 1 := by decide
theorem hB2 : Bi * Bm = 1 := by decide

def uA : M113ˣ := ⟨Am, Ai, hA1, hA2⟩
def uB : M113ˣ := ⟨Bm, Bi, hB1, hB2⟩

@[simp] theorem val_uA : (uA : M113) = Am := rfl
@[simp] theorem val_uB : (uB : M113) = Bm := rfl
@[simp] theorem val_uA_inv : ((uA⁻¹ : M113ˣ) : M113) = Ai := rfl
@[simp] theorem val_uB_inv : ((uB⁻¹ : M113ˣ) : M113) = Bi := rfl

theorem val_inv_pow (u : M113ˣ) (n : ℕ) : (((u ^ n)⁻¹ : M113ˣ) : M113) = ((u⁻¹ : M113ˣ) : M113) ^ n := by
  rw [← inv_pow, Units.val_pow_eq_pow_val]

/-- the representation `x ↦ A`, `y ↦ B` into `SL(2, 113)` (as units of the matrix ring; `det A = det B = 1`) -/
def ρ : F2 →* M113ˣ := FreeGroup.lift (fun i => if i = 0 then uA else uB)

@[simp] theorem ρ_gx : ρ gx = uA := by simp [ρ, gx]
@[simp] theorem ρ_gy : ρ gy = uB := by simp [ρ, gy]

theorem det_A : Matrix.det Am = 1 := by decide +kernel
theorem det_B : Matrix.det Bm = 1 := by decide +kernel

theorem ρ_W2 : ρ (W2 6) = 1 := by
  apply Units.ext
  simp only [W2, map_mul, map_inv, map_pow, ρ_gx, ρ_gy, Units.val_mul, Units.val_pow_eq_pow_val, val_inv_pow,
    val_uA, val_uB, val_uA_inv, val_uB_inv, Units.val_one]
  decide +kernel

theorem uB_14 : uB ^ 14 = 1 := by
  apply Units.ext
  rw [Units.val_pow_eq_pow_val, val_uB, Units.val_one]
  decide +kernel

theorem uB_zpow (m : ℤ) : uB ^ m = uB ^ (m % 14).toNat := by
  have h0 : 0 ≤ m % 14 := Int.emod_nonneg m (by norm_num)
  have h1 : ((m % 14).toNat : ℤ) = m % 14 := Int.toNat_of_nonneg h0
  calc uB ^ m = uB ^ (m % 14 + 14 * (m / 14)) := by congr 1; omega
    _ = uB ^ (m % 14) * (uB ^ (14 : ℤ)) ^ (m / 14) := by rw [zpow_add, zpow_mul]
    _ = uB ^ (m % 14) := by rw [show uB ^ (14 : ℤ) = 1 by rw [zpow_ofNat, uB_14], one_zpow, mul_one]
    _ = uB ^ (((m % 14).toNat : ℕ) : ℤ) := by rw [h1]
    _ = uB ^ (m % 14).toNat := zpow_natCast _ _

/-- the matrix of `P(m,+)` for `m ≡ r (mod 14)` -/
def matP (r : ℕ) : M113 := Am ^ 6 * Bm * Ai * Bm ^ r * Ai ^ 6 * Bm

/-- the matrix of `P(m,+)⁻¹` for `m ≡ r (mod 14)` -/
def matPi (r : ℕ) : M113 := Bi * Am ^ 6 * Bi ^ r * Am * Bi * Ai ^ 6

theorem ρ_P (m : ℤ) : ((ρ (P 6 m 1) : M113ˣ) : M113) = matP (m % 14).toNat := by
  simp only [P, map_mul, map_inv, map_pow, map_zpow, ρ_gx, ρ_gy, zpow_one, uB_zpow m, Units.val_mul,
    Units.val_pow_eq_pow_val, val_inv_pow, val_uA, val_uB, val_uA_inv, matP]

theorem ρ_P_inv (m : ℤ) : (((ρ (P 6 m 1))⁻¹ : M113ˣ) : M113) = matPi (m % 14).toNat := by
  simp only [P, map_mul, map_inv, map_pow, map_zpow, ρ_gx, ρ_gy, zpow_one, uB_zpow m, mul_inv_rev, inv_inv,
    Units.val_mul, Units.val_pow_eq_pow_val, val_inv_pow, val_uA, val_uA_inv, val_uB_inv, matPi, mul_assoc]

/-- the finite check: for every residue `r` mod 14, the traces differ (`30 ≡ 2 mod 14`) -/
theorem trace_check : ∀ r : ℕ, r < 14 →
    Matrix.trace (matP r) ≠ Matrix.trace (matP ((r + 2) % 14)) ∧
      Matrix.trace (matP r) ≠ Matrix.trace (matPi ((r + 2) % 14)) := by
  decide +kernel

theorem mem_ker (x : F2) (h : x ∈ Subgroup.normalClosure ({W2 6} : Set F2)) : ρ x = 1 := by
  have hle : Subgroup.normalClosure ({W2 6} : Set F2) ≤ ρ.ker := by
    apply Subgroup.normalClosure_le_normal
    intro w hw
    rw [Set.mem_singleton_iff] at hw
    subst hw
    exact ρ_W2
  exact hle h

theorem trace_conj (a b : M113ˣ) : Matrix.trace ((a * b * a⁻¹ : M113ˣ) : M113) = Matrix.trace (b : M113) := by
  rw [Units.val_mul, Units.val_mul, Matrix.trace_mul_cycle, Units.inv_mul, one_mul]

/-- **In `G_6`, `P(m,+)` is conjugate neither to `P(m+30,+)` nor to its inverse, for every `m ∈ ℤ`.** -/
theorem sep_P30 (m : ℤ) (g : F2) :
    g * P 6 m 1 * g⁻¹ * (P 6 (m + 30) 1)⁻¹ ∉ Subgroup.normalClosure ({W2 6} : Set F2) ∧
      g * P 6 m 1 * g⁻¹ * P 6 (m + 30) 1 ∉ Subgroup.normalClosure ({W2 6} : Set F2) := by
  obtain ⟨c1, c2⟩ := trace_check (m % 14).toNat (by omega)
  have hr : ((m + 30) % 14).toNat = ((m % 14).toNat + 2) % 14 := by omega
  constructor
  · intro h
    have h1 := mem_ker _ h
    rw [map_mul, map_mul, map_mul, map_inv, map_inv] at h1
    have h2 : ρ (P 6 (m + 30) 1) = ρ g * ρ (P 6 m 1) * (ρ g)⁻¹ := (mul_inv_eq_one.mp h1).symm
    apply c1
    have h3 := congrArg (fun u : M113ˣ => Matrix.trace (u : M113)) h2
    simp only [trace_conj] at h3
    rw [ρ_P, ρ_P, hr] at h3
    exact h3.symm
  · intro h
    have h1 := mem_ker _ h
    rw [map_mul, map_mul, map_mul, map_inv] at h1
    have h2 : (ρ (P 6 (m + 30) 1))⁻¹ = ρ g * ρ (P 6 m 1) * (ρ g)⁻¹ := (mul_eq_one_iff_eq_inv.mp h1).symm
    apply c2
    have h3 := congrArg (fun u : M113ˣ => Matrix.trace (u : M113)) h2
    simp only [trace_conj] at h3
    rw [ρ_P_inv, ρ_P, hr] at h3
    exact h3.symm

/-- the sign `−` as well: `P(m,−)` is conjugate neither to `P(m+30,−)` nor to its inverse in `G_6` -/
theorem sep_P30_minus (m : ℤ) (g : F2) :
    g * P 6 m (-1) * g⁻¹ * (P 6 (m + 30) (-1))⁻¹ ∉ Subgroup.normalClosure ({W2 6} : Set F2) ∧
      g * P 6 m (-1) * g⁻¹ * P 6 (m + 30) (-1) ∉ Subgroup.normalClosure ({W2 6} : Set F2) := by
  obtain ⟨a, ha⟩ := P_conj 6 (m - 3)
  obtain ⟨b, hb⟩ := P_conj 6 (m - 3 + 30)
  have e1 : m - 3 + 3 = m := by ring
  have e2 : m - 3 + 30 + 3 = m + 30 := by ring
  rw [e1] at ha
  rw [e2] at hb
  obtain ⟨s1, s2⟩ := sep_P30 (m - 3) (b * g * a⁻¹)
  set N := Subgroup.normalClosure ({W2 6} : Set F2)
  have hN : N.Normal := Subgroup.normalClosure_normal
  set p := P 6 (m - 3) 1
  set p' := P 6 (m - 3 + 30) 1
  set q := P 6 m (-1)
  set q' := P 6 (m + 30) (-1)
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

end K6

end ACResearch.Round39.CollapseW2SL2

#print axioms ACResearch.Round39.CollapseW2SL2.K5.sep_P30
#print axioms ACResearch.Round39.CollapseW2SL2.K5.sep_P30_minus
#print axioms ACResearch.Round39.CollapseW2SL2.K6.sep_P30
#print axioms ACResearch.Round39.CollapseW2SL2.K6.sep_P30_minus
