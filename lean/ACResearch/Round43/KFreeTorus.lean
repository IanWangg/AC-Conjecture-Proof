import ACResearch.Round43.KFreeBritton

/-!
# Round 43 (`kfree`): `⟨c⟩ ∩ ⟨b⟩ = 1` in Round 41's group `H_K`

Round 41 §2 writes `H_K = ⟨c, b | c^K = b c^(K−1) b⟩` and, for the HNN extension
`G' = HNN(H_K, w : c ↦ b)`, needs two facts: `c` and `b` have infinite order (so that `c ↦ b` is an
isomorphism `⟨c⟩ ≅ ⟨b⟩`), and `⟨c⟩ ∩ ⟨b⟩ = 1`. Round 41 obtains them from an embedding into
`(ℤ/2 * ℤ/(2K−1)) × ℤ`. Here both are proved for every `K ≥ 2` from one explicit representation
`rho : H_K → ℤ × Perm (ℤ × ZMod (2K−1))`:

* on `ℤ`: `c ↦ 2`, `b ↦ 1`;
* on `X = ℤ × ZMod (2K−1)`: `c ↦ γ : (k, r) ↦ (k, r + 1)` and `b ↦ β = σ γ^-(K−1)`, where `σ` is the
  involution exchanging `(k, K)` and `(k + 1, 0)`. Then `β (k, 0) = (k + 1, 0)`.

If `b^p = c^q`, the `ℤ` part gives `p = 2q`, and evaluating `β^(2q) = γ^q` at `(0, 0)` gives `2q = 0`.

`shape7_conj_cases_H` is `KFreeBritton.shape7_conj_cases` for `H_K` with no hypothesis left: the
Britton step of Round 41's criterion holds in `HNN(H_K, c ↦ b)` for every `K ≥ 2`.
-/

namespace ACResearch.Round43.KFreeTorus

open HNNExtension

/-- The relator of `H_K` on the generators `false ↦ c`, `true ↦ b`: `c^K (b c^(K−1) b)⁻¹`. -/
def rel (K : ℕ) : FreeGroup Bool :=
  FreeGroup.of false ^ K * (FreeGroup.of true * FreeGroup.of false ^ (K - 1) * FreeGroup.of true)⁻¹

/-- Round 41's group `H_K = ⟨c, b | c^K = b c^(K−1) b⟩`. -/
abbrev H (K : ℕ) := PresentedGroup ({rel K} : Set (FreeGroup Bool))

/-- The generator `c` of `H_K`. -/
def c (K : ℕ) : H K := PresentedGroup.of false

/-- The generator `b` of `H_K`. -/
def b (K : ℕ) : H K := PresentedGroup.of true

/-- The defining relation holds in `H_K`. -/
theorem torus_rel (K : ℕ) : c K ^ K = b K * c K ^ (K - 1) * b K := by
  have h := PresentedGroup.one_of_mem (rels := ({rel K} : Set (FreeGroup Bool)))
    (Set.mem_singleton (rel K))
  have h2 : PresentedGroup.mk ({rel K} : Set (FreeGroup Bool)) (FreeGroup.of false ^ K *
      (FreeGroup.of true * FreeGroup.of false ^ (K - 1) * FreeGroup.of true)⁻¹) = 1 := h
  rw [map_mul, map_inv, map_mul, map_mul, map_pow, map_pow] at h2
  exact mul_inv_eq_one.1 h2

/-- The set `X = ℤ × ZMod (2K − 1)` on which `H_K` acts. -/
abbrev X (K : ℕ) := ℤ × ZMod (2 * K - 1)

theorem K_ne_zero (K : ℕ) (hK : 2 ≤ K) : ((K : ℕ) : ZMod (2 * K - 1)) ≠ 0 := by
  rw [Ne, ZMod.natCast_eq_zero_iff]
  intro h
  have := Nat.le_of_dvd (by omega) h
  omega

theorem K_add (K : ℕ) (hK : 2 ≤ K) :
    ((K : ℕ) : ZMod (2 * K - 1)) + ((K - 1 : ℕ) : ZMod (2 * K - 1)) = 0 := by
  rw [← Nat.cast_add, show K + (K - 1) = 2 * K - 1 by omega, ZMod.natCast_self]

/-- The involution `σ` of `X`: it exchanges `(k, K)` and `(k + 1, 0)` and fixes the rest. -/
def sigF (K : ℕ) (p : X K) : X K :=
  if p.2 = (K : ZMod (2 * K - 1)) then (p.1 + 1, 0)
  else if p.2 = 0 then (p.1 - 1, (K : ZMod (2 * K - 1))) else p

