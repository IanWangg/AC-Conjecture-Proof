# Round 33 — track `e977`: E977's escape is a reflection import through a substitution hub; key test H; fake-torus neighbours; E562

2026-12-13. Ordinary (rank-2) AC only. **No disproof is claimed.** No candidate is eliminated. Every closed search is finite: "no escape up to cap c" is a computed bound, not a proof that Ŝ is finite.

Labels: **Lean** (theorem name), **proved** (paper proof here), **computed** (reproduction command, second check), **conjectured**, **heuristic**, **external**, **open**.

Notation as in research/round-32-mech2.md and research/round-28-finiteness.md:
- Ŝ(U) = μ({σ ∈ Aut F₂ : σU ~AC U}).
- D is the reference (skeleton) group of a class, with −I included as in R28.
- A *state* is a pair of relators, each taken up to cyclic permutation and inversion.
- Fam(w, [c]) is the frozen family. By Lemma D it is the set of states (w, c′) with c′ conjugate to c^{±1} in G_w = ⟨x, y | w⟩.
- H(A,B,e) := x^A y x^B y^{−e}.
- The *Lemma-S partners* of H(A,B,e) are t = x^a y⁻¹x^{−B}y⁻¹ (type T(2, a+B)) and t′ = x^{a+A}y^{−(e+1)} (type T(|e+1|, |a+A|)). Here a is fixed by unimodularity: (e−1)(a−B) − 2(A+B) = ±1. Since t = x^a y^{−(e+1)} x^A in G_H, t and t′ lie in the same frozen family Fam(H, ·) (R32 Lemma S, **Lean** `subst_identity`).
- ρ_t is the hidden reflection of a T(2,·) relator t (R24 `hidden_mem_stab`). ρ_U is its matrix in the frame of U.

## 0. Summary

