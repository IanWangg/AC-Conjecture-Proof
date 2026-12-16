import Mathlib.LinearAlgebra.FiniteDimensional.Defs
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.ZMod.Basic
import Mathlib.Logic.Relation
import Mathlib.Tactic

/-!
# Round 47, track stable: the combinatorial core of Theorem B (research/round-46-stable.md §1)

Theorem B (Round 46): if a special polyhedron `P` has `H₂(P; F₂) = 0`, its cell graph `K(P)` has a rainbow spanning
tree, and the tree gives a covering choice of pairings (a π-corner system when `P` is all-twisted).  The proof has
three combinatorial steps around one external input (Rado's rainbow-spanning-tree criterion).  This file proves:

* `endSum_uniform` — **Lemma 1.3, local form**: if the six corner coefficients `s` at a vertex are closed under the
  three opposite pairs (`s 0 = s 5`, `s 1 = s 4`, `s 2 = s 3`), then the boundary coefficient on each of the four ends
  (the sum over the three corners at that end) is the same.  Corners are indexed as in the programmes:
  `PAIRS = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]`, so the pairings are `{0,5}`, `{1,4}`, `{2,3}`.
* `cell_indicator_uniform` — Lemma 1.3 for the indicator of a set `X` of cells closed under the pairing edges at `v`.
* `ZU`, `finrank_ZU_le` — **Lemma 1.4, Euler-circuit form**: for a cyclic sequence of `n+1` traversals with transition
  vertices `τ`, the space of chains whose jumps vanish at transitions in `U` and agree at the two transitions of every
  vertex has dimension `≤ 1 + |W|`, `W` the complement of `U`.
* `graphZU_le_ZU`, `finrank_graphZU_le` — the translation from cycles of the 4-regular graph that are uniform on `U`
  (the boundary at a vertex hosting transitions `k ≠ l` is `jump k + jump l`) to `ZU`, hence `dim Z_U ≤ V + 1 − |U|`
  once `τ` is onto the `V` vertices.
* `card_le_finrank_of_disjoint` — **steps 2–4 of the proof of Theorem B**: `m` pairwise disjoint non-empty sets of
  cells whose indicator boundaries lie in a subspace `Z`, with an injective boundary map (`H₂ = 0`), number at most
  `finrank Z`.
* `covers_of_connected` — **step 6 (the tree step)**: in a connected graph with at least two nodes every node is an
  end of an edge; for the cell graph this says that the pairings of a rainbow spanning tree cover every cell, and
  `covers_twice_of_deg` gives the version with multiplicity two used for one untwisted cell (Round 47 §3).

Rado's theorem (Lemma 1.2) and the existence of an Euler circuit of a connected 4-regular multigraph are external
(textbook) inputs and are not formalised.  No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round47.StableB

/-! ## Lemma 1.3 -/

/-- the boundary coefficient on the edge at end `t` of a vertex: the sum of the coefficients of the three corners
containing `t` (corner indices as in `PAIRS`). -/
def endSum (s : Fin 6 → ZMod 2) : Fin 4 → ZMod 2
  | 0 => s 0 + s 1 + s 2
  | 1 => s 0 + s 3 + s 4
  | 2 => s 1 + s 3 + s 5
  | 3 => s 2 + s 4 + s 5

/-- Lemma 1.3 (local form). -/
theorem endSum_uniform (s : Fin 6 → ZMod 2) (h1 : s 5 = s 0) (h2 : s 4 = s 1) (h3 : s 3 = s 2) :
    ∀ t, endSum s t = s 0 + s 1 + s 2 := by
  intro t
  fin_cases t <;> simp only [endSum, h1, h2, h3] <;> ring

/-- Lemma 1.3 for a set of cells: `cellOf c` is the cell of corner `c` at the vertex; if `X` is closed under the three
pairing edges at the vertex (each pairing's two corners are both in `X` or both outside), the indicator boundary of
`X` has the same coefficient on the four ends. -/
theorem cell_indicator_uniform {Cell : Type*} (X : Cell → Prop) [DecidablePred X] (cellOf : Fin 6 → Cell)
    (h1 : X (cellOf 5) ↔ X (cellOf 0)) (h2 : X (cellOf 4) ↔ X (cellOf 1))
    (h3 : X (cellOf 3) ↔ X (cellOf 2)) (t : Fin 4) :
    endSum (fun c => if X (cellOf c) then 1 else 0) t = endSum (fun c => if X (cellOf c) then 1 else 0) 0 := by
  have := endSum_uniform (fun c => if X (cellOf c) then (1 : ZMod 2) else 0)
    (by simp only [h1]) (by simp only [h2]) (by simp only [h3])
  rw [this t, this 0]

/-! ## Lemma 1.4 -/

variable {α : Type*}

/-- the jump of a chain `z` (values on the traversals of an Euler circuit) at transition `k`, between traversals `k`
and `k + 1` (indices mod `n + 1`). -/
def jump {n : ℕ} (z : Fin (n + 1) → ZMod 2) (k : Fin (n + 1)) : ZMod 2 := z k + z (k + 1)

theorem jump_add {n : ℕ} (z z' : Fin (n + 1) → ZMod 2) (k : Fin (n + 1)) :
    jump (z + z') k = jump z k + jump z' k := by
  simp only [jump, Pi.add_apply]; ring

theorem jump_smul {n : ℕ} (a : ZMod 2) (z : Fin (n + 1) → ZMod 2) (k : Fin (n + 1)) :
    jump (a • z) k = a * jump z k := by
  simp only [jump, Pi.smul_apply, smul_eq_mul]; ring

/-- the circuit model of `Z_U`: jumps vanish at transitions in `U` and agree at transitions with the same vertex. -/
def ZU {n : ℕ} (τ : Fin (n + 1) → α) (U : Set α) : Submodule (ZMod 2) (Fin (n + 1) → ZMod 2) where
  carrier := {z | (∀ k, τ k ∈ U → jump z k = 0) ∧ (∀ k l, τ k = τ l → jump z k = jump z l)}
  add_mem' := by
    rintro z z' ⟨h1, h2⟩ ⟨h1', h2'⟩
    refine ⟨fun k hk => ?_, fun k l hkl => ?_⟩
    · rw [jump_add, h1 k hk, h1' k hk, add_zero]
    · rw [jump_add, jump_add, h2 k l hkl, h2' k l hkl]
  zero_mem' := by
    refine ⟨fun k _ => ?_, fun k l _ => ?_⟩ <;> simp [jump]
  smul_mem' := by
    rintro a z ⟨h1, h2⟩
    refine ⟨fun k hk => ?_, fun k l hkl => ?_⟩
    · rw [jump_smul, h1 k hk, mul_zero]
    · rw [jump_smul, jump_smul, h2 k l hkl]

theorem ZMod2_eq_of_add_eq_zero {a b : ZMod 2} (h : a + b = 0) : a = b := by
  have : a = -b := eq_neg_of_add_eq_zero_left h
  rw [this, ZMod.neg_eq_self_mod_two]

/-- a chain with all jumps zero is constant. -/
theorem const_of_jump_zero {n : ℕ} (z : Fin (n + 1) → ZMod 2) (h : ∀ k, jump z k = 0) :
    ∀ k, z k = z 0 := by
  intro k
  induction k using Fin.induction with
  | zero => rfl
  | succ i ih =>
    have e := ZMod2_eq_of_add_eq_zero (h i.castSucc)
    rw [Fin.coeSucc_eq_succ] at e
    rw [← e, ih]

open Classical in
/-- a transition hosted by `w`, if there is one. -/
noncomputable def pick {n : ℕ} (τ : Fin (n + 1) → α) (w : α) : Fin (n + 1) :=
  if h : ∃ k, τ k = w then h.choose else 0

theorem pick_spec {n : ℕ} (τ : Fin (n + 1) → α) (k : Fin (n + 1)) : τ (pick τ (τ k)) = τ k := by
  classical
  have h : ∃ k', τ k' = τ k := ⟨k, rfl⟩
  unfold pick
  split
  · rename_i h'
    exact h'.choose_spec
  · exact absurd h ‹_›

/-- the linear map `z ↦ (z 0, (jump at a transition of w) for w ∉ U)`. -/
noncomputable def encode {n : ℕ} (τ : Fin (n + 1) → α) (U : Set α) :
    ZU τ U →ₗ[ZMod 2] (ZMod 2 × ((Uᶜ : Set α) → ZMod 2)) where
  toFun z := (z.1 0, fun w => jump z.1 (pick τ w.1))
  map_add' z z' := by
    ext
    · simp
    · simp [jump_add]
  map_smul' a z := by
    ext
    · simp
    · simp [jump_smul]

theorem encode_injective {n : ℕ} (τ : Fin (n + 1) → α) (U : Set α) : Function.Injective (encode τ U) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  rintro ⟨z, h1, h2⟩ hz
  simp only [encode, LinearMap.coe_mk, AddHom.coe_mk, Prod.mk_eq_zero] at hz
  obtain ⟨hz0, hzw⟩ := hz
  have hj : ∀ k, jump z k = 0 := by
    intro k
    by_cases hk : τ k ∈ U
    · exact h1 k hk
    · have e := congrFun hzw ⟨τ k, hk⟩
      simp only [Pi.zero_apply] at e
      rw [h2 k (pick τ (τ k)) (pick_spec τ k).symm]
      exact e
  have hc := const_of_jump_zero z hj
  apply Subtype.ext
  funext k
  simp [hc k, hz0]

/-- **Lemma 1.4 (circuit form)**: `dim Z_U ≤ 1 + |Uᶜ|`. -/
theorem finrank_ZU_le [Fintype α] {n : ℕ} (τ : Fin (n + 1) → α) (U : Set α) [Fintype (Uᶜ : Set α)] :
    Module.finrank (ZMod 2) (ZU τ U) ≤ 1 + Fintype.card (Uᶜ : Set α) := by
  have h := LinearMap.finrank_le_finrank_of_injective (encode_injective τ U)
  rw [Module.finrank_prod, Module.finrank_self, Module.finrank_fintype_fun_eq_card] at h
  exact h

/-- cycles of the 4-regular graph, uniform on `U`, in Euler-circuit coordinates: the boundary at the vertex hosting
the two transitions `k ≠ l` is the sum of the four end values `jump z k + jump z l`, and uniformity at `τ k ∈ U`
includes `z k = z (k+1)`. -/
def graphZU {n : ℕ} (τ : Fin (n + 1) → α) (U : Set α) : Set (Fin (n + 1) → ZMod 2) :=
  {z | (∀ k l, k ≠ l → τ k = τ l → jump z k + jump z l = 0) ∧ (∀ k, τ k ∈ U → z k = z (k + 1))}

theorem graphZU_le_ZU {n : ℕ} (τ : Fin (n + 1) → α) (U : Set α) : graphZU τ U ⊆ (ZU τ U : Set _) := by
  rintro z ⟨hc, hu⟩
  refine ⟨fun k hk => ?_, fun k l hkl => ?_⟩
  · simp only [jump, hu k hk]
    exact CharTwo.add_self_eq_zero (z (k + 1))
  · by_cases h : k = l
    · rw [h]
    · exact ZMod2_eq_of_add_eq_zero (hc k l h hkl)

/-- **Lemma 1.4**: any subspace of uniform cycles has dimension `≤ 1 + |W|`. -/
theorem finrank_graphZU_le [Fintype α] {n : ℕ} (τ : Fin (n + 1) → α) (U : Set α) [Fintype (Uᶜ : Set α)]
    (Z : Submodule (ZMod 2) (Fin (n + 1) → ZMod 2)) (hZ : (Z : Set _) ⊆ graphZU τ U) :
    Module.finrank (ZMod 2) Z ≤ 1 + Fintype.card (Uᶜ : Set α) := by
  have hle : Z ≤ ZU τ U := fun z hz => graphZU_le_ZU τ U (hZ hz)
  exact le_trans (Submodule.finrank_mono hle) (finrank_ZU_le τ U)

/-! ## Steps 2–4 of the proof of Theorem B -/

/-- indicator chain of a set of cells. -/
def ind {Cell : Type*} (X : Set Cell) [DecidablePred (· ∈ X)] : Cell → ZMod 2 := fun f => if f ∈ X then 1 else 0

/-- `m` pairwise disjoint non-empty sets of cells, an injective boundary map (`H₂(P; F₂) = 0`), and boundaries in a
subspace `Z`: then `m ≤ dim Z`.  With `Z = Z_U` and the components of `K_U` (Lemma 1.3) this is
`c(K_U) ≤ V + 1 − |U|` (Lemma 1.4). -/
theorem card_le_finrank_of_disjoint {Cell M : Type*} [Fintype Cell] [DecidableEq Cell] [AddCommGroup M]
    [Module (ZMod 2) M] {m : ℕ} (X : Fin m → Set Cell) [∀ i, DecidablePred (· ∈ X i)]
    (hne : ∀ i, (X i).Nonempty) (hdisj : ∀ i j, i ≠ j → Disjoint (X i) (X j))
    (bd : (Cell → ZMod 2) →ₗ[ZMod 2] M) (hinj : Function.Injective bd)
    (Z : Submodule (ZMod 2) M) [FiniteDimensional (ZMod 2) Z] (hZ : ∀ i, bd (ind (X i)) ∈ Z) :
    m ≤ Module.finrank (ZMod 2) Z := by
  -- the indicators are linearly independent
  have hli : LinearIndependent (ZMod 2) (fun i => ind (X i)) := by
    rw [Fintype.linearIndependent_iff]
    intro c hc j
    obtain ⟨x, hx⟩ := hne j
    have := congrFun hc x
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at this
    rw [Finset.sum_eq_single j] at this
    · simpa [ind, hx] using this
    · intro i _ hij
      have : x ∉ X i := fun hxi => (hdisj i j hij).ne_of_mem hxi hx rfl
      simp [ind, this]
    · simp
  have hli2 : LinearIndependent (ZMod 2) (fun i => bd (ind (X i))) := hli.map' bd (LinearMap.ker_eq_bot.mpr hinj)
  let f : Fin m → Z := fun i => ⟨bd (ind (X i)), hZ i⟩
  have hli3 : LinearIndependent (ZMod 2) f := by
    apply LinearIndependent.of_comp Z.subtype
    exact hli2
  have := hli3.fintype_card_le_finrank
  simpa using this

/-! ## Step 6: the tree step -/

/-- the two (opposite) corners of pairing `k`: `PAIRS[k]` and `PAIRS[5 - k]`. -/
def fstC (k : Fin 3) : Fin 6 := ⟨k.val, by omega⟩
/-- the second corner of pairing `k`. -/
def sndC (k : Fin 3) : Fin 6 := ⟨5 - k.val, by omega⟩

/-- in a connected graph (reflexive-transitive closure of the symmetric adjacency `adj`) with two distinct nodes,
every node is an end of an edge. -/
theorem covers_of_connected {N : Type*} (adj : N → N → Prop) (hsymm : ∀ a b, adj a b → adj b a)
    (hconn : ∀ a b, Relation.ReflTransGen adj a b) (htwo : ∀ a : N, ∃ b, b ≠ a) : ∀ a, ∃ b, adj a b := by
  intro a
  obtain ⟨b, hb⟩ := htwo a
  have h := hconn b a
  -- the last step of a path from b to a ends at a
  rcases Relation.ReflTransGen.cases_tail h with h0 | ⟨c, _, hca⟩
  · exact absurd h0.symm hb
  · exact ⟨c, hsymm c a hca⟩

/-- the tree step for the cell graph: vertex `v` contributes the edge joining the cells of the two corners of the
chosen pairing `p v` (corners `p v` and `5 - p v`).  If these edges connect all cells and there are at least two cells,
every cell has a corner paired by the chosen pairing at some vertex. -/
theorem covering_choice {V Cell : Type*} (cellOf : V → Fin 6 → Cell) (p : V → Fin 3)
    (hconn : ∀ a b, Relation.ReflTransGen
      (fun f g => ∃ v, (cellOf v (fstC (p v)) = f ∧ cellOf v (sndC (p v)) = g) ∨
        (cellOf v (fstC (p v)) = g ∧ cellOf v (sndC (p v)) = f)) a b)
    (htwo : ∀ a : Cell, ∃ b, b ≠ a) :
    ∀ f, ∃ v, cellOf v (fstC (p v)) = f ∨ cellOf v (sndC (p v)) = f := by
  intro f
  obtain ⟨g, v, hv⟩ := covers_of_connected _ (by
    rintro a b ⟨v, h | h⟩
    · exact ⟨v, Or.inr h⟩
    · exact ⟨v, Or.inl h⟩) hconn htwo f
  rcases hv with ⟨h1, _⟩ | ⟨_, h2⟩
  · exact ⟨v, Or.inl h1⟩
  · exact ⟨v, Or.inr h2⟩

/-- multiplicity two (Round 47 §3, one untwisted cell `u`): if `u` is an end of tree edges of two different colours,
it has paired corners at two different vertices. -/
theorem covers_twice_of_deg {V Cell : Type*} (cellOf : V → Fin 6 → Cell) (p : V → Fin 3) (u : Cell) (v₁ v₂ : V)
    (hne : v₁ ≠ v₂)
    (h₁ : cellOf v₁ (fstC (p v₁)) = u ∨ cellOf v₁ (sndC (p v₁)) = u)
    (h₂ : cellOf v₂ (fstC (p v₂)) = u ∨ cellOf v₂ (sndC (p v₂)) = u) :
    ∃ a b : V, a ≠ b ∧ (cellOf a (fstC (p a)) = u ∨ cellOf a (sndC (p a)) = u) ∧
      (cellOf b (fstC (p b)) = u ∨ cellOf b (sndC (p b)) = u) :=
  ⟨v₁, v₂, hne, h₁, h₂⟩

end ACResearch.Round47.StableB