theorem sigF_invol (K : ℕ) (hK : 2 ≤ K) : Function.Involutive (sigF K) := by
  have h0 := K_ne_zero K hK
  rintro ⟨k, r⟩
  by_cases h1 : r = (K : ZMod (2 * K - 1))
  · simp [sigF, h1, Ne.symm h0]
  · by_cases h2 : r = 0
    · simp [sigF, h2, Ne.symm h0]
    · simp [sigF, h1, h2]

/-- `σ` as a permutation. -/
def sig (K : ℕ) (hK : 2 ≤ K) : Equiv.Perm (X K) := Function.Involutive.toPerm _ (sigF_invol K hK)

/-- `γ : (k, r) ↦ (k, r + 1)`, the image of `c`. -/
def gam (K : ℕ) : Equiv.Perm (X K) := Equiv.addRight ((0, 1) : X K)

/-- `β = σ γ^-(K−1)`, the image of `b`. -/
def bet (K : ℕ) (hK : 2 ≤ K) : Equiv.Perm (X K) := sig K hK * (gam K ^ (K - 1))⁻¹

theorem gam_pow_apply (K n : ℕ) (p : X K) : (gam K ^ n) p = (p.1, p.2 + n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ', Equiv.Perm.mul_apply, ih]
    simp [gam, add_assoc]

theorem gam_pow_eq_one (K : ℕ) : gam K ^ (2 * K - 1) = 1 :=
  Equiv.ext fun p => by rw [gam_pow_apply, ZMod.natCast_self]; simp

theorem sig_mul_self (K : ℕ) (hK : 2 ≤ K) : sig K hK * sig K hK = 1 :=
  Equiv.ext fun p => by
    simp only [Equiv.Perm.mul_apply, Equiv.Perm.one_apply, sig, Function.Involutive.coe_toPerm]
    exact sigF_invol K hK p

/-- The relation of `H_K` holds for `γ, β`. -/
theorem bet_rel (K : ℕ) (hK : 2 ≤ K) : gam K ^ K = bet K hK * gam K ^ (K - 1) * bet K hK := by
  have hs := sig_mul_self K hK
  have hg : gam K ^ K * gam K ^ (K - 1) = 1 := by
    rw [← pow_add, show K + (K - 1) = 2 * K - 1 by omega, gam_pow_eq_one K]
  have e : bet K hK * gam K ^ (K - 1) * bet K hK = (gam K ^ (K - 1))⁻¹ := by
    simp only [bet, mul_assoc, inv_mul_cancel_left]
    rw [← mul_assoc, hs, one_mul]
  rw [e]
  exact eq_inv_of_mul_eq_one_left hg

theorem bet_apply (K : ℕ) (hK : 2 ≤ K) (k : ℤ) : bet K hK (k, 0) = (k + 1, 0) := by
  have hinv : (gam K ^ (K - 1))⁻¹ (k, 0) = (k, (K : ZMod (2 * K - 1))) := by
    rw [Equiv.Perm.inv_eq_iff_eq, gam_pow_apply]
    dsimp only
    rw [K_add K hK]
  rw [bet, Equiv.Perm.mul_apply, hinv]
  simp [sig, sigF]

theorem bet_pow_apply (K : ℕ) (hK : 2 ≤ K) (n : ℕ) (k : ℤ) :
    (bet K hK ^ n) (k, 0) = (k + n, 0) := by
  induction n generalizing k with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, Equiv.Perm.mul_apply, bet_apply, ih]
    simp only [Nat.cast_succ, Prod.mk.injEq, and_true]
    ring

/-- The images of the generators. -/
def fgen (K : ℕ) (hK : 2 ≤ K) : Bool → Multiplicative ℤ × Equiv.Perm (X K) :=
  fun i => if i then (Multiplicative.ofAdd 1, bet K hK) else (Multiplicative.ofAdd 2, gam K)

theorem fgen_rel (K : ℕ) (hK : 2 ≤ K) :
    ∀ r ∈ ({rel K} : Set (FreeGroup Bool)), FreeGroup.lift (fgen K hK) r = 1 := by
  intro r hr
  rw [Set.mem_singleton_iff] at hr
  subst hr
  simp only [rel, map_mul, map_inv, map_pow, FreeGroup.lift_apply_of, mul_inv_eq_one, fgen,
    Bool.false_eq_true, ite_true, ite_false]
  refine Prod.ext ?_ ?_
  · simp only [Prod.fst_mul, Prod.pow_fst]
    apply Multiplicative.toAdd.injective
    simp only [toAdd_mul, toAdd_pow, toAdd_ofAdd, nsmul_eq_mul]
    omega
  · simp only [Prod.snd_mul, Prod.pow_snd]
    exact bet_rel K hK

