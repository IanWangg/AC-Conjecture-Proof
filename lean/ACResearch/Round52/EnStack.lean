import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
# Round 52, track en: stack-reduction semantics, the frame lemma, pumping and periodic concatenation
(research/round-52-en.md §1.3)

Syllables of `Q = ℤ/5 ∗ ℤ/2` are encoded as in `experiments/round51_en_*.py`: `k ∈ {1,2,3,4}` is `a^k`, `5` is `b`.
A stack is a list with its top first; `push` is one step of the left-to-right reduction (`b·b = 1`,
`a^h a^s = a^{h+s}`, popped when `h + s ≡ 0 mod 5`) and `run st l` reduces the syllable list `l` on the stack `st`.

`runAbove b top v` runs `v` on the stack part `top` lying above a base entry `b`, and fails (`none`) as soon as a syllable
would interact with the base (the top part is empty and the syllable lies in the factor of `b`): it is the formal version
of "the reduction never touches its base".

* `frame`: if `runAbove b top v = some top'`, then for every `base`, `run (top ++ b :: base) v = top' ++ b :: base`
  (a reduction that never touches its base entry performs the same operations on any stack below it) — the step used in
  Round 51's Lemmas 1.9, 1.10, 1.15, 1.16(a) and in Round 50's Fact A.
* `runAbove_congr`: `runAbove b` depends on `b` only through its factor.
* `pump_x`, `pump_X` (core of Round 51 Lemma 1.9 / 1.10): if the rest `v` of the word never touches the last syllable of a
  literal `x` (resp. `X`), then inserting one more `x` (resp. `X`) after it inserts exactly its image, untouched, into the
  final stack, and deleting it removes exactly that image.
* `periodic` (core of Round 51 Lemma 1.15(a)): if the linear reduction of `u` never touches a base whose factor is that of
  the top syllable of its result `τ`, then `u^N` reduces to `τ^N` on that base, for every `N`.
* `bridge_x_j0` … `bridge_x_j4`, `bridge_X_j3`, `bridge_X_j4`: the witnesses of the bridge table (Round 51 Lemma 1.5,
  recomputed in Round 52 by `experiments/round52_en_costgram.cpp`) never touch the base and reduce to exactly `P^j`;
  their costs `9 (letters) − 9 j` are 144, 126, 126, 162, 198.

All proofs are kernel-checked (`decide`, `simp`, induction); no `sorry`, no `native_decide`.
-/

namespace ACResearch.Round52.EnStack

/-- the factor of a syllable: `true` for `b` -/
def isB (s : Nat) : Bool := s == 5

/-- push one syllable onto a stack (top first) -/
def push (st : List Nat) (s : Nat) : List Nat :=
  match st with
  | [] => [s]
  | h :: tl =>
    if isB h == isB s then
      (if isB s then tl else (if (h + s) % 5 = 0 then tl else ((h + s) % 5) :: tl))
    else s :: h :: tl

/-- reduce a syllable list on a stack -/
def run (st : List Nat) (l : List Nat) : List Nat := l.foldl push st

/-- one step above a base entry `b`: fails if it would touch the base -/
def pushAbove (b : Nat) : List Nat → Nat → Option (List Nat)
  | [], s => if isB b == isB s then none else some [s]
  | t :: r, s => some (push (t :: r) s)

/-- a run above a base entry `b`; `none` if it ever touches the base -/
def runAbove (b : Nat) : List Nat → List Nat → Option (List Nat)
  | top, [] => some top
  | top, s :: v =>
    match pushAbove b top s with
    | none => none
    | some t => runAbove b t v

theorem run_nil (st : List Nat) : run st [] = st := rfl

theorem run_cons (st : List Nat) (s : Nat) (v : List Nat) : run st (s :: v) = run (push st s) v := rfl

theorem run_append (st l₁ l₂ : List Nat) : run st (l₁ ++ l₂) = run (run st l₁) l₂ := by
  simp [run, List.foldl_append]

/-- one step of the frame lemma -/
theorem push_frame (b : Nat) (base top t : List Nat) (s : Nat) (h : pushAbove b top s = some t) :
    push (top ++ b :: base) s = t ++ b :: base := by
  cases top with
  | nil =>
    simp only [pushAbove] at h
    by_cases hb : (isB b == isB s) = true
    · simp [hb] at h
    · simp only [hb] at h
      simp only [Bool.false_eq_true, ite_false, Option.some.injEq] at h
      subst h
      simp only [List.nil_append, push, hb, List.cons_append]
      simp
  | cons t0 r =>
    simp only [pushAbove, Option.some.injEq] at h
    subst h
    simp only [List.cons_append, push]
    split_ifs <;> simp

