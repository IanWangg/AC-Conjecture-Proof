import ACResearch.Round24.Chirality
import Mathlib

/-!
# Round 36, track `fthree`: the tenth Round 34 HUBOPEN case (F₃, hub `x⁶ y² x y²`) for every class and bound

Report: `research/round-36-fthree.md` §3.

Round 34 (openend §4) met in F₃ the non-torus hub `W = x⁶ y² x y²` with the family partner
`s = x²yx²yx²yx²yx²yxyxy` and the Lemma-S partner `t = x y² x y⁻¹` (type T(2,3)), whose hidden reflection lies
outside D.  It separated `s` from `t^{±1}` by an epimorphism onto A₅.  Here the reason is made explicit and
uniform: the A₅ image kills `t`, so `t` is not a normal generator of `G_W = ⟨x, y ∣ W⟩`.  Hence `t` is conjugate to
`s^{±1}` for NO partner `s` with `⟨x, y ∣ W, s⟩ = 1` — in any class, at any bound — and in particular not for
F₃'s family partner.

* `rho_hub` : `ρ(W) = 1` for `ρ : F₂ → Perm (Fin 5)`, `x ↦ (0 1 4 2 3)⁻¹`, `y ↦ (0 1 2)⁻¹`;
* `rho_t` : `ρ(t) = 1`;  `rho_s_ne` : `ρ(s) ≠ 1`;  `rho_x_ne` : `ρ(x) ≠ 1`;
* `hub10_sep` : for every `g`, neither `g s g⁻¹ t⁻¹` nor `g s g⁻¹ t` lies in `⟨⟨W⟩⟩`;
* `hub10_sep_general` : the same for every `s'` such that `x ∈ ⟨⟨W, s'⟩⟩` (in particular whenever
  `⟨x, y ∣ W, s'⟩` is the trivial group);
* `hub10_not_conj` : the statement for `s` as `¬ IsConj` in `F₂ ⧸ ⟨⟨W⟩⟩`.

No `sorry`, no `native_decide` (`decide` on permutations of `Fin 5` only).
-/

namespace ACResearch.Round36.FThreeHub

open ACResearch.Round24.Chirality

/-- the hub relator `W = x⁶ y² x y²` -/
def hubW : F2 := gx ^ 6 * gy ^ 2 * gx * gy ^ 2
/-- the Lemma-S partner `t = x y² x y⁻¹` (type T(2,3)) -/
def tS : F2 := gx * gy ^ 2 * gx * gy⁻¹
/-- F₃'s family partner `s = x²yx²yx²yx²yx²yxyxy` -/
def sF : F2 := (gx ^ 2 * gy) ^ 5 * gx * gy * gx * gy

/-- image of `x`: the inverse of the GAP permutation `(1,2,5,3,4)` (points shifted to `0..4`) -/
def pa : Equiv.Perm (Fin 5) := (List.formPerm [0, 1, 4, 2, 3])⁻¹
/-- image of `y`: the inverse of the GAP permutation `(1,2,3)` -/
def pb : Equiv.Perm (Fin 5) := (List.formPerm [0, 1, 2])⁻¹

/-- the homomorphism `ρ : F₂ → Perm (Fin 5)` -/
def rho : F2 →* Equiv.Perm (Fin 5) := FreeGroup.lift (fun i => if i = 0 then pa else pb)

@[simp] theorem rho_gx : rho gx = pa := by simp [rho, gx]
@[simp] theorem rho_gy : rho gy = pb := by simp [rho, gy]

set_option maxRecDepth 100000 in
theorem rho_hub : rho hubW = 1 := by
  simp only [hubW, map_mul, map_pow, rho_gx, rho_gy]
  decide

theorem rho_t : rho tS = 1 := by
  simp only [tS, map_mul, map_pow, map_inv, rho_gx, rho_gy]
  decide

set_option maxRecDepth 100000 in
theorem rho_s_ne : rho sF ≠ 1 := by
  simp only [sF, map_mul, map_pow, rho_gx, rho_gy]
  decide

theorem rho_x_ne : rho gx ≠ 1 := by
  rw [rho_gx]
  decide

/-- `⟨⟨W⟩⟩` lies in the kernel of `ρ`. -/
theorem nc_le_ker : Subgroup.normalClosure ({hubW} : Set F2) ≤ rho.ker := by
  apply Subgroup.normalClosure_le_normal
  intro w hw
  rw [Set.mem_singleton_iff] at hw
  subst hw
  exact rho_hub

