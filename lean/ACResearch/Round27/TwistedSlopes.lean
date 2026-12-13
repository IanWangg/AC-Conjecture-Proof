import ACResearch.Round24.Chirality

set_option maxRecDepth 20000

/-!
# Round 27, track `twisted`: twisted T(2,n) partners and their hidden reflections

Report: `research/round-27-twisted.md`, §2 (twist-basis lemma, reflection-by-slope theorem).

Let `θ₀` be any automorphism of `F₂ = F(x, y)`, i.e. a basis `p = θ₀ x`, `q = θ₀ y`, and let
`a b : ℤ` with `a + b = n` for a natural number `n`.  Put `θ = θ₀ ∘ φ_b` with
`φ_b : x ↦ x, y ↦ x^{-b} y` (`phiZ`).  Then:

* `twist_torus` : `θ (xⁿ y²) = p^a q p^{-b} q`; so `p^a q p^{-b} q` is a T(2,n) word, whose twist
  slope is the exponent vector of `p` (the `(+1)`-eigenvector of its hidden reflection).
* `twist_hidden_mem_stab` : for every `s`, the hidden reflection `θ β_n θ⁻¹` lies in
  `stab (s, p^a q p^{-b} q)` (Round 24 `hidden_mem_stab₂`).
* `matOf_twist_hidden` : `matOf (θ β_n θ⁻¹) = M · (1, b - a, 0, -1) · matOf θ₀⁻¹` with
  `M = matOf θ₀`.  **It depends only on the basis `θ₀` and on `a - b`, not on `n`**: all T(2,·)
  words `p^a q p^{-b} q` with the same `a - b` have the same hidden reflection.
* `ev_twist`, `chi_twist` : the exponent vector of `p^a q p^{-b} q` is `(a - b)·ev p + 2·ev q`,
  so for `χ(v) = Q v₁ - P v₂` one gets `χ = (a - b) χ(ev p) + 2 χ(ev q)`.  If the word is the
  partner of `x^P y^Q` in a balanced presentation of the trivial group, `χ = ±1`, which forces
  `a - b` (report, Theorem 2.2: the reflection of every T(2,·) partner at a given twist slope is
  determined by the slope and the sign).
* `matOf_inv_mul` : `matOf θ₀⁻¹` is the inverse matrix of `matOf θ₀`.

This generalises `Round26/FamiliesC4.lean` (`P_torus`, `matOf_hiddenP`: the case `θ₀ = id`,
`a, b ≥ 0`, of progression-type partners) to arbitrary twist bases and integer exponents.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round27.TwistedSlopes

open ACResearch.Round24.Chirality

/-- `φ_b : x ↦ x, y ↦ x^{-b} y` (inverse `y ↦ x^b y`), for `b : ℤ` -/
def phiZ (b : ℤ) : MulAut F2 :=
  autOf gx ((gx ^ b)⁻¹ * gy) gx (gx ^ b * gy)
    (by simp only [endo_x]) (by simp only [map_mul, map_inv, map_zpow, endo_x, endo_y]; group)
    (by simp only [endo_x]) (by simp only [map_mul, map_zpow, endo_x, endo_y]; group)

theorem phiZ_x (b : ℤ) : phiZ b gx = gx := by
  simp only [phiZ, autOf_apply, endo_x]

theorem phiZ_y (b : ℤ) : phiZ b gy = (gx ^ b)⁻¹ * gy := by
  simp only [phiZ, autOf_apply, endo_y]

theorem phiZ_inv_y (b : ℤ) : (phiZ b)⁻¹ gy = gx ^ b * gy := by
  simp only [phiZ, autOf_inv_apply, endo_y]

/-- the twist automorphism `θ = θ₀ ∘ φ_b` -/
def twistAut (θ₀ : MulAut F2) (b : ℤ) : MulAut F2 := θ₀ * phiZ b

/-- `φ_b (xⁿ y²) = x^a y x^{-b} y` when `a + b = n` -/
theorem phiZ_torus (n : ℕ) (a b : ℤ) (h : (n : ℤ) = a + b) :
    phiZ b (gx ^ n * gy ^ 2) = gx ^ a * gy * (gx ^ b)⁻¹ * gy := by
  have e : gx ^ n = gx ^ a * gx ^ b := by
    rw [← zpow_natCast, h, zpow_add]
  rw [map_mul, map_pow, map_pow, phiZ_x, phiZ_y, e, sq]
  group

