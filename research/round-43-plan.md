# Research round 43 plan

2026-12-14. This is the twentieth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- a computation that needs more than 90 minutes must be split into resumable segments (checkpoint to disk, restart from the checkpoint), each under 90 minutes;
- each researcher keeps its scratch directory under 6 GB of disk;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 42 synthesis](round-42.md).

## What Round 42 settled

- **(TW∞_fam)** ([twfam](round-42-twfam.md)): Proposition MB′ (Lean) reformulates Conjecture MB; certification is upward-closed, and no relative p-central cover tested certifies; every quotient tested has a member with cyclic quotient (Conjecture MC). If T = t in G_w for a member w, then w is primitive (E562 would be AC-trivial). Claim 7′ holds on Γ = ⟨T_P, L₂, R_P⟩; μ(Σ) = Γ is now a question about Nielsen classes of pairs (x^A, y^B) in G_P.
- **Exact closures** ([exact](round-42-exact.md)): V20b bwl 27's family test is done (2,432 FAMOPEN cases separated, INFSTAB decided, HUBOPEN complete). Two gaps remain: the frame-coincidence checks of the last 23,992 BFS nodes, and 2 P3 components that join a partner only at cap 28. The ladder excess reaches 2m (the bound 2m − 1 is false); Proposition L′ (Lean core).
- **Collapse** ([kfree](round-42-kfree.md)): Q8, Q9, Q107 are separated for every K ≥ 2 (SU(3) K-free surfaces; Lean trace obstruction), and so are 17 of the 18 lifted NOSHAPE families; family 9 is open. The large-K grids rest on one implementation.
- **E(n) and C1** ([en](round-42-en.md)): Theorem H: linear representations cannot show ord q = ∞ in H₄. C1 has no non-trivial PGL(4, F) image in characteristic 0 or in 11 positive characteristics; finitely many characteristics remain, not yet identified.
- **Stable route** ([stable](round-42-stable.md)): C4 (cap 11) and R107 (cap 13) survive cap V + 2. Their components contain tw = 2 classes that match B³'s types 1,456 and 1,696 in every group invariant tested. For tw = 2 the Alexander module is N ⊕ N (proved).

## Round 43 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twfam` | μ(Σ) = Γ via Nielsen classes in G_P; Q2 beyond g = 1 (theory first) | (1) Prove Zieschang-type peak reduction for generating pairs of G_P = ⟨x, y \| x^P = y⁻²⟩ (P = 5, 7), giving μ(Σ) = Γ and hence Claim 7′ and a computable list of second partners; or find an explicit Nielsen path from (x⁶, y⁵) or (x⁻⁴, y⁻³) to (x, y), a new (TW∞) coincidence. (2) Q2 for short conjugators g: classify the one-relator quotients of J_g = ⟨x, y \| gTg⁻¹ = t⟩ with H₁ = ℤ. A member w with t ~ T^{±1} in G_w eliminates E562 and must become a full certificate. (3) MB/MC: the central case of the chief-factor induction. |
| `exact` | Close V20b bwl 27; Theorem DR beyond P3 (computation + proofs) | (1) Make the phase-1 BFS resumable (dump and restart), finish it in segments under 90 minutes, and make the 2 non-exact P3 components exact (cap 28 or `--p3exact`); then phase 2 and separations for any new states. Any end state outside D or a connected FAMESC is an elimination and must become a certificate. (2) Theorem DR for C(7) ∖ P3 via an area bound and multi-layer enumeration, validated against large balls. (3) Brick-wall excess on synthetic brick walls. |
| `kfree` | Independent replay of the grids, NOSHAPE family 9, shape 7 in Lean | (1) Replay all grid certificates (Q8, Q9, Q107 and the 17 NOSHAPE families) with an independent implementation (mpmath interval arithmetic or own code; not the track's jet code). (2) Family 9 with finer boxes or a different SU(3) component. (3) The shape-7 Bass–Serre theorem in Lean, as far as feasible, and the Poincaré–Miranda step modulo a stated topological lemma. |
| `en` | C1 in every characteristic; H₄ by non-linear means; B_n (computation + proofs) | (1) Find the finitely many characteristics left for C1 type (4,4,8): explicit certificates 1 = Σ cᵢfᵢ over ℚ(ζ₇₇) per orbit (Singular `lift`) or Gröbner bases over ℤ, whose denominators bound the exceptional primes; check each exceptional prime directly. Either C1 has no PGL(4) image over any field, or a concrete image must be tested against C1. (2) H₄: decide ord q by a non-linear argument (rewriting, an action on a tree or CAT(0) complex, small cancellation), or prove q has finite order. (3) The B_n family test uniformly in n. |
| `stable` | Meeting searches between the candidates and B³ (census + invariants + proofs) | (1) Bidirectional searches at cap ≥ 12 between C4's (1,456, Φ₆) classes and B³'s type-1,456 classes, and between R107's (1,696, Φ₁₀) classes and B³'s type-1,696 classes: a meeting 3-deforms the candidate to B³'s class and REMOVES it (certificate: a replayable move path). (2) The shortest type-changing passages in R107small's cap-13 component, described locally; a rule for how the type changes. (3) Conjecture 4.1 as c_s(♮^k cone RP²) ≥ k, and the V = 6 all-twisted census in resumable segments. |

## Tools now available

Everything listed in the [Round 42 plan](round-42-plan.md), plus the following.
- Lean: `lean/ACResearch/Round42/{TwFam, ExactLadder, KFreeTrace, KFreePeriodic2}.lean`.
- Engines:
  - `experiments/round42_twfam_*` (`mb.g`, `ccbattery.g` relative p-central covers, `e10cover.g`, `g1.g`, `claim7.py`, `nielsen.py`, `nielsen_acts.g`);
  - `experiments/round42_exact_{open.cpp, sepbatch.c, sepcheck2.py, drcert.py, ladder2.py, c7test.py, outbound.py, runs.sh}` (`--famfromsig`, `--hubtail`; Proposition E0 certification; batched separations);
  - `experiments/round42_kfree_*` (SU(3) K-free pipeline: `su3scan.py`, `find.py`, `aj.py`, `cert3.py`, `chart.py`, `grid.py`, `pmcheck.py`, `ivcheck.py`, `pointcheck.py`, `jetsample.py`, `nsrun.sh`, `nslift.py`);
  - `experiments/round42_en_{c1gb, c1pi, c1rigid, c1psl2, h4examples}.py` (Singular encodings, modes `char0`, `small`, `fp`, `zgb`);
  - `experiments/round42_stable_{capbfs.cpp, alexmod.py, h1cover.py, a5check.py, runs.sh}` (cap-bounded BFS with dumps and parent paths; Alexander modules; A₅ counts).
- Data: `results/round42_*`, `certificates/round42_*`.
