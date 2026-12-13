import Mathlib.Algebra.Group.End
import Mathlib.Algebra.Group.Subgroup.Lattice
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Logic.Relation
import Mathlib.GroupTheory.FreeGroup.Basic
import Mathlib.GroupTheory.FreeGroup.Reduce
import Mathlib.GroupTheory.QuotientGroup.Defs
import Mathlib.Tactic.Group

/-!
# Round 24, chirality track: the stabilizer of an AC class and the quotient reduction

Everything here is proved without `sorry` and without `native_decide` (all `decide` calls
are checked by the kernel; `#print axioms` shows only `propext`, `Classical.choice`,
`Quot.sound`).  Part A works in an arbitrary group `G` (for the application, `G = F(x,y)`);
parts C, D, E work in `F(x,y) = FreeGroup (Fin 2)`; part B is integer arithmetic with 2×2
matrices checked by `decide`.

* `ACStep`, `ACEquiv`: ordinary AC moves on ordered pairs (inversion, right
  multiplication by the other relator, conjugation by an arbitrary element) and the
  equivalence relation they generate.  `ACStep.reverse` shows that every move is undone
  by a finite sequence of moves, so `ACEquiv` coincides with reachability.
* `ACEquiv.map`: a group homomorphism maps AC-equivalent pairs to AC-equivalent pairs.
* `stab U`: the set of automorphisms `σ` with `σ U ~ U` is a subgroup of `MulAut G`
  (`stab`), containing every inner automorphism (`conj_mem_stab`), constant on AC
  classes (`stab_eq_of_equiv`), and conjugated by automorphisms (`mem_stab_act`).
* `stab_eq_top_of_equiv` (research-i Prop. C): if every automorphism fixes the class of
  `B` (for `B = (x,y)` in `F(x,y)` this is Nielsen's theorem, an external classical
  input not formalized here) and `U ~ B`, then `stab U = ⊤`.
* `quotient_reduction`: if `φ : G →* Q` separates `σ U` from `U`, then `φ` or `φ ∘ σ`
  separates `U` from `B`: a quotient that detects chirality already obstructs `U`.
* `frame_step`, `frame_coincidence`, `frame_stabiliser`: soundness of the orbit-graph
  search (report Lemma 4.1).
* `frozen_mul`, `frozen_partner`, `mem_stab_of_frozen`: the frozen-relator lemma
  (research-g Lemma G0) and the abstract hidden-reflection lemma (research-th02 Thm. 1):
  an automorphism mapping `r` to a conjugate of `r^{±1}` and fixing `s` modulo the normal
  closure of `r` lies in `stab (r, s)`.
* Part C (`F2 = FreeGroup (Fin 2)`): `swap_equiv` (interchanging the relators is a composite
  of AC moves), `mem_stab_of_frozen₂`, and the two concrete hidden reflections of
  `C4 = (x⁴yx⁻¹y, xy³xy⁻²)`: `hA_mem_stab` (`x ↦ x, y ↦ x y⁻¹ x⁻⁴`, matrix `[[1,-3],[0,-1]]`),
  `hw_mem_stab` (`x ↦ y² x⁻¹ y⁻³, y ↦ y`, matrix `[[-1,0],[-1,1]]`) and
  `closure_hidden_le_stab`.  Since these two matrices generate `D6` (Part B), this is a
  machine-checked proof of `D ⊆ Ŝ(C4)`, independent of the AC-path certificates; Part E
  computes the two matrices inside Lean and states the result as `D6_le_mu_stab_C4`.
* Part D: the hidden-reflection construction `θ β_n θ⁻¹` in general (`betaN_frozen`,
  `hidden_frozen`, `hidden_mem_stab`, `hidden_mem_stab₂`) and the concrete hidden reflections
  of the double-torus classes `R48`, `R107`, `R137` (and `ι : x ↦ x⁻¹, y ↦ y⁻¹ ∈ S(R48)`),
  with all word identities checked by `decide`.
* Part E: the abelianization `matOf : Aut(F₂) → ℤ^{2×2}` (`ev_aut`, `matOf_mul`: it is
  multiplicative), and `D6_le_mu_stab_C4`, `D6_le_mu_stab_R107`, `G12_le_mu_stab_R48`,
  `G12_le_mu_stab_R137`: every matrix of the 12-element group `D6` (resp. `G12`) is `μ` of
  an automorphism in the stabilizer, i.e. `Ŝ(U)` contains a group of order 12 for each of
  the four persistent classes.

Part B: the 12 matrices of N's group `D6` are closed under multiplication, the matrix
`E1` of `x ↦ x⁻¹, y ↦ y x²` is not in `D6`, `Ty = M2 * E1` for the Nielsen transvection
`Ty` (`y ↦ y x`), and the five Nielsen matrices are explicit products of `E1` and
elements of `D6`.  Together with the classical fact that these Nielsen matrices generate
`GL₂(ℤ)` this gives: a subgroup of `GL₂(ℤ)` containing `D6` is all of `GL₂(ℤ)` as soon
as it contains `Ty` (or `E1`).
-/

namespace ACResearch.Round24.Chirality

section PartA

variable {G : Type*} [Group G]

/-- One ordinary AC move on an ordered pair of relators. -/
inductive ACStep : G × G → G × G → Prop
  | inv₁ (a b : G) : ACStep (a, b) (a⁻¹, b)
  | inv₂ (a b : G) : ACStep (a, b) (a, b⁻¹)
  | mul₁ (a b : G) : ACStep (a, b) (a * b, b)
  | mul₂ (a b : G) : ACStep (a, b) (a, b * a)
  | conj₁ (a b g : G) : ACStep (a, b) (g * a * g⁻¹, b)
  | conj₂ (a b g : G) : ACStep (a, b) (a, g * b * g⁻¹)

/-- AC equivalence of ordered pairs. -/
def ACEquiv (p q : G × G) : Prop := Relation.EqvGen ACStep p q

theorem ACEquiv.refl (p : G × G) : ACEquiv p p := Relation.EqvGen.refl p

theorem ACEquiv.symm {p q : G × G} (h : ACEquiv p q) : ACEquiv q p :=
  Relation.EqvGen.symm _ _ h

theorem ACEquiv.trans {p q r : G × G} (h₁ : ACEquiv p q) (h₂ : ACEquiv q r) : ACEquiv p r :=
  Relation.EqvGen.trans _ _ _ h₁ h₂

theorem ACEquiv.step {p q : G × G} (h : ACStep p q) : ACEquiv p q := Relation.EqvGen.rel _ _ h

/-- Every move is undone by moves, so the generated equivalence relation is reachability. -/
theorem ACStep.reverse {p q : G × G} (h : ACStep p q) : Relation.ReflTransGen ACStep q p := by
  cases h with
  | inv₁ a b =>
      have := ACStep.inv₁ a⁻¹ b
      rw [inv_inv] at this
      exact Relation.ReflTransGen.single this
  | inv₂ a b =>
      have := ACStep.inv₂ a b⁻¹
      rw [inv_inv] at this
      exact Relation.ReflTransGen.single this
  | mul₁ a b =>
      -- (ab, b) → (ab, b⁻¹) → (a, b⁻¹) → (a, b)
      have s1 := ACStep.inv₂ (a * b) b
      have s2 := ACStep.mul₁ (a * b) b⁻¹
      have s3 := ACStep.inv₂ a b⁻¹
      rw [mul_inv_cancel_right] at s2
      rw [inv_inv] at s3
      exact Relation.ReflTransGen.head s1 (Relation.ReflTransGen.head s2
        (Relation.ReflTransGen.single s3))
  | mul₂ a b =>
      have s1 := ACStep.inv₁ a (b * a)
      have s2 := ACStep.mul₂ a⁻¹ (b * a)
      have s3 := ACStep.inv₁ a⁻¹ b
      rw [mul_inv_cancel_right] at s2
      rw [inv_inv] at s3
      exact Relation.ReflTransGen.head s1 (Relation.ReflTransGen.head s2
        (Relation.ReflTransGen.single s3))
  | conj₁ a b g =>
      have := ACStep.conj₁ (g * a * g⁻¹) b g⁻¹
      have e : g⁻¹ * (g * a * g⁻¹) * g⁻¹⁻¹ = a := by rw [inv_inv]; simp [mul_assoc]
      rw [e] at this
      exact Relation.ReflTransGen.single this
  | conj₂ a b g =>
      have := ACStep.conj₂ a (g * b * g⁻¹) g⁻¹
      have e : g⁻¹ * (g * b * g⁻¹) * g⁻¹⁻¹ = b := by rw [inv_inv]; simp [mul_assoc]
      rw [e] at this
      exact Relation.ReflTransGen.single this

