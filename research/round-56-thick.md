# Round 56 — track thick: the two S₂(a) counterexamples confirmed, Conjecture P, m = 33 closed (D3 for m ≤ 33), 6,800+ certificates in Lean

**No disproof is claimed.** No D_FAIL orbit with trivial group was found. m = 33 is completely enumerated, and **all 4,482 of its D_FAIL orbits now have a certified non-trivial quotient**, so D3 holds for m ≤ 33 (computed; §2). All 142 two-generator census orbits are certified as well. 6,859 certificates are now kernel-checked in Lean (§3.1), among them every D_FAIL orbit of m = 32 and m = 33.

| # | question | result | label |
|---|---|---|---|
| 1 | DM check of the two S₂(a) counterexamples | **Confirmed by a new program** (`round56_thick_dmverify.py`, no code shared with dm52 or Rounds 51–55) that also checks that each witness is a genuine genus-3 Heegaard diagram (P_α planar, β a complete meridian system): 6 DM diagrams per orbit, all 126 diagram verdicts and dual readings agree with dm52; Round 51's `dmcheck` agrees; the dual readings present the trivial group (GAP) | computed (three programs) |
| 1′ | S₃ beyond length 2 | **Every** level slide of every known DM diagram of S³ (104 diagrams, 21 readings, 1,950 slides, m = 27–33) gives a non-DM diagram, but a wave appears only when the reading has a relator of length 2; otherwise always a reducing cut, made by sliding a β-curve over a β-curve that meets some α-curve once (**mechanism M1**, 1,620 / 1,620). Every known DM S³ diagram has a cancelling pair (**Conjecture P**; P alone implies D3 for tight orbits). **Lemma L_k** (Remark L3 for every length k). The three open m = 33 D_FAIL orbits of Round 55 whose level sets contain a relator of length 3 are **non-trivial (PSL(2, 131))**, so the data contain no S³ test case at length 3 | Lemma L_k proved (from Remark L3, Lemma S′, Theorem S₃(2)); **S₃ for length 3: open**; data computed; P and S₃(1) conjectured |
| 2 | m = 33 | **Complete** (skeleta 1,203–1,260 this round): 14,551 DM diagrams, 8,234 orbits, **4,482 D_FAIL** (every candidate is D_FAIL), **all 4,482 certified non-trivial** (PSL(2, p), and A₅ for two): **D3 holds for m ≤ 33**. 21 orbits with trivial group (Tietze substitution), **all PRE_D_OK** | computed (dm52 enumeration, re-checked diagram by diagram by a second program; certificates checked by permcheck and GAP; Lean for 4,482 of them) |
| 3 | Lean | **6,859 theorems compiled** (`Nontrivial (PresentedGroup rels)`, Möbius encoding): all 2,235 m = 32 certificates of Round 54 (so with Round 55, all 2,435 m = 32 D_FAIL orbits are in Lean), 4,482 m = 33 D_FAIL orbits, and 142 census orbits | Lean (theorem names in §3.1) |
| 3′ | census | **all 142 certified non-trivial** (PSL(2, q), q ≤ 239; the last two have torus relators and need p = 139). So no two-generator census orbit is S³ | computed |

Conventions as in Rounds 51–55. Commands for every computation are in `experiments/round56_thick_runs.sh`. "D_FAIL",
"CAND", "PRE_D_OK", "DM", "wave", "reducing cut" are used as in Round 55 §1 and Round 54 §3.1.

## 1. Decisive question 1: Conjecture S₃ beyond length 2

### 1.1 The two S₂(a) counterexamples: an independent DM check (computed, three programs)

`experiments/round56_thick_dmverify.py` is new and shares no code with dm52 or with the Python checkers of Rounds
51–55; it uses only dm52's witness format (bands `pairs`, rotations `rot`, twists `t`) as input data. Per diagram it
checks, with its own conventions:

* (P1) the two holes of each α-curve have equal degree;
* (P2) the arc system is a **plane** graph: the faces of the rotation system φ = σ∘α give V − E + F = 2 with the
  graph connected (so P_α is a sphere with six holes and Σ has genus 3). Round 51's `dmcheck` does not test this;
* (P3) the closed β-curves traced through the gluing are exactly three and read the claimed relators (up to rotation
  and inversion of each); the letter convention is found by the match (convention 0 in every case);
* (P4) the dual reading (each α_g read along its points, letter b_i^{±1} by the crossing direction of β_i);
* (P5) the dual Whitehead graph is connected, so Σ − β is connected, hence a sphere with six holes, and β is a
  complete meridian system: **the witness is a genus-3 Heegaard diagram**;
