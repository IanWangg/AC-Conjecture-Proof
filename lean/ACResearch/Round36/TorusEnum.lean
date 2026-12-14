import Mathlib.Algebra.Group.Conj
import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Algebra.Group.Int.Units
import Mathlib.Order.Basic
import Mathlib.Tactic

/-!
# Round 36, track `torus`: two facts behind the exact torus-family enumeration

Report: `research/round-36-torus.md`, §1.

Setting (paper): `G = ⟨x, y | x^P y^Q⟩`, `z = x^P` central, `Ḡ = ℤ/P ∗ ℤ/Q`, `χ = Q e_x - P e_y`, so `χ x = Q`, `χ y = -P`.
The program `experiments/round36_torus_open.cpp` identifies a torus frozen family by the key
`key(s) = min (k(s), k(s⁻¹))`, `k(s) = (Ḡ-necklace of s, χ s)`, and enumerates its partners by Lemma E.

* `lemmaN_core` (Lemma N, core): if `s` is conjugate to a power of `x` or of `y`, then `χ s ≠ ±1`.  Since every
  partner `s` of `x^P y^Q` in the AC class of a trivial-group presentation has `χ s = ±1` (Round 30 Lemma P), its
  `Ḡ`-normal form has length `≥ 2` (the hypothesis of Lemma E).  The step "`|N(s)| ≤ 1` implies `s` conjugate to a
  power of `x` or `y`" (because `z ∈ ⟨x⟩ ∩ ⟨y⟩`) is the paper step.
* `min_involution_eq_iff` (key = family): for an involution `f` of a linear order, `min a (f a) = min b (f b)` iff
  `b = a ∨ b = f a`.  With `f` = (inverse necklace, `-χ`), Lemma K (Round 30, Lean
  `ACResearch.Round30.BridgeLemmaKey.isConj_of_isConj_quotient`) and the conjugacy theorem in the free product `Ḡ`
  (external), equal keys mean `s₂ ~ s₁` or `s₂ ~ s₁⁻¹`, i.e. the same frozen family (Round 30 Lemma D).
-/

namespace ACResearch.Round36.TorusEnum

variable {G : Type*} [Group G]

/-- A character to `ℤ` is constant on conjugacy classes. -/
theorem chi_isConj (χ : G →* Multiplicative ℤ) {s t : G} (h : IsConj s t) : χ s = χ t := by
  rw [isConj_iff] at h
  obtain ⟨c, rfl⟩ := h
  rw [map_mul, map_mul, map_inv, mul_comm (χ c) (χ s), mul_assoc, mul_inv_cancel, mul_one]

/-- No multiple of an integer `Q ≥ 2` is `±1`. -/
theorem mul_ne_one_of_two_le {Q m : ℤ} (hQ : 2 ≤ Q) : m * Q ≠ 1 ∧ m * Q ≠ -1 := by
  constructor
  · intro h
    rcases Int.eq_one_or_neg_one_of_mul_eq_one' h with ⟨_, h2⟩ | ⟨_, h2⟩ <;> omega
  · intro h
    rcases Int.eq_one_or_neg_one_of_mul_eq_neg_one' h with ⟨_, h2⟩ | ⟨_, h2⟩ <;> omega

/-- Lemma N (core).  If `χ x = Q`, `χ y = -P` with `P, Q ≥ 2` and `s` is conjugate to a power of `x` or of `y`,
then `χ s ≠ ±1`. -/
theorem lemmaN_core (χ : G →* Multiplicative ℤ) (x y s : G) (P Q : ℤ) (hP : 2 ≤ P) (hQ : 2 ≤ Q)
    (hx : Multiplicative.toAdd (χ x) = Q) (hy : Multiplicative.toAdd (χ y) = -P)
    (h : (∃ m : ℤ, IsConj s (x ^ m)) ∨ (∃ m : ℤ, IsConj s (y ^ m))) :
    Multiplicative.toAdd (χ s) ≠ 1 ∧ Multiplicative.toAdd (χ s) ≠ -1 := by
  rcases h with ⟨m, hm⟩ | ⟨m, hm⟩
  · have e : Multiplicative.toAdd (χ s) = m * Q := by
      rw [chi_isConj χ hm, map_zpow, toAdd_zpow, hx, smul_eq_mul]
    rw [e]; exact mul_ne_one_of_two_le hQ
  · have e : Multiplicative.toAdd (χ s) = (-m) * P := by
      rw [chi_isConj χ hm, map_zpow, toAdd_zpow, hy, smul_eq_mul]; ring
    rw [e]; exact mul_ne_one_of_two_le hP

/-- Equal keys: for an involution `f` of a linear order, the minima of the pairs `{a, f a}` and `{b, f b}` agree
iff the pairs agree, i.e. `b = a` or `b = f a`. -/
theorem min_involution_eq_iff {α : Type*} [LinearOrder α] (f : α → α) (hf : ∀ a, f (f a) = a) (a b : α) :
    min a (f a) = min b (f b) ↔ (b = a ∨ b = f a) := by
  constructor
  · intro h
    rcases min_choice a (f a) with ha | ha <;> rcases min_choice b (f b) with hb | hb <;>
      rw [ha, hb] at h
    · exact Or.inl h.symm
    · right; rw [h, hf]
    · exact Or.inr h.symm
    · left; have := congrArg f h; rw [hf, hf] at this; exact this.symm
  · rintro (rfl | rfl)
    · rfl
    · rw [hf, min_comm]

end ACResearch.Round36.TorusEnum

#print axioms ACResearch.Round36.TorusEnum.chi_isConj
#print axioms ACResearch.Round36.TorusEnum.mul_ne_one_of_two_le
#print axioms ACResearch.Round36.TorusEnum.lemmaN_core
#print axioms ACResearch.Round36.TorusEnum.min_involution_eq_iff
