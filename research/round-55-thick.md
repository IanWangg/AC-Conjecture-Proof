# Round 55 — track thick: Conjecture S₃ with a length-2 relator, m = 32 closed, exact characters and a cheap Lean encoding

**No disproof is claimed.** No trivial group was found among the D_FAIL orbits. Every m = 32 D_FAIL orbit now has a
certified non-trivial finite quotient. The 200 new certificates are checked three ways (Python, GAP, Lean kernel);
the other 2,235 are Round 54's (Python, GAP). Conjecture S₂(a), an auxiliary conjecture of Rounds 53–54, is false as
stated at m = 33 (computed, §2.4; the DM property is checked by dm52 only). This does not affect D3 or AC.

| # | question | result | label |
|---|---|---|---|
| 1 | Conjecture S₃ for DM S³ diagrams with a relator of length 2 | **Theorem S₃(2)**: if a DM diagram of S³ has a relator of length 2 whose generators occur elsewhere (\|R\| ≥ 5), then a level slide of one of its two α-curves over the third gives a diagram with a wave at a side of that β-curve. **Lemma H** (the genus-2 wave after destabilising is at a merged vertex and cuts off z or Z) and **Corollary**: in a D_FAIL S³ orbit every relator of every minimal representative has length ≥ 3 (so S₂(a) would imply D3∞, but S₂(a) fails at m = 33: row 2″). **Criterion H** (reading-only non-S³ test) | proved, using HOT (external) and Round 54's Lemma S′; data computed: 14 / 14 S³ readings satisfy the cut condition, and 0 / 541 D_FAIL readings of m = 31, 32 do; at m = 33 the 6 that do are all S³ readings, and 753 DM readings (270 of them in D_FAIL orbits) do not |
| 2 | m = 32 | **closed**: the 200 open D_FAIL orbits are all non-trivial (PSL(2, q) for 196, A₆ for 2, and PSL(2, 281) for the last two, which have relator x⁴YXY). So all 2,435 m = 32 D_FAIL orbits are non-trivial, and D3 holds for m ≤ 32 | computed: permcheck 200 / 200, GAP 200 / 200 (image order = order of the named group in every case); **Lean** 200 / 200 (`Round55.ThickCert32`, `Round55.ThickMob`, `Round55.ThickMob32`) |
| 2′ | the last two orbits | exact PSL(2, ℂ) characters: tr y is a root of the minimal polynomial of 2cos(2π/47), so every irreducible representation factors through the triangle group Δ(2, 5, 47), and 281 is the least prime ≡ ±1 mod 5 and mod 47 | computed (exact gcd over ℚ(ζ₂₀) in GAP) |
| 2″ | m = 33 | skeleta 0–1,202 of 1,261 enumerated (two segments; a machine restart stopped the first; resume at 1,203). Chain on the 4,335 orbits found: **1,562 D_FAIL, 1,406 of them certified non-trivial by PSL(2, p), p ≤ 113; 156 open; no trivial group**. **15 new S³ orbits** with DM diagrams, none D_FAIL. **Two of them have no minimal representative with a relator of length ≤ 2, so Conjecture S₂(a) is false as stated** | computed (partial): permcheck 1,406 / 1,406, GAP 1,406 / 1,406 (image = PSL(2, p)); S³ by hand (Tietze + Perelman); level sets by dm52 and by an independent Python search; DM property by dm52 only |
| 3 | census, Lean gap | **Lean gap closed**: a Möbius encoding (matrices over F_p acting by `Nat` arithmetic) checks the PSL(2, 431) orbit of m = 31 in seconds. **All 6 tight census orbits certified**: 3 with a torus relator through exact characters (PSL(2, 149), PSL(2, 431), PSL(2, 433); triangle groups Δ(2, 5, 37), Δ(2, 5, 43), Δ(2, 7, 31)), and 3 through a relator product that is primitive (PSL(2, 31), PSL(2, 37), PSL(2, 41)). The 142 two-generator census orbits: §3.3 | **Lean** (`Round55.ThickMob`, `Round55.ThickCensus`); computed (permcheck 9 / 9, GAP 9 / 9) |
| — | a decision criterion | for a D_FAIL orbit (an integral homology sphere): **the group is trivial ⇔ it has no irreducible SL(2, ℂ) representation** (Zentner 2018 with Perelman). For orbits with a "torus" relator a^(n−1)BAB, the character variety is a one-variable gcd, so this is an exact algorithm | external (Zentner, arXiv:1605.08530) + computed |

Conventions as in Rounds 51–54. Commands for every computation are in `experiments/round55_thick_runs.sh`.

## 1. Decisive question 1: Conjecture S₃ for DM diagrams with a relator of length 2 — proved (modulo HOT)

Notation as in Round 54 §3.1. D = (Σ; α_x, α_y, α_z; β₁, β₂, β₃) is a genus-3 Heegaard diagram with reading
R = (r₁, r₂, r₃) (r_j = the word of β_j in the letters of the α-curves). P_α = Σ cut along α is a sphere with six holes
x, X, y, Y, z, Z, and the β-arcs are the edges of the Whitehead graph Γ(R) (convention of this section: two
cyclically consecutive letters u v of a relator give an edge {u, v⁻¹}; the other common convention is the image of this
one under v ↦ v⁻¹ and changes nothing below). Dually P_β = Σ cut along β has holes b₁^±, b₂^±, b₃^±, and the α-arcs are
the edges of the dual Whitehead graph Γ*(D). DM means: R and the dual reading are Whitehead-minimal and Γ(R), Γ*(D)
are connected with no cut vertex and no loop (a cut vertex is a wave; a loop is a non-reduced word).

**Lemma H (proved, modulo Homma–Ochiai–Takahashi).** Let D be a DM diagram of S³ whose reading has a relator of
length 2, r₁ = Yx say (up to renaming and inverting generators every length-2 relator in two different generators
looks like this), such that x and y also occur in r₂ r₃, and |R| ≥ 5. Let e′ = {x, y} and e = {X, Y} be the two
edges of r₁ in Γ(R). Then Γ(R) − {x, y} or Γ(R) − {X, Y} is disconnected. More precisely, one of the two holes
z, Z has all its edges going to the two ends of one of the edges e, e′.

