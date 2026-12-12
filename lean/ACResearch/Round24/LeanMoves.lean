import Mathlib.GroupTheory.FreeGroup.Basic
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Logic.Relation
import Mathlib.Data.Fin.VecNotation
import Mathlib.Tactic.FinCases

/-!
# Round 24, track `lean`: Andrews–Curtis moves on tuples in an arbitrary group

This file is the obstruction framework of `research/round-24-lean.md`.

* `ACStep`, `ACEquiv`: elementary AC moves on a tuple `r : ι → G` in an arbitrary group `G`
  (invert one coordinate; multiply one coordinate on the right or on the left by another
  coordinate; conjugate one coordinate by an arbitrary element of `G`), and AC-equivalence,
  the reflexive–transitive closure.  `ACEquiv.equivalence`: it is an equivalence relation.
* `ACEquiv.map` (the quotient principle): AC-equivalence is preserved by every group
  homomorphism.  `ACEquiv.lift`: AC paths lift through surjections.
* `ACEquiv.mul_right_mem_normalClosure`: multiplying a coordinate by any element of the normal
  closure of the other coordinates is a composite of moves.
* `Obstructs`, `not_isACTrivial_of_obstructs`: an obstruction in a quotient proves
  non-triviality.
* `obstructs_or_of_separates`: a homomorphism separating `U` from `σ U` (σ an endomorphism of
  the free group fixing the AC class of the basis) obstructs `U` or `σ`-twisted `U`.
* Stabilization: `stab`, `StablyACEquiv`, `StablyACEquiv.to_stab`, `not_stablyACEquiv_of`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round24

open Function

section Moves

variable {ι : Type*} [DecidableEq ι] {G : Type*} [Group G]

/-- One elementary Andrews–Curtis move on a tuple `r : ι → G`. -/
inductive ACStep : (ι → G) → (ι → G) → Prop
  | inv (r : ι → G) (i : ι) : ACStep r (update r i (r i)⁻¹)
  | mulRight (r : ι → G) (i j : ι) (hij : i ≠ j) : ACStep r (update r i (r i * r j))
  | mulLeft (r : ι → G) (i j : ι) (hij : i ≠ j) : ACStep r (update r i (r j * r i))
  | conj (r : ι → G) (i : ι) (g : G) : ACStep r (update r i (g * r i * g⁻¹))

/-- AC-equivalence: the reflexive–transitive closure of the elementary moves. -/
def ACEquiv (r s : ι → G) : Prop := Relation.ReflTransGen ACStep r s

namespace ACEquiv

theorem refl (r : ι → G) : ACEquiv r r := Relation.ReflTransGen.refl

theorem trans {r s t : ι → G} (h₁ : ACEquiv r s) (h₂ : ACEquiv s t) : ACEquiv r t :=
  Relation.ReflTransGen.trans h₁ h₂

theorem single {r s : ι → G} (h : ACStep r s) : ACEquiv r s :=
  Relation.ReflTransGen.single h

theorem of_eq {r s : ι → G} (h : r = s) : ACEquiv r s := h ▸ refl r

/-- Every elementary move can be undone by a composite of moves. -/
theorem step_symm {r s : ι → G} (h : ACStep r s) : ACEquiv s r := by
  cases h with
  | inv i =>
    apply single
    convert ACStep.inv (update r i (r i)⁻¹) i using 1
    simp
  | mulRight i j hij =>
    have hji : j ≠ i := hij.symm
    refine (single (ACStep.inv _ j)).trans ((single (ACStep.mulRight _ i j hij)).trans ?_)
    refine (single (ACStep.inv _ j)).trans (of_eq ?_)
    funext k
    simp only [update_apply]
    split_ifs <;> simp_all
  | mulLeft i j hij =>
    have hji : j ≠ i := hij.symm
    refine (single (ACStep.inv _ j)).trans ((single (ACStep.mulLeft _ i j hij)).trans ?_)
    refine (single (ACStep.inv _ j)).trans (of_eq ?_)
    funext k
    simp only [update_apply]
    split_ifs <;> simp_all [mul_assoc]
  | conj i g =>
    refine (single (ACStep.conj _ i g⁻¹)).trans (of_eq ?_)
    funext k
    simp only [update_apply]
    split_ifs <;> simp_all [mul_assoc]

