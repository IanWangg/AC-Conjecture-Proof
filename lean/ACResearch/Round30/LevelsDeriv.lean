import ACResearch.Round24.LeanCert

/-!
# Round 30 (levels track): a verified checker for derivations over two relators

A *derivation* is a list of atoms `(g, j, e)`; the atom stands for `g · r_j^{±1} · g⁻¹` in `F₂`,
where `r_j` is `r₀` (`j = false`) or `r₁` (`j = true`) and the sign is `+1` iff `e = true`.

`foldA r₀ r₁ acc L` multiplies the atoms of `L` onto `acc`, freely reducing after every atom
(so that kernel evaluation only ever reduces short lists).

`foldA_map_eq`: for every homomorphism `ρ : F₂ →* M` killing `r₀` and `r₁`,
`ρ (foldA r₀ r₁ acc L) = ρ acc`.  Hence (`map_eq_one_of_foldA`), if `foldA r₀ r₁ [] L` equals the
reduced form of a word `w` (checked by `decide`), then `ρ w = 1`: the word `w` is a product of
conjugates of `r₀^{±1}`, `r₁^{±1}`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round30.LevelsDeriv

open ACResearch.Round24 ACResearch.Round24.Cert

/-- An atom: conjugator, relator selector, sign. -/
abbrev Atom := Word × Bool × Bool

/-- The relator selected by `j`, with sign `e`. -/
def selRel (r₀ r₁ : Word) (j e : Bool) : Word :=
  let r := if j then r₁ else r₀
  if e then r else FreeGroup.invRev r

/-- The word `g · r^{±1} · g⁻¹` of an atom. -/
def atomWord (r₀ r₁ : Word) (a : Atom) : Word :=
  a.1 ++ selRel r₀ r₁ a.2.1 a.2.2 ++ FreeGroup.invRev a.1

/-- Multiply the atoms onto `acc`, reducing after each atom. -/
def foldA (r₀ r₁ : Word) : Word → List Atom → Word
  | acc, [] => acc
  | acc, a :: L => foldA r₀ r₁ (FreeGroup.reduce (acc ++ atomWord r₀ r₁ a)) L

section Sound

variable {M : Type*} [Group M]

theorem map_selRel (ρ : FreeGroup (Fin 2) →* M) {r₀ r₁ : Word}
    (h₀ : ρ (FreeGroup.mk r₀) = 1) (h₁ : ρ (FreeGroup.mk r₁) = 1) (j e : Bool) :
    ρ (FreeGroup.mk (selRel r₀ r₁ j e)) = 1 := by
  cases j <;> cases e <;>
    simp [selRel, ← FreeGroup.inv_mk, map_inv, h₀, h₁]

theorem map_atomWord (ρ : FreeGroup (Fin 2) →* M) {r₀ r₁ : Word}
    (h₀ : ρ (FreeGroup.mk r₀) = 1) (h₁ : ρ (FreeGroup.mk r₁) = 1) (a : Atom) :
    ρ (FreeGroup.mk (atomWord r₀ r₁ a)) = 1 := by
  obtain ⟨g, j, e⟩ := a
  simp only [atomWord]
  rw [← FreeGroup.mul_mk, ← FreeGroup.mul_mk, ← FreeGroup.inv_mk, map_mul, map_mul,
    map_selRel ρ h₀ h₁ j e, map_inv, mul_one, mul_inv_cancel]

theorem foldA_map_eq (ρ : FreeGroup (Fin 2) →* M) {r₀ r₁ : Word}
    (h₀ : ρ (FreeGroup.mk r₀) = 1) (h₁ : ρ (FreeGroup.mk r₁) = 1) :
    ∀ (L : List Atom) (acc : Word), ρ (FreeGroup.mk (foldA r₀ r₁ acc L)) = ρ (FreeGroup.mk acc)
  | [], acc => rfl
  | a :: L, acc => by
    rw [foldA, foldA_map_eq ρ h₀ h₁ L, FreeGroup.reduce.self, ← FreeGroup.mul_mk, map_mul,
      map_atomWord ρ h₀ h₁, mul_one]

/-- **Soundness.** If the derivation multiplies out to the reduced form of `w`, every
homomorphism killing `r₀` and `r₁` kills `w`. -/
theorem map_eq_one_of_foldA (ρ : FreeGroup (Fin 2) →* M) {r₀ r₁ w : Word} {L : List Atom}
    (h₀ : ρ (FreeGroup.mk r₀) = 1) (h₁ : ρ (FreeGroup.mk r₁) = 1)
    (hL : foldA r₀ r₁ [] L = FreeGroup.reduce w) : ρ (FreeGroup.mk w) = 1 := by
  have h := foldA_map_eq ρ h₀ h₁ L []
  rw [hL] at h
  rw [FreeGroup.reduce.self] at h
  rw [h]
  exact map_one ρ

end Sound

/-! ### Controls -/

-- `x = (x·y)·y⁻¹`: one atom of `r₀ = xy` followed by one inverse atom of `r₁ = y`
-- an atom followed by its inverse cancels
example : foldA [x, y] [y] [] [([x, Y], false, true), ([x, Y], false, false)] =
    FreeGroup.reduce [] := by decide
example : foldA [x, y] [y] [] [([], false, true), ([], true, false)] = FreeGroup.reduce [x] := by
  decide
-- a wrong derivation is rejected
example : foldA [x, y] [y] [] [([], false, true)] ≠ FreeGroup.reduce [x] := by decide

end ACResearch.Round30.LevelsDeriv

#print axioms ACResearch.Round30.LevelsDeriv.foldA_map_eq
#print axioms ACResearch.Round30.LevelsDeriv.map_eq_one_of_foldA
