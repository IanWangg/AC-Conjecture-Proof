import Mathlib.GroupTheory.GroupAction.Defs
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Tactic.Group
import Mathlib.Tactic.Linarith
import Mathlib.Data.Set.Finite.Range

/-!
# Round 38, track `twinf`: what (TW∞) says about torus partners (abstract group theory)

`research/round-38-twinf.md` §1.  `G` acts on cyclic words `W` (in the application `G = GL₂(ℤ)`, acting through
`Aut F₂`, because inner automorphisms fix cyclic words).  `t 0, t 1` are the two base torus relators (`r₀ = x⁴yx⁻³y`,
a T(2,7) relator, and `s₀`, a T(2,5) relator), `P i` the non-torus partners of `t i` in the base family `f i`, and `D` the
order-12 group.

* `Partners t P w` is the set of *base-type torus partners* of `w`: the words `g • t i` with `g • s = w` for some
  `s ∈ P i`.  By Round 30 Theorem T these are exactly the T(2,·) relators `u` such that `(u, w)` lies in the
  `Aut`-orbit of a base family.
* **`tw_iff_partners`.**  If the stabilisers of `t 0, t 1` lie in `D` and `t 0, t 1` lie in different `G`-orbits, then
  (TW∞) holds iff every base partner `s ∈ P j` has all its base-type torus partners in `D • t 0 ∪ D • t 1`, the six
  frozen relators of the torus skeleton `𝔗₀ = D·{f₀, f₁}`.
* **`stab_le_of_tw`.**  (TW∞) forces `Stab(s) ≤ D` for every base partner `s`.  So a base partner with an infinite
  stabiliser (a Dehn-twist symmetry) refutes (TW∞) as stated: such a failure is a failure of W-determinacy unless the
  twist preserves the frozen family.
* **`not_tw_of_two_partners`.**  If a base partner has two base-type torus partners `g • t i`, `g' • t i` of the same
  type whose transporters differ by an element outside `D` (the "frame test" of the twinf computation), (TW∞) fails.
* **`orbit_inter_subset_of_tw`, `orbit_inter_finite_of_tw`.**  Under (TW∞) the base partners in one Aut-class are
  `D`-translates of one of them, hence finitely many when `D` is finite.
* `orbit_line_card` (matrix part).  In E562's literal frame, `D` moves the lines of `ab r₀ = (1,2)` and
  `ab s₀ = (-1,-1)` through exactly three lines each; with `|D ∩ μ Stab(t i)| = 4` this gives `|D • t i| = 3`, so the
  skeleton has exactly six frozen relators.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round38.TwInf

section Abstract

variable {G W : Type*} [Group G] [MulAction G W]

/-- Base-type torus partners of `w`: `g • t i` for some `g` and `s ∈ P i` with `g • s = w`. -/
def Partners (G : Type*) [Group G] [MulAction G W] (t : Fin 2 → W) (P : Fin 2 → Set W) (w : W) : Set W :=
  {u | ∃ (i : Fin 2) (g : G) (s : W), s ∈ P i ∧ g • s = w ∧ g • t i = u}

