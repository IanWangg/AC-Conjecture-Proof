/-
Round 50, `stable` track (research/round-50-stable.md, section 1): the group-theoretic core of the completeness of
finite certificates.

Setting.  For a contractible special polyhedron P with tw(P) ≥ 1, Γ = Γ(P) = π₁(N°) where N° is a compact
3-manifold with ∂N° = Σ ⊔ (k projective planes) and Σ connected (Rounds 36, 47, 48); H_Σ ≤ Γ is the image of
π₁(Σ).  The double D = N° ∪_Σ N°′ has π₁(D) = Γ ∗_{H_Σ} Γ (van Kampen: the pushout of Γ ← π₁(Σ) → Γ depends only on
the common image H_Σ), and π₁(D) is residually finite (external: compact 3-manifold groups are residually finite).
The theorem below is the purely algebraic step: if the double `G ∗_H G` of a group along a subgroup is residually
finite, then `H` is separable in `G` (closed in the profinite topology), and every `g ∉ H` is detected by a finite
`G`-set on which `H` fixes a point that `g` moves (`cert_of_separable`): exactly a finite certificate in the sense of
Theorem D (iv′) (Round 48).  The amalgam facts used are Mathlib's `Monoid.PushoutI.of_injective` and
`Monoid.PushoutI.inf_of_range_eq_base_range` (normal forms).

