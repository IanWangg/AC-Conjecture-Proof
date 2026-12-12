import ACResearch.Round24.LeanJust

/-!
# Round 24 (`lean` track): fibre products, the cokernel criterion and relator-adapted chains

Everything is stated with `TrivMod K U` ("`F₂/K` does not obstruct `U`", see `LeanJust.lean`).

* `trivMod_iff_of_commutator_le`: if `[K,K] ≤ L ≤ K` (all normal) and `U` is unimodular, then
  `F₂/L` obstructs `U` iff `F₂/K` does.
* **TH05 Corollary 2.1**: `F₂/[K,K]`, `F₂/[K,F₂]` and the fibre product
  `Q_H = H ×_{H_ab} ℤ² = F₂/(K ∩ [F₂,F₂])` obstruct `U` iff `H = F₂/K` does
  (`trivMod_commutator_iff`, `trivMod_commutator_top_iff`, `trivMod_inf_commutator_iff`).
* **H's Theorem 5** (`hThm5`): for finite `F₂/K`, the fibre product `F₂/(K ∩ [F₂,F₂])`
  obstructs no pair that normally generates `F₂`.
* **TH05 Corollary 2.1, monodromy clause** (`exists_loop_monodromy`): for every `H = F₂/K`, every
  unimodular `V ≡ (x, y)` mod `K` is joined by an AC path to some `W ≡ (x, y)` mod `K` with
  `ev W = ev (x, y)`; in `H` this is an AC loop at the standard pair with monodromy `(ev V)⁻¹`.
* **TH05 Theorem 1⁺ / cokernel criterion at the level of `F₂`** (`cokernel_criterion`): if
  `U ~ (c, w)` normally generates `F₂` and `Q/⟨⟨π c⟩⟩` is metabelian, then `Q` does not obstruct
  `U`.
* **TH05 Corollary 2.4, first part** (`th05_cor24`): if `c` is a class coordinate of `U`
  (`U ~ (c, w)`) and `K = ⟨⟨c⟩⟩`, then no `F₂/K⁽ⁿ⁾` obstructs `U`, where `K⁽ⁿ⁾` is the derived
  series of `K`. (The second part, `⋂ₙ K⁽ⁿ⁾ = 1`, rests on Nielsen–Schreier and Magnus'
  residual nilpotence of free groups; it is not formalized here.)

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round24

open Function
open scoped commutatorElement

/-! ## Lifting through `K/L` when `[K,K] ≤ L` -/

