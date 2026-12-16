# Round 51 — track `thick`: doubly minimal diagrams generated directly (D3 and M3 to m = 28), triangle-group and braid-reduction certificates, an algebraic D3 criterion (Lemmas U and S), and doubly minimal S³ diagrams of torus knots

**No disproof is claimed.** Nothing in this report removes a candidate, not even as a stable counterexample.

Labels: **Lean** (theorem name), **proved**, **computed** (reproduction command + independent second check),
**conjectured**, **heuristic**, **external** (citation), **open**. Reproduction: §8 and `experiments/round51_thick_runs.sh`.
Notation as in Rounds 47–50: lower case = generator, upper case = inverse; *m* = Whitehead-minimal total length of an
Aut(F₃)-orbit; reading R = β-curves read in the α-discs (|r_j| = |β_j ∩ α|), dual reading R^∨ = α-curves read in the
β-discs (|r^∨_i| = |α_i ∩ β|); G, G^∨ = the Whitehead graphs of R, R^∨ (the arc graphs of the α- and β-cut spheres);
*doubly minimal* (DM) diagram = R and R^∨ both Whitehead-minimal, no wave (Round 50 Corollary F′: no wave and no
Lemma D curve, every β_j a shortest member of its meridian family); *D_FAIL orbit* = doubly-minimal-only orbit (every
diagram of every minimal representative is DM), the only possible counterexample to D3 (Round 50 Theorem F). D3 at a
non-separable S³ orbit = some minimal representative has a diagram with a wave or a Lemma D curve; D3 ⇒ M3 by
induction on m (Round 49: every such diagram gives a ≤ 2-conjugate step into a shorter S³ orbit).

## 0. Results at a glance

| # | Result | Label |
|---|---|---|
| 1 | **New engine mode `--dmenum`** (`experiments/round51_thick_dm.cpp`): the skeleton/weight/twist enumeration of Rounds 47–50 restricted to a band of reading lengths, keeping only the doubly minimal diagrams, with no orbit bookkeeping. m = 27, 28: 308.5 M traced arc systems in 21 min → **6,084 DM readings in 3,196 orbits**. Validation at m ≤ 16 against the full Lemma D scan of all 1,209 orbits: identical (49 orbits with a DM diagram, 21 D_FAIL). Independent Python re-trace of every witness (`round51_thick_dmcheck.py`): 6,084/6,084 and 123/123 DM | computed |
| 2 | **1,645 D_FAIL orbits at m = 27 (829) and m = 28 (816)** (`--dmfilter`, then `--dtest`: every candidate is D_FAIL). **All 1,645 have certified non-trivial groups** (PSL(2,p) images found by search 1,554; transitive actions of degree 6–8 43; images transported along M3 steps 27; GAP images 16 (PSL(2,17) 10, PSU(3,3) 5, PSL(2,16) 1); **new: 4 images PSL(2,419), PSL(2,433) through triangle groups (2,11,19), (2,7,31), and 1 image PSL(2,59) through a reduction to a braid relation**); **all 1,645 accepted by the GAP-free `round48_thick_permcheck.py`; the 8 hardest re-checked in GAP (relators trivial, image = the whole PSL(2,q))** | computed |
| 3 | **D3 holds at every non-separable genus-3 S³ orbit with m ≤ 28, and M3 holds at every genus-3 S³ orbit with m ≤ 28** (Round 50: m ≤ 26) | proved modulo Rounds 47–50 + computed (rows 1–2) |
| 4 | **Lemma U** (a one-letter relator r_j = g^{±1} with g occurring elsewhere ⇒ the diagram is not DM) and **Lemma S** (a generator occurring exactly twice, in two different relators ⇒ D3 at the orbit, by level handle slides). With det = ±1: **in a D_FAIL orbit every minimal representative has all relators of length ≥ 2 and every generator occurring ≥ 3 times.** Arithmetic core (pair-cut identity δ = deg v − 2·mult(u, v)) in Lean. Data: 0 of the 1,666 D_FAIL orbits (m ≤ 16, m = 27, 28) has a level-set member satisfying U or S | proved; Lean `Round51.ThickUnit.*`; computed check |
| 5 | **Q2: doubly minimal S³ diagrams exist** (m = 11, 13, 15, 15, 15; infinite family R_k = (Z^{k−1}x, yZ, xY^k), whose knot K₂ is the torus knot T(k − 1, k) with β₂ a shortest meridian and β₁, β₃ family-shortest). Every such orbit is D_OK (Lemma S). So "a DM genus-3 diagram is never S³" is **false**; only the orbit-level D3∞ can hold. Ochiai's wave-free S³ diagrams minimise to orbits with waves (m = 11, 18) | proved + computed |
| 6 | Walks: C4 slack 5 resumed to 415,975 states (incomplete), 0 states in the m ≤ 26 table, 0 S³ states, no thickenable state; a state of length 14 (< 15) found, stuck. F₃_R107 slack 5 (600 s, from scratch): 241,196 states (incomplete), 0 states in the m ≤ 26 table | computed (bounded) |

## 1. Answers to the decisive questions

1. **Conjecture D3∞.** Not proved, not refuted. The doubly-minimal-only orbits were generated directly beyond m = 26
   (§2): 1,645 at m = 27, 28. All 1,645 have certified non-trivial groups. Four of the hardest (no PSL(2,p) image for p ≤ 211, no transitive action on ≤ 9 points) were certified by hand-reducing them to torus-knot groups with one extra relator, which maps them onto the triangle groups (2, 11, 19) and (2, 7, 31) and hence onto PSL(2,419) and PSL(2,433) — they look like the Brieskorn spheres Σ(2,11,19) and Σ(2,7,31). The last four ("tight": no generator occurs once in a relator) fell once GAP's `GQuotients` was run with its coset-enumeration pre-test switched off (that pre-test aborts beyond 50,000 cosets, which caused every earlier "timeout"): PSL(2,17) images of three of them; the fourth (t16) reduces by hand to a braid relation with a fifth root, x = a⁵, y = a², xux = uxu, and a PSL(2,q) trace search over all primes q ≤ 200 (complete, given the reduction) finds exactly one with an image, q = 59. So D3 and M3 hold for m ≤ 28 (row 3). The suggested route "a doubly minimal genus-3 diagram is never S³" is closed:
   such diagrams of S³ exist, in an infinite family (§4.1). What survives is orbit-level, and §3 gives the first
   orbit-level tools: Lemmas U and S reduce D3∞ to orbits whose *every* minimal representative has all relators of
   length ≥ 2 and all generators occurring ≥ 3 times. The D_FAIL counts per length (m = 25: 451, 26: 444 (Round 50,
   partial), 27: 829, 28: 816) show no sign of thinning out: D3∞ has many non-S³ near-misses at every length.
