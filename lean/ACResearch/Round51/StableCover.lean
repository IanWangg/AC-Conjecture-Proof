/-
Round 51, `stable` track (research/round-51-stable.md, section 3.3): the covering identification behind Round 48's
certificate checker `round48_stable_bcheck.py`, i.e. why "the pullback of a Γ-set X to the Σ graph has more
components than Γ has orbits on X" means "ρ(H_Σ) has more orbits on X than ρ(Γ)", hence H_Σ ≠ Γ.

Round 49 (`ACResearch.Round49.StableD`) formalised the pullback count under "onto" with holonomies in `Perm X`.
Here the holonomies live in an arbitrary group (so in Γ itself), and the identification is made formal:

* `WalkHol R u w g`: a walk from `u` to `w` whose arc labels (in a group `M`) multiply to `g` (first arc first).
* `holSubgroup R hsym b₀`: the holonomies of closed walks at `b₀` form a subgroup of `M` (inverse arcs).
* `walkHol_map`: for `ρ : Γ →* M` and Γ-labelled arcs, the `M`-labelled walks of the image labels are exactly the
  images of Γ-labelled walks; `holSubgroup_map`: the holonomy subgroup of the image labels is `(holSubgroup).map ρ`.
* `compEquivOrbits` / `card_comp_eq_card_orbits` (the covering identification): for a connected graph with
  arcs labelled by permutations of `X`, the components of the pullback graph on `N × X` correspond bijectively to
  the orbits of the holonomy subgroup at any base node.
* `card_comp_eq_card_orbits_map`: with labels ρ(γ), the components are the orbits of ρ(H) on `X`, where `H` is the
  Γ-holonomy subgroup (for the Σ graph this is H_Σ by definition, Round 48 Lemma 1.2; for the singular graph it is
  all of Γ when closed walks at the base vertex represent every element of Γ).
