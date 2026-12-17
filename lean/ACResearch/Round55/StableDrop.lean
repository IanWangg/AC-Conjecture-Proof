/-
Round 55 `stable` (research/round-55-stable.md, section 1): the twisted-cell bookkeeping of the moves N and L̃
(Round 36, Proposition 2.1) and the classification of the one-move drops of tw from tw = 2.

Model.  The cells of a special polyhedron P form a finite type `ι`; `τ f = true` iff the cell f is twisted; at a
vertex v, `c f` is the number of corners of f at v, and `∑ f, c f = 6` (a vertex has six corners).  Round 36,
Proposition 2.1: N at v keeps the old cells, flips exactly those with an odd number of corners at v
(`flipN`) and adds one new twisted bigon; L̃ at v flips exactly the cell f₀ through the corner c = {B, C} of v
(`flipL`) and adds one new twisted and one new untwisted bigon.  T preserves the orbifold (Rounds 35–36), so it
preserves tw; it is not modelled here.

* `card_odd_even`: if `∑ c` is even, an even number of cells have an odd number of corners at v.
* `twN_mod_two`: tw(N_v P) ≡ tw(P) + 1 (mod 2): every N and every N⁻¹ changes the parity of tw.
* `twN_eq_one_iff`: tw(N_v P) = 1 iff every twisted cell has an odd and every untwisted cell an even number of
  corners at v (the *drop pattern*); `twN_pos`: tw(N_v P) ≥ 1.
* `twL_cases`: tw(L̃_v P) ∈ {tw(P), tw(P) + 2}: L̃ and L̃⁻¹ preserve the parity and change tw by 0 or ±2.
* Drops from tw = 2: `N_from_two` (N reaches tw ≤ 1 only at a drop vertex, and then tw = 1),
  `Ninv_from_two` (if Q = N_v P has tw 2, then tw(P) is odd: N⁻¹ never reaches tw 0 from tw 2),
  `L_from_two` (L̃ never lowers tw 2), `Linv_from_two` (if Q = L̃_v P has tw 2, then tw(P) ∈ {0, 2}).
  So from tw 2 a single move reaches tw 0 only by L̃⁻¹, and tw 1 only by N at a drop vertex or by N⁻¹.

No sorry, no native_decide.
-/
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

import Mathlib.Tactic

namespace ACResearch.Round55.StableDrop

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The number of twisted cells. -/
def tw (τ : ι → Bool) : ℕ := (univ.filter (fun f => τ f = true)).card

/-- The twist of the old cells after N at v (Round 36: the cells with an odd number of corners at v flip). -/
def flipN (τ : ι → Bool) (c : ι → ℕ) : ι → Bool := fun f => xor (τ f) (decide (c f % 2 = 1))

/-- tw(N_v P): the flipped old cells and one new twisted bigon. -/
def twN (τ : ι → Bool) (c : ι → ℕ) : ℕ := tw (flipN τ c) + 1

/-- The twist of the old cells after L̃ at v (Round 36: only the cell `f₀` through the corner c flips). -/
def flipL (τ : ι → Bool) (f₀ : ι) : ι → Bool := fun f => xor (τ f) (decide (f = f₀))

/-- tw(L̃_v P): the flipped old cells, one new twisted and one new untwisted bigon. -/
def twL (τ : ι → Bool) (f₀ : ι) : ℕ := tw (flipL τ f₀) + 1

/-- The indicator of a Boolean. -/
private def ind (b : Bool) : ℕ := if b then 1 else 0

omit [DecidableEq ι] in
private lemma card_filter_eq_sum (p : ι → Bool) :
    (univ.filter (fun f => p f = true)).card = ∑ f, ind (p f) := by
  rw [Finset.card_filter]
  refine Finset.sum_congr rfl (fun f _ => ?_)
  cases p f <;> simp [ind]

private lemma ind_xor_mod (a b : Bool) : ind (xor a b) % 2 = (ind a + ind b) % 2 := by
  cases a <;> cases b <;> decide

private lemma ind_odd (n : ℕ) : ind (decide (n % 2 = 1)) % 2 = n % 2 := by
  rcases Nat.mod_two_eq_zero_or_one n with h | h <;> simp [ind, h]

omit [DecidableEq ι] in
/-- **An even number of cells have an odd number of corners at v** (when the corners add up to an even number). -/
theorem card_odd_even (c : ι → ℕ) (hc : (∑ f, c f) % 2 = 0) :
    (univ.filter (fun f => decide (c f % 2 = 1) = true)).card % 2 = 0 := by
  rw [card_filter_eq_sum, Finset.sum_nat_mod]
  have : ∑ f, ind (decide (c f % 2 = 1)) % 2 = ∑ f, c f % 2 :=
    Finset.sum_congr rfl (fun f _ => ind_odd (c f))
  rw [this, ← Finset.sum_nat_mod]
  exact hc

omit [DecidableEq ι] in
/-- **N changes the parity of tw**: tw(N_v P) ≡ tw(P) + 1 (mod 2). -/
theorem twN_mod_two (τ : ι → Bool) (c : ι → ℕ) (hc : (∑ f, c f) % 2 = 0) :
    twN τ c % 2 = (tw τ + 1) % 2 := by
  have hodd := card_odd_even c hc
  have key : tw (flipN τ c) % 2 =
      (tw τ + (univ.filter (fun f => decide (c f % 2 = 1) = true)).card) % 2 := by
    unfold tw flipN
    rw [card_filter_eq_sum, card_filter_eq_sum, card_filter_eq_sum, ← Finset.sum_add_distrib,
      Finset.sum_nat_mod]
    have : ∑ f, ind (xor (τ f) (decide (c f % 2 = 1))) % 2 =
        ∑ f, (ind (τ f) + ind (decide (c f % 2 = 1))) % 2 :=
      Finset.sum_congr rfl (fun f _ => ind_xor_mod _ _)
    rw [this, ← Finset.sum_nat_mod]
  unfold twN
  omega

