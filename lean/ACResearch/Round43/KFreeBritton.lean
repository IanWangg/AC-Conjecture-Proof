import ACResearch.Round38.UniformLocal
import Mathlib.GroupTheory.HNNExtension

/-!
# Round 43 (`kfree`): the Britton core of the shape-7 theorem

Round 41 (`research/round-41-kfree.md`, §2) separates all 37 shape-7 questions for every `K` by a
Bass–Serre argument:

1. `W = x^K y⁻² x⁻¹ y² x^-K x y⁻² x⁻¹ y²` equals `x^K b⁻¹ x^(1-K) b⁻¹` with `w = y²`, `b = w⁻¹ x w`
   (`W_shape7_factor`, `toF2_shape7`);
2. `G' = HNN(H, w : c ↦ b)` with `H = ⟨c, b | c^K = b c^(K-1) b⟩`;
3. `H ≅ ⟨s, c | s² = c^(2K-1)⟩` via `s = b c^(K-1)` (`torus_rel_iff`: the two relations correspond);
4. the conjugacy criterion: for `g, h ∈ H` and `h = w^j g w^-j` in `G'`, Britton's lemma and
   `⟨b⟩ ∩ ⟨c⟩ = 1` allow only `j = 0`, or `g = h = 1`, or `j = ±1` with `g ∈ ⟨c⟩` (resp. `⟨b⟩`)
   and `h` its image.

This file proves item 1, item 3 (as an equivalence of relations in any group) and item 4 for an
arbitrary HNN extension `HNNExtension G A B φ` with `A ⊓ B = ⊥`, from Mathlib's Britton lemma
`HNNExtension.ReducedWord.toList_eq_nil_of_mem_of_range` (`britton_pinch`, `conj_tpow_eq_one`,
`conj_tpow_cases`), and specialises it to `A = ⟨c⟩`, `B = ⟨b⟩`, `φ c = b` (`shape7_conj_cases`).

Not formalised here (stated as open in the Round 43 report): the identification of `G_K` with the
amalgam `G' *_{⟨y²⟩} ⟨y⟩` and of `G'` with the HNN extension of `H` (Tietze moves on
presentations), the fact `⟨b⟩ ∩ ⟨c⟩ = 1` in the torus-knot group `H` (it enters below as the
hypothesis `A ⊓ B = ⊥`), and the amalgam conjugacy theorem (Magnus–Karrass–Solitar 4.6 /
Collins), which Mathlib does not have.
-/

namespace ACResearch.Round43.KFreeBritton

open HNNExtension HNNExtension.NormalWord

section Britton

variable {G : Type*} [Group G] {A B : Subgroup G} {φ : A ≃* B}

/-- The letter list `(u,1)^n (u,g) (-u,1)^(n+1)`, i.e. the word `T^(n+1) g T^-(n+1)` with
`T = t^u`. -/
def pinchList (u : ℤˣ) (n : ℕ) (g : G) : List (ℤˣ × G) :=
  List.replicate n (u, 1) ++ (u, g) :: List.replicate (n + 1) (-u, 1)

/-- If `g ∉ toSubgroup A B u` the list has no pinch, so it is a Mathlib `ReducedWord`. -/
theorem pinchList_chain (u : ℤˣ) (n : ℕ) (g : G) (hg : g ∉ toSubgroup A B u) :
    (pinchList u n g).IsChain (fun a b => a.2 ∈ toSubgroup A B a.1 → a.1 = b.1) := by
  unfold pinchList
  refine List.IsChain.append ?_ ?_ ?_
  · exact List.isChain_replicate_of_rel _ (fun _ => rfl)
  · refine List.isChain_cons.2 ⟨?_, List.isChain_replicate_of_rel _ (fun _ => rfl)⟩
    intro y _ h
    exact absurd h hg
  · intro x hx y hy
    have hx' : x = (u, 1) := by
      rcases n with _ | n
      · simp at hx
      · simp [List.getLast?_replicate] at hx
        exact hx.symm
    subst hx'
    simp at hy
    subst hy
    intro _
    rfl

