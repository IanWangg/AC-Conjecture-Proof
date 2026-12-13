import ACResearch.Round24.LeanCert
import ACResearch.Round24.Chirality

set_option maxRecDepth 20000

/-!
# Round 26, track `families`: C4's AC class meets infinitely many torus families

`C4 = (x⁴yx⁻¹y, xy³xy⁻²)` (`relA`, `relW` of `Round24/Chirality.lean`).

* `c4_equiv_x8y5` : `C4 ~AC (x⁸y⁵, x⁴yx⁻¹y)`, by the verified checker of Round 24
  (`LeanCert.check`, kernel evaluation by `decide`) on the 40-move certificate
  `certificates/round26_families_c4_to_x8y5.json` (move list printed by
  `python3 -B experiments/round26_families_c4_leanmoves.py`).
* Periodicity: in `⟨x, y | x⁸y⁵⟩` the element `x⁸` is central (`mk_x8_comm`), hence
  `P₄(k) = x^{4+8k} y x^{-(1+8k)} y` equals `A = x⁴yx⁻¹y` and `P₇(k) = x^{7+8k} y x^{-(4+8k)} y`
  equals `(x⁻¹y) A (x⁻¹y)⁻¹` modulo the normal closure of `x⁸y⁵`; frozen moves
  (`frozen_partner`) give `c4_equiv_P4`, `c4_equiv_P7` : `C4 ~AC (x⁸y⁵, P₄(k))`, `(x⁸y⁵, P₇(k))`
  for every `k : ℕ`.
* `P_torus` : `x^a y x^{-b} y = φ_b⁻¹(x^{a+b} y²)` with `φ_b⁻¹ : x ↦ x, y ↦ x^{-b} y`; so `P₄(k)`,
  `P₇(k)` are T(2, 5+16k) and T(2, 11+16k) relators.
* `periodic_equiv`, `matOf_hidden_progression` : the general periodicity lemma (report Lemma 3.4,
  `m = 2`): in the family of `x^P y^Q` the partner `x^a y x^{-b} y` may be replaced by
  `x^{a+kP} y x^{-(b+kP)} y`, and the hidden reflections along the progression all have the
  matrix `(1, b - a, 0, -1)`.
* `hidden_P4_mem_stab`, `hidden_P7_mem_stab` : their hidden reflections
  `φ_b⁻¹ β_n φ_b` lie in `stab C4`, and `matOf_hiddenP` : all of them have the matrix
  `(1, -3, 0, -1)`, the matrix of the Round 24 element `hA` (an element of `D₆`).

That the T(2,n) relators for different `n` lie in different (non-`Aut`-equivalent) torus families
is classical (Schreier 1924: the groups `⟨x, y | xⁿ y²⟩` are pairwise non-isomorphic) and is not
formalized here.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round26.FamiliesC4

open ACResearch.Round24.Chirality

/-! ### Transfer from the tuple-based `ACEquiv` (LeanMoves) to the pair-based one (Chirality) -/

theorem fin2_cases (k : Fin 2) : k = 0 ∨ k = 1 :=
  (Fin.forall_fin_two (p := fun k : Fin 2 => k = 0 ∨ k = 1)).mpr ⟨Or.inl rfl, Or.inr rfl⟩ k