*Proof.* (1) *Destabilisation.* β₁ meets α_x once, so (α_x, β₁) is a cancelling pair. Let α_y′ be α_y slid over
α_x along the arc e′ of β₁, i.e. α_y′ = ∂N(x ∪ e′ ∪ y) in P_α (a band sum of α_y and α_x; α_y′ is disjoint from β₁).
Surgering Σ along β₁ (remove N(β₁), glue in two discs) gives a genus-2 surface Σ₂ and a genus-2 Heegaard diagram
D₂ = (Σ₂; α_y′, α_z; β₂, β₃) of the same manifold S³: H_α ∪ (2-handle along β₁) is a handlebody with meridian discs
bounded by α_y′, α_z (β₁ meets the disc of α_x once), and H_β cut along the disc of β₁ has meridian discs bounded by
β₂, β₃. Its reading is (r₂, r₃)[x := y] (letter by letter, without cancellation) and |D₂| = |α ∩ β| − 2 = |R| − 2 ≥ 3,
so D₂ is not the canonical diagram (which has 2 intersection points).

(2) *The two Whitehead graphs of D₂.* N = N(α_x ∪ α_y ∪ β₁) is a torus with two holes whose boundary curves are
∂₁ = ∂N(x ∪ e′ ∪ y) = α_y′ and ∂₂ = ∂N(X ∪ e ∪ Y); in Σ₂, (N ∖ N(β₁)) ∪ (two discs) is an annulus between ∂₁ and
∂₂ whose β-arcs all run across it. Hence P_α(D₂) is P_α with the two pairs of pants N(x ∪ e′ ∪ y) and N(X ∪ e ∪ Y)
removed: **Γ(D₂) = Γ(R)/{e, e′}** (contract both edges of β₁; the merged vertices are h⁺ = [x e′ y] and
h⁻ = [X e Y]; an edge of Γ(R) between x and y other than e′, or between X and Y other than e, becomes a loop).
On the dual side, α_y′ runs along the arcs of α_y and of α_x and passes from one to the other along the boundary of
b₁⁺ and of b₁⁻; capping b₁^± gives P_β(D₂). So **Γ*(D₂) is Γ*(D) with the two degree-2 vertices b₁⁺, b₁⁻ suppressed**
(each replaced by one edge joining its two neighbours). Because x and y occur in r₂ r₃, the neighbours of b₁^± lie
among b₂^±, b₃^±, and because Γ*(D) has no cut vertex the two neighbours of b₁⁺ (of b₁⁻) are different. A graph is
2-connected iff a subdivision of it is, so Γ*(D₂) is connected, loopless and has no cut vertex.

(3) *HOT.* A bigon of D₂ (a domain bounded by one α-edge and one β-edge) would be a loop of Γ*(D₂); there is none, so
D₂ is normal in HOT's sense. It has HOT's non-empty intersecting property, because α_y′ and α_z meet
β₂ ∪ β₃ (x, y and z occur in r₂ r₃) and β₂, β₃ are not empty. By HOT's Main Theorem (Osaka J. Math. 17
(1980), quoted in Round 46 §1.1) D₂ has a distinguished domain U: two different edges E₁, E₂ ⊂ ∂U on one meridian, with
U on the same side of that meridian along both. As in Round 46 Lemma 4, E₁ and E₂ are two different corners of the face
U at one vertex h of Γ(D₂) or of Γ*(D₂); a curve ℓ through U joining them and closed up through h meets the graph only
in h and separates the edge-ends at h into two non-empty blocks. Each side of ℓ contains a vertex other than h: a side
containing only loops at h would contain an innermost loop bounding a disc without holes, i.e. a bigon. So h is a cut
vertex. Γ*(D₂) has none, so h is a vertex of Γ(D₂). If h were z or Z, ℓ would lift to P_α (it avoids the merged holes)
and z or Z would be a cut vertex of Γ(R), which is impossible because D is DM. So
h ∈ {h⁺, h⁻}; say h = h⁻ (the case h⁺ is the same with e′ for e).

(4) *Which vertex is cut off.* The sides Ω₁, Ω₂ of ℓ share the vertices h⁺, z, Z. If one side contains h⁺ only, the
loops at h⁺ lie on that side and bound discs without holes (bigons), so there are none, and h⁺ is joined only to h⁻.
But deg h⁺ = deg h⁻ = |α_y′ ∩ β| (every crossing gives one edge-end on each side of α_y′), while h⁻ also carries the
edges of z and Z (z and Z are not joined only to each other, since Γ(D₂), a contraction of the connected Γ(R), is
connected): a contradiction. So one side contains exactly one of z, Z, and that vertex is joined only to h⁻: in Γ(R)
all its edges go to X or Y. ∎

