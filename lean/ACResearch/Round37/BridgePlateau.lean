import ACResearch.Round35.ClosurePeak
import Mathlib.Algebra.Group.Subgroup.Basic

/-!
# Round 37, track `bridge`: peak reduction with plateaus, and Theorem R in abstract form

`research/round-37-bridge.md` §2.  Round 35 (`ACResearch.Round35.ClosurePeak`) proved abstract peak reduction for a
*strict* local hypothesis `PeakReduction adj c c₀`: every vertex `x` above `c₀` lying between a strictly lower neighbour
`y₁` and a neighbour `y₂` with `c y₂ ≤ c x` can be bypassed below `c x`.  Round 36 (`research/round-36-peak.md` §4.6)
showed that this strict form fails on the incidence graph Γ⁺ of the frozen-family graph wherever *ties* occur (a family
entered and left through two of its λ-minimal states; a state that is λ-minimal in one of its families).

Here the hypothesis is weakened to a *plateau* form, as in Whitehead's treatment of level sets:

* `PlateauReduction adj c c₀`: whenever two vertices `y₁`, `y₂` of complexity `< M` (with `M > c₀`) are joined through
  a nonempty *plateau* `x₁ … x₂` all of whose vertices have complexity exactly `M`, they are joined by a path all of
  whose vertices have complexity `< M`.

Results (no `sorry`, no `native_decide`):

* `plateauReduction_of_peakReduction`: the strict Round 35 hypothesis implies the plateau hypothesis.  So the plateau
  form is a genuine weakening (it is what fails least).
* `peak_reduction_plateau`: under `PlateauReduction adj c c₀`, two vertices of complexity `≤ c₀` joined by a path are
  joined by a path inside `c ≤ c₀` (same conclusion as `ACResearch.Round35.ClosurePeak.peak_reduction`).
* `label_eq_of_plateauReduction`: a labelling constant along the edges of the region `c ≤ c₀` is constant on every path
  between two low vertices.
* `theoremR_plateau`: **Theorem R in abstract form.**  Let a group `G` act on the vertex type, let `adj` be any relation,
  `c` a `G`-invariant complexity, `μ : G →* H`, `D ≤ H`, and `Φ : V → H` a frame labelling with
  (i) `Φ v₀ ∈ D`, (ii) `Φ u * (Φ v)⁻¹ ∈ D` along every edge of the low region `c ≤ c₀` (what an exhaustive consistent
  closure checks), (iii) `Φ (g • v) * μ g * (Φ v)⁻¹ ∈ D` (equivariance mod `D`, which contains the vertex
  conditions).  If `PlateauReduction adj c c₀` holds and `c v₀ ≤ c₀`, then every `g` with a path from `v₀` to `g • v₀`
  has `μ g ∈ D`.  In the application `V` is Γ⁺ (or Γ), `G = Aut F₂`, `μ` the abelianisation matrix, `D` the order-12
  group, and the conclusion is `Ŝ(U) ⊆ D`.
-/

namespace ACResearch.Round37.BridgePlateau

open Relation ACResearch.Round35.ClosurePeak

variable {V : Type*} (adj : V → V → Prop) (c : V → ℕ)

/-- Edges of `adj` both of whose endpoints have complexity exactly `M` (a plateau at level `M`). -/
def adjAt (M : ℕ) (u v : V) : Prop := adj u v ∧ c u = M ∧ c v = M

/-- Plateau-tolerant local peak reduction above level `c₀`. -/
def PlateauReduction (c₀ : ℕ) : Prop :=
  ∀ (M : ℕ) (y₁ x₁ x₂ y₂ : V), c₀ < M → c y₁ < M → c y₂ < M → c x₁ = M →
    adj y₁ x₁ → ReflTransGen (adjAt adj c M) x₁ x₂ → adj x₂ y₂ →
    ReflTransGen (adjBelow adj c M) y₁ y₂

variable {adj c}

