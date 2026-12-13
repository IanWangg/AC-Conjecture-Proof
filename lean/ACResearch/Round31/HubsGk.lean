import ACResearch.Round24.Chirality
import Mathlib.Data.Set.Finite.Basic

/-!
# Round 31, track `hubs`: a uniform hub bridge for `G_k^{(j)} = (x^k y⁻¹ x^{1-k} y⁻¹, (x y⁻¹)^j y^{-(j+1)})`

Report: `research/round-31-hubs.md`, Theorem 1.

`G_k = G_k^{(3)} = (x^kYX^{k-1}Y, xYxYxYYYYY)` (types T(2,2k-1)+T(3,4)) and
`H_k = G_k^{(4)} = (x^kYX^{k-1}Y, xYxYxYxYYYYYY)` (types T(2,2k-1)+T(4,5)).  For **all integers** `k, j`:

* `tau_mem_stab k j` : `τ ∈ stab (rG k, sG j)` where `τ : x ↦ x y⁻¹, y ↦ y⁻¹ x y⁻¹` (independent of `k, j`);
* `matOf_tau` : `matOf τ = (1, 1, -1, -2)` (det `-1`, trace `-1`: hyperbolic);
* `stab_matrices_infinite k j` : `{matOf σ | σ ∈ stab (rG k, sG j)}` (that is, `Ŝ(G_k^{(j)})`) is infinite.

The bridge (with `W(a,b) = x^k y^a x^{1-k} y^b`, `p = x y^{-j}`, `q = x y^{1-j}`):
* `θ₀ : x ↦ x y^{-(j+1)}, y ↦ y⁻¹` maps `sG j` to `T₁ = p^{j-1} x y`; in `⟨x,y | T₁⟩` the element `y^{j+1}` is central,
  so `θ₀(rG k) = R := W(1,-j)` there (step A, `central_twist`).
* hub collapse in `⟨x,y | R⟩`: `x^k y x^{-k} = y^j x⁻¹`, so `W(1-j, 1) = T₁` there (step B).
* `ι : x ↦ x⁻¹, y ↦ y⁻¹` maps `(R, W(1-j,1))` to conjugates of `(Q⁻¹, P⁻¹)`, `Q = W(-j,1)`, `P = W(1,1-j)` (step C1).
* hub collapse in `⟨x,y | P⟩`: `x^k y x^{-k} = y^{j-1} x⁻¹`, so `Q = T₂ := q^j x y` there (step C2).
* `σ₂ : x ↦ y^j x⁻¹, y ↦ y^{j-1} x⁻¹` maps `sG j` to `y^j T₂ y^{-j}` (step C3); in `⟨x,y | T₂⟩` the element `y^j`
  is central, so `σ₂(rG k)` is conjugate to `P` there (step C4).
Hence `ι θ₀ (G) ~AC σ₂ (G)`, i.e. `(ι θ₀)⁻¹ σ₂ ∈ stab G`, and `τ = conj(y^{-j}) ∘ (ι θ₀)⁻¹ σ₂`.

No `sorry`, no `native_decide`.  Imports only `Round24/Chirality.lean`.
-/

namespace ACResearch.Round31.HubsGk

open ACResearch.Round24.Chirality

/-! ### Words -/

/-- `x^k y⁻¹ x^{1-k} y⁻¹` (the T(2,2k-1) relator `x^kYX^{k-1}Y`) -/
def rG (k : ℤ) : F2 := gx ^ k * gy⁻¹ * gx ^ (1 - k) * gy⁻¹
/-- `(x y⁻¹)^j y^{-(j+1)}` (the T(j,j+1) relator `(xY)^j Y^{j+1}`) -/
def sG (j : ℤ) : F2 := (gx * gy⁻¹) ^ j * gy ^ (-(j + 1))
/-- the four-syllable words `x^k y^a x^{1-k} y^b` -/
def W (k a b : ℤ) : F2 := gx ^ k * gy ^ a * gx ^ (1 - k) * gy ^ b

def pp (j : ℤ) : F2 := gx * gy ^ (-j)
def qq (j : ℤ) : F2 := gx * gy ^ (1 - j)
/-- `T₁ = p^{j-1} x y` -/
def T1 (j : ℤ) : F2 := pp j ^ (j - 1) * gx * gy
/-- `T₂ = q^j x y` -/
def T2 (j : ℤ) : F2 := qq j ^ j * gx * gy

/-- normal closure of a single relator -/
abbrev NC (r : F2) : Subgroup F2 := Subgroup.normalClosure ({r} : Set F2)

/-! ### Frozen moves in quotient form -/

theorem mk_rel (r : F2) : ((r : F2) : F2 ⧸ NC r) = 1 :=
  (QuotientGroup.eq_one_iff r).mpr (Subgroup.subset_normalClosure rfl)

