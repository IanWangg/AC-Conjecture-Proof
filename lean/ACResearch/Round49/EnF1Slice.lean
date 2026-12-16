import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 49, track en: the arithmetic of the exact f₁ enumerator

(research/round-49-en.md §1.)  Notation: `Q = ℤ/5 ∗ ℤ/2 = ⟨a⟩ ∗ ⟨b⟩`, the frame `x ↦ a³ba²ba³b`, `y ↦ ba²` of Round 48;
syllable weights `|a^k| = min(k, 5 − k)`, `|b| = 1`; the key of `R_n` has weight `K = 18n − 23`; the cap is `C = 2n + 22`.

* **Letter images** (`img_*`): the images of `x, X, y, Y` as syllable lists, their weights `9, 9, 3, 3`, and the weight of
  the syllables strictly between the first and the last one (`6, 6, 0, 0`).  These are the numbers used in the coverage
  count of Lemma 1.1 (a letter whose two boundary edges lie at distance `≥ 3/2` from the axis contributes at most its middle
  weight to the axis).
* **Lemma 1.1, arithmetic core** (`clean_cut_general`, `clean_cut_arith`): if no letter boundary is near the axis then
  `K ≤ 6·min(e, f)`; with `e + f ≤ C` this forces `K ≤ 3C`, impossible for `K = 18n − 23`, `C = 2n + 22`, `n ≥ 8`.
* **Lemma 1.2, the two pruning inequalities** (`prefix_budget`, `prefix_length`): for a prefix `P` of the clean rotation
  `V′ = P S` with `N(P) = A z`, `N(S) = z⁻¹ B`, the loss and length bookkeeping.
* **Lemma 1.3** (`return_cost_budget`): adding the return cost `RC ≤ loss(S) + 6 f(S)`.

All proofs use only `decide`, `ring`, `linarith`, `nlinarith` and `omega` (kernel-checked; no axioms beyond the standard three).
-/

namespace ACResearch.Round49.EnF1Slice

/-- Syllables: `0` = `b`, `k ∈ {1,2,3,4}` = `a^k`. -/
def sylw (s : ℕ) : ℕ := if s = 0 then 1 else min (s % 5) (5 - s % 5)

def wsum (l : List ℕ) : ℕ := (l.map sylw).sum

/-- `x ↦ a³ b a² b a³ b`, `X ↦ b a² b a³ b a²`, `y ↦ b a²`, `Y ↦ a³ b`. -/
def imgx : List ℕ := [3, 0, 2, 0, 3, 0]
def imgX : List ℕ := [0, 2, 0, 3, 0, 2]
def imgy : List ℕ := [0, 2]
def imgY : List ℕ := [3, 0]

/-- The syllables strictly between the first and the last. -/
def middle (l : List ℕ) : List ℕ := (l.drop 1).dropLast

theorem img_weights : wsum imgx = 9 ∧ wsum imgX = 9 ∧ wsum imgy = 3 ∧ wsum imgY = 3 := by decide

theorem img_middle_weights :
    wsum (middle imgx) = 6 ∧ wsum (middle imgX) = 6 ∧ wsum (middle imgy) = 0 ∧ wsum (middle imgY) = 0 := by decide

/-- Consecutive syllables lie in different factors, cyclically (`b` = `0`, `a^k` = `k ≠ 0`). -/
def alternatesCyc (l : List ℕ) : Bool :=
  (l.zip (l.rotate 1)).all (fun p => (p.1 == 0) != (p.2 == 0))

/-- Each image is cyclically reduced of syllable length `6, 6, 2, 2` (so `e₀` lies on its axis), and every
syllable is a nontrivial element of its factor (`a^k` with `k ∈ {1,2,3,4}` or `b`). -/
theorem img_alternate :
    alternatesCyc imgx = true ∧ alternatesCyc imgX = true ∧ alternatesCyc imgy = true ∧ alternatesCyc imgY = true ∧
    imgx.length = 6 ∧ imgX.length = 6 ∧ imgy.length = 2 ∧ imgY.length = 2 ∧
    (imgx ++ imgX ++ imgy ++ imgY).all (fun s => s < 5) = true := by decide

/-- `X`, `Y` are the inverses of `x`, `y`: reversing and inverting syllables (`a^k ↦ a^{5−k}`, `b ↦ b`). -/
def invSyl (s : ℕ) : ℕ := if s = 0 then 0 else 5 - s

theorem img_inverses : imgX = (imgx.map invSyl).reverse ∧ imgY = (imgy.map invSyl).reverse := by decide

