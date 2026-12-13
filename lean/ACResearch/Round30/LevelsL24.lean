import ACResearch.Round26.QnUniform
import ACResearch.Round27.CokernelAutCert
import ACResearch.Round30.LevelsL246m2Cert
import ACResearch.Round30.LevelsL2414m2Cert
import ACResearch.Round30.LevelsL246m3Cert
import ACResearch.Round30.LevelsL2414m3Cert

/-!
# Round 30 (levels track): levels 2 and 3 of the length-24 towers L24_6 and L24_14

Round 29 left `L24_6 = XXXYYxxxyXYXXyyxxxYYXyxy` and `L24_14 = XXXYYxyyxxYXXXyxYYXyxxxy` as the
first length-24 F₂″ classes open already at level 2 (no flip witness).  Both lie in the normal
closures `⟨⟨y²⟩⟩` and `⟨⟨x³⟩⟩` of `F₂`.  Hence for every cyclic conjugate `W` of `R^{±1}` and
`c ∈ {y^{±1}}` (level 2) or `c ∈ {x^{±1}}` (level 3) the flip cokernel `⟨x, y | W c, c^m⟩` is
cyclic: `W = 1` modulo `c^m`, so `c = 1`.  With a side-B witness `AK(3) ~AC (W c, v)` in `F₂`
(generated certificates `Levels*Cert.acEquiv_wit`), TH05 Theorem 1⁺ (`pair_metabelian_cokernel`)
closes the tower (Round 29 Corollary D2; no side-A condition is needed).

`level_of_witness` is the generic statement (exponent `n`, `W = g⁻¹ R^{±1} g`).  The four instances
`level2_L246`, `level3_L246`, `level2_L2414`, `level3_L2414` hold for every group `Q` and surjection
`φ : F₂ ↠ Q` in which `φ(R)^m = 1`; the `_Q` versions specialise to `⟨x, y | R^m⟩`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round30.LevelsL24

open Function ACResearch.Round24 ACResearch.Round26 ACResearch.Round26.QnUniform
open ACResearch.Round30.LevelsDeriv

/-! ## Exponent sums of literal words -/

/-- exponent vector of one letter -/
def evLetter (a : Fin 2 × Bool) : ℤ × ℤ :=
  if a.1 = 0 then (if a.2 then (1, 0) else (-1, 0)) else (if a.2 then (0, 1) else (0, -1))

/-- exponent vector of a literal word -/
def evL : Cert.Word → ℤ × ℤ
  | [] => (0, 0)
  | a :: w => evLetter a + evL w

theorem ev_mk (w : Cert.Word) : ev (FreeGroup.mk w) = evL w := by
  induction w with
  | nil => show ev 1 = (0, 0); simp [ev]; rfl
  | cons a w ih =>
    obtain ⟨i, b⟩ := a
    have hsplit : FreeGroup.mk ((i, b) :: w) = FreeGroup.mk [(i, b)] * FreeGroup.mk w := by
      rw [FreeGroup.mul_mk]; rfl
    rw [hsplit, ev_mul, ih]
    show _ = evLetter (i, b) + evL w
    congr 1
    fin_cases i <;> cases b
    · show ev (FreeGroup.of (0 : Fin 2))⁻¹ = _
      rw [ev_inv]; erw [ev_X]; rfl
    · show ev (FreeGroup.of (0 : Fin 2)) = _
      erw [ev_X]; rfl
    · show ev (FreeGroup.of (1 : Fin 2))⁻¹ = _
      rw [ev_inv]; erw [ev_Y]; rfl
    · show ev (FreeGroup.of (1 : Fin 2)) = _
      erw [ev_Y]; rfl

/-! ## The generic closure -/

theorem pow_conj_eq_one {M : Type*} [Group M] {a g : M} {n : ℕ} (h : a ^ n = 1) :
    (g⁻¹ * a * g) ^ n = 1 := by
  have : g⁻¹ * a * g = g⁻¹ * a * g⁻¹⁻¹ := by rw [inv_inv]
  rw [this, conj_pow, h, mul_one, mul_inv_cancel]