/-- The reduced word `T^(n+1) g T^-(n+1)` (`T = t^u`) for `g ∉ toSubgroup A B u`. -/
def pinchWord (u : ℤˣ) (n : ℕ) (g : G) (hg : g ∉ toSubgroup A B u) : ReducedWord G A B where
  head := 1
  toList := pinchList u n g
  chain := pinchList_chain u n g hg

theorem pinchWord_prod (u : ℤˣ) (n : ℕ) (g : G) (hg : g ∉ toSubgroup A B u) :
    (pinchWord u n g hg).prod φ =
      (t ^ (u : ℤ)) ^ (n + 1) * of g * ((t ^ (u : ℤ)) ^ (n + 1))⁻¹ := by
  simp only [ReducedWord.prod, pinchWord, pinchList, List.map_append, List.map_replicate,
    List.map_cons, List.prod_append, List.prod_replicate, List.prod_cons, map_one, mul_one,
    one_mul, Units.val_neg, zpow_neg, inv_pow]
  rw [pow_succ]
  group

/-- **Britton pinch.** If `T^(n+1) g T^-(n+1)` lies in the base group (`T = t^u`), then
`g ∈ toSubgroup A B u` (`A` for `u = 1`, `B` for `u = -1`). -/
theorem britton_pinch (u : ℤˣ) (n : ℕ) (g : G)
    (h : (t ^ (u : ℤ)) ^ (n + 1) * of g * ((t ^ (u : ℤ)) ^ (n + 1))⁻¹ ∈
      (of.range : Subgroup (HNNExtension G A B φ))) :
    g ∈ toSubgroup A B u := by
  by_contra hg
  have hnil := ReducedWord.toList_eq_nil_of_mem_of_range φ (pinchWord u n g hg)
    (by rw [pinchWord_prod]; exact h)
  simp [pinchWord, pinchList] at hnil

/-- Conjugation by `t^u` on `toSubgroup A B u` is `toSubgroupEquiv φ u`. -/
theorem tpow_conj_of (u : ℤˣ) (a : toSubgroup A B u) :
    t ^ (u : ℤ) * of (a : G) * (t ^ (u : ℤ))⁻¹ =
      (of (toSubgroupEquiv φ u a : G) : HNNExtension G A B φ) := by
  rcases Int.units_eq_one_or u with rfl | rfl
  · simp only [Units.val_one, zpow_one]
    exact (equiv_eq_conj (φ := φ) a).symm
  · simp only [Units.val_neg, Units.val_one, zpow_neg, zpow_one, inv_inv]
    exact (equiv_symm_eq_conj (φ := φ) a).symm

theorem toSubgroup_inf_neg (hAB : A ⊓ B = ⊥) (u : ℤˣ) :
    toSubgroup A B u ⊓ toSubgroup A B (-u) = ⊥ := by
  rcases Int.units_eq_one_or u with rfl | rfl
  · simpa using hAB
  · simpa [inf_comm] using hAB

