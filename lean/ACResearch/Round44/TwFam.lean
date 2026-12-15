/-
Round 44, track `twfam` (research/round-44-twfam.md §1): **the coincidences of one coset of Σ are finite**
(Theorem C), the arithmetic core.

Setting (research/round-43-twfam.md §1.1, research/round-42-twfam.md §3.1).  `Γ = ⟨T_P, L₂, R_P⟩ = μ(Σ)` acts on
column vectors `(m, n)` (abelianizations) by `T : (m + P n, n)`, `L : (m, n + 2 m)`, `S = R_P T_P : (m, -n)`, and on
row vectors `λ ∈ χ Γ` (`χ = (2, -P)`) from the right; on slopes `z = λ₂ / λ₁` the syllables act by
`T^k : z ↦ z + kP`, `L^j : z ↦ 1 / (1 / z + 2 j)` (Round 42 `slopeAct`), starting from `z₀ = -P/2`.
Inside one coset `Σ ψ₀`, a coincidence for a fixed word `w` is a point `λ ∈ χΓ` on the line `λ · u = κ`
(`u = ab ψ₀(w)`, research report §1.2).

* `vreach_inv`: the column moves preserve `m mod P` and `n mod 2`.
* `not_cusp`: a vector `ε (c₁, c₂) + j (P, 2)` with `2 c₁ - P c₂ = 1` (the abelianizations of the elements of `C_P`,
  `c = c_P`) is not reachable from `(±1, 0)` or `(0, ±1)`; so after the Γ-reduction of Round 43 (`reduce`) it lies in
  the region `F` (the cusp directions are excluded).
* `regInv_foldl`: every orbit slope `z₀ · h` (`h` a reduced word in `T_P`, `L₂`) lies in `|z| ≤ δ`
  (last syllable `L`), or within `δ` of a non-zero multiple of `P`, or at `-P/2 + kP` (last syllable `T`);
  `δ = P/(2(P-1))`.
* `reg_sep`: such a slope, unless it is `±P/2`, has distance at least `ε = 1 - δ` from every `z_F` with
  `1 ≤ |z_F| ≤ P/2` (the slopes orthogonal to the vectors of `F`).
* `line_bound`, `coset_core`: on the line `λ₁ m + λ₂ n = κ` with `(m, n) ∈ F`, every orbit point other than the
  two with slope `±P/2` has `|λ₁| · |n| · ε ≤ |κ|`.  Hence only finitely many orbit points lie on the line.
* `first_eq_two`, `coset_first_two`, `coset_unique` (sharp form, `P ≥ 5`, `κ = ε = ±1`): every orbit point on the line
  has `λ₁ = 2` (so `λ = χ T_P^k`), and two orbit points on the same line coincide.  Hence one coset `Σψ₀` contributes
  at most one `λ = χ μ(σ)` per sign, i.e. at most one second partner up to conjugacy and inversion.

No sorry, no native_decide.
-/
import Mathlib.Tactic

namespace ACResearch.Round44.TwFam

/-! ### 1. Congruence invariants of the column action and the cusp exclusion -/

/-- `v` is obtained from `u` by the column moves of `Γ` (`T^{±1}`, `L^{±1}`, `S`). -/
inductive VReach (P : ℤ) (u : ℤ × ℤ) : ℤ × ℤ → Prop
  | refl : VReach P u u
  | T {v : ℤ × ℤ} : VReach P u v → VReach P u (v.1 + P * v.2, v.2)
  | Ti {v : ℤ × ℤ} : VReach P u v → VReach P u (v.1 - P * v.2, v.2)
  | L {v : ℤ × ℤ} : VReach P u v → VReach P u (v.1, v.2 + 2 * v.1)
  | Li {v : ℤ × ℤ} : VReach P u v → VReach P u (v.1, v.2 - 2 * v.1)
  | S {v : ℤ × ℤ} : VReach P u v → VReach P u (v.1, -v.2)