/-- **Generic closure of `⟨x, y | R^n⟩` from a witness with a cyclic cokernel.** -/
theorem level_of_witness (n : ℕ) {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    {sW tW cW WW RW cnW gW : Cert.Word} {e : Bool} {pq : Fin 2 → Cert.Word} {deriv : List Atom}
    {d : F2}
    (hwit : ACEquiv (Cert.decode QnUniformCert.ak3) (Cert.decode ![sW, tW]))
    (hpqAC : ACEquiv (Cert.decode pq) (Cert.decode ![[Cert.x], [Cert.y]]))
    (hs : FreeGroup.mk sW = FreeGroup.mk WW * FreeGroup.mk cW)
    (hcn : FreeGroup.mk cnW = FreeGroup.mk cW ^ n)
    (hconj : FreeGroup.mk WW =
      (FreeGroup.mk gW)⁻¹ * (if e then FreeGroup.mk RW else (FreeGroup.mk RW)⁻¹) * FreeGroup.mk gW)
    (hder : foldA sW cnW [] deriv = FreeGroup.reduce cW)
    (hevs : evL sW = evL (pq 0)) (hevt : evL tW = evL (pq 1))
    (hpqgen : Subgroup.closure ({FreeGroup.mk (pq 0), FreeGroup.mk (pq 1)} : Set F2) = ⊤)
    (hcd : Subgroup.closure ({FreeGroup.mk cW, d} : Set F2) = ⊤)
    (hR : φ (FreeGroup.mk RW) ^ n = 1) :
    ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  set s := φ (FreeGroup.mk sW) with hs'
  set t := φ (FreeGroup.mk tW) with ht'
  set p := φ (FreeGroup.mk (pq 0)) with hp'
  set q := φ (FreeGroup.mk (pq 1)) with hq'
  have hW : φ (FreeGroup.mk WW) ^ n = 1 := by
    rw [hconj, map_mul, map_mul, map_inv]
    apply pow_conj_eq_one
    cases e
    · simp only [Bool.false_eq_true, ↓reduceIte, map_inv, inv_pow, hR, inv_one]
    · simpa using hR
  have h1 : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) ![s, t] := by
    have := hwit.map φ
    convert this using 1
    funext i; fin_cases i <;> rfl
  have h3 : ACEquiv ![p, q] (φ ∘ basis 2) := by
    have := hpqAC.map φ
    rw [Cert.decode_basis] at this
    convert this using 1
    funext i; fin_cases i <;> rfl
  have h2 : ACEquiv ![s, t] ![p, q] := by
    apply pair_metabelian_cokernel
    · have := congrArg (Subgroup.map φ) hpqgen
      rwa [MonoidHom.map_closure, Set.image_pair, Subgroup.map_top_of_surjective φ hφ] at this
    · have := map_mem_commutator φ (mem_commutator_of_ev_eq (a := FreeGroup.mk sW)
        (b := FreeGroup.mk (pq 0)) (by rw [ev_mk, ev_mk]; exact hevs))
      rwa [map_mul, map_inv] at this
    · have := map_mem_commutator φ (mem_commutator_of_ev_eq (a := FreeGroup.mk tW)
        (b := FreeGroup.mk (pq 1)) (by rw [ev_mk, ev_mk]; exact hevt))
      rwa [map_mul, map_inv] at this
    · have hF := hwit.normalClosure_eq
      rw [ak3_normalClosure, range_pair] at hF
      have := congrArg (Subgroup.map φ) hF
      rw [Subgroup.map_top_of_surjective φ hφ, Subgroup.map_normalClosure _ φ hφ,
        Set.image_pair] at this
      exact this.symm
    · set S := Subgroup.normalClosure ({s} : Set Q)
      set ρ : F2 →* Q ⧸ S := (QuotientGroup.mk' S).comp φ with hρ
      have hρs : Surjective ρ := (QuotientGroup.mk'_surjective S).comp hφ
      have hs1 : ρ (FreeGroup.mk sW) = 1 := by
        rw [hρ, MonoidHom.comp_apply, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
        exact Subgroup.subset_normalClosure rfl
      have hW' : ρ (FreeGroup.mk WW) ^ n = 1 := by
        rw [hρ, MonoidHom.comp_apply, ← map_pow, hW, map_one]
      have hcW : ρ (FreeGroup.mk cW) = (ρ (FreeGroup.mk WW))⁻¹ := by
        rw [hs, map_mul] at hs1
        exact eq_inv_of_mul_eq_one_right hs1
      have hcn1 : ρ (FreeGroup.mk cnW) = 1 := by
        rw [hcn, map_pow, hcW, inv_pow, hW', inv_one]
      have hc1 : ρ (FreeGroup.mk cW) = 1 := map_eq_one_of_foldA ρ hs1 hcn1 hder
      have hgen : Subgroup.closure ({ρ d} : Set (Q ⧸ S)) = ⊤ := by
        have := congrArg (Subgroup.map ρ) hcd
        rw [MonoidHom.map_closure, Set.image_pair, Subgroup.map_top_of_surjective ρ hρs, hc1,
          show ({1, ρ d} : Set (Q ⧸ S)) = insert 1 {ρ d} from rfl,
          Subgroup.closure_insert_one] at this
        exact this
      intro u _ v _
      have hu : u ∈ Subgroup.zpowers (ρ d) := by
        rw [Subgroup.zpowers_eq_closure, hgen]; trivial
      have hv : v ∈ Subgroup.zpowers (ρ d) := by
        rw [Subgroup.zpowers_eq_closure, hgen]; trivial
      obtain ⟨i, rfl⟩ := Subgroup.mem_zpowers_iff.mp hu
      obtain ⟨j, rfl⟩ := Subgroup.mem_zpowers_iff.mp hv
      exact (Commute.zpow_zpow_self (ρ d) i j).eq
  exact h1.trans (h2.trans h3)

/-! ## Generation facts -/

theorem closure_of_mem {a b : F2} (hX : X ∈ Subgroup.closure ({a, b} : Set F2))
    (hY : Y ∈ Subgroup.closure ({a, b} : Set F2)) : Subgroup.closure ({a, b} : Set F2) = ⊤ := by
  rw [eq_top_iff, ← closure_XY, Subgroup.closure_le]
  rintro _ (rfl | rfl)
  · exact hX
  · exact hY

/-- The quotient `⟨x, y | w⟩` of `F₂` and its projection. -/
abbrev Qw (w : F2) := F2 ⧸ Subgroup.normalClosure ({w} : Set F2)
abbrev πw (w : F2) : F2 →* Qw w := QuotientGroup.mk' _

theorem πw_surj (w : F2) : Surjective (πw w) := QuotientGroup.mk'_surjective _

theorem πw_pow (r : F2) (n : ℕ) : πw (r ^ n) r ^ n = 1 := by
  rw [← map_pow, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
  exact Subgroup.subset_normalClosure rfl

/-! ## L24_6, level 2 (`W c` with `c = y⁻¹`, `v = XYXyxy`, basis `(y⁻¹, x⁻¹y)`) -/

section L246m2
open ACResearch.Round30.LevelsL246m2Cert

abbrev R246 : F2 := FreeGroup.mk RW

theorem level2_L246 {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    (hR : φ R246 ^ 2 = 1) : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  have hc : FreeGroup.mk cW = Y⁻¹ := by decide
  refine level_of_witness 2 φ hφ (e := false) (d := X) acEquiv_wit acEquiv_pq
    (by rw [FreeGroup.mul_mk]; exact FreeGroup.reduce.exact (by decide))
    (by rw [pow_succ, pow_one, FreeGroup.mul_mk]; rfl) W_conj deriv_ok (by decide) (by decide)
    ?_ ?_ hR
  · have hp : FreeGroup.mk (pqW 0) = Y⁻¹ := by decide
    have hq : FreeGroup.mk (pqW 1) = X⁻¹ * Y := by decide
    rw [hp, hq]
    have hm1 : Y⁻¹ ∈ Subgroup.closure ({Y⁻¹, X⁻¹ * Y} : Set F2) := Subgroup.subset_closure (by simp)
    have hm2 : X⁻¹ * Y ∈ Subgroup.closure ({Y⁻¹, X⁻¹ * Y} : Set F2) :=
      Subgroup.subset_closure (by simp)
    apply closure_of_mem
    · have key := Subgroup.inv_mem _ (Subgroup.mul_mem _ hm2 hm1)
      have e : ((X⁻¹ * Y) * Y⁻¹)⁻¹ = X := by group
      rwa [e] at key
    · rw [← inv_inv Y]; exact Subgroup.inv_mem _ hm1
  · rw [hc]
    apply closure_of_mem
    · exact Subgroup.subset_closure (by simp)
    · rw [← inv_inv Y]; exact Subgroup.inv_mem _ (Subgroup.subset_closure (by simp))

theorem level2_L246_Q : ACEquiv (πw (R246 ^ 2) ∘ Cert.decode QnUniformCert.ak3)
    (πw (R246 ^ 2) ∘ basis 2) := level2_L246 _ (πw_surj _) (πw_pow _ 2)

end L246m2

/-! ## L24_14, level 2 (`c = y`, `v = XXyyxyy`, basis `(y, x⁻¹y⁴)`) -/

section L2414m2
open ACResearch.Round30.LevelsL2414m2Cert

abbrev R2414 : F2 := FreeGroup.mk RW

theorem level2_L2414 {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    (hR : φ R2414 ^ 2 = 1) : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  have hc : FreeGroup.mk cW = Y := by decide
  refine level_of_witness 2 φ hφ (e := false) (d := X) acEquiv_wit acEquiv_pq
    (by rw [FreeGroup.mul_mk]; exact FreeGroup.reduce.exact (by decide))
    (by rw [pow_succ, pow_one, FreeGroup.mul_mk]; rfl) W_conj deriv_ok (by decide) (by decide)
    ?_ ?_ hR
  · have hp : FreeGroup.mk (pqW 0) = Y := by decide
    have hq : FreeGroup.mk (pqW 1) = X⁻¹ * Y * Y * Y * Y := by decide
    rw [hp, hq]
    have hm1 : Y ∈ Subgroup.closure ({Y, X⁻¹ * Y * Y * Y * Y} : Set F2) :=
      Subgroup.subset_closure (by simp)
    have hm2 : X⁻¹ * Y * Y * Y * Y ∈ Subgroup.closure ({Y, X⁻¹ * Y * Y * Y * Y} : Set F2) :=
      Subgroup.subset_closure (by simp)
    apply closure_of_mem
    · have hi := Subgroup.inv_mem _ hm1
      have key := Subgroup.inv_mem _ (Subgroup.mul_mem _ (Subgroup.mul_mem _ (Subgroup.mul_mem _
        (Subgroup.mul_mem _ hm2 hi) hi) hi) hi)
      have e : ((X⁻¹ * Y * Y * Y * Y) * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹)⁻¹ = X := by group
      rwa [e] at key
    · exact hm1
  · rw [hc]
    apply closure_of_mem
    · exact Subgroup.subset_closure (by simp)
    · exact Subgroup.subset_closure (by simp)

theorem level2_L2414_Q : ACEquiv (πw (R2414 ^ 2) ∘ Cert.decode QnUniformCert.ak3)
    (πw (R2414 ^ 2) ∘ basis 2) := level2_L2414 _ (πw_surj _) (πw_pow _ 2)

end L2414m2

/-! ## L24_6, level 3 (`c = x⁻¹`, `v = XYYXy`, basis `(x⁻¹, x⁻²y⁻¹)`) -/

section L246m3
open ACResearch.Round30.LevelsL246m3Cert

theorem level3_L246 {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    (hR : φ R246 ^ 3 = 1) : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  have hc : FreeGroup.mk cW = X⁻¹ := by decide
  have hRR : FreeGroup.mk RW = R246 := rfl
  refine level_of_witness 3 φ hφ (e := false) (d := Y) acEquiv_wit acEquiv_pq
    (by rw [FreeGroup.mul_mk]; exact FreeGroup.reduce.exact (by decide))
    (by rw [pow_succ, pow_succ, pow_one, FreeGroup.mul_mk, FreeGroup.mul_mk]; rfl) W_conj deriv_ok
    (by decide) (by decide) ?_ ?_ (by rw [hRR]; exact hR)
  · have hp : FreeGroup.mk (pqW 0) = X⁻¹ := by decide
    have hq : FreeGroup.mk (pqW 1) = X⁻¹ * X⁻¹ * Y⁻¹ := by decide
    rw [hp, hq]
    have hm1 : X⁻¹ ∈ Subgroup.closure ({X⁻¹, X⁻¹ * X⁻¹ * Y⁻¹} : Set F2) :=
      Subgroup.subset_closure (by simp)
    have hm2 : X⁻¹ * X⁻¹ * Y⁻¹ ∈ Subgroup.closure ({X⁻¹, X⁻¹ * X⁻¹ * Y⁻¹} : Set F2) :=
      Subgroup.subset_closure (by simp)
    apply closure_of_mem
    · rw [← inv_inv X]; exact Subgroup.inv_mem _ hm1
    · have key := Subgroup.inv_mem _ (Subgroup.mul_mem _ (Subgroup.mul_mem _
        (Subgroup.inv_mem _ hm1) (Subgroup.inv_mem _ hm1)) hm2)
      have e : ((X⁻¹)⁻¹ * (X⁻¹)⁻¹ * (X⁻¹ * X⁻¹ * Y⁻¹))⁻¹ = Y := by group
      rwa [e] at key
  · rw [hc]
    apply closure_of_mem
    · rw [← inv_inv X]; exact Subgroup.inv_mem _ (Subgroup.subset_closure (by simp))
    · exact Subgroup.subset_closure (by simp)

theorem level3_L246_Q : ACEquiv (πw (R246 ^ 3) ∘ Cert.decode QnUniformCert.ak3)
    (πw (R246 ^ 3) ∘ basis 2) := level3_L246 _ (πw_surj _) (πw_pow _ 3)

end L246m3

/-! ## L24_14, level 3 (`c = x⁻¹`, `v = XYXyy`, basis `(x⁻¹, x⁻²y)`) -/

section L2414m3
open ACResearch.Round30.LevelsL2414m3Cert

theorem level3_L2414 {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    (hR : φ R2414 ^ 3 = 1) : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  have hc : FreeGroup.mk cW = X⁻¹ := by decide
  have hRR : FreeGroup.mk RW = R2414 := rfl
  refine level_of_witness 3 φ hφ (e := true) (d := Y) acEquiv_wit acEquiv_pq
    (by rw [FreeGroup.mul_mk]; exact FreeGroup.reduce.exact (by decide))
    (by rw [pow_succ, pow_succ, pow_one, FreeGroup.mul_mk, FreeGroup.mul_mk]; rfl) W_conj deriv_ok
    (by decide) (by decide) ?_ ?_ (by rw [hRR]; exact hR)
  · have hp : FreeGroup.mk (pqW 0) = X⁻¹ := by decide
    have hq : FreeGroup.mk (pqW 1) = X⁻¹ * X⁻¹ * Y := by decide
    rw [hp, hq]
    have hm1 : X⁻¹ ∈ Subgroup.closure ({X⁻¹, X⁻¹ * X⁻¹ * Y} : Set F2) :=
      Subgroup.subset_closure (by simp)
    have hm2 : X⁻¹ * X⁻¹ * Y ∈ Subgroup.closure ({X⁻¹, X⁻¹ * X⁻¹ * Y} : Set F2) :=
      Subgroup.subset_closure (by simp)
    apply closure_of_mem
    · rw [← inv_inv X]; exact Subgroup.inv_mem _ hm1
    · have key := Subgroup.mul_mem _ (Subgroup.mul_mem _ (Subgroup.inv_mem _ hm1)
        (Subgroup.inv_mem _ hm1)) hm2
      have e : (X⁻¹)⁻¹ * (X⁻¹)⁻¹ * (X⁻¹ * X⁻¹ * Y) = Y := by group
      rwa [e] at key
  · rw [hc]
    apply closure_of_mem
    · rw [← inv_inv X]; exact Subgroup.inv_mem _ (Subgroup.subset_closure (by simp))
    · exact Subgroup.subset_closure (by simp)

theorem level3_L2414_Q : ACEquiv (πw (R2414 ^ 3) ∘ Cert.decode QnUniformCert.ak3)
    (πw (R2414 ^ 3) ∘ basis 2) := level3_L2414 _ (πw_surj _) (πw_pow _ 3)

end L2414m3

end ACResearch.Round30.LevelsL24

#print axioms ACResearch.Round30.LevelsL24.ev_mk
#print axioms ACResearch.Round30.LevelsL24.level_of_witness
#print axioms ACResearch.Round30.LevelsL24.level2_L246_Q
#print axioms ACResearch.Round30.LevelsL24.level2_L2414_Q
#print axioms ACResearch.Round30.LevelsL24.level3_L246_Q
#print axioms ACResearch.Round30.LevelsL24.level3_L2414_Q