* (P6) DM: both readings cyclically reduced, both Whitehead graphs connected without a cut vertex, and no Whitehead
  automorphism of F₃ (own enumeration of all 96 of type II) shortens either reading.

Input: Round 55's `dm52 --dtest --list` file of the two orbits (126 diagrams of all level-set members; copied from
Round 55's scratch).

| check | (xYY, yyyZ, xyxZZyyyzyyyZZxZZyyyzyyyZZ) | (xYYY, xYYYYZ, xxYYYXzxxYYYYYYYxzYYYxz) |
|---|---|---|
| DM diagrams (round56_thick_dmverify) | **6**, all at the reading YzzYxYzzY, yyZy, xYzzyzzYxyyzyyxyyzyy | **6**, all at YYYx, YYYYxxYZYxx, YYXXyzYYYYYzyXXYYz |
| (P2) plane, (P5) complete β | 6 / 6 (V − E + F = 2, F = 29 = m − 4) | 6 / 6 |
| dual reading (P4) | zxzz, XZyzzzzzyZXXzzyzzX, xxzYzxxzzzz (letters b₁b₂b₃ = xyz) | ZyyZZyyZx, XzYYZYYzXZZYZZXZZYZZ, zzzY |
| group of the dual reading (GAP, `Size`) | 1 | 1 |
| all 126 diagrams: verdicts | dm52 DUALMIN 12 / WAVE 77 / BOND 37 = new program DM 12 / (CUTVERTEX 29 + LOOP 48) / NOT_MINIMAL 37, **diagram by diagram** | |
| dual readings | identical to dm52's on all 126 diagrams | |
| Round 51 `dmcheck` (`--cols 2,3`) | DM 12, CUTVERTEX 29, LOOP 48, REDUCING_CUT 37 | |

So **both orbits have DM diagrams (computed by three programs; the new one also checks that the witnesses are genuine
Heegaard diagrams)**, both groups and both dual groups are trivial (S³ by Perelman), and both level sets have no
relator of length ≤ 2 (Round 55, two programs, coordinator). **Conjecture S₂(a) is false** (computed, independently
checked). The DM readings have shortest relators of length 4, each with a generator occurring once (yyZy, YYYx).

### 1.2 How the level slides of S³ DM diagrams become non-DM (computed)

`round54_thick_slide.py` (Round 54; realises every level Whitehead move of a DM diagram as an α-handle slide by
Lemma S′ and computes the slid diagram) was run on the two orbits of §1.1 and on the three S³ orbits of m = 33
whose keys have a relator of length 2 (`dm52 --dtest --list`, new this round). `round56_thick_s3slides.py` (new)
summarises these with Round 54's runs on all S³ DM diagrams listed then (esc, esc31, s3all) and classifies every
reducing cut by its length-reducing Whitehead automorphisms of the slid dual reading (own enumeration). Results
(`results/round56_thick_s3slides.txt`):

| DM S³ diagrams, by the shortest relator in which a generator occurs once | DM readings | diagrams | level slides | slid diagram has a wave | slid diagram has a reducing cut, no wave | slid diagram DM |
|---|---|---|---|---|---|---|
| length 2 (Yx, Zx, zx, yZ) | 16 | 37 | 330 | **330** | 0 | 0 |
| length 4 (ZZZx, xzzz, YYYx, yyZy, xxZx) | 4 | 43 | 948 | 0 | **948** | 0 |
| length 6 (xzzzzz) | 1 | 24 | 672 | 0 | **672** | 0 |
| total | 21 | 104 | 1,950 | 330 | 1,620 | 0 |

Facts read off this table (computed):

1. **Every** level slide of every known DM diagram of S³ (104 diagrams, 21 DM readings, m = 27–33) gives a non-DM
   diagram. So Conjecture S₃ holds for all of them, in the strong form "every level slide", including both S₂(a)
   counterexamples (144 / 144 slides) and the new m = 33 DM reading ZZxYxZZx, xxZx, xxzxxyXzzxxzzXyxxzxxy (12 / 12),
   which belongs to the S³ orbit of xY, xxxZ, xxxzxxxZZyxxyZZxxxzxxxZZyZZ (its DM reading has no relator of length 2,
   although other members of its level set do).
2. **Waves come from slides only when the DM reading has a relator of length 2.** In the 67 DM diagrams whose
   shortest single-letter relator has length 4 or 6, none of the 1,620 slides produces a wave; every slid diagram
   has a reducing cut (a Lemma D curve). So none of the 54 and 23 wave diagrams of the two S₂(a) orbits is a
   single level slide of one of their DM diagrams; the expectation
   of the Round 56 plan ("their waves should come from a level slide") is not what happens for one slide.
