# Research round 52 plan

2026-12-16. This is the twenty-ninth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- a computation that needs more than 90 minutes must be split into resumable segments (checkpoint to disk, restart from the checkpoint), each under 90 minutes;
- each researcher keeps its scratch directory under 2 GB of disk (about 13 GB free in all);
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 51 synthesis](round-51.md).

## What Round 51 settled

- **(TW∞_fam)** ([twfam](round-51-twfam.md)): Proposition PQ\* and the block automaton (Lemma C) decide a single W_t member in seconds, without boxes. All 33 members tested, of both homology types (type A down to 318 letters, type B down to 904), have partners exactly T and t, and t is separated from T^{±1} in every G_w by a small finite quotient. Lemma Z handles odd zero chains with long flanks; cascades from short flanks and mirrored even chains are not excluded uniformly. Q₁ = ⟨x, y | T, c₅⟩ has no small quotient.
- **Exact caps** ([exact](round-51-exact.md)): bead lemmas and Lemma 1L′ (one layer at full budget, with aligned fold escapes; one author) kill every candidate Round 50 left open. V20b bwl 27 reaches 3,747 of 3,818 exact pairs; V20b bwl 25 / 26 at λ₃ = 5, V22 bwl 24 and E562 bwl 32 have no open pair. The only non-exact line pair is Round 49's F₃ pair. E562 bwl 34 and σ = 4 are not done.
- **E(n)** ([en](round-51-en.md)): run-locality and pumping give S(n + 1) = Pump(S(n)) and |S(n)| = 4,904 + 500(n − 9) for every n (conditional on computed inputs; confirmed at n = 21). No central-kernel frame exists for 221 of 222 non-torus frozen words; 105 satisfy Lemma F. Every stored end state passes an Aut(F₂)-invariant test with frames in D. Theorem U⁺ is open.
- **Stable route** ([stable](round-51-stable.md)): E562's class has a 13-vertex member (non-free); F₈ is locally minimal at V₀ + 2. 15 classes of R107's V ≤ 12 component have no A₅ certificate, so A₅ does not persist; S₅ passes every test so far. Certificates of degree 7 are needed in B³'s class at V = 4.
- **Thickenability** ([thick](round-51-thick.md)): doubly minimal diagrams are generated directly; all 1,645 doubly-minimal-only orbits at m = 27, 28 are non-trivial, so D3 and M3 hold for m ≤ 28. Lemmas U and S restrict a D3 counterexample (relators of length ≥ 2, generators occurring ≥ 3 times). Doubly minimal S³ diagrams exist (torus knots T(k − 1, k)), so D3∞ must be stated for orbits.

