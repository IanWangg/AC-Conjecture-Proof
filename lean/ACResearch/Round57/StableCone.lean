import Mathlib

/-!
# Round 57 `stable`: the group-theoretic steps of the cone-class calculus

`research/round-57-stable.md`, sections 1–2.  For a special polyhedron `P` with twisted cells, Round 36's
Proposition 2.1 writes the orbifold group after a move `N_v` or `L̃_v` as a presentation on the old generators
plus one new generator `y` (the cone element of the new twisted bigon).  The steps of the Return Lemma and of the
cone profiles that are pure group theory are proved here for arbitrary presentations:

* `tietzeTwist`  (Round 56, Theorem 2.1, the substitution step): `⟨X, y | y², u·y, R⟩ ≅ ⟨X | u², R⟩`;
* `lowerPair`    (Round 56, Proposition 2.3; Return Lemma (i): a lowering `L̃⁻¹` kills two cone classes):
                 `⟨X, y | y², (u·y)², y, u·y, R⟩ ≅ ⟨X | u, R⟩`;
* `killBigon`    (the N-correspondence: killing the new cone element `y` deletes it from every relator):
                 `⟨X, y | y, y², R̂⟩ ≅ ⟨X | kill(R̂)⟩`;
* `unsquare`     (killing a cone element whose relator is its square): `⟨X | s, s², R⟩ ≅ ⟨X | s, R⟩`;
* `homKillEquiv`, `homKillEquiv_surjective` (the identity (*) behind the cone profiles): homomorphisms
  `⟨X | R ∪ S⟩ → G` are exactly the homomorphisms `⟨X | R⟩ → G` that kill `S`, and epimorphisms correspond to
  epimorphisms.

The topological inputs (Round 36's move formulas, Round 56's Theorem 2.1) are not formalised.
-/

namespace ACResearch.Round57.StableCone

variable {α : Type*}

/-- The new generator `y` (the cone element of the twisted bigon created by the move). -/
def yy : FreeGroup (Option α) := FreeGroup.of none

/-- The old generators inside the enlarged free group. -/
def emb : FreeGroup α →* FreeGroup (Option α) := FreeGroup.map some

/-- Killing `y`. -/
def kill : FreeGroup (Option α) →* FreeGroup α :=
  FreeGroup.lift (fun o => Option.elim o 1 FreeGroup.of)

lemma lift_yy {G : Type*} [Group G] (f : Option α → G) : FreeGroup.lift f (yy (α := α)) = f none :=
  FreeGroup.lift_apply_of

lemma lift_emb {G : Type*} [Group G] (f : Option α → G) (w : FreeGroup α) :
    FreeGroup.lift f (emb w) = FreeGroup.lift (fun a => f (some a)) w := by
  have h : (FreeGroup.lift f).comp emb = FreeGroup.lift (fun a => f (some a)) := by
    apply FreeGroup.ext_hom
    intro a
    rw [MonoidHom.comp_apply, emb, FreeGroup.map.of, FreeGroup.lift_apply_of, FreeGroup.lift_apply_of]
  exact DFunLike.congr_fun h w

lemma kill_of_none : kill (FreeGroup.of (none : Option α)) = 1 :=
  FreeGroup.lift_apply_of

lemma kill_of_some (a : α) : kill (FreeGroup.of (some a)) = FreeGroup.of a :=
  FreeGroup.lift_apply_of

lemma kill_yy : kill (yy (α := α)) = 1 := kill_of_none

lemma kill_emb (w : FreeGroup α) : kill (emb w) = w := by
  rw [kill, lift_emb]
  exact FreeGroup.lift_of_apply w

/-- A homomorphism out of a presented group, on `mk`, is the lift of its values on the generators. -/
lemma hom_mk {G : Type*} [Group G] {rels : Set (FreeGroup α)} (φ : PresentedGroup rels →* G)
    (w : FreeGroup α) :
    φ (PresentedGroup.mk rels w) = FreeGroup.lift (fun a => φ (PresentedGroup.of a)) w := by
  have h : φ.comp (PresentedGroup.mk rels) = FreeGroup.lift (fun a => φ (PresentedGroup.of a)) := by
    apply FreeGroup.ext_hom
    intro a
    rw [MonoidHom.comp_apply, FreeGroup.lift_apply_of]
    rfl
  exact DFunLike.congr_fun h w

