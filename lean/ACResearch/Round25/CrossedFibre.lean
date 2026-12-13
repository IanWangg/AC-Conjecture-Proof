import Mathlib

/-!
# Round 25, track `crossed`: crossed modules over free groups are fibre products

This file formalizes the group-theoretic core of Theorem A of `research/round-25-crossed.md`.

Let `d : C →* F` be a homomorphism whose kernel is central and whose target `F` is a free group.
This covers every crossed module over a free group (the Peiffer identity makes `ker d` central,
see `IsCrossedModule.ker_le_center`), in particular Whitehead's free crossed module
`C(R) → F(X)` of a presentation `⟨X | R⟩`, whose kernel is `π₂` of the presentation complex.

Main results (all proved, no `sorry`, no `native_decide`):

* `ker_inf_commutator_eq_bot`: `ker d ⊓ [C, C] = ⊥` (the image `N = d(C)` is free by
  Nielsen–Schreier, so `C → N` splits and the central kernel meets `[C, C]` trivially);
* `fibre_injective`: `c ↦ (d c, [c]) : C → F × C^{ab}` is injective;
* `fibre_surjective`: its image is the full fibre product `N ×_{N^{ab}} C^{ab}`
  (this direction holds for any homomorphism);
* `family_ext`: a family in `C` (for instance a basis of a free crossed module) is determined
  by its boundaries together with its image in `C^{ab}`;
* `hom_ext_of_abelianization`: two homomorphisms into `C` that agree after composing with `d`
  and agree on abelianizations are equal.  In particular an automorphism of a crossed module over
  a free group that lies over the identity of `F` is determined by its (linear) action on `C^{ab}`.

Consequence (see the report): any invariant of bases of free crossed modules over free groups is a
function of the relator tuple `d ∘ ρ` together with the linear data `[ρ] ∈ C^{ab}`; there is no
additional "non-abelian torsion".
-/

namespace ACResearch.Round25.Crossed

open Subgroup
open scoped commutatorElement

universe u

section Central

variable {C : Type*} [Group C]

/-- A commutator does not change if the left entry is multiplied by a central element. -/
theorem commutatorElement_mul_central_left (x y a : C) (ha : a ∈ center C) :
    ⁅x * a, y⁆ = ⁅x, y⁆ := by
  rw [mem_center_iff] at ha
  simp only [commutatorElement_def]
  calc x * a * y * (x * a)⁻¹ * y⁻¹ = x * (a * y) * a⁻¹ * x⁻¹ * y⁻¹ := by group
    _ = x * (y * a) * a⁻¹ * x⁻¹ * y⁻¹ := by rw [← ha y]
    _ = x * y * x⁻¹ * y⁻¹ := by group

/-- A commutator does not change if the right entry is multiplied by a central element. -/
theorem commutatorElement_mul_central_right (x y b : C) (hb : b ∈ center C) :
    ⁅x, y * b⁆ = ⁅x, y⁆ := by
  rw [mem_center_iff] at hb
  simp only [commutatorElement_def]
  calc x * (y * b) * x⁻¹ * (y * b)⁻¹ = x * y * (b * x⁻¹) * b⁻¹ * y⁻¹ := by group
    _ = x * y * (x⁻¹ * b) * b⁻¹ * y⁻¹ := by rw [← hb x⁻¹]
    _ = x * y * x⁻¹ * y⁻¹ := by group

/-- **Split central extensions.**  If `d : C →* N` has a homomorphic section and central
kernel, then the kernel meets the commutator subgroup trivially. -/
theorem ker_inf_commutator_eq_bot_of_section {N : Type*} [Group N] (d : C →* N) (s : N →* C)
    (hs : ∀ n, d (s n) = n) (hcent : d.ker ≤ center C) :
    d.ker ⊓ commutator C = ⊥ := by
  -- every commutator is fixed by `s ∘ d`
  have key : ∀ g h : C, s (d ⁅g, h⁆) = ⁅g, h⁆ := by
    intro g h
    have ha : (s (d g))⁻¹ * g ∈ center C := hcent (by
      rw [MonoidHom.mem_ker, map_mul, map_inv, hs, inv_mul_cancel])
    have hb : (s (d h))⁻¹ * h ∈ center C := hcent (by
      rw [MonoidHom.mem_ker, map_mul, map_inv, hs, inv_mul_cancel])
    calc s (d ⁅g, h⁆) = ⁅s (d g), s (d h)⁆ := by
          rw [map_commutatorElement, map_commutatorElement]
      _ = ⁅s (d g) * ((s (d g))⁻¹ * g), s (d h) * ((s (d h))⁻¹ * h)⁆ := by
          rw [commutatorElement_mul_central_left _ _ _ ha,
            commutatorElement_mul_central_right _ _ _ hb]
      _ = ⁅g, h⁆ := by rw [mul_inv_cancel_left, mul_inv_cancel_left]
  have hEq : Set.EqOn (s.comp d) (MonoidHom.id C) (commutatorSet C) := by
    intro x hx
    obtain ⟨g, h, rfl⟩ := (mem_commutatorSet_iff).mp hx
    simpa using key g h
  have hfix : ∀ x ∈ commutator C, s (d x) = x := by
    intro x hx
    rw [commutator_eq_closure] at hx
    simpa using MonoidHom.eqOn_closure hEq hx
  rw [eq_bot_iff]
  intro x hx
  rw [mem_inf] at hx
  have h1 : s (d x) = x := hfix x hx.2
  have h2 : d x = 1 := hx.1
  rw [mem_bot, ← h1, h2, map_one]

