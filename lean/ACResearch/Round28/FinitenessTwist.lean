import ACResearch.Round24.Chirality
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Linarith

set_option maxRecDepth 20000

/-!
# Round 28, track `finiteness`: formalised ingredients

Report: `research/round-28-finiteness.md`.

* `pow_succ_conj`, `twist_torus_m` (§5, Lemma 5.1, T(m,·) twist basis): for every basis
  `p = θ₀ x`, `q = θ₀ y` and every `c : ℤ`, the automorphism `θ = θ₀ ∘ φ_{-c}`
  (`x ↦ p`, `y ↦ p^c q`) maps `xⁿ y^{m+1}` to `p^{n+c} (q p^c)^m q`.  So, given `n`, `m` and the twist
  slope, a T(m+1, n) word has **one** free integer parameter `c`, as for T(2,·).
* `ev_twist_m`, `chi_twist_m`: its exponent vector is `(n + (m+1)c)·ev p + (m+1)·ev q`, hence
  `χ = (n + (m+1)c) χ(p) + (m+1) χ(q)`.
* `NReach`, `comm_conj_of_reach` (§3, ingredient of Theorem A): along elementary Nielsen moves
  `(u,v) ↦ (v,u), (u⁻¹,v), (u, v u)` starting from `(x, y)`, the commutator `u⁻¹v⁻¹uv` stays conjugate
  to `[x,y]` or to `[x,y]⁻¹`.  (That every basis of `F₂` is reached is Nielsen's theorem, external.)
  Hence for every homomorphism `φ` the commutator of `(φ u, φ v)` is conjugate to `[φ x, φ y]^{±1}`
  (`comm_conj_map`); in `ℤ/P ∗ ℤ/Q` this is the cyclically reduced word `a⁻¹b⁻¹ab` of length 4.
* `no_square_half_Q2`, `no_square_half_mod4` (§3, Involution Lemma, abelian part): in
  `ZMod P × ZMod 2` no element `2z` equals `(0,1)` (the class of `b`); in `ZMod (2k)` with `k` odd no `2t`
  equals `k` (the class of `a^{P/2}` when `P ≡ 2 mod 4`).
* `height_bound` (§4, Corollary 4.2): if `2b ≤ Q a`, `2a ≤ P b`, `Q ≤ P` and `2 min(a,b) ≤ L`, then
  `4 max(a,b) ≤ P L`.  This is the explicit bound `H₀ = ⌊P L / 4⌋` of (F1′).
* `hidden_conj` (§2, normal subgroup `R(U)`): the matrix of `σ θ β_n θ⁻¹ σ⁻¹` is
  `μ(σ) · μ(θ β_n θ⁻¹) · μ(σ⁻¹)`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round28.FinitenessTwist

open ACResearch.Round24.Chirality

/-! ### Local copies of Round 27 definitions (`Round27/TwistedSlopes.lean`), to keep this file
self-contained (that module has no build artefact here). -/

/-- `φ_b : x ↦ x, y ↦ x^{-b} y` (inverse `y ↦ x^b y`), for `b : ℤ` (as in Round 27) -/
def phiZ (b : ℤ) : MulAut F2 :=
  autOf gx ((gx ^ b)⁻¹ * gy) gx (gx ^ b * gy)
    (by simp only [endo_x]) (by simp only [map_mul, map_inv, map_zpow, endo_x, endo_y]; group)
    (by simp only [endo_x]) (by simp only [map_mul, map_zpow, endo_x, endo_y]; group)

theorem phiZ_x (b : ℤ) : phiZ b gx = gx := by
  simp only [phiZ, autOf_apply, endo_x]

theorem phiZ_y (b : ℤ) : phiZ b gy = (gx ^ b)⁻¹ * gy := by
  simp only [phiZ, autOf_apply, endo_y]

/-- the twist automorphism `θ = θ₀ ∘ φ_b` (as in Round 27) -/
def twistAut (θ₀ : MulAut F2) (b : ℤ) : MulAut F2 := θ₀ * phiZ b

theorem ev_zpow (u : F2) (k : ℤ) : ev (u ^ k) = k • ev u := by
  simp only [ev, map_zpow, toAdd_zpow]

theorem ev_npow (u : F2) (m : ℕ) : ev (u ^ m) = m • ev u := by
  simp only [ev, map_pow, toAdd_pow]

/-- `(a b)^{m+1} = a (b a)^m b` in any group -/
theorem pow_succ_conj {G : Type*} [Group G] (a b : G) (m : ℕ) :
    (a * b) ^ (m + 1) = a * (b * a) ^ m * b := by
  induction m with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, ih, pow_succ]
    simp only [mul_assoc]

