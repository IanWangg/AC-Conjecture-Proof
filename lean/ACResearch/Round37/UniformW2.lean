import ACResearch.Round24.Chirality
import Mathlib

/-!
# Round 37, track `uniform`: a uniform separation for the resistant relator family `W2_k` (Lemma U1)

Report: `research/round-37-uniform.md` §2.

`W2_k = x^k y x^{-1} y^{-3} x y x^{-k} y^2` is the relator of F₃'s resistant cases (k = 3), of V20b (k = 5) and of
V22 (k = 6) (Round 36 fthree §2.5).  The partners met on it are
`T^± = x^{k+1} y^{±1} x^{-k} y^{±1}`, `P(m, ε) = x^k y^ε x^{-1} y^m x^{-k} y^ε`,
`Q = x^k y x^{-1} y^{-1} x^{-1} y^3 x y^{-1} x^{-k} y^{-1}` and `Q' = x^k y^{-1} x^{-1} y x^{-1} y^{-3} x y x^{-k} y`.

**Lemma U1** (`U1_sep`, every `k ≥ 2`, every `m` with `3 ∤ m`, every `ε`): in `G_k = ⟨x, y | W2_k⟩` the partner
`P(m, ε)` is conjugate to neither `u` nor `u⁻¹` for `u ∈ {T⁺, T⁻, Q, Q'}` and for `u = P(m', ε')` with `3 ∣ m'`.

Proof: the permutation representation of degree `2k+1` on `Option (ZMod (2k))`, `x ↦ X` = shift by 1 (fixing
`none`), `y ↦ Y` = the 3-cycle `none → 0 → k → none`.  With `Z = X^k` (the shift by `k`): `Y³ = 1`, `Z² = 1`,
`XZ = ZX`, `YZY = Z`.  These identities give `ρ(W2_k) = 1`, `ρ(T^±) = X`, `ρ(Q) = Y⁻¹X⁻¹Y`, `ρ(Q') = YX⁻¹Y⁻¹`
and `ρ(P(m, ε)) = Y^{-ε} (X⁻¹ Y^{-m}) Y^{ε}`.  So `ρ(u)^{2k} = 1` for the first group, while for `3 ∤ m` the
element `X⁻¹Y^{-m}` is conjugate to `(XY)⁻¹` (directly, or after conjugation by `Z`), and `XY` has the cycle
`none → 1 → 2 → ⋯ → k → none` of length `k+1`, so `(XY)^{2k}` moves `none` for `k ≥ 2`.

The representation is the one the Round 36 fthree report notes as "the obvious analogue of ρ_k" (it kills `W2_k`
but identifies `T⁺` and `T⁻`); here it is used for what it does separate, uniformly in `k`, `m` and `ε`.
No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round37.UniformW2

open ACResearch.Round24.Chirality

/-- `W2_k = x^k y x^{-1} y^{-3} x y x^{-k} y^2` -/
def W2 (k : ℕ) : F2 := gx ^ k * gy * gx⁻¹ * (gy ^ 3)⁻¹ * gx * gy * (gx ^ k)⁻¹ * gy ^ 2
/-- `T⁺ = x^{k+1} y x^{-k} y` -/
def Tp (k : ℕ) : F2 := gx ^ (k + 1) * gy * (gx ^ k)⁻¹ * gy
/-- `T⁻ = x^{k+1} y^{-1} x^{-k} y^{-1}` -/
def Tm (k : ℕ) : F2 := gx ^ (k + 1) * gy⁻¹ * (gx ^ k)⁻¹ * gy⁻¹
/-- `P(m, ε) = x^k y^ε x^{-1} y^m x^{-k} y^ε` -/
def Pm (k : ℕ) (m ε : ℤ) : F2 := gx ^ k * gy ^ ε * gx⁻¹ * gy ^ m * (gx ^ k)⁻¹ * gy ^ ε
/-- `Q = x^k y x^{-1} y^{-1} x^{-1} y^3 x y^{-1} x^{-k} y^{-1}` -/
def Qw (k : ℕ) : F2 := gx ^ k * gy * gx⁻¹ * gy⁻¹ * gx⁻¹ * gy ^ 3 * gx * gy⁻¹ * (gx ^ k)⁻¹ * gy⁻¹
/-- `Q' = x^k y^{-1} x^{-1} y x^{-1} y^{-3} x y x^{-k} y` -/
def Qpw (k : ℕ) : F2 := gx ^ k * gy⁻¹ * gx⁻¹ * gy * gx⁻¹ * (gy ^ 3)⁻¹ * gx * gy * (gx ^ k)⁻¹ * gy

/-- the homomorphism `F₂ → H` with `x ↦ σ`, `y ↦ τ` -/
def rhoOf {H : Type*} [Group H] (σ τ : H) : F2 →* H :=
  FreeGroup.lift (fun i => if i = 0 then σ else τ)

@[simp] theorem rhoOf_x {H : Type*} [Group H] (σ τ : H) : rhoOf σ τ gx = σ := by simp [rhoOf, gx]
@[simp] theorem rhoOf_y {H : Type*} [Group H] (σ τ : H) : rhoOf σ τ gy = τ := by simp [rhoOf, gy]