| # | Result | Label |
|---|---|---|
| 1 | **How E977 escapes.** R32's certified escape has h = [[−13,−24],[7,13]] (det −1, trace 0, so h is itself a reflection). Its h-loop visits the hub class o10 = x⁴yx³y⁻² = H(4,3,2) three times (runs A, B, C) and the hub class o9 = x³yx³y⁻² = H(3,3,2) once. All three o10 visits lie in one frozen family Fam(H₀, ·). That family also contains the Lemma-S partner t₂₁ = x¹⁸y⁻¹x⁻³y⁻¹ (type T(2,21), (A,B,e,a) = (4,3,2,18)). Sym(H₀) is trivial, so frame changes inside the family are read off normalisers: N_A = N_B = [[4,9],[−1,−2]], N_C = [[11,21],[−1,−2]], N_C⁻¹N_A = h, and N_A⁻¹ρ_{t₂₁}N_A = −h. So the escape is **h = −ρ_U(t₂₁)**. The non-torus sub-loop o10(B) → o15 → o9 → o17 → o10(C) (certificate states 123–175) carries exactly the hidden reflection of a T(2,·) relator that sits inside the hub family. The o9 visit gives the same picture: N₉⁻¹ρN₉ = −h for the T(2,21) relator x¹⁷y⁻¹x⁻⁴y⁻¹ in Fam(x³yx³y⁻², ·). | **computed** (normalisers, frozen BFS; §1) |
| 2 | **Certificates for the import.** Each new certificate goes E977 → (H₀, t) along the closure tree, then does the hidden-reflection walk, then takes the image of the path back. One is for t = T(2,21) (285 moves, peak 1005). The other is for the T(2,23) partner x¹⁹y⁻¹x⁻⁴y⁻¹ of the reading (3,4,2) (289 moves, peak 1017). Both have matrix −h = [[13,24],[−7,−13]]. Both pass the coordinator AC verifier ("ok": true) and the chirality replay (elementary expansions of 9,324 and 9,615 moves, 0 failures). GAP rechecks that the matrix is the hidden reflection of the T(2,·) relator in the target state. | **computed** (certificates + 3 independent checks) |
| 3 | **Correction to R32 Corollary S, and the missing case closed.** The claim "a substitution junction never joins two T(2,·) families" is false. The corrected statement (**Corollary S′**): if (H(A,B,e), t) is unimodular, then t′ = x^{a+A}y^{−(e+1)} is of type T(2,·) iff \|a+A\| = 2. In that case (e+1)(a−B) = ε + 4σ ∈ {±3, ±5} (ε = det, a+A = 2σ). So \|e+1\| ∈ {1, 3, 5}. For \|e+1\| = 1, t′ is primitive. Otherwise \|a−B\| = 1, t′ is T(2,3) (\|e+1\| = 3) or T(2,5) (\|e+1\| = 5), and t has type T(2, 2B±1), which can be any odd number. Example: (A,B,e,a) = (5,−6,4,−7): t = x⁻⁷y⁻¹x⁶y⁻¹ (T(2,13)), t′ = x⁻²y⁻⁵ (T(2,5)). The hub is V20b's R30 hub X⁶Y⁴x⁵y. R32's key test S compared only the t-side with the base families. **t′-side test:** A+B is odd, so the image of H in Z/2 * Z/q (q = 3, 5) is cyclically a·b^{1−e}. Its coarse key therefore has length 2 for every B. The base T(2,3)/T(2,5) families of U₁₈ᵃ, V20b, V20c, V22, F₃ and E562 have keys of length 18, 22, 22, 26, 14 and 34; V20a has no such family. So no base family of these classes contains a t′-side substitution state, for any parameters. The Lean lemmas of R32 are unaffected. | **Lean** `corS_key`, `corS_values`, `corS_sum_odd`, `v20b_instance` (lean/ACResearch/Round33/E977CorS.lean; axioms propext, Classical.choice, Quot.sound); key comparison **computed** (`results/round33_e977_tprime_keys.txt`); "for every B" **proved** (parity) |
| 4 | **Key test H (the uniform version of row 1).** Consider every state (H, c) of a closure where H is a non-torus relator with a reading H(A,B,e), \|e\| ≥ 2, at minimal Whitehead level. List the unimodular Lemma-S partners t, t′ of type T(2,·) and transport ρ_t, ρ_t′ to U's frame. If one of them lies outside D, decide whether t ∈ Fam(H, [c]). A "yes" gives a certified element of Ŝ(U) outside D, by the construction of row 2. **Positive control:** on E977's closure the test fires on hub states of canonical length 26–27 (orbits 13796, 13824, 13979: T(2,21) and T(2,23) partners outside D and in the family, 161–1031 BFS states). The plain search (R32) needs cap 36 to find the escape. | **computed** |
| 5 | **Key test H on the candidates is negative.** Closed teleport components: U₁₈ᵃ (cap 30), V20a (32), V20b (30), V20c (28), V22 (28), F₃ = R107 (28). Counts of hub occurrences / T(2,·) partner pairs / partner reflection outside D: U₁₈ᵃ 4/0/0, V20a 1/0/0, V20c 0/0/0, V20b 9/16/4, V22 5/12/4, F₃ 60/150/48. **All 28 distinct outside-D triples (H, c, t) are separated.** For each one, an explicit epimorphism G_H → Q (Q = PSL(2,11), PSL(2,25), A₇ or A₅) maps c to an element conjugate to neither the image of t nor that of t⁻¹. So t ∉ Fam(H, [c]) in every case. The E977 mechanism does not occur at any hub state of these components. | **proved** for the listed states (explicit homomorphisms; found by GAP, every one rechecked by an independent Python permutation check) |
| 6 | **The F-family hub.** The hub states (x⁶yxy, x⁴y^{m+1}x⁻¹y^{−m}) occur in F₃ (m = 3), V20b = F₅ (m = 5) and V22 = F₆ (m = 6). They are exactly the outside-D cases of row 5 for V20b and V22. Their Lemma-S partners are y²x⁵ (T(2,5)), T(2,2m+3) and T(2,2m−1), all with reflections outside D. The partner x⁶yxy = x⁵(xy)² is itself a T(2,5) relator, but in G_H it is not conjugate to y²x⁵ or to its inverse. For m = 5: trace 1 against 9 in SL(2,11). For m = 3: orders 3 against 7 in A₇. For m = 6: both have order 13 in PSL(2,25), but they are not conjugate there. The frozen BFS agrees (cap 25: 682 states, two components). | **proved** (explicit quotients, two independent checks for m = 5) |
| 7 | **Q2: the four fake-torus neighbours are not torus knot groups.** \|Hom(G, SL(2,p))\| is an isomorphism invariant. For p = 11: T(2,11) gives 14,520, while the two V20b neighbours XXXXYxxyyxxYYxYYxxy and XXXYYXXYxxyyxxYXXYY give 1,320 each. For p = 7: T(3,7) gives 5,712, while the two U₁₈ᵃ neighbours XXXXXYXYXyyXYYxxxxyyxYY and XXXXYYxYXyyyyXYYYxyyxYY give 1,680 each. The control E72-o9 = x⁻³y⁻²x⁻²y⁻² (a known T(2,5) group) agrees with T(2,5) for all p ≤ 13. GAP agrees independently: for each of the four, some epimorphism counts onto small simple groups differ (onto PSL(2,11): 0 vs 5 for both V20b neighbours; onto PSL(2,7): 0 vs 6 for both U₁₈ᵃ neighbours), and for three of the four the subgroup profile up to index 7 also differs. So these partners carry no torus relator and no hidden reflection. The R32 "fake adjacency" route is closed for them. | **proved** (explicit counts; two independent methods) |
| 8 | **Q3: E562 survives the battery.** Theorem-T teleports of both base families (caps 30/29). Seeded closure to cap 32: 0 of 56 frame coincidences, 0 of 334 coincidences and 0 of 69 hidden reflections lie outside the order-12 reference group. Key tests S, S′ and H are negative. The seeded closure to cap 44 (base+19) is closed with no escape: 1.96M orbits, nothing outside the reference group, and only the two base torus families are ever met. Recorded as a new candidate with these bounds (§5). | **computed** (bounds, not finiteness) |
| 9 | **Q4: E334's second escape (partial).** Its hyperbolic h₂ is the monodromy between two visits of the hub class o7 = H(2,2,2) (N₂⁻¹N₁ = −h₂). It is not a product of the Lemma-S hub reflections available on the loop (§5′). Its mechanism stays open. | **computed** (partial); **open** |