3. **Mechanism M1.** In all 1,620 reducing cases, some length-reducing Whitehead automorphism of the slid dual
   reading is a slide of a β-curve over a β-curve whose relator has a generator occurring once (a curve β_i meeting
   some α_g exactly once). In the two S₂(a) orbits it is always β₃ (the longest relator) slid over β₁ or β₂ (the
   two single-letter relators), in Round 54's m = 29 rows β₂ or β₃ over β₁.
4. **Every one of the 21 DM readings has a relator in which some generator occurs exactly once** (equivalently,
   its DM diagrams contain a cancelling pair α_g, β_i meeting once). In the 5 readings without a relator of length
   2 the shortest such relator is ZZZx, xzzz, xzzzzz, YYYx, yyZy or xxZx, i.e. g·h^j with j = 3 or 5. None of the
   21 readings has a relator of length 3.

**Conjecture P (new; conjectured; computed on the 104 DM diagrams above and on all 31 of m = 33 below).** Every DM genus-3 diagram of S³
contains a cancelling pair (some α-curve meets some β-curve exactly once).

**Conjecture P at m = 33 (computed on the complete enumeration).** The 21 orbits of m = 33 recognised as S³ (§2.1) have
31 DM diagrams in all, at one DM reading per orbit (orbit table `results/round56_thick_m33_L33abc.dmorb.tsv.gz`).
Every one of these 21 readings has a relator in which some generator occurs exactly once. The shortest such relator
has length 2 in 12 orbits (18 diagrams), 4 in 7 (11), 6 in 1 and 8 in 1; none of the readings has a relator of
length 3. So Conjecture P holds for every DM diagram of every S³ orbit of m = 33 that the Tietze test recognises.
Only 5 of these 21 orbits went through the slide test (§1.1–1.2), which needs `--dtest --list` of the orbit. For
Round 55's S³ orbits with a one-letter relator in the key, that run did not finish within 300 s (level sets of up to
1,522 readings), and the 6 new S³ orbits were not tried.

**Conjecture S₃(1) (new; conjectured, computed on 1,950 / 1,950 slides).** If a DM genus-3 diagram of S³ contains a
cancelling pair (α_x, β₁), then it has a level α-slide whose result has a wave (if |r₁| = 2) or a reducing β-slide
over β₁ or over another curve of a cancelling pair (if |r₁| ≥ 4).

Conjecture P and Conjecture S₃(1) together give Conjecture S₃, hence D3∞ (Round 54 §3.1). Theorem S₃(2) is the case
|r₁| = 2 of S₃(1) (with the wave). Round 55's S₂(a) is a different, orbit-level statement (a relator of length ≤ 2
somewhere in the level set); it fails, but P holds for both of its counterexamples. In a tight orbit (no primitive relator) no minimal representative has a
relator with a single letter (primitivity is Aut(F₃)-invariant, Round 54 row 3), so the diagrams of a tight D_FAIL
orbit are DM diagrams without a cancelling pair: **Conjecture P alone would imply D3 for every tight orbit**.

### 1.3 Length 3: what is proved and what the data say

**The extension of Theorem S₃(2) to a relator of length 3 is not proved this round (open).** What is proved is
the necessary condition below. The data of §1.2 suggest a different route (Conjecture P with mechanism M1; §5, lead 1).

**Lemma L_k (proved; a direct extension of Remark L3, using Lemma S′ and Theorem S₃(2)).** Let R be a minimal
representative of a D_FAIL S³ orbit with a relator r₁ = x w₁ ⋯ w_{k−1} (k ≥ 3) in which x occurs once. The two
"end moves" φ₀ (merge the hole x with w₁⁻¹ along the β₁-arc between them: r₁ ↦ x w₂ ⋯ w_{k−1}) and φ₂ (merge X
with w_{k−1} along the other arc at x) change |R| by Δ₀ = deg x − 2·#(x–w₁⁻¹ arcs) and Δ₂ = deg x − 2·#(X–w_{k−1}
arcs). Both are ≥ 0, and if Δ = 0 the orbit has a minimal representative with a single-letter relator of length
k − 1 (φ(R) is minimal and, by Lemma S′, the reading of a DM diagram). *Proof.* Exactly Remark L3, with k − 1 in
place of 2. ∎ Hence, for k₁ = the least length of a single-letter relator over all minimal representatives of a
D_FAIL S³ orbit: k₁ ≠ 1 (Corollary US), k₁ ≠ 2 (Corollary of Theorem S₃(2)), and at k₁ both end moves of every
single-letter relator of length k₁ are strictly lengthening. For k₁ = 3 this is Remark L3. It is a necessary
condition only.