/-- The two-letter junctions with a local merge are exactly `xy, yx, XY, YX` (last syllable of the first image and first
syllable of the second in the same factor), among the freely reduced pairs. -/
def lastSyl (l : List ℕ) : ℕ := l.getLastD 0
def firstSyl (l : List ℕ) : ℕ := l.headD 0
def sameFactor (s t : ℕ) : Bool := (s == 0) == (t == 0)

theorem active_junctions :
    sameFactor (lastSyl imgx) (firstSyl imgy) = true ∧ sameFactor (lastSyl imgy) (firstSyl imgx) = true ∧
    sameFactor (lastSyl imgX) (firstSyl imgY) = true ∧ sameFactor (lastSyl imgY) (firstSyl imgX) = true ∧
    sameFactor (lastSyl imgx) (firstSyl imgx) = false ∧ sameFactor (lastSyl imgX) (firstSyl imgX) = false ∧
    sameFactor (lastSyl imgx) (firstSyl imgY) = false ∧ sameFactor (lastSyl imgY) (firstSyl imgx) = false ∧
    sameFactor (lastSyl imgX) (firstSyl imgy) = false ∧ sameFactor (lastSyl imgy) (firstSyl imgX) = false ∧
    sameFactor (lastSyl imgy) (firstSyl imgy) = false ∧ sameFactor (lastSyl imgY) (firstSyl imgY) = false := by decide

/-- **Lemma 1.1, general form.**  Coverage `K ≤ 6r` with `r ≤ e` and `r ≤ f` runs, and `e + f ≤ C`, give `K ≤ 3C`. -/
theorem clean_cut_general (K e f r C : ℤ) (hcov : K ≤ 6 * r) (hre : r ≤ e) (hrf : r ≤ f)
    (hl : e + f ≤ C) : K ≤ 3 * C := by
  linarith

/-- **Lemma 1.1 for E(n).**  `K = 18n − 23` and `C = 2n + 22`: no word without a near-axis boundary exists once `n ≥ 8`. -/
theorem clean_cut_arith (n e f r : ℤ) (hcov : 18 * n - 23 ≤ 6 * r) (hre : r ≤ e) (hrf : r ≤ f)
    (hl : e + f ≤ 2 * n + 22) : n ≤ 7 := by
  have := clean_cut_general (18 * n - 23) e f r (2 * n + 22) hcov hre hrf hl
  omega

/-- The same at height 2 (cap `2n + 24`): still impossible for `n ≥ 8`. -/
theorem clean_cut_arith_h2 (n e f r : ℤ) (hcov : 18 * n - 23 ≤ 6 * r) (hre : r ≤ e) (hrf : r ≤ f)
    (hl : e + f ≤ 2 * n + 24) : n ≤ 7 := by
  have := clean_cut_general (18 * n - 23) e f r (2 * n + 24) hcov hre hrf hl
  omega

/-- **Lemma 1.2 (a), the loss budget of a prefix.**  The word has `e` letters `x^{±1}`, `f = fP + fS` letters `y^{±1}`,
cyclic weight `K` and loss `Cl = 9e + 3f − K`; the linear loss of the clean rotation splits as
`lossP + lossS + 2 wz + (merge term ≥ 0) ≤ Cl`; and `e + f ≤ Cap`.  Then
`lossP + 6 fP + 2 wz + (lossS + 6 fS) ≤ 9 Cap − K`. -/
theorem prefix_budget (K e f fP fS Cl Cap lossP lossS wz mrg : ℤ)
    (hw : 9 * e + 3 * f - Cl = K) (hl : e + f ≤ Cap) (hf : f = fP + fS)
    (hsplit : lossP + lossS + 2 * wz + mrg ≤ Cl) (hm : 0 ≤ mrg) :
    lossP + 6 * fP + 2 * wz + (lossS + 6 * fS) ≤ 9 * Cap - K := by
  nlinarith

/-- With `lossS, fS ≥ 0` the DFS test of Lemma 1.2 (a) follows. -/
theorem prefix_budget_test (K e f fP fS Cl Cap lossP lossS wz mrg : ℤ)
    (hw : 9 * e + 3 * f - Cl = K) (hl : e + f ≤ Cap) (hf : f = fP + fS)
    (hsplit : lossP + lossS + 2 * wz + mrg ≤ Cl) (hm : 0 ≤ mrg) (hS : 0 ≤ lossS) (hfS : 0 ≤ fS) :
    lossP + 6 * fP + 2 * wz ≤ 9 * Cap - K := by
  have := prefix_budget K e f fP fS Cl Cap lossP lossS wz mrg hw hl hf hsplit hm
  linarith

