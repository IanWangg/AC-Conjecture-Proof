# Research round 29 plan

2026-12-13. This is the sixth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 28 synthesis](round-28.md).

## What Round 28 settled

- **Chirality.**
  - (F1′) holds for every torus family (Length Lemma), so T(2,·) junction lists are exact. U₁₈ᵃ, V20a/b/c, V22 and R325 have only their known junctions, all inside their finite groups.
  - Gap theorem: for these candidates Ŝ is finite iff every T(2,·) relator in the AC class has its reflection in D. Three layers remain open:
    - (L1) T(m,·) junctions, m ≥ 3;
    - (L2) uniformity over C4's families;
    - (L3) bridges through non-torus states.

    Certified escapes of E59, E120 and E334 cross non-torus states, and each leaves a T(3,4) family.
  - The W-family escape holds for every m.
  - F(4,1,c+1,c) is trivial iff c ≢ 1 (mod 3), giving infinitely many D₆-candidates.
  - The m ≥ 3 branch of the new slope engine (`experiments/round28_escape_mslopes.cpp`) has a word-rebuild bug.
- **Quotients of AK(3).**
  - The five open F₂″ tower orbits close at m = 2 (Lean). For m ≥ 3, the tower ⟨R^m⟩ obstructs AK(3) iff an explicit pair T_m is not AC-trivial in Q_m (towers report §2).
  - Crossed-module, relation-module, Fox-calculus and Whitehead-torsion invariants cannot obstruct (Proposition H).
  - Necessary conditions (S1)–(S7).
- **Hopf invariants.** Blind whenever dim H or λ(1) is not a zero divisor, in any symmetric monoidal category over any commutative ring. Open: dim H = 0 = λ(1), e.g. in the Delannoy category.
- **Null sectors.**
  - Three labels are closed at p = 3 and p = 7: Y7 ≡ B³ for every solution over every F₃- or F₇-algebra.
  - The self-odd constraint is false in general (Rep(S₄)) but harmless.
  - Open: four or more labels.

## Round 29 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `bridges` | T(m,·) junctions and bridges for U₁₈ᵃ and V20a | By the gap theorem, Ŝ(U₁₈ᵃ) and Ŝ(V20a) are finite iff no T(2,·) relator with a wrong reflection is reachable through T(m,·) junctions or bridges. Prove Theorem A_m and extend Round 27 Theorem 4.6 to T(m,·) partners (L1), after fixing the m ≥ 3 engine. Analyse the certified bridges of E59, E120 and E334, which all leave a T(3,4) family, and search the AC classes of U₁₈ᵃ and V20a for any bridge. Either find an escape, which closes the candidate, or prove a bridge lemma that makes Ŝ finite, which disproves ordinary AC. |
| `levels` | Tower level m ≥ 3 for AK(3), and AC-equivalence in hyperbolic quotients | For each of the five orbits R, decide whether T₃ is AC-trivial in Q₃ = ⟨x,y \| R³⟩. Use higher-order flips, conjugacy tests in ⟨x,y \| v, R³⟩ and targeted searches. Run the m = 2 flip search on F₂″ classes of length 24. Independently, investigate invariants of AC classes of normally generating pairs in hyperbolic one-relator groups with torsion that go beyond homotopy-type data (Proposition H), using the theory of Andrews–Curtis groups (Gilman–Myasnikov, Borovik–Lubotzky–Myasnikov). A non-trivial T_m with proof disproves ordinary AC. |
| `family` | The infinite D₆ family and Lean formalisation | Uniform analysis of F(4,1,c+1,c), c ≢ 1 (mod 3): torus skeleton, T(5,·)/T(2,·) chains and T(3,4) connections, uniformly in c. Is there a uniform escape (closing all of them, C4 included), or a uniform structure theorem? Formalise Theorem W (all m) and Theorem F in Lean. |
| `dimzero` | Hopf algebras with dim H = 0 = λ(1) | Classify, or construct, unimodular cocommutative Hopf algebras with dim H = 0 and λ(1) = 0 in the Delannoy category, other oligomorphic categories, and characteristic-p Rep(S_t) with t ∉ F_p. Compute Z_H on AK(3), P1, C4 and the controls for any example that is not a group object. A value ≠ 1 disproves stable AC. Otherwise prove blindness in this last case. |
| `fourlabel` | Four-label null sectors in positive characteristic | Apply the self-odd splitting to four-label charts: triv4 sign classes at p = 5, 7, and four-label sub-charts of Ver₁₁⁺. Compute integer certificates for I + (W_c − 1) + (1 − y·w₀) over ℤ to locate the primes carrying self-odd points for all p. Prove the structure theorem: every self-odd component is a fusion null sector plus decoupled sectors. Any solution with TV(Y7) ≠ TV(B³) disproves stable AC. |

## Tools now available

Everything listed in the [Round 28 plan](round-28-plan.md), plus the following.
- Lean:
  - `lean/ACResearch/Round28/FinitenessTwist.lean`: twist identities and the H₀ bound;
  - `lean/ACResearch/Round28/Towers*.lean`: m = 2 certificates, `baumslag_pq`, the BS(3,4)-type coordinate.
- Engines:
  - `experiments/round28_escape_mslopes.cpp` (exact per-slope T(m,·) engine; m = 2 validated, m ≥ 3 rebuild buggy);
  - `experiments/round28_finiteness_{gsol,lengthlemma,tmtest,bridgecheck}.py`;
  - `experiments/round28_towers_{flipsearch,flipcert,flipq,bgpq}.py`;
  - `experiments/round28_charp_{split,selfodd,identify,repg}.py` and `round28_charp_batch.sh`;
  - `experiments/round28_deligne_{hopfcheck,partition}.py`.
- Certificates:
  - bridges: `certificates/round28_finiteness_*`;
  - m = 2 towers: `certificates/round28_towers_*`;
  - W₁₁: `certificates/round28_coordinator_w11_escape_coord.json.gz`.