**Data at length 3 (computed).**

* No DM reading of S³ known (§1.2, and all 21 S³ orbits of m = 33) has a relator of length 3. Among the keys of
  the 21 S³ orbits of m = 33, only (xYY, yyyZ, …) has a relator of length 3; that representative has wave diagrams,
  and the DM diagrams of the orbit sit at YzzYxYzzY, yyZy, ….
* Among the m = 33 DM readings of Round 55's segments, 123 have a relator of length 3.
* **Three open D_FAIL orbits of m = 33 have minimal representatives with a relator of length 3**:
  (xYY, xxxZXZXZxxy, xzxzxZZZZxzxzxZZZZZ), (xYY, xxxZZXZZXZZxxy, xzzxzzxZZZZZZZZZ), (xYZ, xZZyxZZZyxZZZy,
  xzYYYxzYYYxzYYYY) (level sets 3, 3, 1; `round55_thick_levelset.py`). Their end moves are strictly lengthening, by
  12, 9 and 5 letters (least increase over all Whitehead automorphisms that shorten the length-3 relator; own
  enumeration), so Remark L3 says nothing about them. They were the only such orbits among Round 55's 156 open ones. Being
  D_FAIL, they would be D3 counterexamples iff their groups were trivial. §2.2 certifies all three (PSL(2, 131)).
  The orbits still open at the end of §2.2 have no relator shorter than 7 anywhere in their level sets
  (`round55_thick_levelset.py`).

## 2. Decisive question 2: m = 33 finished

### 2.1 Segment 3 and the chain on the complete enumeration (computed)

`dm52 --dmenum 33 33 L33s3 --from 1203 --timelimit 4800` (Round 52 engine, unchanged) ran from 01:57 to 02:32 UTC
under a machine load of 10–16. It ended with **`COMPLETE from 1203 to 1261`**: 58 skeleta with 12 edges,
399,656,472 traces, **6,918 distinct DM diagrams in 5,126 orbits** (1,805.7 s of enumeration plus the orbit pass).
So the m = 33 enumeration is complete: skeleta 0–949 (Round 55 segment 1), 950–1,202 (Round 55 segment 2) and
1,203–1,260 (this round).

| step | result |
|---|---|
| union with Round 55's tables (`results/round55_thick_m33_L33ab.{dm,dmorb}.tsv.gz`; the scratch copies used are byte-identical to the committed files) | **14,551 distinct DM diagrams** (7,633 + 6,918, no overlap) in **8,234 orbits** |
| `--dmfilter` on the union (now final, since the enumeration is complete) | **4,482 CAND**, 3,752 PRE_D_OK, 0 level-set overflows |
| Round 55's 1,562 D_FAIL orbits | all 1,562 are CAND again (none lost) |
| `--dtest --list` on the 2,920 new candidates | **2,920 D_FAIL** (8 min) |
| **D_FAIL orbits of m = 33** | **4,482** (1,562 + 2,920) |

**Independent check of the diagrams (computed, new program).** `round56_thick_dmverify.py` (§1.1) on all 14,551 DM
diagrams of the union: **14,551 DM** (P1–P6 hold; every arc system is plane with F = 29 faces, every β system is
complete), and the dual readings agree with dm52's on 14,551 / 14,551 (61 s). On the 4,493 diagrams that
`--dtest --list` lists for the 2,920 new candidates (all diagrams of all members of their level sets): **4,493 DM**
(18 s). The program checks the listed diagrams; it does not re-enumerate them, so the completeness of the
enumeration still rests on dm52 alone.

As at every m ≥ 27, every CAND orbit is D_FAIL. m = 33 has about twice as many orbits as m = 32 (8,234 against
4,095 in Round 54; D_FAIL 4,482 against 2,435).

**S³ orbits at m = 33 (proved by Tietze substitution; S³ by Perelman; the list comes from a computed search).**
Round 55's substitution test (`obviously_trivial` of `round55_thick_m33sum.py`) on all 8,234 orbit keys finds **21**
with trivial group. 15 are Round 55's; 6 are new: (x, xY, xzxZXzXZxzxZYzXZxzxZYZxzxZXzYZ),
(x, xY, xzxZxzxZxzxZxzxZxzxZyzxZyZxzyZ), (x, xY, xzxZxzxZxzxZyzxZyzxZyZxzyZxzyZ),
(x, yZ, xYYYYYYzzyZZZyzzyZZZyzzyZZZyzz), (xY, xxYYYxxZ, xxxYZYxxxYZYxxZyyZxxYZY) and
(xY, xxYYYxxZ, xxxYZyyXXyyXXyyZYxxxYZY). **All 21 are PRE_D_OK; none is a candidate.** The list is in
`results/round56_thick_m33.txt`.

