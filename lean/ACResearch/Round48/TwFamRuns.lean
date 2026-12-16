/-
Round 48, track `twfam` (research/round-48-twfam.md §4): the run-level bookkeeping of Lemma P (Round 47) and the
uniform no-triple criterion.

Model.  An x/Y-stretch of a cyclic word, together with its two bounding (mixed) runs, is a list of tokens:
pure runs `x n`, `Y n` (n ≥ 1 letters) and mixed runs `cutP` (positive), `cutN` (negative).  By Lemma P (letter
level: Round 47 `L_junction_pm`, `L_junction_mp`, `L_run_no_cancel`; merges: Round 47 §2.2) the automorphism
`L = (x ↦ x, y ↦ yx)` acts on such a list by
* `x n ↦ x (n - 1)` (the run vanishes if n = 1), `Y 1 ↦ Y 1`, `Y n ↦ cutN` (n ≥ 2: the image `Y(XY)^(n-1)` is mixed),
  mixed runs stay mixed with the same sign (`mapL`);
* then runs of the same sign that became adjacent (because an x-run vanished) merge: `Y a, Y b ↦ Y (a + b)`, and a
  pure Y-run merging with a negative mixed run gives a negative mixed run (`mergeN`).
`R = (x ↦ yx, y ↦ y)` is the mirror image (`mapR`, `mergeP`).

Theorems (complete proofs, checked by the kernel; axioms in results/round48_twfam_lean.txt):
* `stepL_pureRuns_le`, `stepR_pureRuns_le`: the number of pure runs never increases;
* `stepL_pureLen_le`, `stepR_pureLen_le`: the number of letters in pure runs never increases
  (pure runs CAN lengthen by merging, e.g. `x x Y x Y x x ↦ x Y Y x x` under L, so the right invariant is the total,
  not the individual lengths);
* `iterL_R_pureRuns_le`: the same for any word in L, R (`iter`);
* `tripleRuns`, `tripleLen`: the pattern of Lemma T for slice k ≥ 1, `Y(xY)^(q₁-1) xx Y(xY)^(q₂-1) xx Y(xY)^(q₃-1)`
  with (q₁, q₂, q₃) ∈ {(k, k+1, k), (k+1, k, k+1)}, has 2(q₁ + q₂ + q₃) - 1 ≥ 6k + 1 pure runs and
  2(q₁ + q₂ + q₃) + 1 ≥ 6k + 3 pure letters;
* `no_triple_criterion`: hence, if a stretch has fewer than 6k + 1 pure runs (or fewer than 6k + 3 pure letters),
  no word obtained from it by L and R contains the slice-k pattern inside that stretch.
-/
import Mathlib.Tactic

namespace ACResearch.Round48.TwFamRuns

/-- tokens of a stretch: pure runs with their lengths, and mixed runs with their sign -/
inductive Tok
  | x (n : ℕ)
  | Y (n : ℕ)
  | cutP
  | cutN
  deriving DecidableEq, Repr

open Tok

/-- number of pure runs -/
def pureRuns : List Tok → ℕ
  | [] => 0
  | x _ :: l => pureRuns l + 1
  | Y _ :: l => pureRuns l + 1
  | cutP :: l => pureRuns l
  | cutN :: l => pureRuns l

/-- number of letters in pure runs -/
def pureLen : List Tok → ℕ
  | [] => 0
  | x n :: l => pureLen l + n
  | Y n :: l => pureLen l + n
  | cutP :: l => pureLen l
  | cutN :: l => pureLen l

/-- the image of one token under `L`, before merging -/
def tokL : Tok → List Tok
  | x n => if 2 ≤ n then [x (n - 1)] else []
  | Y n => if n = 1 then [Y 1] else [cutN]
  | cutP => [cutP]
  | cutN => [cutN]

/-- the image of one token under `R`, before merging -/
def tokR : Tok → List Tok
  | Y n => if 2 ≤ n then [Y (n - 1)] else []
  | x n => if n = 1 then [x 1] else [cutP]
  | cutP => [cutP]
  | cutN => [cutN]

