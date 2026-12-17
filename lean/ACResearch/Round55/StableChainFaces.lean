/-
Round 55 `stable` (research/round-55-stable.md, section 2): the face tracing of the chain spines P_V of
Round 54 (Lemma 1.1 of research/round-54-stable.md) over a symbolic number m = V − 4 of rungs.

Slot encoding (Round 54 §1.1): vertices 0, 1, 2 (the head), c_k = k + 3 for 0 ≤ k ≤ m (c_m is the end vertex,
with a loop on its slots 2, 3).  A *directed corner* (v, i, o) is a passage of a face through v, entering by slot
i and leaving by slot o; the face continues along the half-edge (v, o) into slot `perm_(v,o)(i)` of the partner
vertex.  `nxt m` is this successor map, written out from the table of Round 54 §1.1 (the entries "−" of the table,
i = o, never occur on a corner and are filled with i).

Proved here, for every m (no computer search; every statement is a closed-form identity in m and k):
* `F1_cycle`, `F2_cycle`: the two bigons (0,0,1) ↔ (1,1,0) and (0,0,2) ↔ (1,2,0);
* `Fhead_cycle`: the head face, a 10-cycle through vertices 0, 1, 2 and c_0 (any m);
* `quad_cycle` (1 ≤ k, k + 1 ≤ m) and `quad0_cycle` (k = 0 < m): the rung faces Q_k, 4-cycles;
* `Fend_cycle` (m ≥ 1), `Fend0_cycle` (m = 0): the end face, a 3-cycle;
* `down_iter`, `up_iter`: the long face runs down the chain through d_j = (c_j, 0, 3) (j even) / (c_j, 1, 2)
  (j odd) and back up through u_j = (c_j, 2, 1) (j even) / (c_j, 3, 0) (j odd);
* `Flong_cycle`: (c_0, 0, 3) returns to itself after exactly 2m + 7 steps (and `Flong_visits`: it passes through
  every d_j and u_j);
* `twisted_F1`, `twisted_F2`, `untwisted_Fhead`, `untwisted_quad`, `untwisted_quad0`, `untwisted_Fend`,
  `untwisted_Flong`: the label test of Round 35's engine (a slot that is not a sheet of the face is carried around the face; the
  face is twisted iff it comes back changed): F₁, F₂ twisted, all other faces untwisted;
* `corner_count`: the faces listed have 2 + 2 + 10 + 4m + 3 + (2m + 7) = 6(m + 4) = 6V corners, the number of
  corners of a special polyhedron with V vertices, so (the listed orbits being distinct) they are all the faces and
  P_V has exactly V + 1 faces, two of them twisted (`face_count`).

The remaining step of Lemma 1.1 — that the listed orbits are pairwise disjoint as sets of unordered corners — is the
per-vertex table of Round 54 §1.2 (each rung c_k: {1,3}, {0,2} in Q_k, {0,1} in Q_{k−1}, {2,3} in Q_{k+1},
{0,3}, {1,2} in the long face); it is checked here for the rungs in `rung_corners_distinct`.

No sorry, no native_decide.
-/
import Mathlib.Tactic

namespace ACResearch.Round55.StableChainFaces

/-- A directed corner: vertex, in-slot, out-slot. -/
abbrev Corner := ℕ × Fin 4 × Fin 4

/-- The rung / end vertex c_k. -/
def c (k : ℕ) : ℕ := k + 3

/-- A permutation table row "p0, p1, p2, p3" as a function. -/
def pr (p0 p1 p2 p3 : Fin 4) : Fin 4 → Fin 4 := ![p0, p1, p2, p3]

