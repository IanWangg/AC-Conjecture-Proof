# Research round 27 plan

2026-12-13. This is the fourth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged. Every heavy job must use `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time. The starting point is the [Round 26 synthesis](round-26.md).

## What Round 26 settled

- **Theorem U** (Lean, all n). If φ: F₂ ↠ Q sends [x,y] to an element of finite order, φ does not obstruct AK(3).
  - The proof runs through a coordinate: in F₂, AK(3) ~AC (C′, A) with C′ = c³x⁻¹y² and c = x⁻¹y⁻¹xy, and F₂/⟨⟨C′⟩⟩ ≅ BS(3,4).
  - So an obstructing quotient must give [x,y] infinite order modulo ⟨⟨C′⟩⟩.
- **U₁₇ is out:** Ŝ(U₁₇) is infinite (Lean).
- **C4** stays inside D₆ through closed cap 33, and **U₁₈ᵃ** inside G₁₂ through cap 36. Every escape ever observed (U₁₇, C3, AK(3)) is a *twisted* T(2,·)→T(2,·) junction inside a frozen family. Progression-type junctions are decidable and harmless for all known C4 families.
- **State sums.** King's full quotient for F = {0,1,2} gives Y7 ≡ B³ over Q, and no nilpotents were found wherever decomposable. Every characteristic-0 state-sum component found has nonzero bubble weight, so it depends only on (π₁, χ). Null-sector solutions exist only in positive characteristic (2, 3, Fibonacci mod 5, Ver₇⁺).
- **4-dimensional and Hopf route.**
  - The 4D route is a reformulation, not a disproof route.
  - A spine invariant must come from a unimodular cocommutative Hopf algebra in a symmetric category.
  - Group schemes and supergroup schemes are blind (Theorem 3.6).
  - Open: symmetric categories without a fibre functor (Ver_p, p ≥ 5; Ver_{p^n}).

## Round 27 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twisted` | Twisted torus junctions for C4, U₁₈ᵃ, R325 | Does any frozen family in the AC class of C4, U₁₈ᵃ or R325 contain a *twisted* T(2,·) partner whose hidden reflection lies outside the certified finite group? Search past partner length 150. Analyse twisted T(2,·) words in one conjugacy class of G_{P,Q} = ⟨x,y \| x^P y^Q⟩ by Bass–Serre normal forms, and try to prove there are none for U₁₈ᵃ (whose class meets only its own two families). An invariance proof disproves ordinary AC; an escape closes the candidate. |
| `cokernel` | Coordinates and necessary conditions for quotient obstructions | Generalise Theorem U. Which pairs (r, s) ~AC AK(3) in F₂ have cokernels F₂/⟨⟨r⟩⟩ for which "finite order of some element ⇒ non-obstruction" holds (metabelian, BS-type, other no-go)? Close ⟨bᵐ⟩, ⟨cᵐ⟩ and ⟨(x³y⁻⁴)ᵐ⟩ uniformly. State the exact class of quotients that could still obstruct AK(3), and test the most natural survivors. |
| `verlinde` | Hopf invariants in symmetric categories without fibre functor | For unimodular cocommutative Hopf algebras in Ver_p (p = 5, 7) or Ver_{p^n}, is the spine invariant λ^{⊗n}∘W_P∘Λ^{⊗n} equal to 1 on every balanced presentation of the trivial group? Compute it on AK(3), P1, C4 and trivial controls, or prove blindness. A value ≠ 1 on any balanced presentation of the trivial group would disprove stable AC. |
| `nullsector` | Closing local state sums in positive characteristic | Prove that every null-sector (B ≡ 0) solution of the local 3-deformation move equations is homological on χ = 1 polyhedra, or find one that is not and evaluate it on Y7. Evaluate the Ver₇⁺ and Fibonacci-mod-5 solutions on the full test set. Settle King's (+++) component for F = {0,1,2}, using W_c-charts. |
| `newcand` | New chirality candidates through the Round 26 filter | Generate balanced presentations of the trivial group of length 15–20 with finite certified stabiliser subgroups. Discard AC-trivial ones (public lists, short searches). Apply the U₁₇ filter: skeleton to partner length ≥ 150, junction census, progression check. Produce a ranked list of survivors with Lean-proved order-12 subgroups and decisive presentations. |

## Tools now available

- Lean 4 with Mathlib in `lean/`:
  - Round 24 framework (`lean/ACResearch/Round24/`);
  - Round 25 files (`lean/ACResearch/Round25/`);
  - Round 26 files (`lean/ACResearch/Round26/`): `QnUniform` (Theorem U and the BS(3,4) metabelian lemma), `FamiliesU17`, `FamiliesC4` (periodicity lemma), and the Nilpotent lemmas.
- GAP, Singular and msolve. msolve was built in `/tmp/claude-0/s/481689775154/scratchpad/nilpotent/ext/msolve-src` and may be reused.
- Engines:
  - `experiments/round25_c4_orbit.cpp` (closed framed Aut-quotient search);
  - `experiments/round26_families_skeleton.cpp` and `..._junctions.cpp` (torus skeleton and census);
  - `experiments/round26_qn_bfs.cpp` (relator-targeted quotient search).
- State-sum pipelines: `experiments/round25_kingtv_*`, `round25_statesum_*`, `round26_nogo_*` and `round26_nilpotent_*`.
- Coordinator verifiers: `experiments/round24_coordinator_{acverify,quotient_replay,chirality_replay}.py`.
