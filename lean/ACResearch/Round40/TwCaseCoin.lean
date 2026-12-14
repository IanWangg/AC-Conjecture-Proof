/-
Round 40, track `twcase` (research/round-40-twcase.md §1): the coincidence criterion for (TW∞) case 1, and the
combinatorial core of the explicit counterexample to (TW∞).

* `coin_iff` (Proposition C, abstract form).  For normal subgroups `N₁, N₂` of a group `F` and elements `c, d`:
  some `w` is congruent to a conjugate of `c` modulo `N₁` and to a conjugate of `d` modulo `N₂` iff some conjugate of `c`
  times the inverse of some conjugate of `d` lies in `N₁ ⊔ N₂`, i.e. iff the images of `c` and `d` are conjugate in
  `F ⧸ (N₁ ⊔ N₂)` (`coin_of_isConj`).  In the application `F = F₂`, `N₁ = ⟨⟨x⁵y²⟩⟩`, `N₂ = ⟨⟨t⟩⟩` for a second torus relator
  `t = φ⁻¹(x⁵y²)`, `c` the base word and `d = φ⁻¹(c)`: a base partner `w` with second base-type partner `t` exists iff
  `c ~ d^{±1}` in `⟨x, y | x⁵y², t⟩`.
* `x_eq`, `y_eq`, `Q_trivial`.  For `T = x⁵y²` and the T(2,5) relator `t = x⁻¹y⁻³x⁻¹y²`, the generators `x` and `y` are
  explicit products of conjugates of `T^{±1}` and of `B^{±1}`, `B = y²x⁻¹y⁻³x⁻¹` (a cyclic rotation of `t`); hence
  `⟨x, y | T, t⟩` is trivial.  These identities also drive the splitting `g = m₁ m₂` used by
  `experiments/round40_twcase_witness.py` to build the explicit witness.
* `frame_not_in_D`.  The transporter difference `F = μ(θ₅)⁻¹ μ(φ) μ(θ₅) = (5, -2, 7, -3)` (φ = (x ↦ yxx, y ↦ x)) is not
  in `D` (the twelve matrices of `Round38.TwInf.Dlist`).

No sorry, no native_decide.
-/
import Mathlib.GroupTheory.PresentedGroup
import Mathlib.GroupTheory.FreeGroup.Reduce
import Mathlib.GroupTheory.QuotientGroup.Basic
import Mathlib.Algebra.Group.Subgroup.Lattice
import Mathlib.Tactic

namespace ACResearch.Round40.TwCaseCoin

section Abstract

variable {F : Type*} [Group F]

/-- **Proposition C** (coincidence criterion, abstract form). -/
theorem coin_iff (N₁ N₂ : Subgroup F) [N₁.Normal] [N₂.Normal] (c d : F) :
    (∃ w g₁ g₂ : F, w * (g₁ * c * g₁⁻¹)⁻¹ ∈ N₁ ∧ w * (g₂ * d * g₂⁻¹)⁻¹ ∈ N₂) ↔
    (∃ g₁ g₂ : F, (g₁ * c * g₁⁻¹) * (g₂ * d * g₂⁻¹)⁻¹ ∈ N₁ ⊔ N₂) := by
  constructor
  · rintro ⟨w, g₁, g₂, h₁, h₂⟩
    refine ⟨g₁, g₂, ?_⟩
    have e : (g₁ * c * g₁⁻¹) * (g₂ * d * g₂⁻¹)⁻¹ =
        (w * (g₁ * c * g₁⁻¹)⁻¹)⁻¹ * (w * (g₂ * d * g₂⁻¹)⁻¹) := by group
    rw [e]
    exact Subgroup.mul_mem_sup (N₁.inv_mem h₁) h₂
  · rintro ⟨g₁, g₂, h⟩
    obtain ⟨m₁, hm₁, m₂, hm₂, he⟩ := Subgroup.mem_sup_of_normal_right.mp h
    refine ⟨m₁⁻¹ * (g₁ * c * g₁⁻¹), g₁, g₂, ?_, ?_⟩
    · have e : m₁⁻¹ * (g₁ * c * g₁⁻¹) * (g₁ * c * g₁⁻¹)⁻¹ = m₁⁻¹ := by group
      rw [e]; exact N₁.inv_mem hm₁
    · have e : m₁⁻¹ * (g₁ * c * g₁⁻¹) * (g₂ * d * g₂⁻¹)⁻¹ = m₂ := by
        have : (g₁ * c * g₁⁻¹) * (g₂ * d * g₂⁻¹)⁻¹ = m₁ * m₂ := he.symm
        calc m₁⁻¹ * (g₁ * c * g₁⁻¹) * (g₂ * d * g₂⁻¹)⁻¹
            = m₁⁻¹ * ((g₁ * c * g₁⁻¹) * (g₂ * d * g₂⁻¹)⁻¹) := by group
          _ = m₁⁻¹ * (m₁ * m₂) := by rw [this]
          _ = m₂ := by group
      rw [e]; exact hm₂

