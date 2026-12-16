/-
Round 51, track `twfam` (research/round-51-twfam.md §1, §4): the letter-level core of Proposition PQ* (the exact
length of every full-funnel coset, for an arbitrary letter pair) and the abelian obstruction for both homology types.

Proposition PQ*.  Ḡ_P = ℤ/P ∗ ℤ/2 = ⟨a⟩ ∗ ⟨b⟩, p = a^e₁ b, q = a^e₂ b (full funnel {1,2}: (e₁, e₂) = (1, 2);
{2,3}: (2, 3); inversion funnel, P = 2m + 1: (m, m + 1)).  Every letter u of a word in p, q is a^(lead u) b a^(trail u):
  p = a^e₁ b,  q = a^e₂ b,  p⁻¹ = b a^(−e₁),  q⁻¹ = b a^(−e₂),
so the a-exponent between the b's of consecutive letters u v is seg u v = trail u + lead v.
* `seg_table`: seg u v is 0 if u is positive and v negative (the two b's cancel: round 1), val v if both are positive,
  val u if both are negative and val u + val v if u is negative and v positive; val p = e₁, val q = e₂,
  val p⁻¹ = −e₁, val q⁻¹ = −e₂.
* `chain_xY`, `chain_yX`: an alternating chain x (Y x)ⁿ has total value (n + 1)e₁ − n e₂, and so on; a chain with i
  letters x and j letters Y has value i e₁ − j e₂ (`chainval_xY`).
* `zero_chain_12_P5`, `zero_chain_12_P7`, `zero_chain_23_P7`: the zero chains (value ≡ 0 mod P) are exactly
  ℓ ≡ 3, 0, 7 (mod 10) (for x…x, x…Y, Y…Y), resp. ℓ ≡ 3, 0, 11 (mod 14), resp. ℓ ≡ 5, 0, 9 (mod 14); the shortest
  are xYx, XyX (ℓ = 3) for {1,2} and xYxYx, XyXyX (ℓ = 5) for {2,3}.
* `inrun_nonzero_full`: same-sign merges 2e₁, e₁ + e₂, 2e₂ never vanish for (1,2) at P = 5, 7 and (2,3) at P = 7;
  `inversion_merge_zero`: for the inversion letters (m, m + 1) the merge e₁ + e₂ = P does vanish.
Abelian obstruction (ab T = (5, 2), ab t = (−2, −1)):
* `typeA_ab`: ab t − ab T = (−7, −3) = v_A, so t ≡ T in H₁(G_w) = ℤ²/⟨v_A⟩;
  `typeB_ab`: ab t + ab T = (3, 1) = v_B, so t ≡ T⁻¹ in H₁(G_w) = ℤ²/⟨v_B⟩;
  `typeB_char`: the character χ(a, b) = a − 3b kills (3, 1), is onto ℤ, and χ(T) = −1, χ(t) = 1.
  `typeA_char`: likewise χ(a, b) = 3a − 7b for ℤ²/⟨(7, 3)⟩ with χ(T) = χ(t) = 1.
  So no abelian quotient of G_w separates t from T^{±1} (for either type): a separating quotient is non-abelian.
-/
import Mathlib.Tactic

namespace ACResearch.Round51.TwFamFull

/-- letters of a word in p, q: 0 = p (x), 1 = q (y), 2 = p⁻¹ (X), 3 = q⁻¹ (Y) -/
abbrev Letter := Fin 4

/-- positive letters p, q -/
def pos (u : Letter) : Bool := decide (u.val < 2)

/-- a-exponent before the b -/
def lead (e₁ e₂ : ℤ) (u : Letter) : ℤ := if u = 0 then e₁ else if u = 1 then e₂ else 0

/-- a-exponent after the b -/
def trail (e₁ e₂ : ℤ) (u : Letter) : ℤ := if u = 2 then -e₁ else if u = 3 then -e₂ else 0

/-- the value of a letter -/
def val (e₁ e₂ : ℤ) (u : Letter) : ℤ :=
  if u = 0 then e₁ else if u = 1 then e₂ else if u = 2 then -e₁ else -e₂

/-- the a-exponent between the b's of consecutive letters u v -/
def seg (e₁ e₂ : ℤ) (u v : Letter) : ℤ := trail e₁ e₂ u + lead e₁ e₂ v

theorem seg_table (e₁ e₂ : ℤ) : ∀ u v : Letter,
    seg e₁ e₂ u v = (if pos u = true ∧ pos v = false then 0
      else if pos u = true ∧ pos v = true then val e₁ e₂ v
      else if pos u = false ∧ pos v = false then val e₁ e₂ u
      else val e₁ e₂ u + val e₁ e₂ v) := by
  intro u v
  fin_cases u <;> fin_cases v <;> simp [seg, lead, trail, val, pos]

/-- the value of a list of letters -/
def lval (e₁ e₂ : ℤ) (l : List Letter) : ℤ := (l.map (val e₁ e₂)).sum

/-- the alternating chain x (Y x)ⁿ -/
def chainXY : ℕ → List Letter
  | 0 => [0]
  | n + 1 => chainXY n ++ [3, 0]

/-- the alternating chain X (y X)ⁿ -/
def chainYX : ℕ → List Letter
  | 0 => [2]
  | n + 1 => chainYX n ++ [1, 2]

theorem chain_xY (e₁ e₂ : ℤ) : ∀ n : ℕ, lval e₁ e₂ (chainXY n) = (n + 1) * e₁ - n * e₂
  | 0 => by simp [lval, chainXY, val]
  | n + 1 => by
    have ih := chain_xY e₁ e₂ n
    simp only [lval, chainXY, List.map_append, List.sum_append] at ih ⊢
    rw [ih]
    simp [val]
    ring

theorem chain_yX (e₁ e₂ : ℤ) : ∀ n : ℕ, lval e₁ e₂ (chainYX n) = n * e₂ - (n + 1) * e₁
  | 0 => by simp [lval, chainYX, val]
  | n + 1 => by
    have ih := chain_yX e₁ e₂ n
    simp only [lval, chainYX, List.map_append, List.sum_append] at ih ⊢
    rw [ih]
    simp [val]
    ring

/-- a list in the letters x, Y only has value (#x) e₁ − (#Y) e₂ -/
theorem chainval_xY (e₁ e₂ : ℤ) : ∀ l : List Letter, (∀ u ∈ l, u = 0 ∨ u = 3) →
    lval e₁ e₂ l = (l.count 0 : ℤ) * e₁ - (l.count 3 : ℤ) * e₂
  | [], _ => by simp [lval]
  | u :: l, h => by
    have hu := h u (List.mem_cons_self ..)
    have ih := chainval_xY e₁ e₂ l (fun v hv => h v (List.mem_cons_of_mem _ hv))
    simp only [lval, List.map_cons, List.sum_cons] at ih ⊢
    rw [ih]
    rcases hu with rfl | rfl <;> simp [val] <;> ring

/-- {1,2}, P = 5: an x/Y chain with i x's and j Y's (|i − j| ≤ 1, ℓ = i + j) is zero iff
x…x and ℓ ≡ 3, or x…Y / Y…x and ℓ ≡ 0, or Y…Y and ℓ ≡ 7 (mod 10) -/
theorem zero_chain_12_P5 (i j : ℕ) (hij : i = j + 1 ∨ i = j ∨ j = i + 1) :
    ((5 : ℤ) ∣ (i : ℤ) * 1 - (j : ℤ) * 2) ↔
      ((i = j + 1 ∧ (i + j) % 10 = 3) ∨ (i = j ∧ (i + j) % 10 = 0) ∨ (j = i + 1 ∧ (i + j) % 10 = 7)) := by
  omega

/-- {1,2}, P = 7: ℓ ≡ 3, 0, 11 (mod 14) -/
theorem zero_chain_12_P7 (i j : ℕ) (hij : i = j + 1 ∨ i = j ∨ j = i + 1) :
    ((7 : ℤ) ∣ (i : ℤ) * 1 - (j : ℤ) * 2) ↔
      ((i = j + 1 ∧ (i + j) % 14 = 3) ∨ (i = j ∧ (i + j) % 14 = 0) ∨ (j = i + 1 ∧ (i + j) % 14 = 11)) := by
  omega

/-- {2,3}, P = 7: ℓ ≡ 5, 0, 9 (mod 14) -/
theorem zero_chain_23_P7 (i j : ℕ) (hij : i = j + 1 ∨ i = j ∨ j = i + 1) :
    ((7 : ℤ) ∣ (i : ℤ) * 2 - (j : ℤ) * 3) ↔
      ((i = j + 1 ∧ (i + j) % 14 = 5) ∨ (i = j ∧ (i + j) % 14 = 0) ∨ (j = i + 1 ∧ (i + j) % 14 = 9)) := by
  omega

/-- the y/X chains: i y's and j X's have value i e₂ − j e₁; for {1,2} at P = 5 they vanish iff
X…X and ℓ ≡ 3, or ℓ ≡ 0, or y…y and ℓ ≡ 7 (mod 10) (the mirror image of `zero_chain_12_P5`) -/
theorem zero_chain_12_P5_yX (i j : ℕ) (hij : j = i + 1 ∨ i = j ∨ i = j + 1) :
    ((5 : ℤ) ∣ (i : ℤ) * 2 - (j : ℤ) * 1) ↔
      ((j = i + 1 ∧ (i + j) % 10 = 3) ∨ (i = j ∧ (i + j) % 10 = 0) ∨ (i = j + 1 ∧ (i + j) % 10 = 7)) := by
  omega

/-- the shortest zero chains: xYx and XyX for {1,2} (P = 5, 7), xYxYx and XyXyX for {2,3} (P = 7) -/
theorem shortest_zero_chains :
    lval 1 2 [0, 3, 0] = 0 ∧ lval 1 2 [2, 1, 2] = 0 ∧
    lval 2 3 [0, 3, 0, 3, 0] = 0 ∧ lval 2 3 [2, 1, 2, 1, 2] = 0 ∧
    ¬ (7 : ℤ) ∣ lval 2 3 [0, 3, 0] := by
  refine ⟨by decide, by decide, by decide, by decide, by decide⟩

/-- same-sign merges never vanish for the full funnels -/
theorem inrun_nonzero_full :
    (¬ (5 : ℤ) ∣ 2 * 1 ∧ ¬ (5 : ℤ) ∣ 1 + 2 ∧ ¬ (5 : ℤ) ∣ 2 * 2) ∧
    (¬ (7 : ℤ) ∣ 2 * 1 ∧ ¬ (7 : ℤ) ∣ 1 + 2 ∧ ¬ (7 : ℤ) ∣ 2 * 2) ∧
    (¬ (7 : ℤ) ∣ 2 * 2 ∧ ¬ (7 : ℤ) ∣ 2 + 3 ∧ ¬ (7 : ℤ) ∣ 2 * 3) := by
  decide

/-- for the inversion letters (m, m + 1), P = 2m + 1, the merge e₁ + e₂ vanishes -/
theorem inversion_merge_zero (m : ℤ) : (2 * m + 1) ∣ m + (m + 1) := ⟨1, by ring⟩

/-- PQ* needs e₁, e₂, e₁ − e₂ ≢ 0: true for all five letter pairs used -/
theorem pq_hypotheses :
    (¬ (5 : ℤ) ∣ 1 ∧ ¬ (5 : ℤ) ∣ 2 ∧ ¬ (5 : ℤ) ∣ 1 - 2) ∧ (¬ (7 : ℤ) ∣ 1 ∧ ¬ (7 : ℤ) ∣ 2 ∧ ¬ (7 : ℤ) ∣ 1 - 2) ∧
    (¬ (7 : ℤ) ∣ 2 ∧ ¬ (7 : ℤ) ∣ 3 ∧ ¬ (7 : ℤ) ∣ 2 - 3) ∧ (¬ (5 : ℤ) ∣ 2 ∧ ¬ (5 : ℤ) ∣ 3 ∧ ¬ (5 : ℤ) ∣ 2 - 3) ∧
    (¬ (7 : ℤ) ∣ 3 ∧ ¬ (7 : ℤ) ∣ 4 ∧ ¬ (7 : ℤ) ∣ 3 - 4) := by
  decide

/-- type A: ab t − ab T = v_A = (−7, −3) -/
theorem typeA_ab : ((-2 : ℤ) - 5, (-1 : ℤ) - 2) = (-7, -3) := by norm_num

/-- type B: ab t + ab T = v_B = (3, 1) -/
theorem typeB_ab : ((-2 : ℤ) + 5, (-1 : ℤ) + 2) = (3, 1) := by norm_num

/-- the character χ(a, b) = a − 3b of ℤ²/⟨(3, 1)⟩ ≅ ℤ: χ(3, 1) = 0, χ(1, 0) = 1 (onto), χ(T) = −1, χ(t) = 1 -/
theorem typeB_char :
    (3 : ℤ) - 3 * 1 = 0 ∧ (1 : ℤ) - 3 * 0 = 1 ∧ (5 : ℤ) - 3 * 2 = -1 ∧ (-2 : ℤ) - 3 * (-1) = 1 := by
  norm_num

/-- the character χ(a, b) = 3a − 7b of ℤ²/⟨(7, 3)⟩ ≅ ℤ: χ(7, 3) = 0, χ(5, 2) = χ(−2, −1) = 1 -/
theorem typeA_char :
    (3 : ℤ) * 7 - 7 * 3 = 0 ∧ (3 : ℤ) * 5 - 7 * 2 = 1 ∧ (3 : ℤ) * (-2) - 7 * (-1) = 1 := by
  norm_num

end ACResearch.Round51.TwFamFull

#print axioms ACResearch.Round51.TwFamFull.seg_table
#print axioms ACResearch.Round51.TwFamFull.chain_xY
#print axioms ACResearch.Round51.TwFamFull.chain_yX
#print axioms ACResearch.Round51.TwFamFull.chainval_xY
#print axioms ACResearch.Round51.TwFamFull.zero_chain_12_P5
#print axioms ACResearch.Round51.TwFamFull.zero_chain_12_P7
#print axioms ACResearch.Round51.TwFamFull.zero_chain_23_P7
#print axioms ACResearch.Round51.TwFamFull.zero_chain_12_P5_yX
#print axioms ACResearch.Round51.TwFamFull.shortest_zero_chains
#print axioms ACResearch.Round51.TwFamFull.inrun_nonzero_full
#print axioms ACResearch.Round51.TwFamFull.inversion_merge_zero
#print axioms ACResearch.Round51.TwFamFull.pq_hypotheses
#print axioms ACResearch.Round51.TwFamFull.typeA_ab
#print axioms ACResearch.Round51.TwFamFull.typeB_ab
#print axioms ACResearch.Round51.TwFamFull.typeB_char
#print axioms ACResearch.Round51.TwFamFull.typeA_char
