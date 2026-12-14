import ACResearch.Round24.Chirality
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Group
import Mathlib.Tactic.Ring

set_option maxRecDepth 20000

/-!
# Round 34, track `e562`: the family `E(n) = (xⁿ y x^{1-n} y, W)` containing E562, in Lean

Report: `research/round-34-e562.md` §1–2.

`W = x y x⁻¹ y⁻³ x⁻¹ y⁻³ x⁻¹ y x y³` (`relW`, the word `xyXYYYXYYYXyxyyy`, a T(2,5) relator) is fixed, and
`relE k = x^{k+1} y x^{-k} y` (a T(2,2k+1) relator) varies; `E(n)` with `n = k+1`.  E562 is `k = 3`:
`(xxxxyXXXy, xyXYYYXYYYXyxyyy)`, the Aut-canonical form of Round 32's `(x⁴YX³Y, xyXy³XyxY³xY³)`.

* `rhoE_mem`, `matOf_rhoE` : the hidden reflection of `relE k` lies in `stab (relE k, relW)`, matrix `(1,-1,0,-1)`
  for every `k` (Round 27 `twist_hidden_mem_stab`, local copy below).
* `rhoW_mem`, `matOf_rhoW` : the hidden reflection of `relW` (explicit frame `thetaW`, data from
  `experiments/round34_e562_leangen.py`) lies in `stab (r, relW)` for every `r`, matrix `(-2,1,-3,2)`.
* `iota_mem` : `ι : x ↦ x⁻¹, y ↦ y⁻¹` lies in `stab (relE k, relW)` (matrix `-I`).
* `DE_le_mu_stab` : **uniform order-12 group**: for every `k : ℕ`, every matrix of the 12-element list `DE`
  (`= ⟨(1,-1,0,-1), (-2,1,-3,2), -I⟩`, the reference group of the report) is `μ` of an element of
  `stab (relE k, relW)`.  The product of the two reflections has trace `-1` (`trace_rhoE_rhoW`).
* `rhoE_frozen`, `rhoW_frozen`, `second_junctions` : `(relE k, ρ_E(W))` and `(ρ_W(relE k), W)` are one frozen move
  from `E(n)` (second T(2,·) junctions of the two source families), with partner reflection matrices
  `(1,0,3,-1)` (both), in `DE`, for every `k`.
* `E562_DE` : the instance `k = 3`.

* `E_nontrivial` : if `k % 5 = 2` (i.e. `5 ∣ 2n-1`) then `⟨⟨E(n)⟩⟩ ≠ F₂`: an explicit homomorphism to `A₆`
  (`x ↦ (1 4 2 5 3)`, `y ↦ (0 2 4 5 1)`) kills both relators (`qX⁵ = 1` reduces `relE k` to `relE 2`).
  Instances `E3_nontrivial`, `E8_nontrivial`.

Triviality of the group of `E(n)` for `5 ∤ 2n-1` is NOT formalised (computed by coset enumeration of the central
quotient `P_n` for every such n ≤ 24, report §7; conjectured for all such n).  No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round34.E562Family

open ACResearch.Round24.Chirality

/-! ### Local copies of Round 27 `TwistedSlopes` (as in `Round29/FamilyF.lean`, unchanged statements/proofs) -/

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

/-- `x^{k+1} y x^{-k} y` (T(2, 2k+1)); `E(n)` has `n = k + 1` -/
def relE (k : ℕ) : F2 := gx ^ ((k : ℤ) + 1) * gy * (gx ^ (k : ℤ))⁻¹ * gy

/-- `W = xyXYYYXYYYXyxyyy` (T(2,5)), the fixed relator -/
def relW : F2 := gx * gy * gx⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gx⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gx⁻¹ * gy * gx * gy * gy * gy

theorem matOf_one' : matOf (1 : MulAut F2) = (1, 0, 0, 1) := matOf_one
theorem matOf_one_inv : matOf (1 : MulAut F2)⁻¹ = (1, 0, 0, 1) := by rw [inv_one]; exact matOf_one

theorem relE_twist (k : ℕ) : twistWord 1 ((k : ℤ) + 1) k = relE k := by
  simp only [twistWord, MulAut.one_apply, relE]

/-- hidden reflection of `relE k` -/
def rhoE (k : ℕ) : MulAut F2 := twistAut 1 k * betaN (2 * k + 1) * (twistAut 1 k)⁻¹

theorem rhoE_mem (k : ℕ) : rhoE k ∈ stab (relE k, relW) := by
  rw [stab_eq_of_equiv (swap_equiv (relE k) relW)]
  have h := twist_hidden_mem_stab 1 (2 * k + 1) ((k : ℤ) + 1) k (by push_cast; ring) relW
  rw [relE_twist] at h
  exact h