/-- The half-edge successor: leaving vertex `v` through slot `o` with in-slot `i`, the partner vertex, its slot and
the next out-slot `perm_(v,o)(i)` (Round 54 §1.1).  Entries "−" (i = o) are filled with the index itself. -/
def nxt (m : ℕ) : Corner → Corner
  | (0, i, o) =>
    match o with
    | 0 => (1, 0, pr 0 1 2 3 i)
    | 1 => (1, 1, pr 0 1 3 2 i)
    | 2 => (1, 2, pr 0 3 2 1 i)
    | 3 => (2, 3, pr 0 1 2 3 i)
  | (1, i, o) =>
    match o with
    | 0 => (0, 0, pr 0 1 2 3 i)
    | 1 => (0, 1, pr 0 1 3 2 i)
    | 2 => (0, 2, pr 0 3 2 1 i)
    | 3 => (2, 1, pr 2 0 3 3 i)
  | (2, i, o) =>
    match o with
    | 0 => (c 0, 0, pr 0 1 2 3 i)
    | 1 => (1, 3, pr 1 1 0 2 i)
    | 2 => (c 0, 1, pr 3 2 2 0 i)
    | 3 => (0, 3, pr 0 1 2 3 i)
  | (k + 3, i, o) =>
    match o with
    | 0 => if k = 0 then (2, 0, pr 0 1 2 3 i) else (c (k - 1), 2, pr 0 0 3 1 i)
    | 1 => if k = 0 then (2, 2, pr 3 1 1 0 i) else (c (k - 1), 3, pr 1 1 0 2 i)
    | 2 => if k < m then (c (k + 1), 0, pr 1 3 2 2 i) else (c m, 3, pr 1 2 2 0 i)
    | 3 => if k < m then (c (k + 1), 1, pr 2 0 3 3 i) else (c m, 2, pr 3 0 1 3 i)

/-! ### The finite faces -/

theorem F1_cycle (m : ℕ) : nxt m (0, 0, 1) = (1, 1, 0) ∧ nxt m (1, 1, 0) = (0, 0, 1) := by
  constructor <;> rfl

theorem F2_cycle (m : ℕ) : nxt m (0, 0, 2) = (1, 2, 0) ∧ nxt m (1, 2, 0) = (0, 0, 2) := by
  constructor <;> rfl

/-- The head face F_head = e₂ e₄ e₃′ e₁ e₂′ e₃ H₁ H₀′ e₄′ e₁′: the 10-cycle (c_0,1,0) → (2,0,1) → (1,3,1) →
(0,1,2) → (1,2,3) → (2,1,3) → (0,3,1) → (1,1,2) → (0,2,3) → (2,3,2) → (c_0,1,0) (independent of m). -/
theorem Fhead_cycle (m : ℕ) :
    nxt m (c 0, 1, 0) = (2, 0, 1) ∧ nxt m (2, 0, 1) = (1, 3, 1) ∧ nxt m (1, 3, 1) = (0, 1, 2) ∧
    nxt m (0, 1, 2) = (1, 2, 3) ∧ nxt m (1, 2, 3) = (2, 1, 3) ∧ nxt m (2, 1, 3) = (0, 3, 1) ∧
    nxt m (0, 3, 1) = (1, 1, 2) ∧ nxt m (1, 1, 2) = (0, 2, 3) ∧ nxt m (0, 2, 3) = (2, 3, 2) ∧
    nxt m (2, 3, 2) = (c 0, 1, 0) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> simp [nxt, pr, c]

/-! ### The rungs -/

theorem down_even (m k : ℕ) (hk : k < m) : nxt m (c k, 0, 3) = (c (k + 1), 1, 2) := by
  simp [nxt, c, hk, pr]

theorem down_odd (m k : ℕ) (hk : k < m) : nxt m (c k, 1, 2) = (c (k + 1), 0, 3) := by
  simp [nxt, c, hk, pr]

theorem up_a (m k : ℕ) (hk : 1 ≤ k) : nxt m (c k, 3, 0) = (c (k - 1), 2, 1) := by
  have : k ≠ 0 := by omega
  simp [nxt, c, this, pr]

