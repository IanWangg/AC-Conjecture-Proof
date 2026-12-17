# Round 57 — track thick: where the HOT wave of the destabilised diagram lives, Criterion H_k at m = 31–33, m = 34, D_FAIL certificates of m ≤ 31 in Lean

**No disproof is claimed.** No D_FAIL orbit with trivial group was found, and no orbit of m = 34 has a recognisably
trivial group. For the shortest cancelling pair of every known DM diagram of S³, the HOT wave of the destabilised diagram
D₂′ sits at the two merged α-vertices of Γ(D₂′), not in Γ*(D₂′) (§1; longer cancelling relators give β-side waves). Criterion H_k certifies, modulo HOT and with no group computation, every
D_FAIL orbit of m = 31–33 that has a cancelling pair anywhere (6,467 of 9,582; §1.4). m = 34 is completely enumerated
with a new, faster engine (§2, §4): 10,999 DM diagrams, 6,740 orbits, 4,301 candidates; 4,184 are certified
non-trivial by finite quotients, 94 more are non-S³ by Criterion H_k, and **23 remain open**. Recognised (Tietze-trivial) S³ orbits occur only at odd m, m = 27–34 (§2.2). **All 7,203 D_FAIL orbits of m = 27–31 now have a Lean theorem**
(34 files, every `#print axioms` = [propext, Classical.choice, Quot.sound]; §3).

| # | question | result | label |
|---|---|---|---|
| 1 | destabilisation along a cancelling pair | **Contraction lemma**: D₂ reads R₂ = (r_j)[g := w^{−e}] and R₂* = (d_h)[b_i := v^{−f}] letter by letter, and Γ(D₂) = Γ(R)/{ε⁺, ε⁻}, Γ*(D₂) = Γ*(D)/{η⁺, η⁻} (contraction of two edges each, multiplicities ignored). **Lemma W**: if Γ(R), Γ*(D) are connected without loop or cut vertex (e.g. D doubly minimal), every loop and every cut vertex of Γ(D₂) (of Γ*(D₂)) is at one of the two merged vertices | proved (§1.1, §1.2) |
| 2 | where is the HOT wave of D₂ (decisive question 1) | For the shortest cancelling pair, not in Γ*(D₂): for **all 130 known DM diagrams of S³** (104 of m = 27–33 from Rounds 54/56, among them the 67 with shortest pair k ≥ 4, and the 26 DM diagrams with trivial group at m = 33), the shortest cancelling relator is **g h^{±(k−1)}** (k = 2, 4, 6, 8) and the wave of the bigon-free D₂′ is a **loop or cut vertex at the two merged α-vertices h, h⁻¹ of Γ(D₂′)** (180 / 180 shortest pairs). In the D_FAIL diagrams the only waves (18 pairs, k ≥ 10) are on the β-side | computed (§1.3) |
| 3 | Criterion H_k on the D_FAIL orbits of m = 31–33 | **Every D_FAIL diagram with a cancelling pair, except one, is certified non-S³ by Criterion H_k (modulo HOT)**; per orbit: m = 31: 1,938 / 2,665, m = 32: 1,607 / 2,435, m = 33: 2,922 / 4,482 orbits certified; all other D_FAIL orbits are **tight** (no diagram has a cancelling pair: 727, 828, 1,560) | Criterion H_k proved modulo HOT (external); counts computed (§1.4) |
| 4 | m = 33 S³ census | the 26 DM readings with trivial group lie in Round 56's **21** S³ orbits (5 extra readings in 3 orbits, `--orbit`); all 26 have a cancelling pair | computed (§1.5) |
| 5 | m = 34 | **Complete** (dm57, one segment, 39 min): 1,410,305,618 traces, **10,999 DM diagrams** (independent verifier: 10,999 / 10,999 DM), **6,740 orbits, 4,301 CAND**; the 848 dtested CAND orbits are all D_FAIL. **4,184 CAND orbits certified non-trivial** (PSL(2, p) / PSL(2, q) images, GAP-free check 4,184 / 4,184), **94 more non-S³ by Criterion H_k**, **23 open** (all H_k-tight). No orbit of m = 34 has a Tietze-trivial group | computed (enumeration, filter, certificates, second checks; H_k part modulo HOT) |
| 5′ | parity | Tietze-trivial (S³) orbits with a DM diagram: 17, 16, 24, 21 at m = 27, 29, 31, 33 and **none among the 14,717 orbits of m = 28, 30, 32, 34**; all 78 have exactly one α-curve with an odd number of points (**Conjecture E**: a DM genus-3 diagram of S³ has odd m) | computed (Tietze only); conjectured |
| 6 | Lean | **7,203 theorems compiled** in 34 files `lean/ACResearch/Round57/Thick{Mob,Perm}*.lean`: every D_FAIL orbit of m = 27–31 (Rounds 51–54 certificates; ThickMobO13 and ThickMob31T re-encode 46 that were already in Lean). With Rounds 55–56 (m = 32, 33), every D_FAIL orbit of m = 27–33 now has a Lean non-triviality theorem | Lean (`ACResearch.Round57.<File>.o<i>.nontrivial`, §3) |
| 7 | enumeration engine | `round57_thick_dm.cpp` (dm57): balanced weight vectors + a trace fast path; **2.9× faster** at m = 23 with byte-identical output | computed (§4) |

