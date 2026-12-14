import ACResearch.Round24.Chirality
import Mathlib

/-!
# Round 38, track `uniform`: the locality lemma (Lemma L) for "local permutation + shift on `ZMod n`"

Report: `research/round-38-uniform.md` §2.

**Setting.**  A *geometry* `G : Geo q f` consists of a number of blocks `q`, a shift defect `d`, `m` support points
`pts i` of the *local model* `LP q f = (ZMod q × ℤ) ⊕ Fin f` and a permutation `σ` of the support indices.

* Local model (infinite): `x : (j, a) ↦ (j, a+1)`, `z : (j, a) ↦ (j+1, a-d)`, `t = σ` on the support, identity elsewhere;
  the extra points `Fin f` are fixed by `x` and `z`.
* Finite model at block length `s` (`FP q f s = ZMod (q*s) ⊕ Fin f`): `x` = shift by `1`, `z` = shift by `s - d`
  (so `z = x^K` with `K = s - d`), `t` = the permutation `σ` transported along the chart
  `ι s : (j, a) ↦ j.val * s + a`, identity elsewhere (`Equiv.Perm.viaFintypeEmbedding`).

Words are lists of letters `x X z Z t T`, read left to right (right action).

**Lemma L** (`run_equiv`, `far_run`, `kill_of_local`, `fix_of_local`, `nofix_of_local`).  For a word `u` whose prefix
offsets lie in `[-R, R]` and whose near trajectories stay in the band `[omin - M, omax + M]` (`R ≤ M`, both checked by
a finite computation in the local model), and every block length `s ≥ w + 2M` (`w = omax - omin + 1`):
* the finite model acts on the chart image of the near region exactly as the local model;
* every far point `(j, a)` is moved to `(j + zsum, a + esum)`.
Consequences: if the local model fixes the near region pointwise and `zsum = esum = 0`, then `u` acts trivially for
every such `s` (`kill_of_local`); a fixed point of the local model is a fixed point for every such `s`
(`fix_of_local`); if the local model has no fixed point in the near region and `zsum = 0`, `esum = ±1`, then `u` has
no fixed point for every such `s` (`nofix_of_local`).  Together with `sep_of_fix` (fixed points are a conjugacy
invariant) every model found by the search becomes a theorem for every `K`.

**Port of Round 37's model A** (§ at the end): `W2_k = x^k y x⁻¹ y⁻³ x y x^{-k} y²` is killed by model A for every
`k ≥ 12`, `T⁺` has a fixed point and `T⁻` none, so `T⁺` is conjugate to neither `T⁻` nor `(T⁻)⁻¹` modulo `W2_k`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round38.UniformLocal

open ACResearch.Round24.Chirality

/-! ### Words and actions -/

/-- letters: `x`, `X = x⁻¹`, `z = x^K`, `Z = z⁻¹`, `t`, `T = t⁻¹` -/
inductive Ltr | x | X | z | Z | t | T
  deriving DecidableEq

/-- an action of the six letters by functions -/
structure Act (α : Type*) where
  fx : α → α
  fX : α → α
  fz : α → α
  fZ : α → α
  ft : α → α
  fT : α → α

namespace Act

variable {α β : Type*}

/-- one letter -/
def step (A : Act α) : Ltr → α → α
  | .x => A.fx
  | .X => A.fX
  | .z => A.fz
  | .Z => A.fZ
  | .t => A.ft
  | .T => A.fT

/-- a word, read left to right -/
def run (A : Act α) : List Ltr → α → α
  | [], p => p
  | l :: w, p => A.run w (A.step l p)

/-- every `t`/`T` step of the trajectory of `p` happens at a point satisfying `P` -/
def TGood (A : Act α) (P : α → Prop) : List Ltr → α → Prop
  | [], _ => True
  | l :: w, p => (l = .t ∨ l = .T → P p) ∧ A.TGood P w (A.step l p)

/-- Boolean version of `TGood` -/
def TGoodB (A : Act α) (P : α → Bool) : List Ltr → α → Bool
  | [], _ => true
  | l :: w, p => (if l = .t ∨ l = .T then P p else true) && A.TGoodB P w (A.step l p)

theorem TGood_of_B (A : Act α) (Pb : α → Bool) (P : α → Prop) (hP : ∀ p, Pb p = true → P p) :
    ∀ (w : List Ltr) (p : α), A.TGoodB Pb w p = true → A.TGood P w p := by
  intro w
  induction w with
  | nil => intro p _; trivial
  | cons l w ih =>
    intro p h
    simp only [TGoodB, Bool.and_eq_true] at h
    refine ⟨fun hl => hP p ?_, ih _ h.2⟩
    have h1 := h.1
    simp only [hl, ↓reduceIte] at h1
    exact h1

/-- **Equivariance along a trajectory.** -/
theorem run_equiv (A : Act α) (B : Act β) (ι : α → β) (P : α → Prop)
    (hx : ∀ p, ι (A.fx p) = B.fx (ι p)) (hX : ∀ p, ι (A.fX p) = B.fX (ι p))
    (hz : ∀ p, ι (A.fz p) = B.fz (ι p)) (hZ : ∀ p, ι (A.fZ p) = B.fZ (ι p))
    (ht : ∀ p, P p → ι (A.ft p) = B.ft (ι p)) (hT : ∀ p, P p → ι (A.fT p) = B.fT (ι p)) :
    ∀ (w : List Ltr) (p : α), A.TGood P w p → ι (A.run w p) = B.run w (ι p) := by
  intro w
  induction w with
  | nil => intro p _; rfl
  | cons l w ih =>
    intro p hp
    obtain ⟨h1, h2⟩ := hp
    have hs : ι (A.step l p) = B.step l (ι p) := by
      cases l
      · exact hx p
      · exact hX p
      · exact hz p
      · exact hZ p
      · exact ht p (h1 (Or.inl rfl))
      · exact hT p (h1 (Or.inr rfl))
    simp only [run]
    rw [ih _ h2, hs]

end Act

/-- offset change of a letter (`z` shifts the offset by `-d`) -/
def da (d : ℤ) : Ltr → ℤ
  | .x => 1
  | .X => -1
  | .z => -d
  | .Z => d
  | _ => 0

/-- block change of a letter -/
def dz : Ltr → ℤ
  | .z => 1
  | .Z => -1
  | _ => 0

