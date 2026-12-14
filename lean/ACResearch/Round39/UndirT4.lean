/-!
# Round 39, track `undirected`: Lemma T4 (when the condition T(4) fails), abstract form

`research/round-39-undirected.md` §4.1.

Lyndon–Schupp's condition T(4) for a symmetrised set `R` of relators: for `r₁, r₂, r₃ ∈ R` with `r₁ ≠ r₂⁻¹`, `r₂ ≠ r₃⁻¹`,
`r₃ ≠ r₁⁻¹`, at least one of the products `r₁r₂`, `r₂r₃`, `r₃r₁` is reduced without cancellation.  A product `r s` has
cancellation exactly when the last letter of `r` is the inverse of the first letter of `s`, so T(4) only depends on the
first and last letters of the relators.  This file proves, in an abstract setting, the criterion of Lemma T4:

T(4) fails  ⟺  there are pairwise distinct letters `a, b, c` such that `a c⁻¹`, `b a⁻¹`, `c b⁻¹` are "cyclic two-letter
subwords", i.e. each of them is (last letter, first letter) of some element of `R`.

In the application `R` is the set of all rotations of `W` and `W⁻¹` (`W` cyclically reduced): the pairs
(last letter of `r`, first letter of `r`), `r ∈ R`, are exactly the cyclic two-letter subwords of `W` and `W⁻¹`
(the rotation that starts right after an occurrence of `u` in `uv` ends with `u` and starts with `v`), and every element
of `R` is cyclically reduced.  Inversion of relators reverses the word and inverts the letters, so the first letter of `r⁻¹`
is the inverse of the last letter of `r` (`first_inv`).

No `sorry`, no `native_decide`; core Lean only.
-/

namespace ACResearch.Round39.UndirT4

/-- Letters `α` with a formal inverse `ι` (an involution); relators `β` with a first and a last letter and an inversion
`inv`, such that the first letter of `inv r` is the inverse of the last letter of `r`. -/
structure Setting (α β : Type) where
  ι : α → α
  ι_ι : ∀ a, ι (ι a) = a
  first : β → α
  last : β → α
  inv : β → β
  first_inv : ∀ r, first (inv r) = ι (last r)

variable {α β : Type} (S : Setting α β) (R : β → Prop)

/-- The product `r s` has cancellation: the last letter of `r` is the inverse of the first letter of `s`. -/
def Cancels (r s : β) : Prop := S.last r = S.ι (S.first s)

/-- T(4) fails for `R`: three relators, no one the inverse of the next, each product with cancellation. -/
def T4Fails : Prop :=
  ∃ r₁ r₂ r₃, R r₁ ∧ R r₂ ∧ R r₃ ∧ r₁ ≠ S.inv r₂ ∧ r₂ ≠ S.inv r₃ ∧ r₃ ≠ S.inv r₁ ∧
    Cancels S r₁ r₂ ∧ Cancels S r₂ r₃ ∧ Cancels S r₃ r₁

/-- `u v` is a cyclic two-letter subword: some element of `R` ends with `u` and begins with `v`. -/
def Adj (u v : α) : Prop := ∃ r, R r ∧ S.last r = u ∧ S.first r = v

/-- Every element of `R` is cyclically reduced: its last letter is not the inverse of its first letter. -/
def CycRed : Prop := ∀ r, R r → S.last r ≠ S.ι (S.first r)

/-- **Lemma T4.** For a set of cyclically reduced relators, T(4) fails iff there are pairwise distinct letters
`a, b, c` with `a c⁻¹`, `b a⁻¹`, `c b⁻¹` cyclic two-letter subwords. -/
theorem t4_fails_iff (hR : CycRed S R) :
    T4Fails S R ↔ ∃ a b c, a ≠ b ∧ b ≠ c ∧ a ≠ c ∧
      Adj S R a (S.ι c) ∧ Adj S R b (S.ι a) ∧ Adj S R c (S.ι b) := by
  constructor
  · rintro ⟨r₁, r₂, r₃, h1, h2, h3, -, -, -, c12, c23, c31⟩
    refine ⟨S.last r₁, S.last r₂, S.last r₃, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro hab
      apply hR r₂ h2
      rw [← hab]
      exact c12
    · intro hbc
      apply hR r₃ h3
      rw [← hbc]
      exact c23
    · intro hac
      apply hR r₁ h1
      rw [hac]
      exact c31
    · exact ⟨r₁, h1, rfl, by rw [c31, S.ι_ι]⟩
    · exact ⟨r₂, h2, rfl, by rw [c12, S.ι_ι]⟩
    · exact ⟨r₃, h3, rfl, by rw [c23, S.ι_ι]⟩
  · rintro ⟨a, b, c, hab, hbc, hac, ⟨r₁, h1, l1, f1⟩, ⟨r₂, h2, l2, f2⟩, ⟨r₃, h3, l3, f3⟩⟩
    refine ⟨r₁, r₂, r₃, h1, h2, h3, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro e
      have h := congrArg S.first e
      rw [f1, S.first_inv, l2] at h
      have h' := congrArg S.ι h
      rw [S.ι_ι, S.ι_ι] at h'
      exact hbc h'.symm
    · intro e
      have h := congrArg S.first e
      rw [f2, S.first_inv, l3] at h
      have h' := congrArg S.ι h
      rw [S.ι_ι, S.ι_ι] at h'
      exact hac h'
    · intro e
      have h := congrArg S.first e
      rw [f3, S.first_inv, l1] at h
      have h' := congrArg S.ι h
      rw [S.ι_ι, S.ι_ι] at h'
      exact hab h'.symm
    · show S.last r₁ = S.ι (S.first r₂)
      rw [l1, f2, S.ι_ι]
    · show S.last r₂ = S.ι (S.first r₃)
      rw [l2, f3, S.ι_ι]
    · show S.last r₃ = S.ι (S.first r₁)
      rw [l3, f1, S.ι_ι]

/-- Corollary: if no letter pair pattern of Lemma T4 occurs, T(4) holds. -/
theorem t4_of_no_pattern (hR : CycRed S R)
    (h : ∀ a b c, a ≠ b → b ≠ c → a ≠ c →
      Adj S R a (S.ι c) → Adj S R b (S.ι a) → Adj S R c (S.ι b) → False) :
    ¬ T4Fails S R := by
  intro hf
  obtain ⟨a, b, c, hab, hbc, hac, h1, h2, h3⟩ := (t4_fails_iff S R hR).1 hf
  exact h a b c hab hbc hac h1 h2 h3

end ACResearch.Round39.UndirT4

#print axioms ACResearch.Round39.UndirT4.t4_fails_iff
#print axioms ACResearch.Round39.UndirT4.t4_of_no_pattern
