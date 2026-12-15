# Round 44 — `public` track: the public record against the programme (literature to 2026-12-15, public lists, public candidates' chirality data, the Fagan–Qiu–Wang census)

**No disproof is claimed.** Nothing public trivialises, identifies or obstructs a programme candidate. Nothing here eliminates
or separates a candidate.

**Summary.**

* **Literature to 2026-12-15 (§1; external).** arXiv API searches (§1.1) and web searches found **no relevant item after
  Buchinskiy, arXiv:2612.04029 (2026-12-02)**, so nothing is new since Round 26's sweep (2026-12-13). The SAIR public snapshot
  (generated 2026-12-15T19:40Z) is unchanged: `ac` and `stable_ac` each have 7,443 solved and 2,672 unsolved problems. Every
  copy of AK(3), AK(4), AK(5), P1, P2 and MS3 is unsolved, with 0 teams. The newest proof-track submission is from
  2026-12-01, and every submission is `partial`. Of the public repositories, only `lucasfagan/Fake-Surfaces` changed: the
  complexity-6 classification was merged on 2026-11-16. This round reads several items that earlier rounds did not cite.
  Two were read in full: Gilman–Myasnikov 2506.23031v2 (no new candidates) and Fagan–McCammond 2611.31420. The FQW
  repository text was read in full and its data parsed. The other new items were read as abstracts only (§1.2).
* **Programme candidates against the public lists (§2; computed).** 1,447,414 public presentations come from ACSolverX
  (1190MS, AC19, AC19_extended, AC1M), the AC-Solver Miller–Schupp files and SAIR `ac.jsonl`. They fall into **83,797 distinct
  Aut(F₂)-orbit keys** (minimal lengths ≤ 36). The following **occur in no public list**: the programme's candidates (C4 = F₂,
  R107 = F₃, V20a/b/c, V22, U18a, R137, R48, R325, C3, U18c, V20a-decisive), F_c (c ≤ 12), E(n) (4 ≤ n ≤ 14), B_n
  (4 ≤ n ≤ 8; B_9–B_12 exceed the key limit), C1 and C2. **No public key lies in the cap-closed Aut-quotient AC-component** of
  C4 (cap 26), R107 (28), U18a (30), V20a/b/c (32), V22 (34), R137 (28), R48 (27), C1 (34), F₈ (36), F₉ (38), E(4)–E(7) or
  E(9)–E(12) (caps 35–47). The components of R325, C3 and U18c did not close within 90 s, so their lookups are partial; they
  found no hit. Positive controls behave as expected:
  * AK(2) at cap 16 finds 19,247 public keys.
  * U18b (AC-trivial since Round 26) sits in AC19, AC19_ext and AC1M.
  * The components of AK(3), P1 and P2 find exactly their own unsolved benchmark copies.

  So **as far as these lists and the literature of §1 go, there is no public trivialisation, no public AC-equivalence to a
  known trivial presentation and no public obstruction for any programme candidate.**
* **Public unresolved presentations are not chirality candidates (§2.3; computed).** The R25 framed orbit engine recovers
  elements of Ŝ(U) ⊆ GL₂(ℤ) at small caps. They generate **all of GL₂(ℤ)** for each of:
  * AK(3) (cap 21), AK(4) (23), AK(5) (25);
  * P1 (22), P2 (22) and both MS3 forms (22);
  * Shehper et al.'s length-25 presentation P (27; engine output only). Round 24 showed P ~AC AK(3), which already
    implies Ŝ(P) = GL₂(ℤ) (§2.3).

  For C4 (cap 26) they generate only the order-12 group D. Ŝ(U) is a group, so **Ŝ(U) = GL₂(ℤ) for every public unresolved
  presentation tested**: the chirality route can never apply to them, and **none should join the programme as a
  chirality candidate**. Every recovered element was turned into an explicit AC certificate U → h(U): 161 certificates for
  AK(3), AK(4), AK(5), P1, P2 and the two MS3 forms. All of them pass the coordinator's
  `round24_coordinator_chirality_replay.py` (0 failures), and the verified matrices alone generate GL₂(ℤ).
* **The Fagan–Qiu–Wang (FQW) classification (§3; external + computed).**
  * **Census agreement.** FQW's complete tables of acyclic cellular fake surfaces of complexity ≤ 6 agree exactly with Round
    40's census for every (V, tw) with V ≤ 5, Poincaré spine included. This was checked by own parsing code that rebuilds
    every surface. Round 40's own enumeration matches FQW's corrected 2026 tables, not their 2024 tables, which miss 62
    surfaces (ERRATA).
  * **R41 reproduced a recorded public result.** Round 41's headline "every contractible special polyhedron with V ≤ 5
    3-deforms to a point" is FQW arXiv:2412.12293. Round 24 had already recorded that paper (round-24-literature §2,
    row 6). FQW's repository extends the result to complexity 6 (Corollary 1, with T/U-move certificates; external, not peer reviewed), so
    **no stable-AC candidate exists among special polyhedra with V ≤ 6** (external).
* **Conjecture 4.1 now holds for V ≤ 6 (§3.3; computed).** All 25,163 all-twisted contractible V = 6 surfaces in FQW's
  complete list have non-free Γ:
  * Python (Lemma 1.1) certifies 21,015 at index 2 and 4,112 at index 3;
  * GAP certifies the remaining 36 at index 4;
  * GAP independently re-certifies the first 200 rows and 300 random rows.

  The list's completeness is external (FQW). This settles the V = 6 part of the stable track's open census question
  (R41–R43), which had 1,443 classes after 3 rounds.
