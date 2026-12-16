/-
Round 47, track `twfam` (research/round-47-twfam.md §2.1–2.2): the letter-level core of Lemma T and Lemma P.

Letters `x, X, y, Y` with sign (`x, y` positive) and inverse.  A *reduced alternating segment* is a list in which
consecutive letters are not inverse to each other and have different signs (the blocks of Round 46, §4.2).

* `redAlt_typeA`: in a reduced alternating segment all letters lie in `{x, Y}` or all lie in `{y, X}`;
  `redAlt_pos_alt`: the signs alternate.  Hence (`block_shape_x`, `block_shape_X`) a block starting with `x`
  alternates `x, Y, x, Y, …` and one starting with `X` alternates `X, y, X, y, …`: the long blocks are
  `x(Yx)^q, y(Xy)^q, X(yX)^q, Y(xY)^q`, which is the first step of the proof of Lemma T.
* `L_junction_pm`, `L_junction_mp`, `R_junction_pm`, `R_junction_mp`, `L_run_no_cancel`, `R_run_no_cancel`: for the
  positive automorphisms `L = (x ↦ x, y ↦ yx)` and `R = (x ↦ yx, y ↦ y)`, at a reduced (+,−) junction `a b` the
  images under `L` cancel in exactly one letter pair (the last letter of `L a` against the first letter of `L b`;
  when both runs have length ≥ 2, with `p` the letter before `a` and `n` the letter after `b`, the new neighbours do
  not cancel); at a (−,+) junction and inside a run the images under `L` do not cancel at all; symmetrically for `R`
  with the junction types exchanged.  This is the local content of Lemma P (one letter lost per side at each (+,−)
  junction under `L`, nothing else cancels; vanishing runs are the merge case, treated in the report).

No sorry, no native_decide.
-/
import Mathlib.Tactic

namespace ACResearch.Round47.TwFam

inductive Letter
  | x | X | y | Y
  deriving DecidableEq, Repr

open Letter

/-- the sign of a letter (`true` = positive) -/
def Letter.pos : Letter → Bool
  | x => true
  | y => true
  | X => false
  | Y => false

/-- the inverse letter -/
def Letter.inv : Letter → Letter
  | x => X
  | X => x
  | y => Y
  | Y => y

/-- `true` on `{x, Y}`, `false` on `{y, X}` -/
def Letter.typeA : Letter → Bool
  | x => true
  | Y => true
  | y => false
  | X => false

/-- reduced alternating segment -/
def RedAlt : List Letter → Prop
  | a :: b :: l => b ≠ a.inv ∧ a.pos ≠ b.pos ∧ RedAlt (b :: l)
  | _ => True

theorem step_typeA (a b : Letter) (h1 : b ≠ a.inv) (h2 : a.pos ≠ b.pos) : b.typeA = a.typeA := by
  cases a <;> cases b <;> simp_all [Letter.inv, Letter.pos, Letter.typeA]

/-- In a reduced alternating segment all letters have the type of the first letter. -/
theorem redAlt_typeA : ∀ (l : List Letter) (a : Letter), RedAlt (a :: l) → ∀ c ∈ a :: l, c.typeA = a.typeA
  | [], a, _, c, hc => by
      simp at hc
      rw [hc]
  | b :: l, a, h, c, hc => by
      obtain ⟨h1, h2, h3⟩ := h
      have hb : b.typeA = a.typeA := step_typeA a b h1 h2
      rcases List.mem_cons.mp hc with hca | hcl
      · rw [hca]
      · rw [redAlt_typeA l b h3 c hcl, hb]

/-- the signs alternate along a reduced alternating segment -/
theorem redAlt_pos_alt : ∀ (l : List Letter) (a : Letter), RedAlt (a :: l) →
    ∀ i (hi : i < (a :: l).length), ((a :: l)[i]).pos = (if i % 2 = 0 then a.pos else !a.pos)
  | [], a, _, i, hi => by
      simp at hi
      subst hi
      simp
  | b :: l, a, h, i, hi => by
      obtain ⟨h1, h2, h3⟩ := h
      have hb : b.pos = !a.pos := by
        cases a <;> cases b <;> simp_all [Letter.pos]
      cases i with
      | zero => simp
      | succ j =>
          have hj : j < (b :: l).length := by simpa using hi
          have := redAlt_pos_alt l b h3 j hj
          simp only [List.getElem_cons_succ]
          rw [this, hb]
          rcases Nat.mod_two_eq_zero_or_one j with hj0 | hj1
          · have : (j + 1) % 2 = 1 := by omega
            simp [hj0, this]
          · have : (j + 1) % 2 = 0 := by omega
            simp [hj1, this]

/-- A letter is determined by its type and its sign. -/
theorem letter_of_type_pos (c : Letter) : c = (if c.typeA then (if c.pos then x else Y) else (if c.pos then y else X)) := by
  cases c <;> rfl

/-- **Block shape.** A reduced alternating segment starting with `x` is `x, Y, x, Y, …` (position `i` holds `x` for
even `i` and `Y` for odd `i`); starting with `X` it is `X, y, X, y, …`. -/
theorem block_shape_x (l : List Letter) (h : RedAlt (x :: l)) (i : ℕ) (hi : i < (x :: l).length) :
    (x :: l)[i] = (if i % 2 = 0 then x else Y) := by
  have ht := redAlt_typeA l x h _ (List.getElem_mem hi)
  have hp := redAlt_pos_alt l x h i hi
  set c := (x :: l)[i]
  rw [letter_of_type_pos c, ht, hp]
  by_cases h0 : i % 2 = 0 <;> simp [h0, Letter.typeA, Letter.pos]

