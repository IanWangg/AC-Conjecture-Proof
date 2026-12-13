# Research round 26 plan

2026-12-13. This is the third disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged. The starting point is the [Round 25 synthesis](round-25.md).

## What Round 25 settled

- **King's ideal Turaev–Viro invariants** do not separate the Fagan–McCammond AK(3) fake surface Y7 from the 3-ball class.
  - The test is exact for \|F\| ≤ 2 and for F = {−1,0,1}. For F = {0,1,2} it holds in every weight-specialised component computed.
  - Every component tested is reduced, so King's coset reduces to finitely many numerical state sums (proved, with a Lean core).
  - The numerical solutions found are homomorphism counts into Z/2, Z/3 and S₃.
- **Local state sums.** For two labels, every solution over every commutative ring is blind on contractible special polyhedra. Four three-label fusion ansätze are blind too.
- **C4.** Closed framed searches find only D₆ in Ŝ(C4) through canonical length 32, and only G₃₂₅ for R325 through length 30. Ŝ(C4) = D₆ iff every hidden reflection in C4's class lies in D₆.
  - The "torus triangle" is constant on C4's class iff Ŝ(C4) = D₆. It is not a general invariant, since it fails on C3 and AK(3).
  - There are new candidates U₁₇ = (xxxyXYXy, xyyyyxYYY) and U₁₈ᵃ = (xxxyXXy, xyyyyyyxYYY), each with a Lean-proved order-12 stabiliser subgroup.
- **Quotients.** AK(3) is AC-trivial in ⟨x,y | b⁶⟩ and ⟨x,y | c⁴⟩.
  - Q₈ has no path up to cap 28, and a Qₙ search with cap ≤ 2n is a free-group search.
  - Finite-quotient distance towers show no separation, and no monotone function separates inside a finite quotient.
- **Crossed modules.** A crossed module over a free group is a fibre product, so there is no non-abelian torsion. s-moves are invisible to linear, crossed-module and quotient data.

## Round 26 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `nilpotent` | Non-reduced structure of King's quotient | Does any CRT component of King's ideal (weight-free, F = {−1,0,1}, {0,1,2}, \|F\| = 4 under fusion ansätze) have embedded primes or nilpotents, and does Y7 differ from B³ (or Y9 from B³) there? A difference disproves stable AC. |
| `nogo` | No-go theory for numerical state sums | Is every field-valued solution of the local 3-deformation move equations a homotopy invariant (homomorphism counts into a finite group), as observed so far? Includes labels with a non-trivial involution (oriented sheets) and statesum's Conjecture 6. A counterexample solution is a candidate invariant; a proof closes the reduced case. |
| `families` | Frozen-family search for chirality candidates | Is the torus triangle constant on the AC class of C4, U₁₇, U₁₈ᵃ or R325? Build the frozen-family graph, classify the bridge orbits, try to prove invariance for the cleanest class, and push C4 to cap 33. A proof disproves ordinary AC; a path outside D₆ closes that candidate. |
| `qn` | Q₈ and relator-targeted quotient search | Is Q₈ = ⟨x,y \| [x,y]⁸⟩ (or ⟨x,y \| b⁷⟩) an obstructing quotient for AK(3)? Use disk-backed tables (cap ≥ 29) and a search that targets relator runs of length > 2n. An obstruction disproves ordinary AC. |
| `routes` | Literature and route audit | What does 2025–2026 work (AC, 3-deformation, Beliakova–De Renzi and Bobtcheva–Piergallini 4-dimensional 2-handlebody invariants, machine-learning candidate lists) offer? What can invariants of 4-thickenings prove about spines? The track also updates the candidate table (AK(3), C4, U₁₇, U₁₈ᵃ, R325) with public status. |

## Tools now available

- Lean 4 with Mathlib in `lean/`, with the Round 24 framework (`lean/ACResearch/Round24/`) and the Round 25 files (`lean/ACResearch/Round25/`: crossed-module fibre product, CRT splitting, reduced-ideal lemmas, C4 survey stabilisers).
- GAP and Singular. The Round 25 King and state-sum pipelines are `experiments/round25_kingtv_*` and `experiments/round25_statesum_*`. The fake-surface data clone is at `/tmp/claude-0/s/481689775154/scratchpad/statesum/ext/fake-surfaces`.
- The C4 engine `experiments/round25_c4_orbit.cpp`. Its checkpoints are in `/tmp/claude-0/s/481689775154/scratchpad/c4/`.
- The towers engine `experiments/round25_towers_qsearch.cpp`.
- Coordinator verifiers `experiments/round24_coordinator_{acverify,quotient_replay,chirality_replay}.py`.
