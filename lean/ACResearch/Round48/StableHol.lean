/-
Round 48, `stable` track (research/round-48-stable.md, section 4): Lemma 4.1 of Round 47 (label holonomy around a
cell) and the labelling step of Theorem C, as finite combinatorics.

A cell walk of length n visits corners k = 0, …, n of vertices of P.  At corner k it enters through end `s k` and
leaves through end `t k` (s k ≠ t k).  The label map `π k` of the edge used at step k sends the leaving end to the
next entering end, `π k (t k) = s (k+1)`, and the entering end to the next leaving end, `π k (s k) = t (k+1)` (this
is how the boundary walk of a cell is traced: the sheet of the corner {s, t} continues to the corner
{π s, π t}).  The walk closes: `s n = s 0`, `t n = t 0`.  The holonomy is `hol n = π (n-1) * ⋯ * π 0`.

* `hol_s_t`: after k steps, s 0 ↦ s k, t 0 ↦ t k if k is even, and s 0 ↦ t k, t 0 ↦ s k if k is odd.
* `lemma41_corner`: around a closed walk of length n, hol swaps the corner pair {s 0, t 0} iff n is odd.
* `lemma41_side`: hol maps the complementary pair {c, d} (the dual tetrahedron edge) to itself.
* `lemma41`: hol = (s t)^(n mod 2) * (c d)^b with b = 0 if hol fixes c and b = 1 otherwise
  (Round 47 Lemma 4.1: hol(∂f) = (in out)^{|f|} (c d)^{tw(f)}; b = 1 is the definition of a twisted cell).
* `lemma41_trivial_iff`: for an untwisted cell (hol fixes c), hol = 1 iff n is even; this is the descent condition
  of Theorem C.
* `label_of_loops` (labelling step of Theorem C): on a graph whose vertices are all reachable from v₀, if the
  transport of i₀ along every closed walk at v₀ returns i₀, then ℓ(v) := transport of i₀ along any walk to v is
  well defined and transport-consistent; with `ACResearch.Round47.StableC.not_connected_of_transport` this
  finishes Theorem C.

No `sorry`, no `native_decide`.
-/
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.Logic.Equiv.Fin.Basic
import Mathlib.Data.Fin.Basic
import Mathlib.Logic.Relation
import Mathlib.Tactic

namespace ACResearch.Round48.StableHol

open Equiv

/-- The holonomy after k steps: `hol π k = π (k-1) * ⋯ * π 0` (composition, `π 0` applied first). -/
def hol (π : ℕ → Perm (Fin 4)) : ℕ → Perm (Fin 4)
  | 0 => 1
  | k + 1 => π k * hol π k

theorem hol_succ_apply (π : ℕ → Perm (Fin 4)) (k : ℕ) (x : Fin 4) :
    hol π (k + 1) x = π k (hol π k x) := rfl

/-- After k steps the entering and leaving ends are carried along, exchanged at every step. -/
theorem hol_s_t (π : ℕ → Perm (Fin 4)) (s t : ℕ → Fin 4)
    (hstep : ∀ k, π k (t k) = s (k + 1) ∧ π k (s k) = t (k + 1)) :
    ∀ k, (Even k → hol π k (s 0) = s k ∧ hol π k (t 0) = t k) ∧
         (Odd k → hol π k (s 0) = t k ∧ hol π k (t 0) = s k) := by
  intro k
  induction k with
  | zero =>
    refine ⟨fun _ => ⟨rfl, rfl⟩, fun h => ?_⟩
    exact absurd h (by decide)
  | succ k ih =>
    obtain ⟨ihe, iho⟩ := ih
    obtain ⟨h1, h2⟩ := hstep k
    refine ⟨fun he => ?_, fun ho => ?_⟩
    · have hk : Odd k := by
        rcases Nat.even_or_odd k with h | h
        · exact absurd he (by rw [Nat.even_add_one]; exact not_not.mpr h)
        · exact h
      obtain ⟨a, b⟩ := iho hk
      rw [hol_succ_apply, hol_succ_apply, a, b]
      exact ⟨h1, h2⟩
    · have hk : Even k := by
        rcases Nat.even_or_odd k with h | h
        · exact h
        · exact absurd ho (by rw [Nat.odd_add_one]; exact not_not.mpr h)
      obtain ⟨a, b⟩ := ihe hk
      rw [hol_succ_apply, hol_succ_apply, a, b]
      exact ⟨h2, h1⟩

