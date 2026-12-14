/-
Round 42, track `twfam` (research/round-42-twfam.md).

§1 **Proposition MB′** (the reformulation of Conjecture MB).  `K` a group, `V` a normal subgroup (in the application
`V = ⟨⟨π v⟩⟩` for a member `v` of `W_t`), `L` a subgroup (in the application `L = ⁅π N₁, π N₂⁆`) with `L ≤ [K, K]` and
`[K, K] ≤ V ⊔ L` (the second is Proposition C(i) of Round 41).  Then
* `mb_prime`:  `K ⧸ V` is metabelian  iff  `⁅L, L⁆ ≤ V`;
* `mc_prime`:  `K ⧸ V` is abelian     iff  `L ≤ V`.
`quot_derivedSeries_eq_bot_iff` translates `Subgroup.derivedSeries (K ⧸ V) n = ⊥` into `Subgroup.derivedSeries K n ≤ V`, and
`mb_prime_quot` / `mc_prime_quot` state the two equivalences for the quotient group itself.

§2 **Claim 7′ on Γ = ⟨T_P, L₂, R_P⟩** (research/round-42-twfam.md §3).  Row vectors `λ` are acted on from the right.
* `RP_sq`, `TP_mul_TPinv`, `L2_mul_L2inv`, `RP_TP_RP`, `RP_L2_RP`: `R² = 1`, `R T R = T⁻¹`, `R L R = T L⁻¹ T⁻¹`
  (so `Γ = H ⋊ ⟨R⟩` with `H = ⟨T, L⟩`), for every integer `P`.
* `chi_TP`, `chi_L2`, `chi_RP`: the affine action on `λ = χ + 2P (a, b)`, `χ = (2, -P)`; `R` fixes `χ`.
* `claim7_window`: if `2 c₁ - P c₂ = 1`, `c₂` odd, `1 < P`, `m = P a + 2 b`, `k = a c₁ + b c₂` and `m ∣ k`, then `a = b = 0`,
  or `m ∣ a`, `m ≠ 0` and `(P - 1) |m| ≤ |1 + P a|`.
* `slope_offset`: `λ₂ / λ₁ - (-P/2) = P m / (2 (1 + P a))`; with `claim7_window` this is `|z - z₀| ≤ P / (2 (P - 1))`.
(`P = 5`: `c = (-2, -1)`; `P = 7`: `c = (4, 1)`; both satisfy `2 c₁ - P c₂ = 1` with `c₂` odd: `chi_c5`, `chi_c7`.)
* Ping-pong steps: `pp_L` (`|z| ≥ P/2`, `j ≠ 0` ⇒ `|1/(1/z + 2j)| ≤ δ`), `pp_T` (`|z| ≤ δ`, `k ≠ 0` ⇒ `|z + kP| ≥ P - δ`),
  `pp_dist_small`, `pp_dist_large` (both regions are at distance `≥ Δ` from `z₀`), `delta_lt_Delta` (`δ < Δ` for `P > 3`),
  and the induction over reduced syllable words: `pingpong_dist` (every non-empty reduced word in `T_P`, `L₂` moves `z₀`
  by at least `Δ`), with `slope_TP_pow`, `slope_L2_pow` identifying the syllable maps with the matrix actions on slopes.

No sorry, no native_decide.
-/
import Mathlib.GroupTheory.Solvable
import Mathlib.GroupTheory.Commutator.Basic
import Mathlib.GroupTheory.QuotientGroup.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic

namespace ACResearch.Round42.TwFam

section MB

variable {K : Type*} [Group K]

