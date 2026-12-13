import ACResearch.Round24.LeanCert
import Mathlib.GroupTheory.QuotientGroup.Defs

/-!
# Round 26 (`qn` track): a verified checker for quotient AC certificates

Certificates of the repository format `round24-quotient-ac-v1` act on an ordered pair of words in
`F₂ = FreeGroup (Fin 2)` by the moves `INV`, `RMUL`, `CONJ` (ordinary AC moves, translated into the
primitives `Cert.Move` of `Round24/LeanCert.lean`) and `QSUB i w`, which replaces `u_i` by a word
`w` that is equal to `u_i` in the one-relator quotient `F₂ ⧸ ⟨⟨rel⟩⟩`.

Here a relator substitution carries an explicit witness: `qsub i w g e` is accepted only if
`u_i⁻¹ w = g s g⁻¹` holds in `F₂` (checked on reduced words), where `s = rel` (`e = true`) or
`s = rel⁻¹` (`e = false`).

`qcheck_sound` proves: if `qcheck rel start target moves = true`, then the images of the decoded
start and target pairs in `F₂ ⧸ normalClosure {rel}` are AC-equivalent there (`ACEquiv` of
`Round24/LeanMoves.lean`: invert, multiply by the other coordinate, conjugate by any element).
Concrete instances are discharged by `decide` (kernel evaluation). No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round26.QnCert

open ACResearch.Round24 ACResearch.Round24.Cert Function

/-- Moves of a quotient certificate. -/
inductive QMove
  | ac (m : Move)
  | qsub (i : Fin 2) (w g : Word) (e : Bool)

/-- `rel` or its formal inverse. -/
def relw (rel : Word) (e : Bool) : Word := if e then rel else FreeGroup.invRev rel

/-- One move on reduced words; `none` if the move is malformed or its witness is wrong. -/
def qstep (rel : Word) : QMove → (Fin 2 → Word) → Option (Fin 2 → Word)
  | .ac m, r => step m r
  | .qsub i w g e, r =>
    if FreeGroup.reduce (FreeGroup.invRev (r i) ++ w) =
        FreeGroup.reduce (g ++ relw rel e ++ FreeGroup.invRev g)
    then some (update r i (FreeGroup.reduce w)) else none

/-- Replay a list of moves. -/
def qrun (rel : Word) : List QMove → (Fin 2 → Word) → Option (Fin 2 → Word)
  | [], r => some r
  | m :: ms, r =>
    match qstep rel m r with
    | some r' => qrun rel ms r'
    | none => none

/-- The checker: replay, then compare with the reduced target. -/
def qcheck (rel : Word) (start target : Fin 2 → Word) (ms : List QMove) : Bool :=
  match qrun rel ms start with
  | some r => decide (r 0 = FreeGroup.reduce (target 0) ∧ r 1 = FreeGroup.reduce (target 1))
  | none => false

/-- The normal closure of the relator. -/
def N (rel : Word) : Subgroup (FreeGroup (Fin 2)) := Subgroup.normalClosure {FreeGroup.mk rel}

instance (rel : Word) : (N rel).Normal := Subgroup.normalClosure_normal

/-- The quotient map `F₂ → F₂ ⧸ ⟨⟨rel⟩⟩`. -/
def π (rel : Word) : FreeGroup (Fin 2) →* (FreeGroup (Fin 2) ⧸ N rel) := QuotientGroup.mk' (N rel)

theorem mk_relw_mem (rel : Word) (e : Bool) : FreeGroup.mk (relw rel e) ∈ N rel := by
  have h : FreeGroup.mk rel ∈ N rel := Subgroup.subset_normalClosure (Set.mem_singleton _)
  cases e with
  | true => simpa [relw] using h
  | false =>
    simp only [relw, Bool.false_eq_true, ↓reduceIte]
    rw [← FreeGroup.inv_mk]
    exact (N rel).inv_mem h