theorem matOf_rhoE (k : ℕ) : matOf (rhoE k) = (1, -1, 0, -1) := by
  rw [rhoE, matOf_twist_hidden 1 (2 * k + 1) ((k : ℤ) + 1) k (by push_cast; ring), matOf_one',
    matOf_one_inv, show (k : ℤ) - ((k : ℤ) + 1) = -1 by ring]
  decide

/-- frame of `relW`: `thetaW (x⁵ y²) = k W⁻¹ k⁻¹` with `k = y x y³` (data: `experiments/round34_e562_leangen.py`) -/
def thetaW : MulAut F2 :=
  autOf (gx * gy * gy * gy) (gy⁻¹ * gy⁻¹ * gy⁻¹ * gx⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gx⁻¹ * gy⁻¹)
    (gx * gx * gx * gy * gx * gx * gy * gx * gx * gy) (gy⁻¹ * gx⁻¹ * gx⁻¹)
    (by decide) (by decide) (by decide) (by decide)

/-- hidden reflection of `relW` -/
def rhoW : MulAut F2 := thetaW * betaN 5 * thetaW⁻¹

theorem thetaW_rel : thetaW (gx ^ 5 * gy ^ 2) =
    (gy * gx * gy * gy * gy) * relW⁻¹ * (gy * gx * gy * gy * gy)⁻¹ := by decide

theorem rhoW_rel : rhoW relW =
    (gx * gy * gy * gy * gy * gx * gy * gy * gy) * relW⁻¹ * (gx * gy * gy * gy * gy * gx * gy * gy * gy)⁻¹ := by
  decide

theorem rhoW_mem (r : F2) : rhoW ∈ stab (r, relW) :=
  hidden_mem_stab₂ thetaW 5 relW (gy * gx * gy * gy * gy) (gx * gy * gy * gy * gy * gx * gy * gy * gy) r
    (Or.inr thetaW_rel) (Or.inr rhoW_rel)

theorem matOf_rhoW : matOf rhoW = (-2, 1, -3, 2) := by decide

theorem iota_relE (k : ℕ) : iotaAut (relE k) =
    gx ^ (-((k : ℤ) + 1)) * (relE k)⁻¹ * (gx ^ (-((k : ℤ) + 1)))⁻¹ := by
  simp only [iotaAut, autOf_apply, relE, map_mul, map_zpow, map_inv, endo_x, endo_y]
  group

theorem iota_relW : iotaAut relW = (gy * gy * gy) * relW⁻¹ * (gy * gy * gy)⁻¹ := by decide

theorem iota_mem (k : ℕ) : iotaAut ∈ stab (relE k, relW) :=
  mem_stab_of_inv_both iotaAut _ _ (iota_relE k) iota_relW

theorem matOf_iota : matOf iotaAut = (-1, 0, 0, -1) := by decide

/-- the reflections' product has trace `-1` (order 3), so the group is a `D₆` (order 12 with `-I`) -/
theorem trace_rhoE_rhoW (k : ℕ) :
    (mm (matOf (rhoE k)) (matOf rhoW)).1 + (mm (matOf (rhoE k)) (matOf rhoW)).2.2.2 = -1 := by
  rw [matOf_rhoE, matOf_rhoW]; decide

/-- the reference group of the report (12 matrices, closed under products: `DE_closed`) -/
def DE : List M2Z :=
  [(-2, 1, -3, 1), (-2, 1, -3, 2), (-1, 0, -3, 1), (-1, 0, 0, -1), (-1, 1, -3, 2), (-1, 1, 0, 1),
   (1, -1, 0, -1), (1, -1, 3, -2), (1, 0, 0, 1), (1, 0, 3, -1), (2, -1, 3, -2), (2, -1, 3, -1)]

theorem DE_closed : ∀ p ∈ DE, ∀ q ∈ DE, mm p q ∈ DE := by decide

def selE (k : ℕ) : ℕ → MulAut F2
  | 0 => rhoE k
  | 1 => rhoW
  | _ => iotaAut

def selmE : ℕ → M2Z
  | 0 => (1, -1, 0, -1)
  | 1 => (-2, 1, -3, 2)
  | _ => (-1, 0, 0, -1)

/-- words in `ρ_E` (0), `ρ_W` (1), `ι` (2) realising the matrices of `DE`, in the order of the list -/
def wordsDE : List (List ℕ) :=
  [[1, 0], [1], [0, 1, 0, 2], [2], [0, 1, 2], [0, 2], [0], [0, 1], [], [0, 1, 0], [1, 2], [1, 0, 2]]

