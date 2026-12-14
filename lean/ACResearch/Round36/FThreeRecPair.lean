import ACResearch.Round24.Chirality
import Mathlib

/-!
# Round 36, track `fthree`: the recurring pair (torus partner vs hub partner of one frozen relator), uniformly in k

Report: `research/round-36-fthree.md` §4.

`W_k = x^{k+1} y x y x^{-k-1} y x^{-1} y^{-2}` is met in two frozen families with the partners
`a_k = x^{k+1} y x^{-k} y` (a T(2,2k+1) relator) and `b_k = x^{k+1} y x^{-k} y^{-4}` (the hub `H_k`), with frames in
different double cosets: F₃ (k = 3), V20b (k = 5), V22 (k = 6).  A conjugacy `a_k ~ b_k^{±1}` in `G_{W_k}` would give an
element of Ŝ outside D.

**Lemma R (every k ≥ 1)** `recpair_sep_all`: for every `k ≥ 1` and every `g`, neither `g a_k g⁻¹ b_k⁻¹` nor
`g a_k g⁻¹ b_k` lies in `⟨⟨W_k⟩⟩`.  Proof: the permutation representation of degree `2k+3` on `Option (ZMod (2k+2))`,
`x ↦` shift by 1, `y ↦` the 3-cycle `(none, 0, k+1)`; then `ρ(a_k)` has order `2k+2` and `ρ(b_k)^{2k+2} ≠ 1`.
`recpair_sep_of_kill`: the same holds modulo ANY relator `W` with `ρ(W) = 1`; `recpair_sep_all2` applies it to the
second shape `W'_k = x^{k+1} y² x^{-k} y^{-3} x^{-1} y²` (F₃ case 25 is `k = 3`).  With `recpair_sep_mod2` (k = 0)
this covers every `k ≥ 0`.

**Lemma R′** `hubpartner_sep`: modulo any relator killed by `ρ_k`, the hub partner `b_k` is conjugate to neither `u`
nor `u⁻¹` for every `u` with `ρ_k(u)^{2k+2} = 1`.  Instances: `recpair_sep_ck` (`c_k = x^{k+1} y x^{-k-1} y x^{-1} y^{-3}`
on `W_k`) and `recpair_sep_dk` (`d_k = x^k y x^{-k} y^{-3} x^{-1} y` on `W'_k`), both met in V22 (k = 6) and V20b (k = 5).

**Periodicity** (the first, computer-found certificates; `k = 0` is covered only by the first one).  If `ρ(x)^d = 1`
then `ρ(W_k)`, `ρ(a_k)`, `ρ(b_k)` depend only on `k mod d`.  So one permutation representation separates the pair
for a whole residue class of `k`:

* `recpair_sep_mod2` : every `k ≡ 0 (mod 2)` (degree 4; V22),
* `recpair_sep_mod4` : every `k ≡ 1 (mod 4)` (degree 5; V20b),
* `recpair_sep_mod8` : every `k ≡ 3 (mod 8)` (degree 9; F₃).

In each case: for every `g`, neither `g a_k g⁻¹ b_k⁻¹` nor `g a_k g⁻¹ b_k` lies in `⟨⟨W_k⟩⟩`.
The separating invariant is the order: `ρ(a_k)`, `ρ(b_k)` have orders (4, 2), (4, 6), (8, 20).
No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round36.FThreeRecPair

open ACResearch.Round24.Chirality

/-- `W_k = x^{k+1} y x y x^{-k-1} y x^{-1} y^{-2}` -/
def Wk (k : ℕ) : F2 := gx ^ (k + 1) * gy * gx * gy * (gx ^ (k + 1))⁻¹ * gy * gx⁻¹ * (gy ^ 2)⁻¹
/-- the torus partner `a_k = x^{k+1} y x^{-k} y` -/
def ak (k : ℕ) : F2 := gx ^ (k + 1) * gy * (gx ^ k)⁻¹ * gy
/-- the hub partner `b_k = x^{k+1} y x^{-k} y^{-4}` -/
def bk (k : ℕ) : F2 := gx ^ (k + 1) * gy * (gx ^ k)⁻¹ * (gy ^ 4)⁻¹

/-- the homomorphism `F₂ → H` with `x ↦ σ`, `y ↦ τ` -/
def rhoOf {H : Type*} [Group H] (σ τ : H) : F2 →* H :=
  FreeGroup.lift (fun i => if i = 0 then σ else τ)

@[simp] theorem rhoOf_x {H : Type*} [Group H] (σ τ : H) : rhoOf σ τ gx = σ := by simp [rhoOf, gx]
@[simp] theorem rhoOf_y {H : Type*} [Group H] (σ τ : H) : rhoOf σ τ gy = τ := by simp [rhoOf, gy]

theorem rho_W {H : Type*} [Group H] (σ τ : H) (k : ℕ) :
    rhoOf σ τ (Wk k) = σ ^ (k + 1) * τ * σ * τ * (σ ^ (k + 1))⁻¹ * τ * σ⁻¹ * (τ ^ 2)⁻¹ := by
  simp [Wk, map_mul, map_pow, map_inv]

theorem rho_a {H : Type*} [Group H] (σ τ : H) (k : ℕ) :
    rhoOf σ τ (ak k) = σ ^ (k + 1) * τ * (σ ^ k)⁻¹ * τ := by
  simp [ak, map_mul, map_pow, map_inv]