/-- The column moves preserve `m mod P` and `n mod 2`. -/
theorem vreach_inv {P : ℤ} {u v : ℤ × ℤ} (h : VReach P u v) :
    v.1 ≡ u.1 [ZMOD P] ∧ v.2 ≡ u.2 [ZMOD 2] := by
  induction h with
  | refl => exact ⟨Int.ModEq.refl _, Int.ModEq.refl _⟩
  | @T v _ ih =>
    refine ⟨?_, ih.2⟩
    have h1 : v.1 + P * v.2 ≡ v.1 [ZMOD P] := Int.modEq_iff_dvd.mpr ⟨-v.2, by ring⟩
    exact h1.trans ih.1
  | @Ti v _ ih =>
    refine ⟨?_, ih.2⟩
    have h1 : v.1 - P * v.2 ≡ v.1 [ZMOD P] := Int.modEq_iff_dvd.mpr ⟨v.2, by ring⟩
    exact h1.trans ih.1
  | @L v _ ih =>
    refine ⟨ih.1, ?_⟩
    have h1 : v.2 + 2 * v.1 ≡ v.2 [ZMOD 2] := Int.modEq_iff_dvd.mpr ⟨-v.1, by ring⟩
    exact h1.trans ih.2
  | @Li v _ ih =>
    refine ⟨ih.1, ?_⟩
    have h1 : v.2 - 2 * v.1 ≡ v.2 [ZMOD 2] := Int.modEq_iff_dvd.mpr ⟨v.1, by ring⟩
    exact h1.trans ih.2
  | @S v _ ih =>
    refine ⟨ih.1, ?_⟩
    have h1 : -v.2 ≡ v.2 [ZMOD 2] := Int.modEq_iff_dvd.mpr ⟨v.2, by ring⟩
    exact h1.trans ih.2

/-- **Cusp exclusion.**  If `2 c₁ - P c₂ = 1` and `ε = ±1`, the vector `ε (c₁, c₂) + j (P, 2)` is not
`Γ`-equivalent to `(±1, 0)` (its second entry is odd) nor to `(0, ±1)` (its first entry is prime to `P`). -/
theorem not_cusp (P c₁ c₂ ε j s : ℤ) (hP : 2 ≤ P) (hc : 2 * c₁ - P * c₂ = 1) (hε : ε = 1 ∨ ε = -1)
    (_hs : s = 1 ∨ s = -1) :
    ¬ VReach P (s, 0) (ε * c₁ + j * P, ε * c₂ + j * 2) ∧
    ¬ VReach P (0, s) (ε * c₁ + j * P, ε * c₂ + j * 2) := by
  have hc2 : ¬ (2 : ℤ) ∣ c₂ := by
    rintro ⟨r, hr⟩
    have : (2 : ℤ) * (c₁ - P * r) = 1 := by rw [hr] at hc; linarith
    omega
  constructor
  · intro h
    have h2 := (vreach_inv h).2
    simp only at h2
    have : (2 : ℤ) ∣ ε * c₂ + j * 2 - 0 := (Int.modEq_iff_dvd.mp h2.symm)
    rcases hε with rfl | rfl
    · exact hc2 (by have := this; omega)
    · exact hc2 (by have := this; omega)
  · intro h
    have h1 := (vreach_inv h).1
    simp only at h1
    have hd : P ∣ ε * c₁ + j * P - 0 := Int.modEq_iff_dvd.mp h1.symm
    have hd' : P ∣ ε * c₁ := by
      have : ε * c₁ = (ε * c₁ + j * P - 0) - j * P := by ring
      rw [this]; exact dvd_sub hd (dvd_mul_left P j)
    have hPc : P ∣ c₁ := by
      rcases hε with rfl | rfl
      · simpa using hd'
      · have := dvd_neg.mpr hd'; simpa using this
    have h1' : P ∣ (1 : ℤ) := by
      have : (1 : ℤ) = 2 * c₁ - P * c₂ := hc.symm
      rw [this]; exact dvd_sub (dvd_mul_of_dvd_right hPc 2) (dvd_mul_right P c₂)
    have := Int.le_of_dvd one_pos h1'
    omega

/-- The two concrete cases: `c₅` has abelianization `(-2, -1)` (`P = 5`) and `c₇` has `(4, 1)` (`P = 7`). -/
theorem chi_c5 : 2 * (-2 : ℤ) - 5 * (-1) = 1 := by norm_num
theorem chi_c7 : 2 * (4 : ℤ) - 7 * 1 = 1 := by norm_num

/-! ### 2. The orbit of `z₀ = -P/2` -/

/-- One syllable: `(true, k)` is `T_P^k : z ↦ z + kP`, `(false, j)` is `L₂^j : z ↦ 1/(1/z + 2j)` (as in Round 42). -/
def slopeAct (P : ℚ) (z : ℚ) (s : Bool × ℤ) : ℚ := if s.1 then z + s.2 * P else 1 / (1 / z + 2 * s.2)

