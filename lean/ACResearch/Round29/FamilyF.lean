import ACResearch.Round24.Chirality
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.GroupTheory.Subgroup.Center
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Group
import Mathlib.Tactic.Ring

set_option maxRecDepth 20000

/-!
# Round 29, track `family`: the infinite D₆ family `F_c = F(4,1,c+1,c)`, in Lean

Report: `research/round-29-family.md` §2.2–2.3; paper proof of Theorem F: `research/round-28-escape.md` §3.

`F_c = (x⁴ y x⁻¹ y, y^{c+1} x y^{-c} x)` (`relF1`, `relF2 c`).

* **Theorem F(a)** `F_trivial` : for every integer `c` with `3 ∤ 2c+1` (i.e. `c ≢ 1 mod 3`), the normal closure of
  `{relF1, relF2 c}` in `F₂ = FreeGroup (Fin 2)` is everything, i.e. `F₂ ⧸ ⟨⟨F_c⟩⟩` is trivial (`F_quotient_trivial`).
* **Theorem F(b), nontriviality** `F_nontrivial` : for `3 ∣ 2c+1` the normal closure is a proper subgroup
  (an explicit homomorphism to `S₅` kills both relators and sends `x` to a 5-cycle; the group is
  `SL(2,5)` by Round 28, which is not formalised here).
* **Uniform D₆** `D6_le_mu_stab_F` : for every `c : ℕ`, every matrix of the order-12 group `D6` of Round 24
  (`⟨[[1,-3],[0,-1]], [[-1,0],[-1,1]], -I⟩`) is `μ` of an automorphism in `stab F_c`, i.e. `D₆ ⊆ Ŝ(F_c)`.
  The two generators are the hidden reflections of the two relators, written as twisted T(2,·) words
  (Round 27 `twist_hidden_mem_stab`): `relF1 = twistWord 1 4 1` and `relF2 c = twistWord swap (c+1) c`, whose
  reflection matrices `(1,-3,0,-1)` and `(-1,0,-1,1)` do not depend on `c` (`matOf_twist_hidden`).
* `rhoA_frozen`, `rhoB_frozen`, `second_junctions` : the existence half of the report's structure theorem:
  `(r_A, ρ_A(r_B))` and `(ρ_B(r_A), r_B)` are frozen-equivalent to `F_c` and are second T(2,·) junctions of the
  two source families, with partner reflection matrices `[[2,-3],[1,-2]]` and `[[-2,3],[-1,2]]`, for every `c`.
* `F_family` : both statements together: for every `c : ℕ` with `c % 3 ≠ 1`, `F_c` is a balanced presentation
  of the trivial group with `D₆ ⊆ Ŝ(F_c)`.

Proof of Theorem F(a) (Round 28, Lemma F0 + dihedral argument), in the quotient `G = F₂ ⧸ ⟨⟨F_c⟩⟩`:
`x⁵ = (x⁻¹y)⁻²` and `y^{2c+1} = (y^{-c}x)⁻²` are central (`central_of_gen`); in `G ⧸ ⟨⟨x⁵, y^{2c+1}⟩⟩` the
dihedral lemma `dihedral_trivial` gives `x = 1`, so `x` lies in the centre of `G`; then `G` is abelian on its
generators and `x³y² = yx² = 1` force `x = y = 1`.

Imports (besides Mathlib) only `Round24/Chirality.lean`; the Round 27 `TwistedSlopes` lemmas used are copied locally.
No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round29.FamilyF

open ACResearch.Round24.Chirality

/-! ### Local copies of Round 27 `TwistedSlopes` (unchanged statements and proofs) -/

def phiZ (b : ℤ) : MulAut F2 :=
  autOf gx ((gx ^ b)⁻¹ * gy) gx (gx ^ b * gy)
    (by simp only [endo_x]) (by simp only [map_mul, map_inv, map_zpow, endo_x, endo_y]; group)
    (by simp only [endo_x]) (by simp only [map_mul, map_zpow, endo_x, endo_y]; group)

theorem phiZ_x (b : ℤ) : phiZ b gx = gx := by
  simp only [phiZ, autOf_apply, endo_x]

theorem phiZ_y (b : ℤ) : phiZ b gy = (gx ^ b)⁻¹ * gy := by
  simp only [phiZ, autOf_apply, endo_y]

def twistAut (θ₀ : MulAut F2) (b : ℤ) : MulAut F2 := θ₀ * phiZ b