/-- **Frame lemma.** A reduction that never touches its base entry acts in the same way on every stack below it. -/
theorem frame (b : Nat) (base : List Nat) :
    ∀ (v top top' : List Nat), runAbove b top v = some top' → run (top ++ b :: base) v = top' ++ b :: base := by
  intro v
  induction v with
  | nil =>
    intro top top' h
    simp only [runAbove, Option.some.injEq] at h
    subst h; rfl
  | cons s v ih =>
    intro top top' h
    simp only [runAbove] at h
    cases hp : pushAbove b top s with
    | none => rw [hp] at h; exact absurd h (by simp)
    | some t =>
      rw [hp] at h
      rw [run_cons, push_frame b base top t s hp]
      exact ih t top' h

theorem pushAbove_congr (b b' : Nat) (hb : isB b = isB b') (top : List Nat) (s : Nat) :
    pushAbove b top s = pushAbove b' top s := by
  cases top with
  | nil => simp [pushAbove, hb]
  | cons t r => simp [pushAbove]

/-- `runAbove b` depends on `b` only through its factor -/
theorem runAbove_congr (b b' : Nat) (hb : isB b = isB b') :
    ∀ (v top : List Nat), runAbove b top v = runAbove b' top v := by
  intro v
  induction v with
  | nil => intro top; rfl
  | cons s v ih =>
    intro top
    simp only [runAbove]
    rw [pushAbove_congr b b' hb top s]
    cases pushAbove b' top s with
    | none => rfl
    | some t => exact ih t

/-! ### Letter images and pumping -/

def imx : List Nat := [3, 5, 2, 5, 3, 5]
def imX : List Nat := [5, 2, 5, 3, 5, 2]
def imy : List Nat := [5, 2]
def imY : List Nat := [3, 5]

/-- the image of `x` is pushed cleanly onto a stack with top `b` and leaves `b` on top -/
theorem push_imx (base : List Nat) : run (5 :: base) imx = imx.reverse ++ 5 :: base := by
  simp [run, imx, push, isB]

/-- the image of `X` is pushed cleanly onto a stack with top `a²` and leaves `a²` on top -/
theorem push_imX (base : List Nat) : run (2 :: base) imX = imX.reverse ++ 2 :: base := by
  simp [run, imX, push, isB]

/-- **Pumping, `x`** (core of Round 51 Lemmas 1.9, 1.10): let the rest `v` of the word, run above the last syllable `b` of
a literal `x`, never touch it.  Then with one more `x` inserted the final stack is the old one with the image of `x`
inserted (untouched) above that syllable, and conversely the old stack is recovered by deleting it. -/
theorem pump_x (v top' base : List Nat) (h : runAbove 5 [] v = some top') :
    run (5 :: base) (imx ++ v) = top' ++ (imx.reverse ++ 5 :: base) ∧
    run (5 :: base) v = top' ++ 5 :: base := by
  constructor
  · rw [run_append, push_imx]
    have e : imx.reverse ++ 5 :: base = [] ++ 5 :: ([3, 5, 2, 5, 3] ++ 5 :: base) := by simp [imx]
    rw [e, frame 5 _ v [] top' h]
    simp
  · exact frame 5 base v [] top' h

/-- **Pumping, `X`**: the same with the last syllable `a²` of a literal `X`. -/
theorem pump_X (v top' base : List Nat) (h : runAbove 2 [] v = some top') :
    run (2 :: base) (imX ++ v) = top' ++ (imX.reverse ++ 2 :: base) ∧
    run (2 :: base) v = top' ++ 2 :: base := by
  constructor
  · rw [run_append, push_imX]
    have e : imX.reverse ++ 2 :: base = [] ++ 2 :: ([5, 3, 5, 2, 5] ++ 2 :: base) := by simp [imX]
    rw [e, frame 2 _ v [] top' h]
    simp
  · exact frame 2 base v [] top' h

/-! ### Periodic concatenation (core of Round 51 Lemma 1.15(a)) -/

/-- `u` repeated `N` times (as an input word) -/
def wpow (u : List Nat) : Nat → List Nat
  | 0 => []
  | n + 1 => wpow u n ++ u

/-- `τ` stacked `N` times (the top copy first) -/
def spow (τ : List Nat) : Nat → List Nat
  | 0 => []
  | n + 1 => τ ++ spow τ n

/-- **Periodic concatenation.** If the linear reduction of `u` on a base entry `e` never touches it and produces the
stack part `τ = e' :: ρ` whose top syllable `e'` lies in the factor of `e`, then `u^N` reduces to `τ^N` on that base. -/
theorem periodic (e e' : Nat) (ρ base u : List Nat) (he : isB e' = isB e)
    (h : runAbove e [] u = some (e' :: ρ)) :
    ∀ N : Nat, run (e :: base) (wpow u N) = spow (e' :: ρ) N ++ e :: base := by
  intro N
  induction N with
  | zero => rfl
  | succ n ih =>
    rw [wpow, run_append, ih]
    cases n with
    | zero =>
      have := frame e base u [] (e' :: ρ) h
      simpa [spow] using this
    | succ m =>
      have h' : runAbove e' [] u = some (e' :: ρ) := by rw [runAbove_congr e' e he]; exact h
      have e1 : spow (e' :: ρ) (m + 1) ++ e :: base
          = [] ++ e' :: (ρ ++ spow (e' :: ρ) m ++ e :: base) := by simp [spow]
      rw [e1, frame e' _ u [] (e' :: ρ) h']
      simp [spow]

/-! ### Bridge witnesses (Round 51 Lemma 1.5; Round 52 `round52_en_costgram.cpp`)

A word is a list of letters `0 = x, 1 = X, 2 = y, 3 = Y`; its syllable image is `img`. -/

def limg : Nat → List Nat
  | 0 => imx
  | 1 => imX
  | 2 => imy
  | _ => imY

def img (w : List Nat) : List Nat := (w.map limg).flatten

/-- `P₊^j` as a stack part above the base (top first) -/
def pplus (j : Nat) : List Nat := spow imx.reverse j
def pminus (j : Nat) : List Nat := spow imX.reverse j

-- x y X Y Y Y X Y Y Y X y x y y y   (j = 0, cost 9·16 = 144)
def bx0 : List Nat := [0, 2, 1, 3, 3, 3, 1, 3, 3, 3, 1, 2, 0, 2, 2, 2]
-- Y x y y y x y y y x Y X Y Y Y      (j = 1, cost 9·15 − 9 = 126)
def bx1 : List Nat := [3, 0, 2, 2, 2, 0, 2, 2, 2, 0, 3, 1, 3, 3, 3]
-- x y x y y y x y X Y Y Y X Y Y Y    (j = 2, cost 9·16 − 18 = 126)
def bx2 : List Nat := [0, 2, 0, 2, 2, 2, 0, 2, 1, 3, 3, 3, 1, 3, 3, 3]
-- x y x y y y x y y X Y Y X y y x y y y x y   (j = 3, cost 9·21 − 27 = 162)
def bx3 : List Nat := [0, 2, 0, 2, 2, 2, 0, 2, 2, 1, 3, 3, 1, 2, 2, 0, 2, 2, 2, 0, 2]
-- x y x y y y x y y X Y Y X Y X Y Y X y y x y y y x y   (j = 4, cost 9·26 − 36 = 198)
def bx4 : List Nat := [0, 2, 0, 2, 2, 2, 0, 2, 2, 1, 3, 3, 1, 3, 1, 3, 3, 1, 2, 2, 0, 2, 2, 2, 0, 2]
-- X Y X Y Y Y X Y Y x y y x Y Y X Y Y Y X Y   (s = X, j = 3)
def bX3 : List Nat := [1, 3, 1, 3, 3, 3, 1, 3, 3, 0, 2, 2, 0, 3, 3, 1, 3, 3, 3, 1, 3]
-- X Y X Y Y Y X Y Y x y y x y x y y x Y Y X Y Y Y X Y   (s = X, j = 4)
def bX4 : List Nat := [1, 3, 1, 3, 3, 3, 1, 3, 3, 0, 2, 2, 0, 2, 0, 2, 2, 0, 3, 3, 1, 3, 3, 3, 1, 3]

theorem bridge_x_j0 : runAbove 5 [] (img bx0) = some (pplus 0) := by decide
theorem bridge_x_j1 : runAbove 5 [] (img bx1) = some (pplus 1) := by decide
theorem bridge_x_j2 : runAbove 5 [] (img bx2) = some (pplus 2) := by decide
theorem bridge_x_j3 : runAbove 5 [] (img bx3) = some (pplus 3) := by decide
theorem bridge_x_j4 : runAbove 5 [] (img bx4) = some (pplus 4) := by decide
theorem bridge_X_j3 : runAbove 2 [] (img bX3) = some (pminus 3) := by decide
theorem bridge_X_j4 : runAbove 2 [] (img bX4) = some (pminus 4) := by decide

/-- the costs `9 · (number of letters) − 9 j` of the witnesses -/
theorem bridge_costs :
    9 * bx0.length - 0 = 144 ∧ 9 * bx1.length - 9 = 126 ∧ 9 * bx2.length - 18 = 126 ∧
    9 * bx3.length - 27 = 162 ∧ 9 * bx4.length - 36 = 198 ∧
    9 * bX3.length - 27 = 162 ∧ 9 * bX4.length - 36 = 198 := by decide

/-- with the frame lemma, a bridge witness can be placed on any stack whose top is the last syllable of `x` -/
theorem bridge_x_j3_any (base : List Nat) : run (5 :: base) (img bx3) = pplus 3 ++ 5 :: base :=
  frame 5 base (img bx3) [] (pplus 3) bridge_x_j3

end ACResearch.Round52.EnStack
