import Mathlib.Logic.Relation
import Mathlib.Order.MinMax

/-!
# Round 41, track exact: the abstract core of the Dehn-reduced partner certificate (research/round-41-exact.md §1)

Words `α` with a length `len`, an adjacency `adj` (the forward moves of a frozen relator `W`; the undirected graph uses both
directions), `partner` (conjugate to `s^{±1}` in `G_W`) and `dr` (Dehn-reduced).  `Conn len adj C a b`: `a` and `b` lie in one
component of the undirected graph restricted to words of length `≤ C` (the undirected ball of cap `C`).

The hypothesis `descent` is Dehn descent (Round 38, Step 1): every partner `t` is joined, through words of length `≤ |t|`, to a
Dehn-reduced partner `v` with `|v| ≤ |t|`.  It holds for every `W` (each step is a length-decreasing forward move).

* `exact_iff_dr` — the ball of cap `C ≥ L` of `s` contains every partner of length `≤ L` iff it contains every Dehn-reduced
  partner of length `≤ L` (Theorem DR (a)).
* `excess_zero_of_unique` — if the Dehn-reduced partner is unique, every partner `t` lies in the ball of cap
  `max |s| |t|` of `s` (observed excess 0, for every length).
* `exact_of_dr_connected` — if all Dehn-reduced partners are pairwise joined inside cap `K`, every partner `t` lies in the ball of
  cap `max K (max |s| |t|)` of `s`.

The diagrammatic part (the enumeration of all Dehn-reduced partners by ladders, bead chains and brick walls under P3) is proved
on paper only.  No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round41.ExactDR

variable {α : Type*} (len : α → ℕ) (adj : α → α → Prop)

/-- One edge of the undirected graph inside cap `C`. -/
def capEdge (C : ℕ) (a b : α) : Prop := (adj a b ∨ adj b a) ∧ len a ≤ C ∧ len b ≤ C

/-- `a` and `b` lie in one component of the undirected graph restricted to words of length `≤ C`. -/
def Conn (C : ℕ) : α → α → Prop := Relation.ReflTransGen (capEdge len adj C)

lemma capEdge_symm {C : ℕ} {a b : α} (h : capEdge len adj C a b) : capEdge len adj C b a :=
  ⟨h.1.symm, h.2.2, h.2.1⟩

lemma conn_symm {C : ℕ} {a b : α} (h : Conn len adj C a b) : Conn len adj C b a := by
  induction h with
  | refl => exact Relation.ReflTransGen.refl
  | tail _ hbc ih => exact Relation.ReflTransGen.head (capEdge_symm len adj hbc) ih

lemma conn_mono {C D : ℕ} (hCD : C ≤ D) {a b : α} (h : Conn len adj C a b) : Conn len adj D a b := by
  induction h with
  | refl => exact Relation.ReflTransGen.refl
  | tail _ hbc ih => exact Relation.ReflTransGen.tail ih ⟨hbc.1, le_trans hbc.2.1 hCD, le_trans hbc.2.2 hCD⟩

lemma conn_trans {C : ℕ} {a b c : α} (h1 : Conn len adj C a b) (h2 : Conn len adj C b c) :
    Conn len adj C a c :=
  Relation.ReflTransGen.trans h1 h2

/-- Theorem DR (a): exactness of the cap-`C` ball of `s` for the partners of length `≤ L` (`L ≤ C`) only needs to be checked on
the Dehn-reduced partners. -/
theorem exact_iff_dr (partner dr : α → Prop)
    (descent : ∀ t, partner t → ∃ v, dr v ∧ partner v ∧ len v ≤ len t ∧ Conn len adj (len t) t v)
    (C L : ℕ) (hLC : L ≤ C) (s : α) :
    (∀ t, partner t → len t ≤ L → Conn len adj C s t) ↔
      (∀ v, dr v → partner v → len v ≤ L → Conn len adj C s v) := by
  constructor
  · intro h v _ hv hl
    exact h v hv hl
  · intro h t ht hl
    obtain ⟨v, hdr, hpv, hlv, hc⟩ := descent t ht
    have h1 : Conn len adj C s v := h v hdr hpv (le_trans hlv hl)
    have h2 : Conn len adj C t v := conn_mono len adj (le_trans hl hLC) hc
    exact conn_trans len adj h1 (conn_symm len adj h2)

/-- A unique Dehn-reduced partner gives excess 0: every partner `t` of `s` lies in the ball of cap `max |s| |t|` of `s`. -/
theorem excess_zero_of_unique (partner dr : α → Prop)
    (descent : ∀ t, partner t → ∃ v, dr v ∧ partner v ∧ len v ≤ len t ∧ Conn len adj (len t) t v)
    (u : α) (huniq : ∀ v, dr v → partner v → v = u) (s t : α) (hs : partner s) (ht : partner t) :
    Conn len adj (max (len s) (len t)) s t := by
  obtain ⟨v, hdr, hpv, _, hc⟩ := descent s hs
  obtain ⟨v', hdr', hpv', _, hc'⟩ := descent t ht
  rw [huniq v hdr hpv] at hc
  rw [huniq v' hdr' hpv'] at hc'
  exact conn_trans len adj (conn_mono len adj (le_max_left _ _) hc)
    (conn_symm len adj (conn_mono len adj (le_max_right _ _) hc'))

/-- If the Dehn-reduced partners are pairwise joined inside cap `K`, every partner `t` of `s` lies in the ball of cap
`max K (max |s| |t|)` of `s`; so the cap-`L` family is exact for every `L ≥ K`. -/
theorem exact_of_dr_connected (partner dr : α → Prop)
    (descent : ∀ t, partner t → ∃ v, dr v ∧ partner v ∧ len v ≤ len t ∧ Conn len adj (len t) t v)
    (K : ℕ) (hK : ∀ v w, dr v → partner v → dr w → partner w → Conn len adj K v w)
    (s t : α) (hs : partner s) (ht : partner t) :
    Conn len adj (max K (max (len s) (len t))) s t := by
  obtain ⟨v, hdr, hpv, _, hc⟩ := descent s hs
  obtain ⟨w, hdr', hpw, _, hc'⟩ := descent t ht
  have hs' : len s ≤ max K (max (len s) (len t)) := le_trans (le_max_left _ _) (le_max_right _ _)
  have ht' : len t ≤ max K (max (len s) (len t)) := le_trans (le_max_right _ _) (le_max_right _ _)
  have h1 := conn_mono len adj hs' hc
  have h2 := conn_mono len adj ht' hc'
  have h3 : Conn len adj (max K (max (len s) (len t))) v w :=
    conn_mono len adj (le_max_left _ _) (hK v w hdr hpv hdr' hpw)
  exact conn_trans len adj h1 (conn_trans len adj h3 (conn_symm len adj h2))

end ACResearch.Round41.ExactDR

#print axioms ACResearch.Round41.ExactDR.exact_iff_dr
#print axioms ACResearch.Round41.ExactDR.excess_zero_of_unique
#print axioms ACResearch.Round41.ExactDR.exact_of_dr_connected