* `ne_top_of_cert` (the checker's conclusion): if the Σ-pullback has more components than the G-pullback, then
  H_Σ ≠ ⊤ in Γ, i.e. π₁(Σ) → Γ is not onto — with the covering identification formal.
* `exists_split_orbit`: if H ≤ K ≤ Perm X and H has more orbits than K, some K-orbit is not an H-orbit: every
  certificate contains a transitive certificate of at most the same size (used to define the least degree d(P)).

Not formalised: that the graphs and labels are those of the polyhedron (Round 48 §1, the face tracer) and Theorem D's
topological direction.  No `sorry`, no `native_decide`.
-/
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.GroupTheory.GroupAction.Quotient
import Mathlib.Logic.Relation
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic

namespace ACResearch.Round51.StableCover

open Equiv Relation

section Walks

variable {N M : Type*} [Group M]

/-- `WalkHol R u w g`: some walk from `u` to `w` along arcs of `R` has holonomy `g` (the first arc is applied
first, so a walk `σ` then `τ` has holonomy `τ * σ`). -/
inductive WalkHol (R : N → N → M → Prop) : N → N → M → Prop
  | nil (u : N) : WalkHol R u u 1
  | cons {u v w : N} {σ τ : M} : R u v σ → WalkHol R v w τ → WalkHol R u w (τ * σ)

variable {R : N → N → M → Prop}

theorem WalkHol.single {u v : N} {σ : M} (h : R u v σ) : WalkHol R u v σ := by
  simpa using WalkHol.cons h (WalkHol.nil v)

theorem WalkHol.append {u v w : N} {f g : M} (h1 : WalkHol R u v f) (h2 : WalkHol R v w g) :
    WalkHol R u w (g * f) := by
  induction h1 with
  | nil u => simpa using h2
  | @cons u v' w' σ τ hσ _ ih =>
    have := WalkHol.cons hσ (ih h2)
    simpa [mul_assoc] using this

theorem WalkHol.reverse (hsym : ∀ u v σ, R u v σ → R v u σ⁻¹) {u w : N} {f : M}
    (h : WalkHol R u w f) : WalkHol R w u f⁻¹ := by
  induction h with
  | nil u => simpa using WalkHol.nil (R := R) u
  | @cons u v w σ τ hσ _ ih =>
    have h2 : WalkHol R v u σ⁻¹ := WalkHol.single (hsym _ _ _ hσ)
    simpa [mul_inv_rev] using ih.append h2

/-- The holonomies of closed walks at `b₀` form a subgroup (the graph has inverse arcs). -/
def holSubgroup (R : N → N → M → Prop) (hsym : ∀ u v σ, R u v σ → R v u σ⁻¹) (b₀ : N) : Subgroup M where
  carrier := {f | WalkHol R b₀ b₀ f}
  one_mem' := WalkHol.nil b₀
  mul_mem' := fun ha hb => WalkHol.append hb ha
  inv_mem' := fun ha => WalkHol.reverse hsym ha

theorem mem_holSubgroup (hsym : ∀ u v σ, R u v σ → R v u σ⁻¹) (b₀ : N) (f : M) :
    f ∈ holSubgroup R hsym b₀ ↔ WalkHol R b₀ b₀ f := Iff.rfl

/-- Image labels: an arc carries `ρ γ` when the Γ-graph has the arc with label `γ`. -/
def mapLabels {Γ : Type*} [Group Γ] (ρ : Γ →* M) (RΓ : N → N → Γ → Prop) : N → N → M → Prop :=
  fun u v σ => ∃ γ, RΓ u v γ ∧ σ = ρ γ

theorem mapLabels_symm {Γ : Type*} [Group Γ] (ρ : Γ →* M) {RΓ : N → N → Γ → Prop}
    (hsym : ∀ u v γ, RΓ u v γ → RΓ v u γ⁻¹) : ∀ u v σ, mapLabels ρ RΓ u v σ → mapLabels ρ RΓ v u σ⁻¹ := by
  rintro u v σ ⟨γ, hγ, rfl⟩
  exact ⟨γ⁻¹, hsym _ _ _ hγ, by simp⟩

/-- Walks of the image labels are images of Γ-walks, and conversely. -/
theorem walkHol_map {Γ : Type*} [Group Γ] (ρ : Γ →* M) (RΓ : N → N → Γ → Prop) {u w : N} {f : M} :
    WalkHol (mapLabels ρ RΓ) u w f ↔ ∃ γ, WalkHol RΓ u w γ ∧ f = ρ γ := by
  constructor
  · intro h
    induction h with
    | nil u => exact ⟨1, WalkHol.nil u, by simp⟩
    | @cons u v w σ τ hσ _ ih =>
      obtain ⟨γ₁, hγ₁, rfl⟩ := hσ
      obtain ⟨γ₂, hγ₂, rfl⟩ := ih
      exact ⟨γ₂ * γ₁, WalkHol.cons hγ₁ hγ₂, by simp⟩
  · rintro ⟨γ, hγ, rfl⟩
    induction hγ with
    | nil u => simpa using WalkHol.nil (R := mapLabels ρ RΓ) u
    | @cons u v w σ τ hσ _ ih =>
      have := WalkHol.cons (R := mapLabels ρ RΓ) ⟨σ, hσ, rfl⟩ ih
      simpa using this

/-- The holonomy subgroup of the image labels is the image of the Γ-holonomy subgroup. -/
theorem holSubgroup_map {Γ : Type*} [Group Γ] (ρ : Γ →* M) (RΓ : N → N → Γ → Prop)
    (hsym : ∀ u v γ, RΓ u v γ → RΓ v u γ⁻¹) (b₀ : N) :
    holSubgroup (mapLabels ρ RΓ) (mapLabels_symm ρ hsym) b₀ = (holSubgroup RΓ hsym b₀).map ρ := by
  ext f
  rw [mem_holSubgroup, walkHol_map, Subgroup.mem_map]
  constructor
  · rintro ⟨γ, hγ, rfl⟩
    exact ⟨γ, hγ, rfl⟩
  · rintro ⟨γ, hγ, rfl⟩
    exact ⟨γ, hγ, rfl⟩

end Walks

section Pullback

variable {N X : Type*}

/-- One step of the pullback graph on `N × X`. -/
def Step (R : N → N → Perm X → Prop) (a b : N × X) : Prop :=
  ∃ σ, R a.1 b.1 σ ∧ b.2 = σ a.2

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

/-- Two points of the fibre over `b₀` lie in one component of the pullback iff they lie in one orbit of the
holonomy subgroup at `b₀`. -/
theorem comp_rel_iff (R : N → N → Perm X → Prop) (hsym : ∀ u v σ, R u v σ → R v u σ⁻¹) (b₀ : N) (x y : X) :
    Quot.mk (Step R) (b₀, x) = Quot.mk (Step R) (b₀, y) ↔
      x ∈ MulAction.orbit (holSubgroup R hsym b₀) y := by
  rw [MulAction.mem_orbit_iff]
  constructor
  · intro h
    have h1 := Quot.eqvGen_exact h
    rw [eqvGen_iff_reach R hsym, reach_iff] at h1
    obtain ⟨f, hf, hy⟩ := h1
    refine ⟨⟨f⁻¹, (holSubgroup R hsym b₀).inv_mem hf⟩, ?_⟩
    simp only at hy
    simp [Subgroup.smul_def, hy]
  · rintro ⟨⟨f, hf⟩, hfx⟩
    apply Quot.eqvGen_sound
    rw [eqvGen_iff_reach R hsym, reach_iff]
    refine ⟨f⁻¹, (holSubgroup R hsym b₀).inv_mem hf, ?_⟩
    simp only
    rw [← hfx]
    simp [Subgroup.smul_def]

/-- **The covering identification.** For a connected graph with inverse arcs labelled by permutations of `X`, the
components of the pullback graph on `N × X` correspond bijectively to the orbits on `X` of the holonomy subgroup at
any base node `b₀`. -/
noncomputable def compEquivOrbits (R : N → N → Perm X → Prop) (hsym : ∀ u v σ, R u v σ → R v u σ⁻¹) (b₀ : N)
    (hconn : ∀ b, ∃ f, WalkHol R b₀ b f) :
    MulAction.orbitRel.Quotient (holSubgroup R hsym b₀) X ≃ Quot (Step R) := by
  let F : MulAction.orbitRel.Quotient (holSubgroup R hsym b₀) X → Quot (Step R) :=
    Quotient.lift (fun x => Quot.mk (Step R) (b₀, x)) (fun x y hxy => (comp_rel_iff R hsym b₀ x y).2 hxy)
  refine Equiv.ofBijective F ⟨?_, ?_⟩
  · intro c c'
    induction c using Quotient.inductionOn with
    | h x =>
    induction c' using Quotient.inductionOn with
    | h y =>
      intro h
      exact Quotient.sound ((comp_rel_iff R hsym b₀ x y).1 h)
  · intro c
    induction c using Quot.ind with
    | mk a =>
      obtain ⟨b, y⟩ := a
      obtain ⟨f, hf⟩ := hconn b
      refine ⟨Quotient.mk _ (f⁻¹ y), ?_⟩
      show Quot.mk (Step R) (b₀, f⁻¹ y) = Quot.mk (Step R) (b, y)
      apply Quot.eqvGen_sound
      rw [eqvGen_iff_reach R hsym, reach_iff]
      exact ⟨f, hf, by simp⟩

theorem card_comp_eq_card_orbits (R : N → N → Perm X → Prop) (hsym : ∀ u v σ, R u v σ → R v u σ⁻¹) (b₀ : N)
    (hconn : ∀ b, ∃ f, WalkHol R b₀ b f) :
    Nat.card (Quot (Step R)) = Nat.card (MulAction.orbitRel.Quotient (holSubgroup R hsym b₀) X) :=
  (Nat.card_congr (compEquivOrbits R hsym b₀ hconn)).symm

/-- With labels ρ(γ) coming from a group Γ, the components of the pullback are the orbits of ρ(H) on `X`, where `H`
is the subgroup of Γ formed by the holonomies of closed walks at `b₀` (for the Σ graph: H_Σ). -/
theorem card_comp_eq_card_orbits_map {Γ : Type*} [Group Γ] (ρ : Γ →* Perm X) (RΓ : N → N → Γ → Prop)
    (hsym : ∀ u v γ, RΓ u v γ → RΓ v u γ⁻¹) (b₀ : N) (hconn : ∀ b, ∃ γ, WalkHol RΓ b₀ b γ) :
    Nat.card (Quot (Step (mapLabels ρ RΓ))) =
      Nat.card (MulAction.orbitRel.Quotient ((holSubgroup RΓ hsym b₀).map ρ) X) := by
  have hconn' : ∀ b, ∃ f, WalkHol (mapLabels ρ RΓ) b₀ b f := by
    intro b
    obtain ⟨γ, hγ⟩ := hconn b
    exact ⟨ρ γ, (walkHol_map ρ RΓ).2 ⟨γ, hγ, rfl⟩⟩
  rw [card_comp_eq_card_orbits _ (mapLabels_symm ρ hsym) b₀ hconn', holSubgroup_map ρ RΓ hsym b₀]

/-- **The checker's conclusion, with the covering identification.**  Let Γ act on `X` through ρ, let the singular
graph (`RG`, base `v₀`) and the Σ graph (`RS`, base `b₀`) carry Γ-labels, both connected with inverse arcs, and let
every element of Γ be the holonomy of a closed walk of the singular graph at `v₀` (π₁(G, v₀) → Γ is onto).  If the
Σ-pullback of `X` has more components than the G-pullback, then the Σ-holonomy subgroup H_Σ is a proper subgroup
of Γ. -/
theorem ne_top_of_cert {Γ : Type*} [Group Γ] {B Vtx : Type*} (ρ : Γ →* Perm X)
    (RS : B → B → Γ → Prop) (RG : Vtx → Vtx → Γ → Prop)
    (hsymS : ∀ u v γ, RS u v γ → RS v u γ⁻¹) (hsymG : ∀ u v γ, RG u v γ → RG v u γ⁻¹)
    (b₀ : B) (v₀ : Vtx) (hconnS : ∀ b, ∃ γ, WalkHol RS b₀ b γ) (hconnG : ∀ v, ∃ γ, WalkHol RG v₀ v γ)
    (hgen : ∀ γ : Γ, WalkHol RG v₀ v₀ γ)
    (hcert : Nat.card (Quot (Step (mapLabels ρ RG))) < Nat.card (Quot (Step (mapLabels ρ RS)))) :
    holSubgroup RS hsymS b₀ ≠ ⊤ := by
  intro htop
  have hG : holSubgroup RG hsymG v₀ = ⊤ := by
    ext γ
    simp [mem_holSubgroup, hgen γ]
  rw [card_comp_eq_card_orbits_map ρ RG hsymG v₀ hconnG, card_comp_eq_card_orbits_map ρ RS hsymS b₀ hconnS,
    hG, htop] at hcert
  exact lt_irrefl _ hcert

end Pullback

section Split

variable {X : Type*}

/-- If `H ≤ K` and `H` has more orbits than `K`, then some `K`-orbit is not an `H`-orbit: a certificate always
contains a transitive certificate of at most the same size. -/
theorem exists_split_orbit (H K : Subgroup (Perm X)) (hHK : H ≤ K)
    (hcard : Nat.card (MulAction.orbitRel.Quotient K X) < Nat.card (MulAction.orbitRel.Quotient H X)) :
    ∃ x y : X, y ∈ MulAction.orbit K x ∧ y ∉ MulAction.orbit H x := by
  by_contra hno
  simp only [not_exists, not_and, not_not] at hno
  let F : MulAction.orbitRel.Quotient H X → MulAction.orbitRel.Quotient K X :=
    Quotient.map id (fun a b hab => by
      change a ∈ MulAction.orbit K b
      obtain ⟨h, rfl⟩ := MulAction.mem_orbit_iff.1 hab
      exact MulAction.mem_orbit_iff.2 ⟨⟨h.1, hHK h.2⟩, rfl⟩)
  have hinj : Function.Injective F := by
    intro c c'
    induction c using Quotient.inductionOn with
    | h a =>
    induction c' using Quotient.inductionOn with
    | h b =>
      intro hF
      have hk : a ∈ MulAction.orbit K b := Quotient.exact hF
      exact Quotient.sound (hno b a hk)
  have hsurj : Function.Surjective F := by
    intro c
    induction c using Quotient.inductionOn with
    | h a => exact ⟨Quotient.mk _ a, rfl⟩
  have := Nat.card_congr (Equiv.ofBijective F ⟨hinj, hsurj⟩)
  omega

end Split

end ACResearch.Round51.StableCover

#print axioms ACResearch.Round51.StableCover.holSubgroup_map
#print axioms ACResearch.Round51.StableCover.comp_rel_iff
#print axioms ACResearch.Round51.StableCover.compEquivOrbits
#print axioms ACResearch.Round51.StableCover.card_comp_eq_card_orbits
#print axioms ACResearch.Round51.StableCover.card_comp_eq_card_orbits_map
#print axioms ACResearch.Round51.StableCover.ne_top_of_cert
#print axioms ACResearch.Round51.StableCover.exists_split_orbit