/-- The representation `rho : H_K → ℤ × Perm X`. -/
def rho (K : ℕ) (hK : 2 ≤ K) : H K →* Multiplicative ℤ × Equiv.Perm (X K) :=
  PresentedGroup.toGroup (fgen_rel K hK)

theorem rho_c (K : ℕ) (hK : 2 ≤ K) : rho K hK (c K) = (Multiplicative.ofAdd 2, gam K) :=
  PresentedGroup.toGroup.of (fgen_rel K hK)

theorem rho_b (K : ℕ) (hK : 2 ≤ K) : rho K hK (b K) = (Multiplicative.ofAdd 1, bet K hK) :=
  PresentedGroup.toGroup.of (fgen_rel K hK)

theorem rho_c_zpow (K : ℕ) (hK : 2 ≤ K) (q : ℤ) :
    (rho K hK (c K ^ q)).1 = Multiplicative.ofAdd (2 * q) := by
  rw [map_zpow, rho_c, Prod.pow_fst, ← ofAdd_zsmul, smul_eq_mul, mul_comm]

theorem rho_b_zpow (K : ℕ) (hK : 2 ≤ K) (p : ℤ) :
    (rho K hK (b K ^ p)).1 = Multiplicative.ofAdd p := by
  rw [map_zpow, rho_b, Prod.pow_fst, ← ofAdd_zsmul, smul_eq_mul, mul_one]

/-- `b^(2n) = c^n` forces `n = 0`: evaluate the `X` part at `(0, 0)`. -/
theorem pow_core (K : ℕ) (hK : 2 ≤ K) (n : ℕ) (h : b K ^ (2 * n) = c K ^ n) : n = 0 := by
  have e := congrArg (fun g => ((rho K hK g).2 (0, 0)).1) h
  simp only [map_pow, rho_b, rho_c, Prod.pow_snd] at e
  rw [bet_pow_apply, gam_pow_apply] at e
  simp at e
  omega

/-- **`⟨c⟩ ∩ ⟨b⟩ = 1` in `H_K`** for every `K ≥ 2`. -/
theorem zpowers_inf (K : ℕ) (hK : 2 ≤ K) :
    Subgroup.zpowers (c K) ⊓ Subgroup.zpowers (b K) = ⊥ := by
  rw [eq_bot_iff]
  intro x hx
  rw [Subgroup.mem_inf, Subgroup.mem_zpowers_iff, Subgroup.mem_zpowers_iff] at hx
  obtain ⟨⟨q, rfl⟩, ⟨p, hp⟩⟩ := hx
  have hpq : p = 2 * q := by
    have e := congrArg (fun g => (rho K hK g).1) hp
    simp only [rho_c_zpow, rho_b_zpow] at e
    exact Multiplicative.ofAdd.injective e
  subst hpq
  rw [Subgroup.mem_bot]
  rcases Int.eq_nat_or_neg q with ⟨n, rfl | rfl⟩
  · have h : b K ^ (2 * n) = c K ^ n := by exact_mod_cast hp
    rw [pow_core K hK n h]
    simp
  · have h : b K ^ (2 * n) = c K ^ n := by
      have h' := congrArg (·⁻¹) hp
      simp only [mul_neg, zpow_neg, inv_inv] at h'
      exact_mod_cast h'
    rw [pow_core K hK n h]
    simp

theorem inj_c (K : ℕ) (hK : 2 ≤ K) : Function.Injective (zpowersHom (H K) (c K)) := by
  intro m n h
  simp only [zpowersHom_apply] at h
  have e := congrArg (fun g => (rho K hK g).1) h
  simp only [rho_c_zpow] at e
  have e2 : 2 * m.toAdd = 2 * n.toAdd := Multiplicative.ofAdd.injective e
  exact Multiplicative.toAdd.injective (by omega)

theorem inj_b (K : ℕ) (hK : 2 ≤ K) : Function.Injective (zpowersHom (H K) (b K)) := by
  intro m n h
  simp only [zpowersHom_apply] at h
  have e := congrArg (fun g => (rho K hK g).1) h
  simp only [rho_b_zpow] at e
  exact Multiplicative.toAdd.injective (Multiplicative.ofAdd.injective e)

