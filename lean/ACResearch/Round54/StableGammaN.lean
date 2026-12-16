/-
Round 54 `stable` (research/round-54-stable.md, section 2): the certificate degree of the chain spines P_V.

Γ_n = ⟨a, b, t | a², b², b t⁻ⁿ a b tⁿ⁺¹ a⟩ (Round 53 §3.5).  Write u = b a.

* `conj_u`: the relator says t⁻ⁿ u tⁿ = t u⁻¹ (in any group, given a² = b² = 1).
* `commute_pow`: hence t^{2n+1} commutes with u (conjugation by tⁿ twice).
* `t_eq_sq_of_coprime`: if t^k = 1 for some k prime to 2n + 1, then t = u².
* `coprime_orderOf_perm`: a permutation of a finite set with fewer points than every prime factor of 2n + 1 has
  order prime to 2n + 1.
* `supp_of_low_index`: if `H` supplements K = ⟨⟨t (b a)⁻²⟩⟩ (i.e. `H` maps onto Γ/K, which is ℤ/2 ∗ ℤ/2 for Γ_n),
  then `H` supplements every subgroup whose index is smaller than every prime factor of 2n + 1.
* `degree_eq_least_prime`: with a split dihedral quotient on q points, q the least prime factor of 2n + 1, the
  least certificate degree is exactly q (via Round 53's `degree_eq_of_dihedral`).
* `chain_relator`: the face relations of the chain spine P_V (m = V − 4 rungs, tree gauge) force
  e₄ = t^{-(m+3)} and the Γ_{m+3} relator for a = e₁, b = e₂, t = H₁ (the Tietze computation of §2.2, uniform in m).
* `exists_large_least_prime`: for every N there is n ≥ 3 with every prime factor of 2n + 1 larger than N.

No sorry, no native_decide.
-/
import ACResearch.Round53.StableDihedral
import Mathlib.Data.Nat.Prime.Factorial
import Mathlib.Data.Fintype.Perm
import Mathlib.GroupTheory.OrderOfElement
import Mathlib.Data.Int.GCD

namespace ACResearch.Round54.StableGammaN

open ACResearch.Round52.StableDegree

section Core

variable {G : Type*} [Group G]

/-- **The relator as a conjugation.**  With `a² = b² = 1`, the relator `b t⁻ⁿ a b tⁿ⁺¹ a = 1` says
`t⁻ⁿ (b a) tⁿ = t (b a)⁻¹`. -/
theorem conj_u (a b t : G) (n : ℕ) (ha : a * a = 1) (hb : b * b = 1)
    (hr : b * (t ^ n)⁻¹ * a * b * t ^ (n + 1) * a = 1) :
    (t ^ n)⁻¹ * (b * a) * t ^ n = t * (b * a)⁻¹ := by
  have hai : a⁻¹ = a := inv_eq_of_mul_eq_one_right ha
  have hbi : b⁻¹ = b := inv_eq_of_mul_eq_one_right hb
  have e : (t ^ n)⁻¹ * (b⁻¹ * a⁻¹) * t ^ n * (b⁻¹ * a⁻¹) * t⁻¹ =
      t * a * (b * (t ^ n)⁻¹ * a * b * t ^ (n + 1) * a)⁻¹ * a⁻¹ * t⁻¹ := by group
  rw [hr, hai, hbi] at e
  have e2 : (t ^ n)⁻¹ * (b * a) * t ^ n * (b * a) * t⁻¹ = 1 := by
    rw [e, inv_one, mul_one, mul_assoc t a a, ha, mul_one, mul_inv_cancel]
  calc (t ^ n)⁻¹ * (b * a) * t ^ n
      = ((t ^ n)⁻¹ * (b * a) * t ^ n * (b * a) * t⁻¹) * (t * (b * a)⁻¹) := by group
    _ = t * (b * a)⁻¹ := by rw [e2, one_mul]

/-- **t^{2n+1} centralises u = b a.** -/
theorem commute_pow (a b t : G) (n : ℕ) (ha : a * a = 1) (hb : b * b = 1)
    (hr : b * (t ^ n)⁻¹ * a * b * t ^ (n + 1) * a = 1) :
    Commute (t ^ (2 * n + 1)) (b * a) := by
  set u := b * a with hu
  have h1 : (t ^ n)⁻¹ * u * t ^ n = t * u⁻¹ := conj_u a b t n ha hb hr
  have h2 : (t ^ n)⁻¹ * (t * u⁻¹) * t ^ n = t * u * t⁻¹ := by
    calc (t ^ n)⁻¹ * (t * u⁻¹) * t ^ n = t * ((t ^ n)⁻¹ * u * t ^ n)⁻¹ := by group
      _ = t * (t * u⁻¹)⁻¹ := by rw [h1]
      _ = t * u * t⁻¹ := by group
  have h3 : (t ^ (2 * n + 1))⁻¹ * u * t ^ (2 * n + 1) = u := by
    calc (t ^ (2 * n + 1))⁻¹ * u * t ^ (2 * n + 1)
        = t⁻¹ * ((t ^ n)⁻¹ * ((t ^ n)⁻¹ * u * t ^ n) * t ^ n) * t := by group
      _ = t⁻¹ * ((t ^ n)⁻¹ * (t * u⁻¹) * t ^ n) * t := by rw [h1]
      _ = t⁻¹ * (t * u * t⁻¹) * t := by rw [h2]
      _ = u := by group
  show t ^ (2 * n + 1) * u = u * t ^ (2 * n + 1)
  calc t ^ (2 * n + 1) * u = t ^ (2 * n + 1) * ((t ^ (2 * n + 1))⁻¹ * u * t ^ (2 * n + 1)) := by
        rw [h3]
    _ = u * t ^ (2 * n + 1) := by group

/-- **The key step.**  If `t` has an order prime to `2n + 1` (`t^k = 1`, `gcd(2n+1, k) = 1`), then `t = (b a)²`. -/
theorem t_eq_sq_of_coprime (a b t : G) (n : ℕ) (ha : a * a = 1) (hb : b * b = 1)
    (hr : b * (t ^ n)⁻¹ * a * b * t ^ (n + 1) * a = 1) (k : ℕ) (hk : t ^ k = 1)
    (hcop : Nat.Coprime (2 * n + 1) k) : t = (b * a) ^ 2 := by
  set u := b * a with hu
  -- Bézout: 1 = (2n+1) A + k B
  have hbez : ((Nat.gcd (2 * n + 1) k : ℕ) : ℤ) =
      ((2 * n + 1 : ℕ) : ℤ) * Nat.gcdA (2 * n + 1) k + (k : ℤ) * Nat.gcdB (2 * n + 1) k :=
    Nat.gcd_eq_gcd_ab _ _
  rw [hcop] at hbez
  have ht : t = (t ^ (2 * n + 1)) ^ (Nat.gcdA (2 * n + 1) k) := by
    calc t = t ^ ((1 : ℕ) : ℤ) := by simp
      _ = t ^ (((2 * n + 1 : ℕ) : ℤ) * Nat.gcdA (2 * n + 1) k + (k : ℤ) * Nat.gcdB (2 * n + 1) k) := by
          rw [hbez]
      _ = (t ^ (2 * n + 1)) ^ (Nat.gcdA (2 * n + 1) k) * (t ^ k) ^ (Nat.gcdB (2 * n + 1) k) := by
          rw [zpow_add, zpow_mul, zpow_mul, zpow_natCast, zpow_natCast]
      _ = (t ^ (2 * n + 1)) ^ (Nat.gcdA (2 * n + 1) k) := by rw [hk, one_zpow, mul_one]
  have hc : Commute t u := by
    rw [ht]
    exact (commute_pow a b t n ha hb hr).zpow_left _
  have hcn : (t ^ n)⁻¹ * u * t ^ n = u := by
    rw [mul_assoc, ← (hc.pow_left n).eq, ← mul_assoc, inv_mul_cancel, one_mul]
  have h1 : (t ^ n)⁻¹ * u * t ^ n = t * u⁻¹ := conj_u a b t n ha hb hr
  rw [hcn] at h1
  -- h1 : u = t * u⁻¹
  calc t = (t * u⁻¹) * u := by group
    _ = u * u := by rw [← h1]
    _ = u ^ 2 := by rw [sq]

end Core

section Perm

/-- A permutation of a finite set with fewer points than every prime factor of `2n + 1` has order prime to
`2n + 1`: its order divides `(card X)!`, which no such prime divides. -/
theorem coprime_orderOf_perm {X : Type*} [Fintype X] [DecidableEq X] (n : ℕ)
    (hX : ∀ r : ℕ, r.Prime → r ∣ 2 * n + 1 → Fintype.card X < r) (σ : Equiv.Perm X) :
    Nat.Coprime (2 * n + 1) (orderOf σ) := by
  apply Nat.coprime_of_dvd
  intro r hr hr1 hr2
  have hfac : r ∣ (Fintype.card X).factorial := by
    have := orderOf_dvd_card (x := σ)
    rw [Fintype.card_perm] at this
    exact dvd_trans hr2 this
  have hle : r ≤ Fintype.card X := (Nat.Prime.dvd_factorial hr).1 hfac
  exact absurd (hX r hr hr1) (not_lt.2 hle)

end Perm

section Degree

variable {G : Type} [Group G]

/-- **Low-index subgroups are supplemented.**  Let `a, b, t` satisfy the relations of Γ_n and let
`K = ⟨⟨t (b a)⁻²⟩⟩`.  If `H K = G` (for `G = Γ_n`: `H` maps onto Γ_n / K ≅ ℤ/2 ∗ ℤ/2), then `H` supplements every
subgroup of finite index smaller than every prime factor of `2n + 1`. -/
theorem supp_of_low_index (H : Subgroup G) (a b t : G) (n : ℕ) (ha : a * a = 1) (hb : b * b = 1)
    (hr : b * (t ^ n)⁻¹ * a * b * t ^ (n + 1) * a = 1)
    (hHK : ∀ g : G, ∃ h ∈ H, ∃ k ∈ Subgroup.normalClosure ({t * ((b * a) ^ 2)⁻¹} : Set G), g = h * k)
    (L : Subgroup G) (hL0 : L.index ≠ 0) (hLr : ∀ r : ℕ, r.Prime → r ∣ 2 * n + 1 → L.index < r) :
    Supp H L := by
  classical
  have : L.FiniteIndex := ⟨hL0⟩
  let _ : Fintype (G ⧸ L) := Fintype.ofFinite _
  let ρ : G →* Equiv.Perm (G ⧸ L) := MulAction.toPermHom G (G ⧸ L)
  have hcard : Fintype.card (G ⧸ L) = L.index := by
    rw [Subgroup.index_eq_card, Nat.card_eq_fintype_card]
  have hX : ∀ r : ℕ, r.Prime → r ∣ 2 * n + 1 → Fintype.card (G ⧸ L) < r := by
    intro r hr hr1; rw [hcard]; exact hLr r hr hr1
  have hcop := coprime_orderOf_perm n hX (ρ t)
  have ha' : ρ a * ρ a = 1 := by rw [← map_mul, ha, map_one]
  have hb' : ρ b * ρ b = 1 := by rw [← map_mul, hb, map_one]
  have hr' : ρ b * (ρ t ^ n)⁻¹ * ρ a * ρ b * ρ t ^ (n + 1) * ρ a = 1 := by
    have h := congrArg ρ hr
    simp only [map_mul, map_inv, map_pow, map_one] at h
    exact h
  have hsq := t_eq_sq_of_coprime (ρ a) (ρ b) (ρ t) n ha' hb' hr' (orderOf (ρ t)) (pow_orderOf_eq_one _) hcop
  have hc : t * ((b * a) ^ 2)⁻¹ ∈ ρ.ker := by
    rw [MonoidHom.mem_ker, map_mul, map_inv, map_pow, map_mul, ← hsq, mul_inv_cancel]
  have hK : Subgroup.normalClosure ({t * ((b * a) ^ 2)⁻¹} : Set G) ≤ ρ.ker :=
    Subgroup.normalClosure_le_normal (Set.singleton_subset_iff.2 hc)
  have hkerL : ρ.ker ≤ L := by
    intro g hg
    rw [MonoidHom.mem_ker] at hg
    have h1 : g • (QuotientGroup.mk 1 : G ⧸ L) = QuotientGroup.mk 1 := by
      have := congrArg (fun σ : Equiv.Perm (G ⧸ L) => σ (QuotientGroup.mk 1)) hg
      simpa [ρ, MulAction.toPermHom_apply] using this
    rw [MulAction.Quotient.smul_mk, smul_eq_mul, mul_one, QuotientGroup.eq] at h1
    simpa using h1
  intro g
  obtain ⟨h, hh, k, hk, rfl⟩ := hHK g
  exact ⟨h, hh, k, hkerL (hK hk), rfl⟩

/-- **The least certificate degree of a Γ_n-type pair is the least prime factor `q` of `2n + 1`.**  Hypotheses: the
relations of Γ_n for `a, b, t ∈ G`, `H K = G` for `K = ⟨⟨t (b a)⁻²⟩⟩`, `q` prime dividing `2n + 1` and at most every
prime factor of `2n + 1`, and a surjection `φ : G ↠ D_q` with `φ(H) ⊆ {1, sr i}`.  Then split finite `G`-sets with at
most `N` points exist iff `q ≤ N`. -/
theorem degree_eq_least_prime (H : Subgroup G) (a b t : G) (n : ℕ) (ha : a * a = 1) (hb : b * b = 1)
    (hr : b * (t ^ n)⁻¹ * a * b * t ^ (n + 1) * a = 1)
    (hHK : ∀ g : G, ∃ h ∈ H, ∃ k ∈ Subgroup.normalClosure ({t * ((b * a) ^ 2)⁻¹} : Set G), g = h * k)
    (q : ℕ) (hq : q.Prime) (hqd : q ∣ 2 * n + 1) (hqmin : ∀ r : ℕ, r.Prime → r ∣ 2 * n + 1 → q ≤ r)
    (φ : G →* DihedralGroup q) (hφ : Function.Surjective φ) (i : ZMod q)
    (hH : ∀ h ∈ H, φ h = 1 ∨ φ h = DihedralGroup.sr i) (N : ℕ) :
    (∃ (Y : Type) (_ : MulAction G Y), Finite Y ∧ Nat.card Y ≤ N ∧ IsSplit H Y) ↔ q ≤ N := by
  have hq3 : 3 ≤ q := by
    rcases hq.eq_two_or_odd' with h2 | hodd
    · exfalso
      rw [h2] at hqd
      omega
    · have := hq.two_le
      rcases hodd with ⟨j, hj⟩
      omega
  apply ACResearch.Round53.StableDihedral.degree_eq_of_dihedral hq3 φ hφ H i hH
  intro L hL0 hLq
  exact supp_of_low_index H a b t n ha hb hr hHK L hL0 (fun r hr hr1 => lt_of_lt_of_le hLq (hqmin r hr hr1))

end Degree

section Chain

/-! **The Tietze computation for the chain spines, uniform in the number m of rungs.**  In the tree gauge
(e₀ = e₃ = H₀ = D_k = 1) the faces of P_V (V = m + 4; research/round-54-stable.md §2.2) read
  F₁ = e₁², F₂ = e₂² (twisted), Q₀ = H₁ B₀, Q_k = B_{k−1} B_k (1 ≤ k < m), F_end = B_{m−1} L⁻¹ (m ≥ 1) or H₁ L⁻¹
  (m = 0), F_head = e₂ e₄ e₁ e₂⁻¹ H₁ e₄⁻¹ e₁⁻¹, and the long face
  F_long = Z₀ ⋯ Z_{m−1} L^{2ε} Z′_{m−1}⁻¹ ⋯ Z′₀⁻¹ H₁⁻¹ e₄⁻¹, Z_k = B_k (k even) or 1, Z′_k = B_k (k odd) or 1,
  ε = (−1)^{m+1}.
With B_{−1} := H₁ the chain relations give B_k = H₁^{(−1)^{k+1}}; we encode this by `B k = H₁ ^ (-1)^(k+1)` and
`L = H₁ ^ (-1)^m` (what Q₀, Q_k and F_end force), and compute the long face. -/

variable {G : Type*} [Group G]

/-- the product `Z₀ ⋯ Z_{j−1}` of the down-going chain edges: `Z_k = B_k = t⁻¹` for even `k`, `Z_k = D_k = 1` for
odd `k` -/
def downProd (t : G) : ℕ → G
  | 0 => 1
  | j + 1 => downProd t j * (if j % 2 = 0 then t⁻¹ else 1)

/-- the product `Z′_{j−1}⁻¹ ⋯ Z′₀⁻¹` of the up-going chain edges: `Z′_k = B_k = t` for odd `k`, `Z′_k = D_k = 1`
for even `k` -/
def upProd (t : G) : ℕ → G
  | 0 => 1
  | j + 1 => (if j % 2 = 1 then t⁻¹ else 1) * upProd t j

theorem downProd_eq (t : G) (j : ℕ) : downProd t j = (t ^ ((j + 1) / 2))⁻¹ := by
  induction j with
  | zero => simp [downProd]
  | succ j ih =>
    rw [downProd, ih]
    rcases Nat.even_or_odd j with ⟨c, hc⟩ | ⟨c, hc⟩
    · subst hc
      have h1 : (c + c) % 2 = 0 := by omega
      have h2 : (c + c + 1 + 1) / 2 = c + 1 := by omega
      have h3 : (c + c + 1) / 2 = c := by omega
      simp only [h1, ↓reduceIte, h2, h3, pow_succ', mul_inv_rev]
    · subst hc
      have h1 : (2 * c + 1) % 2 = 1 := by omega
      have h2 : (2 * c + 1 + 1 + 1) / 2 = c + 1 := by omega
      have h3 : (2 * c + 1 + 1) / 2 = c + 1 := by omega
      simp only [h1, one_ne_zero, ↓reduceIte, h2, h3, mul_one]

theorem upProd_eq (t : G) (j : ℕ) : upProd t j = (t ^ (j / 2))⁻¹ := by
  induction j with
  | zero => simp [upProd]
  | succ j ih =>
    rw [upProd, ih]
    rcases Nat.even_or_odd j with ⟨c, hc⟩ | ⟨c, hc⟩
    · subst hc
      have h1 : (c + c) % 2 = 0 := by omega
      have h2 : (c + c + 1) / 2 = c := by omega
      have h3 : (c + c) / 2 = c := by omega
      simp only [h1, zero_ne_one, ↓reduceIte, h2, h3, one_mul]
    · subst hc
      have h1 : (2 * c + 1) % 2 = 1 := by omega
      have h2 : (2 * c + 1 + 1) / 2 = c + 1 := by omega
      have h3 : (2 * c + 1) / 2 = c := by omega
      simp only [h1, ↓reduceIte, h2, h3, pow_succ, mul_inv_rev]

/-- The loop `L = t^{(−1)^m}` is run through twice with sign `ε = (−1)^{m+1}`: `L^{2ε} = t⁻²` for every `m`. -/
theorem loop_sq (t : G) (m : ℕ) : (t ^ ((-1 : ℤ) ^ m)) ^ (2 * (-1 : ℤ) ^ (m + 1)) = (t ^ 2)⁻¹ := by
  rw [← zpow_mul]
  have h : (-1 : ℤ) ^ m * (2 * (-1 : ℤ) ^ (m + 1)) = -2 := by
    rw [pow_succ]
    rcases neg_one_pow_eq_or ℤ m with h | h <;> rw [h] <;> ring
  rw [h, zpow_neg]
  norm_cast

/-- **Γ(P_V) ≅ Γ_{V−1}: the relator.**  In any group, if the long face of P_V (m = V − 4 rungs) holds with
`B_k = t^{(−1)^{k+1}}`, `L = t^{(−1)^m}` and `t = H₁`, then `e₄ = t^{−(m+3)}`; with the head face
`e₂ e₄ e₁ e₂⁻¹ t e₄⁻¹ e₁⁻¹ = 1` and `e₁² = e₂² = 1` this is the relator of Γ_{m+3} for `a = e₁`, `b = e₂`. -/
theorem chain_relator (e₁ e₂ e₄ t : G) (m : ℕ) (h1 : e₁ * e₁ = 1) (h2 : e₂ * e₂ = 1)
    (hlong : downProd t m * (t ^ ((-1 : ℤ) ^ m)) ^ (2 * (-1 : ℤ) ^ (m + 1)) * upProd t m * t⁻¹ * e₄⁻¹ = 1)
    (hhead : e₂ * e₄ * e₁ * e₂⁻¹ * t * e₄⁻¹ * e₁⁻¹ = 1) :
    e₄ = (t ^ (m + 3))⁻¹ ∧ e₂ * (t ^ (m + 3))⁻¹ * e₁ * e₂ * t ^ (m + 3 + 1) * e₁ = 1 := by
  have hX := mul_inv_eq_one.1 hlong
  rw [downProd_eq, upProd_eq, loop_sq] at hX
  have he4' : e₄ = (t ^ (m + 3))⁻¹ := by
    rw [← hX, show m + 3 = (m + 1) / 2 + m / 2 + 3 by omega, pow_add, pow_add]
    group
  refine ⟨he4', ?_⟩
  have h1i : e₁⁻¹ = e₁ := inv_eq_of_mul_eq_one_right h1
  have h2i : e₂⁻¹ = e₂ := inv_eq_of_mul_eq_one_right h2
  rw [he4', h1i, h2i] at hhead
  calc e₂ * (t ^ (m + 3))⁻¹ * e₁ * e₂ * t ^ (m + 3 + 1) * e₁
      = e₂ * (t ^ (m + 3))⁻¹ * e₁ * e₂ * t * (t ^ (m + 3))⁻¹⁻¹ * e₁ := by group
    _ = 1 := hhead

end Chain

section Unbounded

/-- For every `N` there is `n ≥ 3` such that every prime factor of `2n + 1` exceeds `N` (take `2n + 1` prime). -/
theorem exists_large_least_prime (N : ℕ) :
    ∃ n : ℕ, 3 ≤ n ∧ (2 * n + 1).Prime ∧ ∀ r : ℕ, r.Prime → r ∣ 2 * n + 1 → N < r := by
  obtain ⟨p, hp1, hp⟩ := Nat.exists_infinite_primes (N + 8)
  have hodd : p % 2 = 1 := by
    rcases hp.eq_two_or_odd with h | h
    · omega
    · exact h
  refine ⟨p / 2, by omega, ?_, ?_⟩
  · have : 2 * (p / 2) + 1 = p := by omega
    rw [this]; exact hp
  · intro r hr hrd
    have : 2 * (p / 2) + 1 = p := by omega
    rw [this] at hrd
    have := (Nat.prime_dvd_prime_iff_eq hr hp).1 hrd
    omega

end Unbounded

#print axioms conj_u
#print axioms commute_pow
#print axioms t_eq_sq_of_coprime
#print axioms coprime_orderOf_perm
#print axioms supp_of_low_index
#print axioms degree_eq_least_prime
#print axioms downProd_eq
#print axioms upProd_eq
#print axioms loop_sq
#print axioms chain_relator
#print axioms exists_large_least_prime

end ACResearch.Round54.StableGammaN
