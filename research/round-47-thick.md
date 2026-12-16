# Round 47 — track `thick`: genus-3 Heegaard diagrams of S³, wave descent in rank 3, stabilised walks

**No disproof is claimed.** Nothing in this report removes or establishes a counterexample to the AC conjecture.
All finite searches below are bounded; none is an obstruction.

Labels: **Lean** / **proved** / **computed** (reproduction command + independent second check) / **conjectured** /
**heuristic** / **external** / **open**. Notation: lower case = generator, upper case = inverse; a *triple* is a
balanced presentation ⟨x, y, z | r₁, r₂, r₃⟩; *m* = minimal total length in its Aut(F₃)-orbit (Whitehead-minimal);
*S³ orbit* = orbit of readings of genus-3 Heegaard diagrams of S³ (= thickenable triple of the trivial group,
Lackenby's Theorem 1.3 makes every such triple AC-trivial). Programs: `experiments/round47_thick_g3x.cpp` (C++,
"g3x"), independent Python checkers listed in §7.

## 0. Summary

1. **Q1 — no genus-3 S³ diagram is STUCK up to m = 18 (computed, exhaustive).** A forward enumeration of all genus-3
   Heegaard diagrams whose reading is Whitehead-minimal with m ≤ 18 (4,119,145 traced curve systems, 13,471 minimal
   multiwords with det ±1, **3,915 non-separable orbits**; separable readings are stabilised genus-2 ones, covered by
   R46's Theorem M) gives: 3,451 orbits descend by π-reductions (rank-2 Theorem M
   mechanism), 140 trivial-group orbits do not, and the other 324 have **certified non-trivial groups** (explicit
   permutation representations, 324/324 checked without GAP). All 140 have **AC certificates within their own
   length** (round47_thick_acpath.py, 140/140 accepted by `round24_coordinator_acverify.py`). So every genus-3 S³
   diagram reading with m ≤ 18 trivialises without length growth: no "STUCK" system exists in this range.
2. **Literature (external, read).** Ochiai, *A Heegaard-diagram of the 3-sphere*, Osaka J. Math. 22 (1985) 871–873
   (read in full): a wave-free genus-3 diagram ψ of S³ and a family H(n, m). Morikawa (Kobe 1980) was not found
   online. Ochiai's S³ presentations H, H′ (= H(3,3)), H″ and H(n, m) for 1 ≤ n, m ≤ 7 all **descend by
   π-reductions** (computed); H, H′, H″ have acverify-checked AC certificates within their own length.