### 2.2 Certificates for the 4,482 D_FAIL orbits (computed)

Every certificate below is a homomorphism onto a non-trivial permutation group, given by the permutation images of
x, y, z. Each is checked by Round 48's `permcheck`: every relator of the **original** key acts trivially, and some
generator acts non-trivially. Each is checked a second time in GAP (`round56_thick_imgsize.py`, new): the relators
evaluate to the identity, and the order, transitivity and simplicity of the image G = ⟨P_x, P_y, P_z⟩ are computed.
**The image group named in the table is the one GAP computes**, not the label of the search.

| stage (program, range) | orbits in | certified | image group (GAP) |
|---|---|---|---|
| Round 55: `pslq --trace`, p ≤ 113 (`certificates/round55_thick_m33_partial.json`) | 1,562 | 1,406 | PSL(2, p) for all 1,406 |
| this round: `pslq --trace` for p ≤ 13, then 17 ≤ p ≤ 61, then 67 ≤ p ≤ 113, on the 2,920 new D_FAIL orbits (`round56_thick_m33_pslq.json`) | 2,920 | 2,497 (2,028 + 455 + 14) | PSL(2, p) for all 2,497 |
| open after the PSL(2, p ≤ 113) chain: Round 55's 156 + 423 new; 246 with a primitive relator, 333 tight | 579 | | |
| `pslsearch` p ∈ {7, 11, 13, 17, 19, 23}, tight orbits | 333 | 297 | PSL(2, 11) 123, PSL(2, 13) 113, PSL(2, 17) 43, PSL(2, 19) 14, PSL(2, 23) 2; **A₅** 2 |
| `--scan2` 5 ≤ q ≤ 1500, 12 s per orbit, orbits with a primitive relator | 246 | 233 | PSL(2, q), q ∈ {11, …, 181} |
| relator products (`round56_thick_relprod.py`), then `--scan2`, tight | 36 | 12 | PSL(2, q), q ∈ {29, 31, 37, 41} |
| `pslsearch`, primitive orbits left by `--scan2` | 13 | 2 | PSL(2, 19), PSL(2, 11) |
| `pslq --trace`, 113 < p < 200 (complete for keys in which a generator occurs once) | 35 | 4 | PSL(2, 139) 3, PSL(2, 181) 1 |
| GAP `GQuotients` onto 32 small simple groups | 31 | 0: Round 55's `round55_thick_gq.g` stopped at once with a coset-enumeration error; the copy `round56_thick_gq.g`, which catches it, had not finished the first orbit after 3 min and was stopped | — |
| `--scan2` with 100 s per orbit, the primitive orbits still open | 7 | 7 | PSL(2, q), q ∈ {23, 61, 223, 419, 431} |
| `--scan3b` q ∈ {29, 31, 37, 41, 43, 47}, pair xy, 30 s per orbit, the tight orbits still open | 24 | 17 | PSL(2, q), q ∈ {29, 31} |
| `--scan3b` q ∈ {53, …, 97}, pair xy, 120 s per orbit, the 7 orbits still open | 7 | 5 | PSL(2, q), q ∈ {53, 59, 79} |
| `--scan3b` with the generator pair yz (r₂ = yzyzyZZZZZZ involves only y and z), the last 2 | 2 | 2 | PSL(2, 29) (found at q = 29 at once) |
| **total** | **4,482** | **4,482** | PSL(2, p) for all but 2 (A₅) |