/-- A surjection onto a free group has a homomorphic section. -/
theorem exists_section_of_surjective {N : Type*} [Group N] [IsFreeGroup N] (d : C →* N)
    (hd : Function.Surjective d) : ∃ s : N →* C, ∀ n, d (s n) = n := by
  choose t ht using fun a : IsFreeGroup.Generators N => hd (IsFreeGroup.of a)
  refine ⟨IsFreeGroup.lift t, ?_⟩
  have hcomp : d.comp (IsFreeGroup.lift t) = MonoidHom.id N := by
    apply IsFreeGroup.ext_hom
    intro a
    simp [ht]
  intro n
  simpa using DFunLike.congr_fun hcomp n

end Central

section Free

variable {F : Type u} [Group F] [IsFreeGroup F] {C : Type*} [Group C]

/-- **Theorem A (core).**  If `d : C →* F` has central kernel and `F` is free, then
`ker d ⊓ [C, C] = ⊥`.  (For a free crossed module: `π₂ ∩ [C, C] = 1`.) -/
theorem ker_inf_commutator_eq_bot (d : C →* F) (hcent : d.ker ≤ center C) :
    d.ker ⊓ commutator C = ⊥ := by
  obtain ⟨s, hs⟩ := exists_section_of_surjective d.rangeRestrict d.rangeRestrict_surjective
  rw [← MonoidHom.ker_rangeRestrict d] at hcent ⊢
  exact ker_inf_commutator_eq_bot_of_section d.rangeRestrict s hs hcent

/-- **Theorem A (injectivity).**  `c ↦ (d c, [c])` is injective. -/
theorem fibre_injective (d : C →* F) (hcent : d.ker ≤ center C) :
    Function.Injective (fun c : C => (d c, Group.Abelianization.of c)) := by
  intro c c' h
  simp only [Prod.mk.injEq] at h
  obtain ⟨h1, h2⟩ := h
  have hmem : c'⁻¹ * c ∈ d.ker ⊓ commutator C := by
    rw [mem_inf]
    refine ⟨?_, ?_⟩
    · rw [MonoidHom.mem_ker, map_mul, map_inv, h1, inv_mul_cancel]
    · rw [← Group.Abelianization.ker_of, MonoidHom.mem_ker, map_mul, map_inv, h2, inv_mul_cancel]
  rw [ker_inf_commutator_eq_bot d hcent, mem_bot] at hmem
  exact (inv_mul_eq_one.mp hmem).symm

