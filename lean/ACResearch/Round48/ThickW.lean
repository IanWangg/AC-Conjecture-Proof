import Mathlib.Tactic

/-!
# Round 48, track thick: the arithmetic of Lemma W and the logic of the wave-descent classification

research/round-48-thick.md §1–§2.  Lemma W (research/round-47-thick.md §4.3, proved there modulo Round 46's
externals) says: a wave of a genus-`g` Heegaard diagram cuts the `2g − 1` holes of the β-cut sphere other than the
wave's own hole `J` into two sides with `n₁` and `n₂` holes (`n₁ + n₂ = 2g − 1`), `n₁` the side of the other copy of
`J`, with `n₁ ≥ 2` and `n₂ ≥ 1`; the wave move multiplies one relator by `min (n₁ − 1) n₂` conjugates of the others
and gives a strictly shorter diagram of the same 3-manifold.  This file proves:

* `wave_conj_le` — `min (n₁ − 1) n₂ ≤ g − 1` (at most `g − 1` conjugates in genus `g`);
* `wave_pi_type` — the type `n₂ = 1` is a one-conjugate step (the π-reduction of Theorem M);
* `wave_types_g3`, `wave_types_g4` — the full tables for genus 3 (types (2,3), (3,2), (4,1)) and genus 4;
* `class_of_descent` — the logic of the classification in §2: if every state is a base state or has a step to a
  strictly shorter state with the same value of an invariant `P` (Lemma W: the same manifold), then every state has
  the value of `P` of a base state of no larger length (strong induction on the length);
* `reach_of_steps` — W_g ⇒ M_g: if every non-base state of a class closed under steps has a step to a shorter state
  in the class, every state of the class reaches a base state through states of non-increasing (indeed strictly
  decreasing) length.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round48.ThickW

/-- **Lemma W, conjugate count.**  With `n₁ + n₂ = 2g − 1` (written `n₁ + n₂ + 1 = 2g`), `n₁ ≥ 2`, `n₂ ≥ 1`, the wave
move uses `min (n₁ − 1) n₂ ≤ g − 1` conjugates. -/
theorem wave_conj_le (g n₁ n₂ : ℕ) (h : n₁ + n₂ + 1 = 2 * g) (h₁ : 2 ≤ n₁) (h₂ : 1 ≤ n₂) :
    min (n₁ - 1) n₂ ≤ g - 1 := by
  omega