lemma lift_of_eq_mk (rels : Set (FreeGroup α)) (w : FreeGroup α) :
    FreeGroup.lift (fun a => (PresentedGroup.of a : PresentedGroup rels)) w = PresentedGroup.mk rels w := by
  have h : FreeGroup.lift (fun a => (PresentedGroup.of a : PresentedGroup rels)) = PresentedGroup.mk rels := by
    apply FreeGroup.ext_hom
    intro a
    rw [FreeGroup.lift_apply_of]
    rfl
  exact DFunLike.congr_fun h w

/-- In a presented group on `Option α`, the generators `some a` lift `emb`. -/
lemma lift_some_eq (rels : Set (FreeGroup (Option α))) (w : FreeGroup α) :
    FreeGroup.lift (fun a => (PresentedGroup.of (some a) : PresentedGroup rels)) w =
      PresentedGroup.mk rels (emb w) := by
  have h : FreeGroup.lift (fun a => (PresentedGroup.of (some a) : PresentedGroup rels)) =
      (PresentedGroup.mk rels).comp emb := by
    apply FreeGroup.ext_hom
    intro a
    rw [FreeGroup.lift_apply_of, MonoidHom.comp_apply, emb, FreeGroup.map.of]
    rfl
  exact DFunLike.congr_fun h w

lemma of_none_eq (rels : Set (FreeGroup (Option α))) :
    (PresentedGroup.of none : PresentedGroup rels) = PresentedGroup.mk rels yy := rfl

section tietze

variable (u : FreeGroup α) (R : Set (FreeGroup α))

/-- Relators of `⟨X, y | y², u·y, R⟩` (the twisted bigon `g` and the cell through the corner, now untwisted). -/
def relsTwist : Set (FreeGroup (Option α)) := ({yy ^ 2, emb u * yy} : Set _) ∪ emb '' R

