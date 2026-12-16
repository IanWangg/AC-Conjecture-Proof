# Round 48 — track `thick`: W3 is false at m = 22 (but M3 survives there), W3 holds for m ≤ 21, genus 4 to m = 13

**No disproof is claimed.** Nothing in this report removes a candidate. The main new fact is negative for Round 47's
proof strategy: the wave conjecture **W3 fails** (computed, with a checked AC certificate; S³ by Perelman): the orbit

> **O\* = [(xYYZY, xZZyZZy, xYzzXZXyzy)]**, minimal length m = 22,

is a genus-3 orbit of S³ whose only Whitehead-minimal representative has only **wave-free** diagrams. O\* still
descends (one AC product, 22 → 19, into a π-descending orbit), so the descent statement **M3** survives at O\*, but
it can no longer be derived from W3 by Lemma W. Everything else of Round 47's picture is confirmed and extended to
m = 22.

Labels: **Lean** (theorem name), **proved**, **computed** (reproduction command + independent second check),
**conjectured**, **heuristic**, **external** (citation), **open**. Reproduction commands: §9 and
`experiments/round48_thick_runs.sh`.

## 0. Results at a glance

| # | statement | label |
|---|---|---|
| 1 | Exhaustive enumeration of genus-3 diagrams with Whitehead-minimal, non-separable, det ±1 reading extended from m ≤ 18 to **m ≤ 22**: 31,261 Aut(F₃)-orbits, 37,227,730 traced embeddings, 0 level moves leaving the set; identical to Round 47 at m ≤ 18; an independent second program gives the identical table at m ≤ 22 | computed (2 programs) |
| 2 | Waves read off every embedding (β-cut sphere built from the rotation system; HOT's definition; Lemma-W type n′ from the side of the other copy): 0 anomalies, agreement with Round 47's independent `wavecheck.py` on all 13,100 R47 diagrams, every recorded wave move (6,149 at m ≤ 18, 48,015 at m ≤ 22) re-checked | computed |
| 3 | **W3 holds for m ≤ 21**: the 1,816 orbits with m ≤ 21 all of whose diagrams are wave-free all have verified non-trivial finite permutation images (not S³) | computed |
| 4 | **W3 fails at m = 22**: O\* (above) is S³ (AC-trivial, checked certificate; trivial group ⇒ S³) and all its minimal-level diagrams are wave-free (three independent wave tests); it is the only such orbit with m ≤ 22 | computed + external (Perelman) |
| 5 | M3 holds at O\*: r₃ ← r₃·r₁′ (r₁′ a cyclic conjugate of r₁, 4 of its 5 letters cancel) gives a π-descending S³ orbit of m = 19; O\* is monotonically AC-trivial (19 moves, peak 22, `acverify`) | computed |
| 6 | Of the 1,137 wave-free-only orbits at m = 22, 1,136 have verified non-trivial images (the last one only in PSL(2,239)); **O\* is the only wave-free-only S³ orbit with m ≤ 22** | computed |
| 7 | Classification of all 31,261 orbits by wave descent + certificates: **26,975 S³, 4,286 not S³, 0 unknown**, 0 inconsistencies (m ≤ 18 = R47's split); M3 holds for m ≤ 22 | computed |
| 7′ | m = 23 (partial): 20,894 orbits, 2,305 wave-free-only; 2,293 certified non-trivial; 12 open, no AC-trivialisation found for them (§4.6) | computed / open |
| 8 | Genus 4 exhaustive to **m = 13** (182 orbits): all π-descend, every orbit has a π-type wave, no orbit is wave-free-only. Ochiai's wave-free genus-4 diagram reads at length 15; its orbit (m = 11, 16 minimal multiwords) has only waved diagrams at the minimal level | computed |
| 9 | Lemma-W arithmetic in genus g (≤ g − 1 conjugates), the type tables for g = 3, 4, and the logic "W_g ⇒ M_g" / classification by descent | **Lean** (`Round48/ThickW.lean`) |
| 9′ | The 19-move AC trivialisation of O\*'s reading R\* (kernel-checked computation: R\* reaches the free basis (Y, Z, X) by elementary AC moves) | **Lean** (`ThickAC.ostar_ac`) |
| 10 | Q3 (deeper stabilised walks): one partial segment (F3_R107, slack 5, cap 22: 147,810 states, 44,332 exact-tested, 0 thickenable, none in the L22 geometric table); the rest **not done** | computed (partial) |

## 1. Questions and answers

1. *W3 beyond m = 18.* Extended to m = 22 (§2–§4). W3 is true for m ≤ 21 and **false at m = 22** (O\*). Since W3
   was Round 47's only route from geometry to M3, the route "every S³ orbit has a wave at a minimal representative"
   is closed; M3 itself is still open in general (computed for m ≤ 22), and it holds at O\* for an algebraic reason
   (a one-conjugate product with partial cancellation — not a wave; heuristically a band move whose band crosses α).
2. *Genus 4.* Exhaustive to m = 13 (§5): nothing wave-free-only, everything π-descends. Ochiai's example is not at a
   minimal reading; its minimal orbit has waves.
3. *Deeper stabilised walks.* Only one partial segment (§7); no thickenable state; the other walks were not run.

## 2. Methods

### 2.1 Enumeration (computed; `round48_thick_g3w --enum LMAX OUT`)

`experiments/round48_thick_g3w.cpp` is a copy of Round 47's `round47_thick_g3x.cpp` (whose enumeration is described
and justified in `research/round-47-thick.md` §2.1: 2-connected plane skeleta on the six holes of the α-cut sphere,
band weights, twists, tracing, Whitehead minimality by the cut formula, det ±1, orbit keys over the Whitehead level
set and the 48 signed permutations, union-find of level moves) with one addition: **every traced embedding is given
to `analyze_embedding()`** (§2.2), and per orbit the program records the number of embeddings, of wave-free ones,
the set of wave types, π-descent, and one diagram (triple + witness in the format of R46's exact test).
Completeness at minimal readings is Round 47's argument (Lemma 4′: a minimal non-separable reading has a
2-connected loopless Whitehead graph; Zieschang/Quintanilha: every planar embedding arises from a skeleton, weights
and twists; external there).

### 2.2 Waves from the embedding (computed; `analyze_embedding`)

The β-cut sphere S′ is built explicitly: its holes are the sides (j, s) of the three β-curves, its edges are the
α-segments between consecutive crossings of a β-curve, and the rotation at a hole is the order of the crossings
along c_j (increasing on one side, decreasing on the other; the side of an α-segment at a crossing is determined by
the direction in which the α-curve crosses). Faces of this plane map are the domains (Euler characteristic checked
for every embedding: V − E + F = 2). A **wave** (Homma–Ochiai–Takahashi) is a face with two corners at the same hole
J; its **Lemma-W type** n′ is the number of holes (other than J) on the side of the wave arc that contains the
other copy J̄, n′ + n″ = 5 (genus 3). Types: n′ = 4 → (4,1) (π-reduction, one conjugate), n′ = 2 → (2,3) (one
conjugate), n′ = 3 → (3,2) (two conjugates) (R47 Lemma W). For every wave the program also performs the move
(the curve a₁ ∪ τ on the side of J̄, R47 Lemma R) and records old > new reading (`OUT.wave_samples.tsv`).

Lemma R (R47 §4.3, proved there) uses only that H_β is a handlebody: the moved system is again a complete disc
system of H_β, so **a wave move gives a diagram of the same closed 3-manifold**, whatever the manifold. That the new
diagram is strictly shorter is Lemma W (R47; its proof rests on R46 lemmas stated there for S³ diagrams), and it is
in any case **checked for every recorded move** (§3), together with det ±1 and geometricity; the number of conjugates
(≤ 2) is R47's Lemma A (proved, valid for any diagram).

### 2.3 Classification by wave descent (computed; `g3w --classify`)

Orbits are processed by increasing m. **S³** if π-descending (R46/R47 π-reductions down to the basis: trivial group,
hence S³ by the Poincaré conjecture — external, Perelman), or if some wave move lands in an S³ orbit / on the basis /
on a separable triple that π-descends, or if the key has a checked AC-trivialisation. **non-S³** if some wave move
lands in a non-S³ orbit, or on a separable triple without π-descent (its genus-2 part is not S³ by R46 Theorem M),
or if the presentation has a checked non-triviality certificate. Every recorded wave of the orbit is followed;
conflicting verdicts are counted (there are none). The logic (strong induction on m) is `class_of_descent` in Lean.

### 2.4 Non-triviality certificates (computed; checked by `round48_thick_permcheck.py`)

Three independent searches produce explicit permutation images of the generators; a certificate is accepted only
by `experiments/round48_thick_permcheck.py` (GAP-free, written for this purpose: parses the permutations, checks that
every relator acts trivially on every point and that some generator moves a point):

* `round48_thick_lowidx.cpp` — from-scratch low-index coset-table search (transitive actions of degree ≤ 12);
* `round48_thick_pslq.cpp` — homomorphisms into PSL(2,p), p prime: eliminate a generator that occurs once in a
  relator, then either all (companion matrix of trace t, b ∈ SL(2,p)) or (option `--trace`) one pair per trace triple
  (tr a, tr b, tr ab) (complete for absolutely irreducible images, which every non-trivial image of a perfect group
  is); the certificate is the action of the image on the projective line P¹(F_p) (degree p + 1; the image is the
  subgroup of PSL(2,p) generated by the images, not necessarily all of PSL(2,p));
* `round48_thick_gaprest.py` — GAP, one process per orbit: Todd–Coxeter on the trivial subgroup (index 1 ⇒ the group
  is **trivial**), then `GQuotients` onto GAP's own permutation groups PSL(2,q) (q = 8, 16, 25, 27, 32, 49, 64 on the
  projective line), PSL(3,3), PSU(3,3), M11, M12, A7–A9, PSL(3,4). No image of SL or GL is used.

