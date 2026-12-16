# Round 50 — track `thick`: genus 3 to m = 26 (a third wave-free-only S³ orbit, U₂₆, again descending by Lemma D), and Lemma D handles every meridian family down to its shortest members

**No disproof is claimed.** Nothing in this report removes a candidate, not even as a stable counterexample.

Labels: **Lean** (theorem name), **proved**, **computed** (reproduction command + independent second check),
**conjectured**, **heuristic**, **external** (citation), **open**. Reproduction: §7 and `experiments/round50_thick_runs.sh`.
Notation as in Rounds 47–49: lower case = generator, upper case = inverse; *m* = Whitehead-minimal total length of an
Aut(F₃)-orbit; *S³ orbit* = orbit of readings of genus-3 Heegaard diagrams of S³; *wave-free-only* = every diagram of
every Whitehead-minimal representative is wave-free (HOT waves); *reading* R = β-curves read in the α-discs, *dual
reading* R^∨ = α-curves read in the β-discs.

## 0. Results at a glance

| # | statement | label |
|---|---|---|
| 1 | Genus-3 enumeration extended to **m ≤ 26**: 179,926 orbits (m = 25: 46,973; m = 26: 55,550), 238,938,476 traced embeddings, 506,817 det ±1 minimal multiwords, 0 level moves leaving the set, 1,823 s; the m ≤ 24 part is byte-identical to Round 49's L24 table (77,403 rows) | computed |
| 2 | Wave-free-only orbits: 5,199 at m = 25, 6,105 at m = 26. **11,303 of the 11,304 have certified non-trivial groups** (PSL(2,p), p ≤ 61: 10,747; certificates pulled back along M3 steps: 508; low index: 28; PSL(2,p), p = 67–139: 15; new root-solving search: PSL(2,19) ×4, PSL(2,17) ×1); **all 11,303 accepted by `round48_thick_permcheck.py`**; the exception is U₂₆. Final classification of all 179,926 orbits: **0 unknown**, 0 inconsistencies | computed |
| 3 | **A third counterexample to W3: U₂₆ = (xYYZXZy, xyzyyXzYz, xyxYYZXzYz), m = 26**: a single minimal representative with a single diagram, wave-free (four tests, one of them an independent Python implementation), trivial group (21-move AC certificate inside its own length, `acverify` OK, **Lean** `Round50.ThickAC26.u26_ac`), hence S³ (Perelman). Unlike O\* and U₂₄ it has no generator occurring once in a relator, and its three knots have Δ = t² − t + 1, 1, t² − t + 1 (not Lehmer's) | computed + Lean + external |
| 4 | **D3 and M3 hold for m ≤ 26.** U₂₆ is the only wave-free-only S³ orbit with m ∈ {25, 26}; its diagram has a dual bond cut with δ = −6 (a Lemma D curve), one-conjugate steps into S³ orbits of m = 18–24, and a dual Whitehead path 26 → 20 → 17 → 13 → 10 → 9 of bond cuts ending in a one-letter dual word; every S³ orbit with m ≤ 26 other than O\*, U₂₄, U₂₆ has a diagram with a wave and a recorded wave move (Lemma W) or π-descends. **The first S³ orbit without a Lemma-D curve in some minimal diagram, if any, has m ≥ 27** | computed + proved (Lemma D) |
| 5 | **Lemma B (bond refinement):** whenever some Whitehead automorphism with multiplier a lowers the dual length, a *bond* cut with the same multiplier lowers it at least as much. So Lemma D applies to **every** diagram whose dual reading is not Whitehead-minimal (Round 49 needed a bond to be found) | proved; count **Lean** `cut_component_le` |
| 6 | **Theorem F (meridian families):** for fixed α and β_i (i ≠ j) the members of the meridian family 𝓜_j of β_j have reduced dual readings θ_u(R^∨), u ∈ ℤ^{2(g−1)}, whose length F(u) is a sum of terms \|e + u_p − u_q\| (L-convex); every Whitehead automorphism with multiplier a_j is a family move. Hence **if β_j is not a shortest curve of its meridian family, the diagram has a wave or a Lemma D curve replacing β_j by a shorter meridian**: Lemma D handles every meridian family down to its shortest members, and a diagram is "doubly minimal" (no wave, no Lemma D curve) iff every β_j is a shortest meridian of its family | proved; exchange inequality and descent **Lean** `Round50.ThickFamily.exchange`, `descent`, `descent_neg`, `closer` |
| 7 | Family landscapes: in O\* and U₂₄ only β₃ is not family-shortest; steepest descent of F₃ goes O\*: 22 → 16 → 15 and U₂₄: 24 → 18 → 15, ending at the same reading and dual reading (dual (xy, XZXyyZX, YYzYYX), \|β₃ ∩ α\| = 3), as Round 49's "one knot, two meridian curves" predicts (that the curves α, β₁, β₂ coincide is heuristic). A meridian-slide search with r₁, r₂ fixed (new engine) finds 17 geometric orbits, all S³ with m = 13–24, among them O\*, U₂₄ and the m = 13 and m = 15 orbits on the descent | proved (Theorem F) + computed |
| 8 | **Doubly minimal wave-free-only orbits are common, but never S³ (m ≤ 26):** of the 9,768 (of 11,304) wave-free-only orbits with m = 25, 26 scanned, **895** have only doubly minimal diagrams (no wave, no Lemma D curve; every β-curve a shortest meridian of its family) — the shape of an M3 obstruction — and **all 895 have certified non-trivial groups**; e.g. w1 = (xYYZxzz, xyXzxyzz, xxzYxzYxzY), w2 = (xYYYxZZ, xyxyzzzy, xzxzxzyyyyz), w4 = (xYYYxZZ, xzxzyyyyz, xyxyxyzzzy), the last orbits to be certified (PSL(2,19)) | computed |
| 9 | Visible destabilising pairs (a generator occurring once in a relator): O\* and U₂₄ have one (both are stabilised genus-2 diagrams); 64,691 / 64,900 (m ≤ 24), 37,355 / 37,599 (m = 25), 43,675 / 44,103 (m = 26) S³ orbit keys have one; U₂₆ has none | computed |
| 10 | Walks: all separable states of Round 49's C4 and AK3 slack-5 checkpoints (115 and 389) exact-tested: none thickenable; the C4/AK3 resumes and F₃_R107 at slack 5–6 were **not run** (time) | computed (bounded) |

## 1. Questions and answers

1. *D3 at m = 25–26.* The enumeration reaches m = 26 (§2.1); all but one of the 11,304 new wave-free-only orbits have
   certified non-trivial groups (§2.2), and the exception U₂₆ is S³ (AC certificate, Lean) with a Lemma-D curve and
   one-conjugate shortening steps (§2.4). So there is **no S³ orbit without a Lemma-D curve for m ≤ 26**: no
   obstruction to monotone descent; D3 and M3 hold for m ≤ 26. The orbits without any Lemma-D curve that do occur
   (w1, w2, w4) are non-S³ (§2.2).
2. *Meridian families.* Theorem F (§3) answers the structural question: along a meridian family (β_j slid over the
   other β-curves in all possible ways, α fixed) the total length is an L-convex function on ℤ^{2(g−1)}, and every
   non-shortest member has a single Lemma D step to a shorter member. So an infinite family of wave-free-only orbits
   *inside a meridian family* can never obstruct D-descent; an obstruction must be a diagram whose β-curves are all
   shortest meridians of their families (equivalently, doubly minimal). For O\*/U₂₄ the family is computed exactly
   (§3.1). Meridians of other tunnel-number-one knots were not drawn this round (§6).
3. *Walks.* All separable states of the C4 and AK3 slack-5 checkpoints were exact-tested (none thickenable), so no
   discovered state of either walk is an S³ reading (§5). Resuming the walks and F₃_R107 were not done (time).

## 2. Genus 3 to m = 26 (computed)

### 2.1 Enumeration (`round48_thick_g3w --enum 26`, unchanged engine)

238,938,476 traces, 1,261 two-connected skeleta, 4,394,291 balanced weight vectors (643,352 minimal), 34,627,223
three-curve systems, **506,817** det ±1 minimal multiwords in **179,926** orbits, **0 level moves leaving the set**,
1,823 s (857.6 s tracing), peak RSS about 1.0 GB. **The 77,403 rows with m ≤ 24 are byte-identical (after sorting) to
Round 49's `results/round49_thick_enum_L24_orbits.tsv.gz`** (second check of the unchanged engine and of the new run).
New levels:

| m | orbits | embeddings | wave-free emb. | orbits with a wave-free emb. | wave-free-only | π-descend | has (4,1) | only (3,2) | only (2,3) |
|---|---|---|---|---|---|---|---|---|---|
| 25 | 46,973 | 352,208 | 47,531 | 5,997 | 5,199 | 36,060 | 40,782 | 823 | 76 |
| 26 | 55,550 | 301,690 | 40,222 | 6,738 | 6,105 | 42,019 | 48,007 | 1,221 | 107 |

### 2.2 Non-triviality certificates for the 11,304 wave-free-only orbits (computed)

Every wave-free-only orbit needs its own manifold class (no wave move leads out of it). Pipeline (all programs from
Rounds 47–49 unless marked new; each certificate is a list of permutation images of x, y, z, re-checked by the
GAP-free `round48_thick_permcheck.py`):

| step | input | certified | method |
|---|---|---|---|
| `pslq 61 11 --trace` | 11,304 | **10,747** | PSL(2,p), p ≤ 61 (p = 5: 3,102; 7: 2,329; 13: 1,499; 11: 1,348; 17: 1,233; 29: 532; 19: 344; 23: 158; 43: 75; 31: 49; 37: 35; 41: 13; 47, 53: 8 each; 59, 61: 7 each) |
| `m3s --steps` (Round 49 L24 table) + `round49_thick_transport.py` | 557 | **501** | M3 step into a certified non-S³ orbit with m ≤ 24 (one-conjugate: 488; two-conjugate, on the 40 left after `lowidx`: 13); the target's certificate is pulled back along the explicit step |
| `lowidx 8` | 68 | **28** | transitive permutation representation of degree 6–8 |
| `pslq 211 13 --trace --pmin 62` | 27 | **15** | PSL(2,101) ×6, PSL(2,139) ×8, PSL(2,67) ×1 |
| `m3s --steps` (this round's first classification table) + transport | 12 | **7** | steps into certified m = 25, 26 orbits |
| **`round50_thick_pslqroot 61` (new)** | 5 | **5** | PSL(2,19) ×4, PSL(2,17) ×1: a generator occurring in one relator only as one block g^k is solved as a k-th root (Chebyshev/Cayley–Hamilton) instead of being searched |
| total | | **11,303** | `certificates/round50_thick_nontrivial_m25_26.json`; **permcheck: 11,303 / 11,303 accepted, 0 bad** |

The single uncertified orbit is U₂₆ (§2.4), which has trivial group. GAP (`round48_thick_gaprest.py`, 60–150 s per
orbit) timed out on the first of the last five and was stopped; it is not used. `round47_thick_acpath.py` (cap = own
length, 5,000 nodes) found no AC trivialisation for any of the 27 orbits left after the first three steps (as it must,
by the later certificates).

The last five (all wave-free-only, none with a generator occurring once in a relator, so `pslq` could only use its
slow three-generator branch, p ≤ 13):

| name | key | m | image | Lemma D test (`merid --dtest`) |
|---|---|---|---|---|
| w1 | xYYZxzz, xyXzxyzz, xxzYxzYxzY | 25 | PSL(2,19) | **doubly minimal** (1 diagram, dual Whitehead-minimal) |
| w2 | xYYYxZZ, xyxyzzzy, xzxzxzyyyyz | 26 | PSL(2,19) | **doubly minimal** |
| w4 | xYYYxZZ, xzxzyyyyz, xyxyxyzzzy | 26 | PSL(2,19) | **doubly minimal** |
| w8 | xYYZxzz, xyXzyyyXz, xxzYxzYxzY | 26 | PSL(2,19) | bond cut (Lemma D) at one of its 2 diagrams |
| w10 | xYxZZXy, xYZXyxZZ, xYZZyzzXZZy | 26 | PSL(2,17) | bond cut |

So **w1, w2, w4 are wave-free-only orbits with no Lemma-D curve at all** (every β_j is a shortest meridian of its
family, §3; family landscapes in `results/round50_thick_family.txt`) — exactly the shape an M3 obstruction would have —
**but their groups are non-trivial** (certified; second check permcheck). They were among the last five orbits to be
certified (no image of degree ≤ 8, no PSL(2,p) image found for p ≤ 13 by the three-generator search). They are not
exceptional: the scan of §2.5 finds 895 doubly minimal wave-free-only orbits at m = 25–26 (322 of them with PSL(2,5) images).

### 2.3 Classification of all 179,926 orbits (computed)

`g3w --classify L26.orbits.tsv L26.wave_samples.tsv NONTRIV TRIV` (NONTRIV = 19,357 certified keys of Rounds 47–50,
TRIV = O\*, U₂₄, U₂₆): **0 inconsistencies, 0 wave targets outside the table, 0 UNKNOWN**; m ≤ 24 identical to Round 49.

| m | orbits | S³ | of which π-stuck | S³ with a (4,1) wave | S³ with a wave-free diagram | S³ wave-free-only | non-S³ | of which wave-free-only | unknown |
|---|---|---|---|---|---|---|---|---|---|
| ≤ 24 (Round 49) | 77,403 | 64,900 | | | | 2 (O\*, U₂₄) | 12,503 | 7,993 | 0 |
| 25 | 46,973 | 37,599 | 1,539 | 36,790 | 150 | 0 | 9,374 | 5,199 | 0 |
| 26 | 55,550 | 44,103 | 2,084 | 42,956 | 105 (incl. U₂₆) | **1 (U₂₆)** | 11,447 | 6,104 | 0 |
| total | 179,926 | **146,602** | | | | 3 | **33,324** | 19,296 | 0 |

Files: `results/round50_thick_classify_L26.txt.gz` (one line per orbit: key, m, class, reason = π-descent / wave target
/ certificate), `results/round50_thick_classify_L26_summary.txt`.

### 2.4 U₂₆, the third counterexample to W3 (computed + Lean; `results/round50_thick_u26.txt`)

* U₂₆ = (xYYZXZy, xyzyyXzYz, xyxYYZXzYz), m = 26, det 1, Whitehead level set of size 1, R46 exact test THICKENABLE,
  π-descent STUCK, g3w's monotone search closes (473 states).
* **Wave-free-only (four tests):** the enumeration (1 embedding, wave-free); `g3w --wavefree` (level set 1, 1 embedding
  up to symmetry, wave-free); the independent Python `round47_thick_wavecheck.py` on the witness (26 arcs, 22 faces,
  0 distinguished domains on either side: WAVE_FREE); `g3w --wavewit` (WAVE_FREE). Witness
  `pairs=2:2.3:2.4:3.5:2.6:3.7:2.9:3.10:3.11:3.12:1.13:2 rot=0,2,4|6,10,8|7,12,16,14|1,20,13,9,18|3,19,11,15|5,17,21 t=6,0,7`,
  dual reading (xzYZXzy, zyyZXyZXYZx, zyyZXXzy).
* **Trivial group:** `round47_thick_acpath.py` (cap 26, 981 nodes) finds a 21-move AC certificate to (x, y, z), peak
  total length 37, accepted by `round24_coordinator_acverify.py` (`certificates/round50_thick_ac_U26.json`) and checked
  in **Lean** (`ACResearch.Round50.ThickAC26.u26_ac`, by `decide`). So U₂₆ is S³ (external: Perelman).
* **Not O\*-like:** no generator occurs exactly once in a relator (no *visible* destabilising pair, §2.6); the knots
  K₁, K₂, K₃ (Round 49 §4.2; `round49_thick_alexander.py`) have Δ = t² − t + 1, 1, t² − t + 1, whereas O\* and U₂₄
  share K₃ with Δ = L(−t) (Lehmer).
* **Descends by Lemma D:** its only diagram has a dual bond cut ({Y, y}, z) with δ = −6 (`merid --dtest`: BOND), and
  `round49_thick_dualcheck.py --path` reduces the dual reading 26 → 20 → 17 → 13 → 10 → 9 by bond cuts only (no cut
  vertex at any stage) to (z, ZYZXy, XXY), whose one-letter word z is a destabilising pair. Meridian landscape (§3):
  β₁, β₂ are 2 above their family minima (24), β₃ is 6 above (20; |β₃ ∩ α| 10 → 4).
* **M3 steps** (`m3s --steps … --one`, Round 49 L24 table): five one-conjugate steps into S³ orbits, e.g.
  r₂ ← r₂·r₃⁻¹ (new r₂ = zyyzyyX) into (x, xyXZZyZ, xyXYzzzYzzxYYZ) of m = 22, and r₃ ← rot1(r₃)·rot1(r₁⁻¹) (new
  r₃ = zYzxz) into (xY, xYZZXYz, xzzyzXyZy) of m = 18.
* It is the only wave-free-only S³ orbit with m ∈ {25, 26} (§2.3).

### 2.5 D3 and M3 for m ≤ 26 (computed + proved)

* Every S³ orbit with m ∈ {25, 26} other than U₂₆ has a recorded wave move (Lemma W, ≤ 2 conjugates) into a shorter
  S³ orbit / the basis / a π-descending separable triple, or π-descends (classification, §2.3); U₂₆ has
  one-conjugate steps into S³ orbits of m = 18–24 and a Lemma D curve. With Round 49 (m ≤ 24), by induction on m:
  **every S³ orbit with m ≤ 26 reaches the basis through S³ orbits of strictly decreasing m by ≤ 2-conjugate
  steps (M3), and every one has a minimal diagram with a wave or a Lemma D curve (D3).**
* **Lemma D scan of the wave-free-only orbits (computed; `merid --dtest`, `results/round50_thick_dtest.txt`):** 9,768 of the 11,304 wave-free-only orbits with m = 25, 26 (smallest level sets first; the run hit its 900 s limit, the
  1,536 orbits with the largest level sets are untested) were tested at every diagram of every minimal representative: 8,873 D_OK (some diagram has a reducing dual bond cut), **895 D_FAIL** (every diagram doubly minimal: m = 25: 451, m = 26: 444), 0 without embedding; **none of the D_FAIL orbits is S³** — all 895 have certified non-trivial groups (images: PSL(2,5): 322, PSL(2,11): 125, PSL(2,13): 122, PSL(2,7): 107, …). U₂₆ is D_OK. Diagrams: 14,873 minimal representatives, 15,229 embeddings, 13,519 with a reducing dual bond cut, 1,710 doubly
  minimal, 0 with a wave, 0 with a reducing cut but no bond (as Lemma B predicts). So the shape of an M3 obstruction (no wave, no Lemma D curve, every β-curve family-shortest) is common among wave-free-only orbits, but up to m = 26 it never occurs with trivial group.
* Lemma D scan of the 255 S³ orbits with m = 25, 26 that have a wave-free diagram besides diagrams with waves (partial: the 66 with the smallest level sets, 141 members, 193 diagrams, before the time limit): 75 diagrams with a wave, 118 wave-free with a reducing bond cut, 0 doubly minimal (Round 49: 46 doubly minimal diagrams in 26 such orbits at m ≤ 24).

### 2.6 Visible destabilising pairs (computed)

If a generator g occurs exactly once in some relator r_j, then |α_g ∩ β_j| = 1 and the diagram is visibly stabilised
(Waldhausen's reducing sphere ∂N(D_g ∪ D_j)). Counting orbit keys (one minimal representative each) with such a generator: S³ orbits 64,691 / 64,900 (m ≤ 24), 37,355 / 37,599 (m = 25), 43,675 / 44,103 (m = 26); non-S³ orbits 11,941 / 12,503, 8,764 / 9,374, 10,417 / 11,447. O\* and U₂₄ have one (x occurs once in r₁ = xYYZY), so both are stabilised genus-2 diagrams. U₂₆ has none (its level set is one representative); for
U₂₆ the destabilising pair only appears after the β-side moves of §2.4 (one-letter dual word).

## 3. Meridian families: Lemma D handles every meridian family down to its shortest members (proved)

Setting as in Round 49 §3–§4.2: a genus-g Heegaard diagram (Σ; α, β) of a closed 3-manifold, reading R (β read in the
α-discs), dual reading R^∨ (α read in the β-discs; dual letters a₁, …, a_g for the β-discs), S′ = Σ cut along β (a
sphere with 2g holes J_i^±), G^∨ = the dual Whitehead graph (the plane graph of the α-arcs in S′). Fix j and the
curves β_i (i ≠ j). Cutting H_β along the discs of the β_i (i ≠ j) leaves a solid torus V_j, and β_j is a meridian of
V_j. **The meridian family 𝓜_j** is the set of curves c ⊂ Σ ∖ ∪_{i≠j} β_i that bound a meridian disc of V_j (equivalently
(Lemma R): c ∪ {β_i} is again a complete β-system; for g = 3 and a diagram of S³, 𝓜_j is the set of meridian curves of
the knot K_j of Round 49 §4.2 drawn on Σ with β_i, β_k fixed). Replacing β_j by c ∈ 𝓜_j changes only r_j, by a product of
r_j^{±1} with conjugates of the other relators (Round 47 Lemma A); "sliding β₃ over β₁, β₂" moves inside 𝓜₃.

**Proposition F.1 (dual readings of a meridian family; proved).** Let c = a_j and let the other dual letters be
a_i (i ≠ j). For every c′ ∈ 𝓜_j there are integers u_i, v_i (i ≠ j) such that the reduced dual reading of
(Σ; α; β with β_j replaced by c′) is, up to global conjugation and inversion of c, θ(R^∨) with
θ: a_i ↦ c^{u_i} a_i c^{v_i} (i ≠ j), c ↦ c. Conversely the moves u ↦ u ± 1_T (T a set of exponents) are exactly
the Whitehead automorphisms (A, c^{±1}) with A ⊆ {a_i^{±1} : i ≠ j}.

*Proof.* π₁(H_β) is free on the loops dual to the discs. H_β = V_j ∪ (one 1-handle per i ≠ j); with a base point in V_j,
the dual generator a_i is a loop through the 1-handle of D_i closed by a path in V_j that avoids the meridian disc of
the current disc system (V_j minus a meridian disc is a ball, so such paths exist and are unique up to homotopy).
Changing the meridian disc of V_j from D_j to D′ changes c to c^{±1} (both are meridian discs of the same solid torus,
π₁(V_j) = ℤ) and changes each closing path by a loop in V_j, i.e. by a power of c on either side: a_i′ = c^{p} a_i c^{q}.
The second sentence: (A, c) maps a_i ↦ c^{−[a_i^{−1}∈A]} a_i c^{[a_i∈A]} (the convention of `wh_apply`). ∎

For a cyclic word w = x₁c^{e₁}x₂c^{e₂}⋯x_n c^{e_n} (x_t ∈ {a_i^{±1}}), θ(w) = ∏ x_t c^{e_t + R(x_t) + L(x_{t+1})} with
R(a_i) = v_i, L(a_i) = u_i, R(a_i⁻¹) = −u_i, L(a_i⁻¹) = −v_i. A gap between x and x⁻¹ keeps its exponent e_t ≠ 0
(R(x) + L(x⁻¹) = 0), so no cancellation cascades and **the length of the member is
F(u) = n + Σ_t |e_t + w_{p_t} − w_{q_t}|** (plus the lengths of dual words that are powers of c, which do not change) in
the coordinates w = (−u_i, v_i)_i: a sum of absolute values of
differences of coordinates, i.e. an L-convex function (Murota, *Discrete convex analysis*, SIAM 2003, Ch. 7; external,
but the part we need is proved below).

**Proposition F.2 (proved; arithmetic core in Lean `Round50.ThickFamily.exchange`, `descent`, `descent_neg`,
`closer`).** If w is not a minimiser of F, then F(w + 1_T) < F(w) or F(w − 1_T) < F(w) for some set T of coordinates.

*Proof.* Let w* be a minimiser (F is a non-negative integer function) with ‖w* − w‖₁ minimal. If M = max(w* − w) > 0,
let T = {p : w*_p − w_p = M}. Term by term (Lean `term_exchange`, from `exch_abs`: x < y ⇒ |e + x + 1| + |e + y − 1| ≤
|e + x| + |e + y|): F(w + 1_T) + F(w* − 1_T) ≤ F(w) + F(w*). w* − 1_T is strictly ‖·‖₁-closer to w (no coordinate
distance grows, Lean `closer`, and those in T drop by 1), so it is not a minimiser: F(w* − 1_T) > F(w*), hence F(w + 1_T) < F(w) (`descent`). If max ≤ 0 then min(w* − w) < 0 and the mirror
argument gives F(w − 1_T) < F(w) (`descent_neg`). ∎

**Lemma B (bond refinement; proved; count in Lean `cut_component_le`).** If G^∨ is connected and some Whitehead
automorphism with multiplier a has δ = cut(S) − deg(a) < 0 (S = inv(A ∪ {a}) ∋ a⁻¹, ∌ a), then some S* with the same
multiplier has δ* ≤ δ and is a bond (both sides induce connected subgraphs): take the component S₁ of a⁻¹ in G^∨[S]
(no edges from S₁ to S ∖ S₁, so cut(S₁) ≤ cut(S)) and add to it every component of G^∨[S̄₁] other than the one of a (each
is joined only to S₁, so adding it does not increase the cut); the result and its complement are connected. ∎ (Round 49 observed empirically that reducing dual cuts were always bonds;
Lemma B shows a reducing bond always exists.) So **Lemma D applies to every diagram whose dual reading is not
Whitehead-minimal** (G^∨ connected).

**Theorem F (proved, modulo Rounds 46–47's Lemmas R, A and Round 49's Lemma D).** Let (Σ; α, β) be a genus-g diagram
whose α-reading is cyclically reduced and whose dual graph is connected. If β_j is not a shortest member of its meridian
family (some c ∈ 𝓜_j has |c ∩ α| < |β_j ∩ α|), then the diagram has a β-wave, or a Lemma D curve c′ ∈ 𝓜_j disjoint
from β_j with |c′ ∩ α| < |β_j ∩ α| — a ≤ (g − 1)-conjugate step that replaces r_j by a shorter meridian word and lowers
|R|. Consequently:
1. in a diagram without β-waves, a β_j that is not a shortest member of 𝓜_j is replaced by a shorter member of 𝓜_j by
   one Lemma D step; repeating, either a β-wave appears or β_j reaches a shortest member of its family: **Lemma D
   handles every meridian family down to its shortest members** (a wave at β_j is the special case Lemma W);
2. (Corollary F′) for a diagram with Whitehead-minimal reading R (so no α-side wave, by Whitehead's cut vertex lemma)
   and connected dual graph: it has no wave and no Lemma D curve **iff** its dual reading is Whitehead-minimal ("doubly
   minimal", Round 49) **iff** every β_j is a shortest member of its meridian family 𝓜_j. D3 at an orbit is the
   statement that some minimal representative has a diagram in which some β_j is not the shortest meridian of its
   family.

*Proof.* If the dual reading has a loop (an α-arc of S′ with both ends on one hole) the arc is essential (α-readings are
cyclically reduced, so there are no bigons), i.e. a β-wave (Lemma W ⊂ Lemma D). Otherwise |R| = F(0) for β_j's family
landscape. A shorter member c gives a diagram with |R_c| = |R| − |β_j ∩ α| + |c ∩ α| < |R| = F(0), and |R_c| ≥ F(w_c)
(the reduced reading is never longer than the geometric one), so F(0) > F(w_c) ≥ min F: 0 is not a minimiser, and by F.2 some (A, c^{±1}) with A ⊆ {a_i^{±1}, i ≠ j} strictly lowers the
dual length. By Lemma B a bond with the same multiplier c and δ* < 0 exists; by Round 49's bond criterion it is a simple
closed curve of S′ separating J_j⁺ from J_j⁻ with |c′ ∩ α| = |β_j ∩ α| + δ*, and Lemma D replaces β_j by it (c′ ∈ 𝓜_j by
Lemma R). Corollary F′: the Whitehead automorphisms with multiplier a_j^{±1} are exactly the family moves of 𝓜_j, so
"no family move lowers any F_j" is Whitehead-minimality of R^∨; by F.2 this is "0 minimises every F_j". ∎

### 3.1 Computed landscapes (computed; `experiments/round50_thick_family.py`, `results/round50_thick_family.txt`)

`round50_thick_family.py DUAL --box 3` evaluates F_j(u) = |θ_u(R^∨)| (free + cyclic reduction, images built by free
reduction) for each j, the best subset step, the steepest descent, the minimum over the box [−3, 3]⁴ and the number of
box points violating the descent property of F.2 (a non-minimal point without a strictly descending subset step):

| diagram (dual reading) | β₁ | β₂ | β₃ | violations |
|---|---|---|---|---|
| O\* (xZZyz, zXXZyyzX, ZYYzYYzzX) | shortest (22) | shortest (22) | 22 → 16 → 15, \|β₃ ∩ α\| 10 → 3 | 0 |
| U₂₄ (zxZyz, XZXZyzyzX, ZYZYYZYzXZ) | shortest (24) | shortest (24) | 24 → 18 → 15, \|β₃ ∩ α\| 12 → 3 | 0 |
| U₂₆ (xzYZXzy, zyyZXyZXYZx, zyyZXXzy) | 26 → 24 | 26 → 24 | 26 → 20, \|β₃ ∩ α\| 10 → 4 | 0 |
| Round 47's (xz, xYxx, yzzzz), dual (yyyx, Yz, xzzzz) | shortest | shortest | shortest | 0 |
| w1, w2, w4 (non-S³) | shortest | shortest | shortest | 0 |

O\* and U₂₄ descend to the **same** reading (dual (xy, XZXyyZX, YYzYYX)): their β₃ are two meridian curves of one knot
exterior M₃ (Round 49 §4.2) and both descend to the same shortest meridian with |β₃ ∩ α| = 3. The doubly minimal
diagrams (Round 47's example; w1, w2, w4) have all three landscapes minimal at 0, as Corollary F′ says. 0 violations
of F.2 in 7 × 3 × 7⁴ box points (a numerical check of the proof).

### 3.2 Meridian-slide search with r₁, r₂ fixed (computed; `round50_thick_merid --merid`, `results/round50_thick_merid_O.txt`)

Breadth-first search over r₃′ with (r₁, r₂) = (xYYZY, xZZyZZy) fixed, moves r₃′ ← cyc(rot(r₃′)·rot(r_j)^{±1}) (j = 1, 2:
slides of β₃ over β₁, β₂ on the algebraic side), every new orbit tested with Round 46's exact thickenability test.
Cap |r₃′| ≤ 12: 2,734 states, 2,084 orbits, **17 geometric orbits** (all S³: each is in the m ≤ 24 table), the same
17 with `--geoonly` (370 states). They include O\* (m = 22), U₂₄ (m = 24, depth 2), the family minimum (x, yZ,
xYYZYYzyzzyz) (m = 15, r₃′ = YYz) and (x, xYYZ, xZyyzzyz) (m = 13, r₃′ = zzXy, the orbit both O\* and U₂₄ reach by
M3 steps). No geometric orbit with m ≥ 25 appears within this cap; larger caps were not run (time).

## 4. Lean (no `sorry`, no `native_decide`)

* `lean/ACResearch/Round50/ThickFamily.lean` (the arithmetic core of §3): `exch_abs` (x < y ⇒ |e + x + 1| + |e + y − 1|
  ≤ |e + x| + |e + y|), `term_exchange`, **`exchange`** (F(u + 1_T) + F(v − 1_T) ≤ F(u) + F(v) for T = argmax(v − u), any
  list of gap terms on ℤ⁴), **`descent`** (if F(v − 1_T) > F(v) then F(u + 1_T) < F(u)), `term_exchange_neg`,
  `exchange_neg`, **`descent_neg`** (mirror), **`closer`** (v − 1_T is ℓ¹-closer to u), **`cut_component_le`** (Lemma B's
  count: a component of a cut side has cut value ≤ the cut, on edge multisets of six holes). `#print axioms`: all
  [propext, Classical.choice, Quot.sound].
* `lean/ACResearch/Round50/ThickAC26.lean`: `run_cert26 : run u26 cert_u26 = final_u26` (by `decide`),
  `final_is_basis`, **`u26_ac : Relation.ReflTransGen Step u26 [x, y, z]`** (U₂₆ is AC-trivial). `#print axioms`:
  `run_reach`, `run_cert26`, `u26_ac`: [propext, Classical.choice]; `final_is_basis`: [propext].
* Compiled with `lake env lean` (7.9 s and 2.5 s). Not in Lean: the topology (Lemmas R, A, D, F.1, the bond criterion),
  the reduction of F.2 to the finite statement (the existence of a closest minimiser), the enumeration, wave-freeness,
  the non-triviality certificates.

## 5. Walks (Q3; computed, bounded)

* **Exact test of the states not covered by Round 49's table lookup** (`merid --stest`, `results/round50_thick_walk_stest.txt`):
  Round 49's C4 = (xxxxyXy, xyyyxYY) slack-5 checkpoint (278,406 states, cap 20) has 115 separable states and AK3 =
  (xxxYYYY, xyxYXY) slack 5 (148,128 states, cap 19) has 389; **none is thickenable** (all have a one-letter relator;
  no state has a cut vertex). The 2-connected states (with or without a one-letter relator) were already covered by
  Round 49's lookup in the m ≤ 24 table (0 S³ hits). So **no discovered state of either checkpoint is the reading of a
  genus-3 diagram of S³**; this removes nothing (a hit would remove the candidate as a *stable* counterexample only).
* **Not done this round (time):** resuming the C4 and AK3 slack-5 walks (both stopped by their time limits in Round 49,
  queue heads 222,301 / 54,737) and the F₃_R107 walks at slack 5–6. The L26 table now allows lookups up to total length
  26, i.e. slack up to 11 for C4.

## 6. Assessment and leads

* The thickenability programme (Lackenby) reduces "this candidate is not a genus-3 Heegaard reading of S³" to finite,
  certified computations, and with M3/D3 now verified to m = 26 the geometric route never produces an AC-hard S³
  diagram there. Nothing here bears on the AC-triviality of AK(3) or the genus-2 candidates themselves: a disproof
  through this route would need a genus-3 diagram of S³ whose reading is not AC-trivial, and every such reading we
  have met descends monotonically.
* Theorem F localises the remaining question: an M3/D3 obstruction must be an S³ orbit in all of whose minimal diagrams
  **every β-curve is a shortest meridian of its family** (doubly-minimal-only). Doubly minimal wave-free-only
  orbits are common (895 at m = 25–26) but so far only with non-trivial groups.
* **Conjecture D3∞ (conjectured; data m ≤ 26).** Every S³ orbit other than the basis has a minimal diagram in which
  some β-curve is not a shortest meridian of its family (equivalently, Corollary F′: a minimal diagram with a wave or a
  Lemma D curve). By Round 49's D3 ⇒ M3 it would make every genus-3 S³ reading AC-trivial through monotone
  ≤ 2-conjugate steps, i.e. the genus-3 thickenability route could never produce an AC counterexample. It cannot be
  sharpened to single diagrams: doubly minimal S³ *diagrams* exist (Round 49: 46 at m ≤ 24, e.g. in the orbit
  (x, yZ, xY⁵z⁴)), but always next to diagrams with waves; and doubly-minimal-only orbits are common (§2.5) but, up to
  m = 26, never S³.
* Leads for Round 51:
  1. **Attack or refute D3∞.** Generate doubly-minimal-only orbits beyond m = 26 directly (pairs (R, R^∨) of mutually
     Whitehead-minimal readings, e.g. a dual-side enumeration on the skeleta of §2.1) and certify their groups; and look
     for the reason why none is S³ up to m = 26 (in a doubly minimal S³ diagram every knot K_j would be drawn with a
     shortest meridian β_j relative to the other two curves — compare with Gordon–Luecke and thin position).
  2. **Meridians of other knots.** Theorem F reduces every meridian family to its shortest members; draw genus-3
     diagrams of tunnel-number-one knots (twisted torus knots, (−2, 3, 2n + 1) pretzels) with the *shortest* meridian
     and test whether β₁, β₂ (the tunnel system) can also be family-shortest — the only way such a knot could yield a
     D3 counterexample.
  3. **Walks with the L26 table:** resume C4/AK3 at slack 5–6 and F₃_R107, looking up states up to total length 26;
     run `pslqroot` (root solving) on the NONE rows of earlier rounds.

## 7. Reproduction (main commands; full list `experiments/round50_thick_runs.sh`)

```
g++ -O2 -std=c++17 -o g3w experiments/round48_thick_g3w.cpp
g++ -O2 -std=c++17 -o merid experiments/round50_thick_merid.cpp
g++ -O2 -std=c++17 -o pslqroot experiments/round50_thick_pslqroot.cpp
nice -n 10 bash -c 'ulimit -v 3000000; ./g3w --enum 26 L26'                         # section 2.1, 1,823 s
./pslq 61 11 --trace < wf2526.tsv > ps61tr.txt                                      # section 2.2
./m3s --steps class24_final.txt --show 2 < unk557.txt ; python3 -I -B experiments/round49_thick_transport.py ...
./pslqroot 61 < rest5.tsv > psroot5.txt                                             # the last five orbits
python3 -I -B experiments/round48_thick_permcheck.py certificates/round50_thick_nontrivial_m25_26.json
./g3w --classify L26.orbits.tsv L26.wave_samples.tsv NONTRIV_final.txt TRIV.txt > class26f.txt   # section 2.3
echo "U26 xYYZXZy,xyzyyXzYz,xyxYYZXzYz" | ./merid --dtest                           # Lemma D test (section 2.4)
./merid --dtest < wf_sorted.keys > wfscan.txt                                     # scan of section 2.5
python3 -I -B experiments/round24_coordinator_acverify.py certificates/round50_thick_ac_U26.json
python3 -I -B experiments/round50_thick_family.py xZZyz,zXXZyyzX,ZYYzYYzzX --box 3   # landscapes (section 3.4)
echo "O xYYZY,xZZyZZy,xYzzXZXyzy" | ./merid --merid --cap 12 --maxstates 200000 --geoonly --out og12.tsv
./merid --stest C4_s5.ckpt --every 100000                                           # section 5
cd lean && lake env lean ACResearch/Round50/ThickFamily.lean && lake env lean ACResearch/Round50/ThickAC26.lean
```

Second checks: m ≤ 24 rows of the enumeration byte-identical to Round 49's table; every certificate re-checked by
`round48_thick_permcheck.py` (11,303/11,303); classification m ≤ 24 summary identical to Round 49, 0 inconsistencies;
U₂₆ wave-free by four tests (one independent Python implementation), its AC path by `acverify` and Lean; Theorem F's
arithmetic in Lean and numerically (0 violations of F.2 on 7 × 3 box landscapes).

## 8. Files

* `research/round-50-thick.md` (this report).
* `experiments/round50_thick_merid.cpp` (copy of `round48_thick_g3w.cpp` + modes `--dtest`, `--merid`, `--stest`),
  `experiments/round50_thick_pslqroot.cpp` (PSL(2,p) certificates by root solving), `experiments/round50_thick_family.py`
  (meridian-family landscapes), `experiments/round50_thick_runs.sh` (reproduction).
* `results/round50_thick_enum_L26_summary.json`, `results/round50_thick_enum_L26_m25_26_orbits.tsv.gz` (the 102,523
  new rows; m ≤ 24 rows are Round 49's file), `results/round50_thick_enum_L26_m25_26_wavefree_orbits.tsv.gz` (11,304),
  `results/round50_thick_classify_L26.txt.gz` (+ `_summary.txt`), `results/round50_thick_u26.txt`,
  `results/round50_thick_family.txt`, `results/round50_thick_dtest.txt` (+ `_dtest_wfonly.txt.gz`, per-orbit lines),
  `results/round50_thick_merid_O.txt`,
  `results/round50_thick_walk_stest.txt`.
* `certificates/round50_thick_nontrivial_m25_26.json` (11,303 permutation certificates),
  `certificates/round50_thick_ac_U26.json` (AC path of U₂₆).
* `lean/ACResearch/Round50/ThickFamily.lean`, `lean/ACResearch/Round50/ThickAC26.lean`.
