/-
Round 47, `stable` track (research/round-47-stable.md, section 4): the combinatorial core of step 4 of Theorem C.

The boundary surface Σ = ∂N(P) is triangulated by the triangles (v, i), v a vertex of P and i ∈ Fin 4 a label.
Across a side, (v, i) is adjacent to (w, π_e i) for an edge e at an end j ≠ i of v.  If a labelling ℓ is
consistent with every transport (ℓ w = π_e (ℓ v)), then a triangle adjacent to a labelled triangle (v, ℓ v) is
labelled.  So the labelled triangles are closed under the adjacency relation, and Σ cannot be connected: the
triangle (v₀, ℓ v₀ + 1) is not labelled.

The topological inputs (Theorem 1.3′, Proposition D, surjectivity of π₁(Σ) → Γ, Lemma 4.1) are not formalised
here; they are the hypotheses that produce ℓ.  No `sorry`, no `native_decide`.
-/
import Mathlib.Logic.Relation
import Mathlib.Data.Fin.Basic
import Mathlib.Tactic

namespace ACResearch.Round47.StableC

/-- The labelled triangles `{x | x.2 = ℓ x.1}` are closed under any adjacency relation `R` that sends labelled
triangles to labelled triangles; hence everything reachable from a labelled triangle is labelled. -/
theorem labelled_closed {Vtx : Type*} (ℓ : Vtx → Fin 4) (R : Vtx × Fin 4 → Vtx × Fin 4 → Prop)
    (hR : ∀ v w j, R (v, ℓ v) (w, j) → j = ℓ w) {x y : Vtx × Fin 4}
    (hx : x.2 = ℓ x.1) (hxy : Relation.ReflTransGen R x y) : y.2 = ℓ y.1 := by
  induction hxy with
  | refl => exact hx
  | @tail b c _ hbc ih =>
    have hb : b = (b.1, ℓ b.1) := Prod.ext rfl ih
    have h1 : R (b.1, ℓ b.1) (c.1, c.2) := by
      rw [← hb]
      exact hbc
    exact hR b.1 c.1 c.2 h1

/-- Step 4 of Theorem C: a labelling consistent with the adjacency of Σ makes Σ disconnected (as soon as there is
a vertex). -/
theorem not_connected_of_consistent_label {Vtx : Type*} (v₀ : Vtx) (ℓ : Vtx → Fin 4)
    (R : Vtx × Fin 4 → Vtx × Fin 4 → Prop)
    (hR : ∀ v w j, R (v, ℓ v) (w, j) → j = ℓ w) :
    ¬ (∀ x y : Vtx × Fin 4, Relation.ReflTransGen R x y) := by
  intro hconn
  have h := labelled_closed ℓ R hR (x := (v₀, ℓ v₀)) (y := (v₀, ℓ v₀ + 1)) rfl (hconn _ _)
  have key : ∀ a : Fin 4, a + 1 ≠ a := by decide
  exact key (ℓ v₀) h

/-- The same with the labelling produced by transport: if `π e` maps labels at the source of `e` to labels at its
target, `ℓ` is transport-consistent, and adjacency only ever goes along some edge with its transport, then Σ is not
connected. -/
theorem not_connected_of_transport {Vtx E : Type*} (v₀ : Vtx) (src tgt : E → Vtx) (π : E → Fin 4 → Fin 4)
    (ℓ : Vtx → Fin 4) (hℓ : ∀ e, ℓ (tgt e) = π e (ℓ (src e)))
    (R : Vtx × Fin 4 → Vtx × Fin 4 → Prop)
    (hRe : ∀ x y, R x y → ∃ e, src e = x.1 ∧ tgt e = y.1 ∧ y.2 = π e x.2) :
    ¬ (∀ x y : Vtx × Fin 4, Relation.ReflTransGen R x y) := by
  apply not_connected_of_consistent_label v₀ ℓ R
  intro v w j hvw
  obtain ⟨e, hs, ht, hj⟩ := hRe _ _ hvw
  simp only at hs ht hj
  rw [hj, ← ht, hℓ e, hs]

end ACResearch.Round47.StableC
