import Mathlib.GroupTheory.QuotientGroup.Basic
import Mathlib.GroupTheory.Commutator.Basic
import Mathlib.Algebra.Group.Conj
import Mathlib.Algebra.Group.Subgroup.ZPowers.Basic
import Mathlib.Tactic.Group
import Mathlib.Tactic.Linarith

/-!
# Round 30, track `bridgelemma`: the two group-theoretic facts behind exact family teleports

Report: `research/round-30-bridgelemma.md`, §1.

Let `G = ⟨x, y | x^P y^Q⟩`, `z = x^P` (central), `Ḡ = G/⟨z⟩ = ℤ/P ∗ ℤ/Q` and `χ : G → ℤ`,
`χ = Q e_x - P e_y`, so `χ(z) = PQ ≠ 0`.  The torus key of a partner `s` is the conjugacy class of its
image in `Ḡ` together with `χ(s)` (normalised over inversion and `ι`).  The teleport engine
`experiments/round30_bridgelemma_famenum.cpp` lists all short states with a given key.  It relies on:

* `isConj_of_isConj_quotient` (Lemma K, key completeness): if the images of `s, s'` in `G/⟨z⟩` are
  conjugate and `χ(s) = χ(s')`, then `s, s'` are conjugate in `G`.  So two partners with the same key lie
  in one frozen family (one frozen move: Round 26 Lemma 1.2, Lean `frozen_partner`).
* `eq_top_of_central_cover` (Lemma P, presentation criterion): if `Z` is central, `N` is normal,
  `N ⊔ Z = ⊤`, `s ∈ N` and `s` generates `G` modulo the commutator subgroup, then `N = ⊤`.  Applied to
  `N = ⟨⟨s⟩⟩` and `Z = ⟨z⟩`: the pair `(x^P y^Q, s)` presents the trivial group as soon as `s̄`
  normally generates `Ḡ` and `χ(s) = ±1` (the converse is clear).

Both statements are for an arbitrary group; the specialisation to torus-knot groups is the paper step.
-/

namespace ACResearch.Round30.BridgeLemmaKey

variable {G : Type*} [Group G]

/-- The additive form of a character `χ : G →* Multiplicative ℤ` on `t s t⁻¹ z^k`. -/
theorem chi_conj_zpow (χ : G →* Multiplicative ℤ) (s t z : G) (k : ℤ) :
    Multiplicative.toAdd (χ (t * s * t⁻¹ * z ^ k)) =
      Multiplicative.toAdd (χ s) + k * Multiplicative.toAdd (χ z) := by
  simp only [map_mul, map_inv, map_zpow, toAdd_mul, toAdd_inv, toAdd_zpow, smul_eq_mul]
  ring