def mapL (l : List Tok) : List Tok := l.flatMap tokL
def mapR (l : List Tok) : List Tok := l.flatMap tokR

/-- push one token onto an already merged list, merging adjacent negative tokens (a pure `Y`-run with a `Y`-run
or with a negative mixed run); used after an x-run vanished under `L` -/
def pushN : Tok → List Tok → List Tok
  | Y a, Y b :: l => Y (a + b) :: l
  | Y _, cutN :: l => cutN :: l
  | cutN, Y _ :: l => cutN :: l
  | cutN, cutN :: l => cutN :: l
  | t, l => t :: l

/-- the mirror image for positive tokens (after a Y-run vanished under `R`) -/
def pushP : Tok → List Tok → List Tok
  | x a, x b :: l => x (a + b) :: l
  | x _, cutP :: l => cutP :: l
  | cutP, x _ :: l => cutP :: l
  | cutP, cutP :: l => cutP :: l
  | t, l => t :: l

/-- merging all maximal blocks of adjacent negative tokens (structural recursion) -/
def mergeN : List Tok → List Tok
  | [] => []
  | t :: l => pushN t (mergeN l)

/-- merging all maximal blocks of adjacent positive tokens -/
def mergeP : List Tok → List Tok
  | [] => []
  | t :: l => pushP t (mergeP l)

def stepL (l : List Tok) : List Tok := mergeN (mapL l)
def stepR (l : List Tok) : List Tok := mergeP (mapR l)

theorem pureRuns_append (a b : List Tok) : pureRuns (a ++ b) = pureRuns a + pureRuns b := by
  induction a with
  | nil => simp [pureRuns]
  | cons t a ih => cases t <;> simp [pureRuns, ih] <;> omega

theorem pureLen_append (a b : List Tok) : pureLen (a ++ b) = pureLen a + pureLen b := by
  induction a with
  | nil => simp [pureLen]
  | cons t a ih => cases t <;> simp [pureLen, ih] <;> omega

theorem pureRuns_cons (t : Tok) (l : List Tok) : pureRuns (t :: l) = pureRuns [t] + pureRuns l := by
  rw [show t :: l = [t] ++ l from rfl, pureRuns_append]

theorem pureLen_cons (t : Tok) (l : List Tok) : pureLen (t :: l) = pureLen [t] + pureLen l := by
  rw [show t :: l = [t] ++ l from rfl, pureLen_append]

theorem pushN_le : ∀ (t : Tok) (l : List Tok),
    pureRuns (pushN t l) ≤ pureRuns (t :: l) ∧ pureLen (pushN t l) ≤ pureLen (t :: l)
  | Y a, Y b :: l => by simp only [pushN, pureRuns, pureLen]; omega
  | Y _, cutN :: l => by simp only [pushN, pureRuns, pureLen]; omega
  | cutN, Y _ :: l => by simp only [pushN, pureRuns, pureLen]; omega
  | cutN, cutN :: l => by simp only [pushN, pureRuns, pureLen]; omega
  | Y _, [] => by simp [pushN]
  | Y _, x _ :: l => by simp [pushN]
  | Y _, cutP :: l => by simp [pushN]
  | cutN, [] => by simp [pushN]
  | cutN, x _ :: l => by simp [pushN]
  | cutN, cutP :: l => by simp [pushN]
  | x _, l => by simp [pushN]
  | cutP, l => by simp [pushN]