/-- Lemma 4.1, corner part: around a closed walk of length n the corner pair is fixed (n even) or swapped (n odd). -/
theorem lemma41_corner (π : ℕ → Perm (Fin 4)) (s t : ℕ → Fin 4)
    (hstep : ∀ k, π k (t k) = s (k + 1) ∧ π k (s k) = t (k + 1)) (n : ℕ)
    (hcs : s n = s 0) (hct : t n = t 0) :
    (Even n → hol π n (s 0) = s 0 ∧ hol π n (t 0) = t 0) ∧
    (Odd n → hol π n (s 0) = t 0 ∧ hol π n (t 0) = s 0) := by
  obtain ⟨he, ho⟩ := hol_s_t π s t hstep n
  refine ⟨fun h => ?_, fun h => ?_⟩
  · obtain ⟨a, b⟩ := he h
    exact ⟨a.trans hcs, b.trans hct⟩
  · obtain ⟨a, b⟩ := ho h
    exact ⟨a.trans hct, b.trans hcs⟩

/-- A permutation of Fin 4 that maps the pair {s, t} to itself maps the complementary pair {c, d} to itself. -/
theorem pair_complement (σ : Perm (Fin 4)) (s t c d : Fin 4)
    (hall : ∀ x : Fin 4, x = s ∨ x = t ∨ x = c ∨ x = d)
    (hsc : s ≠ c) (hsd : s ≠ d) (htc : t ≠ c) (htd : t ≠ d) (hcd : c ≠ d)
    (hst : (σ s = s ∧ σ t = t) ∨ (σ s = t ∧ σ t = s)) :
    (σ c = c ∧ σ d = d) ∨ (σ c = d ∧ σ d = c) := by
  have hc1 : σ c ≠ σ s := fun h => hsc (σ.injective h).symm
  have hc2 : σ c ≠ σ t := fun h => htc (σ.injective h).symm
  have hd1 : σ d ≠ σ s := fun h => hsd (σ.injective h).symm
  have hd2 : σ d ≠ σ t := fun h => htd (σ.injective h).symm
  have hcd' : σ c ≠ σ d := fun h => hcd (σ.injective h)
  have hcS : σ c ≠ s ∧ σ c ≠ t := by
    rcases hst with ⟨a, b⟩ | ⟨a, b⟩
    · exact ⟨fun h => hc1 (h.trans a.symm), fun h => hc2 (h.trans b.symm)⟩
    · exact ⟨fun h => hc2 (h.trans b.symm), fun h => hc1 (h.trans a.symm)⟩
  have hdS : σ d ≠ s ∧ σ d ≠ t := by
    rcases hst with ⟨a, b⟩ | ⟨a, b⟩
    · exact ⟨fun h => hd1 (h.trans a.symm), fun h => hd2 (h.trans b.symm)⟩
    · exact ⟨fun h => hd2 (h.trans b.symm), fun h => hd1 (h.trans a.symm)⟩
  rcases hall (σ c) with h | h | h | h
  · exact absurd h hcS.1
  · exact absurd h hcS.2
  · left
    refine ⟨h, ?_⟩
    rcases hall (σ d) with h' | h' | h' | h'
    · exact absurd h' hdS.1
    · exact absurd h' hdS.2
    · exact absurd (h.trans h'.symm) hcd'
    · exact h'
  · right
    refine ⟨h, ?_⟩
    rcases hall (σ d) with h' | h' | h' | h'
    · exact absurd h' hdS.1
    · exact absurd h' hdS.2
    · exact h'
    · exact absurd (h.trans h'.symm) hcd'

/-- Lemma 4.1, side part: the holonomy maps the dual tetrahedron edge {c, d} to itself. -/
theorem lemma41_side (π : ℕ → Perm (Fin 4)) (s t : ℕ → Fin 4)
    (hstep : ∀ k, π k (t k) = s (k + 1) ∧ π k (s k) = t (k + 1)) (n : ℕ)
    (hcs : s n = s 0) (hct : t n = t 0) (c d : Fin 4)
    (hall : ∀ x : Fin 4, x = s 0 ∨ x = t 0 ∨ x = c ∨ x = d)
    (hsc : s 0 ≠ c) (hsd : s 0 ≠ d) (htc : t 0 ≠ c) (htd : t 0 ≠ d) (hcd : c ≠ d) :
    (hol π n c = c ∧ hol π n d = d) ∨ (hol π n c = d ∧ hol π n d = c) := by
  apply pair_complement _ (s 0) (t 0) c d hall hsc hsd htc htd hcd
  obtain ⟨he, ho⟩ := lemma41_corner π s t hstep n hcs hct
  rcases Nat.even_or_odd n with h | h
  · exact Or.inl (he h)
  · exact Or.inr (ho h)

/-- Lemma 4.1 (Round 47): hol(∂f) = (s t)^(n mod 2) * (c d)^b, b = [hol moves c] (b = 1 iff the cell is twisted). -/
theorem lemma41 (π : ℕ → Perm (Fin 4)) (s t : ℕ → Fin 4)
    (hstep : ∀ k, π k (t k) = s (k + 1) ∧ π k (s k) = t (k + 1)) (n : ℕ)
    (hcs : s n = s 0) (hct : t n = t 0) (c d : Fin 4)
    (hall : ∀ x : Fin 4, x = s 0 ∨ x = t 0 ∨ x = c ∨ x = d)
    (hst : s 0 ≠ t 0) (hsc : s 0 ≠ c) (hsd : s 0 ≠ d) (htc : t 0 ≠ c) (htd : t 0 ≠ d) (hcd : c ≠ d) :
    hol π n = swap (s 0) (t 0) ^ (n % 2) * swap c d ^ (if hol π n c = c then 0 else 1) := by
  obtain ⟨he, ho⟩ := lemma41_corner π s t hstep n hcs hct
  have hside := lemma41_side π s t hstep n hcs hct c d hall hsc hsd htc htd hcd
  refine Equiv.ext (fun x => ?_)
  -- evaluate the right-hand side on the four points
  have key : ∀ y : Fin 4, y = s 0 ∨ y = t 0 ∨ y = c ∨ y = d := hall
  rcases Nat.even_or_odd n with hn | hn
  · have hn2 : n % 2 = 0 := Nat.even_iff.mp hn
    obtain ⟨a, b⟩ := he hn
    rw [hn2, pow_zero, one_mul]
    rcases hside with ⟨c1, d1⟩ | ⟨c1, d1⟩
    · rw [if_pos c1, pow_zero]
      rcases key x with rfl | rfl | rfl | rfl
      · simpa using a
      · simpa using b
      · simpa using c1
      · simpa using d1
    · have hc : ¬ hol π n c = c := by rw [c1]; exact fun h => hcd h.symm
      rw [if_neg hc, pow_one]
      rcases key x with rfl | rfl | rfl | rfl
      · rw [swap_apply_of_ne_of_ne hsc hsd]; simpa using a
      · rw [swap_apply_of_ne_of_ne htc htd]; simpa using b
      · rw [swap_apply_left]; simpa using c1
      · rw [swap_apply_right]; simpa using d1
  · have hn2 : n % 2 = 1 := Nat.odd_iff.mp hn
    obtain ⟨a, b⟩ := ho hn
    rw [hn2, pow_one]
    rcases hside with ⟨c1, d1⟩ | ⟨c1, d1⟩
    · rw [if_pos c1, pow_zero, mul_one]
      rcases key x with rfl | rfl | rfl | rfl
      · rw [swap_apply_left]; exact a
      · rw [swap_apply_right]; exact b
      · rw [swap_apply_of_ne_of_ne (Ne.symm hsc) (Ne.symm htc)]; exact c1
      · rw [swap_apply_of_ne_of_ne (Ne.symm hsd) (Ne.symm htd)]; exact d1
    · have hc : ¬ hol π n c = c := by rw [c1]; exact fun h => hcd h.symm
      rw [if_neg hc, pow_one, Perm.mul_apply]
      rcases key x with rfl | rfl | rfl | rfl
      · rw [swap_apply_of_ne_of_ne hsc hsd, swap_apply_left]; exact a
      · rw [swap_apply_of_ne_of_ne htc htd, swap_apply_right]; exact b
      · rw [swap_apply_left, swap_apply_of_ne_of_ne (Ne.symm hsd) (Ne.symm htd)]; exact c1
      · rw [swap_apply_right, swap_apply_of_ne_of_ne (Ne.symm hsc) (Ne.symm htc)]; exact d1

/-- The descent condition of Theorem C: for an untwisted cell (hol fixes c), hol(∂f) = 1 iff |f| is even. -/
theorem lemma41_trivial_iff (π : ℕ → Perm (Fin 4)) (s t : ℕ → Fin 4)
    (hstep : ∀ k, π k (t k) = s (k + 1) ∧ π k (s k) = t (k + 1)) (n : ℕ)
    (hcs : s n = s 0) (hct : t n = t 0) (c d : Fin 4)
    (hall : ∀ x : Fin 4, x = s 0 ∨ x = t 0 ∨ x = c ∨ x = d)
    (hst : s 0 ≠ t 0) (hsc : s 0 ≠ c) (hsd : s 0 ≠ d) (htc : t 0 ≠ c) (htd : t 0 ≠ d) (hcd : c ≠ d)
    (hu : hol π n c = c) :
    hol π n = 1 ↔ Even n := by
  rw [lemma41 π s t hstep n hcs hct c d hall hst hsc hsd htc htd hcd, if_pos hu, pow_zero, mul_one]
  constructor
  · intro h
    rcases Nat.even_or_odd n with hn | hn
    · exact hn
    · exfalso
      rw [Nat.odd_iff.mp hn, pow_one] at h
      have := congrArg (fun σ : Perm (Fin 4) => σ (s 0)) h
      simp only [swap_apply_left, Perm.one_apply] at this
      exact hst this.symm
  · intro hn
    rw [Nat.even_iff.mp hn, pow_zero]

/-- Two commuting involutions have an involution as product. -/
theorem mul_sq_one_of_comm {G : Type*} [Monoid G] (a b : G) (ha : a * a = 1) (hb : b * b = 1)
    (hab : Commute a b) : a * b * (a * b) = 1 := by
  rw [hab.symm.mul_mul_mul_comm a b, ha, hb, one_mul]

/-- For a twisted cell the holonomy is always an involution (squared relator of Γ). -/
theorem lemma41_sq (π : ℕ → Perm (Fin 4)) (s t : ℕ → Fin 4)
    (hstep : ∀ k, π k (t k) = s (k + 1) ∧ π k (s k) = t (k + 1)) (n : ℕ)
    (hcs : s n = s 0) (hct : t n = t 0) (c d : Fin 4)
    (hall : ∀ x : Fin 4, x = s 0 ∨ x = t 0 ∨ x = c ∨ x = d)
    (hst : s 0 ≠ t 0) (hsc : s 0 ≠ c) (hsd : s 0 ≠ d) (htc : t 0 ≠ c) (htd : t 0 ≠ d) (hcd : c ≠ d) :
    hol π n * hol π n = 1 := by
  rw [lemma41 π s t hstep n hcs hct c d hall hst hsc hsd htc htd hcd]
  have hcomm : swap (s 0) (t 0) * swap c d = swap c d * swap (s 0) (t 0) := by
    refine Equiv.ext (fun x => ?_)
    simp only [Perm.mul_apply]
    rcases hall x with rfl | rfl | rfl | rfl
    · rw [swap_apply_of_ne_of_ne hsc hsd, swap_apply_left, swap_apply_of_ne_of_ne htc htd]
    · rw [swap_apply_of_ne_of_ne htc htd, swap_apply_right, swap_apply_of_ne_of_ne hsc hsd]
    · rw [swap_apply_left, swap_apply_of_ne_of_ne (Ne.symm hsd) (Ne.symm htd),
        swap_apply_of_ne_of_ne (Ne.symm hsc) (Ne.symm htc), swap_apply_left]
    · rw [swap_apply_right, swap_apply_of_ne_of_ne (Ne.symm hsc) (Ne.symm htc),
        swap_apply_of_ne_of_ne (Ne.symm hsd) (Ne.symm htd), swap_apply_right]
  have hab : Commute (swap (s 0) (t 0) ^ (n % 2)) (swap c d ^ (if hol π n c = c then 0 else 1)) :=
    ((show Commute (swap (s 0) (t 0)) (swap c d) from hcomm).pow_left (n % 2)).pow_right _
  apply mul_sq_one_of_comm _ _ _ _ hab
  · rw [← pow_add]
    rcases Nat.mod_two_eq_zero_or_one n with h | h <;> rw [h]
    · simp
    · show swap (s 0) (t 0) ^ 2 = 1
      rw [pow_two, swap_mul_self]
  · split_ifs
    · simp
    · rw [pow_one, swap_mul_self]

/-! ### The labelling step of Theorem C

Walks in a directed graph with transports `τ e : Fin 4 → Fin 4` along every arc `e : src e → tgt e`.  The transport
along a walk (list of arcs) is the composite.  If every vertex is reachable from v₀ and every closed walk at v₀
fixes i₀, the label ℓ(v) of v (the transport of i₀ along any walk from v₀ to v) is well defined and consistent. -/

section Label

variable {Vtx E : Type*} (src tgt : E → Vtx) (τ : E → Fin 4 → Fin 4)

/-- `IsWalk src tgt v w l`: the list of arcs `l` is a walk from v to w. -/
def IsWalk : Vtx → Vtx → List E → Prop
  | v, w, [] => v = w
  | v, w, e :: l => src e = v ∧ IsWalk (tgt e) w l

/-- Transport of a label along a list of arcs (first arc first). -/
def transport : List E → Fin 4 → Fin 4
  | [] => id
  | e :: l => fun i => transport l (τ e i)

theorem isWalk_append (v w u : Vtx) (l m : List E) (hl : IsWalk src tgt v w l) (hm : IsWalk src tgt w u m) :
    IsWalk src tgt v u (l ++ m) := by
  induction l generalizing v with
  | nil =>
    simp only [IsWalk] at hl
    subst hl
    simpa using hm
  | cons e l ih =>
    obtain ⟨h1, h2⟩ := hl
    exact ⟨h1, ih _ h2⟩

theorem transport_append (l m : List E) (i : Fin 4) :
    transport τ (l ++ m) i = transport τ m (transport τ l i) := by
  induction l generalizing i with
  | nil => rfl
  | cons e l ih => exact ih (τ e i)

/-- Labelling step of Theorem C.  Inverse arcs are part of the graph (`rev`), with inverse transport, so that a
walk back to v₀ always exists. -/
theorem label_of_loops (v₀ : Vtx) (i₀ : Fin 4)
    (rev : E → E) (hrs : ∀ e, src (rev e) = tgt e) (hrt : ∀ e, tgt (rev e) = src e)
    (hrτ : ∀ e i, τ (rev e) (τ e i) = i)
    (hreach : ∀ v, ∃ l, IsWalk src tgt v₀ v l)
    (hloop : ∀ l, IsWalk src tgt v₀ v₀ l → transport τ l i₀ = i₀) :
    ∃ ℓ : Vtx → Fin 4, ℓ v₀ = i₀ ∧ ∀ e, ℓ (tgt e) = τ e (ℓ (src e)) := by
  classical
  -- a walk back: reverse a walk
  have back : ∀ (v w : Vtx) (l : List E), IsWalk src tgt v w l →
      ∃ m, IsWalk src tgt w v m ∧ ∀ i, transport τ m (transport τ l i) = i := by
    intro v w l hl
    induction l generalizing v with
    | nil =>
      simp only [IsWalk] at hl
      subst hl
      exact ⟨[], rfl, fun i => rfl⟩
    | cons e l ih =>
      obtain ⟨h1, h2⟩ := hl
      obtain ⟨m, hm, hmi⟩ := ih _ h2
      refine ⟨m ++ [rev e], isWalk_append src tgt _ _ _ _ _ hm ?_, fun i => ?_⟩
      · refine ⟨hrs e, ?_⟩
        show tgt (rev e) = v
        rw [hrt e, h1]
      · rw [transport_append]
        show transport τ [rev e] (transport τ m (transport τ l (τ e i))) = i
        rw [hmi]
        exact hrτ e i
  choose W hW using hreach
  refine ⟨fun v => transport τ (W v) i₀, ?_, ?_⟩
  · exact hloop _ (hW v₀)
  · intro e
    -- the walk W (src e) ++ [e] ++ back(W (tgt e)) is a closed walk at v₀
    obtain ⟨m, hm, hmi⟩ := back v₀ (tgt e) (W (tgt e)) (hW (tgt e))
    have hcl : IsWalk src tgt v₀ v₀ (W (src e) ++ [e] ++ m) := by
      refine isWalk_append src tgt _ _ _ _ _ (isWalk_append src tgt _ _ _ _ _ (hW (src e)) ?_) hm
      exact ⟨rfl, rfl⟩
    have h := hloop _ hcl
    rw [transport_append, transport_append] at h
    -- transport along m is injective (it has the left inverse transport along W (tgt e))
    have hinj : ∀ x y, transport τ m x = transport τ m y → x = y := by
      obtain ⟨m', hm', hm'i⟩ := back (tgt e) v₀ m hm
      intro x y hxy
      have := congrArg (transport τ m') hxy
      rwa [hm'i, hm'i] at this
    apply hinj
    show transport τ m (transport τ (W (tgt e)) i₀) = transport τ m (τ e (transport τ (W (src e)) i₀))
    rw [hmi]
    exact h.symm

end Label

end ACResearch.Round48.StableHol
