import Mathlib.GroupTheory.GroupAction.Defs
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Tactic.Group
import Mathlib.Tactic.Linarith

/-!
# Round 37, track `bridge`: what base-family uniqueness amounts to (abstract group theory)

`research/round-37-bridge.md` §6.  Three statements, all elementary, formalised so that the reductions of §6 rest on
checked arguments.

* `bfu_iff` (Proposition 6.1).  `G` acts on *families* `X` and on *AC classes* `C`; `cls` sends a family to its class,
  equivariantly; `key` is a `G`-invariant key and `torus` a `G`-invariant predicate; "Theorem T" says torus families with
  equal keys lie in one `G`-orbit.  Let `f 0, f 1` be the two base families, both in the class `c₀`, with different keys,
  whose stabilisers lie in `D ≤ Stab c₀`.  Then **base-family uniqueness** (every torus family of the class `c₀` is
  `d • f i` with `d ∈ D`) holds iff `Stab c₀ = D` and every torus family of `c₀` has a base key.
  In the application `G = GL₂(ℤ)` (Aut F₂ acts on cyclic words through it), `c₀` is the AC class of E562,
  `Stab c₀ = Ŝ(E562)` and `D` the order-12 group.
* `frames_agree` (Proposition 6.3, core step).  If every element of `G` carrying a word of `P j` onto a word of `P i`
  lies in `D` (hypothesis (TW∞)), then two representations `ψ • s = W = ψ' • s'` (`s ∈ P j`, `s' ∈ P i`) give the same
  left `D`-coset frame: `ψ⁻¹ * (ψ'⁻¹)⁻¹ ∈ D`.
* `lambda_lines` (Lemma Λ, matrix part).  For each of the twelve matrices of `D` in E562's literal frame
  (`(a, b, c, d)` = [[a, b], [c, d]]), every determinant `-1` element `m` and every `v = (p, q)` with `m v = -v` lie on
  one of the six lines `q = 2p`, `q = p`, `p = 0`, `q = 0`, `q = 3p`, `2q = 3p`.  Also: the list is closed under
  multiplication (`Dlist_mul_closed`), i.e. it is a group of order 12 (with `1` and inverses since it is finite).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round37.BridgeBFU

section BFU

variable {G X C K : Type*} [Group G] [MulAction G X] [MulAction G C]

/-- **Proposition 6.1 (abstract form).**  Base-family uniqueness ⟺ (stabiliser of the class = `D`) ∧ (key uniqueness). -/
theorem bfu_iff (cls : X → C) (hcls : ∀ (g : G) (F : X), cls (g • F) = g • cls F)
    (key : X → K) (hkey : ∀ (g : G) (F : X), key (g • F) = key F)
    (torus : X → Prop) (htor : ∀ (g : G) (F : X), torus F → torus (g • F))
    (thmT : ∀ F F' : X, torus F → torus F' → key F = key F' → ∃ g : G, g • F' = F)
    (D : Subgroup G) (f : Fin 2 → X) (c₀ : C)
    (hf : ∀ i, cls (f i) = c₀) (hft : ∀ i, torus (f i)) (hkeys : key (f 0) ≠ key (f 1))
    (hD : D ≤ MulAction.stabilizer G c₀)
    (hstab : ∀ (i : Fin 2) (g : G), g • f i = f i → g ∈ D) :
    (∀ F, torus F → cls F = c₀ → ∃ d ∈ D, ∃ i, F = d • f i) ↔
      (MulAction.stabilizer G c₀ = D ∧ ∀ F, torus F → cls F = c₀ → ∃ i, key F = key (f i)) := by
  constructor
  · intro hB
    refine ⟨le_antisymm ?_ hD, ?_⟩
    · intro g hg
      rw [MulAction.mem_stabilizer_iff] at hg
      obtain ⟨d, hd, i, hi⟩ := hB (g • f 0) (htor g _ (hft 0)) (by rw [hcls, hf 0, hg])
      have hk : key (f 0) = key (f i) := by rw [← hkey g (f 0), hi, hkey]
      have hi0 : i = 0 := by
        rcases i with ⟨_ | _ | n, hn⟩
        · rfl
        · exact absurd hk hkeys
        · omega
      subst hi0
      have h1 : (d⁻¹ * g) • f 0 = f 0 := by rw [mul_smul, hi, inv_smul_smul]
      have h2 := hstab 0 _ h1
      have h3 : g = d * (d⁻¹ * g) := by group
      rw [h3]; exact D.mul_mem hd h2
    · intro F hF hc
      obtain ⟨d, hd, i, rfl⟩ := hB F hF hc
      exact ⟨i, hkey d (f i)⟩
  · rintro ⟨hS, hK⟩ F hF hc
    obtain ⟨i, hi⟩ := hK F hF hc
    obtain ⟨g, hg⟩ := thmT F (f i) hF (hft i) hi
    have hgs : g ∈ MulAction.stabilizer G c₀ := by
      rw [MulAction.mem_stabilizer_iff]
      calc g • c₀ = g • cls (f i) := by rw [hf i]
        _ = cls (g • f i) := (hcls g (f i)).symm
        _ = cls F := by rw [hg]
        _ = c₀ := hc
    rw [hS] at hgs
    exact ⟨g, hgs, i, hg.symm⟩

