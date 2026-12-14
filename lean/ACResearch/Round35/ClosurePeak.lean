import Mathlib.Logic.Relation
import Mathlib.Order.Basic
import Mathlib.Tactic.Linarith

/-!
# Round 35, track `closure`: abstract peak reduction (combinatorial core of Theorem R)

`research/round-35-closure.md` §6.2. Let `adj` be the incidence relation of the frozen-family graph Γ: families and states
are both vertices, and a family is adjacent to each of its states. Let `c` be a complexity with values in ℕ. The *local peak
reduction* property `PeakReduction adj c c₀` says: whenever a vertex `x` of complexity `> c₀` sits between a strictly
lower neighbour `y₁` and a neighbour `y₂` of complexity `≤ c x`, one can go from `y₁` to `y₂` using only vertices of complexity
`< c x`, except possibly `y₂` itself.

`peak_reduction` proves that, under this hypothesis, any two vertices of complexity `≤ c₀` that are joined by a path at all
are joined by a path inside the region `c ≤ c₀`. `label_eq_of_peakReduction` is the form used in Theorem R. A labelling
(frames mod D) that is constant along edges of the low region, which is what a consistent closure of the region checks, is
then constant on every path between low vertices.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round35.ClosurePeak

open Relation

variable {V : Type*} (adj : V → V → Prop) (c : V → ℕ)

/-- Edges of `adj` both of whose endpoints have complexity `< k`. -/
def adjBelow (k : ℕ) (u v : V) : Prop := adj u v ∧ c u < k ∧ c v < k

/-- Local peak reduction above level `c₀`. -/
def PeakReduction (c₀ : ℕ) : Prop :=
  ∀ x y₁ y₂ : V, c₀ < c x → c y₁ < c x → c y₂ ≤ c x → adj y₁ x → adj x y₂ →
    ∃ z, ReflTransGen (adjBelow adj c (c x)) y₁ z ∧ c z < c x ∧ (z = y₂ ∨ adj z y₂)

variable {adj c}

lemma adjBelow_mono {k k' : ℕ} (hk : k ≤ k') {u v : V} (h : adjBelow adj c k u v) :
    adjBelow adj c k' u v :=
  ⟨h.1, lt_of_lt_of_le h.2.1 hk, lt_of_lt_of_le h.2.2 hk⟩