/-- Quotient form: if `c` and `d` have conjugate images in `F ⧸ (N₁ ⊔ N₂)`, a coincidence `w` exists. -/
theorem coin_of_isConj (N₁ N₂ : Subgroup F) [N₁.Normal] [N₂.Normal] (c d : F)
    (h : IsConj (QuotientGroup.mk c : F ⧸ (N₁ ⊔ N₂)) (QuotientGroup.mk d)) :
    ∃ w g₁ g₂ : F, w * (g₁ * c * g₁⁻¹)⁻¹ ∈ N₁ ∧ w * (g₂ * d * g₂⁻¹)⁻¹ ∈ N₂ := by
  rw [coin_iff]
  obtain ⟨k, hk⟩ := isConj_iff.mp h
  obtain ⟨k', rfl⟩ := QuotientGroup.mk_surjective k
  refine ⟨k', 1, ?_⟩
  have h2 : (QuotientGroup.mk (k' * c * k'⁻¹) : F ⧸ (N₁ ⊔ N₂)) = QuotientGroup.mk d := by
    simpa using hk
  have h3 := QuotientGroup.eq.mp h2
  have e2 : (k' * c * k'⁻¹) * ((1 : F) * d * (1 : F)⁻¹)⁻¹ =
      (k' * c * k'⁻¹) * ((k' * c * k'⁻¹)⁻¹ * d)⁻¹ * (k' * c * k'⁻¹)⁻¹ := by group
  rw [e2]
  exact (inferInstance : (N₁ ⊔ N₂).Normal).conj_mem _ ((N₁ ⊔ N₂).inv_mem h3) _

end Abstract

section Example

open FreeGroup

abbrev F2 := FreeGroup (Fin 2)

def x : F2 := of 0
def y : F2 := of 1

/-- `T = x⁵y²` -/
def T : F2 := x * x * x * x * x * y * y
/-- the T(2,5) relator `t = XYYYXyy` -/
def t : F2 := x⁻¹ * y⁻¹ * y⁻¹ * y⁻¹ * x⁻¹ * y * y
/-- `B = yyXYYYX`, a cyclic rotation of `t` -/
def B : F2 := y * y * x⁻¹ * y⁻¹ * y⁻¹ * y⁻¹ * x⁻¹

def cj (h r : F2) : F2 := h * r * h⁻¹

theorem B_conj : B = cj (y * y) t := by decide

/-- `x` as a product of seven conjugates of `T^{±1}` and `B^{±1}` (a free-group identity). -/
theorem x_eq : x = cj (x ^ 2) T⁻¹ * cj (x ^ 7) B * cj (x ^ 3) T * cj (x ^ 4) T⁻¹ * cj (x ^ 9) B *
    cj (x ^ 5) T * T := by decide

/-- `y` as a product of seventeen conjugates of `T^{±1}` and `B^{±1}`. -/
theorem y_eq : y = T⁻¹ * cj (x ^ 4) B⁻¹ * cj (x ^ 4 * y ^ 2) T * T⁻¹ * cj (x ^ 5) T⁻¹ * cj (x ^ 9) B⁻¹ *
    cj (x ^ 4) T * cj (x ^ 3) T⁻¹ * cj (x ^ 7) B⁻¹ * cj (x ^ 2) T * T⁻¹ * cj (x ^ 5) T⁻¹ * cj (x ^ 9) B⁻¹ *
    cj (x ^ 4) T * cj (x ^ 3) T⁻¹ * cj (x ^ 7) B⁻¹ * cj (x ^ 2) T := by decide

