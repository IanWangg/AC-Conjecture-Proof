import ACResearch.Round24.LeanMoves

/-!
# Round 45, track thick: the elimination logic of a thickenable state (research/round-45-thick.md §1.3)

Lackenby (arXiv:2606.06122, Theorem 1.3, external): a thickenable balanced presentation of the trivial group is
AC-trivial.  The thick track tests every Aut(F₂)-orbit of a candidate's AC component.  This file proves the purely
algebraic part of the resulting elimination: if `U ~AC V` and an automorphic image `σ ∘ V` is AC-trivial (for
instance because its presentation complex is thickenable), then `U` is AC-trivial.  The automorphism is given
by an endomorphism `σ` with a left inverse `τ` that fixes the AC class of the basis; by Nielsen's theorem
(classical, external) every automorphism of a free group is a product of the elementary Nielsen maps, which fix the
basis class (`nielsenMul_mem`, `nielsenInv_mem`, `FixesBasisClass.comp`, Round 24).

* `isACTrivial_of_comp` — AC-triviality descends from `σ ∘ V` to `V`.
* `isACTrivial_of_state` — the elimination step `U ~AC V`, `σ ∘ V` AC-trivial ⟹ `U` AC-trivial.
* `normalClosure_comp_eq_top` — `σ ∘ V` still presents the trivial group when `U` does and `σ` is surjective, so
  Lackenby's hypothesis "presentation of the trivial group" is met by the transported state.
* `isACTrivial_of_thick_state` — the same with Lackenby's theorem as an explicit hypothesis on an abstract
  predicate `Thick` (thickenability itself is not formalised).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round45.Thick

open ACResearch.Round24 Function

variable {n : ℕ}

/-- AC-triviality descends along an endomorphism with a basis-class-fixing left inverse. -/
theorem isACTrivial_of_comp {σ τ : FreeGroup (Fin n) →* FreeGroup (Fin n)}
    (hτσ : ∀ g, τ (σ g) = g) (hτ : FixesBasisClass τ) {V : Fin n → FreeGroup (Fin n)}
    (hV : IsACTrivial (σ ∘ V)) : IsACTrivial V := by
  unfold IsACTrivial at *
  have h1 : ACEquiv (τ ∘ (σ ∘ V)) (τ ∘ basis n) := ACEquiv.map τ hV
  have h2 : τ ∘ (σ ∘ V) = V := by
    funext i
    simp [hτσ]
  rw [h2] at h1
  exact h1.trans hτ

/-- **Elimination by a state.** If `U ~AC V` and the automorphic image `σ ∘ V` is AC-trivial, then `U` is
AC-trivial. -/
theorem isACTrivial_of_state {σ τ : FreeGroup (Fin n) →* FreeGroup (Fin n)}
    (hτσ : ∀ g, τ (σ g) = g) (hτ : FixesBasisClass τ) {U V : Fin n → FreeGroup (Fin n)}
    (hUV : ACEquiv U V) (hV : IsACTrivial (σ ∘ V)) : IsACTrivial U :=
  hUV.trans (isACTrivial_of_comp hτσ hτ hV)

/-- The transported state still presents the trivial group. -/
theorem normalClosure_comp_eq_top {σ : FreeGroup (Fin n) →* FreeGroup (Fin n)} (hσ : Surjective σ)
    {U V : Fin n → FreeGroup (Fin n)} (hUV : ACEquiv U V)
    (hU : Subgroup.normalClosure (Set.range U) = ⊤) :
    Subgroup.normalClosure (Set.range (σ ∘ V)) = ⊤ := by
  have hV : Subgroup.normalClosure (Set.range V) = ⊤ := by
    rw [← ACEquiv.normalClosure_eq hUV]
    exact hU
  rw [Set.range_comp, ← Subgroup.map_normalClosure _ σ hσ, hV]
  exact Subgroup.map_top_of_surjective σ hσ

/-- **Elimination by a thickenable state**, with Lackenby's Theorem 1.3 (external) as the hypothesis
`lackenby` on an abstract predicate `Thick` ("the presentation complex embeds in a 3-manifold").  If a candidate
`U` presents the trivial group, `U ~AC V`, and the automorphic image `σ ∘ V` is thickenable, then `U` is
AC-trivial. -/
theorem isACTrivial_of_thick_state (Thick : (Fin n → FreeGroup (Fin n)) → Prop)
    (lackenby : ∀ W : Fin n → FreeGroup (Fin n), Thick W →
      Subgroup.normalClosure (Set.range W) = ⊤ → IsACTrivial W)
    {σ τ : FreeGroup (Fin n) →* FreeGroup (Fin n)} (hτσ : ∀ g, τ (σ g) = g) (hσ : Surjective σ)
    (hτ : FixesBasisClass τ) {U V : Fin n → FreeGroup (Fin n)}
    (hU : Subgroup.normalClosure (Set.range U) = ⊤) (hUV : ACEquiv U V) (hthick : Thick (σ ∘ V)) :
    IsACTrivial U :=
  isACTrivial_of_state hτσ hτ hUV (lackenby _ hthick (normalClosure_comp_eq_top hσ hUV hU))

end ACResearch.Round45.Thick

#print axioms ACResearch.Round45.Thick.isACTrivial_of_comp
#print axioms ACResearch.Round45.Thick.isACTrivial_of_state
#print axioms ACResearch.Round45.Thick.normalClosure_comp_eq_top
#print axioms ACResearch.Round45.Thick.isACTrivial_of_thick_state
