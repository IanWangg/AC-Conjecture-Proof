# Research round 25 plan

2026-12-13. This is the second disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged. The starting point is the [Round 24 synthesis](round-24.md).

## What Round 24 settled

- AK(3) is **not** publicly established to be stably AC-trivial, so AK(3) remains a candidate for both conjectures. MMS02 Theorem 1.4 is false as printed.
- Lean-verified: no finite, solvable, virtually solvable or simple quotient obstructs any balanced presentation of the trivial group on two generators. A quotient obstruction needs an infinite just-obstructing quotient. Virtually free groups, triangle groups and ⟨x,y | [x,y]ⁿ⟩ (n ≤ 7) do not obstruct AK(3).
- Ŝ(C4) = GL₂(ℤ) ⇔ (x⁵y², xyxyxyxYXY) ~AC C4. A negative answer disproves AC. Quotients cannot decide this (Lean).
- No known 3-deformation invariant finer than simple homotopy type exists. King's ideal Turaev–Viro invariants are the only unreduced candidates, and they have never been evaluated on an AK(3) spine.

## Round 25 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `kingtv` | King's ideal Turaev–Viro invariants | Does tv_F separate the Fagan–McCammond 7-vertex AK(3) fake surface from special spines of the 3-ball and spines of AC-trivial presentations? By King's Theorem 13 (special polyhedra with at least two vertices), a separation disproves stable AC. |
| `statesum` | New state-sum solutions of the 3-deformation moves | Are there solutions of the generating-move equations (T, N, L̃) over small label sets and finite or non-reduced rings that escape the Bobtcheva–Quinn reduction, and do they separate the AK(3) spine? |
| `c4` | The decisive C4 question | Is (x⁵y², xyxyxyxYXY) AC-equivalent to C4? Is R325 AC-equivalent to its mirror image? A found path closes the route; an invariant proving inequivalence disproves AC. |
| `towers` | Quantitative quotient towers | How do exact AC distances in E's 2-group tower and in congruence towers of residually finite hyperbolic groups compare for AK(3), C4 and length-matched trivial controls? Is Q₈ = ⟨x,y \| [x,y]⁸⟩ an obstructing quotient? |
| `crossed` | Stable-route theory | Does any Q\*\*-invariant (3-deformation) finer than simple homotopy type exist for some group? Leads: non-abelian torsion of free crossed modules after stabilization, Barmak's pair at the Q\*\* level, Quinn's s-moves. |

## Tools now available

- Lean 4 with Mathlib in `lean/`. The Round 24 framework (`lean/ACResearch/Round24/LeanMoves.lean` etc.) provides AC moves, ACEquiv, obstruction, stabilization, the quotient principle and decide-based certificate checkers.
- GAP (`gap`) and Singular (`Singular`), installed through apt.
- Coordinator verifiers `experiments/round24_coordinator_acverify.py`, `..._quotient_replay.py` and `..._chirality_replay.py`.
