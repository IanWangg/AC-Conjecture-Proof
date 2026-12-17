import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Order.Basic
import Mathlib.Tactic

/-!
# Round 56, track exact (research/round-56-exact.md §§3–4)

**Part 1 (§4): the arithmetic of the descent proof of Lemma NP (i) and of Theorem G^O′.**
Round 49's Lemma NP (i) bounds the flat region `Y` across the pocket edge by `n − P₂` non-shell letters; its two interior edges
are not adjacent on `∂Y`, so only `n − 2m` is justified (`flat_neighbour_bound`), and `n − 2m ≤ g_max` occurs (the 140-line pair,
`p140_np_needs_descent`).  The conclusion of NP (i) holds at `σ ≤ 3` with no length hypothesis: in a pocket cut off by `k`
interior edges `Σ_Z κ_M = 2 + k`, so `k = 1`, `Z` holds the three shells and every other cell of `Z` is flat (`pocket_k_one`); the
region across the pocket edge is not alone in `Z` (it would have `κ = 3`, `one_run_one_edge`), so it has two `v`-runs and is flat,
hence `e = i = 2` (`flat_two_runs`); its second interior edge cuts off a strictly smaller pocket of the same kind, and pockets
cannot shrink forever (`no_infinite_descent`).  Lemma NP (iii) needs only `g_max < n − m` (`go_prime`), which gives Theorem G^O′
(`f3_six`: the six F₃ bwl 21 pairs with `n − P₂ ≤ g_max < n − m`).