/-- **uniform order-12 group**: for every `k : ℕ`, `DE ⊆ Ŝ(E(k+1))` -/
theorem DE_le_mu_stab (k : ℕ) : ∀ m ∈ DE, ∃ σ ∈ stab (relE k, relW), matOf σ = m := by
  refine le_mu_of_words (selE k) selmE ?_ ?_ DE wordsDE (by decide)
  · intro n
    match n with
    | 0 => exact rhoE_mem k
    | 1 => exact rhoW_mem _
    | _ + 2 => exact iota_mem k
  · intro n
    match n with
    | 0 => exact matOf_rhoE k
    | 1 => exact matOf_rhoW
    | _ + 2 => exact matOf_iota

/-! ### Second junctions (existence half of the report's structure statement) -/

theorem twE (k : ℕ) : twistAut 1 k (gx ^ (2 * k + 1) * gy ^ 2) = relE k := by
  rw [twist_torus 1 (2 * k + 1) ((k : ℤ) + 1) k (by push_cast; ring)]; exact relE_twist k

/-- `ρ_E(W) ≡ W` modulo `⟨⟨relE k⟩⟩`: `(relE k, ρ_E(W))` is in the frozen family of `E(k+1)` along `relE k` -/
theorem rhoE_frozen (k : ℕ) :
    relW⁻¹ * rhoE k relW ∈ Subgroup.normalClosure ({relE k} : Set F2) :=
  hidden_frozen (twistAut 1 k) (2 * k + 1) (relE k) 1 relW (Or.inl (by rw [twE]; group))

/-- `ρ_W(relE k) ≡ relE k` modulo `⟨⟨W⟩⟩` -/
theorem rhoW_frozen (k : ℕ) :
    (relE k)⁻¹ * rhoW (relE k) ∈ Subgroup.normalClosure ({relW} : Set F2) :=
  hidden_frozen thetaW 5 relW (gy * gx * gy * gy * gy) (relE k) (Or.inr thetaW_rel)

/-- the second junctions: partner relators are T(2,·) words with hidden reflections in `stab E(k+1)`, matrices
`R_E R_W R_E = R_W R_E R_W = (1,0,3,-1)` in `DE`, for every `k` -/
theorem second_junctions (k : ℕ) :
    (rhoE k * thetaW) (gx ^ 5 * gy ^ 2) =
      rhoE k (gy * gx * gy * gy * gy) * (rhoE k relW)⁻¹ * (rhoE k (gy * gx * gy * gy * gy))⁻¹ ∧
    rhoW (relE k) = (rhoW * twistAut 1 k) (gx ^ (2 * k + 1) * gy ^ 2) ∧
    rhoE k * rhoW * (rhoE k)⁻¹ ∈ stab (relE k, relW) ∧
    rhoW * rhoE k * rhoW⁻¹ ∈ stab (relE k, relW) ∧
    matOf (rhoE k * rhoW * rhoE k) = (1, 0, 3, -1) ∧
    matOf (rhoW * rhoE k * rhoW) = (1, 0, 3, -1) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [MulAut.mul_apply, thetaW_rel]; simp only [map_mul, map_inv]
  · rw [MulAut.mul_apply, twE]
  · exact Subgroup.mul_mem _ (Subgroup.mul_mem _ (rhoE_mem k) (rhoW_mem _)) (Subgroup.inv_mem _ (rhoE_mem k))
  · exact Subgroup.mul_mem _ (Subgroup.mul_mem _ (rhoW_mem _) (rhoE_mem k)) (Subgroup.inv_mem _ (rhoW_mem _))
  · rw [matOf_mul, matOf_mul, matOf_rhoE, matOf_rhoW]; decide
  · rw [matOf_mul, matOf_mul, matOf_rhoE, matOf_rhoW]; decide

/-- E562 `= (x⁴ y x⁻³ y, W)` is `k = 3` -/
theorem E562_words : relE 3 = gx ^ 4 * gy * gx⁻¹ ^ 3 * gy := by
  simp only [relE]; group

theorem E562_DE : ∀ m ∈ DE, ∃ σ ∈ stab (relE 3, relW), matOf σ = m := DE_le_mu_stab 3


/-! ### `5 ∣ 2n-1` gives a non-trivial group (a homomorphism onto a subgroup of `A₆`) -/

/-- the normal closure of `E(n)`, `n = k+1` -/
abbrev NE (k : ℕ) : Subgroup F2 := Subgroup.normalClosure ({relE k, relW} : Set F2)

/-- the 5-cycle `(1 4 2 5 3)` -/
def qX : Equiv.Perm (Fin 6) := Equiv.swap 1 3 * Equiv.swap 1 5 * Equiv.swap 1 2 * Equiv.swap 1 4
/-- the 5-cycle `(0 2 4 5 1)` -/
def qY : Equiv.Perm (Fin 6) := Equiv.swap 0 1 * Equiv.swap 0 5 * Equiv.swap 0 4 * Equiv.swap 0 2

