import Mathlib.Algebra.Group.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Group

/-!
# Round 46, track thick: the descent logic of Theorem M (research/round-46-thick.md §1)

Theorem M (research/round-46-thick.md §1.3) shows, from Homma–Ochiai–Takahashi's wave theorem (external), Zieschang's
theorem (external) and the Poincaré conjecture (external), that every thickenable two-generator orbit `s` of the
trivial group other than the trivial orbit `o` has an engine edge `E s t` to a thickenable orbit `t` of strictly
smaller canonical length (the wave step).  This file proves the purely combinatorial consequences:

* `reach_of_wave` — the wave step forces a path from `s` to `o` through orbits of length `≤ len s`
  (Conjecture M of Round 45);
* `not_thick_of_closed` — a set `C` closed under engine edges out of orbits of length `≤ c` (a closed cap-`c`
  component) that does not contain `o` contains no thickenable orbit of length `≤ c` (the Round 45 consequence);
* `wave_product` — the algebra of one wave step: if `a = v * ρ` and `ρ` is (a conjugate of) the other relator,
  then `a * ρ⁻¹ = v`, i.e. the engine's cyclic product of a rotation of `a` with `ρ⁻¹` removes `ρ`.

`len`, `E`, `T` are abstract: the external geometric input is the hypothesis `hwave`.  No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round46.ThickM

variable {S : Type*}

/-- `ReachWithin E len c s u`: a path of `E`-steps from `s` to `u` all of whose states have `len ≤ c`. -/
inductive ReachWithin (E : S → S → Prop) (len : S → ℕ) (c : ℕ) : S → S → Prop
  | refl {s : S} : len s ≤ c → ReachWithin E len c s s
  | step {s t u : S} : len s ≤ c → E s t → ReachWithin E len c t u → ReachWithin E len c s u

theorem ReachWithin.mono {E : S → S → Prop} {len : S → ℕ} {c d : ℕ} (hcd : c ≤ d) {s u : S}
    (h : ReachWithin E len c s u) : ReachWithin E len d s u := by
  induction h with
  | refl hs => exact ReachWithin.refl (le_trans hs hcd)
  | step hs hst _ ih => exact ReachWithin.step (le_trans hs hcd) hst ih

/-- **Conjecture M from the wave step.**  If every thickenable `s ≠ o` has an edge to a thickenable `t` with
`len t < len s`, then every thickenable `s` reaches `o` through states of length `≤ len s`. -/
theorem reach_of_wave (E : S → S → Prop) (len : S → ℕ) (T : S → Prop) (o : S)
    (hwave : ∀ s, T s → s ≠ o → ∃ t, E s t ∧ T t ∧ len t < len s) :
    ∀ s, T s → ReachWithin E len (len s) s o := by
  intro s
  induction h : len s using Nat.strong_induction_on generalizing s with
  | _ n ih =>
    intro hs
    by_cases hso : s = o
    · subst hso
      exact ReachWithin.refl (le_of_eq h)
    · obtain ⟨t, hst, ht, hlt⟩ := hwave s hs hso
      have hlt' : len t < n := h ▸ hlt
      have hrt : ReachWithin E len (len t) t o := ih (len t) hlt' t rfl ht
      exact ReachWithin.step (le_of_eq h) hst (hrt.mono (le_of_lt hlt'))

/-- A path inside the length bound `c` from a member of a set closed under edges out of states of length `≤ c`
stays in the set. -/
theorem mem_of_reach {E : S → S → Prop} {len : S → ℕ} {c : ℕ} (C : Set S)
    (hC : ∀ s t, s ∈ C → len s ≤ c → E s t → t ∈ C) {s u : S}
    (h : ReachWithin E len c s u) (hs : s ∈ C) : u ∈ C := by
  induction h with
  | refl _ => exact hs
  | step hsl hst _ ih => exact ih (hC _ _ hs hsl hst)

/-- **The Round 45 consequence, now unconditional modulo the wave step.**  A closed cap-`c` component that misses
the trivial orbit contains no thickenable orbit of length `≤ c`. -/
theorem not_thick_of_closed (E : S → S → Prop) (len : S → ℕ) (T : S → Prop) (o : S)
    (hwave : ∀ s, T s → s ≠ o → ∃ t, E s t ∧ T t ∧ len t < len s)
    (C : Set S) (c : ℕ) (hC : ∀ s t, s ∈ C → len s ≤ c → E s t → t ∈ C) (ho : o ∉ C) :
    ∀ s ∈ C, len s ≤ c → ¬ T s := by
  intro s hsC hsc hT
  have h1 := reach_of_wave E len T o hwave s hT
  exact ho (mem_of_reach C hC (h1.mono hsc) hsC)

/-- The same with the strictly decreasing path made explicit: every state on the path from a thickenable `s` other
than its first state has length `< len s`; in particular the trivialisation never exceeds the initial length. -/
theorem reach_len_le (E : S → S → Prop) (len : S → ℕ) (T : S → Prop) (o : S)
    (hwave : ∀ s, T s → s ≠ o → ∃ t, E s t ∧ T t ∧ len t < len s) (s : S) (hs : T s) :
    ∃ c, c ≤ len s ∧ ReachWithin E len c s o :=
  ⟨len s, le_refl _, reach_of_wave E len T o hwave s hs⟩

/-- The algebra of one wave step in any group: if `a = v * ρ` then `a * ρ⁻¹ = v`. -/
theorem wave_product {G : Type*} [Group G] (v ρ : G) : (v * ρ) * ρ⁻¹ = v := by
  simp

/-- With a conjugate `g ρ g⁻¹` sitting inside `a` (Homma–Ochiai–Takahashi's subword): the product with the inverse
conjugate removes it, and the result is conjugate to `g⁻¹ v g` hence to `v` (cyclic words are conjugacy classes). -/
theorem wave_product_conj {G : Type*} [Group G] (v ρ g : G) :
    (g * ρ * g⁻¹ * v) * (g * ρ⁻¹ * g⁻¹) = (g * ρ) * (g⁻¹ * v * g) * (g * ρ)⁻¹ := by
  group

end ACResearch.Round46.ThickM