Conventions as in Rounds 51–56 (Round 55 §1, Round 56 §1). Reading R (β-curves in the letters x, y, z of the α-curves),
dual reading R* (α-curves in the letters a, b, c of the β-curves), Whitehead graph Γ(R) (a consecutive pair u v gives
the edge {u⁻¹, v}), dual graph Γ*(D). Commands are in `experiments/round57_thick_runs.sh`.

## 1. Decisive question 1: Conjecture P and the HOT wave of D₂

### 1.1 The destabilised diagram (proved)

Let D be a genus-3 Heegaard diagram with reading R = (r₁, r₂, r₃) and let (α_g, β_i) be a **cancelling pair**: g occurs
exactly once in r_i, say r_i = g^e w (cyclically, e = ±1, |r_i| = k, w = w₁ ⋯ w_{k−1} free of g). Dually α_g reads
d_g = b_i^f v with v free of b_i. Sliding every other α-curve that meets β_i over α_g along β_i (nearest point first) and
cancelling (α_g, β_i) gives a genus-2 diagram D₂ of the same manifold with

* reading R₂ = (r_j)_{j≠i}[g := w^{−e}] and dual reading R₂* = (d_h)_{h≠g}[b_i := v^{−f}], **letter by letter, without
  free cancellation** (each point of β_j ∩ α_g is replaced by the k − 1 points of the parallel copy of β_i ∖ α_g);
* |D₂| = m − k + (deg g − 1)(k − 2), deg g = number of points on α_g.

**Contraction lemma.** As graphs without multiplicities, Γ(D₂) = Γ(R)/{ε⁺, ε⁻} with ε⁺ = {g^{−e}, w₁} and
ε⁻ = {w_{k−1}⁻¹, g^{e}} (the two β_i-edges at the holes of α_g), provided deg g ≥ 2; dually Γ*(D₂) = Γ*(D)/{η⁺, η⁻}.

*Proof.* A consecutive pair u v of R₂ is (a) a pair of R not involving g^{±1}, (b) a pair inside a copy of w^{±1}, i.e.
a pair of r_i (these occur because g occurs in some r_j, j ≠ i, deg g ≥ 2), or (c) a junction u | (w^{−e})^{s} or
(w^{−e})^{s} | v replacing u g^{s} or g^{s} v. In (c) the edge {u⁻¹, g^{s}} of Γ(R) becomes {u⁻¹, w₁} if −es = 1,
i.e. g^{s} = g^{−e}, and {u⁻¹, w_{k−1}⁻¹} if s = e; similarly for g^{s} v and for g^{s} g^{t}. So every edge of Γ(R₂)
is the image of an edge of Γ(R) under the identification g^{−e} ~ w₁, g^{e} ~ w_{k−1}⁻¹, and every edge of Γ(R) other
than ε^± has an image; the two edges ε^± (the junctions inside r_i) are the identified ones. The dual statement is the
same argument for R*. ∎

### 1.2 Lemma W: where a wave of D₂ can be (proved)