/-- `K ⧸ V` has trivial `n`-th derived subgroup iff `Subgroup.derivedSeries K n ≤ V`. -/
theorem quot_derivedSeries_eq_bot_iff (V : Subgroup K) [V.Normal] (n : ℕ) :
    Subgroup.derivedSeries (K ⧸ V) n = ⊥ ↔ Subgroup.derivedSeries K n ≤ V := by
  rw [← Subgroup.map_derivedSeries_eq (QuotientGroup.mk'_surjective V) n, Subgroup.map_eq_bot_iff,
    QuotientGroup.ker_mk']

/-- If `⁅L, L⁆ ≤ V` with `V` normal then `⁅V ⊔ L, V ⊔ L⁆ ≤ V`. -/
theorem commutator_sup_le (V L : Subgroup K) [V.Normal] (h : ⁅L, L⁆ ≤ V) : ⁅V ⊔ L, V ⊔ L⁆ ≤ V := by
  have hker : (QuotientGroup.mk' V).ker = V := QuotientGroup.ker_mk' V
  have hV : V.map (QuotientGroup.mk' V) = ⊥ := (Subgroup.map_eq_bot_iff _).mpr (by rw [hker])
  have hL : (⁅L, L⁆).map (QuotientGroup.mk' V) = ⊥ := (Subgroup.map_eq_bot_iff _).mpr (by rw [hker]; exact h)
  have hmap : (⁅V ⊔ L, V ⊔ L⁆).map (QuotientGroup.mk' V) = ⊥ := by
    rw [Subgroup.map_commutator, Subgroup.map_sup, hV, bot_sup_eq, ← Subgroup.map_commutator, hL]
  have := (Subgroup.map_eq_bot_iff _).mp hmap
  rwa [hker] at this

/-- **Proposition MB′ (metabelian form).** -/
theorem mb_prime (V L : Subgroup K) [V.Normal] (hL : L ≤ commutator K) (hK : commutator K ≤ V ⊔ L) :
    Subgroup.derivedSeries K 2 ≤ V ↔ ⁅L, L⁆ ≤ V := by
  have h2 : Subgroup.derivedSeries K 2 = ⁅commutator K, commutator K⁆ := rfl
  constructor
  · intro h
    calc ⁅L, L⁆ ≤ ⁅commutator K, commutator K⁆ := Subgroup.commutator_mono hL hL
      _ = Subgroup.derivedSeries K 2 := h2.symm
      _ ≤ V := h
  · intro h
    calc Subgroup.derivedSeries K 2 = ⁅commutator K, commutator K⁆ := h2
      _ ≤ ⁅V ⊔ L, V ⊔ L⁆ := Subgroup.commutator_mono hK hK
      _ ≤ V := commutator_sup_le V L h

/-- **Proposition MB′ (abelian form).** -/
theorem mc_prime (V L : Subgroup K) (hL : L ≤ commutator K) (hK : commutator K ≤ V ⊔ L) :
    commutator K ≤ V ↔ L ≤ V :=
  ⟨fun h => hL.trans h, fun h => hK.trans (sup_le le_rfl h)⟩

/-- Proposition MB′ for the quotient group: `K ⧸ V` metabelian iff `⁅L, L⁆ ≤ V`. -/
theorem mb_prime_quot (V L : Subgroup K) [V.Normal] (hL : L ≤ commutator K) (hK : commutator K ≤ V ⊔ L) :
    Subgroup.derivedSeries (K ⧸ V) 2 = ⊥ ↔ ⁅L, L⁆ ≤ V := by
  rw [quot_derivedSeries_eq_bot_iff, mb_prime V L hL hK]

/-- Proposition MB′ for the quotient group: `K ⧸ V` abelian iff `L ≤ V`. -/
theorem mc_prime_quot (V L : Subgroup K) [V.Normal] (hL : L ≤ commutator K) (hK : commutator K ≤ V ⊔ L) :
    Subgroup.derivedSeries (K ⧸ V) 1 = ⊥ ↔ L ≤ V := by
  rw [quot_derivedSeries_eq_bot_iff, Subgroup.derivedSeries_one, mc_prime V L hL hK]

end MB

section Claim7

/-- `T_P : z ↦ z + P` on slopes `z = λ₂ / λ₁` (right action on row vectors). -/
def TP (P : ℤ) : Matrix (Fin 2) (Fin 2) ℤ := !![1, P; 0, 1]
def TPinv (P : ℤ) : Matrix (Fin 2) (Fin 2) ℤ := !![1, -P; 0, 1]
/-- `L₂ : 1/z ↦ 1/z + 2`. -/
def L2 : Matrix (Fin 2) (Fin 2) ℤ := !![1, 0; 2, 1]
def L2inv : Matrix (Fin 2) (Fin 2) ℤ := !![1, 0; -2, 1]
/-- `R_P : z ↦ -P - z`, the reflection fixing `z₀ = -P/2`. -/
def RP (P : ℤ) : Matrix (Fin 2) (Fin 2) ℤ := !![1, -P; 0, -1]

theorem TP_mul_TPinv (P : ℤ) : TP P * TPinv P = 1 := by
  simp only [TP, TPinv, Matrix.mul_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;> simp

theorem L2_mul_L2inv : L2 * L2inv = 1 := by
  simp only [L2, L2inv, Matrix.mul_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;> simp

theorem RP_sq (P : ℤ) : RP P * RP P = 1 := by
  simp only [RP, Matrix.mul_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;> simp

theorem RP_TP_RP (P : ℤ) : RP P * TP P * RP P = TPinv P := by
  simp only [RP, TP, TPinv, Matrix.mul_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;> simp

theorem RP_L2_RP (P : ℤ) : RP P * L2 * RP P = TP P * L2inv * TPinv P := by
  simp only [RP, TP, TPinv, L2, L2inv, Matrix.mul_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;> simp

/-- The affine action on `λ = χ + 2P (a, b)`: `T_P` sends `(a, b)` to `(a, 1 + P a + b)`. -/
theorem chi_TP (P a b : ℤ) :
    Matrix.vecMul ![2 + 2 * P * a, -P + 2 * P * b] (TP P) = ![2 + 2 * P * a, -P + 2 * P * (1 + P * a + b)] := by
  ext i; fin_cases i <;> simp [TP, Matrix.vecMul, dotProduct, Fin.sum_univ_two] <;> ring

/-- `L₂` sends `(a, b)` to `(a - 1 + 2 b, b)`. -/
theorem chi_L2 (P a b : ℤ) :
    Matrix.vecMul ![2 + 2 * P * a, -P + 2 * P * b] L2 = ![2 + 2 * P * (a - 1 + 2 * b), -P + 2 * P * b] := by
  ext i; fin_cases i <;> simp [L2, Matrix.vecMul, dotProduct, Fin.sum_univ_two] <;> ring

/-- `R_P` sends `(a, b)` to `(a, -P a - b)`; in particular it fixes `χ = (2, -P)`. -/
theorem chi_RP (P a b : ℤ) :
    Matrix.vecMul ![2 + 2 * P * a, -P + 2 * P * b] (RP P) = ![2 + 2 * P * a, -P + 2 * P * (-(P * a) - b)] := by
  ext i; fin_cases i <;> simp [RP, Matrix.vecMul, dotProduct, Fin.sum_univ_two] <;> ring

theorem chi_fixed_RP (P : ℤ) : Matrix.vecMul ![2, -P] (RP P) = ![2, -P] := by
  ext i; fin_cases i <;> simp [RP, Matrix.vecMul, dotProduct, Fin.sum_univ_two] <;> ring

theorem chi_c5 : 2 * (-2 : ℤ) - 5 * (-1) = 1 ∧ Odd (-1 : ℤ) := ⟨by norm_num, by decide⟩
theorem chi_c7 : 2 * (4 : ℤ) - 7 * 1 = 1 ∧ Odd (1 : ℤ) := ⟨by norm_num, by decide⟩

/-- **Window lemma of Claim 7′.** -/
theorem claim7_window (P c₁ c₂ a b : ℤ) (hχ : 2 * c₁ - P * c₂ = 1) (hodd : Odd c₂) (hP : 1 < P)
    (hdvd : (P * a + 2 * b) ∣ (a * c₁ + b * c₂)) :
    (a = 0 ∧ b = 0) ∨
      ((P * a + 2 * b) ∣ a ∧ P * a + 2 * b ≠ 0 ∧ (P - 1) * |P * a + 2 * b| ≤ |1 + P * a|) := by
  have key : 2 * (a * c₁ + b * c₂) = a + c₂ * (P * a + 2 * b) := by linear_combination a * hχ
  have hma : (P * a + 2 * b) ∣ a := by
    have h1 : (P * a + 2 * b) ∣ a + c₂ * (P * a + 2 * b) := key ▸ dvd_mul_of_dvd_right hdvd 2
    exact (dvd_add_left (dvd_mul_left _ c₂)).mp h1
  by_cases ha : a = 0
  · left
    refine ⟨ha, ?_⟩
    subst ha
    obtain ⟨q, hq⟩ := hdvd
    obtain ⟨r, hr⟩ := hodd
    by_contra hb
    have h3 : b * c₂ = b * (2 * q) := by linarith
    have h4 : c₂ = 2 * q := mul_left_cancel₀ hb h3
    omega
  · right
    have hm0 : P * a + 2 * b ≠ 0 := by
      intro h0
      rw [h0] at hma
      exact ha (zero_dvd_iff.mp hma)
    refine ⟨hma, hm0, ?_⟩
    have hle : |P * a + 2 * b| ≤ |a| := Int.le_of_dvd (abs_pos.mpr ha) ((abs_dvd_abs _ _).mpr hma)
    have ha1 : 1 ≤ |a| := Int.one_le_abs ha
    have h3 : P * |a| - 1 ≤ |1 + P * a| := by
      have h5 : |P * a| ≤ |1 + P * a| + 1 := by
        have := abs_sub (1 + P * a) 1
        simpa using this
      rw [abs_mul, abs_of_pos (by linarith : (0 : ℤ) < P)] at h5
      linarith
    nlinarith [hle, ha1, h3, abs_nonneg (P * a + 2 * b)]

/-- The slope offset: `z - z₀ = P m / (2 (1 + P a))` for `λ = (2 + 2Pa, -P + 2Pb)`, `z₀ = -P/2`, `m = P a + 2 b`. -/
theorem slope_offset (P a b : ℚ) (h : 1 + P * a ≠ 0) :
    (-P + 2 * P * b) / (2 + 2 * P * a) - (-P / 2) = P * (P * a + 2 * b) / (2 * (1 + P * a)) := by
  have h2 : (2 + 2 * P * a) ≠ 0 := by
    intro h0; apply h; linarith
  field_simp
  ring

end Claim7

section PingPong

/-! Ping-pong inequalities of Claim 7′ (slopes `z ∈ ℚ`, `z₀ = -P/2`, `δ = P/(2(P-1))`, `Δ = P(P-2)/(2(P-1))`).
The induction over reduced words in `T_P`, `L₂` that combines them is in research/round-42-twfam.md §3.1. -/

/-- Ping-pong step for `L^j`: if `|z| ≥ P/2` and `j ≠ 0`, then `z' = 1/(1/z + 2j)` has `|z'| ≤ P/(2(P-1))`. -/
theorem pp_L (P z : ℚ) (j : ℤ) (hP : 2 < P) (hz : P / 2 ≤ |z|) (hj : j ≠ 0) :
    |1 / (1 / z + 2 * j)| ≤ P / (2 * (P - 1)) := by
  have hP0 : 0 < P := by linarith
  have hz0 : 0 < |z| := by linarith
  have h1 : |1 / z| ≤ 2 / P := by
    rw [abs_div, abs_one, div_le_div_iff₀ hz0 hP0]
    linarith
  have h2 : (1 : ℚ) ≤ |(j : ℚ)| := by
    have := Int.one_le_abs hj
    exact_mod_cast this
  have h3 : 2 - 2 / P ≤ |1 / z + 2 * j| := by
    have h4 : |(2 : ℚ) * j| - |1 / z| ≤ |1 / z + 2 * j| := by
      have := abs_sub_abs_le_abs_sub ((2 : ℚ) * j) (-(1 / z))
      rw [abs_neg, sub_neg_eq_add, add_comm] at this
      exact this
    rw [abs_mul, abs_two] at h4
    linarith
  have h5 : 0 < 2 - 2 / P := by
    rw [sub_pos, div_lt_iff₀ hP0]; linarith
  have h6 : 0 < |1 / z + 2 * j| := lt_of_lt_of_le h5 h3
  rw [abs_div, abs_one, div_le_div_iff₀ h6 (by linarith)]
  have : 2 * (P - 1) = P * (2 - 2 / P) := by field_simp
  rw [this]
  nlinarith

/-- Ping-pong step for `T^k`: if `|z| ≤ P/(2(P-1))` and `k ≠ 0`, then `|z + kP| ≥ P - P/(2(P-1))`. -/
theorem pp_T (P z : ℚ) (k : ℤ) (hP : 2 < P) (hz : |z| ≤ P / (2 * (P - 1))) (hk : k ≠ 0) :
    P - P / (2 * (P - 1)) ≤ |z + k * P| := by
  have hP0 : 0 < P := by linarith
  have h2 : (1 : ℚ) ≤ |(k : ℚ)| := by
    have := Int.one_le_abs hk
    exact_mod_cast this
  have h4 : |(k : ℚ) * P| - |z| ≤ |z + k * P| := by
    have := abs_sub_abs_le_abs_sub ((k : ℚ) * P) (-z)
    rw [abs_neg, sub_neg_eq_add, add_comm] at this
    exact this
  rw [abs_mul, abs_of_pos hP0] at h4
  nlinarith

/-- Distances to `z₀ = -P/2` from the two ping-pong regions are at least `Δ = P(P-2)/(2(P-1))`. -/
theorem pp_dist_small (P z : ℚ) (hP : 2 < P) (hz : |z| ≤ P / (2 * (P - 1))) :
    P * (P - 2) / (2 * (P - 1)) ≤ |z - (-P / 2)| := by
  have hP1 : 0 < P - 1 := by linarith
  have h4 : |(-P / 2)| - |z| ≤ |z - (-P / 2)| := by
    have := abs_sub_abs_le_abs_sub (-P / 2) z
    rw [abs_sub_comm] at this
    exact this
  have hP2 : |(-P / 2)| = P / 2 := by rw [abs_div, abs_neg, abs_two, abs_of_pos (by linarith)]
  rw [hP2] at h4
  have : P * (P - 2) / (2 * (P - 1)) = P / 2 - P / (2 * (P - 1)) := by field_simp; ring
  rw [this]; linarith

theorem pp_dist_large (P z : ℚ) (hP : 2 < P) (hz : P - P / (2 * (P - 1)) ≤ |z|) :
    P * (P - 2) / (2 * (P - 1)) ≤ |z - (-P / 2)| := by
  have hP1 : 0 < P - 1 := by linarith
  have h4 : |z| - |(-P / 2)| ≤ |z - (-P / 2)| := abs_sub_abs_le_abs_sub z (-P / 2)
  have hP2 : |(-P / 2)| = P / 2 := by rw [abs_div, abs_neg, abs_two, abs_of_pos (by linarith)]
  rw [hP2] at h4
  have : P * (P - 2) / (2 * (P - 1)) = (P - P / (2 * (P - 1))) - P / 2 := by field_simp; ring
  rw [this]; linarith

/-- `δ < Δ` for `P > 3`. -/
theorem delta_lt_Delta (P : ℚ) (hP : 3 < P) : P / (2 * (P - 1)) < P * (P - 2) / (2 * (P - 1)) := by
  have h : 0 < 2 * (P - 1) := by linarith
  rw [div_lt_div_iff_of_pos_right h]
  nlinarith

/-- One syllable: `(true, k)` is `T_P^k : z ↦ z + kP`, `(false, j)` is `L₂^j : z ↦ 1/(1/z + 2j)`. -/
def slopeAct (P : ℚ) (z : ℚ) (s : Bool × ℤ) : ℚ := if s.1 then z + s.2 * P else 1 / (1 / z + 2 * s.2)

/-- ReducedSyl syllable words: non-zero exponents, alternating types. -/
def ReducedSyl : List (Bool × ℤ) → Prop
  | [] => True
  | [s] => s.2 ≠ 0
  | s :: t :: rest => s.2 ≠ 0 ∧ s.1 ≠ t.1 ∧ ReducedSyl (t :: rest)

/-- The ping-pong invariant after a prefix whose last syllable has type `b`. -/
def PPInv (P z : ℚ) : Option Bool → Prop
  | none => z = -P / 2
  | some false => |z| ≤ P / (2 * (P - 1))
  | some true => P / 2 ≤ |z| ∧ P * (P - 2) / (2 * (P - 1)) ≤ |z - (-P / 2)|

theorem ppInv_step (P z : ℚ) (hP : 3 < P) (prev : Option Bool) (s : Bool × ℤ) (hinv : PPInv P z prev)
    (hs : s.2 ≠ 0) (halt : ∀ b, prev = some b → b ≠ s.1) : PPInv P (slopeAct P z s) (some s.1) := by
  have hP2 : (2 : ℚ) < P := by linarith
  have hP1 : (0 : ℚ) < P - 1 := by linarith
  have hδ : P / (2 * (P - 1)) ≤ P / 2 := by
    rw [div_le_div_iff₀ (by linarith) (by linarith)]; nlinarith
  have hΔP : P * (P - 2) / (2 * (P - 1)) ≤ P := by
    rw [div_le_iff₀ (by linarith)]; nlinarith
  obtain ⟨b, k⟩ := s
  simp only at hs halt ⊢
  cases b with
  | false =>
    -- L-step: need |z| ≥ P/2
    have hz : P / 2 ≤ |z| := by
      cases prev with
      | none =>
        simp only [PPInv] at hinv
        rw [hinv, abs_div, abs_neg, abs_two, abs_of_pos (by linarith)]
      | some c =>
        cases c with
        | false => exact absurd rfl (halt false rfl)
        | true => exact hinv.1
    simp only [PPInv, slopeAct, Bool.false_eq_true, ↓reduceIte]
    exact pp_L P z k hP2 hz hs
  | true =>
    simp only [PPInv, slopeAct, ↓reduceIte]
    cases prev with
    | none =>
      simp only [PPInv] at hinv
      subst hinv
      have hk : (1 : ℚ) ≤ |(k : ℚ)| := by exact_mod_cast Int.one_le_abs hs
      have e1 : -P / 2 + k * P - (-P / 2) = k * P := by ring
      rw [e1, abs_mul, abs_of_pos (by linarith : (0 : ℚ) < P)]
      constructor
      · have h4 : |(k : ℚ) * P| - |(-P / 2)| ≤ |(-P / 2) + k * P| := by
          have := abs_sub_abs_le_abs_sub ((k : ℚ) * P) (-(-P / 2))
          rw [abs_neg, sub_neg_eq_add, add_comm] at this
          exact this
        rw [abs_mul, abs_of_pos (by linarith : (0 : ℚ) < P), abs_div, abs_neg, abs_two,
          abs_of_pos (by linarith : (0 : ℚ) < P)] at h4
        nlinarith
      · nlinarith
    | some c =>
      cases c with
      | true => exact absurd rfl (halt true rfl)
      | false =>
        simp only [PPInv] at hinv
        have h1 := pp_T P z k hP2 hinv hs
        exact ⟨le_trans (by linarith) h1, pp_dist_large P _ hP2 h1⟩

theorem ppInv_dist (P z : ℚ) (hP : 3 < P) (b : Bool) (h : PPInv P z (some b)) :
    P * (P - 2) / (2 * (P - 1)) ≤ |z - (-P / 2)| := by
  cases b with
  | false => exact pp_dist_small P z (by linarith) h
  | true => exact h.2

theorem ppInv_foldl (P : ℚ) (hP : 3 < P) : ∀ (w : List (Bool × ℤ)) (z : ℚ) (prev : Option Bool),
    ReducedSyl w → PPInv P z prev → (∀ s ∈ w.head?, ∀ b, prev = some b → b ≠ s.1) →
    ∀ s ∈ w.getLast?, PPInv P (w.foldl (slopeAct P) z) (some s.1)
  | [], _, _, _, _, _, s, hs => by simp at hs
  | [s], z, prev, hred, hinv, halt, s', hs' => by
    simp only [List.getLast?_singleton, Option.mem_def, Option.some.injEq] at hs'
    subst hs'
    simp only [List.foldl_cons, List.foldl_nil]
    exact ppInv_step P z hP prev s hinv hred (fun b hb => halt s (by simp) b hb)
  | s :: t :: rest, z, prev, hred, hinv, halt, s', hs' => by
    obtain ⟨hs0, hst, hred'⟩ := hred
    have h1 : PPInv P (slopeAct P z s) (some s.1) := ppInv_step P z hP prev s hinv hs0 (fun b hb => halt s (by simp) b hb)
    have hlast : s' ∈ (t :: rest).getLast? := by
      rw [List.getLast?_cons_cons] at hs'; exact hs'
    simp only [List.foldl_cons]
    exact ppInv_foldl P hP (t :: rest) (slopeAct P z s) (some s.1) hred' h1
      (fun s2 hs2 b hb => by
        simp only [List.head?_cons, Option.mem_def, Option.some.injEq] at hs2
        subst hs2; simp only [Option.some.injEq] at hb; subst hb; exact hst) s' hlast

/-- **Ping-pong for Claim 7′.** Every non-empty reduced word `h` in `T_P`, `L₂` moves `z₀ = -P/2` by at least
`Δ = P(P-2)/(2(P-1))` (for `P > 3`). -/
theorem pingpong_dist (P : ℚ) (hP : 3 < P) (w : List (Bool × ℤ)) (hred : ReducedSyl w) (hne : w ≠ []) :
    P * (P - 2) / (2 * (P - 1)) ≤ |w.foldl (slopeAct P) (-P / 2) - (-P / 2)| := by
  obtain ⟨s, hs⟩ : ∃ s, s ∈ w.getLast? := by
    cases h : w.getLast? with
    | none => exact absurd (List.getLast?_eq_none_iff.mp h) hne
    | some s => exact ⟨s, rfl⟩
  have := ppInv_foldl P hP w (-P / 2) none hred (by simp [PPInv]) (by simp) s hs
  exact ppInv_dist P _ hP s.1 this


/-- The syllable actions are the slope maps of the right actions of `T_P^k` and `L₂^j` on `λ = (λ₁, λ₂)`. -/
theorem slope_TP_pow (P l1 l2 : ℚ) (k : ℤ) (h1 : l1 ≠ 0) : (l2 + k * P * l1) / l1 = l2 / l1 + k * P := by
  field_simp

theorem slope_L2_pow (l1 l2 : ℚ) (j : ℤ) (h2 : l2 ≠ 0) :
    l2 / (l1 + 2 * j * l2) = 1 / (1 / (l2 / l1) + 2 * j) := by
  rw [one_div_div, div_add' _ _ _ h2, one_div_div]

end PingPong

end ACResearch.Round42.TwFam

#print axioms ACResearch.Round42.TwFam.quot_derivedSeries_eq_bot_iff
#print axioms ACResearch.Round42.TwFam.mb_prime
#print axioms ACResearch.Round42.TwFam.mc_prime
#print axioms ACResearch.Round42.TwFam.mb_prime_quot
#print axioms ACResearch.Round42.TwFam.mc_prime_quot
#print axioms ACResearch.Round42.TwFam.RP_sq
#print axioms ACResearch.Round42.TwFam.RP_TP_RP
#print axioms ACResearch.Round42.TwFam.RP_L2_RP
#print axioms ACResearch.Round42.TwFam.chi_TP
#print axioms ACResearch.Round42.TwFam.chi_L2
#print axioms ACResearch.Round42.TwFam.chi_RP
#print axioms ACResearch.Round42.TwFam.claim7_window
#print axioms ACResearch.Round42.TwFam.slope_offset
#print axioms ACResearch.Round42.TwFam.commutator_sup_le
#print axioms ACResearch.Round42.TwFam.TP_mul_TPinv
#print axioms ACResearch.Round42.TwFam.L2_mul_L2inv
#print axioms ACResearch.Round42.TwFam.chi_fixed_RP
#print axioms ACResearch.Round42.TwFam.chi_c5
#print axioms ACResearch.Round42.TwFam.chi_c7
#print axioms ACResearch.Round42.TwFam.pp_L
#print axioms ACResearch.Round42.TwFam.pp_T
#print axioms ACResearch.Round42.TwFam.pp_dist_small
#print axioms ACResearch.Round42.TwFam.pp_dist_large
#print axioms ACResearch.Round42.TwFam.delta_lt_Delta
#print axioms ACResearch.Round42.TwFam.pingpong_dist
#print axioms ACResearch.Round42.TwFam.slope_TP_pow
#print axioms ACResearch.Round42.TwFam.slope_L2_pow
