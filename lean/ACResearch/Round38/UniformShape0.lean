import ACResearch.Round38.UniformLocal

/-!
# Round 38, track `uniform`: the largest recurring relator shape, closed for every `K ≥ 13` (Lean)

Report: `research/round-38-uniform.md` §3.

**Shape 0** (504 of the 3,022 pooled cross-family cases; F₃ at `K = 3`, V20b at `K = 5`, V22 at `K = 6`):
`W_K = x^K y⁻¹ x⁻¹ y⁻¹ x y x^{-(K-1)} y²`.  Its exponent sums are `(1, 1)`, so in the frame `y = x⁻¹ t`
(the automorphism `ψ : x ↦ x, y ↦ x⁻¹ y` of `F₂`) the relator becomes `ψ(W_K) = x^K t⁻² x t x^{-K} t x⁻¹ t`, of
`x`-exponent sum `0` (`W0L`, tokens with `z = x^K`), and every partner has `x`-exponent sum `±1`.

**Model S0** (found by `experiments/round38_uniform_msearch.c`): two blocks of length `s = K` (`n = 2K`), one extra point
`o`, `x` = shift by `1`, `t` = the 3-cycle `(1, K+1, o)` (right action).  By Lemma L (`UniformLocal`) it kills
`ψ(W_K)` for every `K ≥ 13`.  Every partner template of the pool has, for all large `K`, cycle type `(1, 2K)`
(class A, a fixed point) or `(K, K+1)` (class B, none); one template has type `(K-2, K+3)` (no fixed point).

**Theorem** (`S0_sep_all`, `S0_sep_orig`): for every `K ≥ 13`, every class-A template `u` (53, list `A0`) and every
fixed-point-free template `v` (17, list `B0`), `u` is conjugate to neither `v` nor `v⁻¹` modulo the relator; in the
original generators (`S0_sep_orig`) modulo `W_K` itself.  These 901 pairs contain 460 of the 462 observed pair
templates of the shape (the other two pair the `(K-2, K+3)` template with a class-B template; they are separated by
cycle types, not by fixed points, and are not covered here).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round38.UniformShape0

open ACResearch.Round24.Chirality ACResearch.Round38.UniformLocal

/-- **Model S0**: `q = 2`, `d = 0`, support `(0,1) → (1,1) → o → (0,1)` -/
def S0 : Geo 2 1 where
  d := 0
  m := 3
  pts := ![.inl (0, 1), .inl (1, 1), .inr 0]
  σ := ([0, 1, 2] : List (Fin 3)).formPerm

theorem S0_hyp : S0.Hyp 1 1 := ⟨le_refl _, by decide, by decide⟩

/-- `ψ(W_K) = x^K t⁻² x t x^{-K} t x⁻¹ t` -/
def W0L : List Ltr := [.z, .T, .T, .x, .t, .Z, .t, .X, .t]

theorem S0_W0 : S0.killB W0L 3 6 1 1 = true := by decide +kernel