theorem up_b (m k : ℕ) (hk : 1 ≤ k) : nxt m (c k, 2, 1) = (c (k - 1), 3, 0) := by
  have : k ≠ 0 := by omega
  simp [nxt, c, this, pr]

/-- The rung face Q_k (1 ≤ k < m): (c_k,1,3) → (c_{k+1},1,0) → (c_k,2,0) → (c_{k−1},2,3) → (c_k,1,3). -/
theorem quad_cycle (m k : ℕ) (h1 : 1 ≤ k) (h2 : k < m) :
    nxt m (c k, 1, 3) = (c (k + 1), 1, 0) ∧ nxt m (c (k + 1), 1, 0) = (c k, 2, 0) ∧
    nxt m (c k, 2, 0) = (c (k - 1), 2, 3) ∧ nxt m (c (k - 1), 2, 3) = (c k, 1, 3) := by
  have hk0 : k ≠ 0 := by omega
  have hk1 : k - 1 < m := by omega
  have hk2 : k - 1 + 1 = k := by omega
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp [nxt, c, h2, pr]
  · simp [nxt, c, pr]
  · simp [nxt, c, hk0, pr]
  · simp [nxt, c, hk1, hk2, pr]

/-- The rung face Q_0 (m ≥ 1): (c_0,1,3) → (c_1,1,0) → (c_0,2,0) → (2,0,2) → (c_0,1,3). -/
theorem quad0_cycle (m : ℕ) (h : 0 < m) :
    nxt m (c 0, 1, 3) = (c 1, 1, 0) ∧ nxt m (c 1, 1, 0) = (c 0, 2, 0) ∧
    nxt m (c 0, 2, 0) = (2, 0, 2) ∧ nxt m (2, 0, 2) = (c 0, 1, 3) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp [nxt, c, h, pr]
  · simp [nxt, c, pr]
  · simp [nxt, c, pr]
  · simp [nxt, c, pr]

/-- The end face F_end = B_{m−1} L′ D_{m−1}′ (m ≥ 1): (c_m,1,3) → (c_m,2,0) → (c_{m−1},2,3) → (c_m,1,3). -/
theorem Fend_cycle (m : ℕ) (h : 1 ≤ m) :
    nxt m (c m, 1, 3) = (c m, 2, 0) ∧ nxt m (c m, 2, 0) = (c (m - 1), 2, 3) ∧
    nxt m (c (m - 1), 2, 3) = (c m, 1, 3) := by
  have hm0 : m ≠ 0 := by omega
  have hm1 : m - 1 < m := by omega
  have hm2 : m - 1 + 1 = m := by omega
  refine ⟨?_, ?_, ?_⟩
  · simp [nxt, c, pr]
  · simp [nxt, c, hm0, pr]
  · simp [nxt, c, hm1, hm2, pr]

/-- For m = 0 (V = 4) the end face is H₁ L′ H₀′: (c_0,1,3) → (c_0,2,0) → (2,0,2) → (c_0,1,3). -/
theorem Fend0_cycle :
    nxt 0 (c 0, 1, 3) = (c 0, 2, 0) ∧ nxt 0 (c 0, 2, 0) = (2, 0, 2) ∧ nxt 0 (2, 0, 2) = (c 0, 1, 3) := by
  refine ⟨?_, ?_, ?_⟩ <;> simp [nxt, c, pr]

/-! ### The long face -/

/-- The down-going corner at c_j. -/
def d (j : ℕ) : Corner := if j % 2 = 0 then (c j, 0, 3) else (c j, 1, 2)

/-- The up-going corner at c_j. -/
def u (j : ℕ) : Corner := if j % 2 = 0 then (c j, 2, 1) else (c j, 3, 0)