## 3. Validation (computed)

* **Round 47 reproduced.** `g3w --enum 18`: 3,915 orbits, 13,471 multiwords, 4,119,145 traces, 0 moves leaving the
  set — identical to R47; 34 S³ orbits with a wave-free embedding and 94 wave-free S³ diagrams (= R47 §4.4); 264
  wave-free-only orbits, all among R47's 324 certified non-trivial orbits.
* **Independent re-implementation.** `round48_thick_g4w.cpp` (genus-generic; different skeleton generator:
  unlabelled ear decompositions + perfect-matching labellings; its own wave analysis and π-descent) compiled with
  `-DGG=3` reproduces `g3w --enum 18` **and `g3w --enum 22`** exactly (`round48_thick_cmp.py`): at L = 22 the same
  37,227,730 traces, 96,579 multiwords, all 31,261 orbit keys, and per orbit the same minimal length, level-set size,
  π-descent flag, numbers of embeddings, of wave-free embeddings and of members with a waved embedding, and the same
  set of wave types — 0 differing rows; the two lists of 2,953 wave-free-only orbits are identical (163 s).
* **Wave test vs Round 47's independent checker.** `g3w --wavewit` on all 13,100 embeddings of R47's
  `--wavefree --wavelist` output: 13,006 HAS_WAVE + 94 WAVE_FREE, identical to R47's `round47_thick_wavecheck.py`
  verdicts (no shared code), 0 anomalies.