The 579 orbits left open by the PSL(2, p ≤ 113) chain (Round 55's 156, and 423 of the 2,920 new ones) split into
246 with a primitive relator and 333 tight orbits (no primitive relator; `round54_thick_tight.py --prim`). The
relator products (`round56_thick_relprod.py`, new) replace r_i by a cyclically reduced product r_i · g r_j^{±1} g⁻¹
whose new relator is primitive. This keeps the normal closure, so the group is the same, and the certificate is
re-checked on the original key.

**Image groups.** GAP finds G = PSL(2, p) (|G| = p(p² − 1)/2, G simple and transitive on p + 1 points) for every
certificate except two: for (xxxxYXXXY, xxxxxxxZZZyy, yzyzyZZyzyZZ) and (xxxxYXXXY, yzzyzzyZZZ, xxxxxxxyyzzzzz),
pslsearch's "PSL(2, 11)" certificate has image **A₅** (order 60, transitive on the 12 points of P¹(F₁₁)).
The three m = 33 D_FAIL orbits with relator x⁴YXY (the relator of Round 55's two hardest m = 32 orbits) are certified:
(xxxxYXY, xyxYYYZxyxYYZ, yzzzzzyzzzzzz) and (xxxxYXY, yzyzyZZZZ, xyxYYYYYYYYYzyzyz) by PSL(2, 11), and
(xxxxYXY, yzyZyzyZZ, xyxYYYYYYYYYYYzyz) by PSL(2, 5). The exact-character method of Round 55 was not needed.

**The three length-3 orbits of §1.3** are non-trivial: (xYY, xxxZXZXZxxy, xzxzxZZZZxzxzxZZZZZ),
(xYY, xxxZZXZZXZZxxy, xzzxzzxZZZZZZZZZ) and (xYZ, xZZyxZZZyxZZZy, xzYYYxzYYYxzYYYY) all map onto **PSL(2, 131)**
(scan2 through a Nielsen substitution; permcheck, GAP). So none of the three test cases for S₃ at length 3 is S³.

**No D_FAIL orbit of m = 33 remains open.** The last two, (xxYXYxYXY, yzyzyZZZZZZ, xyxYYYYYZYZYZ) and (xxxYXXY, yzyzyZZZZZZ, xxyxxYYYYYZYZYZ), share r₂ = yzyzyZZZZZZ. They resisted pslsearch (p ≤ 23), single relator products, `--scan3b` with the pair xy up to q = 97, and Todd–Coxeter with 2,000,000 cosets (`round56_thick_tc.g`; no conclusion, `results/round56_thick_m33_tc.txt`). With the pair yz, `--scan3b` found PSL(2, 29) for both at once. The last orbits are all tight: the 246 orbits with a primitive relator were certified by `--scan2` (240; the last 7 only with 100 s per orbit, q up to 431), pslsearch (2) and the trace search 113 < p < 200 (4).

### 2.3 Consequence

**D3 for m ≤ 33 (computed).** All 4,482 D_FAIL orbits of m = 33 have a certified non-trivial quotient (PSL(2, p) for 4,480 and A₅ for 2; permcheck and GAP for every one; Lean for every one, §3.1), so none of them is S³. Rounds 48–55 did the same for every D_FAIL orbit with m ≤ 32 (with Round 55's Lean files and §3.1, every m = 32 one is now in Lean too). So **D3 (no D_FAIL orbit is S³) holds for every m ≤ 33**. This rests on dm52's enumeration and dtest: the enumeration is computed by one program, and the DM property of every listed diagram is re-checked by a second program (§2.1). It says nothing about m ≥ 34, and **no D_FAIL orbit with trivial group was found**.

## 3. Decisive question 3: Lean, and the census

### 3.1 PSL(2, p) certificates in Lean through the Möbius encoding (Lean)

`experiments/round56_thick_leanmob.py` is new. It reuses Round 55's matrix recovery `from_cert` of
`round55_thick_mob.py`, which recovers a matrix of SL(2, F_p) from each permutation of a permcheck-format
certificate and checks that every relator evaluates to a scalar. The generator writes Lean files in the namespace
`ACResearch.Round56.<File>`. Each orbit gets `oK.nontrivial : Nontrivial (PresentedGroup rels)` for the three
relators of its key. The generator images are `Equiv.Perm (Fin (p + 1))`, given by Möbius maps computed with `Nat`
arithmetic. Every relator is checked pointwise by `decide +kernel`, and a generator that moves a point is not 1. If x
acts trivially, another generator is used (the Round 55 generator assumed x). No `sorry`, no `native_decide`. The
theorem of every m = 33 D_FAIL orbit is listed in `results/round56_thick_m33.txt`.

| files (`lean/ACResearch/Round56/`) | certificates | theorems | compiled | wall-clock s (per file) | `#print axioms` lines |
|---|---|---|---|---|---|
| ThickMob33a–f | Round 55's m = 33 certificates (`round55_thick_m33_partial.json`) | 1406 | 6 / 6 files | 350, 297, 252, 289, 290, 279 | 1406 |
| ThickMob32a–j | Round 54's m = 32 D_FAIL certificates (`round54_thick_m32_partial_nontrivial.json`, the CAND/D_FAIL NONTRIVIAL rows of `results/round54_thick_m32.txt`) | 2235 | 10 / 10 files | 287, 274, 257, 222, 248, 220, 178, 203, 184, 157 | 2235 |
| ThickMob33na–nj | this round, m = 33, pslq chain (`round56_thick_m33_pslq.json`) | 2497 | 10 / 10 files | 268, 275, 266, 205, 221, 203, 183, 183, 190, 183 | 2497 |
| ThickMobOpenTa, Tb | this round, open m = 33 orbits, pslsearch (`round56_thick_m33_open.json`) | 297 | 2 / 2 files | 108, 102 | 297 |
| ThickMobOpenPa, Pb | this round, open m = 33 orbits, scan2 (same file) | 233 | 2 / 2 files | 108, 107 | 233 |
| ThickMobOpenR, S, B, C, D | this round, open m = 33 orbits: relator products, pslsearch, pslq 113 < p < 200 (R); scan2 with 100 s per orbit (S); scan3b (B, C, D) (same file) | 49 | 5 / 5 files | 28, 33, 20, 5, 5 | 49 |
| ThickCensus56 | this round, the 142 census orbits (`round56_thick_census.json`) | 142 | 1 / 1 files | 128 | 142 |
| **total** | | **6859** | **6859 theorems compiled** | | |

Every compiled file printed one `#print axioms` line per theorem, each `[propext, Classical.choice, Quot.sound]`, and
no error. Kernel cost: about 0.4 s of CPU per orbit for p ≤ 113 (a 40-orbit test file took 16.5 s of user time,
including the Mathlib import). The wall-clock times above are inflated by a machine load of 10–16 on 4 cores.
Memory: the peak resident size is that of the Mathlib import (≈ 4.4 GB, mostly mapped `.olean` files), plus about
0.5 GB per 235 orbits.

**Not moved to Lean this round.** The PSL(2, p) certificates of Rounds 48–53 and of Round 54's m = 31 and census
files (about 25,000 orbits in all, most of them not D_FAIL) were not moved. Round 54's `ThickCert31` and Round 55's
`ThickCert32`, `ThickMob32`, `ThickMob` and `ThickCensus` already cover 32 of the 33 m = 31 tight orbits of Round 54 and the 200 m = 32
orbits of Round 55. So in Lean, the D_FAIL orbits of m = 32 are covered in full (2,235 here + 200 in Round 55 = 2,435), and those of m = 33 in 4,482 of 4,482 cases.

### 3.2 The 142 two-generator census orbits: all certified (computed; Lean `ThickCensus56`)

These orbits are PRE_D_OK, not D_FAIL, so they bear only on the S³ census, not on D3. All 142 have a primitive
relator (`round54_thick_tight.py --prim`). Round 55 planned the trace search 113 < p < 200 for them. That search is
complete only for keys in which some generator occurs exactly once (11 of the 142). So `--scan2` was used instead:
a two-generator F_q-point scan after a Whitehead descent of the primitive relator, run as
`round54_thick_tight.py --scan2 5 1500 12 --fast` (12 s per orbit).

| step | certified |
|---|---|
| `--scan2` (first run, machine load ≈ 16) | 140 |
| `--scan2` (second run, lower load: the 12 s limit reaches larger q) | 141, adding (xYYZyZ, yyyzzzzzzz, xxxxxxxxxxxxYYZ) → PSL(2, 139) |
| `pslq 139 7 --trace --pmin 139` on the last orbit (xYZYxZXZ, xYxZZZZZZZ, xYYYYYYYYYYYY) | PSL(2, 139), in 0.4 s |
| **total** (permcheck 142 / 142; GAP: image PSL(2, q) of full order, simple, for all 142) | **142 / 142** |

q used: 11, 13, 17, 19, 23, 29, 31, 37, 41, 59, 61, 131, 139, 149 and 239. The last two orbits have torus
relators, which is why p = 139 was tried for the last one. For (xYZYxZXZ, xYxZZZZZZZ, xYYYYYYYYYYYY), r₃ gives
x = y¹², and r₂ becomes y²³ = z⁷, a central element. In an irreducible SL(2, ℂ) representation it is ±I, so the
images of y and z have orders dividing 46 and 14. The natural choice, orders 23 and 7 in PSL(2, p), needs
p ≡ ±1 mod 23 and p ≡ ±1 mod 7, and 139 = 6·23 + 1 = 20·7 − 1 is the least such prime. For (xYYZyZ, …),
r₂ = y³z⁷ is central in the same way (orders 3 and 7 need only p ≡ ±1 mod 7). **No two-generator census orbit is S³**
(computed). Certificates: `certificates/round56_thick_census.json`.

## 4. Files written this round

* `research/round-56-thick.md` (this report).
* `experiments/round56_thick_dmverify.py`: an independent DM verifier for dm52 witnesses. It checks P1–P6 of §1.1: a
  plane arc system (V − E + F = 2), a complete β system, the reading and dual reading, and Whitehead minimality with its
  own 96 automorphisms.
* `experiments/round56_thick_s3slides.py`: summary and classification of the level slides of DM S³ diagrams (§1.2).
* `experiments/round56_thick_relprod.py`: relator products with a primitive new relator (§2.2).
* `experiments/round56_thick_imgsize.py`: GAP script generator that re-checks certificates and names the image group
  (§2.2).
* `experiments/round56_thick_m33sum.py`: the per-orbit m = 33 summary.
* `experiments/round56_thick_gq.g`: Round 55's GQuotients script with errors caught (§2.2).
* `experiments/round56_thick_tc.g`: Todd–Coxeter (coset enumeration over the trivial subgroup) with a coset limit
  (§2.2).
* `experiments/round56_thick_leanmob.py`: the Möbius Lean generator with the Round 56 namespace (§3.1).
* `experiments/round56_thick_runs.sh`: reproduction commands.
* `results/round56_thick_dmverify.txt`: output of the new verifier on the 126 diagrams of the two S₂(a) orbits.
* `results/round56_thick_s3slides.txt`: the slide table of §1.2 per DM reading.
* `results/round56_thick_m33.txt`: m = 33 complete: counts, the 21 S³ orbits, every D_FAIL orbit with its certificate
  file, image group and Lean theorem, or OPEN.
* `results/round56_thick_m33_tc.txt`: the Todd–Coxeter runs on the open D_FAIL orbits.
* `results/round56_thick_m33_L33abc.dm.tsv.gz`, `results/round56_thick_m33_L33abc.dmorb.tsv.gz`: the united DM table
  and orbit table of all three segments. `results/round56_thick_m33_filter.tsv.gz`: the `--dmfilter` verdicts of the
  8,234 orbits.
* `certificates/round56_thick_m33_pslq.json` (2,497 orbits), `certificates/round56_thick_m33_open.json`
  (579 orbits), `certificates/round56_thick_census.json` (142 orbits).
* `lean/ACResearch/Round56/Thick*.lean`: the 36 files of §3.1. No file imports another new file.

## 5. Leads for Round 57

1. **Prove Conjecture P, or S₃(1), with the destabilisation of Lemma H.** A cancelling pair (α_x, β₁) with
   |r₁| = k gives a genus-2 diagram D₂ of S³ (reading (r₂, r₃)[x := w⁻¹]). HOT gives D₂ a wave. For k = 2, Round 55
   showed that the wave lies in Γ(D₂) at a merged vertex, and that it lifts to a wave after a level slide. For k ≥ 4
   the data of §1.2 suggest that it lifts to a reducing **β**-slide over β₁ (mechanism M1, 1,620 / 1,620). So the
   first step is to locate the HOT wave of D₂ in Γ*(D₂) for these 67 diagrams. Computing D₂'s dual reading needs the
   band sums along β₁; it was not done this round. Conjecture P (a cancelling pair in every DM S³ diagram) would settle
   D3 for all tight orbits at once (§1.2). It holds on the 104 diagrams of §1.2 and on all 31 DM diagrams of the 21 S³
   orbits of m = 33, with no counterexample. It should be tested on the S³ orbits of m = 34–35 as they appear.
2. **m = 34.** m = 33 is closed (D3 for m ≤ 33, computed). Next is the m = 34 enumeration (dm52, in segments;
   m = 33 took about 30 min for the last 58 skeleta). Then run the same chain: pslq up to 113, pslsearch for the
   tight orbits, `--scan2` with 100 s for those with a primitive relator, `--scan3b` with **all three generator
   pairs**, since the pair yz closed m = 33 when xy failed. The last orbits of m = 33 were all tight. Under Conjecture P a
   tight orbit cannot be S³, so a counterexample would have a primitive relator, where `--scan2` applies. A D_FAIL
   orbit with trivial group would be a D3 counterexample.
3. **Lean for the older certificates, and a working GQuotients.** At about 0.4 s of kernel CPU per orbit (§3.1; 0.7–1.5 s
   of wall-clock time per orbit under this round's load), moving the D_FAIL certificates of m ≤ 31 (Rounds 48–54)
   to Lean is a matter of compile time, in files of ≤ 250 orbits. GAP's
   `GQuotients` on these three-generator groups fails or stalls (§2.2). A low-index or `LowIndexSubgroups`-based
   search for A₆, A₇, M₁₁ and PSL(2, 8 / 16 / 25 / 27) quotients would complement the PSL(2, p) searches.
