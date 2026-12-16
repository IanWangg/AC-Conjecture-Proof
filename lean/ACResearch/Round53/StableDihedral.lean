/-
Round 53, `stable` track (research/round-53-stable.md, section 3): when the least certificate degree of a pair
(Γ, H_Σ) is a given number p, and the dihedral certificates on p points.

Round 52 (`ACResearch.Round52.StableDegree.exists_split_iff`) identified the least certificate degree d(P) with
min{[Γ : L] : H_Σ L ≠ Γ}.  Here, for an arbitrary group `G` and subgroup `H`:

* `degree_eq_of_low` (**d = p**): if every subgroup of finite index `< p` is supplemented by `H` and some finite
  `G`-set with `p` points carries a split orbit, then a finite `G`-set with at most `n` points carrying a split orbit
  exists iff `p ≤ n`; i.e. the least certificate degree is exactly `p`.
* `not_transitive_of_card_lt`, `split_of_transitive_small`: in a transitive action on a finite set `X`, a subgroup
  `H` whose image in `Equiv.Perm X` has fewer than `|X|` elements has no orbit equal to `X`, so the action is split.
* `dihAct` and its `MulAction` instance: the dihedral group `DihedralGroup p` acting on `ZMod p` by
  `r i • x = x + i`, `sr i • x = -i - x` (the action on the vertices of the `p`-gon).
* `dihedral_split` (**a split dihedral quotient**): for `p ≥ 3` and a surjection `φ : G →* DihedralGroup p` with
  `φ(H) ⊆ {1, sr i}` (image of order at most 2, the non-transitive images for prime `p`), the action of `G` on
  `ZMod p` through `φ` is transitive and split, so it is a certificate of degree `p`.
* `gamma_rel_dihedral`, `dihedral_satisfies`: for Γ_n = ⟨a, b, t | a², b², b t⁻ⁿ a b tⁿ⁺¹ a⟩, killing `a` gives
  exactly the dihedral group `D_{2n+1}` (the relations force `b t b⁻¹ = t⁻¹` and `t^{2n+1} = 1`, and `D_{2n+1}`
  satisfies them).
* `degree_eq_of_dihedral`: the two together: all subgroups of index `< p` supplemented and a split dihedral quotient
  on `p` points give least certificate degree exactly `p` (Round 51's and Round 52's d = 7 classes have this shape
  with the image D₇ among their least certificates; Round 52 §3.4).

No `sorry`, no `native_decide`.
-/
import ACResearch.Round52.StableDegree
import Mathlib.GroupTheory.SpecificGroups.Dihedral
import Mathlib.Data.ZMod.Basic

namespace ACResearch.Round53.StableDihedral

open ACResearch.Round52.StableDegree

section Degree

variable {G : Type} [Group G]

/-- **The least degree is `p`.**  If every subgroup of finite index `< p` is supplemented by `H`, and some `G`-set
with exactly `p` points carries a split orbit, then split finite `G`-sets with at most `n` points exist iff
`p ≤ n`. -/
theorem degree_eq_of_low (H : Subgroup G) (p : ℕ)
    (hlow : ∀ L : Subgroup G, L.index ≠ 0 → L.index < p → Supp H L)
    (X : Type) [MulAction G X] [Finite X] (hX : Nat.card X = p) (hs : IsSplit H X) (n : ℕ) :
    (∃ (Y : Type) (_ : MulAction G Y), Finite Y ∧ Nat.card Y ≤ n ∧ IsSplit H Y) ↔ p ≤ n := by
  constructor
  · intro h
    obtain ⟨L, h0, hn, hns⟩ := (exists_split_iff H n).1 h
    by_contra hlt
    exact hns (hlow L h0 (lt_of_le_of_lt hn (Nat.lt_of_not_le hlt)))
  · intro hp
    exact ⟨X, inferInstance, inferInstance, hX ▸ hp, hs⟩