/-- Reduced syllable words: non-zero exponents, alternating types. -/
def ReducedSyl : List (Bool × ℤ) → Prop
  | [] => True
  | [s] => s.2 ≠ 0
  | s :: t :: rest => s.2 ≠ 0 ∧ s.1 ≠ t.1 ∧ ReducedSyl (t :: rest)

/-- Ping-pong step for `L^j` (Round 42 `pp_L`, re-proved here). -/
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

/-- The region invariant after a prefix whose last syllable has type `b`. -/
def RegInv (P z : ℚ) : Option Bool → Prop
  | none => z = -P / 2
  | some false => |z| ≤ P / (2 * (P - 1))
  | some true => (∃ k : ℤ, k ≠ 0 ∧ |z - k * P| ≤ P / (2 * (P - 1))) ∨ (∃ k : ℤ, k ≠ 0 ∧ z = -P / 2 + k * P)

/-- Points of type `T` (and `z₀`) have `|z| ≥ P/2`. -/
theorem regInv_large (P z : ℚ) (hP : 2 < P) (b : Option Bool) (hb : b ≠ some false) (h : RegInv P z b) :
    P / 2 ≤ |z| := by
  have hP1 : (0 : ℚ) < P - 1 := by linarith
  have hδ : P / (2 * (P - 1)) ≤ P / 2 := by
    rw [div_le_div_iff₀ (by linarith) (by linarith)]; nlinarith
  cases b with
  | none =>
    simp only [RegInv] at h
    rw [h, abs_div, abs_neg, abs_two, abs_of_pos (by linarith)]
  | some c =>
    cases c with
    | false => exact absurd rfl hb
    | true =>
      simp only [RegInv] at h
      rcases h with ⟨k, hk, hz⟩ | ⟨k, hk, hz⟩
      · have hk1 : (1 : ℚ) ≤ |(k : ℚ)| := by exact_mod_cast Int.one_le_abs hk
        have h4 : |(k : ℚ) * P| - |z - k * P| ≤ |z| := by
          have := abs_sub_abs_le_abs_sub ((k : ℚ) * P) (-(z - k * P))
          rw [abs_neg] at this
          have e : (k : ℚ) * P - -(z - k * P) = z := by ring
          rw [e] at this; exact this
        rw [abs_mul, abs_of_pos (by linarith : (0 : ℚ) < P)] at h4
        nlinarith
      · rw [hz]
        have e : -P / 2 + k * P = P / 2 * (2 * k - 1) := by ring
        rw [e, abs_mul, abs_of_pos (by linarith : (0 : ℚ) < P / 2)]
        have : (1 : ℚ) ≤ |2 * (k : ℚ) - 1| := by
          have : (1 : ℤ) ≤ |2 * k - 1| := Int.one_le_abs (by omega)
          exact_mod_cast this
        nlinarith

theorem regInv_step (P z : ℚ) (hP : 2 < P) (prev : Option Bool) (s : Bool × ℤ) (hinv : RegInv P z prev)
    (hs : s.2 ≠ 0) (halt : ∀ b, prev = some b → b ≠ s.1) : RegInv P (slopeAct P z s) (some s.1) := by
  obtain ⟨b, k⟩ := s
  simp only at hs halt ⊢
  cases b with
  | false =>
    have hz : P / 2 ≤ |z| := regInv_large P z hP prev (fun h => halt false h rfl) hinv
    simp only [RegInv, slopeAct, Bool.false_eq_true, ↓reduceIte]
    exact pp_L P z k hP hz hs
  | true =>
    simp only [RegInv, slopeAct, ↓reduceIte]
    cases prev with
    | none =>
      simp only [RegInv] at hinv
      exact Or.inr ⟨k, hs, by rw [hinv]⟩
    | some c =>
      cases c with
      | true => exact absurd rfl (halt true rfl)
      | false =>
        simp only [RegInv] at hinv
        exact Or.inl ⟨k, hs, by rw [show z + k * P - k * P = z by ring]; exact hinv⟩