/-- If `A ⊓ B = ⊥`, conjugating by `T^(n+2)` (`T = t^u`) lands in the base group only for
`g = 1`. -/
theorem conj_tpow_eq_one (hAB : A ⊓ B = ⊥) (u : ℤˣ) (n : ℕ) (g : G)
    (h : (t ^ (u : ℤ)) ^ (n + 2) * of g * ((t ^ (u : ℤ)) ^ (n + 2))⁻¹ ∈
      (of.range : Subgroup (HNNExtension G A B φ))) :
    g = 1 := by
  have hg : g ∈ toSubgroup A B u := britton_pinch u (n + 1) g h
  set a : toSubgroup A B u := ⟨g, hg⟩
  have hconj := tpow_conj_of (φ := φ) u a
  have h' : (t ^ (u : ℤ)) ^ (n + 1) * of (toSubgroupEquiv φ u a : G) *
      ((t ^ (u : ℤ)) ^ (n + 1))⁻¹ ∈ (of.range : Subgroup (HNNExtension G A B φ)) := by
    rw [← hconj]
    have e : ((t ^ (u : ℤ)) ^ (n + 1) * (t ^ (u : ℤ) * of (a : G) * (t ^ (u : ℤ))⁻¹) *
        ((t ^ (u : ℤ)) ^ (n + 1))⁻¹ : HNNExtension G A B φ) =
        (t ^ (u : ℤ)) ^ (n + 2) * of g * ((t ^ (u : ℤ)) ^ (n + 2))⁻¹ := by
      simp only [a]
      rw [pow_succ _ (n + 1)]
      group
    rw [e]
    exact h
  have h1 : (toSubgroupEquiv φ u a : G) ∈ toSubgroup A B u := britton_pinch u n _ h'
  have h2 : (toSubgroupEquiv φ u a : G) ∈ toSubgroup A B (-u) := (toSubgroupEquiv φ u a).2
  have h3 : (toSubgroupEquiv φ u a : G) ∈ toSubgroup A B u ⊓ toSubgroup A B (-u) := ⟨h1, h2⟩
  rw [toSubgroup_inf_neg hAB u, Subgroup.mem_bot] at h3
  have h4 : toSubgroupEquiv φ u a = 1 := Subtype.ext h3
  have h5 : a = 1 := by
    rw [← map_one (toSubgroupEquiv φ u)] at h4
    exact (toSubgroupEquiv φ u).injective h4
  exact congrArg Subtype.val h5

/-- **Britton core of the shape-7 criterion.** In an HNN extension with `A ⊓ B = ⊥`, if
`t^j g t^-j = h` with `g, h` in the base group, then `j = 0` and `h = g`, or `g = h = 1`, or
`j = 1`, `g ∈ A` and `h = φ g`, or `j = -1`, `g ∈ B` and `h = φ⁻¹ g`. -/
theorem conj_tpow_cases (hAB : A ⊓ B = ⊥) (j : ℤ) (g h : G)
    (hgh : t ^ j * of g * (t ^ j)⁻¹ = (of h : HNNExtension G A B φ)) :
    (j = 0 ∧ h = g) ∨ (g = 1 ∧ h = 1) ∨
      (j = 1 ∧ ∃ a : A, (a : G) = g ∧ (φ a : G) = h) ∨
      (j = -1 ∧ ∃ b : B, (b : G) = g ∧ (φ.symm b : G) = h) := by
  have hmem : t ^ j * of g * (t ^ j)⁻¹ ∈ (of.range : Subgroup (HNNExtension G A B φ)) :=
    ⟨h, hgh.symm⟩
  rcases lt_trichotomy j 0 with hj | rfl | hj
  · -- j = -(n+1)
    obtain ⟨n, rfl⟩ : ∃ n : ℕ, j = -((n : ℤ) + 1) := ⟨(-j - 1).toNat, by omega⟩
    have ht : (t : HNNExtension G A B φ) ^ (-((n : ℤ) + 1)) =
        (t ^ ((-1 : ℤˣ) : ℤ)) ^ (n + 1) := by
      rw [← zpow_natCast, ← zpow_mul]
      congr 1
      push_cast
      ring
    rw [ht] at hmem hgh
    rcases n with _ | n
    · have hb : g ∈ toSubgroup A B (-1) := britton_pinch (-1) 0 g hmem
      right; right; right
      refine ⟨by norm_num, ⟨g, hb⟩, rfl, ?_⟩
      have := tpow_conj_of (φ := φ) (-1) ⟨g, hb⟩
      simp only [zero_add, pow_one] at hgh
      rw [hgh] at this
      exact (HNNExtension.of_injective φ this).symm
    · have hg1 : g = 1 := conj_tpow_eq_one hAB (-1) n g hmem
      subst hg1
      right; left
      refine ⟨rfl, ?_⟩
      simp only [map_one, mul_one, mul_inv_cancel] at hgh
      exact HNNExtension.of_injective φ (hgh.symm.trans (map_one of).symm)
  · left
    refine ⟨rfl, ?_⟩
    simp only [zpow_zero, one_mul, inv_one, mul_one] at hgh
    exact (HNNExtension.of_injective φ hgh).symm
  · obtain ⟨n, rfl⟩ : ∃ n : ℕ, j = (n : ℤ) + 1 := ⟨(j - 1).toNat, by omega⟩
    have ht : (t : HNNExtension G A B φ) ^ ((n : ℤ) + 1) = (t ^ ((1 : ℤˣ) : ℤ)) ^ (n + 1) := by
      rw [← zpow_natCast, ← zpow_mul]
      congr 1
      push_cast
      ring
    rw [ht] at hmem hgh
    rcases n with _ | n
    · have ha : g ∈ toSubgroup A B 1 := britton_pinch 1 0 g hmem
      right; right; left
      refine ⟨by norm_num, ⟨g, ha⟩, rfl, ?_⟩
      have := tpow_conj_of (φ := φ) 1 ⟨g, ha⟩
      simp only [zero_add, pow_one] at hgh
      rw [hgh] at this
      exact (HNNExtension.of_injective φ this).symm
    · have hg1 : g = 1 := conj_tpow_eq_one hAB 1 n g hmem
      subst hg1
      right; left
      refine ⟨rfl, ?_⟩
      simp only [map_one, mul_one, mul_inv_cancel] at hgh
      exact HNNExtension.of_injective φ (hgh.symm.trans (map_one of).symm)

