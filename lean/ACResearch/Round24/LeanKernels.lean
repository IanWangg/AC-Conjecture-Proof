import ACResearch.Round24.LeanNoGo
import Mathlib.GroupTheory.QuotientGroup.Basic
import Mathlib.GroupTheory.Solvable
import Mathlib.Data.Fintype.EquivFin

/-!
# Round 24 (`lean` track): lifting through solvable and finite kernels (TH05 Theorem 2(c),(d))

Kernel formulation: `π : F₂ ↠ Q`, `ρ : Q ↠ Q'`. "`Q'` does not obstruct `U`" means
`ACEquiv ((ρ ∘ π) ∘ U) ((ρ ∘ π) ∘ (x, y))`.

* `not_obstructs_of_abelian_kernel`, `not_obstructs_of_minimal_kernel` — the two basic lifting
  theorems of `LeanNoGo.lean` restated for a surjection `ρ` instead of a quotient map.
* `not_obstructs_of_solvable_kernel` — **TH05 Theorem 2(c)**: if `ker ρ` is solvable (its derived
  series inside `Q` reaches `⊥`) and `U` is unimodular, non-obstruction lifts from `Q'` to `Q`.
* `not_obstructs_of_finite_kernel` — **TH05 Theorem 2(d)**: if `ker ρ` is finite and `U`
  normally generates `F₂`, non-obstruction lifts from `Q'` to `Q` (`Q` itself may be infinite).
