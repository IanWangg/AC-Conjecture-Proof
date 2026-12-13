# Research round 27

2026-12-13. This is the fourth disproof-directed round ([plan](round-27-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. **No disproof of the ordinary or stable Andrews–Curtis conjecture was found.**

The round produced three kinds of result:
- **Quotients of AK(3).** Two new necessary conditions, both in Lean:
  - Theorem V: an obstructing quotient must have Q^ab ≅ ℤ².
  - Theorem BG: an obstructing quotient must survive a Baumslag–Gersten coordinate.
  - Together these close every tower Round 26 left open, and ⟨x,y | [x²,y²]ᵐ⟩, for all m.
- **Chirality.** Two results:
  - The twisted torus junction, the only escape mechanism ever seen, is now decided slope by slope.
  - A census of all torus-pair presentations up to length 24 eliminates a whole family (W_m, which contains U₁₇) and leaves four new order-12 candidates.
- **Stable route.** Two more classes of invariants are shown blind or homological:
  - Hopf-algebra spine invariants in every symmetric category of moderate growth (Ver_p, Ver_{p^n} included);
  - the Verlinde null sectors of local state sums.

## Track reports

| Track | Result |
| --- | --- |
| [Twisted torus junctions](round-27-twisted.md) | **Twist-basis lemma** (proved; Lean `twist_torus`): every T(2,·) word of twist slope u is p^a q p^{−b} q in a basis adapted to u, so every T(2,·) junction is of progression type in its own twist basis. **Reflection-by-slope theorem** (proved; matrix identities in Lean): all T(2,·) partners of a frozen family with the same twist slope u have the same hidden reflection R(u,ε). Whether a partner exists at slope u is decided exactly, at every length (Theorem 3.2). **Theorem 4.6** (proved; integer steps in Lean, exhaustive Python check for 13 types): a ping-pong argument for Γ₀′ shows each Stab₀-orbit of ℤ/P∗ℤ/Q-solutions carries at most 1 partner slope (Q ≥ 3) or 4 (Q = 2). So finiteness of partner slopes reduces to one hypothesis (F1′): every solution is Stab₀-equivalent to one of bounded height. **Computed:** no escape for U₁₈ᵃ, R325 or C4's 57 known families, at every slope of twist height ≤ 2000 (all lengths), and in a theory-free search to length 500. U₁₈ᵃ has exactly its 4 known junctions, all in G₁₂. R325 has no T(2,·) partner at all. C4 has 19 partner slopes, all in D₆. U₁₇'s escape is re-found in milliseconds. Three independent routes give the same partner lists. |
| [Cokernel coordinates](round-27-cokernel.md) | **Theorem V** (Lean, `Cokernel.theoremV`): if some w with nonzero exponent-sum vector has finite order in Q, φ: F₂ ↠ Q does not obstruct AK(3). **Corollary V1** (Lean): an obstructing quotient has ker φ ⊆ F₂′, i.e. Q^ab ≅ ℤ². This closes ⟨bᵐ⟩, ⟨cᵐ⟩ and ⟨(x³y⁻⁴)ᵐ⟩ for every m (Lean). The same theorem holds for P1 and P2 (Lean). **Baumslag–Gersten coordinate:** AK(3) ~AC (s, t) with F₂/⟨⟨s⟩⟩ = BG = ⟨a,b \| [a,a^b] = a⟩ (Lean certificate, 70 moves). **Theorem BG** (Lean): if x has finite order modulo ⟨⟨φ(s)⟩⟩, φ does not obstruct. A generalized Baumslag lemma (Lean) and a second coordinate sY2 (Lean certificate, 44 moves) close **⟨x,y \| [x²,y²]ᵐ⟩ for every m** (Lean `ak3_acTrivial_x2y2`; searches had reached only m ≤ 4). 22 of the 30 classes of F₂″ towers of length ≤ 22 are closed for all m. **Census:** 93.4% of AK(3)'s 153,580 coordinates at cap 24 have residually finite cokernels. Two barrier theorems (proved) show that such coordinates cannot close F₂″ towers, which explains why only non-residually-finite coordinates like BG help. **C4** (proved): if φ(x) or φ(xy) has finite order, φ does not obstruct C4. The surviving class of obstructing quotients is cut out by conditions (S1)–(S6). |
| [Verlinde categories](round-27-verlinde.md) | **Theorem A** (proved): in every maximally nilpotent pre-Tannakian category — Vec, sVec, **Ver_p for every p**, Ver₄ — every finite unimodular cocommutative Hopf algebra gives Z_H(P) = 1 on every balanced presentation of the trivial group. **Theorem C** (proved): in such categories Z_H(P) = #Hom(π₁P, K)·det(E_P)^{N₁}, so the invariant only counts homomorphisms and reads \|H₁\|; this also explains every entry of Round 24's twisted-torsion table. **Theorem B** (proved from external theorems: Etingof–Ostrik semisimplification, Deligne, Coulembier–Etingof–Ostrik): blindness holds in **every pre-Tannakian category of moderate growth**, any characteristic, including Ver_{p^n} and Ver_{p^∞}. This proves Round 26's Conjecture 3.9 in that generality. **Computed:** explicit non-commutative Hopf algebras in Ver₅ and Ver₇, e.g. U(𝔰𝔩(L₂)) = U(L₃), and Harish-Chandra pairs, all give 1 on AK(3), P1, P2, C4, U₁₇, U₁₈ᵃ, R325 and the controls. Two independent implementations agree on 230/230 values. What is left of the Hopf route: non-moderate-growth categories (Deligne interpolation), Karoubian categories with nilpotent endomorphisms of non-zero trace, non-reduced coefficient rings, non-linear targets. |
| [Null sectors](round-27-nullsector.md) | **Verlinde null sectors Ver_p⁺** (p = 5, 7, 11, 13), built from classical SU(2) 6j-symbols mod p, satisfy all move equations exactly. For p = 5 and 7 they are reductions of SO(3) Turaev–Viro data that satisfy T, T1, L̃ but violate King's N-move, with defect of p-adic valuation exactly 1 (exact for Fibonacci). On every χ ≥ 1 test polyhedron they follow the Bobtcheva–Quinn law Z = c·\|Tors H₁\|⁻² (or 0 if b₂ > 0), so Y7 and every acyclic polyhedron take the B³ value. **Proposition 3.2′** (proved, computer-assisted): Fib5 and Ver₇⁺ are not specialisations of any characteristic-0 solution, via an exact cofactor certificate and a 7-integral Q-Gröbner basis. **Group-type null sectors** (RepS₃ mod 3, the five F₂ points) are (π₁, χ)-invariants via explicit characteristic-0 lifts. **Move ideals over F_p, p ≤ 13:** two labels and inv3 complete (no solution over any F_p-algebra, nilpotents included, separates Y7 from B³); three labels partial: (++−) and (−+−) at p ≥ 5, (−++) at p = 11, 13, and (−+−) at p = 3 exhaust memory. King's (+++): Y7 ≡ B³ over F₃ to F₁₃. The general claim "every null sector is homological at χ = 1" still rests on three unproved steps (G1–G3). |
| [New chirality candidates](round-27-newcand.md) | **Theory** (proved): for torus pairs the certified groups have order 12, 4 or 2, and a certified group containing a swap-type reflection leaves one decisive question. **Census** (computed): all pairs of torus-type relators of total length 10–24 with \|det\| = 1: 8,584 pairs, 524 Aut-classes, 65 trivial classes with finite certified group (11 of order 12, 47 of order 4, 7 of order 2). **The W-family W_m = (x³YXyXY, x y^m x Y^{m+1}) is eliminated:** a uniform twisted T(2,2m+1) partner of length 12n − 20 gives an element of Ŝ with matrix [[−1,−13],[0,1]] outside the order-12 group, for m = 2, …, 10 (certificates). This removes R48 = W₂, U₁₇ = W₃ and the new V21 = W₅, V23 = W₆. Lean proves Ŝ infinite for R48 and V21. V21 and V23 pass every filter up to partner length 100 and escape only at lengths 112 and 136. The formula for all m is conjectured. E436 also escapes; E23, E115, E222, E228 are AC-trivial. **Survivors:** V20a, V20c, V20b, V22 (order 12, Lean-proved subgroups, skeleton clean to partner length 300; V20a closed to canonical length 39 with 226,428 orbits) and 37 order-4 classes. F(4,1,c+1,c) appears trivial iff c ≢ 1 (mod 3), and keeps producing order-12 candidates. |

## Coordinator checks

- **Lean.** Every new Round 27 file compiles. Every `#print axioms` gives only `propext`, `Classical.choice` and `Quot.sound` (some theorems use fewer). There is no `sorry` and no `native_decide`.
  - `TwistedSlopes` and `TwistedChiLift`.
  - `NewcandFamily`, `NewcandSurvey`, `NewcandOrder4` (37 theorems), `NewcandR48` and `NewcandV21` (192 s; `stabV21_matrices_infinite`).
  - All ten `Cokernel*` files (`lake build` plus per-file compile; 34 axiom prints): `theoremV`, `ker_le_commutator_of_obstructs`, `CokernelBG.baumslag`, `not_obstructs_of_bg_torsion`, `ak3_acTrivial_RF`, `CokernelL20.ak3_acTrivial_x2y2`, `ak3_acTrivial_RL`, `CokernelP.ker_le_commutator_of_obstructs_P1/P2`, and others.

  The statements of `theoremV`, Corollary V1, `ak3_acTrivial_x2y2` and `stabV21_matrices_infinite` were read against the Round 24 definitions (`ACEquiv`, `stab`, `Cert.decode ak3`).
- **AC certificates** ([coordinator verifier](../experiments/round24_coordinator_acverify.py)), all `ok`:
  - newcand: E23, E115, E222 and E228 to the basis (65, 29, 153 and 71 moves);
  - newcand escape certificates for E436 (1,203 moves), R48 (949), V21 (5,885) and V23 (8,493);
  - cokernel: the BG pair (70 moves) and the sY2 pair (44 moves).

  A corrupted E23 certificate is rejected.

  For each escape certificate an independent script checked three things:
  - the endpoint is exactly φ(start) for the stated φ;
  - φ is an automorphism (Nielsen reduction);
  - the abelianized matrix ([[−1,−3],[0,1]], [[1,0],[13,−1]] and [[−1,−13],[0,1]] twice) lies outside the reference group, which has order 4 or 12 as appropriate, and some product with a group element has infinite order.

  The four elementary certificates pass the [chirality replay](../experiments/round24_coordinator_chirality_replay.py): 41,507, 50,307, 874,842 and 1,535,381 moves.
- **Quotient certificates.** All nine cokernel tower certificates replay in the [coordinator quotient replay](../experiments/round24_coordinator_quotient_replay.py): F₂″ L16/L18 classes at m = 2, [x²,y²] at m = 2, 3, 4, [x,xy] towers, and f2pp_2.
- **GAP.** V20a, V20b, V20c, V22, V21 and V23 all present the trivial group. The cokernel GAP batches (`bg_checks`, `gap_checks`) reproduce the committed outputs.
- **Twisted.** The slope engine was rebuilt from source, and the U₁₇ run at height 25 is byte-identical to the committed output. It re-finds the escape [[19,−40],[9,−19]]. The independent Python implementation (C4 slopes, height 8) is byte-identical too.
- **Verlinde.** The rerun of the value table is identical to the committed `values.json`. The second implementation agrees on 230/230 values.
- **Null sectors.**
  - `verify.py all` passes: three derivations of the equations, two state-sum implementations with 0 mismatches on 607 polyhedra, and 13 moved polyhedra invariant. A sign-flipped negative control violates T.
  - The Ver₅ and Ver₇ evaluations pass: Y7, Y3, Y5, Y9, abalone, Bing and the FQW polyhedra all give 1.
  - Proposition 3.2′ was regenerated from scratch:
    - two labels: a 16-element Q-basis, identical to the committed one; Fib5 violates 6 of the 16 elements; the cofactor certificates for W9 (denominator 30) and W10 (denominator 10) verify exactly;
    - three labels: a 503-element Q-basis, identical to the committed one; Ver₇⁺ violates 75 elements, while the liftable control RepS₃ mod 3 violates none.

## What is now ruled out, and what is left

- **Quotients of AK(3)** (ordinary route).
  - An obstructing φ: F₂ ↠ Q needs **Q^ab ≅ ℤ²** and no finite-order element of nonzero exponent sum (Lean).
  - For every automorphic frame α, the base element must have infinite order in both BS(3,4) cokernels modulo α(K). Q/⟨⟨φα(s_BG)⟩⟩ must be a non-cyclic quotient of BG, hence infinite, not residually finite and not residually solvable. The full list is (S1)–(S6) of the cokernel report.
  - Finite, solvable, virtually solvable and simple quotients never obstruct (Round 24, Lean). Coordinates with residually finite cokernel provably cannot close F₂″ towers (barrier theorems), so further progress there needs non-residually-finite coordinates such as BG.
  - Open test cases: the F₂″ towers of 8 classes of length 20–22 in 5 Aut-orbits (hyperbolic one-relator groups with torsion). Every image searched is hyperbolic for BG and sY2.
- **Chirality** (ordinary route).
  - Every escape ever seen is a twisted T(2,·) junction, now decided slope by slope. The whole W-family, D₃ type, is out.
  - Remaining candidates:
    - C4, U₁₈ᵃ and R325 (Round 25), plus the four new D₆ classes V20a, V20b, V20c and V22;
    - 37 order-4 classes.
  - None has a known escape. Proving finiteness of Ŝ for any of them would disprove ordinary AC, but needs (F1′), T(m,·) junctions and bridges.
- **Local state sums** (stable route).
  - Characteristic-0 components depend only on (π₁, χ) (Round 26).
  - The Verlinde null sectors follow the Bobtcheva–Quinn homological law on χ ≥ 1, and do not lift to characteristic 0.
  - Group-type null sectors lift.
  - Remaining room:
    - the unfinished three-label F_p charts;
    - null sectors with no Turaev–Viro-type lift (Ver_p⁺ ⊠ Vec_G^ω, other Lie types, Ver_{p^n});
    - the gaps G1–G3.
- **Hopf-algebraic (functorial 4D) invariants.**
  - Blind in every pre-Tannakian category of moderate growth.
  - Only non-moderate-growth targets (Deligne categories Rep(S_t), oligomorphic interpolation), Karoubian targets with non-zero traces of nilpotents, and non-reduced coefficient rings remain.

## Leads for Round 28

1. **Decide the order-12 survivors.** Attack V20a, the most rigid class, and C4, U₁₈ᵃ and R325 with the twisted machinery:
   - prove (F1′) for U₁₈ᵃ, by bounding cancellation in Christoffel words;
   - prove R325 has no ℤ/P∗ℤ/Q-solution, as a PSL₂(ℤ) conjugacy question;
   - extend twist bases to T(m,·) junctions and classify bridges.

   A proof that Ŝ(V20a) or Ŝ(U₁₈ᵃ) is finite would disprove ordinary AC.
2. **Close the last quotient towers for AK(3).** Build ellipticity tests for the other Baumslag-type coordinates and run them on the 5 open Aut-orbits of F₂″ towers. Mine the 693 non-ascending Alexander-polynomial-1 coordinates. Look for BS/BG-type coordinates of C4, P1 and P2. Run long AC searches on the most resistant tower.
3. **Null sectors without a characteristic-0 lift.**
   - Prove Conjecture 4.7: Verlinde null sectors are reductions of Bobtcheva–Quinn's normalised 4-thickening invariants.
   - Make the self-odd constraint a theorem, so that it locates all genuinely characteristic-p solutions.
   - Close the three-label F₇ charts by splitting on V111111.
   - Then evaluate genuinely new null sectors (Ver_p⁺ ⊠ Vec_G^ω, other Lie types) on Y7.
4. **Hopf invariants beyond moderate growth.** Decide blindness for unimodular cocommutative Hopf algebras in Deligne's Rep(S_t) and other interpolation categories, and in Karoubian Rep_k(S_t) in characteristic p.
5. **Infinite families of candidates.** Prove the W-family formula for all m, and settle F(4,1,c+1,c): trivial iff c ≢ 1 (mod 3)? Search the T(2,5/7/9) families of the survivors for periodic twisted partners beyond length 300.
