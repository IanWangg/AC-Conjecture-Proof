/-
Round 49, `stable` track (research/round-49-stable.md, section 5): the combinatorial side of Theorem D
(research/round-48-stable.md), i.e. why an accepted line of the boundary checker `round48_stable_bcheck.py` proves
that π₁(Σ) → Γ(P) is not onto.

Setting (voltage graphs).  A finite set `X` (the Γ-set of the certificate) and two graphs whose arcs carry
permutations of `X`:
* the singular graph `G` of P, nodes `Vtx`, arcs `RG u v σ` (σ = ρ(e) for an edge e traversed from u to v);
* the triangle graph of Σ = ∂N(P), nodes `B` (triangles (v, i)), arcs `RS b b' σ`, lying over arcs of `G`
  (`p : B → Vtx`, (v, i) ↦ v) with the same label.
A walk transports the fibre `X` by the product of its labels (`WalkHol`, first arc applied first).  The checker
counts the components of the two pullback (cover) graphs on `Vtx × X` and `B × X` (steps (u, x) → (v, σ x)); for a
homomorphism ρ : Γ → Sym(X) the components over `G` are the Γ-orbits on X.

* `reach_iff`: reachability in a pullback graph = existence of a walk with the right holonomy.
* `WalkHol.append`, `WalkHol.reverse`, `WalkHol.proj`: concatenation, reversal (arcs with inverse arcs), projection.
* `lift_of_onto`: if every holonomy of a closed `G`-walk at v₀ = p b₀ is the holonomy of a closed `Σ`-walk at b₀
  (this is what "π₁(Σ) → Γ onto" gives for the images in Sym(X)) and Σ is connected, then every `G`-walk between
  p b and p b' lifts, with the same holonomy, to a `Σ`-walk from b to b'.
* `card_le_of_onto` (Theorem D, (iv) ⇒ (iv′), combinatorial core): under these hypotheses the pullback over Σ has
  at most as many components as the pullback over G.
* `not_onto_of_cert`: the checker's acceptance condition (more components over Σ than over G) refutes ontoness.

The topological identification of `RS` with Σ and of the `G`-cover with the Γ-orbits (covering theory, Round 48 §1)
is not formalised.  No `sorry`, no `native_decide`.
-/
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.Logic.Relation
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic

namespace ACResearch.Round49.StableD

open Equiv Relation

variable {N X : Type*}

/-- `WalkHol R u w f`: some walk from `u` to `w` along arcs of `R` transports the fibre by `f`
(the first arc is applied first). -/
inductive WalkHol (R : N → N → Perm X → Prop) : N → N → Perm X → Prop
  | nil (u : N) : WalkHol R u u 1
  | cons {u v w : N} {σ τ : Perm X} : R u v σ → WalkHol R v w τ → WalkHol R u w (τ * σ)

/-- One step of the pullback graph on `N × X`. -/
def Step (R : N → N → Perm X → Prop) (a b : N × X) : Prop :=
  ∃ σ, R a.1 b.1 σ ∧ b.2 = σ a.2

theorem WalkHol.single {R : N → N → Perm X → Prop} {u v : N} {σ : Perm X} (h : R u v σ) :
    WalkHol R u v σ := by
  simpa using WalkHol.cons h (WalkHol.nil v)

theorem WalkHol.append {R : N → N → Perm X → Prop} {u v w : N} {f g : Perm X}
    (h1 : WalkHol R u v f) (h2 : WalkHol R v w g) : WalkHol R u w (g * f) := by
  induction h1 with
  | nil u => simpa using h2
  | @cons u v' w' σ τ hσ _ ih =>
    have := WalkHol.cons hσ (ih h2)
    simpa [mul_assoc] using this

theorem WalkHol.reverse {R : N → N → Perm X → Prop}
    (hsym : ∀ u v σ, R u v σ → R v u σ⁻¹) {u w : N} {f : Perm X}
    (h : WalkHol R u w f) : WalkHol R w u f⁻¹ := by
  induction h with
  | nil u => simpa using WalkHol.nil (R := R) u
  | @cons u v w σ τ hσ _ ih =>
    have h2 : WalkHol R v u σ⁻¹ := WalkHol.single (hsym _ _ _ hσ)
    simpa [mul_inv_rev] using ih.append h2

