import Mathlib.Tactic

/-!
# Round 48, track thick: a kernel-checked Andrews–Curtis trivialisation of the W3 counterexample O*

research/round-48-thick.md §4.3.  The genus-3 orbit O* of R* = (xYYZY, xZZyZZy, xYzzXZXyzy) (minimal length 22)
has only wave-free diagrams at its (unique) Whitehead-minimal representative (computed, three independent tests),
and it is S³ because its group is trivial.  This file checks the group-theoretic half in Lean: the 19 Andrews–Curtis
moves of `certificates/round48_thick_ac_W3_counterexample.json` (found by `experiments/round47_thick_acpath.py`,
accepted by `experiments/round24_coordinator_acverify.py`) take R* to (Y, Z, X), a free basis of F(x, y, z).

* Words are lists of letters `(generator, inverted?)`, kept freely reduced by `red`.
* `Step` is one elementary AC move on a list of relators: inversion, multiplication by another relator or its inverse
  on either side (`i ≠ j`), conjugation by an arbitrary word, and exchange of two relators.
* `run_reach`: running any list of moves is a chain of `Step`s.  `ostar_ac`: R* reaches (Y, Z, X).

No `sorry`, no `native_decide` (the computation is checked by `decide`).
-/

namespace ACResearch.Round48.ThickAC

/-- A letter: generator index (0, 1, 2 = x, y, z) and inversion flag (`true` = inverse). -/
abbrev Letter := Fin 3 × Bool
/-- A word in the free group F(x, y, z). -/
abbrev Word := List Letter

/-- The inverse letter. -/
def linv (a : Letter) : Letter := (a.1, !a.2)

/-- One step of stack-based free reduction (the stack holds the reduced prefix, reversed). -/
def push (acc : Word) (a : Letter) : Word :=
  match acc with
  | b :: t => if b = linv a then t else a :: b :: t
  | [] => [a]

/-- Free reduction. -/
def red (w : Word) : Word := (w.foldl push []).reverse

/-- The inverse word. -/
def winv (w : Word) : Word := (w.map linv).reverse

/-- `pw true w = w⁻¹`, `pw false w = w`. -/
def pw (s : Bool) (w : Word) : Word := if s then winv w else w

/-- One elementary Andrews–Curtis move on a list of relators. -/
inductive Step : List Word → List Word → Prop
  | inv (t : List Word) (i : Nat) : Step t (t.set i (winv (t.getD i [])))
  | mulR (t : List Word) (i j : Nat) (s : Bool) (h : i ≠ j) :
      Step t (t.set i (red (t.getD i [] ++ pw s (t.getD j []))))
  | mulL (t : List Word) (i j : Nat) (s : Bool) (h : i ≠ j) :
      Step t (t.set i (red (pw s (t.getD j []) ++ t.getD i [])))
  | conj (t : List Word) (i : Nat) (g : Word) : Step t (t.set i (red (g ++ t.getD i [] ++ winv g)))
  | swap (t : List Word) (i j : Nat) : Step t ((t.set i (t.getD j [])).set j (t.getD i []))

/-- Moves as data. -/
inductive Move
  | inv (i : Nat)
  | mulR (i j : Nat) (s : Bool)
  | mulL (i j : Nat) (s : Bool)
  | conj (i : Nat) (g : Word)
  | swap (i j : Nat)

/-- The effect of a move (a product with `i = j` is ignored). -/
def apply (t : List Word) : Move → List Word
  | .inv i => t.set i (winv (t.getD i []))
  | .mulR i j s => if i = j then t else t.set i (red (t.getD i [] ++ pw s (t.getD j [])))
  | .mulL i j s => if i = j then t else t.set i (red (pw s (t.getD j []) ++ t.getD i []))
  | .conj i g => t.set i (red (g ++ t.getD i [] ++ winv g))
  | .swap i j => (t.set i (t.getD j [])).set j (t.getD i [])

/-- Run a list of moves. -/
def run (t : List Word) (ms : List Move) : List Word := ms.foldl apply t

theorem apply_reach (t : List Word) (m : Move) : Relation.ReflTransGen Step t (apply t m) := by
  cases m with
  | inv i => exact Relation.ReflTransGen.single (Step.inv t i)
  | mulR i j s =>
    by_cases h : i = j
    · simp only [apply, h, ↓reduceIte]; exact Relation.ReflTransGen.refl
    · simp only [apply, h, ↓reduceIte]; exact Relation.ReflTransGen.single (Step.mulR t i j s h)
  | mulL i j s =>
    by_cases h : i = j
    · simp only [apply, h, ↓reduceIte]; exact Relation.ReflTransGen.refl
    · simp only [apply, h, ↓reduceIte]; exact Relation.ReflTransGen.single (Step.mulL t i j s h)
  | conj i g => exact Relation.ReflTransGen.single (Step.conj t i g)
  | swap i j => exact Relation.ReflTransGen.single (Step.swap t i j)

/-- Running any list of moves is a chain of elementary AC moves. -/
theorem run_reach (ms : List Move) : ∀ t : List Word, Relation.ReflTransGen Step t (run t ms) := by
  induction ms with
  | nil => intro t; exact Relation.ReflTransGen.refl
  | cons m ms ih =>
    intro t
    exact (apply_reach t m).trans (ih (apply t m))

/-- R* = (xYYZY, xZZyZZy, xYzzXZXyzy). -/
def rstar : List Word :=
  [[(0, false), (1, true), (1, true), (2, true), (1, true)],
   [(0, false), (2, true), (2, true), (1, false), (2, true), (2, true), (1, false)],
   [(0, false), (1, true), (2, false), (2, false), (0, true), (2, true), (0, true), (1, false), (2, false), (1, false)]]

/-- The 19 moves of `certificates/round48_thick_ac_W3_counterexample.json`. -/
def cert : List Move :=
  [.conj 0 [(1, false), (0, true)],
   .mulR 2 0 false,
   .conj 0 [(0, false), (1, true)],
   .mulR 2 0 true,
   .conj 2 [(0, false), (2, true), (2, true), (1, false), (0, true)],
   .mulR 0 2 false,
   .conj 2 [(0, false), (1, true), (2, false), (2, false), (0, true)],
   .conj 0 [(1, false), (0, true)],
   .mulR 1 0 false,
   .conj 0 [(0, false), (1, true)],
   .conj 0 [(2, false), (0, true)],
   .conj 1 [(1, true)],
   .conj 2 [(1, true), (0, false), (2, true), (2, true), (1, false), (0, true)],
   .mulL 1 2 false,
   .mulL 0 1 false,
   .mulR 2 0 false,
   .mulL 1 0 false,
   .mulL 2 1 false,
   .mulL 2 1 false]

/-- (Y, Z, X): the inverses of the generators, in another order — a free basis. -/
def basisYZX : List Word := [[(1, true)], [(2, true)], [(0, true)]]

theorem run_cert : run rstar cert = basisYZX := by decide

/-- **O\* is AC-trivial**: R* is carried to the free basis (Y, Z, X) by elementary AC moves. -/
theorem ostar_ac : Relation.ReflTransGen Step rstar basisYZX := by
  have h := run_reach cert rstar
  rw [run_cert] at h
  exact h

end ACResearch.Round48.ThickAC

#print axioms ACResearch.Round48.ThickAC.run_reach
#print axioms ACResearch.Round48.ThickAC.run_cert
#print axioms ACResearch.Round48.ThickAC.ostar_ac
