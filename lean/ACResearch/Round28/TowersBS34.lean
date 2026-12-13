import ACResearch.Round27.CokernelL20
import ACResearch.Round28.TowersBS34Cert
import ACResearch.Round28.TowersBaumslagPQ

/-!
# Round 28 (towers track): a BS(3,4)-type Baumslag coordinate of AK(3)

`TowersBS34Cert.acEquiv_BS34` (generated, 11 primitive moves; also accepted by
`experiments/round24_coordinator_acverify.py`) shows that AK(3) is AC-equivalent in `F₂` to
`(sBS34, tBS34)` with

  `sBS34 = y x⁻¹ y⁻¹ x y⁻⁴ x⁻¹ y x y²`,   `tBS34 = y x⁻¹ y⁻¹ x⁻¹ y x`.

A cyclic conjugate of `sBS34` is `C⁻¹ y³ C y⁻⁴` with `C = x⁻¹ y⁻¹ x`, a conjugate of `y⁻¹`
(`bs34_relation`).  By the Baumslag lemma for `BS(p, p+1)`-type relations
(`TowersBaumslagPQ.baumslag_pq`, `p = 3`), finite order of the image of `y` in `Q/⟨⟨φ(sBS34)⟩⟩`
forces that image to be `1`; the cokernel is then cyclic and TH05 Theorem 1⁺
(`pair_metabelian_cokernel`) applies (`not_obstructs_of_bs34type_torsion`).

This is a new necessary condition on obstructing quotients of AK(3): in every automorphic frame,
the base element must have infinite order modulo this coordinate.  (The earlier BS(3,4) coordinates
`r₂`, `C′` have cokernel `BS(3,4)`, whose second derived subgroup is free, so by barrier (a) of
Round 27 they cannot close `F₂″` towers.  The cokernel of `sBS34` is an HNN extension of `BS(4,3)`
along infinite cyclic subgroups, with Alexander polynomial 1 (computed) and not residually finite,
so, like the Baumslag–Gersten coordinate, it escapes both barriers of Round 27.)

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round28.TowersBS34

open Function ACResearch.Round24 ACResearch.Round26 ACResearch.Round26.QnUniform
open ACResearch.Round28.TowersBS34Cert ACResearch.Round28.TowersBaumslagPQ
open scoped commutatorElement

theorem start_eq : startBS34 = QnUniformCert.ak3 := by decide

theorem mk_sBS34 : FreeGroup.mk sBS34 =
    Y * X⁻¹ * Y⁻¹ * X * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * X⁻¹ * Y * X * Y * Y := by decide
theorem mk_tBS34 : FreeGroup.mk tBS34 = Y * X⁻¹ * Y⁻¹ * X⁻¹ * Y * X := by decide

/-- `(y⁻¹, x⁻¹ y)`: a basis with the exponent sums of `(sBS34, tBS34)`. -/
def pqBS34 : Fin 2 → Cert.Word := ![[Cert.Y], [Cert.X, Cert.y]]
def movesPQ : List Cert.Move := [.mul 0 1, .inv 0, .mul 1 0, .conj 0 [Cert.y]]
theorem check_pqBS34 : Cert.check pqBS34 ![[Cert.x], [Cert.y]] movesPQ = true := by decide
theorem acEquiv_pqBS34 : ACEquiv (Cert.decode pqBS34) (Cert.decode ![[Cert.x], [Cert.y]]) :=
  Cert.check_sound check_pqBS34
theorem mk_pBS34 : FreeGroup.mk (pqBS34 0) = Y⁻¹ := by decide
theorem mk_qBS34 : FreeGroup.mk (pqBS34 1) = X⁻¹ * Y := by decide

theorem ev_sBS34 : ev (FreeGroup.mk sBS34) = ev (FreeGroup.mk (pqBS34 0)) := by
  rw [mk_sBS34, mk_pBS34]; simp only [ev_mul, ev_inv, ev_X, ev_Y]; decide
theorem ev_tBS34 : ev (FreeGroup.mk tBS34) = ev (FreeGroup.mk (pqBS34 1)) := by
  rw [mk_tBS34, mk_qBS34]; simp only [ev_mul, ev_inv, ev_X, ev_Y]; decide

/-- In any image of `F₂` killing `sBS34`, `C = x⁻¹ y⁻¹ x` satisfies `C⁻¹ y³ C = y⁴`. -/
theorem bs34_relation {M : Type*} [Group M] (ρ : F2 →* M) (hs1 : ρ (FreeGroup.mk sBS34) = 1) :
    ((ρ X)⁻¹ * (ρ Y)⁻¹ * ρ X)⁻¹ * ρ Y ^ 3 * ((ρ X)⁻¹ * (ρ Y)⁻¹ * ρ X) = ρ Y ^ (3 + 1) := by
  set a := ρ X
  set b := ρ Y
  have hrel : b * a⁻¹ * b⁻¹ * a * b⁻¹ * b⁻¹ * b⁻¹ * b⁻¹ * a⁻¹ * b * a * b * b = 1 := by
    rw [mk_sBS34] at hs1
    simpa only [map_mul, map_inv] using hs1
  -- the rotation `u⁻¹ s u` with `u = y x⁻¹ y⁻¹ x y⁻⁴`
  have e : (a⁻¹ * b⁻¹ * a)⁻¹ * b ^ 3 * (a⁻¹ * b⁻¹ * a) * (b ^ (3 + 1))⁻¹ =
      (b * a⁻¹ * b⁻¹ * a * b⁻¹ * b⁻¹ * b⁻¹ * b⁻¹)⁻¹ *
      (b * a⁻¹ * b⁻¹ * a * b⁻¹ * b⁻¹ * b⁻¹ * b⁻¹ * a⁻¹ * b * a * b * b) *
      (b * a⁻¹ * b⁻¹ * a * b⁻¹ * b⁻¹ * b⁻¹ * b⁻¹) := by
    simp only [pow_succ, pow_zero, one_mul]
    group
  rw [hrel, mul_one, inv_mul_cancel] at e
  exact mul_inv_eq_one.mp e