theorem rho_b {H : Type*} [Group H] (σ τ : H) (k : ℕ) :
    rhoOf σ τ (bk k) = σ ^ (k + 1) * τ * (σ ^ k)⁻¹ * (τ ^ 4)⁻¹ := by
  simp [bk, map_mul, map_pow, map_inv]

/-- periodicity: `σ^d = 1` gives `σ^m = σ^(m % d)` -/
theorem pow_mod_of_pow_eq_one {G : Type*} [Group G] (σ : G) (d : ℕ) (h : σ ^ d = 1) (m : ℕ) :
    σ ^ m = σ ^ (m % d) := by
  conv_lhs => rw [← Nat.div_add_mod m d, pow_add, pow_mul, h, one_pow, one_mul]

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

/-! ### k ≡ 0 (mod 2): degree 4 (V22, k = 6) -/

def s2x : Equiv.Perm (Fin 4) := (List.formPerm [2, 3])⁻¹
def s2y : Equiv.Perm (Fin 4) := (List.formPerm [0, 1, 2])⁻¹

theorem recpair_sep_mod2 (k : ℕ) (hk : k % 2 = 0) (g : F2) :
    g * ak k * g⁻¹ * (bk k)⁻¹ ∉ Subgroup.normalClosure ({Wk k} : Set F2) ∧
      g * ak k * g⁻¹ * bk k ∉ Subgroup.normalClosure ({Wk k} : Set F2) := by
  have hx : s2x ^ 2 = 1 := by decide
  have h1 : s2x ^ (k + 1) = s2x := by
    rw [pow_mod_of_pow_eq_one s2x 2 hx, show (k + 1) % 2 = 1 by omega, pow_one]
  have h0 : s2x ^ k = 1 := by
    rw [pow_mod_of_pow_eq_one s2x 2 hx, hk, pow_zero]
  apply sep_of_pow (rhoOf s2x s2y) _ _ _ _ 2 _ g
  · rw [rho_W, h1]; decide
  · right; rw [rho_a, rho_b, h1, h0]; decide

/-! ### k ≡ 1 (mod 4): degree 5 (V20b, k = 5) -/

def s4x : Equiv.Perm (Fin 5) := (List.formPerm [1, 3, 2, 4])⁻¹
def s4y : Equiv.Perm (Fin 5) := (List.formPerm [0, 1, 2])⁻¹

set_option maxRecDepth 100000 in
theorem recpair_sep_mod4 (k : ℕ) (hk : k % 4 = 1) (g : F2) :
    g * ak k * g⁻¹ * (bk k)⁻¹ ∉ Subgroup.normalClosure ({Wk k} : Set F2) ∧
      g * ak k * g⁻¹ * bk k ∉ Subgroup.normalClosure ({Wk k} : Set F2) := by
  have hx : s4x ^ 4 = 1 := by decide
  have h1 : s4x ^ (k + 1) = s4x ^ 2 := by
    rw [pow_mod_of_pow_eq_one s4x 4 hx, show (k + 1) % 4 = 2 by omega]
  have h0 : s4x ^ k = s4x := by
    rw [pow_mod_of_pow_eq_one s4x 4 hx, hk, pow_one]
  apply sep_of_pow (rhoOf s4x s4y) _ _ _ _ 4 _ g
  · rw [rho_W, h1]; exact Equiv.ext (fun i => by fin_cases i <;> rfl)
  · left; rw [rho_a, rho_b, h1, h0]
    constructor
    · exact Equiv.ext (fun i => by fin_cases i <;> rfl)
    · intro h
      have h3 := congrArg (fun f : Equiv.Perm (Fin 5) => f 1) h
      revert h3
      decide

/-! ### k ≡ 3 (mod 8): degree 9 (F₃, k = 3) -/

def s8x : Equiv.Perm (Fin 9) := (List.formPerm [1, 3, 7, 6, 2, 5, 8, 4])⁻¹
def s8y : Equiv.Perm (Fin 9) := (List.formPerm [0, 1, 2])⁻¹

set_option maxRecDepth 100000 in
theorem recpair_sep_mod8 (k : ℕ) (hk : k % 8 = 3) (g : F2) :
    g * ak k * g⁻¹ * (bk k)⁻¹ ∉ Subgroup.normalClosure ({Wk k} : Set F2) ∧
      g * ak k * g⁻¹ * bk k ∉ Subgroup.normalClosure ({Wk k} : Set F2) := by
  have hx : s8x ^ 8 = 1 := by decide
  have h1 : s8x ^ (k + 1) = s8x ^ 4 := by
    rw [pow_mod_of_pow_eq_one s8x 8 hx, show (k + 1) % 8 = 4 by omega]
  have h0 : s8x ^ k = s8x ^ 3 := by
    rw [pow_mod_of_pow_eq_one s8x 8 hx, hk]
  apply sep_of_pow (rhoOf s8x s8y) _ _ _ _ 8 _ g
  · rw [rho_W, h1]; exact Equiv.ext (fun i => by fin_cases i <;> rfl)
  · left; rw [rho_a, rho_b, h1, h0]
    constructor
    · exact Equiv.ext (fun i => by fin_cases i <;> rfl)
    · intro h
      have h3 := congrArg (fun f : Equiv.Perm (Fin 9) => f 1) h
      revert h3
      decide


/-! ### Every `k ≥ 1`: one permutation representation of degree `2k+3` (Lemma R)

