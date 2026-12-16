# Research round 48 plan

2026-12-16. This is the twenty-fifth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- a computation that needs more than 90 minutes must be split into resumable segments (checkpoint to disk, restart from the checkpoint), each under 90 minutes;
- each researcher keeps its scratch directory under 3.5 GB of disk;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 47 synthesis](round-47.md).

## What Round 47 settled

- **(TW∞_fam)** ([twfam](round-47-twfam.md)): no funnel word of the two known members has an alternating triple (Proposition A), and the 504-member's slice 0 is done, so both members have only finitely many (i)-cosets and a |t| bound (Corollary C′, non-effective). Lemma G* makes Theorem G effective; c₅ has exactly Round 45's four (i)-cosets. All (i)-cosets found for the members lie in four core cosets; that these are all is a conjecture.
- **Exact caps** ([exact](round-47-exact.md)): Theorem S (σ ≤ 2) has a second reader with no gap, both sketched steps written out. 57 of 323 3-site pairs are certified. Round 46's σ = 3 list misses four shapes, so σ = 3 is open. 105 of the 113 non-exact non-C(7) classes of V20b bwl 27 are free-by-cyclic (Lemma F).
- **E(n)** ([en](round-47-en.md)): the f₀ slice is exactly affine for every n ≥ 9 with at most three splits. The "third torus family" was a packing overflow in the Round 40 engine; with the fix, Cl^K(n, 0) is consistent and affine for n = 9–12, 14–17. The same unguarded packing is in eleven engines.
- **Stable route** ([stable](round-47-stable.md)): Theorem C (label-holonomy parity) shows Γ(P) non-free when tw ≥ 1 and every untwisted cell is even; it reproves Conjecture 4.1 and proves Conjecture 3.4. Corollary A′'s inputs are proved. On the tw = V layer, π-angle structures do not decide freeness.
- **Thickenability** ([thick](round-47-thick.md)): genus-3 S³ diagrams with minimal reading m ≤ 18 all descend without length growth (two-conjugate steps; Lemma W and W3 for m ≤ 18); the literal rank-3 Theorem M fails at m = 12. Complete bounded stabilised walks of F₃_R107, C4, AK3 and V20b have no thickenable state.

## Round 48 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twfam` | (TW∞_fam) on W_t: effective Corollary C′ for the members, then E562's partners and the profinite question | (1) Prove that the members' (i)-cosets are exactly the four core cosets: a structural "every (i)-coset of a box is a base point" lemma, or Lemma G* certificates for every loxodromic orbit of the members' boxes (speed up `round47_twfam_xorbit.c` first; segments under 90 minutes); state the explicit \|t\|. (2) Turn the bound into a finite list of possible partners of E562 and decide each (an element of Ŝ(E562) ∖ D is an elimination, with certificate); say what remains for the whole family W_t. (3) A uniform no-triple criterion from the sign runs of εw; Lemma P's run bookkeeping in Lean. (4) The profinite question. |
| `exact` | σ = 3, the 3-site pairs, non-C(7) via free-by-cyclic structure | (1) Classify the budget-3 configurations completely (Round 46's list plus Round 47's four missing shapes), add them to DR₂^full and certify the 17,600 σ = 3 pairs of V20b bwl 27. (2) Theorem S with a defect budget shared between u and v, for the 266 3-site pairs. (3) For the 105 free-by-cyclic classes, compute the monodromy ψ and bound partners through twisted-conjugacy normal forms or Lemma H; decide the 8 classes outside Lemma F. |
| `en` | Packing audit; Theorem U⁺ symbolically; f₁'s slice | (1) Audit every closure engine of Rounds 36–43 and every stored closure the syntheses rely on for packed start words longer than 60 letters; rerun the affected ones with a guarded build and state whether any published conclusion changes. (2) Theorem U⁺: configurations for every class of Cl^K(n, 0), commuting with descent and ascent, for all n ≥ 9; a wide word store to test n ≥ 18 and n = 13. (3) An exact f₁ slice, proved exhaustive, seeded for n = 9–12. |
| `stable` | Beyond S₄-holonomy; the open tw = V rows; free classes | (1) Generalise Theorem C to other representations attached to the triangulation, aiming at rows with an odd untwisted cell (the 1 + 8 + 77 flagged tw = V rows); formalise Lemma 4.1 in Lean. (2) Decide the flagged rows and a sample of the 24,393 open V = 6 rows with certified verdicts. (3) Test whether "odd untwisted cell and no π-angle structure" characterises the free rows on V = 5, 6. |
| `thick` | W3 beyond m = 18, genus 4, deeper walks | (1) Extend the genus-3 enumeration to m = 20–22 and test W3 with wave types read from the embedding; prove W3 or report the first orbit with only wave-free diagrams. (2) An exhaustive genus-4 enumeration at small m (W4), with Ochiai's wave-free diagram as a test case. (3) Stabilised walks at slack 5–6 for C4, F₃_R107, AK3 and slack 3–4 for V20b, V22, E562; a thickenable state removes a candidate only as a stable counterexample. |

## Tools now available

Everything listed in the [Round 47 plan](round-47-plan.md), plus the following.
- Lean: `lean/ACResearch/Round47/{TwFamTriple, ExactCheck, EnDescent, StableB, StableC}.lean`.
- Engines:
  - `experiments/round47_twfam_{xorbit.c, triple.py, effc5.py, members_eff.py, slice0.sh, run.sh}` (Lemma G* certificates, alternating-triple search, the c₅ and members' effective parts);
  - `experiments/round47_exact_{wordlib, brown, u3scan, u3swap, u3flip, randdesc, rdcmp, s3cmp, synth}.py`, `round47_exact_runs.sh` (3-site certification, random-descent and swap tests, Lemma F);
  - `experiments/round47_en_{f0slice.cpp, descent.py, affine.py, missing.py, openfix.sh, clk.sh, packtest.sh}` (the fast f₀ slice enumerator, descent/ascent, the guarded engine build);
  - `experiments/round47_stable_{parity, twv, twvjoin}.py`, `round47_stable_runs.sh` (Theorem C rows, the tw = V layer);
  - `experiments/round47_thick_{g3x.cpp, acpath.py, gap3.py, permcheck.py, wavecheck.py, wavetype.py, m3check.py, runs.sh}` (genus-3 enumeration, rank-3 AC search with certificates, wave checks, the stabilised-walk engine).
- Data: `results/round47_*`, `certificates/round47_*`.
