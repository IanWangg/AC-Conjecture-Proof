import Mathlib

/-!
# Round 34 (levels track): the `D_{8k}` mechanism in general

Round 33 closed level 4 of the L22_2 tower through the Reidemeister–Schreier relation
`a_{i+2}⁻¹ a_i² a_{i+2} = a_i² a_{i+1}` and a local dihedral group `D₁₆`
(`research/round-33-levels.md`, Lemma 5.2).  This file proves the mechanism for every `k`:

* `d8k_local`: in any group, if `u² = 1`, `w = u b⁻¹ u b`, `(w^k)² = 1` and `(w^k b)² = 1`,
  then `b² = 1`.  (The group `⟨u, b | u², (w^k)², (w^k b)²⟩` is a quotient of `D_{8k}`;
  no relation `b^{2k} = 1` is needed.)
* `d8k_shift`: let `t, a` be elements of a group, `A i = t^i a t^{-i}` (`i : ℤ`), and suppose
  `a^{2k} = 1` and the conjugation law `(A (i+2))⁻¹ (A i)^k (A (i+2)) = (A i)^k (A (i+1))` holds for
  every `i`.  Then `a² = 1`, and if `k` is even then `a = 1`.
* `d8k_shift_inv`: the same with the conjugator inverted,
  `(A (i+2)) (A i)^k (A (i+2))⁻¹ = (A i)^k (A (i+1))` (the orientation that occurs for L24_6 at `m = 6`
  after index reversal).

For a flip cokernel `M_m = ⟨x, y | W c, c^m⟩` (c a letter, `a = c^{∓1}`, `t` the other letter) the
hypotheses say that the Reidemeister–Schreier word of `W c` has the `D_{8k}` shape with `m = 2k`; the
conclusion is `M_m = M₂`, and `M_m` cyclic when `4 ∣ m` (`research/round-34-levels.md`, §1).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round34.LevelsD8k

section Local

variable {G : Type*} [Group G]

theorem inv_eq_self_of_sq {g : G} (h : g ^ 2 = 1) : g⁻¹ = g :=
  inv_eq_of_mul_eq_one_right (by rw [← pow_two]; exact h)