/-- **twisted T(2,n) words**: `θ (xⁿ y²) = p^a q p^{-b} q` with `p = θ₀ x`, `q = θ₀ y` -/
theorem twist_torus (θ₀ : MulAut F2) (n : ℕ) (a b : ℤ) (h : (n : ℤ) = a + b) :
    twistAut θ₀ b (gx ^ n * gy ^ 2) =
      (θ₀ gx) ^ a * θ₀ gy * ((θ₀ gx) ^ b)⁻¹ * θ₀ gy := by
  rw [twistAut, MulAut.mul_apply, phiZ_torus n a b h]
  simp only [map_mul, map_inv, map_zpow]

/-- `β_n (xⁿy²)` is a conjugate of `(xⁿy²)⁻¹` -/
theorem betaN_rel' (n : ℕ) :
    betaN n (gx ^ n * gy ^ 2) = (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹) * (gx ^ n * gy ^ 2)⁻¹ *
      (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹)⁻¹ := by
  simp only [betaN_apply, sq, map_mul, map_pow, endo_x, endo_y]
  group

/-- the twisted word `p^a q p^{-b} q` -/
def twistWord (θ₀ : MulAut F2) (a b : ℤ) : F2 :=
  (θ₀ gx) ^ a * θ₀ gy * ((θ₀ gx) ^ b)⁻¹ * θ₀ gy