/-- the abstract separation step: if `ρ(W) = 1` and exactly one of `ρ(a)^m`, `ρ(b)^m` is trivial, then `a` is
conjugate to neither `b` nor `b⁻¹` modulo `⟨⟨W⟩⟩`. -/
theorem sep_of_pow {H : Type*} [Group H] (ρ : F2 →* H) (W a b : F2) (hW : ρ W = 1) (m : ℕ)
    (hm : (ρ a ^ m = 1 ∧ ρ b ^ m ≠ 1) ∨ (ρ a ^ m ≠ 1 ∧ ρ b ^ m = 1)) (g : F2) :
    g * a * g⁻¹ * b⁻¹ ∉ Subgroup.normalClosure ({W} : Set F2) ∧
      g * a * g⁻¹ * b ∉ Subgroup.normalClosure ({W} : Set F2) := by
  have hle : Subgroup.normalClosure ({W} : Set F2) ≤ ρ.ker := by
    apply Subgroup.normalClosure_le_normal
    intro w hw
    rw [Set.mem_singleton_iff] at hw
    subst hw
    exact hW
  have iff_of : ∀ c : H, (c * ρ a * c⁻¹ = ρ b ∨ c * ρ a * c⁻¹ = (ρ b)⁻¹) →
      (ρ a ^ m = 1 ↔ ρ b ^ m = 1) := by
    intro c h
    rcases h with h | h
    · have h2 : c * ρ a ^ m * c⁻¹ = ρ b ^ m := by rw [← conj_pow, h]
      constructor
      · intro ha; rw [← h2, ha, mul_one, mul_inv_cancel]
      · intro hb; rw [hb] at h2; exact conj_eq_one_iff.mp h2
    · have h2 : c * ρ a ^ m * c⁻¹ = (ρ b ^ m)⁻¹ := by rw [← conj_pow, h, inv_pow]
      constructor
      · intro ha; rw [ha, mul_one, mul_inv_cancel] at h2; exact inv_eq_one.mp h2.symm
      · intro hb; rw [hb, inv_one] at h2; exact conj_eq_one_iff.mp h2
  have contra : ∀ c : H, (c * ρ a * c⁻¹ = ρ b ∨ c * ρ a * c⁻¹ = (ρ b)⁻¹) → False := by
    intro c h
    have hi := iff_of c h
    rcases hm with ⟨ha, hb⟩ | ⟨ha, hb⟩
    · exact hb (hi.mp ha)
    · exact ha (hi.mpr hb)
  constructor
  · intro h
    have h1 := hle h
    rw [MonoidHom.mem_ker, map_mul, map_mul, map_mul, map_inv, map_inv] at h1
    apply contra (ρ g); left
    calc ρ g * ρ a * (ρ g)⁻¹ = ρ g * ρ a * (ρ g)⁻¹ * (ρ b)⁻¹ * ρ b := by group
      _ = ρ b := by rw [h1, one_mul]
  · intro h
    have h1 := hle h
    rw [MonoidHom.mem_ker, map_mul, map_mul, map_mul, map_inv] at h1
    apply contra (ρ g); right
    calc ρ g * ρ a * (ρ g)⁻¹ = ρ g * ρ a * (ρ g)⁻¹ * ρ b * (ρ b)⁻¹ := by group
      _ = (ρ b)⁻¹ := by rw [h1, one_mul]

/-! ### The representation of degree `2k+1` -/

section Rep

/-- the points `none, some 0, …, some (2k-1)` -/
abbrev Pt (k : ℕ) := Option (ZMod (2 * k))

/-- `X`: the shift by `1` on `ℤ/2k`, fixing `none` -/
def Xg (k : ℕ) : Equiv.Perm (Pt k) := Equiv.optionCongr (Equiv.addRight 1)
/-- `Z`: the shift by `k` -/
def Zg (k : ℕ) : Equiv.Perm (Pt k) :=
  Equiv.optionCongr (Equiv.addRight ((k : ℕ) : ZMod (2 * k)))
/-- `Y`: the 3-cycle `none → some 0 → some k → none` -/
def Yg (k : ℕ) : Equiv.Perm (Pt k) :=
  Equiv.swap none (some ((k : ℕ) : ZMod (2 * k))) * Equiv.swap none (some 0)