theorem phiZ_torus (n : ℕ) (a b : ℤ) (h : (n : ℤ) = a + b) :
    phiZ b (gx ^ n * gy ^ 2) = gx ^ a * gy * (gx ^ b)⁻¹ * gy := by
  have e : gx ^ n = gx ^ a * gx ^ b := by
    rw [← zpow_natCast, h, zpow_add]
  rw [map_mul, map_pow, map_pow, phiZ_x, phiZ_y, e, sq]
  group

theorem twist_torus (θ₀ : MulAut F2) (n : ℕ) (a b : ℤ) (h : (n : ℤ) = a + b) :
    twistAut θ₀ b (gx ^ n * gy ^ 2) =
      (θ₀ gx) ^ a * θ₀ gy * ((θ₀ gx) ^ b)⁻¹ * θ₀ gy := by
  rw [twistAut, MulAut.mul_apply, phiZ_torus n a b h]
  simp only [map_mul, map_inv, map_zpow]

theorem betaN_rel' (n : ℕ) :
    betaN n (gx ^ n * gy ^ 2) = (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹) * (gx ^ n * gy ^ 2)⁻¹ *
      (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹)⁻¹ := by
  simp only [betaN_apply, sq, map_mul, map_pow, endo_x, endo_y]
  group

def twistWord (θ₀ : MulAut F2) (a b : ℤ) : F2 :=
  (θ₀ gx) ^ a * θ₀ gy * ((θ₀ gx) ^ b)⁻¹ * θ₀ gy