* **Every recorded wave move re-checked** (`g3w --wavechk`): at m ≤ 18, 6,149 moves (3,533 of type (4,1), 463
  (2,3), 2,153 (3,2)); at m ≤ 22, 48,015 moves (27,517 (4,1), 4,043 (2,3), 16,455 (3,2)). A move passes if the new triple is strictly shorter, has det ±1, is
  geometric (R46 exact test), and — for type (4,1) — is a π-reduction of the old one. 0 failures.
* **Classification at m ≤ 18** = R47's split exactly: 3,591 S³ + 324 non-S³, 0 unknown, 0 inconsistencies; the S³
  π-stuck counts per m (1, 2, 8, 11, 22, 35, 61 = 140) are R47's.
* **Certificates:** all 2,688 new certificates (and R47's 324) accepted by `round48_thick_permcheck.py`; the
  checker itself was validated on R47's 324 GAP certificates (324/324) and on 50 fresh GAP certificates.

## 4. Genus 3 to m = 22 (computed; `results/round48_thick_enum_L22_*`)

### 4.1 Census

Enumeration `g3w --enum 22`: 1,261 skeleta (up to symmetry), 906,733 balanced weight vectors (165,241 minimal),
5,405,542 three-curve systems, 37,227,730 traced embeddings, **96,579** det ±1 minimal multiwords in **31,261**
orbits, 0 level moves leaving the set (closure), 0 wave anomalies, 197 s.

| m | orbits | embeddings | wave-free emb. | orbits with a wave-free emb. | **wave-free-only orbits** | π-descend | π-stuck | has a (4,1) wave | only (3,2) waves | only (2,3) |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 2 | 18 | 0 | 0 | 0 | 2 | 0 | 2 | 0 | 0 |
| 9 | 3 | 4 | 0 | 0 | 0 | 3 | 0 | 3 | 0 | 0 |
| 10 | 9 | 46 | 0 | 0 | 0 | 9 | 0 | 9 | 0 | 0 |
| 11 | 16 | 112 | 2 | 1 | 0 | 16 | 0 | 16 | 0 | 0 |
| 12 | 37 | 270 | 0 | 0 | 0 | 36 | 1 | 36 | 1 | 0 |
| 13 | 75 | 736 | 22 | 6 | 4 | 69 | 6 | 69 | 2 | 0 |
| 14 | 169 | 1,056 | 43 | 10 | 7 | 152 | 17 | 154 | 8 | 0 |
| 15 | 335 | 2,523 | 240 | 30 | 21 | 300 | 35 | 304 | 10 | 0 |
| 16 | 563 | 3,288 | 181 | 30 | 23 | 516 | 47 | 520 | 20 | 0 |
| 17 | 1,085 | 8,444 | 802 | 108 | 81 | 948 | 137 | 976 | 27 | 1 |
| 18 | 1,621 | 8,769 | 738 | 146 | 128 | 1,400 | 221 | 1,444 | 49 | 0 |
| 19 | 3,063 | 24,129 | 2,083 | 317 | 265 | 2,603 | 460 | 2,727 | 66 | 1 |
| 20 | 4,531 | 25,862 | 2,661 | 474 | 420 | 3,776 | 755 | 3,991 | 113 | 2 |
| 21 | 8,653 | 64,389 | 7,582 | 1,000 | 867 | 7,110 | 1,543 | 7,610 | 159 | 6 |
| 22 | 11,099 | 60,412 | 7,548 | 1,269 | 1,137 | 8,915 | 2,184 | 9,656 | 272 | 11 |

(Counts over all orbits, S³ or not. "Embeddings" counts traced diagrams of all members of the level set.)

### 4.2 The wave-free-only orbits: W3 for m ≤ 21 (computed)

There are **2,953** orbits with m ≤ 22 all of whose diagrams are wave-free; none π-descends. m ≤ 18: 264, all among
Round 47's 324 certified non-trivial groups. m = 19–22: 2,689 (265 + 420 + 867 + 1,137), processed in stages:

| stage | certified | method |
|---|---|---|
| `lowidx 8` (all 2,689) | 1,622 | transitive actions of degree 5–8 |
| `lowidx 12` (first 180 of the rest, then stopped) | 88 | degree 9, 11, 12 |
| `pslq 61` (first 389 of the rest, then stopped) / `pslq 31` (the others) | 935 | images in PSL(2,p), p ≤ 61 |
| GAP (`gaprest`, 60 s per orbit) | 25 (+1 **trivial**) | PSL(2,16), PSL(2,25), PSL(3,3); Todd–Coxeter index 1 |
| `pslq 211 --trace` | 15 | PSL(2,37), (2,41), (2,43), (2,139) |
| GAP (240 s, 3·10⁶ cosets) | 2 | PSL(3,3) |
| `pslq 401 --trace --pmin 212` (the last one, U) | 1 | PSL(2,239) |
| total | **2,688** + O\* | (counted by the first stage that certified an orbit) |

Certificates by group: degree-5 to 12 actions 1,710 (index 5: 193, 6: 624, 7: 417, 8: 388, 9: 10, 11: 4, 12: 74);
PSL(2,p) images: p = 11: 322, 13: 275, 17: 232, 19: 60, 23: 26, 29: 10, 31: 9, 37: 7, 41: 1, 43: 6, 139: 2, 239: 1;
GAP quotients: PSL(2,16) 10, PSL(2,25) 12, PSL(3,3) 5. **All 2,688 accepted by `permcheck`** (file
`certificates/round48_thick_nontrivial_m19_22.json`). Result:

* **m ≤ 21: every wave-free-only orbit has a non-trivial group, so none is S³: W3 holds for m ≤ 21** (computed).
* **m = 22:** 1,136 of the 1,137 certified non-trivial; the last one, U = (xYYZyZ, xxxxxxY, yzzzzzzyZ), resisted
  `lowidx 8`, `pslq --trace` up to p = 211, GAP (PSL(2,q) for q = 16, 25, 27, 32, 49, 64, 121, 125, PSL(3,3),
  PSU(3,3), M11, M12, A7–A9, PSL(3,4); Todd–Coxeter on the trivial subgroup not closing within 3·10⁶ cosets) and
  R47's `acpath` (closes at cap 24 after 13 states), and was certified by `pslq 401 --trace --pmin 212`: an image in
  **PSL(2,239)** (x ↦ order 17, z ↦ order 7). The remaining orbit **O\*** has a trivial group (§4.3).
* Hence **every wave-free-only orbit with m ≤ 22 other than O\* has a non-trivial group, and O\* is the unique S³
  orbit with m ≤ 22 all of whose diagrams are wave-free** (computed).

### 4.3 The counterexample O\* to W3 (computed; `certificates/round48_thick_W3_counterexample.json`)

O\* = orbit of R\* = (xYYZY, xZZyZZy, xYzzXZXyzy), |R\*| = 5 + 7 + 10 = 22, det −1.

* **Minimal, a single member.** `g3w --orbit`: minimal length 22, Whitehead level set of size 1 (up to the 48 signed
  permutations), R46 exact test THICKENABLE, π-descent STUCK. The enumeration agrees (members 1).
* **All its diagrams are wave-free — three independent tests.**
  1. both enumerations (`g3w` and the independent `g4w -DGG=3`): 2 traced embeddings, both wave-free;
  2. R46's exact embedding enumerator (`g3w --wavefree`, all admissible planar embeddings of every level-set member,
     dual-graph criterion): 1 embedding (the 2 above are one diagram up to the symmetry of the enumeration), wave-free;
     its dual reading is (xZZyz, zXXZyyzX, ZYYzYYzzX) — of length 22 but **Whitehead-minimal length 9** (orbit
     (x, yZZ, xYxzy), π-descending): the β-side Whitehead graph has no cut vertex (no β-wave), yet the dual reading
     is far from minimal, so on the β side the diagram is reduced by a Whitehead automorphism that is not a wave;
  3. Round 47's independent `round47_thick_wavecheck.py` on that witness: 22 β-arcs, 18 domains (10 of them
     rectangles), **no distinguished domain on either side** (no α-wave, no β-wave); `g3w --wavewit` agrees.
  Witness: `pairs=1:2.2:2.4:1.6:2.7:1.8:2.9:1.10:3.11:2.12:2.13:1.14:3 rot=0,4,2|6,10,8|1,12,14,16|3,20,7,18,13|9,22,15,19|5,17,23,11,21 t=0,6,0`.
