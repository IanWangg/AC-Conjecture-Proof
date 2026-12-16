import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 48, track en: two arithmetic facts behind the packing audit and the f₁ letter count

(research/round-48-en.md §1.3 and §4.)

* **Packing.**  The closure engines of Rounds 36–43 store a cyclic word `w` of `m` letters as a 128-bit key: letter `i` in
  bits `2i, 2i+1`, the length in bits `120–127`.  For `m ≤ 60` this is exact and the top byte is `m`.  For a longer word the
  letter bits wrap and the top byte becomes `(m mod 256) ||| t` for some byte `t` (the OR of the letter bits that land
  there).  `top_byte_no_collision`: if `61 ≤ m ≤ 255`, that top byte is never equal to the top byte `ℓ ≤ 60` of an exactly
  packed word, so a corrupted key of such a word can never coincide with the key of a word of at most 60 letters (this is why
  the unguarded de-duplication key of the `--descend` branch could not drop a genuine word when `MCAP ≤ 255`).
  `top_byte_ge`: the corrupted top byte is at least `m mod 256`.
* **f₁ letter count.**  If a cyclic word with `e` letters `x^{±1}` and `f` letters `y^{±1}` (`e + f ≤ 2n + 22`) maps to an
  element of `ℤ/5 ∗ ℤ/2` of weight `18n − 23` (Round 45, Theorem 2.1), with total weight lost to cancellation `C ≥ 0`
  (each `x^{±1}` has weight 9, each `y^{±1}` weight 3), then `6e ≥ 12n − 89 + C` and `6f + C ≤ 221`; in particular `f ≤ 36`
  and `C ≤ 221` for every `n` (`f1_letter_count`, `f1_y_le_36`).  `C ≥ 0` holds because in the frame conjugated by
  `h = a²ba²` the images `x ↦ a³ba²ba³b`, `y ↦ ba²` are reduced of weight 9 and 3 and the syllable weight
  `|k|₅ = min(k mod 5, 5 − k mod 5)` is subadditive (`w5_subadd`), so the reduced (and the cyclically reduced) image of a word
  has weight at most `9e + 3f`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round48.EnPack

/-- The corrupted top byte `m ||| t` is at least `m`. -/
theorem top_byte_ge (m t : ℕ) : m ≤ m ||| t := Nat.left_le_or

/-- A corrupted key of a word with `61 ≤ m ≤ 255` letters never has the top byte `ℓ ≤ 60` of an exactly packed word. -/
theorem top_byte_no_collision (m t ℓ : ℕ) (hm : 61 ≤ m) (hℓ : ℓ ≤ 60) : m ||| t ≠ ℓ := by
  have := top_byte_ge m t
  omega

/-- For `m < 256` the length field `m mod 256` is `m` itself, so the corrupted top byte is `≥ 61` whenever `61 ≤ m ≤ 255`. -/
theorem top_byte_mod (m t : ℕ) (hm1 : 61 ≤ m) (hm2 : m < 256) : 61 ≤ (m % 256) ||| t := by
  have h1 : m % 256 = m := Nat.mod_eq_of_lt hm2
  have := top_byte_ge (m % 256) t
  omega

/-- The f₁ letter count: weight `9e + 3f − C = 18n − 23` with `e + f ≤ 2n + 22` forces `6e ≥ 12n − 89 + C` and
`6f + C ≤ 221`. -/
theorem f1_letter_count (n e f C : ℤ)
    (hw : 9 * e + 3 * f - C = 18 * n - 23) (hl : e + f ≤ 2 * n + 22) :
    12 * n - 89 + C ≤ 6 * e ∧ 6 * f + C ≤ 221 := by
  constructor <;> linarith

/-- Consequences: at most 36 letters `y^{±1}` and total cancellation at most 221 weight units, for every `n`. -/
theorem f1_y_le_36 (n e f C : ℤ) (hf : 0 ≤ f) (hC : 0 ≤ C)
    (hw : 9 * e + 3 * f - C = 18 * n - 23) (hl : e + f ≤ 2 * n + 22) : f ≤ 36 ∧ C ≤ 221 := by
  have h := (f1_letter_count n e f C hw hl).2
  constructor <;> omega

/-- The syllable weight of `a^k` in `ℤ/5`: `min(k, 5 − k)`. -/
def w5 (k : Fin 5) : ℕ := min k.val (5 - k.val)

/-- Subadditivity of the syllable weight (merging `a^i a^j = a^{i+j}` never increases the weight). -/
theorem w5_subadd : ∀ i j : Fin 5, w5 (i + j) ≤ w5 i + w5 j := by decide

end ACResearch.Round48.EnPack

#print axioms ACResearch.Round48.EnPack.top_byte_ge
#print axioms ACResearch.Round48.EnPack.top_byte_no_collision
#print axioms ACResearch.Round48.EnPack.top_byte_mod
#print axioms ACResearch.Round48.EnPack.f1_letter_count
#print axioms ACResearch.Round48.EnPack.f1_y_le_36
#print axioms ACResearch.Round48.EnPack.w5_subadd