theorem chir_of_step {G : Type*} [Group G] {r s : Fin 2 → G}
    (h : ACResearch.Round24.ACStep r s) :
    ACResearch.Round24.Chirality.ACEquiv (r 0, r 1) (s 0, s 1) := by
  have n01 : (0 : Fin 2) ≠ 1 := by decide
  have n10 : (1 : Fin 2) ≠ 0 := by decide
  cases h with
  | inv i =>
    rcases fin2_cases i with rfl | rfl
    · simp only [Function.update_self, Function.update_of_ne n10]
      exact ACEquiv.step (ACStep.inv₁ (r 0) (r 1))
    · simp only [Function.update_self, Function.update_of_ne n01]
      exact ACEquiv.step (ACStep.inv₂ (r 0) (r 1))
  | mulRight i j hij =>
    rcases fin2_cases i with rfl | rfl <;> rcases fin2_cases j with rfl | rfl
    · exact absurd rfl hij
    · simp only [Function.update_self, Function.update_of_ne n10]
      exact ACEquiv.step (ACStep.mul₁ (r 0) (r 1))
    · simp only [Function.update_self, Function.update_of_ne n01]
      exact ACEquiv.step (ACStep.mul₂ (r 0) (r 1))
    · exact absurd rfl hij
  | mulLeft i j hij =>
    rcases fin2_cases i with rfl | rfl <;> rcases fin2_cases j with rfl | rfl
    · exact absurd rfl hij
    · simp only [Function.update_self, Function.update_of_ne n10]
      have h1 := ACEquiv.step (ACStep.mul₁ (r 0) (r 1))
      have h2 := ACEquiv.step (ACStep.conj₁ (r 0 * r 1) (r 1) (r 1))
      have e : r 1 * (r 0 * r 1) * (r 1)⁻¹ = r 1 * r 0 := by group
      rw [e] at h2
      exact h1.trans h2
    · simp only [Function.update_self, Function.update_of_ne n01]
      have h1 := ACEquiv.step (ACStep.mul₂ (r 0) (r 1))
      have h2 := ACEquiv.step (ACStep.conj₂ (r 0) (r 1 * r 0) (r 0))
      have e : r 0 * (r 1 * r 0) * (r 0)⁻¹ = r 0 * r 1 := by group
      rw [e] at h2
      exact h1.trans h2
    · exact absurd rfl hij
  | conj i g =>
    rcases fin2_cases i with rfl | rfl
    · simp only [Function.update_self, Function.update_of_ne n10]
      exact ACEquiv.step (ACStep.conj₁ (r 0) (r 1) g)
    · simp only [Function.update_self, Function.update_of_ne n01]
      exact ACEquiv.step (ACStep.conj₂ (r 0) (r 1) g)

theorem chir_of_acequiv {G : Type*} [Group G] {r s : Fin 2 → G}
    (h : ACResearch.Round24.ACEquiv r s) :
    ACResearch.Round24.Chirality.ACEquiv (r 0, r 1) (s 0, s 1) := by
  induction h with
  | refl => exact ACEquiv.refl _
  | tail _ hst ih => exact ih.trans (chir_of_step hst)

/-! ### Step (i): `C4 ~AC (x⁸y⁵, x⁴yx⁻¹y)` (40-move certificate, verified checker) -/

abbrev a : Fin 2 × Bool := (0, true)
abbrev A : Fin 2 × Bool := (0, false)
abbrev b : Fin 2 × Bool := (1, true)
abbrev B : Fin 2 × Bool := (1, false)

def startW : Fin 2 → ACResearch.Round24.Cert.Word := ![[a, a, a, a, b, A, b], [a, b, b, b, a, B, B]]
def targetW : Fin 2 → ACResearch.Round24.Cert.Word :=
  ![[a, a, a, a, a, a, a, a, b, b, b, b, b], [a, a, a, a, b, A, b]]
def movesC4 : List ACResearch.Round24.Cert.Move :=
  [.conj 0 [b], .mul 1 0, .conj 1 [A], .conj 1 [B], .conj 1 [B], .conj 1 [B], .mul 1 0,
   .conj 1 [A], .conj 1 [b], .mul 0 1, .inv 1, .mul 1 0, .conj 1 [a], .conj 1 [a], .conj 1 [a],
   .conj 1 [a], .conj 1 [b], .conj 1 [b], .conj 1 [b], .conj 1 [b], .conj 1 [b], .conj 1 [a],
   .conj 1 [a], .conj 1 [a], .conj 1 [a], .inv 1, .mul 0 1, .conj 0 [B], .conj 0 [A], .conj 0 [A],
   .conj 0 [A], .conj 0 [A], .conj 0 [B], .conj 0 [a], .inv 1, .conj 0 [a], .conj 0 [a],
   .conj 0 [a], .conj 0 [a], .conj 1 [B]]