theorem pushP_le : ∀ (t : Tok) (l : List Tok),
    pureRuns (pushP t l) ≤ pureRuns (t :: l) ∧ pureLen (pushP t l) ≤ pureLen (t :: l)
  | x a, x b :: l => by simp only [pushP, pureRuns, pureLen]; omega
  | x _, cutP :: l => by simp only [pushP, pureRuns, pureLen]; omega
  | cutP, x _ :: l => by simp only [pushP, pureRuns, pureLen]; omega
  | cutP, cutP :: l => by simp only [pushP, pureRuns, pureLen]; omega
  | x _, [] => by simp [pushP]
  | x _, Y _ :: l => by simp [pushP]
  | x _, cutN :: l => by simp [pushP]
  | cutP, [] => by simp [pushP]
  | cutP, Y _ :: l => by simp [pushP]
  | cutP, cutN :: l => by simp [pushP]
  | Y _, l => by simp [pushP]
  | cutN, l => by simp [pushP]

/-- merging never increases the number of pure runs nor the number of pure letters -/
theorem mergeN_le (l : List Tok) : pureRuns (mergeN l) ≤ pureRuns l ∧ pureLen (mergeN l) ≤ pureLen l := by
  induction l with
  | nil => simp [mergeN]
  | cons t l ih =>
      have h := pushN_le t (mergeN l)
      simp only [mergeN]
      rw [pureRuns_cons, pureLen_cons] at h
      rw [pureRuns_cons t l, pureLen_cons t l]
      omega

theorem mergeP_le (l : List Tok) : pureRuns (mergeP l) ≤ pureRuns l ∧ pureLen (mergeP l) ≤ pureLen l := by
  induction l with
  | nil => simp [mergeP]
  | cons t l ih =>
      have h := pushP_le t (mergeP l)
      simp only [mergeP]
      rw [pureRuns_cons, pureLen_cons] at h
      rw [pureRuns_cons t l, pureLen_cons t l]
      omega

theorem tokL_runs (t : Tok) : pureRuns (tokL t) ≤ pureRuns [t] := by
  cases t with
  | x n => by_cases h : 2 ≤ n <;> simp [tokL, pureRuns, h]
  | Y n => by_cases h : n = 1 <;> simp [tokL, pureRuns, h]
  | cutP => simp [tokL, pureRuns]
  | cutN => simp [tokL, pureRuns]

theorem tokL_len (t : Tok) : pureLen (tokL t) ≤ pureLen [t] := by
  cases t with
  | x n => by_cases h : 2 ≤ n <;> simp [tokL, pureLen, h]
  | Y n => by_cases h : n = 1 <;> simp [tokL, pureLen, h]
  | cutP => simp [tokL, pureLen]
  | cutN => simp [tokL, pureLen]

theorem tokR_runs (t : Tok) : pureRuns (tokR t) ≤ pureRuns [t] := by
  cases t with
  | Y n => by_cases h : 2 ≤ n <;> simp [tokR, pureRuns, h]
  | x n => by_cases h : n = 1 <;> simp [tokR, pureRuns, h]
  | cutP => simp [tokR, pureRuns]
  | cutN => simp [tokR, pureRuns]

theorem tokR_len (t : Tok) : pureLen (tokR t) ≤ pureLen [t] := by
  cases t with
  | Y n => by_cases h : 2 ≤ n <;> simp [tokR, pureLen, h]
  | x n => by_cases h : n = 1 <;> simp [tokR, pureLen, h]
  | cutP => simp [tokR, pureLen]
  | cutN => simp [tokR, pureLen]

theorem mapL_runs (l : List Tok) : pureRuns (mapL l) ≤ pureRuns l := by
  induction l with
  | nil => simp [mapL, pureRuns]
  | cons t l ih =>
      have h1 := tokL_runs t
      have h2 := pureRuns_cons t l
      simp only [mapL, List.flatMap_cons, pureRuns_append] at ih ⊢
      omega

theorem mapL_len (l : List Tok) : pureLen (mapL l) ≤ pureLen l := by
  induction l with
  | nil => simp [mapL, pureLen]
  | cons t l ih =>
      have h1 := tokL_len t
      have h2 := pureLen_cons t l
      simp only [mapL, List.flatMap_cons, pureLen_append] at ih ⊢
      omega