theorem frozen₂ {r s s' : F2} (g : F2)
    (h : ((s' : F2) : F2 ⧸ NC r) = ((g * s * g⁻¹ : F2) : F2 ⧸ NC r)) : ACEquiv (r, s) (r, s') := by
  have hn : (g * s * g⁻¹)⁻¹ * s' ∈ NC r := QuotientGroup.eq.mp h.symm
  have h1 := (frozen_partner hn s g).1
  rwa [show g * s * g⁻¹ * ((g * s * g⁻¹)⁻¹ * s') = s' by group] at h1

theorem frozen₁ {r r' s : F2} (g : F2)
    (h : ((r' : F2) : F2 ⧸ NC s) = ((g * r * g⁻¹ : F2) : F2 ⧸ NC s)) : ACEquiv (r, s) (r', s) :=
  (swap_equiv r s).trans ((frozen₂ g h).trans (swap_equiv s r'))

/-! ### Central twists -/

theorem ev_zpow (u : F2) (k : ℤ) : ev (u ^ k) = k • ev u := by
  simp only [ev, map_zpow, toAdd_zpow]

theorem twist_hom {G : Type*} [Group G] (A B : F2 →* G) (Z : G) (hZ : ∀ g : G, Commute Z g) (e1 e2 : ℤ)
    (hx : A gx = B gx * Z ^ e1) (hy : A gy = B gy * Z ^ e2) (u : F2) :
    A u = B u * Z ^ (e1 * (ev u).1 + e2 * (ev u).2) := by
  induction u using FreeGroup.induction_on with
  | one => simp [ev_one]
  | of i =>
    rcases Fin.exists_fin_two.mp ⟨i, rfl⟩ with h | h
    · subst h
      have e : (FreeGroup.of (0 : Fin 2) : F2) = gx := rfl
      rw [e, ev_x, hx]; simp
    · subst h
      have e : (FreeGroup.of (1 : Fin 2) : F2) = gy := rfl
      rw [e, ev_y, hy]; simp
  | inv_of i hi =>
    rw [map_inv, map_inv, hi, ev_inv, mul_inv_rev, ← zpow_neg, ((hZ _).zpow_left _).eq]
    congr 2
    simp only [Prod.fst_neg, Prod.snd_neg]
    ring
  | mul u v hu hv =>
    rw [map_mul, map_mul, hu, hv, ev_mul, mul_assoc (B u), ← mul_assoc (Z ^ _) (B v),
      ((hZ _).zpow_left _).eq, mul_assoc (B v), ← zpow_add, ← mul_assoc]
    congr 2
    simp only [Prod.fst_add, Prod.snd_add]
    ring

/-- if `Z` commutes with the images of `x` and `y`, it is central in the quotient -/
theorem central_of_gens (N : Subgroup F2) [N.Normal] (Z : F2 ⧸ N)
    (hx : Commute Z ((gx : F2) : F2 ⧸ N)) (hy : Commute Z ((gy : F2) : F2 ⧸ N)) :
    ∀ g : F2 ⧸ N, Commute Z g := by
  intro g
  induction g using QuotientGroup.induction_on with
  | H u =>
    induction u using FreeGroup.induction_on with
    | one => exact Commute.one_right Z
    | of i =>
      rcases Fin.exists_fin_two.mp ⟨i, rfl⟩ with h | h
      · subst h; exact hx
      · subst h; exact hy
    | inv_of i hi => rw [QuotientGroup.mk_inv]; exact hi.inv_right
    | mul u v hu hv => rw [QuotientGroup.mk_mul]; exact hu.mul_right hv

/-- `P^j (P^{j-1})⁻¹ = P` -/
theorem zpow_mul_inv_pred (P : F2) (j : ℤ) : P ^ j * (P ^ (j - 1))⁻¹ = P := by
  rw [← zpow_neg, ← zpow_add, show j + -(j - 1) = 1 by ring, zpow_one]

/-- `P^j = P^{j-1} P` -/
theorem zpow_eq_pred_mul (P : F2) (j : ℤ) : P ^ j = P ^ (j - 1) * P := by
  rw [← zpow_add_one, sub_add_cancel]

/-! ### The automorphisms -/

/-- `θ₀ : x ↦ x y^{-(j+1)}, y ↦ y⁻¹` (an involution) -/
def theta0 (j : ℤ) : MulAut F2 :=
  autOf (gx * gy ^ (-(j + 1))) gy⁻¹ (gx * gy ^ (-(j + 1))) gy⁻¹
    (by simp only [map_mul, map_zpow, endo_x, endo_y]; group)
    (by simp only [map_inv, endo_y]; group)
    (by simp only [map_mul, map_zpow, endo_x, endo_y]; group)
    (by simp only [map_inv, endo_y]; group)

/-- `ι : x ↦ x⁻¹, y ↦ y⁻¹` -/
def iota : MulAut F2 :=
  autOf gx⁻¹ gy⁻¹ gx⁻¹ gy⁻¹ (by simp) (by simp) (by simp) (by simp)

/-- `σ₂ : x ↦ y^j x⁻¹, y ↦ y^{j-1} x⁻¹` (inverse `x ↦ y⁻¹ (x y⁻¹)^{j-1}`, `y ↦ x y⁻¹`) -/
def sigma2 (j : ℤ) : MulAut F2 :=
  autOf (gy ^ j * gx⁻¹) (gy ^ (j - 1) * gx⁻¹) (gy⁻¹ * (gx * gy⁻¹) ^ (j - 1)) (gx * gy⁻¹)
    (by
      simp only [map_mul, map_zpow, map_inv, endo_x, endo_y]
      rw [mul_inv_rev, inv_inv, ← mul_assoc, zpow_mul_inv_pred]
      group)
    (by
      simp only [map_mul, map_zpow, map_inv, endo_x, endo_y]
      rw [mul_inv_rev, inv_inv, ← mul_assoc, mul_inv_cancel, one_mul])
    (by
      simp only [map_mul, map_zpow, map_inv, endo_x, endo_y]
      have e : gy ^ j * gx⁻¹ * (gy ^ (j - 1) * gx⁻¹)⁻¹ = gy := by group
      rw [e]; group)
    (by
      simp only [map_mul, map_inv, endo_x, endo_y]
      group)

/-- `α = θ₀ ι = (ι θ₀)⁻¹ : x ↦ y^{j+1} x⁻¹, y ↦ y` (inverse `x ↦ x⁻¹ y^{j+1}`) -/
def alpha (j : ℤ) : MulAut F2 :=
  autOf (gy ^ (j + 1) * gx⁻¹) gy (gx⁻¹ * gy ^ (j + 1)) gy
    (by simp only [map_mul, map_zpow, map_inv, endo_x, endo_y]; group)
    (by simp only [endo_y])
    (by simp only [map_mul, map_zpow, map_inv, endo_x, endo_y]; group)
    (by simp only [endo_y])

/-- `τ : x ↦ x y⁻¹, y ↦ y⁻¹ x y⁻¹` (inverse `x ↦ x² y⁻¹`, `y ↦ x y⁻¹`) -/
def tau : MulAut F2 :=
  autOf (gx * gy⁻¹) (gy⁻¹ * gx * gy⁻¹) (gx * gx * gy⁻¹) (gx * gy⁻¹)
    (by decide) (by decide) (by decide) (by decide)

theorem theta0_x (j : ℤ) : theta0 j gx = gx * gy ^ (-(j + 1)) := by simp [theta0]
theorem theta0_y (j : ℤ) : theta0 j gy = gy⁻¹ := by simp [theta0]
theorem iota_x : iota gx = gx⁻¹ := by simp [iota]
theorem iota_y : iota gy = gy⁻¹ := by simp [iota]
theorem sigma2_x (j : ℤ) : sigma2 j gx = gy ^ j * gx⁻¹ := by simp [sigma2]
theorem sigma2_y (j : ℤ) : sigma2 j gy = gy ^ (j - 1) * gx⁻¹ := by simp [sigma2]
theorem alpha_x (j : ℤ) : alpha j gx = gy ^ (j + 1) * gx⁻¹ := by simp [alpha]
theorem alpha_y (j : ℤ) : alpha j gy = gy := by simp [alpha]

/-! ### Exact identities in `F(x, y)` -/

theorem theta0_sG (j : ℤ) : theta0 j (sG j) = T1 j := by
  simp only [sG, T1, pp, map_mul, map_zpow, map_inv, theta0_x, theta0_y]
  rw [show (gx * gy ^ (-(j + 1)) * gy⁻¹⁻¹) = gx * gy ^ (-j) by group]
  rw [zpow_eq_pred_mul (gx * gy ^ (-j)) j]
  generalize (gx * gy ^ (-j)) ^ (j - 1) = A
  group

theorem sigma2_sG (j : ℤ) : sigma2 j (sG j) = gy ^ j * T2 j * (gy ^ j)⁻¹ := by
  simp only [sG, T2, qq, map_mul, map_zpow, map_inv, sigma2_x, sigma2_y]
  rw [show gy ^ j * gx⁻¹ * (gy ^ (j - 1) * gx⁻¹)⁻¹ = gy by group]
  rw [zpow_neg, ← inv_zpow, show (gy ^ (j - 1) * gx⁻¹)⁻¹ = gx * gy ^ (1 - j) by group, zpow_add_one]
  generalize (gx * gy ^ (1 - j)) ^ j = A
  group

theorem iota_R (k j : ℤ) : iota (W k 1 (-j)) = gx ^ (-k) * (W k (-j) 1)⁻¹ * (gx ^ (-k))⁻¹ := by
  simp only [W, map_mul, map_zpow, iota_x, iota_y]
  group

theorem iota_Wm (k j : ℤ) : iota (W k (1 - j) 1) = gx ^ (-k) * (W k 1 (1 - j))⁻¹ * (gx ^ (-k))⁻¹ := by
  simp only [W, map_mul, map_zpow, iota_x, iota_y]
  group

theorem alpha_iota_theta0 (j : ℤ) (u : F2) : alpha j (iota (theta0 j u)) = u := by
  have h : ((alpha j).toMonoidHom.comp ((iota).toMonoidHom.comp (theta0 j).toMonoidHom)) =
      MonoidHom.id F2 := by
    apply endo_ext
    · simp only [MonoidHom.comp_apply, MulEquiv.coe_toMonoidHom, MonoidHom.id_apply, theta0_x,
        map_mul, map_zpow, iota_x, iota_y, map_inv, alpha_x, alpha_y]
      group
    · simp only [MonoidHom.comp_apply, MulEquiv.coe_toMonoidHom, MonoidHom.id_apply, theta0_y,
        map_inv, iota_y, alpha_y, inv_inv]
  exact DFunLike.congr_fun h u

theorem ev_rG (k : ℤ) : ev (rG k) = (1, -2) := by
  simp only [rG, ev_mul, ev_inv, ev_zpow, ev_x, ev_y]
  ext <;> simp

/-! ### Hub collapse: in `⟨x, y | x^k y x^{1-k} y^c⟩`, `x^k y x^{-k} = y^{-c} x⁻¹` -/

theorem collapse (k a b c : ℤ) :
    ((W k a b : F2) : F2 ⧸ NC (W k 1 c)) = (((gy ^ (-c) * gx⁻¹) ^ a * gx * gy ^ b : F2) : F2 ⧸ NC (W k 1 c)) := by
  have hconj : gx ^ k * gy ^ a * (gx ^ k)⁻¹ = (gx ^ k * gy * (gx ^ k)⁻¹) ^ a := by
    have := map_zpow (MulAut.conj (gx ^ k)) gy a
    simpa only [MulAut.conj_apply] using this
  have hW : W k a b = (gx ^ k * gy * (gx ^ k)⁻¹) ^ a * (gx * gy ^ b) := by
    rw [← hconj, W]; group
  have hc : ((gx ^ k * gy * (gx ^ k)⁻¹ : F2) : F2 ⧸ NC (W k 1 c)) = ((gy ^ (-c) * gx⁻¹ : F2) : F2 ⧸ NC (W k 1 c)) := by
    apply QuotientGroup.eq.mpr
    have : (gx ^ k * gy * (gx ^ k)⁻¹)⁻¹ * (gy ^ (-c) * gx⁻¹) =
        (gx * gy ^ c) * (W k 1 c)⁻¹ * (gx * gy ^ c)⁻¹ := by
      simp only [W]; group
    rw [this]
    exact Subgroup.normalClosure_normal.conj_mem _ (Subgroup.inv_mem _ (Subgroup.subset_normalClosure rfl)) _
  rw [hW, QuotientGroup.mk_mul, QuotientGroup.mk_zpow, hc, ← QuotientGroup.mk_zpow, ← QuotientGroup.mk_mul,
    mul_assoc]

/-- step B: `W(1-j, 1) = T₁` modulo `R = W(1,-j)` -/
theorem stepB (k j : ℤ) : ((W k (1 - j) 1 : F2) : F2 ⧸ NC (W k 1 (-j))) = ((1 * T1 j * 1⁻¹ : F2) : F2 ⧸ NC (W k 1 (-j))) := by
  rw [collapse]
  congr 1
  simp only [T1, pp, neg_neg]
  rw [show (1 : ℤ) - j = -(j - 1) by ring, zpow_neg, ← inv_zpow, show (gy ^ j * gx⁻¹)⁻¹ = gx * gy ^ (-j) by group]
  group

/-- step C2: `Q = W(-j, 1) = T₂` modulo `P = W(1, 1-j)` -/
theorem stepC2 (k j : ℤ) : ((T2 j : F2) : F2 ⧸ NC (W k 1 (1 - j))) = ((1 * W k (-j) 1 * 1⁻¹ : F2) : F2 ⧸ NC (W k 1 (1 - j))) := by
  rw [show (1 : F2) * W k (-j) 1 * 1⁻¹ = W k (-j) 1 by group, collapse]
  congr 1
  simp only [T2, qq]
  rw [zpow_neg, ← inv_zpow, show (gy ^ (-(1 - j)) * gx⁻¹)⁻¹ = gx * gy ^ (1 - j) by group]
  group

/-! ### Step A: `θ₀(rG k) = R` modulo `T₁` -/

/-- `y^{j+1}` is central in `⟨x, y | T₁⟩` -/
theorem Z1_central (j : ℤ) : ∀ g : F2 ⧸ NC (T1 j), Commute (((gy ^ (j + 1) : F2)) : F2 ⧸ NC (T1 j)) g := by
  -- `T₁ = p^j y^{j+1}`, so `y^{j+1} = p^{-j}` in the quotient
  have hT : T1 j = pp j ^ j * gy ^ (j + 1) := by
    simp only [T1, pp]
    rw [zpow_eq_pred_mul (gx * gy ^ (-j)) j]
    generalize (gx * gy ^ (-j)) ^ (j - 1) = A
    group
  have hZ : (((gy ^ (j + 1) : F2)) : F2 ⧸ NC (T1 j)) = ((pp j ^ (-j) : F2) : F2 ⧸ NC (T1 j)) := by
    apply QuotientGroup.eq.mpr
    have : (gy ^ (j + 1))⁻¹ * pp j ^ (-j) = (T1 j)⁻¹ := by
      rw [hT, mul_inv_rev, zpow_neg]
    rw [this]
    exact Subgroup.inv_mem _ (Subgroup.subset_normalClosure rfl)
  apply central_of_gens
  · -- commute with x = p y^j
    have hx : ((gx : F2) : F2 ⧸ NC (T1 j)) = ((pp j : F2) : F2 ⧸ NC (T1 j)) * ((gy ^ j : F2) : F2 ⧸ NC (T1 j)) := by
      rw [← QuotientGroup.mk_mul]; congr 1; simp only [pp]; group
    rw [hx]
    apply Commute.mul_right
    · rw [hZ, QuotientGroup.mk_zpow]; exact Commute.zpow_left (Commute.refl _) _
    · rw [QuotientGroup.mk_zpow, QuotientGroup.mk_zpow]; exact Commute.zpow_zpow_self _ _ _
  · rw [QuotientGroup.mk_zpow]; exact Commute.zpow_left (Commute.refl _) _

/-- `κ : x ↦ x, y ↦ y⁻¹` as an endomorphism -/
def kappa : F2 →* F2 := endo gx gy⁻¹

theorem stepA (k j : ℤ) :
    ((W k 1 (-j) : F2) : F2 ⧸ NC (T1 j)) = ((1 * theta0 j (rG k) * 1⁻¹ : F2) : F2 ⧸ NC (T1 j)) := by
  rw [show (1 : F2) * theta0 j (rG k) * 1⁻¹ = theta0 j (rG k) by group]
  set N := NC (T1 j)
  have htw := twist_hom ((QuotientGroup.mk' N).comp kappa) ((QuotientGroup.mk' N).comp (theta0 j).toMonoidHom)
    (((gy ^ (j + 1) : F2)) : F2 ⧸ N) (Z1_central j) 1 0
    (by
      simp only [MonoidHom.comp_apply, QuotientGroup.mk'_apply, MulEquiv.coe_toMonoidHom, kappa, endo_x,
        theta0_x, zpow_one]
      rw [← QuotientGroup.mk_mul]; congr 1; group)
    (by
      simp only [MonoidHom.comp_apply, QuotientGroup.mk'_apply, MulEquiv.coe_toMonoidHom, kappa, endo_y,
        theta0_y, zpow_zero, mul_one])
    (rG k)
  rw [ev_rG] at htw
  simp only [MonoidHom.comp_apply, QuotientGroup.mk'_apply, MulEquiv.coe_toMonoidHom] at htw
  have hk : kappa (rG k) = W k 1 (-j) * gy ^ (j + 1) := by
    simp only [kappa, rG, W, map_mul, map_zpow, map_inv, endo_x, endo_y]; group
  rw [hk, QuotientGroup.mk_mul] at htw
  norm_num at htw
  exact htw

/-! ### Step C4: `σ₂(rG k)` is conjugate to `P` modulo `σ₂(sG j)` -/

theorem sigma2_sG' (j : ℤ) : sigma2 j (sG j) = gy ^ j * qq j ^ (j + 1) := by
  rw [sigma2_sG]
  simp only [T2, qq]
  rw [zpow_add_one]
  generalize (gx * gy ^ (1 - j)) ^ j = A
  group

/-- `y^j` is central in `⟨x, y | σ₂(sG j)⟩` -/
theorem Z2_central (j : ℤ) :
    ∀ g : F2 ⧸ NC (sigma2 j (sG j)), Commute (((gy ^ j : F2)) : F2 ⧸ NC (sigma2 j (sG j))) g := by
  have hZ : (((gy ^ j : F2)) : F2 ⧸ NC (sigma2 j (sG j))) = ((qq j ^ (-(j + 1)) : F2) : F2 ⧸ NC (sigma2 j (sG j))) := by
    apply QuotientGroup.eq.mpr
    have : (gy ^ j)⁻¹ * qq j ^ (-(j + 1)) = (gy ^ j)⁻¹ * (sigma2 j (sG j))⁻¹ * (gy ^ j)⁻¹⁻¹ := by
      rw [sigma2_sG']; group
    rw [this]
    exact Subgroup.normalClosure_normal.conj_mem _ (Subgroup.inv_mem _ (Subgroup.subset_normalClosure rfl)) _
  apply central_of_gens
  · have hx : ((gx : F2) : F2 ⧸ NC (sigma2 j (sG j))) =
        ((qq j : F2) : F2 ⧸ NC (sigma2 j (sG j))) * ((gy ^ (j - 1) : F2) : F2 ⧸ NC (sigma2 j (sG j))) := by
      rw [← QuotientGroup.mk_mul]; congr 1; simp only [qq]; group
    rw [hx]
    apply Commute.mul_right
    · rw [hZ, QuotientGroup.mk_zpow]; exact Commute.zpow_left (Commute.refl _) _
    · rw [QuotientGroup.mk_zpow, QuotientGroup.mk_zpow]; exact Commute.zpow_zpow_self _ _ _
  · rw [QuotientGroup.mk_zpow]; exact Commute.zpow_left (Commute.refl _) _

/-- `λ : x ↦ x⁻¹, y ↦ y^{j-1} x⁻¹` as an endomorphism -/
def lam (j : ℤ) : F2 →* F2 := endo gx⁻¹ (gy ^ (j - 1) * gx⁻¹)

theorem stepC4 (k j : ℤ) :
    ((sigma2 j (rG k) : F2) : F2 ⧸ NC (sigma2 j (sG j))) =
      (((gx ^ (1 - k) * gy ^ (1 - j)) * W k 1 (1 - j) * (gx ^ (1 - k) * gy ^ (1 - j))⁻¹ : F2) :
        F2 ⧸ NC (sigma2 j (sG j))) := by
  set N := NC (sigma2 j (sG j))
  have hc := Z2_central j
  have htw := twist_hom ((QuotientGroup.mk' N).comp (sigma2 j).toMonoidHom) ((QuotientGroup.mk' N).comp (lam j))
    (((gy ^ j : F2)) : F2 ⧸ N) hc 1 0
    (by
      simp only [MonoidHom.comp_apply, QuotientGroup.mk'_apply, MulEquiv.coe_toMonoidHom, lam, endo_x,
        sigma2_x, zpow_one]
      rw [QuotientGroup.mk_mul, (hc _).eq])
    (by
      simp only [MonoidHom.comp_apply, QuotientGroup.mk'_apply, MulEquiv.coe_toMonoidHom, lam, endo_y,
        sigma2_y, zpow_zero, mul_one])
    (rG k)
  rw [ev_rG] at htw
  simp only [MonoidHom.comp_apply, QuotientGroup.mk'_apply, MulEquiv.coe_toMonoidHom] at htw
  norm_num at htw
  rw [htw, ← QuotientGroup.mk_zpow, ← QuotientGroup.mk_mul]
  congr 1
  simp only [lam, rG, W, map_mul, map_zpow, map_inv, endo_x, endo_y]
  group

/-! ### The chain and the escape -/

theorem part1 (k j : ℤ) : ACEquiv (act (theta0 j) (rG k, sG j)) (W k 1 (-j), W k (1 - j) 1) := by
  have e : act (theta0 j) (rG k, sG j) = (theta0 j (rG k), T1 j) := by
    show (theta0 j (rG k), theta0 j (sG j)) = _
    rw [theta0_sG]
  rw [e]
  exact (frozen₁ 1 (stepA k j)).trans (frozen₂ 1 (stepB k j))

theorem part2 (k j : ℤ) : ACEquiv (act iota (W k 1 (-j), W k (1 - j) 1)) (act (sigma2 j) (rG k, sG j)) := by
  have e : act iota (W k 1 (-j), W k (1 - j) 1) =
      (gx ^ (-k) * (W k (-j) 1)⁻¹ * (gx ^ (-k))⁻¹, gx ^ (-k) * (W k 1 (1 - j))⁻¹ * (gx ^ (-k))⁻¹) := by
    show (iota (W k 1 (-j)), iota (W k (1 - j) 1)) = _
    rw [iota_R, iota_Wm]
  rw [e]
  set Q := W k (-j) 1
  set P := W k 1 (1 - j)
  set c := (gx ^ (-k))⁻¹
  have c1 : ACEquiv (gx ^ (-k) * Q⁻¹ * (gx ^ (-k))⁻¹, gx ^ (-k) * P⁻¹ * (gx ^ (-k))⁻¹) (Q, P) := by
    have s1 := ACEquiv.step (ACStep.conj₁ (gx ^ (-k) * Q⁻¹ * (gx ^ (-k))⁻¹) (gx ^ (-k) * P⁻¹ * (gx ^ (-k))⁻¹) c)
    rw [show c * (gx ^ (-k) * Q⁻¹ * (gx ^ (-k))⁻¹) * c⁻¹ = Q⁻¹ by simp only [c]; group] at s1
    have s2 := ACEquiv.step (ACStep.inv₁ Q⁻¹ (gx ^ (-k) * P⁻¹ * (gx ^ (-k))⁻¹))
    rw [inv_inv] at s2
    have s3 := ACEquiv.step (ACStep.conj₂ Q (gx ^ (-k) * P⁻¹ * (gx ^ (-k))⁻¹) c)
    rw [show c * (gx ^ (-k) * P⁻¹ * (gx ^ (-k))⁻¹) * c⁻¹ = P⁻¹ by simp only [c]; group] at s3
    have s4 := ACEquiv.step (ACStep.inv₂ Q P⁻¹)
    rw [inv_inv] at s4
    exact s1.trans (s2.trans (s3.trans s4))
  have c2 : ACEquiv (Q, P) (T2 j, P) := frozen₁ 1 (stepC2 k j)
  have c3 : ACEquiv (T2 j, P) (sigma2 j (sG j), P) := by
    have s := ACEquiv.step (ACStep.conj₁ (T2 j) P (gy ^ j))
    rwa [← sigma2_sG] at s
  have c4 : ACEquiv (sigma2 j (sG j), P) (sigma2 j (sG j), sigma2 j (rG k)) :=
    frozen₂ (gx ^ (1 - k) * gy ^ (1 - j)) (stepC4 k j)
  have c5 : ACEquiv (sigma2 j (sG j), sigma2 j (rG k)) (act (sigma2 j) (rG k, sG j)) :=
    swap_equiv _ _
  exact c1.trans (c2.trans (c3.trans (c4.trans c5)))

/-- the bridge: `ι θ₀ (G) ~AC σ₂ (G)` -/
theorem chain (k j : ℤ) : ACEquiv (act (iota * theta0 j) (rG k, sG j)) (act (sigma2 j) (rG k, sG j)) := by
  rw [act_mul]
  exact (ACEquiv.act iota (part1 k j)).trans (part2 k j)

theorem alpha_sigma2_mem_stab (k j : ℤ) : alpha j * sigma2 j ∈ stab (rG k, sG j) := by
  rw [mem_stab]
  have h := ACEquiv.act (alpha j) (chain k j)
  rw [← act_mul, ← act_mul] at h
  have e : act (alpha j * (iota * theta0 j)) (rG k, sG j) = (rG k, sG j) := by
    show ((alpha j * (iota * theta0 j)) (rG k), (alpha j * (iota * theta0 j)) (sG j)) = _
    simp only [MulAut.mul_apply, alpha_iota_theta0]
  rw [e] at h
  exact h.symm

theorem tau_eq (j : ℤ) : tau = MulAut.conj (gy ^ (-j)) * (alpha j * sigma2 j) := by
  have h : tau.toMonoidHom = (MulAut.conj (gy ^ (-j)) * (alpha j * sigma2 j)).toMonoidHom := by
    apply endo_ext
    · simp only [MulEquiv.coe_toMonoidHom, MulAut.mul_apply]
      rw [MulAut.conj_apply]
      simp only [sigma2_x, map_mul, map_zpow, map_inv, alpha_x, alpha_y, tau, autOf_apply, endo_x]
      group
    · simp only [MulEquiv.coe_toMonoidHom, MulAut.mul_apply]
      rw [MulAut.conj_apply]
      simp only [sigma2_y, map_mul, map_zpow, map_inv, alpha_x, alpha_y, tau, autOf_apply, endo_y]
      group
  exact MulEquiv.toMonoidHom_injective h

/-- **Theorem 1 (Lean), all `k, j`**: `τ = (x ↦ x y⁻¹, y ↦ y⁻¹ x y⁻¹)` lies in `stab (rG k, sG j)` -/
theorem tau_mem_stab (k j : ℤ) : tau ∈ stab (rG k, sG j) := by
  rw [tau_eq j]
  exact Subgroup.mul_mem _ (conj_mem_stab _ _) (alpha_sigma2_mem_stab k j)

theorem matOf_tau : matOf tau = (1, 1, -1, -2) := by decide

/-! ### `Ŝ(G_k^{(j)})` is infinite -/

/-- `(u_n, u_{n+1})` with `u_0 = 0`, `u_1 = 1`, `u_{n+2} = 3 u_{n+1} - u_n` -/
def useq : ℕ → ℤ × ℤ
  | 0 => (0, 1)
  | n + 1 => ((useq n).2, 3 * (useq n).2 - (useq n).1)

theorem useq_pos (n : ℕ) : 0 ≤ (useq n).1 ∧ (useq n).1 < (useq n).2 := by
  induction n with
  | zero => simp [useq]
  | succ n ih =>
    simp only [useq]
    constructor <;> omega

theorem useq_strictMono : StrictMono (fun n => (useq n).1) := by
  apply strictMono_nat_of_lt_succ
  intro n
  simp only [useq]
  exact (useq_pos n).2

theorem matOf_tau_sq : matOf (tau ^ 2) = (0, -1, 1, 3) := by
  rw [pow_two, matOf_mul, matOf_tau]; decide

theorem matOf_tau_sq_pow (n : ℕ) :
    matOf ((tau ^ 2) ^ n) = ((useq n).2 - 3 * (useq n).1, -(useq n).1, (useq n).1, (useq n).2) := by
  induction n with
  | zero => simp [matOf_one, useq]
  | succ n ih =>
    rw [pow_succ, matOf_mul, ih, matOf_tau_sq]
    simp only [mm, useq, Prod.mk.injEq]
    refine ⟨by ring, by ring, by ring, by ring⟩

/-- **`Ŝ(G_k^{(j)})` is infinite for all `k, j`**; in particular for `G_k` (`j = 3`) and `H_k` (`j = 4`) -/
theorem stab_matrices_infinite (k j : ℤ) :
    Set.Infinite {M : M2Z | ∃ σ ∈ stab (rG k, sG j), matOf σ = M} := by
  have hinj : Function.Injective (fun n : ℕ => matOf ((tau ^ 2) ^ n)) := by
    intro m n h
    simp only [matOf_tau_sq_pow, Prod.mk.injEq] at h
    exact useq_strictMono.injective h.2.2.1
  refine Set.infinite_of_injective_forall_mem hinj ?_
  intro n
  exact ⟨(tau ^ 2) ^ n, Subgroup.pow_mem _ (Subgroup.pow_mem _ (tau_mem_stab k j) 2) n, rfl⟩

/-! ### The census classes -/

theorem rG_three : rG 3 = FreeGroup.mk [(0, true), (0, true), (0, true), (1, false), (0, false), (0, false), (1, false)] := by
  decide

theorem sG_three : sG 3 = FreeGroup.mk [(0, true), (1, false), (0, true), (1, false), (0, true), (1, false),
    (1, false), (1, false), (1, false), (1, false)] := by
  decide

theorem sG_four : sG 4 = FreeGroup.mk [(0, true), (1, false), (0, true), (1, false), (0, true), (1, false),
    (0, true), (1, false), (1, false), (1, false), (1, false), (1, false), (1, false)] := by
  decide

/-- R30 survivor E273 = (xxxYXXY, xYxYxYxYxYYYYYYY) is literally G_3^(5): its second relator is `sG 5`. -/
theorem sG_five : sG 5 = FreeGroup.mk [(0, true), (1, false), (0, true), (1, false), (0, true), (1, false),
    (0, true), (1, false), (0, true), (1, false), (1, false), (1, false), (1, false), (1, false),
    (1, false), (1, false)] := by
  decide

/-- E273 (a survivor of R30's closed searches): infinitely many matrices in its AC-stabiliser. -/
theorem e273_stab_matrices_infinite :
    Set.Infinite {M | ∃ σ ∈ stab ((FreeGroup.mk [(0, true), (0, true), (0, true), (1, false), (0, false),
      (0, false), (1, false)] : F2), (FreeGroup.mk [(0, true), (1, false), (0, true), (1, false), (0, true),
      (1, false), (0, true), (1, false), (0, true), (1, false), (1, false), (1, false), (1, false), (1, false),
      (1, false), (1, false)] : F2)), matOf σ = M} := by
  rw [← rG_three, ← sG_five]
  exact stab_matrices_infinite 3 5

/-! ### E438 = α(G_3^(6)), α : x ↦ y⁻¹x, y ↦ x -/

/-- `α : x ↦ y⁻¹ x, y ↦ x` (inverse `x ↦ y, y ↦ y x⁻¹`). -/
def alpha438 : MulAut F2 :=
  autOf (gy⁻¹ * gx) gx gy (gy * gx⁻¹) (by decide) (by decide) (by decide) (by decide)

/-- The relators of E438 = (xyXyXyxYxY, x⁷y⁶). -/
def u438a : F2 := FreeGroup.mk [(0, true), (1, true), (0, false), (1, true), (0, false), (1, true),
  (0, true), (1, false), (0, true), (1, false)]
def u438b : F2 := FreeGroup.mk [(0, true), (0, true), (0, true), (0, true), (0, true), (0, true),
  (0, true), (1, true), (1, true), (1, true), (1, true), (1, true), (1, true)]

theorem u438a_eq : u438a = (gy * gx⁻¹ * gy * gx⁻¹) * (alpha438 (rG 3))⁻¹ * (gy * gx⁻¹ * gy * gx⁻¹)⁻¹ := by
  simp only [alpha438, autOf_apply, rG, map_mul, map_inv, map_zpow, endo_x, endo_y]
  decide

theorem u438b_eq : u438b = (alpha438 (sG 6))⁻¹ := by
  simp only [alpha438, autOf_apply, sG, map_mul, map_inv, map_zpow, endo_x, endo_y]
  decide

/-- E438 is AC-equivalent (one inversion, one conjugation, one inversion) to `α (G_3^(6))`. -/
theorem e438_equiv : ACEquiv (u438a, u438b) (act alpha438 (rG 3, sG 6)) := by
  set A := alpha438 (rG 3)
  set B := alpha438 (sG 6)
  set c : F2 := gy * gx⁻¹ * gy * gx⁻¹
  have h1 : ACStep (A, B) (A⁻¹, B) := ACStep.inv₁ A B
  have h2 : ACStep (A⁻¹, B) (c * A⁻¹ * c⁻¹, B) := ACStep.conj₁ A⁻¹ B c
  have h3 : ACStep (c * A⁻¹ * c⁻¹, B) (c * A⁻¹ * c⁻¹, B⁻¹) := ACStep.inv₂ _ B
  have hact : act alpha438 (rG 3, sG 6) = (A, B) := rfl
  rw [hact, u438a_eq, u438b_eq]
  exact (((ACEquiv.step h1).trans (ACEquiv.step h2)).trans (ACEquiv.step h3)).symm

theorem e438_mem_stab : alpha438 * tau * alpha438⁻¹ ∈ stab (u438a, u438b) := by
  rw [stab_eq_of_equiv e438_equiv, mem_stab_act]
  have : alpha438⁻¹ * (alpha438 * tau * alpha438⁻¹) * alpha438 = tau := by group
  rw [this]
  exact tau_mem_stab 3 6

/-- E438 (a survivor of R30's closed searches): infinitely many matrices in its AC-stabiliser. -/
theorem e438_stab_matrices_infinite :
    Set.Infinite {M : M2Z | ∃ σ ∈ stab (u438a, u438b), matOf σ = M} := by
  have key : ∀ σ : MulAut F2,
      matOf σ = mm (mm (matOf alpha438⁻¹) (matOf (alpha438 * σ * alpha438⁻¹))) (matOf alpha438) := by
    intro σ
    rw [← matOf_mul, ← matOf_mul]
    congr 1
    group
  have hinj : Function.Injective (fun n : ℕ => matOf (alpha438 * (tau ^ 2) ^ n * alpha438⁻¹)) := by
    intro m n h
    have h' : matOf ((tau ^ 2) ^ m) = matOf ((tau ^ 2) ^ n) := by
      rw [key ((tau ^ 2) ^ m), key ((tau ^ 2) ^ n)]
      simp only at h
      rw [h]
    simp only [matOf_tau_sq_pow, Prod.mk.injEq] at h'
    exact useq_strictMono.injective h'.2.2.1
  refine Set.infinite_of_injective_forall_mem hinj ?_
  intro n
  refine ⟨alpha438 * (tau ^ 2) ^ n * alpha438⁻¹, ?_, rfl⟩
  have hmem : (tau ^ 2) ^ n ∈ stab (rG 3, sG 6) :=
    Subgroup.pow_mem _ (Subgroup.pow_mem _ (tau_mem_stab 3 6) 2) n
  rw [stab_eq_of_equiv e438_equiv, mem_stab_act]
  have : alpha438⁻¹ * (alpha438 * (tau ^ 2) ^ n * alpha438⁻¹) * alpha438 = (tau ^ 2) ^ n := by group
  rw [this]
  exact hmem

end ACResearch.Round31.HubsGk

#print axioms ACResearch.Round31.HubsGk.tau_mem_stab
#print axioms ACResearch.Round31.HubsGk.matOf_tau
#print axioms ACResearch.Round31.HubsGk.stab_matrices_infinite
#print axioms ACResearch.Round31.HubsGk.e273_stab_matrices_infinite
#print axioms ACResearch.Round31.HubsGk.e438_mem_stab
#print axioms ACResearch.Round31.HubsGk.e438_stab_matrices_infinite