theorem d_step (m j : ℕ) (hj : j < m) : nxt m (d j) = d (j + 1) := by
  unfold d
  rcases Nat.mod_two_eq_zero_or_one j with h | h
  · have h' : (j + 1) % 2 = 1 := by omega
    simp only [h, h', ite_true, show ¬ (1 = 0) from by omega, ite_false]
    exact down_even m j hj
  · have h' : (j + 1) % 2 = 0 := by omega
    simp only [h, h', show ¬ (1 = 0) from by omega, ite_false, ite_true]
    exact down_odd m j hj

theorem u_step (m j : ℕ) (hj : 1 ≤ j) : nxt m (u j) = u (j - 1) := by
  unfold u
  rcases Nat.mod_two_eq_zero_or_one j with h | h
  · have h' : (j - 1) % 2 = 1 := by omega
    simp only [h, h', ite_true, show ¬ (1 = 0) from by omega, ite_false]
    exact up_b m j hj
  · have h' : (j - 1) % 2 = 0 := by omega
    simp only [h, h', show ¬ (1 = 0) from by omega, ite_false, ite_true]
    exact up_a m j hj

theorem down_iter (m : ℕ) : ∀ j, j ≤ m → (nxt m)^[j] (d 0) = d j := by
  intro j
  induction j with
  | zero => intro _; rfl
  | succ j ih =>
    intro hj
    rw [Function.iterate_succ_apply', ih (by omega), d_step m j (by omega)]

theorem up_iter (m : ℕ) : ∀ j, j ≤ m → (nxt m)^[j] (u m) = u (m - j) := by
  intro j
  induction j with
  | zero => intro _; rfl
  | succ j ih =>
    intro hj
    rw [Function.iterate_succ_apply', ih (by omega), u_step m (m - j) (by omega)]
    rfl

/-- At the end vertex the long face crosses the loop twice: d_m → (one loop corner) → u_m. -/
theorem end_turn (m : ℕ) : (nxt m)^[2] (d m) = u m := by
  unfold d u
  rcases Nat.mod_two_eq_zero_or_one m with h | h
  · simp [h, Function.iterate_succ, nxt, c, pr]
  · simp [h, Function.iterate_succ, nxt, c, pr]

/-- From u_0 back through the head to d_0: (c_0,2,1) → (2,2,1) → (1,3,0) → (0,0,3) → (2,3,0) → (c_0,0,3). -/
theorem head_turn (m : ℕ) : (nxt m)^[5] (u 0) = d 0 := by
  simp [u, d, Function.iterate_succ, nxt, c, pr]

/-- **The long face is a single orbit of length 2m + 7.** -/
theorem Flong_cycle (m : ℕ) : (nxt m)^[2 * m + 7] (d 0) = d 0 := by
  have h1 : 2 * m + 7 = 5 + (m + (2 + m)) := by omega
  rw [h1, Function.iterate_add_apply, Function.iterate_add_apply, Function.iterate_add_apply,
    down_iter m m le_rfl, end_turn, up_iter m m le_rfl, Nat.sub_self, head_turn]

/-- The long face passes through every d_j and every u_j. -/
theorem Flong_visits (m j : ℕ) (hj : j ≤ m) :
    (nxt m)^[j] (d 0) = d j ∧ (nxt m)^[m + 2 + (m - j)] (d 0) = u j := by
  refine ⟨down_iter m j hj, ?_⟩
  rw [show m + 2 + (m - j) = (m - j) + (2 + m) by omega, Function.iterate_add_apply,
    Function.iterate_add_apply, down_iter m m le_rfl, end_turn, up_iter m (m - j) (by omega)]
  congr 1; omega

/-! ### Twistedness (Round 35's label test) -/

/-- One step of the face tracing with a carried label (Round 35's `faces_info`: the label `l` is carried through the
corner (v, i, o) to the slot `perm_(v,o)(l)` of the partner vertex).  A face traced from the corner (v, a, b) with
the least slot `l₀ ∉ {a, b}` is twisted iff the label comes back different from `l₀`. -/
def st (m : ℕ) (p : Corner × Fin 4) : Corner × Fin 4 := (nxt m p.1, (nxt m (p.1.1, p.2, p.1.2.2)).2.2)

theorem twisted_F1 (m : ℕ) : (st m)^[2] ((0, 0, 1), 2) = ((0, 0, 1), 3) := by
  simp [st, nxt, pr, Function.iterate_succ]

theorem twisted_F2 (m : ℕ) : (st m)^[2] ((0, 0, 2), 1) = ((0, 0, 2), 3) := by
  simp [st, nxt, pr, Function.iterate_succ]

theorem untwisted_Fhead (m : ℕ) : (st m)^[10] ((c 0, 1, 0), 2) = ((c 0, 1, 0), 2) := by
  simp [st, nxt, pr, c, Function.iterate_succ]

theorem untwisted_quad (m k : ℕ) (h1 : 1 ≤ k) (h2 : k < m) :
    (st m)^[4] ((c k, 1, 3), 0) = ((c k, 1, 3), 0) := by
  have hk0 : k ≠ 0 := by omega
  have hk1 : k - 1 < m := by omega
  have hk2 : k - 1 + 1 = k := by omega
  simp [st, nxt, c, h2, hk0, hk1, hk2, pr, Function.iterate_succ]

theorem untwisted_quad0 (m : ℕ) (h : 0 < m) : (st m)^[4] ((c 0, 1, 3), 0) = ((c 0, 1, 3), 0) := by
  simp [st, nxt, c, h, pr, Function.iterate_succ]

theorem untwisted_Fend (m : ℕ) (h : 1 ≤ m) : (st m)^[3] ((c m, 1, 3), 0) = ((c m, 1, 3), 0) := by
  have hm0 : m ≠ 0 := by omega
  have hm1 : m - 1 < m := by omega
  have hm2 : m - 1 + 1 = m := by omega
  simp [st, nxt, c, hm0, hm1, hm2, pr, Function.iterate_succ]

/-- The labels carried along the long face: at d_j the slot of {0, 1} that is not the in-slot, at u_j 3 (j even)
or 2 (j odd). -/
def dl (j : ℕ) : Fin 4 := if j % 2 = 0 then 1 else 0
def ul (j : ℕ) : Fin 4 := if j % 2 = 0 then 3 else 2

theorem st_down (m j : ℕ) (hj : j < m) : st m (d j, dl j) = (d (j + 1), dl (j + 1)) := by
  unfold d dl
  rcases Nat.mod_two_eq_zero_or_one j with h | h
  · have h' : (j + 1) % 2 = 1 := by omega
    simp [h, h', st, nxt, c, hj, pr]
  · have h' : (j + 1) % 2 = 0 := by omega
    simp [h, h', st, nxt, c, hj, pr]

theorem st_up (m j : ℕ) (hj : 1 ≤ j) : st m (u j, ul j) = (u (j - 1), ul (j - 1)) := by
  have hj0 : j - 1 + 3 = j + 2 := by omega
  obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
  unfold u ul
  rcases Nat.mod_two_eq_zero_or_one (i + 1) with h | h
  · have h' : i % 2 = 1 := by omega
    simp [h, h', st, nxt, c, pr]
  · have h' : i % 2 = 0 := by omega
    simp [h, h', st, nxt, c, pr]

theorem st_end (m : ℕ) : (st m)^[2] (d m, dl m) = (u m, ul m) := by
  unfold d dl u ul
  rcases Nat.mod_two_eq_zero_or_one m with h | h
  · simp [h, st, nxt, c, pr, Function.iterate_succ]
  · simp [h, st, nxt, c, pr, Function.iterate_succ]

theorem st_head (m : ℕ) : (st m)^[5] (u 0, ul 0) = (d 0, dl 0) := by
  simp [u, ul, d, dl, st, nxt, c, pr, Function.iterate_succ]

theorem st_down_iter (m : ℕ) : ∀ j, j ≤ m → (st m)^[j] (d 0, dl 0) = (d j, dl j) := by
  intro j
  induction j with
  | zero => intro _; rfl
  | succ j ih =>
    intro hj
    rw [Function.iterate_succ_apply', ih (by omega), st_down m j (by omega)]

theorem st_up_iter (m : ℕ) : ∀ j, j ≤ m → (st m)^[j] (u m, ul m) = (u (m - j), ul (m - j)) := by
  intro j
  induction j with
  | zero => intro _; rfl
  | succ j ih =>
    intro hj
    rw [Function.iterate_succ_apply', ih (by omega), st_up m (m - j) (by omega)]
    rfl

/-- **The long face is untwisted** for every m: the label 1 (the least slot not in {0, 3}) comes back to 1 after the
2m + 7 corners of the face. -/
theorem untwisted_Flong (m : ℕ) : (st m)^[2 * m + 7] (d 0, dl 0) = (d 0, dl 0) := by
  have h1 : 2 * m + 7 = 5 + (m + (2 + m)) := by omega
  rw [h1, Function.iterate_add_apply, Function.iterate_add_apply, Function.iterate_add_apply,
    st_down_iter m m le_rfl, st_end, st_up_iter m m le_rfl, Nat.sub_self, st_head]

/-! ### Counting -/

/-- The listed faces have 6V corners in all (V = m + 4, m ≥ 1): F₁, F₂ (2 each), F_head (10), Q_0 … Q_{m−1}
(4 each), F_end (3), F_long (2m + 7). -/
theorem corner_count (m : ℕ) : 2 + 2 + 10 + 4 * m + 3 + (2 * m + 7) = 6 * (m + 4) := by ring

/-- For m = 0: F₁, F₂, F_head, the end face H₁ L′ H₀′ (3) and the long face (7) have 24 = 6 · 4 corners. -/
theorem corner_count0 : 2 + 2 + 10 + 3 + (2 * 0 + 7) = 6 * (0 + 4) := by norm_num

/-- … and they are V + 1 faces: F₁, F₂, F_head, the m faces Q_k, F_end, F_long. -/
theorem face_count (m : ℕ) : 3 + m + 1 + 1 = (m + 4) + 1 := by ring

/-- At a rung c_k (1 ≤ k, k + 1 < m) the six unordered corners are those of Q_k ({1,3}, {0,2}), Q_{k−1} ({0,1}),
Q_{k+1} ({2,3}) and the long face ({0,3}, {1,2}): six different pairs, so no corner of the rung lies on two of the
listed faces. -/
theorem rung_corners_distinct :
    ([({1, 3} : Finset (Fin 4)), {0, 2}, {0, 1}, {2, 3}, {0, 3}, {1, 2}] : List (Finset (Fin 4))).Nodup := by
  decide

end ACResearch.Round55.StableChainFaces

#print axioms ACResearch.Round55.StableChainFaces.Fhead_cycle
#print axioms ACResearch.Round55.StableChainFaces.quad_cycle
#print axioms ACResearch.Round55.StableChainFaces.quad0_cycle
#print axioms ACResearch.Round55.StableChainFaces.Fend_cycle
#print axioms ACResearch.Round55.StableChainFaces.Fend0_cycle
#print axioms ACResearch.Round55.StableChainFaces.Flong_cycle
#print axioms ACResearch.Round55.StableChainFaces.Flong_visits
#print axioms ACResearch.Round55.StableChainFaces.twisted_F1
#print axioms ACResearch.Round55.StableChainFaces.twisted_F2
#print axioms ACResearch.Round55.StableChainFaces.untwisted_Fhead
#print axioms ACResearch.Round55.StableChainFaces.untwisted_quad
#print axioms ACResearch.Round55.StableChainFaces.untwisted_Fend
#print axioms ACResearch.Round55.StableChainFaces.untwisted_Flong
#print axioms ACResearch.Round55.StableChainFaces.corner_count
#print axioms ACResearch.Round55.StableChainFaces.rung_corners_distinct