/-- In particular `c` and `b` have infinite order. -/
theorem c_infinite_order (K : ℕ) (hK : 2 ≤ K) : ¬ IsOfFinOrder (c K) := by
  intro hfin
  obtain ⟨n, hn, hpow⟩ := hfin.exists_pow_eq_one
  have := inj_c K hK (show zpowersHom (H K) (c K) (Multiplicative.ofAdd (n : ℤ)) =
      zpowersHom (H K) (c K) (Multiplicative.ofAdd 0) by simp [hpow])
  simp at this
  omega

theorem b_infinite_order (K : ℕ) (hK : 2 ≤ K) : ¬ IsOfFinOrder (b K) := by
  intro hfin
  obtain ⟨n, hn, hpow⟩ := hfin.exists_pow_eq_one
  have := inj_b K hK (show zpowersHom (H K) (b K) (Multiplicative.ofAdd (n : ℤ)) =
      zpowersHom (H K) (b K) (Multiplicative.ofAdd 0) by simp [hpow])
  simp at this
  omega

/-- The isomorphism `⟨c⟩ ≅ ⟨b⟩`, `c^k ↦ b^k`, of Round 41's HNN extension. -/
noncomputable def phi (K : ℕ) (hK : 2 ≤ K) : Subgroup.zpowers (c K) ≃* Subgroup.zpowers (b K) :=
  (MonoidHom.ofInjective (inj_c K hK)).symm.trans (MonoidHom.ofInjective (inj_b K hK))

theorem phi_c (K : ℕ) (hK : 2 ≤ K) :
    (phi K hK ⟨c K, Subgroup.mem_zpowers _⟩ : H K) = b K := by
  have h1 : (MonoidHom.ofInjective (inj_c K hK)).symm
      (⟨c K, Subgroup.mem_zpowers (c K)⟩ : Subgroup.zpowers (c K)) = Multiplicative.ofAdd 1 :=
    (MulEquiv.symm_apply_eq _).2 (Subtype.ext (by
      rw [MonoidHom.ofInjective_apply, zpowersHom_apply, toAdd_ofAdd, zpow_one]))
  have h2 : phi K hK ⟨c K, Subgroup.mem_zpowers _⟩ =
      MonoidHom.ofInjective (inj_b K hK) (Multiplicative.ofAdd 1) :=
    congrArg (MonoidHom.ofInjective (inj_b K hK)) h1
  have h3 : ((MonoidHom.ofInjective (inj_b K hK) (Multiplicative.ofAdd 1)) : H K) = b K := by
    rw [MonoidHom.ofInjective_apply, zpowersHom_apply, toAdd_ofAdd, zpow_one]
  exact (congrArg Subtype.val h2).trans h3

/-- **The Britton step of Round 41's shape-7 criterion in `G' = HNN(H_K, w : c ↦ b)`, for every
`K ≥ 2`, with no hypothesis left** (Mathlib's convention: stable letter `t = w⁻¹`, `t c t⁻¹ = b`).
If `t^j g t^-j = h` with `g, h ∈ H_K`, then `j = 0` and `h = g`; or `g = h = 1`; or `j = 1`,
`g = c^k`, `h = b^k`; or `j = −1`, `g = b^k`, `h = c^k`. -/
theorem shape7_conj_cases_H (K : ℕ) (hK : 2 ≤ K) (j : ℤ) (g h : H K)
    (hgh : t ^ j * of g * (t ^ j)⁻¹ = (of h : HNNExtension (H K) _ _ (phi K hK))) :
    (j = 0 ∧ h = g) ∨ (g = 1 ∧ h = 1) ∨
      (j = 1 ∧ ∃ k : ℤ, g = c K ^ k ∧ h = b K ^ k) ∨
      (j = -1 ∧ ∃ k : ℤ, g = b K ^ k ∧ h = c K ^ k) :=
  KFreeBritton.shape7_conj_cases (c K) (b K) (phi K hK) (phi_c K hK) (zpowers_inf K hK) j g h hgh

end ACResearch.Round43.KFreeTorus

#print axioms ACResearch.Round43.KFreeTorus.torus_rel
#print axioms ACResearch.Round43.KFreeTorus.zpowers_inf
#print axioms ACResearch.Round43.KFreeTorus.c_infinite_order
#print axioms ACResearch.Round43.KFreeTorus.b_infinite_order
#print axioms ACResearch.Round43.KFreeTorus.phi_c
#print axioms ACResearch.Round43.KFreeTorus.shape7_conj_cases_H
