/-
Round 52, `stable` track (research/round-52-stable.md, section 3): the least certificate degree as an invariant of
the pair (Γ, H_Σ), and the group theory behind Round 51's Lemma 2.1.

Round 48's certificates are finite Γ-sets on which H_Σ has more orbits than Γ; Round 51 (`exists_split_orbit`)
showed that every certificate contains a "split" Γ-orbit.  Here, for an arbitrary group `G` and subgroup `H`:

* `IsSplit H X`: two points of one `G`-orbit of `X` that no element of `H` carries one to the other (a split orbit,
  i.e. a certificate restricted to one orbit).
* `Supp H L`: `H` supplements `L`, i.e. every `g : G` is `h * l` with `h ∈ H`, `l ∈ L`.
* `split_quotient_iff`: `H` splits the coset space `G ⧸ L` iff `H` does not supplement `L`.
* `exists_split_iff` (**the least degree as a subgroup index**): a finite `G`-set with at most `n` points carrying a
  split orbit exists iff some subgroup `L` of finite index `≤ n` is not supplemented by `H`.  So
  d(P) = min{[Γ : L] : H_Σ L ≠ Γ}, and "no certificate of degree ≤ n" is a statement about the finitely many
  subgroups of index ≤ n (GAP's `LowIndexSubgroups`, Round 51 §3.1).
* `split_option`, `exists_split_succ` (padding): a certificate on `X` gives one on `Option X` (one more fixed
  point), so certificates exist in every size `≥ d(P)`.
* `exists_split_map_iff`: the property is invariant under isomorphisms of pairs `(G, H) ≅ (G', H')` (used with
  T-moves, which preserve (Γ, H_Σ) up to isomorphism: d(P), freeness and every `𝒬_G` are constant on T-components).
* `split_of_comap`: a certificate of a quotient pair pulls back (`φ : G →* G'` with `φ(H) ≤ H'`), so
  d(Γ, H) ≤ d(Γ', H').
* Lemma 2.1 (Round 51): for a finite group `G` and `K ≤ G`, `K ≠ ⊤` iff `K` lies in a maximal subgroup
  (`ne_top_iff_exists_coatom`), and `K ≤ M` iff `K` fixes the base point of `G ⧸ M` (`le_iff_fixes_base`).  With
  `G = A₅` or `S₅` and the list of maximal subgroups this is the reduction of `𝒬_G` membership to the actions on 5,
  6 and 10 points used by `qfix51` / `qfix52`.

No `sorry`, no `native_decide`.
-/
import Mathlib.GroupTheory.Index
import Mathlib.GroupTheory.GroupAction.Quotient
import Mathlib.Algebra.Group.Action.Option
import Mathlib.Order.Atoms.Finite
import Mathlib.Tactic

namespace ACResearch.Round52.StableDegree

section Split

variable {G : Type} [Group G]

/-- A split orbit: two points of one `G`-orbit that no element of `H` carries one to the other. -/
def IsSplit (H : Subgroup G) (X : Type) [MulAction G X] : Prop :=
  ∃ x y : X, (∃ g : G, g • x = y) ∧ ∀ h ∈ H, h • x ≠ y

/-- `H` supplements `L`: every element of `G` is a product `h * l`, `h ∈ H`, `l ∈ L` (i.e. `H L = G`). -/
def Supp (H L : Subgroup G) : Prop :=
  ∀ g : G, ∃ h ∈ H, ∃ l ∈ L, g = h * l

/-- `H` splits the coset space `G ⧸ L` iff it does not supplement `L`. -/
theorem split_quotient_iff (H L : Subgroup G) : IsSplit H (G ⧸ L) ↔ ¬ Supp H L := by
  constructor
  · rintro ⟨x, y, -, hxy⟩ hs
    induction x using QuotientGroup.induction_on with
    | H a =>
    induction y using QuotientGroup.induction_on with
    | H b =>
    obtain ⟨h₁, hh₁, l₁, hl₁, rfl⟩ := hs a
    obtain ⟨h₂, hh₂, l₂, hl₂, rfl⟩ := hs b
    apply hxy (h₂ * h₁⁻¹) (H.mul_mem hh₂ (H.inv_mem hh₁))
    rw [MulAction.Quotient.smul_mk, smul_eq_mul, QuotientGroup.eq]
    have : (h₂ * h₁⁻¹ * (h₁ * l₁))⁻¹ * (h₂ * l₂) = l₁⁻¹ * l₂ := by group
    rw [this]
    exact L.mul_mem (L.inv_mem hl₁) hl₂
  · intro hs
    simp only [Supp, not_forall, not_exists, not_and] at hs
    obtain ⟨g, hg⟩ := hs
    refine ⟨(QuotientGroup.mk 1 : G ⧸ L), QuotientGroup.mk g, ⟨g, by
      rw [MulAction.Quotient.smul_mk, smul_eq_mul, mul_one]⟩, fun h hh heq => ?_⟩
    rw [MulAction.Quotient.smul_mk, smul_eq_mul, mul_one, QuotientGroup.eq] at heq
    exact hg h hh (h⁻¹ * g) heq (by group)

/-- Padding: a split orbit on `X` is a split orbit on `Option X` (`G` fixes the new point). -/
theorem split_option (H : Subgroup G) (X : Type) [MulAction G X] (hX : IsSplit H X) :
    IsSplit H (Option X) := by
  obtain ⟨x, y, ⟨g, hg⟩, hxy⟩ := hX
  refine ⟨some x, some y, ⟨g, by rw [Option.smul_some, hg]⟩, fun h hh heq => ?_⟩
  rw [Option.smul_some, Option.some_inj] at heq
  exact hxy h hh heq

/-- **The least certificate degree is a subgroup index.**  A finite `G`-set with at most `n` points carrying a split
orbit exists iff some subgroup of finite index at most `n` is not supplemented by `H`. -/
theorem exists_split_iff (H : Subgroup G) (n : ℕ) :
    (∃ (X : Type) (_ : MulAction G X), Finite X ∧ Nat.card X ≤ n ∧ IsSplit H X) ↔
      ∃ L : Subgroup G, L.index ≠ 0 ∧ L.index ≤ n ∧ ¬ Supp H L := by
  constructor
  · rintro ⟨X, _, hfin, hcard, x, y, ⟨g, hg⟩, hxy⟩
    refine ⟨MulAction.stabilizer G x, ?_, ?_, ?_⟩
    · rw [MulAction.index_stabilizer]
      have hne : (MulAction.orbit G x).Nonempty := ⟨x, MulAction.mem_orbit_self x⟩
      exact (Set.ncard_pos (Set.toFinite _)).2 hne |>.ne'
    · rw [MulAction.index_stabilizer]
      exact (Set.ncard_le_card _).trans hcard
    · intro hs
      obtain ⟨h, hh, l, hl, rfl⟩ := hs g
      apply hxy h hh
      rw [← hg, mul_smul, MulAction.mem_stabilizer_iff.1 hl]
  · rintro ⟨L, hL0, hLn, hs⟩
    have : L.FiniteIndex := ⟨hL0⟩
    refine ⟨G ⧸ L, inferInstance, inferInstance, ?_, (split_quotient_iff H L).2 hs⟩
    rw [← Subgroup.index_eq_card]
    exact hLn

/-- Padding with sizes: a split orbit on a finite `X` gives one on `Option X`, which has exactly one point more;
by induction certificates exist in every size from the least one `d` on. -/
theorem exists_split_succ (H : Subgroup G) (X : Type) [MulAction G X] [Finite X] (hX : IsSplit H X) :
    Finite (Option X) ∧ Nat.card (Option X) = Nat.card X + 1 ∧ IsSplit H (Option X) := by
  refine ⟨inferInstance, ?_, split_option H X hX⟩
  have := Fintype.ofFinite X
  rw [Nat.card_eq_fintype_card, Nat.card_eq_fintype_card, Fintype.card_option]

/-- Pull-back along a homomorphism of pairs: if `φ (H) ≤ H'` and `H'` does not supplement `L'`, then `H` does not
supplement `L'.comap φ`, and `[G : L'.comap φ] ≤ [G' : L']` (equality for surjective `φ`); so the least degree of
`(G, H)` is at most that of `(G', H')`. -/
theorem split_of_comap {G' : Type} [Group G'] (φ : G →* G') (hφ : Function.Surjective φ) (H : Subgroup G)
    (H' : Subgroup G') (hH : H.map φ ≤ H') (L' : Subgroup G') (hs : ¬ Supp H' L') :
    ¬ Supp H (L'.comap φ) ∧ (L'.comap φ).index = L'.index := by
  refine ⟨fun hS => hs fun g' => ?_, Subgroup.index_comap_of_surjective L' hφ⟩
  obtain ⟨g, rfl⟩ := hφ g'
  obtain ⟨h, hh, l, hl, rfl⟩ := hS g
  exact ⟨φ h, hH ⟨h, hh, rfl⟩, φ l, hl, by simp⟩

/-- Invariance under isomorphisms of pairs `(G, H) ≅ (G', H')`. -/
theorem exists_split_map_iff {G' : Type} [Group G'] (e : G ≃* G') (H : Subgroup G) (n : ℕ) :
    (∃ L : Subgroup G, L.index ≠ 0 ∧ L.index ≤ n ∧ ¬ Supp H L) ↔
      ∃ L' : Subgroup G', L'.index ≠ 0 ∧ L'.index ≤ n ∧ ¬ Supp (H.map e.toMonoidHom) L' := by
  have hsurj : Function.Surjective e.toMonoidHom := e.surjective
  have hsurj' : Function.Surjective e.symm.toMonoidHom := e.symm.surjective
  constructor
  · rintro ⟨L, h0, hn, hs⟩
    -- L' = L.comap e.symm
    have key := split_of_comap e.symm.toMonoidHom hsurj' (H.map e.toMonoidHom) H
      (by intro x hx; obtain ⟨y, ⟨z, hz, rfl⟩, rfl⟩ := hx; simpa using hz) L hs
    exact ⟨L.comap e.symm.toMonoidHom, by rw [key.2]; exact h0, by rw [key.2]; exact hn, key.1⟩
  · rintro ⟨L', h0, hn, hs⟩
    have key := split_of_comap e.toMonoidHom hsurj H (H.map e.toMonoidHom) le_rfl L' hs
    exact ⟨L'.comap e.toMonoidHom, by rw [key.2]; exact h0, by rw [key.2]; exact hn, key.1⟩

end Split

section Lemma21

variable {G : Type} [Group G]

/-- Round 51's Lemma 2.1, first half: in a finite group a subgroup is proper iff it lies in a maximal subgroup. -/
theorem ne_top_iff_exists_coatom [Finite G] (K : Subgroup G) :
    K ≠ ⊤ ↔ ∃ M : Subgroup G, IsCoatom M ∧ K ≤ M := by
  have : Finite (Subgroup G) :=
    Finite.of_injective (fun H : Subgroup G => (H : Set G)) SetLike.coe_injective
  constructor
  · intro hK
    rcases IsCoatomic.eq_top_or_exists_le_coatom K with h | h
    · exact absurd h hK
    · exact h
  · rintro ⟨M, hM, hKM⟩ hK
    exact hM.1 (top_le_iff.1 (hK ▸ hKM))

/-- Round 51's Lemma 2.1, second half: `K ≤ M` iff `K` fixes the base point `M` of the coset space `G ⧸ M`. -/
theorem le_iff_fixes_base (K M : Subgroup G) :
    K ≤ M ↔ ∀ k ∈ K, k • (QuotientGroup.mk 1 : G ⧸ M) = QuotientGroup.mk 1 := by
  constructor
  · intro h k hk
    rw [MulAction.Quotient.smul_mk, smul_eq_mul, mul_one, QuotientGroup.eq]
    simpa using M.inv_mem (h hk)
  · intro h k hk
    have := h k hk
    rw [MulAction.Quotient.smul_mk, smul_eq_mul, mul_one, QuotientGroup.eq] at this
    simpa using this

/-- The two halves together: for a finite group `G` and a homomorphism `ρ` with image `G`, `ρ(H) ≠ G` iff for some
maximal subgroup `M` the subgroup `ρ(H)` fixes the base point of `G ⧸ M`. -/
theorem map_ne_top_iff {Γ : Type} [Group Γ] [Finite G] (ρ : Γ →* G) (H : Subgroup Γ) :
    H.map ρ ≠ ⊤ ↔ ∃ M : Subgroup G, IsCoatom M ∧
      ∀ γ ∈ H, ρ γ • (QuotientGroup.mk 1 : G ⧸ M) = QuotientGroup.mk 1 := by
  rw [ne_top_iff_exists_coatom]
  constructor
  · rintro ⟨M, hM, hle⟩
    refine ⟨M, hM, fun γ hγ => (le_iff_fixes_base _ M).1 hle (ρ γ) ⟨γ, hγ, rfl⟩⟩
  · rintro ⟨M, hM, hfix⟩
    refine ⟨M, hM, (le_iff_fixes_base _ M).2 ?_⟩
    rintro k ⟨γ, hγ, rfl⟩
    exact hfix γ hγ

end Lemma21

end ACResearch.Round52.StableDegree

#print axioms ACResearch.Round52.StableDegree.split_quotient_iff
#print axioms ACResearch.Round52.StableDegree.split_option
#print axioms ACResearch.Round52.StableDegree.exists_split_iff
#print axioms ACResearch.Round52.StableDegree.exists_split_succ
#print axioms ACResearch.Round52.StableDegree.split_of_comap
#print axioms ACResearch.Round52.StableDegree.exists_split_map_iff
#print axioms ACResearch.Round52.StableDegree.ne_top_iff_exists_coatom
#print axioms ACResearch.Round52.StableDegree.le_iff_fixes_base
#print axioms ACResearch.Round52.StableDegree.map_ne_top_iff