/-- A witnessed substitution does not change the image in the quotient. -/
theorem π_eq_of_witness {rel u w g : Word} {e : Bool}
    (h : FreeGroup.reduce (FreeGroup.invRev u ++ w) =
      FreeGroup.reduce (g ++ relw rel e ++ FreeGroup.invRev g)) :
    π rel (FreeGroup.mk u) = π rel (FreeGroup.mk w) := by
  have h1 : FreeGroup.mk (FreeGroup.invRev u ++ w) =
      FreeGroup.mk (g ++ relw rel e ++ FreeGroup.invRev g) := FreeGroup.reduce.exact h
  have h2 : (FreeGroup.mk u)⁻¹ * FreeGroup.mk w =
      FreeGroup.mk g * FreeGroup.mk (relw rel e) * (FreeGroup.mk g)⁻¹ := by
    rw [FreeGroup.inv_mk, FreeGroup.mul_mk, h1, FreeGroup.inv_mk, FreeGroup.mul_mk,
      FreeGroup.mul_mk]
  have hmem : (FreeGroup.mk u)⁻¹ * FreeGroup.mk w ∈ N rel := by
    rw [h2]
    exact (inferInstance : (N rel).Normal).conj_mem _ (mk_relw_mem rel e) _
  simp only [π, QuotientGroup.mk'_apply]
  exact QuotientGroup.eq.mpr hmem

theorem qstep_sound {rel : Word} {m : QMove} {r r' : Fin 2 → Word}
    (h : qstep rel m r = some r') :
    ACEquiv (π rel ∘ decode r) (π rel ∘ decode r') := by
  cases m with
  | ac m => exact ACEquiv.map (π rel) (step_sound h)
  | qsub i w g e =>
    simp only [qstep] at h
    split_ifs at h with heq
    simp only [Option.some.injEq] at h
    subst h
    apply ACEquiv.of_eq
    funext k
    by_cases hk : k = i
    · subst hk
      simp only [comp_apply, decode_update, update_self, FreeGroup.reduce.self]
      exact π_eq_of_witness heq
    · simp only [comp_apply, decode_update, update_of_ne hk]

theorem qrun_sound (rel : Word) : ∀ (ms : List QMove) {r r' : Fin 2 → Word},
    qrun rel ms r = some r' → ACEquiv (π rel ∘ decode r) (π rel ∘ decode r')
  | [], r, r', h => by
    simp only [qrun, Option.some.injEq] at h
    subst h
    exact ACEquiv.refl _
  | m :: ms, r, r', h => by
    simp only [qrun] at h
    cases hm : qstep rel m r with
    | none => rw [hm] at h; exact absurd h (by simp)
    | some r'' =>
      rw [hm] at h
      exact (qstep_sound hm).trans (qrun_sound rel ms h)

/-- **Soundness of the quotient certificate checker.** -/
theorem qcheck_sound {rel : Word} {start target : Fin 2 → Word} {ms : List QMove}
    (h : qcheck rel start target ms = true) :
    ACEquiv (π rel ∘ decode start) (π rel ∘ decode target) := by
  unfold qcheck at h
  cases hr : qrun rel ms start with
  | none => rw [hr] at h; exact absurd h (by simp)
  | some r =>
    rw [hr] at h
    have h' := of_decide_eq_true h
    have h0 : decode r 0 = decode target 0 := by
      simp only [decode]; rw [h'.1, FreeGroup.reduce.self]
    have h1 : decode r 1 = decode target 1 := by
      simp only [decode]; rw [h'.2, FreeGroup.reduce.self]
    have : decode r = decode target := by
      funext k
      rcases k with ⟨_ | _ | k, hk⟩
      · exact h0
      · exact h1
      · omega
    exact (qrun_sound rel ms hr).trans (ACEquiv.of_eq (by rw [this]))

/-- Segmented checking: a certificate may be split at explicit intermediate pairs; each segment is
then a separate kernel evaluation. -/
def qseg (rel : Word) (r : Fin 2 → Word) (ms : List QMove) (r' : Fin 2 → Word) : Bool :=
  match qrun rel ms r with
  | some s => decide (s 0 = r' 0 ∧ s 1 = r' 1)
  | none => false

theorem qseg_sound {rel : Word} {r r' : Fin 2 → Word} {ms : List QMove}
    (h : qseg rel r ms r' = true) : ACEquiv (π rel ∘ decode r) (π rel ∘ decode r') := by
  unfold qseg at h
  cases hr : qrun rel ms r with
  | none => rw [hr] at h; exact absurd h (by simp)
  | some s =>
    rw [hr] at h
    have h' := of_decide_eq_true h
    have : s = r' := by
      funext k
      rcases k with ⟨_ | _ | k, hk⟩
      · exact h'.1
      · exact h'.2
      · omega
    subst this
    exact qrun_sound rel ms hr

/-! ### Negative controls -/

-- the relator `xy` of `F₂ ⧸ ⟨⟨xy⟩⟩`: substituting `x ↦ Y` is witnessed by `g = []`, `s = (xy)⁻¹`?
-- `x⁻¹ · Y = X Y = (y x)⁻¹`, which is conjugate to `(xy)⁻¹` by `x⁻¹`: g = [X], s = invRev [x,y].
example : qcheck [x, y] ![[x], [x]] ![[Y], [x]] [.qsub 0 [Y] [X] false] = true := by decide
-- a wrong witness is rejected
example : qcheck [x, y] ![[x], [x]] ![[Y], [x]] [.qsub 0 [Y] [] false] = false := by decide
-- a wrong target is rejected
example : qcheck [x, y] ![[x], [x]] ![[y], [x]] [.qsub 0 [Y] [X] false] = false := by decide

end ACResearch.Round26.QnCert

#print axioms ACResearch.Round26.QnCert.qcheck_sound
#print axioms ACResearch.Round26.QnCert.qseg_sound