/-- **Theorem 2.1's substitution step (Round 56).**  `⟨X, y | y², u·y, R⟩ ≅ ⟨X | u², R⟩`: eliminating
`y = u⁻¹` turns `y²` into the squared relator `u²` of the twisted cell. -/
noncomputable def tietzeTwist :
    PresentedGroup (relsTwist u R) ≃* PresentedGroup (insert (u ^ 2) R) := by
  classical
  let mT := PresentedGroup.mk (insert (u ^ 2) R)
  let mS := PresentedGroup.mk (relsTwist u R)
  let f : Option α → PresentedGroup (insert (u ^ 2) R) :=
    fun o => Option.elim o (mT u)⁻¹ (fun a => PresentedGroup.of a)
  have hfn : f none = (mT u)⁻¹ := rfl
  have hf_emb : ∀ w, FreeGroup.lift f (emb w) = mT w := by
    intro w; rw [lift_emb]; exact lift_of_eq_mk _ w
  have hu2 : mT (u ^ 2) = 1 := PresentedGroup.one_of_mem (Set.mem_insert _ _)
  have hf : ∀ r ∈ relsTwist u R, FreeGroup.lift f r = 1 := by
    intro r hr
    rcases hr with hr | ⟨r', hr', rfl⟩
    · rcases hr with rfl | rfl
      · rw [_root_.map_pow, lift_yy, hfn, inv_pow, ← _root_.map_pow, hu2, inv_one]
      · rw [_root_.map_mul, hf_emb, lift_yy, hfn, mul_inv_cancel]
    · rw [hf_emb]; exact PresentedGroup.one_of_mem (Set.mem_insert_of_mem _ hr')
  let fwd : PresentedGroup (relsTwist u R) →* PresentedGroup (insert (u ^ 2) R) := PresentedGroup.toGroup hf
  let g : α → PresentedGroup (relsTwist u R) := fun a => PresentedGroup.of (some a)
  have hg_lift : ∀ w, FreeGroup.lift g w = mS (emb w) := lift_some_eq _
  have hy2 : mS (yy ^ 2) = 1 := PresentedGroup.one_of_mem (Or.inl (Or.inl rfl))
  have huy : mS (emb u * yy) = 1 := PresentedGroup.one_of_mem (Or.inl (Or.inr rfl))
  have hu_eq : mS (emb u) = (mS yy)⁻¹ := by
    rw [_root_.map_mul] at huy; exact eq_inv_of_mul_eq_one_left huy
  have hg : ∀ r ∈ insert (u ^ 2) R, FreeGroup.lift g r = 1 := by
    intro r hr
    rcases hr with rfl | hr
    · rw [hg_lift, _root_.map_pow, _root_.map_pow, hu_eq, inv_pow, ← _root_.map_pow, hy2, inv_one]
    · rw [hg_lift]; exact PresentedGroup.one_of_mem (Or.inr ⟨r, hr, rfl⟩)
  let bwd : PresentedGroup (insert (u ^ 2) R) →* PresentedGroup (relsTwist u R) := PresentedGroup.toGroup hg
  have hbwd_mk : ∀ w, bwd (mT w) = mS (emb w) := by
    intro w
    rw [hom_mk]
    have : (fun a => bwd (PresentedGroup.of a)) = g := by
      funext a; exact PresentedGroup.toGroup.of hg
    rw [this, hg_lift]
  have h1 : bwd.comp fwd = MonoidHom.id _ := by
    apply PresentedGroup.ext
    intro o
    cases o with
    | none =>
      rw [MonoidHom.comp_apply, PresentedGroup.toGroup.of hf, hfn, _root_.map_inv, hbwd_mk, hu_eq, inv_inv,
        MonoidHom.id_apply, of_none_eq]
    | some a =>
      rw [MonoidHom.comp_apply, PresentedGroup.toGroup.of hf]
      exact PresentedGroup.toGroup.of hg
  have h2 : fwd.comp bwd = MonoidHom.id _ := by
    apply PresentedGroup.ext
    intro a
    rw [MonoidHom.comp_apply, PresentedGroup.toGroup.of hg]
    exact PresentedGroup.toGroup.of hf
  exact MonoidHom.toMulEquiv fwd bwd h1 h2

/-- Relators of `⟨X, y | y², (u·y)², y, u·y, R⟩`: the tw-(k+2) group `Γ(L̃P)` with the cone classes of the bigon
`g` and of the corner cell `f₂` killed. -/
def relsLower : Set (FreeGroup (Option α)) :=
  ({yy ^ 2, (emb u * yy) ^ 2, yy, emb u * yy} : Set _) ∪ emb '' R

/-- **Proposition 2.3 / Return Lemma (i).**  `⟨X, y | y², (u·y)², y, u·y, R⟩ ≅ ⟨X | u, R⟩`: killing the two cone
classes created by a raising `L̃` gives back the lower group. -/
noncomputable def lowerPair :
    PresentedGroup (relsLower u R) ≃* PresentedGroup (insert u R) := by
  classical
  let mT := PresentedGroup.mk (insert u R)
  let mS := PresentedGroup.mk (relsLower u R)
  let f : Option α → PresentedGroup (insert u R) := fun o => Option.elim o 1 (fun a => PresentedGroup.of a)
  have hfn : f none = 1 := rfl
  have hf_emb : ∀ w, FreeGroup.lift f (emb w) = mT w := by
    intro w; rw [lift_emb]; exact lift_of_eq_mk _ w
  have hu : mT u = 1 := PresentedGroup.one_of_mem (Set.mem_insert _ _)
  have hf : ∀ r ∈ relsLower u R, FreeGroup.lift f r = 1 := by
    intro r hr
    rcases hr with hr | ⟨r', hr', rfl⟩
    · rcases hr with rfl | rfl | rfl | rfl
      · rw [_root_.map_pow, lift_yy, hfn, one_pow]
      · rw [_root_.map_pow, _root_.map_mul, hf_emb, hu, lift_yy, hfn, one_mul, one_pow]
      · rw [lift_yy, hfn]
      · rw [_root_.map_mul, hf_emb, hu, lift_yy, hfn, one_mul]
    · rw [hf_emb]; exact PresentedGroup.one_of_mem (Set.mem_insert_of_mem _ hr')
  let fwd : PresentedGroup (relsLower u R) →* PresentedGroup (insert u R) := PresentedGroup.toGroup hf
  let g : α → PresentedGroup (relsLower u R) := fun a => PresentedGroup.of (some a)
  have hg_lift : ∀ w, FreeGroup.lift g w = mS (emb w) := lift_some_eq _
  have hy : mS yy = 1 := PresentedGroup.one_of_mem (Or.inl (Or.inr (Or.inr (Or.inl rfl))))
  have huy : mS (emb u * yy) = 1 := PresentedGroup.one_of_mem (Or.inl (Or.inr (Or.inr (Or.inr rfl))))
  have hu' : mS (emb u) = 1 := by rw [_root_.map_mul, hy, mul_one] at huy; exact huy
  have hg : ∀ r ∈ insert u R, FreeGroup.lift g r = 1 := by
    intro r hr
    rcases hr with rfl | hr
    · rw [hg_lift, hu']
    · rw [hg_lift]; exact PresentedGroup.one_of_mem (Or.inr ⟨r, hr, rfl⟩)
  let bwd : PresentedGroup (insert u R) →* PresentedGroup (relsLower u R) := PresentedGroup.toGroup hg
  have h1 : bwd.comp fwd = MonoidHom.id _ := by
    apply PresentedGroup.ext
    intro o
    cases o with
    | none =>
      rw [MonoidHom.comp_apply, PresentedGroup.toGroup.of hf, hfn, _root_.map_one, MonoidHom.id_apply,
        of_none_eq]
      exact hy.symm
    | some a =>
      rw [MonoidHom.comp_apply, PresentedGroup.toGroup.of hf]
      exact PresentedGroup.toGroup.of hg
  have h2 : fwd.comp bwd = MonoidHom.id _ := by
    apply PresentedGroup.ext
    intro a
    rw [MonoidHom.comp_apply, PresentedGroup.toGroup.of hg]
    exact PresentedGroup.toGroup.of hf
  exact MonoidHom.toMulEquiv fwd bwd h1 h2

end tietze

section killing

/-- **The N-correspondence, group step.**  `⟨X, y | y, y², R̂⟩ ≅ ⟨X | kill(R̂)⟩`: killing the cone element `y` of the
bigon created by `N_v` deletes the inserted letters `y` from every relator `r̂_f`. -/
noncomputable def killBigon (Rh : Set (FreeGroup (Option α))) :
    PresentedGroup (insert yy (insert (yy ^ 2) Rh)) ≃* PresentedGroup (kill '' Rh) := by
  classical
  let mT := PresentedGroup.mk (kill '' Rh)
  let mS := PresentedGroup.mk (insert (yy (α := α)) (insert (yy ^ 2) Rh))
  let f : Option α → PresentedGroup (kill '' Rh) := fun o => Option.elim o 1 (fun a => PresentedGroup.of a)
  have hfn : f none = 1 := rfl
  have hf_lift : ∀ w, FreeGroup.lift f w = mT (kill w) := by
    intro w
    have h : FreeGroup.lift f = mT.comp kill := by
      apply FreeGroup.ext_hom
      intro o
      cases o with
      | none => rw [FreeGroup.lift_apply_of, MonoidHom.comp_apply, kill_of_none, _root_.map_one, hfn]
      | some a => rw [FreeGroup.lift_apply_of, MonoidHom.comp_apply, kill_of_some]; rfl
    exact DFunLike.congr_fun h w
  have hf : ∀ r ∈ insert (yy (α := α)) (insert (yy ^ 2) Rh), FreeGroup.lift f r = 1 := by
    intro r hr
    rcases hr with rfl | rfl | hr
    · rw [lift_yy, hfn]
    · rw [_root_.map_pow, lift_yy, hfn, one_pow]
    · rw [hf_lift]; exact PresentedGroup.one_of_mem ⟨r, hr, rfl⟩
  let fwd := PresentedGroup.toGroup hf
  let g : α → PresentedGroup (insert (yy (α := α)) (insert (yy ^ 2) Rh)) := fun a => PresentedGroup.of (some a)
  have hy : mS yy = 1 := PresentedGroup.one_of_mem (Set.mem_insert _ _)
  have hkill : ∀ w, mS (emb (kill w)) = mS w := by
    intro w
    have h : (mS.comp emb).comp kill = mS := by
      apply FreeGroup.ext_hom
      intro o
      cases o with
      | none =>
        rw [MonoidHom.comp_apply, kill_of_none, _root_.map_one]
        exact hy.symm
      | some a =>
        rw [MonoidHom.comp_apply, kill_of_some, MonoidHom.comp_apply, emb, FreeGroup.map.of]
    exact DFunLike.congr_fun h w
  have hg_lift : ∀ w, FreeGroup.lift g w = mS (emb w) := lift_some_eq _
  have hg : ∀ r ∈ kill '' Rh, FreeGroup.lift g r = 1 := by
    rintro _ ⟨r, hr, rfl⟩
    rw [hg_lift, hkill]
    exact PresentedGroup.one_of_mem (Set.mem_insert_of_mem _ (Set.mem_insert_of_mem _ hr))
  let bwd := PresentedGroup.toGroup hg
  have h1 : bwd.comp fwd = MonoidHom.id _ := by
    apply PresentedGroup.ext
    intro o
    cases o with
    | none =>
      rw [MonoidHom.comp_apply, PresentedGroup.toGroup.of hf, hfn, _root_.map_one, MonoidHom.id_apply,
        of_none_eq]
      exact hy.symm
    | some a =>
      rw [MonoidHom.comp_apply, PresentedGroup.toGroup.of hf]
      exact PresentedGroup.toGroup.of hg
  have h2 : fwd.comp bwd = MonoidHom.id _ := by
    apply PresentedGroup.ext
    intro a
    rw [MonoidHom.comp_apply, PresentedGroup.toGroup.of hg]
    exact PresentedGroup.toGroup.of hf
  exact MonoidHom.toMulEquiv fwd bwd h1 h2

/-- **Unsquaring.**  Killing a cone element `s` whose relator is `s²`: `⟨X | s, s², R⟩ ≅ ⟨X | s, R⟩`. -/
noncomputable def unsquare (s : FreeGroup α) (R : Set (FreeGroup α)) :
    PresentedGroup (insert s (insert (s ^ 2) R)) ≃* PresentedGroup (insert s R) := by
  classical
  have h1 : ∀ r ∈ insert s (insert (s ^ 2) R),
      FreeGroup.lift (fun a => (PresentedGroup.of a : PresentedGroup (insert s R))) r = 1 := by
    intro r hr
    rw [lift_of_eq_mk]
    have hs : PresentedGroup.mk (insert s R) s = 1 := PresentedGroup.one_of_mem (Set.mem_insert _ _)
    rcases hr with rfl | rfl | hr
    · exact hs
    · rw [_root_.map_pow, hs, one_pow]
    · exact PresentedGroup.one_of_mem (Set.mem_insert_of_mem _ hr)
  have h2 : ∀ r ∈ insert s R,
      FreeGroup.lift (fun a => (PresentedGroup.of a : PresentedGroup (insert s (insert (s ^ 2) R)))) r = 1 := by
    intro r hr
    rw [lift_of_eq_mk]
    rcases hr with rfl | hr
    · exact PresentedGroup.one_of_mem (Set.mem_insert _ _)
    · exact PresentedGroup.one_of_mem (Set.mem_insert_of_mem _ (Set.mem_insert_of_mem _ hr))
  let fwd := PresentedGroup.toGroup h1
  let bwd := PresentedGroup.toGroup h2
  have c1 : bwd.comp fwd = MonoidHom.id _ := by
    apply PresentedGroup.ext; intro a
    rw [MonoidHom.comp_apply, PresentedGroup.toGroup.of h1]
    exact PresentedGroup.toGroup.of h2
  have c2 : fwd.comp bwd = MonoidHom.id _ := by
    apply PresentedGroup.ext; intro a
    rw [MonoidHom.comp_apply, PresentedGroup.toGroup.of h2]
    exact PresentedGroup.toGroup.of h1
  exact MonoidHom.toMulEquiv fwd bwd c1 c2

end killing

section profiles

variable {G : Type*} [Group G] (R S : Set (FreeGroup α))

lemma quot_rels : ∀ r ∈ R, FreeGroup.lift (fun a => (PresentedGroup.of a : PresentedGroup (R ∪ S))) r = 1 := by
  intro r hr
  rw [lift_of_eq_mk]
  exact PresentedGroup.one_of_mem (Or.inl hr)

/-- The quotient map `⟨X | R⟩ → ⟨X | R ∪ S⟩`. -/
def quot : PresentedGroup R →* PresentedGroup (R ∪ S) := PresentedGroup.toGroup (quot_rels R S)

lemma quot_of (a : α) : quot R S (PresentedGroup.of a) = PresentedGroup.of a :=
  PresentedGroup.toGroup.of (quot_rels R S)

lemma quot_mk (w : FreeGroup α) : quot R S (PresentedGroup.mk R w) = PresentedGroup.mk (R ∪ S) w := by
  rw [hom_mk]
  have : (fun a => quot R S (PresentedGroup.of a)) = fun a => (PresentedGroup.of a : PresentedGroup (R ∪ S)) := by
    funext a; exact PresentedGroup.toGroup.of (quot_rels R S)
  rw [this]
  exact lift_of_eq_mk _ w

lemma quot_surjective : Function.Surjective (quot R S) := by
  intro t
  obtain ⟨w, rfl⟩ := PresentedGroup.mk_surjective (R ∪ S) t
  exact ⟨PresentedGroup.mk R w, quot_mk R S w⟩

/-- **The identity (*) of the cone profiles.**  Homomorphisms `⟨X | R ∪ S⟩ → G` are exactly the homomorphisms
`⟨X | R⟩ → G` that kill every element of `S`. -/
noncomputable def homKillEquiv :
    (PresentedGroup (R ∪ S) →* G) ≃ {φ : PresentedGroup R →* G // ∀ s ∈ S, φ (PresentedGroup.mk R s) = 1} where
  toFun ψ := ⟨ψ.comp (quot R S), by
    intro s hs
    rw [MonoidHom.comp_apply, quot_mk, PresentedGroup.one_of_mem (Or.inr hs), _root_.map_one]⟩
  invFun φ := PresentedGroup.toGroup (f := fun a => φ.1 (PresentedGroup.of a)) (by
    intro r hr
    rw [← hom_mk]
    rcases hr with hr | hr
    · rw [PresentedGroup.one_of_mem hr, _root_.map_one]
    · exact φ.2 r hr)
  left_inv ψ := by
    apply PresentedGroup.ext; intro a
    dsimp only
    rw [PresentedGroup.toGroup.of, MonoidHom.comp_apply, quot_of]
  right_inv φ := by
    apply Subtype.ext
    apply PresentedGroup.ext; intro a
    dsimp only
    rw [MonoidHom.comp_apply, quot_of, PresentedGroup.toGroup.of]

/-- Epimorphisms correspond to epimorphisms under `homKillEquiv` (the quotient map is onto). -/
theorem homKillEquiv_surjective (ψ : PresentedGroup (R ∪ S) →* G) :
    Function.Surjective ((homKillEquiv R S ψ).1) ↔ Function.Surjective ψ := by
  constructor
  · intro h g
    obtain ⟨x, hx⟩ := h g
    exact ⟨quot R S x, hx⟩
  · intro h g
    obtain ⟨y, hy⟩ := h g
    obtain ⟨x, rfl⟩ := quot_surjective R S y
    exact ⟨x, hy⟩

end profiles

end ACResearch.Round57.StableCone

#print axioms ACResearch.Round57.StableCone.tietzeTwist
#print axioms ACResearch.Round57.StableCone.lowerPair
#print axioms ACResearch.Round57.StableCone.killBigon
#print axioms ACResearch.Round57.StableCone.unsquare
#print axioms ACResearch.Round57.StableCone.homKillEquiv
#print axioms ACResearch.Round57.StableCone.homKillEquiv_surjective