/-- **Local `D_{8k}` lemma.**  `u² = 1`, `s = (u b⁻¹ u b)^k`, `s² = 1`, `(s b)² = 1` force `b² = 1`. -/
theorem d8k_local (u b : G) (k : ℕ) (hu : u ^ 2 = 1)
    (hs : ((u * b⁻¹ * u * b) ^ k) ^ 2 = 1)
    (hsb : ((u * b⁻¹ * u * b) ^ k * b) ^ 2 = 1) : b ^ 2 = 1 := by
  set w := u * b⁻¹ * u * b with hw
  set s := w ^ k with hsdef
  have hu' : u⁻¹ = u := inv_eq_self_of_sq hu
  have hs' : s⁻¹ = s := inv_eq_self_of_sq hs
  -- (1) u inverts w, hence u commutes with s
  have huu : u * u = 1 := by rw [← pow_two]; exact hu
  have huw : u * w * u⁻¹ = w⁻¹ := by
    calc u * w * u⁻¹ = (u * u) * b⁻¹ * u * b * u⁻¹ := by rw [hw]; group
      _ = b⁻¹ * u * b * u⁻¹ := by rw [huu, one_mul]
      _ = b⁻¹ * u⁻¹ * b * u⁻¹ := by rw [hu']
      _ = w⁻¹ := by rw [hw]; group
  have hus : u * s * u⁻¹ = s := by
    rw [hsdef, ← conj_pow, huw, inv_pow, ← hsdef, hs']
  have hus' : u * s = s * u := by
    calc u * s = (u * s * u⁻¹) * u := by group
      _ = s * u := by rw [hus]
  -- (2) s b s = b⁻¹ and s b⁻¹ s = b
  have hsbs : s * b * s = b⁻¹ := by
    have h1 : (s * b) * (s * b) = 1 := by rw [← pow_two]; exact hsb
    calc s * b * s = (s * b * s * b) * b⁻¹ := by group
      _ = b⁻¹ := by rw [show s * b * s * b = (s * b) * (s * b) by group, h1, one_mul]
  have hsbs' : s * b⁻¹ * s = b := by
    have := congrArg (fun g => g⁻¹) hsbs
    simp only [mul_inv_rev, inv_inv, hs'] at this
    rw [← mul_assoc] at this
    exact this
  -- (3) b⁻¹ u b = u w
  have hbub : b⁻¹ * u * b = u * w := by
    rw [hw]
    calc b⁻¹ * u * b = (u * u) * b⁻¹ * u * b := by
          rw [show u * u = u ^ 2 by rw [pow_two], hu, one_mul]
      _ = u * (u * b⁻¹ * u * b) := by group
  -- (4) w s = s w
  have hws : w * s = s * w := by rw [hsdef, ← pow_succ', ← pow_succ]
  -- (5) b u b⁻¹ = b⁻¹ u b
  have hbu : b * u * b⁻¹ = b⁻¹ * u * b := by
    have hsus : s * u * s = u := by
      calc s * u * s = u * (s * s) := by rw [← hus']; group
        _ = u := by rw [show s * s = s ^ 2 by rw [pow_two], hs, mul_one]
    calc b * u * b⁻¹ = (s * b⁻¹ * s) * u * (s * b * s) := by rw [hsbs', hsbs]
      _ = s * b⁻¹ * (s * u * s) * b * s := by group
      _ = s * (b⁻¹ * u * b) * s := by rw [hsus]; group
      _ = s * (u * w) * s := by rw [hbub]
      _ = u * w * (s * s) := by
          calc s * (u * w) * s = (s * u) * w * s := by group
            _ = (u * s) * w * s := by rw [hus']
            _ = u * (s * w) * s := by group
            _ = u * (w * s) * s := by rw [hws]
            _ = u * w * (s * s) := by group
      _ = u * w := by rw [show s * s = s ^ 2 by rw [pow_two], hs, mul_one]
      _ = b⁻¹ * u * b := hbub.symm
  -- (6) u commutes with b²
  have hub2 : b⁻¹ * b⁻¹ * u * b * b = u := by
    calc b⁻¹ * b⁻¹ * u * b * b = b⁻¹ * (b⁻¹ * u * b) * b := by group
      _ = b⁻¹ * (b * u * b⁻¹) * b := by rw [hbu]
      _ = u := by group
  -- (7) b⁻¹ w b = w⁻¹, hence b⁻¹ s b = s
  have hbwb : b⁻¹ * w * b = w⁻¹ := by
    calc b⁻¹ * w * b = (b⁻¹ * u * b) * (b⁻¹ * b⁻¹ * u * b * b) := by rw [hw]; group
      _ = (u * w) * u := by rw [hbub, hub2]
      _ = w⁻¹ := by
          calc u * w * u = u * w * u⁻¹ := by rw [hu']
            _ = w⁻¹ := huw
  have hbsb : b⁻¹ * s * b = s := by
    calc b⁻¹ * s * b = (b⁻¹ * w * b) ^ k := by
          rw [hsdef]
          have := (conj_pow (a := b⁻¹) (b := w) (i := k)).symm
          rw [inv_inv] at this
          exact this
      _ = s := by rw [hbwb, inv_pow, ← hsdef, hs']
  -- (8) but b⁻¹ s b = b⁻² s (from s b = b⁻¹ s), so b² = 1
  have hsb' : s * b = b⁻¹ * s := by
    calc s * b = (s * b * s) * s⁻¹ := by group
      _ = b⁻¹ * s := by rw [hsbs, hs']
  have key : b⁻¹ * s * b = b⁻¹ * b⁻¹ * s := by
    calc b⁻¹ * s * b = b⁻¹ * (s * b) := by group
      _ = b⁻¹ * (b⁻¹ * s) := by rw [hsb']
      _ = b⁻¹ * b⁻¹ * s := by group
  rw [hbsb] at key
  have hb2 : b⁻¹ * b⁻¹ = 1 := by
    calc b⁻¹ * b⁻¹ = (b⁻¹ * b⁻¹ * s) * s⁻¹ := by group
      _ = 1 := by rw [← key, mul_inv_cancel]
  calc b ^ 2 = (b⁻¹ * b⁻¹)⁻¹ := by group
    _ = 1 := by rw [hb2, inv_one]

end Local

section Shift

variable {G : Type*} [Group G]

/-- The shifted letters `A i = t^i a t^{-i}`. -/
def A (t a : G) (i : ℤ) : G := t ^ i * a * (t ^ i)⁻¹

theorem A_pow (t a : G) (i : ℤ) (n : ℕ) : (A t a i) ^ n = t ^ i * a ^ n * (t ^ i)⁻¹ := by
  unfold A; exact conj_pow

theorem A_pow_eq_one {t a : G} {n : ℕ} (h : a ^ n = 1) (i : ℤ) : (A t a i) ^ n = 1 := by
  rw [A_pow, h, mul_one, mul_inv_cancel]

theorem eq_one_of_A_eq_one {t a : G} {i : ℤ} (h : A t a i = 1) : a = 1 := by
  unfold A at h
  have : a = (t ^ i)⁻¹ * (t ^ i * a * (t ^ i)⁻¹) * t ^ i := by group
  rw [this, h]; group

theorem pow_eq_one_of_A {t a : G} {i : ℤ} {n : ℕ} (h : (A t a i) ^ n = 1) : a ^ n = 1 := by
  rw [A_pow] at h
  have : a ^ n = (t ^ i)⁻¹ * (t ^ i * a ^ n * (t ^ i)⁻¹) * t ^ i := by group
  rw [this, h]; group

/-- **`D_{8k}` collapse.**  If `a^{2k} = 1` and `A_{i+2}⁻¹ A_i^k A_{i+2} = A_i^k A_{i+1}` for all `i`,
then `a² = 1`; if moreover `k` is even, then `a = 1`. -/
theorem d8k_shift (t a : G) (k : ℕ) (ha : a ^ (2 * k) = 1)
    (hS : ∀ i : ℤ, (A t a (i + 2))⁻¹ * (A t a i) ^ k * A t a (i + 2) = (A t a i) ^ k * A t a (i + 1)) :
    a ^ 2 = 1 ∧ (Even k → a = 1) := by
  have hA : ∀ i : ℤ, (A t a i) ^ (2 * k) = 1 := fun i => A_pow_eq_one ha i
  set u := (A t a 0) ^ k with hudef
  set b := A t a 2 with hbdef
  have hu : u ^ 2 = 1 := by rw [hudef, ← pow_mul, mul_comm]; exact hA 0
  have hu' : u⁻¹ = u := inv_eq_self_of_sq hu
  -- w = A 1
  have hw : u * b⁻¹ * u * b = A t a 1 := by
    have h0 := hS 0
    simp only [zero_add] at h0
    -- h0 : b⁻¹ * u * b = u * A 1
    calc u * b⁻¹ * u * b = u * (b⁻¹ * u * b) := by group
      _ = u * (u * A t a 1) := by rw [h0]
      _ = (u * u) * A t a 1 := by group
      _ = A t a 1 := by rw [show u * u = u ^ 2 by rw [pow_two], hu, one_mul]
  have hs : ((u * b⁻¹ * u * b) ^ k) ^ 2 = 1 := by
    rw [hw, ← pow_mul, mul_comm]; exact hA 1
  have hsb : ((u * b⁻¹ * u * b) ^ k * b) ^ 2 = 1 := by
    rw [hw]
    have h1 := hS 1
    have e1 : (1 : ℤ) + 2 = 3 := by norm_num
    have e2 : (1 : ℤ) + 1 = 2 := by norm_num
    rw [e1, e2] at h1
    -- h1 : (A 3)⁻¹ * (A 1)^k * A 3 = (A 1)^k * A 2
    rw [← hbdef] at h1
    rw [← h1, pow_two]
    calc (A t a 3)⁻¹ * A t a 1 ^ k * A t a 3 * ((A t a 3)⁻¹ * A t a 1 ^ k * A t a 3)
        = (A t a 3)⁻¹ * ((A t a 1 ^ k) * (A t a 1 ^ k)) * A t a 3 := by group
      _ = 1 := by
          rw [← pow_two, ← pow_mul, mul_comm, hA 1, mul_one, inv_mul_cancel]
  have hb2 : b ^ 2 = 1 := d8k_local u b k hu hs hsb
  have ha2 : a ^ 2 = 1 := pow_eq_one_of_A (i := 2) (t := t) hb2
  refine ⟨ha2, fun hk => ?_⟩
  obtain ⟨j, hj⟩ := hk
  have hak : a ^ k = 1 := by
    rw [hj, ← two_mul, pow_mul, ha2, one_pow]
  have hAk : ∀ i : ℤ, (A t a i) ^ k = 1 := fun i => A_pow_eq_one hak i
  have h0 := hS 0
  simp only [zero_add, hAk, mul_one, one_mul, inv_mul_cancel] at h0
  exact eq_one_of_A_eq_one h0.symm

/-- The same with the conjugator inverted: `A_{i+2} A_i^k A_{i+2}⁻¹ = A_i^k A_{i+1}`. -/
theorem d8k_shift_inv (t a : G) (k : ℕ) (ha : a ^ (2 * k) = 1)
    (hS : ∀ i : ℤ, A t a (i + 2) * (A t a i) ^ k * (A t a (i + 2))⁻¹ = (A t a i) ^ k * A t a (i + 1)) :
    a ^ 2 = 1 ∧ (Even k → a = 1) := by
  have hA : ∀ i : ℤ, (A t a i) ^ (2 * k) = 1 := fun i => A_pow_eq_one ha i
  set u := (A t a 0) ^ k with hudef
  set b := (A t a 2)⁻¹ with hbdef
  have hu : u ^ 2 = 1 := by rw [hudef, ← pow_mul, mul_comm]; exact hA 0
  have hw : u * b⁻¹ * u * b = A t a 1 := by
    have h0 := hS 0
    simp only [zero_add] at h0
    calc u * b⁻¹ * u * b = u * (A t a 2 * u * (A t a 2)⁻¹) := by rw [hbdef, inv_inv]; group
      _ = u * (u * A t a 1) := by rw [h0]
      _ = (u * u) * A t a 1 := by group
      _ = A t a 1 := by rw [show u * u = u ^ 2 by rw [pow_two], hu, one_mul]
  have hs : ((u * b⁻¹ * u * b) ^ k) ^ 2 = 1 := by
    rw [hw, ← pow_mul, mul_comm]; exact hA 1
  have hsb : ((u * b⁻¹ * u * b) ^ k * b) ^ 2 = 1 := by
    rw [hw]
    have h1 := hS 1
    have e1 : (1 : ℤ) + 2 = 3 := by norm_num
    have e2 : (1 : ℤ) + 1 = 2 := by norm_num
    rw [e1, e2] at h1
    -- h1 : A 3 * (A 1)^k * (A 3)⁻¹ = (A 1)^k * A 2 ;  b = (A 2)⁻¹
    set v := (A t a 1) ^ k with hvdef
    have hv : v ^ 2 = 1 := by rw [hvdef, ← pow_mul, mul_comm]; exact hA 1
    have hvv : v * v = 1 := by rw [← pow_two]; exact hv
    have hv' : v⁻¹ = v := inv_eq_self_of_sq hv
    have hsq : (v * A t a 2) * (v * A t a 2) = 1 := by
      rw [← h1]
      calc A t a 3 * v * (A t a 3)⁻¹ * (A t a 3 * v * (A t a 3)⁻¹)
          = A t a 3 * (v * v) * (A t a 3)⁻¹ := by group
        _ = 1 := by rw [hvv, mul_one, mul_inv_cancel]
    have hk1 : v * A t a 2 = (A t a 2)⁻¹ * v := by
      calc v * A t a 2 = ((v * A t a 2) * (v * A t a 2)) * ((A t a 2)⁻¹ * v⁻¹) := by group
        _ = (A t a 2)⁻¹ * v⁻¹ := by rw [hsq, one_mul]
        _ = (A t a 2)⁻¹ * v := by rw [hv']
    rw [hbdef, pow_two]
    calc v * (A t a 2)⁻¹ * (v * (A t a 2)⁻¹) = v * ((A t a 2)⁻¹ * v) * (A t a 2)⁻¹ := by group
      _ = v * (v * A t a 2) * (A t a 2)⁻¹ := by rw [hk1]
      _ = v * v := by group
      _ = 1 := hvv
  have hb2 : b ^ 2 = 1 := d8k_local u b k hu hs hsb
  have hA2 : (A t a 2) ^ 2 = 1 := by
    rw [hbdef, inv_pow] at hb2; exact inv_eq_one.mp hb2
  have ha2 : a ^ 2 = 1 := pow_eq_one_of_A (i := 2) (t := t) hA2
  refine ⟨ha2, fun hk => ?_⟩
  obtain ⟨j, hj⟩ := hk
  have hak : a ^ k = 1 := by
    rw [hj, ← two_mul, pow_mul, ha2, one_pow]
  have hAk : ∀ i : ℤ, (A t a i) ^ k = 1 := fun i => A_pow_eq_one hak i
  have h0 := hS 0
  simp only [zero_add, hAk, mul_one, one_mul, mul_inv_cancel] at h0
  exact eq_one_of_A_eq_one h0.symm

end Shift

end ACResearch.Round34.LevelsD8k

#print axioms ACResearch.Round34.LevelsD8k.d8k_local
#print axioms ACResearch.Round34.LevelsD8k.d8k_shift
#print axioms ACResearch.Round34.LevelsD8k.d8k_shift_inv