theorem regInv_foldl (P : ℚ) (hP : 2 < P) : ∀ (w : List (Bool × ℤ)) (z : ℚ) (prev : Option Bool),
    ReducedSyl w → RegInv P z prev → (∀ s ∈ w.head?, ∀ b, prev = some b → b ≠ s.1) →
    ∀ s ∈ w.getLast?, RegInv P (w.foldl (slopeAct P) z) (some s.1)
  | [], _, _, _, _, _, s, hs => by simp at hs
  | [s], z, prev, hred, hinv, halt, s', hs' => by
    simp only [List.getLast?_singleton, Option.mem_def, Option.some.injEq] at hs'
    subst hs'
    simp only [List.foldl_cons, List.foldl_nil]
    exact regInv_step P z hP prev s hinv hred (fun b hb => halt s (by simp) b hb)
  | s :: t :: rest, z, prev, hred, hinv, halt, s', hs' => by
    obtain ⟨hs0, hst, hred'⟩ := hred
    have h1 : RegInv P (slopeAct P z s) (some s.1) :=
      regInv_step P z hP prev s hinv hs0 (fun b hb => halt s (by simp) b hb)
    have hlast : s' ∈ (t :: rest).getLast? := by
      rw [List.getLast?_cons_cons] at hs'; exact hs'
    simp only [List.foldl_cons]
    exact regInv_foldl P hP (t :: rest) (slopeAct P z s) (some s.1) hred' h1
      (fun s2 hs2 b hb => by
        simp only [List.head?_cons, Option.mem_def, Option.some.injEq] at hs2
        subst hs2; simp only [Option.some.injEq] at hb; subst hb; exact hst) s' hlast

/-- Every orbit slope `z₀ · h` satisfies the region invariant for some type. -/
theorem orbit_reg (P : ℚ) (hP : 2 < P) (w : List (Bool × ℤ)) (hred : ReducedSyl w) :
    ∃ b : Option Bool, RegInv P (w.foldl (slopeAct P) (-P / 2)) b := by
  cases h : w.getLast? with
  | none =>
    have : w = [] := List.getLast?_eq_none_iff.mp h
    subst this
    exact ⟨none, by simp [RegInv]⟩
  | some s =>
    exact ⟨some s.1, regInv_foldl P hP w (-P / 2) none hred (by simp [RegInv]) (by simp) s h⟩

/-! ### 3. Separation from the directions of `F`, and the bound on the line -/

/-- **Separation.**  An orbit slope other than `±P/2` is at distance at least `1 - δ` from every `z_F` with
`1 ≤ |z_F| ≤ P/2`. -/
theorem reg_sep (P zF z : ℚ) (hP : 2 < P) (hF1 : 1 ≤ |zF|) (hF2 : |zF| ≤ P / 2) (b : Option Bool)
    (h : RegInv P z b) (hz1 : z ≠ -P / 2) (hz2 : z ≠ P / 2) :
    1 - P / (2 * (P - 1)) ≤ |z - zF| := by
  have hP1 : (0 : ℚ) < P - 1 := by linarith
  have hδ0 : 0 ≤ P / (2 * (P - 1)) := by positivity
  have hδ : P / (2 * (P - 1)) ≤ P / 2 := by
    rw [div_le_div_iff₀ (by linarith) (by linarith)]; nlinarith
  have tri : |z| - |zF| ≤ |z - zF| := abs_sub_abs_le_abs_sub z zF
  have tri' : |zF| - |z| ≤ |z - zF| := by rw [abs_sub_comm]; exact abs_sub_abs_le_abs_sub zF z
  cases b with
  | none => exact absurd h hz1
  | some c =>
    cases c with
    | false =>
      simp only [RegInv] at h
      linarith
    | true =>
      simp only [RegInv] at h
      rcases h with ⟨k, hk, hz⟩ | ⟨k, hk, hz⟩
      · have hk1 : (1 : ℚ) ≤ |(k : ℚ)| := by exact_mod_cast Int.one_le_abs hk
        have h4 : |(k : ℚ) * P| - |z - k * P| ≤ |z| := by
          have := abs_sub_abs_le_abs_sub ((k : ℚ) * P) (-(z - k * P))
          rw [abs_neg] at this
          have e : (k : ℚ) * P - -(z - k * P) = z := by ring
          rw [e] at this; exact this
        rw [abs_mul, abs_of_pos (by linarith : (0 : ℚ) < P)] at h4
        nlinarith
      · have hk1 : k ≠ 1 := by
          rintro rfl; apply hz2; rw [hz]; ring
        have e : z = P / 2 * (2 * k - 1) := by rw [hz]; ring
        have h3 : (3 : ℚ) ≤ |2 * (k : ℚ) - 1| := by
          have : (3 : ℤ) ≤ |2 * k - 1| := by
            rcases le_or_gt k 0 with hk0 | hk0
            · rw [abs_of_neg (by omega)]; omega
            · rw [abs_of_pos (by omega)]; omega
          exact_mod_cast this
        have hz3 : 3 * (P / 2) ≤ |z| := by
          rw [e, abs_mul, abs_of_pos (by linarith : (0 : ℚ) < P / 2)]; nlinarith
        linarith