/-- In any action, the `H`-orbit of `x` has at most as many points as the image of `H` in `Equiv.Perm X`. -/
theorem orbit_card_le (H : Subgroup G) (X : Type) [MulAction G X] [Finite X] (x : X) :
    Nat.card {y : X // ∃ h ∈ H, h • x = y} ≤
      Nat.card (H.map (MulAction.toPermHom G X)) := by
  have : Finite (H.map (MulAction.toPermHom G X)) := Finite.of_injective
    (fun σ : H.map (MulAction.toPermHom G X) => (σ : Equiv.Perm X)) (fun a b h => Subtype.ext h)
  refine Nat.card_le_card_of_surjective
    (fun σ : H.map (MulAction.toPermHom G X) => (⟨(σ : Equiv.Perm X) x, ?_⟩ :
      {y : X // ∃ h ∈ H, h • x = y})) ?_
  · obtain ⟨h, hh, hσ⟩ := (Subgroup.mem_map.1 σ.2)
    exact ⟨h, hh, by rw [← hσ]; rfl⟩
  · rintro ⟨y, h, hh, rfl⟩
    exact ⟨⟨MulAction.toPermHom G X h, Subgroup.mem_map_of_mem _ hh⟩, rfl⟩

/-- If the image of `H` in `Equiv.Perm X` has fewer elements than `X`, no `H`-orbit is all of `X`. -/
theorem not_transitive_of_card_lt (H : Subgroup G) (X : Type) [MulAction G X] [Finite X]
    (hlt : Nat.card (H.map (MulAction.toPermHom G X)) < Nat.card X) (x : X) :
    ∃ y : X, ∀ h ∈ H, h • x ≠ y := by
  by_contra hall
  push Not at hall
  have hsurj : Function.Surjective (fun y : {y : X // ∃ h ∈ H, h • x = y} => (y : X)) := by
    intro y
    obtain ⟨h, hh, hy⟩ := hall y
    exact ⟨⟨y, h, hh, hy⟩, rfl⟩
  have h1 := Nat.card_le_card_of_surjective _ hsurj
  have h2 := orbit_card_le H X x
  omega

/-- A transitive action on a finite set in which the image of `H` has fewer elements than the set is split. -/
theorem split_of_transitive_small (H : Subgroup G) (X : Type) [MulAction G X] [Finite X]
    (htr : ∀ x y : X, ∃ g : G, g • x = y)
    (hlt : Nat.card (H.map (MulAction.toPermHom G X)) < Nat.card X) (x : X) : IsSplit H X := by
  obtain ⟨y, hy⟩ := not_transitive_of_card_lt H X hlt x
  exact ⟨x, y, htr x y, hy⟩

end Degree

section Dihedral

/-- The dihedral group acting on the vertices `ZMod p` of the `p`-gon: `r i • x = x + i`, `sr i • x = -i - x`. -/
def dihAct {p : ℕ} : DihedralGroup p → ZMod p → ZMod p
  | DihedralGroup.r i, x => x + i
  | DihedralGroup.sr i, x => -i - x

instance dihMulAction (p : ℕ) : MulAction (DihedralGroup p) (ZMod p) where
  smul := dihAct
  one_smul x := by
    show dihAct (DihedralGroup.r 0) x = x
    simp [dihAct]
  mul_smul a b x := by
    show dihAct (a * b) x = dihAct a (dihAct b x)
    cases a <;> cases b <;> simp only [DihedralGroup.r_mul_r, DihedralGroup.r_mul_sr,
      DihedralGroup.sr_mul_r, DihedralGroup.sr_mul_sr, dihAct] <;> ring

@[simp] theorem r_smul {p : ℕ} (i x : ZMod p) : (DihedralGroup.r i) • x = x + i := rfl

@[simp] theorem sr_smul {p : ℕ} (i x : ZMod p) : (DihedralGroup.sr i) • x = -i - x := rfl

variable {G : Type} [Group G]

/-- The action of `G` on `ZMod p` through `φ : G →* DihedralGroup p`. -/
abbrev pullAct {p : ℕ} (φ : G →* DihedralGroup p) : MulAction G (ZMod p) := MulAction.compHom (ZMod p) φ

theorem pullAct_smul {p : ℕ} (φ : G →* DihedralGroup p) (g : G) (x : ZMod p) :
    (letI := pullAct φ; g • x) = φ g • x := rfl

/-- `1 ≠ 0` and `2 ≠ 0` in `ZMod p` for `p ≥ 3`. -/
theorem natCast_ne_zero_of_lt {p k : ℕ} (hk0 : 0 < k) (hkp : k < p) : ((k : ℕ) : ZMod p) ≠ 0 := by
  rw [Ne, ZMod.natCast_eq_zero_iff]
  intro hd
  exact absurd (Nat.le_of_dvd hk0 hd) (by omega)

/-- **A split dihedral quotient on `p` points is a certificate of degree `p`.**  For `p ≥ 3`, a surjection
`φ : G →* DihedralGroup p` with `φ(h) ∈ {1, sr i}` for every `h ∈ H` makes the action of `G` on `ZMod p` through `φ`
transitive (rotations) and split (`H` moves `x` only to `x` and `-i - x`). -/
theorem dihedral_split {p : ℕ} (hp : 3 ≤ p) (φ : G →* DihedralGroup p) (hφ : Function.Surjective φ)
    (H : Subgroup G) (i : ZMod p) (hH : ∀ h ∈ H, φ h = 1 ∨ φ h = DihedralGroup.sr i) :
    (∀ x y : ZMod p, ∃ g : G, φ g • x = y) ∧ (letI := pullAct φ; IsSplit H (ZMod p)) := by
  have htr : ∀ x y : ZMod p, ∃ g : G, φ g • x = y := by
    intro x y
    obtain ⟨g, hg⟩ := hφ (DihedralGroup.r (y - x))
    exact ⟨g, by rw [hg, r_smul]; ring⟩
  refine ⟨htr, ?_⟩
  let _ := pullAct φ
  have h1 : ((1 : ℕ) : ZMod p) ≠ 0 := natCast_ne_zero_of_lt (by norm_num) (by omega)
  have h2 : ((2 : ℕ) : ZMod p) ≠ 0 := natCast_ne_zero_of_lt (by norm_num) (by omega)
  have h1' : (1 : ZMod p) ≠ 0 := by simpa using h1
  have h2' : (2 : ZMod p) ≠ 0 := by exact_mod_cast h2
  -- the point 0 is moved by H only to 0 and to -i
  let y : ZMod p := if (1 : ZMod p) = -i then 2 else 1
  have hy0 : y ≠ 0 := by
    by_cases hc : (1 : ZMod p) = -i
    · simp only [y, hc, ↓reduceIte]; exact h2'
    · simp only [y, hc, ↓reduceIte]; exact h1'
  have hyi : y ≠ -i := by
    by_cases hc : (1 : ZMod p) = -i
    · simp only [y, hc, ↓reduceIte]
      intro h2i
      apply h1'
      have : (2 : ZMod p) - 1 = -i - -i := by rw [h2i, ← hc]
      have h21 : (2 : ZMod p) - 1 = 1 := by ring
      rw [h21, sub_self] at this
      exact this
    · simp only [y, hc, ↓reduceIte]; exact hc
  obtain ⟨g, hg⟩ := htr 0 y
  refine ⟨0, y, ⟨g, by rw [pullAct_smul]; exact hg⟩, fun h hh heq => ?_⟩
  rw [pullAct_smul] at heq
  rcases hH h hh with h1e | hse
  · rw [h1e, one_smul] at heq
    exact hy0 heq.symm
  · rw [hse, sr_smul, sub_zero] at heq
    exact hyi heq.symm

/-- **d = p for a split dihedral quotient on `p` points.**  If every subgroup of finite index `< p` is supplemented
by `H` and some surjection `φ : G →* DihedralGroup p` (`p ≥ 3`) maps `H` into `{1, sr i}`, then the least
certificate degree of `(G, H)` is exactly `p`: split finite `G`-sets with at most `n` points exist iff `p ≤ n`. -/
theorem degree_eq_of_dihedral {p : ℕ} (hp : 3 ≤ p) (φ : G →* DihedralGroup p) (hφ : Function.Surjective φ)
    (H : Subgroup G) (i : ZMod p) (hH : ∀ h ∈ H, φ h = 1 ∨ φ h = DihedralGroup.sr i)
    (hlow : ∀ L : Subgroup G, L.index ≠ 0 → L.index < p → Supp H L) (n : ℕ) :
    (∃ (Y : Type) (_ : MulAction G Y), Finite Y ∧ Nat.card Y ≤ n ∧ IsSplit H Y) ↔ p ≤ n := by
  have hp0 : NeZero p := ⟨by omega⟩
  let _ := pullAct φ
  have hs := (dihedral_split hp φ hφ H i hH).2
  have hcard : Nat.card (ZMod p) = p := by rw [Nat.card_zmod]
  exact degree_eq_of_low H p hlow (ZMod p) hcard hs n

end Dihedral

section GammaN

/-! The groups Γ_n = ⟨a, b, t | a², b², b t⁻ⁿ a b tⁿ⁺¹ a⟩ (Round 53 §3.5: Γ(P) for Round 51's d = 7 classes is Γ₃, for
the two d = 11 classes of B³'s V ≤ 6 component it is Γ₅).  Killing `a` leaves `⟨b, t | b², b t⁻ⁿ b tⁿ⁺¹⟩`;
`gamma_rel_dihedral` shows that in any group these relations force the dihedral relations `b t b⁻¹ = t⁻¹`,
`t^{2n+1} = 1`, and `dihedral_satisfies` that `D_{2n+1}` (`b = sr 0`, `t = r 1`) satisfies them, so
Γ_n / ⟨⟨a⟩⟩ ≅ D_{2n+1}, and likewise with `a`, `b` exchanged: the two dihedral quotients on 2n + 1 points behind
the dihedral defect Δ_{2n+1} = 2. -/

/-- In any group: `b² = 1` and `b t⁻ⁿ b t^{n+1} = 1` force `b t b⁻¹ = t⁻¹` and `t^{2n+1} = 1`. -/
theorem gamma_rel_dihedral {G : Type} [Group G] (b t : G) (n : ℕ) (hb : b * b = 1)
    (h : b * (t ^ n)⁻¹ * b * t ^ (n + 1) = 1) : b * t * b⁻¹ = t⁻¹ ∧ t ^ (2 * n + 1) = 1 := by
  have hbi : b⁻¹ = b := inv_eq_of_mul_eq_one_right hb
  let c := MulAut.conj b
  have hc : ∀ x, c x = b * x * b⁻¹ := fun x => rfl
  have hcc : ∀ x, c (c x) = x := by
    intro x
    rw [hc, hc]
    calc b * (b * x * b⁻¹) * b⁻¹ = (b * b) * x * (b * b)⁻¹ := by group
      _ = x := by rw [hb]; group
  -- c (t^n)⁻¹ = (t^(n+1))⁻¹
  have h1 : c (t ^ n)⁻¹ = (t ^ (n + 1))⁻¹ := by
    rw [hc, hbi]
    exact eq_inv_of_mul_eq_one_left h
  have h2 : c (t ^ n) = t ^ (n + 1) := by
    have := congrArg (·⁻¹) h1
    simpa [map_inv] using this
  have h3 : c t = t⁻¹ := by
    have e1 : t ^ n = c (c (t ^ n)) := (hcc _).symm
    rw [h2, pow_succ, map_mul, h2] at e1
    -- e1 : t ^ n = t ^ (n + 1) * c t
    have : c t = (t ^ (n + 1))⁻¹ * t ^ n := by rw [e1]; group
    rw [this, pow_succ]; group
  refine ⟨h3, ?_⟩
  have h4 : c (t ^ n) = (t ^ n)⁻¹ := by rw [map_pow, h3, inv_pow]
  rw [h2] at h4
  -- h4 : t ^ (n + 1) = (t ^ n)⁻¹
  have : t ^ (2 * n + 1) = t ^ (n + 1) * t ^ n := by rw [← pow_add]; ring_nf
  rw [this, h4, inv_mul_cancel]

/-- Conversely the dihedral group `D_{2n+1}` satisfies the relations with `b = sr 0`, `t = r 1`. -/
theorem dihedral_satisfies (n : ℕ) :
    (DihedralGroup.sr 0 : DihedralGroup (2 * n + 1)) * DihedralGroup.sr 0 = 1 ∧
      (DihedralGroup.sr 0 : DihedralGroup (2 * n + 1)) * ((DihedralGroup.r 1) ^ n)⁻¹ * DihedralGroup.sr 0 *
        (DihedralGroup.r 1) ^ (n + 1) = 1 := by
  constructor
  · rw [DihedralGroup.sr_mul_sr, sub_self, ← DihedralGroup.one_def]
  · rw [DihedralGroup.r_one_pow, DihedralGroup.r_one_pow, DihedralGroup.inv_r, DihedralGroup.sr_mul_r,
      DihedralGroup.sr_mul_sr, DihedralGroup.r_mul_r, DihedralGroup.one_def]
    congr 1
    have h0 : ((2 * n + 1 : ℕ) : ZMod (2 * n + 1)) = 0 := ZMod.natCast_self _
    push_cast at h0 ⊢
    linear_combination h0

end GammaN

#print axioms degree_eq_of_low
#print axioms not_transitive_of_card_lt
#print axioms split_of_transitive_small
#print axioms dihedral_split
#print axioms degree_eq_of_dihedral
#print axioms gamma_rel_dihedral
#print axioms dihedral_satisfies

end ACResearch.Round53.StableDihedral