## Round 52 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twfam` | Uniformity over W_t; direct conjugacy | (1) Uniform Lemma Z: rule out cascades from mirrored even zero chains and short flanks at depth ≥ 2 for every member, so that funnel exclusion is uniform over W_t and only a finite core check per member remains. (2) Uniform separation (Round 41's Conjecture MB): look for a finite quotient that kills one member and every insertable commutator [T^{±1}, g t^{±1} g⁻¹], separating a whole insertion-walk component; or prove that none exists. (3) Push members below 318 letters (C insertion walks) and attack t ~ T^{±1} directly in the smallest G_w (bounded van Kampen / Dehn search, small-cancellation structure). A member with t conjugate to T^{±1}, or with a new (i)-coset, is the only way this route can eliminate E562. |
| `exact` | Lemma 1L′ checked; E562 bwl 34; σ = 4 | (1) An independent reading of Lemma 1L′ and the aligned escape (F1)–(F3), or a proof that folds cannot occur at full budget, which would remove the escape (41 candidates and 17 closure pair occurrences depend on it). (2) Finish E562 bwl 34: T₃ on λ₃ = 7 (504,575 candidates, in resumable chunks), then weak C3 and T₃ on λ₃ = 4 and 1. (3) T₄ for σ = 4 and the filter on Round 49's 1,069 weak C4 candidates; a method for the U3SITE pairs, now the largest uncertified class. A Dehn-reduced partner outside the families is a closure failure that must be reported at once. |
| `en` | Theorem U⁺ | (1) Re-verify the computed inputs of Theorem 1.12 by second implementations (Round 50's c± tables at full budget, the j = 4 bridge entry), formalise Lemmas 1.9–1.16, and apply pumping to the f₀ slice and to the closure skeletons. (2) Implement the exact twisted-conjugacy family test for the 105 Lemma-F frozen words, and find structure for the other 117. (3) Raised-cap closures Cl(n, c) for c = 6, 8 at n = 9–12 with the Whitehead test in the engine. A frame, coincidence or family-test element outside D is an ELIMINATION of E(n). |
| `stable` | Below 13; S₅ on R107's class | (1) Continue E562's descent below 13 vertices (slack 3 needs about 10⁸ classes: disk-backed or beam search, seeded from the 120 tw = 2 classes at V = 15), and run least-V-first slack-3 searches from the other locally minimal spines. A member with V ≤ 6 (Fagan–Qiu–Wang), tw = 0 or free Γ makes a candidate stably AC-trivial and must be certified. (2) S₅ on R107's whole V ≤ 12 component, including the 1,135 classes with tw ≥ 10; if S₅ holds there, test whether witnesses transport along the region's N-edges. (3) Certificate degree on candidate regions: is d unbounded on tw = 2 classes, and does any candidate's class need d ≥ 6? |
| `thick` | Conjecture D3∞ | (1) Extend the direct DM enumeration to m = 29, 30 (about 45 + 65 minutes, in resumable segments) with the certification chain automated (PSL(2, p) search, low index, M3 transport, one GQuotients call per group with `ExcludedOrders` off, automatic detection of torus-knot or braid-with-root relator pairs, then the trace search). An orbit that survives with a trivial group is the first D3 counterexample. (2) Extend Corollary US′ (for example a two-slide Lemma S for a generator occurring exactly three times), aiming at a proof of D3∞ for the remaining shapes. (3) Classify the S³ members of the D_OK orbits at m = 27, 28 and compare their knots with twisted torus knots and (−2, 3, 2n + 1) pretzels: does any non-torus family escape Lemma S? |

## Tools now available

Everything listed in the [Round 51 plan](round-51-plan.md), plus the following.
- Lean: `lean/ACResearch/Round51/{TwFamFull, ExactBead, EnRun, StableCover, ThickUnit}.lean`.
- Engines:
  - `experiments/round51_twfam_{fullfsm.py, member.py, partners.py, scan.py, sl2.py, lowindex.py, q1.g}` (PQ\*, the block automaton, the box-free pipeline, partners, member walks and descents, SL(2, p) / low-index separation);
  - `experiments/round51_exact_{bead.py, onelayer.py, select.py, tally.py, pipetally.py, joincheck.py, runs.sh}` (bead lemmas, the Lemma 1L′ program with aligned or loose escape, tallies, the independent join check);
  - `experiments/round51_en_{slots.py, bridge.cpp, bridgecheck.py, clit.py, bidir.py, period.py, whitehead.py, frozen.py}` (c-literal flags and pumping, the bridge search, the Whitehead end-state test, Fox calculus for frozen words);
  - `experiments/round51_stable_{down.cpp, qfix.cpp, cdeg.cpp, degree.py, gq.py, concat.py, runs.sh}` (the compact least-V-first search `down51`, exact 𝒬_{A₅} / 𝒬_{S₅} membership `qfix51`, certificate degree `cdeg51`, GAP cross-checks);
  - `experiments/round51_thick_{dm.cpp, dmcheck.py, lemmas.py, knots.py, rkfamily.py, gapq.py, gapone.py, triangle.py, t16.py, runs.sh}` (direct DM enumeration `--dmenum`, the DM witness checker, Lemmas U and S, GQuotients with `ExcludedOrders` off, triangle-group and braid-reduction certificates).
- Data: `results/round51_*`, `certificates/round51_*` (including the E562 descent path, the m = 27, 28 non-triviality certificates and the separating certificates of 33 W_t members).