/-- **Theorem (coordinate `sBS34`).**  If the image of `y` in `Q/⟨⟨φ(sBS34)⟩⟩` has finite order,
then `φ` does not obstruct AK(3). -/
theorem not_obstructs_of_bs34type_torsion {Q : Type*} [Group Q] (φ : F2 →* Q)
    (hφ : Surjective φ) {n : ℕ} (hn : 0 < n)
    (htor : (QuotientGroup.mk' (Subgroup.normalClosure {φ (FreeGroup.mk sBS34)})) (φ Y) ^ n = 1) :
    ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  set s := φ (FreeGroup.mk sBS34) with hs
  set t := φ (FreeGroup.mk tBS34) with ht
  set p := φ (FreeGroup.mk (pqBS34 0)) with hp
  set q := φ (FreeGroup.mk (pqBS34 1)) with hq
  have h1 : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) ![s, t] := by
    have := acEquiv_BS34.map φ
    rw [start_eq] at this
    convert this using 1
    funext i; fin_cases i <;> rfl
  have h3 : ACEquiv ![p, q] (φ ∘ basis 2) := by
    have := acEquiv_pqBS34.map φ
    rw [Cert.decode_basis] at this
    convert this using 1
    funext i; fin_cases i <;> rfl
  have h2 : ACEquiv ![s, t] ![p, q] := by
    apply pair_metabelian_cokernel
    · -- `(p, q)` generates `Q`
      have hXY := closure_image_XY φ hφ
      have hp' : p = (φ Y)⁻¹ := by rw [hp, mk_pBS34, map_inv]
      have hq' : q = (φ X)⁻¹ * φ Y := by rw [hq, mk_qBS34, map_mul, map_inv]
      rw [eq_top_iff, ← hXY, Subgroup.closure_le]
      have hpm : p ∈ Subgroup.closure ({p, q} : Set Q) := Subgroup.subset_closure (by simp)
      have hqm : q ∈ Subgroup.closure ({p, q} : Set Q) := Subgroup.subset_closure (by simp)
      rintro _ (rfl | rfl)
      · have : φ X = (q * p)⁻¹ := by rw [hp', hq']; group
        rw [this]
        exact Subgroup.inv_mem _ (Subgroup.mul_mem _ hqm hpm)
      · have : φ Y = p⁻¹ := by rw [hp']; group
        rw [this]
        exact Subgroup.inv_mem _ hpm
    · have := map_mem_commutator φ (mem_commutator_of_ev_eq ev_sBS34)
      rwa [map_mul, map_inv] at this
    · have := map_mem_commutator φ (mem_commutator_of_ev_eq ev_tBS34)
      rwa [map_mul, map_inv] at this
    · -- `(s, t)` normally generates `Q`
      have hF := acEquiv_BS34.normalClosure_eq
      rw [start_eq, ak3_normalClosure, range_pair] at hF
      have := congrArg (Subgroup.map φ) hF
      rw [Subgroup.map_top_of_surjective φ hφ, Subgroup.map_normalClosure _ φ hφ,
        Set.image_pair] at this
      exact this.symm
    · -- the cokernel `Q/⟨⟨s⟩⟩` is cyclic
      set S := Subgroup.normalClosure ({s} : Set Q)
      set ρ : F2 →* Q ⧸ S := (QuotientGroup.mk' S).comp φ with hρ
      have hρs : Surjective ρ := (QuotientGroup.mk'_surjective S).comp hφ
      have hs1 : ρ (FreeGroup.mk sBS34) = 1 := by
        rw [hρ, MonoidHom.comp_apply, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
        exact Subgroup.subset_normalClosure rfl
      have hgen : Subgroup.closure ({ρ X, ρ Y} : Set (Q ⧸ S)) = ⊤ := closure_image_XY ρ hρs
      have hc := bs34_relation ρ hs1
      have htor' : ρ Y ^ n = 1 := htor
      have hY1 : ρ Y = 1 := by
        refine baumslag_pq hc (g := (ρ X)⁻¹) (j := -1) ?_ hn htor'
        rw [zpow_neg_one, inv_inv]
      have hcyc : Subgroup.closure ({ρ X} : Set (Q ⧸ S)) = ⊤ := by
        rw [hY1, Set.pair_comm, show ({1, ρ X} : Set (Q ⧸ S)) = insert 1 {ρ X} from rfl,
          Subgroup.closure_insert_one] at hgen
        exact hgen
      intro u _ v _
      have hu : u ∈ Subgroup.zpowers (ρ X) := by
        rw [Subgroup.zpowers_eq_closure, hcyc]; trivial
      have hv : v ∈ Subgroup.zpowers (ρ X) := by
        rw [Subgroup.zpowers_eq_closure, hcyc]; trivial
      obtain ⟨i, rfl⟩ := Subgroup.mem_zpowers_iff.mp hu
      obtain ⟨j, rfl⟩ := Subgroup.mem_zpowers_iff.mp hv
      exact (Commute.zpow_zpow_self (ρ X) i j).eq
  exact h1.trans (h2.trans h3)

#print axioms bs34_relation
#print axioms not_obstructs_of_bs34type_torsion

end ACResearch.Round28.TowersBS34
