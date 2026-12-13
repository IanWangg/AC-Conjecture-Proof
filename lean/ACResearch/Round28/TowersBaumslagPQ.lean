import Mathlib

/-!
# Round 28 (towers track): a Baumslag lemma for BS(p, p+1)-type relations

`baumslag_pq`: in any group, if `c⁻¹ aᵖ c = aᵖ⁺¹`, `c = g aʲ g⁻¹` for some `g` and some `j : ℤ`,
and `a` has finite order, then `a = 1`.

For `p = 1` this is Round 27's `CokernelBGGen.baumslag_gen`.  The cases `p = 2, 3` cover the new
generalized Baumslag-type coordinates of AK(3) found in the cap-24 census
(`experiments/round28_towers_bgpq.py`): relators `c⁻¹ xᵖ c x⁻⁽ᵖ⁺¹⁾` with `c = g xʲ g⁻¹`, e.g.
`XXXXYXyxxxYxy` (`(p, j) = (3, -1)`, `g = y`) and `XXXYXXyxxYxxy` (`(p, j) = (2, -2)`), and
the `(2,3)`-type coordinates of P1 and P2.

Number theory: `n ∣ (p+1)ⁿ - pⁿ → n = 1` (smallest prime factor argument).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round28.TowersBaumslagPQ

/-- If `n ∣ (p+1)ⁿ - pⁿ` (and `n > 0`) then `n = 1`. -/
theorem eq_one_of_dvd_succ_pow_sub_pow {n p : ℕ} (hn : 0 < n) (h : n ∣ (p + 1) ^ n - p ^ n) :
    n = 1 := by
  by_contra hne
  have hp : n.minFac.Prime := Nat.minFac_prime hne
  set l := n.minFac with hldef
  have hln : l ∣ n := Nat.minFac_dvd n
  have hl2 : l ∣ (p + 1) ^ n - p ^ n := dvd_trans hln h
  have hle : p ^ n ≤ (p + 1) ^ n := Nat.pow_le_pow_left (Nat.le_succ p) n
  have := Fact.mk hp
  have hz : ((p : ZMod l) + 1) ^ n = (p : ZMod l) ^ n := by
    have : (((p + 1) ^ n - p ^ n : ℕ) : ZMod l) = 0 := (ZMod.natCast_eq_zero_iff _ _).mpr hl2
    rw [Nat.cast_sub hle, Nat.cast_pow, Nat.cast_pow, Nat.cast_add, Nat.cast_one,
      sub_eq_zero] at this
    exact this
  have hn0 : n ≠ 0 := Nat.pos_iff_ne_zero.mp hn
  -- `p ≢ 0`
  have hp0 : (p : ZMod l) ≠ 0 := by
    intro h0
    rw [h0, zero_add, one_pow, zero_pow hn0] at hz
    exact one_ne_zero hz
  -- `p + 1 ≢ 0`
  have hp1 : (p : ZMod l) + 1 ≠ 0 := by
    intro h0
    rw [h0, zero_pow hn0] at hz
    exact hp0 (pow_eq_zero_iff hn0 |>.mp hz.symm)
  set u : ZMod l := ((p : ZMod l) + 1) * (p : ZMod l)⁻¹ with hudef
  have hu0 : u ≠ 0 := mul_ne_zero hp1 (inv_ne_zero hp0)
  have hun : u ^ n = 1 := by
    rw [hudef, mul_pow, hz, inv_pow, mul_inv_cancel₀ (pow_ne_zero n hp0)]
  have hdn : orderOf u ∣ n := orderOf_dvd_of_pow_eq_one hun
  have hdl : orderOf u ∣ l - 1 := ZMod.orderOf_dvd_card_sub_one hu0
  have hd1 : orderOf u = 1 := by
    by_contra hd
    have hq := Nat.minFac_prime hd
    have hqd := Nat.minFac_dvd (orderOf u)
    have hle' : l ≤ (orderOf u).minFac :=
      Nat.minFac_le_of_dvd hq.two_le (dvd_trans hqd hdn)
    have hl1 : 0 < l - 1 := by have := hp.two_le; omega
    have := Nat.le_of_dvd hl1 (dvd_trans hqd hdl)
    omega
  have hu1 : u = 1 := orderOf_eq_one_iff.mp hd1
  have : (p : ZMod l) + 1 = (p : ZMod l) := by
    have h2 : u * (p : ZMod l) = (p : ZMod l) + 1 := by
      rw [hudef, mul_assoc, inv_mul_cancel₀ hp0, mul_one]
    rw [hu1, one_mul] at h2
    exact h2.symm
  have : (1 : ZMod l) = 0 := by
    have h3 := congrArg (fun z => z - (p : ZMod l)) this
    simp at h3
  exact one_ne_zero this

theorem conj_pow'' {G : Type*} [Group G] (c a : G) (k : ℕ) :
    (c⁻¹ * a * c) ^ k = c⁻¹ * a ^ k * c := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, ih, pow_succ]
    simp only [mul_assoc, mul_inv_cancel_left]

