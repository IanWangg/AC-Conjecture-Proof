# Research round 28 plan

2026-12-13. This is the fifth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but **no** `ulimit`, because oleans are memory-mapped.

The starting point is the [Round 27 synthesis](round-27.md).

## What Round 27 settled

- **Quotients of AK(3).** An obstructing φ: F₂ ↠ Q needs Q^ab ≅ ℤ² (Theorem V, Lean). It must also survive the Baumslag–Gersten coordinate (Theorem BG, Lean) and the BS(3,4) coordinates in every automorphic frame.
  - The towers ⟨bᵐ⟩, ⟨cᵐ⟩, ⟨(x³y⁻⁴)ᵐ⟩ and ⟨[x²,y²]ᵐ⟩ are closed for all m, as are 22 of the 30 F₂″ tower classes of length ≤ 22.
  - Open: the F₂″ towers of 8 classes in 5 Aut-orbits. Representatives: XXYYxyyxYXXyxYYXyxxy, XXXYYxxyyxYXYXXyyxxYxy, XXXYYxyXyxxxYXXYXyxxxy, XXXYYxyxyxYXXYXyyxxYxy, XXXYYxyyxxYXXYXyyxYxxy.
  - Coordinates with residually finite cokernel provably cannot close these towers.
- **Chirality.**
  - Twisted T(2,·) junctions are decided slope by slope: the hidden reflection depends only on the twist slope. Finiteness over all slopes reduces to hypothesis (F1′) on ℤ/P∗ℤ/Q-solutions (Theorem 4.6).
  - No escape for C4, U₁₈ᵃ or R325 at twist height ≤ 2000 or length ≤ 500.
  - The W-family (R48, U₁₇, V21, V23) is eliminated by a uniform twisted partner.
  - Order-12 candidates now: **C4, U₁₈ᵃ, R325, V20a, V20b, V20c, V22**, plus 37 order-4 classes; every candidate is listed in `research/round-27-newcand.md`. Each has a single decisive presentation.
- **State sums.**
  - Verlinde null sectors Ver_p⁺ follow the Bobtcheva–Quinn homological law on χ ≥ 1, and Fib5 and Ver₇⁺ do not lift to characteristic 0.
  - Two-label and inv3 move ideals over F_p (p ≤ 13) are complete. Some three-label charts are unfinished.
- **Hopf route.** Blind in every symmetric tensor category of moderate growth, Ver_p and Ver_{p^n} included.

## Round 28 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `finiteness` | Toward a proof that a stabiliser is finite | What exactly must be proved for Ŝ(U) to be finite for U ∈ {U₁₈ᵃ, V20a, C4}? Prove (F1′) for U₁₈ᵃ and V20a. Extend twist bases and Theorem 4.6 to T(m,·) junctions. Classify bridges, i.e. AC paths that leave the torus states. Identify the precise gap between "the family graph has finite stabiliser" and "Ŝ(U) is finite". Either close it with a proof, which would disprove ordinary AC, or show that it cannot be closed by these means. |
| `escape` | Escape hunting for the surviving candidates | For each order-12 candidate (C4, U₁₈ᵃ, R325, V20a, V20b, V20c, V22) and the order-4 survivors, search for an element of Ŝ outside the certified group. Use twisted T(2,·) partners at slopes beyond height 2000, T(3,·) and T(m,·) partners, periodic partner formulas like the W-family's, bridges through non-torus states, and the single decisive presentation directly. Prove the W-family formula for all m, and settle the period of F(4,1,c+1,c). An escape closes a candidate; a uniform non-escape theorem would be a step toward disproof. |
| `towers` | The last quotient towers for AK(3) | For the 5 open Aut-orbits of F₂″ towers ⟨Rᵐ⟩, either show φ(AK(3)) ~AC φ(x,y) for all m, or find an m and a proof that AK(3) is obstructed there, which would disprove ordinary AC. Tools: ellipticity tests for the other Baumslag-type coordinates, the 693 non-ascending Alexander-polynomial-1 coordinates, long relator-targeted searches, Newman/Dehn reduction in the hyperbolic one-relator quotient. Also look for BS- or BG-type coordinates of C4, P1 and P2. |
| `charp` | Null sectors without a characteristic-0 lift | Find, or rule out, local 3-deformation state-sum solutions over F_p (or F_p-algebras) that are not reductions of characteristic-0 solutions or of Bobtcheva–Quinn invariants. Close the unfinished three-label F_p charts, e.g. by splitting on V111111. Try to prove the self-odd constraint. Build Ver_p⁺ ⊠ Vec_G^ω, other Lie types in characteristic p, and Ver_{p^n} data, and evaluate them on Y7 and the B³ spines. A value on Y7 different from the B³ value would disprove stable AC. |
| `deligne` | Hopf and categorical invariants beyond moderate growth | Is the Hopf spine invariant blind for unimodular cocommutative Hopf algebras in Deligne's Rep(S_t), Rep(GL_t), Rep(O_t), oligomorphic (Harman–Snowden) categories, or Karoubian Rep_k(S_t) in characteristic p? Do non-reduced coefficient rings (F_p[ε]) or non-linear symmetric targets give anything new? Also audit 2025–2026 literature for new invariants of balanced presentations or 3-deformations. A value ≠ 1 on any balanced presentation of the trivial group would disprove stable AC. |

## Tools now available

- Lean 4 with Mathlib in `lean/`: Rounds 24–27 (`lean/ACResearch/Round2{4,5,6,7}/`), including:
  - `Round27/Cokernel*`: Theorem V, Theorem BG, `baumslag_gen`, the sY2 coordinate;
  - `Round27/Twisted*`: the twist lemma and matrix identities;
  - `Round27/Newcand*`: order-12 and order-4 subgroups, and stabiliser-infinite proofs.
- GAP, Singular and msolve. msolve was built in `/tmp/claude-0/s/481689775154/scratchpad/nilpotent/ext/msolve-src`, and a binary is at `/tmp/claude-0/s/481689775154/scratchpad/nullsector/bin/msolve`.
- Engines:
  - `experiments/round25_c4_orbit.cpp`;
  - `experiments/round26_families_{skeleton,junctions}.cpp`;
  - `experiments/round27_twisted_{slopes,tsearch,gbar}.cpp`;
  - `experiments/round26_qn_bfs.cpp`;
  - the `round27_cokernel_*` census and coordinate scripts;
  - the `round27_newcand_*` enumeration and filter.
- State-sum pipelines: `experiments/round2{5,6,7}_{kingtv,statesum,nogo,nilpotent,nullsector}_*`.
- Hopf pipeline: `experiments/round27_verlinde_*`.
- Coordinator verifiers: `experiments/round24_coordinator_{acverify,quotient_replay,chirality_replay}.py`.