/-- the hidden reflection maps the twisted word to a conjugate of its inverse -/
theorem twist_hidden_rel (θ₀ : MulAut F2) (n : ℕ) (a b : ℤ) (h : (n : ℤ) = a + b) :
    (twistAut θ₀ b * betaN n * (twistAut θ₀ b)⁻¹) (twistWord θ₀ a b) =
      twistAut θ₀ b (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹) * (twistWord θ₀ a b)⁻¹ *
        (twistAut θ₀ b (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹))⁻¹ := by
  have hw : twistWord θ₀ a b = twistAut θ₀ b (gx ^ n * gy ^ 2) := by
    rw [twist_torus θ₀ n a b h, twistWord]
  rw [hw, MulAut.mul_apply, MulAut.mul_apply, MulAut.inv_apply_self, betaN_rel']
  simp only [map_mul, map_inv]

/-- **the hidden reflection of a twisted partner is a symmetry** of every presentation
`(s, p^a q p^{-b} q)` -/
theorem twist_hidden_mem_stab (θ₀ : MulAut F2) (n : ℕ) (a b : ℤ) (h : (n : ℤ) = a + b) (s : F2) :
    twistAut θ₀ b * betaN n * (twistAut θ₀ b)⁻¹ ∈ stab (s, twistWord θ₀ a b) :=
  hidden_mem_stab₂ (twistAut θ₀ b) n (twistWord θ₀ a b) 1
    (twistAut θ₀ b (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹)) s
    (Or.inl (by rw [twist_torus θ₀ n a b h, twistWord]; group))
    (Or.inr (twist_hidden_rel θ₀ n a b h))

theorem ev_zpow (u : F2) (k : ℤ) : ev (u ^ k) = k • ev u := by
  simp only [ev, map_zpow, toAdd_zpow]

theorem ev_npow (u : F2) (m : ℕ) : ev (u ^ m) = m • ev u := by
  simp only [ev, map_pow, toAdd_pow]

/-- the middle factor `φ_b β_n φ_b⁻¹` has matrix `(1, 2b - n, 0, -1)` -/
theorem matOf_mid (n : ℕ) (b : ℤ) :
    matOf (phiZ b * betaN n * (phiZ b)⁻¹) = (1, 2 * b - n, 0, -1) := by
  have hx : (phiZ b * betaN n * (phiZ b)⁻¹) gx = gx := by
    simp only [MulAut.mul_apply, phiZ, autOf_inv_apply, autOf_apply, betaN_apply, endo_x]
  have hy : (phiZ b * betaN n * (phiZ b)⁻¹) gy =
      gx ^ b * (((gx ^ b)⁻¹ * gy)⁻¹ * gx⁻¹ ^ n) := by
    simp only [MulAut.mul_apply, phiZ, autOf_inv_apply, autOf_apply, betaN_apply,
      endo_x, endo_y, map_mul, map_inv, map_pow, map_zpow]
  simp only [matOf, hx, hy, ev_mul, ev_inv, ev_zpow, ev_npow, ev_x, ev_y]
  refine Prod.ext ?_ (Prod.ext ?_ (Prod.ext ?_ ?_)) <;> simp
  ring

/-- **reflection by twist basis**: the matrix of the hidden reflection of `p^a q p^{-b} q` is
`M · (1, b - a, 0, -1) · M⁻¹` with `M = matOf θ₀`; it depends on `θ₀` and `a - b` only. -/
theorem matOf_twist_hidden (θ₀ : MulAut F2) (n : ℕ) (a b : ℤ) (h : (n : ℤ) = a + b) :
    matOf (twistAut θ₀ b * betaN n * (twistAut θ₀ b)⁻¹) =
      mm (mm (matOf θ₀) (1, b - a, 0, -1)) (matOf θ₀⁻¹) := by
  have e : twistAut θ₀ b * betaN n * (twistAut θ₀ b)⁻¹ =
      θ₀ * (phiZ b * betaN n * (phiZ b)⁻¹) * θ₀⁻¹ := by
    simp only [twistAut]
    group
  rw [e, matOf_mul, matOf_mul, matOf_mid]
  have e2 : (2 * b - (n : ℤ)) = b - a := by rw [h]; ring
  rw [e2]

/-- `matOf θ₀⁻¹` is the inverse of `matOf θ₀` -/
theorem matOf_inv_mul (θ₀ : MulAut F2) : mm (matOf θ₀) (matOf θ₀⁻¹) = (1, 0, 0, 1) := by
  rw [← matOf_mul, mul_inv_cancel, matOf_one]

/-- two twisted partners with the same twist basis and the same `a - b` have the same hidden
reflection matrix, whatever their lengths `n = a + b` -/
theorem matOf_twist_hidden_eq (θ₀ : MulAut F2) (n n' : ℕ) (a b a' b' : ℤ)
    (h : (n : ℤ) = a + b) (h' : (n' : ℤ) = a' + b') (ht : a - b = a' - b') :
    matOf (twistAut θ₀ b * betaN n * (twistAut θ₀ b)⁻¹) =
      matOf (twistAut θ₀ b' * betaN n' * (twistAut θ₀ b')⁻¹) := by
  rw [matOf_twist_hidden θ₀ n a b h, matOf_twist_hidden θ₀ n' a' b' h']
  have e : b - a = b' - a' := by omega
  rw [e]

/-- exponent vector of the twisted word -/
theorem ev_twist (θ₀ : MulAut F2) (a b : ℤ) :
    ev (twistWord θ₀ a b) = (a - b) • ev (θ₀ gx) + (2 : ℤ) • ev (θ₀ gy) := by
  simp only [twistWord, ev_mul, ev_inv, ev_zpow]
  ext <;> simp <;> ring

/-- `χ(v) = Q v₁ - P v₂` of the twisted word: `(a - b) χ(ev p) + 2 χ(ev q)` -/
theorem chi_twist (θ₀ : MulAut F2) (a b P Q : ℤ) :
    Q * (ev (twistWord θ₀ a b)).1 - P * (ev (twistWord θ₀ a b)).2 =
      (a - b) * (Q * (ev (θ₀ gx)).1 - P * (ev (θ₀ gx)).2) +
        2 * (Q * (ev (θ₀ gy)).1 - P * (ev (θ₀ gy)).2) := by
  rw [ev_twist]
  simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  ring

end ACResearch.Round27.TwistedSlopes

#print axioms ACResearch.Round27.TwistedSlopes.twist_torus
#print axioms ACResearch.Round27.TwistedSlopes.twist_hidden_mem_stab
#print axioms ACResearch.Round27.TwistedSlopes.matOf_twist_hidden
#print axioms ACResearch.Round27.TwistedSlopes.matOf_twist_hidden_eq
#print axioms ACResearch.Round27.TwistedSlopes.chi_twist