## 1. Where E977's frame change happens

### 1.1 Run table

`python3 experiments/round33_e977_runs.py certificates/round32_mech2_e977_escape_0.json` → `results/round33_e977_runtable.txt`.

- The certificate (316 moves) splits into 45 runs. In each run the frozen relator is constant.
- Up to Aut there are 23 frozen classes C0–C22. C0 = T(2,9) is the base torus class; C1–C22 are non-torus.
- The path is a palindrome in classes: the second half (states 175–316) runs back through C15, C14, …, C1, C0 with longer words.
- The non-palindromic middle (states 90–176) is where R32 located the frame change. It looks like this:

| states | frozen class | class rep | remark |
|---|---|---|---|
| 93–97 | C16 | XXXXYYXXXyyyy | |
| 97–114 | **C17 = o10** (run A) | XXXXYXXXyy ≅ x⁴yx³y⁻² = H(4,3,2) | hub |
| 114–117 | C18 | length 31 | |
| 117–123 | C19 (o17) | XXXXYXXYXXXyxyyyy | |
| 123–129 | **C17 = o10** (run B) | | hub |
| 129–141 | C20 (o15) | XXXXYYYYXXXyxxy | |
| 141–163 | **C21 = o9** | XXXYXXXyy ≅ x³yx³y⁻² = H(3,3,2) | hub |
| 163–169 | C22 (o17′) | XXXXXXXYxxxyyxxxY | Alexander polynomial 3t²−7t+3 |
| 169–175 | **C17 = o10** (run C) | | hub |

E977's o9 is H(3,3,2), not E72's fake T(2,5) relator x(x²y²)². **computed**

### 1.2 Normalisers and frozen families

`python3 experiments/round33_e977_hubnorm.py CERT xxxxyxxxYY 90 176` (and the same with `xxxyxxxYY`) → `results/round33_e977_hubnorm.txt`. For each run whose frozen relator w lies in the hub's Aut-class, the script computes an automorphism N with N(w) = hub word (cyclically, up to inversion), and gives the run's partners in hub coordinates.