**Lemma W.** Suppose Γ(R) is connected and has no loop and no cut vertex (true if D is doubly minimal). Then every loop
of Γ(D₂) is at a merged vertex (w₁ ~ g^{−e} or w_{k−1}⁻¹ ~ g^{e}), and every cut vertex of Γ(D₂) is a merged vertex.
The same holds for Γ*(D₂) and the merged β-vertices.

*Proof.* G = Γ(R), F = {ε⁺, ε⁻}. A loop of G/F is the image of an edge of G whose ends are identified by F, i.e. both
ends in one merged class. If v is a vertex of G/F that is not merged, it is a single vertex of G not incident with F,
and (G/F) − v = (G − v)/F; contracting edges does not change the number of components, so (G/F) − v is disconnected iff
G − v is, i.e. iff v is a cut vertex of G. ∎

So in D₂ itself (before bigon removal) every wave sits at a merged vertex. Removing bigons (pairs of points consecutive
and cancelling in **both** readings, iterated; `remove_bigons` in `round57_thick_hotd2.py`) deletes edges and can in
principle move a cut vertex; the data below show that it does not for the S³ diagrams.

### 1.3 The wave of D₂′ for every known DM diagram of S³ (computed)

`experiments/round57_thick_hotd2.py` builds D₂ point by point from dm52's witness (the β-curves are traced through the
gluing with `round56_thick_dmverify.py`'s tracer, the dual reading is read off the same points, so reading and dual
reading of D₂ share point ids), checks that the point sets of R₂ and R₂* agree, removes bigons, and reports for every
cancelling pair: k, deg g, |D₂|, bigons removed, |D₂′|, loops and cut vertices of Γ(D₂′) and Γ*(D₂′), the merged
vertices and the **wave kind**: AL*/AC* = loop/cut vertex of Γ(D₂′) at a merged vertex, AL/AC = elsewhere on the
α-side, BL/BC = β-side (Γ*(D₂′)). A loop present in both graphs at the same point pair is a bigon (removed); a loop in
one graph only is an essential arc, i.e. a wave.

Input: the 104 DM diagrams of S³ of Rounds 54 and 56 (m = 27–33; the slide lists `thick54/q3/{s3all,esc,esc31}.list`
and `thick56/s2a/{s3long,s3_33L2}.list`, DUALMIN lines; copied to `results/round57_thick_s3dm.list.gz`) and the 26 DM
diagrams with trivial group of the m = 33 tables (§1.5). Output `results/round57_thick_hotd2_s3.tsv.gz`.

| set | diagrams | cancelling pairs | verdict | shortest pair k (diagrams) | kind of the shortest pairs |
|---|---|---|---|---|---|
| 104 DM S³ diagrams, m = 27–33 | 104 | 302 | **all WAVE** | k = 2: 37, k = 4: 43, k = 6: 24 | AL* 68, AC* 73 (141 / 141 at a merged vertex) |
| 26 trivial-group DM diagrams, m = 33 | 26 | 78 | **all WAVE** | k = 2: 13, k = 4: 9, k = 6: 3, k = 8: 1 | AL* 22, AC* 17 (39 / 39 at a merged vertex) |

(Pairs that are not shortest: in the 104 diagrams 135 BL + 26 BC, in the 26 diagrams 22 BL + 17 BC — the β-side
waves come from the longer relators.) The 67 diagrams with shortest pair k ≥ 4, by the cancelling relator (one shortest
pair per diagram):

| cancelling relator r_i | k | diagrams | wave in Γ(D₂′) |
|---|---|---|---|
| x z³ (xzzz) | 4 | 24 | cut vertices z, Z (both merged) |
| x Y³ (YYYx) | 4 | 6 | loops at y, Y |
| x Z³ (ZZZx) | 4 | 6 | loops at z, Z |
| Z y³ (yyZy) | 4 | 6 | cut vertices y, Y |
| Z x³ (xxZx) | 4 | 1 | cut vertices x, X |
| x z⁵ (xzzzzz) | 6 | 24 | cut vertices z, Z |