/-- **Lemma 1.3, the return-cost test.**  If `RC ≤ lossS + 6 fS` then `lossP + 6 fP + 2 wz + RC ≤ 9 Cap − K`. -/
theorem return_cost_budget (K e f fP fS Cl Cap lossP lossS wz mrg RC : ℤ)
    (hw : 9 * e + 3 * f - Cl = K) (hl : e + f ≤ Cap) (hf : f = fP + fS)
    (hsplit : lossP + lossS + 2 * wz + mrg ≤ Cl) (hm : 0 ≤ mrg) (hRC : RC ≤ lossS + 6 * fS) :
    lossP + 6 * fP + 2 * wz + RC ≤ 9 * Cap - K := by
  have := prefix_budget K e f fP fS Cl Cap lossP lossS wz mrg hw hl hf hsplit hm
  linarith

/-- **Lemma 1.2 (b), the length test.**  The suffix `S` has `eS + fS` letters, total letter weight `9 eS + 3 fS ≥ w(N(S))`,
`w(N(S)) = wz + wB` and `wB ≥ K − wA`; with `|P| + |S| ≤ Cap` this gives `wz + K − wA ≤ 9 (Cap − |P|)`. -/
theorem prefix_length (K eS fS wNS wz wB wA lenP Cap : ℤ)
    (htot : wNS ≤ 9 * eS + 3 * fS) (hN : wNS = wz + wB) (hB : K - wA ≤ wB) (hfS : 0 ≤ fS)
    (hlen : lenP + (eS + fS) ≤ Cap) : wz + K - wA ≤ 9 * (Cap - lenP) := by
  nlinarith

/-- The budget of the whole round: `9 (2n + 22) − (18n − 23) = 221`. -/
theorem budget_221 (n : ℤ) : 9 * (2 * n + 22) - (18 * n - 23) = 221 := by ring

/-- At height 2 (cap `2n + 24`) the budget is `239`. -/
theorem budget_239 (n : ℤ) : 9 * (2 * n + 24) - (18 * n - 23) = 239 := by ring

/-- `p − q = ±1` forces odd length (`p ≡ e`, `q ≡ f` mod 2). -/
theorem odd_length (p q e f : ℤ) (hp : ∃ k, e = p + 2 * k) (hq : ∃ k, f = q + 2 * k)
    (hpq : p - q = 1 ∨ p - q = -1) : ∃ k, e + f = 2 * k + 1 := by
  obtain ⟨a, ha⟩ := hp
  obtain ⟨b, hb⟩ := hq
  rcases hpq with h | h
  · exact ⟨q + a + b, by linarith⟩
  · exact ⟨q + a + b - 1, by linarith⟩

/-- **Lemma 2.0, blocks.**  `T(n) = P₊^{n−2} J₁ P₋^{n−3} J₂` with `J₁ = a³ba⁴ba³ba²`, `J₂ = ba²ba³ba⁴ba³b` (`b` = `0`):
the junction blocks have `7` and `9` syllables and weights `10` and `12`. -/
def J1 : List ℕ := [3, 0, 4, 0, 3, 0, 2]
def J2 : List ℕ := [0, 2, 0, 3, 0, 4, 0, 3, 0]

theorem jblocks : J1.length = 7 ∧ J2.length = 9 ∧ wsum J1 = 10 ∧ wsum J2 = 12 := by decide

/-- Length and weight of `T(n)` from the blocks: `12n − 14` syllables and weight `18n − 23`. -/
theorem key_length_weight (n : ℤ) :
    6 * (n - 2) + 7 + 6 * (n - 3) + 9 = 12 * n - 14 ∧ 9 * (n - 2) + 10 + 9 * (n - 3) + 12 = 18 * n - 23 := by
  constructor <;> ring

/-- Every merge of a stack syllable `a^s` with an image syllable `a^t` (`t ∈ {2, 3}`, the only `a`-powers in the four
images) that does not cancel loses at least `1`; a cancellation loses `2|a^t| ≥ 4` (report §2.4). -/
theorem merge_loss_pos :
    ∀ s ∈ [1, 2, 3, 4], ∀ t ∈ [2, 3],
      ((s + t) % 5 ≠ 0 → sylw s + sylw t ≥ sylw ((s + t) % 5) + 1) ∧
      ((s + t) % 5 = 0 → sylw s + sylw t ≥ 4) := by decide

end ACResearch.Round49.EnF1Slice