- Sym(H₀ = x⁴yx³y⁻²) is trivial (8 words at minimal level). Sym(x³yx³y⁻²) = {±I}.
- Run A (states 97–114) and run B (123–129) both have normaliser N_A = N_B = [[4,9],[−1,−2]]. Run C (169–175) has N_C = [[11,21],[−1,−2]]. Matrix multiplication gives N_C⁻¹N_A = h.
- In hub coordinates the partners are tower words x^{−k}y(x³y⁻¹)^j…, e.g. XXXXyXXXyXXXyXXXyXXXYxxxY (state 97) and XXXXXXXXXXyxxxYxxxYxxxy (state 169).
- `python3 experiments/round33_e977_frozenbfs.py xxxxyxxxYY 25 <run-A partner> <run-C partner> x¹⁸YX³Y x²²Y³` puts all four inputs in one component (87 classes, frontier exhausted). With partner cap 31 the run-B partner joins as well (13,216 classes; scratch run before this report was written, output not kept). So:
  - all three visits of o10 lie in one frozen family Fam(H₀, ·);
  - that family contains the Lemma-S partner t₂₁ = x¹⁸y⁻¹x⁻³y⁻¹ (T(2,21)) and t₂₁′ = x²²y⁻³ (T(3,22)).

  Output: `results/round33_e977_frozenbfs.txt`.
- The hidden reflection of x¹⁸YX³Y in hub coordinates is [[1,15],[0,−1]], and N_A⁻¹[[1,15],[0,−1]]N_A = −h.
- The o9 run (141–163) has N₉ = [[3,7],[−1,−2]]. Fam(x³yx³y⁻², ·) contains the run's partners and the T(2,21) relator x¹⁷y⁻¹x⁻⁴y⁻¹ (BFS cap 27: 297 classes, one component). The reflection of that relator is [[1,13],[0,−1]], and N₉⁻¹ρN₉ = −h.

**How to read this (computed).**
- A path that leaves a frozen family and comes back to it has monodromy N_back⁻¹·N_out times an element of Sym(H₀). Here Sym(H₀) is trivial, so that element is the identity.
- Along A → (C18, C19) → B the monodromy is I. Along B → o15 → o9 → o17 → C it is h.
- The sub-loop B → C crosses the o9 hub family, which contains a T(2,21) relator. Its monodromy is −ρ_U(t₂₁). Since −I ∈ D, the frame change that lets E977 escape is the hidden reflection of a T(2,·) relator living inside a non-torus hub family.
- This is the mechanism R32 found for E334's first escape (o8 hub, T(2,15)). There the reflection was reached through an explicit substitution junction. Here the certificate never visits the T(2,21) state; it only goes around it.

### 1.3 Direct certificates

`experiments/round33_e977_reflcert.py` builds a certificate in three parts:
1. the closure-tree path P from E977 to S = (H₀, t₂₁). S is closure orbit 15765, canonical length 33; the path was found with `r25orb --seeds … --explain`.
2. the hidden-reflection walk ρ(H₀) = H₀·∏ g_k t^{δ_k} g_k⁻¹, one factor for each y-letter of ψ⁻¹(H₀).
3. ρ(P)⁻¹.

Outputs:
- `certificates/round33_e977_refl_t21.json` (+ `_elem.json`): 285 moves (105 + 21 + 159), peak 1005, matrix [[13,24],[−7,−13]] = −h.
- `certificates/round33_e977_refl_t23.json` (+ `_elem.json`): the T(2,23) partner of the reading (3,4,2). 289 moves, peak 1017, the same matrix.

Checks, recorded in `results/round33_e977_verify.txt`:
- `experiments/round24_coordinator_acverify.py`: "ok": true for both.
- `experiments/round24_coordinator_chirality_replay.py` on the elementary expansions: OK, 0 failures, matrix [[13,24],[−7,−13]] for both.
- `experiments/round32_mech2_reflverify.py CERT 105 1 gap` and `CERT 106 0 gap`: GAP confirms that ψ is an automorphism, that ψ(x^n y²) ~ t, that ρ(t) ~ t, and that the matrix of ρ is the certificate's.

**computed**