theorem mapR_runs (l : List Tok) : pureRuns (mapR l) ≤ pureRuns l := by
  induction l with
  | nil => simp [mapR, pureRuns]
  | cons t l ih =>
      have h1 := tokR_runs t
      have h2 := pureRuns_cons t l
      simp only [mapR, List.flatMap_cons, pureRuns_append] at ih ⊢
      omega

theorem mapR_len (l : List Tok) : pureLen (mapR l) ≤ pureLen l := by
  induction l with
  | nil => simp [mapR, pureLen]
  | cons t l ih =>
      have h1 := tokR_len t
      have h2 := pureLen_cons t l
      simp only [mapR, List.flatMap_cons, pureLen_append] at ih ⊢
      omega

theorem stepL_pureRuns_le (l : List Tok) : pureRuns (stepL l) ≤ pureRuns l :=
  le_trans (mergeN_le (mapL l)).1 (mapL_runs l)

theorem stepL_pureLen_le (l : List Tok) : pureLen (stepL l) ≤ pureLen l :=
  le_trans (mergeN_le (mapL l)).2 (mapL_len l)

theorem stepR_pureRuns_le (l : List Tok) : pureRuns (stepR l) ≤ pureRuns l :=
  le_trans (mergeP_le (mapR l)).1 (mapR_runs l)

theorem stepR_pureLen_le (l : List Tok) : pureLen (stepR l) ≤ pureLen l :=
  le_trans (mergeP_le (mapR l)).2 (mapR_len l)

/-- a word in `L` (`true`) and `R` (`false`), applied letter by letter -/
def iter : List Bool → List Tok → List Tok
  | [], l => l
  | true :: w, l => iter w (stepL l)
  | false :: w, l => iter w (stepR l)

theorem iterL_R_pureRuns_le : ∀ (w : List Bool) (l : List Tok),
    pureRuns (iter w l) ≤ pureRuns l ∧ pureLen (iter w l) ≤ pureLen l
  | [], l => by simp [iter]
  | true :: w, l => by
      have ih := iterL_R_pureRuns_le w (stepL l)
      simp only [iter]
      exact ⟨le_trans ih.1 (stepL_pureRuns_le l), le_trans ih.2 (stepL_pureLen_le l)⟩
  | false :: w, l => by
      have ih := iterL_R_pureRuns_le w (stepR l)
      simp only [iter]
      exact ⟨le_trans ih.1 (stepR_pureRuns_le l), le_trans ih.2 (stepR_pureLen_le l)⟩

/-- the example of the header: pure runs can lengthen by merging (`x x Y x Y x x ↦ x Y Y x x` under `L`) -/
example : stepL [cutN, x 2, Y 1, x 1, Y 1, x 2, cutN] = [cutN, x 1, Y 2, x 1, cutN] := by decide

/-- the block `Y (xY)^(q-1)` of Lemma T as pure runs: `Y 1, x 1, Y 1, …, Y 1` (2q - 1 runs) -/
def blockRuns : ℕ → List Tok
  | 0 => []
  | 1 => [Y 1]
  | q + 2 => Y 1 :: x 1 :: blockRuns (q + 1)

/-- the interior of Lemma T's pattern -/
def pattern (q₁ q₂ q₃ : ℕ) : List Tok := blockRuns q₁ ++ [x 2] ++ blockRuns q₂ ++ [x 2] ++ blockRuns q₃

theorem blockRuns_runs : ∀ q, 1 ≤ q → pureRuns (blockRuns q) = 2 * q - 1
  | 0, h => absurd h (by norm_num)
  | 1, _ => by simp [blockRuns, pureRuns]
  | q + 2, _ => by
      have ih := blockRuns_runs (q + 1) (by omega)
      simp only [blockRuns, pureRuns] at ih ⊢
      omega