/-- the 53 class-A partner templates of shape 0 (frame `y = x⁻¹ t`, tokens with `z = x^K`), each with a local fixed point -/
def A0 : Fin 53 → List Ltr × LP 2 1 := ![
  ([.T, .Z, .T, .x, .z], .inr 0),
  ([.T, .X, .T, .x, .t, .Z, .x, .T, .z], .inl (0, 2)),
  ([.T, .Z, .t, .Z, .T, .x, .T, .z, .T, .z], .inr 0),
  ([.T, .T, .x, .t, .Z, .t, .Z, .X, .T, .z, .z, .x], .inr 0),
  ([.T, .T, .T, .x, .t, .Z, .t, .X, .t, .z, .z, .x, .T, .Z], .inl (0, 1)),
  ([.T, .T, .X, .t, .t, .Z, .T, .x, .T, .z, .z, .x, .T, .Z], .inl (0, 1)),
  ([.T, .T, .Z, .X, .t, .z, .t, .x, .t, .Z, .t, .X, .t, .z], .inl (1, 1)),
  ([.T, .T, .x, .t, .Z, .t, .X, .T, .Z, .T, .z, .x, .t, .z], .inl (1, 1)),
  ([.T, .T, .x, .t, .Z, .t, .X, .T, .z, .x, .T, .Z, .t, .z], .inl (0, 1)),
  ([.T, .T, .x, .t, .Z, .t, .X, .t, .Z, .T, .z, .x, .T, .z], .inl (0, 1)),
  ([.T, .T, .x, .t, .Z, .t, .X, .t, .z, .t, .z, .t, .X, .Z], .inr 0),
  ([.T, .T, .x, .t, .Z, .t, .Z, .T, .x, .z, .T, .X, .t, .z], .inl (0, 0)),
  ([.T, .T, .x, .t, .Z, .t, .z, .x, .T, .Z, .T, .X, .t, .z], .inl (1, 1)),
  ([.T, .T, .x, .t, .z, .x, .T, .Z, .T, .Z, .t, .X, .t, .z], .inl (1, 0)),
  ([.T, .T, .x, .t, .Z, .t, .X, .T, .x, .t, .Z, .t, .z, .T, .z], .inl (0, 1)),
  ([.T, .T, .T, .Z, .T, .z, .z, .X, .t, .Z, .t, .Z, .x, .x, .t, .z], .inl (1, 1)),
  ([.T, .T, .X, .X, .z, .t, .Z, .t, .t, .z, .t, .x, .Z, .Z, .t, .z], .inl (1, 1)),
  ([.T, .T, .X, .X, .z, .t, .Z, .t, .x, .Z, .Z, .t, .z, .t, .t, .z], .inl (1, 1)),
  ([.T, .T, .x, .t, .Z, .t, .X, .X, .T, .z, .x, .T, .Z, .x, .t, .z], .inl (1, 2)),
  ([.T, .T, .x, .t, .Z, .t, .X, .t, .X, .Z, .T, .x, .z, .T, .x, .z], .inl (0, 2)),
  ([.T, .T, .x, .t, .Z, .t, .Z, .x, .T, .z, .x, .T, .X, .X, .t, .z], .inl (0, -1)),
  ([.T, .T, .x, .t, .Z, .x, .t, .Z, .x, .T, .z, .T, .X, .X, .t, .z], .inl (1, 0)),
  ([.T, .T, .z, .T, .x, .z, .T, .x, .Z, .Z, .t, .Z, .t, .X, .t, .z], .inl (0, 1)),
  ([.T, .T, .z, .z, .t, .Z, .X, .t, .Z, .x, .t, .Z, .t, .X, .t, .z], .inl (0, 1)),
  ([.T, .X, .Z, .t, .Z, .T, .x, .T, .z, .T, .X, .t, .x, .T, .x, .z], .inr 0),
  ([.T, .X, .t, .X, .T, .x, .z, .T, .x, .Z, .t, .Z, .T, .x, .T, .z], .inl (0, 3)),
  ([.T, .X, .t, .X, .Z, .T, .x, .z, .T, .x, .t, .Z, .T, .x, .T, .z], .inl (1, 3)),
  ([.T, .X, .t, .Z, .T, .x, .T, .z, .T, .X, .t, .x, .Z, .T, .x, .z], .inr 0),
  ([.T, .T, .T, .x, .t, .X, .T, .T, .x, .t, .Z, .t, .X, .t, .x, .t, .z], .inr 0),
  ([.T, .T, .T, .x, .t, .X, .T, .X, .t, .t, .Z, .T, .x, .T, .x, .t, .z], .inr 0),
  ([.T, .T, .T, .x, .t, .Z, .t, .x, .t, .X, .t, .z, .T, .T, .x, .t, .X], .inr 0),
  ([.T, .T, .T, .x, .t, .x, .T, .X, .t, .t, .Z, .T, .x, .T, .X, .t, .z], .inr 0),
  ([.T, .T, .X, .t, .t, .Z, .T, .x, .T, .X, .t, .z, .T, .T, .x, .t, .x], .inr 0),
  ([.T, .T, .x, .T, .z, .T, .X, .t, .t, .x, .t, .X, .T, .X, .t, .t, .Z], .inl (0, 0)),
  ([.T, .T, .X, .X, .z, .t, .Z, .t, .x, .Z, .Z, .T, .x, .z, .T, .x, .t, .z], .inl (0, 2)),
  ([.T, .T, .x, .t, .Z, .t, .X, .X, .X, .T, .z, .x, .T, .Z, .x, .x, .t, .z], .inl (1, 3)),
  ([.T, .T, .x, .t, .Z, .t, .X, .t, .Z, .x, .t, .Z, .X, .t, .z, .z, .z, .X], .inl (1, 0)),
  ([.T, .T, .x, .t, .Z, .t, .X, .t, .x, .Z, .Z, .T, .x, .z, .T, .X, .z, .z], .inl (1, 0)),
  ([.T, .T, .x, .t, .Z, .t, .Z, .x, .t, .Z, .X, .t, .z, .z, .X, .X, .t, .z], .inl (1, -1)),
  ([.T, .T, .x, .t, .Z, .t, .z, .z, .X, .X, .t, .Z, .X, .t, .Z, .x, .t, .z], .inl (0, 2)),
  ([.T, .X, .X, .t, .Z, .T, .x, .T, .z, .T, .X, .t, .x, .x, .Z, .T, .x, .z], .inr 0),
  ([.T, .X, .X, .z, .T, .Z, .T, .x, .x, .x, .T, .x, .t, .Z, .t, .X, .t, .z], .inl (0, 1)),
  ([.T, .X, .t, .X, .X, .T, .x, .z, .T, .x, .x, .Z, .t, .Z, .T, .x, .T, .z], .inl (0, 4)),
  ([.T, .X, .t, .X, .z, .T, .x, .z, .T, .x, .Z, .Z, .t, .Z, .T, .x, .T, .z], .inl (1, 3)),
  ([.T, .X, .t, .Z, .x, .t, .Z, .X, .t, .z, .z, .X, .t, .Z, .T, .x, .T, .z], .inl (1, 1)),
  ([.T, .X, .t, .x, .Z, .Z, .T, .x, .z, .T, .X, .z, .t, .Z, .T, .x, .T, .z], .inl (1, 1)),
  ([.T, .X, .t, .z, .z, .X, .t, .Z, .X, .t, .Z, .x, .t, .Z, .T, .x, .T, .z], .inl (1, 3)),
  ([.T, .T, .Z, .x, .T, .x, .t, .X, .t, .x, .t, .X, .t, .z, .T, .T, .x, .t, .X], .inl (1, 0)),
  ([.T, .T, .x, .t, .Z, .t, .X, .z, .T, .X, .t, .t, .X, .T, .X, .t, .x, .t, .x], .inl (0, 3)),
  ([.T, .T, .x, .t, .Z, .t, .X, .t, .x, .T, .x, .t, .Z, .x, .T, .z, .T, .z, .X, .X], .inl (1, 0)),
  ([.T, .X, .X, .X, .t, .Z, .T, .x, .T, .z, .T, .X, .t, .x, .x, .x, .Z, .T, .x, .z], .inr 0),
  ([.T, .T, .x, .t, .Z, .t, .X, .T, .x, .t, .Z, .t, .X, .t, .X, .T, .z, .x, .T, .z, .x], .inl (0, 2)),
  ([.T, .T, .x, .t, .Z, .t, .X, .T, .x, .t, .Z, .t, .X, .t, .x, .T, .z, .x, .T, .z, .X], .inl (0, 0))]

