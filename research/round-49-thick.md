# Round 49 — track `thick`: W3 fails twice up to m = 24 (both times at the same knot), M3 holds to m = 24, and Lemma D (disc-change descent) replaces waves

**No disproof is claimed.** Nothing in this report removes a candidate, not even as a stable counterexample.

Labels: **Lean** (theorem name), **proved**, **computed** (reproduction command + independent second check),
**conjectured**, **heuristic**, **external** (citation), **open**. Reproduction: §8 and `experiments/round49_thick_runs.sh`.
Notation as in Rounds 47–48: lower case = generator, upper case = inverse; *m* = Whitehead-minimal total length of an
Aut(F₃)-orbit; *S³ orbit* = orbit of readings of genus-3 Heegaard diagrams of S³; *wave-free-only* = every diagram of
every Whitehead-minimal representative is wave-free (HOT waves).

## 0. Results at a glance

| # | statement | label |
|---|---|---|
| 1 | Genus-3 enumeration extended to **m ≤ 24**: 77,403 orbits (m = 23: 20,894; m = 24: 25,248), 97,678,011 traced embeddings, 226,852 det ±1 minimal multiwords, 0 level moves leaving the set, 498 s; the m ≤ 23 part is byte-identical to Round 48's L = 23 table (52,155 rows) | computed |
| 2 | The 12 m = 23 orbits left open in Round 48 all have non-trivial groups (images in PSL(2,11), PSL(2,13)): 9 certificates are **transported along M3 steps** from certified shorter orbits, 3 are direct. They were missed only because none of their generators occurs once in a relator (the PSL(2,p) search then stopped at p = 7) and GAP's list lacked PSL(2,11), PSL(2,13). **All 2,305 wave-free-only m = 23 orbits are non-S³: W3 holds at m = 23** | computed |
| 3 | m = 24: 2,737 wave-free-only orbits; 2,736 have certified non-trivial groups (PSL(2,p) 2,618 + 2, low index 46, transported 68, GAP PSL(2,17) 2; all 2,736 accepted by `round48_thick_permcheck.py`) | computed |
| 4 | **A second counterexample to W3: U₂₄ = (xYYZY, xZZyZZy, xYzyxZZyZXZY), m = 24**, a single minimal representative, all diagrams wave-free (four independent wave tests), trivial group (21-move AC certificate, `acverify` OK, **Lean** `Round49.ThickAC24.u24_ac`), hence S³ (Perelman). It shares r₁, r₂ and the plane skeleton with O\* | computed + Lean + external |
| 5 | Classification of all 77,403 orbits (wave descent + certificates + the two AC certificates): **m = 23: 17,218 S³, 3,676 non-S³; m = 24: 20,707 S³, 4,541 non-S³; 0 unknown, 0 inconsistencies**; m ≤ 22 identical to Round 48 | computed |
| 6 | **M3 holds for m ≤ 24.** The only wave-free-only S³ orbits with m ≤ 24 are O\* and U₂₄, and both have one-conjugate shortening steps (O\*: 22 → 19, 21; U₂₄: 24 → 23, 21, 19) and two-conjugate steps to m = 13 (U₂₄ also 24 → 22 into O\*); every other S³ orbit has a recorded wave move (Lemma W). No S³ orbit without a ≤ 2-conjugate shortening step exists for m ≤ 24 | computed |
| 7 | **Lemma D (disc-change descent):** a simple closed curve in the β-cut sphere that separates J⁺ from J⁻ and meets α fewer than |r_j| times replaces β_j and gives a ≤ (g − 1)-conjugate step that lowers the length; a β-wave is the special case c = a₁ ∪ τ (Round 47's Lemma W). A bond cut of the dual Whitehead graph with δ < 0 provides such a curve (planar duality). Hence **D3 ⇒ M3**, where D3 (weaker than W3) asks for one diagram with a dual bond reduction | proved (modulo Round 46/47 externals); hole count **Lean** `lemmaD_count` |
| 8 | **O\* and U₂₄ are explained by Lemma D:** their dual readings (22 and 24 letters) are not Whitehead-minimal; the first reduction is a 3 \| 3 bond cut with δ = −6 that is not a wave, and it is exactly the two-conjugate step r₃ ← zzXy (O\*) / r₃ ← YxZZyZ (U₂₄). Dual Whitehead paths 22 → 16 → 14 → 11 → 10 → 9 and 24 → 18 → 14 → 12 → 11 → 10 → 9, no cut vertex at any stage; the last dual reading has a one-letter word: an explicit destabilising pair | computed + proved (Lemma D) |
| 9 | **O\* and U₂₄ are two meridian curves of one knot.** Their common pair (r₁, r₂) = (xYYZY, xZZyZZy) spans the exterior of a knot K₃ with π₁ = ⟨y, z \| yzyyZZyZZy⟩ and Δ = L(−t) (Lehmer); in this group r₃ reduces to zY² (O\*) and y³Z² (U₂₄). By Norwood + Whitten + Gordon–Luecke both are meridians of the same prime knot; for fixed (β₁, β₂) the S³ completions differ only in the meridian word, and the M3 steps at O\*, U₂₄ are shorter meridian words. K₃ is plausibly the (−2, 3, 7) pretzel knot | proved (standard) + computed + external + **Lean** (`ostar_tietze`, `u24_tietze`, `ostar_ac_via_knot`); identification heuristic |
| 10 | Weight family on the shared skeleton: (k = 1, 2) give O\*, U₂₄; k = 3, 4 give wave-free-only orbits K₂₆, K₂₇ with non-trivial groups (PSL(2,29), PSL(2,5)); no infinite family found | computed |
| 11 | Lemma D scan of all 318 S³ orbits (m ≤ 24) with a wave-free diagram: 13,279/13,279 waved diagrams and 1,108/1,154 wave-free diagrams have a dual bond reduction; 46 wave-free diagrams (26 orbits) are doubly minimal, but every such orbit also has waved diagrams: D3 holds for m ≤ 24, the per-diagram version does not | computed |
| 12 | Stabilised walks with the S³ table as lookup: C4 slack 5 (cap 20): 278,406 states, incomplete, **0 S³ hits**; AK3 slack 5 (cap 19): 148,128 states, incomplete, **0 S³ hits**. Nothing removed, not even stably | computed (bounded) |

## 1. Questions and answers

1. *M3 without W3.* Enumerated m = 23–24 completely, certified every wave-free-only orbit (§2), classified everything
   (§2.4) and tested one- and two-conjugate steps at every wave-free-only S³ orbit (§2.5). There are exactly two such
   orbits with m ≤ 24, O\* (m = 22) and U₂₄ (m = 24), and both have one-conjugate shortening steps. **No obstruction to
   monotone descent exists for m ≤ 24.** A wider class of moves that covers both W3 counterexamples is Lemma D (§3):
   single β-disc changes along bond cuts of the dual Whitehead graph. M3 now follows from D3, which holds for m ≤ 24.
2. *Structure of O\*.* Its destabilisation is explicit on the β side: five dual Whitehead reductions along bond cuts
   (none a wave, no cut vertex) take the dual reading from 22 to 9 letters and end in a one-letter dual word, i.e. a
   β-disc meeting an α-curve once (§4). The first reduction is the M3 step itself, read through Lemma D. U₂₄ has the
   same anatomy. The shared pair (r₁, r₂) spans the exterior of a knot K₃ (π₁ = ⟨y, z | yzyyZZyZZy⟩, Δ = L(−t),
   plausibly the (−2, 3, 7) pretzel knot), and **O\* and U₂₄ are two meridian curves of this one knot** (Norwood +
   Whitten + Gordon–Luecke); in π₁(K₃) their third relators are zY² and y³Z² (§4.2). For fixed curves (β₁, β₂) the S³
   completions differ only in the meridian word (r₃ ↦ w r₃^{±1} w⁻¹·n, n ∈ ⟨⟨r₁, r₂⟩⟩), and the M3 steps at O\*, U₂₄ are
   exactly such replacements by shorter meridian words. The naive weight family on the shared skeleton stops after
   k = 2 (§4.4); an infinite family of wave-free-only S³ orbits is open.
3. *Walks against the S³ table.* C4 (slack 5) and AK3 (slack 5) were walked with every discovered state looked up
   in the 64,900-key S³ table: no hit (§6). Bounded and partial; nothing is removed.

## 2. Genus 3 to m = 24 (computed)

### 2.1 Enumeration (`round48_thick_g3w --enum 24`, unchanged engine)

97,678,011 traces, 1,261 two-connected skeleta, 2,062,280 balanced weight vectors (334,755 minimal), 14,184,681
three-curve systems, **226,852** det ±1 minimal multiwords in **77,403** orbits, 0 level moves leaving the set, 498 s,
417 MB. Rows with m ≤ 23 are byte-identical (after sorting) to Round 48's `results/round48_thick_enum_L23_orbits.tsv.gz`
(52,155 rows). The genus-generic second implementation (`round48_thick_g4w`, G = 3) was **not** rerun at L = 24 (time);
the second checks at m = 23–24 are the certificate checker, the wave-move re-check (§2.4) and the m ≤ 23 identity. New level:

| m | orbits | embeddings | wave-free emb. | orbits with a wave-free emb. | wave-free-only | π-descend | has (4,1) | only (3,2) | only (2,3) |
|---|---|---|---|---|---|---|---|---|---|
| 23 | 20,894 | 157,291 | 22,042 | 2,627 | 2,305 | 16,547 | 18,157 | 368 | 23 |
| 24 | 25,248 | 134,682 | 17,536 | 3,004 | 2,737 | 19,786 | 21,872 | 565 | 25 |

### 2.2 m = 23: the 12 open orbits (computed; `certificates/round49_thick_nontrivial_m23_rest.json`)

* `round49_thick_m3s` (new, §2.5) applied to the 12 found, for 9 of them, a one- or two-conjugate step to a
  *certified non-trivial* orbit of m = 19–22 (wave-free-only, certificate in `certificates/round48_thick_nontrivial_m19_22.json`).
  `experiments/round49_thick_transport.py` (new, independent Python) then composes: the step (same normal closure), a
  Whitehead minimisation and level-set search with the automorphism Φ tracked (new triple → target key), the target's
  permutation certificate ρ, and the level-set automorphism Ψ (source → step frame); the certificate of the source is
  ρ∘Φ∘Ψ on x, y, z, **checked directly on the source relators** (9/9; then `round48_thick_permcheck.py` 9/9). Images:
  PSL(2,11) (7), PSL(2,13) (2).
* The other 3 (no step at all into the table): GAP `GQuotients` onto PSL(2,11) for two; `round48_thick_pslq 13 13`
  (three-generator branch, p ≤ 13) for xyXyXy,xxYZYzYZ,xxZZyzyZZ. Checked by permcheck (3/3).
* Why Round 48 missed them: none of their generators occurs exactly once in a relator, so `pslq 61 7` searched
  PSL(2,p) only for p ≤ 7 on them, and the GAP pass's group list started at PSL(2,8).
* With Round 48's 2,293: **all 2,305 wave-free-only orbits at m = 23 have certified non-trivial groups**, so W3 holds at
  m = 23 and O\* is still the only W3 counterexample with m ≤ 23 (computed).

### 2.3 m = 24: certificates (computed; `certificates/round49_thick_nontrivial_m24.json`)

| stage | certified | method |
|---|---|---|
| `pslq 61 11 --trace` (all 2,737) | 2,618 | PSL(2,p), p ≤ 61 (p = 5: 729, 7: 606, 11: 402, 13: 351, 17: 265, 29: 130, …) |
| `lowidx 8` (119 left) | 46 | degree 6–8 actions |
| `m3s` steps + `transport` (73 left) | 68 | transported PSL(2,p) / PSL(2,16), PSL(2,25) images (p up to 239) |
| `pslq 401 13 --trace --pmin 32` | 2 | PSL(2,113) |
| GAP `GQuotients` | 2 | PSL(2,17) |
| left | **1 = U₂₄** | trivial group (§2.6) |

All 2,736 certificates are accepted by `round48_thick_permcheck.py`.

### 2.4 Classification (computed; `results/round49_thick_classify_L24.txt.gz`)

`g3w --classify L24.orbits.tsv L24.wave_samples.tsv NONTRIVIAL TRIVIAL` with all certified keys (Rounds 47–49) and the
trivial keys O\*, U₂₄: **0 inconsistencies, 0 wave targets outside the table**, m ≤ 22 identical to Round 48.
**Every recorded wave move at m = 23–24 re-checked** (`g3w --wavechk`, `results/round49_thick_wavechk_m23_24.txt`):
69,233 moves (40,029 of type (4,1), 6,061 (2,3), 23,143 (3,2)); each new triple is strictly shorter, has det ±1, is
geometric (Round 46's exact test) and, for type (4,1), is a π-reduction: **0 failures** (m ≤ 22 was checked in Round 48).

| m | orbits | S³ | of which π-stuck | S³ with a (4,1) wave | S³ wave-free-only | non-S³ | of which wave-free-only | unknown |
|---|---|---|---|---|---|---|---|---|
| ≤ 22 | 31,261 | 26,975 | 1,120 | 26,221 | 1 (O\*) | 4,286 | 2,952 | 0 |
| 23 | 20,894 | 17,218 | 671 | 16,842 | 0 | 3,676 | 2,305 | 0 |
| 24 | 25,248 | 20,707 | 921 | 20,172 | **1 (U₂₄)** | 4,541 | 2,736 | 0 |
| total | 77,403 | **64,900** | | | 2 | **12,503** | 7,993 | 0 |

### 2.5 M3 at the wave-free-only orbits (computed; `experiments/round49_thick_m3s.cpp`)

`m3s --steps TABLE` lists, at every member of the Whitehead level set, every one-conjugate step
r_i ← cyc(rot(r_i)·rot(r_j)^{±1}) and every two-conjugate step r_i ← cyc(rot(w)·rot(r_l)^{±1}) with
w = cyc(rot(r_i)·rot(r_j)^{±1}) (any length of w), Whitehead-minimises the result and keeps it if the minimal length drops;
targets are classified through the table (S3 / NONS3 / BASIS / SEP± / OUT = not a table orbit). Results:

| orbit | m | one-conjugate targets | two-conjugate targets | M3 step |
|---|---|---|---|---|
| O\* | 22 | S³ ×2 (m′ = 19, 21) | S³ ×5 (down to m′ = 13), OUT ×33 | **yes** |
| U₂₄ | 24 | S³ ×3 (m′ = 23, 21, 19) | S³ ×7 (down to 13, one of them **into O\***), OUT ×111 | **yes** |
| the 12 open m = 23 orbits | 23 | NONS3 or none | NONS3, OUT or none | — (non-S³) |
| the 72 then-uncertified m = 24 orbits other than U₂₄ | 24 | NONS3 for 66, none for 6 | NONS3 for 68 in all, none for 4 | — (non-S³) |

Consistency: no step from any of the other 84 orbits (all certified non-S³) lands in an S³ orbit. Every S³ step at O\* and
U₂₄ changes r₃ only (cf. §4.2). Examples: O\*: new r₃ = xYzzXZY = cyc(r₃·rot2(r₁)) (Round 48's step, m′ = 19); U₂₄: new
r₃ = xZZyZXZYxYYxY = cyc(rot2(r₃)·rot4(r₁)) into the S³ orbit (xYYZ, xZZyZZyy, xxZZyZXYZxY) of m = 23, new
r₃ = zyxZZyZXy = cyc(r₃·r₁⁻¹) into (x, xYYZXzYzz, xYYZYYzzYzz) of m = 21, new r₃ = XZYxYzz = cyc(rot3(r₃)·rot1(r₂⁻¹)) into
Round 48's m = 19 target, and the two-conjugate new r₃ = ZXyzyxYzzX into **O\*** itself (24 → 22). All steps:
`results/round49_thick_m3steps.txt`.

**M3 for m ≤ 24 (computed):** every S³ orbit with m ≤ 24 other than O\*, U₂₄ has a recorded wave move into a shorter S³
orbit / the basis / a π-descending separable triple, or π-descends (Lemma W: ≤ 2 conjugates); O\* and U₂₄ have the
one-conjugate steps above. By induction on m every S³ orbit with m ≤ 24 reaches the basis through S³ orbits of strictly
decreasing m by ≤ 2-conjugate steps. **The first S³ orbit with no ≤ 2-conjugate shortening step, if any, has m ≥ 25.**

### 2.6 U₂₄, the second counterexample to W3 (computed; `certificates/round49_thick_ac_U24.json`)

* U₂₄ = (xYYZY, xZZyZZy, xYzyxZZyZXZY), m = 24, det −1, Whitehead level set of size 1, R46 exact test THICKENABLE,
  π-descent STUCK (`g3w --orbit`).
* **Wave-free-only (four tests):** enumeration (`g3w --enum 24`: 2 embeddings, both wave-free); R46's exact embedding
  enumerator `g3w --wavefree` (level set 1, 1 embedding up to symmetry, wave-free); Round 47's independent
  `round47_thick_wavecheck.py` on the witness (24 arcs, 20 faces, no distinguished domain on either side: WAVE_FREE);
  `g3w --wavewit` (WAVE_FREE). Witness: `pairs=1:2.2:2.4:1.6:2.7:1.8:2.9:1.10:4.11:2.12:2.13:2.14:3
  rot=2,4,0|6,8,10|12,1,16,14|13,18,7,20,3|19,15,22,9|21,11,23,17,5 t=4,3,9`; dual reading (zyZxz, XZXXzyzyZ, ZXzYZYYZYZ).
* **Trivial group:** `round47_thick_acpath.py` (cap 24, 1,028 nodes) finds a 21-move AC certificate to (Y, Z, X), accepted
  by `round24_coordinator_acverify.py` and checked in Lean (`ACResearch.Round49.ThickAC24.u24_ac`, by `decide`).
  So U₂₄ is S³ (external: Perelman). g3w's own monotone search also closes (412 states).
* It is the only wave-free-only S³ orbit at m = 24 (§2.3), so **O\* and U₂₄ are the only W3 counterexamples with m ≤ 24**.

## 3. Lemma D: disc-change descent (proved, modulo Round 46/47's externals)

Setting: a genus-g Heegaard diagram (Σ; α, β) of a closed 3-manifold, reading R = (r₁, …, r_g) (β-curves read in the
α-discs; |r_j| = |β_j ∩ α|). Cut Σ along β: S′ is a sphere with 2g holes J^±; α ∩ S′ is a family of arcs. Let G^∨ be the
plane graph with the holes as vertices and these arcs as edges (it is the Whitehead graph of the *dual* reading R^∨, the
α-curves read in the β-discs; deg J^± = |r_j|).

**Lemma D.** Let c ⊂ S′ be a simple closed curve that separates J⁺ from J⁻, and let G | G′ be the hole sets of its two
sides (J⁻ ∈ G). If |c ∩ α| < |r_j|, then (Σ; α, β′) with β′ = β with β_j replaced by c is a Heegaard diagram of the same
manifold, and its reading R′ replaces r_j by the word read along c, which has length |c ∩ α| and is, up to conjugacy, a
product of r_j^{±1} with min(|G|, |G′|) − 1 ≤ g − 1 conjugates of the other relators^{±1}. So |R′| < |R|, and the
minimal length of the orbit of R′ is < |R|.

*Proof.* Lemma R (Round 47 §4.3: a curve of S′ separating J⁺ from J⁻ completes the other β-curves to a disc system of
H_β; it uses only that H_β is a handlebody) gives the new disc system, so the manifold H_α ∪ H_β is unchanged. Lemma A
(Round 47: the reading of a curve of S′ is a product of one conjugate of r_h^{±1} per hole h on either side) gives the
algebra; the side containing fewer holes contributes r_j^{∓1} (its J-hole) and min(|G|, |G′|) − 1 other conjugates;
|G| + |G′| = 2g gives ≤ g − 1 (**Lean** `Round49.ThickAC24.lemmaD_count`, `lemmaD_count_g3`). ∎

**Bond criterion (proved).** Let S be a set of holes with J⁻ ∈ S ∌ J⁺. If G^∨ is connected and S and its complement S̄
both induce connected subgraphs of G^∨, the edge set E(S, S̄) is a bond of the plane graph G^∨, so its dual edges form a
simple cycle of the dual graph: a simple closed curve c ⊂ S′ that crosses each edge of E(S, S̄) once and no other edge
and separates S from S̄. Then |c ∩ α| = cut(S). In Whitehead terms: the Whitehead automorphism (A, a) of the dual
reading with a = J⁺, S = inv(A ∪ {a}) changes the dual length by δ = cut(S) − deg(a); **δ < 0 and S a bond ⇒ Lemma D
applies with |R′| = |R| + δ.** (`experiments/round49_thick_dualcheck.py` tests this on any diagram.)

* **Lemma W is the special case c = a₁ ∪ τ** (a β-wave τ in a domain with both ends on J⁺; |c ∩ α| = |u| < |r_j|). In
  particular a diagram with a β-wave has a non-minimal dual reading; the converse fails (O\*, U₂₄).
* **D3 ⇒ M3 (proved, as Round 47's Corollary).** D3: *every S³ orbit other than the basis has a Whitehead-minimal
  representative with a diagram carrying a curve c as in Lemma D* (e.g. a dual bond cut with δ < 0). Induction on m;
  α-side Whitehead moves after each step; separable readings by Round 47's Lemma 2′. W3 ⇒ D3, and D3 holds for m ≤ 24
  (computed: W3 except at O\*, U₂₄, and bond cuts with δ = −6 there).
* **Lemma D scan (computed; `results/round49_thick_lemmaD_scan.txt`).** All 318 S³ orbits with m ≤ 24 that have a
  wave-free diagram: `g3w --wavefree --wavelist` lists 14,433 diagrams (all level-set members), and
  `round49_thick_dualcheck.py --byorbit` tests each. Every one of the 13,279 diagrams *with* a wave has a dual bond
  reduction (as Lemma W ⊂ Lemma D predicts); of the 1,154 wave-free diagrams, 1,108 have a dual bond reduction and **46
  are doubly minimal** (dual reading Whitehead-minimal: no Lemma D curve at all); no reducing dual cut is ever a non-bond.
  The 46 lie in 26 orbits; in 19 orbits every wave-free diagram is doubly minimal (e.g. (x, yZ, xY^k z^{k−1}) for
  k = 5, …, 10, and (xY, xYYYYZ, xxxyXzxxzyxxz)), but all 26 have other diagrams with waves. So Lemma D does not apply
  to every diagram, but **D3 holds for m ≤ 24**: every S³ orbit has a diagram with a wave or a dual bond reduction
  (O\* and U₂₄: their only diagrams have one).
* What a counterexample to M3 through geometry would now need: an S³ orbit all of whose minimal diagrams admit no
  length-reducing single β-disc change — in particular no wave and no dual bond reduction. Doubly minimal wave-free
  diagrams exist (Round 47: (xz, xYxx, yzzzz) with dual (yyyx, Yz, xzzzz), m = 11) but so far never as the only diagrams
  of an S³ orbit.

## 4. The structure of O\* and U₂₄ (computed unless stated)

### 4.1 The destabilisation of O\*, explicitly (on the β side)

Dual reading of O\*'s diagram: (xZZyz, zXXZyyzX, ZYYzYYzzX), 22 letters (the `--wavefree` witness in
`results/round49_thick_dual_ostar_u24.txt` is the mirror diagram, words reversed, with the same path lengths),
β-side Whitehead graph 2-connected (no β-wave). Its reducing Whitehead automorphisms with a bond cut (`round49_thick_dualcheck.py`):
δ = −6 for ({X, x}, z) (cut {X, x, Z} | {z, y, Y}, 4 edges; deg z = 10) and for ({Y, y}, Z); δ = −3, −1 for others.
A greedy dual reduction (`round49_thick_dualcheck.py --path`; each step's δ is asserted equal to the actual change):

| step | Whitehead (A, a) | dual reading | length | cut vertex? |
|---|---|---|---|---|
| 0 | — | xZZyz, zXXZyyzX, ZYYzYYzzX | 22 | no |
| 1 | ({X, x}, z): x ↦ Zxz | xZy, XXyyXz, YYzYYzX | 16 | no |
| 2 | ({z}, x) | Zy, XyyXz, YYzxYYz | 14 | no |
| 3 | ({x, z}, y) | Z, XyXz, YzyxYz | 11 | no |
| 4 | ({x}, y) | Z, YXXz, Yzyxz | 10 | no |
| 5 | ({y}, z) | Z, YXX, Yzyzx | 9 | no |

Every step is a bond cut (checked), so by Lemma D each is a single β-disc change; none is a wave (no cut vertex). The
final dual word **Z** says that α₁ meets the new disc system in a single point, on the disc dual to z: **a
destabilising pair**, and ∂N(D_α₁ ∪ D′_z) is the reducing sphere (Waldhausen). The final dual orbit is (x, yZZ, xYxzy)
(m = 9), as Round 48 found. Step 1 read on the α side is the M3 two-conjugate step r₃ ← zzXy (O\* → (xYYZY, xZZyZZy,
zzXy), length 16, minimal length 13): the cut contains x and X, so the new β₃ is β₃ banded with β₁ on both sides
(conjugates of r₁ and r₁⁻¹), a (3,2)-shaped move whose curve is not a₁ ∪ τ.

U₂₄: dual (zyZxz, XZXXzyzyZ, ZXzYZYYZYZ), bond cuts with δ = −6 ({Y, y}, z) and ({X, x}, Z); dual path
24 → 18 → 14 → 12 → 11 → 10 → 9, no cut vertex at any stage, final dual (x, yZy, ZYXzX) with the one-letter word x.
The first step is the two-conjugate step r₃ ← YxZZyZ (24 → 18; minimal length 13, the same orbit (x, xYYZ, xZyyzzyz)
that O\* reaches).

### 4.2 The common two-handle part: one knot, two meridian curves

* **Knots inside a genus-3 S³ diagram (proved, standard).** For a genus-3 Heegaard diagram (Σ; α, β) of S³ and
  {i, j, k} = {1, 2, 3}, M_k = H_α ∪ (2-handles along β_i, β_j) has torus boundary (β_i ∪ β_j is part of a complete disc
  system, so Σ surgered along it is a torus), and the 2-handle along β_k together with the 3-ball is a solid torus V_k
  with meridian β_k. So M_k is the exterior of the knot K_k = core(V_k) ⊂ S³, π₁(M_k) = ⟨x, y, z | r_i, r_j⟩, and r_k
  represents the meridian of K_k.
* **O\* and U₂₄ (computed; `experiments/round49_thick_alexander.py`, `results/round49_thick_alexander.txt`).** They have
  literally the same r₁ = xYYZY, r₂ = xZZyZZy. Eliminating x = yzyy (from r₁): π₁(M₃) = G = ⟨y, z | yzyyZZyZZy⟩,
  abelianisation y ↦ t³, z ↦ t⁵, Alexander polynomial **Δ_{K₃} = t¹⁰ − t⁹ + t⁷ − t⁶ + t⁵ − t⁴ + t³ − t + 1 = L(−t)**
  (L Lehmer's polynomial; degree 10, so K₃ is non-trivial of genus ≥ 5). The third relators, after x ↦ yzyy and cyclic
  reduction in F(y, z): **O\*: r₃ ↦ zY²; U₂₄: r₃ ↦ y³Z²**. So O\* is ⟨y, z | yzyyZZyZZy, z = y²⟩ after one Tietze move
  (substituting z = y² leaves y⁻¹), U₂₄ is ⟨y, z | yzyyZZyZZy, y³ = z²⟩. Both Tietze moves are realised by explicit AC
  moves, and for O\* the substitution z = y² finishes an AC trivialisation (**Lean** `ostar_tietze`, `u24_tietze`,
  `ostar_ac_via_knot`; `certificates/round49_thick_ac_Ostar_knot.json`, 35 moves, `acverify` OK). The other knots:
  O\*: Δ_{K₁} = t² − t + 1, Δ_{K₂} = 1; U₂₄: Δ_{K₁} = 1, Δ_{K₂} = t² − t + 1.
* **Same knot (proved modulo externals).** G is 2-generated, so K₃ is prime (external: Norwood, Proc. AMS 86 (1982));
  prime knots with isomorphic groups have homeomorphic exteriors (external: Whitten, Topology 26 (1987)); a non-trivial
  knot has the meridian as its only S³ filling slope (external: Gordon–Luecke, JAMS 2 (1989)). Hence **O\* and U₂₄ are
  genus-3 diagrams of one knot K₃ (up to mirror image) with two different meridian curves**, and some automorphism of G
  carries zY² to a conjugate of (y³Z²)^{±1}. Necessary condition, checked (computed): over all 480 homomorphisms G → S₅
  and all 6,480 homomorphisms G → S₆, the cycle types of the images of zY² and y³Z² have identical distributions.
* **Completions of a fixed pair (proved, using Gordon–Luecke).** If (Σ; α; β₁, β₂, β₃) and (Σ; α; β₁, β₂, β₃′) are
  both S³ diagrams and K₃ is non-trivial, then β₃ and β₃′ are both the meridian slope of ∂M₃, hence freely homotopic in
  M₃, so r₃′ = w r₃^{±1} w⁻¹·n in F₃ with n ∈ ⟨⟨r₁, r₂⟩⟩: the two readings differ only in the meridian word, by AC
  moves on r₃ alone. (For a trivial K₃, M₃ is a solid torus with infinitely many S³ slopes.) The M3 / Lemma D steps at
  O\* and U₂₄ are of this kind: the new third relators zzXy (O\*), YxZZyZ (U₂₄) and Round 48's one-conjugate step
  xYzzXZY all reduce in G to the cyclic words zY² resp. y³Z², and U₂₄'s two-conjugate step into O\* keeps r₁, r₂: each
  step replaces the meridian curve by a shorter meridian curve of the same knot exterior.
* Among all 77,403 orbits with m ≤ 24, exactly two have canonical keys beginning with the pair (xYYZY, xZZyZZy): O\* and
  U₂₄ (computed, `results/round49_thick_classify_L24.txt.gz`). Further meridian curves of the same pair, if any, are
  longer or have other canonical forms.
* **Knot scan of the whole S³ table (computed; `experiments/round49_thick_knotscan.py`,
  `results/round49_thick_knotscan.txt.gz`; second check: the sympy implementation of `round49_thick_alexander.py` on
  900 knots of 300 random orbits, 0 mismatches).** The 64,900 S³ orbits with m ≤ 24 carry 194,700 knots K₁, K₂, K₃ with
  2,163 distinct Alexander polynomials (101,078 with Δ = 1, 20,600 with t² − t + 1, …; the largest degree at m = 24 is
  252, from (xY, xZ⁶, xxxxY⁷xxxz)). **Δ = L(−t) occurs 2,291 times, first at m = 12, in 2,257
  orbits, all but O\* and U₂₄ with waves**: the knot type does not force wave-freeness; O\* and U₂₄ are special *diagrams*
  (meridian curves) of a common knot, not diagrams of a special knot.
* *Heuristic:* K₃ is the (−2, 3, 7) pretzel knot (external: its Alexander polynomial is L(−t), Hironaka); only Δ and the
  2-generator property were checked, so the identification is not proved.

### 4.3 Comparison with Ochiai and Morikawa (external / computed)

Ochiai's wave-free diagrams (genus 3: ψ = H(3,3); genus 4) are wave-free only at non-minimal readings; at their minimal
readings every diagram has a wave (Rounds 47–48). O\* and U₂₄ are of a different kind: wave-free at the unique minimal
representative. Morikawa's paper (Math. Sem. Notes Kobe Univ. 8 (1980)) was not available to us this round, so no comparison with it is made.

### 4.4 Family search on the shared skeleton (computed; `round49_thick_g3f --retwist`, `--enum --skelpairs`; `results/round49_thick_family.txt`)

* O\* and U₂₄ live on the same plane skeleton (the 12-edge triangulation of the six α-holes with degree sequence
  (3, 3, 4, 4, 5, 5), pairs 1, 2, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14; U₂₄'s rotation system is the mirror image of O\*'s),
  with band weights that differ by +1 on the edges (y, z) and (Y, Z).
* All twists of the skeleton with weights (y, z) = 2 + k, (Y, Z) = k, both rotation systems (`g3f --retwist`): k = 1 gives
  O\* and one non-S³ wave-free orbit; k = 2 gives U₂₄ and one non-S³ wave-free orbit; k = 3 gives one wave-free orbit
  K₂₆ = (xYZ, xYxZZxzxZZy, xxZXzzXZYzXy) (m = 26, level set 2, wave-free-only by `g3w --wavefree`, thickenable,
  π-stuck) with an image in **PSL(2,29)**; k = 4 (weights no longer minimal) gives K₂₇ = (xYZy, xyxYXyXZxzY,
  xyxYYxyxzxYZ) (m = 27, wave-free-only) with an image in **PSL(2,5)** (both certificates in
  `certificates/round49_thick_nontrivial_K26_K27.json`, permcheck 2/2). k = 5, 6 continue the pattern
  r₃ = x^{k−3}·zxYZxyxYYxy with the same (r₁, r₂) = (xYZy, xyxYXyXZxzY) at non-minimal weights (images in PSL(2,5),
  PSL(2,17); one further orbit at k = 6, (xYYxYZ, xyxYxyxZy, xyxZXyZxYYzyxY), m = 29, has no PSL(2,p) image for p ≤ 31
  and is not classified). So the naive weight family is not a family of S³ orbits beyond k = 2.
* The whole skeleton up to L = 24 (`--skelpairs`, 1,318,052 traces) carries 7,914 (partial) orbits: it is not a thin
  family; no further wave-free S³ orbit appears on it (all wave-free-only S³ orbits with m ≤ 24 are known from §2).
* An infinite family of wave-free-only S³ orbits is **open**. Two natural sources (§4.2): (a) longer meridian curves
  of the same knot exterior M₃ (β₃ slid over β₁, β₂; only r₃ changes), asking whether their minimal diagrams stay
  wave-free; (b) other knots: genus-3 diagrams (Σ; α; β₁, β₂, μ) of tunnel-number-one knots (twisted torus knots,
  (−2, 3, 2n + 1) pretzel knots) whose meridian completions read as wave-free minimal diagrams.

## 5. Lean (`lean/ACResearch/Round49/ThickAC24.lean`; no `sorry`, no `native_decide`)

* Self-contained copy of Round 48's word/move machinery (`Step`, `Move`, `run_reach`).
* `run_cert24 : run u24 cert24 = basisYZX` (by `decide`), **`u24_ac : Relation.ReflTransGen Step u24 basisYZX`**: U₂₄ is
  AC-equivalent to (Y, Z, X).
* `lemmaD_count`: s + s′ = 2g, s, s′ ≥ 1 ⇒ min(s, s′) − 1 ≤ g − 1; `lemmaD_count_g3`.
* Knot structure (§4.2): **`ostar_tietze`** (O\* ~AC (xYYZY, yzyyZZyZZy, zYY)), **`u24_tietze`** (U₂₄ ~AC (xYYZY,
  yzyyZZyZZy, yyyZZ)), `tz_same_pair` (same r₁, r₂), and **`ostar_ac_via_knot`** (O\* ~AC (x, y, z): Tietze move, then
  the meridian substitution z = y²; the same 35 non-trivial moves are `certificates/round49_thick_ac_Ostar_knot.json`,
  accepted by `round24_coordinator_acverify.py`).
* `#print axioms`: `run_reach`, `run_cert24`, `u24_ac`, `run_tz_ostar`, `run_tz_u24`, `ostar_tietze`, `u24_tietze`,
  `run_ac_ostar_end`, `ostar_ac_via_knot`: [propext, Classical.choice]; `tz_same_pair`: [propext]; `lemmaD_count`,
  `lemmaD_count_g3`: [propext, Classical.choice, Quot.sound].
* Not in Lean: the topology (Lemmas R, A, D, the bond criterion, the knot-exterior argument and its externals), the
  enumeration, wave-freeness, the non-triviality certificates.

## 6. Stabilised walks against the S³ table (Q3)

Engine: Round 47/48's `g3w --walk r₁,r₂ SLACK --notest` (unchanged): breadth-first search on Aut(F₃)-orbit keys of
Whitehead-minimal triples, starting at (r₁, r₂, z); expansion of a state = all products r_i ← cyc(rot(r_i)·rot(r_j)^{±1})
at every level-set member, Whitehead-minimised, kept if the minimal length is ≤ cap = |r₁| + |r₂| + 1 + slack; checkpoint =
every discovered key with its parent and move. New: no exact thickenability test inside the walk; instead
`experiments/round49_thick_walkhits.py` looks up **every discovered state** (not only the expanded ones) in the
classification tables (Round 48 L22 + this round's L24: 77,403 orbit keys, 64,900 of them S³). A state found in the S³
table would be a reading of a genus-3 Heegaard diagram of S³, hence AC-trivial (Lackenby; and with the M3 steps of §2.5
by ≤ 2-conjugate steps), and the candidate would be removed **as a stable counterexample only** (after a replayable
certificate: the parent chain + an acpath replay with `"stable": true`). The engine still uses string keys (no
integer-key / lean store was written this round; C4's 278k states took 150 MB).

| walk | slack | cap | states found | expanded | complete | in the L24 table (any class) | S³ hits | states with a one-letter relator |
|---|---|---|---|---|---|---|---|---|
| C4 = (xxxxyXy, xyyyxYY) | 5 | 20 | 278,406 | 222,301 | **no** (40 min time limit, resumable) | 0 | **0** | 57,781 |
| AK3 = (xxxYYYY, xyxYXY) | 5 | 19 | 148,128 | 54,737 | **no** (25 min time limit, resumable) | 0 | **0** | 46,401 |

* C4 state lengths (all discovered states): 15: 31, 16: 221, 17: 1,322, 18: 7,836, 19: 44,127, 20: 224,869; no state
  shorter than the start (15). AK3: the stabilised start minimises to length 13 ((xYYZ, xZYz, xxxzY) and
  (xYYZ, xZYz, xxzzY) are the two length-13 states); 13: 2, 14: 50, 15: 278, 16: 1,062, 17: 6,603, 18: 19,275,
  19: 120,858. Both walks are breadth-first and stopped by the time limit, so "0 hits" covers only the states found.
* Scope of a non-hit: as in Round 48 §7, the table contains every thickenable non-separable Whitehead-minimal det ±1
  triple of minimal length ≤ 24 (the enumeration's completeness, computed in Rounds 47–48); states with a separable
  Whitehead graph (in particular the stabilised genus-2 states x, w₁(y, z), w₂(y, z)) are outside it and were not
  exact-tested this round. So the result is: **no discovered state is a non-separable genus-3 S³ reading** — a bounded,
  partial statement that removes nothing. A positive control (O\*, (x, xYYZ, xZyyzzyz) and a non-S³ key inserted into a
  fake checkpoint) is found by the lookup. F3_R107 at slack 5 (cap 22) was walked partially in Round 48 (147,810 states, none in the L22
  table); it was not rerun.
* Outputs: `results/round49_thick_walks.txt` (walk summaries, length profiles, lookup results).

## 7. Assessment

* W3 is false twice (O\*, U₂₄), but both failures are of the mildest kind: the dual reading is not minimal and a single
  β-disc change along a bond cut (Lemma D) shortens the diagram. Lemma D is the natural replacement of waves; M3 follows
  from D3, and D3 holds for m ≤ 24.
* Both W3 counterexamples are the same knot: O\* and U₂₄ are two meridian curves β₃ of the knot K₃ with group
  ⟨y, z | yzyyZZyZZy⟩ (Δ = L(−t)), and their M3 steps replace the meridian curve by shorter meridian curves (§4.2). So
  wave-freeness of a minimal S³ diagram is a property of how a meridian is drawn, not of the presentation's complexity:
  after one Tietze move O\* is ⟨y, z | yzyyZZyZZy, z = y²⟩.
* A genuine obstruction to monotone descent in genus 3 would need an S³ orbit whose minimal diagrams are all "single-disc
  minimal" on the β side. None exists for m ≤ 24. Since genus-3 S³ readings keep descending without length growth,
  Lackenby's theorem still certifies nothing in genus 3 that a monotone search would miss in this range (heuristic).

## 8. Reproduction (heavy steps under `nice -n 10` and `ulimit -v 3000000`)

```
g++ -O2 -std=c++17 -o g3w experiments/round48_thick_g3w.cpp          # Round 48 engine, unchanged
g++ -O2 -std=c++17 -o g3f experiments/round49_thick_g3f.cpp          # + --retwist, --enum ... --skelpairs
g++ -O2 -std=c++17 -o m3s experiments/round49_thick_m3s.cpp          # M3 steps
g++ -O2 -std=c++17 -o pslq experiments/round48_thick_pslq.cpp; g++ -O2 -std=c++17 -o lowidx experiments/round48_thick_lowidx.cpp
./g3w --enum 24 L24                                                  # 498 s, 417 MB
awk -F'\t' '!/^#/ && $2==24' L24.wavefree_orbits.tsv | cut -f1,2 > wf24.tsv
./pslq 61 11 --trace < wf24.tsv > ps61tr.txt; ./lowidx 8 2000000 < REST.tsv > li8.txt
./g3w --classify L24.orbits.tsv L24.wave_samples.tsv NONTRIVIAL_KEYS.txt TRIVIAL_KEYS.txt > class24.txt
./m3s --steps class24.txt --show 2 < UNKNOWN.txt > steps.txt           # also on the 12 open m = 23 orbits
python3 -I -B experiments/round49_thick_transport.py STEPS.tsv OUT.json CERT_FILES...
python3 -I -B experiments/round48_thick_permcheck.py certificates/round49_thick_nontrivial_m23_rest.json certificates/round49_thick_nontrivial_m24.json
python3 -I -B experiments/round47_thick_acpath.py u24.txt u24_ac.json 0 200000 --verify experiments/round24_coordinator_acverify.py
python3 -I -B experiments/round49_thick_dualcheck.py EMB.tsv          # Lemma D bond cuts on --wavelist output
./g3f --retwist < fam.in                                             # family search (section 4.4)
python3 -I -B experiments/round49_thick_dualcheck.py --path zyZxz,XZXXzyzyZ,ZXzYZYYZYZ   # U24 dual path (section 4.1)
python3 -I -B experiments/round49_thick_alexander.py                  # knots K1..K3 of O*, U24 (section 4.2)
./g3w --walk xxxxyXy,xyyyxYY 5 --notest --timelimit 2400 --maxstates 6000000 --ckpt C4_s5.ckpt --out C4_s5.pos
python3 -I -B experiments/round49_thick_walkhits.py C4_s5.ckpt class24.txt   # walk states vs the S3 table (section 6)
```
Full list: `experiments/round49_thick_runs.sh`.

## 9. Files

* `research/round-49-thick.md` (this report).
* `experiments/round49_thick_m3s.cpp` (M3 steps), `experiments/round49_thick_transport.py` (certificate transport),
  `experiments/round49_thick_g3f.cpp` (copy of g3w + `--retwist`, `--skelpairs`), `experiments/round49_thick_dualcheck.py`
  (Lemma D bond test, `--path` dual reduction), `experiments/round49_thick_alexander.py` (knots K₁, K₂, K₃ of a diagram:
  Fox calculus, Tietze reduction, S₅/S₆ meridian check), `experiments/round49_thick_walkhits.py` (walk states vs the S³
  table), `experiments/round49_thick_knotscan.py` (Alexander polynomials of the three knots of every S³ orbit),
  `experiments/round49_thick_runs.sh` (reproduction).
* `results/round49_thick_enum_L24_{summary.json, orbits.tsv.gz, wavefree_orbits.tsv.gz}`,
  `results/round49_thick_classify_L24.txt.gz` (+ `_summary.txt`), `results/round49_thick_m3steps.txt`,
  `results/round49_thick_dual_ostar_u24.txt`, `results/round49_thick_alexander.txt`, `results/round49_thick_family.txt`,
  `results/round49_thick_knotscan.txt.gz`, `results/round49_thick_wavechk_m23_24.txt`, `results/round49_thick_lemmaD_scan.txt`, `results/round49_thick_walks.txt`.
* `certificates/round49_thick_nontrivial_m23_rest.json` (12), `certificates/round49_thick_nontrivial_m24.json` (2,736),
  `certificates/round49_thick_nontrivial_K26_K27.json` (2), `certificates/round49_thick_ac_U24.json` (AC path),
  `certificates/round49_thick_ac_Ostar_knot.json` (AC path of O\* through its knot structure).
* `lean/ACResearch/Round49/ThickAC24.lean`.