/-- `⟨x, y | x⁵y², XYYYXyy⟩` is the trivial group. -/
theorem Q_trivial : PresentedGroup.mk ({T, t} : Set F2) x = 1 ∧ PresentedGroup.mk ({T, t} : Set F2) y = 1 := by
  have hT : PresentedGroup.mk ({T, t} : Set F2) T = 1 := PresentedGroup.one_of_mem (by simp)
  have ht : PresentedGroup.mk ({T, t} : Set F2) t = 1 := PresentedGroup.one_of_mem (by simp)
  have hB : PresentedGroup.mk ({T, t} : Set F2) B = 1 := by
    rw [B_conj]; simp [cj, ht]
  have hc : ∀ h r : F2, PresentedGroup.mk ({T, t} : Set F2) r = 1 →
      PresentedGroup.mk ({T, t} : Set F2) (cj h r) = 1 := by
    intro h r hr; simp [cj, hr]
  have hcT : ∀ h : F2, PresentedGroup.mk ({T, t} : Set F2) (cj h T) = 1 := fun h => hc h T hT
  have hcB : ∀ h : F2, PresentedGroup.mk ({T, t} : Set F2) (cj h B) = 1 := fun h => hc h B hB
  have hcTi : ∀ h : F2, PresentedGroup.mk ({T, t} : Set F2) (cj h T⁻¹) = 1 :=
    fun h => hc h T⁻¹ (by rw [_root_.map_inv, hT, inv_one])
  have hcBi : ∀ h : F2, PresentedGroup.mk ({T, t} : Set F2) (cj h B⁻¹) = 1 :=
    fun h => hc h B⁻¹ (by rw [_root_.map_inv, hB, inv_one])
  constructor
  · rw [x_eq]; simp only [_root_.map_mul, hcT, hcB, hcTi, hT, one_mul]
  · rw [y_eq]
    simp only [_root_.map_mul, _root_.map_inv, hcT, hcTi, hcBi, hT, one_mul, inv_one]

end Example

section Frame

/-- `D` in E562's literal frame, as in `Round38.TwInf.Dlist` (`(a, b, c, d)` = [[a, b], [c, d]]). -/
def Dlist : List (ℤ × ℤ × ℤ × ℤ) :=
  [(-2, 1, -3, 1), (-2, 1, -3, 2), (-1, 0, -3, 1), (-1, 0, 0, -1), (-1, 1, -3, 2), (-1, 1, 0, 1),
   (1, -1, 0, -1), (1, -1, 3, -2), (1, 0, 0, 1), (1, 0, 3, -1), (2, -1, 3, -2), (2, -1, 3, -1)]

def mm (p q : ℤ × ℤ × ℤ × ℤ) : ℤ × ℤ × ℤ × ℤ :=
  (p.1 * q.1 + p.2.1 * q.2.2.1, p.1 * q.2.1 + p.2.1 * q.2.2.2,
   p.2.2.1 * q.1 + p.2.2.2 * q.2.2.1, p.2.2.1 * q.2.1 + p.2.2.2 * q.2.2.2)

/-- μ(θ₅) = (-8, 3, -3, 1), its inverse (1, -3, 3, -8), μ(φ) = (2, 1, 1, 0) for φ = (x ↦ yxx, y ↦ x). -/
theorem frame_value : mm (mm (1, -3, 3, -8) (2, 1, 1, 0)) (-8, 3, -3, 1) = (5, -2, 7, -3) := by decide

theorem theta_inv : mm (1, -3, 3, -8) (-8, 3, -3, 1) = (1, 0, 0, 1) := by decide

/-- The frame difference is not in `D`; since `D` is a group, the two frames `D` and `D·F` are different cosets. -/
theorem frame_not_in_D : (5, -2, 7, -3) ∉ Dlist := by decide

end Frame

end ACResearch.Round40.TwCaseCoin

#print axioms ACResearch.Round40.TwCaseCoin.coin_iff
#print axioms ACResearch.Round40.TwCaseCoin.coin_of_isConj
#print axioms ACResearch.Round40.TwCaseCoin.x_eq
#print axioms ACResearch.Round40.TwCaseCoin.y_eq
#print axioms ACResearch.Round40.TwCaseCoin.Q_trivial
#print axioms ACResearch.Round40.TwCaseCoin.frame_value
#print axioms ACResearch.Round40.TwCaseCoin.frame_not_in_D