2. **Meridians of tunnel-number-one knots.** With β₂ a shortest meridian of the torus knot T(k − 1, k), β₁ and β₃
   are family-shortest too (the diagram is doubly minimal) for every k ≥ 5 (§4.1). This gives an infinite family of
   DM S³ *diagrams*, but not of wave-free-only *orbits*: Lemma S slides each to a level neighbour with a wave, so Lemma D
   (D3) is decided on the family: it holds at every member. Twisted torus knots and (−2, 3, 2n + 1) pretzels were not
   reached: no DM S³ diagram with m ≤ 16 has a non-torus knot, and the S³ orbits among the 1,551 m = 27, 28 orbits
   with DM diagrams (all D_OK by the filter) were not classified this round.
3. **Walks.** C4 slack 5 was resumed (still incomplete at 416k states) and F₃_R107 slack 5 was run for 600 s (241k
   states, incomplete); AK3 slack 5 → 6 and slack 6 for either were not run (the machine time went to §2). No hit, so no
   candidate is removed (§5).

## 2. Doubly minimal diagrams generated directly: D3 to m = 28

### 2.1 Method (`round51_thick_dm --dmenum LMIN LMAX OUT`, `--dmfilter`)

* **Enumeration.** As in Rounds 47–50 (`--enum`): every non-separable genus-3 diagram whose reading R is
  Whitehead-minimal has a 2-connected loopless plane α-side Whitehead graph (Round 47 Lemma 4′) whose band weights
  are Whitehead-minimal; it is recovered from its support ("skeleton", a simple 2-connected plane graph on the six
  holes, ≤ 12 edges), the weights and the three twist parameters. `--dmenum` runs the same loops restricted to
  LMIN ≤ |R| ≤ LMAX and, at every traced arc system with three curves and exponent determinant ±1 (all S³ readings
  have det ±1), reads the **dual reading directly from the trace** (`dual_of_trace`: α_g is read along its positions
  on hole 2g; a crossing traversed by β_i from the x-side gives b_i, from the X-side b_i^{-1}). The dual is classified
  (`dual_class`): loop (both ends of an α-arc on one β-hole), cut vertex, disconnected, reducing Whitehead automorphism
  (δ < 0 by the cut formula), or doubly minimal. Only DM diagrams are stored (with witness), so no orbit keys are
  computed for the 44.5 M three-curve arc systems; the orbits of the DM readings are computed at the end. A second,
  independent wave test (the HOT wave of Round 50's `analyze_embedding`) runs on every DM diagram: it never fires.
* **Filter.** `--dmfilter` computes the Whitehead level set of every orbit met and labels it **CAND** if every member's
  full key is a DM reading, **PRE_D_OK** otherwise.
* **Why this decides D3 at every S³ orbit with LMIN ≤ m ≤ LMAX (proved, modulo Rounds 47–50).** Let O be a
  non-separable S³ orbit with m in the band. Every minimal representative of O is geometric (Zieschang, as in
  Rounds 47–50) and every diagram of it is traced by the enumeration. (a) If O contains no DM diagram, every diagram
  of a minimal representative has a wave or a Lemma D curve (Round 50 Theorem F): D3 holds. (b) If O is PRE_D_OK,
  some member R′ is not a DM reading; R′ has a diagram (Zieschang), which is not DM (else R′ would be in the list):
  D3 holds. (c) If O is CAND, `--dtest` examines every diagram of every member: D_OK means D3 holds; a D_FAIL orbit
  must be shown non-S³ — here by a certified non-trivial group. Separable orbits are stabilised genus-2 readings and
  descend as in Rounds 49–50 (Lemma 2′, Round 46 Theorem M).

### 2.2 Validation at m ≤ 16 (computed)

* `dm --dmenum 8 16 t16` (7 s, 1,154,200 traces): **123 DM diagrams in 49 orbits** (DM with HOT wave: 0).
* `dm --dtest` on **all 1,209 orbits with m ≤ 16** of the Round 50 table (every diagram of every member; independent
  of `--dmenum`): the orbits with a DUALMIN diagram are **exactly the same 49** (0 missing either way); **21 D_FAIL**.
* `--dmfilter` on t16: 21 CAND = exactly the 21 D_FAIL orbits; the 28 PRE_D_OK orbits are all D_OK.
* Classification (Round 50 table): of the 49 orbits, 5 are S³ (all D_OK), 23 non-S³ D_OK, 21 non-S³ D_FAIL.
* `python3 -I -B experiments/round51_thick_dmcheck.py --cols 3,4 < t16.dm.tsv`: 123/123 DM (independent re-trace of
  every witness, own dual reading, own Whitehead automorphisms).

### 2.3 m = 27, 28 (computed)

`dm --dmenum 27 28 L28` (1,262.6 s; `nice`, `ulimit -v 3000000`):

| L | traces | three curves | det ±1 | DM | loop | cut vertex | disconnected | reducing cut | DM with HOT wave | orbits with DM |
|---|---|---|---|---|---|---|---|---|---|---|
| 27 | 124,966,175 | 18,043,436 | 708,891 | 9,597 | 586,648 | 31,554 | 0 | 81,092 | 0 | 1,751 |
| 28 | 183,545,068 | 26,483,132 | 598,503 | 6,678 | 495,840 | 22,281 | 0 | 73,704 | 0 | 1,445 |

(DM, loop, …: numbers of traces; a diagram is traced several times through the symmetries of its skeleton.)
Distinct (reading, dual reading) pairs: **6,084**, which are also 6,084 distinct DM readings (no reading has two DM
diagrams with different duals), in **3,196 orbits**. `--dmfilter` (12 s): **1,645 CAND** (m = 27: 829, m = 28: 816),
**1,551 PRE_D_OK** (922, 629), 0 level-set overflows (CAND level sets ≤ 17). `dm --dtest --list` on the 1,645 CAND
orbits (4 min): **all 1,645 are D_FAIL** (every diagram of every member DUALMIN; 0 waves, 0 bonds). Second checks:
`round51_thick_dmcheck.py` on all 6,084 DM diagrams: **6,084 DM, 0 other verdicts**; `round51_thick_lemmas.py` on the
1,645 D_FAIL orbits: 0 with a level-set member satisfying the hypothesis of Lemma U or S (as §3 predicts).

D_FAIL counts by m: m ≤ 16: 21; m = 25: 451 and 26: 444 (Round 50's scan, which left the 1,536 wave-free-only orbits
with the largest level sets untested); **27: 829 and 28: 816 (complete)**.

### 2.4 Certification of the 1,645 D_FAIL orbits (computed)

Input: the 1,645 D_FAIL orbit keys with m (`dfail.tsv`). Every certificate is a permutation image (right action) of
⟨x, y, z | R⟩ in which every relator acts trivially and some generator does not; all are re-checked by the GAP-free
`round48_thick_permcheck.py`. The group named is the group the search used (GAP's `PSL(2,q)`, `PSU(3,3)` act on the
projective line / natural set; `pslq` builds PSL(2,p) on the projective line itself).

| pass | input | certified | images |
|---|---|---|---|
| `pslq 61 11 --trace` | 1,645 | **1,522** | PSL(2,5) 482, PSL(2,7) 306, PSL(2,13) 219, PSL(2,11) 190, PSL(2,17) 119, PSL(2,19) 62, PSL(2,29) 51, PSL(2,23) 37, PSL(2,37) 29, PSL(2,41) 9, PSL(2,31) 7, PSL(2,61) 6, PSL(2,59) 4, PSL(2,43) 1 |
| `lowidx 8 2000000` | 123 | **43** | transitive actions of degree 6 (13), 7 (25), 8 (5) |
| `m3s --steps` (Round 50 table, m ≤ 26) + `round49_thick_transport.py` | 80 | **21** | the orbit has a ≤ 2-conjugate shortening step into a certified non-S³ orbit with m ≤ 26 (22 orbits have one; for the 22nd the target's certificate was missing from the Round 47–50 files: that orbit is certified in the next pass) |
| `pslq 211 13 --trace --pmin 62` | 59 | **32** | PSL(2,79) 7, PSL(2,67) 6, PSL(2,73) 5, PSL(2,71) 5, PSL(2,149) 4, PSL(2,131) 2, PSL(2,113) 2, PSL(2,101) 1 |
| `m3s --steps` with the certified m = 27, 28 D_FAIL orbits as an extra table + transport | 27 | **6** | steps into certified D_FAIL orbits of m = 27, 28 (PSL(2,17) 5, PSL(2,59) 1) |
| `round51_thick_gapq.py` (GAP: TC ≤ 50,000 cosets, then GQuotients onto 18 small simple groups; 75 s per orbit) | 21 | **13** | PSL(2,17) 7, PSU(3,3) 5, PSL(2,16) 1 |
| second GAP pass (TC ≤ 10⁶ cosets, GQuotients onto A6, PSL(2,13), Sz(8), PSL(2,41…61), PSL(2,49), PSU(3,4), M12; 150 s per orbit; stopped after 6 of 8 orbits) | 8 | **0** | one orbit (t13) went through the whole list: no quotient; the others timed out or GAP aborted |
| **triangle groups** (`experiments/round51_thick_triangle.py`, new; derivation below) | 4 | **4** | PSL(2,419) ×2 (t1, t13: (2,11,19)), PSL(2,433) ×2 (t12, t14: (2,7,31) and (2,31,7)) |
| third GAP pass on the last 4 (120 s per orbit, the pass-2 groups) | 4 | **0** | all four stopped (time limit or GAP abort) |
| GAP, one `GQuotients` call per group (`experiments/round51_thick_gapone.py`: PSL(2,17), PSL(2,19), PSL(2,23), …; 240 s per orbit); for t15, t16, t21 with the `ExcludedOrders` pre-test switched off (below) | 4 | **3** | PSL(2,17) ×3 (t18, t15, t21; 13–15 s each). t16: no image onto PSL(2,17), PSL(2,19), PSL(2,23) (complete for these groups), then time limit |
| **braid reduction + PSL(2,q) trace search** (`experiments/round51_thick_t16.py`, new; derivation below) | 1 | **1** | PSL(2,59) (t16) |
| **total** | 1,645 | **1,645** | `certificates/round51_thick_nontrivial_m27_28.json`; **permcheck: 1,645 / 1,645 accepted, 0 bad**; GAP re-check of the 8 hardest: every relator trivial, the images generate the whole PSL(2,q) (orders 2,448, 102,660, 36,779,820, 40,591,152), transitive on q + 1 points |

Why the later passes were needed: `pslq` eliminates a generator that occurs exactly once in some relator and then
searches pairs; without such a generator it runs its three-generator branch only for p ≤ 13, so PSL(2,17) images of
"tight" orbits (every generator ≥ 2 times in every relator it meets) were found only by GAP.

**The 8 hardest orbits.** All have det ±1 and are D_FAIL; `m3s` finds no ≤ 2-conjugate shortening step from any of
them into an S³ orbit or the basis.

| name | orbit key | m | generator once in a relator | Alexander polynomials of K₁ \| K₂ \| K₃ (`round51_thick_knots.py`) | status |
|---|---|---|---|---|---|
| t1 | (xY⁶, xxZZXZZy, xzzxZ⁹) | 28 | yes | T(2,11) \| degree 90 \| degree 42 | PSL(2,419) via (2,11,19) |
| t12 | (xYYZZxz, x⁶ZXZ, y¹¹z) | 28 | yes | degree 106 \| T(2,31) \| Δ_{T(2,7)}(t²) | PSL(2,433) via (2,31,7) |
| t13 | (xYYZyZ, x⁶y, yz⁴yZyz⁵yZ) | 28 | yes | degree 90 \| T(2,11) \| T(2,19) | PSL(2,419) via (2,11,19) |
| t14 | (xYYZyZ, yz⁶yZ, x⁶Yx⁵Y) | 28 | yes | degree 106 \| T(2,31) \| T(2,7) | PSL(2,433) via (2,7,31) |
| t15 | (xYYZyxYZy, xyXzYxyzY, xyxYXZxzYZ) | 28 | no | degree 10 \| Δ_{T(2,3)}(t²) \| degree 12 | PSL(2,17) via GAP |
| t16 | (xYYxY³, x³ZXzXZ, xyzXZXzyzXZXz) | 28 | no | Δ_{T(2,3)}(t²) \| degree 24 \| Δ_{T(2,3)}(t⁵) | PSL(2,59) via braid reduction |
| t18 | (xYZxYZy, xZyzxZZyz, x³ZXyxxZXy) | 27 | no | Δ_{T(2,3)}(t²) \| degree 12 \| degree 10 | PSL(2,17) via GAP |
| t21 | (xyXyXy, xxYZYzYZ, xxZZxxZZyzyZZ) | 27 | no | degree 28 \| degree 24 \| (1 − t + t²)² | PSL(2,17) via GAP |

("T(2,n)" = the Alexander polynomial 1 − t + t² − … + t^{n−1} of the torus knot T(2,n); exact coefficient lists in
`results/round51_thick_certification.txt`. A polynomial Δ_K(t^k) is, e.g., that of the (k, ±1)-cable of K. These are
knots in the manifold M of the diagram, which is S³ only if the group is trivial.)

*Triangle-group certificates (proved; checked by permcheck).* t13: from r₁ = xYYZyZ, x = z y⁻¹ z y². Put y = p z in
r₃ = y z⁴ y z⁻¹ y z⁵ y z⁻¹: it becomes (cyclically) z⁵ p² z⁶ p²; with A = z⁵p² this reads A·zA, so z = A⁻², p² = A¹¹:
**⟨x, y, z | r₁, r₃⟩ ≅ ⟨p, A | p² = A¹¹⟩, the T(2,11) group.** In the quotient Z/2 ∗ Z/11 by the centre ⟨p²⟩, with
u = p̄Ā⁻²: ȳ = u, x̄ = u³, so r₂ = x⁶y ↦ u¹⁹. Hence G ↠ ⟨P, B | P², B¹¹, (PB)¹⁹⟩ (B = Ā⁻²), the (2,11,19) triangle
group, by x ↦ (PB)³, y ↦ PB, z ↦ B — one checks directly r₁ ↦ P², r₂ ↦ (PB)¹⁹, r₃ ↦ P B¹¹ P. Since 418 = 2·11·19,
PSL(2,419) contains such a triple (P of order 2, B of order 11, PB of order 19); it generates PSL(2,419) (no proper
subgroup of PSL(2,419) contains an involution and elements of orders 11 and 19 with this product relation: dihedral
subgroups would force PB to be an involution, Borel subgroups have no involutions since 209 is odd). The same
computation gives t1 ↦ (2,11,19) (x ↦ PB, y ↦ (B⁻¹P)³, z ↦ B⁵; K₁ ≅ T(2,11) group), t14 ↦ (2,7,31) (z ↦ C, y ↦ PC,
x ↦ (PC)³; K₃ ≅ T(2,7) group) and t12 ↦ (2,31,7) (x ↦ PC, y ↦ C¹⁷, z ↦ C⁻¹; K₂ ≅ T(2,31) group), realised in
PSL(2,433) (434 = 2·7·31). `experiments/round51_thick_triangle.py` finds the matrices, checks every relator in
SL(2,q) (±I) and prints the projective-line permutations; permcheck accepts all four. *Heuristic:* by Moser's
classification of surgeries on torus knots these manifolds are the Brieskorn spheres Σ(2,11,19) and Σ(2,7,31), whose
groups have no PSL(2,p) image for small p (the orders 11 and 19 force p ≡ ±1 mod 22 and mod 38): that is why every
search failed. (Not needed for the certificates.)

*The last 4 orbits (t15, t16, t18, t21).* No generator occurs once in a relator, so `pslq` only tried p ≤ 13, and
GAP passes 1–3 "timed out". The cause (found by reading `lib/grpfp.gi`): `GQuotients` first calls `ExcludedOrders`,
which runs coset enumerations with hard limits (`NEWTC_CosetEnumerator ... limit := 50000`,
`CosetTableFromGensAndRels ... max := 15999`) and raises an error beyond them; GAP then waits in a break loop until the
time limit. `ExcludedOrders` only *prunes* generator orders that provably collapse the group, so pre-filling
`StoredExcludedOrders(G)` with orders 1–500 marked as tested and none as excluded switches it off and leaves
`GQuotients` complete. With this, one `GQuotients` call per group (`experiments/round51_thick_gapone.py`) gives
PSL(2,17) images of t18, t15 and t21 in 13–15 s each (t18 also without the switch). For t16 there is no image onto
PSL(2,17), PSL(2,19) or PSL(2,23).

*t16 by a braid reduction (proved).* G = ⟨x, y, z | x y⁻² x y⁻³, x³ z⁻¹ x⁻¹ z x⁻¹ z⁻¹, x y z x⁻¹ z⁻¹ x⁻¹ z y z x⁻¹ z⁻¹ x⁻¹ z⟩.
Put a = x y⁻²: r₁ becomes a² y⁻¹, so **y = a², x = a⁵**. Put u = z x z⁻¹: r₂ says x³ = z x z⁻¹ x z = u x z, so
**z = x⁻¹ u⁻¹ x³**, and u = z x z⁻¹ becomes the **braid relation x u x = u x u** (so ⟨x, z | r₂⟩ is the trefoil group
B₃). With w = z x⁻¹ z⁻¹ x⁻¹ z = u⁻¹ x⁻² u⁻¹ x³ (using the braid relation), r₃ = x y w y w becomes
a⁷ u⁻¹ a⁻¹⁰ u⁻¹ a¹⁷ u⁻¹ a⁻¹⁰ u⁻¹ a¹⁵. So **G ≅ ⟨a, u | a⁵ u a⁵ = u a⁵ u, a⁷ u⁻¹ a⁻¹⁰ u⁻¹ a¹⁷ u⁻¹ a⁻¹⁰ u⁻¹ a¹⁵⟩**:
the trefoil group with a fifth root of the meridian adjoined, plus one relator. In PSL(2,q) a non-trivial image of the
perfect group G has ⟨A⁵, U⟩ irreducible, so P = XUX (X = A⁵) has P² central, P ≠ ±I (else the image is cyclic), hence
P² = −I in SL(2,q), i.e. tr(XU) = ±1; since
tr(XU) is affine in tr(AU), each trace of A leaves one character. `experiments/round51_thick_t16.py` scans these for all
primes q ≤ 200 in 0.3 s and finds **exactly one, q = 59**: x ↦ X, y ↦ A², z ↦ X⁻¹U⁻¹X³ (checked on the three original
relators in SL(2,59), ±I), generating PSL(2,59) (GAP: order 102,660). The certificate is computed and checked twice
(permcheck, GAP). The "only q = 59" statement is computed with one method; it agrees with GAP's complete "no image"
for q = 17, 19, 23. *Heuristic:* the knots of t15, t16, t18, t21 have cable polynomials (Δ_{T(2,3)}(t²),
Δ_{T(2,3)}(t⁵), (1 − t + t²)²), so these M are probably graph manifolds; t16's root-of-the-meridian structure fits.

### 2.5 Consequence

**Theorem (D3 and M3 to m = 28; proved modulo Rounds 47–50's Lemmas R, A, B, D, W, Theorem F, the Round 46
genus-2 theory and Zieschang's theorem; computed input §2.3–§2.4).** Every non-separable genus-3 S³ orbit with m ≤ 28,
other than the basis, has a minimal representative with a diagram that has a wave or a Lemma D curve (D3), and every
genus-3 S³ orbit with m ≤ 28 reaches the basis through S³ orbits of strictly decreasing m by steps
that multiply one relator by at most two conjugates of the others (M3).

*Proof.* m ≤ 26: Round 50. m ∈ {27, 28}: §2.1 (a)–(c) with §2.3–§2.4 (every CAND orbit is D_FAIL; all 1,645 D_FAIL orbits
have non-trivial groups, so they are not S³). M3 from D3 by induction on m (Round 49): each wave or Lemma D curve gives
a ≤ 2-conjugate step into an S³ orbit of smaller m. ∎

Before the last four certificates this theorem had four exceptions; an exception with trivial group would have been
an S³ orbit at which both D3 and M3 fail (`m3s` finds no ≤ 2-conjugate shortening step from any of the 8 hardest
orbits into an S³ orbit). That point is now closed for m ≤ 28.

## 3. An algebraic D3 criterion: Lemmas U and S (proved; arithmetic in Lean)

### 3.1 The pair-cut identity (Lean `Round51.ThickUnit.pair_cut`, `delta_pair`)

For a loopless edge multiset on the six holes and u ≠ v, cut({u, v}) + 2·mult(u, v) = deg u + deg v. With the cut
formula of Rounds 47–50 (δ = cut(S) − deg(a), S = inv(A ∪ {a})), the Whitehead automorphism with S = {v, u}
(a = ū, A = {v̄}; legitimate whenever u ∉ {v, v̄}) changes the length by

  **δ = deg v − 2·mult(u, v).**

So a Whitehead-minimal graph satisfies 2·mult(u, v) ≤ deg v for all u ∉ {v, v̄} (the half-degree condition, Lean
`half_degree`), and a vertex of degree 1 whose edge goes to u ∉ {v, v̄} gives δ = −1 (Lean `unit_reduces`). The one-edge
identity behind `pair_cut` is checked over all 6⁴ endpoint choices by `decide` (`edge_id`).

### 3.2 Lemma U (unit relator; proved)

**Lemma U.** Let D be a genus-g diagram with reading R. If some relator has length 1, r_j = g^{±1}, and the generator g
occurs in some other relator (automatic when G is connected and g ≥ 2), then the dual reading R^∨ has a Whitehead
automorphism with δ = −1. So D is not doubly minimal, and by Round 50 Theorem F it has a wave or a Lemma D curve.

*Proof.* In G^∨ the holes J_j^± have degree |r_j| = 1, and the unique point P of β_j ∩ α lies on α_g. Follow α_g from P
on the J_j^+ side to its next point Q of β; the α-arc from J_j^+ ends at the hole u of Q. Since g occurs in another
relator, |α_g ∩ β| ≥ 2, so Q ≠ P, and Q ∉ β_j (β_j meets α only at P): u ∉ {J_j^+, J_j^−}. §3.1 with v = J_j^+ gives
δ = 1 − 2·1 = −1. (If g occurred only in r_j, G would have the component {g, ḡ}.) ∎ Geometrically: slide the
β-curve of u over β_j along that α-arc.

### 3.3 Lemma S (slide-off; proved, modulo Rounds 47–50)

**Lemma S.** Let R be a Whitehead-minimal non-separable reading of a genus-g diagram D. If some generator g occurs
exactly twice in R, once in r_j and once in r_k (j ≠ k), then the orbit of R has a minimal representative R* with a
diagram D* that is not doubly minimal. So D3 holds at the orbit.

*Proof.* α_g ∩ β = {p, p′}, p ∈ β_j, p′ ∈ β_k. If |r_j| = 1, take D* = D (Lemma U). Otherwise let q be an α-point of
β_j next to p along β_j, q ∈ α_i (i ≠ g, since α_g meets β_j only at p), and b the sub-arc of β_j from q to p (no
α-points inside). Slide α_i over a parallel copy α_g′ of α_g (taken on the side of α_g facing q) along a band that
runs next to b: a handle slide in H_α, so the new system is a complete disc system and the new reading is φ(R),
φ ∈ Aut(F_g). The new curve α_i′ crosses β at the points of α_i ∩ β and at the copies p̃, p̃′ of p, p′. Its sub-arc
from q to p̃ (the inner edge of the band) and the sub-arc of β_j from q to p̃ bound a thin bigon with nothing inside (b
has no interior α-points and p̃ lies between q and p); removing it deletes q and p̃. Net: |α_i′ ∩ β| = |α_i ∩ β| − 1 + 1,
so the slide is a **level move**: φ(R) has length m again (a minimal representative), |β_j ∩ α| drops by 1 and
|β_k ∩ α| grows by 1. α_g and β are unchanged, so g still occurs exactly twice, once in r_j′ and once in r_k′. After
|r_j| − 1 slides, r_j* = g^{±1}, and Lemma U applies at D*. ∎ (A slide over α_g changes the length by |α_g ∩ β| − 2,
so this is special to generators occurring twice.)

**Corollary US (algebraic D3 criterion).** If some minimal representative of a non-separable geometric orbit has a
one-letter relator, or a generator occurring exactly twice in two different relators, then D3 holds at the orbit (every
minimal representative of a geometric orbit is geometric — Zieschang — so the hypothesis is about the level set only;
no diagram needs to be drawn).

**Corollary US′ (shape of a D3 counterexample; proved).** Let O be a non-separable D_FAIL orbit with exponent
determinant ±1 (as every S³ orbit). Then every minimal representative of O has all relators of length ≥ 2 and every
generator occurring at least three times. *Proof.* A generator occurring once gives a degree-1 vertex of G, joined to
some u ∉ {g, ḡ} (δ = −1 by §3.1: R not minimal) or to ḡ (then r_j = g^{±1} is a component of its own: R separable). A
generator occurring exactly twice, both times in one relator r_j, makes the g-row of the exponent matrix zero except
for an entry in {0, ±2}, so the determinant is even; hence it occurs in two different relators, and Lemma S applies.
Relators of length 1: Lemma U. ∎

*Checks (computed; independent Python `experiments/round51_thick_lemmas.py`, own Whitehead automorphisms and level
sets):* m ≤ 16 (Lemma D verdicts of all 1,209 orbits): **0 of the 21 D_FAIL orbits** has a level-set member satisfying
U or S; 1,013 of the 1,188 D_OK orbits have a member with a one-letter relator and 53 a member with a
twice-in-two-relators generator. m = 27, 28: **0 of the 1,645 D_FAIL orbits**. Shape of the 1,645 orbit keys: shortest
relator 2 (119 orbits), 3 (17), 4 (195), 5 (197), 6 (382), 7 (313), 8 (295), 9 (127); rarest generator 3 (35), 4 (29),
5 (258), 6 (178), 7 (584), 8 (341), 9 (220) occurrences — both bounds of Corollary US′ are attained.

*Remark (dual version).* If |r_j| = 2 and g occurs once in r_j, the β-curves can be slid off α_g over β_j by level moves
(each multiplies one relator by a conjugate of r_j^{±1}); at the end g occurs once in R′ and R′ is not Whitehead-minimal
(Lemma U on the α-side). This is a non-increasing AC path to a shorter orbit (it may use more than two conjugates, so
it is not an M3 step, and it leaves the orbit: it says nothing about D3). 119 of the 1,645 D_FAIL orbits have a relator
of length 2.

## 4. Meridians of tunnel-number-one knots (Q2)

### 4.1 Doubly minimal S³ diagrams exist, and they are torus-knot diagrams with shortest meridians (proved + computed)

The plan asks whether, with one β-curve a shortest meridian of a tunnel-number-one knot, the other two can also be
family-shortest (by Theorem F the only possible D3 counterexample). **Yes, at the level of single diagrams, for torus
knots:**

* `round51_thick_dm --dmenum 8 16` (§2.2) finds every DM diagram with m ≤ 16: 123 diagrams in 49 orbits, of which
  **5 orbits are S³** (classification table of Round 50): (x, xY, xZxZyzzz) (m = 11; Round 47's diagram (xz, xYxx,
  yzzzz)), (x, yZ, xY⁵z⁴) (13), (x, xY, xZZxZZyz⁵) (15), (x, xY, xzxZZxzxZZyz) (15), (x, yZ, xY⁶z⁵) (15). Each has 1–4
  DM diagrams among 38–221 diagrams; all others have waves or bonds (`--dtest --list`, `results/round51_thick_q2.txt`).
* **Their knots are torus knots** (`experiments/round51_thick_knots.py`, Fox calculus of Round 49): in every DM S³
  diagram with m ≤ 16 one knot K_k has the Alexander polynomial of T(3,4), T(4,5), T(3,7), T(3,5), T(5,6) respectively
  and the other two have Δ = 1.
* **An infinite family (proved for the readings, computed for the diagrams).** R_k = (Z^{k−1}x, yZ, xY^k) with dual
  reading R^∨_k = (zx, Z^k y, XYX^{k−2}). Both are Whitehead-minimal for every k ≥ 5: their Whitehead graphs have edge
  multiplicities affine in k, so every one of the 84 Whitehead deltas is affine in k; all are ≥ 0 at k = 5 with
  non-negative slope (`results/round51_thick_q2.txt`, exact integer evaluation for k = 4…30). The diagrams with this
  reading and dual reading are found by `--dtest` for k = 5, 6 (and Round 49 lists DM diagrams in the orbits
  (x, yZ, xY^k z^{k−1}) for k = 5, …, 10); that a diagram with reading R_k and dual R^∨_k exists for every k is
  **conjectured** (not drawn in general). In R_k, π₁(M₂) = ⟨x, y, z | Z^{k−1}x, xY^k⟩ = ⟨y, z | y^k = z^{k−1}⟩: **K₂ =
  T(k − 1, k), β₂ (r₂ = yZ, |β₂ ∩ α| = 2) is a meridian of it, and all three β-curves are shortest members of their
  meridian families** (Corollary F′); K₁, K₃ are trivial (their groups are infinite cyclic after Tietze moves).
* **But every such orbit satisfies D3, by Lemma S**: in R_k the generator x occurs exactly twice, once in r₁ and once in
  r₃. The level moves of Lemma S lead to the member (x, yZ, xY^k z^{k−1}) (the orbit key), which has a one-letter relator.
  This is exactly what the `--dtest` lists show (e.g. k = 5: the DM reading (Z⁴x, yZ, xY⁵) has one diagram; its level
  neighbour (Z³x, yZ, xY⁵z) already has a wave).

So the answer to Q2 at the diagram level is positive (torus knots are tunnel-number-one knots, and their meridians can
be drawn with the whole tunnel system family-shortest), and the orbit condition is what protects D3 in every case seen.
The phrase "a doubly minimal genus-3 diagram is never S³" is false as a statement about diagrams (already at m = 11,
and in the family R_k); only the orbit-level statement D3∞ can hold.

### 4.2 Ochiai's wave-free S³ diagrams at their minimal level (computed)

Ochiai's genus-3 diagrams of S³ without waves (Osaka J. Math. 22 (1985) 871–873; transcribed in Round 47 §1) are not
Whitehead-minimal. `dm --dtest` (which minimises first): H (length 25) → m = 11, orbit key (x, xyxYY, xzxZZ), D_OK
(4 diagrams, all with waves); H′ = H(3,3) = Ochiai's ψ (length 38) → m = 18, orbit key (xxYXY, yzyZZ, xxxYXYXY), D_OK
(2 diagrams, both with waves); H″ as transcribed → m = 16 with **no** diagram (not geometric as printed, consistent
with Round 47's caveat). H(n, m) for 1 ≤ n, m ≤ 4: H(1,3), H(1,4), H(2,1)–H(2,4), H(3,3), H(3,4), H(4,3), H(4,4) are
D_OK with only waved diagrams at the minimal level (m = 7–27); H(1,1), H(1,2) minimise to the basis; H(3,1), H(3,2),
H(4,1), H(4,2) to the separable triples (x, y^{n−1}Z^n, y^n Z^{n+1}) (stabilised genus-2 readings, outside the
non-separable test). **The classical wave-free diagrams give no D_FAIL orbit**: their wave-freeness is a property of
non-minimal readings. (`results/round51_thick_q2.txt`.)

### 4.3 The knot of O\* (computed)

At the end of β₃'s meridian descent in O\* (Round 50: dual (xy, XZXyyZX, YYzYYX), |β₃ ∩ α| = 3), the landscapes of the
other two curves are no longer minimal (`round50_thick_family.py`): β₁: δ = −1 (15 → 14), β₂: δ = −2 (15 → 13 → 12).
So for this knot (Δ = L(−t)) and this tunnel system, once β₃ is shortest, β₁ and β₂ are not.

## 5. Walks (Q3; computed, bounded)

* **C4 slack 5 resumed** (`round50_thick_merid --walk xxxxyXy,xyyyxYY 5 --notest --resume`, from Round 49's checkpoint,
  900 s of a 2,700 s budget, stopped right after a checkpoint to free the machine for §2): **415,975 states**
  (Round 49: 278,406), queue head 337,619, still incomplete (the frontier grew from 56k to 78k). Lookup of every state in
  the m ≤ 26 table (`round49_thick_walkhits.py`, 179,926 orbit keys): **0 states in the table, 0 S³ hits**. Exact test of
  the states the lookup does not cover (`--stest`, new states only): 123 separable states with a one-letter relator,
  all NOT thickenable; 115,618 2-connected states covered by the lookup.
* The walk reaches **a state of total length 14**, one below the stabilised start (15): (xYYY, xxZXZ, yzyZZ) (10 moves
  from the start, parent chain in `results/round51_thick_walks.txt`). It is not thickenable (Round 46 exact test: no
  skeleton), π-stuck, and alone in its length (monotone search closes with one state). It removes nothing.
* **F₃_R107 slack 5** (`--walk xxxxyXy,xyyyyxYYY 5 --notest --timelimit 600`, from scratch; Round 48 reached 147,810
  states): **241,196 states** (expanded 147,643; incomplete), total lengths 16 (4 states, one below the stabilised
  start 17) to 22; lookup in the m ≤ 26 table: **0 states in the table, 0 S³ hits**. It removes nothing.
* AK3 slack 5 → 6 and F₃_R107 slack 6 were not run this round (time went to §2). Slack 6 for C4 or AK3 is out of reach
  for this engine: slack 5 is still incomplete after 2 × 10⁶ s·states of expansion.
* *Remark (proved, elementary).* By M3 (§2.5), an S³ state S of a walk with cap c ≥ m(S) descends to the basis through
  S³ states of length ≤ m(S) by ≤ 2-conjugate steps, and the one-conjugate steps found by `m3s` are products of
  rotations, i.e. walk moves. So a complete walk with cap c that does not reach the basis contains no S³ state whose
  descent uses only one-conjugate steps (or two-conjugate steps whose intermediate stays ≤ c): the table lookup can
  only shortcut a walk; it cannot see an S³ state that the walk's own basis test would miss, except through
  two-conjugate intermediates above the cap.

## 6. Lean

`lean/ACResearch/Round51/ThickUnit.lean` (compiles in 4 s with `lake env lean`; no `sorry`, no `native_decide`):
`edge_id` (by `decide`; no axioms), `pair_cut`, `delta_pair`, `unit_reduces`, `half_degree` (axioms: propext,
Classical.choice, Quot.sound). They formalise the arithmetic of §3.1 (the cut of a two-element set and the δ formula on
edge lists over `Fin 6`); the topology of Lemmas U and S (arcs, handle slides, Theorem F) is not formalised.

## 7. Assessment and leads

* **What moved.** The D3 and M3 frontier moved from m = 26 to m = 28, by a method that does not need the
  full orbit table: only doubly minimal diagrams are kept, so the cost is the trace count (×1.45 per unit of length:
  ≈ 2.7·10⁸ traces at m = 29, ≈ 3.9·10⁸ at m = 30, i.e. about 45 + 65 min in two segments). The bottleneck has moved
  to certification: 1,522 of the 1,645 D_FAIL groups have PSL(2, p ≤ 61) images, the rest need larger or other simple
  groups, and a small residue (8 of 1,645) resisted every cheap method and needed hand reductions to torus-knot
  and braid relations (§2.4).
* **What the D_FAIL orbits look like.** About half of the orbits with m = 27, 28 that contain a DM diagram are D_FAIL
  (1,645 of 3,196). Every D_FAIL orbit has a non-trivial group in every case decided so far (21 at m ≤ 16, 895 at m = 25–26, 1,645 at m = 27–28), Lemmas U/S
  explain why the S³ examples with DM diagrams (torus knots, R_k) are never D_FAIL, and Corollary US′ describes the
  shape a counterexample must have. There is no argument yet that excludes S³ from that shape; Waldhausen's theorem
  (every Heegaard splitting of S³ is standard) does not see Whitehead-minimality, and Ochiai's wave-free diagrams
  minimise to waved ones (§4.2).
* **Honest limits.** D3, M3 are statements about geometric (Heegaard-diagram) presentations of S³, which are AC-trivial
  anyway; they bound the *length* of the AC descent. They do not touch the candidates of the programme (AK3, C4,
  F₃_R107, …), none of which is geometric. The walks of §5 remain bounded, incomplete searches that removed nothing.

**Leads for Round 52.**
1. **m = 29, 30 with an automated certification chain.** `--dmenum 29 29` and `--dmenum 30 30` (≈ 45 and 65 min),
   then `pslq` → `lowidx` → `m3s` transport → one `GQuotients` call per group with `ExcludedOrders` switched off
   (`round51_thick_gapone.py`; this alone would have certified 3 of the last 4) → automated Tietze search for a
   relator pair that reduces to ⟨p, A | p² = A^n⟩ (triangle groups, t1/t12/t13/t14) or to a braid relation with a root
   of the meridian (t16), followed by the trace search. An orbit that survives all of this with trivial group would be
   the first D3 counterexample and the first place where M3 fails.
2. **Extend Corollary US′.** Find the next algebraic obstruction to D_FAIL (relators of length 2 occur in 119 of the
   1,645 D_FAIL orbits, generators occurring exactly 3 times in 35): e.g. a two-slide version of Lemma S for a generator
   occurring three times, or a dual-side statement that stays inside the orbit. Every such lemma shrinks the set that a
   proof of D3∞ must handle by hand.
3. **Q2 at m = 27, 28.** Classify the 1,551 PRE_D_OK orbits (all contain DM diagrams): their S³ members carry DM diagrams
   whose knots can be compared with twisted torus knots and (−2, 3, 2n + 1) pretzels (only torus knots appear up to
   m = 16); then test whether any non-torus family escapes Lemma S.

## 8. Reproduction

All commands are collected, in order, in `experiments/round51_thick_runs.sh` (run from the repository root with a
scratch directory `W`). Builds: `g++ -O2 -std=c++17 -o dm experiments/round51_thick_dm.cpp` (and the Round 48–50 tools
`round48_thick_pslq.cpp`, `round48_thick_lowidx.cpp`, `round49_thick_m3s.cpp`, `round50_thick_merid.cpp` the same way).
Main steps and times on the shared 4-vCPU machine (`nice -n 10`, `ulimit -v 3000000`):

```
dm --dmenum 8 16 t16                       # 7 s      section 2.2
dm --dtest < m16.keys > m16.dtest          # 10 min   all 1,209 orbits with m <= 16 (Round 50 table)
dm --dmenum 27 28 L28                      # 21 min   section 2.3
dm --dmfilter L28.dm.tsv L28.dmorb.tsv     # 12 s
dm --dtest --list L28.cand.list < L28.cand.keys          # 4 min
python3 -I -B experiments/round51_thick_dmcheck.py --cols 3,4 < L28.dm.tsv   # 22 s, second check
python3 -I -B experiments/round51_thick_lemmas.py < L28.verdicts            # 5 s, Lemma U/S check
pslq 61 11 --trace < dfail.tsv ; lowidx 8 2000000 ; m3s --steps ... ; round49_thick_transport.py ...
pslq 211 13 --trace --pmin 62 ; python3 -I -B experiments/round51_thick_gapq.py left21.tsv gap21.json 75 50000
python3 -I -B experiments/round51_thick_triangle.py > triangle.txt           # t1, t12, t13, t14: PSL(2,419), PSL(2,433)
python3 -I -B experiments/round51_thick_gapone.py KEY > one.g ; gap -q -o 2g < one.g   # t15, t18, t21: PSL(2,17)
python3 -I -B experiments/round51_thick_t16.py 5 200 --all > t16.txt       # 0.3 s; t16: PSL(2,59), the only q <= 200
python3 -I -B experiments/round48_thick_permcheck.py certificates/round51_thick_nontrivial_m27_28.json
python3 -I -B experiments/round51_thick_rkfamily.py                        # section 4.1
```
Independent second checks: `round51_thick_dmcheck.py` (Python re-trace of every DM witness, own dual reading and
Whitehead automorphisms) for §2.2–2.3; the full `--dtest` scan at m ≤ 16 for the completeness of `--dmenum`;
`round48_thick_permcheck.py` (GAP-free) for every certificate of §2.4 (including the triangle-group and braid ones),
and GAP (relators, group order, transitivity) for the 8 hardest; `round51_thick_lemmas.py` for §3.
Lean: `export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round51/ThickUnit.lean`.

## 9. Files

* `research/round-51-thick.md` (this report).
* `experiments/round51_thick_dm.cpp` (Round 50's `merid` engine + `--dmenum`, `--dmfilter`, `okey` in `--dtest`),
  `experiments/round51_thick_dmcheck.py` (independent DM check), `experiments/round51_thick_lemmas.py` (Lemma U/S check,
  own Whitehead automorphisms and level sets), `experiments/round51_thick_knots.py` (Alexander polynomials of the knots
  of a diagram), `experiments/round51_thick_rkfamily.py` (the R_k family), `experiments/round51_thick_gapq.py` (GAP
  quotient pass), `experiments/round51_thick_triangle.py` (triangle-group certificates), `experiments/round51_thick_gapone.py`
  (one-group GQuotients script with `ExcludedOrders` off), `experiments/round51_thick_t16.py` (braid reduction and
  PSL(2,q) trace search for t16), `experiments/round51_thick_runs.sh`
  (reproduction).
* `results/round51_thick_summary.txt` (enumeration counts, filter, dtest, second checks),
  `results/round51_thick_dm_m8_16.txt` (validation: 123 DM diagrams, 49 orbits, 21 D_FAIL keys),
  `results/round51_thick_dm_m27_28.tsv.gz` (6,084 DM diagrams with witnesses and duals),
  `results/round51_thick_dmorb_m27_28.tsv.gz` (3,196 orbits with filter and dtest verdicts),
  `results/round51_thick_dfail_m27_28.tsv.gz` (the 1,645 D_FAIL orbits: dtest line and certificate method),
  `results/round51_thick_certification.txt` (the certification passes, steps used for transport, residue),
  `results/round51_thick_q2.txt` (§4), `results/round51_thick_walks.txt` (§5).
* `certificates/round51_thick_nontrivial_m27_28.json` (permutation certificates, format of Round 48's permcheck).
* `lean/ACResearch/Round51/ThickUnit.lean`.