theorem cert_ok : ACResearch.Round24.Cert.check startW targetW movesC4 = true := by decide

/-- `x⁸y⁵` -/
def r85 : F2 := gx ^ 8 * gy ^ 5

theorem start0 : ACResearch.Round24.Cert.decode startW 0 = relA := by decide
theorem start1 : ACResearch.Round24.Cert.decode startW 1 = relW := by decide
theorem target0 : ACResearch.Round24.Cert.decode targetW 0 = r85 := by decide
theorem target1 : ACResearch.Round24.Cert.decode targetW 1 = relA := by decide

theorem c4_equiv_x8y5 : ACEquiv (relA, relW) (r85, relA) := by
  have h := chir_of_acequiv (ACResearch.Round24.Cert.check_sound cert_ok)
  rwa [start0, start1, target0, target1] at h

/-! ### Step (ii): periodicity in `⟨x, y | x⁸y⁵⟩` -/

/-- the normal closure of `x⁸y⁵` -/
abbrev N85 : Subgroup F2 := Subgroup.normalClosure ({r85} : Set F2)

/-- `x⁸` is central modulo `x⁸y⁵` (it equals `y⁻⁵` there). -/
theorem mk_x8_comm :
    Commute (QuotientGroup.mk (gx ^ 8) : F2 ⧸ N85) (QuotientGroup.mk gy) := by
  have h1 : (QuotientGroup.mk r85 : F2 ⧸ N85) = 1 :=
    (QuotientGroup.eq_one_iff r85).mpr (Subgroup.subset_normalClosure rfl)
  have h2 : (QuotientGroup.mk (gx ^ 8) : F2 ⧸ N85) * (QuotientGroup.mk gy) ^ 5 = 1 := by
    rw [← QuotientGroup.mk_pow, ← QuotientGroup.mk_mul]
    exact h1
  rw [eq_inv_of_mul_eq_one_left h2]
  exact ((Commute.refl _).pow_left 5).inv_left

/-- if `x⁸` commutes with `w` modulo `x⁸y⁵`, then `[x^{8k}, w] ∈ N85`. -/
theorem comm_mem_of (w : F2)
    (hw : Commute (QuotientGroup.mk (gx ^ 8) : F2 ⧸ N85) (QuotientGroup.mk w)) (k : ℕ) :
    gx ^ (8 * k) * w * (gx ^ (8 * k))⁻¹ * w⁻¹ ∈ N85 := by
  rw [pow_mul, ← QuotientGroup.eq_one_iff]
  simp only [QuotientGroup.mk_mul, QuotientGroup.mk_inv]
  have hc : Commute (QuotientGroup.mk ((gx ^ 8) ^ k) : F2 ⧸ N85) (QuotientGroup.mk w) := by
    rw [QuotientGroup.mk_pow]
    exact hw.pow_left k
  rw [hc.eq]
  group

theorem mk_x8_comm' :
    Commute (QuotientGroup.mk (gx ^ 8) : F2 ⧸ N85) (QuotientGroup.mk (gx⁻¹ * gy)) := by
  rw [QuotientGroup.mk_mul, QuotientGroup.mk_inv]
  refine Commute.mul_right ?_ mk_x8_comm
  rw [QuotientGroup.mk_pow]
  exact ((Commute.refl _).pow_left 8).inv_right

/-- `P₄(k) = x^{4+8k} y x^{-(1+8k)} y` (the case `a = 4 + 8k`, `b = a - 3`) -/
def P4 (k : ℕ) : F2 := gx ^ (4 + 8 * k) * gy * (gx ^ (1 + 8 * k))⁻¹ * gy
/-- `P₇(k) = x^{7+8k} y x^{-(4+8k)} y` (the case `a = 7 + 8k`, `b = a - 3`) -/
def P7 (k : ℕ) : F2 := gx ^ (7 + 8 * k) * gy * (gx ^ (4 + 8 * k))⁻¹ * gy