/-- Walking along a plateau with the strict hypothesis: a lower neighbour of the first plateau vertex can be moved,
below the plateau level, to a lower neighbour of any later plateau vertex. -/
lemma walk_plateau {c₀ M : ℕ} (hPR : PeakReduction adj c c₀) (hM : c₀ < M) {x₁ x₂ : V}
    (hp : ReflTransGen (adjAt adj c M) x₁ x₂) (hx₁ : c x₁ = M) {y₁ : V} (hy₁ : c y₁ < M) (h1 : adj y₁ x₁) :
    ∃ z, ReflTransGen (adjBelow adj c M) y₁ z ∧ c z < M ∧ adj z x₂ := by
  induction hp with
  | refl => exact ⟨y₁, ReflTransGen.refl, hy₁, h1⟩
  | @tail u u' _ e ih =>
    obtain ⟨z, hyz, hz, hzu⟩ := ih
    obtain ⟨he, hu, hu'⟩ := e
    obtain ⟨z', hzz', hz', hz'u'⟩ := hPR u z u' (by omega) (by omega) (by omega) hzu he
    rw [hu] at hzz' hz'
    rcases hz'u' with rfl | hadj
    · exfalso; omega
    · exact ⟨z', hyz.trans hzz', hz', hadj⟩

/-- **The strict Round 35 hypothesis implies the plateau hypothesis.** -/
theorem plateauReduction_of_peakReduction {c₀ : ℕ} (hPR : PeakReduction adj c c₀) :
    PlateauReduction adj c c₀ := by
  intro M y₁ x₁ x₂ y₂ hM hy₁ hy₂ hx₁ h1 hp h2
  obtain ⟨z, hyz, hz, hzx₂⟩ := walk_plateau hPR hM hp hx₁ hy₁ h1
  have hx₂ : c x₂ = M := by
    rcases hp.cases_tail with h | ⟨b, _, e⟩
    · rw [h]; exact hx₁
    · exact e.2.2
  obtain ⟨w, hzw, hw, hwy⟩ := hPR x₂ z y₂ (by omega) (by omega) (by omega) hzx₂ h2
  rw [hx₂] at hzw hw
  rcases hwy with rfl | hadj
  · exact hyz.trans hzw
  · exact (hyz.trans hzw).tail ⟨hadj, hw, hy₂⟩

/-- One level down, plateau version.  A path inside `c ≤ n + 1` starting at a vertex of complexity `≤ n` either ends
at a vertex of complexity `≤ n`, and then it can be pushed into `c ≤ n`, or it ends on a plateau at level `n + 1`
entered from a low vertex `y` reachable inside `c ≤ n`. -/
lemma step_down_plateau {c₀ : ℕ} (hPR : PlateauReduction adj c c₀) {n : ℕ} (hn : c₀ ≤ n) {a b : V}
    (ha : c a ≤ n) (h : ReflTransGen (adjBelow adj c (n + 2)) a b) :
    (c b ≤ n → ReflTransGen (adjBelow adj c (n + 1)) a b) ∧
    (c b = n + 1 → ∃ y x, c y ≤ n ∧ ReflTransGen (adjBelow adj c (n + 1)) a y ∧ adj y x ∧ c x = n + 1 ∧
      ReflTransGen (adjAt adj c (n + 1)) x b) := by
  induction h with
  | refl =>
    refine ⟨fun _ => ReflTransGen.refl, fun hb => ?_⟩
    exfalso; omega
  | @tail b b' _ e ih =>
    obtain ⟨hadj, hb2, hb'2⟩ := e
    by_cases hbn : c b ≤ n
    · have hab := ih.1 hbn
      refine ⟨fun hb' => hab.tail ⟨hadj, by omega, by omega⟩, fun hb' => ?_⟩
      exact ⟨b, b', hbn, hab, hadj, hb', ReflTransGen.refl⟩
    · have hb1 : c b = n + 1 := by omega
      obtain ⟨y, x, hy, hay, hyx, hx, hxb⟩ := ih.2 hb1
      refine ⟨fun hb' => ?_, fun hb' => ?_⟩
      · have hyb' := hPR (n + 1) y x b b' (by omega) (by omega) (by omega) hx hyx hxb hadj
        exact hay.trans hyb'
      · exact ⟨y, x, hy, hay, hyx, hx, hxb.tail ⟨hadj, hb1, hb'⟩⟩