theorem symm {r s : ι → G} (h : ACEquiv r s) : ACEquiv s r := by
  induction h with
  | refl => exact refl _
  | tail _ hst ih => exact (step_symm hst).trans ih

/-- AC-equivalence is an equivalence relation. -/
theorem equivalence : Equivalence (@ACEquiv ι _ G _) :=
  ⟨refl, symm, trans⟩

end ACEquiv

/-! ### The quotient principle and lifting -/

section Map

variable {H : Type*} [Group H]

theorem ACStep.map (f : G →* H) {r s : ι → G} (h : ACStep r s) :
    ACStep (f ∘ r) (f ∘ s) := by
  cases h with
  | inv i =>
    rw [comp_update]; convert ACStep.inv (f ∘ r) i using 2; simp
  | mulRight i j hij =>
    rw [comp_update]; convert ACStep.mulRight (f ∘ r) i j hij using 2; simp
  | mulLeft i j hij =>
    rw [comp_update]; convert ACStep.mulLeft (f ∘ r) i j hij using 2; simp
  | conj i g =>
    rw [comp_update]; convert ACStep.conj (f ∘ r) i (f g) using 2; simp

/-- **Quotient principle.** AC-equivalence is preserved by every group homomorphism. -/
theorem ACEquiv.map (f : G →* H) {r s : ι → G} (h : ACEquiv r s) :
    ACEquiv (f ∘ r) (f ∘ s) := by
  induction h with
  | refl => exact ACEquiv.refl _
  | tail _ hst ih => exact ih.trans (ACEquiv.single (hst.map f))

