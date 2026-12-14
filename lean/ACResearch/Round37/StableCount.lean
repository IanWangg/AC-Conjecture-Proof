import Mathlib

/-!
# Round 37, track `stable`: the count test for free products of copies of ℤ/2

`research/round-37-stable.md`, Lemma 1.2.  If the orbifold group `Γ(P)` of a special polyhedron with `k` twisted
cells is a free product of `k` copies of `ℤ/2` (the cover criterion, round-36-orbifold Theorem 1.3′), then for every
finite group `G` the number of homomorphisms `Γ(P) → G` is `I(G)^k`, where `I(G) = #{g ∈ G | g² = 1}`.  So any other
count (e.g. `|Hom(Γ, S₃)| ≠ 4^k`, `|Hom(Γ, S₄)| ≠ 10^k`, `|Hom(Γ, A₅)| ≠ 16^k`) proves that `P` does not meet the
criterion.

* `card_hom_coprodI`: `Nat.card (CoprodI M →* N) = ∏ i, Nat.card (M i →* N)` (universal property of the free
  product `Monoid.CoprodI`).
* `card_hom_zmod_two`: `Nat.card (Multiplicative (ZMod 2) →* G) = Nat.card {g : G // g ^ 2 = 1}`.
* `card_hom_free_prod_z2`: `Nat.card (CoprodI (fun _ : Fin k => Multiplicative (ZMod 2)) →* G)
  = Nat.card {g : G // g ^ 2 = 1} ^ k`.
-/

namespace ACResearch.Round37.StableCount

open Monoid

/-- Homomorphisms out of a free product are tuples of homomorphisms out of the factors. -/
theorem card_hom_coprodI {ι : Type*} [Fintype ι] (M : ι → Type*) [∀ i, Monoid (M i)] (N : Type*) [Monoid N] :
    Nat.card (CoprodI M →* N) = ∏ i, Nat.card (M i →* N) := by
  rw [← Nat.card_congr (CoprodI.lift (M := M) (N := N)), Nat.card_pi]

private theorem zmod2_cases : ∀ x : ZMod 2, x = 0 ∨ x = 1 := by decide

private theorem zmod2_val_one : (1 : ZMod 2).val = 1 := rfl

private theorem ofAdd_one_sq : (Multiplicative.ofAdd (1 : ZMod 2)) ^ 2 = 1 := by decide

/-- The homomorphism `Multiplicative (ZMod 2) →* G` sending the generator to an element `g` with `g ^ 2 = 1`. -/
def homOfSq {G : Type*} [Group G] (g : G) (hg : g ^ 2 = 1) : Multiplicative (ZMod 2) →* G where
  toFun x := g ^ (Multiplicative.toAdd x).val
  map_one' := by simp
  map_mul' a b := by
    have key : ∀ x y : ZMod 2, g ^ (x + y).val = g ^ x.val * g ^ y.val := by
      intro x y
      rcases zmod2_cases x with rfl | rfl <;> rcases zmod2_cases y with rfl | rfl
      · simp
      · simp
      · simp
      · have h11 : (1 + 1 : ZMod 2) = 0 := by decide
        rw [h11, ZMod.val_zero, zmod2_val_one, pow_zero, pow_one, ← pow_two, hg]
    exact key (Multiplicative.toAdd a) (Multiplicative.toAdd b)

/-- Homomorphisms from a cyclic group of order 2 correspond to elements of order dividing 2. -/
def homZModTwoEquiv (G : Type*) [Group G] : (Multiplicative (ZMod 2) →* G) ≃ {g : G // g ^ 2 = 1} where
  toFun f := ⟨f (Multiplicative.ofAdd 1), by rw [← map_pow, ofAdd_one_sq, map_one]⟩
  invFun g := homOfSq g.1 g.2
  left_inv f := by
    ext x
    rcases zmod2_cases x with rfl | rfl
    · simp [homOfSq]
    · simp [homOfSq, zmod2_val_one]
  right_inv g := by
    ext
    simp [homOfSq, zmod2_val_one]

theorem card_hom_zmod_two (G : Type*) [Group G] :
    Nat.card (Multiplicative (ZMod 2) →* G) = Nat.card {g : G // g ^ 2 = 1} :=
  Nat.card_congr (homZModTwoEquiv G)

/-- Lemma 1.2 of `research/round-37-stable.md`: `|Hom((ℤ/2)^{*k}, G)| = #{g | g² = 1}^k`. -/
theorem card_hom_free_prod_z2 (k : ℕ) (G : Type*) [Group G] :
    Nat.card (CoprodI (fun _ : Fin k => Multiplicative (ZMod 2)) →* G) = Nat.card {g : G // g ^ 2 = 1} ^ k := by
  rw [card_hom_coprodI, Finset.prod_const, Finset.card_univ, Fintype.card_fin, card_hom_zmod_two]

end ACResearch.Round37.StableCount

#print axioms ACResearch.Round37.StableCount.card_hom_coprodI
#print axioms ACResearch.Round37.StableCount.card_hom_zmod_two
#print axioms ACResearch.Round37.StableCount.card_hom_free_prod_z2