/-- Lemma K, element form: if `s' = t s t⁻¹ z^k` and `χ(s') = χ(s)` with `χ(z) ≠ 0`, then `k = 0`,
i.e. `s' = t s t⁻¹`. -/
theorem conj_of_conj_mod (z : G) (χ : G →* Multiplicative ℤ)
    (hχ : Multiplicative.toAdd (χ z) ≠ 0) {s s' t : G} {k : ℤ}
    (h : s' = t * s * t⁻¹ * z ^ k) (hc : χ s' = χ s) : s' = t * s * t⁻¹ := by
  have h1 := chi_conj_zpow χ s t z k
  rw [← h, hc] at h1
  have hk0 : k * Multiplicative.toAdd (χ z) = 0 := by linarith
  have hk : k = 0 := by
    rcases mul_eq_zero.mp hk0 with h0 | h0
    · exact h0
    · exact absurd h0 hχ
  rw [h, hk, zpow_zero, mul_one]

/-- Lemma K (key completeness): conjugacy modulo `⟨z⟩` plus equal `χ` gives conjugacy in `G`. -/
theorem isConj_of_isConj_quotient (z : G) [(Subgroup.zpowers z).Normal]
    (χ : G →* Multiplicative ℤ) (hχ : Multiplicative.toAdd (χ z) ≠ 0) {s s' : G}
    (hq : IsConj (s : G ⧸ Subgroup.zpowers z) (s' : G ⧸ Subgroup.zpowers z))
    (hc : χ s' = χ s) : IsConj s s' := by
  rw [isConj_iff] at hq ⊢
  obtain ⟨c, hc'⟩ := hq
  obtain ⟨t, rfl⟩ := QuotientGroup.mk_surjective c
  have hmem : (t * s * t⁻¹)⁻¹ * s' ∈ Subgroup.zpowers z := by
    rw [← QuotientGroup.eq]
    simpa [QuotientGroup.mk_mul, QuotientGroup.mk_inv] using hc'
  obtain ⟨k, hk⟩ := Subgroup.mem_zpowers_iff.mp hmem
  have h : s' = t * s * t⁻¹ * z ^ k := by
    rw [hk]; group
  exact ⟨t, (conj_of_conj_mod z χ hχ h hc).symm⟩

/-- In `G ⧸ N`, images of central elements commute with everything. -/
theorem quot_comm_of_central {Z N : Subgroup G} [N.Normal] (hZ : Z ≤ Subgroup.center G)
    (hNZ : N ⊔ Z = ⊤) (a b : G ⧸ N) : a * b = b * a := by
  -- every element of `G ⧸ N` is the image of an element of `Z`
  have hsurj : ∀ q : G ⧸ N, ∃ w ∈ Z, (w : G ⧸ N) = q := by
    intro q
    obtain ⟨g, rfl⟩ := QuotientGroup.mk_surjective q
    have hg : g ∈ N ⊔ Z := by rw [hNZ]; exact Subgroup.mem_top g
    have hN : Subgroup.map (QuotientGroup.mk' N) N = ⊥ := by
      rw [Subgroup.map_eq_bot_iff, QuotientGroup.ker_mk']
    have hmap : Subgroup.map (QuotientGroup.mk' N) (N ⊔ Z) =
        Subgroup.map (QuotientGroup.mk' N) Z := by
      rw [Subgroup.map_sup, hN, bot_sup_eq]
    have : (QuotientGroup.mk' N) g ∈ Subgroup.map (QuotientGroup.mk' N) Z := by
      rw [← hmap]; exact Subgroup.mem_map_of_mem _ hg
    obtain ⟨w, hw, hwg⟩ := Subgroup.mem_map.mp this
    exact ⟨w, hw, by simpa using hwg⟩
  obtain ⟨w, hw, rfl⟩ := hsurj a
  obtain ⟨v, -, rfl⟩ := hsurj b
  have hc : w * v = v * w := ((Subgroup.mem_center_iff.mp (hZ hw)) v).symm
  rw [← QuotientGroup.mk_mul, ← QuotientGroup.mk_mul, hc]

/-- Lemma P (presentation criterion). -/
theorem eq_top_of_central_cover {Z N : Subgroup G} [N.Normal] (hZ : Z ≤ Subgroup.center G)
    (hNZ : N ⊔ Z = ⊤) {s : G} (hs : s ∈ N)
    (hab : Subgroup.zpowers s ⊔ commutator G = ⊤) : N = ⊤ := by
  have hcomm : commutator G ≤ N := by
    rw [commutator_def, Subgroup.commutator_le]
    intro g₁ _ g₂ _
    rw [← QuotientGroup.eq_one_iff, commutatorElement_def]
    simp only [QuotientGroup.mk_mul, QuotientGroup.mk_inv]
    rw [quot_comm_of_central hZ hNZ (g₁ : G ⧸ N) (g₂ : G ⧸ N)]
    group
  have hle : Subgroup.zpowers s ⊔ commutator G ≤ N :=
    sup_le ((Subgroup.zpowers_le).mpr hs) hcomm
  rw [hab] at hle
  exact eq_top_iff.mpr hle

end ACResearch.Round30.BridgeLemmaKey

#print axioms ACResearch.Round30.BridgeLemmaKey.isConj_of_isConj_quotient
#print axioms ACResearch.Round30.BridgeLemmaKey.eq_top_of_central_cover