lemma reflTransGen_adjBelow_mono {k k' : ℕ} (hk : k ≤ k') {a b : V}
    (h : ReflTransGen (adjBelow adj c k) a b) : ReflTransGen (adjBelow adj c k') a b := by
  induction h with
  | refl => exact ReflTransGen.refl
  | tail _ e ih => exact ih.tail (adjBelow_mono hk e)

/-- One level down: a path inside `c ≤ n + 1` that starts at a vertex of complexity `≤ n` can be pushed into `c ≤ n`.
If its end has complexity `n + 1`, it can be pushed up to a low neighbour of the end. -/
lemma step_down {c₀ : ℕ} (hPR : PeakReduction adj c c₀) {n : ℕ} (hn : c₀ ≤ n) {a b : V} (ha : c a ≤ n)
    (h : ReflTransGen (adjBelow adj c (n + 2)) a b) :
    (c b ≤ n → ReflTransGen (adjBelow adj c (n + 1)) a b) ∧
    (c b = n + 1 → ∃ y, c y ≤ n ∧ ReflTransGen (adjBelow adj c (n + 1)) a y ∧ adj y b) := by
  induction h with
  | refl =>
    refine ⟨fun _ => ReflTransGen.refl, fun hb => ?_⟩
    exfalso; omega
  | @tail b b' _ e ih =>
    obtain ⟨hadj, hb2, hb'2⟩ := e
    by_cases hbn : c b ≤ n
    · have hab := ih.1 hbn
      refine ⟨fun hb' => hab.tail ⟨hadj, by omega, by omega⟩, fun _ => ⟨b, hbn, hab, hadj⟩⟩
    · have hb1 : c b = n + 1 := by omega
      obtain ⟨y, hy, hay, hyb⟩ := ih.2 hb1
      obtain ⟨z, hyz, hz, hzb'⟩ :=
        hPR b y b' (by omega) (by omega) (by omega) hyb hadj
      rw [hb1] at hyz hz
      have haz : ReflTransGen (adjBelow adj c (n + 1)) a z := hay.trans hyz
      refine ⟨fun hb' => ?_, fun hb' => ?_⟩
      · rcases hzb' with rfl | hzb
        · exact haz
        · exact haz.tail ⟨hzb, hz, by omega⟩
      · rcases hzb' with rfl | hzb
        · exfalso; omega
        · exact ⟨z, by omega, haz, hzb⟩

/-- Every path lies in some bounded region. -/
lemma exists_level {a b : V} (h : ReflTransGen adj a b) :
    ∃ m, ReflTransGen (adjBelow adj c m) a b := by
  induction h with
  | refl => exact ⟨0, ReflTransGen.refl⟩
  | @tail b b' _ e ih =>
    obtain ⟨m, hm⟩ := ih
    refine ⟨max m (max (c b + 1) (c b' + 1)), ?_⟩
    exact (reflTransGen_adjBelow_mono (le_max_left _ _) hm).tail
      ⟨e, by omega, by omega⟩

/-- Pushing a path down `k` levels, to the region `c ≤ c₀`. -/
lemma descend {c₀ : ℕ} (hPR : PeakReduction adj c c₀) {a b : V} (ha : c a ≤ c₀) (hb : c b ≤ c₀) :
    ∀ k, ReflTransGen (adjBelow adj c (c₀ + 1 + k)) a b → ReflTransGen (adjBelow adj c (c₀ + 1)) a b := by
  intro k
  induction k with
  | zero => intro h; simpa using h
  | succ k ih =>
    intro h
    have h' : ReflTransGen (adjBelow adj c ((c₀ + k) + 2)) a b := by
      have : c₀ + 1 + (k + 1) = (c₀ + k) + 2 := by omega
      rw [this] at h; exact h
    have := (step_down hPR (n := c₀ + k) (by omega) (by omega) h').1 (by omega)
    apply ih
    have e : c₀ + k + 1 = c₀ + 1 + k := by omega
    rw [e] at this; exact this

/-- **Abstract peak reduction.** Under local peak reduction above `c₀`, two vertices of complexity `≤ c₀` that are joined by
a path are joined by a path all of whose vertices have complexity `≤ c₀`. -/
theorem peak_reduction {c₀ : ℕ} (hPR : PeakReduction adj c c₀) {a b : V} (ha : c a ≤ c₀) (hb : c b ≤ c₀)
    (h : ReflTransGen adj a b) : ReflTransGen (adjBelow adj c (c₀ + 1)) a b := by
  obtain ⟨m, hm⟩ := exists_level (c := c) h
  exact descend hPR ha hb m (reflTransGen_adjBelow_mono (by omega) hm)

/-- **Form used in Theorem R.** Let `Φ` be a labelling (in the application, frames modulo D) that is constant along the
edges of the region `c ≤ c₀`, which is what a consistent exhaustive closure of that region verifies. Under local peak
reduction, `Φ` takes equal values at any two low vertices joined by a path in the whole graph. -/
theorem label_eq_of_peakReduction {Λ : Type*} {c₀ : ℕ} (hPR : PeakReduction adj c c₀) (Φ : V → Λ)
    (hΦ : ∀ u v, adj u v → c u ≤ c₀ → c v ≤ c₀ → Φ u = Φ v) {a b : V} (ha : c a ≤ c₀) (hb : c b ≤ c₀)
    (h : ReflTransGen adj a b) : Φ a = Φ b := by
  have hl := peak_reduction hPR ha hb h
  clear h hb
  induction hl with
  | refl => rfl
  | @tail u v _ e ih => exact ih.trans (hΦ u v e.1 (by have := e.2.1; omega) (by have := e.2.2; omega))

end ACResearch.Round35.ClosurePeak

#print axioms ACResearch.Round35.ClosurePeak.peak_reduction
#print axioms ACResearch.Round35.ClosurePeak.label_eq_of_peakReduction