theorem qX5 : qX ^ 5 = 1 := by decide
theorem qX1 : qX ≠ 1 := by decide
theorem qRel3 : qX ^ 3 * qY * (qX ^ 2)⁻¹ * qY = 1 := by decide
theorem qRelW : qX * qY * qX⁻¹ * qY⁻¹ * qY⁻¹ * qY⁻¹ * qX⁻¹ * qY⁻¹ * qY⁻¹ * qY⁻¹ * qX⁻¹ * qY * qX * qY * qY * qY = 1 := by
  decide

/-- `x ↦ (1 4 2 5 3)`, `y ↦ (0 2 4 5 1)` -/
def psi6 : F2 →* Equiv.Perm (Fin 6) := FreeGroup.lift (fun i => if i = 0 then qX else qY)

theorem psi6_x : psi6 gx = qX := by simp [psi6, gx]
theorem psi6_y : psi6 gy = qY := by simp [psi6, gy]

/-- **non-triviality for `n ≡ 3 (mod 5)`**: if `k % 5 = 2` (i.e. `5 ∣ 2n-1`, `n = k+1`), the normal closure
of `E(n)` is proper, i.e. `F₂ ⧸ ⟨⟨E(n)⟩⟩ ≠ 1` (it maps onto the subgroup `⟨qX, qY⟩` of `A₆`). -/
theorem E_nontrivial (k : ℕ) (hk : k % 5 = 2) : NE k ≠ ⊤ := by
  obtain ⟨j, hj⟩ : ∃ j : ℕ, k = 5 * j + 2 := ⟨k / 5, by omega⟩
  have hX5 : ∀ e : ℤ, qX ^ (5 * (j : ℤ) + e) = qX ^ e := by
    intro e
    have h5 : qX ^ (5 : ℤ) = 1 := by
      rw [show ((5 : ℤ)) = ((5 : ℕ) : ℤ) by rfl, zpow_natCast]; exact qX5
    rw [zpow_add, zpow_mul, h5, one_zpow, one_mul]
  have k1 : relE k ∈ psi6.ker := by
    rw [MonoidHom.mem_ker]
    simp only [relE, map_mul, map_zpow, map_inv, psi6_x, psi6_y]
    rw [hj, show (((5 * j + 2 : ℕ) : ℤ) + 1) = 5 * (j : ℤ) + 3 by push_cast; ring,
      show (((5 * j + 2 : ℕ) : ℤ)) = 5 * (j : ℤ) + 2 by push_cast; ring, hX5 3, hX5 2,
      show ((3 : ℤ)) = ((3 : ℕ) : ℤ) by rfl, show ((2 : ℤ)) = ((2 : ℕ) : ℤ) by rfl, zpow_natCast, zpow_natCast]
    exact qRel3
  have k2 : relW ∈ psi6.ker := by
    rw [MonoidHom.mem_ker]
    simp only [relW, map_mul, map_inv, psi6_x, psi6_y]
    exact qRelW
  have hle : NE k ≤ psi6.ker := by
    apply Subgroup.normalClosure_le_normal
    intro z hz
    rcases hz with rfl | hz
    · exact k1
    · rw [Set.mem_singleton_iff] at hz; rw [hz]; exact k2
  intro htop
  have : gx ∈ psi6.ker := hle (htop ▸ Subgroup.mem_top gx)
  rw [MonoidHom.mem_ker, psi6_x] at this
  exact qX1 this

/-- E(3) `= (x³yx⁻²y, W)` (total length 23) and E(8) have non-trivial groups -/
theorem E3_nontrivial : NE 2 ≠ ⊤ := E_nontrivial 2 (by decide)
theorem E8_nontrivial : NE 7 ≠ ⊤ := E_nontrivial 7 (by decide)

end ACResearch.Round34.E562Family

#print axioms ACResearch.Round34.E562Family.rhoE_mem
#print axioms ACResearch.Round34.E562Family.rhoW_mem
#print axioms ACResearch.Round34.E562Family.iota_mem
#print axioms ACResearch.Round34.E562Family.DE_closed
#print axioms ACResearch.Round34.E562Family.DE_le_mu_stab
#print axioms ACResearch.Round34.E562Family.trace_rhoE_rhoW
#print axioms ACResearch.Round34.E562Family.rhoE_frozen
#print axioms ACResearch.Round34.E562Family.rhoW_frozen
#print axioms ACResearch.Round34.E562Family.second_junctions
#print axioms ACResearch.Round34.E562Family.E562_words
#print axioms ACResearch.Round34.E562Family.E562_DE
#print axioms ACResearch.Round34.E562Family.E_nontrivial
#print axioms ACResearch.Round34.E562Family.E3_nontrivial
#print axioms ACResearch.Round34.E562Family.E8_nontrivial