Points `Option (ZMod (2k+2))`; `x ↦ X` = the shift `i ↦ i+1` (fixing `none`), `y ↦ Y` = the 3-cycle
`none → 0 → k+1 → none`.  With `Z = X^{k+1}` (the shift by `k+1`, an involution commuting with `X`) one has
`Y³ = 1` and `Y Z Y = Z`; these identities alone give `ρ(W_k) = 1`, `ρ(a_k) = Y⁻¹ X Y` and `ρ(b_k) = Y⁻¹ (X Y) Y`.
`X` has order `2k+2`, while `(X Y)^{2k+2}` moves `none` (the cycle of `none` under `X Y` has length `k+2`). -/

section General

/-- the points `none, some 0, …, some (2k+1)` -/
abbrev Pt (k : ℕ) := Option (ZMod (2 * k + 2))

/-- `X`: the shift by `1` on `ℤ/(2k+2)`, fixing `none` -/
def Xg (k : ℕ) : Equiv.Perm (Pt k) := Equiv.optionCongr (Equiv.addRight 1)
/-- `Z`: the shift by `k+1` -/
def Zg (k : ℕ) : Equiv.Perm (Pt k) :=
  Equiv.optionCongr (Equiv.addRight ((k + 1 : ℕ) : ZMod (2 * k + 2)))
/-- `Y`: the 3-cycle `none → some 0 → some (k+1) → none` -/
def Yg (k : ℕ) : Equiv.Perm (Pt k) :=
  Equiv.swap none (some ((k + 1 : ℕ) : ZMod (2 * k + 2))) * Equiv.swap none (some 0)

