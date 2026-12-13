# Research round 34 plan

2026-12-13. This is the eleventh disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 33 synthesis](round-33.md).

## What Round 33 settled

- **Chirality.**
  - The frozen relators of the open bridge candidates give free-by-cyclic groups (one ascending HNN extension of F₄). Every open question is a twisted-conjugacy question h_t = k h_u φ(k)⁻¹ in a free group F_r (r ≤ 28). These are decidable in principle (BMMV 2006), but nothing is implemented.
  - Cyclic-cover quotients Q ≀ C_p refute 30 of the 63 family-length-2 candidates. 33 are open (V20b 12, V22 10, F₃ 11; `results/round33_collins_status.txt`).
  - Round 32's family-length-3 test could not see E72-type reflection imports. The new open-end frozen closure (`experiments/round33_bridge4_open.cpp`) re-finds the escapes of E72, E334 and E59, and finds nothing outside D for the six candidates up to family length 4. For family-length-1 imports with end words ≤ 30, 438 halves are open: V22 107, V20b 156, U₁₈ᵃ 37, F₃ 138 (listed in `results/round34_coord_open1.txt`). V20a and V20c have none.
  - E977's escape is −ρ of a T(2,21) relator inside the frozen family of the hub x⁴yx³y⁻²: a reflection import through a hub family. Key test H separates all 28 outside-D hub triples of the candidates.
  - E562 (order-12 local group) has no escape to cap 44 and is a new candidate. E334's second escape (hub x²yx²y⁻², hyperbolic) has no explained mechanism.
- **Quotients of AK(3).**
  - Level 4 of L22_2 is closed (Lean) through a D₁₆ mechanism in the Reidemeister–Schreier relation.
  - Level 3 of L24_53 via its best witnesses is equivalent to K₃ = ⟨a_i | a_i³, a_{i+2} = (a_i⁻¹a_{i+1})³⟩ = 1. K₃ has no PSL(2, K) image over any field and no quotient among 20 finite simple groups.
- **Stable route.**
  - A candidate is stably AC-trivial iff its 3-deformation class contains an untwisted special polyhedron (Proposition 2.1).
  - All candidates have certified spines with 8–16 vertices, and none reached tw < 2.
  - Every rank ≤ 5 five-label chart is decided. The new p = 5 solution equals c^χ Z_Fib5² when H¹(X; ℤ/2) = 0 (computed on 5,143 polyhedra; conjectured in general).

## Round 34 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twisted` | Deciding the open conjugacy questions (implementation + theory) | Decide the 33 family-length-2 candidates and the 438 FL1-open halves. All of them are twisted-conjugacy questions in free-by-cyclic groups. Two steps: (1) cheap separations, i.e. the Round 33 cyclic-cover filter on the 438, plus structured covers from Φ-invariant subspaces of the Alexander module mod q for high rank; (2) a complete decision procedure for the survivors, i.e. twisted conjugacy for automorphisms of F_r (Bogopolski–Martino–Maslakova–Ventura via fixed subgroups / Brinkmann, or Dahmani's or another published algorithm), or a guided positive search using the known abelianisation of the conjugator. A *yes* on both halves of a candidate (or on one FL1-open half) gives a certified escape and eliminates that candidate. |
| `openend` | The open-end closure as the main chirality test (computation-first) | Extend `round33_bridge4_open.cpp` with a hub-family teleport (Lemma-S partner states seeded with frames), re-entry into newly met torus families, the FL2-open shape with the Round 33 filters, and depth ≥ 5. Run it on U₁₈ᵃ, V20a, V20b, V20c, V22, F₃ and E562, with controls E72, E334 (all three escapes), E977, E59. Explain E334's second escape. Any outside-D element must become a certificate. |
| `levels` | The D₈ₖ mechanism and higher tower levels | Scan every tower (all orbits of Rounds 28–31, \|c\| ≤ 6) for the Reidemeister–Schreier shape that closed L22_2 at m = 4, and for its generalisations. Run side-B searches with Felsch on the hits, and close new levels (4, 6, 8, …) in Lean. Decide K₃, by an SL(3) trace version of Theorem P, Ree groups, or an HNN argument. |
| `stable` | Twisted cells, equivariantisation, new state sums (stable route) | Look for a 3-deformation invariant giving a lower bound on twisted cells, or show that none of the natural candidates (Stiefel–Whitney-type, ℤ/2-cohomology of the thickening data, quadratic forms on the "twist" chain complex) can work. Prove the Fib5² identity (equivariantisation for King solutions). Extend the census to rank 6, non-commutative and non-multiplicity-free data, and evaluate anything new on C4 and the reduced spines. Push the exhaustive (V, tw) components. |
| `e562` | E562 and the next candidates | Give E562 the full candidate treatment: Theorem-T teleports of both families, the junction census, Lemma-D family-length-1 and 2 tests, FL1-open imports, a certified special spine, Fib5/Ver₇⁺ state sums. Then search the census at lengths 29–32 for more trivial-group classes outside the F family whose torus families are all T(2,·) with order-12 local group, and test each for escapes. A certified escape eliminates a class; an un-eliminated one becomes a candidate with its bounds. |

## Tools now available

Everything listed in the [Round 33 plan](round-33-plan.md), plus the following.
- Lean: `lean/ACResearch/Round33/CollinsV20b.lean` (Lean template for a permutation refutation), `E977CorS.lean`, `LevelsL222m4Cert.lean`, `LevelsR33.lean` (`level4_L222`).
- Engines:
  - `experiments/round33_collins_{fbc.py (fibration, level-2 test, certificate writers), ccsearch.cpp (cyclic-cover search), cccheck.py, cccheck.g, status.py, tcs.py (heuristic twisted-conjugacy search), asc.py}`;
  - `experiments/round33_bridge4_{open.cpp (open-end closure, FL1-open / FL2-open), fl2.cpp, lowindex.cpp, pathcheck.py, endcheck.py, permsep.py}`;
  - `experiments/round33_e977_{hubtest.py (key test H), hubnorm.py, frozenbfs.py, reflcert.py (reflection certificates), partners.py, quotsep.g, permcheck.py, homcount.py}`;
  - `experiments/round33_levels_{felsch.cpp, felschscreen.py, l222deriv.py, lean_gen.py, rsshape.py, tracemap.py, periodic.g}`;
  - `experiments/round33_stable_{mm.cpp (fast Matveev engine), mmcheck.py, pathverify.py, chart.py, newpoint.py, compare.py}`.
- Data:
  - `results/round33_collins_status.txt` (33 open family-length-2 candidates);
  - `results/round34_coord_open1.txt` (the 438 open FL1-open halves, one line each, with the matrix R);
  - `results/round33_stable_spines_small.json` (reduced spines);
  - `results/round33_e977_e562.txt` (E562 data).