* `ResFin D`: every non-trivial element of `D` survives in a finite quotient.
* `Separable H`: every `g ∉ H` is separated from `H` in a finite quotient of `G`.
* `fold`: the folding map `G ∗_H G → G` (identity on both copies); `fold_of`.
* `of_false_ne_of_true`: for `g ∉ H` the two copies of `g` differ in `G ∗_H G`.
* `separable_of_double`: `ResFin (G ∗_H G) → Separable H` (Long–Niblo's doubling argument, for the image subgroup).
* `cert_of_separable`: `Separable H`, `g ∉ H` ⟹ a finite set `X`, an action `σ : G →* Perm X`, a point `x₀` fixed
  by `H` and moved by `g`.
* `cert_of_double`: the composite, the form used in the report.
* `resFin_of_finiteIndex`: a group with a residually finite subgroup of finite index is residually finite (from
  the orientation double cover of the doubled 3-manifold to the double itself).
* `cert_of_double_cover`: the full algebraic chain — a residually finite finite-index subgroup of `G ∗_H G` gives
  a finite certificate for every `g ∉ H`.

Every proof below is complete and kernel-checked; the `#print axioms` lines at the end list only the standard
axioms (propext, Classical.choice, Quot.sound).
-/
import Mathlib.GroupTheory.PushoutI
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.GroupTheory.QuotientGroup.Basic
import Mathlib.Tactic

namespace ACResearch.Round50.StableSep

open Monoid

/-- Residual finiteness: every non-trivial element survives in some finite quotient. -/
def ResFin (D : Type) [Group D] : Prop :=
  ∀ x : D, x ≠ 1 → ∃ (Q : Type) (_ : Group Q) (_ : Finite Q) (q : D →* Q), q x ≠ 1

/-- `H` is separable in `G`: every element outside `H` is separated from `H` in a finite quotient. -/
def Separable {G : Type} [Group G] (H : Subgroup G) : Prop :=
  ∀ g : G, g ∉ H → ∃ (Q : Type) (_ : Group Q) (_ : Finite Q) (q : G →* Q), ∀ h ∈ H, q h ≠ q g

variable {G : Type} [Group G]

/-- The double of `G` along `H`: the amalgamated product `G ∗_H G` (two copies indexed by `Bool`). -/
abbrev Double (H : Subgroup G) : Type :=
  PushoutI (G := fun _ : Bool => G) (fun _ : Bool => H.subtype)

/-- The folding map `G ∗_H G → G`, the identity on both copies. -/
def fold (H : Subgroup G) : Double H →* G :=
  PushoutI.lift (fun _ => MonoidHom.id G) H.subtype (fun _ => by ext; rfl)

theorem fold_of (H : Subgroup G) (i : Bool) (g : G) :
    fold H (PushoutI.of (φ := fun _ : Bool => H.subtype) i g) = g := by
  simp [fold, PushoutI.lift_of]

/-- Both copies of an element of `H` are the same element of the double. -/
theorem of_eq_of_mem (H : Subgroup G) (h : G) (hh : h ∈ H) :
    PushoutI.of (φ := fun _ : Bool => H.subtype) false h =
      PushoutI.of (φ := fun _ : Bool => H.subtype) true h := by
  have e1 := PushoutI.of_apply_eq_base (fun _ : Bool => H.subtype) false ⟨h, hh⟩
  have e2 := PushoutI.of_apply_eq_base (fun _ : Bool => H.subtype) true ⟨h, hh⟩
  simp only [Subgroup.coe_subtype] at e1 e2
  rw [e1, e2]

/-- For `g ∉ H` the two copies of `g` are different elements of `G ∗_H G` (normal form theorem). -/
theorem of_false_ne_of_true (H : Subgroup G) (g : G) (hg : g ∉ H) :
    PushoutI.of (φ := fun _ : Bool => H.subtype) false g ≠
      PushoutI.of (φ := fun _ : Bool => H.subtype) true g := by
  intro heq
  have hinj : ∀ i : Bool, Function.Injective ((fun _ : Bool => H.subtype) i) :=
    fun _ => H.subtype_injective
  have hmem : PushoutI.of (φ := fun _ : Bool => H.subtype) false g ∈
      (PushoutI.of (φ := fun _ : Bool => H.subtype) false).range ⊓
        (PushoutI.of (φ := fun _ : Bool => H.subtype) true).range :=
    ⟨⟨g, rfl⟩, ⟨g, heq.symm⟩⟩
  rw [PushoutI.inf_of_range_eq_base_range hinj (i := false) (j := true) (by decide)] at hmem
  obtain ⟨h, hh⟩ := hmem
  rw [← PushoutI.of_apply_eq_base (fun _ : Bool => H.subtype) false h] at hh
  have := PushoutI.of_injective hinj false hh
  simp only [Subgroup.coe_subtype] at this
  exact hg (this ▸ h.2)

/-- **Doubling argument.**  If the double `G ∗_H G` is residually finite, `H` is separable in `G`.
(The finite quotient is `g ↦ (q (of false g), q (of true g))` for a finite quotient `q` of the double separating
the two copies of `g`.) -/
theorem separable_of_double (H : Subgroup G) (hD : ResFin (Double H)) : Separable H := by
  intro g hg
  set φ : Bool → (H →* G) := fun _ => H.subtype
  have hne := of_false_ne_of_true H g hg
  have hx : (PushoutI.of (φ := φ) false g)⁻¹ * PushoutI.of (φ := φ) true g ≠ 1 := by
    intro h1
    apply hne
    rw [inv_mul_eq_one] at h1
    exact h1
  obtain ⟨Q, iQ, fQ, q, hq⟩ := hD _ hx
  refine ⟨Q × Q, inferInstance, inferInstance,
    (q.comp (PushoutI.of (φ := φ) false)).prod (q.comp (PushoutI.of (φ := φ) true)), ?_⟩
  intro h hh heq
  have e := of_eq_of_mem H h hh
  simp only [MonoidHom.prod_apply, MonoidHom.coe_comp, Function.comp_apply, Prod.mk.injEq] at heq
  obtain ⟨h1, h2⟩ := heq
  apply hq
  rw [map_mul, map_inv, ← h1, ← h2, e, inv_mul_cancel]

/-- A separating finite quotient gives a finite certificate: a finite `G`-set with a point fixed by `H` and moved by
`g` (so `H` is not transitive on the `G`-orbit of that point, which has at least two elements). -/
theorem cert_of_separable (H : Subgroup G) (hS : Separable H) (g : G) (hg : g ∉ H) :
    ∃ (X : Type) (_ : Finite X) (σ : G →* Equiv.Perm X) (x₀ : X),
      (∀ h ∈ H, σ h x₀ = x₀) ∧ σ g x₀ ≠ x₀ := by
  obtain ⟨Q, iQ, fQ, q, hq⟩ := hS g hg
  let K : Subgroup Q := H.map q
  refine ⟨Q ⧸ K, inferInstance, MulAction.toPermHom Q (Q ⧸ K) |>.comp q, (QuotientGroup.mk 1 : Q ⧸ K), ?_, ?_⟩
  · intro h hh
    simp only [MonoidHom.coe_comp, Function.comp_apply, MulAction.toPermHom_apply,
      MulAction.toPerm_apply, MulAction.Quotient.smul_mk]
    rw [smul_eq_mul, mul_one, QuotientGroup.eq, mul_one]
    exact K.inv_mem (Subgroup.mem_map.2 ⟨h, hh, rfl⟩)
  · simp only [MonoidHom.coe_comp, Function.comp_apply, MulAction.toPermHom_apply,
      MulAction.toPerm_apply, MulAction.Quotient.smul_mk]
    intro h1
    rw [smul_eq_mul, mul_one, QuotientGroup.eq, mul_one] at h1
    have h2 := K.inv_mem h1
    rw [inv_inv] at h2
    obtain ⟨h, hh, he⟩ := Subgroup.mem_map.1 h2
    exact hq h hh he

/-- The composite used in the report: if the double along `H` is residually finite, every element outside `H`
is detected by a finite certificate. -/
theorem cert_of_double (H : Subgroup G) (hD : ResFin (Double H)) (g : G) (hg : g ∉ H) :
    ∃ (X : Type) (_ : Finite X) (σ : G →* Equiv.Perm X) (x₀ : X),
      (∀ h ∈ H, σ h x₀ = x₀) ∧ σ g x₀ ≠ x₀ :=
  cert_of_separable H (separable_of_double H hD) g hg

/-- In particular a proper subgroup `H ≠ ⊤` whose double is residually finite has a finite certificate. -/
theorem cert_of_proper (H : Subgroup G) (hD : ResFin (Double H)) (hH : H ≠ ⊤) :
    ∃ (X : Type) (_ : Finite X) (σ : G →* Equiv.Perm X) (x₀ : X) (g : G),
      (∀ h ∈ H, σ h x₀ = x₀) ∧ σ g x₀ ≠ x₀ := by
  obtain ⟨g, hg⟩ : ∃ g, g ∉ H := by
    by_contra hall
    push Not at hall
    exact hH (eq_top_iff.2 fun g _ => hall g)
  obtain ⟨X, fX, σ, x₀, h1, h2⟩ := cert_of_double H hD g hg
  exact ⟨X, fX, σ, x₀, g, h1, h2⟩

/-- A group with a residually finite subgroup of finite index is residually finite (step 3 of Theorem S: from the
orientation double cover of the double D to D itself).  For `x ∉ K` the action on `D ⧸ K` moves the coset `K`; for
`x ∈ K` a finite quotient `q` of `K` with `q x ≠ 1` gives the finite-index subgroup `ker q ≤ K ≤ D`, and the
action on `D ⧸ ker q` moves its base coset. -/
theorem resFin_of_finiteIndex {D : Type} [Group D] (K : Subgroup D) [hK : K.FiniteIndex]
    (hRF : ResFin K) : ResFin D := by
  intro x hx
  by_cases hxK : x ∈ K
  · have hx1 : (⟨x, hxK⟩ : K) ≠ 1 := by
      intro h
      apply hx
      simpa using congrArg Subtype.val h
    obtain ⟨Q, iQ, fQ, q, hq⟩ := hRF ⟨x, hxK⟩ hx1
    let N : Subgroup D := q.ker.map K.subtype
    have : N.FiniteIndex := by
      rw [Subgroup.finiteIndex_iff, Subgroup.index_map_subtype]
      exact mul_ne_zero (Subgroup.FiniteIndex.index_ne_zero) hK.index_ne_zero
    refine ⟨Equiv.Perm (D ⧸ N), inferInstance, inferInstance, MulAction.toPermHom D (D ⧸ N), ?_⟩
    intro h
    have h2 := congrArg (fun σ : Equiv.Perm (D ⧸ N) => σ (QuotientGroup.mk 1)) h
    simp only [MulAction.toPermHom_apply, MulAction.toPerm_apply, MulAction.Quotient.smul_mk,
      Equiv.Perm.one_apply] at h2
    rw [smul_eq_mul, mul_one, QuotientGroup.eq, mul_one] at h2
    have h3 := N.inv_mem h2
    rw [inv_inv] at h3
    obtain ⟨y, hy, hyx⟩ := Subgroup.mem_map.1 h3
    have hy' : y = ⟨x, hxK⟩ := Subtype.ext hyx
    rw [hy'] at hy
    exact hq hy
  · refine ⟨Equiv.Perm (D ⧸ K), inferInstance, inferInstance, MulAction.toPermHom D (D ⧸ K), ?_⟩
    intro h
    have h2 := congrArg (fun σ : Equiv.Perm (D ⧸ K) => σ (QuotientGroup.mk 1)) h
    simp only [MulAction.toPermHom_apply, MulAction.toPerm_apply, MulAction.Quotient.smul_mk,
      Equiv.Perm.one_apply] at h2
    rw [smul_eq_mul, mul_one, QuotientGroup.eq, mul_one] at h2
    have h3 := K.inv_mem h2
    rw [inv_inv] at h3
    exact hxK h3

/-- Theorem S, algebraic part, in the form used: if a finite-index subgroup of the double `G ∗_H G` is residually
finite (the orientation double cover of the doubled 3-manifold), every `g ∉ H` has a finite certificate. -/
theorem cert_of_double_cover (H : Subgroup G) (K : Subgroup (Double H)) [K.FiniteIndex] (hK : ResFin K)
    (g : G) (hg : g ∉ H) :
    ∃ (X : Type) (_ : Finite X) (σ : G →* Equiv.Perm X) (x₀ : X),
      (∀ h ∈ H, σ h x₀ = x₀) ∧ σ g x₀ ≠ x₀ :=
  cert_of_double H (resFin_of_finiteIndex K hK) g hg

end ACResearch.Round50.StableSep

#print axioms ACResearch.Round50.StableSep.fold_of
#print axioms ACResearch.Round50.StableSep.of_eq_of_mem
#print axioms ACResearch.Round50.StableSep.of_false_ne_of_true
#print axioms ACResearch.Round50.StableSep.separable_of_double
#print axioms ACResearch.Round50.StableSep.cert_of_separable
#print axioms ACResearch.Round50.StableSep.cert_of_double
#print axioms ACResearch.Round50.StableSep.cert_of_proper
#print axioms ACResearch.Round50.StableSep.resFin_of_finiteIndex
#print axioms ACResearch.Round50.StableSep.cert_of_double_cover
