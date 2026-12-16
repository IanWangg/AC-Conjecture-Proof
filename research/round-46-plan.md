# Research round 46 plan

2026-12-16. This is the twenty-third disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- a computation that needs more than 90 minutes must be split into resumable segments (checkpoint to disk, restart from the checkpoint), each under 90 minutes;
- each researcher keeps its scratch directory under 3.5 GB of disk;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 45 synthesis](round-45.md).

## What Round 45 settled

- **(TW∞_fam)** ([twfam](round-45-twfam.md)): the Nielsen class of (a, b) in ℤ/5 ∗ ℤ/2 modulo Σ is 28 core cosets plus two funnels (Proposition F); a quasimorphism bound (Proposition Q) reduces properness on the {1, 2}-funnel to growth along finitely many Dehn-twist orbits (Theorem R); up to Γ the only inversion point is slope 5/2 (Proposition E). c₅'s (i)-cosets to depth 16 are the known ones.
- **Exact caps** ([exact](round-45-exact.md)): the defect budget (Lean) and Theorem S (sketch): for non-singular C(7) ∖ P3 diagrams with 2P₂ < n and σ ≤ 2, partners lie in DR₂ = DR₁ ∪ strips ∪ layers; 99.8 % of sampled σ ≤ 2 pairs are certified conditionally. 133 non-C(7) pairs of V20b bwl 27 are not exact at L = 27; their cap + 4 re-exploration gives 49 new FAMOPEN cases, all separated.
- **E(n)** ([en](round-45-en.md)): Theorem U's T(2,5) margin is proved for all n ≥ 12 and its family-test input computed for all n ≥ 12, so Theorem U rests only on seed completeness. The bridge lemma is equivalent to consistency of all raised-cap closures; Cl(n, 2) is one symbolic closure for n ≥ 12. K₉ is undecided after a 200-group search.
- **Stable route** ([stable](round-45-stable.md)): π-angle structures give incompressible boundaries (Theorem A), so a structure certifies non-freeness (Corollary A′); every all-twisted contractible P with all cells of ≥ 3 corners, and every one with V ≤ 6, has non-free Γ. Conjecture 2.4 (0/1 π-corner systems) would give Conjecture 4.1. 7,012 B³ members at V = 8–11 are exactly separated from the sampled candidate types.
- **Thickenability** ([thick](round-45-thick.md)): Lackenby's criterion, made an exact polynomial test via Zieschang's theorem, finds no thickenable orbit in any of 27 candidate components (12.07 M orbits); Conjecture M (every thickenable trivial-group orbit reaches (x, y) inside its own closed component) holds for all 4,004 orbits of length ≤ 14.

## Round 46 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twfam` | (TW∞_fam) on W_t: finish Corollary C′ on both funnels, then the profinite question (theory first) | (1) The {1, 2}-funnel: rule out connectors commuting with the twisted element (Lemma ℓ through the xYx/XyX cascades, or a relative potential along the axis of g), or exhibit one; prove Proposition Q with s(w) in place of s(εw). (2) The {2, 5/2}-funnel: an exact length formula for the pair (a²b, a³ba²b) and the inverting connectors b·g^j along top·R^k·S. A proof on both funnels gives the |t| bound for every member; an unbounded family of bounded length must be followed to an element of Ŝ(E562) ∖ D (certificate) or shown harmless. (3) If time remains: Round 45's unattempted Questions 2–3 (Δ = 1 members killing PSL(2, q) quotients; Conjecture MC). |
| `exact` | Theorem S in full; DR₂ at scale; the non-C(7) lines (proofs first) | (1) Write Theorem S out completely (core lemma with empty rungs, the layers, the singular case via the defect budget on beads), with the counting core in Lean, so that the conditional certificates become proved exactness through Proposition E0. (2) Port DR₂ to C++ with the length budget inside the core search; certify all 453,552 σ ≤ 2 lines of V20b bwl 27 and the E562 closures; classify σ = 3; 2-shell strip ends for 2P₂ ≥ n. (3) Non-C(7): extend the cap (+8, +12) on the 113 non-exact classes with phase 2 and separation each time; look for a C(6) replacement of the defect budget. Any end state outside D or connected FAMESC is an elimination and must become a certificate. |
| `en` | The torus-adjacent half of the bridge lemma; seed completeness (proofs + computation) | (1) BL-T as symbolic equations in ℤ/P ∗ ℤ/2: find the short members of f₀ and f₁ via Lemmas K and J; the targets are the 150 + 216 classes at height 2. (2) Seed completeness S(n) for all n via a symbolic r25orb (the bounded pair BFS in the run calculus), the last open input of Theorem U. (3) Height 4 uniformly in n (two-parameter engine, family test beyond 60 letters, the third torus family of Cl(11, 4)). A torus word with a frame outside D for some n is an elimination candidate and must become a certificate. |
| `stable` | Conjecture 2.4 and the V = 7 level; exact Q3 (proofs + computation) | (1) Prove Conjecture 2.4 (every all-twisted contractible P has a 0/1 π-corner system) by a Hall-type or discharging argument on the constraint-satisfaction form (Lemma 2.5), or find a counterexample among bigon-rich N-images (a counterexample must then be tested for freeness). (2) A full V = 7 all-twisted census with the LP and π-corner test (about 10 ms per class), extending Corollary 2.2 to V = 7. (3) Q3 with exact invariants: walks stratified by type to V = 12 against the candidates' full tw = 2 lists; a coincidence with B³'s class removes the candidate (certificate). |
| `thick` | Conjecture M; the genus-3 (stabilised) thickenability test (computation + proofs) | (1) Enumerate genus-2 Heegaard diagrams of S³ directly (band weights and twists) at relator lengths 15–30 and test Conjecture M on every resulting trivial-group orbit (does each reach (x, y) inside its own closed component?). A violation is the only rank-2 route by which Lackenby's criterion can eliminate a candidate; a proof (e.g. via Homma–Ochiai–Takahashi waves as engine moves) retires it. (2) A genus-3 test (6-vertex Whitehead graphs, Zieschang plus the parity relaxation) run on once-stabilised candidate components; a thickenable stabilisation shows the candidate stably AC-trivial (it removes it as a stable counterexample only; say so). (3) Keep the exact rank-2 test as a filter on any new component data. |

## Tools now available

Everything listed in the [Round 45 plan](round-45-plan.md), plus the following.
- Lean: `lean/ACResearch/Round45/{EnTorus, ExactStrip, ThickReduction}.lean`.
- Engines:
  - `experiments/round45_twfam_{funnel.py, funnel.c, exact.py, run.sh}` (Γ-reduction to core/funnel, funnel scans with the Proposition Q check, twist families);
  - `experiments/round45_exact_{dr2.py, census.py, nonc7.py, runs.sh}` (DR₂ enumeration, comparison with balls, conditional certification, σ census, non-C(7) extraction);
  - `experiments/round45_en_{t25nf, stabsym, lowcmp, caprsum, capsym}.py`, `experiments/round45_en_k9{,b,ctl}.g`;
  - `experiments/round45_stable_{fqwangles, anglecheck, taut01, codeangles, v7n, disctypes, regcheck, fqwcontrol, b3walk, q3compare}.py`, `round45_stable_runs.sh`;
  - `experiments/round45_thick_{test.cpp, witness_check.py, validate.py, parity_audit.py, collect.py, conjT.py, runs.sh}` (the exact rank-2 thickenability test, about 30 µs per orbit).
- Data: `results/round45_*`, `certificates/round45_*`.