/-- The type `(n₁, n₂) = (2g − 2, 1)` is a one-conjugate step (the π-reduction of Round 46's Theorem M). -/
theorem wave_pi_type (n₁ : ℕ) (h₁ : 2 ≤ n₁) : min (n₁ - 1) 1 = 1 := by
  omega

/-- Genus 3: the admissible types are (2,3), (3,2), (4,1) with 1, 2, 1 conjugates. -/
theorem wave_types_g3 :
    (∀ n₁ n₂ : ℕ, n₁ + n₂ + 1 = 6 → 2 ≤ n₁ → 1 ≤ n₂ → (n₁, n₂) = (2, 3) ∨ (n₁, n₂) = (3, 2) ∨ (n₁, n₂) = (4, 1)) ∧
    min (2 - 1) 3 = 1 ∧ min (3 - 1) 2 = 2 ∧ min (4 - 1) 1 = 1 := by
  refine ⟨?_, by decide, by decide, by decide⟩
  intro n₁ n₂ h h₁ h₂
  have : n₁ = 2 ∨ n₁ = 3 ∨ n₁ = 4 := by omega
  rcases this with rfl | rfl | rfl
  · have : n₂ = 3 := by omega
    subst this; exact Or.inl rfl
  · have : n₂ = 2 := by omega
    subst this; exact Or.inr (Or.inl rfl)
  · have : n₂ = 1 := by omega
    subst this; exact Or.inr (Or.inr rfl)

/-- Genus 4: the admissible `n₁` are `2, …, 6`, with `1, 2, 3, 2, 1` conjugates; at most three. -/
theorem wave_types_g4 :
    (∀ n₁ n₂ : ℕ, n₁ + n₂ + 1 = 8 → 2 ≤ n₁ → 1 ≤ n₂ → 2 ≤ n₁ ∧ n₁ ≤ 6) ∧
    (List.map (fun n₁ => min (n₁ - 1) (7 - n₁)) [2, 3, 4, 5, 6] = [1, 2, 3, 2, 1]) := by
  refine ⟨fun n₁ n₂ h h₁ h₂ => ⟨h₁, by omega⟩, by decide⟩

variable {S : Type*}

/-- **The classification by wave descent.**  `B` = base states (π-descending, basis, separable, or wave-free with a
certificate), `step s t` = a wave move (`len t < len s`), `P` an invariant of steps (the 3-manifold).  If every state is
a base state or has a step, every state has the `P`-value of some base state of no larger length. -/
theorem class_of_descent (len : S → ℕ) (step : S → S → Prop) (B P : S → Prop)
    (hstep : ∀ s t, step s t → len t < len s ∧ (P s ↔ P t))
    (hcover : ∀ s, B s ∨ ∃ t, step s t) :
    ∀ s, ∃ b, B b ∧ len b ≤ len s ∧ (P s ↔ P b) := by
  intro s
  induction h : len s using Nat.strong_induction_on generalizing s with
  | _ n ih =>
    rcases hcover s with hb | ⟨t, hst⟩
    · exact ⟨s, hb, le_of_eq h, Iff.rfl⟩
    · obtain ⟨hlt, hP⟩ := hstep s t hst
      obtain ⟨b, hb, hbl, hPb⟩ := ih (len t) (h ▸ hlt) t rfl
      exact ⟨b, hb, le_trans hbl (le_of_lt (h ▸ hlt)), hP.trans hPb⟩

/-- `ReachDown step len s b`: a chain of steps from `s` to `b`, every state of length `≤ len s`. -/
inductive ReachDown (step : S → S → Prop) (len : S → ℕ) : S → S → Prop
  | refl (s : S) : ReachDown step len s s
  | cons {s t u : S} : step s t → len t < len s → ReachDown step len t u → ReachDown step len s u

theorem ReachDown.len_le {step : S → S → Prop} {len : S → ℕ} {s u : S} (h : ReachDown step len s u) :
    len u ≤ len s := by
  induction h with
  | refl _ => exact le_refl _
  | cons _ hlt _ ih => exact le_trans ih (le_of_lt hlt)

/-- **W_g ⇒ M_g (descent).**  If every state of a class `C` that is not a base state has a step to a strictly shorter
state of `C` (Lemma W applied to a waved diagram, W_g giving the wave), then every state of `C` reaches a base state by
steps of strictly decreasing length. -/
theorem reach_of_steps (len : S → ℕ) (step : S → S → Prop) (B C : S → Prop)
    (hw : ∀ s, C s → ¬ B s → ∃ t, step s t ∧ C t ∧ len t < len s) :
    ∀ s, C s → ∃ b, B b ∧ ReachDown step len s b := by
  intro s
  induction h : len s using Nat.strong_induction_on generalizing s with
  | _ n ih =>
    intro hs
    by_cases hb : B s
    · exact ⟨s, hb, ReachDown.refl s⟩
    · obtain ⟨t, hst, hct, hlt⟩ := hw s hs hb
      obtain ⟨b, hbb, hr⟩ := ih (len t) (h ▸ hlt) t rfl hct
      exact ⟨b, hbb, ReachDown.cons hst hlt hr⟩

end ACResearch.Round48.ThickW

#print axioms ACResearch.Round48.ThickW.wave_conj_le
#print axioms ACResearch.Round48.ThickW.wave_pi_type
#print axioms ACResearch.Round48.ThickW.wave_types_g3
#print axioms ACResearch.Round48.ThickW.wave_types_g4
#print axioms ACResearch.Round48.ThickW.class_of_descent
#print axioms ACResearch.Round48.ThickW.reach_of_steps
#print axioms ACResearch.Round48.ThickW.ReachDown.len_le
