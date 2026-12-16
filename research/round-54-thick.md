# Round 54 — track thick: Lackenby's thickenability criterion beyond rank 2 (Conjecture D3∞)

**No disproof is claimed.** The thickenability route needs a non-separable genus-3 S³ orbit at which D3 fails. This
round closes m = 31: the 33 tight doubly-minimal-only (D_FAIL) orbits that Round 53 left open all have non-trivial
groups. So no S³ orbit with m ≤ 31 violates D3. It also proves that a level Whitehead move of a minimal reading is a
handle slide of every diagram with that reading. That reduces Conjecture S₂(b) to a statement about single diagrams
(Conjecture S₃), which holds in every S³ case tested. The m = 32 enumeration is now complete (7,041 DM diagrams in 4,095 orbits); 2,235 of its 2,435 D_FAIL orbits are certified non-S³ and 200 are open.

Labels: **Lean** (theorem name), **proved**, **computed** (reproduction command + independent second check),
**conjectured**, **heuristic**, **open**. Reproduction: `experiments/round54_thick_runs.sh`.

| # | result | label |
|---|---|---|
| 1 | **All 33 tight D_FAIL orbits of m = 31 have non-trivial groups.** Each maps onto PSL(2, q): q = 7 for 2 orbits, 13 for 7, 17 for 3, 19 for 5, 23 for 3, 29 for 4, 37 for 2, 61 for 5, 101 for 1 and 431 for 1. No D3 counterexample | computed. `round48_thick_permcheck.py` 33/33, plus 18/18 for second certificates found by the other method. GAP 4.12: relators trivial, image = PSL(2,q), transitive, 33/33. **Lean** `ACResearch.Round54.ThickCert31.oK.nontrivial`, K = 1…32, covers 32 of the 33 (axioms propext, Classical.choice, Quot.sound) |
| 2 | **D3 and M3 hold for every non-separable genus-3 S³ orbit with m ≤ 31** | proved modulo Rounds 47–52, Zieschang and the computed m = 31 data (Round 53 enumeration and certificates, row 1) |
| 3 | A relator becomes a relator in which some generator occurs once, under some automorphism of F₃, iff it is primitive. So a tight orbit with a primitive relator has a two-generator form. 14 of the 33 have one | proved (elementary); computed (Whitehead's algorithm) |
| 4 | New exhaustive PSL(2,p) search: numpy, using a relator in two generators. It certifies the graph-manifold-like tight groups, whose representation varieties have finite-order traces and defeated the Gröbner scans, in seconds. (xY⁴xZyZ, xYzXYxZxZ, x³zx²zx²zx²z) has no non-trivial map to PSL(2,p) for any p ≤ 113 | computed (`round54_thick_pslsearch.py`; exhaustive by construction) |
| 5 | **Lemma S′:** if a reading is Whitehead-minimal and its Whitehead graph is connected, every *level* Whitehead move of it is an α-handle slide of *every* diagram with that reading. Minimality forces the cut to be a bond, and planar duality does the rest. This closes Round 53's open point for the 8 escapers | proved |
| 6 | **Conjecture S₃** (diagram-level Lemma S): every DM diagram of S³ has a level slide to a non-DM diagram. S₃ implies D3∞, and S₂(b) implies S₃. Tested on 89 DM diagrams of 16 S³ orbits: *every* level slide (1,642 + 136) gives a non-DM diagram (314 waves, 1,464 reducing bonds). D_FAIL control: 1,318 of 1,318 slides stay DM, as Lemma S′ forces | conjectured; evidence computed (`round54_thick_slide.py`) |
| 7 | How the waves arise: in every wave case the slide cuts off one side of a β-curve that meets the new α-system at most twice. In 272 of 314 cases this is a side of β₁, the curve of the length-2 relator Yx. Also: the move `x:Z` slides α_x over α_z, not α_z over α_x as Round 53 said | computed (`round54_thick_pendant.py`); direction proved |
| 8 | **S³ census:** a 26th S³ orbit with a DM diagram at m = 31, (x, y³z⁻⁵, xy⁻⁸z¹³). 727 census orbits certified non-S³ (96 of m = 27–30 and 631 of m = 31; 102 of them tight, found by the new search). 148 open | trivial group: proved by hand, second check GAP Todd–Coxeter index 1. Certificates computed: permcheck 727/727, GAP 727/727 |
| 9 | **m = 32 enumeration complete**: 746,237,818 traces, 7,041 DM diagrams, 4,095 orbits. dmfilter: 2,435 CAND; dtest: D_FAIL 2,435. 2,235 of the 2,435 D_FAIL orbits have a PSL(2,p) image; **200 are open**. So D3 and M3 hold at m = 32 except possibly at these 200. No S³ orbit with a DM diagram was found at m = 32 | computed (`dm52`; second check `round51_thick_dmcheck.py`: 7,041 / 7,041 and 4,002 / 4,002 DM; certificates: permcheck 3,740 / 3,740 OK) |

## 1. Decisive question 1: the 33 tight D_FAIL orbits of m = 31 — all non-trivial

**Result (computed, three independent checks, Lean).** Each of the 33 orbits of `results/round53_thick_m31.txt` has a
non-trivial group: it maps **onto** PSL(2, q) (q = 7 for 2 orbits, 13 for 7, 17 for 3, 19 for 5, 23 for 3, 29 for 4,
37 for 2, 61 for 5, 101 for 1, 431 for 1). None is trivial, so **none is a counterexample to D3**.

| check | result |
|---|---|
| `python3 -I -B experiments/round48_thick_permcheck.py certificates/round54_thick_nontrivial_m31tight.json` (relators recomputed as permutation products) | 33 / 33 OK |
| the same on `certificates/round54_thick_nontrivial_m31tight_alt.json` (a second certificate, found by the *other* method, for 18 orbits) | 18 / 18 OK |
| GAP 4.12, `experiments/round54_thick_gapcheck.py` (own script: every relator is `()`, image transitive, image order = q(q² − 1)/2) | 33 / 33 and 18 / 18: relators trivial, image = PSL(2, q), transitive |
| **Lean** `lean/ACResearch/Round54/ThickCert31.lean`, `ACResearch.Round54.ThickCert31.oK.nontrivial`, K = 1…32 (`Nontrivial (PresentedGroup rels)`; relator identities by `decide +kernel`, no `native_decide`, no `sorry`) | **32 / 33** compile (121 s; every `nontrivial` depends only on propext, Classical.choice, Quot.sound). The PSL(2,431) certificate (432 points) of (xY⁴xZyZ, xYzXYxZxZ, x³zx²zx²zx²z) was left out: with the tables as `![…]` vectors and, in a second attempt, as `List Nat` literals read by `List.getD`, the kernel check passed 9 GB of memory within 3–4 minutes and was stopped. That orbit is computed only |

Per-orbit table (group of the primary certificate, and what each method found): `results/round54_thick_m31tight.tsv`.

**How they were found.**

* **Observation (proved, elementary).** Some automorphism φ of F₃ makes a generator occur exactly once in φ(r_i) iff
  r_i is a primitive element of F₃. (If g occurs once, r_i is conjugate to g^{±1}w with w free in the other two
  generators, so {r_i, a, b} is a basis; conversely φ(r_i) = g.) Primitivity is decided by Whitehead's algorithm
  (a primitive cyclic word of length ≥ 2 has a strictly shortening Whitehead automorphism). So "tight" orbits
  (no generator occurs once in any relator, the bottleneck of Round 53) still have a two-generator form whenever a
  relator is primitive. `experiments/round54_thick_tight.py --prim`: **14 of the 33** have a primitive relator.
* For these 14, `round54_thick_tight.py --scan2 5 3000 100` runs the two-generator F_q-point scan of
  `round53_thick_fqvar.py` on φ(R) (4 variables, ≈ 0.05 s per prime) and pulls the representation back to the
  original key (x ↦ ρ(φ(x)), `round52_thick_certify.pull_back`); all 14 certified in 37 s (PSL(2,q), q = 17, 17, 17,
  19, 23, 37, 37, 61 ×5, 101, 431).
* For the 19 without a primitive relator: `round54_thick_tight.py --scan3b` (three-generator representation variety
  over F_q with slicing of positive-dimensional components) certified 7 (q = 53, 53, 53, 61, 67, 71, 103), but timed
  out on the rest, whose varieties are positive-dimensional with **finite-order traces**: Singular eliminants over
  F_32003 (`--orders`) show, e.g., for (x²YXY, yzyZ²yzyZ³, xyxY⁹zyz) tr x of order 3 and tr y, tr z of orders in {11, 19} and
  {7, 19} at every point. The reason is visible in the relators: x²y⁻¹x⁻¹y⁻¹ says x³ = (xy)² (the trefoil group in
  the basis x, xy), yz²yz⁻⁵ says (yz²)² = z⁷, xyx⁻¹yx⁻¹y is again a trefoil relator (in y x⁻¹, y²x⁻¹); in an irreducible
  representation these central elements are ±1, which forces finite orders (graph-manifold-like groups).
* **New tool: `experiments/round54_thick_pslsearch.py`** (numpy; exhaustive). If a relator r₀ involves only two
  generators a, b: for every PGL(2, p)-class of ρ(a) ≠ 1 (companion matrices, trace t ≤ (p − 1)/2), all B ∈ PSL(2, p)
  with r₀(A, B) = ±1 at once (vectorised over the p(p² − 1)/2 elements), reduction modulo the centraliser of A, then
  all C with the other relators = ±1; then the passes ρ(a) = 1. "NONE p" is a proof that no non-trivial homomorphism
  to PSL(2, p) exists. It certified the remaining 12 in seconds (PSL(2,7) ×2, PSL(2,13) ×5, PSL(2,19) ×2, PSL(2,29) ×3;
  e.g. (x²YXY, yz²yZ⁵, xyxY⁹z²yz²) → PSL(2,19)), and, run on all 33 with 30 s per orbit (a three-generator variant for
  orbits without a two-generator relator, cost ~p⁶), re-certified 30 of them by a method independent of the Gröbner
  bases (often with a smaller q). The other three have no non-trivial homomorphism to PSL(2, p) for small p
  (exhaustive, computed): (xY⁴xZyZ, xYzXYxZxZ, x³zx²zx²zx²z) for every p ≤ 113 (its smallest image found is
  PSL(2,431); independent check for p ≤ 31: the group is perfect and GAP's `GQuotients` finds no epimorphism onto
  A₅ or PSL(2, p), 7 ≤ p ≤ 31, `experiments/round54_thick_gquot.g`, and by Dickson the only perfect subgroups of
  PSL(2, p) are 1, A₅ and PSL(2, p)), (x⁴YXY, xyxZ³YZ³y, yz³yZ⁸) for p ≤ 73 (time limit; image PSL(2,101)), (xY²ZxY²ZyZ, x²YxzYx²zY,
  x²Y³Z⁵Y) for p ≤ 23 (time limit; image PSL(2,37)).

**Consequence for D3 at m = 31 (proved modulo Rounds 47–52 and Zieschang + computed).** Round 53 §2.4 proved D3 for
every non-separable genus-3 S³ orbit with m = 31 except possibly at these 33 orbits; all 33 have non-trivial
groups, so **D3 holds at m = 31** (and M3 at m = 31, which Round 53 made conditional on the same orbits). With
Round 53 (m ≤ 30): **D3 and M3 hold for every non-separable genus-3 S³ orbit with m ≤ 31.** The certificates of the
other 2,632 D_FAIL orbits of m = 31 (Round 53) are computed (permcheck), not Lean-checked.


## 2. Decisive question 2: m = 32 and the S³ census next to D_FAIL

### 2.1 m = 32: enumeration, filter and D-test (computed)

`dm52 --dmenum 32 32` (Round 52 engine, det ±1, unchanged) in three resumable segments (`experiments/round54_thick_runs.sh` §2).
The enumeration walks the 1,261 two-connected skeleta with at most 12 edges in a fixed order. This list does not depend
on m for m ≥ 12, so the m = 31 skeleton count of Round 53 applies (`--from S` starts at skeleton S; `--timelimit T`
stops at the first skeleton boundary after T s and writes NEXT S, or COMPLETE):

| segment | skeleta | wall-clock | traces | distinct DM diagrams | orbits with DM | end |
|---|---|---|---|---|---|---|
| L32s1 | 0 – 596 | 3,591 s (≈ 6 min CPU; paused while the Q1 jobs ran: one heavy job at a time) | 73,850,098 | 121 | 93 | NEXT 597 |
| L32s2 | 597 – 1236 | 3,059 s | 509,200,724 | 5,875 | 3,312 | NEXT 1237 |
| L32s3 | 1237 – 1260 | 416 s | 163,186,996 | 1,045 | 948 | COMPLETE from 1237 to 1261 |
| merged (`dm52 --dmmerge`) | 1,261 | | 746,237,818 | **7,041** | **4,095** | |

So **the m = 32 enumeration is complete** (computed). Growth for m = 29, 30, 31, 32: DM diagrams 4,853 / 4,281 / 9,477 /
7,041; orbits 2,792 / 2,437 / 5,235 / 4,095; traces 265 M / 378 M / 534 M / 746 M. The alternation that Round 53
saw continues: even m has fewer DM diagrams than the odd m before it. Check: the orbit set of `--dmmerge` equals the
union of the segment orbit files (orbit sets equal).

**Filter and D-test (computed).** `dm52 --dmfilter L32all.dm.tsv L32all.dmorb.tsv`: **2,435 CAND, 1,660 PRE_D_OK**, 0 level-set overflows. `dm52 --dtest --list` on the 2,435 CAND orbits (278 s, exit 0): **D_FAIL 2,435** — as at every length since m = 27, every CAND orbit is D_FAIL. Second check (`round51_thick_dmcheck.py`, independent Python, as in Round 53): `--cols 3,4` on the merged DM list: DM 7,041 of 7,041; `--cols 2,3` on the 4,002 diagrams listed by `--dtest` for the level sets of the CAND orbits: DM 4,002 of 4,002.

**Groups of the m = 32 orbits (computed).** `pslq 13 7 --trace`, then `pslq 61 11 --trace --pmin 17`, run on all 4,095
orbits, certify 3,618 of them non-trivial (2,879 + 739). With the D_FAIL follow-up below,
`certificates/round54_thick_m32_partial_nontrivial.json` holds 3,740 certificates (image PSL(2,p); permcheck 3,740 / 3,740 OK). Todd–Coxeter with 2·10⁵ cosets (GAP, time-capped) on the remaining 477 finds no trivial
group (FAIL 477). Of these 477, 263 have a primitive relator (Round 53's F_32003 classifier: NONEMPTY 263) and 214
have none. So no S³ orbit with a DM diagram is known at m = 32; for the open ones this is heuristic.

**The 2,435 D_FAIL orbits of m = 32 (computed).** 2,113 of them have a PSL(2,p) image from the runs above (PSL(2,5) 832, PSL(2,7) 552, PSL(2,11) 157, PSL(2,13) 165, PSL(2,17) 178, PSL(2,19) 79, PSL(2,23) 43, PSL(2,29) 35, PSL(2,31) 39, PSL(2,37) 19, PSL(2,43) 4, PSL(2,59) 3, PSL(2,61) 7). Follow-up on the 322 open ones: `pslq 113 11 --trace --pmin 62` (180 s cap) reached 159 of them and certifies 11; `round54_thick_pslsearch.py 11,13,17,19,23,29 8` (150 s cap) on the 276 in which no generator occurs once (pslq tries those only for p ≤ 11) reached 122 and certifies 111. Groups of these 122 follow-up certificates: PSL(2,11) 31, PSL(2,13) 26, PSL(2,17) 30, PSL(2,19) 13, PSL(2,23) 8, PSL(2,29) 3, PSL(2,71) 2, PSL(2,73) 2, PSL(2,79) 2, PSL(2,101) 4, PSL(2,113) 1. **200 D_FAIL orbits of m = 32 remain open** (94 with a primitive relator, 106 with no primitive relator; Todd–Coxeter with 2·10⁵ cosets inconclusive). So D3 and M3 hold for every non-separable genus-3 S³ orbit with m = 32 except possibly at these 200 orbits (computed; modulo Rounds 47–52 and Zieschang, as in row 2). The open ones are heuristically non-S³: Todd–Coxeter does not collapse them, and every S³ orbit with a DM diagram known so far has odd m. They are listed in `results/round54_thick_m32.txt` (verdict `CAND/D_FAIL` with `OPEN`).
Every verdict is in `results/round54_thick_m32.txt` (per orbit: dmfilter/dtest verdict, group verdict, detail).

### 2.2 S³ census next to D_FAIL (computed)

Input: the 31 + 131 PRE_D_OK orbits of m = 27–30 left without a certificate by Round 53 (heuristically non-S³) and the
714 PRE_D_OK orbits of m = 31 on which Round 53's Tietze elimination got stuck (unclassified). Every verdict is in
`results/round54_thick_census.tsv` (876 rows); the 727 certificates in `certificates/round54_thick_census_nontrivial.json`
(`round48_thick_permcheck.py`: 727 / 727 OK; GAP second check `round54_thick_gapcheck.py`: 727 / 727 relators trivial,
image = PSL(2, p), transitive).

| set | orbits | two-generator form (primitive relator) | TRIVIAL (S³) | non-trivial (PSL(2,p) image) | open |
|---|---|---|---|---|---|
| m = 27–30 | 162 | 113 | 0 | **96**: 49 two-generator (`pslq 113 11 --trace --pmin 62`: PSL(2,79) 33, PSL(2,101) 5, PSL(2,113) 5, PSL(2,67) 3, PSL(2,71), PSL(2,73), PSL(2,83)) + 47 tight (`round54_thick_pslsearch.py`) | 66 (64 two-generator, 2 tight; all NONEMPTY by Round 53's classifier) |
| m = 31 | 714 | 655 (classifier F_32003: 1 EMPTY, 654 NONEMPTY) | **1** | **631**: `pslq 61 11 --trace --pmin 17` 558, `pslq 113` 18 more, `round54_thick_pslsearch.py` 55 of the 59 tight | 82 (78 two-generator NONEMPTY; 4 tight, Todd–Coxeter 2·10⁵ cosets inconclusive) |

The tight orbits had only been tried with p ≤ 11 before (`pslq`'s three-generator mode is limited to small p). The
numpy search found PSL(2,13) 60, PSL(2,17) 18, PSL(2,19) 9, PSL(2,29) 7, PSL(2,37) 3, PSL(2,23) 2 and PSL(2,59),
PSL(2,61), PSL(2,67) once each: 102 of the 108 tight census orbits, in under 4 minutes. It used p ≤ 113 (15 s per
orbit) for the 24 with a relator in two generators, and p ∈ {13, 17}, then p ≤ 29, for the others. The 6 left
have no non-trivial homomorphism to PSL(2, p) (exhaustive, up to the time limits). For the three with a two-generator
relator this holds for p ≤ 67, among them the family (x⁴YXY, xY²xZ⁴y, xY³xz^{k}y), k = 7, 9, at m = 29, 31. For the
other three it holds for p ≤ 23.

**A 26th S³ orbit with a DM diagram at m = 31 (proved).** The EMPTY orbit (x, y³z⁻⁵, xy⁻⁸z¹³) has trivial group:
with x = 1, c = y³ = z⁵ is central in ⟨y, z⟩; y⁸ = c²y² and z¹³ = c²z³, so the third relator gives y² = z³; then
y = y³y⁻² = z⁵z⁻³ = z², so z⁴ = y² = z³, z = 1, y = 1. Second check: GAP Todd–Coxeter (`round54_thick_tc.py`,
`CosetTableFromGensAndRels`) closes with index 1. It is the m = 31 member of the family of Round 53's m = 29 example
(x, y³z⁻⁵, xy⁻⁷z¹²); it has a one-letter relator, so D3 holds there by Corollary US (and it is PRE_D_OK anyway). So
**m = 31 has at least 26 S³ orbits with DM diagrams**, and the parity observation of Round 53 (every S³ orbit with
a DM diagram found so far has odd m; now 65 orbits) is unchanged. Among the 162 + 714 census orbits no other trivial
group was found; the 96 + 631 certified ones are not S³ (`round48_thick_permcheck.py` 727 / 727 on
`certificates/round54_thick_census_nontrivial.json`). Of the 148 open ones, 144 are not S³ only heuristically
(irreducible SL(2) representations over F̄_32003 exist: the 66 of m = 27–30 and the 78 two-generator ones of m = 31),
and 4 tight ones of m = 31 are unclassified.

## 3. Decisive question 3: the diagram-level Lemma S (Conjecture S₂)

### 3.1 Level moves of minimal readings are handle slides of every diagram (proved)

Notation of `experiments/round51_thick_dmcheck.py`: cutting Σ along the α-curves gives a sphere with six holes
x, X, y, Y, z, Z; the β-arcs are the edges of the Whitehead graph Γ = Γ(R) of the reading R, embedded in this
planar surface P. A Whitehead automorphism φ = (A, a) has Whitehead set S = (A ∪ {a})⁻¹ (a⁻¹ ∈ S, a ∉ S) and
changes the cyclic length by |δ(S)| − deg(a) (δ(S) = edges of Γ between S and Sᶜ; Lyndon–Schupp I.4.16).

**Lemma S′ (proved).** Let D be a genus-3 Heegaard diagram whose reading R is Whitehead-minimal and whose Whitehead
graph Γ is connected. Then every *level* Whitehead automorphism φ of R (|φ(R)| = |R|) is realised by an α-handle
slide of D itself: there is a simple closed curve c ⊂ P meeting β exactly once in each edge of δ(S), such that
replacing α_a by c gives a Heegaard diagram D′ of the same manifold with reading φ(R).

*Proof.* (i) δ(S) is a bond. Suppose Γ[S] is disconnected, S = S₁ ⊔ S₂ with no edge between S₁ and S₂ and a⁻¹ ∈ S₁.
Then S₁ is a Whitehead set (a⁻¹ ∈ S₁, a ∉ S₁) and δ(S₁) = δ(S) ∖ δ(S₂); since Γ is connected and ∅ ≠ S₂ ≠ V,
δ(S₂) ≠ ∅, so |δ(S₁)| − deg(a) < |δ(S)| − deg(a) = 0 and the automorphism of S₁ shortens R — contradicting
minimality. If Γ[Sᶜ] is disconnected, Sᶜ = T₁ ⊔ T₂ with a ∈ T₁, the Whitehead set S ∪ T₂ has
|δ(S ∪ T₂)| = |δ(S)| − |δ(T₂)| < deg(a), again a contradiction. So Γ[S] and Γ[Sᶜ] are connected, i.e. δ(S) is a
minimal edge cut (bond) of the connected graph Γ.
(ii) Collapse the holes to points: Γ becomes a connected plane multigraph on S². The dual edges of a bond form a
simple cycle of the plane dual (standard planar duality, e.g. Diestel, *Graph Theory*, Prop. 4.6.1). Running through
the faces of that cycle gives a simple closed curve c ⊂ P crossing exactly the edges of δ(S), each once; by the
Jordan curve theorem c separates the holes S from Sᶜ, in particular a⁻¹ from a.
(iii) c lies on the boundary of the 3-ball B obtained by cutting H_α along its three meridian discs, so it bounds a
disc in B ⊂ H_α; cutting B along that disc gives two balls, glued back together along the disc pair of α_a (whose
two copies lie on different sides of c). Hence {c} ∪ (α ∖ α_a) is a complete meridian system: D′ is a Heegaard
diagram of the same manifold (any two complete meridian systems are related by handle slides; here α_a is slid over the α_b with b^{±1} ∈ A). Each β_j now crosses c once
per cut edge of β_j and no longer crosses α_a: its new word is r_j with the letters a^{±1} deleted and one letter
c^{±1} inserted at each cut edge (sign = the side from which β_j crosses c). By the derivation of Whitehead's length
formula, the cyclically reduced φ(r_j) is obtained from r_j in exactly this way (substitute φ(ℓ) = a^{ε}ℓa^{δ} and
cancel: the surviving letters a^{±1} sit at the cut edges), so after renaming c ↦ a the new reading is φ(R), with
the orientation of c fixed as in the Whitehead–Zieschang correspondence. The construction of c is fully proved; the
letter-by-letter identity of the readings is the standard correspondence and is checked by the script in every
instance below. ∎

This is the classical Whitehead–Zieschang correspondence specialised to level moves; the point for the programme
is that *minimality alone* forces the bond property, so no information about the embedding is needed.
`experiments/round54_thick_slide.py` checks every step on the actual embeddings (faces from the witness
pairs/rot/t, the dual edges of δ(S) form one simple cycle, the slid reading equals φ(R₀) letter for letter, and the
construction reproduces each original α-curve's dual word: calibration).

**Consequences.** (1) The Round 53 open point is closed: for S₁₇, S₂₉ᵃ, S₂₉ᵇ and the five m = 31 escapers the level
move of the DM reading is a slide of the DM diagram, and the slid diagram has a wave (every diagram of the
neighbour reading has one, Round 53 `--list`). (2) For a D_FAIL orbit every slid diagram is again DM (it is a diagram
of a minimal representative), so level slides can never exhibit a non-DM diagram there. (3) What D3 needs from
Conjecture S₂(b) is the purely diagrammatic, weaker statement

**Conjecture S₃ (diagram-level Lemma S; conjectured).** Every DM genus-3 Heegaard diagram of S³ (non-separable)
has a level α-handle slide (equivalently, by Lemma S′, a level Whitehead move of its reading) whose result is not
DM (has a wave or a Lemma D curve).

S₃ ⇒ D3∞ for all non-separable genus-3 S³ orbits with a DM diagram (the slid diagram is a non-DM diagram of a minimal
representative). S₂(b) ⇒ S₃ by Lemma S′.

### 3.2 Computation (computed)

`python3 -I -B experiments/round54_thick_slide.py LIST` on the `dm52 --dtest --list` files of Round 53
(`experiments/round53_thick_runs.sh`: esc.list, esc31.list, s3all.list; the D_FAIL control is the first 400 DUALMIN
lines of Round 53's L31.cand.list):

| set | DM diagrams | level moves | bond + dual cycle on the embedding | slid reading = φ(R₀) | slid diagram | calibration |
|---|---|---|---|---|---|---|
| S₁₇, S₂₉ᵃ, S₂₉ᵇ | 6 | 48 | 48 | 48 | **48 wave (cut vertex)** | 6/6 |
| five m = 31 escapers | 11 | 88 | 88 | 88 | **88 wave** | 11/11 |
| S³ rows 1–8 of Round 53 §3.3 (m = 29) | 72 | 1,642 | 1,642 | 1,642 | **178 wave, 1,464 reducing bond (Lemma D)** | 72/72 |
| control: D_FAIL orbits, m = 31 | 400 | 1,318 | 1,318 | 1,318 | 1,318 DM (as Lemma S′ forces) | 400/400 |

So in all 89 DM diagrams of S³ tested (16 orbits) **every** level slide produces a non-DM diagram (stronger than
S₃), while the control behaves as forced. **Mechanism of the waves (computed, `round54_thick_pendant.py` on the slid dual
Whitehead graphs):** in all 314 wave cases the cut vertex separates off a single vertex, a side of a β-curve that
meets the new α-system at most twice: a side of β₁ (the curve of the length-2 relator Yx) of degree 2 in 272 cases
(all 136 of the escapers), i.e. after the slide both α-arcs leaving that side of β₁ end on the same side of one other
β-curve; β₁ of degree 1 in 34 cases (the slid reading has a one-letter relator: a stabilisation, Lemma U); a side of
β₂ of degree 2 in 8 cases. Per DM diagram (second part of `round54_thick_pendant.py`): the 35 DM diagrams whose reading has a relator of
length 2 (6 + 11 + 18) all have a level slide producing a wave, 34 of them at a degree-2 side of β₁; the other 54
(shortest relator of length 4 or 6, all in the m = 29 rows) have no wave after any level slide,
but every slid diagram has a reducing bond (a Lemma D curve). For the 8 escapers the level moves are slides of α_x or α_y
(the two α-curves met once by β₁) over α_z: the automorphism `x:Z` is z ↦ x⁻¹z, whose geometric effect is to replace
α_x by α_x # α_z (Round 53's text said "slides of α_z over α_x or α_y"; the direction is the reverse).

**Proof idea for S₃ when R₀ has the relator Yx (open).** β₁ meets α_x once, so (α_x, β₁) destabilises D to a
genus-2 diagram D₂ of S³ with reading (r₂, r₃)[x := y]; by Homma–Ochiai–Takahashi D₂ has a wave unless it is
standard. The level slide `x:Z` of D destabilises to the slide z ↦ y⁻¹z of D₂. One would like to show that the HOT
wave of D₂ (or of its slide) lifts to the side of β₁ in the slid genus-3 diagram, which is exactly the observed
mechanism. The step that fails in general is the lift (the wave arc may run through the stabilisation region); the
D_FAIL control shows that the S³ hypothesis has to enter (through HOT), since non-S³ DM diagrams have no such waves.

Not attempted this round: the "rigorous EMPTY verdict" for character varieties mentioned in the plan as a by-product
(the classifier verdicts used in §2.2 remain heuristic).

## 4. Files written this round

* `research/round-54-thick.md` — this report.
* `experiments/round54_thick_tight.py` — primitivity test (`--prim [--fast]`); two-generator F_q-point scan through
  a primitive relator, with pull-back to the original key (`--scan2`); three-generator scan with slicing of
  positive-dimensional components (`--scan3b`); finite-order analysis of trace eliminants (`--orders`).
* `experiments/round54_thick_pslsearch.py` — exhaustive numpy search for homomorphisms to PSL(2, p) (two-generator
  relator first; three-generator fallback for small p).
* `experiments/round54_thick_gapcheck.py` — GAP second check of permutation certificates.
* `experiments/round54_thick_tc.py` — GAP Todd–Coxeter over the trivial subgroup.
* `experiments/round54_thick_gquot.g` — GAP `GQuotients` check of the PSL(2,431) orbit (no image in PSL(2, p ≤ 31)).
* `experiments/round54_thick_slide.py` — level Whitehead moves of DM diagrams as α-handle slides (bond, dual cycle
  on the embedding, slid reading, slid dual reading and its DM verdict, calibration).
* `experiments/round54_thick_pendant.py` — the cut-off vertices of the slid dual Whitehead graphs.
* `experiments/round54_thick_leangen.py` — Lean generator (Round 53's, new namespace).
* `experiments/round54_thick_m32res.py` — joins the m = 32 verdict files into the results file and the certificate JSON.
* `experiments/round54_thick_runs.sh` — reproduction.
* `certificates/round54_thick_nontrivial_m31tight.json` (33), `certificates/round54_thick_nontrivial_m31tight_alt.json`
  (18 second certificates by the other method), `certificates/round54_thick_census_nontrivial.json` (727),
  `certificates/round54_thick_m32_partial_nontrivial.json` (3,740 of the 4,095 m = 32 orbits).
* `results/round54_thick_m31tight.tsv` (per orbit: primary group, Gröbner result, numpy result, Lean theorem),
  `results/round54_thick_census.tsv` (876 census verdicts), `results/round54_thick_slide.txt` (slide summaries, the
  cut-off vertex statistics, full output for the 8 escapers), `results/round54_thick_m32.txt` (m = 32: segment summaries; per orbit the dmfilter/dtest verdict and the group verdict).
* `lean/ACResearch/Round54/ThickCert31.lean` — 32 kernel-checked non-triviality theorems.

## 5. Leads for Round 55

1. **Prove Conjecture S₃ for DM S³ diagrams with a length-2 relator** (the DM readings of all 8 escapers contain Yx; S₂(a)
   holds for all 65 known S³ orbits with DM diagrams). Use the observed mechanism: after the level slide of α_x or α_y
   over α_z, the two α-arcs at one side of β₁ end on the same side of one β-curve. The route is destabilisation along
   (α_x, β₁), HOT's genus-2 wave, and lifting it past the stabilisation region; the slide z ↦ x⁻¹z destabilises to
   z ↦ y⁻¹z. This would give D3 for every S³ orbit all of whose DM readings contain a length-2
   relator (the slid diagram is a non-DM diagram of a minimal representative).
2. **Close m = 32, then m = 33.** The 200 open D_FAIL orbits of m = 32 (`results/round54_thick_m32.txt`, `CAND/D_FAIL` and
   `OPEN`) need certificates. Both follow-up searches stopped at their time caps: `round54_thick_pslsearch.py
   11,13,17,19,23,29 8` certified 111 of the 122 orbits it reached, `pslq 113 11 --trace --pmin 62` 11 of 159. Run both to the
   end (`experiments/round54_thick_runs.sh` §2, dfail32.open), then pslsearch with larger p, `round54_thick_tight.py --scan2`
   and `round53_thick_fqvar.py --scan` for the rest (these tools certified all 33 left open at m = 31). Then D3 and M3 hold
   for m ≤ 32. m = 33: `dm52 --dmenum 33 33` in two or three segments of ≤ 80 min (m = 32 took about 3,800 s of
   enumeration CPU in total).
3. **Close the census and the last Lean gap.** The census has 148 open orbits: 6 tight and 142 with a two-generator form (all NONEMPTY under the F_32003 classifier);
   use pslsearch's three-generator mode for p ≤ 29 and `--scan2` for q > 113. For the Lean gap, the orbit
   (xY⁴xZyZ, xYzXYxZxZ, x³zx²zx²zx²z) has no PSL(2, p ≤ 113) image, and its PSL(2,431) certificate (432 points) exhausts memory under
   `decide +kernel` with both `![…]` and `List Nat` tables (probably the `Fintype` enumeration of `Fin 432` inside
   `decide`; a proof by `Nat` recursion over the points might avoid it). Either find a smaller quotient (other simple groups, low index > 16) or a
   cheaper Lean encoding.