/-- Pushing a path down `k` levels, to the region `c ≤ c₀` (plateau version). -/
lemma descend_plateau {c₀ : ℕ} (hPR : PlateauReduction adj c c₀) {a b : V} (ha : c a ≤ c₀) (hb : c b ≤ c₀) :
    ∀ k, ReflTransGen (adjBelow adj c (c₀ + 1 + k)) a b → ReflTransGen (adjBelow adj c (c₀ + 1)) a b := by
  intro k
  induction k with
  | zero => intro h; simpa using h
  | succ k ih =>
    intro h
    have h' : ReflTransGen (adjBelow adj c ((c₀ + k) + 2)) a b := by
      have : c₀ + 1 + (k + 1) = (c₀ + k) + 2 := by omega
      rw [this] at h; exact h
    have := (step_down_plateau hPR (n := c₀ + k) (by omega) (by omega) h').1 (by omega)
    apply ih
    have e : c₀ + k + 1 = c₀ + 1 + k := by omega
    rw [e] at this; exact this

/-- **Abstract peak reduction with plateaus.**  Under `PlateauReduction adj c c₀`, two vertices of complexity `≤ c₀`
that are joined by a path are joined by a path all of whose vertices have complexity `≤ c₀`. -/
theorem peak_reduction_plateau {c₀ : ℕ} (hPR : PlateauReduction adj c c₀) {a b : V} (ha : c a ≤ c₀)
    (hb : c b ≤ c₀) (h : ReflTransGen adj a b) : ReflTransGen (adjBelow adj c (c₀ + 1)) a b := by
  obtain ⟨m, hm⟩ := exists_level (c := c) h
  exact descend_plateau hPR ha hb m (reflTransGen_adjBelow_mono (by omega) hm)

/-- **Form used in Theorem R.**  A labelling constant along the edges of the region `c ≤ c₀` is constant on every path
between two low vertices, under plateau-tolerant peak reduction. -/
theorem label_eq_of_plateauReduction {Λ : Type*} {c₀ : ℕ} (hPR : PlateauReduction adj c c₀) (Φ : V → Λ)
    (hΦ : ∀ u v, adj u v → c u ≤ c₀ → c v ≤ c₀ → Φ u = Φ v) {a b : V} (ha : c a ≤ c₀) (hb : c b ≤ c₀)
    (h : ReflTransGen adj a b) : Φ a = Φ b := by
  have hl := peak_reduction_plateau hPR ha hb h
  clear h hb
  induction hl with
  | refl => rfl
  | @tail u v _ e ih => exact ih.trans (hΦ u v e.1 (by have := e.2.1; omega) (by have := e.2.2; omega))

/-- Coset version of `label_eq_of_plateauReduction`: if `Φ u * (Φ v)⁻¹ ∈ D` along the low edges, then the same holds
for any two low vertices joined by a path. -/
theorem coset_eq_of_plateauReduction {H : Type*} [Group H] (D : Subgroup H) {c₀ : ℕ}
    (hPR : PlateauReduction adj c c₀) (Φ : V → H)
    (hΦ : ∀ u v, adj u v → c u ≤ c₀ → c v ≤ c₀ → Φ u * (Φ v)⁻¹ ∈ D) {a b : V} (ha : c a ≤ c₀) (hb : c b ≤ c₀)
    (h : ReflTransGen adj a b) : Φ a * (Φ b)⁻¹ ∈ D := by
  have hl := peak_reduction_plateau hPR ha hb h
  clear h hb
  induction hl with
  | refl => simp [D.one_mem]
  | @tail u v _ e ih =>
    have h2 := hΦ u v e.1 (by have := e.2.1; omega) (by have := e.2.2; omega)
    have := D.mul_mem ih h2
    simpa [mul_assoc] using this

/-- **Theorem R, abstract form (plateau version).**  `G` acts on the vertices; the complexity is `G`-invariant;
`Φ` is a frame labelling (values in `H`, read modulo left multiplication by `D`) which is normalised at `v₀`,
consistent along the low edges, and equivariant modulo `D`.  Then every `g ∈ G` that moves `v₀` inside its path
component satisfies `μ g ∈ D`. -/
theorem theoremR_plateau {G H : Type*} [Group G] [Group H] [MulAction G V] (μ : G →* H) (D : Subgroup H)
    {c₀ : ℕ} (hPR : PlateauReduction adj c c₀) (hc : ∀ (g : G) v, c (g • v) = c v)
    (Φ : V → H) (v₀ : V) (hv₀ : c v₀ ≤ c₀) (h0 : Φ v₀ ∈ D)
    (hΦ : ∀ u v, adj u v → c u ≤ c₀ → c v ≤ c₀ → Φ u * (Φ v)⁻¹ ∈ D)
    (heq : ∀ (g : G) v, Φ (g • v) * μ g * (Φ v)⁻¹ ∈ D)
    (g : G) (hpath : ReflTransGen adj v₀ (g • v₀)) : μ g ∈ D := by
  have h1 : Φ v₀ * (Φ (g • v₀))⁻¹ ∈ D :=
    coset_eq_of_plateauReduction D hPR Φ hΦ hv₀ (by rw [hc]; exact hv₀) hpath
  have h2 := heq g v₀
  have h3 : Φ v₀ * μ g * (Φ v₀)⁻¹ ∈ D := by
    have := D.mul_mem h1 h2
    simpa [mul_assoc] using this
  have h4 : (Φ v₀)⁻¹ * (Φ v₀ * μ g * (Φ v₀)⁻¹) * Φ v₀ ∈ D :=
    D.mul_mem (D.mul_mem (D.inv_mem h0) h3) h0
  simpa [mul_assoc] using h4

/-- Strict peak reduction is a special case: Round 35's Theorem R follows from the plateau version. -/
theorem theoremR_strict {G H : Type*} [Group G] [Group H] [MulAction G V] (μ : G →* H) (D : Subgroup H)
    {c₀ : ℕ} (hPR : PeakReduction adj c c₀) (hc : ∀ (g : G) v, c (g • v) = c v)
    (Φ : V → H) (v₀ : V) (hv₀ : c v₀ ≤ c₀) (h0 : Φ v₀ ∈ D)
    (hΦ : ∀ u v, adj u v → c u ≤ c₀ → c v ≤ c₀ → Φ u * (Φ v)⁻¹ ∈ D)
    (heq : ∀ (g : G) v, Φ (g • v) * μ g * (Φ v)⁻¹ ∈ D)
    (g : G) (hpath : ReflTransGen adj v₀ (g • v₀)) : μ g ∈ D :=
  theoremR_plateau μ D (plateauReduction_of_peakReduction hPR) hc Φ v₀ hv₀ h0 hΦ heq g hpath

end ACResearch.Round37.BridgePlateau

#print axioms ACResearch.Round37.BridgePlateau.plateauReduction_of_peakReduction
#print axioms ACResearch.Round37.BridgePlateau.peak_reduction_plateau
#print axioms ACResearch.Round37.BridgePlateau.label_eq_of_plateauReduction
#print axioms ACResearch.Round37.BridgePlateau.coset_eq_of_plateauReduction
#print axioms ACResearch.Round37.BridgePlateau.theoremR_plateau
#print axioms ACResearch.Round37.BridgePlateau.theoremR_strict