/-- On the line `λ₁ m + λ₂ n = κ`: `|κ| = |λ₁| |n| |z - z_F|` with `z = λ₂/λ₁`, `z_F = -m/n`. -/
theorem line_bound (l1 l2 m n κ ε : ℚ) (hn : n ≠ 0) (hl : l1 ≠ 0) (hline : l1 * m + l2 * n = κ)
    (hsep : ε ≤ |l2 / l1 - (-m / n)|) : |l1| * |n| * ε ≤ |κ| := by
  have e : κ = l1 * n * (l2 / l1 - (-m / n)) := by
    rw [← hline]; field_simp; ring
  rw [e, abs_mul, abs_mul]
  have : 0 ≤ |l1| * |n| := by positivity
  exact mul_le_mul_of_nonneg_left hsep this

/-- The slopes orthogonal to the vectors of `F` satisfy `1 ≤ |z_F| ≤ P/2`. -/
theorem zF_bounds (P m n : ℚ) (hn : n ≠ 0) (h1 : |n| ≤ |m|) (h2 : 2 * |m| ≤ P * |n|) :
    1 ≤ |-m / n| ∧ |-m / n| ≤ P / 2 := by
  have hn0 : 0 < |n| := abs_pos.mpr hn
  rw [abs_div, abs_neg]
  constructor
  · rw [le_div_iff₀ hn0]; linarith
  · rw [div_le_iff₀ hn0]; linarith

/-- **Theorem C, arithmetic core.**  Let `(m, n) ∈ F` and let `λ = (λ₁, λ₂)` with `λ₁ ≠ 0` lie on the line
`λ₁ m + λ₂ n = κ`, with slope `z = λ₂/λ₁` an orbit slope `z₀ · h` (`h` a reduced word).  Then `z = ±P/2`, or
`|λ₁| · |n| · (1 - δ) ≤ |κ|`. -/
theorem coset_core (P m n κ l1 l2 : ℚ) (hP : 2 < P) (hn : n ≠ 0) (h1 : |n| ≤ |m|) (h2 : 2 * |m| ≤ P * |n|)
    (hl : l1 ≠ 0) (hline : l1 * m + l2 * n = κ) (w : List (Bool × ℤ)) (hred : ReducedSyl w)
    (hz : l2 / l1 = w.foldl (slopeAct P) (-P / 2)) :
    l2 / l1 = -P / 2 ∨ l2 / l1 = P / 2 ∨ |l1| * |n| * (1 - P / (2 * (P - 1))) ≤ |κ| := by
  by_cases hz1 : l2 / l1 = -P / 2
  · exact Or.inl hz1
  by_cases hz2 : l2 / l1 = P / 2
  · exact Or.inr (Or.inl hz2)
  right; right
  obtain ⟨b, hb⟩ := orbit_reg P hP w hred
  rw [← hz] at hb
  obtain ⟨hF1, hF2⟩ := zF_bounds P m n hn h1 h2
  exact line_bound l1 l2 m n κ _ hn hl hline (reg_sep P (-m / n) (l2 / l1) hP hF1 hF2 b hb hz1 hz2)

/-- `1 - δ > 0` for `P > 2` (so the bound is a genuine bound on `|λ₁|`). -/
theorem eps_pos (P : ℚ) (hP : 2 < P) : 0 < 1 - P / (2 * (P - 1)) := by
  have h : 0 < 2 * (P - 1) := by linarith
  rw [sub_pos, div_lt_one h]; linarith

/-! ### 4. Sharp form for `P ≥ 5`: at most one coincidence line point per sign -/