* **Public invariants and the import question (§4).** No public invariant is non-trivial on balanced presentations of the
  trivial group. Each one falls into one of these cases:
  * it factors through the group, the relation module or the simple-homotopy type, so it is blind;
  * it reduces to homology for χ ≥ 1 (Bobtcheva–Quinn);
  * it is a triviality criterion rather than an obstruction (Lackenby's thickenability, Theorem 1.3).

  The Mulase–Penkava representation-variety volume is AC-invariant. It equals 1 on every balanced presentation of the
  trivial group (§4.2, proved), so it is blind too. **No public invariant can be imported that separates a candidate from
  the trivial presentation or from B³'s class.** The usable imports are FQW's complete census (§3) and Lackenby's
  criterion (a lead, §6).

Labels: **Lean** (theorem name), **proved**, **computed** (command plus independent second check), **conjectured**,
**heuristic**, **external** (citation), **open**. Scratch directory `S=/tmp/claude-0/s/481689775154/scratchpad/public44`.
Downloads sit in separate directories `S/dl_*` and were treated as untrusted data. No downloaded code was executed; every
data file was parsed by the round-44 scripts with `python3 -I`.

## 1. Literature sweep (Q1)

### 1.1 Method and freshness (external)

* arXiv API (`export.arxiv.org`, sorted by submission date). Queries:
  * all-field: "Andrews-Curtis" (48 entries; newest 2612.04029v1, 2026-12-02), "balanced presentation(s)",
    "Akbulut-Kirby", "Miller-Schupp", "AC-trivial", "fake surface(s)" (56 entries), "Zeeman conjecture", "3-deformation",
    "simple homotopy" + presentation;
  * "reinforcement learning" AND Andrews.

  Web searches covered 2025–2026 preprints, theses and the SAIR results. Nothing relevant appeared after 2026-12-02.
* Public data repositories (`git` heads compared with Rounds 24/26):
  * `Math-AI-Caltech/ACSolverX` 6a12515 (2026-06-23), unchanged;
  * `SAIRcompetition/Andrews-Curtis` a0fd6e6 (2026-09-11), unchanged;
  * `joe-carr-data/ac-certificates` d347fc4 (2026-07-22), unchanged;
  * `shehper/AC-Solver` fd65d8f (2025-08-11), unchanged;
  * `lucasfagan/Fake-Surfaces` f88d44b (2026-11-16), **changed**: complexity-6 tables and errata.
* SAIR API snapshots (`/api/acc/discoveries/snapshot?problem=ac|stable_ac`, generated 2026-12-15T19:40Z) and the first page
  of `/api/acc/proof/submissions` (20 items, newest 2026-12-01T10:50Z). The submissions are 10 `ac/proof`, 9
  `stable_ac/proof` and 1 `ac/disproof`, all `partial`. No results announcement was found.

### 1.2 Table A — public results on potential counterexamples, searches and invariants

Status is the source's own status. "Read" says how this programme read the source: **full** (this round or Rounds 24/26,
named), **abstract** (abstract only), **cited** (as quoted by another source).