**Every shortest cancelling relator of every one of the 130 diagrams is a two-letter word g h^{±(k−1)}** (180 / 180
shortest pairs), so w = h^{±(k−1)}, the two merged vertices are h and h⁻¹, and the wave of D₂′ is a loop or a cut
vertex at h^{±1} in the **α-side graph Γ(D₂′)**, not in Γ*(D₂′). By Lemma W every wave of D₂ (before bigon removal)
has to be at a merged vertex; such a wave is not the image of a wave of D (D has none), so the "lifting" of the plan cannot lift
the wave itself. What the data suggest instead is a statement about D:

**Conjecture P′ (computed on 130 / 130).** A DM genus-3 diagram of S³ has a relator g h^{n} (n = ±1, ±3, ±5, ±7 so far)
in which g occurs once, and the destabilisation along it has a wave at h^{±1} in Γ(D₂′).

Contrast with the D_FAIL diagrams (§1.4): of their 17,243 cancelling pairs at m = 31–33 only 18 give a wave, all on
the β-side and all with k ≥ 10 (at m = 34, §2.4: 3 more, β-side, k = 13, 17). **An α-side wave at a merged vertex
occurs in every known S³ diagram and in no D_FAIL diagram.**

### 1.4 Criterion H_k on the D_FAIL orbits of m = 31, 32, 33