omit [DecidableEq ι] in
/-- tw(N_v P) ≥ 1 (the new bigon is twisted). -/
theorem twN_pos (τ : ι → Bool) (c : ι → ℕ) : 1 ≤ twN τ c := by
  unfold twN; omega

omit [DecidableEq ι] in
/-- **The drop pattern.**  tw(N_v P) = 1 iff every cell is twisted exactly when it has an odd number of corners
at v. -/
theorem twN_eq_one_iff (τ : ι → Bool) (c : ι → ℕ) :
    twN τ c = 1 ↔ ∀ f, τ f = decide (c f % 2 = 1) := by
  unfold twN tw flipN
  constructor
  · intro h f
    have h0 : (univ.filter (fun f => xor (τ f) (decide (c f % 2 = 1)) = true)).card = 0 := by omega
    rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff] at h0
    have := h0 (Finset.mem_univ f)
    revert this; cases τ f <;> cases decide (c f % 2 = 1) <;> simp
  · intro h
    have : univ.filter (fun f => xor (τ f) (decide (c f % 2 = 1)) = true) = ∅ := by
      rw [Finset.filter_eq_empty_iff]; intro f _; rw [h f]; simp
    rw [this]; simp

/-- **L̃ changes tw by 0 or 2**: tw(L̃_v P) ∈ {tw(P), tw(P) + 2}. -/
theorem twL_cases (τ : ι → Bool) (f₀ : ι) : twL τ f₀ = tw τ ∨ twL τ f₀ = tw τ + 2 := by
  unfold twL tw flipL
  by_cases h : τ f₀ = true
  · left
    have hs : univ.filter (fun f => xor (τ f) (decide (f = f₀)) = true) =
        (univ.filter (fun f => τ f = true)).erase f₀ := by
      ext f; by_cases hf : f = f₀
      · subst hf; simp [h]
      · simp [hf]
    have hm : f₀ ∈ univ.filter (fun f => τ f = true) := by simp [h]
    rw [hs, Finset.card_erase_of_mem hm]
    have : 1 ≤ (univ.filter (fun f => τ f = true)).card := Finset.card_pos.mpr ⟨f₀, hm⟩
    omega
  · right
    have h' : τ f₀ = false := by simpa using h
    have hs : univ.filter (fun f => xor (τ f) (decide (f = f₀)) = true) =
        insert f₀ (univ.filter (fun f => τ f = true)) := by
      ext f; by_cases hf : f = f₀
      · subst hf; simp [h']
      · simp [hf]
    have hm : f₀ ∉ univ.filter (fun f => τ f = true) := by simp [h']
    rw [hs, Finset.card_insert_of_notMem hm]

omit [DecidableEq ι] in
/-- **N from tw 2.**  If tw(P) = 2 and tw(N_v P) ≤ 1, then tw(N_v P) = 1 and v carries the drop pattern. -/
theorem N_from_two (τ : ι → Bool) (c : ι → ℕ) (h : twN τ c ≤ 1) :
    twN τ c = 1 ∧ ∀ f, τ f = decide (c f % 2 = 1) := by
  have h1 : twN τ c = 1 := le_antisymm h (twN_pos τ c)
  exact ⟨h1, (twN_eq_one_iff τ c).mp h1⟩

omit [DecidableEq ι] in
/-- **N⁻¹ from tw 2.**  If Q = N_v P has tw(Q) = 2, then tw(P) is odd; in particular N⁻¹ never reaches tw 0 from
tw 2. -/
theorem Ninv_from_two (τ : ι → Bool) (c : ι → ℕ) (hc : (∑ f, c f) % 2 = 0) (hQ : twN τ c = 2) :
    tw τ % 2 = 1 := by
  have := twN_mod_two τ c hc
  omega

/-- **L̃ from tw 2** never lowers tw. -/
theorem L_from_two (τ : ι → Bool) (f₀ : ι) (hP : tw τ = 2) : 2 ≤ twL τ f₀ := by
  rcases twL_cases τ f₀ with h | h <;> omega

/-- **L̃⁻¹ from tw 2.**  If Q = L̃_v P has tw(Q) = 2, then tw(P) ∈ {0, 2}. -/
theorem Linv_from_two (τ : ι → Bool) (f₀ : ι) (hQ : twL τ f₀ = 2) : tw τ = 0 ∨ tw τ = 2 := by
  rcases twL_cases τ f₀ with h | h <;> omega

/-- **The six corners.**  At a vertex of a special polyhedron the corners add up to 6, so `twN_mod_two` and
`Ninv_from_two` apply to every N move. -/
theorem six_even : (6 : ℕ) % 2 = 0 := by norm_num

end ACResearch.Round55.StableDrop

#print axioms ACResearch.Round55.StableDrop.card_odd_even
#print axioms ACResearch.Round55.StableDrop.twN_mod_two
#print axioms ACResearch.Round55.StableDrop.twN_pos
#print axioms ACResearch.Round55.StableDrop.twN_eq_one_iff
#print axioms ACResearch.Round55.StableDrop.twL_cases
#print axioms ACResearch.Round55.StableDrop.N_from_two
#print axioms ACResearch.Round55.StableDrop.Ninv_from_two
#print axioms ACResearch.Round55.StableDrop.L_from_two
#print axioms ACResearch.Round55.StableDrop.Linv_from_two