theorem block_shape_X (l : List Letter) (h : RedAlt (X :: l)) (i : ℕ) (hi : i < (X :: l).length) :
    (X :: l)[i] = (if i % 2 = 0 then X else y) := by
  have ht := redAlt_typeA l X h _ (List.getElem_mem hi)
  have hp := redAlt_pos_alt l X h i hi
  set c := (X :: l)[i]
  rw [letter_of_type_pos c, ht, hp]
  by_cases h0 : i % 2 = 0 <;> simp [h0, Letter.typeA, Letter.pos]

/-! ### Junctions under `L` and `R` (Lemma P, local form) -/

/-- images of letters under `L = (x ↦ x, y ↦ yx)` -/
def Limg : Letter → List Letter
  | x => [x]
  | y => [y, x]
  | X => [X]
  | Y => [X, Y]

/-- images of letters under `R = (x ↦ yx, y ↦ y)` -/
def Rimg : Letter → List Letter
  | x => [y, x]
  | y => [y]
  | X => [X, Y]
  | Y => [Y]

/-- Under `L`, at a reduced (+,−) junction `a b` the last letter of `L a` and the first letter of `L b` are inverse,
and after cancelling them the new neighbours do not cancel.  Here `p` is the positive letter before `a` and `n` the
negative letter after `b` (runs of length ≥ 2 on both sides; a run that vanishes is the merge case of Lemma P): the
remaining end of the positive side is `y` if `a = y` and the last letter of `L p` otherwise, the remaining start of
the negative side is `Y` if `b = Y` and the first letter of `L n` otherwise. -/
theorem L_junction_pm (p a b n : Letter) (hp : p.pos = true) (ha : a.pos = true) (hb : b.pos = false)
    (hn : n.pos = false) (hab : b ≠ a.inv) :
    (Limg b).head? = some ((Limg a).getLast?.getD x).inv ∧
    (let e := if a = y then y else ((Limg p).getLast?.getD x)
     let f := if b = Y then Y else ((Limg n).head?.getD X)
     f ≠ e.inv) := by
  cases p <;> cases a <;> cases b <;> cases n <;> simp_all [Limg, Letter.pos, Letter.inv]

/-- Under `L`, a reduced (−,+) junction does not cancel. -/
theorem L_junction_mp (a b : Letter) (ha : a.pos = false) (hb : b.pos = true) (hab : b ≠ a.inv) :
    (Limg b).head? ≠ some ((Limg a).getLast?.getD x).inv := by
  cases a <;> cases b <;> simp_all [Limg, Letter.pos, Letter.inv]

/-- Under `R`, a reduced (+,−) junction does not cancel. -/
theorem R_junction_pm (a b : Letter) (ha : a.pos = true) (hb : b.pos = false) (hab : b ≠ a.inv) :
    (Rimg b).head? ≠ some ((Rimg a).getLast?.getD x).inv := by
  cases a <;> cases b <;> simp_all [Rimg, Letter.pos, Letter.inv]

/-- Under `R`, at a reduced (−,+) junction `a b` exactly one pair cancels (mirror image of `L_junction_pm`). -/
theorem R_junction_mp (p a b n : Letter) (hp : p.pos = false) (ha : a.pos = false) (hb : b.pos = true)
    (hn : n.pos = true) (hab : b ≠ a.inv) :
    (Rimg b).head? = some ((Rimg a).getLast?.getD x).inv ∧
    (let e := if a = X then X else ((Rimg p).getLast?.getD Y)
     let f := if b = x then x else ((Rimg n).head?.getD y)
     f ≠ e.inv) := by
  cases p <;> cases a <;> cases b <;> cases n <;> simp_all [Rimg, Letter.pos, Letter.inv]

/-- Images of letters inside a run do not cancel (positive images are positive words, negative images negative). -/
theorem L_run_no_cancel (a b : Letter) (hab : a.pos = b.pos) :
    (Limg b).head? ≠ some ((Limg a).getLast?.getD x).inv := by
  cases a <;> cases b <;> simp_all [Limg, Letter.pos, Letter.inv]

theorem R_run_no_cancel (a b : Letter) (hab : a.pos = b.pos) :
    (Rimg b).head? ≠ some ((Rimg a).getLast?.getD x).inv := by
  cases a <;> cases b <;> simp_all [Rimg, Letter.pos, Letter.inv]

end ACResearch.Round47.TwFam

#print axioms ACResearch.Round47.TwFam.redAlt_typeA
#print axioms ACResearch.Round47.TwFam.redAlt_pos_alt
#print axioms ACResearch.Round47.TwFam.block_shape_x
#print axioms ACResearch.Round47.TwFam.block_shape_X
#print axioms ACResearch.Round47.TwFam.L_junction_pm
#print axioms ACResearch.Round47.TwFam.L_junction_mp
#print axioms ACResearch.Round47.TwFam.R_junction_pm
#print axioms ACResearch.Round47.TwFam.R_junction_mp
#print axioms ACResearch.Round47.TwFam.L_run_no_cancel
#print axioms ACResearch.Round47.TwFam.R_run_no_cancel
