import Mathlib.Tactic

/-!
# Round 51, track thick: the pair-cut identity and the unit-relator lemma (Lemma U of research/round-51-thick.md §3)

Whitehead graphs on the six holes x, X, y, Y, z, Z of a genus-3 cut sphere are edge multisets `E` (lists of endpoint
pairs on `Fin 6`, loopless).  For the Whitehead automorphism (A, a) the length changes by
δ = cut(S) − deg(a) with S = inv(A ∪ {a}) (the cut formula of Rounds 47–50).  For the two-element set S = {u, v}
(u = inv(a), v ∉ {u, inv(u)}) the cut is deg u + deg v − 2·mult(u, v), so

  δ = deg v − 2·mult(u, v).

Hence a Whitehead-minimal graph has 2·mult(u, v) ≤ deg v for all such u, v ("half-degree condition"), and a vertex of
degree 1 whose edge goes to u gives δ = −1.  Read on the dual graph G^∨ of a Heegaard diagram (deg J_j^± = |r_j|),
a relator of length 1 in a reading with connected Whitehead graph forces a reducing dual Whitehead automorphism
(Lemma U), so a doubly minimal diagram has every |r_j| ≥ 2 (and, symmetrically, every dual word of length ≥ 2).

* `pair_cut`: cut({u, v}) + 2·mult(u, v) = deg u + deg v (u ≠ v, loopless);
* `delta_pair`: the δ formula as an integer identity;
* `unit_reduces`: deg v = 1 and mult(u, v) = 1 ⇒ cut({u, v}) + 1 = deg u (δ = −1);
* `half_degree`: deg v < 2·mult(u, v) ⇒ cut({u, v}) < deg u (δ < 0);
* `edge_id`: the one-edge identity behind `pair_cut`, checked over all 6⁴ endpoint choices by `decide`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round51.ThickUnit

/-- Contribution of one edge to the cut of `S`. -/
def cutInd (S : Fin 6 → Bool) (e : Fin 6 × Fin 6) : ℕ := if S e.1 != S e.2 then 1 else 0

/-- Contribution of one edge to the degree of `v` (edge ends at `v`). -/
def degInd (v : Fin 6) (e : Fin 6 × Fin 6) : ℕ := (if e.1 = v then 1 else 0) + (if e.2 = v then 1 else 0)

/-- Contribution of one edge to the multiplicity of {u, v}. -/
def multInd (u v : Fin 6) (e : Fin 6 × Fin 6) : ℕ :=
  if (e.1 = u ∧ e.2 = v) ∨ (e.1 = v ∧ e.2 = u) then 1 else 0

/-- Number of edges of `E` with exactly one end in `S`. -/
def cutOf (E : List (Fin 6 × Fin 6)) (S : Fin 6 → Bool) : ℕ := (E.map (cutInd S)).sum

/-- Degree of `v`: number of edge ends at `v`. -/
def degOf (E : List (Fin 6 × Fin 6)) (v : Fin 6) : ℕ := (E.map (degInd v)).sum

/-- Multiplicity of the edge {u, v}. -/
def multOf (E : List (Fin 6 × Fin 6)) (u v : Fin 6) : ℕ := (E.map (multInd u v)).sum

/-- The two-element vertex set {u, v}. -/
def pairSet (u v : Fin 6) : Fin 6 → Bool := fun w => decide (w = u) || decide (w = v)

/-- The identity for a single loopless edge (all 6⁴ cases, by `decide`). -/
theorem edge_id : ∀ a b u v : Fin 6, a ≠ b → u ≠ v →
    cutInd (pairSet u v) (a, b) + 2 * multInd u v (a, b) = degInd u (a, b) + degInd v (a, b) := by
  decide

theorem pair_cut (E : List (Fin 6 × Fin 6)) (u v : Fin 6) (huv : u ≠ v)
    (hloop : ∀ e ∈ E, e.1 ≠ e.2) :
    cutOf E (pairSet u v) + 2 * multOf E u v = degOf E u + degOf E v := by
  induction E with
  | nil => simp [cutOf, degOf, multOf]
  | cons e E ih =>
    have he := hloop e (by simp)
    have ih' := ih (fun e' h' => hloop e' (by simp [h']))
    obtain ⟨a, b⟩ := e
    have hx := edge_id a b u v he huv
    simp only [cutOf, degOf, multOf, List.map_cons, List.sum_cons] at ih' ⊢
    omega

theorem delta_pair (E : List (Fin 6 × Fin 6)) (u v : Fin 6) (huv : u ≠ v)
    (hloop : ∀ e ∈ E, e.1 ≠ e.2) :
    ((cutOf E (pairSet u v) : ℤ) - degOf E u) = (degOf E v : ℤ) - 2 * multOf E u v := by
  have h := pair_cut E u v huv hloop
  omega

theorem unit_reduces (E : List (Fin 6 × Fin 6)) (u v : Fin 6) (huv : u ≠ v)
    (hloop : ∀ e ∈ E, e.1 ≠ e.2) (hdeg : degOf E v = 1) (hm : multOf E u v = 1) :
    cutOf E (pairSet u v) + 1 = degOf E u := by
  have h := pair_cut E u v huv hloop
  omega

theorem half_degree (E : List (Fin 6 × Fin 6)) (u v : Fin 6) (huv : u ≠ v)
    (hloop : ∀ e ∈ E, e.1 ≠ e.2) (h : degOf E v < 2 * multOf E u v) :
    cutOf E (pairSet u v) < degOf E u := by
  have h' := pair_cut E u v huv hloop
  omega

end ACResearch.Round51.ThickUnit

#print axioms ACResearch.Round51.ThickUnit.edge_id
#print axioms ACResearch.Round51.ThickUnit.pair_cut
#print axioms ACResearch.Round51.ThickUnit.delta_pair
#print axioms ACResearch.Round51.ThickUnit.unit_reduces
#print axioms ACResearch.Round51.ThickUnit.half_degree
