import Mathlib.RingTheory.Ideal.MinimalPrime.Basic

/-!
# Round 25, track `kingtv`: Remark F (ideal form)

If `I` is a radical ideal of a commutative ring (i.e. `R ⧸ I` is reduced), then membership in `I`
is decided by the minimal primes of `I`.  This is the logical step behind the primary-decomposition
computations of the report: once Singular has certified that a CRT component `I_{F,ε}` of King's
ideal is radical, the coset `TV(P) + I_{F,ε}` is determined by the images of `TV(P)` modulo the
finitely many minimal primes (i.e. by field-valued, "numerical", solutions of King's equations).
-/

namespace Round25Kingtv

/-- In a radical ideal, `x ∈ I` iff `x` lies in every minimal prime over `I`. -/
theorem mem_iff_forall_minimalPrimes {R : Type*} [CommRing R] (I : Ideal R)
    (hI : I.radical = I) (x : R) :
    x ∈ I ↔ ∀ p ∈ I.minimalPrimes, x ∈ p := by
  have h : sInf I.minimalPrimes = I := by rw [Ideal.sInf_minimalPrimes, hI]
  conv_lhs => rw [← h]
  exact Ideal.mem_sInf

/-- Congruence form: two elements are congruent modulo a radical ideal iff they are congruent
modulo every minimal prime over it. -/
theorem congr_iff_forall_minimalPrimes {R : Type*} [CommRing R] (I : Ideal R)
    (hI : I.radical = I) (f g : R) :
    Ideal.Quotient.mk I f = Ideal.Quotient.mk I g ↔
      ∀ p ∈ I.minimalPrimes, Ideal.Quotient.mk p f = Ideal.Quotient.mk p g := by
  rw [Ideal.Quotient.eq, mem_iff_forall_minimalPrimes I hI]
  constructor
  · intro h p hp
    exact Ideal.Quotient.eq.mpr (h p hp)
  · intro h p hp
    exact Ideal.Quotient.eq.mp (h p hp)

/-- Without radicality only one direction survives: a difference that is nonzero modulo some
minimal prime is nonzero modulo `I` (this direction needs no hypothesis). -/
theorem not_mem_of_not_mem_minimalPrime {R : Type*} [CommRing R] (I : Ideal R) (x : R)
    {p : Ideal R} (hp : p ∈ I.minimalPrimes) (hx : x ∉ p) : x ∉ I :=
  fun h => hx (hp.1.2 h)

end Round25Kingtv

#print axioms Round25Kingtv.mem_iff_forall_minimalPrimes
#print axioms Round25Kingtv.congr_iff_forall_minimalPrimes
#print axioms Round25Kingtv.not_mem_of_not_mem_minimalPrime