/-- The direction used most: base-family uniqueness forces `Stab c₀ = D`. -/
theorem stab_eq_of_bfu (cls : X → C) (hcls : ∀ (g : G) (F : X), cls (g • F) = g • cls F)
    (key : X → K) (hkey : ∀ (g : G) (F : X), key (g • F) = key F)
    (torus : X → Prop) (htor : ∀ (g : G) (F : X), torus F → torus (g • F))
    (thmT : ∀ F F' : X, torus F → torus F' → key F = key F' → ∃ g : G, g • F' = F)
    (D : Subgroup G) (f : Fin 2 → X) (c₀ : C)
    (hf : ∀ i, cls (f i) = c₀) (hft : ∀ i, torus (f i)) (hkeys : key (f 0) ≠ key (f 1))
    (hD : D ≤ MulAction.stabilizer G c₀)
    (hstab : ∀ (i : Fin 2) (g : G), g • f i = f i → g ∈ D)
    (hB : ∀ F, torus F → cls F = c₀ → ∃ d ∈ D, ∃ i, F = d • f i) :
    MulAction.stabilizer G c₀ = D :=
  ((bfu_iff cls hcls key hkey torus htor thmT D f c₀ hf hft hkeys hD hstab).1 hB).1

end BFU

section TW

variable {G W : Type*} [Group G] [MulAction G W]

/-- **Proposition 6.3 (core step).**  Under (TW∞), two representations of the same non-torus word `W` as images of base
partners give the same left `D`-coset frame (`Φ = ψ⁻¹` versus `Φ' = ψ'⁻¹`). -/
theorem frames_agree (D : Subgroup G) (P : Fin 2 → Set W)
    (TW : ∀ (i j : Fin 2) (s s' : W), s ∈ P i → s' ∈ P j → ∀ χ : G, χ • s = s' → χ ∈ D)
    {ψ ψ' : G} {i j : Fin 2} {s s' w : W} (hs : s ∈ P j) (hs' : s' ∈ P i)
    (h1 : ψ • s = w) (h2 : ψ' • s' = w) : ψ⁻¹ * (ψ'⁻¹)⁻¹ ∈ D := by
  have hχ : (ψ'⁻¹ * ψ) • s = s' := by rw [mul_smul, h1, ← h2, inv_smul_smul]
  have hm := TW j i s s' hs hs' _ hχ
  have h3 : ψ⁻¹ * (ψ'⁻¹)⁻¹ = (ψ'⁻¹ * ψ)⁻¹ := by group
  rw [h3]; exact D.inv_mem hm

end TW

section Lambda

/-- `D` in E562's literal frame: `(a, b, c, d)` = [[a, b], [c, d]] (generated by ρ_E = (1,-1,0,-1),
ρ_W = (-2,1,-3,2) and -I). -/
def Dlist : List (ℤ × ℤ × ℤ × ℤ) :=
  [(-2, 1, -3, 1), (-2, 1, -3, 2), (-1, 0, -3, 1), (-1, 0, 0, -1), (-1, 1, -3, 2), (-1, 1, 0, 1),
   (1, -1, 0, -1), (1, -1, 3, -2), (1, 0, 0, 1), (1, 0, 3, -1), (2, -1, 3, -2), (2, -1, 3, -1)]

/-- 2×2 matrix product on 4-tuples. -/
def mmul (m n : ℤ × ℤ × ℤ × ℤ) : ℤ × ℤ × ℤ × ℤ :=
  (m.1 * n.1 + m.2.1 * n.2.2.1, m.1 * n.2.1 + m.2.1 * n.2.2.2,
   m.2.2.1 * n.1 + m.2.2.2 * n.2.2.1, m.2.2.1 * n.2.1 + m.2.2.2 * n.2.2.2)

/-- The twelve matrices form a multiplicatively closed set (hence, being finite and containing `1`, a group). -/
theorem Dlist_mul_closed : ∀ m ∈ Dlist, ∀ n ∈ Dlist, mmul m n ∈ Dlist := by decide

/-- **Lemma Λ, matrix part.**  The `-1`-eigenvectors of the determinant `-1` elements of `D` lie on six lines:
`(1,2)`, `(1,1)`, `(0,1)` (class A: ρ_E, ρ_W, ρ₃) and `(1,0)`, `(1,3)`, `(2,3)` (class B: their negatives). -/
theorem lambda_lines : ∀ m ∈ Dlist, ∀ p q : ℤ, m.1 * m.2.2.2 - m.2.1 * m.2.2.1 = -1 →
    m.1 * p + m.2.1 * q = -p → m.2.2.1 * p + m.2.2.2 * q = -q →
    (q = 2 * p ∨ q = p ∨ p = 0 ∨ q = 0 ∨ q = 3 * p ∨ 2 * q = 3 * p) := by
  intro m hm p q hdet h1 h2
  simp only [Dlist, List.mem_cons, List.mem_nil_iff, or_false] at hm
  rcases hm with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    simp only at hdet h1 h2 <;> omega

end Lambda

end ACResearch.Round37.BridgeBFU

#print axioms ACResearch.Round37.BridgeBFU.bfu_iff
#print axioms ACResearch.Round37.BridgeBFU.stab_eq_of_bfu
#print axioms ACResearch.Round37.BridgeBFU.frames_agree
#print axioms ACResearch.Round37.BridgeBFU.Dlist_mul_closed
#print axioms ACResearch.Round37.BridgeBFU.lambda_lines