theorem cast_inj (k a b : ℕ) (ha : a < 2 * k + 2) (hb : b < 2 * k + 2) :
    ((a : ZMod (2 * k + 2)) = (b : ZMod (2 * k + 2))) ↔ a = b := by
  rw [ZMod.natCast_eq_natCast_iff', Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb]

theorem cast_self (k : ℕ) : ((2 * k + 2 : ℕ) : ZMod (2 * k + 2)) = 0 := ZMod.natCast_self _

theorem e_ne_zero (k : ℕ) : ((k + 1 : ℕ) : ZMod (2 * k + 2)) ≠ 0 := by
  intro h
  rw [← Nat.cast_zero, cast_inj k _ _ (by omega) (by omega)] at h
  omega

theorem Xg_none (k : ℕ) : Xg k none = none := rfl
theorem Xg_some (k : ℕ) (i : ZMod (2 * k + 2)) : Xg k (some i) = some (i + 1) := rfl
theorem Zg_none (k : ℕ) : Zg k none = none := rfl
theorem Zg_some (k : ℕ) (i : ZMod (2 * k + 2)) :
    Zg k (some i) = some (i + ((k + 1 : ℕ) : ZMod (2 * k + 2))) := rfl

theorem Yg_none (k : ℕ) : Yg k none = some 0 := by
  have h : (some (0 : ZMod (2 * k + 2)) : Pt k) ≠ some ((k + 1 : ℕ) : ZMod (2 * k + 2)) := by
    intro h; exact e_ne_zero k (Option.some_injective _ h).symm
  simp only [Yg, Equiv.Perm.mul_apply, Equiv.swap_apply_left]
  exact Equiv.swap_apply_of_ne_of_ne (by simp) h

theorem Yg_zero (k : ℕ) : Yg k (some 0) = some ((k + 1 : ℕ) : ZMod (2 * k + 2)) := by
  simp only [Yg, Equiv.Perm.mul_apply, Equiv.swap_apply_right, Equiv.swap_apply_left]

theorem Yg_e (k : ℕ) : Yg k (some ((k + 1 : ℕ) : ZMod (2 * k + 2))) = none := by
  have h : (some ((k + 1 : ℕ) : ZMod (2 * k + 2)) : Pt k) ≠ some 0 := by
    intro h; exact e_ne_zero k (Option.some_injective _ h)
  simp only [Yg, Equiv.Perm.mul_apply]
  rw [Equiv.swap_apply_of_ne_of_ne (by simp) h, Equiv.swap_apply_right]

theorem Yg_other (k : ℕ) (i : ZMod (2 * k + 2)) (h0 : i ≠ 0) (he : i ≠ ((k + 1 : ℕ) : ZMod (2 * k + 2))) :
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

theorem Xg_pow_some (k n : ℕ) (i : ZMod (2 * k + 2)) : (Xg k ^ n) (some i) = some (i + n) := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ', Equiv.Perm.mul_apply, ih, Xg_some]; push_cast; ring_nf

theorem Xg_pow_e (k : ℕ) : Xg k ^ (k + 1) = Zg k := by
  ext p : 1
  cases p with
  | none => rw [Xg_pow_none]; rfl
  | some i => rw [Xg_pow_some, Zg_some]

theorem Xg_pow_d (k : ℕ) : Xg k ^ (2 * k + 2) = 1 := by
  ext p : 1
  cases p with
  | none => rw [Xg_pow_none]; rfl
  | some i => rw [Xg_pow_some, cast_self, add_zero]; rfl

theorem Zg_sq (k : ℕ) : Zg k * Zg k = 1 := by
  ext p : 1
  cases p with
  | none => rfl
  | some i =>
    rw [Equiv.Perm.mul_apply, Zg_some, Zg_some, Equiv.Perm.one_apply, add_assoc]
    congr 1
    have : ((k + 1 : ℕ) : ZMod (2 * k + 2)) + ((k + 1 : ℕ) : ZMod (2 * k + 2)) =
        ((2 * k + 2 : ℕ) : ZMod (2 * k + 2)) := by push_cast; ring
    rw [this, cast_self, add_zero]

theorem XZ_comm (k : ℕ) : Xg k * Zg k = Zg k * Xg k := by
  ext p : 1
  cases p with
  | none => rfl
  | some i =>
    simp only [Equiv.Perm.mul_apply, Zg_some, Xg_some]
    congr 1; ring

theorem Yg_cube (k : ℕ) : Yg k * Yg k * Yg k = 1 := by
  ext p : 1
  rw [Equiv.Perm.mul_apply, Equiv.Perm.mul_apply, Equiv.Perm.one_apply]
  cases p with
  | none => rw [Yg_none, Yg_zero, Yg_e]
  | some i =>
    by_cases h0 : i = 0
    · subst h0; rw [Yg_zero, Yg_e, Yg_none]
    · by_cases he : i = ((k + 1 : ℕ) : ZMod (2 * k + 2))
      · subst he; rw [Yg_e, Yg_none, Yg_zero]
      · rw [Yg_other k i h0 he, Yg_other k i h0 he, Yg_other k i h0 he]

theorem YZY (k : ℕ) : Yg k * Zg k * Yg k = Zg k := by
  have hee : ((k + 1 : ℕ) : ZMod (2 * k + 2)) + ((k + 1 : ℕ) : ZMod (2 * k + 2)) = 0 := by
    have : ((k + 1 : ℕ) : ZMod (2 * k + 2)) + ((k + 1 : ℕ) : ZMod (2 * k + 2)) =
        ((2 * k + 2 : ℕ) : ZMod (2 * k + 2)) := by push_cast; ring
    rw [this, cast_self]
  ext p : 1
  rw [Equiv.Perm.mul_apply, Equiv.Perm.mul_apply]
  cases p with
  | none => rw [Yg_none, Zg_some, zero_add, Yg_e]; rfl
  | some i =>
    by_cases h0 : i = 0
    · subst h0; rw [Yg_zero, Zg_some, hee, Yg_zero, Zg_some, zero_add]
    · by_cases he : i = ((k + 1 : ℕ) : ZMod (2 * k + 2))
      · subst he; rw [Yg_e, Zg_none, Yg_none, Zg_some, hee]
      · have h1 : i + ((k + 1 : ℕ) : ZMod (2 * k + 2)) ≠ 0 := by
          intro h; apply he
          calc i = i + ((k + 1 : ℕ) : ZMod (2 * k + 2)) + ((k + 1 : ℕ) : ZMod (2 * k + 2)) := by
                rw [add_assoc, hee, add_zero]
            _ = ((k + 1 : ℕ) : ZMod (2 * k + 2)) := by rw [h, zero_add]
        have h2 : i + ((k + 1 : ℕ) : ZMod (2 * k + 2)) ≠ ((k + 1 : ℕ) : ZMod (2 * k + 2)) := by
          intro h; apply h0
          calc i = i + ((k + 1 : ℕ) : ZMod (2 * k + 2)) - ((k + 1 : ℕ) : ZMod (2 * k + 2)) := by ring
            _ = 0 := by rw [h, sub_self]
        rw [Yg_other k i h0 he, Zg_some, Yg_other k _ h1 h2]

/-- the orbit of `none` under `X Y`: `none → 1 → 2 → ⋯ → k+1 → none` -/
theorem XY_pow_none (k j : ℕ) (h1 : 1 ≤ j) (h2 : j ≤ k + 1) :
    ((Xg k * Yg k) ^ j) none = some (j : ZMod (2 * k + 2)) := by
  induction j, h1 using Nat.le_induction with
  | base => rw [pow_one, Equiv.Perm.mul_apply, Yg_none, Xg_some, zero_add, Nat.cast_one]
  | succ j hj ih =>
    rw [pow_succ', Equiv.Perm.mul_apply, ih (by omega), Equiv.Perm.mul_apply]
    have hj0 : (j : ZMod (2 * k + 2)) ≠ 0 := by
      rw [← Nat.cast_zero, Ne, cast_inj k _ _ (by omega) (by omega)]; omega
    have hje : (j : ZMod (2 * k + 2)) ≠ ((k + 1 : ℕ) : ZMod (2 * k + 2)) := by
      rw [Ne, cast_inj k _ _ (by omega) (by omega)]; omega
    rw [Yg_other k _ hj0 hje, Xg_some, Nat.cast_succ]

theorem XY_pow_d_ne (k : ℕ) (hk : 1 ≤ k) : (Xg k * Yg k) ^ (2 * k + 2) ≠ 1 := by
  intro h
  have hk2 : ((Xg k * Yg k) ^ (k + 2)) none = none := by
    rw [pow_succ', Equiv.Perm.mul_apply, XY_pow_none k (k + 1) (by omega) le_rfl,
      Equiv.Perm.mul_apply, Yg_e, Xg_none]
  have e : k + (k + 2) = 2 * k + 2 := by ring
  have hsplit : (Xg k * Yg k) ^ (2 * k + 2) = (Xg k * Yg k) ^ k * (Xg k * Yg k) ^ (k + 2) := by
    rw [← pow_add, e]
  have h3 : ((Xg k * Yg k) ^ (2 * k + 2)) none = some (k : ZMod (2 * k + 2)) := by
    rw [hsplit, Equiv.Perm.mul_apply, hk2, XY_pow_none k k hk (by omega)]
  rw [h, Equiv.Perm.one_apply] at h3
  exact Option.some_ne_none _ h3.symm

/-- **Lemma R (recurring pair), every `k ≥ 1`.**  In `G_{W_k} = ⟨x, y ∣ x^{k+1} y x y x^{-k-1} y x^{-1} y^{-2}⟩` the torus
partner `a_k = x^{k+1} y x^{-k} y` is conjugate to neither `b_k = x^{k+1} y x^{-k} y^{-4}` nor `b_k⁻¹`. -/
theorem recpair_sep_all (k : ℕ) (hk : 1 ≤ k) (g : F2) :
    g * ak k * g⁻¹ * (bk k)⁻¹ ∉ Subgroup.normalClosure ({Wk k} : Set F2) ∧
      g * ak k * g⁻¹ * bk k ∉ Subgroup.normalClosure ({Wk k} : Set F2) := by
  have hXk := Xg_pow_e k
  have hZZ := Zg_sq k
  have hY3 := Yg_cube k
  have hYZY := YZY k
  have hXZ := XZ_comm k
  have hXd := Xg_pow_d k
  set X := Xg k
  set Y := Yg k
  set Z := Zg k
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  have hYinv : Y⁻¹ = Y * Y := inv_eq_of_mul_eq_one_right (by rw [← mul_assoc]; exact hY3)
  have hY2inv : (Y ^ 2)⁻¹ = Y := by
    rw [pow_two]; exact inv_eq_of_mul_eq_one_right hY3
  have hY4inv : (Y ^ 4)⁻¹ = Y⁻¹ := by
    congr 1
    calc Y ^ 4 = Y * Y * Y * Y := by rw [pow_succ, pow_succ, pow_succ, pow_one]
      _ = Y := by rw [hY3, one_mul]
  have hXkinv : (X ^ k)⁻¹ = X * Z := by
    have h1 : X ^ k = Z * X⁻¹ := by
      rw [← hXk, pow_succ]; group
    rw [h1, mul_inv_rev, inv_inv, hZinv]
  have hZYZ : Z * Y * Z = Y⁻¹ := by
    calc Z * Y * Z = Y⁻¹ * (Y * Z * Y) * Z := by group
      _ = Y⁻¹ := by rw [hYZY, mul_assoc, hZZ, mul_one]
  have hW : rhoOf X Y (Wk k) = 1 := by
    rw [rho_W, hXk, hZinv, hY2inv]
    calc Z * Y * X * Y * Z * Y * X⁻¹ * Y = Z * Y * X * (Y * Z * Y) * X⁻¹ * Y := by group
      _ = Z * Y * (X * Z) * X⁻¹ * Y := by rw [hYZY]; group
      _ = Z * Y * (Z * X) * X⁻¹ * Y := by rw [hXZ]
      _ = Z * (Y * Z * Y) := by group
      _ = 1 := by rw [hYZY, hZZ]
  have ha : rhoOf X Y (ak k) = Y⁻¹ * X * Y⁻¹⁻¹ := by
    rw [rho_a, hXk, hXkinv, inv_inv]
    calc Z * Y * (X * Z) * Y = Z * Y * (Z * X) * Y := by rw [hXZ]
      _ = (Z * Y * Z) * X * Y := by group
      _ = Y⁻¹ * X * Y := by rw [hZYZ]
  have hb : rhoOf X Y (bk k) = Y⁻¹ * (X * Y) * Y⁻¹⁻¹ := by
    rw [rho_b, hXk, hXkinv, hY4inv, inv_inv]
    calc Z * Y * (X * Z) * Y⁻¹ = Z * Y * (Z * X) * Y⁻¹ := by rw [hXZ]
      _ = (Z * Y * Z) * X * Y⁻¹ := by group
      _ = Y⁻¹ * X * Y⁻¹ := by rw [hZYZ]
      _ = Y⁻¹ * X * (Y * Y) := by rw [← hYinv]
      _ = Y⁻¹ * (X * Y) * Y := by group
  apply sep_of_pow (rhoOf X Y) _ _ _ hW (2 * k + 2) _ g
  left
  constructor
  · rw [ha, conj_pow, hXd, mul_one, mul_inv_cancel]
  · rw [hb, conj_pow]
    intro h
    apply XY_pow_d_ne k hk
    have : (X * Y) ^ (2 * k + 2) = Y * (Y⁻¹ * (X * Y) ^ (2 * k + 2) * Y⁻¹⁻¹) * Y⁻¹ := by group
    rw [this, h, mul_one, mul_inv_cancel]

/-- **Lemma R, general form.**  The representation of `recpair_sep_all` separates `a_k` from `b_k^{±1}` modulo ANY
relator `W` that it kills (so for every `W` in the kernel of `rhoOf (Xg k) (Yg k)`, not only `W_k`). -/
theorem recpair_sep_of_kill (k : ℕ) (hk : 1 ≤ k) (W : F2) (hW : rhoOf (Xg k) (Yg k) W = 1) (g : F2) :
    g * ak k * g⁻¹ * (bk k)⁻¹ ∉ Subgroup.normalClosure ({W} : Set F2) ∧
      g * ak k * g⁻¹ * bk k ∉ Subgroup.normalClosure ({W} : Set F2) := by
  have hXk := Xg_pow_e k
  have hZZ := Zg_sq k
  have hY3 := Yg_cube k
  have hYZY := YZY k
  have hXZ := XZ_comm k
  have hXd := Xg_pow_d k
  set X := Xg k
  set Y := Yg k
  set Z := Zg k
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  have hYinv : Y⁻¹ = Y * Y := inv_eq_of_mul_eq_one_right (by rw [← mul_assoc]; exact hY3)
  have hY4inv : (Y ^ 4)⁻¹ = Y⁻¹ := by
    congr 1
    calc Y ^ 4 = Y * Y * Y * Y := by rw [pow_succ, pow_succ, pow_succ, pow_one]
      _ = Y := by rw [hY3, one_mul]
  have hXkinv : (X ^ k)⁻¹ = X * Z := by
    have h1 : X ^ k = Z * X⁻¹ := by
      rw [← hXk, pow_succ]; group
    rw [h1, mul_inv_rev, inv_inv, hZinv]
  have hZYZ : Z * Y * Z = Y⁻¹ := by
    calc Z * Y * Z = Y⁻¹ * (Y * Z * Y) * Z := by group
      _ = Y⁻¹ := by rw [hYZY, mul_assoc, hZZ, mul_one]
  have ha : rhoOf X Y (ak k) = Y⁻¹ * X * Y⁻¹⁻¹ := by
    rw [rho_a, hXk, hXkinv, inv_inv]
    calc Z * Y * (X * Z) * Y = Z * Y * (Z * X) * Y := by rw [hXZ]
      _ = (Z * Y * Z) * X * Y := by group
      _ = Y⁻¹ * X * Y := by rw [hZYZ]
  have hb : rhoOf X Y (bk k) = Y⁻¹ * (X * Y) * Y⁻¹⁻¹ := by
    rw [rho_b, hXk, hXkinv, hY4inv, inv_inv]
    calc Z * Y * (X * Z) * Y⁻¹ = Z * Y * (Z * X) * Y⁻¹ := by rw [hXZ]
      _ = (Z * Y * Z) * X * Y⁻¹ := by group
      _ = Y⁻¹ * X * Y⁻¹ := by rw [hZYZ]
      _ = Y⁻¹ * X * (Y * Y) := by rw [← hYinv]
      _ = Y⁻¹ * (X * Y) * Y := by group
  apply sep_of_pow (rhoOf X Y) _ _ _ hW (2 * k + 2) _ g
  left
  constructor
  · rw [ha, conj_pow, hXd, mul_one, mul_inv_cancel]
  · rw [hb, conj_pow]
    intro h
    apply XY_pow_d_ne k hk
    have : (X * Y) ^ (2 * k + 2) = Y * (Y⁻¹ * (X * Y) ^ (2 * k + 2) * Y⁻¹⁻¹) * Y⁻¹ := by group
    rw [this, h, mul_one, mul_inv_cancel]

/-- The second relator shape met with the same pair: `W'_k = x^{k+1} y² x^{-k} y^{-3} x^{-1} y²`
(F₃ case f3_famopen_25 is `k = 3`). -/
def W2k (k : ℕ) : F2 := gx ^ (k + 1) * gy ^ 2 * (gx ^ k)⁻¹ * (gy ^ 3)⁻¹ * gx⁻¹ * gy ^ 2

theorem rho_W2 (k : ℕ) : rhoOf (Xg k) (Yg k) (W2k k) = 1 := by
  have hXk := Xg_pow_e k
  have hZZ := Zg_sq k
  have hY3 := Yg_cube k
  have hYZY := YZY k
  have hXZ := XZ_comm k
  set X := Xg k
  set Y := Yg k
  set Z := Zg k
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  have hXkinv : (X ^ k)⁻¹ = X * Z := by
    have h1 : X ^ k = Z * X⁻¹ := by
      rw [← hXk, pow_succ]; group
    rw [h1, mul_inv_rev, inv_inv, hZinv]
  have hY3' : (Y ^ 3)⁻¹ = 1 := by
    rw [show Y ^ 3 = Y * Y * Y by rw [pow_succ, pow_succ, pow_one], hY3, inv_one]
  have hY2 : Y ^ 2 = Y⁻¹ := by
    rw [pow_two]; exact (inv_eq_of_mul_eq_one_right (by rw [← mul_assoc]; exact hY3)).symm
  have hZYZ : Z * Y * Z = Y⁻¹ := by
    calc Z * Y * Z = Y⁻¹ * (Y * Z * Y) * Z := by group
      _ = Y⁻¹ := by rw [hYZY, mul_assoc, hZZ, mul_one]
  have hZYiZ : Z * Y⁻¹ * Z = Y := by
    calc Z * Y⁻¹ * Z = Z * (Z * Y * Z) * Z := by rw [hZYZ]
      _ = (Z * Z) * Y * (Z * Z) := by group
      _ = Y := by rw [hZZ, one_mul, mul_one]
  simp only [W2k, map_mul, map_inv, map_pow, rhoOf_x, rhoOf_y]
  rw [hXk, hXkinv, hY3', hY2]
  calc Z * Y⁻¹ * (X * Z) * 1 * X⁻¹ * Y⁻¹ = Z * Y⁻¹ * (Z * X) * X⁻¹ * Y⁻¹ := by rw [hXZ, mul_one]
    _ = (Z * Y⁻¹ * Z) * Y⁻¹ := by group
    _ = 1 := by rw [hZYiZ, mul_inv_cancel]

/-- Lemma R for the second shape: in `⟨x, y | W'_k⟩`, `a_k` is conjugate to neither `b_k` nor `b_k⁻¹` (every `k ≥ 1`). -/
theorem recpair_sep_all2 (k : ℕ) (hk : 1 ≤ k) (g : F2) :
    g * ak k * g⁻¹ * (bk k)⁻¹ ∉ Subgroup.normalClosure ({W2k k} : Set F2) ∧
      g * ak k * g⁻¹ * bk k ∉ Subgroup.normalClosure ({W2k k} : Set F2) :=
  recpair_sep_of_kill k hk (W2k k) (rho_W2 k) g

/-- **Lemma R′ (hub partner against every "shift-like" partner).**  Modulo any relator `W` killed by `ρ_k`, the hub
partner `b_k` is conjugate to neither `u` nor `u⁻¹` for EVERY `u` with `ρ_k(u)^{2k+2} = 1` (`ρ_k(b_k)` is conjugate to
`XY`, of cycle type `(k+2, k+1)`, so `ρ_k(b_k)^{2k+2} ≠ 1`). -/
theorem hubpartner_sep (k : ℕ) (hk : 1 ≤ k) (W u : F2) (hW : rhoOf (Xg k) (Yg k) W = 1)
    (hu : (rhoOf (Xg k) (Yg k) u) ^ (2 * k + 2) = 1) (g : F2) :
    g * u * g⁻¹ * (bk k)⁻¹ ∉ Subgroup.normalClosure ({W} : Set F2) ∧
      g * u * g⁻¹ * bk k ∉ Subgroup.normalClosure ({W} : Set F2) := by
  have hXk := Xg_pow_e k
  have hZZ := Zg_sq k
  have hY3 := Yg_cube k
  have hYZY := YZY k
  have hXZ := XZ_comm k
  set X := Xg k
  set Y := Yg k
  set Z := Zg k
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  have hYinv : Y⁻¹ = Y * Y := inv_eq_of_mul_eq_one_right (by rw [← mul_assoc]; exact hY3)
  have hY4inv : (Y ^ 4)⁻¹ = Y⁻¹ := by
    congr 1
    calc Y ^ 4 = Y * Y * Y * Y := by rw [pow_succ, pow_succ, pow_succ, pow_one]
      _ = Y := by rw [hY3, one_mul]
  have hXkinv : (X ^ k)⁻¹ = X * Z := by
    have h1 : X ^ k = Z * X⁻¹ := by
      rw [← hXk, pow_succ]; group
    rw [h1, mul_inv_rev, inv_inv, hZinv]
  have hZYZ : Z * Y * Z = Y⁻¹ := by
    calc Z * Y * Z = Y⁻¹ * (Y * Z * Y) * Z := by group
      _ = Y⁻¹ := by rw [hYZY, mul_assoc, hZZ, mul_one]
  have hb : rhoOf X Y (bk k) = Y⁻¹ * (X * Y) * Y⁻¹⁻¹ := by
    rw [rho_b, hXk, hXkinv, hY4inv, inv_inv]
    calc Z * Y * (X * Z) * Y⁻¹ = Z * Y * (Z * X) * Y⁻¹ := by rw [hXZ]
      _ = (Z * Y * Z) * X * Y⁻¹ := by group
      _ = Y⁻¹ * X * Y⁻¹ := by rw [hZYZ]
      _ = Y⁻¹ * X * (Y * Y) := by rw [← hYinv]
      _ = Y⁻¹ * (X * Y) * Y := by group
  apply sep_of_pow (rhoOf X Y) _ _ _ hW (2 * k + 2) _ g
  left
  constructor
  · exact hu
  · rw [hb, conj_pow]
    intro h
    apply XY_pow_d_ne k hk
    have : (X * Y) ^ (2 * k + 2) = Y * (Y⁻¹ * (X * Y) ^ (2 * k + 2) * Y⁻¹⁻¹) * Y⁻¹ := by group
    rw [this, h, mul_one, mul_inv_cancel]

/-- Partner shape met on `W_k` (V22 k = 6, V20b k = 5): `c_k = x^{k+1} y x^{-k-1} y x^{-1} y^{-3}`, with
`ρ_k(c_k) = X⁻¹`. -/
def ck (k : ℕ) : F2 := gx ^ (k + 1) * gy * (gx ^ (k + 1))⁻¹ * gy * gx⁻¹ * (gy ^ 3)⁻¹

/-- Partner shape met on `W'_k` (V22 k = 6, V20b k = 5): `d_k = x^k y x^{-k} y^{-3} x^{-1} y`, with `ρ_k(d_k) = X^{2k+1}`. -/
def dk (k : ℕ) : F2 := gx ^ k * gy * (gx ^ k)⁻¹ * (gy ^ 3)⁻¹ * gx⁻¹ * gy

theorem rho_ck (k : ℕ) : rhoOf (Xg k) (Yg k) (ck k) = (Xg k)⁻¹ := by
  have hXk := Xg_pow_e k
  have hZZ := Zg_sq k
  have hY3 := Yg_cube k
  have hYZY := YZY k
  set X := Xg k
  set Y := Yg k
  set Z := Zg k
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  have hY3' : (Y ^ 3)⁻¹ = 1 := by
    rw [show Y ^ 3 = Y * Y * Y by rw [pow_succ, pow_succ, pow_one], hY3, inv_one]
  have hZYZ : Z * Y * Z = Y⁻¹ := by
    calc Z * Y * Z = Y⁻¹ * (Y * Z * Y) * Z := by group
      _ = Y⁻¹ := by rw [hYZY, mul_assoc, hZZ, mul_one]
  simp only [ck, map_mul, map_inv, map_pow, rhoOf_x, rhoOf_y]
  rw [hXk, hZinv, hY3']
  calc Z * Y * Z * Y * X⁻¹ * 1 = (Z * Y * Z) * Y * X⁻¹ := by group
    _ = X⁻¹ := by rw [hZYZ]; group

theorem rho_dk (k : ℕ) : rhoOf (Xg k) (Yg k) (dk k) = Xg k ^ (2 * k + 1) := by
  have hXk := Xg_pow_e k
  have hZZ := Zg_sq k
  have hY3 := Yg_cube k
  have hYZY := YZY k
  have hXZ := XZ_comm k
  set X := Xg k
  set Y := Yg k
  set Z := Zg k
  have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
  have hXkinv : (X ^ k)⁻¹ = X * Z := by
    have h1 : X ^ k = Z * X⁻¹ := by
      rw [← hXk, pow_succ]; group
    rw [h1, mul_inv_rev, inv_inv, hZinv]
  have hY3' : (Y ^ 3)⁻¹ = 1 := by
    rw [show Y ^ 3 = Y * Y * Y by rw [pow_succ, pow_succ, pow_one], hY3, inv_one]
  simp only [dk, map_mul, map_inv, map_pow, rhoOf_x, rhoOf_y]
  rw [hXkinv, hY3']
  have e : 2 * k + 1 = k + (k + 1) := by ring
  calc X ^ k * Y * (X * Z) * 1 * X⁻¹ * Y = X ^ k * Y * (Z * X) * X⁻¹ * Y := by rw [hXZ, mul_one]
    _ = X ^ k * (Y * Z * Y) := by group
    _ = X ^ k * Z := by rw [hYZY]
    _ = X ^ (2 * k + 1) := by rw [e, pow_add, hXk]

/-- In `⟨x, y | W_k⟩`, `c_k = x^{k+1} y x^{-k-1} y x^{-1} y^{-3}` is conjugate to neither `b_k` nor `b_k⁻¹` (every `k ≥ 1`). -/
theorem recpair_sep_ck (k : ℕ) (hk : 1 ≤ k) (g : F2) :
    g * ck k * g⁻¹ * (bk k)⁻¹ ∉ Subgroup.normalClosure ({Wk k} : Set F2) ∧
      g * ck k * g⁻¹ * bk k ∉ Subgroup.normalClosure ({Wk k} : Set F2) := by
  refine hubpartner_sep k hk (Wk k) (ck k) ?_ ?_ g
  · -- ρ(W_k) = 1 is part of `recpair_sep_all`'s proof; recomputed here
    have hXk := Xg_pow_e k
    have hZZ := Zg_sq k
    have hY3 := Yg_cube k
    have hYZY := YZY k
    have hXZ := XZ_comm k
    set X := Xg k
    set Y := Yg k
    set Z := Zg k
    have hZinv : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right hZZ
    have hY2inv : (Y ^ 2)⁻¹ = Y := by
      rw [pow_two]; exact inv_eq_of_mul_eq_one_right hY3
    rw [rho_W, hXk, hZinv, hY2inv]
    calc Z * Y * X * Y * Z * Y * X⁻¹ * Y = Z * Y * X * (Y * Z * Y) * X⁻¹ * Y := by group
      _ = Z * Y * (X * Z) * X⁻¹ * Y := by rw [hYZY]; group
      _ = Z * Y * (Z * X) * X⁻¹ * Y := by rw [hXZ]
      _ = Z * (Y * Z * Y) := by group
      _ = 1 := by rw [hYZY, hZZ]
  · rw [rho_ck, inv_pow, Xg_pow_d, inv_one]

/-- In `⟨x, y | W'_k⟩`, `d_k = x^k y x^{-k} y^{-3} x^{-1} y` is conjugate to neither `b_k` nor `b_k⁻¹` (every `k ≥ 1`). -/
theorem recpair_sep_dk (k : ℕ) (hk : 1 ≤ k) (g : F2) :
    g * dk k * g⁻¹ * (bk k)⁻¹ ∉ Subgroup.normalClosure ({W2k k} : Set F2) ∧
      g * dk k * g⁻¹ * bk k ∉ Subgroup.normalClosure ({W2k k} : Set F2) := by
  refine hubpartner_sep k hk (W2k k) (dk k) (rho_W2 k) ?_ g
  rw [rho_dk, ← pow_mul, show (2 * k + 1) * (2 * k + 2) = (2 * k + 2) * (2 * k + 1) from Nat.mul_comm _ _, pow_mul,
    Xg_pow_d, one_pow]

end General

end ACResearch.Round36.FThreeRecPair

#print axioms ACResearch.Round36.FThreeRecPair.recpair_sep_mod2
#print axioms ACResearch.Round36.FThreeRecPair.recpair_sep_mod4
#print axioms ACResearch.Round36.FThreeRecPair.recpair_sep_mod8
#print axioms ACResearch.Round36.FThreeRecPair.recpair_sep_all
#print axioms ACResearch.Round36.FThreeRecPair.recpair_sep_of_kill
#print axioms ACResearch.Round36.FThreeRecPair.recpair_sep_all2
#print axioms ACResearch.Round36.FThreeRecPair.hubpartner_sep
#print axioms ACResearch.Round36.FThreeRecPair.recpair_sep_ck
#print axioms ACResearch.Round36.FThreeRecPair.recpair_sep_dk