| # | Citation | Year | Claim (short) | Status | Read |
|---|---|---|---|---|---|
| 1 | Akbulut–Kirby, Topology 24 (1985) | 1985 | AK(n) = ⟨x,y \| xⁿ = yⁿ⁺¹, xyx = yxy⟩ (n ≥ 3) potential counterexamples (from 4-manifold handle decompositions) | conjectural | cited (GM, Sh24) |
| 2 | Miller–Schupp (1999), MS(n,w) = ⟨x,y \| x⁻¹yⁿx = yⁿ⁺¹, x = w⟩ | 1999 | balanced presentations of the trivial group; potential counterexamples | proved (trivial group) / conjectural | cited (Sh24, ACSolverX) |
| 3 | Myasnikov–Myasnikov–Shpilrain, Contemp. Math. 296, math/0302080 | 2002 | list of potential counterexamples; AK(2) trivial; Thm 1.4 "stably trivial family" | Thm 1.4 **false as printed** (Lean `mms02_theorem_1_4_false`, R24) | full (R24) |
| 4 | Havas–Ramsay, IJAC 13 (2003) | 2003 | breadth-first search: short presentations trivial; AK(3) is the shortest unresolved one (length 13) | computational | cited (GM, Sh24) |
| 5 | Miasnikov, math/0304306; Miasnikov–Myasnikov math/0304305 | 2003 | genetic search: trivialisations of many MS/AK-type presentations | computational | abstract (R24) |
| 6 | Borovik–Lubotzky–Myasnikov, 1103.1295 | 2005 | finitary AC: no finite quotient separates (k ≥ 2) | proved | full (R24) |
| 7 | Bridson, 1504.04187; Lishak, 1504.00418 | 2015 | AC-trivial presentations whose trivialisations need tower-length (Bridson, rank ≥ 4) / very long (Lishak, rank 2) sequences | proved | abstract (R24) |
| 8 | Lishak–Nabutovsky, "Sizes of spaces of triangulations of 4-manifolds and balanced presentations of the trivial group", 1610.06130 | 2016 | balanced presentations of the trivial group with long trivialisations give large spaces of triangulations | proved | abstract (this round) |
| 9 | Krawiec–Swan, "Distance metric ensemble learning and the Andrews–Curtis conjecture", 1606.01412 | 2016 | learned-metric search; trivialises 19 previously open potential counterexamples (per abstract) | computational | **abstract** (new this round) |
| 10 | Panteleev–Ushakov, GCC 11 (2019), 1609.00325 | 2019 | conjugacy-search heuristics; trivialisations of MS presentations | computational | abstract (R24) |
| 11 | Ivanov, PAMS 146 (2018), 1606.08196 | 2018 | AC conjectures for groups (versions and counterexamples to generalisations) | proved | abstract (R24) |
| 12 | Shehper et al., 2408.15332 v2 | 2024–25 | RL/greedy/BFS on 1,190 MS presentations; AK(n) ~AC MS families; "P1 ~ AK(3)" claimed without a ledger | computational | full (R24) |
| 13 | Lisitsa, JCA 16 (2025), 2501.18601 | 2025 | automated-deduction stable trivialisation search for AK(3) revisited; P → AK(3) sequences | computational (replayed R24) | full (R24) |
| 14 | Fagan et al. (Two-Hump), 2606.21611; `ACSolverX` | 2026 | 550 unsolved MS presentations in 261 classes; AC19/AC1M trivial datasets | computational | full (R24/R26) |
| 15 | Carreras, 2607.23611; `ac-certificates` | 2026 | machine-checkable equivalence certificates at the length-14 frontier (MS3 ~ AK(3), P1/P2 equivalences) | computational (replayed R26) | full (R26) |
| 16 | SAIR ACC challenge (Tao blog 2026-09-11; API) | 2026 | 10,115 problems per track; 2,672 unsolved | computational / ongoing | data (this round) |
| 17 | Gilman–Myasnikov, JGCC 16 (2024), 2506.23031v2 | 2024–25 | AC groups AC_k(G); Problems 5.1–5.5; recalls AK(n), Havas–Ramsay | proved | **full (this round)** |
| 18 | Roman'kov, 2305.11838 | 2023 | AC groups not finitely presentable (some G) | proved | abstract (R24) |
| 19 | Buchinskiy, 2612.04029 | 2026-12-02 | AC groups for partially commutative groups (answers GM Problem 5.3) | proved | abstract (this round) |
| 20 | Barmak, "strong version" counterexample | 2018 | Q*-inequivalent presentations of ℤ² (not trivial group) | proved | full (R24) |
| 21 | Fernández, TAMS 377 (2024), 1912.00115 | 2024 | Morse theory for presentations; Gordon's G_q and MS(3, y⁻¹xyx⁻¹) stably trivial | proved | full (R24) |
| 22 | Lackenby, 2606.06122 | 2026 | thickenable balanced trivial-group presentation ⇒ AC-trivial (Thm 1.3); SAC length bound; lists AK(n) among potential counterexamples | proved | full (R01/R24, lineage W) |
| 23 | Guo, "Heegaard diagrams of S³ and the Andrews–Curtis conjecture", 1601.06871 | 2016 | presentations read from Heegaard diagrams of S³ and AC triviality (input to Lackenby's thickenable case) | proved | abstract |
| 24 | Fagan–Qiu–Wang, "Classification of cellular fake surfaces", 2406.09439v3 | 2024–26 | complete classification of acyclic cellular fake surfaces, complexity ≤ 5 (2024 data missed 62, ERRATA) | computational | README/ERRATA full; data parsed (this round) |
| 25 | Fagan–Qiu–Wang, "Stable AC conjecture via fake surfaces and Zeeman conjecture", 2412.12293v2 | 2024–26 | every contractible cellular fake surface of complexity ≤ 5 3-deforms to a point (stable AC for their presentations) | computational/proved | cited (FM, README); not re-read |
| 26 | FQW repository `lucasfagan/Fake-Surfaces` (f88d44b) | 2026-11-16 | complexity 6: 2,967,338 acyclic, 2,967,333 contractible; Corollary 1 (≤ 6 ⇒ 3-deforms to a point), Corollary 2 (6 acyclic non-contractible) | computational (certificates, completeness counting check) | **full (this round)** |
| 27 | Fagan–McCammond, 2611.31420v1 | 2026-11-23 | fake surfaces (7 vertices) for AK(3) and other potential counterexamples; Remark 1.6: AK(3) is "topologically minimal" | proved + external input (FQW) | **full (this round)** |
| 28 | Bobtcheva–Quinn, Fund. Math. 188 (2005) | 2005 | quantum invariants of 2-complexes reduce to 4-thickenings; χ ≥ 1 ⇒ homology only | proved | abstract (R24) |
| 29 | Bobtcheva, math/0012121; 2309.04830v3; Bobtcheva–Piergallini et al. 2312.15986 | 2000–24 | 4-dim 2-handlebodies and 2-complexes, Hopf-algebra invariants | proved | abstract (R26) |
| 30 | Quinn, hep-th/9202044 | 1992 | lattice TQFTs as invariants of 2-complexes | proved | abstract |
| 31 | Mulase–Penkava, math/0212012 | 2002 | volume of representation varieties invariant under AC moves | proved | **abstract** (new; §4.2) |
| 32 | Bagherifard–Boroojerdian, 1810.07939; Bagherifard / Bagherifard–Eftekhary | 2018– | AC-type invariants via Heegaard Floer / 4-manifolds | conditional (two unresolved claims) | abstract (R24 "wrong direction") |
| 33 | Kaden, "Considerations for constructing Andrews–Curtis invariants of s-move 3-cells", 1707.04675 | 2017 | programme for AC invariants via s-move 3-cells; no separation for trivial-group presentations | proposal | abstract (R24) |
| 34 | Myropolska, 1304.2668, 1509.08090 | 2013–15 | AC conjecture for groups, presentations of finite groups, Nielsen vs AC | proved | abstract |
| 35 | Gadgil, "On the Andrews–Curtis conjecture and algorithms from topology", math/0108053; Melikhov–Zajac, 1102.0696 (contractible polyhedra in products of trees) | 2001–11 | algorithmic aspects; embedding of contractible 2-polyhedra | proved | abstract |
| 36 | Akbulut, "Cappell–Shaneson homotopy spheres are standard", 0907.0136; "Cork twisting Schoenflies problem", 1406.6803; Gompf, "Killing the Akbulut–Kirby 4-sphere, with relevance to the Andrews–Curtis and Schoenflies problems", Topology 30 (1991) | 1991–2014 | the homotopy 4-spheres behind AK-type presentations are standard; this does not decide AC for the presentations | proved | abstract / cited (Gompf not re-read) |
| 37 | Tsuruga–Lutz 1302.6856; Yasui 1505.02551; Abe–Tagami 1502.01102 | 2013–15 | Akbulut–Kirby knot conjecture (not AC) | — | abstract (irrelevant) |
| 38 | Metzler 2102.03212; Hog-Angeloni–Metzler (LMS LN 197) | 1993–2021 | Q**, generalisations, solvable test groups | proved | cited (R24/R26) |
| 39 | Romary–Zupan; SAGE 2609.30192; Dynnikov 2608.23331; Freedman–Krushkal–Lidman | 2025–26 | trisection/knot-theoretic links to AC; search engines | mixed | abstract (R26) |
| 40 | Fairbank–Vernitski, J. Autom. Reason. 70 (2026) | 2026 | probabilistic automaton classifier on AC data | computational | abstract (R24) |

No public paper **claims a disproof** of the ordinary or stable AC conjecture, and none claims a proof. The only `disproof`
entry in the SAIR proof track is the `partial` submission of 2026-12-01. Its text states "Partial result — no disproof is
claimed". It concerns the number c_F(P_m) of conjugations needed for P_m = (a^m b^{−(m+1)}, aba(bab)^{−1}), m ≥ 2, so there
is no public counterexample to check against its own argument. Self-reported SAIR participant claims are listed in
round-24 §4.1 and were not re-checked (none concerns a programme candidate).

### 1.3 What the new full reads contain (external)

* **Gilman–Myasnikov 2506.23031v2** proposes no new candidate. It recalls AK(n) and the Havas–Ramsay length-13 result and
  states Problems 5.1–5.5:
  * 5.1: which AC(G) are finitely presentable;
  * 5.2: is AC_k(F_k) finitely presented for k ≥ 3;
  * 5.3: does Theorem 2.1 hold for partially commutative groups (answered by Buchinskiy 2612.04029);
  * 5.4: quasi-geodesic normal forms in AC_k(F_k);
  * 5.5: property (T).

  Problem 5.4's remark motivates it by the search for counterexamples. Our rounds answer none of 5.1–5.5.
* **Fagan–McCammond 2611.31420, Remark 1.6**: "every contractible closed fake surface with at most six true vertices can be
  3-deformed to a point" [FQW], so AK(3)'s 7-vertex fake surface "has minimal complexity among potential counterexamples to
  the topological Andrews–Curtis conjecture". *Caveat (open):* FQW's Corollary 1 is stated for **cellular** fake surfaces.
  Whether FM's "closed fake surface" also covers non-cellular ones rests on 2412.12293, which this round did not re-read.
* **FQW repository** (README, ERRATA, `summary.csv`). It gives:
  * the complete classification of acyclic cellular fake surfaces of complexity 1–6: 2, 17, 239, 4,676, 111,460,
    2,967,338 surfaces, of which 2, 17, 239, 4,676, 111,459, 2,967,333 are contractible;
  * reduction certificates with ≤ 19 moves T, U, T⁻¹, U⁻¹;
  * Corollary 1: complexity ≤ 6 and contractible ⇒ 3-deforms to a point;
  * Corollary 2: exactly 6 acyclic non-contractible surfaces of complexity ≤ 6 (Poincaré spine 5.28.136, and 6.78.6891,
    6.88.4394, 6.95.4721, 6.95.5203, 6.97.1238);
  * completeness, checked per 1-skeleton by counting labelled gluings;
  * the 2024 tables (2406.09439) missed 62 surfaces: 1 of complexity 3, 58 of complexity 4, 3 of complexity 5.

## 2. Programme candidates against the public record (Q1, computed)

### 2.1 The public lists as Aut(F₂)-orbit keys

`experiments/round44_public_lists.py` reads the following data files with its own parsers:
* ACSolverX `1190MS.txt`, `AC19.txt`, `AC19_extended.txt`, `AC1M.txt.gz`;
* AC-Solver `all_presentations.txt`, `greedy_solved_presentations.txt`, `bfs_solved_presentations.txt`,
  `unsolved_miller_schupp_presentations.txt`;
* SAIR `competition/problems/ac.jsonl`, with solved/unsolved status from the API snapshot.

It canonicalises every pair with the Round 25 engine (`experiments/round25_c4_orbit.cpp --canon-stdin`; Whitehead-minimal
pair, minimal Σ-key). The result has 1,447,414 entries, 1,304,639 distinct raw pairs and **83,797 distinct Aut-orbit keys**.
Per source (from `results/round44_public_lists_summary.json`):

| source | entries (status) | distinct keys |
|---|---|---|
| ACSX 1190MS | 1,190 (MS benchmark) | 272 |
| ACSX AC19 / AC19_extended / AC1M | 140,535 / 156,762 / 1,136,154 (AC-trivial) | 66,561 / 72,779 / 71,283 |
| AC-Solver all / greedy-solved / BFS-solved / greedy-unsolved | 1,190 / 533 / 278 / 657 | 272 / 100 / 51 / 182 |
| SAIR ac.jsonl | 7,443 solved + 2,672 unsolved | 7,724 |

### 2.2 Table B — candidate confrontation (computed + external)

An exact match means the same Aut-orbit key. A component lookup means that a public key lies in the candidate's Aut-quotient
AC-component, explored up to canonical length *cap*, with orbits stored up to cap + 2. That component is closed ("cl.") when
no orbit of length ≤ cap is pending. The last column of each table merges Table D1 of round-24-literature, §4.1 of
round-26-routes and this sweep.

**Chirality candidates, families and other programme candidates:**

| candidate | key length | exact public match | component lookup (cap; orbits; hits) | public trivialisation / equivalence / obstruction |
|---|---|---|---|---|
| C4 = F₂ = (x⁴yXy, xy³xY²) | 14 | none | 26 cl.; 197,112; **0** | none / none / none |
| R107 = F₃ | 16 | none | 28 cl.; 188,974; **0** | none / none / none |
| U18a | 18 | none | 30 cl.; 56,206; **0** | none |
| V20a / V20b = F₅ / V20c | 20 | none | 32 cl.; 3,996 / 375,869 / 75,702; **0** | none |
| V22 = F₆ | 22 | none | 34 cl.; 554,515; **0** | none |
| R137 / R48 | 16 / 15 | none | 28 cl. 51,601 / 27 cl. 1,000,700; **0** | none |
| R325 / C3 / U18c | 16 / 16 / 18 | none | 28 / 28 / 30, **not closed** (90 s); 0 | none |
| V20a-decisive, U17 (eliminated R2x) | 20, 17 | none | — | none |
| F_c, 2 ≤ c ≤ 12 | 14–34 | none | F₈ 36 cl. 151,484; F₉ 38 cl. 205,909; **0** | none |
| E(n), 4 ≤ n ≤ 14 (E(8), E(13) non-trivial groups, Lean Theorem E) | 25–45 | none | E(4)–E(7) caps 35–41 cl. (3,295 / 510 / 107 / 13 orbits); E(9)–E(12) caps 41–47, isolated; **0** | none |
| B_n, 4 ≤ n ≤ 8 (B_9–B_12: key > 58 letters) | 39–55 | none | — | none |
| C1 (group open; no PGL(4,F) image, R43) | 22 | none | 34 cl.; 4,350; **0** | none |
| C2 (non-trivial group, ³D₄(2)) | 24 | none | — | (not a trivial-group presentation) |

**Public presentations and controls:**

| presentation | key length | exact public match | component lookup (cap; orbits; hits) | public status |
|---|---|---|---|---|
| U18b (AC-trivial, R26, 28 moves) | 18 | AC19 60441, 99973; AC19_ext 67703, 111686; AC1M (20 entries) | — | **trivial (public data agrees with R26)** |
| AK(3) / AK(4) / AK(5) | 13 / 15 / 17 | SAIR unsolved only (5 / 2 / 2 copies) | AK(3) 21 cl.; 74,703; 12 keys, all MS benchmark / unsolved | open (public) |
| P1 / P2 | 14 / 14 | MS benchmark, greedy-unsolved, SAIR unsolved | 22 cl.; 25,113 / 44,896; 7 / 10 keys, all unsolved | open (public) |
| MS3 forms | 14 | MS benchmark, greedy-unsolved, SAIR unsolved | — | ~AC AK(3) (Carreras, replayed R26); open |
| AK(2) control | — | — | 16 cl.; 108,091; **19,247 keys** (AC19/AC1M/SAIR-solved) | trivial |

*Second checks.*
* Round 27 (`results/round27_newcand_publookup.json`) made an earlier, separate exact lookup of V20a/b/c, V21–V23, C4,
  U18a, R325, R107, R137, R48, U17 and AK3 in the same lists. It found the same result: no hits except the SAIR copies of
  AK3.
* The positive controls above find exactly what is expected.

*What this does not show.* The lists contain only presentations of minimal length ≤ 36. A trivialisation through longer
states, or one that leaves the cap, is not excluded. These are lookups, not searches.

### 2.3 Chirality data of the public unresolved presentations (Q2b; computed)

Ŝ(U) = μ({σ ∈ Aut F₂ : σU ~AC U}) is a subgroup of GL₂(ℤ). The framed orbit engine reports a matrix h only when two AC paths
reach the same orbit with frames G ≠ G′, so h = G′G⁻¹ ∈ Ŝ(U). Coincidences can be missed, never invented (R25 header). A
subgroup of GL₂(ℤ) with more than 12 elements is infinite.

| U | cap | closed | recovered matrices | group generated |
|---|---|---|---|---|
| AK(3) | 21 | yes (74,703 orbits) | 31 | contains U = [[1,1],[0,1]], L = [[1,0],[1,1]], J = [[0,1],[1,0]] ⇒ **GL₂(ℤ)** |
| AK(4) | 23 | yes (88,974) | 9 | **GL₂(ℤ)** |
| AK(5) | 25 | yes (166,869) | 8 | **GL₂(ℤ)** |
| P1 | 22 | yes (25,113) | 13 | **GL₂(ℤ)** |
| P2 | 22 | yes (44,896) | 16 | **GL₂(ℤ)** |
| MS3 (x⁻¹y³x = y⁴, x = yx⁻²y or y⁻¹x²y⁻¹) | 22 | yes (134,542 each) | 42 | **GL₂(ℤ)** |
| P (Shehper et al., length 25; ~AC AK(3), R24) | 27 | no (timeout) | 48 | **GL₂(ℤ)** (consistent with AK(3)) |
| C4 (control) | 26 | yes (197,112) | 7 | finite, order 12 (= D) |

**Consequence (proved from the computed matrices).** Every public unresolved presentation tested has Ŝ(U) = GL₂(ℤ), the same
as the trivial presentation. Equivalently, its AC-class is Aut(F₂)-invariant, because inner automorphisms act by AC moves.
So the chirality route (finite Ŝ ⇒ not AC-trivial) **cannot apply** to any of them, and they have no "small local group D".
None of them is a stronger chirality candidate than the programme's own, so **no public presentation should join the
chirality programme**. Closure runs with `round43_exact_open.cpp` were therefore not started (they need a finite D).

*Certificates and second check (computed, coordinator-verified).* Every recovered element was turned into an explicit
certificate. For AK(3), AK(4), AK(5), P1, P2 and both MS3 forms (P was not certified), the steps were:
1. `round25_c4_orbit.cpp --explain N` writes the chains of every recovered matrix.
2. `round25_c4_chain2cert.py` (R25) re-derives each chain with its own word arithmetic and writes a strict AC certificate
   U → h(U), with h given by explicit images of x and y. It reported 31/31, 9/9, 8/8, 13/13, 16/16, 42/42 and 42/42
   verified.
3. The coordinator's **`round24_coordinator_chirality_replay.py`** checks each certificate: the AC moves, that the target is
   h(U) letter for letter, that h is a basis, and the matrix. It accepted **all 161 (0 failures)**.
4. `experiments/round44_public_gl2check.py`, run on the replay's own matrices only, finds U, L and a det −1 element in each
   generated group.

So **Ŝ(U) = GL₂(ℤ) is certified for AK(3), AK(4), AK(5), P1, P2 and both MS3 forms**. Files:
* `certificates/round44_public_chirality_certs.tar.gz` (322 JSON files: coordinator format and elementary format);
* `results/round44_public_chirality_replay.txt` (replay log);
* `results/round44_public_chirality.txt` (engine output).

The P result (cap 27, not closed) rests on the engine output only. It also follows (proved, given Round 24's computed
equivalence) from P ~AC τ(AK(3)) for some τ ∈ Aut(F₂). Applying any σ to every step of an AC sequence gives an AC sequence,
so Ŝ(P) = Ŝ(τ(AK(3))) = μ(τ) Ŝ(AK(3)) μ(τ)⁻¹ = GL₂(ℤ).

## 3. The Fagan–Qiu–Wang census imported (Q2; external + computed)

### 3.1 Census agreement (computed, two independent sources)

`experiments/round44_public_fqw.py` parses FQW's tables with its own code (`one_skeleta.csv` and `complexity_k.csv[.gz]`;
for complexity 6, the 97 files `skeleton_*.csv.gz`). For every row it:
* rebuilds the 1-skeleton (upper-triangular adjacency, loops counted twice);
* checks that every disk is a closed edge path, that every edge is used exactly 3 times and that there are V + 1 disks;
* checks |det| = 1 of the exponent matrix after collapsing a BFS spanning tree;
* compares the twist count with the `trivial_j` columns.