/-- total offset change -/
def esum (d : ℤ) (w : List Ltr) : ℤ := (w.map (da d)).sum
/-- total block change (`z`-exponent sum) -/
def zsum (w : List Ltr) : ℤ := (w.map dz).sum

/-- every prefix offset (before each letter), started at `c`, lies in `[lo, hi]` -/
def prefB (d : ℤ) : List Ltr → ℤ → ℤ → ℤ → Bool
  | [], _, _, _ => true
  | l :: w, c, lo, hi => decide (lo ≤ c ∧ c ≤ hi) && prefB d w (c + da d l) lo hi

theorem prefB_shift (d : ℤ) : ∀ (w : List Ltr) (c lo hi δ : ℤ),
    prefB d w c lo hi = true → prefB d w (c + δ) (lo + δ) (hi + δ) = true := by
  intro w
  induction w with
  | nil => intros; rfl
  | cons l w ih =>
    intro c lo hi δ h
    simp only [prefB, Bool.and_eq_true, decide_eq_true_eq] at h ⊢
    refine ⟨⟨by omega, by omega⟩, ?_⟩
    have := ih _ _ _ δ h.2
    rwa [show c + δ + da d l = c + da d l + δ by ring]

theorem prefB_mono (d : ℤ) : ∀ (w : List Ltr) (c lo hi lo' hi' : ℤ), lo' ≤ lo → hi ≤ hi' →
    prefB d w c lo hi = true → prefB d w c lo' hi' = true := by
  intro w
  induction w with
  | nil => intros; rfl
  | cons l w ih =>
    intro c lo hi lo' hi' h1 h2 h
    simp only [prefB, Bool.and_eq_true, decide_eq_true_eq] at h ⊢
    exact ⟨⟨by omega, by omega⟩, ih _ _ _ _ _ h1 h2 h.2⟩

/-! ### Geometries, the local and the finite model -/

/-- local points: `(block, offset)` and `f` extra points -/
abbrev LP (q f : ℕ) := (ZMod q × ℤ) ⊕ Fin f

/-- finite points at block length `s` -/
abbrev FP (q f s : ℕ) := ZMod (q * s) ⊕ Fin f

/-- a geometry: shift defect `d`, `m` support points `pts`, and the local permutation `σ` of their indices -/
structure Geo (q f : ℕ) where
  d : ℤ
  m : ℕ
  pts : Fin m → LP q f
  σ : Equiv.Perm (Fin m)

variable {q f : ℕ}

namespace Geo

variable (G : Geo q f)

/-- the support index of a local point -/
def idx (p : LP q f) : Option (Fin G.m) := (List.finRange G.m).find? (fun i => decide (G.pts i = p))

/-- `t` in the local model -/
def tl (p : LP q f) : LP q f :=
  match G.idx p with
  | some i => G.pts (G.σ i)
  | none => p

/-- `T` in the local model -/
def tli (p : LP q f) : LP q f :=
  match G.idx p with
  | some i => G.pts (G.σ.symm i)
  | none => p

/-- the local model -/
def loc : Act (LP q f) where
  fx := fun p => match p with
    | .inl (j, a) => .inl (j, a + 1)
    | .inr i => .inr i
  fX := fun p => match p with
    | .inl (j, a) => .inl (j, a - 1)
    | .inr i => .inr i
  fz := fun p => match p with
    | .inl (j, a) => .inl (j + 1, a - G.d)
    | .inr i => .inr i
  fZ := fun p => match p with
    | .inl (j, a) => .inl (j - 1, a + G.d)
    | .inr i => .inr i
  ft := G.tl
  fT := G.tli

end Geo

/-- the chart `(j, a) ↦ j.val * s + a` -/
def ι (q f s : ℕ) : LP q f → FP q f s
  | .inl (j, a) => .inl (((j.val : ℤ) * s + a : ℤ) : ZMod (q * s))
  | .inr i => .inr i

/-- `x` in the finite model -/
def xF (q f s : ℕ) : Equiv.Perm (FP q f s) := Equiv.sumCongr (Equiv.addRight 1) (Equiv.refl _)

namespace Geo

variable (G : Geo q f)

/-- `z` in the finite model: the shift by `s - d` -/
def zF (s : ℕ) : Equiv.Perm (FP q f s) :=
  Equiv.sumCongr (Equiv.addRight (((s : ℤ) - G.d : ℤ) : ZMod (q * s))) (Equiv.refl _)

open Classical in
/-- `t` in the finite model: `σ` transported along the chart (identity if the chart is not injective on the support) -/
noncomputable def tF (s : ℕ) : Equiv.Perm (FP q f s) :=
  if h : Function.Injective (ι q f s ∘ G.pts) then G.σ.viaFintypeEmbedding ⟨ι q f s ∘ G.pts, h⟩ else 1

/-- the finite model as an action -/
noncomputable def fin (s : ℕ) : Act (FP q f s) where
  fx := xF q f s
  fX := (xF q f s).symm
  fz := G.zF s
  fZ := (G.zF s).symm
  ft := G.tF s
  fT := (G.tF s).symm

end Geo

/-! ### Arithmetic of the chart -/

section Chart

variable (s : ℕ)

theorem cast_qs (a b : ℤ) : ((a : ℤ) : ZMod (q * s)) = ((b : ℤ) : ZMod (q * s)) ↔ ((q : ℤ) * s) ∣ (b - a) := by
  rw [ZMod.intCast_eq_intCast_iff_dvd_sub]; push_cast; rfl