* **It is S³.** The presentation is AC-trivial: R47's `acpath` finds a 19-move certificate with peak total length 22
  (target: a free basis), **accepted by `round24_coordinator_acverify.py`** (`"ok": true`, final (Y, Z, X)) and
  **re-checked in Lean** (`ACResearch.Round48.ThickAC.ostar_ac`); GAP's Todd–Coxeter on the trivial subgroup gives
  index 1. A closed orientable 3-manifold with trivial π₁ is S³
  (external: Perelman). So O\* is an S³ orbit with no minimal representative carrying a waved diagram: **W3 is false**
  (computed + external).
* **But M3 holds at O\*.** The certificate's first effective move is r₃ ← r₃·r₁′ with r₁′ = YZYxY a cyclic conjugate
  of r₁: xYzzXZXyzy·YZYxY = xYzzXZY (4 of the 5 letters of r₁′ cancel), giving (xYYZY, xZZyZZy, xYzzXZY) of
  length 19, Whitehead-minimal, in the π-descending S³ orbit [(x, xYYZXZy, xzyyzyyzzYz)] (`g3w --orbit` on every
  tuple of the path: 22 → 19 → 13 → 8 → 3). This is a **one-conjugate step that is not a π-reduction** (r₁′ does not
  occur whole in r₃) and, since O\* has no wave, not a wave move (heuristic reading: a band sum of β₃ with β₁ along a
  band that has to cross α; the new triple is geometric, but no such diagram move was constructed).