**Part 2 (§3): four permutation certificates (seven SL(2)-blind words).**  For `W` and the pairs `(u, v)` below, `x ↦ X`, `y ↦ Y`
(permutations of `Fin k`, points acted on from the right, letters read left to right, as `round48_exact_sepcheck.py`) satisfies
`W ↦ id` (`relW_*`), and `u`, `v` (for `d`'s fourth word: `u⁴`, `v⁴`) have different numbers of fixed points (`fix_*`).  The number
of fixed points of `g` and of `g⁴` is a class function of `S_k` and is the same for `g⁻¹`, so `v` is conjugate neither to `u` nor to
`u⁻¹` in `⟨x, y | W⟩` (that step is on paper).
These words are exactly SL(2)-blind (no representation into `SL(2, ℂ)` or `PSL(2, p)` separates them; Singular, §3).
No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round56.ExactDescent

/-- Pocket identity at `σ ≤ 3`: `Σ_Z κ_M = 2 + k` with `s ≤ 3` shells and the other cells `r ≤ 0` forces `k = 1`, `s = 3`, `r = 0`. -/
theorem pocket_k_one (k s r : ℤ) (hk : 1 ≤ k) (hs : s ≤ 3) (hr : r ≤ 0) (h : 2 + k = s + r) : k = 1 ∧ s = 3 ∧ r = 0 := by
  omega

/-- A flat region (`κ = 6 − i − 2e = 0`) with `e ≥ 2` boundary runs, separated by interior edges (`i ≥ e`), has `e = i = 2`. -/
theorem flat_two_runs (i e : ℤ) (he : 2 ≤ e) (hie : e ≤ i) (h : 6 - i - 2 * e = 0) : e = 2 ∧ i = 2 := by
  omega

/-- A region with one boundary run and one interior edge has `κ = 3`: it is neither flat nor a shell (`κ = 1`). -/
theorem one_run_one_edge (i e : ℤ) (hi : i = 1) (he : e = 1) : 6 - i - 2 * e = 3 := by
  omega

/-- A shell has `κ = 1`, a region with two runs and two interior edges `κ = 0`. -/
theorem shell_and_flat : (6 : ℤ) - 3 - 2 * 1 = 1 ∧ (6 : ℤ) - 2 - 2 * 2 = 0 := by
  norm_num

/-- The descent: the numbers of regions of the nested pockets `Z ⊋ Z′ ⊋ …` strictly decrease; there is no infinite chain. -/
theorem no_infinite_descent (f : ℕ → ℕ) : ¬ ∀ j, f (j + 1) < f j := by
  intro h
  have key : ∀ j, f j + j ≤ f 0 := by
    intro j
    induction j with
    | zero => simp
    | succ j ih => have := h j; omega
  have := key (f 0 + 1)
  omega

/-- The flat neighbour's relator is `β₁ s β₂ s′` with pieces `s, s′ ≤ m`: its `v`-arcs have `≥ n − 2m` letters, and the pieces
are not adjacent, so `n − P₂` does not follow. -/
theorem flat_neighbour_bound (n m b₁ b₂ s s' : ℕ) (hs : s ≤ m) (hs' : s' ≤ m) (h : b₁ + s + b₂ + s' = n) :
    n ≤ b₁ + b₂ + 2 * m := by
  omega

/-- V20b bwl 27's 140-line pair (`n = 18`, `m = 5`, `P₂ = 7`): `g_max = 9` at `|v| = 27`, `8` at `26`.  The justified bound
`n − 2m = 8` does not exceed `g_max`, while `n − P₂ = 11` would; so Lemma NP (i) needs the descent there. -/
theorem p140_np_needs_descent : ¬ (18 - 2 * 5 > 9) ∧ ¬ (18 - 2 * 5 > 8) ∧ 9 < 18 - 7 := by
  norm_num

/-- Lemma NP (iii) (a disc hanging off `v`): the corner region's two `v`-arcs are adjacent at the attaching vertex, so they carry
`≥ n − m` non-shell letters; `g_max < n − m` excludes it (Theorem G^O′). -/
theorem go_prime (n m gmax y : ℕ) (hg : gmax < n - m) (hy : n - m ≤ y) (hy' : y ≤ gmax) : False := by
  omega

/-- The six F₃ bwl 21 pairs (L = 26, σ = 3, `g_max = 8`) that Theorem G^O does not cover (`g_max ≥ n − P₂`) but G^O′ does
(`g_max < n − m`): `(n, m, P₂) = (13, 3, 5)` twice, `(15, 4, 7)` three times, `(15, 5, 7)` once (`round56_exact_pieces.py`). -/
theorem f3_six : (13 - 5 ≤ 8 ∧ 8 < 13 - 3) ∧ (15 - 7 ≤ 8 ∧ 8 < 15 - 4) ∧ (15 - 7 ≤ 8 ∧ 8 < 15 - 5) := by
  norm_num

end ACResearch.Round56.ExactDescent

namespace ACResearch.Round56.ExactPerm

/-! Certificate a: `W = xxxxxyyxxyXXXYYXyyy`, `u = xyxyxyxyxyyy`, `v = XXXYYXyXXYxyyxxxYxxxyyxxyXy`, `k = 11` -/
def X_a : Fin 11 → Fin 11 := ![0, 1, 4, 3, 7, 2, 5, 8, 6, 10, 9]
def Xi_a : Fin 11 → Fin 11 := ![0, 1, 5, 3, 2, 6, 8, 4, 7, 10, 9]
def Y_a : Fin 11 → Fin 11 := ![1, 3, 0, 4, 8, 5, 2, 10, 7, 6, 9]
def Yi_a : Fin 11 → Fin 11 := ![2, 0, 6, 1, 3, 5, 9, 8, 4, 10, 7]
/-- letters: 0 = x, 1 = X, 2 = y, 3 = Y; a word acts on a point letter by letter (right action) -/
def step_a (j : Fin 11) (c : Fin 4) : Fin 11 := if c = 0 then X_a j else if c = 1 then Xi_a j else if c = 2 then Y_a j else Yi_a j
def act_a (w : List (Fin 4)) (i : Fin 11) : Fin 11 := w.foldl step_a i
def W_a : List (Fin 4) := [0, 0, 0, 0, 0, 2, 2, 0, 0, 2, 1, 1, 1, 3, 3, 1, 2, 2, 2]
def u_a : List (Fin 4) := [0, 2, 0, 2, 0, 2, 0, 2, 0, 2, 2, 2]
def v_a : List (Fin 4) := [1, 1, 1, 3, 3, 1, 2, 1, 1, 3, 0, 2, 2, 0, 0, 0, 3, 0, 0, 0, 2, 2, 0, 0, 2, 1, 2]
theorem inv_a : (∀ i, Xi_a (X_a i) = i) ∧ (∀ i, Yi_a (Y_a i) = i) := by decide
theorem relW_a : ∀ i, act_a W_a i = i := by decide
theorem fix_a : (Finset.univ.filter (fun i => act_a u_a i = i)).card = 3 ∧
    (Finset.univ.filter (fun i => act_a v_a i = i)).card = 0 := by decide

/-! Certificate b: `W = xxxxxyyxxyXXXYYXyyy`, `u = xyxyxyxyxyyy`, `v = XXXYYXyXYxyyxxxYxxyyxxyXy`, `k = 11` -/
def X_b : Fin 11 → Fin 11 := ![0, 2, 4, 1, 5, 8, 3, 6, 7, 10, 9]
def Xi_b : Fin 11 → Fin 11 := ![0, 3, 1, 6, 2, 4, 7, 8, 5, 10, 9]
def Y_b : Fin 11 → Fin 11 := ![1, 0, 5, 2, 6, 7, 3, 4, 9, 10, 8]
def Yi_b : Fin 11 → Fin 11 := ![1, 0, 3, 6, 7, 2, 4, 5, 10, 8, 9]
/-- letters: 0 = x, 1 = X, 2 = y, 3 = Y; a word acts on a point letter by letter (right action) -/
def step_b (j : Fin 11) (c : Fin 4) : Fin 11 := if c = 0 then X_b j else if c = 1 then Xi_b j else if c = 2 then Y_b j else Yi_b j
def act_b (w : List (Fin 4)) (i : Fin 11) : Fin 11 := w.foldl step_b i
def W_b : List (Fin 4) := [0, 0, 0, 0, 0, 2, 2, 0, 0, 2, 1, 1, 1, 3, 3, 1, 2, 2, 2]
def u_b : List (Fin 4) := [0, 2, 0, 2, 0, 2, 0, 2, 0, 2, 2, 2]
def v_b : List (Fin 4) := [1, 1, 1, 3, 3, 1, 2, 1, 3, 0, 2, 2, 0, 0, 0, 3, 0, 0, 2, 2, 0, 0, 2, 1, 2]
theorem inv_b : (∀ i, Xi_b (X_b i) = i) ∧ (∀ i, Yi_b (Y_b i) = i) := by decide
theorem relW_b : ∀ i, act_b W_b i = i := by decide
theorem fix_b : (Finset.univ.filter (fun i => act_b u_b i = i)).card = 3 ∧
    (Finset.univ.filter (fun i => act_b v_b i = i)).card = 1 := by decide

/-! Certificate c: `W = xxxxyXXXYXyyXY`, `u = xyxYYYY`, `v = XXYXyxYYxyyxYYxyXyxYYxy`, `k = 6` -/
def X_c : Fin 6 → Fin 6 := ![0, 3, 5, 4, 1, 2]
def Xi_c : Fin 6 → Fin 6 := ![0, 4, 5, 1, 3, 2]
def Y_c : Fin 6 → Fin 6 := ![1, 3, 0, 4, 5, 2]
def Yi_c : Fin 6 → Fin 6 := ![2, 0, 5, 1, 3, 4]
/-- letters: 0 = x, 1 = X, 2 = y, 3 = Y; a word acts on a point letter by letter (right action) -/
def step_c (j : Fin 6) (c : Fin 4) : Fin 6 := if c = 0 then X_c j else if c = 1 then Xi_c j else if c = 2 then Y_c j else Yi_c j
def act_c (w : List (Fin 4)) (i : Fin 6) : Fin 6 := w.foldl step_c i
def W_c : List (Fin 4) := [0, 0, 0, 0, 2, 1, 1, 1, 3, 1, 2, 2, 1, 3]
def u_c : List (Fin 4) := [0, 2, 0, 3, 3, 3, 3]
def v_c : List (Fin 4) := [1, 1, 3, 1, 2, 0, 3, 3, 0, 2, 2, 0, 3, 3, 0, 2, 1, 2, 0, 3, 3, 0, 2]
theorem inv_c : (∀ i, Xi_c (X_c i) = i) ∧ (∀ i, Yi_c (Y_c i) = i) := by decide
theorem relW_c : ∀ i, act_c W_c i = i := by decide
theorem fix_c : (Finset.univ.filter (fun i => act_c u_c i = i)).card = 0 ∧
    (Finset.univ.filter (fun i => act_c v_c i = i)).card = 1 := by decide

/-! Certificate d: `W = xxxxxxxyXXXYYXXYxYY`, `u = xYxYxYxYxYYY`, `k = 11`, the four words of Round 50's last open pair (section 1.3):
    `v1 = XXYxYYXXyyXyxxyXyyXyxxyxYYYY`, `v2 = XXYxYYXyyXyxxyXXyyXyxxyxYYYY`, `v3 = XXYxYYXyyXyxxyXyyXyxxyxYYXYY`, `v4 = XXYxYYXyyXyxxyxYYXyyXyxxyXYY`.
    v1, v2, v3: numbers of fixed points of u and v differ; v4: of u^4 and v4^4 (cycle types 1,4,6 and 1,3,7). -/
def X_d : Fin 11 → Fin 11 := ![0, 1, 4, 7, 8, 2, 10, 3, 9, 5, 6]
def Xi_d : Fin 11 → Fin 11 := ![0, 1, 5, 7, 2, 9, 10, 3, 4, 8, 6]
def Y_d : Fin 11 → Fin 11 := ![1, 3, 0, 5, 4, 10, 2, 9, 6, 7, 8]
def Yi_d : Fin 11 → Fin 11 := ![2, 0, 6, 1, 4, 3, 8, 9, 10, 7, 5]
def step_d (j : Fin 11) (c : Fin 4) : Fin 11 := if c = 0 then X_d j else if c = 1 then Xi_d j else if c = 2 then Y_d j else Yi_d j
def act_d (w : List (Fin 4)) (i : Fin 11) : Fin 11 := w.foldl step_d i
def W_d : List (Fin 4) := [0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 1, 3, 3, 1, 1, 3, 0, 3, 3]
def u_d : List (Fin 4) := [0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 3, 3]
def v1_d : List (Fin 4) := [1, 1, 3, 0, 3, 3, 1, 1, 2, 2, 1, 2, 0, 0, 2, 1, 2, 2, 1, 2, 0, 0, 2, 0, 3, 3, 3, 3]
def v2_d : List (Fin 4) := [1, 1, 3, 0, 3, 3, 1, 2, 2, 1, 2, 0, 0, 2, 1, 1, 2, 2, 1, 2, 0, 0, 2, 0, 3, 3, 3, 3]
def v3_d : List (Fin 4) := [1, 1, 3, 0, 3, 3, 1, 2, 2, 1, 2, 0, 0, 2, 1, 2, 2, 1, 2, 0, 0, 2, 0, 3, 3, 1, 3, 3]
def v4_d : List (Fin 4) := [1, 1, 3, 0, 3, 3, 1, 2, 2, 1, 2, 0, 0, 2, 0, 3, 3, 1, 2, 2, 1, 2, 0, 0, 2, 1, 3, 3]
theorem inv_d : (∀ i, Xi_d (X_d i) = i) ∧ (∀ i, Yi_d (Y_d i) = i) := by decide
theorem relW_d : ∀ i, act_d W_d i = i := by decide
theorem fix_d1 : (Finset.univ.filter (fun i => act_d u_d i = i)).card = 1 ∧
    (Finset.univ.filter (fun i => act_d v1_d i = i)).card = 2 := by decide
theorem fix_d2 : (Finset.univ.filter (fun i => act_d u_d i = i)).card = 1 ∧
    (Finset.univ.filter (fun i => act_d v2_d i = i)).card = 0 := by decide
theorem fix_d3 : (Finset.univ.filter (fun i => act_d u_d i = i)).card = 1 ∧
    (Finset.univ.filter (fun i => act_d v3_d i = i)).card = 0 := by decide
set_option maxRecDepth 20000 in
theorem fix_d4 : (Finset.univ.filter (fun i => act_d (u_d ++ u_d ++ u_d ++ u_d) i = i)).card = 5 ∧
    (Finset.univ.filter (fun i => act_d (v4_d ++ v4_d ++ v4_d ++ v4_d) i = i)).card = 1 := by decide

end ACResearch.Round56.ExactPerm

#print axioms ACResearch.Round56.ExactDescent.pocket_k_one
#print axioms ACResearch.Round56.ExactDescent.flat_two_runs
#print axioms ACResearch.Round56.ExactDescent.one_run_one_edge
#print axioms ACResearch.Round56.ExactDescent.shell_and_flat
#print axioms ACResearch.Round56.ExactDescent.no_infinite_descent
#print axioms ACResearch.Round56.ExactDescent.flat_neighbour_bound
#print axioms ACResearch.Round56.ExactDescent.p140_np_needs_descent
#print axioms ACResearch.Round56.ExactDescent.go_prime
#print axioms ACResearch.Round56.ExactDescent.f3_six
#print axioms ACResearch.Round56.ExactPerm.inv_a
#print axioms ACResearch.Round56.ExactPerm.relW_a
#print axioms ACResearch.Round56.ExactPerm.fix_a
#print axioms ACResearch.Round56.ExactPerm.inv_b
#print axioms ACResearch.Round56.ExactPerm.relW_b
#print axioms ACResearch.Round56.ExactPerm.fix_b
#print axioms ACResearch.Round56.ExactPerm.inv_c
#print axioms ACResearch.Round56.ExactPerm.relW_c
#print axioms ACResearch.Round56.ExactPerm.fix_c
#print axioms ACResearch.Round56.ExactPerm.inv_d
#print axioms ACResearch.Round56.ExactPerm.relW_d
#print axioms ACResearch.Round56.ExactPerm.fix_d1
#print axioms ACResearch.Round56.ExactPerm.fix_d2
#print axioms ACResearch.Round56.ExactPerm.fix_d3
#print axioms ACResearch.Round56.ExactPerm.fix_d4