3. **Q3 — the literal rank-3 analogue of Theorem M is false; a two-conjugate version holds to m = 18.**
   * First counterexample (computed + certificate): **(xY, xxZ, xyxyZZy)**, m = 12: an S³ reading at which no
     π-reduction leads to descent (at either member of its level set).
   * **Lemma W (proved, modulo R46's externals; §4.3):** in a genus-3 diagram of S³ *every* wave gives a strictly
     shorter S³ diagram whose new relator is the old one multiplied by **at most two** conjugates of the others
     (one conjugate, π-reduction or not, for 1|4 and some 2|3 splits; two for the other 2|3 split; ≤ g − 1 in genus
     g). Hence "W3: every S³ orbit has a minimal representative with a waved diagram" implies M3 below.
   * **Theorem M3 to m = 18 (computed):** every one of the 3,591 non-separable S³ orbits with m ≤ 18 reaches the basis through
     orbits of strictly decreasing minimal length, each step multiplying one relator by at most two cyclic conjugates
     of the others (π-reduction or "two-step"); none of the 324 non-trivial orbits does (consistency check). For the
     140 orbits that need two-conjugate steps, an independent Python search confirms the descent (140/140).
4. **Wave-free Whitehead-minimal diagrams exist in genus 3 (computed, independently checked).** Among all 13,100
   diagrams of all minimal representatives of the 3,591 S³ orbits, 94 (in 34 orbits) are wave-free; the smallest has
   11 intersection points: (xz, xYxx, yzzzz), dual reading (yyyx, Yz, xzzzz), which is also Whitehead-minimal
   (doubly minimal). A separate domain-based checker agrees on all 13,100 diagrams. No orbit has only wave-free
   diagrams: W3 holds for m ≤ 18, which with Lemma W gives M3 for m ≤ 18 a second time.
5. **Q2 — stabilised walks (computed, bounded).** New walk engine: states = Aut(F₃)-orbits (orbit keys over the
   Whitehead level set), products at every level-set member, canonical-form cache, optional z-mixing, exact genus-3
   test at every state. **Complete** walks: F3_R107 slack 2, 3 and **4** (1,529, 13,654 and 63,767 orbits), C4
   slack 2, 3 and **4** (2,296, 15,124 and 103,656), AK3 slack 2 and 3 (4,039 and 34,082), V20b slack 2 (28,127);
   others in §5. **No thickenable state** in
   any candidate walk; the control AK(2) reaches the basis and thickenable states at slack 2. No candidate is
   removed, not even as a stable counterexample.

## 1. Literature

* **Ochiai 1985 (external; read in full from the Osaka University repository, 3 pages).** Transcribed relators (our
  notation):
  * G = (xyyXYYY, yxxYXXX, z) — a Crowell–Fox presentation, stated (after Birman–Hilden) not to be geometric.
  * H = (xyyXYzYzYz, yxxYXZXZXZ, zxyXY), length 25 — reading of a genus-3 diagram of S³.
  * H′ = H(3,3) = (xzyyZXYZYZYZ, zyxzxzYZXXX, xzyyyZXYZYZYZYZ), length 38 — the diagram ψ; Ochiai states that ψ has
    no wave. H″ = (xyzzXYZZZ, xyxyxzXYXYXYXZ, zxyzzXYZXYXYXYX) as printed (the dual reading).
  * H(n, m) = (xz y^{n−1} Z X (YZ)ⁿ, zy (xz)^{m−1} Y Z X^m, xz yⁿ Z X (YZ)^{n+1}), said to "might be homotopy
    3-spheres other than S³" (pre-Perelman); "H′ and H″ are not simply trivial".
  * Ochiai cites Viro (1977), Ochiai (1979) and Morikawa (Math. Sem. Notes Kobe Univ. 8 (1980) 295–298) for earlier
    wave-free examples. Morikawa's paper and Ochiai's 1979 notes were **not found** (two web searches); not read.
* So wave-free genus-3 diagrams of S³ were known in 1985; what is new here is the exhaustive picture at
  Whitehead-minimal readings (§2–§4) and the size of the smallest minimal one (§4.4).

## 2. Exhaustive enumeration of genus-3 diagrams with minimal reading (computed)

### 2.1 Method (`g3x --enum 18 OUT --fast --monotl 4`)

* **Why it is exhaustive.** Let (F; α, β) be a genus-3 diagram of S³ whose reading R is Whitehead-minimal and
  *non-separable* (connected Whitehead graph; the separable case is treated in §4.1: it consists of stabilised
  genus-2 readings). The α-side Whitehead graph of R is the graph of β-arcs in the six-holed sphere F∖α. It has no
  cut vertex (Lemma 4′, §4.1) and no loop (R cyclically reduced). Its support is therefore a loopless 2-connected
  plane multigraph on the 6 holes. Conversely every admissible planar
  embedding of R arises from such a support ("skeleton", ≤ 12 edges since it is simple and planar), positive band
  weights and three twists (Zieschang / Quintanilha Thm 2.31 and Prop. 2.14; external, as in R46).
* **Enumeration.** All 2-connected plane skeleta on 6 labelled holes with 5–12 edges (generated from Prüfer trees by
  adding edges inside faces, canonical codes over the 48 hole relabellings × mirror; 1,261 up to symmetry); all
  balanced weight vectors with total β-length ≤ 18; all twists; trace the arcs; keep exactly three curves, det of
  the exponent matrix ±1, reading Whitehead-minimal; then orbit keys (minimum over the Whitehead level set and the
  48 signed permutations) and union-find of level moves.
* **Per orbit:** exact genus-3 thickenability test (R46 `thick_test`, with a precomputed table of 2-connected
  skeleta for speed: `--fast`), π-reduction descent (`descend_rec`: depth-first over strictly length-decreasing
  π-reductions at every level-set member), and a best-first monotone search (cap = m) for the rest.

### 2.2 Validation (computed; second checks)

* **Brute-force census** over *all* cyclic word triples (`g3x --census L0`), independent of the skeleton
  enumeration, with the original R46 exact test: L0 = 10 gives the same 14 orbits; L0 = 12 (2,639,593 det ±1
  triples, 12,212 minimal multiwords tested, 265 thickenable) gives the same **67 orbits** as the enumeration at
  m ≤ 12. Fast and slow tests agree on all of them.
* **Closure.** Every Whitehead level move from an enumerated minimal multiword lands on an enumerated one (0 moves
  leave the set at every L ≤ 18): each orbit's whole level set was found.
* Every enumerated orbit is thickenable by the R46 test (as it must be: it was built from a diagram).

### 2.3 Results (computed; `results/round47_thick_enum_L18_orbits.tsv`, `..._summary.json`)

| m | orbits | descend by π-reduction | trivial group, no π-descent | certified non-trivial group |
|---|---|---|---|---|
| 8 | 2 | 2 | 0 | 0 |
| 9 | 3 | 3 | 0 | 0 |
| 10 | 9 | 9 | 0 | 0 |
| 11 | 16 | 16 | 0 | 0 |
| 12 | 37 | 36 | 1 | 0 |
| 13 | 75 | 69 | 2 | 4 |
| 14 | 169 | 152 | 8 | 9 |
| 15 | 335 | 300 | 11 | 24 |
| 16 | 563 | 516 | 22 | 25 |
| 17 | 1,085 | 948 | 35 | 102 |
| 18 | 1,621 | 1,400 | 61 | 160 |
| **total** | **3,915** | **3,451** | **140** | **324** |

(No non-separable minimal genus-3 reading with det ±1 has m < 8.) 3,451 + 140 = 3,591 S³ orbits
(`results/round47_thick_s3_orbits_L18.txt`), 140 listed in `results/round47_thick_s3_stuck_orbits_L18.txt`.

### 2.4 Non-trivial groups (computed; `certificates/round47_thick_nontrivial_L18.json`)

* `experiments/round47_thick_gap3.py` (GAP): `LowIndexSubgroupsFpGroup(G, 6)` and `FactorCosetAction`, else
  `GQuotients` onto GAP's own permutation groups A5, PSL(2,7), A6, PSL(2,8), PSL(2,11), PSL(2,13), A7, PSL(2,q)
  (q ≤ 49), PSL(3,3), PSU(3,3), M11, A8. Only the permutation images matter.
* 324 certificates: 158 by a subgroup of index 6 (120) or 5 (38), 166 by a quotient (PSL(2,7) 78, PSL(2,11) 47,
  PSL(2,13) 19, A7 15, PSL(2,8) 3, PSL(2,16) 2, PSL(2,19) 1, PSL(2,25) 1 — GAP's permutation groups `PSL(2,q)` on
  the projective line, not `Image(IsomorphismPermGroup(SL(2,q)))`).
* **Second check:** `experiments/round47_thick_permcheck.py` (no GAP) parses the cycles, evaluates every relator
  (right action) and checks the image is non-trivial: **324/324 OK**.
* The 3 trivial-group orbits left without a certificate at the GAP stage were resolved by best-first monotone search
  (they are among the 140).
* These 324 orbits are genus-3 diagrams of homology spheres with non-trivial π₁ — irrelevant to AC.

## 3. Q1: no STUCK S³ diagram up to m = 18; Ochiai's examples

* **AC certificates for the 140 (computed; `certificates/round47_thick_ac_stuck140.json`).**
  `experiments/round47_thick_acpath.py` (Python, independent of g3x) runs a best-first search: relators T kept in the
  original basis, an automorphism φ (product of Nielsen transvections) tracked with its inverse, products realised
  as conj/mul/conj AC moves, cap = m on the cyclic length of φ(T). At the end the tracked transvections are undone
  by Nielsen moves, so the final tuple is literally three letters. **140/140 found, 140/140 accepted by
  `round24_coordinator_acverify.py`** (up to 23 moves; free length in the original basis peaks at 87 because the
  Aut-frame is transported; the length in the moving frame never exceeds m).
  * *Fix made this round:* without the final Nielsen moves 22 certificates ended at genuine bases such as
    (xY, xxZ, yZ) that acverify's Nielsen reduction (strict length decrease only) cannot recognise.
* **Consequence (computed):** every S³ reading of genus 3 with m ≤ 18 is AC-trivial through presentations whose
  minimal length never exceeds m. Lackenby's theorem is not needed for any of them; there is no genus-3 analogue of
  "AC-trivial only via length growth" in this range.
* **Ochiai (computed; `results/round47_thick_ochiai.txt`):**
  * H: 25 → m = 11, key (x, xyxYY, xzxZZ), descends in 2 π-steps. H′ = H(3,3): 38 → m = 18, key
    (xxYXY, yzyZZ, xxxYXYXY), descends in 3 steps. H″ (as printed): m = 16, descends, but *not* a diagram reading
    by the exact test (NO_TWIST), whereas the dual of H′ computed by g3x (YYYXZyyxz, zxzxzYZXZXZXZy,
    ZXZXZXZyXZyyxzY), dual m = 16, *is* geometric: presumably a misprint or transcription slip in H″ (open, minor).
  * The diagrams of H and H′ found by g3x are wave-free on both sides (as Ochiai says for ψ), but their readings are
    not Whitehead-minimal; at the minimal representatives every diagram has a wave (4 of 4 for H, 2 of 2 for H′;
    `results/round47_thick_wavefree_L18.txt`).
  * H(n, m), 1 ≤ n, m ≤ 7: all thickenable, all descend by π-reductions (n + m − 3 steps for n, m ≥ 2, up to 11).
  * AC certificates for H, H′, H″ within their start length: acverify OK (`certificates/round47_thick_ac_ochiai.json`).
  * G (not geometric): m = 15, no π-descent, closed monotone component without the basis (no AC claim either way).

## 4. Q3: the rank-3 analogue of Theorem M

### 4.1 What carries over from genus 2 (proved)

R46 §1.3 (Lemmas 1–5, Theorem M) used genus 2 only through HOT's wave theorem and the four-holed sphere.

* **Lemma 1′, 3′ (proved).** Normality (no two-edge domains) and the bigon principle: R46's proofs do not use the
  genus.
* **Lemma 2′ (proved).** At a minimal representative of a trivial-group triple the components of the Whitehead graph
  are unions of pairs {g⁺, g⁻} (R46's argument). If there are ≥ 2 components, every relator lies in ⟨x, y⟩ or in
  ⟨z⟩ (after renaming), det ±1 forces a relator z^{±1}, and the triple is a stabilised two-generator presentation
  (r₁, r₂, z) (or the basis). Its S³ readings are stabilised genus-2 readings, which descend by R46's Theorem M
  (proved modulo R46's externals). So only non-separable readings need genus-3 work.
* **Lemma 4′ (proved).** At a Whitehead-minimal reading, no distinguished domain has its distinguished edges on α.
  R46's proof (cut vertex ⇒ the Whitehead automorphism (Z ∪ {x⁺}, x⁺) shortens) is verbatim for six holes.
* What fails is HOT's theorem: genus-3 diagrams of S³ without waves exist (Ochiai; §4.4 at minimal readings).

### 4.2 The literal analogue fails (computed + certificate)

*Literal rank-3 Theorem M:* "at every minimal representative of an S³ orbit some π-reduction (r_j = cyc(ρw), ρ a
rotation of r_k^{±1}) leads, by induction, to the basis".

* **Counterexample: (xY, xxZ, xyxyZZy), m = 12** (the only one at m = 12). Trivial group, thickenable; level set of 2
  members; no π-reduction sequence descends (`g3x --orbit`: `wave STUCK`; also with π-reductions allowing a
  conjugator, `--genpi`, which adds nothing since cyc(sρs⁻¹v) contains ρ). Monotone AC-trivial within length 12:
  certificate `s1` in `certificates/round47_thick_ac_stuck140.json` (acverify OK).
* Both of its diagrams have a β-wave (e.g. dual reading (yxyzz, Xzzz, YZZ), dual m = 3: a cut vertex of the dual
  graph) whose split is 2|3 (§4.3). The descent found by computation multiplies xyxyZZy by conjugates of *both*
  other relators, xyxyZZy · Yx · XzX = yxyZ — the two-conjugate case of Lemma W.
* In total 140 S³ orbits (1, 2, 8, 11, 22, 35, 61 at m = 12…18) are counterexamples to the literal statement.

### 4.3 Waves in genus 3: every wave shortens, by at most two conjugates (proved)

Setting: a genus-3 diagram (F; α, β) of S³ with cyclically reduced reading R = (r_j, r_k, r_l). A β-wave τ lies in a
domain U, with ends P ∈ E₁, Q ∈ E₂ on distinct distinguished edges of c_j (U on the same side along both);
c_j = a₁a₂, u, v the words read along a₁, a₂, r_j = cyc(uv); both a₁ and a₂ contain α-points (E₁ ≠ E₂), so
|u|, |v| < |r_j|. Cut F along β: S′ is a sphere with holes J±, K±, L±; τ runs from J⁺ to J⁺; N(J⁺ ∪ τ) is a pair of
pants with boundary J⁺, c′ ≃ a₁ ∪ τ (reads u, since τ misses α) and c″ ≃ a₂ ∪ τ (reads v); X′, X″ are the
complementary pieces, with n′, n″ holes, n′ + n″ = 5. By R46 Lemma 5 step 1 (bigon principle) n′, n″ ≥ 1.

* **Lemma R (replacement; proved).** For a simple closed curve c ⊂ S′, (c, c_k, c_l) is a complete disc system of
  H_β iff c separates J⁺ from J⁻ in S′. *Proof:* S′ lies on the boundary sphere of the ball B = H_β cut along the
  β-discs, so c bounds a disc in B, disjoint from the other β-discs. F ∖ (c ∪ c_k ∪ c_l) is S′ cut along c with J⁺
  glued to J⁻; the two sides of c are joined iff J⁺ and J⁻ lie on different sides. Three disjoint discs with
  connected complement in a genus-3 handlebody cut it into a ball. ∎
* **Lemma A (algebra; proved).** If c ⊂ S′ separates the holes into G | G′, then the reading of c is, as an element
  of F₃ = π₁H_α and up to conjugacy, a product of one conjugate of r_h^{±1} for each hole h ∈ G (J± ↦ r_j^{±1}, etc.);
  the same holds with G′. *Proof:* c is freely homotopic in S′ to such a product of the hole boundaries; reading is
  the map π₁F → π₁H_α, which sends the boundary of hole J± to a conjugate of r_j^{±1}. ∎
* **Lemma W (every wave shortens; proved, modulo R46's externals).** J⁻ lies in exactly one of X′, X″; say X′
  (otherwise exchange a₁, a₂). Then c′ replaces c_j (Lemma R): (F; α, (c′, c_k, c_l)) is a Heegaard diagram of S³
  with reading (cyc u, r_k, r_l), of total length ≤ m − |v| < m. By Lemma A applied to the side X′ (holes J⁻ and
  n′ − 1 others) or to the side {J⁺} ∪ X″, cyc u is obtained from r_j by conjugating/inverting it and multiplying by
  **min(n′ − 1, n″) ≤ 2** conjugates of r_k^{±1}, r_l^{±1}. Cases:
  * n′ = 1 is impossible: c′ would be isotopic to c_j, so cyc u = r_j^{±1}, but |u| < |r_j| (R46 Lemma 5 step 2).
  * (n′, n″) = (4, 1): one conjugate; X″ is an annulus to a hole h of c_k or c_l, and R46 Lemma 5 step 3 (verbatim)
    shows v = sρs⁻¹ with ρ a rotation of r_k^{±1}: this is a **π-reduction** (Lemma 5′ — the only kind in genus 2).
  * (n′, n″) = (2, 3): one conjugate (X′ = {J⁻, h}), in general with partial cancellation, not a π-reduction.
  * (n′, n″) = (3, 2): **two** conjugates — the case missing from genus 2.
  * The new triple is again a thickenable S³ reading after cyclic reduction (R46's reducedness lemma (iv)). ∎
* **Corollary (proved, modulo R46's externals).** Let W3 be the statement "every S³ orbit of genus 3 other than the
  basis has a Whitehead-minimal representative with an embedding (diagram) that has a wave". W3 implies M3: every
  S³ orbit reaches the basis through S³ orbits of strictly decreasing m, by AC steps each multiplying one relator by
  at most two conjugates of the others, followed by Whitehead moves. (Induction on m; at a minimal representative a
  wave is a β-wave by Lemma 4′, and Lemma W applies; separable readings: Lemma 2′.)
* *Genus g (proved by the same argument):* a wave gives a step with min(n′ − 1, 2g − 1 − n′) ≤ g − 1 conjugates.
  For g = 2 this is R46's Theorem M (with HOT's theorem as W2).
* *Remark.* Lemma W does not need the reading to be minimal; minimality only excludes α-waves (Lemma 4′), which
  correspond to Whitehead reductions.

### 4.4 Theorem M3 to m = 18, and the wave statistics (computed)

* **Two-step descent (`g3x --orbit --fast --twostep`; `results/round47_thick_twostep.txt`).** With steps "π-reduction
  or r_i ← cyc(rot(cyc(rot(r_i)·rot(r_j)^{±1}))·rot(r_l)^{±1}) of strictly smaller length" at every level-set member,
  **all 140 orbits descend** (2–6 steps: 19, 31, 52, 26, 12 orbits). With the 3,451 π-descending orbits: **every
  non-separable S³ orbit with m ≤ 18 descends** (separable ones: Lemma 2′). Example: in (xY, xxZ, xyxyZZy), xyxyZZy · Yx = xyxyZZx, then · XzX gives yxyZ:
  (xY, xxZ, yxyZ), length 9.
  * Consistency check: **0 of the 324** certified non-trivial orbits descend under the same moves (a descent would
    prove the group trivial).
  * **Second check (independent code): `experiments/round47_thick_m3check.py`** (Python, no shared code): best-first
    over triples with moves W = Whitehead automorphism not increasing the total length, P/Q = one/two cyclic
    conjugates of other relators multiplied into one relator with strict decrease. **140/140 descend** (1–5 AC steps,
    every path uses a two-conjugate step Q; 42 s; `results/round47_thick_m3check.txt`). On a sample of the certified
    non-trivial orbits (17 finished, search spaces exhausted) it finds no descent, as it must not.
  * The acverify-checked certificates of §3 prove AC-triviality of the same 140 orbits by a third route.
* **Wave-free diagrams at minimal readings (`g3x --wavefree --fast --wavelist`).** All 13,100 admissible embeddings of
  all members of the level sets of the 3,591 S³ orbits (each traced, its dual reading computed): **94 wave-free
  diagrams in 34 orbits; no orbit has only wave-free diagrams, i.e. W3 holds for m ≤ 18** (computed). With Lemma W
  and Lemma 2′ this gives a *second, proof-based* derivation of M3 for m ≤ 18 (the induction only visits S³ orbits
  of smaller m, all covered). Smallest wave-free diagram (m = 11; its orbit descends by π-reductions from another
  representative):
  * reading (xz, xYxx, yzzzz), witness `pairs=0:2.1:1.4:1.6:1.7:1.11:1.12:1.14:3 rot=2,4,0|6,8,1|3,10|7,12|9,13,14|5,11,15
    t=2,0,0`; dual reading (yyyx, Yz, xzzzz), also Whitehead-minimal (m = 11) and geometric;
  * 11 β-arcs, 7 domains (3 of them rectangles), no distinguished domain on either side.
* **Second check (independent code): `experiments/round47_thick_wavecheck.py`.** From the witness alone it rebuilds
  the arcs, traces the curves (and checks they read the triple), computes the domains as faces (F = E − V + 2) and
  tests HOT's definition directly (two corners on one hole; two arcs of one β-curve traversed in the same direction).
  **Agreement on all 13,100 diagrams** (13,006 with a wave, 94 wave-free).
* **Wave types (`experiments/round47_thick_wavetype.py`; a graph-theoretic proxy).** In the dual Whitehead graph G
  (vertices = sides of the β-curves) a wave is a loop or a cut vertex. Every one of the 3,451 π-descending orbits
  has, at some minimal representative, a cut vertex v with a one-vertex component u of G − v (u not the other side
  of v's curve). Of the 140 others: 62 have only cut vertices whose components all have ≥ 2 vertices, 56 have waves
  only as loops of G (α-arcs that are waves), and 22 have a one-vertex component. A π-reduction from any of these
  must land in another of the 140 (a π-reduction into a descending or separable orbit would make it descend), e.g.
  (xYY, yyZ, xxZZZZyyy), m = 15 → (xYY, yyZ, xxZZZy), in the orbit of (xY, xxZ, xyxyZZy). So, read through this
  proxy, the π-stuck orbits are those whose waves are 2|3 splits in the sense of Lemma W.
  * *Caveat (computed):* a one-vertex component is necessary, not sufficient, for a 4|1 wave (the u–v edges must be
    consecutive around v). In 30,963 of 32,589 such occurrences r_k contains a rotation of r_j^{±1}; the other 1,626
    are presumably non-consecutive bundles — not checked (the dual readings do not record rotations).

### 4.5 Conjectures (conjectured; evidence: all of m ≤ 18)

* **W3.** Every S³ orbit of genus 3 other than the basis has a minimal representative with a diagram that has a wave
  (computed for m ≤ 18; Ochiai's ψ shows that a *given* diagram may be wave-free).
* **M3** (follows from W3 by Lemma W). Every S³ orbit of genus 3 descends, through strictly decreasing minimal
  length, by steps that multiply one relator by at most two conjugates of the others. M3 implies that genus-3 S³
  readings never need length growth, so Lackenby's theorem gives nothing beyond monotone search in genus 3.
* **W_g / M_g** for genus g, with ≤ g − 1 conjugates (Lemma W holds in every genus). In genus 4 Ochiai's wave-free
  diagram is a test case; R46 §3.5 found its dual presentation monotonically trivial.

## 5. Q2: stabilised walks (computed; `results/round47_thick_stab_walks.txt`)

* **Engine (`g3x --walk "r1,r2" SLACK --fast`).** State = Aut(F₃)-orbit of a Whitehead-minimal triple (orbit key over
  the level set; a 4M-entry cache maps full keys of minimised triples to orbit keys). Expansion: at every level-set
  member (≤ 256), all products r_i ← cyc(rot(r_i)·rot(r_j)^{±1}) (i ≠ j), minimised; kept if m ≤ cap = |start| +
  slack; with `--zmix K` also at φ(R) for every Whitehead automorphism φ raising the length by 1..K. Breadth-first,
  checkpointed. Every state gets the exact genus-3 test; a thickenable state would be printed with its parent chain.
* **"Complete"** means: the whole component of the start in this state graph under the cap was explored, with no
  level-set overflow unless stated. It is not the full AC graph (no moves through states above the cap; Aut moves on
  z only via the orbit keys and z-mixing; products only between whole cyclic rotations of two relators).

| name | start pair (+ z) | slack | cap | states | complete | thickenable states |
|---|---|---|---|---|---|---|
| AK2 (control) | xxYYY, xyxYXY | 2 | 14 | 4,713 (60 s) | no | **2 (+ basis reached)** |
| F3_R107 | xxxxyXy, xyyyyxYYY | 2 | 19 | 1,529 | **yes** | 0 |
| F3_R107 | 〃 | 3 | 20 | 13,654 | **yes** | 0 |
| C4 | xxxxyXy, xyyyxYY | 2 | 17 | 2,296 | **yes** | 0 |
| C4 | 〃 | 3 | 18 | 15,124 | **yes** | 0 |
| AK3 | xxxYYYY, xyxYXY | 2 | 16 | 4,039 | **yes** | 0 |
| U18a | xxxyXXy, xyyyyyyxYYY | 2 | 21 | 29,834 (16,938 expanded) | no (120 s) | 0 |
| V20a | xxxxYXXXY, xyyyxYYYYYY | 2 | 23 | 24,979 (23,502 expanded) | no (120 s) | 0 |
| V20b | xxxxYXY, xyyyyyxYYYYYY | 2 | 23 | 28,127 | **yes** | 0 |
| V20c | xxxYXXY, xyyyyxYYYYYYY | 2 | 23 | 43,540 (19,423 expanded) | no (120 s) | 0 |
| V22 | xxxxYXY, xyyyyyyxYYYYYYY | 2 | 25 | 56,315 (20,810 expanded) | no (120 s) | 0 |
| E4_E562 | xxxxyXXXy, xyXYYYXYYYXyxyyy | 2 | 28 | 34,563 (15,654 expanded) | no (120 s) | 0 |
| F3_R107, z-mixing 1 | xxxxyXy, xyyyyxYYY | 2 | 19 | 1,529 | **yes** | 0 |
| C4, z-mixing 1 | xxxxyXy, xyyyxYY | 2 | 17 | 2,296 | **yes** | 0 |
| **F3_R107** | xxxxyXy, xyyyyxYYY | **4** | 21 | **63,767** | **yes** (286 s) | 0 |
| **C4** | xxxxyXy, xyyyxYY | **4** | 19 | **103,656** | **yes**¹ (450 s + 308 s resumed) | 0 |
| **AK3** | xxxYYYY, xyxYXY | **3** | 17 | **34,082** | **yes** (348 s) | 0 |

* ¹ One level-set overflow occurred in the first part of the C4 slack-4 walk (a level set larger than the expansion
  cap 256 or the key cap 4000); that state's expansion or key may be partial, so "complete" is up to this one state.
* z-mixing (products also at every φ(R), φ a Whitehead automorphism raising the length by 1) adds no state to the
  complete slack-2 walks of F3_R107 and C4.
* Round 46's walks (different state notion: greedy minimal representatives, no level sets) had 1,393 states for
  F3_R107 slack 2 and only partial walks otherwise; the numbers are not comparable one-to-one.
* Every non-thickenable verdict is DISKBUSTING (no admissible planar embedding) except a few SEPARABLE states (z
  split off). No INCOMPLETE verdict.
* **No candidate has a thickenable state** in any explored walk; F3_R107 and C4 (slack ≤ 4), AK3 (slack ≤ 3) and
  V20b (slack 2) have complete walks without one. So none of them is removed, not even as a stable counterexample. This is a bound,
  not an obstruction.

## 6. Assessment and leads for Round 48

* *Assessment (heuristic).* In genus 3, as in genus 2, S³ readings up to m = 18 trivialise without length growth, now
  by a proved geometric mechanism (Lemma W) plus computation (W3). Lackenby's theorem therefore cannot certify any
  candidate through a genus-3 diagram that monotone search would miss in this range, and the explored stabilised
  walks of the candidates contain no thickenable triple.
* **Lead 1 — prove W3 (hence M3) or find its first failure.** Extend the enumeration to m = 20–22 (the run time
  roughly triples per +2) and test whether every orbit has a waved diagram at some minimal representative, recording
  the rotation at v (not done here) so that wave types are read off the embedding rather than the dual graph.
* **Lead 2 — genus 4 (W4).** Lemma W gives ≤ 3-conjugate steps from any wave in genus 4. The open question is W4:
  an exhaustive genus-4 enumeration at small m (8 holes; Ochiai's wave-free diagram as a test case) would show
  whether some S³ orbit has only wave-free diagrams at all its minimal representatives — the only place where a
  thickenable presentation could need length growth.
* **Lead 3 — stabilised walks beyond slack 4.** The engine completes slack 4 for F3_R107 (64k orbits, 5 min) and C4
  (104k orbits, 13 min); the state count grows about ×5–7 per unit of slack, so slack 5–6 needs a memory-lean state
  store (orbit keys as integers), parallel expansion, z-mixing and explicit Aut-moves on z. A thickenable state would give a replayable stable certificate (parent chain + acpath replay with
  `"stable": true`).

## 7. Reproduction and files

All commands are collected in `experiments/round47_thick_runs.sh OUTDIR` (build, self-test, enumeration, census,
GAP + permcheck, acpath + acverify, descent variants, wave checks, Ochiai, walks). Key ones:

```
g++ -O2 -std=c++17 -o r47g3x experiments/round47_thick_g3x.cpp
./r47g3x --selftest
nice -n 10 bash -c 'ulimit -v 3000000; ./r47g3x --enum 18 OUT/L18 --fast --monotl 4'          # ~14 min
./r47g3x --census 12 OUT/census12.txt                                                         # brute force
python3 -I -B experiments/round47_thick_permcheck.py certificates/round47_thick_nontrivial_L18.json
python3 -I -B experiments/round47_thick_acpath.py STUCK.txt OUT.json 0 200000 --verify experiments/round24_coordinator_acverify.py
./r47g3x --orbit --fast --twostep --maxstates 10 --timelimit 1 < results/round47_thick_s3_stuck_orbits_L18.txt
./r47g3x --wavefree --fast --wavelist OUT/emb.tsv < results/round47_thick_s3_orbits_L18.txt
cut -f1,2 OUT/emb.tsv | python3 -I -B experiments/round47_thick_wavecheck.py
python3 -I -B experiments/round47_thick_m3check.py results/round47_thick_s3_stuck_orbits_L18.txt 20000
./r47g3x --walk xxxxyXy,xyyyyxYYY 3 --fast --timelimit 450 --out OUT/F3_s3.pos --ckpt OUT/F3_s3.ckpt
```

Files written by this track:
* `experiments/round47_thick_g3x.cpp` — enumeration, census, exact test (fast table), orbit keys, descent
  (`--genpi`, `--twostep`), wave-free search, dual readings, stabilised walks.
* `experiments/round47_thick_acpath.py` — rank-3 AC search with acverify certificates (independent of g3x).
* `experiments/round47_thick_gap3.py`, `experiments/round47_thick_permcheck.py` — non-triviality certificates and
  their GAP-free check.
* `experiments/round47_thick_wavecheck.py` — independent domain-based wave checker; `experiments/round47_thick_wavetype.py`
  — wave-type statistics; `experiments/round47_thick_m3check.py` — independent two-conjugate descent check;
  `experiments/round47_thick_runs.sh` — reproduction.
* `results/round47_thick_enum_L{10,12,14,16,18}_summary.json`, `results/round47_thick_enum_L18_orbits.tsv`,
  `results/round47_thick_census{10,12}_orbits.txt`, `results/round47_thick_s3_orbits_L18.txt`,
  `results/round47_thick_s3_stuck_orbits_L18.txt`, `results/round47_thick_wavefree_L18.txt`,
  `results/round47_thick_embeddings_L18.tsv.gz` (all 13,100 diagrams: triple, witness, verdict, dual),
  `results/round47_thick_wavecheck.txt`, `results/round47_thick_twostep.txt`, `results/round47_thick_m3check.txt`,
  `results/round47_thick_ochiai.txt`,
  `results/round47_thick_stab_walks.txt`.
* `certificates/round47_thick_nontrivial_L18.json` (324 permutation certificates),
  `certificates/round47_thick_ac_stuck140.json` (140 AC certificates), `certificates/round47_thick_ac_ochiai.json`.
* No Lean file this round.