/-- If `g s' g⁻¹ t^{∓1} ∈ ⟨⟨W⟩⟩` then `ρ(s') = 1`. -/
theorem rho_eq_one_of_conj (s' g : F2) (e : ℤ) (_he : e = 1 ∨ e = -1)
    (h : g * s' * g⁻¹ * tS ^ e ∈ Subgroup.normalClosure ({hubW} : Set F2)) : rho s' = 1 := by
  have h1 := nc_le_ker h
  rw [MonoidHom.mem_ker] at h1
  have ht : rho (tS ^ e) = 1 := by rw [map_zpow, rho_t, one_zpow]
  rw [map_mul, ht, mul_one, map_mul, map_mul, map_inv] at h1
  have h2 : rho g * rho s' = rho g := by
    calc rho g * rho s' = rho g * rho s' * (rho g)⁻¹ * rho g := by group
      _ = rho g := by rw [h1, one_mul]
  exact mul_left_cancel (h2.trans (mul_one _).symm)

/-- **Tenth hub, F₃'s partner.**  In `G_W = ⟨x, y ∣ x⁶ y² x y²⟩` the family partner `s` is conjugate to neither
`t` nor `t⁻¹`. -/
theorem hub10_sep (g : F2) :
    g * sF * g⁻¹ * tS⁻¹ ∉ Subgroup.normalClosure ({hubW} : Set F2) ∧
      g * sF * g⁻¹ * tS ∉ Subgroup.normalClosure ({hubW} : Set F2) := by
  constructor
  · intro h
    have h' : g * sF * g⁻¹ * tS ^ (-1 : ℤ) ∈ Subgroup.normalClosure ({hubW} : Set F2) := by
      rw [zpow_neg_one]; exact h
    exact rho_s_ne (rho_eq_one_of_conj sF g (-1) (Or.inr rfl) h')
  · intro h
    have h' : g * sF * g⁻¹ * tS ^ (1 : ℤ) ∈ Subgroup.normalClosure ({hubW} : Set F2) := by
      rw [zpow_one]; exact h
    exact rho_s_ne (rho_eq_one_of_conj sF g 1 (Or.inl rfl) h')

/-- **Tenth hub, every class and bound.**  If `x ∈ ⟨⟨W, s'⟩⟩` (e.g. `⟨x, y ∣ W, s'⟩ = 1`, which holds for every
state `(W, s')` of a balanced presentation of the trivial group), then `s'` is conjugate to neither `t` nor `t⁻¹`
in `G_W`. -/
theorem hub10_sep_general (s' : F2) (hs : gx ∈ Subgroup.normalClosure ({hubW, s'} : Set F2)) (g : F2) :
    g * s' * g⁻¹ * tS⁻¹ ∉ Subgroup.normalClosure ({hubW} : Set F2) ∧
      g * s' * g⁻¹ * tS ∉ Subgroup.normalClosure ({hubW} : Set F2) := by
  have key : ∀ e : ℤ, (e = 1 ∨ e = -1) →
      g * s' * g⁻¹ * tS ^ e ∉ Subgroup.normalClosure ({hubW} : Set F2) := by
    intro e he h
    have hs1 := rho_eq_one_of_conj s' g e he h
    have hle : Subgroup.normalClosure ({hubW, s'} : Set F2) ≤ rho.ker := by
      apply Subgroup.normalClosure_le_normal
      intro w hw
      rcases hw with rfl | hw
      · exact rho_hub
      · rw [Set.mem_singleton_iff] at hw; subst hw; exact hs1
    exact rho_x_ne (hle hs)
  constructor
  · have := key (-1) (Or.inr rfl); rwa [zpow_neg_one] at this
  · have := key 1 (Or.inl rfl); rwa [zpow_one] at this

/-- The tenth hub separation as non-conjugacy in `F₂ ⧸ ⟨⟨W⟩⟩`. -/
theorem hub10_not_conj :
    ¬ IsConj (QuotientGroup.mk sF : F2 ⧸ Subgroup.normalClosure ({hubW} : Set F2))
        (QuotientGroup.mk tS) ∧
    ¬ IsConj (QuotientGroup.mk sF : F2 ⧸ Subgroup.normalClosure ({hubW} : Set F2))
        (QuotientGroup.mk tS⁻¹) := by
  constructor
  · intro hc
    rw [isConj_iff] at hc
    obtain ⟨c, hc⟩ := hc
    obtain ⟨g, rfl⟩ := QuotientGroup.mk_surjective c
    apply (hub10_sep g).1
    rw [← QuotientGroup.eq_one_iff]
    simp only [QuotientGroup.mk_mul, QuotientGroup.mk_inv] at hc ⊢
    rw [hc, mul_inv_cancel]
  · intro hc
    rw [isConj_iff] at hc
    obtain ⟨c, hc⟩ := hc
    obtain ⟨g, rfl⟩ := QuotientGroup.mk_surjective c
    apply (hub10_sep g).2
    rw [← QuotientGroup.eq_one_iff]
    simp only [QuotientGroup.mk_mul, QuotientGroup.mk_inv] at hc ⊢
    rw [hc, inv_mul_cancel]

end ACResearch.Round36.FThreeHub

#print axioms ACResearch.Round36.FThreeHub.hub10_sep
#print axioms ACResearch.Round36.FThreeHub.hub10_sep_general
#print axioms ACResearch.Round36.FThreeHub.hub10_not_conj