* **The first, and the only one up to m = 22.** Every other wave-free-only orbit with m ≤ 22 has a verified
  non-trivial group (§4.2), so O\* is the smallest counterexample to W3 and the only one with m ≤ 22.
* **As a seed.** O\* is thickenable, so it lies in none of Round 47's stabilised-walk components (every state there
  was tested by the exact test; none thickenable). Since O\* is monotonically AC-trivial with peak 22, it lies in the
  component of the basis at cap 22, so seeding a walk from O\* at cap 22 is equivalent to seeding from the basis: a
  candidate reached from O\* at cap ≤ 22 would be one already trivialised there.

### 4.4 Classification of all orbits (computed; `results/round48_thick_classify_L22.txt.gz`)

`g3w --classify L22.orbits.tsv L22.wave_samples.tsv NONTRIVIAL_KEYS TRIVIAL_KEYS` with the 3,012 certified
non-trivial keys (Round 47's 324 and the 2,688 of §4.2) and O\* as the one trivial key: **0 inconsistencies, 0 wave
targets outside the table.**

| m | orbits | S³ | of which π-stuck | S³ with a (4,1) wave | S³: (2,3) but no (4,1) | S³: only (3,2) | S³ wave-free-only | non-S³ | of which wave-free-only | unknown |
|---|---|---|---|---|---|---|---|---|---|---|
| ≤ 18 | 3,915 | 3,591 | 140 | 3,473 | 1 | 117 | 0 | 324 | 264 | 0 |
| 19 | 3,063 | 2,702 | 99 | 2,632 | 5 | 65 | 0 | 361 | 265 | 0 |
| 20 | 4,531 | 3,944 | 168 | 3,827 | 7 | 110 | 0 | 587 | 420 | 0 |
| 21 | 8,653 | 7,370 | 260 | 7,204 | 17 | 149 | 0 | 1,283 | 867 | 0 |
| 22 | 11,099 | 9,368 | 453 | 9,085 | 34 | 248 | **1 (O\*)** | 1,731 | 1,136 | 0 |
| total | 31,261 | **26,975** | 1,120 | 26,221 | 64 | 689 | 1 | **4,286** | 2,952 | 0 |

Reasons (orbits): S³ by π-descent 25,855; S³ by a wave move into an S³ orbit, the basis or a π-descending separable
triple 1,119; S³ by AC certificate (O\*) 1; non-S³ by certificate (all wave-free-only) 2,952; non-S³ by a wave move
into a non-S³ orbit 1,260; non-S³ by a wave move onto a separable triple without π-descent 74 (these 74 rest on R46
Theorem M); unknown 0.

### 4.5 Wave types of S³ orbits (computed)

Read off the embeddings (not from the dual Whitehead graph as in R47; table of §4.4). Of the 26,974 S³ orbits with
a waved diagram, 26,221 have a (4,1) wave (a π-reduction) at some minimal representative, 64 have (2,3) waves but no
(4,1) wave, and **689 have only two-conjugate (3,2) waves** (117 at m ≤ 18 = 3.3 % of the S³ orbits; 65, 110, 149,
248 at m = 19–22 = 2.4, 2.8, 2.0, 2.6 %: a stable share, not a growing one). Every recorded wave move was performed
and re-checked (§3). R47's dual-graph proxy is replaced by the exact type, so R47's caveat on non-consecutive bundles
is moot. S³ orbits with at least one wave-free diagram: 34 at m ≤ 18 (= R47), 25, 22, 50, 43 at m = 19–22 (the last
includes O\*, the only one without any waved diagram).

**M3 for m ≤ 22 (computed).** Of the 26,975 S³ orbits, 25,855 descend by π-reductions (one conjugate per step);
1,119 have a recorded and re-checked wave move — at most two conjugates by R47's Lemma A — into a shorter S³ orbit,
onto the basis, or onto a π-descending separable triple; O\* has the one-conjugate step of §4.3 into a π-descending
orbit. By induction on m, every S³ orbit with m ≤ 22 reaches the basis through S³ orbits of strictly decreasing m by
steps multiplying one relator by at most two conjugates of the others, followed by Whitehead moves.

### 4.6 A first look at m = 23 (computed, partial; not checked by the second program)

`g3w --enum 23` (290 s): 60,867,797 traces, 168,461 det ±1 minimal multiwords, 52,155 orbits (0 level moves leaving
the set); at m = 23: 20,894 orbits, 157,291 embeddings, 2,627 orbits with a wave-free embedding, **2,305
wave-free-only orbits**, 16,547 π-descending, 18,157 with a (4,1) wave, 368 with only (3,2) waves. Certificates for
the 2,305: `pslq 61 --trace` 2,220 (17 s), `lowidx 8` 33, `pslq 211 --trace --pmin 62` 30 (PSL(2,79): 23,
PSL(2,101): 7), GAP (`gaprest`, 30 s per orbit) 10 (PSL(3,3): 6, PSL(2,8): 3, PSL(2,16): 1) — **2,293 of 2,305
certified, all accepted by `permcheck`** (`certificates/round48_thick_nontrivial_m23.json`); **12 open**. R47's
`acpath` (cap 23) finds no AC-trivialisation for any of the 85 orbits left after the first stage (at most 3,000
states: the search closes for 28 and is cut for 57), nor, with 20,000 states, for the 12 open ones (closes for 7:
those 7 are not monotonically AC-trivial; cut for 5). So no second O\*-like orbit was found at m = 23, but one is not
excluded: whether one of the 12 open orbits is S³ is **open**. The classification (S³ / not) was not run at m = 23.

## 5. Genus 4 (computed; `round48_thick_g4w -DGG=4`; `results/round48_thick_g4_*`)

* **Skeleta** (2-connected loopless plane multigraphs on 8 holes without empty digons; 384 · 2 symmetries):
  EMAX 10: 4,632 labelled (69 unlabelled), 11: 37,186 (430), 12: 177,207 (1,908), 13: 577,395 (5,499).
* **Enumerations** (all skeleta with ≤ m edges, so exhaustive at minimal non-separable readings of total length ≤ L):
  L = 11: 10 orbits; L = 12: 55 (with and without labelled deduplication: identical orbits and masks); **L = 13: 182
  orbits** (1,164,693 traces, 2,347 det ±1 minimal multiwords, 0 level moves leaving the set, 82 s).
  Per m: m = 10: 3, 11: 7, 12: 45, 13: 127. **Every orbit π-descends; every orbit has a π-type wave (n′ = 6);
  no orbit is wave-free-only.** Wave-free embeddings: 1 (m = 12, one orbit), 26 (m = 13, four orbits).
* **Ochiai's wave-free genus-4 diagram** (Ochiai 1985; presentation (bbc, aBCdCB, bd, cDaD) ≅ (yyz, xYZwZY, yw,
  zWxW)): reading length 15, **minimal length 11**, orbit key (w, x, xWY, xZyZWz), level set of 16 members,
  π-descends, Whitehead graph 2-connected. In the L = 13 enumeration its orbit has 16 embeddings, **none wave-free**,
  with waves of types (5,2) and (6,1). So Ochiai's wave-freeness lives at a non-minimal reading.