/-- Image of a pair under a homomorphism. -/
def mapPair {H : Type*} [Group H] (f : G →* H) (p : G × G) : H × H := (f p.1, f p.2)

theorem ACStep.map {H : Type*} [Group H] (f : G →* H) {p q : G × G} (h : ACStep p q) :
    ACStep (mapPair f p) (mapPair f q) := by
  cases h with
  | inv₁ a b => simpa [mapPair] using ACStep.inv₁ (f a) (f b)
  | inv₂ a b => simpa [mapPair] using ACStep.inv₂ (f a) (f b)
  | mul₁ a b => simpa [mapPair] using ACStep.mul₁ (f a) (f b)
  | mul₂ a b => simpa [mapPair] using ACStep.mul₂ (f a) (f b)
  | conj₁ a b g => simpa [mapPair] using ACStep.conj₁ (f a) (f b) (f g)
  | conj₂ a b g => simpa [mapPair] using ACStep.conj₂ (f a) (f b) (f g)

/-- Homomorphisms map AC paths to AC paths. -/
theorem ACEquiv.map {H : Type*} [Group H] (f : G →* H) {p q : G × G} (h : ACEquiv p q) :
    ACEquiv (mapPair f p) (mapPair f q) := by
  induction h with
  | rel x y hxy => exact ACEquiv.step (hxy.map f)
  | refl x => exact ACEquiv.refl _
  | symm x y _ ih => exact ih.symm
  | trans x y z _ _ ih₁ ih₂ => exact ih₁.trans ih₂

/-- The action of an automorphism on pairs. -/
def act (σ : MulAut G) (p : G × G) : G × G := (σ p.1, σ p.2)

theorem act_eq_mapPair (σ : MulAut G) (p : G × G) :
    act σ p = mapPair (σ : G ≃* G).toMonoidHom p := rfl

theorem act_mul (σ τ : MulAut G) (p : G × G) : act (σ * τ) p = act σ (act τ p) := rfl

theorem act_one (p : G × G) : act (1 : MulAut G) p = p := rfl

theorem ACEquiv.act (σ : MulAut G) {p q : G × G} (h : ACEquiv p q) :
    ACEquiv (act σ p) (act σ q) := by
  rw [act_eq_mapPair, act_eq_mapPair]
  exact h.map _

theorem act_inv_act (σ : MulAut G) (p : G × G) : act σ⁻¹ (act σ p) = p := by
  rw [← act_mul, inv_mul_cancel, act_one]

/-- The stabilizer of the AC class of `U`: a subgroup of `MulAut G`. -/
def stab (U : G × G) : Subgroup (MulAut G) where
  carrier := {σ | ACEquiv (act σ U) U}
  one_mem' := by
    show ACEquiv (act 1 U) U
    rw [act_one]; exact ACEquiv.refl U
  mul_mem' := by
    intro σ τ hσ hτ
    show ACEquiv (act (σ * τ) U) U
    rw [act_mul]
    exact (hτ.act σ).trans hσ
  inv_mem' := by
    intro σ hσ
    show ACEquiv (act σ⁻¹ U) U
    have h := hσ.act σ⁻¹
    rw [act_inv_act] at h
    exact h.symm

theorem mem_stab {U : G × G} {σ : MulAut G} : σ ∈ stab U ↔ ACEquiv (act σ U) U := Iff.rfl

/-- Inner automorphisms fix every AC class (two conjugation moves). -/
theorem conj_mem_stab (U : G × G) (g : G) : MulAut.conj g ∈ stab U := by
  rw [mem_stab]
  obtain ⟨a, b⟩ := U
  have h1 : ACStep (a, b) (g * a * g⁻¹, b) := ACStep.conj₁ a b g
  have h2 : ACStep (g * a * g⁻¹, b) (g * a * g⁻¹, g * b * g⁻¹) :=
    ACStep.conj₂ (g * a * g⁻¹) b g
  have : act (MulAut.conj g) (a, b) = (g * a * g⁻¹, g * b * g⁻¹) := rfl
  rw [this]
  exact ((ACEquiv.step h1).trans (ACEquiv.step h2)).symm

/-- The stabilizer depends only on the AC class. -/
theorem stab_eq_of_equiv {U V : G × G} (h : ACEquiv U V) : stab U = stab V := by
  ext σ
  simp only [mem_stab]
  constructor
  · intro hσ; exact ((h.act σ).symm.trans hσ).trans h
  · intro hσ; exact ((h.act σ).trans hσ).trans h.symm

/-- Conjugation formula: `S(φ U) = φ S(U) φ⁻¹`. -/
theorem mem_stab_act (U : G × G) (φ σ : MulAut G) :
    σ ∈ stab (act φ U) ↔ φ⁻¹ * σ * φ ∈ stab U := by
  simp only [mem_stab, act_mul]
  constructor
  · intro h
    have := h.act φ⁻¹
    rwa [act_inv_act] at this
  · intro h
    have := h.act φ
    rw [← act_mul φ φ⁻¹, mul_inv_cancel, act_one] at this
    exact this

/-- research-i Prop. C, abstract form: if the class of `B` is fixed by every automorphism
and `U ~ B`, then the class of `U` is fixed by every automorphism. -/
theorem stab_eq_top_of_equiv {U B : G × G} (hB : ∀ σ : MulAut G, ACEquiv (act σ B) B)
    (hU : ACEquiv U B) : stab U = ⊤ := by
  rw [stab_eq_of_equiv hU]
  ext σ
  simp only [Subgroup.mem_top, iff_true]
  exact hB σ

/-- Contrapositive used for counterexamples: if some automorphism moves the class of `U`
while fixing the class of `B`, then `U` is not AC-equivalent to `B`. -/
theorem not_equiv_of_moved {U B : G × G} (σ : MulAut G) (hσB : ACEquiv (act σ B) B)
    (hσU : ¬ ACEquiv (act σ U) U) : ¬ ACEquiv U B := by
  intro hU
  exact hσU (((hU.act σ).trans hσB).trans hU.symm)

/-- **Quotient reduction.**  Let `φ : G →* Q`, `σ` an automorphism fixing the class of `B`.
If neither `φ` nor `φ ∘ σ` separates `U` from `B`, then `φ` does not separate `σ U` from
`U`.  So every quotient detecting chirality already obstructs `U` (via `φ` or `φ ∘ σ`). -/
theorem quotient_reduction {Q : Type*} [Group Q] (φ : G →* Q) (σ : MulAut G) (U B : G × G)
    (hσB : ACEquiv (act σ B) B)
    (h₁ : ACEquiv (mapPair φ U) (mapPair φ B))
    (h₂ : ACEquiv (mapPair (φ.comp (σ : G ≃* G).toMonoidHom) U)
      (mapPair (φ.comp (σ : G ≃* G).toMonoidHom) B)) :
    ACEquiv (mapPair φ (act σ U)) (mapPair φ U) := by
  have e : ∀ p : G × G, mapPair φ (act σ p) = mapPair (φ.comp (σ : G ≃* G).toMonoidHom) p :=
    fun p => rfl
  rw [e U]
  have h3 : ACEquiv (mapPair φ (act σ B)) (mapPair φ B) := hσB.map φ
  rw [e B] at h3
  exact (h₂.trans h3).trans h₁.symm

/-- The quotient reduction in the form used in the report. -/
theorem separation_implies_obstruction {Q : Type*} [Group Q] (φ : G →* Q) (σ : MulAut G)
    (U B : G × G) (hσB : ACEquiv (act σ B) B)
    (hsep : ¬ ACEquiv (mapPair φ (act σ U)) (mapPair φ U)) :
    ¬ ACEquiv (mapPair φ U) (mapPair φ B) ∨
      ¬ ACEquiv (mapPair (φ.comp (σ : G ≃* G).toMonoidHom) U)
        (mapPair (φ.comp (σ : G ≃* G).toMonoidHom) B) := by
  by_cases h₁ : ACEquiv (mapPair φ U) (mapPair φ B)
  · right
    intro h₂
    exact hsep (quotient_reduction φ σ U B hσB h₁ h₂)
  · left
    exact h₁

/-! ### Orbit-graph soundness (report §4.3, Lemma 4.1)

A *frame* of a pair `K` (relative to `U`) is an automorphism `γ` with `γ K ~ U`.  Frames
propagate along "representative → AC move → canonicalisation" steps, and two frames of the
same pair give an element of the stabilizer.  Σ-moves are AC moves, so `=_Σ` is modelled by
`ACEquiv`. -/