theorem P4_eq (k : ℕ) :
    P4 k = relA * (relA⁻¹ * (gx ^ 4 * (gx ^ (8 * k) * gy * (gx ^ (8 * k))⁻¹ * gy⁻¹) * (gx ^ 4)⁻¹) * relA) := by
  simp only [P4, relA]
  group

theorem P7_eq (k : ℕ) :
    P7 k = (gx⁻¹ * gy) * relA * (gx⁻¹ * gy)⁻¹ *
      (((gx⁻¹ * gy) * relA * (gx⁻¹ * gy)⁻¹)⁻¹ *
        (gx ^ (8 * (k + 1)) * (gx⁻¹ * gy) * (gx ^ (8 * (k + 1)))⁻¹ * (gx⁻¹ * gy)⁻¹) *
        ((gx⁻¹ * gy) * relA * (gx⁻¹ * gy)⁻¹)) := by
  simp only [P7, relA]
  group

theorem x8y5_equiv_P4 (k : ℕ) : ACEquiv (r85, relA) (r85, P4 k) := by
  have hm : gx ^ 4 * (gx ^ (8 * k) * gy * (gx ^ (8 * k))⁻¹ * gy⁻¹) * (gx ^ 4)⁻¹ ∈ N85 :=
    Subgroup.normalClosure_normal.conj_mem _ (comm_mem_of gy mk_x8_comm k) _
  have hn : relA⁻¹ * (gx ^ 4 * (gx ^ (8 * k) * gy * (gx ^ (8 * k))⁻¹ * gy⁻¹) * (gx ^ 4)⁻¹) * relA ∈ N85 := by
    have := Subgroup.normalClosure_normal.conj_mem _ hm relA⁻¹
    rwa [inv_inv] at this
  have h := (frozen_partner hn relA 1).1
  rwa [one_mul, inv_one, mul_one, ← P4_eq] at h

theorem x8y5_equiv_P7 (k : ℕ) : ACEquiv (r85, relA) (r85, P7 k) := by
  have hm := comm_mem_of (gx⁻¹ * gy) mk_x8_comm' (k + 1)
  have hn : (((gx⁻¹ * gy) * relA * (gx⁻¹ * gy)⁻¹)⁻¹ *
      (gx ^ (8 * (k + 1)) * (gx⁻¹ * gy) * (gx ^ (8 * (k + 1)))⁻¹ * (gx⁻¹ * gy)⁻¹) *
      ((gx⁻¹ * gy) * relA * (gx⁻¹ * gy)⁻¹)) ∈ N85 := by
    have := Subgroup.normalClosure_normal.conj_mem _ hm ((gx⁻¹ * gy) * relA * (gx⁻¹ * gy)⁻¹)⁻¹
    rwa [inv_inv] at this
  have h := (frozen_partner hn relA (gx⁻¹ * gy)).1
  rwa [← P7_eq] at h

/-- **C4's class meets the T(2, 5+16k) relators `P₄(k)`** -/
theorem c4_equiv_P4 (k : ℕ) : ACEquiv (relA, relW) (r85, P4 k) :=
  c4_equiv_x8y5.trans (x8y5_equiv_P4 k)

/-- **C4's class meets the T(2, 11+16k) relators `P₇(k)`** -/
theorem c4_equiv_P7 (k : ℕ) : ACEquiv (relA, relW) (r85, P7 k) :=
  c4_equiv_x8y5.trans (x8y5_equiv_P7 k)

/-! ### Step (iii): `P_a` is a T(2, a+b) relator, and its hidden reflection is `hA`'s matrix -/

/-- `φ_b⁻¹ : x ↦ x, y ↦ x^{-b} y` (inverse `y ↦ x^b y`) -/
def phiInv (b : ℕ) : MulAut F2 :=
  autOf gx ((gx ^ b)⁻¹ * gy) gx (gx ^ b * gy)
    (by simp only [endo_x]) (by simp only [map_mul, map_inv, map_pow, endo_x, endo_y]; group)
    (by simp only [endo_x]) (by simp only [map_mul, map_pow, endo_x, endo_y]; group)