* **Conclusion (computed):** W4 and M4 hold for m ≤ 13 (with one-conjugate π-steps only). The genus-3 phenomenon
  (wave-free-only S³ orbits) appears only at m = 22 in genus 3; genus 4 at m ≤ 13 is far below that.

## 6. Lean (`lean/ACResearch/Round48/ThickW.lean`; no `sorry`, no `native_decide`)

* `wave_conj_le`: n₁ + n₂ + 1 = 2g, n₁ ≥ 2, n₂ ≥ 1 ⇒ min(n₁ − 1, n₂) ≤ g − 1 (at most g − 1 conjugates per wave);
* `wave_pi_type`: the (2g − 2, 1) type is a one-conjugate step; `wave_types_g3`, `wave_types_g4`: the type tables;
* `class_of_descent`: if every state is a base state or has a step to a strictly shorter state with the same value
  of P, every state has the P-value of a base state of no larger length (the logic of §2.3);
* `ReachDown`, `ReachDown.len_le`, `reach_of_steps`: W_g ⇒ M_g in abstract form.
* `#print axioms`: `wave_conj_le`, `wave_pi_type`, `wave_types_g3`, `wave_types_g4`, `reach_of_steps`: [propext,
  Classical.choice, Quot.sound]; `class_of_descent`: [Classical.choice]; `ReachDown.len_le`: none.