Counts by (contractible, number of twisted disks tw):

| V | tw = 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | acyclic non-contractible |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | | | | | | | 0 |
| 2 | 3 | 6 | 6 | 2 | | | | | 0 |
| 3 | 20 | 55 | 89 | 62 | 13 | | | | 0 |
| 4 | 128 | 610 | 1,468 | 1,563 | 751 | 156 | | | 0 |
| 5 | 1,297 | 8,159 | 24,170 | 36,109 | 28,522 | 11,442 | 1,760 | | 1 (tw 0, Poincaré spine) |
| 6 (FQW `summary.csv`, all acyclic) | 13,663 | 111,744 | 412,383 | 800,134 | 875,199 | 546,466 | 182,585 | 25,164 | 5 |

Rows V ≤ 5 were recomputed by our parser (all format checks pass). **They are identical, entry by entry, to Round 40's census**
(round-40-stable §1, a different enumeration written in this programme).

For V = 6, our parser read all 2,967,338 rows. In fast mode only the all-twisted contractible rows are rebuilt; the other rows
are counted from the CSV columns. Contractible plus non-contractible reproduces every column of FQW's `summary.csv`:
* there are **25,163 all-twisted contractible rows**, FQW's tw = 7 count of 25,164 minus `6.95.5203` (below);
* the five acyclic non-contractible V = 6 rows have tw = 0, 0, 0, 2, 7.