* Corollaries: `solvable_quotient_not_obstructs` (no solvable quotient obstructs a unimodular
  pair — for pairs this is Guyot's theorem), `virtuallySolvable_quotient_not_obstructs` and
  `hCor3_not_obstructs` (no virtually solvable quotient obstructs a pair that normally generates
  `F₂`; H's Corollary 3), `simple_quotient_not_obstructs` (E's Corollary 1).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round24

universe u v

open Function
open scoped commutatorElement

/-! ## Kernel formulation of the two basic lifting theorems -/

theorem acEquiv_quotient_of_kernel {Q Q' : Type*} [Group Q] [Group Q'] (π : F2 →* Q)
    (ρ : Q →* Q') (hρ : Surjective ρ) {U : Fin 2 → F2}
    (h : ACEquiv ((ρ.comp π) ∘ U) ((ρ.comp π) ∘ basis 2)) :
    ACEquiv ((QuotientGroup.mk' ρ.ker).comp π ∘ U) ((QuotientGroup.mk' ρ.ker).comp π ∘ basis 2) := by
  let e := QuotientGroup.quotientKerEquivOfSurjective ρ hρ
  have he : ∀ q : Q, e.symm (ρ q) = QuotientGroup.mk' ρ.ker q := by
    intro q
    rw [MulEquiv.symm_apply_eq]
    rfl
  have h' := h.map e.symm.toMonoidHom
  have e1 : (QuotientGroup.mk' ρ.ker).comp π ∘ U = e.symm.toMonoidHom ∘ (ρ.comp π) ∘ U := by
    funext i; simp only [comp_apply, MonoidHom.coe_comp, MulEquiv.coe_toMonoidHom, he]
  have e2 : (QuotientGroup.mk' ρ.ker).comp π ∘ basis 2 =
      e.symm.toMonoidHom ∘ (ρ.comp π) ∘ basis 2 := by
    funext i; simp only [comp_apply, MonoidHom.coe_comp, MulEquiv.coe_toMonoidHom, he]
  rw [e1, e2]
  exact h'

theorem not_obstructs_of_abelian_kernel {Q Q' : Type*} [Group Q] [Group Q'] (π : F2 →* Q)
    (hπ : Surjective π) (ρ : Q →* Q') (hρ : Surjective ρ)
    (hK : ∀ a ∈ ρ.ker, ∀ b ∈ ρ.ker, a * b = b * a) {U : Fin 2 → F2} (hU : Unimodular U)
    (h : ACEquiv ((ρ.comp π) ∘ U) ((ρ.comp π) ∘ basis 2)) : ACEquiv (π ∘ U) (π ∘ basis 2) :=
  not_obstructs_of_abelian_normal π hπ ρ.ker hK hU (acEquiv_quotient_of_kernel π ρ hρ h)

/-- Lifting through a minimal normal subgroup, abelian or not (`U` normally generates `F₂`). -/
theorem not_obstructs_of_minimal_normal' {Q : Type*} [Group Q] (π : F2 →* Q) (hπ : Surjective π)
    (N : Subgroup Q) [N.Normal] (hmin : ∀ K : Subgroup Q, K.Normal → K ≤ N → K = ⊥ ∨ K = N)
    {U : Fin 2 → F2} (hU : Subgroup.normalClosure (Set.range U) = ⊤)
    (h : ACEquiv ((QuotientGroup.mk' N).comp π ∘ U) ((QuotientGroup.mk' N).comp π ∘ basis 2)) :
    ACEquiv (π ∘ U) (π ∘ basis 2) := by
  by_cases hab : ∀ a ∈ N, ∀ b ∈ N, a * b = b * a
  · exact not_obstructs_of_abelian_normal π hπ N hab (unimodular_of_normalClosure hU) h
  · simp only [not_forall] at hab
    obtain ⟨a, ha, b, hb, hab⟩ := hab
    exact not_obstructs_of_minimal_normal π hπ N hmin ⟨a, ha, b, hb, hab⟩ hU h

/-- Injective kernels: nothing to lift. -/
theorem acEquiv_of_injective {Q Q' : Type*} [Group Q] [Group Q'] (π : F2 →* Q) (ρ : Q →* Q')
    (hρ : Surjective ρ) (hinj : Injective ρ) {U : Fin 2 → F2}
    (h : ACEquiv ((ρ.comp π) ∘ U) ((ρ.comp π) ∘ basis 2)) : ACEquiv (π ∘ U) (π ∘ basis 2) := by
  rw [MonoidHom.coe_comp, comp_assoc, comp_assoc] at h
  obtain ⟨T, hT, hTeq⟩ := ACEquiv.lift ρ hρ h
  have : T = π ∘ basis 2 := by
    funext i
    exact hinj (congrFun hTeq i)
  rw [this] at hT
  exact hT

/-! ## Factoring a surjection through a quotient by a normal subgroup of its kernel -/

section Factor

variable {Q Q' : Type*} [Group Q] [Group Q'] (ρ : Q →* Q') (M : Subgroup Q) [M.Normal]
  (hMK : M ≤ ρ.ker)

theorem lift_comp_mk : (QuotientGroup.lift M ρ hMK).comp (QuotientGroup.mk' M) = ρ := by
  ext q; rfl

theorem lift_surjective (hρ : Surjective ρ) : Surjective (QuotientGroup.lift M ρ hMK) := by
  intro y
  obtain ⟨q, rfl⟩ := hρ y
  exact ⟨QuotientGroup.mk' M q, rfl⟩

theorem ker_lift_eq_map : (QuotientGroup.lift M ρ hMK).ker = ρ.ker.map (QuotientGroup.mk' M) := by
  apply le_antisymm
  · intro y hy
    obtain ⟨q, rfl⟩ := QuotientGroup.mk'_surjective M y
    refine ⟨q, ?_, rfl⟩
    have h1 : ρ q = 1 := by
      rw [← lift_comp_mk ρ M hMK]
      exact hy
    exact h1
  · rintro _ ⟨q, hq, rfl⟩
    have hq' : ρ q = 1 := hq
    show (QuotientGroup.lift M ρ hMK) (QuotientGroup.mk' M q) = 1
    rw [← MonoidHom.comp_apply, lift_comp_mk]
    exact hq'

end Factor

/-! ## Solvable kernels (TH05 Theorem 2(c)) -/

/-- The derived series of a subgroup `K`, computed inside `Q`. -/
def dser {Q : Type*} [Group Q] (K : Subgroup Q) : ℕ → Subgroup Q
  | 0 => K
  | n + 1 => ⁅dser K n, dser K n⁆

theorem dser_normal {Q : Type*} [Group Q] (K : Subgroup Q) [hK : K.Normal] :
    ∀ n, (dser K n).Normal
  | 0 => hK
  | n + 1 => by
    have := dser_normal K n
    exact Subgroup.commutator_normal _ _

theorem dser_le {Q : Type*} [Group Q] (K : Subgroup Q) [K.Normal] : ∀ n, dser K n ≤ K
  | 0 => le_rfl
  | n + 1 => by
    have := dser_normal K n
    exact (Subgroup.commutator_le_left _ _).trans (dser_le K n)

theorem dser_map {Q Q' : Type*} [Group Q] [Group Q'] (f : Q →* Q') (K : Subgroup Q) :
    ∀ n, (dser K n).map f = dser (K.map f) n
  | 0 => rfl
  | n + 1 => by
    show (⁅dser K n, dser K n⁆).map f = ⁅dser (K.map f) n, dser (K.map f) n⁆
    rw [Subgroup.map_commutator, dser_map f K n]

theorem dser_top {Q : Type*} [Group Q] :
    ∀ n, dser (⊤ : Subgroup Q) n = Subgroup.derivedSeries Q n
  | 0 => rfl
  | n + 1 => by
    show ⁅dser ⊤ n, dser ⊤ n⁆ = Subgroup.derivedSeries Q (n + 1)
    rw [Subgroup.derivedSeries_succ, dser_top n]

/-- **TH05 Theorem 2(c).** Non-obstruction lifts through surjections with solvable kernel. -/
theorem not_obstructs_of_solvable_kernel {Q' : Type v} [Group Q'] {U : Fin 2 → F2}
    (hU : Unimodular U) : ∀ (n : ℕ) {Q : Type u} [Group Q] (π : F2 →* Q), Surjective π →
      ∀ (ρ : Q →* Q'), Surjective ρ → dser ρ.ker n = ⊥ →
      ACEquiv ((ρ.comp π) ∘ U) ((ρ.comp π) ∘ basis 2) → ACEquiv (π ∘ U) (π ∘ basis 2) := by
  intro n
  induction n with
  | zero =>
    intro Q _ π hπ ρ hρ hd h
    exact acEquiv_of_injective π ρ hρ ((MonoidHom.ker_eq_bot_iff ρ).mp hd) h
  | succ n ih =>
    intro Q _ π hπ ρ hρ hd h
    set M := dser ρ.ker n with hMdef
    haveI hMn : M.Normal := dser_normal ρ.ker n
    have hMK : M ≤ ρ.ker := dser_le ρ.ker n
    have hMab : ∀ a ∈ M, ∀ b ∈ M, a * b = b * a := by
      intro a ha b hb
      have hc : ⁅a, b⁆ ∈ ⁅M, M⁆ := Subgroup.commutator_mem_commutator ha hb
      have hd' : ⁅M, M⁆ = ⊥ := hd
      rw [hd', Subgroup.mem_bot, commutatorElement_eq_one_iff_commute] at hc
      exact hc
    set ρ' := QuotientGroup.lift M ρ hMK
    have hρ' : Surjective ρ' := lift_surjective ρ M hMK hρ
    have hd'' : dser ρ'.ker n = ⊥ := by
      rw [ker_lift_eq_map, ← dser_map, ← hMdef, Subgroup.map_eq_bot_iff, QuotientGroup.ker_mk']
    have hQM := ih ((QuotientGroup.mk' M).comp π) ((QuotientGroup.mk'_surjective M).comp hπ)
      ρ' hρ' hd'' (by rw [← MonoidHom.comp_assoc, lift_comp_mk]; exact h)
    exact not_obstructs_of_abelian_normal π hπ M hMab hU hQM

/-- **No solvable quotient obstructs** a unimodular pair (for pairs, Guyot's theorem). -/
theorem solvable_quotient_not_obstructs {Q : Type u} [Group Q] [Group.IsSolvable Q]
    (π : F2 →* Q) (hπ : Surjective π) {U : Fin 2 → F2} (hU : Unimodular U) :
    ACEquiv (π ∘ U) (π ∘ basis 2) := by
  obtain ⟨n, hn⟩ := (Group.isSolvable_def Q).mp inferInstance
  refine not_obstructs_of_solvable_kernel hU n π hπ (QuotientGroup.mk' (⊤ : Subgroup Q))
    (QuotientGroup.mk'_surjective _) ?_ ?_
  · rw [QuotientGroup.ker_mk', dser_top, hn]
  · apply ACEquiv.of_eq
    funext i
    simp only [comp_apply, MonoidHom.coe_comp, QuotientGroup.mk'_apply]
    exact QuotientGroup.eq.mpr (Subgroup.mem_top _)

/-! ## Finite kernels (TH05 Theorem 2(d)) -/

theorem natCard_lt_of_surjective_not_injective {α β : Type*} [Finite α] (f : α → β)
    (h : Surjective f) (h' : ¬ Injective f) : Nat.card β < Nat.card α := by
  haveI : Finite β := Finite.of_surjective f h
  haveI := Fintype.ofFinite α
  haveI := Fintype.ofFinite β
  rw [Nat.card_eq_fintype_card, Nat.card_eq_fintype_card]
  exact Fintype.card_lt_of_surjective_not_injective f h h'

/-- A finite nontrivial normal subgroup contains a minimal normal subgroup of the ambient group. -/
theorem exists_minimal_normal_le {Q : Type*} [Group Q] (K : Subgroup Q) [Finite K]
    (hK : K ≠ ⊥) [hKn : K.Normal] :
    ∃ M : Subgroup Q, M.Normal ∧ M ≠ ⊥ ∧ M ≤ K ∧
      ∀ L : Subgroup Q, L.Normal → L ≤ M → L = ⊥ ∨ L = M := by
  classical
  have hex : ∃ n : ℕ, ∃ M : Subgroup Q, M.Normal ∧ M ≠ ⊥ ∧ M ≤ K ∧ Nat.card M = n :=
    ⟨_, K, hKn, hK, le_rfl, rfl⟩
  obtain ⟨M, hMn, hMb, hMK, hMc⟩ := Nat.find_spec hex
  refine ⟨M, hMn, hMb, hMK, fun L hL hLM => ?_⟩
  by_cases hLb : L = ⊥
  · exact Or.inl hLb
  · right
    have hm := Nat.find_min' hex ⟨L, hL, hLb, hLM.trans hMK, rfl⟩
    haveI : Finite M :=
      Finite.of_injective (Subgroup.inclusion hMK) (Subgroup.inclusion_injective hMK)
    exact Subgroup.eq_of_le_of_card_ge hLM (by omega)

/-- **TH05 Theorem 2(d).** Non-obstruction lifts through surjections with finite kernel, for pairs
that normally generate `F₂` (`Q` itself may be infinite). -/
theorem not_obstructs_of_finite_kernel {Q' : Type v} [Group Q'] {U : Fin 2 → F2}
    (hU : Subgroup.normalClosure (Set.range U) = ⊤) :
    ∀ (n : ℕ) {Q : Type u} [Group Q] (π : F2 →* Q), Surjective π →
      ∀ (ρ : Q →* Q'), Surjective ρ → Finite ρ.ker → Nat.card ρ.ker = n →
      ACEquiv ((ρ.comp π) ∘ U) ((ρ.comp π) ∘ basis 2) → ACEquiv (π ∘ U) (π ∘ basis 2) := by
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
  intro Q _ π hπ ρ hρ hfin hcard h
  by_cases hbot : ρ.ker = ⊥
  · exact acEquiv_of_injective π ρ hρ ((MonoidHom.ker_eq_bot_iff ρ).mp hbot) h
  · obtain ⟨M, hMn, hMb, hMK, hmin⟩ := exists_minimal_normal_le ρ.ker hbot
    haveI := hMn
    set ρ' := QuotientGroup.lift M ρ hMK
    have hρ' : Surjective ρ' := lift_surjective ρ M hMK hρ
    have hcomp : ρ'.comp (QuotientGroup.mk' M) = ρ := lift_comp_mk ρ M hMK
    -- the induced map `ker ρ → ker ρ'` is onto and not injective
    let f : ρ.ker → ρ'.ker := fun k => ⟨QuotientGroup.mk' M k, by
      rw [MonoidHom.mem_ker]
      show ρ'.comp (QuotientGroup.mk' M) k = 1
      rw [hcomp]
      exact k.2⟩
    have hf : Surjective f := by
      rintro ⟨y, hy⟩
      obtain ⟨q, rfl⟩ := QuotientGroup.mk'_surjective M y
      have hq : q ∈ ρ.ker := by
        rw [MonoidHom.mem_ker] at hy ⊢
        rw [← hcomp]
        exact hy
      exact ⟨⟨q, hq⟩, rfl⟩
    have hf' : ¬ Injective f := by
      intro hinj
      apply hMb
      rw [eq_bot_iff]
      intro m hm
      have h1 : f ⟨m, hMK hm⟩ = f 1 := by
        apply Subtype.ext
        show QuotientGroup.mk' M m = QuotientGroup.mk' M 1
        rw [map_one]
        exact (QuotientGroup.eq_one_iff m).mpr hm
      have h2 := congrArg Subtype.val (hinj h1)
      rw [Subgroup.mem_bot]
      exact h2
    have hlt : Nat.card ρ'.ker < n := hcard ▸ natCard_lt_of_surjective_not_injective f hf hf'
    have hfin' : Finite ρ'.ker := Finite.of_surjective f hf
    have hQM := ih _ hlt ((QuotientGroup.mk' M).comp π) ((QuotientGroup.mk'_surjective M).comp hπ)
      ρ' hρ' hfin' rfl (by rw [← MonoidHom.comp_assoc, hcomp]; exact h)
    exact not_obstructs_of_minimal_normal' π hπ M hmin hU hQM

/-- **No virtually solvable quotient obstructs** a pair that normally generates `F₂`
(cf. H's Corollary 3 and TH05 Corollary 2.3): if `S ⊴ Q` is solvable with `Q/S` finite. -/
theorem virtuallySolvable_quotient_not_obstructs {Q : Type u} [Group Q] (π : F2 →* Q)
    (hπ : Surjective π) (S : Subgroup Q) [S.Normal] [Finite (Q ⧸ S)] (hS : ∃ n, dser S n = ⊥)
    {U : Fin 2 → F2} (hU : Subgroup.normalClosure (Set.range U) = ⊤) :
    ACEquiv (π ∘ U) (π ∘ basis 2) := by
  obtain ⟨n, hn⟩ := hS
  have hfin := finite_quotient_not_obstructs hU (Q ⧸ S) ((QuotientGroup.mk' S).comp π)
    ((QuotientGroup.mk'_surjective S).comp hπ)
  refine not_obstructs_of_solvable_kernel (unimodular_of_normalClosure hU) n π hπ
    (QuotientGroup.mk' S) (QuotientGroup.mk'_surjective S) ?_ hfin
  rw [QuotientGroup.ker_mk']
  exact hn

/-- **H's Corollary 3** (obstruction part). If `[Q,Q]` has a solvable `Q`-normal subgroup `S` with
`[Q,Q]/S` finite (stated as: the derived subgroup of `Q/S` is finite), then `Q` obstructs no pair
that normally generates `F₂`. (Chain: `Q → Q/S` has solvable kernel, `Q/S → (Q/S)^ab` has finite
kernel, and the abelian group `(Q/S)^ab` obstructs nothing.) -/
theorem hCor3_not_obstructs {Q : Type u} [Group Q] (π : F2 →* Q) (hπ : Surjective π)
    (S : Subgroup Q) [S.Normal] (hS : ∃ n, dser S n = ⊥) [Finite (commutator (Q ⧸ S))]
    {U : Fin 2 → F2} (hU : Subgroup.normalClosure (Set.range U) = ⊤) :
    ACEquiv (π ∘ U) (π ∘ basis 2) := by
  obtain ⟨n, hn⟩ := hS
  let π1 : F2 →* Q ⧸ S := (QuotientGroup.mk' S).comp π
  have hπ1 : Surjective π1 := (QuotientGroup.mk'_surjective S).comp hπ
  let π2 : F2 →* (Q ⧸ S) ⧸ commutator (Q ⧸ S) := (QuotientGroup.mk' (commutator (Q ⧸ S))).comp π1
  have hπ2 : Surjective π2 := (QuotientGroup.mk'_surjective _).comp hπ1
  have hab : ∀ a b : (Q ⧸ S) ⧸ commutator (Q ⧸ S), a * b = b * a := by
    intro a b
    obtain ⟨a, rfl⟩ := QuotientGroup.mk'_surjective (commutator (Q ⧸ S)) a
    obtain ⟨b, rfl⟩ := QuotientGroup.mk'_surjective (commutator (Q ⧸ S)) b
    have h1 : QuotientGroup.mk' (commutator (Q ⧸ S)) ⁅a, b⁆ = 1 :=
      (QuotientGroup.eq_one_iff _).mpr (mem_commutator_of a b)
    rw [map_commutatorElement, commutatorElement_eq_one_iff_commute] at h1
    exact h1
  have h2 : ACEquiv (π2 ∘ U) (π2 ∘ basis 2) := by
    apply not_obstructs_of_abelian_normal π2 hπ2 ⊤ (fun a _ b _ => hab a b)
      (unimodular_of_normalClosure hU)
    apply ACEquiv.of_eq
    funext i
    simp only [comp_apply, MonoidHom.coe_comp, QuotientGroup.mk'_apply]
    exact QuotientGroup.eq.mpr (Subgroup.mem_top _)
  have h1 : ACEquiv (π1 ∘ U) (π1 ∘ basis 2) := by
    have hfin : Finite (QuotientGroup.mk' (commutator (Q ⧸ S))).ker := by
      rw [QuotientGroup.ker_mk']
      infer_instance
    exact not_obstructs_of_finite_kernel hU _ π1 hπ1 (QuotientGroup.mk' _)
      (QuotientGroup.mk'_surjective _) hfin rfl h2
  exact not_obstructs_of_solvable_kernel (unimodular_of_normalClosure hU) n π hπ
    (QuotientGroup.mk' S) (QuotientGroup.mk'_surjective S)
    (by rw [QuotientGroup.ker_mk']; exact hn) h1

/-- **No simple quotient obstructs** (E's Corollary 1; finite or infinite `Q`): a simple group is a
minimal normal subgroup of itself, so this is the case `N = ⊤` of the minimal-normal lifting. -/
theorem simple_quotient_not_obstructs {Q : Type u} [Group Q] (π : F2 →* Q) (hπ : Surjective π)
    (hsimple : ∀ K : Subgroup Q, K.Normal → K = ⊥ ∨ K = ⊤)
    {U : Fin 2 → F2} (hU : Subgroup.normalClosure (Set.range U) = ⊤) :
    ACEquiv (π ∘ U) (π ∘ basis 2) := by
  apply not_obstructs_of_minimal_normal' π hπ ⊤ (fun K hK _ => hsimple K hK) hU
  apply ACEquiv.of_eq
  funext i
  simp only [comp_apply, MonoidHom.coe_comp, QuotientGroup.mk'_apply]
  exact QuotientGroup.eq.mpr (Subgroup.mem_top _)

end ACResearch.Round24

/-! ## Axiom audit -/

#print axioms ACResearch.Round24.not_obstructs_of_abelian_kernel
#print axioms ACResearch.Round24.not_obstructs_of_solvable_kernel
#print axioms ACResearch.Round24.solvable_quotient_not_obstructs
#print axioms ACResearch.Round24.not_obstructs_of_finite_kernel
#print axioms ACResearch.Round24.virtuallySolvable_quotient_not_obstructs
#print axioms ACResearch.Round24.hCor3_not_obstructs
#print axioms ACResearch.Round24.simple_quotient_not_obstructs