/-- the 17 partner templates of shape 0 without a fixed point (class B, and the template `TTxtZtxTXXzzTxZZtz` of type (K-2, K+3)) -/
def B0 : Fin 17 → List Ltr := ![
  [.T, .T, .Z, .T, .z, .T, .X],
  [.T, .T, .T, .T, .X, .T, .X, .t, .t, .Z, .T, .x, .z],
  [.T, .T, .T, .T, .T, .X, .t, .t, .Z, .T, .x, .T, .X, .t, .z],
  [.T, .T, .T, .T, .X, .T, .T, .x, .t, .Z, .t, .X, .t, .t, .z],
  [.T, .T, .Z, .T, .X, .T, .x, .T, .z, .T, .X, .t, .t, .x, .T, .X],
  [.T, .T, .Z, .T, .X, .t, .X, .t, .z, .T, .T, .x, .t, .x, .T, .X],
  [.T, .T, .Z, .T, .x, .t, .X, .t, .z, .T, .T, .x, .t, .X, .T, .X],
  [.T, .T, .T, .T, .X, .X, .T, .T, .x, .t, .Z, .t, .X, .t, .x, .t, .z],
  [.T, .T, .T, .T, .X, .X, .T, .X, .t, .t, .Z, .T, .x, .T, .x, .t, .z],
  [.T, .T, .T, .T, .X, .Z, .t, .X, .T, .x, .T, .z, .T, .X, .t, .t, .x],
  [.T, .T, .T, .T, .X, .Z, .t, .X, .t, .X, .t, .z, .T, .T, .x, .t, .x],
  [.T, .T, .T, .T, .X, .Z, .t, .x, .T, .x, .T, .z, .T, .X, .t, .t, .X],
  [.T, .T, .T, .T, .X, .Z, .t, .x, .t, .X, .t, .z, .T, .T, .x, .t, .X],
  [.T, .T, .T, .T, .x, .T, .X, .t, .t, .Z, .T, .x, .T, .X, .X, .t, .z],
  [.T, .T, .T, .T, .x, .t, .x, .Z, .T, .z, .T, .X, .t, .t, .X, .T, .X],
  [.T, .T, .T, .T, .X, .T, .X, .t, .t, .X, .Z, .t, .z, .T, .T, .x, .t, .x],
  [.T, .T, .x, .t, .Z, .t, .x, .T, .X, .X, .z, .z, .T, .x, .Z, .Z, .t, .z]]

