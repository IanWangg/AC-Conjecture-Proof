# Research round 37 plan

2026-12-14. This is the fourteenth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 36 synthesis](round-36.md).

## What Round 36 settled

- **Chirality.**
  - Every cross-family case met so far is separated by a finite quotient: all 76 + 1,361 cases of the F₃ runs, V20c and the Round 35 regression ([fthree](round-36-fthree.md)), and all 468 cases of the new torus closures (323 of them by the coordinator, `results/round36_coord_torus_undecided.txt`).
  - Lemma E (Lean core `ACResearch.Round36.TorusEnum`) enumerates torus families exactly. With it, U₁₈ᵃ, V20b, F₃, V20c, V22 and V20a close at larger bounds with nothing outside D, and every closure enters only the two base torus families of its candidate ([torus](round-36-torus.md)). The first frozen class with an infinite stabiliser (F₃, bwl 20) was decided by hand; four more at F₃ bwl 21 were skipped by the family test and are open.
  - Lemma S (Lean core `ACResearch.Round36.PeakStab`): frame rigidity is a single reflection condition. Every explored E562 family is within distance 2 of the torus skeleton. Round 35's WL peaks were a seed-cap artefact, and strict local peak reduction fails on plateaus ([peak](round-36-peak.md)).
  - (E_n) holds for every n ≥ 4 on both sides, so for every candidate E(n) only bridges can make Ŝ larger than D. C1 and C2 have no irreducible PGL(3, ℂ) image and remain undecided ([family](round-36-family.md)).
  - Consequence used below: by R28 Theorem 1.1 and (E_n), **if every T(2,·) relator AC-reachable from E(n) lies in D·{f₀, f₁} (base-family uniqueness), then Ŝ(E(n)) is finite and E(n) is a counterexample to AC** (for every n for which E(n) presents the trivial group, e.g. E562 = E(4); the open Theorem E would give all n with 5 ∤ 2n − 1). The same holds for every candidate whose base families have their T(2,·) reflections in D. So base-family uniqueness is the crux.
- **Stable route.** The cover criterion (stably trivial ⇔ some member with Γ(P′) ≅ (ℤ/2)^{∗tw}) now rests on classical theorems only. The orbifold does not determine the T-class (Theorem 3.1, modulo King). About 755,000 more low-twist tests found no candidate member that meets the criterion ([orbifold](round-36-orbifold.md)).
- **Labels.** The "SL(2,q)" targets of the quotsep scripts are GL(2,q) (Round 36 corrections).