/-- Iterating `c⁻¹ aᵖ c = aᵖ⁺¹`: `c⁻ᵏ a^(pᵏ) cᵏ = a^((p+1)ᵏ)`. -/
theorem conj_pow_pq {G : Type*} [Group G] {a c : G} {p : ℕ}
    (hc : c⁻¹ * a ^ p * c = a ^ (p + 1)) (k : ℕ) :
    (c ^ k)⁻¹ * a ^ (p ^ k) * c ^ k = a ^ ((p + 1) ^ k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h1 : (c ^ k)⁻¹ * a ^ (p ^ k * p) * c ^ k = (a ^ p) ^ ((p + 1) ^ k) := by
      rw [pow_mul, ← conj_pow'' (c ^ k) (a ^ (p ^ k)) p, ih, ← pow_mul, ← pow_mul, mul_comm]
    calc (c ^ (k + 1))⁻¹ * a ^ (p ^ (k + 1)) * c ^ (k + 1)
        = c⁻¹ * ((c ^ k)⁻¹ * a ^ (p ^ k * p) * c ^ k) * c := by
          rw [pow_succ c k, mul_inv_rev, pow_succ p k]; simp only [mul_assoc]
      _ = c⁻¹ * (a ^ p) ^ ((p + 1) ^ k) * c := by rw [h1]
      _ = (c⁻¹ * a ^ p * c) ^ ((p + 1) ^ k) := (conj_pow'' c (a ^ p) _).symm
      _ = a ^ ((p + 1) ^ (k + 1)) := by rw [hc, ← pow_mul, pow_succ, mul_comm]

/-- **Baumslag lemma for BS(p, p+1)-type relations (Lemma B″).** -/
theorem baumslag_pq {G : Type*} [Group G] {a c g : G} {p : ℕ}
    (hc : c⁻¹ * a ^ p * c = a ^ (p + 1)) {j : ℤ} (hcg : c = g * a ^ j * g⁻¹)
    {n : ℕ} (hn : 0 < n) (ha : a ^ n = 1) : a = 1 := by
  have hfin : IsOfFinOrder a := isOfFinOrder_iff_pow_eq_one.mpr ⟨n, hn, ha⟩
  have hNpos : 0 < orderOf a := hfin.orderOf_pos
  have haN : a ^ orderOf a = 1 := pow_orderOf_eq_one a
  have hjN : (a ^ j) ^ orderOf a = 1 := by
    rw [← zpow_natCast, ← zpow_mul, mul_comm, zpow_mul, zpow_natCast, haN, one_zpow]
  have hcN : c ^ orderOf a = 1 := by
    rw [hcg, conj_pow, hjN, mul_one, mul_inv_cancel]
  have h1 : a ^ (p ^ orderOf a) = a ^ ((p + 1) ^ orderOf a) := by
    have := conj_pow_pq hc (orderOf a)
    rw [hcN, inv_one, one_mul, mul_one] at this
    exact this
  have hle : p ^ orderOf a ≤ (p + 1) ^ orderOf a := Nat.pow_le_pow_left (Nat.le_succ p) _
  have h2 : a ^ ((p + 1) ^ orderOf a - p ^ orderOf a) = 1 := by
    have h3 : a ^ ((p + 1) ^ orderOf a - p ^ orderOf a) * a ^ (p ^ orderOf a) =
        1 * a ^ (p ^ orderOf a) := by
      rw [← pow_add, Nat.sub_add_cancel hle, ← h1, one_mul]
    exact mul_right_cancel h3
  have h4 : orderOf a ∣ (p + 1) ^ orderOf a - p ^ orderOf a := orderOf_dvd_of_pow_eq_one h2
  exact orderOf_eq_one_iff.mp (eq_one_of_dvd_succ_pow_sub_pow hNpos h4)

/-- The `(q, p)` orientation `c⁻¹ aᵖ⁺¹ c = aᵖ` reduces to `baumslag_pq` with `c⁻¹`. -/
theorem baumslag_qp {G : Type*} [Group G] {a c g : G} {p : ℕ}
    (hc : c⁻¹ * a ^ (p + 1) * c = a ^ p) {j : ℤ} (hcg : c = g * a ^ j * g⁻¹)
    {n : ℕ} (hn : 0 < n) (ha : a ^ n = 1) : a = 1 := by
  have hc' : (c⁻¹)⁻¹ * a ^ p * c⁻¹ = a ^ (p + 1) := by
    rw [inv_inv, ← hc]; group
  have hcg' : c⁻¹ = g * a ^ (-j) * g⁻¹ := by
    rw [hcg]; group
  exact baumslag_pq hc' hcg' hn ha

/-- Sanity check: `p = 1` recovers the Round 27 generalized Baumslag lemma. -/
example {G : Type*} [Group G] {a c g : G} (hc : c⁻¹ * a * c = a ^ 2) {j : ℤ}
    (hcg : c = g * a ^ j * g⁻¹) {n : ℕ} (hn : 0 < n) (ha : a ^ n = 1) : a = 1 :=
  baumslag_pq (p := 1) (by simpa using hc) hcg hn ha

/-- The arithmetic is sharp without `q = p + 1`: for `c⁻¹ a c = a³` the order-2 case survives
(`2 ∣ 3² - 1`), so `BS(1,3)`-type coordinates would only give `a² = 1`. -/
example : (2 : ℕ) ∣ 3 ^ 2 - 1 ^ 2 := by decide

#print axioms eq_one_of_dvd_succ_pow_sub_pow
#print axioms conj_pow_pq
#print axioms baumslag_pq
#print axioms baumslag_qp

end ACResearch.Round28.TowersBaumslagPQ