/-- AC paths lift through surjections: conjugators lift. -/
theorem ACEquiv.lift (f : G →* H) (hf : Surjective f) {r : ι → G} {s' : ι → H}
    (h : ACEquiv (f ∘ r) s') : ∃ s, ACEquiv r s ∧ f ∘ s = s' := by
  induction h with
  | refl => exact ⟨r, ACEquiv.refl r, rfl⟩
  | tail _ hstep ih =>
    obtain ⟨s, hrs, hs⟩ := ih
    subst hs
    cases hstep with
    | inv i =>
      exact ⟨update s i (s i)⁻¹, hrs.trans (ACEquiv.single (ACStep.inv s i)),
        by rw [comp_update]; simp⟩
    | mulRight i j hij =>
      exact ⟨update s i (s i * s j), hrs.trans (ACEquiv.single (ACStep.mulRight s i j hij)),
        by rw [comp_update]; simp⟩
    | mulLeft i j hij =>
      exact ⟨update s i (s j * s i), hrs.trans (ACEquiv.single (ACStep.mulLeft s i j hij)),
        by rw [comp_update]; simp⟩
    | conj i h =>
      obtain ⟨g, rfl⟩ := hf h
      exact ⟨update s i (g * s i * g⁻¹), hrs.trans (ACEquiv.single (ACStep.conj s i g)),
        by rw [comp_update]; simp⟩

end Map

/-! ### Multiplying by elements of normal closures -/

/-- Multiplying coordinate `i` on the right by any element of the normal closure of the other
coordinates is a composite of AC moves. -/
theorem ACEquiv.mul_right_mem_normalClosure (r : ι → G) (i : ι) {w : G}
    (hw : w ∈ Subgroup.normalClosure (r '' {k | k ≠ i})) :
    ACEquiv r (update r i (r i * w)) := by
  suffices H : ∀ r' : ι → G, (∀ k, k ≠ i → r' k = r k) →
      ACEquiv r' (update r' i (r' i * w)) from H r (fun _ _ => rfl)
  have hw' : w ∈ Subgroup.closure (Group.conjugatesOfSet (r '' {k | k ≠ i})) := hw
  clear hw
  induction hw' using Subgroup.closure_induction with
  | mem x hx =>
    intro r' hr'
    rw [Group.mem_conjugatesOfSet_iff] at hx
    obtain ⟨a, ⟨k, hk, rfl⟩, hc⟩ := hx
    obtain ⟨c, rfl⟩ := isConj_iff.mp hc
    have hki : k ≠ i := hk
    have hik : i ≠ k := hki.symm
    refine (ACEquiv.single (ACStep.conj r' k c)).trans ?_
    refine (ACEquiv.single (ACStep.mulRight _ i k hik)).trans ?_
    refine (ACEquiv.single (ACStep.conj _ k c⁻¹)).trans (ACEquiv.of_eq ?_)
    have hrk := hr' k hki
    funext m
    simp only [update_apply]
    split_ifs <;> simp_all [mul_assoc]
  | one =>
    intro r' _
    simp only [mul_one, update_eq_self]
    exact ACEquiv.refl _
  | mul x y _ _ ihx ihy =>
    intro r' hr'
    refine (ihx r' hr').trans ?_
    have h2 := ihy (update r' i (r' i * x)) (fun k hk => by rw [update_of_ne hk]; exact hr' k hk)
    simpa [mul_assoc] using h2
  | inv x _ ihx =>
    intro r' hr'
    have h2 := ihx (update r' i (r' i * x⁻¹))
      (fun k hk => by rw [update_of_ne hk]; exact hr' k hk)
    simp only [update_self, update_idem, inv_mul_cancel_right, update_eq_self] at h2
    exact h2.symm

/-- Single-donor form: multiply coordinate `i` by an element of the normal closure of `r j`. -/
theorem ACEquiv.mul_right_mem_normalClosure_single (r : ι → G) {i j : ι} (hij : i ≠ j) {w : G}
    (hw : w ∈ Subgroup.normalClosure {r j}) :
    ACEquiv r (update r i (r i * w)) := by
  apply ACEquiv.mul_right_mem_normalClosure
  refine Subgroup.normalClosure_mono ?_ hw
  rintro _ rfl
  exact ⟨j, hij.symm, rfl⟩

theorem conj_mem_normalClosure {s : Set G} {x : G} (hx : x ∈ Subgroup.normalClosure s) (g : G) :
    g * x * g⁻¹ ∈ Subgroup.normalClosure s :=
  Subgroup.Normal.conj_mem x hx g

/-- Swapping two coordinates is a composite of AC moves. -/
theorem ACEquiv.swap (r : ι → G) {i j : ι} (hij : i ≠ j) :
    ACEquiv r (update (update r i (r j)) j (r i)) := by
  have hji : j ≠ i := hij.symm
  -- write u = r i, v = r j.  Step 1: r_j ← r_j * (v⁻¹ u v), giving (u, u v)
  have h1 := ACEquiv.mul_right_mem_normalClosure_single r hji (w := (r j)⁻¹ * r i * (r j)⁻¹⁻¹)
    (conj_mem_normalClosure (Subgroup.subset_normalClosure rfl) _)
  set r1 := update r j (r j * ((r j)⁻¹ * r i * (r j)⁻¹⁻¹)) with hr1
  have hr1j : r1 j = r i * r j := by simp [r1, mul_assoc]
  have hr1i : r1 i = r i := by simp [r1, update_of_ne hij]
  -- Step 2: r_i ← r_i * (u⁻¹ (u v)⁻¹ u), giving (v⁻¹, u v)
  have h2 := ACEquiv.mul_right_mem_normalClosure_single r1 hij
    (w := (r i)⁻¹ * (r1 j)⁻¹ * (r i)⁻¹⁻¹)
    (conj_mem_normalClosure (Subgroup.inv_mem _ (Subgroup.subset_normalClosure rfl)) _)
  set r2 := update r1 i (r1 i * ((r i)⁻¹ * (r1 j)⁻¹ * (r i)⁻¹⁻¹)) with hr2
  have hr2i : r2 i = (r j)⁻¹ := by simp [r2, hr1i, hr1j, mul_assoc]
  have hr2j : r2 j = r i * r j := by simp [r2, update_of_ne hji, hr1j]
  -- Step 3: r_j ← r_j * v⁻¹, giving (v⁻¹, u)
  have h3 := ACEquiv.mul_right_mem_normalClosure_single r2 hji (w := r2 i)
    (Subgroup.subset_normalClosure rfl)
  set r3 := update r2 j (r2 j * r2 i) with hr3
  -- Step 4: invert coordinate i, giving (v, u)
  have h4 := ACEquiv.single (ACStep.inv r3 i)
  refine h1.trans (h2.trans (h3.trans (h4.trans (ACEquiv.of_eq ?_))))
  have hr3i : r3 i = (r j)⁻¹ := by simp [r3, update_of_ne hij, hr2i]
  have hr3j : r3 j = r i := by simp [r3, hr2j, hr2i]
  funext k
  by_cases hki : k = i
  · subst hki; simp [update_of_ne hij, hr3i]
  · by_cases hkj : k = j
    · subst hkj; simp [update_of_ne hki, hr3j]
    · simp [update_of_ne hki, update_of_ne hkj, r3, r2, r1]

/-! ### AC moves preserve the normal closure of the tuple -/

theorem ACStep.normalClosure_le {r s : ι → G} (h : ACStep r s) :
    Subgroup.normalClosure (Set.range s) ≤ Subgroup.normalClosure (Set.range r) := by
  have mem : ∀ k, r k ∈ Subgroup.normalClosure (Set.range r) :=
    fun k => Subgroup.subset_normalClosure ⟨k, rfl⟩
  apply Subgroup.normalClosure_le_normal
  rintro _ ⟨k, rfl⟩
  cases h with
  | inv i =>
    rw [update_apply]; split_ifs
    · exact Subgroup.inv_mem _ (mem i)
    · exact mem k
  | mulRight i j _ =>
    rw [update_apply]; split_ifs
    · exact Subgroup.mul_mem _ (mem i) (mem j)
    · exact mem k
  | mulLeft i j _ =>
    rw [update_apply]; split_ifs
    · exact Subgroup.mul_mem _ (mem j) (mem i)
    · exact mem k
  | conj i g =>
    rw [update_apply]; split_ifs
    · exact conj_mem_normalClosure (mem i) g
    · exact mem k

theorem ACEquiv.normalClosure_le {r s : ι → G} (h : ACEquiv r s) :
    Subgroup.normalClosure (Set.range s) ≤ Subgroup.normalClosure (Set.range r) := by
  induction h with
  | refl => exact le_rfl
  | tail _ hst ih => exact (hst.normalClosure_le).trans ih

/-- AC-equivalent tuples have the same normal closure. -/
theorem ACEquiv.normalClosure_eq {r s : ι → G} (h : ACEquiv r s) :
    Subgroup.normalClosure (Set.range r) = Subgroup.normalClosure (Set.range s) :=
  le_antisymm h.symm.normalClosure_le h.normalClosure_le

/-! ### Obstructions -/

section Obstruction

variable {H : Type*} [Group H]

/-- A homomorphism `φ : G →* H` *obstructs* the AC-equivalence of `U` and `V` if the image
tuples are not AC-equivalent in `H` (with arbitrary conjugators from `H`). -/
def Obstructs (φ : G →* H) (U V : ι → G) : Prop := ¬ ACEquiv (φ ∘ U) (φ ∘ V)

/-- An obstruction in a quotient (indeed in any homomorphic image) proves non-equivalence. -/
theorem not_acEquiv_of_obstructs {φ : G →* H} {U V : ι → G} (h : Obstructs φ U V) :
    ¬ ACEquiv U V := fun hUV => h (hUV.map φ)

end Obstruction

end Moves

/-! ### The free group setting -/

section Free

variable {n : ℕ}

/-- The standard basis tuple `(x₁, …, xₙ)` of the free group `F(Fin n)`. -/
def basis (n : ℕ) : Fin n → FreeGroup (Fin n) := FreeGroup.of

/-- `U` is (ordinary) AC-trivial if it is AC-equivalent to the basis. -/
def IsACTrivial (U : Fin n → FreeGroup (Fin n)) : Prop := ACEquiv U (basis n)

variable {Q : Type*} [Group Q]

/-- `φ` obstructs the tuple `U` if `φ(U)` is not AC-equivalent to `φ(basis)` in `Q`. For a
surjection `φ`, `φ(basis)` is the standard generating tuple of `Q`. -/
def ObstructsTriviality (φ : FreeGroup (Fin n) →* Q) (U : Fin n → FreeGroup (Fin n)) : Prop :=
  Obstructs φ U (basis n)

/-- **Quotient principle (triviality form).** If some homomorphism obstructs `U`, then `U` is
not AC-trivial. -/
theorem not_isACTrivial_of_obstructs {φ : FreeGroup (Fin n) →* Q} {U : Fin n → FreeGroup (Fin n)}
    (h : ObstructsTriviality φ U) : ¬ IsACTrivial U :=
  not_acEquiv_of_obstructs h

/-- Endomorphisms `σ` of the free group that fix the AC class of the basis (by Nielsen's theorem,
external, this is every automorphism; see `nielsenMul_mem`, `nielsenInv_mem`, `comp_mem`). -/
def FixesBasisClass (σ : FreeGroup (Fin n) →* FreeGroup (Fin n)) : Prop :=
  ACEquiv (σ ∘ basis n) (basis n)

theorem FixesBasisClass.comp {σ τ : FreeGroup (Fin n) →* FreeGroup (Fin n)}
    (hσ : FixesBasisClass σ) (hτ : FixesBasisClass τ) : FixesBasisClass (σ.comp τ) := by
  unfold FixesBasisClass at *
  have := hτ.map σ
  rw [MonoidHom.coe_comp, Function.comp_assoc]
  exact this.trans hσ

/-- The elementary Nielsen endomorphism `xᵢ ↦ xᵢ xⱼ`. -/
def nielsenMul (i j : Fin n) : FreeGroup (Fin n) →* FreeGroup (Fin n) :=
  FreeGroup.lift (update FreeGroup.of i (FreeGroup.of i * FreeGroup.of j))

/-- The elementary Nielsen endomorphism `xᵢ ↦ xᵢ⁻¹`. -/
def nielsenInv (i : Fin n) : FreeGroup (Fin n) →* FreeGroup (Fin n) :=
  FreeGroup.lift (update FreeGroup.of i (FreeGroup.of i)⁻¹)

theorem nielsenMul_mem {i j : Fin n} (hij : i ≠ j) : FixesBasisClass (nielsenMul i j) := by
  unfold FixesBasisClass
  have : (nielsenMul i j) ∘ basis n = update (basis n) i (basis n i * basis n j) := by
    funext k
    simp [nielsenMul, basis, FreeGroup.lift_apply_of]
  rw [this]
  exact (ACEquiv.single (ACStep.mulRight _ i j hij)).symm

theorem nielsenInv_mem (i : Fin n) : FixesBasisClass (nielsenInv i) := by
  unfold FixesBasisClass
  have : (nielsenInv i) ∘ basis n = update (basis n) i (basis n i)⁻¹ := by
    funext k
    simp [nielsenInv, basis, FreeGroup.lift_apply_of]
  rw [this]
  exact (ACEquiv.single (ACStep.inv _ i)).symm

/-- **Chirality reduces to triviality obstructions.** If `φ` separates `U` from `σ U`, where `σ`
fixes the AC class of the basis, then `φ` obstructs `U` or `φ ∘ σ` obstructs `U`. -/
theorem obstructs_or_of_separates (φ : FreeGroup (Fin n) →* Q)
    {σ : FreeGroup (Fin n) →* FreeGroup (Fin n)} (hσ : FixesBasisClass σ)
    (U : Fin n → FreeGroup (Fin n)) (hsep : ¬ ACEquiv (φ ∘ U) (φ ∘ (σ ∘ U))) :
    ObstructsTriviality φ U ∨ ObstructsTriviality (φ.comp σ) U := by
  by_contra hcon
  simp only [not_or, ObstructsTriviality, Obstructs, not_not] at hcon
  obtain ⟨h1, h2⟩ := hcon
  rw [MonoidHom.coe_comp, Function.comp_assoc, Function.comp_assoc] at h2
  have h3 : ACEquiv (φ ∘ (σ ∘ basis n)) (φ ∘ basis n) := hσ.map φ
  exact hsep (h1.trans (h3.symm.trans h2.symm))

/-- If `U` is AC-trivial then `U` is AC-equivalent to `σ U` for every `σ` fixing the basis
class; so a single chiral pair `U ≁ σ U` disproves the AC conjecture. -/
theorem acEquiv_endo_of_trivial {U : Fin n → FreeGroup (Fin n)} (hU : IsACTrivial U)
    {σ : FreeGroup (Fin n) →* FreeGroup (Fin n)} (hσ : FixesBasisClass σ) :
    ACEquiv U (σ ∘ U) :=
  hU.trans (hσ.symm.trans (hU.map σ).symm)

end Free

/-! ### Stabilization

We model stable AC-equivalence by infinitely stabilized tuples: an `n`-tuple `U` in `F(Fin n)`
becomes the `ℕ`-indexed tuple `stab U = (U₀, …, U_{n-1}, xₙ, x_{n+1}, …)` in `F(ℕ)`.  One
stabilization does not change `stab` (`stab_stabilize`), and AC moves at level `n` are AC moves
of `ℕ`-tuples.  Hence the standard stable relation (`StablyACEquiv`: generated by AC moves at
every level, stabilization and destabilization) implies AC-equivalence of the stabilized
`ℕ`-tuples (`StablyACEquiv.to_stab`), to which the quotient principle applies. -/

section Stable

/-- Infinite stabilization of an `n`-tuple. -/
def stab {n : ℕ} (U : Fin n → FreeGroup (Fin n)) : ℕ → FreeGroup ℕ :=
  fun k => if h : k < n then FreeGroup.map Fin.val (U ⟨k, h⟩) else FreeGroup.of k

theorem stab_apply_val {n : ℕ} (U : Fin n → FreeGroup (Fin n)) (i : Fin n) :
    stab U i = FreeGroup.map Fin.val (U i) := by
  simp [stab, i.isLt]

theorem stab_update {n : ℕ} (U : Fin n → FreeGroup (Fin n)) (i : Fin n) (v : FreeGroup (Fin n)) :
    stab (update U i v) = update (stab U) (i : ℕ) (FreeGroup.map Fin.val v) := by
  funext k
  by_cases hk : k < n
  · by_cases hki : k = (i : ℕ)
    · subst hki
      simp [stab, i.isLt]
    · have hne : (⟨k, hk⟩ : Fin n) ≠ i := fun h => hki (by rw [← h])
      simp [stab, hk, update_of_ne hne, update_of_ne hki]
  · have hki : k ≠ (i : ℕ) := fun h => hk (h ▸ i.isLt)
    simp [stab, hk, update_of_ne hki]

theorem ACStep.to_stab {n : ℕ} {U V : Fin n → FreeGroup (Fin n)} (h : ACStep U V) :
    ACStep (stab U) (stab V) := by
  cases h with
  | inv i =>
    rw [stab_update]; convert ACStep.inv (stab U) (i : ℕ) using 2; simp [stab_apply_val]
  | mulRight i j hij =>
    rw [stab_update]
    convert ACStep.mulRight (stab U) (i : ℕ) (j : ℕ) (Fin.val_injective.ne hij) using 2
    simp [stab_apply_val]
  | mulLeft i j hij =>
    rw [stab_update]
    convert ACStep.mulLeft (stab U) (i : ℕ) (j : ℕ) (Fin.val_injective.ne hij) using 2
    simp [stab_apply_val]
  | conj i g =>
    rw [stab_update]
    convert ACStep.conj (stab U) (i : ℕ) (FreeGroup.map Fin.val g) using 2
    simp [stab_apply_val]

theorem ACEquiv.to_stab {n : ℕ} {U V : Fin n → FreeGroup (Fin n)} (h : ACEquiv U V) :
    ACEquiv (stab U) (stab V) := by
  induction h with
  | refl => exact ACEquiv.refl _
  | tail _ hst ih => exact ih.trans (ACEquiv.single hst.to_stab)

/-- One stabilization: add the generator `xₙ` and the relator `xₙ`. -/
def stabilize {n : ℕ} (U : Fin n → FreeGroup (Fin n)) : Fin (n + 1) → FreeGroup (Fin (n + 1)) :=
  fun i => if h : (i : ℕ) < n then FreeGroup.map Fin.castSucc (U ⟨i, h⟩)
    else FreeGroup.of (Fin.last n)

theorem stab_stabilize {n : ℕ} (U : Fin n → FreeGroup (Fin n)) : stab (stabilize U) = stab U := by
  funext k
  by_cases hk : k < n
  · have hk' : k < n + 1 := Nat.lt_succ_of_lt hk
    simp only [stab, stabilize, hk, hk', dite_true, FreeGroup.map.comp]
    congr 1
  · by_cases hkn : k = n
    · subst hkn
      simp [stab, stabilize]
    · have hk' : ¬ k < n + 1 := by omega
      simp [stab, hk, hk']

/-- Presentations of arbitrary rank. -/
abbrev Pres := Σ n : ℕ, (Fin n → FreeGroup (Fin n))

/-- Generating steps of stable AC-equivalence: an AC move at some level, or one stabilization. -/
inductive StableStep : Pres → Pres → Prop
  | ac {n : ℕ} {U V : Fin n → FreeGroup (Fin n)} : ACStep U V → StableStep ⟨n, U⟩ ⟨n, V⟩
  | stabilize {n : ℕ} (U : Fin n → FreeGroup (Fin n)) : StableStep ⟨n, U⟩ ⟨n + 1, stabilize U⟩

/-- Stable AC-equivalence: the equivalence relation generated by AC moves at every level,
stabilization and (by symmetry) destabilization. -/
def StablyACEquiv (P P' : Pres) : Prop := Relation.EqvGen StableStep P P'

/-- Stable AC-equivalence implies AC-equivalence of the infinitely stabilized tuples. -/
theorem StablyACEquiv.to_stab {P P' : Pres} (h : StablyACEquiv P P') :
    ACEquiv (stab P.2) (stab P'.2) := by
  induction h with
  | rel x y hxy =>
    cases hxy with
    | ac h => exact ACEquiv.single h.to_stab
    | stabilize U => exact ACEquiv.of_eq (stab_stabilize U).symm
  | refl => exact ACEquiv.refl _
  | symm _ _ _ ih => exact ih.symm
  | trans _ _ _ _ _ ih₁ ih₂ => exact ih₁.trans ih₂

variable {Q : Type*} [Group Q]

/-- Extend `ψ : F(Fin n) → Q` to `F(ℕ)` by sending the extra generators to `1`. -/
def extendByOne {n : ℕ} (ψ : FreeGroup (Fin n) →* Q) : FreeGroup ℕ →* Q :=
  FreeGroup.lift (fun k => if h : k < n then ψ (FreeGroup.of ⟨k, h⟩) else 1)

theorem extendByOne_comp_map {n : ℕ} (ψ : FreeGroup (Fin n) →* Q) :
    (extendByOne ψ).comp (FreeGroup.map Fin.val) = ψ := by
  ext i
  simp [extendByOne, FreeGroup.lift_apply_of, i.isLt]

theorem extendByOne_stab {n : ℕ} (ψ : FreeGroup (Fin n) →* Q) (U : Fin n → FreeGroup (Fin n)) :
    extendByOne ψ ∘ stab U = fun k => if h : k < n then ψ (U ⟨k, h⟩) else 1 := by
  funext k
  by_cases hk : k < n
  · have := congrArg (fun f => f (U ⟨k, hk⟩)) (extendByOne_comp_map ψ)
    simp only [MonoidHom.coe_comp, Function.comp_apply] at this
    simp [stab, hk, this]
  · simp [stab, hk, extendByOne, FreeGroup.lift_apply_of]

/-- **Stable quotient principle.** If `(ψ U, 1, 1, …)` and `(ψ V, 1, 1, …)` are not
AC-equivalent as `ℕ`-tuples in `Q`, then `U` and `V` are not stably AC-equivalent. -/
theorem not_stablyACEquiv_of {n : ℕ} (ψ : FreeGroup (Fin n) →* Q)
    (U V : Fin n → FreeGroup (Fin n))
    (h : ¬ ACEquiv (fun k : ℕ => if h : k < n then ψ (U ⟨k, h⟩) else 1)
      (fun k : ℕ => if h : k < n then ψ (V ⟨k, h⟩) else 1)) :
    ¬ StablyACEquiv ⟨n, U⟩ ⟨n, V⟩ := by
  intro hUV
  apply h
  have := (StablyACEquiv.to_stab hUV).map (extendByOne ψ)
  rwa [extendByOne_stab, extendByOne_stab] at this

/-- Ordinary AC-equivalence implies stable AC-equivalence. -/
theorem ACEquiv.stablyACEquiv {n : ℕ} {U V : Fin n → FreeGroup (Fin n)} (h : ACEquiv U V) :
    StablyACEquiv ⟨n, U⟩ ⟨n, V⟩ := by
  induction h with
  | refl => exact Relation.EqvGen.refl _
  | tail _ hst ih => exact Relation.EqvGen.trans _ _ _ ih (Relation.EqvGen.rel _ _ (StableStep.ac hst))

end Stable

end ACResearch.Round24

/-! ## Axiom audit (the output must list only `propext`, `Classical.choice`, `Quot.sound`) -/

#print axioms ACResearch.Round24.ACEquiv.equivalence
#print axioms ACResearch.Round24.ACEquiv.map
#print axioms ACResearch.Round24.ACEquiv.lift
#print axioms ACResearch.Round24.ACEquiv.mul_right_mem_normalClosure
#print axioms ACResearch.Round24.not_isACTrivial_of_obstructs
#print axioms ACResearch.Round24.obstructs_or_of_separates
#print axioms ACResearch.Round24.StablyACEquiv.to_stab
#print axioms ACResearch.Round24.not_stablyACEquiv_of