## Round 37 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `exact` | Exact closures: infinite stabilisers, non-torus slices, larger bounds (computation + algorithms) | (1) Automate the W₀ method (McCool stabiliser, HNN / Magnus–Moldavanskii splitting, free-by-cyclic structure, Alexander-polynomial homology obstruction, at most one twist per component pair) inside `experiments/round36_torus_open.cpp`, and decide the 4 skipped classes of F₃ bwl 21. (2) Make the non-torus family search exact where the frozen word has an explicit conjugacy solution (HNN splittings, small cancellation C′(1/6)), as Lemma E did for torus families. (3) Push F₃ to bwl 22 and V20b to bwl 24–26 with exact re-entry, run the cross-family test, and separate every case with the coordinator pipeline (`experiments/round36_coord_{sepsearch.c, lowidx.g, sepcheck.py}`, `round33_bridge4_lowindex.cpp`, `round36_fthree_coversep.py`). Any element outside D becomes a certificate and eliminates the candidate. |
| `bridge` | Base-family uniqueness and peak reduction with plateaus (theory first) | Prove, for one candidate (E562 = E(4) first, or a whole family E(n)), that every AC-reachable T(2,·) relator lies in the D-orbit of the two base torus families, or prove a restricted form (all states within distance 2 of the torus skeleton; all paths of bounded excess). This would make Ŝ(E(n)) finite, i.e. a disproof, so every step must be proved or flagged. Tools: Theorem R (Lean core), Lemma S, Lemma E, R30 Theorem T, R26 keys, Round 36 peak §5 (exact gap) and §4.6 (plateau obstruction). State PR on the family graph Γ with ties allowed; test it on E562's grid with skeleton-based seeding (λ ≤ WL + 16) and decide the three excess-1 violations at bwl 30. |
| `uniform` | Uniform separation families (Lean-first) | Every cross-family case so far is separated, mostly by SL(2,5), GL(2,5) or actions of degree ≤ 9. Find k-dependent representations that separate whole recurring families at once (W2_k of `round-36-fthree.md` §2.5, the Lemma R family, the hub families, the families behind the torus track's 468 cases), as Lemma R′ does modulo a kernel. Prove them, in Lean where possible. Classify the 2,100+ separated cases by relator shape and separating group to find the shapes. |
| `census` | C1, C2 and E(n) bridges | (1) Decide C1 = (x⁴yx⁻³y, xy⁷xy⁻⁴) and C2 = (x⁵yx⁻²y, xy⁷xy⁻⁶): an own Todd–Coxeter / Felsch enumeration with ~10⁸ cosets over a cyclic subgroup, non-rigid PGL(4) families, PSL(3,q) / PSU(3,q) / other simple quotients outside PSL(2) and the rigid PGL(n) range, small cancellation or pictures. A trivial group is a new order-12 candidate (then compute its torus layers and D). (2) Bridges of E(n) uniformly in n: the frozen families met by E(5)–E(8) at fixed excess, as functions of n. (3) Theorem E (E(n) = 1 iff 5 ∤ 2n − 1) via b^{10} central in L, if time permits. |
| `stable` | The cover criterion at higher twist, and T-class normal forms (stable route) | (1) Replace the hom-count cascade by Proposition 5.2 (linear algebra on the 2^{tw} − 1 branched double covers) plus index-3 and index-4 kernels, removing node limits. (2) Push the criterion to tw 5–8 on V22 (start tw 7) and E562 (start tw 8) with long anneals/descents using a non-freeness score as energy. (3) Compute Biedenharn–Elliott normal forms of B³'s tw = 2 T-classes at caps 5–6 and compare with the candidates' normal forms (65 at tw = 2 so far, none shared at cap 4): a shared normal form with the same Γ is a T-path elimination attempt; persistent absence is a structural difference. |

## Tools now available

Everything listed in the [Round 36 plan](round-36-plan.md), plus the following.
- Lean: `lean/ACResearch/Round36/{PeakStab, TorusEnum, FThreeHub, FThreeRecPair}.lean`.
- Engines:
  - `experiments/round36_torus_open.cpp` (exact torus re-entry; `--famtest`, signatures), `round36_torus_{keycheck, runkeys, famnew, famstatus, w0_twist}.py`, `round36_torus_quotsep.g`;
  - `experiments/round36_fthree_{coversep.py, sl2fast.c, sl2search.py, covercheck.g, taucheck.py, coverage.py, recpair.py, hubcheck.py, calib.py}`;
  - `experiments/round36_peak_*` (stabiliser census, family graph, bottleneck tests);
  - `experiments/round36_family_{f1check, hyper, hypernorm}.py`;
  - `experiments/round36_orbifold_{mm.cpp, dncover.py, tclass.py, tvtclass.py, nfcompare.py, fp.g, runs.sh}`;
  - `experiments/round36_coord_{sepsearch.c, lowidx.g, sepcheck.py}` (exhaustive SL/PSL/GL(2,p) separation search, low-index separation, line-by-line certificate checker).
- Data: `results/round36_torus_{closures, famsep, f3stab, validation}.txt`, `results/round36_coord_torus_undecided.txt`, `certificates/round36_fthree_*`, `results/round36_peak_*`, `results/round36_orbifold_{searches, passes, tvtclass}.txt`.
