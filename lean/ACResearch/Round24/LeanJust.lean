import ACResearch.Round24.LeanKernels
import Mathlib.Order.Zorn

/-!
# Round 24 (`lean` track): just-obstructing quotients (H's Theorem 4, TH05 Corollary 2.2)

* `TrivMod K U` — `U` is AC-equivalent to a pair congruent to `(x, y)` modulo `K`; for normal
  `K` this is exactly "`F₂/K` does not obstruct `U`" (`trivMod_iff`).
* `TrivMod.of_sSup` — directed unions (the finitary half of TH05 Theorem 2(e)).
* `exists_just_obstructing` — **H's Theorem 4 (existence)**: if `U` is not AC-trivial, there is a
  normal `K ⊴ F₂` such that `F₂/K` obstructs `U` but no proper quotient `F₂/K'` (`K < K'`) does
  (Zorn's lemma). The converse `not_isACTrivial_of_not_trivMod` is immediate.
* For such a just-obstructing `K`, the group `F₂/K` has no nontrivial abelian, solvable or finite
  normal subgroup and no minimal normal subgroup (**TH05 Corollary 2.2(a)–(c)**), for pairs that
  normally generate `F₂`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round24

open Function

/-- `U` is AC-trivial modulo `K`. -/
def TrivMod (K : Subgroup F2) (U : Fin 2 → F2) : Prop :=
  ∃ V : Fin 2 → F2, ACEquiv U V ∧ ∀ j, (V j)⁻¹ * basis 2 j ∈ K

theorem trivMod_iff (K : Subgroup F2) [K.Normal] (U : Fin 2 → F2) :
    TrivMod K U ↔ ACEquiv ((QuotientGroup.mk' K) ∘ U) ((QuotientGroup.mk' K) ∘ basis 2) := by
  constructor
  · rintro ⟨V, hUV, hV⟩
    have h1 := hUV.map (QuotientGroup.mk' K)
    have h2 : (QuotientGroup.mk' K) ∘ V = (QuotientGroup.mk' K) ∘ basis 2 := by
      funext j
      exact QuotientGroup.eq.mpr (hV j)
    rw [h2] at h1
    exact h1
  · intro h
    obtain ⟨V, hUV, hV⟩ := ACEquiv.lift (QuotientGroup.mk' K) (QuotientGroup.mk'_surjective K) h
    exact ⟨V, hUV, fun j => QuotientGroup.eq.mp (congrFun hV j)⟩

theorem trivMod_bot_iff (U : Fin 2 → F2) : TrivMod ⊥ U ↔ IsACTrivial U := by
  constructor
  · rintro ⟨V, hUV, hV⟩
    have : V = basis 2 := by
      funext j
      have h := hV j
      rw [Subgroup.mem_bot] at h
      exact inv_mul_eq_one.mp h
    rw [this] at hUV
    exact hUV
  · intro h
    exact ⟨basis 2, h, fun j => by simp⟩

theorem not_isACTrivial_of_not_trivMod {U : Fin 2 → F2} {K : Subgroup F2} (h : ¬ TrivMod K U) :
    ¬ IsACTrivial U :=
  fun hU => h ⟨basis 2, hU, fun j => by simp⟩

theorem TrivMod.mono {K K' : Subgroup F2} (hle : K ≤ K') {U : Fin 2 → F2} (h : TrivMod K U) :
    TrivMod K' U := by
  obtain ⟨V, hUV, hV⟩ := h
  exact ⟨V, hUV, fun j => hle (hV j)⟩

/-- **Directed unions.** If `U` is trivial modulo the union of a directed family, it is trivial
modulo one member (only two error terms have to be captured). -/
theorem TrivMod.of_sSup {c : Set (Subgroup F2)} (hne : c.Nonempty) (hdir : DirectedOn (· ≤ ·) c)
    {U : Fin 2 → F2} (h : TrivMod (sSup c) U) : ∃ K ∈ c, TrivMod K U := by
  obtain ⟨V, hUV, hV⟩ := h
  obtain ⟨K0, hK0, h0⟩ := (Subgroup.mem_sSup_of_directedOn hne hdir).mp (hV 0)
  obtain ⟨K1, hK1, h1⟩ := (Subgroup.mem_sSup_of_directedOn hne hdir).mp (hV 1)
  obtain ⟨K, hK, hK0K, hK1K⟩ := hdir K0 hK0 K1 hK1
  refine ⟨K, hK, V, hUV, fun j => ?_⟩
  rcases j with ⟨_ | _ | j, hj⟩
  · exact hK0K h0
  · exact hK1K h1
  · omega

theorem normal_sSup_of_directedOn {G : Type*} [Group G] {c : Set (Subgroup G)} (hne : c.Nonempty)
    (hdir : DirectedOn (· ≤ ·) c) (hn : ∀ K ∈ c, K.Normal) : (sSup c).Normal := by
  constructor
  intro x hx g
  obtain ⟨K, hK, hxK⟩ := (Subgroup.mem_sSup_of_directedOn hne hdir).mp hx
  exact (Subgroup.mem_sSup_of_directedOn hne hdir).mpr ⟨K, hK, (hn K hK).conj_mem x hxK g⟩

/-- **H's Theorem 4 (existence of just-obstructing quotients).** If `U` is not AC-trivial, some
quotient `F₂/K` obstructs `U` while no proper quotient of it does. -/
theorem exists_just_obstructing {U : Fin 2 → F2} (hU : ¬ IsACTrivial U) :
    ∃ K : Subgroup F2, K.Normal ∧ ¬ TrivMod K U ∧
      ∀ K' : Subgroup F2, K'.Normal → K < K' → TrivMod K' U := by
  let s : Set (Subgroup F2) := {K | K.Normal ∧ ¬ TrivMod K U}
  have hbot : (⊥ : Subgroup F2) ∈ s := ⟨inferInstance, fun h => hU ((trivMod_bot_iff U).mp h)⟩
  have ih : ∀ c ⊆ s, IsChain (· ≤ ·) c → ∀ y ∈ c, ∃ ub ∈ s, ∀ z ∈ c, z ≤ ub := by
    intro c hcs hc y hy
    refine ⟨sSup c, ⟨?_, ?_⟩, fun z hz => le_sSup hz⟩
    · exact normal_sSup_of_directedOn ⟨y, hy⟩ hc.directedOn (fun K hK => (hcs hK).1)
    · intro h
      obtain ⟨K, hK, hKt⟩ := TrivMod.of_sSup ⟨y, hy⟩ hc.directedOn h
      exact (hcs hK).2 hKt
  obtain ⟨K, -, hKmax⟩ := zorn_le_nonempty₀ s ih ⊥ hbot
  refine ⟨K, hKmax.prop.1, hKmax.prop.2, fun K' hK' hlt => ?_⟩
  by_contra hK't
  exact (not_le_of_gt hlt) (hKmax.le_of_ge ⟨hK', hK't⟩ hlt.le)

/-! ## Structure of just-obstructing quotients (TH05 Corollary 2.2) -/

section Just

variable {U : Fin 2 → F2} {K : Subgroup F2} [hK : K.Normal]
  (hobs : ¬ TrivMod K U) (hmax : ∀ K' : Subgroup F2, K'.Normal → K < K' → TrivMod K' U)

include hobs hmax in
/-- A normal subgroup `N` of a just-obstructing quotient through which non-obstruction lifts is
trivial. -/
theorem just_obstructing_eq_bot (N : Subgroup (F2 ⧸ K)) [hNn : N.Normal]
    (hlift : ACEquiv ((QuotientGroup.mk' N).comp (QuotientGroup.mk' K) ∘ U)
        ((QuotientGroup.mk' N).comp (QuotientGroup.mk' K) ∘ basis 2) →
      ACEquiv ((QuotientGroup.mk' K) ∘ U) ((QuotientGroup.mk' K) ∘ basis 2)) : N = ⊥ := by
  by_contra hN
  set K' := N.comap (QuotientGroup.mk' K) with hK'def
  have hK'n : K'.Normal := Subgroup.Normal.comap hNn _
  have hlt : K < K' := by
    refine lt_of_le_of_ne (fun k hk => ?_) (fun heq => ?_)
    · show QuotientGroup.mk' K k ∈ N
      have h1 : QuotientGroup.mk' K k = 1 := (QuotientGroup.eq_one_iff k).mpr hk
      rw [h1]
      exact N.one_mem
    · apply hN
      rw [eq_bot_iff]
      intro n hn
      obtain ⟨f, rfl⟩ := QuotientGroup.mk'_surjective K n
      have hf : f ∈ K' := hn
      rw [← heq] at hf
      rw [Subgroup.mem_bot]
      exact (QuotientGroup.eq_one_iff f).mpr hf
  obtain ⟨V, hUV, hV⟩ := hmax K' hK'n hlt
  apply hobs
  rw [trivMod_iff]
  apply hlift
  have h1 := hUV.map ((QuotientGroup.mk' N).comp (QuotientGroup.mk' K))
  have h2 : (QuotientGroup.mk' N).comp (QuotientGroup.mk' K) ∘ V =
      (QuotientGroup.mk' N).comp (QuotientGroup.mk' K) ∘ basis 2 := by
    funext j
    have hj : (QuotientGroup.mk' K (V j))⁻¹ * QuotientGroup.mk' K (basis 2 j) ∈ N := by
      have := hV j
      rw [hK'def, Subgroup.mem_comap, map_mul, map_inv] at this
      exact this
    exact QuotientGroup.eq.mpr hj
  rw [h2] at h1
  exact h1

include hobs hmax in
/-- TH05 Corollary 2.2(a): no nontrivial abelian normal subgroup. -/
theorem just_obstructing_no_abelian (hU : Unimodular U) (N : Subgroup (F2 ⧸ K)) [N.Normal]
    (hab : ∀ a ∈ N, ∀ b ∈ N, a * b = b * a) : N = ⊥ :=
  just_obstructing_eq_bot hobs hmax N
    (not_obstructs_of_abelian_normal _ (QuotientGroup.mk'_surjective K) N hab hU)

include hobs hmax in
/-- TH05 Corollary 2.2(b), solvable part: no nontrivial solvable normal subgroup. -/
theorem just_obstructing_no_solvable (hU : Unimodular U) (N : Subgroup (F2 ⧸ K)) [N.Normal]
    (hsol : ∃ n, dser N n = ⊥) : N = ⊥ := by
  obtain ⟨n, hn⟩ := hsol
  refine just_obstructing_eq_bot hobs hmax N (fun h => ?_)
  exact not_obstructs_of_solvable_kernel hU n (QuotientGroup.mk' K)
    (QuotientGroup.mk'_surjective K) (QuotientGroup.mk' N) (QuotientGroup.mk'_surjective N)
    (by rw [QuotientGroup.ker_mk']; exact hn) h

include hobs hmax in
/-- TH05 Corollary 2.2(b), finite part: no nontrivial finite normal subgroup. -/
theorem just_obstructing_no_finite (hU : Subgroup.normalClosure (Set.range U) = ⊤)
    (N : Subgroup (F2 ⧸ K)) [N.Normal] [hNf : Finite N] : N = ⊥ := by
  refine just_obstructing_eq_bot hobs hmax N (fun h => ?_)
  have hfin : Finite (QuotientGroup.mk' N).ker := by
    rw [QuotientGroup.ker_mk']
    exact hNf
  exact not_obstructs_of_finite_kernel hU _ (QuotientGroup.mk' K)
    (QuotientGroup.mk'_surjective K) (QuotientGroup.mk' N) (QuotientGroup.mk'_surjective N)
    hfin rfl h

include hobs hmax in
/-- TH05 Corollary 2.2(c): no minimal normal subgroup. -/
theorem just_obstructing_no_minimal_normal (hU : Subgroup.normalClosure (Set.range U) = ⊤)
    (N : Subgroup (F2 ⧸ K)) [N.Normal]
    (hmin : ∀ L : Subgroup (F2 ⧸ K), L.Normal → L ≤ N → L = ⊥ ∨ L = N) : N = ⊥ :=
  just_obstructing_eq_bot hobs hmax N
    (not_obstructs_of_minimal_normal' _ (QuotientGroup.mk'_surjective K) N hmin hU)

end Just

end ACResearch.Round24

/-! ## Axiom audit -/

#print axioms ACResearch.Round24.exists_just_obstructing
#print axioms ACResearch.Round24.just_obstructing_no_abelian
#print axioms ACResearch.Round24.just_obstructing_no_solvable
#print axioms ACResearch.Round24.just_obstructing_no_finite
#print axioms ACResearch.Round24.just_obstructing_no_minimal_normal