/-- the local check for a class-A template: the given point is fixed, with its trajectory in the band -/
def condA (e : List Ltr × LP 2 1) : Bool :=
  decide (S0.loc.run e.1 e.2 = e.2) && S0.loc.TGoodB (inBand (1 - 6) (1 + 6)) e.1 e.2

/-- the local check for a fixed-point-free template -/
def condB (v : List Ltr) : Bool :=
  decide (zsum v = 0) && (decide (esum 0 v = 1) || decide (esum 0 v = -1)) && prefB 0 v 0 (-3) 3 &&
    S0.nofixB v 3 6 1 1

theorem A0_ok : ∀ i, condA (A0 i) = true := by decide +kernel
theorem B0_ok : ∀ j, condB (B0 j) = true := by decide +kernel

/-- **Shape 0, frame `y = x⁻¹ t`**: for every `K ≥ 13`, every class-A template is conjugate to neither a
fixed-point-free template nor its inverse modulo `ψ(W_K)`. -/
theorem S0_sep_all (K : ℕ) (hK : 13 ≤ K) (i : Fin 53) (j : Fin 17) (g : F2) :
    g * toF2 K (A0 i).1 * g⁻¹ * (toF2 K (B0 j))⁻¹ ∉ Subgroup.normalClosure ({toF2 K W0L} : Set F2) ∧
      g * toF2 K (A0 i).1 * g⁻¹ * toF2 K (B0 j) ∉ Subgroup.normalClosure ({toF2 K W0L} : Set F2) := by
  have hA := A0_ok i
  have hB := B0_ok j
  simp only [condA, condB, Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq] at hA hB
  exact S0.sep_of_local K K (by simp [S0]) W0L (A0 i).1 (B0 j) 3 6 1 1 S0_hyp (by norm_num) (by norm_num)
    (by push_cast; omega) (by omega) (by decide) (by decide) (by decide) S0_W0 (A0 i).2 hA.1 hA.2
    hB.1.1.1 hB.1.1.2 hB.1.2 hB.2 g

/-! ### Back to the original generators -/

/-- the frame change: `x ↦ x`, `y ↦ x⁻¹ y` -/
def ψ : F2 →* F2 := FreeGroup.lift (fun i => if i = 0 then gx else gx⁻¹ * gy)

@[simp] theorem ψ_gx : ψ gx = gx := by simp [ψ, gx]
@[simp] theorem ψ_gy : ψ gy = gx⁻¹ * gy := by simp [ψ, gy]