*The errata.* FQW's 2024 tables have 238 / 4,618 surfaces at complexity 3 / 4 and miss 3 at complexity 5 (ERRATA). Round 40's
own enumeration found 239 / 4,676 / 111,459 contractible. So **two independent enumerations agree with FQW's corrected
tables** (computed; external for the 2024 numbers). The programme used FQW's tables before:
* Round 25 checked its twistedness test against FQW's 4,934 surfaces of complexity ≤ 4, which are already the corrected
  counts.
* Rounds 40–43 do not mention that their V ≤ 5 census and 3-deformation results coincide with FQW's.

*An all-twisted acyclic non-contractible example (external data, computed parse).* Among FQW's five acyclic non-contractible
V = 6 surfaces, `6.95.5203` has all 7 disks twisted (tw = 7). The other four have tw = 0, 0, 0, 2. FQW's chain for it ends
at the Poincaré spine. This is the smallest all-twisted acyclic special polyhedron that is not contractible. It is a
natural negative control for the stable track's all-twisted invariants (Γ, the orbifold O(P)). Conjecture 4.1 assumes
contractibility and does not cover it.

### 3.2 What is public about 3-deformations (external)

* **V ≤ 5.** "Every contractible special polyhedron with V ≤ 5 3-deforms to a point" is Round 41's headline (computed). It
  was public before, in FQW arXiv:2412.12293 (v1 2024-12-16). FM Remark 1.6 quotes it as [FQW26b] for "fewer than six true
  vertices", and the README cites that paper's Corollary 2 for the stable-AC consequence. The 2024 tables missed 62
  surfaces. In the 2026 tables every row carries a move certificate to a surface of lower complexity (columns
  `reduces_to`, `certificate`). Round 41's independent result covers V ≤ 5, including the 3 complexity-5 surfaces that the
  2024 tables missed.