theorem trivMod_of_commutator_le {K L : Subgroup F2} [hK : K.Normal] [hL : L.Normal]
    (hLK : L ≤ K) (hKK : ⁅K, K⁆ ≤ L) {U : Fin 2 → F2} (hU : Unimodular U)
    (h : TrivMod K U) : TrivMod L U := by
  rw [trivMod_iff] at h ⊢
  have hMK : L ≤ (QuotientGroup.mk' K).ker := by rw [QuotientGroup.ker_mk']; exact hLK
  set ρ := QuotientGroup.lift L (QuotientGroup.mk' K) hMK with hρdef
  have hρ : Surjective ρ := lift_surjective (QuotientGroup.mk' K) L hMK
    (QuotientGroup.mk'_surjective K)
  have hcomp : ρ.comp (QuotientGroup.mk' L) = QuotientGroup.mk' K :=
    lift_comp_mk (QuotientGroup.mk' K) L hMK
  have hker : ρ.ker = K.map (QuotientGroup.mk' L) := by
    rw [hρdef, ker_lift_eq_map, QuotientGroup.ker_mk']
  have hab : ∀ a ∈ ρ.ker, ∀ b ∈ ρ.ker, a * b = b * a := by
    rw [hker]
    rintro _ ⟨k₁, hk₁, rfl⟩ _ ⟨k₂, hk₂, rfl⟩
    rw [← map_mul, ← map_mul]
    apply QuotientGroup.eq.mpr
    apply hKK
    have : (k₁ * k₂)⁻¹ * (k₂ * k₁) = ⁅k₂⁻¹, k₁⁻¹⁆ := by
      rw [commutatorElement_def]; group
    rw [this]
    exact Subgroup.commutator_mem_commutator (K.inv_mem hk₂) (K.inv_mem hk₁)
  refine not_obstructs_of_abelian_kernel (QuotientGroup.mk' L) (QuotientGroup.mk'_surjective L)
    ρ hρ hab hU ?_
  rw [hcomp]
  exact h

theorem trivMod_iff_of_commutator_le {K L : Subgroup F2} [K.Normal] [L.Normal]
    (hLK : L ≤ K) (hKK : ⁅K, K⁆ ≤ L) {U : Fin 2 → F2} (hU : Unimodular U) :
    TrivMod L U ↔ TrivMod K U :=
  ⟨fun h => h.mono hLK, trivMod_of_commutator_le hLK hKK hU⟩

/-! ## TH05 Corollary 2.1: central extensions, metabelian covers and fibre products -/

/-- `F₂/[K,K]` obstructs `U` iff `F₂/K` does. -/
theorem trivMod_commutator_iff (K : Subgroup F2) [K.Normal] {U : Fin 2 → F2}
    (hU : Unimodular U) : TrivMod ⁅K, K⁆ U ↔ TrivMod K U :=
  trivMod_iff_of_commutator_le (Subgroup.commutator_le_left K K) le_rfl hU

/-- `F₂/[K,F₂]` (a central extension of `F₂/K`) obstructs `U` iff `F₂/K` does. -/
theorem trivMod_commutator_top_iff (K : Subgroup F2) [K.Normal] {U : Fin 2 → F2}
    (hU : Unimodular U) : TrivMod ⁅K, ⊤⁆ U ↔ TrivMod K U :=
  trivMod_iff_of_commutator_le (Subgroup.commutator_le_left K ⊤)
    (Subgroup.commutator_mono le_rfl le_top) hU

/-- The fibre product `Q_H = H ×_{H_ab} ℤ² = F₂/(K ∩ [F₂,F₂])` obstructs `U` iff `H = F₂/K`
does. -/
theorem trivMod_inf_commutator_iff (K : Subgroup F2) [K.Normal] {U : Fin 2 → F2}
    (hU : Unimodular U) : TrivMod (K ⊓ commutator F2) U ↔ TrivMod K U := by
  refine trivMod_iff_of_commutator_le inf_le_left ?_ hU
  refine le_inf (Subgroup.commutator_le_left K K) ?_
  rw [commutator_def]
  exact Subgroup.commutator_mono le_top le_top

/-- **H's Theorem 5.** For finite `G = F₂/K`, the abelian fibre product
`Q_G = G ×_{G_ab} ℤ² = F₂/(K ∩ [F₂,F₂])` obstructs no pair that normally generates `F₂`. -/
theorem hThm5 (K : Subgroup F2) [K.Normal] [Finite (F2 ⧸ K)] {U : Fin 2 → F2}
    (hU : Subgroup.normalClosure (Set.range U) = ⊤) : TrivMod (K ⊓ commutator F2) U := by
  rw [trivMod_inf_commutator_iff K (unimodular_of_normalClosure hU), trivMod_iff]
  exact finite_quotient_not_obstructs.{0} hU (F2 ⧸ K) (QuotientGroup.mk' K)
    (QuotientGroup.mk'_surjective K)

/-- Exponent sums only see `F₂/[F₂,F₂]`. -/
theorem ev_eq_of_mem_commutator {a b : F2} (h : a⁻¹ * b ∈ commutator F2) : ev a = ev b := by
  have h1 : expHom (a⁻¹ * b) = 1 := Group.Abelianization.commutator_le_ker expHom h
  have h2 : ev (a⁻¹ * b) = 0 := by
    show Multiplicative.toAdd (expHom (a⁻¹ * b)) = 0
    rw [h1]; rfl
  rw [ev_mul, ev_inv] at h2
  exact neg_add_eq_zero.mp h2

/-- **TH05 Corollary 2.1, monodromy clause (`Λ_H = Γ` for every `H = F₂/K`), formal content.**
Let `V` be unimodular with `V ≡ (x, y)` modulo `K`. Then there is an AC path in `F₂` from `V` to a
pair `W` with `W ≡ (x, y)` modulo `K` **and** `ev W = ev (x, y)`. Mapped to `H`, this path is a
loop at `(π x, π y)` along which the exponent matrix goes from `ev V` to the identity; i.e. every
matrix of the congruence subgroup `Γ` (realised as `ev V`) is the monodromy of an AC loop. -/
theorem exists_loop_monodromy (K : Subgroup F2) [K.Normal] {V : Fin 2 → F2} (hV : Unimodular V)
    (hVK : ∀ j, (V j)⁻¹ * basis 2 j ∈ K) :
    ∃ W : Fin 2 → F2, ACEquiv V W ∧ (∀ j, (W j)⁻¹ * basis 2 j ∈ K) ∧
      (∀ j, ev (W j) = ev (basis 2 j)) := by
  have h : TrivMod K V := ⟨V, ACEquiv.refl _, hVK⟩
  obtain ⟨W, hVW, hW⟩ := (trivMod_inf_commutator_iff K hV).mpr h
  exact ⟨W, hVW, fun j => (hW j).1, fun j => ev_eq_of_mem_commutator (hW j).2⟩

/-! ## The cokernel criterion (TH05 Theorem 1⁺) at the level of `F₂` -/

/-- **TH05 Theorem 1⁺ / cokernel criterion.** Let `π : F₂ ↠ Q`, and let `U ~ (c, w)` normally
generate `F₂`. If the cokernel `Q/⟨⟨π c⟩⟩` is metabelian, then `Q` does not obstruct `U`. -/
theorem cokernel_criterion {Q : Type*} [Group Q] (π : F2 →* Q) (hπ : Surjective π)
    {U : Fin 2 → F2} {c w : F2} (hUcw : ACEquiv U ![c, w])
    (hU : Subgroup.normalClosure (Set.range U) = ⊤)
    (hmeta : ∀ a ∈ commutator (Q ⧸ Subgroup.normalClosure {π c}),
      ∀ b ∈ commutator (Q ⧸ Subgroup.normalClosure {π c}), a * b = b * a) :
    ACEquiv (π ∘ U) (π ∘ basis 2) := by
  have hcw : Subgroup.normalClosure (Set.range ![c, w]) = ⊤ := by
    rw [← hUcw.normalClosure_eq]; exact hU
  have hcwu : Unimodular ![c, w] := unimodular_of_normalClosure hcw
  obtain ⟨p, q, ⟨hpq_ac, hpq_gen⟩, hp, hq⟩ := exists_good_of_unimodular hcwu
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one] at hp hq
  have hgen' : Subgroup.closure ({π p, π q} : Set Q) = ⊤ := by
    rw [← Set.image_pair, ← MonoidHom.map_closure, hpq_gen, Subgroup.map_top_of_surjective π hπ]
  have hcp : (π c)⁻¹ * π p ∈ commutator Q := by
    rw [← map_inv, ← map_mul]; exact map_mem_commutator π (mem_commutator_of_ev_eq hp.symm)
  have hcq : (π w)⁻¹ * π q ∈ commutator Q := by
    rw [← map_inv, ← map_mul]; exact map_mem_commutator π (mem_commutator_of_ev_eq hq.symm)
  have hgenQ : Subgroup.normalClosure ({π c, π w} : Set Q) = ⊤ := by
    have h1 := Subgroup.map_normalClosure (Set.range ![c, w]) π hπ
    rw [hcw, Subgroup.map_top_of_surjective π hπ, range_pair] at h1
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Set.image_pair] at h1
    exact h1.symm
  have step1 : ACEquiv ![π c, π w] ![π p, π q] :=
    pair_metabelian_cokernel hgen' hcp hcq hgenQ hmeta
  have step2 : ACEquiv ![π p, π q] (π ∘ basis 2) := by
    have := hpq_ac.map π
    rw [pair_comp, pair_comp] at this
    rw [basis_two, pair_comp]
    exact this
  have step0 : ACEquiv (π ∘ U) ![π c, π w] := by
    have := hUcw.map π
    rw [pair_comp] at this
    exact this
  exact step0.trans (step1.trans step2)

/-- **H's Theorem 1 (trivial cokernel), relator form.** If `c` is a class coordinate of `U`
(`U ~ (c, w)`), then `F₂/⟨⟨c⟩⟩` does not obstruct `U`. -/
theorem trivMod_normalClosure_of_classCoord {U : Fin 2 → F2} {c w : F2}
    (hUcw : ACEquiv U ![c, w]) (hU : Subgroup.normalClosure (Set.range U) = ⊤) :
    TrivMod (Subgroup.normalClosure {c}) U := by
  set K := Subgroup.normalClosure ({c} : Set F2) with hKdef
  rw [trivMod_iff]
  set π := QuotientGroup.mk' K
  have hπ : Surjective π := QuotientGroup.mk'_surjective K
  have hUwc : ACEquiv U ![w, c] := hUcw.trans (pair_swap c w)
  have hπc : π c = 1 := (QuotientGroup.eq_one_iff c).mpr (Subgroup.subset_normalClosure rfl)
  -- the image of `w` normally generates `F₂/K`
  have hcw : Subgroup.normalClosure (Set.range ![c, w]) = ⊤ := by
    rw [← hUcw.normalClosure_eq]; exact hU
  have hw : Subgroup.normalClosure ({π w} : Set (F2 ⧸ K)) = ⊤ := by
    set S := Subgroup.normalClosure ({π w} : Set (F2 ⧸ K))
    have hle : Subgroup.normalClosure (Set.range ![c, w]) ≤ S.comap π := by
      apply Subgroup.normalClosure_le_normal
      rw [range_pair]
      rintro _ (h | h)
      · simp only [Matrix.cons_val_zero] at h
        rw [h]
        show π c ∈ S
        rw [hπc]; exact S.one_mem
      · simp only [Matrix.cons_val_one] at h
        rw [h]
        exact Subgroup.subset_normalClosure rfl
    rw [hcw] at hle
    rw [eq_top_iff]
    intro z _
    obtain ⟨f, rfl⟩ := hπ z
    exact hle (Subgroup.mem_top f)
  refine cokernel_criterion π hπ hUwc hU ?_
  -- the cokernel of `π w` is trivial
  have htriv : ∀ z : (F2 ⧸ K) ⧸ Subgroup.normalClosure {π w}, z = 1 := by
    intro z
    obtain ⟨g, rfl⟩ := QuotientGroup.mk'_surjective (Subgroup.normalClosure {π w}) z
    exact (QuotientGroup.eq_one_iff g).mpr (hw ▸ Subgroup.mem_top g)
  intro a _ b _
  rw [htriv a, htriv b]

/-- **TH05 Corollary 2.4 (first part).** If `c` is a class coordinate of `U` and
`K = ⟨⟨c⟩⟩`, then no quotient `F₂/K⁽ⁿ⁾` along the derived series of `K` obstructs `U`. -/
theorem th05_cor24 {U : Fin 2 → F2} {c w : F2} (hUcw : ACEquiv U ![c, w])
    (hU : Subgroup.normalClosure (Set.range U) = ⊤) :
    ∀ n, TrivMod (dser (Subgroup.normalClosure {c}) n) U := by
  have hUu : Unimodular U := unimodular_of_normalClosure hU
  intro n
  induction n with
  | zero => exact trivMod_normalClosure_of_classCoord hUcw hU
  | succ n ih =>
    have := dser_normal (Subgroup.normalClosure ({c} : Set F2)) n
    exact (trivMod_commutator_iff _ hUu).mpr ih

end ACResearch.Round24

/-! ## Axiom audit -/

#print axioms ACResearch.Round24.trivMod_iff_of_commutator_le
#print axioms ACResearch.Round24.trivMod_commutator_iff
#print axioms ACResearch.Round24.trivMod_commutator_top_iff
#print axioms ACResearch.Round24.trivMod_inf_commutator_iff
#print axioms ACResearch.Round24.hThm5
#print axioms ACResearch.Round24.exists_loop_monodromy
#print axioms ACResearch.Round24.cokernel_criterion
#print axioms ACResearch.Round24.trivMod_normalClosure_of_classCoord
#print axioms ACResearch.Round24.th05_cor24