theorem blockRuns_len : ∀ q, 1 ≤ q → pureLen (blockRuns q) = 2 * q - 1
  | 0, h => absurd h (by norm_num)
  | 1, _ => by simp [blockRuns, pureLen]
  | q + 2, _ => by
      have ih := blockRuns_len (q + 1) (by omega)
      simp only [blockRuns, pureLen] at ih ⊢
      omega

theorem pattern_runs (q₁ q₂ q₃ : ℕ) (h₁ : 1 ≤ q₁) (h₂ : 1 ≤ q₂) (h₃ : 1 ≤ q₃) :
    pureRuns (pattern q₁ q₂ q₃) = 2 * (q₁ + q₂ + q₃) - 1 := by
  simp only [pattern, pureRuns_append, blockRuns_runs q₁ h₁, blockRuns_runs q₂ h₂, blockRuns_runs q₃ h₃, pureRuns]
  omega

theorem pattern_len (q₁ q₂ q₃ : ℕ) (h₁ : 1 ≤ q₁) (h₂ : 1 ≤ q₂) (h₃ : 1 ≤ q₃) :
    pureLen (pattern q₁ q₂ q₃) = 2 * (q₁ + q₂ + q₃) + 1 := by
  simp only [pattern, pureLen_append, blockRuns_len q₁ h₁, blockRuns_len q₂ h₂, blockRuns_len q₃ h₃, pureLen]
  omega

/-- Lemma T's admissible triples for slice `k ≥ 1` -/
def Admissible (k q₁ q₂ q₃ : ℕ) : Prop :=
  (q₁ = k ∧ q₂ = k + 1 ∧ q₃ = k) ∨ (q₁ = k + 1 ∧ q₂ = k ∧ q₃ = k + 1)

theorem tripleRuns (k q₁ q₂ q₃ : ℕ) (hk : 1 ≤ k) (h : Admissible k q₁ q₂ q₃) :
    6 * k + 1 ≤ pureRuns (pattern q₁ q₂ q₃) := by
  rcases h with ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩
  · rw [pattern_runs _ _ _ (by omega) (by omega) (by omega)]; omega
  · rw [pattern_runs _ _ _ (by omega) (by omega) (by omega)]; omega

theorem tripleLen (k q₁ q₂ q₃ : ℕ) (hk : 1 ≤ k) (h : Admissible k q₁ q₂ q₃) :
    6 * k + 3 ≤ pureLen (pattern q₁ q₂ q₃) := by
  rcases h with ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩
  · rw [pattern_len _ _ _ (by omega) (by omega) (by omega)]; omega
  · rw [pattern_len _ _ _ (by omega) (by omega) (by omega)]; omega

/-- **Uniform no-triple criterion** (bookkeeping form).  If the pattern of slice `k` occurs as a contiguous part of
a stretch obtained from the stretch `l` by a word in `L`, `R`, then `l` has at least `6k + 1` pure runs and at least
`6k + 3` letters in pure runs. -/
theorem no_triple_criterion (k q₁ q₂ q₃ : ℕ) (hk : 1 ≤ k) (h : Admissible k q₁ q₂ q₃)
    (w : List Bool) (l pre suf : List Tok) (hocc : iter w l = pre ++ pattern q₁ q₂ q₃ ++ suf) :
    6 * k + 1 ≤ pureRuns l ∧ 6 * k + 3 ≤ pureLen l := by
  have hmono := iterL_R_pureRuns_le w l
  rw [hocc] at hmono
  simp only [pureRuns_append, pureLen_append] at hmono
  have h1 := tripleRuns k q₁ q₂ q₃ hk h
  have h2 := tripleLen k q₁ q₂ q₃ hk h
  constructor <;> omega

#print axioms mergeN_le
#print axioms mergeP_le
#print axioms stepL_pureRuns_le
#print axioms stepL_pureLen_le
#print axioms stepR_pureRuns_le
#print axioms stepR_pureLen_le
#print axioms iterL_R_pureRuns_le
#print axioms tripleRuns
#print axioms tripleLen
#print axioms no_triple_criterion

end ACResearch.Round48.TwFamRuns