/-- a token in the original generators (`t = x y`) -/
def ltrY (k : ℕ) : Ltr → F2
  | .x => gx
  | .X => gx⁻¹
  | .z => gx ^ k
  | .Z => (gx ^ k)⁻¹
  | .t => gx * gy
  | .T => (gx * gy)⁻¹

/-- a token word in the original generators -/
def toF2y (k : ℕ) : List Ltr → F2
  | [] => 1
  | l :: w => ltrY k l * toF2y k w

theorem ψ_toF2y (k : ℕ) : ∀ w, ψ (toF2y k w) = toF2 k w := by
  intro w
  induction w with
  | nil => simp [toF2y, toF2]
  | cons l w ih =>
    rw [toF2y, toF2, map_mul, ih]
    congr 1
    cases l <;> simp [ltrY, ltrF2]

/-- shape 0's relator `W_K = x^K y⁻¹ x⁻¹ y⁻¹ x y x^{-(K-1)} y²` -/
def W0 (K : ℕ) : F2 := gx ^ K * gy⁻¹ * gx⁻¹ * gy⁻¹ * gx * gy * (gx ^ (K - 1))⁻¹ * gy ^ 2

theorem comm_aux (n : ℕ) (w : F2) : (gx ^ n)⁻¹ * (gx⁻¹ * w) = gx⁻¹ * ((gx ^ n)⁻¹ * w) := by
  rw [← mul_assoc, ← mul_assoc, ← mul_inv_rev, ← mul_inv_rev, ← pow_succ, ← pow_succ']

theorem ψ_W0 (K : ℕ) (hK : 1 ≤ K) : ψ (W0 K) = toF2 K W0L := by
  obtain ⟨K', rfl⟩ : ∃ K', K = K' + 1 := ⟨K - 1, by omega⟩
  simp only [W0, W0L, toF2, ltrF2, map_mul, map_inv, map_pow, ψ_gx, ψ_gy, Nat.add_sub_cancel, pow_succ,
    pow_zero, one_mul, mul_one, mul_inv_rev, inv_inv, mul_assoc, mul_inv_cancel_left, comm_aux]

theorem map_mem_nc (φ : F2 →* F2) (W x : F2) (h : x ∈ Subgroup.normalClosure ({W} : Set F2)) :
    φ x ∈ Subgroup.normalClosure ({φ W} : Set F2) := by
  have hle : Subgroup.normalClosure ({W} : Set F2) ≤ (Subgroup.normalClosure ({φ W} : Set F2)).comap φ := by
    apply Subgroup.normalClosure_le_normal
    intro w hw
    rw [Set.mem_singleton_iff] at hw
    subst hw
    exact Subgroup.subset_normalClosure (Set.mem_singleton _)
  exact hle h

/-- **Shape 0 in the original generators**: for every `K ≥ 13`, modulo `W_K = x^K y⁻¹ x⁻¹ y⁻¹ x y x^{-(K-1)} y²`,
every class-A template (written with `t = x y`) is conjugate to neither a fixed-point-free template nor its inverse. -/
theorem S0_sep_orig (K : ℕ) (hK : 13 ≤ K) (i : Fin 53) (j : Fin 17) (g : F2) :
    g * toF2y K (A0 i).1 * g⁻¹ * (toF2y K (B0 j))⁻¹ ∉ Subgroup.normalClosure ({W0 K} : Set F2) ∧
      g * toF2y K (A0 i).1 * g⁻¹ * toF2y K (B0 j) ∉ Subgroup.normalClosure ({W0 K} : Set F2) := by
  obtain ⟨h1, h2⟩ := S0_sep_all K hK i j (ψ g)
  constructor
  · intro h
    apply h1
    have := map_mem_nc ψ _ _ h
    simpa [ψ_W0 K (by omega), ψ_toF2y] using this
  · intro h
    apply h2
    have := map_mem_nc ψ _ _ h
    simpa [ψ_W0 K (by omega), ψ_toF2y] using this

end ACResearch.Round38.UniformShape0

#print axioms ACResearch.Round38.UniformShape0.S0_sep_all
#print axioms ACResearch.Round38.UniformShape0.S0_sep_orig