* **V = 6** (external, not peer reviewed). FQW's repository Corollary 1 says every contractible cellular fake surface of
  complexity ≤ 6 3-deforms to a point, so **no stable-AC candidate exists among special polyhedra with V ≤ 6**. The
  programme's stable track has been running its own V = 6 census, all-twisted only (R41–R43: 1,443 classes known, "the V = 6
  census is open"). That census is superseded as a census by FQW's complete list. Our own replay of FQW's V = 6 certificates
  was not attempted this round (lead 1).
* Consequence for the stable route: a special-polyhedron counterexample to stable AC needs V ≥ 7. AK(3)'s 7-vertex fake
  surface (FM) attains this bound, as FM's Remark 1.6 says (external).

### 3.3 Conjecture 4.1 at V = 6 on FQW's complete list (computed)

Conjecture 4.1 (round-40-stable): if P is all-twisted and contractible, then Γ(P) = ⟨non-tree edges | w_i²⟩ is not free,
that is, Γ ≇ (ℤ/2)^{*(V+1)}. The test is Lemma 1.1 of round-37-stable (proved, Kurosh). If Γ is free and ρ: Γ → S_n is
transitive with stabiliser H, then H₁(H; ℤ) ≅ ℤ^r ⊕ (ℤ/2)^a, where a = Σ fix ρ(w_i) and r = 1 − n + Σ #2-cycles ρ(w_i). A
mismatch certifies "not free".

*Implementation 1* (`round44_public_fqw.py`, Python, written this round):
* index 2: every homomorphism Γ → ℤ/2;
* index 3: every transitive ρ: Γ → S₃, found by solving a linear system over F₃ for each sign pattern;
* for each ρ, one exact integer diagonalisation of the cover's ∂₂, compared at every prime p < 100.

For V = 6 a faster but equivalent test is used (`--fast-test`). Equivalent means the same certificate condition, "some ρ
and some p < 100 with d_p ≠ e_p".
* **Index 2.** For odd p, H₁(cover; F_p) = H₁(Γ; F_p) ⊕ H₁(Γ; F_p^φ) = 0 ⊕ F_p^{k−1−rank B}. Here B is the twisted Fox
  matrix of the even faces: the relator w² contributes (1 + φ(w)) ∂w/∂g. The prediction becomes r = t − 1, where t is the
  number of odd faces. This is proved by Maschke's theorem and Fox calculus. For p = 2 the full cover matrix is used, with
  ranks over F₂ by bitmasks.
* **Index 3.** The transitive ρ are enumerated lazily; transitivity holds iff the affine generators have no common fixed
  point. Pass 1 tries p = 2 for every ρ (bitmask ranks). Pass 2 tries every prime with the exact diagonal form, which now
  uses unit pivots first.

The index-2 formulas were validated against the full cover computation on 7,200 (row, φ, p) triples, with 0 mismatches
(`experiments/round44_public_fqw_val2.py`). The new diagonal form gives the same ranks modulo every p < 100 as the old one
on 3,975 matrices. With `--fast-test`, every V ≤ 5 row gets the same status and the same certifying index as with the
original test. The V = 6 rows were run in three segments of FQW's file order, all on the same data:
* rows 1–6,904 (up to `6.15.5363`): original test;
* the next 1,145: first `--fast-test` version;
* the rest: final version.

*Implementation 2* (`round44_public_fqw_idx4.g`, GAP): `LowIndexSubgroupsFpGroupIterator` up to index 4 and the exact
`AbelianInvariants` of every subgroup, compared with the prediction. Its subgroup enumeration and homology are separate code.

| V | all-twisted contractible | Python: index 2 / index 3 / flagged | GAP (index ≤ 4) on all rows | GAP on Python-flagged rows |
|---|---|---|---|---|
| 2 | 2 | 2 / 0 / 0 | 2 certified | — |
| 3 | 13 | 11 / 2 / 0 | 13 certified | — |
| 4 | 156 | 133 / 23 / 0 | 156 certified | — |
| 5 | 1,760 | 1,465 / 268 / 27 | 1,760 certified (index 2: 215, 3: 99, 4: 1,446 first found) | 27 / 27 certified at index 4 |
| 6 | 25,163 | 21,015 / 4,112 / 36 | 200 (first rows) certified; 300 of 300 random rows certified | 36 / 36 certified at index 4 |

The V ≤ 5 distribution (1,465 index 2, 268 index 3, 27 needing index 4) equals Round 40's certificate files
(`certificates/round40_stable_alltwisted_V5.txt.gz`: 1,465 / 268 / 27). The per-prime split differs because the loop order
differs (computed).