end Britton

section Shape7

variable {H : Type*} [Group H]

/-- Shape 7, item 4 of the criterion: `G' = HNN(H, w : c ↦ b)` in Mathlib's convention
(stable letter `t = w⁻¹`, `t c t⁻¹ = b`), with `⟨c⟩ ∩ ⟨b⟩ = 1` as hypothesis. If `t^j g t^-j = h`
for `g, h ∈ H`, then `j = 0` and `h = g`, or `g = h = 1`, or `j = 1`, `g = c^k`, `h = b^k`, or
`j = -1`, `g = b^k`, `h = c^k`. -/
theorem shape7_conj_cases (c b : H)
    (φ : Subgroup.zpowers c ≃* Subgroup.zpowers b)
    (hφ : (φ ⟨c, Subgroup.mem_zpowers c⟩ : H) = b)
    (hcb : Subgroup.zpowers c ⊓ Subgroup.zpowers b = ⊥) (j : ℤ) (g h : H)
    (hgh : t ^ j * of g * (t ^ j)⁻¹ = (of h : HNNExtension H _ _ φ)) :
    (j = 0 ∧ h = g) ∨ (g = 1 ∧ h = 1) ∨
      (j = 1 ∧ ∃ k : ℤ, g = c ^ k ∧ h = b ^ k) ∨
      (j = -1 ∧ ∃ k : ℤ, g = b ^ k ∧ h = c ^ k) := by
  have hφk : ∀ k : ℤ, (φ ⟨c ^ k, k, rfl⟩ : H) = b ^ k := by
    intro k
    have e : (⟨c ^ k, k, rfl⟩ : Subgroup.zpowers c) = ⟨c, Subgroup.mem_zpowers c⟩ ^ k := by
      ext; simp
    rw [e, map_zpow, Subgroup.coe_zpow, hφ]
  rcases conj_tpow_cases hcb j g h hgh with h0 | h1 | ⟨hj, a, ha, hb⟩ | ⟨hj, b', hb', hc'⟩
  · exact Or.inl h0
  · exact Or.inr (Or.inl h1)
  · obtain ⟨k, hk⟩ := Subgroup.mem_zpowers_iff.1 a.2
    have ea : a = ⟨c ^ k, k, rfl⟩ := Subtype.ext hk.symm
    refine Or.inr (Or.inr (Or.inl ⟨hj, k, ?_, ?_⟩))
    · rw [← ha, ← hk]
    · rw [← hb, ea, hφk]
  · obtain ⟨k, hk⟩ := Subgroup.mem_zpowers_iff.1 b'.2
    have eb : b' = ⟨b ^ k, k, rfl⟩ := Subtype.ext hk.symm
    refine Or.inr (Or.inr (Or.inr ⟨hj, k, ?_, ?_⟩))
    · rw [← hb', ← hk]
    · rw [← hc', eb]
      have : (⟨b ^ k, k, rfl⟩ : Subgroup.zpowers b) = φ ⟨c ^ k, k, rfl⟩ := Subtype.ext (hφk k).symm
      rw [this, MulEquiv.symm_apply_apply]

/-- Item 3: in any group, `c^K = b c^(K-1) b` iff `s = b c^(K-1)` satisfies `s² = c^(2K-1)`
(so `H ≅ ⟨s, c | s² = c^(2K-1)⟩`, the torus-knot group `T(2, 2K-1)`, with `b = s c^(1-K)`). -/
theorem torus_rel_iff (c b : H) (K : ℤ) :
    c ^ K = b * c ^ (K - 1) * b ↔ (b * c ^ (K - 1)) ^ 2 = c ^ (2 * K - 1) := by
  have e1 : (b * c ^ (K - 1)) ^ 2 = (b * c ^ (K - 1) * b) * c ^ (K - 1) := by
    rw [sq]; simp only [mul_assoc]
  have e2 : c ^ (2 * K - 1) = c ^ K * c ^ (K - 1) := by
    rw [← zpow_add]; congr 1; ring
  rw [e1, e2]
  constructor
  · intro h; rw [h]
  · intro h; exact (mul_right_cancel h).symm

/-- Item 1 (free-group identity, any group): `W = x^K b⁻¹ x^(1-K) b⁻¹` with `b = y⁻² x y²`. -/
theorem W_shape7_factor (x y : H) (K : ℤ) :
    x ^ K * y⁻¹ * y⁻¹ * x⁻¹ * y * y * x ^ (-K) * x * y⁻¹ * y⁻¹ * x⁻¹ * y * y =
      x ^ K * (y⁻¹ * y⁻¹ * x * (y * y))⁻¹ * x ^ (1 - K) * (y⁻¹ * y⁻¹ * x * (y * y))⁻¹ := by
  have h1 : x ^ (1 - K) = x ^ (-K) * x := by rw [sub_eq_neg_add, zpow_add, zpow_one]
  rw [h1]
  simp only [mul_inv_rev, inv_inv, mul_assoc]

open ACResearch.Round38.UniformLocal ACResearch.Round24.Chirality in
/-- Item 1 for the shape-7 relator in tokens, `zTTXttZxTTXtt` (Q76's relator; all 37 shape-7
questions have this relator), mapped to `F₂` by Round 38's `toF2`. -/
theorem toF2_shape7 (K : ℕ) :
    toF2 K [.z, .T, .T, .X, .t, .t, .Z, .x, .T, .T, .X, .t, .t] =
      gx ^ (K : ℤ) * (gy⁻¹ * gy⁻¹ * gx * (gy * gy))⁻¹ * gx ^ (1 - (K : ℤ)) *
        (gy⁻¹ * gy⁻¹ * gx * (gy * gy))⁻¹ := by
  have h1 : gx ^ (1 - (K : ℤ)) = (gx ^ K)⁻¹ * gx := by
    rw [sub_eq_neg_add, zpow_add, zpow_neg, zpow_natCast, zpow_one]
  simp only [toF2, ltrF2, mul_one]
  rw [h1, zpow_natCast]
  simp only [mul_inv_rev, inv_inv, mul_assoc]

end Shape7

end ACResearch.Round43.KFreeBritton

#print axioms ACResearch.Round43.KFreeBritton.britton_pinch
#print axioms ACResearch.Round43.KFreeBritton.conj_tpow_eq_one
#print axioms ACResearch.Round43.KFreeBritton.conj_tpow_cases
#print axioms ACResearch.Round43.KFreeBritton.shape7_conj_cases
#print axioms ACResearch.Round43.KFreeBritton.torus_rel_iff
#print axioms ACResearch.Round43.KFreeBritton.W_shape7_factor
#print axioms ACResearch.Round43.KFreeBritton.toF2_shape7