**Theorem S₃(2) (proved, modulo HOT and Round 54's Lemma S′).** Let D be a DM genus-3 Heegaard diagram of S³ whose
reading R has a relator of length 2 whose two generators both occur in the other two relators, |R| ≥ 5. Then one of
the two α-curves met by that β-curve has a *level* handle slide over the third α-curve whose result has a wave, at a
side of the β-curve of the length-2 relator. So Conjecture S₃ holds for D, and the Aut(F₃)-orbit of R is not D_FAIL.

*Proof.* Keep the notation of Lemma H and rename (z ↔ Z, and e ↔ e′ by inverting x and y) so that every edge at z
goes to X or Y; let k = deg z = deg Z (= the number of letters z^{±1} in R).

(a) *Level moves.* For S = {X, z} (it contains X, not x) the Whitehead length formula gives
|δ(S)| − deg x = (deg X − #(z–X)) + (k − #(z–X)) − deg X = k − 2#(z–X), and for S = {Y, z} it gives k − 2#(z–Y).
R is minimal, so both are ≥ 0; as #(z–X) + #(z–Y) = k, **#(z–X) = #(z–Y) = k/2 and both moves are level**.

(b) *The edges at z form two parallel bundles.* Let A (B) be the edges from z to X (to Y); both are non-empty.
The A-edges are cyclically consecutive around z: otherwise two A-edges a₁, a₂ would separate two B-edges at z, and the
cycle a₁ ∪ a₂ through X and z would put Y on both of its sides. Likewise for B. Two consecutive A-edges bound, on the
side away from B, a region containing no hole: by Lemma S′(i) the level cut δ({X, z}) is a bond, so
Γ[{x, y, Y, Z}] is connected, and a hole of {x, y, Z} in that region would be cut off from Y. A region without holes
bounded by two consecutive edges at z contains no further edge (no loops; every X–z edge is in A), so it is a face, a
rectangle. Hence A is one parallel class, and so is B (use δ({Y, z})).

(c) *Two triangles.* The plane graph U₀ = {X, Y, z} ∪ A ∪ B has, besides the k − 2 rectangles, exactly one face Φ
(Euler), whose boundary passes twice through z (once at each of the two gaps between A and B). The edge e = {X, Y}
lies in Φ and cuts it into two regions T and T′, each bounded by z (one gap), an A-edge a, X, e, Y and a B-edge b.

(d) *One triangle is a face.* The holes x, y, Z lie in T ∪ T′, and x, y lie in the same one (they are joined by e′).
Suppose x, y ∈ T and Z ∈ T′. Then every edge at Z goes to X or Y, and every edge at x or y goes to x, y, X or Y. In
Γ(D₂) this gives deg h⁻ = #(h⁺–h⁻) + 2k + 2L⁻ and deg h⁺ = #(h⁺–h⁻) + 2L⁺ (L^± = number of loops), so L⁺ ≥ k ≥ 2.
But a loop at h⁺ is an x–y edge f ≠ e′ inside T, and the cycle e′ ∪ f, lying in T, bounds a disc whose only holes
would be in T ∖ {x, y} = ∅: an innermost such loop is a bigon of D₂, which does not exist. So all of x, y, Z lie in one
of T, T′; say T′, so T contains no hole. An edge inside T could only join X to Y (no loops; z's edges are A ∪ B), and
it would be parallel to e, i.e. a loop of Γ(D₂) at h⁻ bounding a disc without holes — a bigon again. So **T is a face
of Γ(R) with exactly three corners, at z, X and Y, and sides a ∈ A, e, b ∈ B**.

(e) *The slide.* By Lemma S′ the level move of (a) for S = {X, z} is realised by replacing α_x by a simple closed curve
c ⊂ P_α crossing exactly δ(S); take c = ∂N(X ∪ A ∪ z) (it crosses every edge at X except A once, near X, and every
B-edge once, near z). The new diagram D_s = (c, α_y, α_z; β) is a diagram of S³ whose reading φ(R) has length |R|,
so φ(R) is a minimal representative of the orbit. β₁ meets the new α-system in two points: c ∩ e (e′ is not crossed)
and its old crossing with α_y. Look at the side of β₁ facing T. The arc of c that leaves c ∩ e into T runs along a and
leaves T across b (near z); the arc of α_y that leaves β₁ into T is the corner of T at Y, from the end of e to the end
of b. So in Γ*(D_s) the side of β₁ facing T is a vertex of degree 2 whose two edges both end at the side facing T of
the β-curve containing b (not β₁: b joins z to Y). That vertex is a cut vertex: **D_s has a wave**, so it is not DM. ∎

**Corollary (shape of a D3 counterexample; proved modulo HOT, Lemma S′, Zieschang and Round 51).** If a
non-separable genus-3 S³ orbit is D_FAIL, then every relator of every minimal representative has length ≥ 3.
*Proof.* By Corollary US′ of Round 51 every relator has length ≥ 2 and every generator occurs at least three times,
so |R| ≥ 9, and a length-2 relator (in two different generators: xx would make det even, xX is not reduced) has both
generators occurring elsewhere. A minimal representative is realised by a diagram (Zieschang: every minimal
representative of a geometric orbit is geometric), which is DM because the orbit is D_FAIL; the Theorem gives a
level slide to a diagram with a wave whose reading is again minimal, contradicting D_FAIL. ∎
Hence **Conjecture S₂(a)** (every S³ orbit with a DM diagram has a minimal representative with a relator of
length ≤ 2; 65 / 65 orbits known before this round) **would imply D3∞. But S₂(a) is false as stated** (§2.4,
computed). m = 33 has two S³ orbits with DM diagrams whose complete level sets contain no relator of length ≤ 2.
Both are D_OK. So D3∞ is now exactly the length-≥ 3 case: no S³ orbit all of whose minimal representatives have
only relators of length ≥ 3 is D_FAIL.

**Remark L3 (the next case; proved, using the Theorem and Lemma S′).** Let R be a minimal representative of a
D_FAIL S³ orbit with a relator r₁ of length 3. Then r₁ contains some generator, say x, exactly once (x³ would make
det divisible by 3). Let e = {x, h} be the arc of β₁ at the hole x (h ∈ {y, Y, z, Z}). The Whitehead automorphism
φ = ({x, h}, h) maps r₁ to a word of length 2; for example r₁ = xyz, h = Y gives x ↦ xY and φ(r₁) = xz. It changes
|R| by |δ({x, h})| − deg h = deg x − 2·#(x–h edges). Suppose it were level. Then φ(R) would be minimal, and by
Lemma S′ it would be the reading of a slide D′ of a diagram of R. D′ is DM because the orbit is D_FAIL, and it has
a relator of length 2 (whose generators occur elsewhere, by US′). The Theorem would then give a wave after a level
slide, a contradiction. Hence **in a D_FAIL S³ orbit, deg x > 2·#(x–h edges) at a length-3 relator**, and likewise
deg x > 2·#(X–h″ edges) for the arc {X, h″} of β₁ at X. This is a first necessary condition for relators of
length 3 (§5, lead 1). (The plain band sum of α_h and α_x along e is not this move: it meets β in
deg h + deg x − 2 points, so it is never level when deg x ≥ 3.)

**Criterion H (a non-S³ test; proved modulo HOT).** The contrapositive of Lemma H: a DM diagram whose reading has a
relator ab of length 2 in two generators that also occur elsewhere, |R| ≥ 5, and for which both Γ(R) − {a, b⁻¹} and
Γ(R) − {b, a⁻¹} are connected, is **not** a diagram of S³. It depends on the reading only, so for a D_FAIL orbit (all
diagrams of all minimal representatives DM) one such reading proves that the orbit is not S³.

### 1.1 Computation (computed; `experiments/round55_thick_hot.py`)

| set | DM readings | with a length-2 relator (both generators elsewhere) | Γ(R) − {a, b⁻¹} or Γ(R) − {b, a⁻¹} disconnected |
|---|---|---|---|
| S³: S₁₇, S₂₉ᵃ, S₂₉ᵇ, the five m = 31 escapers, rows 1–8 of Round 53 §3.3 (Round 53 lists) | 17 | 14 | **14 / 14, in fact both pairs, each cutting off one side of the third α-curve** |
| D_FAIL control, m = 31 (Round 53 `L31.cand.list`, 4,252 diagrams) | 3,928 | 220 | **0** (Criterion H: not S³) |
| D_FAIL, m = 32 (Round 54 `L32.cand.list`, 4,002 diagrams) | 3,591 | 321 (151 orbits) | **0** (Criterion H: not S³; none of these orbits is among the 200 open ones) |
| m = 33, all DM readings of segments 1–2 (`L33ab.dm.tsv`, §2.4) | 7,633 | 759 | **6**, all in S³ orbits (group trivial by Tietze substitution); the other 753 are not S³ by Criterion H |
| m = 33, D_FAIL (the candidate lists of §2.4) | 2,451 | 270 | **0** (Criterion H: not S³) |

So the 2-cut separates S³ from non-S³ perfectly on all DM readings with a length-2 relator that have been computed
(14 + 6 against 541 + 753). In the 14 S³ readings the structure is the one used in the proof: one side of the third α-curve is
joined only to the ends of e, the other side only to the ends of e′ (for r₁ = Yx: every letter z of R stands between
two letters from {x, y} and every letter Z between two letters from {X, Y}, in this section's edge convention). The proof also predicts the mechanism Round 54
observed: every one of the 35 DM diagrams with a length-2 relator of Round 54's slide test has a level slide producing a
wave at a degree-2 side of the β-curve of the length-2 relator (34 at β₁, the remaining one at β₂, whose relator yZ is
the length-2 one) (`results/round54_thick_slide.txt`). Level moves fixing r₁ never remove the 2-cut (0 of the 8 per
reading), so the wave cannot be detected from the reading of the slid diagram alone; it comes from the face T.

## 2. Decisive question 2: m = 32 closed

### 2.1 The 200 open D_FAIL orbits (computed)

Input: the 200 keys with verdicts `CAND/D_FAIL` and `OPEN` in `results/round54_thick_m32.txt`. Round 54 had already
certified the other 2,235 D_FAIL orbits; I re-checked them with permcheck (3,740 / 3,740 for the whole file
`certificates/round54_thick_m32_partial_nontrivial.json`). `round54_thick_tight.py --prim` splits the 200 into
94 orbits with a primitive relator (a two-generator form) and 106 tight ones, of which 53 have a relator in two
generators.

| stage | orbits | method | certified |
|---|---|---|---|
| 1 | 94 primitive | `round54_thick_tight.py --scan2 5 3000 45 --fast` (F_q-points of the SL(2) character variety of the two-generator form) | 90 |
| 1 | 106 tight | `round54_thick_pslsearch.py 7,11,13,17,19,23,29 20` (exhaustive numpy search for PSL(2, p) images) | 95 |
| 2 | 4 primitive | `--scan2 150 6000 420 --fast` | 4: PSL(2, 281) twice, PSL(2, 463), PSL(2, 181) |
| 2 | 9 tight with a two-generator relator | `pslsearch 31-113 150` | 7: PSL(2, 31) twice, PSL(2, 37), PSL(2, 59), PSL(2, 61), PSL(2, 79), PSL(2, 83) |
| 3 | 2 tight, no two-generator relator | GAP `GQuotients` onto 32 small simple groups (`round55_thick_gq.g`) | 2: **A₆** |
| 3 | 2 (relator x⁴YXY) | same GAP run: no epimorphism onto any of the 32 groups (A₅–A₉, PSL(2, q) for q ≤ 53, PSL(3, 3), PSL(3, 4), PSU(3, 3), PSU(3, 4), PSU(4, 2), Sz(8), M₁₁, M₁₂); pslsearch: no PSL(2, p) image for p ≤ 113 | 0 |
| 4 | the 2 x⁴YXY orbits | exact PSL(2, ℂ) characters (§2.3), then explicit matrices over F₂₈₁ (`round55_thick_x4cert.py`) | 2: PSL(2, 281) |

All 200 certificates are in `certificates/round55_thick_nontrivial_m32open.json`. Second checks:
`round48_thick_permcheck.py` 200 / 200 OK; `round54_thick_gapcheck.py` 200 / 200 (relators trivial, a generator
non-trivial, image transitive). For each certificate, GAP's order of the image group equals the order of the group
named in the certificate. On q + 1 points the only subgroup of PGL(2, q) of order |PSL(2, q)| is PSL(2, q), and on
6 points the only subgroup of S₆ of order 360 is A₆, so **the image groups are exactly the ones named**:
A₆ 2, PSL(2, 7) 2, PSL(2, 11) 35, PSL(2, 13) 42, PSL(2, 17) 15, PSL(2, 19) 24, PSL(2, 23) 7, PSL(2, 29) 11,
PSL(2, 31) 7, PSL(2, 37) 3, PSL(2, 59) 2, PSL(2, 61) 4, PSL(2, 79) 5, PSL(2, 83) 2, PSL(2, 89) 2, PSL(2, 97) 4,
PSL(2, 101) 2, PSL(2, 103), PSL(2, 131) 4, PSL(2, 139) 6, PSL(2, 181), PSL(2, 211) 3, PSL(2, 281) 11, PSL(2, 419),
PSL(2, 463), PSL(2, 571), PSL(2, 599) 2. (Round 54's mislabelled "PSL(2, 11)" certificate, which generates A₅, is not
among these 200.) `results/round55_thick_m32open.tsv` gives, per orbit, the class, the group, the GAP order, the
degree, the search that found it and the Lean theorem.

**Lean (200 / 200).** `lean/ACResearch/Round55/ThickCert32.lean` uses permutation tables, generated by
`round55_thick_leangen.py`, for the 170 certificates of degree ≤ 104 (528 s). `ThickMob.lean` (o2, o3) and
`ThickMob32.lean` (28 orbits of degree 132–600) use the Möbius encoding of §3.1 (119 s). Each orbit gets a theorem
`oK.nontrivial : Nontrivial (PresentedGroup rels)` for the three relators of its key. Every one of the 200 + 6
`#print axioms` lines shows only `[propext, Classical.choice, Quot.sound]`. There is no `sorry` and no `native_decide`.

**Consequence (computed, modulo Rounds 47–54 and Zieschang).** All 2,435 D_FAIL orbits of m = 32 have
non-trivial groups, so none of them is S³ and **D3 holds for every m ≤ 32**.

### 2.2 Todd–Coxeter on the two x⁴YXY orbits (computed, inconclusive)

GAP `CosetTableFromGensAndRels` over ⟨x⟩, ⟨y⟩, ⟨z⟩ and ⟨xy⟩ does not close within 2·10⁶ cosets. Over ⟨x, z⟩ and
⟨y, z⟩ it closes with index 1, which is consistent with §2.3: z is a word in x and y, and x and y generate the group.
This prompted the exact computation below.

### 2.3 Exact PSL(2, ℂ) characters for a torus relator (proved structure; computed gcd)

Both orbits, xxxxYXY,xYYxZZZZZy,xYYYxzzzzzzzzzy and xxxxYXY,xYYxZZZZZy,xyxYYYxzzzzyxYY, have r₁ = x⁴YXY, that is
**x⁵ = (xy)²**.

*Elimination of z (proved).* From r₂, z⁵ = A := yxYYx. From r₃ of the first orbit, z⁹ = B := XyyyXY, so
z = (z⁵)²(z⁹)⁻¹ = A²B⁻¹. From r₃ of the second orbit, z⁴ = C := XyyyXYXyyXY, so z = z⁵z⁻⁴ = AC⁻¹. Both give the same
word, **z = yxYYxyxYYxyxYYYx**, so G = ⟨x, y⟩.

*Shape of an irreducible representation (proved).* Let ρ be an irreducible representation into SL(2, ℂ) or
PSL(2, ℂ). g = x⁵ = (xy)² commutes with x and with xy, which generate G, so ρ(g) is central (Schur), that is ±I.
If ρ(xy) = ±I, then ρ(y) = ±ρ(x)⁻¹ and the image is abelian, which is impossible for an irreducible ρ. So ρ(xy) has
trace 0, and ρ(x) ≠ ±I has order 5 in PSL. Up to the sign of the lift, tr ρ(x) = c with c² + c − 1 = 0. Then ρ is
conjugate to X = [[c, 1], [−1, 0]], Y = [[0, −i], [−i, t]] with t = tr ρ(y) (irreducible characters with given
(tr x, tr y, tr xy) are conjugate). Hence the irreducible PSL(2, ℂ) characters of G correspond to the
t ∈ ℂ with r₂(X, Y, Z(X, Y)) = ±I and r₃(X, Y, Z(X, Y)) = ±I.

*Computation (`experiments/round55_thick_x4char.g`, `round55_thick_torus.g`; exact, over CF(20) in GAP).* For every
relator and sign, take the gcd of the four entry polynomials of r − εI, then gcd over the relators. Per-relator gcd
degrees are (r₂, r₃) = (23, 46–47) for the first orbit and (23, 23) for the second. For both values of c and
two of the four sign patterns, the common gcd is the degree-23 polynomial
Ψ₄₇(t) = t²³ + t²² − 22t²¹ − 21t²⁰ + 210t¹⁹ + … − 12t − 1, or Ψ₄₇(−t). This is the minimal polynomial of
2cos(2π/47) (checked numerically for all 23 roots). For the other sign patterns the gcd is 1. So
**tr ρ(y) = ±2cos(2πj/47)**: y has order 47, and every irreducible representation factors through the triangle group
Δ(2, 5, 47) = ⟨a, b | a², b⁵, (ba)⁴⁷⟩ with a = xy and b = x⁻¹. Taking the Galois conjugate with rotation angles
π, 2π/5, 2π/47 gives the cocompact Fuchsian triangle group itself, so **G maps onto Δ(2, 5, 47) and is infinite**
(computed + Poincaré's polygon theorem).

*Certificate.* 281 is the least prime ≡ ±1 mod 47 and ≡ ±1 mod 5 (it is also ≡ 1 mod 4, so i ∈ F₂₈₁). Reducing
mod 281 gives X, Y, Z ∈ SL(2, 281) with every relator ±I. `round55_thick_x4cert.py` checks this and prints the
action on P¹(F₂₈₁). GAP gives an image of order 11,093,880 = |PSL(2, 281)|. This agrees with the exhaustive search,
which found no PSL(2, p) image for p ≤ 113. (Heuristic: the 3-manifold is probably the Brieskorn sphere
Σ(2, 5, 47).) The family (x⁴YXY, xY²xZ^a y, xY³xz^b y) follows one pattern: (a, b) = (4, 7) and (4, 9) (census, §3.2)
and (5, 9) (the first orbit here) give the triangle group Δ(2, 5, 4a + 3b) (computed for these three; the
formula is an observation).

**Remark (a decision criterion; external).** A D_FAIL orbit comes from a genus-3 Heegaard diagram with det ±1, so its
manifold M is an integral homology sphere and its group is π₁(M). By Perelman, the group is trivial iff M = S³.
By **Zentner** (Integer homology 3-spheres admit irreducible representations in SL(2, ℂ), arXiv:1605.08530, Duke
Math. J. 2018; Theorem 9.4), M ≠ S³ implies that π₁(M) has an irreducible SL(2, ℂ) representation. So **a D_FAIL
orbit is a D3 counterexample iff its group has no irreducible SL(2, ℂ) representation**. Deciding this is an
elimination problem over ℚ: emptiness of the irreducible part of the character variety (6 trace variables for three
generators). For a torus relator, the computation above solves it exactly with one variable. With this criterion, an
empty character variety would prove triviality without Todd–Coxeter; a non-empty one, after reduction mod a
suitable prime, gives a finite quotient. This is how the last two orbits were settled. Round 53's F₃₂₀₀₃
"classifier" is the mod-p shadow of this test. Its one EMPTY census orbit was indeed trivial (Round 54).

### 2.4 m = 33: skeleta 0–1,202 of 1,261 enumerated, chain run on everything found (computed, partial)

The enumerator is Round 52's `dm52 --dmenum 33 33` (unchanged). It runs over the 1,261 two-connected skeleta with at
most 12 edges; Round 54's m = 32 run ended with `COMPLETE` after skeleton 1,260.

* **Segment 1** (`--timelimit 4200`, started 00:03:40 UTC) was stopped by a restart of the machine at about 00:41
  UTC, after about 2,300 s. Its last progress line was `skeleton 950 (E=11) at 1943.2s, traces 267359273, DM 1688`.
  The enumerator flushes its DM table each time it starts a skeleton, so `L33s1.dm.tsv` contains all DM diagrams of
  skeleta 0–949. It also contains 1,124 later lines from skeleta ≥ 950. I kept all 2,812 complete lines and dropped
  the one cut-off line.
* **Segment 2** (`--from 950 --timelimit 1440`, 1,578 s) ended with **`NEXT 1203`**. It covered skeleta 950–1,202:
  359,879,340 traces, 1,452,938 with det ±1, and 5,945 distinct DM diagrams in 3,593 orbits.
* **Resume point: skeleton 1,203.** The 58 skeleta left all have E = 12; at Round 54's m = 32 rate they take about
  15–20 min.

**Chain.** The DM tables and orbit tables of the two segments were united: 7,633 distinct DM diagrams in **4,335
orbits**. `--dmfilter` gives 1,562 CAND and 2,773 PRE_D_OK. `--dtest` on all 1,562 candidates gives **1,562 D_FAIL**.
Caveat: on a partial enumeration PRE_D_OK is only provisional, because a level-set member may have its DM diagrams
in skeleta not yet traced. The filter must be rerun once the enumeration is `COMPLETE`, as in Round 54. The D_FAIL
verdicts are final, since `--dtest` checks every diagram of every member.

**The 1,562 D_FAIL orbits.** The trace search `pslq` (p ≤ 13, then 17 ≤ p ≤ 61, then 67 ≤ p ≤ 113) certifies
**1,406** of them:

| group | PSL(2,5) | PSL(2,7) | PSL(2,11) | PSL(2,13) | PSL(2,17) | PSL(2,19) | PSL(2,23) | PSL(2,29) | PSL(2,31) | PSL(2,37) | PSL(2,41) | PSL(2,43) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orbits | 559 | 242 | 102 | 120 | 119 | 56 | 39 | 32 | 33 | 11 | 10 | 22 |

| group | PSL(2,59) | PSL(2,61) | PSL(2,71) | PSL(2,73) | PSL(2,79) | PSL(2,83) | PSL(2,89) | PSL(2,101) | PSL(2,103) | PSL(2,107) | PSL(2,109) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| orbits | 2 | 20 | 4 | 2 | 1 | 5 | 8 | 6 | 7 | 5 | 1 |

Checks: `round48_thick_permcheck.py` passes 1,406 / 1,406. `round54_thick_gapcheck.py` passes 1,406 / 1,406, and in
every case the image is transitive with order |PSL(2, p)|, so it is PSL(2, p). The certificates are in
`certificates/round55_thick_m33_partial.json`.

88 of the D_FAIL orbit keys have a relator of length 2. These 88 are not S³ by the Corollary of §1 alone (modulo
HOT), and all 88 also have a certificate. **No D_FAIL orbit with a trivial group was found.**

**156 orbits are open**: 80 have a primitive relator, so `--scan2` is next; 76 are tight. One of the open orbits is
xxxxYXY,xyxYYYZxyxYYZ,yzzzzzyzzzzzz, which has the torus relator x⁴YXY of §2.3. All 156 are listed in
`results/round55_thick_m33.txt`.

**S³ orbits; Conjecture S₂(a) fails at m = 33 (computed; trivial groups proved by hand).** In 15 of the 4,335
orbits, Tietze elimination reduces the presentation to one generator, so the group is cyclic, hence trivial because
det = ±1. These 15 are S³ by Perelman. They are new, since m = 33 had not been enumerated before, and like all 65
known S³ orbits with DM diagrams they have odd m. None of them is a candidate.

* 10 of the 15 keys have a one-letter relator, so D3 holds by Corollary US of Round 51.
* 3 have a relator of length 2; Theorem S₃(2) applies.
* The remaining 2 orbits are xYY,yyyZ,xyxZZyyyzyyyZZxZZyyyzyyyZZ and xYYY,xYYYYZ,xxYYYXzxxYYYYYYYxzYYYxz.
  * *Trivial group (by hand):* in the first, x = y², z = y³, and the exponent sum of r₃ is then 1, so y = 1. In the
    second, x = y³, z = y⁻¹, and the exponent sum of r₃ is −1.
  * *DM diagrams:* `--dtest` finds DM diagrams for both ("dualmin 6"), and also diagrams with waves (D_OK).
  * *Level sets:* both are complete, with 42 and 21 members, and **no member has a relator of length ≤ 2**. The
    shortest relators have lengths 3 (one member) and 4. Two independent computations agree: dm52's `level_set`, and
    `experiments/round55_thick_levelset.py`, a pure-Python breadth-first search over level Whitehead moves that
    reproduces the sizes 17 and 42 of two controls.
  * So these are S³ orbits with DM diagrams and **no minimal representative with a relator of length ≤ 2:
    Conjecture S₂(a) is false as stated.** The DM property rests on dm52 alone; an independent DM check is still to
    be done.
  * D3 is not affected. Both orbits are D_OK, and the Corollary of §1 is untouched: a D_FAIL S³ orbit has only
    relators of length ≥ 3. The route "S₂(a) ⇒ D3∞" is closed, which leaves the length-≥ 3 case (Remark L3, §5).

**Criterion H.** 7,633 DM readings were tested:

* 6 satisfy the cut condition (CUT2). All 6 are readings of S³ orbits whose group is trivial by substitution.
* 753 fail it, so they are not S³ by Criterion H (modulo HOT).
* 6,874 have no relator of length 2.

On the 2,451 DM readings of the D_FAIL candidate lists, 270 have a relator of length 2 and all 270 fail the cut
condition. This is the same picture as at m = 31 and m = 32.

## 3. Decisive question 3: the Lean gap and the census

### 3.1 A cheap kernel encoding: the Möbius certificates (Lean)

Round 54 left the PSL(2, 431) orbit xYYYYxZyZ,xYzXYxZxZ,xxxzxxzxxzxxz (m = 31, tight, D_FAIL) out of Lean, because
`decide` over permutation tables on `Fin 432` was too slow. `lean/ACResearch/Round55/ThickMob.lean` encodes a
PSL(2, p) certificate by its **matrices** instead. The point t < p of `Fin (p + 1)` = P¹(F_p) goes to
(a t + b)·(c t + d)^(p−2) mod p, or to ∞ = p; the inverse map uses the adjugate. The kernel evaluates these with
GMP-accelerated `Nat` arithmetic, so no tables are needed. The relators are checked pointwise by `decide +kernel`.
The left action on column vectors is a homomorphism, so a relator r = g₁⋯g_k goes to act(r(M)) = act(±I) = id.
The file compiles in **43 s** for six orbits:

| theorem | orbit | group | how the matrices were found |
|---|---|---|---|
| `ThickMob.o1.nontrivial` | xYYYYxZyZ,xYzXYxZxZ,xxxzxxzxxzxxz (m = 31, D_FAIL) | PSL(2, 431) | by hand (below) |
| `ThickMob.o2.nontrivial`, `o3` | the two x⁴YXY orbits of m = 32 (D_FAIL) | PSL(2, 281) | §2.3 |
| `ThickMob.o4.nontrivial`, `o5`, `o6` | the three census orbits of §3.2 | PSL(2, 149), PSL(2, 431), PSL(2, 433) | `torus_search` |

*The PSL(2, 431) orbit (proved by hand; computed check).* With w = x²z the third relator reads x(x²z)⁴ = 1, so
x = w⁻⁴ and z = w⁹. With v = w¹³, the first two relators become (cyclically) v y⁻¹ v = y⁻⁴ and
y⁻¹ v y⁻¹ = w³⁰. Then (vy⁻¹)² = y⁻⁵ and (y⁻¹v)² = w⁴³; the two are conjugate, so **y⁵ = w⁻⁴³ is central**, and
G/⟨y⁵⟩ ≅ ⟨v, y | v⁴³, y⁵, (vy⁻¹)²⟩ = Δ(2, 5, 43) (w = v¹⁰, since 13·10 ≡ 1 mod 43). As in §2.3, every
irreducible PSL(2, ℂ) representation factors through Δ(2, 5, 43). 431 = 10·43 + 1 ≡ 1 mod 5 is the least prime
≡ ±1 mod 43 and ≡ ±1 mod 5. `round55_thick_mob.py` takes V of order 43, Y of order 5 with tr(VY⁻¹) = 0, and sets
x = V³, y = Y, z = V⁴; it checks every relator is ±I over F₄₃₁. So the Round 54 certificate cannot be replaced by a
PSL(2, p) with smaller p that comes from a characteristic-0 representation. The Lean gap is closed by the encoding
instead.

The same encoding, with matrices **recovered from permutation certificates** (`round55_thick_mob.py --fromcert`
solves a linear system mod p and checks that the matrix reproduces the permutation), gives `ThickMob32.lean`
(28 m = 32 orbits of degree 132–600, 119 s). In principle every PSL(2, p) certificate of Rounds 48–55 can be moved
to Lean this way.

### 3.2 The census: all 6 tight orbits closed (computed; Lean)

Round 54 left 148 census orbits open (PRE_D_OK, heuristically not S³): 6 tight and 142 with a two-generator form.
**All 6 tight ones are now certified non-trivial.**

*Three have a torus relator.* `round55_thick_torus.g` computes their exact characters as in §2.3, and
`round55_thick_mob.py --census` finds the least prime by brute force over (tr, t, matrix normal form) for p ≤ 700,
which takes 3 s:

| m | orbit | torus relation | the third generator | characters | certificate |
|---|---|---|---|---|---|
| 29 | xxxxYXY,xYYxZZZZy,xYYYxzzzzzzzy | x⁵ = (xy)² | z = A²B⁻¹ = yxYYxyxYYxyxYYYx (z⁴ = A, z⁷ = B) | tr y: Ψ₃₇, Δ(2, 5, 37) | PSL(2, 149) |
| 31 | xxxxYXY,xYYxZZZZy,xYYYxzzzzzzzzzy | x⁵ = (xy)² | z = BA⁻² = XyyyXYXyyXYXyyXY (z⁴ = A, z⁹ = B) | tr y: Ψ₄₃, Δ(2, 5, 43) | PSL(2, 431) |
| 29 | xYYZZxz,xxxxxxZXZ,xyyyyyyyyyZxz | x⁷ = (xz)² | y = y⁹(y²)⁻⁴ = XZXz(XZXzz)⁴ | tr z: Ψ₃₁, Δ(2, 7, 31) | PSL(2, 433) |

(A = yxYYx, B = XyyyXY; Ψ_N is the minimal polynomial of 2cos(2π/N), identified numerically from GAP's exact gcd.)

*Three become two-generator presentations after a relator product (proved; computed).* Replacing one relator by
a product of two relators (up to conjugation) keeps the normal closure. For these three orbits some such product
contains one generator exactly once, so it is primitive, and `round54_thick_tight.py --scan2` applies (2–6 s):

| orbit (m = 31) | relator replaced | primitive relator | certificate |
|---|---|---|---|
| xYYYZXzzyy,xxxxzzXyyy,xyyxYYYzzyy | r₁ → r₁r₃⁻¹ (the common suffix zzyy cancels) | xYYYZXyyyXYYX (one Z) | PSL(2, 31) |
| xYYYZxzz,xyXZXzyZ,xyXZYzYzYzYzYzY | r₃ → u⁻¹(r₂r₃⁻¹)u (common prefix u = xyXZ) | XzyZyZyZyZyZyZy (one X); so x = zy(Zy)⁶ | PSL(2, 37) |
| xYYYZZXzyy,xzzxzzyyxZ,xxxYYZxzzxZ | r₁ → a cyclic product with r₃ (8 of 48 products are primitive) | YYYZZXZXZZXz | PSL(2, 41) |

Round 54 had searched these three only for p ≤ 29. The certificates are stated for the **original** presentations:
`round48_thick_permcheck.py` checks the original relators. `certificates/round55_thick_census_tight.json` holds all
6: permcheck 6 / 6, GAP 6 / 6, and in each case the image order equals |PSL(2, p)|. Lean: `ThickMob.o4`–`o6` and
`ThickCensus.o1`–`o3` (`lean/ACResearch/Round55/ThickCensus.lean`, matrices recovered from the permutations, 8 s).

**Still open in the census: the 142 two-generator orbits** (m = 27–30: 64; m = 31: 78). Round 54 searched them with
`pslq` up to p = 113 only. `--scan2` certified 94 / 94 such orbits at m = 32 (§2.1). For the run here, see §3.3.

### 3.3 The 142 two-generator census orbits

Status unchanged this round: **142 open** (label: open). These orbits are PRE_D_OK, not D_FAIL, so they do not bear
on D3. They bear only on the S³ census. Round 54's F₃₂₀₀₃ classifier calls
all of them NONEMPTY, which is heuristic evidence that none is S³. The planned run was the trace search for
113 < p < 200 (`pslq 199 7 --trace --pmin 114 < cen142.keys`; one timing test took 7 s per orbit with result NONE,
so the full run takes ≈ 17 min). It was not done: the machine restart at 00:41 UTC (§2.4) cost the first m = 33
segment, and the remaining compute time went to m = 33. The command is in `experiments/round55_thick_runs.sh`.
Two cheaper routes for Round 56: (i) the relator-product trick of §3.2, which turns tight orbits into ones with a
primitive relator; (ii) exact characters (§2.3) for the orbits with a torus-type relator.

## 4. Files written this round

* `research/round-55-thick.md` (this report).
* `experiments/round55_thick_hot.py`: tests Lemma H and Criterion H on readings (the cut condition, and the level moves
  that fix r₁).
* `experiments/round55_thick_collect.py`: gathers QUOT lines into permcheck JSON.
* `experiments/round55_thick_gq.g`: GAP `GQuotients` onto 32 small simple groups.
* `experiments/round55_thick_x4char.g`, `experiments/round55_thick_torus.g`: exact PSL(2, ℂ) characters for a torus
  relator (gcd over cyclotomic fields).
* `experiments/round55_thick_x4cert.py`: the PSL(2, 281) certificates.
* `experiments/round55_thick_mob.py`: explicit-matrix certificates (the m = 31 PSL(2, 431) orbit, the x⁴YXY orbits,
  `--census` torus search, `--fromcert` matrix recovery) and the Möbius Lean generator.
* `experiments/round55_thick_leangen.py`: the Round 54 permutation-table Lean generator with the Round 55 namespace.
* `experiments/round55_thick_runs.sh`: reproduction commands.
* `results/round55_thick_m32open.tsv`: the 200 orbits (class, group, GAP order, degree, search, Lean theorem).
* `results/round55_thick_hot.txt`: Criterion H data (S³, m = 31, m = 32).
* `results/round55_thick_x4char.txt`: GAP output of the character computations.
* `experiments/round55_thick_levelset.py`: an independent pure-Python Whitehead level-set search (the S₂(a) check of
  §2.4).
* `experiments/round55_thick_m33sum.py`: summary of the m = 33 data (chain verdicts, quotients, S³ orbits by Tietze
  substitution, Criterion H).
* `results/round55_thick_m33.txt`: m = 33 summary (§2.4), including every D_FAIL orbit found so far with its
  certificate or OPEN. `results/round55_thick_m33_L33ab.dm.tsv.gz` and `results/round55_thick_m33_L33ab.dmorb.tsv.gz`
  hold the merged DM table and the orbit table of segments 1–2, for the Round 56 merge.
* `certificates/round55_thick_m33_partial.json`: PSL(2, p) certificates of the m = 33 D_FAIL orbits found so far.
* `certificates/round55_thick_nontrivial_m32open.json` (200), `certificates/round55_thick_mobius.json` (3: m = 31
  PSL(2, 431) orbit and the two x⁴YXY orbits, from explicit matrices), `certificates/round55_thick_census_tight.json`
  (the 6 tight census orbits).
* `lean/ACResearch/Round55/ThickCert32.lean` (170 theorems, 528 s), `lean/ACResearch/Round55/ThickMob.lean`
  (6 theorems, 43 s), `lean/ACResearch/Round55/ThickMob32.lean` (28 theorems, 119 s),
  `lean/ACResearch/Round55/ThickCensus.lean` (3 theorems, 8 s). No file imports another new
  file. Each main theorem is `ACResearch.Round55.<File>.oK.nontrivial : Nontrivial (PresentedGroup rels)`, and its
  `#print axioms` is `[propext, Classical.choice, Quot.sound]`.

## 5. Leads for Round 56

1. **D3∞ is now exactly the length-≥ 3 case.** By the Corollary of §1, a D3 counterexample is a D_FAIL S³ orbit all
   of whose minimal representatives have only relators of length ≥ 3. S₂(a) cannot close this case: it is false as
   stated (§2.4: xYY,yyyZ,xyxZZyyyzyyyZZxZZyyyzyyyZZ and xYYY,xYYYYZ,xxYYYXzxxYYYYYYYxzYYYxz, both D_OK). First, check
   their DM diagrams independently. Then extend Theorem S₃(2) to a relator of length 3, starting from Remark L3, which
   already gives a necessary condition (deg x > 2·#(x–h edges) at both arcs of the single letter x). The two new
   orbits are test cases: their waves (54 and 23 wave diagrams) should come from a level slide, as in the proof of
   the Theorem.
2. **Finish m = 33.**
   * Resume the enumeration at skeleton 1,203 (`dm52 --dmenum 33 33 L33s3 --from 1203`, about 15–20 min).
   * Unite the result with `results/round55_thick_m33_L33ab.dm.tsv.gz` and `.dmorb.tsv.gz`, rerun `--dmfilter`
     (PRE_D_OK is only final on the complete enumeration), and `--dtest` the new candidates.
   * Certify the 156 open D_FAIL orbits: `--scan2` for the 80 with a primitive relator; `pslsearch` and relator
     products (§3.2) for the 76 tight ones; exact characters (§2.3) for the x⁴YXY orbit. For any orbit that resists
     all of these, use the Zentner criterion (trivial iff no irreducible SL(2, ℂ) representation), which a Gröbner
     or resultant computation over ℚ decides exactly.
3. **Close the census and move everything to Lean.**
   * The 142 two-generator census orbits (§3.3): run the p < 200 trace search (about 17 min), then `--scan2` with
     larger q, relator products, and exact characters for the torus-type ones.
   * Move all PSL(2, p) certificates of Rounds 48–55 to Lean with the Möbius encoding
     (`round55_thick_mob.py --lean --fromcert`, seconds per orbit).