/-- If `|l₁| ≤ 2` and `l₁ ≡ 2 (mod 2P)` with `P ≥ 5`, then `l₁ = 2`. -/
theorem first_eq_two (P l1 : ℤ) (hP : 5 ≤ P) (hl : l1 ≡ 2 [ZMOD 2 * P]) (habs : |l1| ≤ 2) : l1 = 2 := by
  obtain ⟨q, hq⟩ := Int.ModEq.dvd hl
  have hb := abs_le.mp habs
  rcases lt_trichotomy q 0 with hq0 | hq0 | hq0
  · have : 2 * P * q ≤ -(2 * P) := by nlinarith
    linarith
  · subst hq0; linarith
  · have : 2 * P ≤ 2 * P * q := by nlinarith
    linarith

/-- **Theorem C, sharp form.**  Let `P ≥ 5`, `(m, n) ∈ F` and `ε = ±1`.  If `λ = (l₁, l₂)` with `l₁ ≡ 2 (mod 2P)`
(true on `χΓ`, Round 42 `chi_TP`, `chi_L2`, `chi_RP`) has an orbit slope `l₂/l₁ = z₀ · h` and lies on the line
`l₁ m + l₂ n = ε`, then `l₁ = 2`. -/
theorem coset_first_two (P m n l1 l2 ε : ℤ) (hP : 5 ≤ P) (hn : n ≠ 0) (h1 : |n| ≤ |m|)
    (h2 : 2 * |m| ≤ P * |n|) (hε : ε = 1 ∨ ε = -1) (hl : l1 ≡ 2 [ZMOD 2 * P])
    (hline : l1 * m + l2 * n = ε) (w : List (Bool × ℤ)) (hred : ReducedSyl w)
    (hz : (l2 : ℚ) / l1 = w.foldl (slopeAct P) (-P / 2)) : l1 = 2 := by
  have hl1 : l1 ≠ 0 := by
    intro h0
    rw [h0] at hl
    exact absurd (first_eq_two P 0 hP hl (by norm_num)) (by norm_num)
  have hPq : (2 : ℚ) < P := by exact_mod_cast (by omega : (2 : ℤ) < P)
  have hnq : (n : ℚ) ≠ 0 := by exact_mod_cast hn
  have h1q : |(n : ℚ)| ≤ |(m : ℚ)| := by
    have := (Int.cast_le (R := ℚ)).mpr h1; push_cast at this; exact this
  have h2q : 2 * |(m : ℚ)| ≤ P * |(n : ℚ)| := by
    have := (Int.cast_le (R := ℚ)).mpr h2; push_cast at this; exact this
  have hl1q : (l1 : ℚ) ≠ 0 := by exact_mod_cast hl1
  have hlineq : (l1 : ℚ) * m + l2 * n = ε := by exact_mod_cast hline
  have hε2 : |ε| = 1 := by rcases hε with rfl | rfl <;> norm_num
  apply first_eq_two P l1 hP hl
  rcases coset_core P m n ε l1 l2 hPq hnq h1q h2q hl1q hlineq w hred hz with hs | hs | hb
  · -- slope `-P/2`: then `l₁ ∣ 2ε`
    have h2l2 : (2 * l2 : ℚ) = -P * l1 := by
      field_simp at hs; linarith
    have h2l2z : 2 * l2 = -P * l1 := by exact_mod_cast h2l2
    have hd : l1 ∣ 2 * ε := ⟨2 * m - P * n, by linear_combination (-2 : ℤ) * hline + n * h2l2z⟩
    have hd' : |l1| ∣ 2 := by
      have := (abs_dvd l1 (2 * ε)).mpr hd
      rcases hε with rfl | rfl
      · simpa using this
      · have h' : |l1| ∣ -2 := by simpa using this
        exact (dvd_neg).mp h'
    exact Int.le_of_dvd (by norm_num) hd'
  · -- slope `P/2`
    have h2l2 : (2 * l2 : ℚ) = P * l1 := by
      field_simp at hs; linarith
    have h2l2z : 2 * l2 = P * l1 := by exact_mod_cast h2l2
    have hd : l1 ∣ 2 * ε := ⟨2 * m + P * n, by linear_combination (-2 : ℤ) * hline + n * h2l2z⟩
    have hd' : |l1| ∣ 2 := by
      have := (abs_dvd l1 (2 * ε)).mpr hd
      rcases hε with rfl | rfl
      · simpa using this
      · have h' : |l1| ∣ -2 := by simpa using this
        exact (dvd_neg).mp h'
    exact Int.le_of_dvd (by norm_num) hd'
  · -- the bound: `|l₁| · (3/8) ≤ |l₁| |n| (1 - δ) ≤ 1`
    have hεq : |(ε : ℚ)| = 1 := by exact_mod_cast hε2
    rw [hεq] at hb
    have hP1 : (0 : ℚ) < P - 1 := by linarith
    have hδ : (P : ℚ) / (2 * (P - 1)) ≤ 5 / 8 := by
      rw [div_le_iff₀ (by linarith)]
      have : (5 : ℚ) ≤ P := by exact_mod_cast hP
      linarith
    have hn1 : (1 : ℚ) ≤ |(n : ℚ)| := by exact_mod_cast Int.one_le_abs hn
    have hl0 : (0 : ℚ) ≤ |(l1 : ℚ)| := abs_nonneg _
    have A : 0 ≤ |(l1 : ℚ)| * (1 - P / (2 * (P - 1))) * (|(n : ℚ)| - 1) :=
      mul_nonneg (mul_nonneg hl0 (by linarith)) (by linarith)
    have B : 0 ≤ |(l1 : ℚ)| * ((1 - P / (2 * (P - 1))) - 3 / 8) := mul_nonneg hl0 (by linarith)
    have hq3 : |(l1 : ℚ)| * (3 / 8) ≤ 1 := by nlinarith
    have hq : |(l1 : ℚ)| < 3 := by linarith
    have : |l1| < 3 := by
      have h' : ((|l1| : ℤ) : ℚ) < 3 := by rw [Int.cast_abs]; exact hq
      exact_mod_cast h'
    omega