theorem ι_eq_dvd [NeZero q] (j j' : ZMod q) (a a' : ℤ)
    (h : ι q f s (.inl (j, a)) = ι q f s (.inl (j', a'))) : (s : ℤ) ∣ (a' - a) := by
  simp only [ι, Sum.inl.injEq] at h
  rw [cast_qs] at h
  have h1 : (s : ℤ) ∣ ((j'.val : ℤ) * s + a' - ((j.val : ℤ) * s + a)) :=
    dvd_trans (Dvd.intro_left _ rfl) h
  have h2 : (s : ℤ) ∣ ((j'.val : ℤ) - j.val) * s := Dvd.intro_left _ rfl
  have := dvd_sub h1 h2
  rwa [show (j'.val : ℤ) * s + a' - ((j.val : ℤ) * s + a) - ((j'.val : ℤ) - j.val) * s = a' - a by ring] at this

theorem ι_inj [NeZero q] (hs : 0 < s) (j j' : ZMod q) (a a' : ℤ) (hd : |a' - a| < s)
    (h : ι q f s (.inl (j, a)) = ι q f s (.inl (j', a'))) : j = j' ∧ a = a' := by
  have hdv := ι_eq_dvd s j j' a a' h
  have ha : a' - a = 0 := Int.eq_zero_of_abs_lt_dvd hdv hd
  have ha' : a = a' := by omega
  refine ⟨?_, ha'⟩
  subst ha'
  simp only [ι, Sum.inl.injEq] at h
  rw [cast_qs] at h
  have h2 : ((q : ℤ) * s) ∣ (((j'.val : ℤ) - j.val) * s) := by
    rwa [show (j'.val : ℤ) * s + a - ((j.val : ℤ) * s + a) = ((j'.val : ℤ) - j.val) * s by ring] at h
  have hsz : (s : ℤ) ≠ 0 := by exact_mod_cast hs.ne'
  have h3 : (q : ℤ) ∣ ((j'.val : ℤ) - j.val) := Int.dvd_of_mul_dvd_mul_right hsz h2
  have hq1 := ZMod.val_lt j
  have hq2 := ZMod.val_lt j'
  have h4 : (j'.val : ℤ) - j.val = 0 := by
    apply Int.eq_zero_of_abs_lt_dvd h3
    rw [abs_lt]; constructor <;> omega
  apply ZMod.val_injective
  omega

/-- the chart is onto: every finite point has a representative with offset in `[c, c + s)` -/
theorem ι_onto [NeZero q] (hs : 0 < s) (c : ℤ) (p : ZMod (q * s)) :
    ∃ (j : ZMod q) (a : ℤ), c ≤ a ∧ a < c + s ∧ ι q f s (.inl (j, a)) = .inl p := by
  have : NeZero (q * s) := ⟨Nat.mul_ne_zero (NeZero.ne q) hs.ne'⟩
  set N : ℤ := (p.val : ℤ) - c with hN
  have hs' : (0 : ℤ) < s := by exact_mod_cast hs
  refine ⟨((N / s : ℤ) : ZMod q), c + N % s, by have := Int.emod_nonneg N hs'.ne'; omega,
    by have := Int.emod_lt_of_pos N hs'; omega, ?_⟩
  simp only [ι, Sum.inl.injEq]
  have hv : (((((N / s : ℤ) : ZMod q)).val : ℤ) : ZMod q) = (((N / s : ℤ)) : ZMod q) := by
    rw [Int.cast_natCast, ZMod.natCast_zmod_val]
  rw [ZMod.intCast_eq_intCast_iff_dvd_sub] at hv
  obtain ⟨e, he⟩ := hv
  have hp : ((p.val : ℤ) : ZMod (q * s)) = p := by rw [Int.cast_natCast, ZMod.natCast_zmod_val]
  rw [← hp, cast_qs]
  have hdiv := Int.mul_ediv_add_emod N s
  exact ⟨e, by linear_combination (↑s : ℤ) * he - hdiv - hN⟩

theorem ι_block [NeZero q] (j : ZMod q) (c : ℤ) :
    ((((j + (c : ZMod q)).val : ℤ) * s : ℤ) : ZMod (q * s)) = ((((j.val : ℤ) + c) * s : ℤ) : ZMod (q * s)) := by
  rw [cast_qs]
  have hv : ((((j + (c : ZMod q)).val : ℤ)) : ZMod q) = (((j.val : ℤ) + c : ℤ) : ZMod q) := by
    rw [Int.cast_natCast, ZMod.natCast_zmod_val]; push_cast; rw [ZMod.natCast_zmod_val]
  rw [ZMod.intCast_eq_intCast_iff_dvd_sub] at hv
  obtain ⟨e, he⟩ := hv
  exact ⟨e, by linear_combination (s : ℤ) * he⟩

end Chart

/-! ### Equivariance of the letters -/

namespace Geo

variable (G : Geo q f)

theorem idx_some {p : LP q f} {i : Fin G.m} (h : G.idx p = some i) : G.pts i = p := by
  have := List.find?_some h
  simpa using this

theorem idx_none {p : LP q f} (h : G.idx p = none) (i : Fin G.m) : G.pts i ≠ p := by
  intro he
  have := List.find?_eq_none.mp h i (List.mem_finRange i)
  simp [he] at this

/-- the goodness condition for `t`-steps: in the support, or the chart image avoids the support's image -/
def Good (s : ℕ) (p : LP q f) : Prop := G.idx p ≠ none ∨ ∀ i, ι q f s (G.pts i) ≠ ι q f s p

theorem hx (s : ℕ) (p : LP q f) : ι q f s (G.loc.fx p) = (G.fin s).fx (ι q f s p) := by
  rcases p with ⟨j, a⟩ | i
  · simp only [loc, fin, ι, xF, Equiv.sumCongr_apply, Sum.map_inl, Equiv.coe_addRight, Sum.inl.injEq]
    push_cast; ring
  · rfl

theorem hX (s : ℕ) (p : LP q f) : ι q f s (G.loc.fX p) = (G.fin s).fX (ι q f s p) := by
  rcases p with ⟨j, a⟩ | i
  · simp only [loc, fin, ι, xF, Equiv.sumCongr_symm, Equiv.sumCongr_apply, Sum.map_inl,
      Equiv.addRight_symm, Equiv.coe_addRight, Sum.inl.injEq]
    push_cast; ring
  · rfl

theorem hz [NeZero q] (s : ℕ) (p : LP q f) : ι q f s (G.loc.fz p) = (G.fin s).fz (ι q f s p) := by
  rcases p with ⟨j, a⟩ | i
  · simp only [loc, fin, ι, zF, Equiv.sumCongr_apply, Sum.map_inl, Equiv.coe_addRight, Sum.inl.injEq]
    have h := ι_block s j 1
    simp only [Int.cast_one] at h
    push_cast at h ⊢
    rw [h]; ring
  · rfl

theorem hZ [NeZero q] (s : ℕ) (p : LP q f) : ι q f s (G.loc.fZ p) = (G.fin s).fZ (ι q f s p) := by
  rcases p with ⟨j, a⟩ | i
  · simp only [loc, fin, ι, zF, Equiv.sumCongr_symm, Equiv.sumCongr_apply, Sum.map_inl,
      Equiv.addRight_symm, Equiv.coe_addRight, Sum.inl.injEq]
    have h := ι_block s j (-1)
    simp only [Int.cast_neg, Int.cast_one] at h
    rw [sub_eq_add_neg j 1]
    push_cast at h ⊢
    rw [h]; ring
  · rfl

theorem ht (s : ℕ) (hinj : Function.Injective (ι q f s ∘ G.pts)) (p : LP q f) (hp : G.Good s p) :
    ι q f s (G.loc.ft p) = (G.fin s).ft (ι q f s p) := by
  simp only [loc, fin, tF, hinj, ↓reduceDIte]
  unfold tl
  rcases hi : G.idx p with _ | i
  · rcases hp with hp | hp
    · exact absurd hi hp
    · simp only
      rw [Equiv.Perm.viaFintypeEmbedding_apply_notMem_range]
      rintro ⟨i, hi'⟩
      exact hp i hi'
  · simp only
    have := G.idx_some hi
    rw [← this]
    have e := Equiv.Perm.viaFintypeEmbedding_apply_image G.σ ⟨ι q f s ∘ G.pts, hinj⟩ i
    simp only [Function.Embedding.coeFn_mk, Function.comp_apply] at e
    rw [e]

theorem hT (s : ℕ) (hinj : Function.Injective (ι q f s ∘ G.pts)) (p : LP q f) (hp : G.Good s p) :
    ι q f s (G.loc.fT p) = (G.fin s).fT (ι q f s p) := by
  simp only [loc, fin, tF, hinj, ↓reduceDIte]
  unfold tli
  rcases hi : G.idx p with _ | i
  · rcases hp with hp | hp
    · exact absurd hi hp
    · simp only
      symm
      rw [Equiv.symm_apply_eq, Equiv.Perm.viaFintypeEmbedding_apply_notMem_range]
      rintro ⟨i, hi'⟩
      exact hp i hi'
  · simp only
    have := G.idx_some hi
    rw [← this]
    symm
    rw [Equiv.symm_apply_eq]
    have e := Equiv.Perm.viaFintypeEmbedding_apply_image G.σ ⟨ι q f s ∘ G.pts, hinj⟩ (G.σ.symm i)
    simp only [Function.Embedding.coeFn_mk, Function.comp_apply, Equiv.apply_symm_apply] at e
    rw [e]

/-- **Lemma L, part 1** (equivariance): along a trajectory whose `t`-steps are good, the finite model follows the
local model. -/
theorem run_equiv [NeZero q] (s : ℕ) (hinj : Function.Injective (ι q f s ∘ G.pts)) (w : List Ltr) (p : LP q f)
    (hp : G.loc.TGood (G.Good s) w p) : ι q f s (G.loc.run w p) = (G.fin s).run w (ι q f s p) :=
  Act.run_equiv G.loc (G.fin s) (ι q f s) (G.Good s) (G.hx s) (G.hX s) (G.hz s) (G.hZ s)
    (G.ht s hinj) (G.hT s hinj) w p hp

end Geo

/-! ### Bands, the near region, far points -/

/-- block points with offset in `[lo, hi]`, and all extra points -/
def inBand (lo hi : ℤ) : LP q f → Bool
  | .inl (_, a) => decide (lo ≤ a ∧ a ≤ hi)
  | .inr _ => true

/-- the near region: all blocks, offsets `lo, …, hi`, and the extra points -/
def nearList (q f : ℕ) (lo hi : ℤ) : List (LP q f) :=
  (List.range q).flatMap (fun (j : ℕ) => (List.range (hi - lo + 1).toNat).map
      (fun (i : ℕ) => (.inl (((j : ℕ) : ZMod q), lo + ((i : ℕ) : ℤ)) : LP q f))) ++ (List.finRange f).map .inr

theorem mem_nearList_inl [NeZero q] (lo hi : ℤ) (j : ZMod q) (a : ℤ) (h1 : lo ≤ a) (h2 : a ≤ hi) :
    (.inl (j, a) : LP q f) ∈ nearList q f lo hi := by
  apply List.mem_append_left
  rw [List.mem_flatMap]
  refine ⟨j.val, List.mem_range.mpr (ZMod.val_lt j), ?_⟩
  rw [List.mem_map]
  refine ⟨(a - lo).toNat, ?_, ?_⟩
  · rw [List.mem_range]; omega
  · rw [ZMod.natCast_zmod_val]
    congr 2
    omega

theorem mem_nearList_inr (lo hi : ℤ) (i : Fin f) : (.inr i : LP q f) ∈ nearList q f lo hi :=
  List.mem_append_right _ (List.mem_map.mpr ⟨i, List.mem_finRange i, rfl⟩)

theorem ι_band_inj [NeZero q] (s : ℕ) (lo hi : ℤ) (hs : hi - lo < s) (p p' : LP q f)
    (hp : inBand lo hi p = true) (hp' : inBand lo hi p' = true) (h : ι q f s p = ι q f s p') : p = p' := by
  rcases p with ⟨j, a⟩ | i <;> rcases p' with ⟨j', a'⟩ | i'
  · simp only [inBand, decide_eq_true_eq] at hp hp'
    obtain ⟨h1, h2⟩ := ι_inj s (by omega) j j' a a' (by rw [abs_lt]; constructor <;> omega) h
    rw [h1, h2]
  · simp [ι] at h
  · simp [ι] at h
  · simpa [ι] using h

theorem band_of_mem_nearList (lo hi : ℤ) (p : LP q f) (hp : p ∈ nearList q f lo hi) :
    inBand lo hi p = true := by
  unfold nearList at hp
  rcases List.mem_append.mp hp with hp | hp
  · rw [List.mem_flatMap] at hp
    obtain ⟨jj, _, hjj⟩ := hp
    rw [List.mem_map] at hjj
    obtain ⟨ii, hii, rfl⟩ := hjj
    rw [List.mem_range] at hii
    simp only [inBand, decide_eq_true_eq]
    omega
  · rw [List.mem_map] at hp
    obtain ⟨i, _, rfl⟩ := hp
    rfl

theorem inBand_mono (lo hi lo' hi' : ℤ) (h1 : lo' ≤ lo) (h2 : hi ≤ hi') (p : LP q f)
    (hp : inBand lo hi p = true) : inBand lo' hi' p = true := by
  rcases p with ⟨j, a⟩ | i
  · simp only [inBand, decide_eq_true_eq] at hp ⊢; omega
  · rfl

namespace Geo

variable (G : Geo q f)

theorem idx_eq_none {p : LP q f} (h : ∀ i, G.pts i ≠ p) : G.idx p = none := by
  unfold idx
  rw [List.find?_eq_none]
  intro i _
  simpa using h i

theorem inj_chart [NeZero q] (s : ℕ) (omin omax : ℤ) (hsupp : ∀ i, inBand omin omax (G.pts i) = true)
    (hinj0 : Function.Injective G.pts) (hs : omax - omin < s) : Function.Injective (ι q f s ∘ G.pts) := by
  intro i i' h
  exact hinj0 (ι_band_inj s omin omax hs _ _ (hsupp i) (hsupp i') h)

/-- band points are good (their chart images meet the support's images only at the support) -/
theorem good_of_band [NeZero q] (s : ℕ) (omin omax M : ℤ) (hsupp : ∀ i, inBand omin omax (G.pts i) = true)
    (hs : omax - omin + M < s) (hM : 0 ≤ M) (p : LP q f) (hp : inBand (omin - M) (omax + M) p = true) :
    G.Good s p := by
  rcases hi : G.idx p with _ | i
  · right
    intro i he
    have hne := G.idx_none hi i
    have hsi := hsupp i
    rcases hpi : G.pts i with ⟨ji, oi⟩ | fi
    · rw [hpi] at he hne hsi
      rcases p with ⟨j, a⟩ | fp
      · simp only [inBand, decide_eq_true_eq] at hsi hp
        obtain ⟨h1, h2⟩ := ι_inj s (by omega) ji j oi a (by rw [abs_lt]; constructor <;> omega) he
        exact hne (by rw [h1, h2])
      · simp [ι] at he
    · rw [hpi] at he hne
      rcases p with ⟨j, a⟩ | fp
      · simp [ι] at he
      · simp only [ι, Sum.inr.injEq] at he
        exact hne (by rw [he])
  · left; rw [hi]; simp

/-- **Lemma L, part 2** (far points): a point whose prefix offsets stay between the windows is moved by the pure
shift, and its `t`-steps are good. -/
theorem far_run [NeZero q] (s : ℕ) (omin omax : ℤ) (hsupp : ∀ i, inBand omin omax (G.pts i) = true) :
    ∀ (w : List Ltr) (j : ZMod q) (b : ℤ), prefB G.d w b (omax + 1) (omin + s - 1) = true →
      G.loc.run w (.inl (j, b)) = .inl (j + ((zsum w : ℤ) : ZMod q), b + esum G.d w) ∧
      G.loc.TGood (G.Good s) w (.inl (j, b)) := by
  intro w
  induction w with
  | nil => intro j b _; simp [Act.run, Act.TGood, zsum, esum]
  | cons l w ih =>
    intro j b h
    simp only [prefB, Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨⟨hb1, hb2⟩, hrest⟩ := h
    -- the point is not in the support, and its chart image avoids the support's images
    have hns : ∀ i, G.pts i ≠ .inl (j, b) := by
      intro i he
      have hsi := hsupp i
      rw [he] at hsi
      simp only [inBand, decide_eq_true_eq] at hsi
      omega
    have hnone := G.idx_eq_none hns
    have hgood : G.Good s (.inl (j, b)) := by
      right
      intro i he
      have hsi := hsupp i
      rcases hpi : G.pts i with ⟨ji, oi⟩ | fi
      · rw [hpi] at he hsi
        simp only [inBand, decide_eq_true_eq] at hsi
        have hd := ι_eq_dvd s ji j oi b he
        have : b - oi = 0 := Int.eq_zero_of_abs_lt_dvd hd (by rw [abs_lt]; constructor <;> omega)
        omega
      · rw [hpi] at he; simp [ι] at he
    have hstep : G.loc.step l (.inl (j, b)) = .inl (j + ((dz l : ℤ) : ZMod q), b + da G.d l) := by
      cases l <;> simp [Act.step, loc, dz, da, tl, tli, hnone, sub_eq_add_neg]
    obtain ⟨h1, h2⟩ := ih (j + ((dz l : ℤ) : ZMod q)) (b + da G.d l) hrest
    refine ⟨?_, ⟨fun _ => hgood, ?_⟩⟩
    · simp only [Act.run, hstep, h1, zsum, esum, List.map_cons, List.sum_cons]
      congr 2
      · push_cast; ring
      · ring
    · rw [hstep]; exact h2

/-! ### The three consequences -/

/-- the local check for a relator: the near region is fixed pointwise, with near trajectories in the band -/
def killB (W : List Ltr) (R M omin omax : ℤ) : Bool :=
  (nearList q f (omin - R) (omax + R)).all
    (fun p => decide (G.loc.run W p = p) && G.loc.TGoodB (inBand (omin - M) (omax + M)) W p)

/-- the local check for a fixed-point-free word -/
def nofixB (u : List Ltr) (R M omin omax : ℤ) : Bool :=
  (nearList q f (omin - R) (omax + R)).all
    (fun p => decide (G.loc.run u p ≠ p) && G.loc.TGoodB (inBand (omin - M) (omax + M)) u p &&
      inBand (omin - M) (omax + M) (G.loc.run u p))

/-- common hypotheses on a geometry: support offsets in `[omin, omax]`, injective support -/
structure Hyp (omin omax : ℤ) : Prop where
  ord : omin ≤ omax
  supp : ∀ i, inBand omin omax (G.pts i) = true
  inj : Function.Injective G.pts

theorem near_equiv [NeZero q] (s : ℕ) (omin omax M : ℤ) (hG : G.Hyp omin omax) (hM : 0 ≤ M)
    (hs : omax - omin + 2 * M < s) (u : List Ltr) (p : LP q f)
    (hb : G.loc.TGoodB (inBand (omin - M) (omax + M)) u p = true) :
    ι q f s (G.loc.run u p) = (G.fin s).run u (ι q f s p) :=
  G.run_equiv s (G.inj_chart s omin omax hG.supp hG.inj (by omega)) u p
    (Act.TGood_of_B _ _ _ (fun p hp => G.good_of_band s omin omax M hG.supp (by omega) hM p hp) u p hb)

/-- **Lemma L, consequence (kill).**  If the local model fixes the near region pointwise (with near trajectories in
the band) and `zsum W = esum W = 0`, then `W` acts trivially at every block length `s > omax - omin + 2M`. -/
theorem kill_of_local [NeZero q] (s : ℕ) (W : List Ltr) (R M omin omax : ℤ) (hG : G.Hyp omin omax)
    (hz0 : zsum W = 0) (he0 : esum G.d W = 0) (hpref : prefB G.d W 0 (-R) R = true)
    (hR : 0 ≤ R) (hRM : R ≤ M) (hcheck : G.killB W R M omin omax = true) (hs : omax - omin + 2 * M < s) :
    ∀ p : FP q f s, (G.fin s).run W p = p := by
  have ho := hG.ord
  have hs0 : 0 < s := by omega
  unfold killB at hcheck
  rw [List.all_eq_true] at hcheck
  have near : ∀ p : LP q f, p ∈ nearList q f (omin - R) (omax + R) → (G.fin s).run W (ι q f s p) = ι q f s p := by
    intro p hp
    have hc := hcheck p hp
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hc
    rw [← G.near_equiv s omin omax M hG (by omega) hs W p hc.2, hc.1]
  intro p
  rcases p with v | i
  · obtain ⟨j, a, ha1, ha2, hv⟩ := ι_onto (f := f) s hs0 (omin - R) v
    rw [← hv]
    by_cases hn : a ≤ omax + R
    · exact near _ (mem_nearList_inl _ _ j a ha1 hn)
    · have hp1 := prefB_shift G.d W 0 (-R) R a hpref
      have hp2 := prefB_mono G.d W (0 + a) (-R + a) (R + a) (omax + 1) (omin + s - 1) (by omega) (by omega) hp1
      rw [zero_add] at hp2
      obtain ⟨h1, h2⟩ := G.far_run s omin omax hG.supp W j a hp2
      rw [← G.run_equiv s (G.inj_chart s omin omax hG.supp hG.inj (by omega)) W _ h2, h1, hz0, he0]
      simp
  · exact near (.inr i) (mem_nearList_inr _ _ i)

/-- **Lemma L, consequence (fixed point).** -/
theorem fix_of_local [NeZero q] (s : ℕ) (u : List Ltr) (M omin omax : ℤ) (hG : G.Hyp omin omax) (hM : 0 ≤ M)
    (hs : omax - omin + 2 * M < s) (p0 : LP q f) (hfix : G.loc.run u p0 = p0)
    (hb : G.loc.TGoodB (inBand (omin - M) (omax + M)) u p0 = true) :
    (G.fin s).run u (ι q f s p0) = ι q f s p0 := by
  rw [← G.near_equiv s omin omax M hG hM hs u p0 hb, hfix]

/-- **Lemma L, consequence (no fixed point).**  If `zsum u = 0`, `esum u = ±1` and the local model moves every near
point (with near trajectories and images in the band), then `u` has no fixed point at every block length
`s > omax - omin + 2M` (`s ≥ 2`). -/
theorem nofix_of_local [NeZero q] (s : ℕ) (u : List Ltr) (R M omin omax : ℤ) (hG : G.Hyp omin omax)
    (hz0 : zsum u = 0) (he1 : esum G.d u = 1 ∨ esum G.d u = -1) (hpref : prefB G.d u 0 (-R) R = true)
    (hR : 0 ≤ R) (hRM : R ≤ M) (hcheck : G.nofixB u R M omin omax = true) (hs : omax - omin + 2 * M < s)
    (hs2 : 2 ≤ s) : ∀ p : FP q f s, (G.fin s).run u p ≠ p := by
  unfold nofixB at hcheck
  rw [List.all_eq_true] at hcheck
  have near : ∀ p : LP q f, p ∈ nearList q f (omin - R) (omax + R) → (G.fin s).run u (ι q f s p) ≠ ι q f s p := by
    intro p hp
    have hc := hcheck p hp
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hc
    obtain ⟨⟨hne, hb⟩, himg⟩ := hc
    rw [← G.near_equiv s omin omax M hG (by omega) hs u p hb]
    intro he
    apply hne
    apply ι_band_inj s (omin - M) (omax + M) (by omega) _ _ himg _ he
    -- p itself lies in the band
    exact inBand_mono (omin - R) (omax + R) (omin - M) (omax + M) (by omega) (by omega) p
      (band_of_mem_nearList _ _ p hp)
  intro p
  rcases p with v | i
  · obtain ⟨j, a, ha1, ha2, hv⟩ := ι_onto (f := f) s (by omega) (omin - R) v
    rw [← hv]
    by_cases hn : a ≤ omax + R
    · exact near _ (mem_nearList_inl _ _ j a ha1 hn)
    · have hp1 := prefB_shift G.d u 0 (-R) R a hpref
      have hp2 := prefB_mono G.d u (0 + a) (-R + a) (R + a) (omax + 1) (omin + s - 1) (by omega) (by omega) hp1
      rw [zero_add] at hp2
      obtain ⟨h1, h2⟩ := G.far_run s omin omax hG.supp u j a hp2
      rw [← G.run_equiv s (G.inj_chart s omin omax hG.supp hG.inj (by omega)) u _ h2, h1, hz0]
      intro he
      simp only [Int.cast_zero, add_zero] at he
      have hd := ι_eq_dvd s j j (a + esum G.d u) a he
      have : a - (a + esum G.d u) = 0 := Int.eq_zero_of_abs_lt_dvd hd (by
        rw [abs_lt]; rcases he1 with h | h <;> rw [h] <;> constructor <;> omega)
      rcases he1 with h | h <;> rw [h] at this <;> omega
  · exact near (.inr i) (mem_nearList_inr _ _ i)

/-! ### Permutations, the free group, and the separation step -/

/-- the permutation of a letter in the finite model -/
noncomputable def stepP (s : ℕ) : Ltr → Equiv.Perm (FP q f s)
  | .x => xF q f s
  | .X => (xF q f s)⁻¹
  | .z => G.zF s
  | .Z => (G.zF s)⁻¹
  | .t => G.tF s
  | .T => (G.tF s)⁻¹

/-- the permutation of a word (right action: first letter first) -/
noncomputable def Rp (s : ℕ) : List Ltr → Equiv.Perm (FP q f s)
  | [] => 1
  | l :: w => Rp s w * G.stepP s l

theorem Rp_apply (s : ℕ) : ∀ (w : List Ltr) (p : FP q f s), G.Rp s w p = (G.fin s).run w p := by
  intro w
  induction w with
  | nil => intro p; rfl
  | cons l w ih =>
    intro p
    simp only [Rp, Equiv.Perm.mul_apply, Act.run]
    rw [ih]
    cases l <;> rfl

/-- the homomorphism `x ↦ (xF)⁻¹`, `y ↦ (tF)⁻¹`; with this choice `ρ(w) = (Rp w)⁻¹` (`rho_toF2`) -/
noncomputable def rho (s : ℕ) : F2 →* Equiv.Perm (FP q f s) :=
  FreeGroup.lift (fun i => if i = 0 then (xF q f s)⁻¹ else (G.tF s)⁻¹)

@[simp] theorem rho_gx (s : ℕ) : G.rho s gx = (xF q f s)⁻¹ := by simp [rho, gx]
@[simp] theorem rho_gy (s : ℕ) : G.rho s gy = (G.tF s)⁻¹ := by simp [rho, gy]

end Geo

/-- letters as elements of `F₂` (`z = x^k`, `t = y`) -/
def ltrF2 (k : ℕ) : Ltr → F2
  | .x => gx
  | .X => gx⁻¹
  | .z => gx ^ k
  | .Z => (gx ^ k)⁻¹
  | .t => gy
  | .T => gy⁻¹

/-- a word as an element of `F₂` -/
def toF2 (k : ℕ) : List Ltr → F2
  | [] => 1
  | l :: w => ltrF2 k l * toF2 k w

theorem xF_pow (s k : ℕ) :
    (xF q f s) ^ k = Equiv.sumCongr (Equiv.addRight (k : ZMod (q * s))) (Equiv.refl (Fin f)) := by
  induction k with
  | zero => ext p; rcases p with v | i <;> simp
  | succ k ih =>
    rw [pow_succ, ih]
    ext p
    rcases p with v | i
    · simp [xF]; ring
    · simp [xF]

namespace Geo

variable (G : Geo q f)

theorem xF_pow_eq_zF (s k : ℕ) (hk : (k : ℤ) = s - G.d) : (xF q f s) ^ k = G.zF s := by
  rw [xF_pow, zF]
  congr 2
  rw [← hk]; simp

theorem rho_toF2 (s k : ℕ) (hk : (k : ℤ) = s - G.d) : ∀ w, G.rho s (toF2 k w) = (G.Rp s w)⁻¹ := by
  intro w
  induction w with
  | nil => simp [toF2, Rp]
  | cons l w ih =>
    rw [toF2, map_mul, ih, Rp, mul_inv_rev]
    congr 1
    cases l <;> simp [ltrF2, stepP, ← G.xF_pow_eq_zF s k hk, inv_pow]

end Geo

/-- **Separation by fixed points.**  If `ρ(W) = 1`, `ρ(a)` has a fixed point and `ρ(b)` has none, then `a` is
conjugate to neither `b` nor `b⁻¹` modulo `⟨⟨W⟩⟩`. -/
theorem sep_of_fix {α : Type*} (ρ : F2 →* Equiv.Perm α) (W a b : F2) (hW : ρ W = 1)
    (ha : ∃ p, ρ a p = p) (hb : ∀ p, ρ b p ≠ p) (g : F2) :
    g * a * g⁻¹ * b⁻¹ ∉ Subgroup.normalClosure ({W} : Set F2) ∧
      g * a * g⁻¹ * b ∉ Subgroup.normalClosure ({W} : Set F2) := by
  have hle : Subgroup.normalClosure ({W} : Set F2) ≤ ρ.ker := by
    apply Subgroup.normalClosure_le_normal
    intro w hw
    rw [Set.mem_singleton_iff] at hw
    subst hw
    exact hW
  obtain ⟨p, hp⟩ := ha
  constructor
  · intro h
    have h1 := hle h
    rw [MonoidHom.mem_ker, map_mul, map_mul, map_mul, map_inv, map_inv] at h1
    have h2 : ρ b = ρ g * ρ a * (ρ g)⁻¹ := (mul_inv_eq_one.mp h1).symm
    apply hb (ρ g p)
    rw [h2, Equiv.Perm.mul_apply, Equiv.Perm.mul_apply, Equiv.Perm.inv_def, Equiv.symm_apply_apply, hp]
  · intro h
    have h1 := hle h
    rw [MonoidHom.mem_ker, map_mul, map_mul, map_mul, map_inv] at h1
    have h2 : (ρ b)⁻¹ = ρ g * ρ a * (ρ g)⁻¹ := (mul_eq_one_iff_eq_inv.mp h1).symm
    apply hb (ρ g p)
    have h3 : (ρ b)⁻¹ (ρ g p) = ρ g p := by
      rw [h2, Equiv.Perm.mul_apply, Equiv.Perm.mul_apply, Equiv.Perm.inv_def, Equiv.symm_apply_apply, hp]
    calc ρ b (ρ g p) = ρ b ((ρ b)⁻¹ (ρ g p)) := by rw [h3]
      _ = ρ g p := by rw [Equiv.Perm.inv_def, Equiv.apply_symm_apply]

namespace Geo

variable (G : Geo q f)

/-- **Every model becomes a theorem for every `K`.**  Let `W` be killed locally (`kill_of_local`), `u` have a local
fixed point (`fix_of_local`) and `v` none (`nofix_of_local`).  Then for every `k = s - d` with `s` above the threshold,
`u` is conjugate to neither `v` nor `v⁻¹` modulo `⟨⟨W⟩⟩` (words read with `z = x^k`, `t = y`). -/
theorem sep_of_local [NeZero q] (s k : ℕ) (hk : (k : ℤ) = s - G.d) (W u v : List Ltr) (R M omin omax : ℤ)
    (hG : G.Hyp omin omax) (hR : 0 ≤ R) (hRM : R ≤ M) (hs : omax - omin + 2 * M < s) (hs2 : 2 ≤ s)
    (hWz : zsum W = 0) (hWe : esum G.d W = 0) (hWp : prefB G.d W 0 (-R) R = true)
    (hWc : G.killB W R M omin omax = true)
    (p0 : LP q f) (hfix : G.loc.run u p0 = p0) (hub : G.loc.TGoodB (inBand (omin - M) (omax + M)) u p0 = true)
    (hvz : zsum v = 0) (hve : esum G.d v = 1 ∨ esum G.d v = -1) (hvp : prefB G.d v 0 (-R) R = true)
    (hvc : G.nofixB v R M omin omax = true) (g : F2) :
    g * toF2 k u * g⁻¹ * (toF2 k v)⁻¹ ∉ Subgroup.normalClosure ({toF2 k W} : Set F2) ∧
      g * toF2 k u * g⁻¹ * toF2 k v ∉ Subgroup.normalClosure ({toF2 k W} : Set F2) := by
  apply sep_of_fix (G.rho s)
  · rw [G.rho_toF2 s k hk, inv_eq_one]
    ext p
    rw [G.Rp_apply, G.kill_of_local s W R M omin omax hG hWz hWe hWp hR hRM hWc hs p]
    rfl
  · refine ⟨ι q f s p0, ?_⟩
    rw [G.rho_toF2 s k hk, Equiv.Perm.inv_eq_iff_eq, G.Rp_apply,
      G.fix_of_local s u M omin omax hG (by omega) hs p0 hfix hub]
  · intro p hp
    rw [G.rho_toF2 s k hk, Equiv.Perm.inv_eq_iff_eq, G.Rp_apply] at hp
    exact G.nofix_of_local s v R M omin omax hG hvz hve hvp hR hRM hvc hs hs2 p hp.symm

end Geo

/-! ### Port of Round 37's model A for `W2_k` -/

/-- `W2_k = x^k y x^{-1} y^{-3} x y x^{-k} y^2` (Round 36 fthree §2.5, Round 37 `UniformW2.W2`) -/
def W2 (k : ℕ) : F2 := gx ^ k * gy * gx⁻¹ * (gy ^ 3)⁻¹ * gx * gy * (gx ^ k)⁻¹ * gy ^ 2
/-- `T⁺ = x^{k+1} y x^{-k} y` -/
def Tp (k : ℕ) : F2 := gx ^ (k + 1) * gy * (gx ^ k)⁻¹ * gy
/-- `T⁻ = x^{k+1} y^{-1} x^{-k} y^{-1}` -/
def Tm (k : ℕ) : F2 := gx ^ (k + 1) * gy⁻¹ * (gx ^ k)⁻¹ * gy⁻¹

def W2L : List Ltr := [.z, .t, .X, .T, .T, .T, .x, .t, .Z, .t, .t]
def TpL : List Ltr := [.z, .x, .t, .Z, .t]
def TmL : List Ltr := [.z, .x, .T, .Z, .T]

theorem W2_eq (k : ℕ) : toF2 k W2L = W2 k := by
  simp only [toF2, W2L, ltrF2, W2, pow_succ, pow_zero, one_mul, mul_one, mul_inv_rev, mul_assoc]
theorem Tp_eq (k : ℕ) : toF2 k TpL = Tp k := by
  simp only [toF2, TpL, ltrF2, Tp, pow_succ, mul_one, mul_assoc]
theorem Tm_eq (k : ℕ) : toF2 k TmL = Tm k := by
  simp only [toF2, TmL, ltrF2, Tm, pow_succ, mul_one, mul_assoc]

/-- **Model A** (Round 37): one block (`q = 1`), `d = -1` (so `n = s = k - 1` and `z = x^k = x^{s+1}`), window
offsets `0, 1, 2`, two extra points `a, b`, and `t = (0, 2, 1, a, b)` (right action). -/
def modelA : Geo 1 2 where
  d := -1
  m := 5
  pts := ![.inl (0, 0), .inl (0, 1), .inl (0, 2), .inr 0, .inr 1]
  σ := ([0, 2, 1, 3, 4] : List (Fin 5)).formPerm

theorem modelA_hyp : modelA.Hyp 0 2 := ⟨by norm_num, by decide, by decide⟩

theorem modelA_W2_local : modelA.killB W2L 2 4 0 2 = true := by decide
theorem modelA_Tp_fix : modelA.loc.run TpL (.inl (0, 1)) = .inl (0, 1) := by decide
theorem modelA_Tp_band : modelA.loc.TGoodB (inBand (0 - 4) (2 + 4)) TpL (.inl (0, 1)) = true := by decide
theorem modelA_Tm_local : modelA.nofixB TmL 2 4 0 2 = true := by decide

/-- **Model A separates `T⁺` and `T⁻` for every `k ≥ 12`** (Lemma L in Lean): modulo `W2_k`, `T⁺` is conjugate
to neither `T⁻` nor `(T⁻)⁻¹`.  (Round 37 proved this for every `k ≥ 2` with models B, B′ by Lemma L on paper; this is
the first Lean proof of the resistant pair behind F₃'s cases 10 and 15 for all large `k`.) -/
theorem modelA_sep_TpTm (k : ℕ) (hk : 12 ≤ k) (g : F2) :
    g * Tp k * g⁻¹ * (Tm k)⁻¹ ∉ Subgroup.normalClosure ({W2 k} : Set F2) ∧
      g * Tp k * g⁻¹ * Tm k ∉ Subgroup.normalClosure ({W2 k} : Set F2) := by
  have h := modelA.sep_of_local (k - 1) k (by simp [modelA]; omega) W2L TpL TmL 2 4 0 2 modelA_hyp
    (by norm_num) (by norm_num) (by push_cast; omega) (by omega) (by decide) (by decide) (by decide)
    modelA_W2_local (.inl (0, 1)) modelA_Tp_fix modelA_Tp_band (by decide) (by decide) (by decide)
    modelA_Tm_local g
  rwa [W2_eq, Tp_eq, Tm_eq] at h

end ACResearch.Round38.UniformLocal

#print axioms ACResearch.Round38.UniformLocal.Geo.kill_of_local
#print axioms ACResearch.Round38.UniformLocal.Geo.fix_of_local
#print axioms ACResearch.Round38.UniformLocal.Geo.nofix_of_local
#print axioms ACResearch.Round38.UniformLocal.Geo.sep_of_local
#print axioms ACResearch.Round38.UniformLocal.modelA_sep_TpTm