theorem twist_hidden_rel (θ₀ : MulAut F2) (n : ℕ) (a b : ℤ) (h : (n : ℤ) = a + b) :
    (twistAut θ₀ b * betaN n * (twistAut θ₀ b)⁻¹) (twistWord θ₀ a b) =
      twistAut θ₀ b (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹) * (twistWord θ₀ a b)⁻¹ *
        (twistAut θ₀ b (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹))⁻¹ := by
  have hw : twistWord θ₀ a b = twistAut θ₀ b (gx ^ n * gy ^ 2) := by
    rw [twist_torus θ₀ n a b h, twistWord]
  rw [hw, MulAut.mul_apply, MulAut.mul_apply, MulAut.inv_apply_self, betaN_rel']
  simp only [map_mul, map_inv]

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

/-! ### The family -/

/-- `x⁴ y x⁻¹ y` (T(2,5)) -/
def relF1 : F2 := gx ^ 4 * gy * gx⁻¹ * gy

/-- `y^{c+1} x y^{-c} x` (T(2, 2c+1)) -/
def relF2 (c : ℤ) : F2 := gy ^ (c + 1) * gx * (gy ^ c)⁻¹ * gx

/-- the normal closure of `F_c` -/
abbrev NF (c : ℤ) : Subgroup F2 := Subgroup.normalClosure ({relF1, relF2 c} : Set F2)

/-! ### The dihedral lemma (Round 28, proof of Theorem F, step 4) -/

/-- core of the dihedral argument: `a² = 1`, `b^{2c+1} = 1`, `(ba)⁵ = 1`, `(ab⁻³)² = 1`, `3 ∤ 2c+1`
force `a = b = 1`. -/
theorem dihedral_core {Q : Type*} [Group Q] (a b : Q) (c : ℤ) (hc : ¬ (3 : ℤ) ∣ 2 * c + 1)
    (ha : a * a = 1) (hbn : b ^ (2 * c + 1) = 1) (h5 : (b * a) ^ 5 = 1)
    (hu : a * b ^ (-3 : ℤ) * (a * b ^ (-3 : ℤ)) = 1) : a = 1 ∧ b = 1 := by
  have ha_inv : a⁻¹ = a := inv_eq_of_mul_eq_one_right ha
  -- a b⁻³ a = b³, hence a b³ a⁻¹ = b⁻³
  have h1 : a * b ^ (-3 : ℤ) * a = b ^ (3 : ℤ) := by
    have e : a * b ^ (-3 : ℤ) * a = (a * b ^ (-3 : ℤ) * (a * b ^ (-3 : ℤ))) * b ^ (3 : ℤ) := by group
    rw [e, hu, one_mul]
  have had : a * b ^ (3 : ℤ) * a⁻¹ = (b ^ (3 : ℤ))⁻¹ := by
    calc a * b ^ (3 : ℤ) * a⁻¹ = a⁻¹ * b ^ (3 : ℤ) * a⁻¹ := by rw [ha_inv]
      _ = (a * b ^ (-3 : ℤ) * a)⁻¹ := by group
      _ = (b ^ (3 : ℤ))⁻¹ := by rw [h1]
  have hadk : ∀ k : ℤ, a * b ^ (3 * k) * a⁻¹ = (b ^ (3 * k))⁻¹ := by
    intro k
    rw [zpow_mul, ← conj_zpow, had, inv_zpow]
  -- Bezout: 3k = 1 + (2c+1) t
  obtain ⟨k, t, hkt⟩ : ∃ k t : ℤ, 3 * k = 1 + (2 * c + 1) * t := by
    have h3 : (2 * c + 1) % 3 = 1 ∨ (2 * c + 1) % 3 = 2 := by omega
    rcases h3 with h | h
    · exact ⟨-((2 * c + 1) / 3), -1, by omega⟩
    · exact ⟨(2 * c + 1) / 3 + 1, 1, by omega⟩
  have hbk : b ^ (3 * k) = b := by
    rw [hkt, zpow_add, zpow_one, zpow_mul, hbn, one_zpow, mul_one]
  -- (ab)² = 1 and (ab)⁵ = 1, so ab = 1
  have hab2 : (a * b) ^ 2 = 1 := by
    rw [sq]
    calc a * b * (a * b) = (a * b ^ (3 * k) * a⁻¹) * (a * a) * b ^ (3 * k) := by rw [hbk]; group
      _ = (b ^ (3 * k))⁻¹ * 1 * b ^ (3 * k) := by rw [hadk, ha]
      _ = 1 := by group
  have hab5 : (a * b) ^ 5 = 1 := by
    have e : a * b = a * (b * a) * a⁻¹ := by group
    rw [e, conj_pow, h5, mul_one, mul_inv_cancel]
  have hab : a * b = 1 := by
    generalize a * b = w at hab2 hab5 ⊢
    have e : w = w ^ 5 * ((w ^ 2) ^ 2)⁻¹ := by group
    rw [e, hab5, hab2]; simp
  have hba : b = a := by
    rw [eq_inv_of_mul_eq_one_right hab, ha_inv]
  have hb2 : b ^ (2 : ℤ) = 1 := by
    rw [show (2 : ℤ) = 1 + 1 by norm_num, zpow_add, zpow_one, hba]
    exact ha
  have hb1 : b = 1 := by
    have e : b = b ^ (2 * c + 1) * ((b ^ (2 : ℤ)) ^ c)⁻¹ := by
      rw [← zpow_mul, zpow_add, zpow_one]
      group
    rw [e, hbn, hb2, one_zpow, inv_one, mul_one]
  exact ⟨by rw [← hba, hb1], hb1⟩

/-- In any group, `x⁵ = (x⁻¹y)² = y^{2c+1} = (y^{-c}x)² = 1` with `3 ∤ 2c+1` forces `x = y = 1`. -/
theorem dihedral_trivial {Q : Type*} [Group Q] (x y : Q) (c : ℤ) (hc : ¬ (3 : ℤ) ∣ 2 * c + 1)
    (h5 : x ^ 5 = 1) (hn : y ^ (2 * c + 1) = 1) (hu : (x⁻¹ * y) ^ 2 = 1)
    (hv : (y ^ (-c) * x) ^ 2 = 1) : x = 1 ∧ y = 1 := by
  -- a = y^{-c} x (an involution), b = y^c; then x = b a and y = b^{-2}
  have hx : x = y ^ c * (y ^ (-c) * x) := by group
  have hy : y = (y ^ c) ^ (-2 : ℤ) := by
    rw [← zpow_mul]
    have e : c * -2 = 1 + -(2 * c + 1) := by ring
    rw [e, zpow_add, zpow_one, zpow_neg, hn, inv_one, mul_one]
  have hbn : (y ^ c) ^ (2 * c + 1) = 1 := by
    rw [← zpow_mul, mul_comm, zpow_mul, hn, one_zpow]
  have ha : (y ^ (-c) * x) * (y ^ (-c) * x) = 1 := by rw [← sq]; exact hv
  generalize y ^ (-c) * x = a at hx ha
  generalize y ^ c = b at hx hy hbn
  have ha_inv : a⁻¹ = a := inv_eq_of_mul_eq_one_right ha
  have h5' : (b * a) ^ 5 = 1 := by rw [← hx]; exact h5
  have hu' : a * b ^ (-3 : ℤ) * (a * b ^ (-3 : ℤ)) = 1 := by
    have e : x⁻¹ * y = a * b ^ (-3 : ℤ) := by
      rw [hx, hy]
      calc (b * a)⁻¹ * b ^ (-2 : ℤ) = a⁻¹ * b ^ (-3 : ℤ) := by group
        _ = a * b ^ (-3 : ℤ) := by rw [ha_inv]
    rw [← e, ← sq]; exact hu
  obtain ⟨ha1, hb1⟩ := dihedral_core a b c hc ha hbn h5' hu'
  exact ⟨by rw [hx, ha1, hb1, one_mul], by rw [hy, hb1, one_zpow]⟩

/-! ### Theorem F(a): triviality for `3 ∤ 2c+1` -/

/-- the quotient group `F₂ ⧸ ⟨⟨F_c⟩⟩` -/
abbrev GF (c : ℤ) := F2 ⧸ NF c

theorem mk_relF1 (c : ℤ) : ((relF1 : F2) : GF c) = 1 :=
  (QuotientGroup.eq_one_iff _).mpr (Subgroup.subset_normalClosure (Set.mem_insert _ _))

theorem mk_relF2 (c : ℤ) : ((relF2 c : F2) : GF c) = 1 :=
  (QuotientGroup.eq_one_iff _).mpr (Subgroup.subset_normalClosure (Set.mem_insert_of_mem _ rfl))

/-- an element of `F₂ ⧸ N` commuting with the images of `x` and `y` is central -/
theorem central_of_gen {N : Subgroup F2} [N.Normal] (z : F2 ⧸ N)
    (hx : Commute z ((gx : F2) : F2 ⧸ N)) (hy : Commute z ((gy : F2) : F2 ⧸ N)) :
    z ∈ Subgroup.center (F2 ⧸ N) := by
  rw [Subgroup.mem_center_iff]
  intro g
  induction g using QuotientGroup.induction_on with
  | H u =>
    have : Commute z ((u : F2) : F2 ⧸ N) := by
      induction u using FreeGroup.induction_on with
      | one => exact Commute.one_right _
      | of i =>
        rcases Fin.exists_fin_two.mp ⟨i, rfl⟩ with h | h
        · subst h; exact hx
        · subst h; exact hy
      | inv_of i hi =>
        rw [QuotientGroup.mk_inv]
        exact hi.inv_right
      | mul u v hu hv =>
        rw [QuotientGroup.mk_mul]
        exact hu.mul_right hv
    exact this.eq.symm

/-- **Theorem F(a)**: for `3 ∤ 2c+1`, `⟨⟨x⁴yx⁻¹y, y^{c+1}xy^{-c}x⟩⟩ = F₂`. -/
theorem F_trivial (c : ℤ) (hc : ¬ (3 : ℤ) ∣ 2 * c + 1) : NF c = ⊤ := by
  set X : GF c := ((gx : F2) : GF c) with hX
  set Y : GF c := ((gy : F2) : GF c) with hY
  have h1 : X ^ 4 * Y * X⁻¹ * Y = 1 := by
    have := mk_relF1 c
    simpa only [relF1, QuotientGroup.mk_mul, QuotientGroup.mk_pow, QuotientGroup.mk_inv] using this
  have h2 : Y ^ (c + 1) * X * (Y ^ c)⁻¹ * X = 1 := by
    have := mk_relF2 c
    simpa only [relF2, QuotientGroup.mk_mul, QuotientGroup.mk_zpow, QuotientGroup.mk_inv] using this
  -- u = X⁻¹Y, v = Y^{-c}X:  X⁵ u² = 1 and Y^{2c+1} v² = 1
  have hu : X ^ 5 * (X⁻¹ * Y) ^ 2 = 1 := by
    rw [← h1, sq]; group
  have hv : Y ^ (2 * c + 1) * (Y ^ (-c) * X) ^ 2 = 1 := by
    rw [← h2, sq]; group
  -- X⁵ and Y^{2c+1} are central
  have z1 : X ^ 5 ∈ Subgroup.center (GF c) := by
    have e : X ^ 5 = ((X⁻¹ * Y) ^ 2)⁻¹ := eq_inv_of_mul_eq_one_left hu
    have cu : Commute (X ^ 5) (X⁻¹ * Y) := by rw [e]; exact ((Commute.refl _).pow_left 2).inv_left
    have cx : Commute (X ^ 5) X := (Commute.refl X).pow_left 5
    have cy : Commute (X ^ 5) Y := by
      have : Y = X * (X⁻¹ * Y) := by group
      rw [this]; exact cx.mul_right cu
    exact central_of_gen _ cx cy
  have z2 : Y ^ (2 * c + 1) ∈ Subgroup.center (GF c) := by
    have e : Y ^ (2 * c + 1) = ((Y ^ (-c) * X) ^ 2)⁻¹ := eq_inv_of_mul_eq_one_left hv
    have cv : Commute (Y ^ (2 * c + 1)) (Y ^ (-c) * X) := by
      rw [e]; exact ((Commute.refl _).pow_left 2).inv_left
    have cy : Commute (Y ^ (2 * c + 1)) Y := (Commute.refl Y).zpow_left _
    have cx : Commute (Y ^ (2 * c + 1)) X := by
      have : X = Y ^ c * (Y ^ (-c) * X) := by
        rw [← mul_assoc, ← zpow_add, add_neg_cancel, zpow_zero, one_mul]
      rw [this]; exact (cy.zpow_right c).mul_right cv
    exact central_of_gen _ cx cy
  -- the quotient by ⟨⟨X⁵, Y^{2c+1}⟩⟩ is trivial (dihedral lemma), so X is central
  set H : Subgroup (GF c) := Subgroup.normalClosure ({X ^ 5, Y ^ (2 * c + 1)} : Set (GF c)) with hH
  have hHc : H ≤ Subgroup.center (GF c) := by
    apply Subgroup.normalClosure_le_normal
    intro z hz
    rcases hz with rfl | hz
    · exact z1
    · rw [Set.mem_singleton_iff] at hz; rw [hz]; exact z2
  have m5 : ((X ^ 5 : GF c) : GF c ⧸ H) = 1 :=
    (QuotientGroup.eq_one_iff _).mpr (Subgroup.subset_normalClosure (Set.mem_insert _ _))
  have mn : ((Y ^ (2 * c + 1) : GF c) : GF c ⧸ H) = 1 :=
    (QuotientGroup.eq_one_iff _).mpr (Subgroup.subset_normalClosure (Set.mem_insert_of_mem _ rfl))
  have hd := dihedral_trivial ((X : GF c) : GF c ⧸ H) ((Y : GF c) : GF c ⧸ H) c hc
    (by rw [← QuotientGroup.mk_pow]; exact m5)
    (by rw [← QuotientGroup.mk_zpow]; exact mn)
    (by
      have e : (X⁻¹ * Y) ^ 2 = (X ^ 5)⁻¹ := eq_inv_of_mul_eq_one_right hu
      have : (((X⁻¹ * Y) ^ 2 : GF c) : GF c ⧸ H) = 1 := by
        rw [e, QuotientGroup.mk_inv, m5, inv_one]
      simpa only [QuotientGroup.mk_pow, QuotientGroup.mk_mul, QuotientGroup.mk_inv] using this)
    (by
      have e : (Y ^ (-c) * X) ^ 2 = (Y ^ (2 * c + 1))⁻¹ := eq_inv_of_mul_eq_one_right hv
      have : (((Y ^ (-c) * X) ^ 2 : GF c) : GF c ⧸ H) = 1 := by
        rw [e, QuotientGroup.mk_inv, mn, inv_one]
      simpa only [QuotientGroup.mk_pow, QuotientGroup.mk_mul, QuotientGroup.mk_zpow] using this)
  have hXH : X ∈ H := (QuotientGroup.eq_one_iff X).mp hd.1
  have hXc : X ∈ Subgroup.center (GF c) := hHc hXH
  have cXY : Commute X Y := (Subgroup.mem_center_iff.mp hXc Y).symm
  -- abelian: X³Y² = 1 and Y X² = 1, hence X = Y = 1
  have a1 : X ^ 3 * Y ^ 2 = 1 := by
    rw [← h1]
    have e : Y * X⁻¹ = X⁻¹ * Y := (cXY.inv_left).eq.symm
    calc X ^ 3 * Y ^ 2 = X ^ 4 * (X⁻¹ * Y) * Y := by rw [sq]; group
      _ = X ^ 4 * (Y * X⁻¹) * Y := by rw [e]
      _ = X ^ 4 * Y * X⁻¹ * Y := by group
  have a2 : Y * X ^ 2 = 1 := by
    rw [← h2]
    have e : X * (Y ^ c)⁻¹ = (Y ^ c)⁻¹ * X := ((cXY.zpow_right c).inv_right).eq
    calc Y * X ^ 2 = Y ^ (c + 1) * (Y ^ c)⁻¹ * X * X := by rw [sq, zpow_add, zpow_one]; group
      _ = Y ^ (c + 1) * (X * (Y ^ c)⁻¹) * X := by rw [e]; group
      _ = Y ^ (c + 1) * X * (Y ^ c)⁻¹ * X := by group
  have hYX : Y = (X ^ 2)⁻¹ := eq_inv_of_mul_eq_one_left a2
  have hX1 : X = 1 := by
    rw [hYX] at a1
    have e : X ^ 3 * ((X ^ 2)⁻¹) ^ 2 = X⁻¹ := by group
    rw [e] at a1
    exact inv_eq_one.mp a1
  have hY1 : Y = 1 := by rw [hYX, hX1]; simp
  -- every element of the quotient is trivial
  have hall : ∀ g : F2, ((g : F2) : GF c) = 1 := by
    intro g
    induction g using FreeGroup.induction_on with
    | one => rfl
    | of i =>
      rcases Fin.exists_fin_two.mp ⟨i, rfl⟩ with h | h
      · subst h; exact hX1
      · subst h; exact hY1
    | inv_of i hi => rw [QuotientGroup.mk_inv, hi, inv_one]
    | mul u v hu hv => rw [QuotientGroup.mk_mul, hu, hv, one_mul]
  rw [eq_top_iff]
  intro g _
  rw [← QuotientGroup.eq_one_iff]
  exact hall g

/-- Theorem F(a), quotient form: `F₂ ⧸ ⟨⟨F_c⟩⟩` is trivial when `3 ∤ 2c+1`. -/
theorem F_quotient_trivial (c : ℤ) (hc : ¬ (3 : ℤ) ∣ 2 * c + 1) (q : GF c) : q = 1 := by
  induction q using QuotientGroup.induction_on with
  | H u =>
    rw [QuotientGroup.eq_one_iff, F_trivial c hc]
    exact Subgroup.mem_top u

/-- for natural `c`: `3 ∤ 2c+1 ↔ c % 3 ≠ 1` -/
theorem not_dvd_of_mod (c : ℕ) (hc : c % 3 ≠ 1) : ¬ (3 : ℤ) ∣ 2 * (c : ℤ) + 1 := by
  omega

/-! ### Theorem F(b): `3 ∣ 2c+1` gives a nontrivial group (a homomorphism onto a subgroup of `S₅`) -/

/-- the 5-cycle `i ↦ i + 1` -/
def pX : Equiv.Perm (Fin 5) := Equiv.swap 0 4 * Equiv.swap 0 3 * Equiv.swap 0 2 * Equiv.swap 0 1
/-- the 3-cycle `(1 2 4)` -/
def pY : Equiv.Perm (Fin 5) := Equiv.swap 1 4 * Equiv.swap 1 2

theorem pY3 : pY ^ 3 = 1 := by decide
theorem pX1 : pX ≠ 1 := by decide
theorem pRel1 : pX ^ 4 * pY * pX⁻¹ * pY = 1 := by decide
theorem pRel2 : pY ^ 2 * pX * pY⁻¹ * pX = 1 := by decide

/-- `x ↦ (0 1 2 3 4)`, `y ↦ (1 2 4)` -/
def phi5 : F2 →* Equiv.Perm (Fin 5) := FreeGroup.lift (fun i => if i = 0 then pX else pY)

theorem phi5_x : phi5 gx = pX := by simp [phi5, gx]
theorem phi5_y : phi5 gy = pY := by simp [phi5, gy]

/-- **Theorem F(b) (nontriviality)**: for `3 ∣ 2c+1` the normal closure of `F_c` is proper. -/
theorem F_nontrivial (c : ℤ) (hc : (3 : ℤ) ∣ 2 * c + 1) : NF c ≠ ⊤ := by
  obtain ⟨j, hj⟩ : ∃ j : ℤ, c = 3 * j + 1 := ⟨c / 3, by omega⟩
  have hY3 : ∀ e : ℤ, pY ^ (3 * j + e) = pY ^ e := by
    intro e
    rw [zpow_add, zpow_mul, show ((3 : ℤ)) = ((3 : ℕ) : ℤ) by rfl, zpow_natCast, pY3, one_zpow, one_mul]
  have k1 : relF1 ∈ phi5.ker := by
    rw [MonoidHom.mem_ker]
    simp only [relF1, map_mul, map_pow, map_inv, phi5_x, phi5_y]
    exact pRel1
  have k2 : relF2 c ∈ phi5.ker := by
    rw [MonoidHom.mem_ker]
    simp only [relF2, map_mul, map_zpow, map_inv, phi5_x, phi5_y]
    rw [hj, show 3 * j + 1 + 1 = 3 * j + 2 by ring, hY3 2, hY3 1, zpow_one,
      show ((2 : ℤ)) = ((2 : ℕ) : ℤ) by rfl, zpow_natCast]
    exact pRel2
  have hle : NF c ≤ phi5.ker := by
    apply Subgroup.normalClosure_le_normal
    intro z hz
    rcases hz with rfl | hz
    · exact k1
    · rw [Set.mem_singleton_iff] at hz; rw [hz]; exact k2
  intro htop
  have : gx ∈ phi5.ker := hle (htop ▸ Subgroup.mem_top gx)
  rw [MonoidHom.mem_ker, phi5_x] at this
  exact pX1 this

/-- **Theorem F (iff)**: `⟨⟨F_c⟩⟩ = F₂ ↔ 3 ∤ 2c+1` (for natural `c`: `c % 3 ≠ 1`). -/
theorem F_iff (c : ℤ) : NF c = ⊤ ↔ ¬ (3 : ℤ) ∣ 2 * c + 1 :=
  ⟨fun h hc => F_nontrivial c hc h, F_trivial c⟩

/-! ### Uniform `D₆ ⊆ Ŝ(F_c)` -/

/-- `x ↔ y` -/
def swapAut : MulAut F2 := autOf gy gx gy gx (by decide) (by decide) (by decide) (by decide)

theorem matOf_swap : matOf swapAut = (0, 1, 1, 0) := by decide
theorem matOf_swap_inv : matOf swapAut⁻¹ = (0, 1, 1, 0) := by decide
theorem matOf_one' : matOf (1 : MulAut F2) = (1, 0, 0, 1) := matOf_one
theorem matOf_one_inv : matOf (1 : MulAut F2)⁻¹ = (1, 0, 0, 1) := by rw [inv_one]; exact matOf_one

theorem relF1_twist : twistWord 1 4 1 = relF1 := by
  simp only [twistWord, MulAut.one_apply, relF1, zpow_one]
  rw [show ((4 : ℤ)) = ((4 : ℕ) : ℤ) by rfl, zpow_natCast]

theorem relF2_twist (c : ℕ) : twistWord swapAut ((c : ℤ) + 1) c = relF2 c := by
  simp only [twistWord, swapAut, autOf_apply, endo_x, endo_y, relF2]

/-- hidden reflection of `relF1` (the same for every `c`) -/
def rhoA : MulAut F2 := twistAut 1 1 * betaN 5 * (twistAut 1 1)⁻¹

/-- hidden reflection of `relF2 c` -/
def rhoB (c : ℕ) : MulAut F2 := twistAut swapAut c * betaN (2 * c + 1) * (twistAut swapAut c)⁻¹

theorem rhoA_mem (c : ℕ) : rhoA ∈ stab (relF1, relF2 c) := by
  rw [stab_eq_of_equiv (swap_equiv relF1 (relF2 c))]
  have h := twist_hidden_mem_stab 1 5 4 1 (by norm_num) (relF2 c)
  rw [relF1_twist] at h
  exact h

theorem rhoB_mem (c : ℕ) : rhoB c ∈ stab (relF1, relF2 c) := by
  have h := twist_hidden_mem_stab swapAut (2 * c + 1) ((c : ℤ) + 1) c (by push_cast; ring) relF1
  rw [relF2_twist] at h
  exact h

theorem matOf_rhoA : matOf rhoA = (1, -3, 0, -1) := by
  rw [rhoA, matOf_twist_hidden 1 5 4 1 (by norm_num), matOf_one', matOf_one_inv]
  decide

theorem matOf_rhoB (c : ℕ) : matOf (rhoB c) = M1 := by
  rw [rhoB, matOf_twist_hidden swapAut (2 * c + 1) ((c : ℤ) + 1) c (by push_cast; ring)]
  rw [show (c : ℤ) - ((c : ℤ) + 1) = -1 by ring, matOf_swap, matOf_swap_inv]
  decide

def selF (c : ℕ) : ℕ → MulAut F2
  | 0 => rhoA
  | _ => rhoB c

/-- **uniform D₆**: for every `c : ℕ`, `D₆ ⊆ Ŝ(F_c)` -/
theorem D6_le_mu_stab_F (c : ℕ) : ∀ m ∈ D6, ∃ σ ∈ stab (relF1, relF2 c), matOf σ = m := by
  refine le_mu_of_words (selF c) selmC4 ?_ ?_ D6 wordsD6 (by decide)
  · intro n
    match n with
    | 0 => exact rhoA_mem c
    | _ + 1 => exact rhoB_mem c
  · intro n
    match n with
    | 0 => exact matOf_rhoA
    | _ + 1 => exact matOf_rhoB c

/-! ### The second junctions of the two source families (existence half of report Theorem 3.3)

`β_n` induces the identity on `⟨x, y | xⁿ y²⟩` (Round 24 `betaN_frozen`, `hidden_frozen`), so the hidden
reflection `ρ_A` of `r_A` moves `r_B` only modulo `⟨⟨r_A⟩⟩`: the state `(r_A, ρ_A(r_B))` is one frozen move
from `F_c` and is a second T(2,2c+1) junction of the A-family, with partner reflection `ρ_A ρ_B ρ_A⁻¹`
(matrix `R_A R_B R_A = [[2,-3],[1,-2]]`).  Symmetrically `(ρ_B(r_A), r_B)` is a second T(2,5) junction of the
B-family with partner reflection matrix `R_B R_A R_B = [[-2,3],[-1,2]]`.  These are exactly the four partner
reflections found by the exact Round 28 enumeration (report §3.3) for every computed `c`. -/

theorem twA : twistAut 1 1 (gx ^ 5 * gy ^ 2) = relF1 := by
  rw [twist_torus 1 5 4 1 (by norm_num)]; exact relF1_twist

theorem twB (c : ℕ) : twistAut swapAut c (gx ^ (2 * c + 1) * gy ^ 2) = relF2 c := by
  rw [twist_torus swapAut (2 * c + 1) ((c : ℤ) + 1) c (by push_cast; ring)]; exact relF2_twist c

/-- `ρ_A(r_B) ≡ r_B` modulo `⟨⟨r_A⟩⟩`: `(r_A, ρ_A(r_B))` lies in the frozen family of `F_c` along `r_A` -/
theorem rhoA_frozen (c : ℕ) :
    (relF2 c)⁻¹ * rhoA (relF2 c) ∈ Subgroup.normalClosure ({relF1} : Set F2) :=
  hidden_frozen (twistAut 1 1) 5 relF1 1 (relF2 c) (Or.inl (by rw [twA]; group))

/-- `ρ_B(r_A) ≡ r_A` modulo `⟨⟨r_B⟩⟩` -/
theorem rhoB_frozen (c : ℕ) :
    relF1⁻¹ * rhoB c relF1 ∈ Subgroup.normalClosure ({relF2 c} : Set F2) :=
  hidden_frozen (twistAut swapAut c) (2 * c + 1) (relF2 c) 1 relF1 (Or.inl (by rw [twB]; group))

/-- the second junctions: the partner relators are T(2,·) words, their hidden reflections lie in
`stab F_c`, with matrices `R_A R_B R_A` and `R_B R_A R_B` (both in `D₆`), for every `c`. -/
theorem second_junctions (c : ℕ) :
    rhoA (relF2 c) = (rhoA * twistAut swapAut c) (gx ^ (2 * c + 1) * gy ^ 2) ∧
    rhoB c relF1 = (rhoB c * twistAut 1 1) (gx ^ 5 * gy ^ 2) ∧
    rhoA * rhoB c * rhoA⁻¹ ∈ stab (relF1, relF2 c) ∧
    rhoB c * rhoA * (rhoB c)⁻¹ ∈ stab (relF1, relF2 c) ∧
    matOf (rhoA * rhoB c * rhoA) = (2, -3, 1, -2) ∧
    matOf (rhoB c * rhoA * rhoB c) = (-2, 3, -1, 2) := by
  refine ⟨by rw [MulAut.mul_apply, twB], by rw [MulAut.mul_apply, twA], ?_, ?_, ?_, ?_⟩
  · exact Subgroup.mul_mem _ (Subgroup.mul_mem _ (rhoA_mem c) (rhoB_mem c)) (Subgroup.inv_mem _ (rhoA_mem c))
  · exact Subgroup.mul_mem _ (Subgroup.mul_mem _ (rhoB_mem c) (rhoA_mem c)) (Subgroup.inv_mem _ (rhoB_mem c))
  · rw [matOf_mul, matOf_mul, matOf_rhoA, matOf_rhoB]; decide
  · rw [matOf_mul, matOf_mul, matOf_rhoA, matOf_rhoB]; decide

/-- **the infinite D₆ family**: for every `c : ℕ` with `c % 3 ≠ 1`, `F_c` presents the trivial group and
`D₆ ⊆ Ŝ(F_c)` (so `Ŝ(F_c)` is `D₆` or infinite, by maximality of `D₆`, classical). -/
theorem F_family (c : ℕ) (hc : c % 3 ≠ 1) :
    NF c = ⊤ ∧ ∀ m ∈ D6, ∃ σ ∈ stab (relF1, relF2 c), matOf σ = m :=
  ⟨F_trivial c (not_dvd_of_mod c hc), D6_le_mu_stab_F c⟩

end ACResearch.Round29.FamilyF

#print axioms ACResearch.Round29.FamilyF.F_trivial
#print axioms ACResearch.Round29.FamilyF.F_quotient_trivial
#print axioms ACResearch.Round29.FamilyF.F_nontrivial
#print axioms ACResearch.Round29.FamilyF.F_iff
#print axioms ACResearch.Round29.FamilyF.D6_le_mu_stab_F
#print axioms ACResearch.Round29.FamilyF.F_family
#print axioms ACResearch.Round29.FamilyF.rhoA_frozen
#print axioms ACResearch.Round29.FamilyF.rhoB_frozen
#print axioms ACResearch.Round29.FamilyF.second_junctions