**Conjecture 4.1 holds for every all-twisted contractible special polyhedron with V = 6** (computed, on FQW's complete list;
the list's completeness is external). All 25,163 rows are certified non-free: 21,015 at index 2 and 4,112 at index 3 by
Python, and the remaining 36 at index 4 by GAP. Independent second checks:
* GAP on the first 200 rows, on 300 random further rows (seed 44) and on all 36 flagged rows: all certified;
* the final Python code re-run on the 300 random rows agrees with the main run in status and index for all 300.

With Rounds 40/41 (V ≤ 5), **Conjecture 4.1 holds for V ≤ 6** (computed). The V = 6 part is relative to the completeness of
FQW's classification, which FQW check by counting labelled gluings. It covers the 1,443 V = 6 classes that Rounds 41–43
found. Certificates: `certificates/round44_public_fqw_alltwisted_V6.txt.gz` (Python lines, GAP lines for the flagged rows and
the samples); summary: `results/round44_public_fqw_summary.json`.

## 4. Public invariants (Q2a)

### 4.1 Table C — invariants and no-go results (external + proved)

| invariant (public) | on balanced presentations of the trivial group | why | label |
|---|---|---|---|
| finite / solvable quotients, Nielsen classes in G^k | no separation (k ≥ 2) | BLM Thm 1.1, Cor. 1.3; Myasnikov 1984 | external |
| relation module, Fox-calculus ideals, Lustig-type invariants of 3-deformation types with π₁ ≠ 1 | blind | they factor through ℤ[π₁] = ℤ; R24 Prop. 2 (proved), R26 Thm 3.6 (group-scheme blindness, proved) | proved (R24/R26) |
| simple-homotopy type, Whitehead torsion | blind | contractible, Wh(1) = 0 | classical |
| Q**-, Q*-classes as invariants | Aut(F₂)-invariant, so they cannot see chirality | lineage N1 (proved there), R24 table D2 | proved (lineage) |
| quantum / TQFT invariants of 2-complexes (Quinn 1992; Bobtcheva–Quinn 2005; Bobtcheva 2309.04830) | homology only for χ ≥ 1 | reduction to 4-thickenings | external |
| Mulase–Penkava volume of representation varieties (math/0212012) | **= 1** | §4.2 | proved (this round) |
| Heegaard-Floer-type / 4-manifold invariants (Bagherifard, Bagherifard–Eftekhary, Bagherifard–Boroojerdian) | not established | conditional on unresolved claims; "wrong direction" (round-24-deformation) | external |
| Kaden's invariants (1707.04675) | no separation shown | — | external |
| thickenability (Lackenby Thm 1.3, Guo) | **triviality criterion**: thickenable ⇒ AC-trivial | not an obstruction | external |
| Akbulut-type exotic 4-manifold invariants | concern 4-dim handlebodies, not AC classes of presentations | — | external |

### 4.2 The Mulase–Penkava volume is blind (proved)

The relator map of P = ⟨x₁..x_n | r₁..r_n⟩ into a compact Lie group G is R: Gⁿ → Gⁿ. Mulase–Penkava's volume is the
push-forward of Haar measure at the identity, normalised as in their abstract. It is invariant under AC moves (external).
When P presents the trivial group, the identity is an isolated point of R⁻¹(1). The differential of R at (1, …, 1) is the
abelianised Fox matrix, that is the exponent-sum matrix E ⊗ id_𝔤. Its determinant is det(E)^{dim 𝔤} = ±1, because
H₁ = 0 forces |det E| = 1. So the local contribution is 1, the same as for the trivial presentation (where E = I).
*Caveat:* the abstract does not show whether non-identity components of Hom(π, G) contribute. For π = 1 there are none, so
the conclusion stands for every normalisation that is local at the identity. **The volume cannot separate any balanced
presentation of the trivial group from the trivial presentation** (proved, modulo the definition as stated in the
abstract).

### 4.3 Conclusion for the import question

No public invariant was found that can be non-trivial on a balanced presentation of the trivial group. So nothing can be
evaluated on the candidates, the trivial presentation or B³'s class that could separate them. Every invariant of Table C
either takes the same value on all of them or is a triviality criterion. The genuinely usable public inputs are:
* FQW's complete census, with its 3-deformation certificates (§3);
* Lackenby's thickenability criterion (Theorem 1.3; lead 2). A thickenable state in a candidate's component would make the
  candidate AC-trivial.

*First use of Lackenby's criterion on the candidates (computed; `results/round44_public_thickening_initial.txt`).* Lineage W's
exhaustive rotation-system tester (`experiments/thickening_rotations.cpp`) was run on the initial presentations of the
candidates (budget 2·10⁷ rotation systems per presentation; the batch stopped after 240 s at the 27th presentation).
* Not orientably thickenable, by exhaustive search:
  * C4 = F₂ (518,400 systems, minimum genus 1);
  * R48 (3,628,800 systems);
  * AK(3), AK(4), P1, P2 and both MS3 forms. For AK(n) this agrees with lineage W.
* No positive was found. Every other tested presentation is INCOMPLETE at the budget, so no conclusion.

So Theorem 1.3 does not apply directly to C4's or R48's initial presentation. Whether it applies anywhere in their
components is lead 2.

## 5. What our rounds add to the public record, and which public problems they answer

| public statement / problem | our result | label |
|---|---|---|
| MMS02 Theorem 1.4 (a stably trivial family) | false as printed; corrected statement | Lean `mms02_theorem_1_4_false` (R24) |
| Shehper et al.: "P1 ~AC AK(3)" (no ledger) | not reproduced; P1, P2 equivalences replayed from Carreras (R24/R26). This round: Ŝ(P1) = Ŝ(AK(3)) = GL₂(ℤ), so no chirality distinction is possible | computed (161 certificates, coordinator replay) |
| Havas–Ramsay / FM: AK(3) minimal (length 13; complexity 7) | consistent with R41 (V ≤ 5 ⇒ 3-deforms to a point) and with FQW V = 6. Round 44: Conjecture 4.1 checked on FQW's complete V = 6 list (all 25,163 rows non-free) | computed / external |
| FQW 2024 classification (2406.09439) | our own enumeration (R40) gives the **corrected** counts (239, 4,676, 111,459 contractible), so it agrees with FQW's 2026 errata | computed |
| FQW 2412.12293 (complexity ≤ 5 ⇒ 3-deforms to a point) | R41 reproduces it by a different method (moves T, N; B³'s component plus freeness certificates), covering every V ≤ 5 class of the corrected census | computed (R41) |
| GM Problems 5.1–5.5 | not answered (5.3 answered by Buchinskiy, external) | — |
| ML / benchmark lists (ACSolverX, SAIR) | the programme's candidates are absent from every public list and component (§2). The public lists contain only Ŝ = GL₂(ℤ) presentations among those tested (§2.3). The programme's chirality candidates are therefore of a kind not represented in public benchmarks | computed |
| Public candidates with exact non-triviality data | none public. The programme's E(n) (5 ∣ 2n − 1 ⇒ non-trivial group, Lean Theorem E) and C2 (non-trivial, ³D₄(2)) show that some natural "torus-type" balanced presentations are not even presentations of the trivial group | Lean / computed (earlier rounds) |

## 6. Leads (for the coordinator)

1. **Retire the stable track's 480-part V = 6 census.** FQW's complete list and this round's check (§3.3) settle
   Conjecture 4.1 at V = 6. Two follow-ups remain:
   * replay a sample of FQW's V = 6 T/U certificates with the programme's own move checker, or run `round37_stable_exact.cpp`
     on FQW's V = 6 rows after a format conversion, as a third implementation;
   * work at V = 7, the first open level and AK(3)'s level. There, FQW-style enumeration plus Lemma 1.1 is the natural next
     test of Conjecture 4.1.
2. **Lackenby's Theorem 1.3 on candidate components.** Test every state of C4's, R107's, V20b's and V22's cap-closed
   components (§2.2; 0.2–0.6 M orbits each) for orientable thickenability. Lineage W's rotation enumeration is exponential
   in the degree, so an exact Osborne–Stevens/Whitehead-graph realisability test is needed. One thickenable state would
   eliminate the candidate (Lackenby). None found would be a bound, not an obstruction.
3. **Watch** SAIR's results announcement, FQW's complexity-7 work (AK(3)'s level) and Fagan–McCammond's follow-ups. The
   public unresolved presentations have Ŝ = GL₂(ℤ), so the programme's chirality tool cannot separate them from the trivial
   presentation, and no public source offers another tool that could. The programme's chirality candidates remain the
   only presentations where a finite Ŝ is in play.

## 7. Reproduction (commands; S as above)

```sh
# public lists -> Aut keys (2 min); candidates; exact matches + summary
g++ -O2 -std=c++17 experiments/round25_c4_orbit.cpp -o $S/bin/r25orb
python3 -I -B experiments/round44_public_lists.py $S/bin/r25orb $S/dl_Math-AI-Caltech_ACSolverX/repo/data \
   $S/dl_shehper_AC-Solver/repo $S/dl_SAIRcompetition_Andrews-Curtis/repo/competition/problems/ac.jsonl \
   $S/dl_sair_api/snap_ac.json $S/public_keys.tsv
python3 -I -B experiments/round44_public_candidates.py > $S/cands.txt
cut -d' ' -f2 $S/cands.txt | $S/bin/r25orb --canon-stdin > $S/cands.keys
python3 -B experiments/round44_public_complookup.py $S/bin/r25orb $S/public_keys.tsv $S/comp $S/complookup.json 90 $(cat $S/specs.txt)
python3 -I -B experiments/round44_public_summarise.py $S/public_keys.tsv $S/cands.txt $S/cands.keys $S/complookup.json \
   results/round44_public_lists_summary.json
# chirality data of public presentations (8 runs, < 2 min each)
$S/bin/r25orb --source xxxYYYY,xyxYXY --cap 21 --ref none --maxorbits 30000000 --timelimit 90 > $S/chir/AK3.out   # etc.
python3 -I -B experiments/round44_public_gl2check.py $S/chir/*.out
# explicit certificates for the recovered matrices + coordinator replay (AK3 shown; likewise AK4 AK5 P1 P2 MS3a MS3b)
$S/bin/r25orb --source xxxYYYY,xyxYXY --cap 21 --ref none --maxorbits 30000000 --timelimit 90 --explain 31 > $S/chir/AK3_explain.out
python3 -B experiments/round25_c4_chain2cert.py $S/chir/AK3_explain.out $S/chir/certs/AK3 --max 31
python3 -B experiments/round24_coordinator_chirality_replay.py $S/chir/certs/AK3_*_elem.json
# FQW census + Conjecture 4.1 (V <= 5: 1-2 min; V = 6: about 1 h at this machine's load)
python3 -I -B experiments/round44_public_fqw.py $S/dl_fqw/repo $S/fqw/f5 --complexity 5 --alltwisted-only --gap-all
python3 -I -B experiments/round44_public_fqw.py $S/dl_fqw/repo $S/fqw/f6 --complexity 6 --alltwisted-only --fast-test   # resumable: --skip-done CERTS
python3 -I -B experiments/round44_public_fqw_val2.py $S/fqw/f5.alltwisted.g      # validation of --fast-test
gap -q -o 2g -c 'INFILE:="'$S'/fqw/f5.alltwisted.g";; OUTFILE:="'$S'/fqw/f5.gap.txt";; MAXIDX:=4;; LISTNAME:="ALLTW";;' \
   experiments/round44_public_fqw_idx4.g < /dev/null
```

Files of this round:
* `research/round-44-public.md` (this report).
* Experiments:
  * `experiments/round44_public_lists.py` (public lists → Aut keys);
  * `experiments/round44_public_candidates.py` (the 56 candidate presentations);
  * `experiments/round44_public_complookup.py` (component lookups; specs = `source`/`cap` fields of the summary JSON);
  * `experiments/round44_public_summarise.py`;
  * `experiments/round44_public_gl2check.py`;
  * `experiments/round44_public_fqw.py` (FQW parser, census counts, Conjecture 4.1 test);
  * `experiments/round44_public_fqw_idx4.g` (GAP, index ≤ 4);
  * `experiments/round44_public_fqw_val2.py` (validation of `--fast-test`).
* Results:
  * `results/round44_public_lists_summary.json` (sources, candidate exact matches, component lookups);
  * `results/round44_public_keys_distinct.tsv.gz` (all 83,797 public Aut keys with provenance, for future lookups);
  * `results/round44_public_chirality.txt`;
  * `results/round44_public_thickening_initial.txt`;
  * `results/round44_public_fqw_summary.json`.
* Certificates:
  * `certificates/round44_public_fqw_alltwisted_V2to5.txt.gz` (Python and GAP non-freeness certificates, V ≤ 5);
  * `certificates/round44_public_fqw_alltwisted_V6.txt.gz` (V = 6, §3.3);
  * `certificates/round44_public_chirality_certs.tar.gz` (161 AC certificates U → h(U) for public presentations, §2.3).
* `results/round44_public_chirality_replay.txt` (coordinator replay log).

No Lean file was written this round, because no new statement needed formalisation.
