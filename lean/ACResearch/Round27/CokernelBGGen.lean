import ACResearch.Round27.CokernelBG

/-!
# Round 27 (cokernel track): generalized Baumslag lemma

`baumslag_gen`: if `c⁻¹ a c = a²` and `c = g aʲ g⁻¹` for some integer `j` (any power of a
conjugate of `a`), and `a` has finite order, then `a = 1`.

This covers the seven "Baumslag-type" coordinates of AK(3) found in the census
(`experiments/round27_cokernel_bglike.py`): relators `(g xʲ g⁻¹)⁻¹ x (g xʲ g⁻¹) x⁻²` with
`(g, j) = (y, 1)` (the Baumslag–Gersten relator), `(y, 2)`, `(y, 3)`, `(y², 1)`, `(y², 2)`,
`(y², 3)`, `(yxy, 1)`.  For each such coordinate `s`, finite order of the image of `x` in
`Q/⟨⟨φ(s)⟩⟩` forces that image to be `1`, so the cokernel is cyclic and TH05 Theorem 1⁺ applies
(as in `CokernelBG.not_obstructs_of_bg_torsion`; only the BG coordinate has a Lean AC
certificate in this round).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round27.CokernelBGGen

open ACResearch.Round27.CokernelBG

/-- **Generalized Baumslag lemma.** -/
theorem baumslag_gen {G : Type*} [Group G] {a c g : G} (hc : c⁻¹ * a * c = a ^ 2) {j : ℤ}
    (hcg : c = g * a ^ j * g⁻¹) {n : ℕ} (hn : 0 < n) (ha : a ^ n = 1) : a = 1 := by
  have hfin : IsOfFinOrder a := isOfFinOrder_iff_pow_eq_one.mpr ⟨n, hn, ha⟩
  have hNpos : 0 < orderOf a := hfin.orderOf_pos
  have haN : a ^ orderOf a = 1 := pow_orderOf_eq_one a
  have hjN : (a ^ j) ^ orderOf a = 1 := by
    rw [← zpow_natCast, ← zpow_mul, mul_comm, zpow_mul, zpow_natCast, haN, one_zpow]
  have hcN : c ^ orderOf a = 1 := by
    rw [hcg, conj_pow, hjN, mul_one, mul_inv_cancel]
  have h1 : a ^ (2 ^ orderOf a) = a := by
    have := conj_pow_two_pow hc (orderOf a)
    rw [hcN, inv_one, one_mul, mul_one] at this
    exact this.symm
  have h2 : a ^ (2 ^ orderOf a - 1) = 1 := by
    have h3 : a ^ (2 ^ orderOf a - 1) * a = 1 * a := by
      rw [← pow_succ, Nat.sub_add_cancel Nat.one_le_two_pow, h1, one_mul]
    exact mul_right_cancel h3
  have h4 : orderOf a ∣ 2 ^ orderOf a - 1 := orderOf_dvd_of_pow_eq_one h2
  exact orderOf_eq_one_iff.mp (eq_one_of_dvd_two_pow_sub_one hNpos h4)

/-- The original lemma is the case `j = -1`. -/
example {G : Type*} [Group G] {a c g : G} (hc : c⁻¹ * a * c = a ^ 2)
    (hcg : c = g * a⁻¹ * g⁻¹) {n : ℕ} (hn : 0 < n) (ha : a ^ n = 1) : a = 1 :=
  baumslag_gen hc (j := -1) (by rw [hcg, zpow_neg_one]) hn ha

#print axioms baumslag_gen

end ACResearch.Round27.CokernelBGGen