/-- `x^a y x^{-b} y = φ_b⁻¹(x^{a+b} y²)`: a T(2, a+b) relator. -/
theorem P_torus (a' b' : ℕ) :
    phiInv b' (gx ^ (a' + b') * gy ^ 2) = gx ^ a' * gy * (gx ^ b')⁻¹ * gy := by
  simp only [phiInv, autOf_apply, sq, map_mul, map_pow, endo_x, endo_y]
  group

/-- the hidden reflection of `P = φ_b⁻¹(xⁿy²)`: `φ_b⁻¹ β_n φ_b` -/
def hiddenP (b n : ℕ) : MulAut F2 := phiInv b * betaN n * (phiInv b)⁻¹

theorem betaN_rel (n : ℕ) :
    betaN n (gx ^ n * gy ^ 2) = (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹) * (gx ^ n * gy ^ 2)⁻¹ *
      (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹)⁻¹ := by
  simp only [betaN_apply, sq, map_mul, map_pow, endo_x, endo_y]
  group

/-- the hidden reflection maps `P` to a conjugate of `P⁻¹` -/
theorem hiddenP_rel (a' b' : ℕ) :
    hiddenP b' (a' + b') (gx ^ a' * gy * (gx ^ b')⁻¹ * gy) =
      phiInv b' (gx ^ (a' + b') * gy⁻¹ * (gx ^ (a' + b'))⁻¹) * (gx ^ a' * gy * (gx ^ b')⁻¹ * gy)⁻¹ *
        (phiInv b' (gx ^ (a' + b') * gy⁻¹ * (gx ^ (a' + b'))⁻¹))⁻¹ := by
  rw [← P_torus, hiddenP, MulAut.mul_apply, MulAut.mul_apply, MulAut.inv_apply_self, betaN_rel]
  simp only [map_mul, map_inv]

theorem hiddenP_mem_stab (a' b' : ℕ) (s : F2) :
    hiddenP b' (a' + b') ∈ stab (s, gx ^ a' * gy * (gx ^ b')⁻¹ * gy) :=
  hidden_mem_stab₂ (phiInv b') (a' + b') _ 1 _ s (Or.inl (by rw [P_torus]; group))
    (Or.inr (hiddenP_rel a' b'))

theorem hidden_P4_mem_stab (k : ℕ) : hiddenP (1 + 8 * k) (5 + 16 * k) ∈ stab (relA, relW) := by
  rw [stab_eq_of_equiv (c4_equiv_P4 k)]
  have e : 5 + 16 * k = (4 + 8 * k) + (1 + 8 * k) := by ring
  rw [e]
  exact hiddenP_mem_stab (4 + 8 * k) (1 + 8 * k) r85

theorem hidden_P7_mem_stab (k : ℕ) : hiddenP (4 + 8 * k) (11 + 16 * k) ∈ stab (relA, relW) := by
  rw [stab_eq_of_equiv (c4_equiv_P7 k)]
  have e : 11 + 16 * k = (7 + 8 * k) + (4 + 8 * k) := by ring
  rw [e]
  exact hiddenP_mem_stab (7 + 8 * k) (4 + 8 * k) r85

theorem ev_pow (u : F2) (m : ℕ) : ev (u ^ m) = m • ev u := by
  simp only [ev, map_pow, toAdd_pow]

/-- the matrix of the hidden reflection of `φ_b⁻¹(xⁿy²)` is `(1, 2b - n, 0, -1)` -/
theorem matOf_hiddenP (b' n : ℕ) : matOf (hiddenP b' n) = (1, 2 * (b' : ℤ) - n, 0, -1) := by
  have hx : hiddenP b' n gx = gx := by
    simp only [hiddenP, MulAut.mul_apply, phiInv, autOf_inv_apply, autOf_apply, betaN_apply, endo_x]
  have hy : hiddenP b' n gy = gx ^ b' * (((gx ^ b')⁻¹ * gy)⁻¹ * gx⁻¹ ^ n) := by
    simp only [hiddenP, MulAut.mul_apply, phiInv, autOf_inv_apply, autOf_apply, betaN_apply,
      endo_x, endo_y, map_mul, map_inv, map_pow]
  simp only [matOf, hx, hy, ev_mul, ev_inv, ev_pow, ev_x, ev_y]
  refine Prod.ext ?_ (Prod.ext ?_ (Prod.ext ?_ ?_)) <;> simp
  ring

/-- **all these hidden reflections have the matrix of `hA`** (`(1, -3, 0, -1) ∈ D₆`) -/
theorem matOf_hidden_P4 (k : ℕ) : matOf (hiddenP (1 + 8 * k) (5 + 16 * k)) = matOf hA := by
  rw [matOf_hiddenP, matOf_hA]
  refine Prod.ext rfl (Prod.ext ?_ rfl)
  push_cast
  ring

theorem matOf_hidden_P7 (k : ℕ) : matOf (hiddenP (4 + 8 * k) (11 + 16 * k)) = matOf hA := by
  rw [matOf_hiddenP, matOf_hA]
  refine Prod.ext rfl (Prod.ext ?_ rfl)
  push_cast
  ring

/-! ### Lemma 3.4 (periodicity of partners), general form for `m = 2`

For any `P Q a b k : ℕ`, in the frozen family of `x^P y^Q` the partner `x^a y x^{-b} y` can be
replaced by `x^{a+kP} y x^{-(b+kP)} y` (`periodic_equiv`), and the hidden reflection of the latter
has matrix `(1, b - a, 0, -1)`, independent of `k` (`matOf_hidden_progression`). -/

/-- the normal closure of `x^P y^Q` -/
abbrev NPQ (P Q : ℕ) : Subgroup F2 := Subgroup.normalClosure ({gx ^ P * gy ^ Q} : Set F2)

/-- `x^P` is central modulo `x^P y^Q` -/
theorem mk_xP_comm (P Q : ℕ) :
    Commute (QuotientGroup.mk (gx ^ P) : F2 ⧸ NPQ P Q) (QuotientGroup.mk gy) := by
  have h1 : (QuotientGroup.mk (gx ^ P * gy ^ Q) : F2 ⧸ NPQ P Q) = 1 :=
    (QuotientGroup.eq_one_iff _).mpr (Subgroup.subset_normalClosure rfl)
  have h2 : (QuotientGroup.mk (gx ^ P) : F2 ⧸ NPQ P Q) * (QuotientGroup.mk gy) ^ Q = 1 := by
    rw [← QuotientGroup.mk_pow, ← QuotientGroup.mk_mul]
    exact h1
  rw [eq_inv_of_mul_eq_one_left h2]
  exact ((Commute.refl _).pow_left Q).inv_left

theorem commPQ_mem (P Q k : ℕ) : gx ^ (k * P) * gy * (gx ^ (k * P))⁻¹ * gy⁻¹ ∈ NPQ P Q := by
  rw [mul_comm k P, pow_mul, ← QuotientGroup.eq_one_iff]
  simp only [QuotientGroup.mk_mul, QuotientGroup.mk_inv]
  have hc : Commute (QuotientGroup.mk ((gx ^ P) ^ k) : F2 ⧸ NPQ P Q) (QuotientGroup.mk gy) := by
    rw [QuotientGroup.mk_pow]
    exact (mk_xP_comm P Q).pow_left k
  rw [hc.eq]
  group

theorem periodic_eq (a b P k : ℕ) :
    gx ^ (a + k * P) * gy * (gx ^ (b + k * P))⁻¹ * gy =
      (gx ^ a * gy * (gx ^ b)⁻¹ * gy) *
        ((gx ^ a * gy * (gx ^ b)⁻¹ * gy)⁻¹ *
          (gx ^ a * (gx ^ (k * P) * gy * (gx ^ (k * P))⁻¹ * gy⁻¹) * (gx ^ a)⁻¹) *
          (gx ^ a * gy * (gx ^ b)⁻¹ * gy)) := by
  group

/-- **Lemma 3.4 (m = 2), Lean**: `(x^P y^Q, x^a y x^{-b} y) ~AC (x^P y^Q, x^{a+kP} y x^{-(b+kP)} y)` -/
theorem periodic_equiv (P Q a b k : ℕ) :
    ACEquiv (gx ^ P * gy ^ Q, gx ^ a * gy * (gx ^ b)⁻¹ * gy)
      (gx ^ P * gy ^ Q, gx ^ (a + k * P) * gy * (gx ^ (b + k * P))⁻¹ * gy) := by
  have hm : gx ^ a * (gx ^ (k * P) * gy * (gx ^ (k * P))⁻¹ * gy⁻¹) * (gx ^ a)⁻¹ ∈ NPQ P Q :=
    Subgroup.normalClosure_normal.conj_mem _ (commPQ_mem P Q k) _
  have hn : (gx ^ a * gy * (gx ^ b)⁻¹ * gy)⁻¹ *
      (gx ^ a * (gx ^ (k * P) * gy * (gx ^ (k * P))⁻¹ * gy⁻¹) * (gx ^ a)⁻¹) *
      (gx ^ a * gy * (gx ^ b)⁻¹ * gy) ∈ NPQ P Q := by
    have := Subgroup.normalClosure_normal.conj_mem _ hm (gx ^ a * gy * (gx ^ b)⁻¹ * gy)⁻¹
    rwa [inv_inv] at this
  have h := (frozen_partner hn (gx ^ a * gy * (gx ^ b)⁻¹ * gy) 1).1
  rwa [one_mul, inv_one, mul_one, ← periodic_eq] at h

/-- the hidden reflections along a progression all have the matrix `(1, b - a, 0, -1)` -/
theorem matOf_hidden_progression (a b P k : ℕ) :
    matOf (hiddenP (b + k * P) ((a + k * P) + (b + k * P))) = (1, (b : ℤ) - a, 0, -1) := by
  rw [matOf_hiddenP]
  refine Prod.ext rfl (Prod.ext ?_ rfl)
  push_cast
  ring

/-- if `U ~AC (x^P y^Q, x^a y x^{-b} y)`, the hidden reflections of the whole progression
`x^{a+kP} y x^{-(b+kP)} y` lie in `stab U` (and all have the matrix `(1, b - a, 0, -1)`). -/
theorem hidden_progression_mem_stab (P Q a b k : ℕ) {U : F2 × F2}
    (hU : ACEquiv U (gx ^ P * gy ^ Q, gx ^ a * gy * (gx ^ b)⁻¹ * gy)) :
    hiddenP (b + k * P) ((a + k * P) + (b + k * P)) ∈ stab U := by
  rw [stab_eq_of_equiv (hU.trans (periodic_equiv P Q a b k))]
  exact hiddenP_mem_stab (a + k * P) (b + k * P) (gx ^ P * gy ^ Q)

end ACResearch.Round26.FamiliesC4

#print axioms ACResearch.Round26.FamiliesC4.c4_equiv_P4
#print axioms ACResearch.Round26.FamiliesC4.c4_equiv_P7
#print axioms ACResearch.Round26.FamiliesC4.hidden_P4_mem_stab
#print axioms ACResearch.Round26.FamiliesC4.hidden_P7_mem_stab
#print axioms ACResearch.Round26.FamiliesC4.matOf_hidden_P4
#print axioms ACResearch.Round26.FamiliesC4.matOf_hidden_P7
#print axioms ACResearch.Round26.FamiliesC4.periodic_equiv
#print axioms ACResearch.Round26.FamiliesC4.matOf_hidden_progression
#print axioms ACResearch.Round26.FamiliesC4.hidden_progression_mem_stab