/-- **Theorem C, uniqueness.**  Two orbit points on the same line `λ · (m, n) = ε` (with `(m, n) ∈ F`, `P ≥ 5`)
coincide.  So in each coset `Σψ₀` the coincidences give at most one `λ = χ μ(σ)` per sign. -/
theorem coset_unique (P m n ε : ℤ) (hP : 5 ≤ P) (hn : n ≠ 0) (h1 : |n| ≤ |m|) (h2 : 2 * |m| ≤ P * |n|)
    (hε : ε = 1 ∨ ε = -1) (l1 l2 l1' l2' : ℤ) (hl : l1 ≡ 2 [ZMOD 2 * P]) (hl' : l1' ≡ 2 [ZMOD 2 * P])
    (hline : l1 * m + l2 * n = ε) (hline' : l1' * m + l2' * n = ε)
    (w w' : List (Bool × ℤ)) (hred : ReducedSyl w) (hred' : ReducedSyl w')
    (hz : (l2 : ℚ) / l1 = w.foldl (slopeAct P) (-P / 2))
    (hz' : (l2' : ℚ) / l1' = w'.foldl (slopeAct P) (-P / 2)) : l1 = l1' ∧ l2 = l2' := by
  have e1 := coset_first_two P m n l1 l2 ε hP hn h1 h2 hε hl hline w hred hz
  have e1' := coset_first_two P m n l1' l2' ε hP hn h1 h2 hε hl' hline' w' hred' hz'
  subst e1; subst e1'
  refine ⟨rfl, ?_⟩
  have : (l2 - l2') * n = 0 := by linarith
  rcases mul_eq_zero.mp this with h | h
  · linarith
  · exact absurd h hn

end ACResearch.Round44.TwFam

#print axioms ACResearch.Round44.TwFam.vreach_inv
#print axioms ACResearch.Round44.TwFam.not_cusp
#print axioms ACResearch.Round44.TwFam.pp_L
#print axioms ACResearch.Round44.TwFam.regInv_large
#print axioms ACResearch.Round44.TwFam.regInv_step
#print axioms ACResearch.Round44.TwFam.regInv_foldl
#print axioms ACResearch.Round44.TwFam.orbit_reg
#print axioms ACResearch.Round44.TwFam.reg_sep
#print axioms ACResearch.Round44.TwFam.line_bound
#print axioms ACResearch.Round44.TwFam.zF_bounds
#print axioms ACResearch.Round44.TwFam.coset_core
#print axioms ACResearch.Round44.TwFam.eps_pos
#print axioms ACResearch.Round44.TwFam.first_eq_two
#print axioms ACResearch.Round44.TwFam.coset_first_two
#print axioms ACResearch.Round44.TwFam.coset_unique