* `lean/ACResearch/Round48/ThickAC.lean`: words as lists of (generator, inverted?) letters with stack-based free
  reduction; `Step` = one elementary AC move on a list of relators (inversion; r_i ← r_i r_j^{±1} or r_j^{±1} r_i with
  i ≠ j; conjugation by any word; exchange); `run_reach`: running a list of moves is a chain of `Step`s;
  `run_cert : run rstar cert = basisYZX` (by `decide`); **`ostar_ac : Relation.ReflTransGen Step rstar basisYZX`** —
  R\* = (xYYZY, xZZyZZy, xYzzXZXyzy) is AC-equivalent to (Y, Z, X). `#print axioms` (all three): [propext,
  Classical.choice]. This is a third check (after `acverify` and GAP) that the group of O\* is trivial.
* What Lean does *not* cover: the topology (Lemmas R, W; that O\*'s manifold is S³ needs Perelman), the
  enumeration, the wave-freeness of O\*'s diagrams, and the non-triviality certificates. In view of O\*, the
  hypothesis of `reach_of_steps` must be supplied by M3-steps (any ≤ 2-conjugate shortening step), not by waves.

## 7. Q3: deeper stabilised walks

Engine: Round 47's walk (`g3w --walk`, unchanged; states = Aut(F₃)-orbit keys of minimal triples, products at all
level-set members, exact test at expansion), see R47 §5. **This part was largely not done** — the W3 question took
the round's time. One segment was run:

| name | slack | cap | states found | expanded = exact-tested | complete | thickenable |
|---|---|---|---|---|---|---|
| F3_R107 (xxxxyXy, xyyyyxYYY) | 5 | 22 | 147,810 (at the last checkpoint, 4.5 min) | 44,332 | **no** (stopped after 7 min to free the machine) | 0 |

* Second check, new: every discovered state (not only the expanded ones) was looked up in the L = 22 table of all
  geometric non-separable orbits: **none of the 147,810 state keys is in the table**. Since that table contains
  every thickenable non-separable minimal triple of length ≤ 22 with det ±1, no discovered non-separable state is
  thickenable; 77,881 states contain a one-letter relator (stabilised genus-2 states, outside the table by
  definition; only the expanded ones among them were exact-tested). Lengths of the discovered states: 16: 4, 17: 31,
  18: 214, 19: 516, 20: 6,696, 21: 15,071, 22: 125,278.
* Meaning: none. A thickenable state would have removed F3_R107 only as a **stable** counterexample candidate (its
  stabilisation would be AC-trivial by Lackenby, and, with M3 to m = 22, through ≤ 2-conjugate steps); none was found
  in this partial walk. C4, AK3 at slack 5–6 and V20b, V22, E562 at slack 3–4 were **not run** this round.
* Useful by-product for Round 49 (lead 3): the L = 22 table turns "is this walk state S³-geometric?" into a hash
  lookup over 26,975 S³ keys, with M3 certified for each of them.

## 8. Literature (external)

* Homma–Ochiai–Takahashi, *An algorithm for recognizing S³ in 3-manifolds with Heegaard splittings of genus two*,
  Osaka J. Math. 17 (1980): every genus-2 diagram of S³ other than the trivial one has a wave (W2).