/-- Frame propagation: if `γ K ~ U`, `ρ K ~ R` (`R` a representative of the orbit of `K`),
`R ~ S` (AC moves) and `α S ~ K'` (canonicalisation), then `γ ρ⁻¹ α⁻¹` is a frame of `K'`. -/
theorem frame_step {U K R S K' : G × G} (γ ρ α : MulAut G)
    (h0 : ACEquiv (act γ K) U) (hR : ACEquiv (act ρ K) R) (hS : ACEquiv R S)
    (hK : ACEquiv (act α S) K') : ACEquiv (act (γ * ρ⁻¹ * α⁻¹) K') U := by
  have e1 : ACEquiv (act (γ * ρ⁻¹ * α⁻¹) K') (act (γ * ρ⁻¹) S) := by
    have h := ACEquiv.act (γ * ρ⁻¹ * α⁻¹) hK.symm
    have e : act (γ * ρ⁻¹ * α⁻¹) (act α S) = act (γ * ρ⁻¹) S := by
      rw [← act_mul, mul_assoc (γ * ρ⁻¹), inv_mul_cancel, mul_one]
    rwa [e] at h
  have e2 : ACEquiv (act (γ * ρ⁻¹) S) (act (γ * ρ⁻¹) R) := ACEquiv.act (γ * ρ⁻¹) hS.symm
  have e3 : ACEquiv (act (γ * ρ⁻¹) R) (act γ K) := by
    have h := ACEquiv.act (γ * ρ⁻¹) hR.symm
    have e : act (γ * ρ⁻¹) (act ρ K) = act γ K := by
      rw [← act_mul, mul_assoc, inv_mul_cancel, mul_one]
    rwa [e] at h
  exact e1.trans (e2.trans (e3.trans h0))

/-- Two frames of the same pair give an element of the stabilizer (an orbit coincidence). -/
theorem frame_coincidence {U K : G × G} (γ₁ γ₂ : MulAut G)
    (h₁ : ACEquiv (act γ₁ K) U) (h₂ : ACEquiv (act γ₂ K) U) : γ₁ * γ₂⁻¹ ∈ stab U := by
  rw [mem_stab]
  have h := ACEquiv.act (γ₁ * γ₂⁻¹) h₂.symm
  have e : act (γ₁ * γ₂⁻¹) (act γ₂ K) = act γ₁ K := by
    rw [← act_mul, mul_assoc, inv_mul_cancel, mul_one]
  rw [e] at h
  exact h.trans h₁

/-- A symmetry `s` of a pair `S` with frame `φ` gives `φ s φ⁻¹` in the stabilizer. -/
theorem frame_stabiliser {U S : G × G} (φ s : MulAut G)
    (hφ : ACEquiv (act φ S) U) (hs : ACEquiv (act s S) S) : φ * s * φ⁻¹ ∈ stab U := by
  rw [mem_stab]
  have h := ACEquiv.act (φ * s * φ⁻¹) hφ.symm
  have e : act (φ * s * φ⁻¹) (act φ S) = act φ (act s S) := by
    rw [← act_mul, ← act_mul, mul_assoc (φ * s), inv_mul_cancel, mul_one]
  rw [e] at h
  exact h.trans ((ACEquiv.act φ hs).trans hφ)

/-! ### Frozen-relator moves (research-g Lemma G0) and hidden reflections

Multiplying the partner `s` by any element of the normal closure of `r` is a composite of
AC moves; hence any automorphism that maps `r` to a conjugate of `r^{±1}` and acts on `s`
modulo the normal closure of `r` lies in `stab (r, s)`.  This is the mechanism of the
hidden reflections (research-th02 Thm. 1) and of the torus coincidences of the engines. -/

/-- `(r, s) ~ (r, s · g r g⁻¹)`. -/
theorem frozen_conj_mul (r s g : G) : ACEquiv (r, s) (r, s * (g * r * g⁻¹)) := by
  have h1 : ACEquiv (r, s) (g * r * g⁻¹, s) := ACEquiv.step (ACStep.conj₁ r s g)
  have h2 : ACEquiv (g * r * g⁻¹, s) (g * r * g⁻¹, s * (g * r * g⁻¹)) :=
    ACEquiv.step (ACStep.mul₂ _ _)
  have h3 : ACEquiv (g * r * g⁻¹, s * (g * r * g⁻¹))
      (g⁻¹ * (g * r * g⁻¹) * g⁻¹⁻¹, s * (g * r * g⁻¹)) :=
    ACEquiv.step (ACStep.conj₁ _ _ g⁻¹)
  have e : g⁻¹ * (g * r * g⁻¹) * g⁻¹⁻¹ = r := by simp [mul_assoc]
  rw [e] at h3
  exact h1.trans (h2.trans h3)

/-- Frozen-relator lemma: `(r, s) ~ (r, s · n)` for every `n` in the normal closure of `r`. -/
theorem frozen_mul {r n : G} (hn : n ∈ Subgroup.normalClosure ({r} : Set G)) :
    ∀ s : G, ACEquiv (r, s) (r, s * n) := by
  have hn' : n ∈ Subgroup.closure (Group.conjugatesOfSet ({r} : Set G)) := hn
  clear hn
  induction hn' using Subgroup.closure_induction with
  | mem x hx =>
    intro s
    obtain ⟨a, ha, hc⟩ := Group.mem_conjugatesOfSet_iff.1 hx
    rw [Set.mem_singleton_iff] at ha
    subst ha
    obtain ⟨c, rfl⟩ := isConj_iff.1 hc
    exact frozen_conj_mul a s c
  | one =>
    intro s
    simpa using ACEquiv.refl (r, s)
  | mul x y _ _ hx hy =>
    intro s
    have h := (hx s).trans (hy (s * x))
    simpa [mul_assoc] using h
  | inv x _ hx =>
    intro s
    have h := hx (s * x⁻¹)
    simp only [inv_mul_cancel_right] at h
    exact h.symm

/-- The partner may also be conjugated and inverted: `(r, s) ~ (r, g s^{±1} g⁻¹ · n)`. -/
theorem frozen_partner {r n : G} (hn : n ∈ Subgroup.normalClosure ({r} : Set G))
    (s g : G) : ACEquiv (r, s) (r, g * s * g⁻¹ * n) ∧ ACEquiv (r, s) (r, g * s⁻¹ * g⁻¹ * n) := by
  constructor
  · exact (ACEquiv.step (ACStep.conj₂ r s g)).trans (frozen_mul hn _)
  · exact ((ACEquiv.step (ACStep.inv₂ r s)).trans (ACEquiv.step (ACStep.conj₂ r s⁻¹ g))).trans
      (frozen_mul hn _)

/-- Hidden-reflection lemma: if `h r` is a conjugate of `r` or of `r⁻¹` and `h s ≡ s` modulo
the normal closure of `r`, then `h ∈ stab (r, s)`.  (For `r = θ(xⁿy²)` and
`h = θ β_n θ⁻¹`, `β_n = (x ↦ x, y ↦ y⁻¹x⁻ⁿ)`, both hypotheses hold because `β_n` induces the
identity on `⟨x, y | xⁿy²⟩` and maps `xⁿy²` to a conjugate of its inverse.) -/
theorem mem_stab_of_frozen {r s : G} (h : MulAut G) (g : G)
    (hr : h r = g * r * g⁻¹ ∨ h r = g * r⁻¹ * g⁻¹)
    (hs : s⁻¹ * h s ∈ Subgroup.normalClosure ({r} : Set G)) : h ∈ stab (r, s) := by
  rw [mem_stab]
  have A : ACEquiv (r, s) (r, h s) := by
    have h0 := frozen_mul hs s
    rwa [mul_inv_cancel_left] at h0
  show ACEquiv (h r, h s) (r, s)
  rcases hr with hr | hr
  · rw [hr]
    exact (A.trans (ACEquiv.step (ACStep.conj₁ r (h s) g))).symm
  · rw [hr]
    exact (A.trans ((ACEquiv.step (ACStep.inv₁ r (h s))).trans
      (ACEquiv.step (ACStep.conj₁ r⁻¹ (h s) g)))).symm

end PartA

section C4

/-! ### Part C: the two hidden reflections of C4, concretely in `F(x, y)`

`C4 = (A, w)` with `A = x⁴ y x⁻¹ y` and `w = x y³ x y⁻²`.  The automorphisms
`hA : x ↦ x, y ↦ y A⁻¹ (= x y⁻¹ x⁻⁴)` and `hw : x ↦ w⁻¹ x (= y² x⁻¹ y⁻³), y ↦ y` are the
hidden reflections of the two T(2,5)-relators (their matrices, read off from the images,
are `[[1,-3],[0,-1]] = -M2` and `[[-1,0],[-1,1]] = M1`, which generate the group `D6` of
Part B).  We prove `hA, hw ∈ stab C4` from `mem_stab_of_frozen`; together with
`stab` being a subgroup this is a machine-checked proof of `D ⊆ Ŝ(C4)` that is independent of
the AC-path certificates (the abelianization of `hA`, `hw` is computed in Part E). -/

/-- `F(x, y)`. -/
abbrev F2 := FreeGroup (Fin 2)

/-- generator `x` -/
def gx : F2 := FreeGroup.of 0
/-- generator `y` -/
def gy : F2 := FreeGroup.of 1

/-- `A = x⁴ y x⁻¹ y` -/
def relA : F2 := gx ^ 4 * gy * gx⁻¹ * gy
/-- `w = x y³ x y⁻²` -/
def relW : F2 := gx * gy ^ 3 * gx * gy⁻¹ * gy⁻¹

/-- the endomorphism of `F(x, y)` with `x ↦ a`, `y ↦ b` -/
def endo (a b : F2) : F2 →* F2 := FreeGroup.lift (fun i => if i = 0 then a else b)

@[simp] theorem endo_x (a b : F2) : endo a b gx = a := by
  simp [endo, gx]

@[simp] theorem endo_y (a b : F2) : endo a b gy = b := by
  simp [endo, gy]

theorem endo_ext {M : Type*} [Monoid M] {f g : F2 →* M} (hx : f gx = g gx) (hy : f gy = g gy) :
    f = g :=
  FreeGroup.ext_hom f g (Fin.forall_fin_two.mpr ⟨hx, hy⟩)

/-- Two endomorphisms that are mutually inverse on the generators give an automorphism. -/
def autOf (a b a' b' : F2) (h₁ : endo a' b' a = gx) (h₂ : endo a' b' b = gy)
    (h₃ : endo a b a' = gx) (h₄ : endo a b b' = gy) : MulAut F2 :=
  MonoidHom.toMulEquiv (endo a b) (endo a' b')
    (endo_ext (by simpa using h₁) (by simpa using h₂))
    (endo_ext (by simpa using h₃) (by simpa using h₄))

@[simp] theorem autOf_apply (a b a' b' : F2) (h₁ h₂ h₃ h₄) (u : F2) :
    autOf a b a' b' h₁ h₂ h₃ h₄ u = endo a b u := rfl

/-- If an endomorphism moves each generator only by an element of a normal subgroup `N`,
it moves every element only by an element of `N`. -/
theorem inv_mul_mem_of_gens {N : Subgroup F2} [N.Normal] (f : F2 →* F2)
    (hx : gx⁻¹ * f gx ∈ N) (hy : gy⁻¹ * f gy ∈ N) (u : F2) : u⁻¹ * f u ∈ N := by
  have key : (QuotientGroup.mk' N).comp f = QuotientGroup.mk' N := by
    apply endo_ext
    · simp only [MonoidHom.comp_apply, QuotientGroup.mk'_apply]
      exact (QuotientGroup.eq.mpr hx).symm
    · simp only [MonoidHom.comp_apply, QuotientGroup.mk'_apply]
      exact (QuotientGroup.eq.mpr hy).symm
  have hu : (QuotientGroup.mk' N) (f u) = (QuotientGroup.mk' N) u :=
    DFunLike.congr_fun key u
  simp only [QuotientGroup.mk'_apply] at hu
  exact QuotientGroup.eq.mp hu.symm

/-- the hidden reflection of `A`: `x ↦ x`, `y ↦ x y⁻¹ x⁻⁴` (inverse: `y ↦ x⁻⁴ y⁻¹ x`) -/
def hA : MulAut F2 :=
  autOf gx (gx * gy⁻¹ * gx⁻¹ ^ 4) gx (gx⁻¹ ^ 4 * gy⁻¹ * gx)
    (by simp only [endo_x]) (by simp only [map_mul, map_inv, map_pow, endo_x, endo_y]; group)
    (by simp only [endo_x]) (by simp only [map_mul, map_inv, map_pow, endo_x, endo_y]; group)

/-- the hidden reflection of `w`: `x ↦ y² x⁻¹ y⁻³`, `y ↦ y` (inverse: `x ↦ y⁻³ x⁻¹ y²`) -/
def hw : MulAut F2 :=
  autOf (gy ^ 2 * gx⁻¹ * gy⁻¹ ^ 3) gy (gy⁻¹ ^ 3 * gx⁻¹ * gy ^ 2) gy
    (by simp only [map_mul, map_inv, map_pow, endo_x, endo_y]; group) (by simp only [endo_y])
    (by simp only [map_mul, map_inv, map_pow, endo_x, endo_y]; group) (by simp only [endo_y])

/-- Interchanging the two relators is a composite of AC moves. -/
theorem swap_equiv {G' : Type*} [Group G'] (a b : G') : ACEquiv (a, b) (b, a) := by
  have s1 : ACEquiv (a, b) (a * b, b) := ACEquiv.step (ACStep.mul₁ a b)
  have s2 : ACEquiv (a * b, b) (a * b, b⁻¹) := ACEquiv.step (ACStep.inv₂ _ _)
  have s3 : ACEquiv (a * b, b⁻¹) (a * b, b⁻¹ * (a * b)) := ACEquiv.step (ACStep.mul₂ _ _)
  have s4 : ACEquiv (a * b, b⁻¹ * (a * b)) (a * b, b * (b⁻¹ * (a * b)) * b⁻¹) :=
    ACEquiv.step (ACStep.conj₂ _ _ b)
  have e4 : b * (b⁻¹ * (a * b)) * b⁻¹ = a := by group
  rw [e4] at s4
  have s5 : ACEquiv (a * b, a) (a * b, a⁻¹) := ACEquiv.step (ACStep.inv₂ _ _)
  have s6 : ACEquiv (a * b, a⁻¹) (a * b * a⁻¹, a⁻¹) := ACEquiv.step (ACStep.mul₁ _ _)
  have s7 : ACEquiv (a * b * a⁻¹, a⁻¹) (a⁻¹ * (a * b * a⁻¹) * a⁻¹⁻¹, a⁻¹) :=
    ACEquiv.step (ACStep.conj₁ _ _ a⁻¹)
  have e7 : a⁻¹ * (a * b * a⁻¹) * a⁻¹⁻¹ = b := by group
  rw [e7] at s7
  have s8 : ACEquiv (b, a⁻¹) (b, a⁻¹⁻¹) := ACEquiv.step (ACStep.inv₂ _ _)
  rw [inv_inv] at s8
  exact s1.trans (s2.trans (s3.trans (s4.trans (s5.trans (s6.trans (s7.trans s8))))))

/-- The frozen-relator criterion with the second relator frozen. -/
theorem mem_stab_of_frozen₂ {G' : Type*} [Group G'] {r s : G'} (h : MulAut G') (g : G')
    (hs : h s = g * s * g⁻¹ ∨ h s = g * s⁻¹ * g⁻¹)
    (hr : r⁻¹ * h r ∈ Subgroup.normalClosure ({s} : Set G')) : h ∈ stab (r, s) := by
  rw [stab_eq_of_equiv (swap_equiv r s)]
  exact mem_stab_of_frozen h g hs hr

theorem hA_apply (u : F2) : hA u = endo gx (gx * gy⁻¹ * gx⁻¹ ^ 4) u := rfl
theorem hw_apply (u : F2) : hw u = endo (gy ^ 2 * gx⁻¹ * gy⁻¹ ^ 3) gy u := rfl

/-- `hA ∈ S(C4)`: the hidden reflection of `A` (matrix `[[1,-3],[0,-1]] = -M2`). -/
theorem hA_mem_stab : hA ∈ stab (relA, relW) := by
  apply mem_stab_of_frozen hA (gx ^ 4 * gy)
  · right
    rw [hA_apply]
    simp only [relA, map_mul, map_inv, map_pow, endo_x, endo_y]
    group
  · have key := inv_mul_mem_of_gens (N := Subgroup.normalClosure ({relA} : Set F2))
      (endo gx (gx * gy⁻¹ * gx⁻¹ ^ 4))
      (by simp only [endo_x, inv_mul_cancel]; exact Subgroup.one_mem _)
      (by
        have h : gy⁻¹ * endo gx (gx * gy⁻¹ * gx⁻¹ ^ 4) gy = relA⁻¹ := by
          simp only [relA, endo_y]
          group
        rw [h]
        exact Subgroup.inv_mem _ (Subgroup.subset_normalClosure rfl))
      relW
    rw [hA_apply]
    exact key

/-- `hw ∈ S(C4)`: the hidden reflection of `w` (matrix `[[-1,0],[-1,1]] = M1`). -/
theorem hw_mem_stab : hw ∈ stab (relA, relW) := by
  apply mem_stab_of_frozen₂ hw (gy ^ 2 * gx⁻¹)
  · right
    rw [hw_apply]
    simp only [relW, map_mul, map_inv, map_pow, endo_x, endo_y]
    group
  · have key := inv_mul_mem_of_gens (N := Subgroup.normalClosure ({relW} : Set F2))
      (endo (gy ^ 2 * gx⁻¹ * gy⁻¹ ^ 3) gy)
      (by
        have h : gx⁻¹ * endo (gy ^ 2 * gx⁻¹ * gy⁻¹ ^ 3) gy gx = gx⁻¹ * relW⁻¹ * gx⁻¹⁻¹ := by
          simp only [relW, endo_x]
          group
        rw [h]
        exact Subgroup.normalClosure_normal.conj_mem _
          (Subgroup.inv_mem _ (Subgroup.subset_normalClosure rfl)) gx⁻¹)
      (by simp only [endo_y, inv_mul_cancel]; exact Subgroup.one_mem _)
      relA
    rw [hw_apply]
    exact key

/-- The subgroup generated by the two hidden reflections lies in `S(C4)`; its image in
`GL₂(ℤ)` is generated by `-M2` and `M1`, i.e. it is the group `D6` of Part B. -/
theorem closure_hidden_le_stab :
    Subgroup.closure ({hA, hw} : Set (MulAut F2)) ≤ stab (relA, relW) := by
  rw [Subgroup.closure_le]
  intro σ hσ
  rcases hσ with rfl | rfl
  · exact hA_mem_stab
  · exact hw_mem_stab


/-! ### Part D: hidden reflections of the other double-torus candidates R48, R107, R137

`betaN n : x ↦ x, y ↦ y⁻¹ x⁻ⁿ` induces the identity on `⟨x, y | xⁿ y²⟩` (`betaN_frozen`); for a
frame `θ` with `θ(xⁿy²)` conjugate to `r^{±1}`, `θ β_n θ⁻¹` therefore fixes every partner modulo
the normal closure of `r` (`hidden_frozen`), and lies in `stab (r, s)` as soon as it maps `r`
to a conjugate of `r^{±1}` (`hidden_mem_stab`).  The frames, conjugators and inverse
automorphisms below were generated by `experiments/round24_chirality_leangen.py --lean`
(Nielsen reduction) and are checked here by `decide`, i.e. by kernel evaluation of the
decidable equality of `FreeGroup (Fin 2)` (free reduction of words; this is `decide`, not
`native_decide`). -/

@[simp] theorem autOf_inv_apply (a b a' b' : F2) (h₁ h₂ h₃ h₄) (u : F2) :
    (autOf a b a' b' h₁ h₂ h₃ h₄)⁻¹ u = endo a' b' u := rfl

/-- `β_n : x ↦ x, y ↦ y⁻¹ x⁻ⁿ` (inverse `y ↦ x⁻ⁿ y⁻¹`) -/
def betaN (n : ℕ) : MulAut F2 :=
  autOf gx (gy⁻¹ * gx⁻¹ ^ n) gx (gx⁻¹ ^ n * gy⁻¹)
    (by simp only [endo_x]) (by simp only [map_mul, map_inv, map_pow, endo_x, endo_y]; group)
    (by simp only [endo_x]) (by simp only [map_mul, map_inv, map_pow, endo_x, endo_y]; group)

theorem betaN_apply (n : ℕ) (u : F2) : betaN n u = endo gx (gy⁻¹ * gx⁻¹ ^ n) u := rfl

/-- `β_n` moves every element only modulo the normal closure of `xⁿy²`. -/
theorem betaN_frozen (n : ℕ) (u : F2) :
    u⁻¹ * betaN n u ∈ Subgroup.normalClosure ({gx ^ n * gy ^ 2} : Set F2) := by
  rw [betaN_apply]
  apply inv_mul_mem_of_gens
  · simp only [endo_x, inv_mul_cancel]
    exact Subgroup.one_mem _
  · have h : gy⁻¹ * endo gx (gy⁻¹ * gx⁻¹ ^ n) gy = (gx ^ n * gy ^ 2)⁻¹ := by
      simp only [endo_y]
      group
    rw [h]
    exact Subgroup.inv_mem _ (Subgroup.subset_normalClosure rfl)

/-- If `θ(xⁿy²)` is conjugate to `r^{±1}`, then `θ β_n θ⁻¹` moves every `s` only modulo the
normal closure of `r`. -/
theorem hidden_frozen (θ : MulAut F2) (n : ℕ) (r k s : F2)
    (hθ : θ (gx ^ n * gy ^ 2) = k * r * k⁻¹ ∨ θ (gx ^ n * gy ^ 2) = k * r⁻¹ * k⁻¹) :
    s⁻¹ * (θ * betaN n * θ⁻¹) s ∈ Subgroup.normalClosure ({r} : Set F2) := by
  have e : s⁻¹ * (θ * betaN n * θ⁻¹) s = θ ((θ⁻¹ s)⁻¹ * betaN n (θ⁻¹ s)) := by
    rw [map_mul, map_inv, MulAut.mul_apply, MulAut.mul_apply]
    congr 1
    · rw [← MulAut.mul_apply, mul_inv_cancel, MulAut.one_apply]
  rw [e]
  have h1 : θ ((θ⁻¹ s)⁻¹ * betaN n (θ⁻¹ s)) ∈
      (Subgroup.normalClosure ({gx ^ n * gy ^ 2} : Set F2)).map θ.toMonoidHom :=
    ⟨_, betaN_frozen n (θ⁻¹ s), rfl⟩
  have h2 := Subgroup.map_normalClosure_le ({gx ^ n * gy ^ 2} : Set F2) θ.toMonoidHom h1
  have h3 : Subgroup.normalClosure (θ.toMonoidHom '' ({gx ^ n * gy ^ 2} : Set F2)) ≤
      Subgroup.normalClosure ({r} : Set F2) := by
    apply Subgroup.normalClosure_le_normal
    rintro _ ⟨_, rfl, rfl⟩
    rcases hθ with h | h
    · show θ (gx ^ n * gy ^ 2) ∈ _
      rw [h]
      exact Subgroup.normalClosure_normal.conj_mem _ (Subgroup.subset_normalClosure rfl) k
    · show θ (gx ^ n * gy ^ 2) ∈ _
      rw [h]
      exact Subgroup.normalClosure_normal.conj_mem _
        (Subgroup.inv_mem _ (Subgroup.subset_normalClosure rfl)) k
  exact h3 h2

/-- Hidden-reflection lemma, first relator frozen. -/
theorem hidden_mem_stab (θ : MulAut F2) (n : ℕ) (r k g s : F2)
    (hθ : θ (gx ^ n * gy ^ 2) = k * r * k⁻¹ ∨ θ (gx ^ n * gy ^ 2) = k * r⁻¹ * k⁻¹)
    (hr : (θ * betaN n * θ⁻¹) r = g * r * g⁻¹ ∨ (θ * betaN n * θ⁻¹) r = g * r⁻¹ * g⁻¹) :
    θ * betaN n * θ⁻¹ ∈ stab (r, s) :=
  mem_stab_of_frozen _ g hr (hidden_frozen θ n r k s hθ)

/-- Hidden-reflection lemma, second relator frozen. -/
theorem hidden_mem_stab₂ (θ : MulAut F2) (n : ℕ) (s k g r : F2)
    (hθ : θ (gx ^ n * gy ^ 2) = k * s * k⁻¹ ∨ θ (gx ^ n * gy ^ 2) = k * s⁻¹ * k⁻¹)
    (hs : (θ * betaN n * θ⁻¹) s = g * s * g⁻¹ ∨ (θ * betaN n * θ⁻¹) s = g * s⁻¹ * g⁻¹) :
    θ * betaN n * θ⁻¹ ∈ stab (r, s) := by
  rw [stab_eq_of_equiv (swap_equiv r s)]
  exact hidden_mem_stab θ n s k g r hθ hs

/-- An automorphism inverting both relators up to conjugacy is a symmetry. -/
theorem mem_stab_of_inv_both {G' : Type*} [Group G'] {r s : G'} (h : MulAut G') (g₁ g₂ : G')
    (h1 : h r = g₁ * r⁻¹ * g₁⁻¹) (h2 : h s = g₂ * s⁻¹ * g₂⁻¹) : h ∈ stab (r, s) := by
  rw [mem_stab]
  show ACEquiv (h r, h s) (r, s)
  rw [h1, h2]
  have a1 : ACEquiv (r, s) (r⁻¹, s) := ACEquiv.step (ACStep.inv₁ _ _)
  have a2 : ACEquiv (r⁻¹, s) (g₁ * r⁻¹ * g₁⁻¹, s) := ACEquiv.step (ACStep.conj₁ _ _ g₁)
  have a3 : ACEquiv (g₁ * r⁻¹ * g₁⁻¹, s) (g₁ * r⁻¹ * g₁⁻¹, s⁻¹) := ACEquiv.step (ACStep.inv₂ _ _)
  have a4 : ACEquiv (g₁ * r⁻¹ * g₁⁻¹, s⁻¹) (g₁ * r⁻¹ * g₁⁻¹, g₂ * s⁻¹ * g₂⁻¹) :=
    ACEquiv.step (ACStep.conj₂ _ _ g₂)
  exact (a1.trans (a2.trans (a3.trans a4))).symm

/-- `ι : x ↦ x⁻¹, y ↦ y⁻¹` (an involution) -/
def iotaAut : MulAut F2 :=
  autOf gx⁻¹ gy⁻¹ gx⁻¹ gy⁻¹ (by simp only [map_inv, endo_x, inv_inv])
    (by simp only [map_inv, endo_y, inv_inv]) (by simp only [map_inv, endo_x, inv_inv])
    (by simp only [map_inv, endo_y, inv_inv])

/-- `R48 = (xxxyXXy, xyXYYYXy)` -/
def relR48₁ : F2 := (gx * gx * gx * gy * gx⁻¹ * gx⁻¹ * gy)
def relR48₂ : F2 := (gx * gy * gx⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gx⁻¹ * gy)

/-- frame of the T(2,5)-relator `xxxyXXy` of R48: `θ(x^5 y²)` is conjugate to it -/
def thetaR48_1 : MulAut F2 :=
  autOf (gx) (gx⁻¹ * gx⁻¹ * gx⁻¹ * gy⁻¹) (gx) (gy⁻¹ * gx⁻¹ * gx⁻¹ * gx⁻¹)
    (by decide) (by decide)
    (by decide) (by decide)

/-- the hidden reflection of `xxxyXXy` (matrix `[[1, -1], [0, -1]]`) lies in `S(R48)` -/
theorem hiddenR48_1_mem_stab : thetaR48_1 * betaN 5 * thetaR48_1⁻¹ ∈ stab (relR48₁, relR48₂) := by
  apply hidden_mem_stab thetaR48_1 5 _ (gy) (gx * gx * gx * gy)
  · exact Or.inr (by decide)
  · exact Or.inr (by decide)

/-- frame of the T(2,3)-relator `xyXYYYXy` of R48: `θ(x^3 y²)` is conjugate to it -/
def thetaR48_2 : MulAut F2 :=
  autOf (gx * gy * gy * gy) (gy⁻¹ * gy⁻¹ * gy⁻¹ * gx⁻¹ * gy⁻¹) (gx * gx * gy * gx * gy * gx * gy) (gy⁻¹ * gx⁻¹)
    (by decide) (by decide)
    (by decide) (by decide)

/-- the hidden reflection of `xyXYYYXy` (matrix `[[-2, 1], [-3, 2]]`) lies in `S(R48)` -/
theorem hiddenR48_2_mem_stab : thetaR48_2 * betaN 3 * thetaR48_2⁻¹ ∈ stab (relR48₁, relR48₂) := by
  apply hidden_mem_stab₂ thetaR48_2 3 _ (gy) (gx * gy * gy * gy * gy)
  · exact Or.inr (by decide)
  · exact Or.inr (by decide)

/-- `ι : x ↦ x⁻¹, y ↦ y⁻¹` (matrix `-I`) lies in `S(R48)` -/
theorem iota_mem_stab_R48 : iotaAut ∈ stab (relR48₁, relR48₂) := by
  apply mem_stab_of_inv_both iotaAut (gy * gx⁻¹ * gx⁻¹ * gy) (gy * gx⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gx⁻¹ * gy)
  · decide
  · decide

/-- `R107 = (xxxxyXy, xyyyyxYYY)` -/
def relR107₁ : F2 := (gx * gx * gx * gx * gy * gx⁻¹ * gy)
def relR107₂ : F2 := (gx * gy * gy * gy * gy * gx * gy⁻¹ * gy⁻¹ * gy⁻¹)

/-- frame of the T(2,5)-relator `xxxxyXy` of R107: `θ(x^5 y²)` is conjugate to it -/
def thetaR107_1 : MulAut F2 :=
  autOf (gx) (gx⁻¹ * gx⁻¹ * gx⁻¹ * gx⁻¹ * gy⁻¹) (gx) (gy⁻¹ * gx⁻¹ * gx⁻¹ * gx⁻¹ * gx⁻¹)
    (by decide) (by decide)
    (by decide) (by decide)

/-- the hidden reflection of `xxxxyXy` (matrix `[[1, -3], [0, -1]]`) lies in `S(R107)` -/
theorem hiddenR107_1_mem_stab : thetaR107_1 * betaN 5 * thetaR107_1⁻¹ ∈ stab (relR107₁, relR107₂) := by
  apply hidden_mem_stab thetaR107_1 5 _ (gy) (gx * gx * gx * gx * gy)
  · exact Or.inr (by decide)
  · exact Or.inr (by decide)

/-- frame of the T(2,7)-relator `xyyyyxYYY` of R107: `θ(x^7 y²)` is conjugate to it -/
def thetaR107_2 : MulAut F2 :=
  autOf (gy⁻¹) (gx * gy * gy * gy * gy) (gy * gx * gx * gx * gx) (gx⁻¹)
    (by decide) (by decide)
    (by decide) (by decide)

/-- the hidden reflection of `xyyyyxYYY` (matrix `[[-1, 0], [-1, 1]]`) lies in `S(R107)` -/
theorem hiddenR107_2_mem_stab : thetaR107_2 * betaN 7 * thetaR107_2⁻¹ ∈ stab (relR107₁, relR107₂) := by
  apply hidden_mem_stab₂ thetaR107_2 7 _ (gy⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gx⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gx⁻¹) (gx * gy⁻¹ * gy⁻¹ * gy⁻¹)
  · exact Or.inl (by decide)
  · exact Or.inr (by decide)

/-- `R137 = (xxxyXXy, xyyyyyxYY)` -/
def relR137₁ : F2 := (gx * gx * gx * gy * gx⁻¹ * gx⁻¹ * gy)
def relR137₂ : F2 := (gx * gy * gy * gy * gy * gy * gx * gy⁻¹ * gy⁻¹)

/-- frame of the T(2,5)-relator `xxxyXXy` of R137: `θ(x^5 y²)` is conjugate to it -/
def thetaR137_1 : MulAut F2 :=
  autOf (gx) (gx⁻¹ * gx⁻¹ * gx⁻¹ * gy⁻¹) (gx) (gy⁻¹ * gx⁻¹ * gx⁻¹ * gx⁻¹)
    (by decide) (by decide)
    (by decide) (by decide)

/-- the hidden reflection of `xxxyXXy` (matrix `[[1, -1], [0, -1]]`) lies in `S(R137)` -/
theorem hiddenR137_1_mem_stab : thetaR137_1 * betaN 5 * thetaR137_1⁻¹ ∈ stab (relR137₁, relR137₂) := by
  apply hidden_mem_stab thetaR137_1 5 _ (gy) (gx * gx * gx * gy)
  · exact Or.inr (by decide)
  · exact Or.inr (by decide)

/-- frame of the T(2,7)-relator `xyyyyyxYY` of R137: `θ(x^7 y²)` is conjugate to it -/
def thetaR137_2 : MulAut F2 :=
  autOf (gy⁻¹) (gx * gy * gy * gy * gy * gy) (gy * gx * gx * gx * gx * gx) (gx⁻¹)
    (by decide) (by decide)
    (by decide) (by decide)

/-- the hidden reflection of `xyyyyyxYY` (matrix `[[-1, 0], [-3, 1]]`) lies in `S(R137)` -/
theorem hiddenR137_2_mem_stab : thetaR137_2 * betaN 7 * thetaR137_2⁻¹ ∈ stab (relR137₁, relR137₂) := by
  apply hidden_mem_stab₂ thetaR137_2 7 _ (gy⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gx⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gx⁻¹) (gx * gy⁻¹ * gy⁻¹)
  · exact Or.inl (by decide)
  · exact Or.inr (by decide)


end C4

section PartB

/-! Integer 2×2 matrices as quadruples `(a, b, c, d)` = `[[a, b], [c, d]]`; the columns
are the exponent vectors of the images of `x` and `y`. -/

/-- 2×2 integer matrix `[[a,b],[c,d]]` as a quadruple. -/
abbrev M2Z := ℤ × ℤ × ℤ × ℤ

/-- Matrix product. -/
def mm (p q : M2Z) : M2Z :=
  (p.1 * q.1 + p.2.1 * q.2.2.1, p.1 * q.2.1 + p.2.1 * q.2.2.2,
   p.2.2.1 * q.1 + p.2.2.2 * q.2.2.1, p.2.2.1 * q.2.1 + p.2.2.2 * q.2.2.2)

/-- Research-n's group `D6 = ⟨-I, M1, M2⟩` (listed; closure checked below). -/
def D6 : List M2Z :=
  [(1, 0, 0, 1), (-1, 0, 0, -1), (-1, 0, -1, 1), (1, 0, 1, -1), (-1, 3, 0, 1), (1, -3, 0, -1),
   (2, -3, 1, -1), (-2, 3, -1, 1), (-1, 3, -1, 2), (1, -3, 1, -2), (2, -3, 1, -2), (-2, 3, -1, 2)]

def mI : M2Z := (-1, 0, 0, -1)
def M1 : M2Z := (-1, 0, -1, 1)
def M2 : M2Z := (-1, 3, 0, 1)
/-- matrix of `x ↦ x⁻¹, y ↦ y x²` -/
def E1 : M2Z := (-1, 2, 0, 1)
/-- matrix of `x ↦ x y, y ↦ y⁻¹ x⁻²` (an order-4 element adjacent to `D6`) -/
def J1 : M2Z := (1, -2, 1, -1)
/-- Nielsen matrices: `y ↦ yx`, `x ↦ xy`, swap, `x ↦ x⁻¹`, `y ↦ y⁻¹`. -/
def Ty : M2Z := (1, 1, 0, 1)
def Tx : M2Z := (1, 0, 1, 1)
def Sw : M2Z := (0, 1, 1, 0)
def Ex : M2Z := (-1, 0, 0, 1)
def Ey : M2Z := (1, 0, 0, -1)

theorem D6_length : D6.length = 12 := by decide
theorem D6_nodup : D6.Nodup := by decide
theorem D6_closed : ∀ p ∈ D6, ∀ q ∈ D6, mm p q ∈ D6 := by decide
theorem mI_mem : mI ∈ D6 := by decide
theorem M1_mem : M1 ∈ D6 := by decide
theorem M2_mem : M2 ∈ D6 := by decide
theorem E1_not_mem : E1 ∉ D6 := by decide
theorem J1_not_mem : J1 ∉ D6 := by decide
theorem Ty_not_mem : Ty ∉ D6 := by decide
theorem Tx_not_mem : Tx ∉ D6 := by decide
theorem Sw_not_mem : Sw ∉ D6 := by decide
theorem Ex_not_mem : Ex ∉ D6 := by decide
theorem Ey_not_mem : Ey ∉ D6 := by decide

/-- `y ↦ y x` is `M2 * E1` with `M2 ∈ D6`: so `Ty ∈ H ⇔ E1 ∈ H` for every `H ⊇ D6`. -/
theorem Ty_eq : mm M2 E1 = Ty := by decide
theorem E1_sq : mm E1 E1 = (1, 0, 0, 1) := by decide
theorem J1_eq : mm J1 J1 = mI := by decide

/-- The remaining Nielsen matrices as products of `E1` and elements of `D6`. -/
theorem Sw_eq : mm (mm E1 (-2, 3, -1, 2)) E1 = Sw := by decide
theorem Ex_eq : mm (mm (mm (mm E1 (-2, 3, -1, 1)) E1) (-1, 3, -1, 2)) E1 = Ex := by decide
theorem Ey_eq : mm (mm (mm (mm E1 (-2, 3, -1, 1)) E1) (1, -3, 1, -2)) E1 = Ey := by decide
theorem Tx_eq : mm (mm (mm (mm E1 (-2, 3, -1, 2)) E1) (-1, 3, -1, 2)) E1 = Tx := by decide
theorem middle_mem₁ : ((-2, 3, -1, 2) : M2Z) ∈ D6 := by decide
theorem middle_mem₂ : ((-2, 3, -1, 1) : M2Z) ∈ D6 := by decide
theorem middle_mem₃ : ((-1, 3, -1, 2) : M2Z) ∈ D6 := by decide
theorem middle_mem₄ : ((1, -3, 1, -2) : M2Z) ∈ D6 := by decide

end PartB

section PartE

/-! ### Part E: the abelianization `μ : Aut(F₂) → GL₂(ℤ)` and the order-12 groups

`matOf σ` is the matrix of `σ` on `H₁(F₂) = ℤ²` (columns: exponent-sum vectors of `σ x`,
`σ y`, in the quadruple convention of Part B).  `matOf_mul` proves that it is multiplicative,
so the matrices of the hidden reflections, which are now computed inside Lean
(`matOf_hA`, ...), generate a subgroup of `μ(S(U))`.  For `U = C4` and for `R107` this
subgroup is `D6` (`D6_le_mu_stab_C4`, `D6_le_mu_stab_R107`); for `R48` and `R137` it is the
12-element group `G12` (`G12_closed`, `G12_le_mu_stab_R48`, `G12_le_mu_stab_R137`).
That a finite subgroup of order 12 of `GL₂(ℤ)` is maximal finite (orders of finite subgroups
divide 12 or 8) is a classical external fact and is not formalized here. -/

/-- abelianization `F(x,y) → ℤ²` -/
def ab : F2 →* Multiplicative (ℤ × ℤ) :=
  FreeGroup.lift (fun i => if i = 0 then Multiplicative.ofAdd ((1 : ℤ), (0 : ℤ))
    else Multiplicative.ofAdd ((0 : ℤ), (1 : ℤ)))

/-- exponent-sum vector of a word -/
def ev (u : F2) : ℤ × ℤ := Multiplicative.toAdd (ab u)

theorem ev_mul (u v : F2) : ev (u * v) = ev u + ev v := by
  simp only [ev, map_mul, toAdd_mul]

theorem ev_inv (u : F2) : ev u⁻¹ = -ev u := by
  simp only [ev, map_inv, toAdd_inv]

theorem ev_one : ev 1 = 0 := by
  simp only [ev, map_one, toAdd_one]

theorem ev_x : ev gx = (1, 0) := by
  simp [ev, ab, gx]

theorem ev_y : ev gy = (0, 1) := by
  simp [ev, ab, gy]

/-- `μ(σ)`: the columns are the exponent-sum vectors of `σ x` and `σ y` -/
def matOf (σ : MulAut F2) : M2Z :=
  ((ev (σ gx)).1, (ev (σ gy)).1, (ev (σ gx)).2, (ev (σ gy)).2)

/-- `σ` acts on exponent-sum vectors by the matrix `matOf σ` -/
theorem ev_aut (σ : MulAut F2) (u : F2) :
    ev (σ u) = ((ev u).1 * (ev (σ gx)).1 + (ev u).2 * (ev (σ gy)).1,
                (ev u).1 * (ev (σ gx)).2 + (ev u).2 * (ev (σ gy)).2) := by
  refine FreeGroup.induction_on u ?_ ?_ ?_ ?_
  · simp only [map_one, ev_one, Prod.fst_zero, Prod.snd_zero, zero_mul, add_zero]
    rfl
  · refine Fin.forall_fin_two.mpr ⟨?_, ?_⟩
    · show ev (σ gx) = ((ev gx).1 * _ + (ev gx).2 * _, (ev gx).1 * _ + (ev gx).2 * _)
      rw [ev_x]
      ext <;> simp
    · show ev (σ gy) = ((ev gy).1 * _ + (ev gy).2 * _, (ev gy).1 * _ + (ev gy).2 * _)
      rw [ev_y]
      ext <;> simp
  · intro i ih
    rw [map_inv, ev_inv, ev_inv, ih]
    ext <;> simp <;> ring
  · intro u v hu hv
    rw [map_mul, ev_mul, ev_mul, hu, hv]
    ext <;> simp <;> ring

/-- `μ` is multiplicative -/
theorem matOf_mul (σ τ : MulAut F2) : matOf (σ * τ) = mm (matOf σ) (matOf τ) := by
  simp only [matOf, mm, MulAut.mul_apply]
  rw [ev_aut σ (τ gx), ev_aut σ (τ gy)]
  simp only [Prod.mk.injEq]
  refine ⟨by ring, by ring, by ring, by ring⟩

theorem matOf_one : matOf 1 = (1, 0, 0, 1) := by
  simp only [matOf, MulAut.one_apply, ev_x, ev_y]

/-- products of a list of automorphisms and of a list of matrices -/
def autProd : List (MulAut F2) → MulAut F2
  | [] => 1
  | σ :: l => σ * autProd l

def matProd : List M2Z → M2Z
  | [] => (1, 0, 0, 1)
  | m :: l => mm m (matProd l)

theorem matOf_autProd (l : List (MulAut F2)) : matOf (autProd l) = matProd (l.map matOf) := by
  induction l with
  | nil => exact matOf_one
  | cons σ l ih => simp only [autProd, matProd, List.map_cons, matOf_mul, ih]

theorem autProd_mem {S : Subgroup (MulAut F2)} (l : List (MulAut F2)) (h : ∀ σ ∈ l, σ ∈ S) :
    autProd l ∈ S := by
  induction l with
  | nil => exact S.one_mem
  | cons σ l ih =>
    exact S.mul_mem (h σ List.mem_cons_self) (ih fun τ hτ => h τ (List.mem_cons_of_mem _ hτ))

/-- If every matrix of `G` is a product of matrices `selm a`, and each `selm a` is `μ` of an
element `sel a` of `S`, then every matrix of `G` is `μ` of an element of `S`. -/
theorem le_mu_of_words {α : Type} {S : Subgroup (MulAut F2)} (sel : α → MulAut F2)
    (selm : α → M2Z) (hsel : ∀ a, sel a ∈ S) (hm : ∀ a, matOf (sel a) = selm a)
    (G : List M2Z) (words : List (List α))
    (hG : ∀ m ∈ G, ∃ w ∈ words, matProd (w.map selm) = m) :
    ∀ m ∈ G, ∃ σ ∈ S, matOf σ = m := by
  intro m hmem
  obtain ⟨w, -, hw⟩ := hG m hmem
  refine ⟨autProd (w.map sel), autProd_mem _ ?_, ?_⟩
  · intro σ hσ
    obtain ⟨a, -, rfl⟩ := List.mem_map.mp hσ
    exact hsel a
  · rw [matOf_autProd, List.map_map, ← hw]
    congr 1
    exact List.map_congr_left (fun a _ => hm a)

/-! #### C4 -/

theorem matOf_hA : matOf hA = (1, -3, 0, -1) := by decide
theorem matOf_hw : matOf hw = M1 := by decide

/-- generators: `0 ↦ hA`, otherwise `hw` -/
def selC4 : ℕ → MulAut F2
  | 0 => hA
  | _ => hw

def selmC4 : ℕ → M2Z
  | 0 => (1, -3, 0, -1)
  | _ => M1

/-- words in `hA` (`0`) and `hw` (`1`) realizing the 12 matrices of `D6`, in the order of
the list `D6` -/
def wordsD6 : List (List ℕ) :=
  [[], [0, 1, 0, 1, 0, 1], [1], [0, 1, 0, 1, 0], [1, 0, 1, 0, 1], [0], [0, 1], [1, 0, 1, 0],
   [1, 0], [0, 1, 0, 1], [0, 1, 0], [1, 0, 1]]

/-- `D6 ⊆ μ(S(C4))`, i.e. `D ⊆ Ŝ(C4)`, with the abelianization computed in Lean. -/
theorem D6_le_mu_stab_C4 : ∀ m ∈ D6, ∃ σ ∈ stab (relA, relW), matOf σ = m := by
  refine le_mu_of_words selC4 selmC4 ?_ ?_ D6 wordsD6 (by decide)
  · intro n
    match n with
    | 0 => exact hA_mem_stab
    | _ + 1 => exact hw_mem_stab
  · intro n
    match n with
    | 0 => exact matOf_hA
    | _ + 1 => exact matOf_hw

/-! #### R107 (same group `D6`) -/

theorem matOf_hR107_1 : matOf (thetaR107_1 * betaN 5 * thetaR107_1⁻¹) = (1, -3, 0, -1) := by
  decide
theorem matOf_hR107_2 : matOf (thetaR107_2 * betaN 7 * thetaR107_2⁻¹) = M1 := by decide

def selR107 : ℕ → MulAut F2
  | 0 => thetaR107_1 * betaN 5 * thetaR107_1⁻¹
  | _ => thetaR107_2 * betaN 7 * thetaR107_2⁻¹

theorem D6_le_mu_stab_R107 : ∀ m ∈ D6, ∃ σ ∈ stab (relR107₁, relR107₂), matOf σ = m := by
  refine le_mu_of_words selR107 selmC4 ?_ ?_ D6 wordsD6 (by decide)
  · intro n
    match n with
    | 0 => exact hiddenR107_1_mem_stab
    | _ + 1 => exact hiddenR107_2_mem_stab
  · intro n
    match n with
    | 0 => exact matOf_hR107_1
    | _ + 1 => exact matOf_hR107_2

/-! #### R48 and R137: the group `G12` -/

/-- the 12-element group generated by `[[1,-1],[0,-1]]`, `[[-1,0],[-3,1]]` (equivalently by
`[[1,-1],[0,-1]]`, `[[-2,1],[-3,2]]` and `-I`) -/
def G12 : List M2Z :=
  [(1, 0, 0, 1), (-1, 0, 0, -1), (1, -1, 0, -1), (-1, 1, 0, 1), (-1, 0, -3, 1), (1, 0, 3, -1),
   (-2, 1, -3, 2), (2, -1, 3, -2), (-2, 1, -3, 1), (2, -1, 3, -1), (-1, 1, -3, 2), (1, -1, 3, -2)]

theorem G12_length : G12.length = 12 := by decide
theorem G12_nodup : G12.Nodup := by decide
theorem G12_closed : ∀ p ∈ G12, ∀ q ∈ G12, mm p q ∈ G12 := by decide

theorem matOf_hR48_1 : matOf (thetaR48_1 * betaN 5 * thetaR48_1⁻¹) = (1, -1, 0, -1) := by
  decide
theorem matOf_hR48_2 : matOf (thetaR48_2 * betaN 3 * thetaR48_2⁻¹) = (-2, 1, -3, 2) := by
  decide
theorem matOf_iota : matOf iotaAut = mI := by decide

def selR48 : ℕ → MulAut F2
  | 0 => thetaR48_1 * betaN 5 * thetaR48_1⁻¹
  | 1 => thetaR48_2 * betaN 3 * thetaR48_2⁻¹
  | _ => iotaAut

def selmR48 : ℕ → M2Z
  | 0 => (1, -1, 0, -1)
  | 1 => (-2, 1, -3, 2)
  | _ => mI

def wordsG12_R48 : List (List ℕ) :=
  [[], [2], [0], [0, 2], [0, 1, 0, 2], [0, 1, 0], [1], [1, 2], [1, 0], [1, 0, 2], [0, 1, 2],
   [0, 1]]

theorem G12_le_mu_stab_R48 : ∀ m ∈ G12, ∃ σ ∈ stab (relR48₁, relR48₂), matOf σ = m := by
  refine le_mu_of_words selR48 selmR48 ?_ ?_ G12 wordsG12_R48 (by decide)
  · intro n
    match n with
    | 0 => exact hiddenR48_1_mem_stab
    | 1 => exact hiddenR48_2_mem_stab
    | _ + 2 => exact iota_mem_stab_R48
  · intro n
    match n with
    | 0 => exact matOf_hR48_1
    | 1 => exact matOf_hR48_2
    | _ + 2 => exact matOf_iota

theorem matOf_hR137_1 : matOf (thetaR137_1 * betaN 5 * thetaR137_1⁻¹) = (1, -1, 0, -1) := by
  decide
theorem matOf_hR137_2 : matOf (thetaR137_2 * betaN 7 * thetaR137_2⁻¹) = (-1, 0, -3, 1) := by
  decide

def selR137 : ℕ → MulAut F2
  | 0 => thetaR137_1 * betaN 5 * thetaR137_1⁻¹
  | _ => thetaR137_2 * betaN 7 * thetaR137_2⁻¹

def selmR137 : ℕ → M2Z
  | 0 => (1, -1, 0, -1)
  | _ => (-1, 0, -3, 1)

def wordsG12_R137 : List (List ℕ) :=
  [[], [0, 1, 0, 1, 0, 1], [0], [1, 0, 1, 0, 1], [1], [0, 1, 0, 1, 0], [1, 0, 1], [0, 1, 0],
   [1, 0, 1, 0], [0, 1], [1, 0], [0, 1, 0, 1]]

theorem G12_le_mu_stab_R137 : ∀ m ∈ G12, ∃ σ ∈ stab (relR137₁, relR137₂), matOf σ = m := by
  refine le_mu_of_words selR137 selmR137 ?_ ?_ G12 wordsG12_R137 (by decide)
  · intro n
    match n with
    | 0 => exact hiddenR137_1_mem_stab
    | _ + 1 => exact hiddenR137_2_mem_stab
  · intro n
    match n with
    | 0 => exact matOf_hR137_1
    | _ + 1 => exact matOf_hR137_2

end PartE

end ACResearch.Round24.Chirality