/-- Walks of a graph lying over another graph (same labels) project. -/
theorem WalkHol.proj {B Vtx : Type*} {RS : B → B → Perm X → Prop} {RG : Vtx → Vtx → Perm X → Prop}
    (p : B → Vtx) (hp : ∀ b b' σ, RS b b' σ → RG (p b) (p b') σ) {b b' : B} {f : Perm X}
    (h : WalkHol RS b b' f) : WalkHol RG (p b) (p b') f := by
  induction h with
  | nil u => exact WalkHol.nil _
  | cons hσ _ ih => exact WalkHol.cons (hp _ _ _ hσ) ih

/-- Reachability in the pullback graph is the existence of a walk with the right holonomy. -/
theorem reach_iff (R : N → N → Perm X → Prop) (a b : N × X) :
    ReflTransGen (Step R) a b ↔ ∃ f, WalkHol R a.1 b.1 f ∧ b.2 = f a.2 := by
  constructor
  · intro h
    induction h using ReflTransGen.head_induction_on with
    | refl => exact ⟨1, WalkHol.nil _, rfl⟩
    | head hac _ ih =>
      obtain ⟨σ, hσ, hx⟩ := hac
      obtain ⟨f, hf, hy⟩ := ih
      refine ⟨f * σ, WalkHol.cons hσ hf, ?_⟩
      rw [hy, hx, Perm.mul_apply]
  · rintro ⟨f, hf, hy⟩
    obtain ⟨u, x⟩ := a
    obtain ⟨w, y⟩ := b
    simp only at hf hy
    subst hy
    induction hf generalizing x with
    | nil u => simpa using ReflTransGen.refl
    | @cons u v w σ τ hσ _ ih =>
      have h1 : Step R (u, x) (v, σ x) := ⟨σ, hσ, rfl⟩
      exact ReflTransGen.head h1 (by simpa [Perm.mul_apply] using ih (σ x))

/-- With inverse arcs, the equivalence closure of the pullback step is plain reachability. -/
theorem eqvGen_iff_reach (R : N → N → Perm X → Prop) (hsym : ∀ u v σ, R u v σ → R v u σ⁻¹)
    (a b : N × X) : EqvGen (Step R) a b ↔ ReflTransGen (Step R) a b := by
  constructor
  · intro h
    induction h with
    | rel x y hxy => exact ReflTransGen.single hxy
    | refl x => exact ReflTransGen.refl
    | symm x y _ ih =>
      obtain ⟨f, hf, hy⟩ := (reach_iff R x y).1 ih
      refine (reach_iff R y x).2 ⟨f⁻¹, hf.reverse hsym, ?_⟩
      simp [hy]
    | trans x y z _ _ ih1 ih2 => exact ih1.trans ih2
  · exact fun h => reflTransGen_le_eqvGen (Step R) a b h

section Lift

variable {B Vtx : Type*} (RS : B → B → Perm X → Prop) (RG : Vtx → Vtx → Perm X → Prop) (p : B → Vtx)

/-- Lifting: if closed `G`-walks at `p b₀` have the holonomies of closed `Σ`-walks at `b₀` ("onto") and `Σ` is
connected, every `G`-walk from `p b` to `p b'` has the holonomy of a `Σ`-walk from `b` to `b'`. -/
theorem lift_of_onto (hp : ∀ b b' σ, RS b b' σ → RG (p b) (p b') σ)
    (hsymS : ∀ b b' σ, RS b b' σ → RS b' b σ⁻¹) (hsymG : ∀ u v σ, RG u v σ → RG v u σ⁻¹)
    (b₀ : B) (hconn : ∀ b, ∃ f, WalkHol RS b₀ b f)
    (honto : ∀ g, WalkHol RG (p b₀) (p b₀) g → WalkHol RS b₀ b₀ g)
    {b b' : B} {g : Perm X} (hg : WalkHol RG (p b) (p b') g) : WalkHol RS b b' g := by
  obtain ⟨f₁, h₁⟩ := hconn b
  obtain ⟨f₂, h₂⟩ := hconn b'
  have hG : WalkHol RG (p b₀) (p b₀) (f₂⁻¹ * (g * f₁)) :=
    ((h₁.proj p hp).append hg).append ((h₂.proj p hp).reverse hsymG)
  have hS := honto _ hG
  have h := ((h₁.reverse hsymS).append hS).append h₂
  simpa [mul_assoc] using h

/-- Theorem D, (iv) ⇒ (iv′), combinatorial core: under "onto", the pullback over Σ has at most as many components
as the pullback over G. -/
theorem card_le_of_onto [Finite Vtx] [Finite X] (hp : ∀ b b' σ, RS b b' σ → RG (p b) (p b') σ)
    (hsymS : ∀ b b' σ, RS b b' σ → RS b' b σ⁻¹) (hsymG : ∀ u v σ, RG u v σ → RG v u σ⁻¹)
    (b₀ : B) (hconn : ∀ b, ∃ f, WalkHol RS b₀ b f)
    (honto : ∀ g, WalkHol RG (p b₀) (p b₀) g → WalkHol RS b₀ b₀ g) :
    Nat.card (Quot (Step RS)) ≤ Nat.card (Quot (Step RG)) := by
  -- the projection of components (b, x) ↦ (p b, x)
  let F : Quot (Step RS) → Quot (Step RG) :=
    Quot.lift (fun a => Quot.mk _ (p a.1, a.2)) (fun a a' h => by
      obtain ⟨σ, hσ, hx⟩ := h
      exact Quot.sound ⟨σ, hp _ _ _ hσ, hx⟩)
  have hF : Function.Injective F := by
    intro c c'
    induction c using Quot.ind with
    | mk a =>
    induction c' using Quot.ind with
    | mk a' =>
      intro h
      have h1 := Quot.eqvGen_exact h
      rw [eqvGen_iff_reach RG hsymG, reach_iff] at h1
      obtain ⟨g, hg, hy⟩ := h1
      have hS := lift_of_onto RS RG p hp hsymS hsymG b₀ hconn honto hg
      exact Quot.eqvGen_sound ((eqvGen_iff_reach RS hsymS a a').2 ((reach_iff RS a a').2 ⟨g, hS, hy⟩))
  exact Nat.card_le_card_of_injective F hF

/-- The checker's acceptance condition refutes "onto": more components over Σ than over G. -/
theorem not_onto_of_cert [Finite Vtx] [Finite X] (hp : ∀ b b' σ, RS b b' σ → RG (p b) (p b') σ)
    (hsymS : ∀ b b' σ, RS b b' σ → RS b' b σ⁻¹) (hsymG : ∀ u v σ, RG u v σ → RG v u σ⁻¹)
    (b₀ : B) (hconn : ∀ b, ∃ f, WalkHol RS b₀ b f)
    (hcert : Nat.card (Quot (Step RG)) < Nat.card (Quot (Step RS))) :
    ¬ ∀ g, WalkHol RG (p b₀) (p b₀) g → WalkHol RS b₀ b₀ g := by
  intro honto
  have := card_le_of_onto RS RG p hp hsymS hsymG b₀ hconn honto
  omega

end Lift

/-! ### Small Γ-sets are affine (section 4 of the report)

Every permutation of `ZMod 2 × ZMod 2` preserves three-term sums, i.e. is an affine map of 𝔽₂² (S₄ ≅ AGL(2, 2)),
and every permutation of `ZMod 3` is affine (S₃ ≅ AGL(1, 3)).  So every Γ-set of size 3 or 4 is an affine action
over 𝔽₃ or 𝔽₂², and the degree-≤ 4 boundary certificates are affine (fixed-point / translation) obstructions. -/

theorem perm_F2sq_affine :
    ∀ σ : Perm (ZMod 2 × ZMod 2), ∀ x y z, σ (x + y + z) = σ x + σ y + σ z := by
  decide

theorem perm_F3_affine :
    ∀ σ : Perm (ZMod 3), ∀ x y, σ (-x - y) = -σ x - σ y := by
  decide

end ACResearch.Round49.StableD

#print axioms ACResearch.Round49.StableD.reach_iff
#print axioms ACResearch.Round49.StableD.lift_of_onto
#print axioms ACResearch.Round49.StableD.card_le_of_onto
#print axioms ACResearch.Round49.StableD.not_onto_of_cert
#print axioms ACResearch.Round49.StableD.perm_F2sq_affine
#print axioms ACResearch.Round49.StableD.perm_F3_affine