* Ochiai, genus-3 and genus-4 wave-free diagrams of S³ (as read in Round 47); Morikawa, Math. Sem. Notes Kobe Univ.
  8 (1980) 295–298 (wave-free genus-3 examples; **not found online**, not read); Cavicchioli–Spaggiari, IJMMS 2006
  (wave-free genus-3 diagram of RP³; not read, fetch refused). No source found stating W3 at Whitehead-minimal
  readings; the known wave-free examples are at non-minimal readings (Ochiai's genus-4 example: §5).
* Perelman (Poincaré conjecture): a closed 3-manifold with trivial π₁ is S³ — used only to name O\* "S³".

## 9. Reproduction (all under `nice`, `ulimit -v 3000000`; see `experiments/round48_thick_runs.sh`)

```
g++ -O2 -std=c++17 -o g3w experiments/round48_thick_g3w.cpp
g++ -O2 -std=c++17 -DGG=3 -o g4w3 experiments/round48_thick_g4w.cpp; g++ -O2 -std=c++17 -DGG=4 -o g4w4 experiments/round48_thick_g4w.cpp
g++ -O2 -std=c++17 -o lowidx experiments/round48_thick_lowidx.cpp; g++ -O2 -std=c++17 -o pslq experiments/round48_thick_pslq.cpp
./g3w --enum 22 L22                     # 197 s; L22.orbits.tsv, .wavefree_orbits.tsv, .wave_samples.tsv, .summary.json
./g4w3 --enum 18 G3_L18                 # second implementation, must equal ./g3w --enum 18
./g3w --wavechk < L22.wave_samples.tsv  # every wave move
./lowidx 8 2000000 < WF.tsv; ./pslq 31 11 < REST.tsv; ./pslq 211 7 --trace < REST2.tsv
python3 -I -B experiments/round48_thick_gaprest.py REST3.tsv OUT.json 60 200000
python3 -I -B experiments/round48_thick_li2json.py WF.tsv CERT.json OUTPUTS...; python3 -I -B experiments/round48_thick_permcheck.py CERT.json
./g3w --classify L22.orbits.tsv L22.wave_samples.tsv NONTRIVIAL_KEYS.txt TRIVIAL_KEYS.txt
echo "O xYYZY,xZZyZZy,xYzzXZXyzy" | ./g3w --wavefree --wavelist emb.tsv; cut -f1,2 emb.tsv | python3 -I -B experiments/round47_thick_wavecheck.py
python3 -I -B experiments/round47_thick_acpath.py o.txt o.json 0 100000 --verify experiments/round24_coordinator_acverify.py
./g4w4 --enum 13 G4_L13 --nodedup
```

## 10. Files

* `research/round-48-thick.md` (this report).
* `experiments/round48_thick_g3w.cpp` (genus-3 engine: R47's g3x + wave analysis, `--enum`, `--wavewit`,
  `--wavechk`, `--classify`), `experiments/round48_thick_g4w.cpp` (genus-generic enumeration, G = 3, 4),
  `experiments/round48_thick_lowidx.cpp`, `experiments/round48_thick_pslq.cpp`, `experiments/round48_thick_gapg.py`,
  `experiments/round48_thick_gaprest.py`, `experiments/round48_thick_li2json.py`,
  `experiments/round48_thick_permcheck.py` (independent certificate checker), `experiments/round48_thick_cmp.py`
  (compares the two enumerations), `experiments/round48_thick_gap_U.g`, `experiments/round48_thick_runs.sh`.
* `results/round48_thick_enum_L22_{summary.json, orbits.tsv.gz, wavefree_orbits.tsv.gz, wave_samples.tsv.gz}`,
  `results/round48_thick_classify_L22.txt.gz`, `results/round48_thick_classify_L22_summary.txt`,
  `results/round48_thick_wavechk.txt`, `results/round48_thick_wavewit_r47.txt.gz`,
  `results/round48_thick_W3_counterexample_checks.txt`, `results/round48_thick_g4_L13_{summary.json, orbits.tsv,
  wave_samples.tsv.gz}`, `results/round48_thick_g4_L12_summary.json`, `results/round48_thick_g4w_G3_L18_summary.json`,
  `results/round48_thick_walk_F3_s5_partial.txt` (walk segment summary and the state-length profile),
  `results/round48_thick_g4w_G3_L22_summary.json`, `results/round48_thick_cmp_g3w_g4w_L{18,22}.json` (the two
  implementations compared), `results/round48_thick_enum_L23_{summary.json, orbits.tsv.gz, wavefree_orbits.tsv.gz}`.
* `certificates/round48_thick_nontrivial_m19_22.json` (2,688 permutation certificates),
  `certificates/round48_thick_nontrivial_m23.json` (the m = 23 certificates of §4.6),
  `certificates/round48_thick_ac_W3_counterexample.json` (AC certificate, `acverify` format),
  `certificates/round48_thick_W3_counterexample.json` (O\*: diagrams, witnesses, checks, descent step).
* `lean/ACResearch/Round48/ThickW.lean`, `lean/ACResearch/Round48/ThickAC.lean`.

## 11. Leads for Round 49

1. **M3 without W3.** W3 is dead (O\*), so the geometric route to "genus-3 S³ readings never need length growth"
   must use a wider class of moves than waves: handle slides along bands that cross α (O\*'s step crosses α and
   cancels 4 of 5 letters). Enumerate m = 23–24 (L = 22 took 197 s; expect ~3× orbits per +1), find all wave-free-only
   S³ orbits there (certificates as here; `pslq --trace` handles the hard cases), and test M3 at each with
   one- and two-conjugate steps; the first S³ orbit with **no** ≤ 2-conjugate shortening step would be the first
   genuine obstruction to monotone descent in genus 3 (none exists for m ≤ 22).
2. **Understand O\*.** It is the smallest wave-free-only S³ orbit (m = 22, a single minimal multiword, one diagram up
   to symmetry). Its dual reading (xZZyz, zXXZyyzX, ZYYzYYzzX) drops from 22 to minimal length 9 by Whitehead moves
   that are not waves: find the reducing sphere (Waldhausen) and the destabilising pair explicitly, compare with
   Ochiai's ψ and Morikawa's examples, and look for an infinite family of wave-free-only S³ orbits (e.g. by the
   same pattern at m = 23–26).
3. **Walks against the S³ table.** The classified L = 22 table (26,975 S³ orbit keys, M3 computed for all of them)
   can replace the exact thickenability test inside stabilised walks: any walk state whose orbit key lies in the table
   is S³ and descends to the basis by ≤ 2-conjugate steps, giving a *stable* trivialisation certificate. Run C4, AK3,
   F3_R107 at slack 5–6 (caps ≤ 22 where possible) with this lookup and a lean integer-key state store.