theorem cast_inj (k a b : ℕ) (ha : a < 2 * k) (hb : b < 2 * k) :
    ((a : ZMod (2 * k)) = (b : ZMod (2 * k))) ↔ a = b := by
  rw [ZMod.natCast_eq_natCast_iff', Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb]

theorem cast_self (k : ℕ) : ((2 * k : ℕ) : ZMod (2 * k)) = 0 := ZMod.natCast_self _

theorem e_ne_zero (k : ℕ) (hk : 1 ≤ k) : ((k : ℕ) : ZMod (2 * k)) ≠ 0 := by
  intro h
  rw [← Nat.cast_zero, cast_inj k _ _ (by omega) (by omega)] at h
  omega

theorem Xg_none (k : ℕ) : Xg k none = none := rfl
theorem Xg_some (k : ℕ) (i : ZMod (2 * k)) : Xg k (some i) = some (i + 1) := rfl
theorem Zg_none (k : ℕ) : Zg k none = none := rfl
theorem Zg_some (k : ℕ) (i : ZMod (2 * k)) :
    Zg k (some i) = some (i + ((k : ℕ) : ZMod (2 * k))) := rfl

theorem Yg_none (k : ℕ) (hk : 1 ≤ k) : Yg k none = some 0 := by
  have h : (some (0 : ZMod (2 * k)) : Pt k) ≠ some ((k : ℕ) : ZMod (2 * k)) := by
    intro h; exact e_ne_zero k hk (Option.some_injective _ h).symm
  simp only [Yg, Equiv.Perm.mul_apply, Equiv.swap_apply_left]
  exact Equiv.swap_apply_of_ne_of_ne (by simp) h

theorem Yg_zero (k : ℕ) : Yg k (some 0) = some ((k : ℕ) : ZMod (2 * k)) := by
  simp only [Yg, Equiv.Perm.mul_apply, Equiv.swap_apply_right, Equiv.swap_apply_left]

theorem Yg_e (k : ℕ) (hk : 1 ≤ k) : Yg k (some ((k : ℕ) : ZMod (2 * k))) = none := by
  have h : (some ((k : ℕ) : ZMod (2 * k)) : Pt k) ≠ some 0 := by
    intro h; exact e_ne_zero k hk (Option.some_injective _ h)
  simp only [Yg, Equiv.Perm.mul_apply]
  rw [Equiv.swap_apply_of_ne_of_ne (by simp) h, Equiv.swap_apply_right]

theorem Yg_other (k : ℕ) (i : ZMod (2 * k)) (h0 : i ≠ 0) (he : i ≠ ((k : ℕ) : ZMod (2 * k))) :
    Yg k (some i) = some i := by
  have h1 : Equiv.swap (none : Pt k) (some 0) (some i) = some i :=
    Equiv.swap_apply_of_ne_of_ne (Option.some_ne_none i) (fun h => h0 (Option.some_injective _ h))
  simp only [Yg, Equiv.Perm.mul_apply]
  rw [h1]
  exact Equiv.swap_apply_of_ne_of_ne (Option.some_ne_none i) (fun h => he (Option.some_injective _ h))

theorem Xg_pow_none (k n : ℕ) : (Xg k ^ n) none = none := by
  induction n with
  | zero => rfl
  | succ n ih => rw [pow_succ', Equiv.Perm.mul_apply, ih]; rfl

theorem Xg_pow_some (k n : ℕ) (i : ZMod (2 * k)) : (Xg k ^ n) (some i) = some (i + n) := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ', Equiv.Perm.mul_apply, ih, Xg_some]; push_cast; ring_nf

theorem Xg_pow_e (k : ℕ) : Xg k ^ k = Zg k := by
  ext p : 1
  cases p with
  | none => rw [Xg_pow_none]; rfl
  | some i => rw [Xg_pow_some, Zg_some]

theorem Xg_pow_d (k : ℕ) : Xg k ^ (2 * k) = 1 := by
  ext p : 1
  cases p with
  | none => rw [Xg_pow_none]; rfl
  | some i => rw [Xg_pow_some, cast_self, add_zero]; rfl

theorem kk_eq_zero (k : ℕ) : ((k : ℕ) : ZMod (2 * k)) + ((k : ℕ) : ZMod (2 * k)) = 0 := by
  have : ((k : ℕ) : ZMod (2 * k)) + ((k : ℕ) : ZMod (2 * k)) = ((2 * k : ℕ) : ZMod (2 * k)) := by
    push_cast; ring
  rw [this, cast_self]

theorem Zg_sq (k : ℕ) : Zg k * Zg k = 1 := by
  ext p : 1
  cases p with
  | none => rfl
  | some i =>
    rw [Equiv.Perm.mul_apply, Zg_some, Zg_some, Equiv.Perm.one_apply, add_assoc, kk_eq_zero, add_zero]

theorem XZ_comm (k : ℕ) : Xg k * Zg k = Zg k * Xg k := by
  ext p : 1
  cases p with
  | none => rfl
  | some i =>
    simp only [Equiv.Perm.mul_apply, Zg_some, Xg_some]
    congr 1; ring

theorem Yg_cube (k : ℕ) (hk : 1 ≤ k) : Yg k * Yg k * Yg k = 1 := by
  ext p : 1
  rw [Equiv.Perm.mul_apply, Equiv.Perm.mul_apply, Equiv.Perm.one_apply]
  cases p with
  | none => rw [Yg_none k hk, Yg_zero, Yg_e k hk]
  | some i =>
    by_cases h0 : i = 0
    · subst h0; rw [Yg_zero, Yg_e k hk, Yg_none k hk]
    · by_cases he : i = ((k : ℕ) : ZMod (2 * k))
      · subst he; rw [Yg_e k hk, Yg_none k hk, Yg_zero]
      · rw [Yg_other k i h0 he, Yg_other k i h0 he, Yg_other k i h0 he]

theorem YZY (k : ℕ) (hk : 1 ≤ k) : Yg k * Zg k * Yg k = Zg k := by
  have hee := kk_eq_zero k
  ext p : 1
  rw [Equiv.Perm.mul_apply, Equiv.Perm.mul_apply]
  cases p with
  | none => rw [Yg_none k hk, Zg_some, zero_add, Yg_e k hk]; rfl
  | some i =>
    by_cases h0 : i = 0
    · subst h0; rw [Yg_zero, Zg_some, hee, Yg_zero, Zg_some, zero_add]
    · by_cases he : i = ((k : ℕ) : ZMod (2 * k))
      · subst he; rw [Yg_e k hk, Zg_none, Yg_none k hk, Zg_some, hee]
      · have h1 : i + ((k : ℕ) : ZMod (2 * k)) ≠ 0 := by
          intro h; apply he
          calc i = i + ((k : ℕ) : ZMod (2 * k)) + ((k : ℕ) : ZMod (2 * k)) := by
                rw [add_assoc, hee, add_zero]
            _ = ((k : ℕ) : ZMod (2 * k)) := by rw [h, zero_add]
        have h2 : i + ((k : ℕ) : ZMod (2 * k)) ≠ ((k : ℕ) : ZMod (2 * k)) := by
          intro h; apply h0
          calc i = i + ((k : ℕ) : ZMod (2 * k)) - ((k : ℕ) : ZMod (2 * k)) := by ring
            _ = 0 := by rw [h, sub_self]
        rw [Yg_other k i h0 he, Zg_some, Yg_other k _ h1 h2]

/-- the orbit of `none` under `X Y`: `none → 1 → 2 → ⋯ → k` -/
theorem XY_pow_none (k j : ℕ) (hk : 1 ≤ k) (h1 : 1 ≤ j) (h2 : j ≤ k) :
    ((Xg k * Yg k) ^ j) none = some (j : ZMod (2 * k)) := by
  induction j, h1 using Nat.le_induction with
  | base => rw [pow_one, Equiv.Perm.mul_apply, Yg_none k hk, Xg_some, zero_add, Nat.cast_one]
  | succ j hj ih =>
    rw [pow_succ', Equiv.Perm.mul_apply, ih (by omega), Equiv.Perm.mul_apply]
    have hj0 : (j : ZMod (2 * k)) ≠ 0 := by
      rw [← Nat.cast_zero, Ne, cast_inj k _ _ (by omega) (by omega)]; omega
    have hje : (j : ZMod (2 * k)) ≠ ((k : ℕ) : ZMod (2 * k)) := by
      rw [Ne, cast_inj k _ _ (by omega) (by omega)]; omega
    rw [Yg_other k _ hj0 hje, Xg_some, Nat.cast_succ]

/-- `(XY)^{2k} ≠ 1` for `k ≥ 2`: the cycle of `none` under `XY` has length `k+1`, and `k+1 ∤ 2k`. -/
theorem XY_pow_d_ne (k : ℕ) (hk : 2 ≤ k) : (Xg k * Yg k) ^ (2 * k) ≠ 1 := by
  intro h
  have hk1 : ((Xg k * Yg k) ^ (k + 1)) none = none := by
    rw [pow_succ', Equiv.Perm.mul_apply, XY_pow_none k k (by omega) (by omega) le_rfl,
      Equiv.Perm.mul_apply, Yg_e k (by omega), Xg_none]
  have e : (k - 1) + (k + 1) = 2 * k := by omega
  have hsplit : (Xg k * Yg k) ^ (2 * k) = (Xg k * Yg k) ^ (k - 1) * (Xg k * Yg k) ^ (k + 1) := by
    rw [← pow_add, e]
  have h3 : ((Xg k * Yg k) ^ (2 * k)) none = some ((k - 1 : ℕ) : ZMod (2 * k)) := by
    rw [hsplit, Equiv.Perm.mul_apply, hk1, XY_pow_none k (k - 1) (by omega) (by omega) (by omega)]
  rw [h, Equiv.Perm.one_apply] at h3
  exact Option.some_ne_none _ h3.symm

/-- the group identities behind everything: `Y³ = 1`, `Z² = 1`, `XZ = ZX`, `YZY = Z`, `X^k = Z`, `X^{2k} = 1`. -/
theorem rels (k : ℕ) (hk : 1 ≤ k) :
    Yg k * Yg k * Yg k = 1 ∧ Zg k * Zg k = 1 ∧ Xg k * Zg k = Zg k * Xg k ∧ Yg k * Zg k * Yg k = Zg k ∧
      Xg k ^ k = Zg k ∧ Xg k ^ (2 * k) = 1 :=
  ⟨Yg_cube k hk, Zg_sq k, XZ_comm k, YZY k hk, Xg_pow_e k, Xg_pow_d k⟩

end Rep

/-! ### Images of the relator and of the partners (pure group theory from `rels`) -/

section Images

variable {H : Type*} [Group H] (X Y Z : H) (k : ℕ)

theorem ZYZ_of (hZZ : Z * Z = 1) (hYZY : Y * Z * Y = Z) : Z * Y * Z = Y⁻¹ := by
  calc Z * Y * Z = Y⁻¹ * (Y * Z * Y) * Z := by group
    _ = Y⁻¹ := by rw [hYZY, mul_assoc, hZZ, mul_one]

theorem ZYiZ_of (hZZ : Z * Z = 1) (hYZY : Y * Z * Y = Z) : Z * Y⁻¹ * Z = Y := by
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  calc Z * Y⁻¹ * Z = Z⁻¹ * Y⁻¹ * Z⁻¹ := by rw [hZinv]
    _ = (Z * Y * Z)⁻¹ := by group
    _ = Y := by rw [ZYZ_of Y Z hZZ hYZY, inv_inv]

theorem ZXZ_of (hZZ : Z * Z = 1) (hXZ : X * Z = Z * X) : Z * X * Z = X := by
  rw [← hXZ, mul_assoc, hZZ, mul_one]

theorem ZXiZ_of (hZZ : Z * Z = 1) (hXZ : X * Z = Z * X) : Z * X⁻¹ * Z = X⁻¹ := by
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  calc Z * X⁻¹ * Z = Z⁻¹ * X⁻¹ * Z⁻¹ := by rw [hZinv]
    _ = (Z * X * Z)⁻¹ := by group
    _ = X⁻¹ := by rw [ZXZ_of X Z hZZ hXZ]

theorem Zsplit (hZZ : Z * Z = 1) (a b : H) : Z * (a * b) * Z = (Z * a * Z) * (Z * b * Z) := by
  rw [show Z * a * Z * (Z * b * Z) = Z * a * (Z * Z) * b * Z by group, hZZ]; group

theorem ZYzZ_of (hZZ : Z * Z = 1) (hYZY : Y * Z * Y = Z) (j : ℤ) : Z * Y ^ j * Z = Y ^ (-j) := by
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  have h1 : Z * Y ^ j * Z = (Z * Y * Z⁻¹) ^ j := by rw [conj_zpow, hZinv]
  rw [h1, hZinv, ZYZ_of Y Z hZZ hYZY, inv_zpow', zpow_neg]

theorem img_W2 (hY3 : Y * Y * Y = 1) (hZZ : Z * Z = 1) (hYZY : Y * Z * Y = Z) (hXk : X ^ k = Z) :
    rhoOf X Y (W2 k) = 1 := by
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  have hY3' : (Y ^ 3)⁻¹ = 1 := by
    rw [show Y ^ 3 = Y * Y * Y by rw [pow_succ, pow_succ, pow_one], hY3, inv_one]
  simp only [W2, map_mul, map_inv, map_pow, rhoOf_x, rhoOf_y]
  rw [hXk, hZinv, hY3', pow_two]
  calc Z * Y * X⁻¹ * 1 * X * Y * Z * (Y * Y) = Z * (Y * Y) * Z * (Y * Y) := by group
    _ = (Z * Y * Z) * (Z * Y * Z) * (Y * Y) := by rw [Zsplit Z hZZ Y Y]
    _ = 1 := by rw [ZYZ_of Y Z hZZ hYZY]; group

theorem img_Tp (hZZ : Z * Z = 1) (hYZY : Y * Z * Y = Z) (hXk : X ^ k = Z) :
    rhoOf X Y (Tp k) = X := by
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  simp only [Tp, map_mul, map_inv, map_pow, rhoOf_x, rhoOf_y]
  rw [pow_succ', hXk, hZinv]
  calc X * Z * Y * Z * Y = X * (Z * Y * Z) * Y := by group
    _ = X := by rw [ZYZ_of Y Z hZZ hYZY]; group

theorem img_Tm (hZZ : Z * Z = 1) (hYZY : Y * Z * Y = Z) (hXk : X ^ k = Z) :
    rhoOf X Y (Tm k) = X := by
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  simp only [Tm, map_mul, map_inv, map_pow, rhoOf_x, rhoOf_y]
  rw [pow_succ', hXk, hZinv]
  calc X * Z * Y⁻¹ * Z * Y⁻¹ = X * (Z * Y⁻¹ * Z) * Y⁻¹ := by group
    _ = X := by rw [ZYiZ_of Y Z hZZ hYZY]; group

theorem img_Pm (hZZ : Z * Z = 1) (hYZY : Y * Z * Y = Z) (hXZ : X * Z = Z * X) (hXk : X ^ k = Z)
    (m ε : ℤ) : rhoOf X Y (Pm k m ε) = Y ^ (-ε) * (X⁻¹ * Y ^ (-m)) * (Y ^ (-ε))⁻¹ := by
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  simp only [Pm, map_mul, map_inv, map_pow, map_zpow, rhoOf_x, rhoOf_y]
  rw [hXk, hZinv]
  calc Z * Y ^ ε * X⁻¹ * Y ^ m * Z * Y ^ ε = Z * (Y ^ ε * (X⁻¹ * Y ^ m)) * Z * Y ^ ε := by group
    _ = (Z * Y ^ ε * Z) * ((Z * X⁻¹ * Z) * (Z * Y ^ m * Z)) * Y ^ ε := by
        rw [Zsplit Z hZZ (Y ^ ε), Zsplit Z hZZ X⁻¹]
    _ = Y ^ (-ε) * (X⁻¹ * Y ^ (-m)) * (Y ^ (-ε))⁻¹ := by
        rw [ZYzZ_of Y Z hZZ hYZY, ZYzZ_of Y Z hZZ hYZY, ZXiZ_of X Z hZZ hXZ, zpow_neg Y ε, inv_inv]

theorem img_Q (hY3 : Y * Y * Y = 1) (hZZ : Z * Z = 1) (hYZY : Y * Z * Y = Z) (hXZ : X * Z = Z * X)
    (hXk : X ^ k = Z) : rhoOf X Y (Qw k) = Y⁻¹ * X⁻¹ * Y⁻¹⁻¹ := by
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  have hY3p : Y ^ 3 = 1 := by rw [show Y ^ 3 = Y * Y * Y by rw [pow_succ, pow_succ, pow_one], hY3]
  simp only [Qw, map_mul, map_inv, map_pow, rhoOf_x, rhoOf_y]
  rw [hXk, hZinv, hY3p]
  calc Z * Y * X⁻¹ * Y⁻¹ * X⁻¹ * 1 * X * Y⁻¹ * Z * Y⁻¹
      = Z * (Y * (X⁻¹ * (Y⁻¹ * Y⁻¹))) * Z * Y⁻¹ := by group
    _ = (Z * Y * Z) * ((Z * X⁻¹ * Z) * ((Z * Y⁻¹ * Z) * (Z * Y⁻¹ * Z))) * Y⁻¹ := by
        rw [Zsplit Z hZZ Y, Zsplit Z hZZ X⁻¹, Zsplit Z hZZ Y⁻¹]
    _ = Y⁻¹ * X⁻¹ * Y⁻¹⁻¹ := by
        rw [ZYZ_of Y Z hZZ hYZY, ZXiZ_of X Z hZZ hXZ, ZYiZ_of Y Z hZZ hYZY]; group

theorem img_Qp (hY3 : Y * Y * Y = 1) (hZZ : Z * Z = 1) (hYZY : Y * Z * Y = Z) (hXZ : X * Z = Z * X)
    (hXk : X ^ k = Z) : rhoOf X Y (Qpw k) = Y * X⁻¹ * Y⁻¹ := by
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  have hY3p : (Y ^ 3)⁻¹ = 1 := by
    rw [show Y ^ 3 = Y * Y * Y by rw [pow_succ, pow_succ, pow_one], hY3, inv_one]
  simp only [Qpw, map_mul, map_inv, map_pow, rhoOf_x, rhoOf_y]
  rw [hXk, hZinv, hY3p]
  calc Z * Y⁻¹ * X⁻¹ * Y * X⁻¹ * 1 * X * Y * Z * Y
      = Z * (Y⁻¹ * (X⁻¹ * (Y * Y))) * Z * Y := by group
    _ = (Z * Y⁻¹ * Z) * ((Z * X⁻¹ * Z) * ((Z * Y * Z) * (Z * Y * Z))) * Y := by
        rw [Zsplit Z hZZ Y⁻¹, Zsplit Z hZZ X⁻¹, Zsplit Z hZZ Y]
    _ = Y * X⁻¹ * Y⁻¹ := by
        rw [ZYiZ_of Y Z hZZ hYZY, ZXiZ_of X Z hZZ hXZ, ZYZ_of Y Z hZZ hYZY]; group

end Images

/-! ### Lemma U1 -/

/-- `ρ_k(W2_k) = 1` for the degree-`(2k+1)` representation. -/
theorem rho_W2 (k : ℕ) (hk : 1 ≤ k) : rhoOf (Xg k) (Yg k) (W2 k) = 1 := by
  obtain ⟨hY3, hZZ, _, hYZY, hXk, _⟩ := rels k hk
  exact img_W2 _ _ _ k hY3 hZZ hYZY hXk

/-- For `3 ∤ m` and every `ε`: `ρ_k(P(m, ε))^{2k} ≠ 1` (`k ≥ 2`). -/
theorem rho_Pm_pow_ne (k : ℕ) (hk : 2 ≤ k) (m ε : ℤ) (hm : ¬ (3 : ℤ) ∣ m) :
    (rhoOf (Xg k) (Yg k) (Pm k m ε)) ^ (2 * k) ≠ 1 := by
  obtain ⟨hY3, hZZ, hXZ, hYZY, hXk, _⟩ := rels k (by omega)
  have hXYne : (Xg k * Yg k) ^ (2 * k) ≠ 1 := XY_pow_d_ne k hk
  set X := Xg k
  set Y := Yg k
  set Z := Zg k
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  have hY3p : Y ^ (3 : ℤ) = 1 := by
    rw [show (3 : ℤ) = ((3 : ℕ) : ℤ) by norm_num, zpow_natCast,
      show Y ^ 3 = Y * Y * Y by rw [pow_succ, pow_succ, pow_one], hY3]
  rw [img_Pm X Y Z k hZZ hYZY hXZ hXk m ε, conj_pow]
  intro h
  have h' : (X⁻¹ * Y ^ (-m)) ^ (2 * k) = 1 := conj_eq_one_iff.mp h
  have hmod : Y ^ (-m) = Y ^ ((-m) % 3) := zpow_eq_zpow_emod (-m) hY3p
  have hr : (-m) % 3 = 1 ∨ (-m) % 3 = 2 := by omega
  rcases hr with hr | hr
  · -- `X⁻¹ Y = (c (X Y) c⁻¹)⁻¹` with `c = Y⁻¹ Z`, since `Z X Z = X` and `Z Y Z = Y⁻¹`
    rw [hmod, hr, zpow_one] at h'
    have e0 : (Y⁻¹ * Z) * (X * Y) * (Y⁻¹ * Z)⁻¹ = Y⁻¹ * X := by
      calc (Y⁻¹ * Z) * (X * Y) * (Y⁻¹ * Z)⁻¹ = Y⁻¹ * (Z * X * Z⁻¹) * (Z * Y * Z⁻¹) * Y := by group
        _ = Y⁻¹ * X * Y⁻¹ * Y := by rw [hZinv, ZXZ_of X Z hZZ hXZ, ZYZ_of Y Z hZZ hYZY]
        _ = Y⁻¹ * X := by group
    have e1 : X⁻¹ * Y = ((Y⁻¹ * Z) * (X * Y) * (Y⁻¹ * Z)⁻¹)⁻¹ := by rw [e0]; group
    rw [e1, inv_pow, inv_eq_one, conj_pow] at h'
    exact hXYne (conj_eq_one_iff.mp h')
  · -- `X⁻¹ Y² = X⁻¹ Y⁻¹ = (Y (X Y) Y⁻¹)⁻¹`
    rw [hmod, hr] at h'
    have hY2 : Y ^ (2 : ℤ) = Y⁻¹ := by
      rw [show (2 : ℤ) = ((2 : ℕ) : ℤ) by norm_num, zpow_natCast, pow_two]
      exact (inv_eq_of_mul_eq_one_right (by rw [← mul_assoc]; exact hY3)).symm
    rw [hY2, show X⁻¹ * Y⁻¹ = (Y * (X * Y) * Y⁻¹)⁻¹ by group, inv_pow, inv_eq_one, conj_pow] at h'
    exact hXYne (conj_eq_one_iff.mp h')

/-- **Lemma U1, general form.**  Modulo `W2_k` (`k ≥ 2`), `P(m, ε)` with `3 ∤ m` is conjugate to neither `u` nor
`u⁻¹` for every `u` with `ρ_k(u)^{2k} = 1`. -/
theorem U1_sep_of_pow (k : ℕ) (hk : 2 ≤ k) (u : F2) (hu : (rhoOf (Xg k) (Yg k) u) ^ (2 * k) = 1)
    (m ε : ℤ) (hm : ¬ (3 : ℤ) ∣ m) (g : F2) :
    g * u * g⁻¹ * (Pm k m ε)⁻¹ ∉ Subgroup.normalClosure ({W2 k} : Set F2) ∧
      g * u * g⁻¹ * Pm k m ε ∉ Subgroup.normalClosure ({W2 k} : Set F2) :=
  sep_of_pow (rhoOf (Xg k) (Yg k)) _ _ _ (rho_W2 k (by omega)) (2 * k)
    (Or.inl ⟨hu, rho_Pm_pow_ne k hk m ε hm⟩) g

theorem rho_Tp_pow (k : ℕ) (hk : 1 ≤ k) : (rhoOf (Xg k) (Yg k) (Tp k)) ^ (2 * k) = 1 := by
  obtain ⟨_, hZZ, _, hYZY, hXk, hXd⟩ := rels k hk
  rw [img_Tp _ _ _ k hZZ hYZY hXk, hXd]

theorem rho_Tm_pow (k : ℕ) (hk : 1 ≤ k) : (rhoOf (Xg k) (Yg k) (Tm k)) ^ (2 * k) = 1 := by
  obtain ⟨_, hZZ, _, hYZY, hXk, hXd⟩ := rels k hk
  rw [img_Tm _ _ _ k hZZ hYZY hXk, hXd]

theorem rho_Q_pow (k : ℕ) (hk : 1 ≤ k) : (rhoOf (Xg k) (Yg k) (Qw k)) ^ (2 * k) = 1 := by
  obtain ⟨hY3, hZZ, hXZ, hYZY, hXk, hXd⟩ := rels k hk
  rw [img_Q _ _ _ k hY3 hZZ hYZY hXZ hXk, conj_pow, inv_pow, hXd, inv_one, mul_one, mul_inv_cancel]

theorem rho_Qp_pow (k : ℕ) (hk : 1 ≤ k) : (rhoOf (Xg k) (Yg k) (Qpw k)) ^ (2 * k) = 1 := by
  obtain ⟨hY3, hZZ, hXZ, hYZY, hXk, hXd⟩ := rels k hk
  rw [img_Qp _ _ _ k hY3 hZZ hYZY hXZ hXk, conj_pow, inv_pow, hXd, inv_one, mul_one, mul_inv_cancel]

theorem rho_Pm3_pow (k : ℕ) (hk : 1 ≤ k) (m ε : ℤ) (hm : (3 : ℤ) ∣ m) :
    (rhoOf (Xg k) (Yg k) (Pm k m ε)) ^ (2 * k) = 1 := by
  obtain ⟨hY3, hZZ, hXZ, hYZY, hXk, hXd⟩ := rels k hk
  have hY3p : Yg k ^ (3 : ℤ) = 1 := by
    rw [show (3 : ℤ) = ((3 : ℕ) : ℤ) by norm_num, zpow_natCast,
      show Yg k ^ 3 = Yg k * Yg k * Yg k by rw [pow_succ, pow_succ, pow_one], hY3]
  have hm0 : Yg k ^ (-m) = 1 := by
    obtain ⟨c, hc⟩ := hm
    rw [hc, show -(3 * c) = 3 * (-c) by ring, zpow_mul, hY3p, one_zpow]
  rw [img_Pm _ _ _ k hZZ hYZY hXZ hXk m ε, hm0, mul_one, conj_pow, inv_pow, hXd, inv_one, mul_one,
    mul_inv_cancel]

/-- **Lemma U1** (every `k ≥ 2`, every `m` with `3 ∤ m`, every `ε`, every `g`): modulo `W2_k`,
`P(m, ε)` is conjugate to neither `T⁺`, `T⁻`, `Q`, `Q'` nor to their inverses. -/
theorem U1_sep (k : ℕ) (hk : 2 ≤ k) (m ε : ℤ) (hm : ¬ (3 : ℤ) ∣ m) (g : F2) :
    (g * Tp k * g⁻¹ * (Pm k m ε)⁻¹ ∉ Subgroup.normalClosure ({W2 k} : Set F2) ∧
      g * Tp k * g⁻¹ * Pm k m ε ∉ Subgroup.normalClosure ({W2 k} : Set F2)) ∧
    (g * Tm k * g⁻¹ * (Pm k m ε)⁻¹ ∉ Subgroup.normalClosure ({W2 k} : Set F2) ∧
      g * Tm k * g⁻¹ * Pm k m ε ∉ Subgroup.normalClosure ({W2 k} : Set F2)) ∧
    (g * Qw k * g⁻¹ * (Pm k m ε)⁻¹ ∉ Subgroup.normalClosure ({W2 k} : Set F2) ∧
      g * Qw k * g⁻¹ * Pm k m ε ∉ Subgroup.normalClosure ({W2 k} : Set F2)) ∧
    (g * Qpw k * g⁻¹ * (Pm k m ε)⁻¹ ∉ Subgroup.normalClosure ({W2 k} : Set F2) ∧
      g * Qpw k * g⁻¹ * Pm k m ε ∉ Subgroup.normalClosure ({W2 k} : Set F2)) :=
  ⟨U1_sep_of_pow k hk _ (rho_Tp_pow k (by omega)) m ε hm g,
   U1_sep_of_pow k hk _ (rho_Tm_pow k (by omega)) m ε hm g,
   U1_sep_of_pow k hk _ (rho_Q_pow k (by omega)) m ε hm g,
   U1_sep_of_pow k hk _ (rho_Qp_pow k (by omega)) m ε hm g⟩

/-- **Lemma U1, P against P**: for `3 ∣ m'` and `3 ∤ m` (any `ε, ε'`), `P(m', ε')` is conjugate to neither
`P(m, ε)` nor `P(m, ε)⁻¹` modulo `W2_k` (`k ≥ 2`). -/
theorem U1_sep_PP (k : ℕ) (hk : 2 ≤ k) (m ε m' ε' : ℤ) (hm : ¬ (3 : ℤ) ∣ m) (hm' : (3 : ℤ) ∣ m') (g : F2) :
    g * Pm k m' ε' * g⁻¹ * (Pm k m ε)⁻¹ ∉ Subgroup.normalClosure ({W2 k} : Set F2) ∧
      g * Pm k m' ε' * g⁻¹ * Pm k m ε ∉ Subgroup.normalClosure ({W2 k} : Set F2) :=
  U1_sep_of_pow k hk _ (rho_Pm3_pow k (by omega) m' ε' hm') m ε hm g

end ACResearch.Round37.UniformW2

#print axioms ACResearch.Round37.UniformW2.rho_W2
#print axioms ACResearch.Round37.UniformW2.U1_sep_of_pow
#print axioms ACResearch.Round37.UniformW2.U1_sep
#print axioms ACResearch.Round37.UniformW2.U1_sep_PP