The r26junc census of the cap-36 closure (ref = E977's local group) lists six torus families: T(2,9), T(2,11), T(7,10), T(2,21), T(2,23), T(3,22). It finds three hidden reflections outside the reference group. The first is HIDDEN-OUT for the T(2,21) relator in (xxxxyxxxYY, x¹⁸YX³Y), with ρ = −h. **computed**

## 2. Key test H

`python3 experiments/round33_e977_hubtest.py CKPT LMAX REF [--maxstates N] [--include-torus]`. The script looks at each closure orbit of canonical length ≤ LMAX and each relator H of that orbit:

1. It finds the readings H ≅ H(A,B,e): words of shape x^A y x^B y^{±e} at minimal level. The automorphism φ is checked by recomputing φ(H(A,B,e)) ~ H.
2. It lists the unimodular T(2,·) Lemma-S partners t (and t′ when \|a+A\| = 2).
3. It computes ρ_U = F·μ(ρ_t)·F⁻¹, where F is the orbit's frame.
4. If ρ_U ∉ D, it runs a bounded bidirectional BFS inside Fam(H, ·) between c and t.

Torus H is skipped by default, because R30's Theorem-T teleport already covers the torus families. A first run that included torus H only produced inconclusive BFS runs inside torus knot groups.

**E977 (positive control).** Results in `results/round33_e977_hubtest_e977control.txt` (cap-36 closure, LMAX 27, stopped after the first hub orbits for time).
- Orbits 13796, 13824 and 13979 (lengths 26–27) carry H₀ with the partners T(2,21) (a = 18) and T(2,23) (a = −19). ρ_U = −h ∉ D, and both partners are **in the family** (BFS 161–1031 states).
- The T(2,19) and T(2,17) partners (ρ_U = [[9,16],[−5,−9]] and [[17,32],[−9,−17]]) are not reached within partner cap 23–25.

**computed**

**Candidates.** Results in `results/round33_e977_hubtest_candidates.txt`, all with `--maxstates 3000`. The checkpoints are the R30/R31 teleport closures in the scratch directories bridgelemma/ and family31/:

| candidate | checkpoint | LMAX | REF |
|---|---|---|---|
| U₁₈ᵃ | u18a_c30_teleF.ckpt | 30 | `1,-1,0,-1;-1,0,-3,1` |
| V20a | v20a_c32_teleF.ckpt | 32 | `1,1,0,-1;-1,0,3,1;-1,0,0,-1` |
| V20b | f5_c30_tele.ckpt | 30 | `1,-3,0,-1;-1,0,-1,1;-1,0,0,-1` |
| V20c | v20c_c28_tele.ckpt | 28 | `1,1,0,-1;-1,0,3,1;-1,0,0,-1` |
| V22 | v22_c28_tele.ckpt | 28 | `1,3,0,-1;-1,0,1,1;-1,0,0,-1` |
| F₃ | f3_c28_tele.ckpt | 28 | `1,-3,0,-1;-1,0,-1,1;-1,0,0,-1` |

- The counts are those of row 5. No outside-D partner is BFS-connected.
- All 28 distinct outside-D triples are then separated by `experiments/round33_e977_quotsep.g`. It runs GQuotients onto a list of 40 small simple and quasisimple groups, and IsConjugate on the images of u and v^{±1}.
- Every separation is rechecked by `experiments/round33_e977_permcheck.py` (Python): the relation holds for the permutations, the conjugacy class of u is computed by closure, and neither v nor v⁻¹ lies in it.

**proved** for these states.

Coverage caveat: the test only sees hub states inside the given closures (canonical length ≤ cap), and only partners of Lemma-S shape. A positive answer would give an escape. A negative answer says nothing about finiteness.

## 3. The F-family hubs (V20b, V22, F₃)

R30's seed shapes put the hub states (x⁶yxy, x⁴Y^m X y^{m+1}) into the teleport closures of F₃ (m = 3), V20b = F₅ (m = 5) and V22 = F₆ (m = 6), with seed frame [[1,−2],[0,−1]].

In the coordinates of these states, `python3 experiments/round33_e977_partners.py xxxxYYYYYXyyyyyy` (m = 5) gives:
- the readings (±5, ∓6, 4) and (±6, ∓5, 4);
- their partners t = y⁷xy⁻⁶x (T(2,13)) and y⁴x⁻¹y⁻⁵x⁻¹ (T(2,9)), with t′ = y²x⁵ and its inverse respectively (T(2,5)).

So both readings give **one** frozen family Fam(H, [y²x⁵]), and every partner reflection in it lies outside D. The state's own partner u = x⁶yxy = x⁵(xy)² is a T(2,5) relator whose reflection lies inside D. The question is therefore whether u ∈ Fam(H, [y²x⁵]).

- **V20b (m = 5).** `python3 experiments/round33_e977_sl2sep.py xxxxYYYYYXyyyyyy xxxxxxyxy yyxxxxx 3 5 7 11 13`. The assignment x ↦ [[0,1],[10,4]], y ↦ [[0,3],[7,2]] satisfies H in SL(2,11) and generates SL(2,11) (GAP: order 1320). It gives tr u = 1 (order 6) and tr v = 9 (order 22). Recheck: `experiments/round33_e977_sl2check.g`. By contrast, S_n for n ≤ 7 (`round33_e977_permsep.py`) gives no separation.
- **F₃ (m = 3).** In A₇, u maps to an element of order 3 and v to one of order 7.
- **V22 (m = 6).** In PSL(2,25) both images have order 13, but they are not conjugate: the class of u has 600 elements and neither v nor v⁻¹ is among them. For V22, SL(2,p) with p ≤ 31 and the projective version (PSL(2,p)) with p ≤ 23 give no separation: almost all representations found are abelian, and the few non-abelian ones (p = 17) do not separate. For F₃ likewise no SL(2,p) or PSL(2,p) with p ≤ 23 separates (A₇ does).

Outputs: `results/round33_e977_fhubsep.txt`, `results/round33_e977_v20bhub.txt`.

So u ∉ Fam(H, [y²x⁵]) for m = 3, 5, 6. **proved**. A uniform proof for all m is **open**, since the separating quotient changes with m.

## 4. Q2: fake-torus neighbours

Commands: `gap -q -o 2g experiments/round33_e977_fakegroups.g` and `python3 experiments/round33_e977_homcount.py 5,7,11,13 …`. Output: `results/round33_e977_fakegroups.txt`.

| word (class) | Alexander profile | verdict | invariant that differs |
|---|---|---|---|
| XXXXYxxyyxxYYxYYxxy (V20b) | T(2,11) | not ≅ T(2,11) | \|Hom(·,SL(2,11))\| 1,320 vs 14,520; epimorphisms onto PSL(2,11): 0 vs 5 (profile up to index 7 equal) |
| XXXYYXXYxxyyxxYXXYY (V20b) | T(2,11) | not ≅ T(2,11) | \|Hom(·,SL(2,11))\| 1,320 vs 14,520; index-7 profile differs |
| XXXXXYXYXyyXYYxxxxyyxYY (U₁₈ᵃ) | T(3,7) | not ≅ T(3,7) | \|Hom(·,SL(2,7))\| 1,680 vs 5,712; profile differs at index 7 |
| XXXXYYxYXyyyyXYYYxyyxYY (U₁₈ᵃ) | T(3,7) | not ≅ T(3,7) | \|Hom(·,SL(2,7))\| 1,680 vs 5,712; profile differs at index 6 |
| XXXYYXXYY (E72-o9, control) | T(2,5) | invariants equal | (known T(2,5) group) |

**proved**: each "not ≅" rests on an explicit invariant, computed twice by independent code. These partner classes contain no T(2,·) relator, so they carry no hidden reflection. For all four, the question "is a hidden reflection behind the fake adjacency" has a negative answer.

## 5. Q3: E562

E562 = (x⁴y⁻¹x⁻³y⁻¹, xyx⁻¹y³x⁻¹yxy⁻³xy⁻³): T(2,7) + T(2,5), total length 25, order-12 reference group. R32 found that the plain closure closes at cap 42 with no escape.

All runs below: `results/round33_e977_e562.txt`. The binaries are built from experiments/round30_bridgelemma_famenum.cpp (famenum), round25_c4_orbit.cpp (r25orb) and round26_families_junctions.cpp (r26junc). REF is E562's 12-element reference group. All results are **computed**.

| step | command (scratch) | result |
|---|---|---|
| teleport strings | F0 = `7,2,xYXXXXYXXXYXXXYXXXXYxyxxxyxxxyxxxxyxxxyxxxy,1,-3,0,-1` (T(2,7) base family), F1 = `5,2,yxxxyxxxy…XXYX,-1,3,3,-8` (T(2,5) base family) | validation at cap 25 returns E562's own states with consistent frames |
| Theorem-T teleports | `famenum --fam F0 --cap 30`, `famenum --fam F1 --cap 29` (333 s) | 58 + 10 family states (F1 by \|r\|: 10:4, 13:2, 16:2, 19:2) |
| seeded closure | `r25orb --source xxxxYXXXY,xyXyyyXyxYYYxYYY --seeds e562_tele.seeds --cap 32 --store 34 --prodcap 44 --ref REF --stop-infinite` | 68 seeds: 12 new roots, 56 frame coincidences, **0 outside ref**. 68 orbits of length ≤ 32 (by length 25:1, 28:1, 29:3, 30:8, 31:13, 32:42). 334 coincidences and 7 stabiliser elements, **0 outside ref**. Generated group finite (12) |
| junction census | `r26junc --ckpt e562_c32_tele.ckpt --lmax 32 --ref REF` | Only the two base families T(2,7) and T(2,5) are met. 67 frame comparisons and 69 hidden reflections, **all in REF**. One junction orbit (E562 itself) |
| key test H | `round33_e977_hubtest.py e562_c32_tele.ckpt 34 REF` | no hub relator occurs (every orbit up to length 32 contains a torus relator, and no non-torus partner has an H(A,B,e) reading) |
| key test S | `round33_e977_substkeys.py E562 xxxxYXXXY xyXyyyXyxYYYxYYY 24` (R32's script, unchanged) | 2253 + 2252 substitution states (\|B\|, \|e\| ≤ 24), **0 matches** in both base families (base key lengths 22 and 34; R32's residue/length argument makes \|e\| ≤ 24 sufficient). The positive control (E334 state 87) is reproduced |
| key test S′ (t′-side) | `round33_e977_tprime_keys.py 30` | T(2,5) base key length 34 against 2: no match (row 3) |
| longer closed search | `r25orb … --seeds e562_tele.seeds --cap 44 --store 46 --prodcap 56 --ref REF --stop-infinite --maxorbits 30000000` (2008 s, 11.3M orbits stored) | **closed, no escape**: 1,957,964 orbits of canonical length ≤ 44, all expanded, pending 0. 21,113,922 coincidences and 1519 stabiliser elements, **0 outside ref**. Generated group finite (12) |
| junction census to 44 | `r26junc --ckpt e562_c44.ckpt --lmax 44 --ref REF` (3 min) | Still only the two base families. 1,957,914 comparisons and 1,957,916 hidden reflections, **all in REF**. Every orbit up to length 44 contains a base torus relator except 49 orbits of kind (other, other) |
| key test H to 39 | `round33_e977_hubtest.py e562_c44.ckpt 39 REF` (22,499 orbits) | no hub relator occurs |

**Status.** E562 survives every test of this battery. Recorded as a **new candidate** (no proof of anything beyond the bounds):
- E562 = (x⁴y⁻¹x⁻³y⁻¹, xyx⁻¹y³x⁻¹yxy⁻³xy⁻³), types T(2,7) + T(2,5), canonical length 25;
- local group of order 12 (REF above, dihedral);
- no escape in the plain closure to cap 42 (R32), and none in the teleport-seeded closure to cap 44 (closed: 1,957,964 orbits up to length 44, base+19);
- all 1,957,916 hidden reflections and 1,957,914 frame comparisons met up to length 44 lie in REF;
- key tests S, S′ and H negative.

By R28 Theorem 1.1 (REF has elements of order 3 and 6), an escape would have to come from a T(2,·) relator outside the two base families with ρ_U ∉ REF. Up to canonical length 44 no torus family other than the two base families occurs at all. **computed** (bounds only; E977 escaped at base+11, E562 is now closed to base+19).

## 5′. Q4: E334's second escape (partial)

`results/round33_e977_e334.txt`. E334's escape 2 (`certificates/round28_finiteness_e334_escape_2.json`, 215 moves, h₂ = [[−7,−6],[13,11]], trace 4, hyperbolic) is a palindrome in classes around a middle loop based at the hub class o7 = x²yx²y⁻² = H(2,2,2). o7 is visited by run 37–49 and run 133–166; the loop also passes o8 = H(3,2,2) once (122–126).
- Sym(o7) = {±I}. Normalisers: N₁ = [[1,2],[−1,−1]] and N₂ = [[15,8],[−2,−1]], with N₂⁻¹N₁ = −h₂. So the whole hyperbolic frame change happens between the two visits of the o7 hub class.
- o7's Lemma-S partners are T(2,13) (a = 11) and T(2,11) (a = 9), and o8's are T(2,13), T(2,15), T(2,17). In each hub's own coordinates their reflections have the form [[1,k],[0,−1]]. These all fix e₁, so any product of two of them from the same hub is unipotent. A search over \|k\|, \|l\| ≤ 40 finds no way to write h₂ = ±R₇(k)R₈(l) or ±R₈(l)R₇(k), with R₇ and R₈ the o7- and o8-reflections transported by N₁ (or N₂) and N₈ = [[−5,−2],[2,1]]. So escape 2 is not a composition of the Lemma-S reflection imports available at the hubs it visits. **computed** (partial). Whether the two o7 visits lie in one frozen family is undecided: the BFS in Fam(o7, ·) between their partners at partner cap 25 did not finish its first round in 600 s (o7 is short, so its family is wide).
- What drives escape 2 remains **open**. It is a genuine "non-reflection" monodromy of a hub family. A first check for Round 34: does Fam(o7, ·) admit an automorphism of infinite order (a hub-family symmetry beyond Sym(o7)) realised by the loop?


## 6. Leads for Round 34

1. **Hub-family teleport.** Make key test H part of the orbit engine. For every hub state met, seed the Lemma-S partner states (H, t) together with their transported frames. Decide membership of t in Fam(H, [c]) by finite quotients (non-membership) or by BFS/certificate (membership). On E977 the test already fires on hub states of canonical length 26–27, while the plain search needs cap 36. Then rerun the candidates at higher caps (34–36). Hub states not seen at the current caps are exactly where the E977 mechanism could still hide.
2. **The F-family hub, uniformly in m.** Prove that x⁶yxy is never conjugate to (y²x⁵)^{±1} in G_m = ⟨x, y | x⁴y^{m+1}x⁻¹y^{−m}⟩, for all m. Candidate tools: Brown's criterion (G_m is free-by-cyclic if the BNS condition holds) plus the solvable conjugacy problem, or a parametrised family of quotients. Also check whether other hub states of the F-family (for example F₃'s orbit 30504 hub x⁴y⁻¹x⁻³y⁴) come in parameter families.
3. **E334's second escape and hub-family monodromy.** h₂ is the monodromy between two visits of the o7 = H(2,2,2) hub class. It is not a product of the available Lemma-S reflections (§5′). Next steps: (a) decide whether the two o7 visits lie in one frozen family. BFS is too wide here; use conjugacy in G_{o7} (finite quotients for "no", an explicit conjugator for "yes"). (b) If they do, the loop realises a non-reflection self-map of Fam(o7, ·). Classify such hub-family monodromies, as a third mechanism next to collapse bridges (R31) and reflection imports (this round). Then test the candidates' hub states for it.