/-- **T(m+1, n) twist identity**: with `θ = θ₀ ∘ φ_{-c}` (`x ↦ p`, `y ↦ p^c q`),
`θ (xⁿ y^{m+1}) = p^{n+c} (q p^c)^m q`. -/
theorem twist_torus_m (θ₀ : MulAut F2) (n m : ℕ) (c : ℤ) :
    twistAut θ₀ (-c) (gx ^ n * gy ^ (m + 1)) =
      (θ₀ gx) ^ ((n : ℤ) + c) * (θ₀ gy * (θ₀ gx) ^ c) ^ m * θ₀ gy := by
  simp only [twistAut, MulAut.mul_apply, map_mul, map_pow, map_inv, map_zpow, phiZ_x, phiZ_y]
  rw [zpow_neg, inv_inv, pow_succ_conj, zpow_add, zpow_natCast]
  simp only [mul_assoc]

/-- the twisted T(m+1, n) word -/
def twistWordM (θ₀ : MulAut F2) (n m : ℕ) (c : ℤ) : F2 :=
  (θ₀ gx) ^ ((n : ℤ) + c) * (θ₀ gy * (θ₀ gx) ^ c) ^ m * θ₀ gy

theorem twistWordM_eq (θ₀ : MulAut F2) (n m : ℕ) (c : ℤ) :
    twistWordM θ₀ n m c = twistAut θ₀ (-c) (gx ^ n * gy ^ (m + 1)) :=
  (twist_torus_m θ₀ n m c).symm

/-- exponent vector of the twisted T(m+1, n) word: `(n + (m+1) c)·ev p + (m+1)·ev q` -/
theorem ev_twist_m (θ₀ : MulAut F2) (n m : ℕ) (c : ℤ) :
    ev (twistWordM θ₀ n m c) =
      ((n : ℤ) + ((m : ℤ) + 1) * c) • ev (θ₀ gx) + ((m : ℤ) + 1) • ev (θ₀ gy) := by
  simp only [twistWordM, ev_mul, ev_zpow, ev_npow]
  ext <;> simp <;> ring

/-- `χ(v) = Q v₁ - P v₂` of the twisted T(m+1, n) word -/
theorem chi_twist_m (θ₀ : MulAut F2) (n m : ℕ) (c P Q : ℤ) :
    Q * (ev (twistWordM θ₀ n m c)).1 - P * (ev (twistWordM θ₀ n m c)).2 =
      ((n : ℤ) + ((m : ℤ) + 1) * c) * (Q * (ev (θ₀ gx)).1 - P * (ev (θ₀ gx)).2) +
        ((m : ℤ) + 1) * (Q * (ev (θ₀ gy)).1 - P * (ev (θ₀ gy)).2) := by
  rw [ev_twist_m]
  simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  ring

/-! ### Commutators along Nielsen moves -/

/-- the commutator `u⁻¹ v⁻¹ u v` -/
def comm' {G : Type*} [Group G] (u v : G) : G := u⁻¹ * v⁻¹ * u * v