/-- A family in `C` (e.g. a basis of a free crossed module) is determined by its boundaries and
its abelianization. -/
theorem family_ext (d : C →* F) (hcent : d.ker ≤ center C) {ι : Type*} (ρ ρ' : ι → C)
    (h1 : ∀ i, d (ρ i) = d (ρ' i))
    (h2 : ∀ i, Group.Abelianization.of (ρ i) = Group.Abelianization.of (ρ' i)) : ρ = ρ' := by
  funext i
  apply fibre_injective d hcent
  show (d (ρ i), Group.Abelianization.of (ρ i)) = (d (ρ' i), Group.Abelianization.of (ρ' i))
  rw [h1 i, h2 i]

/-- Homomorphisms into `C` lying over the same map to `F` and inducing the same map on
abelianizations are equal.  With `D = C`, `β = id`: an endomorphism of a crossed module over a
free group that lies over `id_F` and induces the identity on `C^{ab}` is the identity. -/
theorem hom_ext_of_abelianization (d : C →* F) (hcent : d.ker ≤ center C) {D : Type*} [Group D]
    (α β : D →* C) (hd : d.comp α = d.comp β)
    (hab : Group.Abelianization.map α = Group.Abelianization.map β) : α = β := by
  ext x
  apply fibre_injective d hcent
  show (d (α x), Group.Abelianization.of (α x)) = (d (β x), Group.Abelianization.of (β x))
  have e1 : d (α x) = d (β x) := by simpa using DFunLike.congr_fun hd x
  have e2 : Group.Abelianization.of (α x) = Group.Abelianization.of (β x) := by
    have := DFunLike.congr_fun hab (Group.Abelianization.of x)
    simpa [Group.Abelianization.map_of] using this
  rw [e1, e2]

end Free

section Surjective

variable {C N : Type*} [Group C] [Group N]

/-- The image of `c ↦ (d c, [c])` is the whole fibre product: given `n` in the image of `d`
and `a ∈ C^{ab}` with the same image in `(d C)^{ab}`, some `c` realizes both.
(No freeness or centrality is needed for this direction.) -/
theorem fibre_surjective (d : C →* N) (n : d.range) (a : Group.Abelianization C)
    (h : Group.Abelianization.map d.rangeRestrict a = Group.Abelianization.of n) :
    ∃ c : C, d.rangeRestrict c = n ∧ Group.Abelianization.of c = a := by
  obtain ⟨c₀, hc₀⟩ := d.rangeRestrict_surjective n
  have hk : a * (Group.Abelianization.of c₀)⁻¹ ∈ (Group.Abelianization.map d.rangeRestrict).ker := by
    rw [MonoidHom.mem_ker, map_mul, map_inv, h, Group.Abelianization.map_of, hc₀, mul_inv_cancel]
  rw [Group.Abelianization.ker_map] at hk
  obtain ⟨x, hx, hxa⟩ := hk
  -- `d x ∈ [N', N']`; lift it to a commutator element of `C`
  have hx' : d.rangeRestrict x ∈ (commutator C).map d.rangeRestrict := by
    rw [map_commutator_of_surjective d.rangeRestrict_surjective]
    exact hx
  obtain ⟨y, hy, hyx⟩ := hx'
  refine ⟨(y⁻¹ * x) * c₀, ?_, ?_⟩
  · rw [map_mul, map_mul, map_inv, hyx, inv_mul_cancel, one_mul, hc₀]
  · have hy1 : Group.Abelianization.of y = 1 := by
      rw [← MonoidHom.mem_ker, Group.Abelianization.ker_of]
      exact hy
    rw [map_mul, map_mul, map_inv, hy1, inv_one, one_mul, hxa, inv_mul_cancel_right]

end Surjective

section CrossedModule

/-- Minimal crossed-module axioms: `F` acts on `C` by automorphisms, `d` is equivariant, and the
Peiffer identity holds. -/
structure IsCrossedModule {C F : Type*} [Group C] [Group F] (d : C →* F) (act : F →* MulAut C) :
    Prop where
  equivariant : ∀ (f : F) (c : C), d (act f c) = f * d c * f⁻¹
  peiffer : ∀ c c' : C, act (d c) c' = c * c' * c⁻¹

/-- In a crossed module the kernel of the boundary is central (Peiffer identity). -/
theorem IsCrossedModule.ker_le_center {C F : Type*} [Group C] [Group F] {d : C →* F}
    {act : F →* MulAut C} (hX : IsCrossedModule d act) : d.ker ≤ center C := by
  intro a ha
  rw [mem_center_iff]
  intro g
  have h := hX.peiffer a g
  rw [MonoidHom.mem_ker.mp ha, map_one, MulAut.one_apply] at h
  -- h : g = a * g * a⁻¹
  have h' : g * a = a * g * a⁻¹ * a := by rw [← h]
  rw [h']
  group

/-- **Theorem A for crossed modules over free groups**: `π₂ ∩ [C, C] = 1` and
`C ↪ F × C^{ab}`. -/
theorem IsCrossedModule.fibre_injective {C : Type*} {F : Type u} [Group C] [Group F]
    [IsFreeGroup F] {d : C →* F} {act : F →* MulAut C} (hX : IsCrossedModule d act) :
    d.ker ⊓ commutator C = ⊥ ∧ Function.Injective (fun c : C => (d c, Group.Abelianization.of c)) :=
  ⟨ker_inf_commutator_eq_bot d hX.ker_le_center, Crossed.fibre_injective d hX.ker_le_center⟩

end CrossedModule

end ACResearch.Round25.Crossed

-- Axiom audit (expected: propext, Classical.choice, Quot.sound only).
#print axioms ACResearch.Round25.Crossed.ker_inf_commutator_eq_bot
#print axioms ACResearch.Round25.Crossed.fibre_injective
#print axioms ACResearch.Round25.Crossed.fibre_surjective
#print axioms ACResearch.Round25.Crossed.family_ext
#print axioms ACResearch.Round25.Crossed.hom_ext_of_abelianization
#print axioms ACResearch.Round25.Crossed.IsCrossedModule.fibre_injective