## 7. Files written

- research/round-33-e977.md (this file)
- Experiments:
  - experiments/round33_e977_lib.py, round33_e977_runs.py, round33_e977_hubnorm.py, round33_e977_frozenbfs.py, round33_e977_reflcert.py
  - experiments/round33_e977_hubtest.py, round33_e977_partners.py, round33_e977_sl2sep.py, round33_e977_sl2check.g, round33_e977_permsep.py
  - experiments/round33_e977_quotsep.g, round33_e977_permcheck.py, round33_e977_fakegroups.g, round33_e977_homcount.py
  - experiments/round33_e977_substkeys.py, round33_e977_tprime_keys.py, round33_e977_e334prod.py
- Certificates: certificates/round33_e977_refl_t21.json, round33_e977_refl_t21_elem.json, round33_e977_refl_t23.json, round33_e977_refl_t23_elem.json
- Results:
  - results/round33_e977_runtable.txt, round33_e977_hubnorm.txt, round33_e977_frozenbfs.txt, round33_e977_verify.txt
  - results/round33_e977_hubtest_e977control.txt, round33_e977_hubtest_candidates.txt, round33_e977_v20bhub.txt, round33_e977_fhubsep.txt
  - results/round33_e977_fakegroups.txt, round33_e977_tprime_keys.txt, round33_e977_e562.txt, round33_e977_e334.txt, round33_e977_lean.txt
- Lean: lean/ACResearch/Round33/E977CorS.lean (Corollary S′ arithmetic; compile log `results/round33_e977_lean.txt`; no sorry, no native_decide; `#print axioms` for all four theorems).

Scratch (not committed): /tmp/claude-0/s/481689775154/scratchpad/e97733. It holds the E977 cap-36 closure e977_c36.ckpt, the E562 closures, the GAP and driver scripts, and the seed files.