/-- pairs reachable from `(x, y)` by elementary Nielsen moves -/
inductive NReach : F2 × F2 → Prop
  | base : NReach (gx, gy)
  | swap {u v : F2} : NReach (u, v) → NReach (v, u)
  | inv1 {u v : F2} : NReach (u, v) → NReach (u⁻¹, v)
  | mulR {u v : F2} : NReach (u, v) → NReach (u, v * u)

theorem comm'_swap {G : Type*} [Group G] (u v : G) : comm' v u = (comm' u v)⁻¹ := by
  simp only [comm']; group

theorem comm'_inv1 {G : Type*} [Group G] (u v : G) : comm' u⁻¹ v = u * (comm' u v)⁻¹ * u⁻¹ := by
  simp only [comm']; group

theorem comm'_mulR {G : Type*} [Group G] (u v : G) : comm' u (v * u) = u⁻¹ * comm' u v * u := by
  simp only [comm']; group

/-- along Nielsen moves the commutator stays conjugate to `[x,y]^{±1}` -/
theorem comm_conj_of_reach {p : F2 × F2} (h : NReach p) :
    ∃ g : F2, comm' p.1 p.2 = g * comm' gx gy * g⁻¹ ∨
      comm' p.1 p.2 = g * (comm' gx gy)⁻¹ * g⁻¹ := by
  induction h with
  | base => exact ⟨1, Or.inl (by group)⟩
  | @swap u v _ ih =>
    obtain ⟨g, hg | hg⟩ := ih
    · refine ⟨g, Or.inr ?_⟩
      show comm' v u = _
      rw [comm'_swap, hg]; group
    · refine ⟨g, Or.inl ?_⟩
      show comm' v u = _
      rw [comm'_swap, hg]; group
  | @inv1 u v _ ih =>
    obtain ⟨g, hg | hg⟩ := ih
    · refine ⟨u * g, Or.inr ?_⟩
      show comm' u⁻¹ v = _
      rw [comm'_inv1, show comm' u v = comm' (u, v).1 (u, v).2 from rfl, hg]; group
    · refine ⟨u * g, Or.inl ?_⟩
      show comm' u⁻¹ v = _
      rw [comm'_inv1, show comm' u v = comm' (u, v).1 (u, v).2 from rfl, hg]; group
  | @mulR u v _ ih =>
    obtain ⟨g, hg | hg⟩ := ih
    · refine ⟨u⁻¹ * g, Or.inl ?_⟩
      show comm' u (v * u) = _
      rw [comm'_mulR, show comm' u v = comm' (u, v).1 (u, v).2 from rfl, hg]; group
    · refine ⟨u⁻¹ * g, Or.inr ?_⟩
      show comm' u (v * u) = _
      rw [comm'_mulR, show comm' u v = comm' (u, v).1 (u, v).2 from rfl, hg]; group

/-- image version: for every homomorphism `φ : F₂ → G`, the commutator of the image of a Nielsen-reachable
pair is conjugate to `[φ x, φ y]^{±1}` -/
theorem comm_conj_map {G : Type*} [Group G] (φ : F2 →* G) {p : F2 × F2} (h : NReach p) :
    ∃ g : G, comm' (φ p.1) (φ p.2) = g * comm' (φ gx) (φ gy) * g⁻¹ ∨
      comm' (φ p.1) (φ p.2) = g * (comm' (φ gx) (φ gy))⁻¹ * g⁻¹ := by
  obtain ⟨g, hg | hg⟩ := comm_conj_of_reach h
  · refine ⟨φ g, Or.inl ?_⟩
    have := congrArg φ hg
    simpa [comm', map_mul, map_inv] using this
  · refine ⟨φ g, Or.inr ?_⟩
    have := congrArg φ hg
    simpa [comm', map_mul, map_inv] using this

/-! ### Involution Lemma, abelian part -/

/-- in `ZMod P × ZMod 2`, no doubled element is the class `(0, 1)` of `b` -/
theorem no_square_half_Q2 (P : ℕ) (z : ZMod P × ZMod 2) : 2 • z ≠ ((0 : ZMod P), (1 : ZMod 2)) := by
  intro h
  have h2 := congrArg Prod.snd h
  simp only [Prod.smul_snd] at h2
  revert h2
  generalize z.2 = t
  revert t
  decide

/-- in `ZMod (2k)` with `k` odd, no doubled element equals `k` (the class of `a^{P/2}`, `P ≡ 2 mod 4`) -/
theorem no_square_half_mod4 (k : ℕ) (hk : k % 2 = 1) (t : ZMod (2 * k)) : 2 * t ≠ (k : ZMod (2 * k)) := by
  intro h
  have hk0 : 0 < k := by omega
  have : NeZero (2 * k) := ⟨by omega⟩
  have h1 : ((2 * t.val : ℕ) : ZMod (2 * k)) = (k : ZMod (2 * k)) := by
    rw [← h]; push_cast; rw [ZMod.natCast_zmod_val]
  rw [ZMod.natCast_eq_natCast_iff'] at h1
  have hk2 : k % (2 * k) = k := Nat.mod_eq_of_lt (by omega)
  rw [hk2] at h1
  have h3 := Nat.mod_mod_of_dvd (2 * t.val) (show 2 ∣ 2 * k from dvd_mul_right 2 k)
  rw [h1] at h3
  omega

/-! ### The explicit bound of (F1′) -/

/-- `2b ≤ Qa`, `2a ≤ Pb`, `Q ≤ P`, `2 min(a,b) ≤ L` give `4 max(a,b) ≤ P L` -/
theorem height_bound (P Q L a b : ℤ) (hQ : 2 ≤ Q) (hQP : Q ≤ P) (ha : 0 ≤ a) (_hb : 0 ≤ b)
    (h1 : 2 * b ≤ Q * a) (h2 : 2 * a ≤ P * b) (hL : 2 * min a b ≤ L) : 4 * max a b ≤ P * L := by
  have hP : 0 ≤ P := by linarith
  rcases le_total a b with hab | hab
  · rw [min_eq_left hab] at hL
    rw [max_eq_right hab]
    have e1 : Q * a ≤ P * a := mul_le_mul_of_nonneg_right hQP ha
    have e2 : P * (2 * a) ≤ P * L := mul_le_mul_of_nonneg_left hL hP
    nlinarith
  · rw [min_eq_right hab] at hL
    rw [max_eq_left hab]
    have e2 : P * (2 * b) ≤ P * L := mul_le_mul_of_nonneg_left hL hP
    nlinarith

/-! ### Conjugating a hidden reflection -/

/-- `μ(σ θ β_n θ⁻¹ σ⁻¹) = μ(σ) μ(θ β_n θ⁻¹) μ(σ⁻¹)`: the group `R(U)` generated by the hidden reflections
of the T(2,·) relators of a class is normalised by `Ŝ(U)` -/
theorem hidden_conj (σ θ : MulAut F2) (n : ℕ) :
    matOf (σ * (θ * betaN n * θ⁻¹) * σ⁻¹) =
      mm (matOf σ) (mm (matOf (θ * betaN n * θ⁻¹)) (matOf σ⁻¹)) := by
  rw [matOf_mul, matOf_mul]
  simp only [mm, Prod.mk.injEq]
  refine ⟨by ring, by ring, by ring, by ring⟩

end ACResearch.Round28.FinitenessTwist

#print axioms ACResearch.Round28.FinitenessTwist.twist_torus_m
#print axioms ACResearch.Round28.FinitenessTwist.chi_twist_m
#print axioms ACResearch.Round28.FinitenessTwist.comm_conj_of_reach
#print axioms ACResearch.Round28.FinitenessTwist.comm_conj_map
#print axioms ACResearch.Round28.FinitenessTwist.no_square_half_Q2
#print axioms ACResearch.Round28.FinitenessTwist.no_square_half_mod4
#print axioms ACResearch.Round28.FinitenessTwist.height_bound
#print axioms ACResearch.Round28.FinitenessTwist.hidden_conj