**Criterion H_k (proved modulo HOT).** Let D be a genus-3 diagram with a cancelling pair, D₂′ the bigon-free
destabilisation. If Γ(D₂′) and Γ*(D₂′) are connected, have no loop and no cut vertex, every curve of D₂′ has points and
|D₂′| > 2, then D₂′ is a genus-2 diagram without wave that is not the standard diagram of S³, so by Homma–Ochiai–
Takahashi (external: every non-standard genus-2 Heegaard diagram of S³ has a wave) the manifold is not S³. (For k = 2
this is Round 55's Criterion H.) If D is in a D_FAIL orbit, then its manifold M ≠ S³, so π₁(M) ≠ 1 by the Poincaré
conjecture (external, Perelman), so the orbit's group is non-trivial and no diagram of the orbit is S³.

Run: `round57_thick_hotd2.py --fast` on the `dm52 --dtest --list` files of Rounds 53–56 (every diagram of every
level-set member of every D_FAIL orbit), `round57_thick_hkorbit.py` for the per-orbit tally (list lines are grouped by
the `embeddings` field of the dtest line). Output `results/round57_thick_hotd2_dfail.tsv.gz` (per pair) and
`results/round57_thick_hk_orbits.tsv.gz` (per orbit).

| m | D_FAIL orbits | **certified by H_k** | tight (no diagram has a cancelling pair) | diagrams: certified / tight / other | pair verdicts |
|---|---|---|---|---|---|
| 31 | 2,665 | **1,938** | 727 | 3,132 / 1,120 / 0 | NOT_S3 5,313, WAVE 9 |
| 32 | 2,435 | **1,607** | 828 | 2,566 / 1,436 / 0 | NOT_S3 4,172, WAVE 4 |
| 33 | 4,482 | **2,922** | 1,560 | 4,753 / 2,550 / 1 | NOT_S3 7,740, WAVE 5 |
| total | 9,582 | **6,467** | 3,115 | 10,451 / 5,106 / 1 | NOT_S3 17,225, WAVE 18 |

No orbit is mixed in the sense "has a cancelling pair but no certified diagram". The single uncertified diagram with a
cancelling pair is (xYYYXZZx, xxyZZZxZZZx, xyyyyZZXzzzyyy) at m = 33: its only pair has k = 11, deg g = 11,
|D₂| = 112, |D₂′| = 104, and Γ*(D₂′) has the cut vertices c, C (β-side wave); another diagram of its orbit is certified.
So, **modulo HOT and without any group computation, the D_FAIL orbits of m = 31–33 that are not tight are not S³** —
an independent second certificate for two thirds of them (all were already certified by finite quotients, Rounds
53–56), and **D3 at m ≤ 33 reduces, for this method, to the 3,115 tight orbits, i.e. to Conjecture P.**

### 1.5 The m = 33 S³ census (computed)

`round57_thick_triv.py` (Tietze substitution, depth ≤ 4, generator set tracked so that a branch with a trivialised
relator is abandoned) over all 8,234 orbit keys of m = 33 gives exactly Round 56's 21 S³ orbits, and over all 14,551 DM
diagrams 26 DM readings with trivial group. Five of the 26 are not the `first_triple` of an S³ orbit; `dm52 --orbit`
puts them into three of the 21 orbits (x,yZ,xYYYYYZYYYYYZYzzyyyyzzyyyyzzYZ twice, x,xY,xZZZZZZZxZZZZZZZyzzzzzzzzzzzzz
twice, x,xYYYZZZZxzzzxzzz,xYZZZZxzzzxZxzzz once) — the `DM_readings` column of Round 56's merged orbit table kept
only the first segment's count. So the census stands at **21 S³ orbits at m = 33, all PRE_D_OK**, but they have **26
distinct DM diagrams in 26 distinct readings** (Round 56 §1.2 said "31 DM diagrams, one DM reading per orbit": the 31
counted repeated traces, and the readings were under-counted as above). **All 26 have a cancelling pair** (Conjecture P
holds on them, §1.3).

## 2. m = 34

### 2.1 Enumeration (computed)

`dm57 --dmenum 34 34 L34s1 --timelimit 4800` in one segment (2,325 s of enumeration + orbit pass, 2,415 s in all, under
a load of 10–13 on the 4 vCPUs): **COMPLETE from skeleton 0 to 1,261**.

| m | traces | three curves | det ±1 | DM (traces) | loop | cut vertex | reducing cut | DM with HOT wave | **distinct DM diagrams** | **orbits** |
|---|---|---|---|---|---|---|---|---|---|---|
| 34 | 1,410,305,618 | 201,208,979 | 3,954,972 | 33,488 | 3,304,171 | 100,968 | 516,345 | 0 | **10,999** (10,999 readings) | **6,740** |

Second check: Round 56's independent verifier `round56_thick_dmverify.py` (no code shared with dm52/dm57) on every
line of the DM table: **DM 10,999 / 10,999** (each witness a genuine genus-3 Heegaard diagram with the stated reading,
both readings Whitehead-minimal, both graphs without cut vertex). `dm57 --dmfilter`: **4,301 CAND, 2,439 PRE_D_OK**,
0 level-set overflows. Tables:
`results/round57_thick_m34_dm.tsv.gz`, `results/round57_thick_m34_dmorb.tsv.gz`, `results/round57_thick_m34_filter.tsv.gz`.

### 2.2 No S³ orbit at m = 34; the parity of m (computed)

`round57_thick_triv.py` finds **no trivial group** among the 6,740 orbit keys **and none among the 10,999 DM readings**
of m = 34. So no D_FAIL orbit of m = 34 is recognisably S³, and Conjecture P had nothing new to be tested on. Of the
6,740 orbits, 6,308 have a certified non-trivial quotient (4,184 CAND, §2.3, and 2,124 PRE_D_OK) and 94 more are
non-S³ by Criterion H_k; **338 are undecided** (23 CAND, 315 PRE_D_OK), so "no S³ at m = 34" is not proved.

This is not an accident of m = 34. Over the complete orbit tables of m = 27–34 the same test gives

| m | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 |
|---|---|---|---|---|---|---|---|---|
| orbits with a DM diagram | 1,751 | 1,445 | 2,792 | 2,437 | 5,235 | 4,095 | 8,234 | 6,740 |
| trivial group (Tietze) | 17 | **0** | 16 | **0** | 24 | **0** | 21 | **0** |

**All 78 recognised S³ orbits have odd m; none of the 14,717 orbits of even m has a Tietze-trivial group**, and all
78 have exactly one generator of odd degree (one α-curve with an odd number of points; among all 21,894 keys of
m = 27–31 and 33 the patterns (odd-length relators, odd-degree generators) are (1,1) 11,376, (3,1) 2,955, (2,2) 3,882, (1,3)
2,871, (3,3) 810; the S³ keys are (1,1) 76, (3,1) 2). The excess of odd m in the DM counts themselves (ratio ≈ 1.3) is
consistent with a homology heuristic: for a 3 × 3 matrix over F₂ that is invertible, the vector of row sums is uniformly distributed
over the 7 non-zero vectors, so the total m ≡ 1ᵀE1 is odd with probability 4/7. That does not explain the absence of
S³ at even m. The test only recognises trivial groups; an even-m orbit with a trivial group that Tietze substitution
of depth ≤ 4 misses is not excluded (label: computed, heuristic as a statement about S³). If it holds — **Conjecture E:
every DM genus-3 diagram of S³ has odd m** — D3 at every even m follows at once.

### 2.3 Certificates (computed)

Every D_FAIL orbit is CAND (the filter is a necessary condition), so a non-trivial quotient for every **CAND** orbit
proves D3 at m = 34 without waiting for the dtest; the time-boxed dtest was therefore run after the quotient search.
`bin/pslq` (`experiments/round48_thick_pslq.cpp`) on all 4,301 CAND keys:

| stage | keys | certified | left |
|---|---|---|---|
| `pslq 13 7 --trace` (p ≤ 13) | 4,301 | 3,034 | 1,267 |
| `pslq 61 11 --trace --pmin 17` | 1,267 | 612 | 655 |
| `pslq 113 7 --trace --pmin 67` (600 s; reached 259 of the 655 keys) | 655 | 23 | **632 open** |
| total | 4,301 | **3,669** | 632 |

Certificates `certificates/round57_thick_m34_pslq.json` (3,669 orbits; each a homomorphism to the permutations of the
p + 1 points of P¹(F_p) given by SL(2, p) matrices, labelled PSL(2, p) in the certificate; p = 5: 1,516, 7: 837,
11: 380, 13: 301, 17: 225, 19: 188, 23: 68, 29: 64, 31: 23, 37: 21, 41: 8, 43: 12, 59: 1, 61: 2, 67: 3, 73: 2, 79: 3,
83: 1, 97: 1, 101: 2, 103: 8, 109: 3; the image groups were not computed with GAP this round). Independent check:
`round48_thick_permcheck.py` (GAP-free; applies every relator to every point): **3,669 / 3,669 accepted**.

**The 632 open orbits.** `dm57 --dtest --list` on all 632: **all 632 are D_FAIL** (1,129 diagrams). Criterion H_k
(§1.4) on their diagrams: **94 orbits certified non-S³** (251 diagrams; every one of the 367 cancelling pairs gives
NOT_S3), **538 are H_k-tight** (none of their 878 DM diagrams has a cancelling pair). Of the 538, `round54_thick_tight.py
--prim` finds a primitive relator for 209 and none for 329 (tight in Round 56's sense). `round54_thick_pslsearch.py
7,11,13,17,19,23 6` on the 329 tight ones: **293 certified** (PSL(2, q) images; `certificates/round57_thick_m34_open.json`,
`round48_thick_permcheck.py`: 293 / 293 accepted), 36 left. `round54_thick_tight.py --scan2 5 1500 12 --fast` on the
209 with a primitive relator: **198 certified**, 11 left. The certificate file `certificates/round57_thick_m34_open.json`
holds both (491 orbits; `round48_thick_permcheck.py`: **491 / 491 accepted**). A second pass of `pslq` with
67 ≤ p ≤ 113 on the 47 left (all reached this time): 0 certified; `pslq` 114 ≤ p ≤ 199 (all 47 reached): 0;
200 ≤ p ≤ 307 (240 s, 13 reached): 0; `round54_thick_pslsearch.py 29,31,37,41,43 6` on the 36 tight: **14**;
`--scan2 5 1500 100` on the 11 primitive: **10**. Final certificate file of the open orbits:
`certificates/round57_thick_m34_open.json`, **515 orbits, permcheck 515 / 515 accepted**.

**Status of m = 34** (CAND ⊇ D_FAIL; the 848 dtested CAND orbits are all D_FAIL):

| | orbits |
|---|---|
| CAND orbits | 4,301 |
| certified non-trivial by a finite quotient (pslq 3,669 + pslsearch 293 + 14 + scan2 198 + 10) | **4,184** |
| certified non-S³ by Criterion H_k only (modulo HOT; dtested, D_FAIL) | **94** |
| **open** (all dtested and D_FAIL, all H_k-tight; 22 tight, 1 with a primitive relator) | **23** |

The 23 open keys are in `results/round57_thick_m34_open.txt`. So **D3 holds at m = 34 except possibly at these 23
orbits** (computed; for 94 orbits through Criterion H_k, i.e. modulo HOT). `--scan3b` with the three generator pairs,
relator products and the low-index searches (A₆, A₇, M₁₁, PSL(2, 8 / 16 / 25 / 27)) were not run (time).

**PRE_D_OK orbits (is any orbit of m = 34 S³?).** `pslq` on the 2,439 PRE_D_OK orbits: p ≤ 13: 1,756, 17 ≤ p ≤ 61: 368,
so **2,124 certified non-trivial**, 315 open (`certificates/round57_thick_m34_pre.json`, permcheck 2,124 / 2,124).

### 2.4 dtest and Criterion H_k (computed)

The dtest was run on 848 of the 4,301 CAND orbits: the first 241 in key order (before the run was re-ordered, §2.3)
and the 632 open orbits (25 orbits are in both). **All 848 are D_FAIL**, as every CAND orbit since m = 27. Criterion
H_k on the first 241: all 241 certified (744 of their 771 diagrams; 1,280 NOT_S3 pairs, 3 WAVE pairs); on the 632 open
orbits: 94 (above; they include the 25). The other 3,453 CAND orbits were not dtested (time); all of them are among the
3,669 certified by PSL(2, p). Second check of the dtest lists: `round56_thick_dmverify.py` on all 1,900 listed
diagrams of the 848 orbits: **DM 1,900 / 1,900**.
Files: `results/round57_thick_m34_dtest.txt.gz` (dtest lines), `results/round57_thick_m34_hk.tsv.gz` (per orbit).

## 3. Lean: D_FAIL certificates of m = 27–31

Generated with `experiments/round57_thick_leanmob.py` (Round 56's Möbius encoding: matrices of SL(2, p) recovered from
the permutation certificate, every relator checked pointwise by `decide +kernel`, theorem
`ACResearch.Round57.<File>.o<i>.nontrivial : Nontrivial (PresentedGroup rels)`) and, for the 134 certificates that are not
prime-field PSL(2, p) or whose matrices cannot be recovered (25 of them), with `experiments/round57_thick_leangen.py`
(Round 55's permutation-table encoding). Files of at most 240 orbits; the orbit keys of every file, in theorem order,
are in `certificates/round57_thick_leankeys.tsv`.

| files | certificates | orbits |
|---|---|---|
| ThickMob28a–g, ThickPerm28 | `round51_thick_nontrivial_m27_28.json` (Round 51, m = 27, 28) | 1,581 + 64 = 1,645 |
| ThickMob30a–l, ThickPerm30 | `round52_thick_nontrivial_m29_30.json` (Round 52, m = 29, 30) | 2,810 + 70 = 2,880 |
| ThickMobO13 | `round53_thick_nontrivial_open13.json` (the 13 orbits of m = 29, 30 Round 52 left open) | 13 |
| ThickMob31a–k | `round53_thick_nontrivial_m31.json` (Round 53, m = 31) | 2,632 |
| ThickMob31T | `round54_thick_nontrivial_m31tight.json` (the 33 tight orbits of m = 31) | 33 |
| total | | **7,203** = every D_FAIL orbit of m = 27–31 |

(ThickMobO13 and ThickMob31T re-encode certificates that Rounds 53 and 54 already had in Lean in the permutation
encoding.) Each file was compiled with `lake env lean ACResearch/Round57/<File>.lean` (no `sorry`, no `native_decide`;
`#print axioms` for every theorem). Compilation ran in one queue and later in two queues in parallel, 57–1,058 s per
file depending on the load. **All 34 files compile** (return code 0, no errors), **7,203 theorems**, each with
`#print axioms` = [propext, Classical.choice, Quot.sound] (per-file list: `results/round57_thick_lean.txt`). Theorem
names: `ACResearch.Round57.ThickMob28a.o1.nontrivial` … `ACResearch.Round57.ThickMob31k.o232.nontrivial`,
`ACResearch.Round57.ThickPerm28.o1.nontrivial` … (file and index of every orbit key: `certificates/round57_thick_leankeys.tsv`).
Not done: the Rounds 48–50 certificates of the wave-free-only orbits of m ≤ 26 (19,034 orbits; about 5–6 h of
compilation at this round's rate).

## 4. The enumeration engine dm57 (computed)

`experiments/round57_thick_dm.cpp` is dm52 with two changes in `--dmenum` only (all other modes unchanged):

1. **Balanced weights.** dm52's weight recursion visits every edge-weight vector of a skeleton with total weight ≤ LMAX
   and discards at its leaf those with d_x ≠ d_X, d_y ≠ d_Y or d_z ≠ d_Z (the two holes of an α-curve must have equal
   degree) or total < LMIN. `balanced_weights()` lists exactly the surviving vectors: the four linear conditions
   (three balances and the total) are solved over a column basis found by fraction-free elimination, the weights off
   the basis are enumerated, the basis weights solved and checked (integral, ≥ 1), and the list is sorted into the
   recursion's lexicographic order before it goes through the unchanged leaf code.
2. **Trace fast path.** Before building words, the permutation of the hole points is followed once; traces with ≠ 6
   cycles, and traces with 6 cycles whose three curves have det ∉ {±1}, are rejected with the same counters as the
   original loop. Every other trace goes through the original code.

Validation (computed): m = 23, dm52 vs dm57: `dm.tsv`, `dmorb.tsv`, `dmsum.txt` **byte-identical**, 109.6 s vs 37.7 s
wall (65.7 s vs 32.7 s CPU, shared machine); m = 25, dm52 vs change 1 alone: byte-identical (149.9 s vs 120.7 s). Profile
(gprof, m = 21): trace 45 %, least rotation 20 %, skeleton canonical form 15 %.

## 5. Leads for Round 58

1. **Conjecture E (odd m) and Conjecture P′.** All 78 recognised S³ orbits with a DM diagram (m = 27–33) have odd m,
   none of the 14,717 orbits of even m (m = 28–34) has a Tietze-trivial group (§2.2), and every known DM diagram of S³
   has a cancelling relator g h^{±(k−1)} with k − 1 odd (§1.3). A proof that a DM genus-3 diagram of S³ has odd m would
   give D3 at every even m outright. First steps: (a) certify the 2,439 PRE_D_OK orbits of m = 34 and the PRE_D_OK
   orbits of m = 28, 30, 32 non-trivial (pslq), to turn "no Tietze-trivial group" into "no S³" at even m; (b) look for
   the parity mechanism in the destabilisation (|D₂| ≡ m mod 2 when k is even) and in HOT's reduction of genus-2
   diagrams of S³.
2. **Lift the merged-vertex wave (S₃(1) for k ≥ 4).** Lemma W puts every wave of D₂ at a merged vertex, and the data put
   the HOT wave of D₂′ at the merged α-vertices h^{±1} for the relator g h^{n} in all 130 S³ diagrams. A merged-vertex
   cut vertex of Γ(D₂) is a 2-cut {h, g^{−1}} of Γ(R) joined by the β_i-edge ε⁺; the next step is to show that such a
   2-cut (with r_i = g h^n) gives the reducing β-slide over β_i of mechanism M1, and that bigon removal does not move
   the wave (Lemma W covers D₂ only). Together with Conjecture P this is D3∞.
3. **Criterion H_k as the default certificate, and Conjecture P for the H_k-tight orbits.** H_k certifies every D_FAIL
   orbit with a cancelling pair at m = 31–33 and among the 848 dtested orbits of m = 34, without any group computation
   (one diagram at m = 33 would need a second wave reduction, its orbit is certified through another diagram); the remaining orbits are H_k-tight (3,115 at m = 31–33; 538 of the 632 open orbits of m = 34). Finish
   m = 34: the 23 open orbits (22 tight: `--scan3b` with all three generator pairs, relator products, low-index
   A₆ / A₇ / M₁₁ / PSL(2, 8 / 16 / 25 / 27)), the dtest of the 3,453 CAND orbits not yet tested, the 315 undecided
   PRE_D_OK orbits; move the m = 34 certificates and the m ≤ 26 certificates of Rounds 48–50 to Lean. dm57 makes m = 35 feasible in an estimated 1–2 h of
   enumeration under this round's load (m = 34: 39 min).