/-- (TW∞): every element carrying a base partner onto a base partner lies in `D`. -/
def TW (D : Subgroup G) (P : Fin 2 → Set W) : Prop :=
  ∀ (i j : Fin 2) (s s' : W), s ∈ P i → s' ∈ P j → ∀ χ : G, χ • s = s' → χ ∈ D

/-- The skeleton relators: `d • t k` with `d ∈ D`. -/
def Skel (D : Subgroup G) (t : Fin 2 → W) : Set W := {u | ∃ d ∈ D, ∃ k : Fin 2, u = d • t k}

/-- **(TW∞) ⟺ every base partner has only skeleton relators as base-type torus partners.** -/
theorem tw_iff_partners (D : Subgroup G) (t : Fin 2 → W) (P : Fin 2 → Set W)
    (hstab : ∀ (i : Fin 2) (g : G), g • t i = t i → g ∈ D)
    (horb : ∀ g : G, g • t 0 ≠ t 1) :
    TW D P ↔ ∀ (j : Fin 2) (s' : W), s' ∈ P j → Partners G t P s' ⊆ Skel D t := by
  constructor
  · rintro hTW j s' hs' u ⟨i, g, s, hs, hgs, rfl⟩
    exact ⟨g, hTW i j s s' hs hs' g hgs, i, rfl⟩
  · intro hP i j s s' hs hs' χ hχ
    obtain ⟨d, hd, k, hk⟩ := hP j s' hs' (⟨i, χ, s, hs, hχ, rfl⟩ : χ • t i ∈ Partners G t P s')
    have h1 : (d⁻¹ * χ) • t i = t k := by rw [mul_smul, hk, inv_smul_smul]
    have hik : k = i := by
      rcases i with ⟨_ | _ | n, hn⟩ <;> rcases k with ⟨_ | _ | m, hm⟩
      · rfl
      · exact absurd h1 (horb _)
      · omega
      · exfalso
        have h2 : (d⁻¹ * χ)⁻¹ • t ⟨0, hm⟩ = t ⟨1, hn⟩ := by rw [← h1, inv_smul_smul]
        exact horb _ h2
      · rfl
      · omega
      · omega
      · omega
      · omega
    rw [hik] at h1
    have h3 := hstab i _ h1
    have h4 : χ = d * (d⁻¹ * χ) := by group
    rw [h4]; exact D.mul_mem hd h3

/-- (TW∞) forces the stabiliser of every base partner into `D`; in particular no base partner has an infinite
stabiliser when `D` is finite. -/
theorem stab_le_of_tw (D : Subgroup G) (P : Fin 2 → Set W) (hTW : TW D P) {i : Fin 2} {s : W} (hs : s ∈ P i)
    (g : G) (hg : g • s = s) : g ∈ D :=
  hTW i i s s hs hs g hg

/-- A base partner with a symmetry outside `D` refutes (TW∞). -/
theorem not_tw_of_stab (D : Subgroup G) (P : Fin 2 → Set W) {i : Fin 2} {s : W} (hs : s ∈ P i)
    {g : G} (hg : g • s = s) (hgD : g ∉ D) : ¬ TW D P :=
  fun hTW => hgD (stab_le_of_tw D P hTW hs g hg)

/-- Two representations `w = g • s = g' • s'` (`s ∈ P i`, `s' ∈ P j`) whose "frames" `g⁻¹`, `g'⁻¹` differ by an element
outside `D` refute (TW∞).  This is exactly what the twinf frame test looks for. -/
theorem not_tw_of_two_partners (D : Subgroup G) (P : Fin 2 → Set W) {i j : Fin 2} {s s' w : W}
    (hs : s ∈ P i) (hs' : s' ∈ P j) {g g' : G} (h1 : g • s = w) (h2 : g' • s' = w) (hD : g'⁻¹ * g ∉ D) :
    ¬ TW D P := by
  intro hTW
  apply hD
  apply hTW i j s s' hs hs'
  rw [mul_smul, h1, ← h2, inv_smul_smul]

/-- Under (TW∞) all representations of one word give one left `D`-coset (the frame is a function of the word);
restated from Round 37 `frames_agree` in the present notation. -/
theorem frame_unique_of_tw (D : Subgroup G) (P : Fin 2 → Set W) (hTW : TW D P) {i j : Fin 2} {s s' w : W}
    (hs : s ∈ P i) (hs' : s' ∈ P j) {g g' : G} (h1 : g • s = w) (h2 : g' • s' = w) : g'⁻¹ * g ∈ D :=
  by_contra fun h => not_tw_of_two_partners D P hs hs' h1 h2 h hTW

/-- **Finiteness per class.**  Under (TW∞), the base partners lying in the `G`-orbit (Aut-class) of one base partner `s`
are `D`-translates of `s`.  This is the "at most `|D|` normal-frame partner words per class" statement of §3. -/
theorem orbit_inter_subset_of_tw (D : Subgroup G) (P : Fin 2 → Set W) (hTW : TW D P) {i j : Fin 2} {s : W}
    (hs : s ∈ P i) : P j ∩ MulAction.orbit G s ⊆ Set.range (fun d : D => (d : G) • s) := by
  rintro s' ⟨hs', hor⟩
  obtain ⟨g, hg⟩ := MulAction.mem_orbit_iff.mp hor
  exact ⟨⟨g, hTW i j s s' hs hs' g hg⟩, hg⟩

/-- Consequently, if `D` is finite, every Aut-class meets `P 0 ∪ P 1` in finitely many words, so the skeleton-adjacent
states of each class have finitely many normal-frame lengths (a non-effective a priori bound for each `WL ≤ c₀`). -/
theorem orbit_inter_finite_of_tw (D : Subgroup G) [Finite ↥D] (P : Fin 2 → Set W) (hTW : TW D P) {i j : Fin 2}
    {s : W} (hs : s ∈ P i) : (P j ∩ MulAction.orbit G s).Finite :=
  (Set.finite_range _).subset (orbit_inter_subset_of_tw D P hTW hs)

end Abstract

section Lines

/-- `D` in E562's literal frame (`(a, b, c, d)` = [[a, b], [c, d]]), as in Round 37 `BridgeBFU.Dlist`. -/
def Dlist : List (ℤ × ℤ × ℤ × ℤ) :=
  [(-2, 1, -3, 1), (-2, 1, -3, 2), (-1, 0, -3, 1), (-1, 0, 0, -1), (-1, 1, -3, 2), (-1, 1, 0, 1),
   (1, -1, 0, -1), (1, -1, 3, -2), (1, 0, 0, 1), (1, 0, 3, -1), (2, -1, 3, -2), (2, -1, 3, -1)]

/-- matrix times column vector -/
def mv (m : ℤ × ℤ × ℤ × ℤ) (v : ℤ × ℤ) : ℤ × ℤ := (m.1 * v.1 + m.2.1 * v.2, m.2.2.1 * v.1 + m.2.2.2 * v.2)

/-- sign normalisation of a nonzero vector (first nonzero entry positive) -/
def pn (v : ℤ × ℤ) : ℤ × ℤ := if v.1 < 0 ∨ (v.1 = 0 ∧ v.2 < 0) then (-v.1, -v.2) else v

/-- The `D`-orbit of the line of `ab r₀ = (1, 2)` is `{(1,2), (1,1), (0,1)}`, and that of `ab s₀ = (-1,-1)` is the same
set of three lines.  Since `|D| = 12` and `D ∩ μ(Stab t i)` has order 4 (Lemma S), `D • t i` has at most three members, and
the three images have pairwise different abelianisation lines, so `D • t i` consists of exactly three cyclic words. -/
def L3 : List (ℤ × ℤ) := [(1, 2), (1, 1), (0, 1)]

theorem orbit_line_card :
    (Dlist.all fun m => L3.contains (pn (mv m (1, 2)))) = true ∧
    (L3.all fun v => Dlist.any fun m => pn (mv m (1, 2)) == v) = true ∧
    (Dlist.all fun m => L3.contains (pn (mv m (-1, -1)))) = true ∧
    (L3.all fun v => Dlist.any fun m => pn (mv m (-1, -1)) == v) = true := by
  decide

end Lines

end ACResearch.Round38.TwInf

#print axioms ACResearch.Round38.TwInf.tw_iff_partners
#print axioms ACResearch.Round38.TwInf.stab_le_of_tw
#print axioms ACResearch.Round38.TwInf.not_tw_of_stab
#print axioms ACResearch.Round38.TwInf.not_tw_of_two_partners
#print axioms ACResearch.Round38.TwInf.frame_unique_of_tw
#print axioms ACResearch.Round38.TwInf.orbit_line_card
#print axioms ACResearch.Round38.TwInf.orbit_inter_subset_of_tw
#print axioms ACResearch.Round38.TwInf.orbit_inter_finite_of_tw
