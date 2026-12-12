/-
Round 24, track `deformation` (research/round-24-deformation.md, Proposition 6).

Cocommutativity lemma for "order-free" Hopf contractions.

Setting.  A Kuperberg/Hennings-style contraction of a presentation with a Hopf
algebra `H` feeds, for every generator occurring `k` times, the iterated
coproduct `Δ^{(k-1)} Λ` of an integral `Λ` into the occurrences of that
generator.  If the occurrences of a generator carry no order (as is the case
for an abstract presentation or 2-complex, where the order of strands through
a 1-handle is thickening data), the tensor `Δ^{(k-1)} Λ` must be invariant
under permuting its legs.  We show that invariance under the exchange of the
first two legs of `Δ^{(2)} Λ = (Δ ⊗ id) Δ Λ` already forces `H` to be
cocommutative, provided the right translates `f ↦ (id ⊗ f) Δ Λ` exhaust `H`.

The surjectivity hypothesis holds for a nonzero left integral `Λ` of a
finite-dimensional Hopf algebra over a field (Larson–Sweedler; see
S. Montgomery, *Hopf algebras and their actions on rings*, CBMS 82, 1993,
Theorem 2.1.3, applied to the dual Hopf algebra).  That external theorem is
NOT formalized here: it enters only as the hypothesis `hsurj`.

Status: fully checked by Lean, no `sorry`, no `native_decide`, no axioms
beyond Lean/Mathlib's standard ones.
-/
import Mathlib.RingTheory.Coalgebra.Basic

open TensorProduct

namespace ACResearch.Round24.Deformation

variable {R A : Type*} [CommSemiring R] [AddCommMonoid A] [Module R A]

/-- Contract the last tensor leg of `A ⊗ A` with a functional `f`:
`a ⊗ b ↦ f(b) • a`.  For `t ∈ A`, `contract f (Δ t)` is `t₍₁₎ f(t₍₂₎)`. -/
noncomputable def contract (f : A →ₗ[R] R) : A ⊗[R] A →ₗ[R] A :=
  (TensorProduct.rid R A).toLinearMap ∘ₗ LinearMap.lTensor A f

/-- Contract the last tensor leg of `(A ⊗ A) ⊗ A` with a functional `f`. -/
noncomputable def contract2 (f : A →ₗ[R] R) : (A ⊗[R] A) ⊗[R] A →ₗ[R] A ⊗[R] A :=
  (TensorProduct.rid R (A ⊗[R] A)).toLinearMap ∘ₗ LinearMap.lTensor (A ⊗[R] A) f

theorem contract_tmul (f : A →ₗ[R] R) (a b : A) : contract f (a ⊗ₜ b) = f b • a := by
  simp [contract]

theorem contract2_tmul (f : A →ₗ[R] R) (u : A ⊗[R] A) (b : A) :
    contract2 f (u ⊗ₜ b) = f b • u := by
  simp [contract2]

variable [Coalgebra R A]

/-- `Δ (t₍₁₎ f(t₍₂₎)) = t₍₁₎ ⊗ t₍₂₎ f(t₍₃₎)`, as an identity of linear maps. -/
theorem comul_comp_contract (f : A →ₗ[R] R) :
    Coalgebra.comul ∘ₗ contract f =
      contract2 f ∘ₗ LinearMap.rTensor A (Coalgebra.comul : A →ₗ[R] A ⊗[R] A) := by
  apply TensorProduct.ext'
  intro a b
  simp [contract_tmul, contract2_tmul]

omit [Coalgebra R A] in
/-- Contracting the last leg commutes with exchanging the first two legs. -/
theorem comm_comp_contract2 (f : A →ₗ[R] R) :
    (TensorProduct.comm R A A).toLinearMap ∘ₗ contract2 f =
      contract2 f ∘ₗ LinearMap.rTensor A (TensorProduct.comm R A A).toLinearMap := by
  apply TensorProduct.ext_threefold
  intro x y z
  simp [contract2_tmul]

/-- **Cocommutativity lemma.**  If the right translates of `t` exhaust `A` and the
first two legs of `(Δ ⊗ id) Δ t` are symmetric, then `Δ` is cocommutative. -/
theorem comm_comp_comul_of_symmetric (t : A)
    (hsurj : Function.Surjective fun f : A →ₗ[R] R => contract f (Coalgebra.comul t))
    (hsym : LinearMap.rTensor A (TensorProduct.comm R A A).toLinearMap
        (LinearMap.rTensor A (Coalgebra.comul : A →ₗ[R] A ⊗[R] A) (Coalgebra.comul t)) =
      LinearMap.rTensor A (Coalgebra.comul : A →ₗ[R] A ⊗[R] A) (Coalgebra.comul t)) :
    (TensorProduct.comm R A A).toLinearMap ∘ₗ (Coalgebra.comul : A →ₗ[R] A ⊗[R] A) =
      Coalgebra.comul := by
  apply LinearMap.ext
  intro c
  obtain ⟨f, rfl⟩ := hsurj c
  have h1 := LinearMap.congr_fun (comul_comp_contract (R := R) f) (Coalgebra.comul t)
  have h2 := LinearMap.congr_fun (comm_comp_contract2 (R := R) f)
    (LinearMap.rTensor A (Coalgebra.comul : A →ₗ[R] A ⊗[R] A) (Coalgebra.comul t))
  simp only [LinearMap.comp_apply] at h1 h2 ⊢
  rw [h1, h2, hsym]

/-- The same conclusion packaged as Mathlib's `Coalgebra.IsCocomm`. -/
theorem isCocomm_of_symmetric (t : A)
    (hsurj : Function.Surjective fun f : A →ₗ[R] R => contract f (Coalgebra.comul t))
    (hsym : LinearMap.rTensor A (TensorProduct.comm R A A).toLinearMap
        (LinearMap.rTensor A (Coalgebra.comul : A →ₗ[R] A ⊗[R] A) (Coalgebra.comul t)) =
      LinearMap.rTensor A (Coalgebra.comul : A →ₗ[R] A ⊗[R] A) (Coalgebra.comul t)) :
    Coalgebra.IsCocomm R A :=
  ⟨comm_comp_comul_of_symmetric t hsurj hsym⟩

end ACResearch.Round24.Deformation

#print axioms ACResearch.Round24.Deformation.isCocomm_of_symmetric
