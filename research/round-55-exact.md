# Round 55 — track `exact`: Theorem G at equality, a pruning T₃ generator and PSL(2, p) separation; all 27 DR₂-EXACT1 σ_max = 4 pairs of V20b bwl 27 (459 lines, the 140-line pair among them) certified exact; the CAND3 queues of V22 bwl 24 and E562 bwl 32 closed; E562 bwl 34 at σ_max = 3 closed except its 2 U3SITE pairs; σ = 3 closed on all 70 U3SITE pairs

**No disproof is claimed.** Everything below is about *exactness* of closure lines (whether every Dehn-reduced partner v of u with
|v| ≤ L lies in u's closure component). A certified pair proves that there is no partner outside u's component up to L; a candidate
is removed only by a proof (a tiling filter, the Lemma 1L′ program, or a homomorphism to PSL(2, p) that separates it from u).
**No Dehn-reduced partner outside u's closure component was found.**

Notation as in Rounds 47–54 (R49 §1.1, R52 §0, R53 §0): W C(7) with P₆ < n, not P3, 2P₂ < n (P_k = longest product of k pieces);
u strongly reduced (no 3-site) except on U3SITE pairs; v a Dehn-reduced partner, |v| ≤ L; M a reduced annular diagram (outer label
v, inner label u) with σ v-shells (and τ u-shells on U3SITE pairs); κ(D) = 6 − i(D) − 2e(D), κ(x) = 6 − 2d(x), boundary runs
counted as single edges, Σκ = 6χ; g_max = |v| − σ(n − P₃). Tiles (S, B, C, DL, DR, F), junctions, costs and the doubled budget 2σ
are those of R49 Theorem G.

| # | result | label |
|---|---|---|
| 1 | **Theorem G= (§1.2):** for 1 ≤ σ ≤ 3, Theorem G and Lemma NP hold at 2 g_max = n. Round 49 uses 2 g_max < n only to exclude one-region beads (Lemma NP (i), (iii) need only 2 g_max ≤ n); at equality such a bead forces every other v-letter onto a shell arc, so the bead holding a shell has two wild corners and ≥ 6 > σ shells | **proved** (one author); arithmetic **Lean** (`ExactGeq`, 16 theorems) |
| 2 | **Theorem G^O (§1.3)** (one-region beads as cost-0 O tiles when g_max < n − P₂) and **Proposition G^{U,O} (§5.2)** (σ ≤ 2, τ ≤ 1 u-shells: a tiling filter with O tiles and budget 2σ + 2τ, no condition on g_max) | **proved** (one author); arithmetic **Lean** |
| 3 | **Pruning generator** `round55_exact_tgen.cpp` (§2): R49's tiles, costs and letter checks with a memoised relaxed-liveness pass; outputs exactly the T_σ-tileable words. Agrees with R49's `cand` / `gen` on two V22 pairs (6 and 35 words; R49 `gen` 14.3·10⁶ nodes vs 10⁴); 140-line pair: R49's `test` keeps all 1,697 generated words and drops 3,000 / 3,000 near-misses; R49's `cand` at L = 25 (weak C3 then T₃) gives exactly the 330 generated words of length ≤ 25 | **computed** |
| 4 | **Lemma SL + `slsep` (§3):** a homomorphism G_W → PSL(2, p) with tr u ≠ ± tr v shows v is no partner. Given 71,121 words (§4 and R54's queues) it separated **all but 23** (E562 bwl 34; 20 of them are separated by S_k, the other 3 die under Lemma 1L′); given 28,684 more (§§5–6: generator output and U3SITE candidates), all but 249 (8 V20b bwl 27 words, all Lemma-1L′-DEAD; 241 U3SITE words: 237 separated by S_k, k ≤ 8 (R48's `permsep`, checked), 3 T₃^U-DROP, the last one separated by S_10); every SLSEP certificate (99,602 lines, 69 of them repeats from a preview run) passes my checker and the `en` track's independent checker `round53_en_pslcheck.py` | **proved** (lemma) + **computed** (two checkers) |
| 5 | **V20b bwl 27, W = xxxxxxyxYYxyXXXXXy, u = xxyxxyxxyxYxy (140 lines) is CERT-S4MAX at L = 27 (§4):** σ ≤ 2 EXACT1 (R50); σ = 3: 1,697 T₃-tileable words (Theorem G= + generator), all PSL(2, p)-separated (and 1,209 also Lemma-1L′-DEAD); σ = 4: 23 T₄-kept words NF4-DEAD (R53) | **computed** (on proved Theorems S′, G=, Lemma SL) |
| 6 | **V22 bwl 24 (σ_max = 4):** all 98 selected pairs / 101 lines CERT-S4MAX (R54: 90 / 93), and 1 of the 12 C3 SKIP-BUDGET pairs (generator + separation): **99 pairs / 102 lines** of 127 / 131 | **computed** |
| 7 | **E562 bwl 32 (σ_max = 4):** all 12 CAND3 pairs / 57 lines CERT-S4MAX (R54: 7 / 48; 64,270 open candidates separated, 64,200 of them never T₃-tested) | **computed** |
| 8 | **E562 bwl 34 (σ_max = 3): 2,486 of 2,488 pairs, 5,703 of 5,705 lines certified exact** (R54: 1,972 / 4,385); only the 2 U3SITE pairs (2 lines) remain. Also every T₄-kept word of every S4-OPEN pair of the seven σ_max = 4 files is now dead (R53's 11 TIMEOUT words separated; 7 more E562 bwl 34 pairs have σ = 4 closed) | **computed** |
| 9 | **V20b bwl 27 (σ_max = 4, L = 27), the other 26 DR₂-EXACT1 pairs (§6.4):** generator on all 26 (3 at 2 g_max = n), 3,433 T₃-tileable words: 3,425 SLSEP, 8 Lemma-1L′-DEAD. With §4: **all 27 pairs / 459 lines CERT-S4MAX**; the 7 NO-DR2 (51 lines) and 6 U3SITE (62 lines) σ_max = 4 pairs not touched | **computed** |
| 10 | **F₃ bwl 21 (L = 26) and E562 bwl 34 (L = 34) at σ_max = 4 (§6.5):** F₃: **26 pairs / 27 lines CERT-S4MAX** (1,958 T₃-tileable words, all SLSEP), 4 pairs not reached, 14 pairs (61 lines) with g_max > n/2 open (8 need Theorem G^O runs, 6 have g_max ≥ n − P₂); E562 bwl 34: **3 pairs / 151 of 196 lines CERT-S4MAX** (160 words, all SLSEP), 43 pairs (45 lines) not reached | **computed** |
| 11 | **U3SITE (§5):** second reading of R54 §4.2 — correct, no gap (four implicit steps written out); T₃^U valid at equality; Proposition G^{U,O} reduces σ ≤ 2 with a u-shell to a generation problem (not run: the relaxed-liveness pass does not finish at large g_max); **σ = 3 (τ ≤ 1) closed by separation (and T₃^U) on all 70 pairs / 116 lines** (R54: 3 / 3) | **proved** (reading, one author) / **computed** (σ = 3) / **open** (σ ≤ 2 with a u-shell) |

## 1. Theorem G at equality (proofs first)

### 1.1 Where Round 49 uses 2 g_max < n

R49's proof of Theorem G and Lemma NP (R49 §1.3–1.4, read again line by line for this purpose) uses the hypothesis 2 g_max < n at
exactly three places, and the engine's comment (`round49_exact_tile.cpp`, `applicable`) names the same ones:

1. **(a) one-region beads.** A bead consisting of one region D (∂D = αβ⁻¹, α ⊂ u, β ⊂ v) has |α| + |β| = n and |α|, |β| ≤ n/2
   (u, v Dehn-reduced), so |β| = n/2 (Lean `one_region_bead_half`); β is non-shell, and 2 g_max < n excludes it.
2. **Lemma NP (i)** (no region with two v-edges): the flat neighbour Y has ≥ n − P₂ > n/2 > g_max non-shell letters.
3. **Lemma NP (iii)** (no disc hanging off v): its corner region has ≥ n − m > n/2 > g_max non-shell letters.

In 2 and 3 the strict inequality comes from 2P₂ < n (and m ≤ P₂): n − P₂ > n/2 ≥ g_max already gives the contradiction when
2 g_max ≤ n (Lean `np_equality`, `np_hanging_equality`). Lemma NP (ii) and the cost / budget part (c) and the length part (d) of
Theorem G do not involve g_max. So only the one-region bead needs a new argument at 2 g_max = n.

### 1.2 Theorem G= (proved; arithmetic in Lean)

**Theorem G=.** Let 1 ≤ σ ≤ 3 and 2 g_max ≤ n. If M has exactly σ shells, the tiles and junctions of M form a T_σ-tiling of v
(R49's definition, unchanged), and Lemma NP holds.

*Proof.* By §1.1 it suffices to show that at 2 g_max = n no bead of M consists of one region. Suppose B₀ is a one-region bead with
v-side β, |β| = n/2 = g_max. Its letters are non-shell (D touches u), and the non-shell v-length g satisfies |β| ≤ g ≤ g_max = |β|.
So g = |β|: **every letter of v outside β lies on a shell arc** (and every shell arc has the minimal length n − P₃; Lean
`geq_nonshell_on_bead`, `geq_shells_minimal`). Since σ ≥ 1 there is a shell, and it lies in a bead B ≠ B₀ (M is singular, every
region lies in a bead, and B₀'s only region is not a shell). The v-side β_B of B is disjoint from β, so every letter of β_B lies on
a shell arc.

*Both corners of B are wild.* If a corner p of B had bead-degree 2, the last u-edge and the first v-edge at p would lie on one
region R (the region in the only angle of B at p). R has a u-letter, so it is not a shell (a shell's boundary is one v-run and three
interior edges); but the v-edge at p lies on a shell arc, i.e. on the boundary of a shell, and each boundary edge of B lies on
exactly one region of B. Contradiction. So d_B(p), d_B(q) ≥ 3 and κ(p), κ(q) ≤ 0 (Lean `vertex_wild`).

*Curvature of B.* Σ_B κ = 6 (B is a disc). Since no corner has bead-degree 2, no region has a boundary run through a corner, so
every region of B other than the shells has κ ≤ 0: interior regions i ≥ 7; one run on v and not a shell: i ≥ 4 (i ≤ 2 is a 2-site
of the Dehn-reduced v, i = 3 a shell); one run on u: i ≥ 4 (u strongly reduced); e ≥ 2 runs, separated by interior edges: i ≥ e,
κ ≤ 6 − 3e ≤ 0 (Lean `region_two_runs`); a region whose boundary is all of ∂B would be the whole bead, which contains a shell.
Non-corner boundary vertices and interior vertices have degree ≥ 3. Hence 6 = Σ_B κ ≤ #shells(B) (Lean `wild_corners_shells`), so
B holds ≥ 6 > 3 ≥ σ shells (Lean `geq_one_region_bead_impossible`). Contradiction. ∎

*Remarks.* (1) The count excludes one-region beads at 2 g_max = n for every 1 ≤ σ ≤ 5 (`geq_one_region_bead_impossible_five`).
At σ = 4 the hanging-disc condition of R49's model is removed by R52's NP₄ (iii), which was proved under 2 g_max < n and was not
re-read at equality, so T₄ is not extended here; no σ = 4 case of this round needs it (for the 140-line pair g_max(σ = 4) =
27 − 24 = 3). (2) At σ = 0 one-region beads genuinely occur (a DR₁ bead), and at σ ≤ 2 Lemma NP holds by curvature alone (§5.2);
Theorem G= is the statement needed at σ = 3.

**Consequence for R49's engine.** T₃ is a valid filter for words with 2 g_max = n; the engine's `applicable` test (2 g_max < n,
else HANG) may be relaxed to 2 g_max ≤ n for 1 ≤ σ ≤ 3. `experiments/round55_exact_geq.py` writes that patch of R49's engine
(active only with `GEQ=1`); `round55_exact_tgen.cpp` (§2) has it built in (`GEQ=1`).

**Downstream lemmas at equality.** The level-A / Lemma 1L′ / S0 / NF program (R50–R53; run through `round53_exact_nf4.py`) returns
NA when 2 g_max ≥ n. I read the statements and proofs of R50 §1 (Lemmas V, A, R, Col), R51 §2 (bead lemmas, Lemma 1L′, S0), R52 §1
(Lemma NF) and R53 §1 (Lemmas T, NF₄) for uses of g_max or of n/2: the hypothesis 2 g_max < n appears only as a standing assumption
inherited from Theorem G (the tile list and the budget, both unchanged by Theorem G=); the Python modules use g_max only for the
gap bound (automatically satisfied, see §2.1) and for `applicable`. `experiments/round55_exact_nfgeq.py` runs R53's program
unchanged with `applicable` extended to 2 g_max = n for 1 ≤ σ ≤ 3. *proved (one author, this reading); no positive control exists
at equality* — the 18 genuine σ = 2 partners of R46 have 2 g_max − n ∈ {−24, …, −1} (16, all OPEN as before) and {1, 3} (2, NA,
n odd), so none is at equality (`round55_exact_nfgeq.py geqcontrols`, `results/round55_exact_geq.txt`).

### 1.3 Theorem G^O: one-region beads as tiles when n/2 ≤ g_max < n − P₂ (proved; one author)

The same reading gives a second extension. **Theorem G^O.** Let 1 ≤ σ ≤ 3 and g_max < n − P₂. Then the tiles and junctions of M
form a T_σ-tiling of v in which, besides R49's tiles, **O tiles** may occur: a one-region bead, i.e. a v-arc r[0, n/2) (n even) whose
complement r[n/2, n) is the bead's u-side, a cyclic subword of u^{±1}; doubled cost 0; it lies between two corners (bead identity
6 = 2 + 2 + 2, no shell). *Proof.* Lemma NP (i) and (iii) only need g_max < n − P₂ (the flat neighbour has ≥ n − P₂, the hanging
corner region ≥ n − m ≥ n − P₂ non-shell letters; Lean `np_go`); NP (ii), the costs and the budget do not involve g_max; in (a) the
one-region bead is listed instead of excluded. ∎ Since 2P₂ < n, the window n/2 < g_max < n − P₂ is non-empty; at 2 g_max = n
Theorem G= shows that O tiles do not occur when σ ≥ 1. Implemented as `OTILE=1` in `round55_exact_tgen.cpp` (O tiles after a corner;
`applicable` extended to g_max < n − P₂ for σ = 3); not run this round (it concerns 8 F₃ bwl 21 pairs / 32 lines, §6.5).

## 2. A pruning generator of the T₃-tileable words (computation second)

### 2.1 The generator

R49's engine has three modes: `test` (is a given word T_σ-tileable; memoised), `cand` (enumerate the weak C_σ candidates, then
`test` each — the node count is that of the weak C3 enumeration, so nothing is pruned) and `gen` (a depth-first search over tile
sequences that outputs Tile_σ(u; L), the set of cyclic words v ≠ u, |v| ≤ L, cyclically and Dehn-reduced, φ(v) = ±φ(u), with a
T_σ-tiling — but with no memo, so every partial tiling is explored). `experiments/round55_exact_tgen.cpp` includes R49's engine
verbatim (tiles, costs, junction rule, closure rule, letter checks) and replaces only the search:

1. *relaxed liveness:* for each anchor shell, a memoised search over the tiling states (position, shells, doubled cost, gap,
   pending tile (type, relator, length, left edge), corner flag, anchor edge) decides whether a closing completion exists when the
   letters are ignored (transitions in exactly R49's order and with R49's conditions; the copy segments only by length);
2. *generation:* R49's `gen` search with its letter checks (free and Dehn reduction while appending, cyclic reduction, Dehn
   reduction and φ at the closure), entering a child state only if it is live.

Since a state's set of closing completions does not depend on the letters already written, step 2 visits exactly the branches of
R49's `gen` that contain a closed tiling, so it outputs exactly Tile_σ(u; L). A T_σ-tiling has σ disjoint 3-site arcs (its S
tiles) and ≤ g_max other letters, so **Tile_σ(u; L) ⊆ weak C_σ(u; L)**, and it equals the set of weak C_σ candidates that `test`
keeps: the generator replaces "weak C3, then T₃" by one pruned search. (The gap bound g ≤ g_max(L) is automatically true at every
length: g = |v| − Σ(shell arcs) ≤ |v| − σ(n − P₃).)

### 2.2 Checks (computed; three implementations)

| check | result |
|---|---|
| V22 bwl 24, W = xxxxxxxxyXXXXyXyyxYXY, u = xyxyxyxyxY, L = 28: R49 `cand` (R54's run: 3,651 weak C3 candidates, 2,421,496 nodes), R49 `gen` (14,321,415 nodes), tgen (9,994 generation nodes, 3,140,444 relaxed states, 25 s) | **the same 6 words** from all three |
| V22 bwl 24, W = xxxxxxyxYxYXYYYXXXXXXy, u = xYxYYYYYY, L = 28: R49 `cand` (R54: 1,847 candidates, kept 35) vs tgen (52,152 nodes, 36 s) | **the same 35 words** |
| 140-line pair, L = 27, `GEQ=1`: R49's `tile test` (patched, `GEQ=1`) on the 1,697 generated words and on 3,000 random near-miss words (one-letter substitutions, insertion + deletion, glued halves of generated words; each cyclically and Dehn-reduced with φ = ±φ(u), not generated; `round55_exact_tgencheck.py`) | **1,697 / 1,697 KEEP; 3,000 / 3,000 DROP** (none of the sampled non-generated words is tileable) |
| 140-line pair, \|v\| ≤ 25: R49 `cand` at L = 25 (its own weak C3 enumeration, then T₃) vs the generated words of length ≤ 25 | **the same 330 words** (R49 `cand`: 9,411 weak C3 candidates, 2,461,820 nodes, kept 330; the generator's words of length ≤ 25: 330, literally equal) |
| the build used for §4 (`bin/tgen`, 23:34) vs the final source (`bin/tgen2`, identical to a fresh build of `round55_exact_tgen.cpp`): W = xxxxxxyxYxYXYYYXXXXXXy, u = xYxYYYYYY, L = 28 | **the same 35 words, the same node counts** (52,152 / 2,731,223) |

These check the code against R49's engine (R49 `cand` and `test` are R49's own implementations of weak C3 and of the tile test);
they do not check Theorem G= itself, which is a paper proof (§1.2).

## 3. Separation through PSL(2, p) (a lemma, then a program)

### 3.1 The lemma and the program

**Lemma SL (proved; standard).** Let ρ: G_W = ⟨x, y | W⟩ → PSL(2, p) (p an odd prime) be given by matrices A, B ∈ SL(2, p) with
W(A, B) = ±I. If tr u(A, B) ≠ ± tr v(A, B) (mod p), then v is conjugate in G_W neither to u nor to u⁻¹; in particular there is no
reduced annular diagram with boundary labels u and v, and v is no partner of u, whatever its σ. *Proof.* ±tr is a class function
on PSL(2, p) (tr(gXg⁻¹) = tr X, and the lift of an element of PSL(2, p) is determined up to sign), and tr X⁻¹ = tr X in SL(2). ∎

`experiments/round55_exact_slsep.cpp` searches such ρ: for each prime 5 ≤ p ≤ PMAX, A runs over the companion matrices
[[0, −1], [1, t]], t ∈ F_p (a non-scalar matrix of SL(2, p) is GL(2, p)-conjugate to the companion matrix of its characteristic
polynomial, and conjugating ρ by GL(2, p) changes neither the relation nor any trace; scalar A gives an abelian image, under which
u and v agree because they agree in G_W^ab), B over all of SL(2, p) (p³ − p matrices), keeping (A, B) with W(A, B) = ±I and
AB ≠ BA. A candidate is SLSEP as soon as one ρ separates it; the output line records p, A, B and the two traces. Cost per W:
≈ Σ_p p⁴ evaluations of W (0.1 s for p ≤ 31, ≈ 10–30 s for p ≤ 61), candidates of the same W share the search.
`experiments/round55_exact_slcheck.py` checks every SLSEP line independently (Python integers: p prime, det A = det B = 1,
W(A, B) = ±I, AB ≠ BA, recomputed traces with tr u ≠ ± tr v). *computed + checked*.

This is the separation step of R48/R49 (`permsep`, homomorphisms to S_k, k ≤ 8) with PSL(2, p) in place of S_k. It is far
stronger here: a two-generator one-relator group has a curve of SL(2)-characters, hence representations to PSL(2, p) for most p,
while the relators of these families have few small permutation representations (W = xxxxxxyxYYxyXXXXXy has none to S_k for
k ≤ 7 and seven to S₈, which separate nothing of §4; R49: 0 of 455 candidates separated by S_k, k ≤ 8).

### 3.2 What it was run on (computed; every SLSEP line checked)

| input | words | SLSEP (primes used) | not separated | `slcheck` |
|---|---|---|---|---|
| 140-line pair, all T₃-tileable words (§4) | 1,697 | **1,697** (p = 11: 1,386; 23: 311) | 0 | 1,697 OK |
| V22 bwl 24, R54's open σ = 3 words (2,149 not run + 5 TIMEOUT) | 2,154 | **2,154** (p ≤ 31) | 0 | 2,154 OK |
| E562 bwl 32, R54's open σ = 3 words (64,200 never T₃-tested; 63 T₃-kept, not run; 7 TIMEOUT) | 64,270 | **64,270** (62,799 with p ≤ 31; 1,471 with 37 ≤ p ≤ 53) | 0 | 64,270 OK |
| E562 bwl 34 (σ_max = 3), R54's queue (2,695 not run, 21 TIMEOUT, 273 DEAD) | 2,989 | **2,966** (2,884 with p ≤ 41; 82 with 41 ≤ p ≤ 59) | 23 (20 of them separated by S_k, k ≤ 8, R48's `permsep`; 3 Lemma-1L′-DEAD, §6.3) | 2,966 OK |
| σ = 4: T₄-kept words of all S4-OPEN pairs of the seven σ_max = 4 files without an NF4-DEAD verdict (R53's 11 TIMEOUT words, E562 bwl 34) | 11 | **11** (p ≤ 31) | 0 | 11 OK |
| V22 bwl 24, the first SKIP-BUDGET pair: T₃-tileable words (§6.1) | 67 | **67** (p ≤ 29) | 0 | 67 OK |
| V20b bwl 27, 26 further σ_max = 4 pairs: T₃-tileable words (§6.4) | 3,433 | **3,425** (p ≤ 53) | 8 (all Lemma-1L′-DEAD, §6.4) | 3,425 OK |
| F₃ bwl 21, σ_max = 4: T₃-tileable words (§6.5) | 1,958 | **1,958** (p ≤ 41) | 0 | 1,958 OK |
| E562 bwl 34, σ_max = 4: T₃-tileable words (§6.5) | 160 | **160** (p ≤ 29) | 0 | 160 OK |
| U3SITE (70 V20b bwl 27 pairs), σ = 3: weak C3 candidates not T₃^U-DROP (§5.3) | 23,066 | **22,825** (19,043 with p ≤ 31; 3,782 with 37 ≤ p ≤ 61) | 241 (237 separated by S_k, k ≤ 8 (R48's `permsep`, checked), 3 T₃^U-DROP, the last one separated by S_10) | 22,825 OK |

Consistency: the 1,209 words of §4 that Lemma 1L′ kills are all separated too (two independent methods agree; a genuine partner
could be neither). Every SLSEP line of this section also passes the `en` track's checker (`round53_en_pslcheck.py`, its own
evaluation convention) after a one-line format conversion: **99,602 certificates verified, 0 failed** (every SLSEP line of the
table, and 69 repeats from a preview run; `runs.sh results`).

## 4. V20b bwl 27's 140-line pair: certified exact at L = 27

W = xxxxxxyxYYxyXXXXXy (n = 18, C(7), not P3, 2P₂ < n, n − P₃ = 6), u = xxyxxyxxyxYxy, L = 27, 140 closure lines. σ ≤ ⌊27/6⌋ = 4.

* **σ ≤ 2:** DR₂^full(u; 27) = {u} (R50 status EXACT1, Theorem S′). *proved + computed (R50).*
* **σ = 4:** R52's T₄ keeps 23 words, all NF4-DEAD (R53 §2.3). *computed (R52, R53).*
* **σ = 3 (new).** g_max = |v| − 18 ≤ 9 = n/2, with equality exactly for |v| = 27, so Theorem G= (§1.2) applies at every length:
  every σ = 3 partner of length ≤ 27 is T₃-tileable. The generator (`GEQ=1 tgen b27/p140.txt 27 3`, 63.5 s, 1,164,824 generation
  nodes, 7,847,802 relaxed states) lists **1,697 T₃-tileable words** (lengths 27: 1,367; 25: 275; 23: 47; 21: 8; no LIMIT).
  **All 1,697 are separated from u by PSL(2, p)** (p = 11 for 1,386 words, p = 23 for 311; every line checked by `slcheck`), so none
  is a partner (Lemma SL). Second route, independent of §3: the Lemma 1L′ / S0 program at equality (`round55_exact_nfgeq.py`,
  60 s per word, stopped by me after 1,211 words once the separation was complete): **1,209 DEAD, 2 OPEN**, every word with at least
  one tiling of the Python enumerator (consistency with the C++ generator). The two OPEN words are not partners (both SLSEP with the same ρ to PSL(2, 11); its arithmetic is also checked in Lean,
  `ExactSep.sep_v₁`, `sep_v₂`):
  v = XXYXyyXYYXyyXYxyxYYxyyxYYxy (tiling S S S B of doubled cost 2, so r = 6 − 2 = 4, beyond Lemma 1L′ (r = 0) and S0 (r = 2);
  no S_k separation for k ≤ 8; not joined to u inside cap 33, `open42 --mincap`: the cap-33 ball of u has 808 words) and
  v = XXyyXYxyxYYxyxyxYYxyxYXyyXY (S0 with t > 0).

**Verdict: CERT-S4MAX** — every Dehn-reduced partner of u of length ≤ 27 is u itself (up to cyclic permutation), so all **140 closure lines of this pair are
exact at L = 27**. *computed*, resting on: Theorem S′ (proved), DR₂^full (computed, R50), Theorem G= (proved here, one author; the
arithmetic in Lean), the completeness of the generator (computed; §2.2: three agreements with R49's engine, 3,000 near-miss words
all rejected, and R49's own weak C3 + T₃ at L = 25 reproducing the 330 generated words of length ≤ 25 exactly), Lemma SL
(proved) with 1,697 checked separations, R52's T₄ and R53's NF₄ (σ = 4). The record
(`certificates/round55_exact_s4max.txt.gz`, header `## CERT-S4MAX-TGEN`) holds the T4R line, the T₄ CAND line and the 23 NF4-DEAD
lines, the TILE line with all 1,697 words, and one verdict line per word (1,209 NF-DEAD, 488 SLSEP; the SLSEP lines of all 1,697
words are in `results/round55_exact_sep.txt.gz`). With R49–R54 this was the largest open pair of V20b bwl 27 (140 of its 572
σ_max = 4 lines).

## 5. U3SITE

### 5.1 Second reading of the u-shell argument of R54 §4.2 (proved; reading)

I read R54 §4.2 against R49 §1.3–1.4, R46 §1.2–1.3 (bead budget, Lemma 0), R52 §3.1 (NP₄) and R53 §1.1 / R54 §1.1 (Lemma T),
without using R54's programs. **Verdict: correct; no gap.** The statement "every v with a σ = 3, τ ≤ 1 diagram is T₃^U-tileable"
holds as written. Four points that R54 leaves implicit, all of which hold:

* **(U1) The curvature identity.** On a U3SITE pair u is Dehn-reduced, so a region with one run on u and i ≤ 2 is excluded (its run
  would exceed n/2) and i = 3 is exactly a u-shell (κ = +1); every other cell is as in R49. Hence Σ(non-shell defects) = σ + τ and
  every cost bound of Theorem G holds with the doubled budget 2(σ + τ) ≤ 2σ + 2 (Lean `Round54.ExactU3.u3_budget`).
* **(U2) Lemma NP (ii) with u-shells, all cases.** R54 cites only s(B) + τ(B) ≤ 4. In full: a bead region D holding both corners has
  corner part 2 + 2 + κ(D) with e(D) ≥ 3, i(D) ≥ 1, so s(B) + τ(B) ≥ 2 − κ(D) ≥ 3. Its i(D) interior edges form j paths, each
  cutting off a disc whose boundary arc contains no corner; such a disc needs Σκ_M = 2 + k ≥ 3 inside it. On the u side the only
  positive cells are u-shells (≤ τ ≤ 1 < 3; the disc contains no v-shell by the u-side form of Lemma T, U3); on the v side it holds
  ≥ 3 v-shells, so (σ = 3) exactly one such disc, k = 1, and it is R49's pocket (i) (flat neighbour with ≥ n − P₂ > g_max non-shell
  letters, valid also at 2 g_max = n by §1.1). With i(D) ≥ 2 the count gives ≥ 2 discs, i.e. ≥ 6 v-shells or a u-side disc:
  impossible.
* **(U3) The u-side form of Lemma T.** R54's exclusion of regions with two u-runs ("6 = S + 4 − k with S ≤ 1", Lean `u3_two_urun`)
  needs that the disc cut off on the u side contains no v-shell. This is Lemma T with u and v exchanged: R54 §1.1's H₁ argument is
  symmetric in the two boundary components (a simple arc from u to u splits M into an annulus containing v and a disc meeting ∂M
  only in an arc of u). So S ≤ τ ≤ 1.
* **(U4) Discs hanging off u or v.** R46's Lemma 0 count becomes, off u, 6 ≤ 2 + 1 + τ ≤ 4 (attachment vertex ≤ 2, the region at it
  ≤ 1, u-shells ≤ τ): impossible; off v unchanged (≥ 3 v-shells, then R49's (iii)). One-region beads: as in R49, or by Theorem G=
  at equality (§1.2; with u-shells the other bead needs 6 ≤ s(B) + τ(B) ≤ 4).

So the u-shell argument now has a second reader; its planar steps remain on paper. With §1, **T₃^U is also valid at 2 g_max = n**.

### 5.2 σ ≤ 2 with one u-shell: a tiling filter valid at every length (proved; one author)

The obstruction R54 named for route (i) is that Theorem G and Lemma NP need 2 g_max < n, and at σ ≤ 2 g_max is large. At σ ≤ 2 the
length conditions can be replaced by curvature, and the one remaining configuration becomes a tile:

**Proposition G^{U,O}.** Let u be Dehn-reduced with no two letter-disjoint 3-site occurrences (τ_max ≤ 1; all 70 U3SITE pairs of
V20b bwl 27, R54 §4.1), v Dehn-reduced, M a reduced annular diagram for (u, v) of minimal area with σ ≤ 2 v-shells and τ ≤ 1
u-shells. Then v is cut into R49's tiles S, B, C, DL, DR, F and **O tiles** (one-region beads: a v-arc r[0, n/2) whose complement
r[n/2, n) is a cyclic subword of u^{±1}; n even; doubled cost 0, between two corners), with R49's junctions and costs, total doubled
cost ≤ 2σ + 2τ, and with R54's relaxed column / corner conditions at the 3-site occurrences of u. **No condition on g_max.**

*Proof.* As R49's proof of Theorem G, with the three length-based steps replaced. (a) Regions with ≥ 2 v-runs: the pocket on the
side away from u contains no u-shell (Lemma T) and needs Σκ_M = 2 + k ≥ 3, i.e. ≥ 3 v-shells > σ. Discs hanging off v: ≥ 3 v-shells
(R46 Lemma 0); off u: (U4). Bead regions holding both corners: (U2) with σ ≤ 2 (the v-side disc needs ≥ 3 v-shells). Regions with
two u-runs: (U3). (b) One-region beads have κ = 2 with two corners of κ = 2 (bead identity 6 = 2 + 2 + 2, no shell, no cost); they
are not excluded but listed as O tiles: the bead's u-side is a cyclic subword of u (orientation-permissive). (c) Costs: R49's, with
the u-shells adding τ to the defect available (U1). (d) The length bound is not needed. ∎

*Status of route (i).* The filter is implemented as an option of the generator (`OTILE=1`, O tiles after a corner; `U3TILE=1` in
the U3SITE build `bin/tgenu`; σ = 1, 2 anchored at a shell). σ = 0 (τ = 1) needs anchors at non-shell tiles and is not implemented.
A first probe (a genuine σ = 2 partner of R46 as positive control, L = 29, g_max = 13) did not finish its relaxed-liveness pass in
2 minutes under load: at σ ≤ 2 the state space grows with g_max, so the route needs a sharper state (e.g. the copy segments
restricted to positions of u) before it can run on the 70 pairs. *open (computation)*; the proposition itself is proved (one author).

### 5.3 σ = 3 on the 70 U3SITE pairs: closed on all of them, by separation (computed)

R54 §4.3 left 1,879 T₃^U-KEEP words (which cannot go to Lemma 1L′: its level-A rules were proved for strongly reduced u) and
21,187 weak C3 candidates that T₃^U did not reach. Separation needs neither: weak C3 is a complete σ = 3 candidate list on these
pairs (it does not use u's reducedness; R52 §5 (a), R54 §4.2), so every candidate is either T₃^U-DROP (R54) or must be separated.
`slsep` on the 23,066 words: 19,043 separated with p ≤ 31, 3,782 more with 37 ≤ p ≤ 61 (241 left; 237 separated by S_k, k ≤ 8 (R48's `permsep`, checked), 3 T₃^U-DROP, the last one separated by S_10). Tally
(`round55_exact_sepcert.py u3`, T₃^U verdicts, SLSEP and S_k lines): **σ = 3 (τ ≤ 1) is closed on all 70 pairs (116 lines)** (R54: 3 / 3).
With R53's "σ ≤ 2, τ = 0" result, what is open for these 70 pairs is σ ≤ 2 with one u-shell (§5.2), and nothing else.
Left after PSL(2, p ≤ 61): 241 words on 5 pairs. W = xxxyXXyyXyyXXYXYXyXYxxYYxYY, u = xyxyxyxyxY (1 line): 232 of its 1,487
candidates, none T₃^U-tested (R54's box did not reach the pair); this relator has few PSL(2, p) representations (its other 1,255
candidates were all separated at p = 13; 320 representations for 37 ≤ p ≤ 61). W = xxxyxyxYxyXXXyyXyyXXYxYYxYY, u = xyxyxyxyxY
(1 line): 2 untested words. Three pairs with u = xyxyxyxyxyyy (W = xxxxxxyXXXXXyXYXYYYXY and xxxxxxyXXXXXyXYYYXYXY, 8 lines each;
W = xxxxxyXXXXyxYXYXYYYXyXY, 3 lines): 1, 2 and 4 T₃^U-KEEP words. R48's `permsep` (S_k, k ≤ 8, 5 s) separates 237 of them (per pair: 229 of 232, 2 of 2, 1 of 1, 1 of 2, 4 of 4; every SEP line passes `round48_exact_sepcheck.py`). The 4 left: R54's T₃^U engine (rebuilt from `round54_exact_u3tile.py`) drops the 3 words of W = xxxyXXyyXyyXXYXYXyXYxxYYxYY that R54 had not tested and keeps the fourth, v = XXYYYXYXYXXYYYXYXYxyXYYYXY (W = xxxxxxyXXXXXyXYYYXYXY, u = xyxyxyxyxyyy, 8 lines; R54 kept it too); `slsep` with 67 ≤ p ≤ 113 does not separate it (207,376 representations); S_k with k = 10 does (`permsep 10`, 6-minute box; the SEP line passes `round48_exact_sepcheck.py`), so σ = 3 is closed on all 70 pairs.
*computed*; validity: weak C3 on U3SITE pairs and T₃^U (R54 §4.2; second reading §5.1), Lemma SL, R48's S_k separation.

## 6. The queues and further σ_max = 4 pairs

Criteria as in R53 §4 / R54 §2 (CERT-S4MAX: σ ≤ 2 DR₂^full EXACT1; σ = 3 every weak C3 candidate — or every T₃-tileable word of the
generator — T₃-DROP, Lemma-1L′-DEAD or SLSEP; σ = 4 S4-NONE or every T₄-kept word NF4-DEAD or SLSEP), with SLSEP added as a way to
close a word (`round55_exact_sepcert.py`, which without SLSEP input reproduces R54's per-pair verdict files for V22 bwl 24,
E562 bwl 32 and both E562 bwl 34 tallies line for line). *computed*; labels of the ingredients as in R54 §2 plus Lemma SL (proved).

### 6.1 V22 bwl 24 (σ_max = 4, L = 28)

All 2,154 open words of R54 (the 2,149 not reached, among them 3 × 670 of the three pairs with W = xxxxxxyXYYYxyXXXXXXyy, and the
5 TIMEOUT words with u = xyyyyxY) are SLSEP: **the 8 open CAND3 pairs are CERT-S4MAX; all 98 selected pairs (101 lines) are now
certified** (R54: 90 / 93). The 12 C3 SKIP-BUDGET pairs (σ ≤ 2 EXACT1, σ = 4 S4-NONE or closed in R53): the generator replaces the unfinished weak C3
enumeration (`GEQ=1 tgen2 q/skip_v22_pairs.txt 28 3`). It finished the first pair, W = xxxxxxxxyXXXXXYYYXYXy, u = xyxYYYY
(g_max = 10 < n/2: **67 T₃-tileable words, all SLSEP → CERT-S4MAX**; 203 s, 1.9·10⁷ relaxed states); I stopped the run there to
give the time to V20b bwl 27 (§6.4). The other 11 need ≈ 40 minutes of generation.

| V22 bwl 24, σ_max = 4 (127 pairs / 131 lines) | R54 pairs / lines | **R55 pairs / lines** |
|---|---|---|
| CERT-S4MAX | 90 / 93 | **99 / 102** |
| open: TIMEOUT word / words not run | 4 / 4, 4 / 4 | 0 / 0 |
| C3 SKIP-BUDGET | 12 / 12 | 11 / 11 |
| NO-DR2 / U3SITE | 8 / 9, 9 / 9 | 8 / 9, 9 / 9 |

### 6.2 E562 bwl 32 (σ_max = 4, L = 32)

All 64,270 open weak C3 candidates of R54 (64,200 never T₃-tested, 63 T₃-kept and not run, 7 TIMEOUT) are SLSEP — T₃ is not needed
for them. **All 12 CAND3 pairs (57 lines) are CERT-S4MAX** (R54: 7 / 48), among them W = xxxyxxYxyXXYXXXYXYYxyyyXYxy,
u = xxxyxxxyXYXXXYXy (5 lines; 53,959 candidates, all SLSEP). The SKIP-BUDGET pair (W = xxxxyxxyyXXYxyxyxxYYXXYXXXyXyxYY,
u = xyyyxYY; σ = 4 closed): not run this round (generation at L = 32).

### 6.3 E562 bwl 34 (σ_max = 3, L = 34)

R54's queue of 2,989 T₃-tileable words without a verdict: `slsep` separates 2,966 (p ≤ 59; one 15-minute run stopped by me at
p = 41 with 2,884, then the 105 others from p = 41 on: 82 more). Of the last 23 words (7 pairs), R48's `permsep` (S_k, k ≤ 8)
separates 20 (checked by R48's `round48_exact_sepcheck.py`: 20 OK) and the Lemma 1L′ program kills the other 3 at level A in 6 s
(W = xxxxyyXXyyyxYxxxYXYXYXYxyxyXXXyXYY, u = xxxxyXXXy; v = XXXXXXYxxYYXXXXYxxYYXXXXYxxYY, XXXXXXXXYxxYYXXXXYxxYYXXXXYxxYY,
XXXXYYXXXXYxxYYXXXXYxxYYXXXXYxxYY; R54 had not reached them, and the same words were already level-A-DEAD for three sibling
relators). Tally (`round55_exact_sepcert.py pipe`, R51's pipetally with
SEP):

| E562 bwl 34, σ_max = 3 | R54 exact pairs / lines | **R55 exact pairs / lines** | R55 open |
|---|---|---|---|
| λ₃ = 4 (963 pairs / 2,598 lines) | 486 / 1,385 | **963 / 2,598** (EXACT1 54 / 95, CERT-T3 223 / 712, CERT-A 177 / 488, CERT-1L 32 / 90, CERT-SEP 477 / 1,213) | — |
| λ₃ = 7 (185 / 443) | 148 / 338 | **185 / 443** (EXACT1 5 / 5, CERT-T3 41 / 80, CERT-A 99 / 250, CERT-1L 3 / 3, CERT-SEP 37 / 105) | — |
| λ₃ = 1 (1,340 / 2,664) | 1,338 / 2,662 | 1,338 / 2,662 | 2 U3SITE |
| **total (2,488 / 5,705)** | 1,972 / 4,385 | **2,486 / 5,703** | 2 U3SITE |

**+514 pairs / +1,318 lines of E562 bwl 34 certified exact; the σ_max = 3 part of E562 bwl 34 is finished except its two U3SITE
pairs.** (CERT-SEP = every T₃-tileable candidate dies, some only by a separating homomorphism; MULTI pairs keep R51's mincap rule —
none is NON-EXACT.) *computed*.

### 6.4 V20b bwl 27 (σ_max = 4, L = 27): the other 26 DR₂-EXACT1 pairs

V20b bwl 27 has 40 pairs / 572 lines with σ_max = 4: 27 pairs / 459 lines with DR₂ EXACT1 (the 140-line pair of §4 and 26
others), 7 NO-DR2 pairs (51 lines) and 6 U3SITE pairs (62 lines). For the 26 others the generator ran in three boxes, pairs with
most lines first (`GEQ=1 tgen2 b27/pairs26.txt 27 3`, interrupted by a machine restart after 13 pairs; the rest in a 9- and an
11-minute box): **26 pairs complete** (3 of them at 2 g_max = n, n = 18: Theorem G=; 32–179 s per pair),
**3,433 T₃-tileable words**. `slsep` (p ≤ 61) separates 3,425; the other 8 (W = xxxxxxxyXXXXyXYXyy, u = xyxyyyyyy: 6 words;
W = xxxxxxyXXXXXYXyyXY, u = xyxYYYY: 2 words) are Lemma-1L′-DEAD (`round55_exact_nfgeq.py test`, σ = 3). `round55_exact_cert.py`
(σ ≤ 2 DR₂ EXACT1, σ = 3 by the generator, σ = 4 from R53's T₄ tallies and NF4 verdicts) then gives **all 27 pairs / 459 lines
CERT-S4MAX** (with the 140-line pair; the pairs with 92, 40, 40, 36, 26, 26, 14 lines among them).
**459 of V20b bwl 27's 572 σ_max = 4 lines are now certified exact** (R54: not started; the 7 NO-DR2 and 6 U3SITE pairs are untouched).
Records in `certificates/round55_exact_s4max.txt.gz` (`## CERT-S4MAX-TGEN`). *computed*.

### 6.5 E562 bwl 34 and F₃ bwl 21 at σ_max = 4

**E562 bwl 34, σ_max = 4 (L = 34, λ₃ = 10; the 46 pairs / 196 lines with DR₂ EXACT1 and σ = 4 closed: S4-NONE, or every T₄-kept
word NF4-DEAD, R53).** The 11 σ = 4 TIMEOUT words of R53 are SLSEP (§3.2), so 7 more pairs (22 lines, among them a 15-line pair)
now have σ = 4 closed; their σ = 3 part was not run. σ = 3 by the generator (`GEQ=1 tgen2 e34/pairs_e34.txt 34 3`, pairs with most lines first, one 8-minute run; all
46 pairs have 2 g_max < n): 3 pairs complete — W = xxxxyxxxyXYXXXYXYYxyyyy, u = xyyyyxYYY (116 lines; 16 T₃-tileable words,
83 s, 1.3·10⁷ relaxed states), W = xxxyxxxyXyyyxYYYXXYXy, u = xyyyyxYYY (33 lines; 34 words) and W = xxxxyXXXYXyxyyyxyXYYYXY,
u = xxxxyXXXy (2 lines; 110 words) — and **all 160 words are SLSEP: 3 pairs / 151 of the 196 lines CERT-S4MAX** (the first two
are the pairs R54 certified at L = 32 in E562 bwl 32, now at L = 34). The other 43 pairs (45 lines) were not reached. *computed*.

**F₃ bwl 21, σ_max = 4 (L = 26, n − P₃ = 6, λ₃ = 8; 44 pairs / 92 lines with DR₂ EXACT1 and σ = 4 S4-NONE or closed).**
Generator (`GEQ=1 tgen2 f3/pairs_f3.txt 26 3`, one 10-minute run, 11–25 s per pair): of the 30 pairs with 2 g_max ≤ n (25 strict,
5 at equality, Theorem G=), 26 are complete with **1,958 T₃-tileable words, all SLSEP: 26 pairs / 27 lines CERT-S4MAX**; 4 pairs
(4 lines) were not reached. The other 14 pairs (61 lines, among them the 15-, 11-, 9-, 8- and 7-line pairs) have g_max > n/2 and
the engine answers HANG: 8 of them (32 lines) have n/2 < g_max < n − P₂ and need Theorem G^O (§1.3; `OTILE=1` implemented, not
run and not cross-checked), 6 (29 lines) have g_max ≥ n − P₂ (Lemma NP (i) itself needs a new argument there). *computed*.

## 7. Lean

`lean/ACResearch/Round55/ExactGeq.lean` (namespace `ACResearch.Round55.ExactGeq`; `export PATH=$HOME/.elan/bin:$PATH; cd lean; lake
env lean ACResearch/Round55/ExactGeq.lean`, 3 s; no `sorry`, no `native_decide`; `#print axioms` for every theorem gives
`[propext, Classical.choice, Quot.sound]`). The arithmetic of §1 and §5; the planar statements are proved on paper only.

| theorem | content |
|---|---|
| `one_region_bead_half` | \|α\| + \|β\| = n, 2\|α\| ≤ n, 2\|β\| ≤ n ⇒ 2\|β\| = n = 2\|α\| |
| `geq_nonshell_on_bead`, `geq_shells_minimal` | at 2 g_max = n: g = \|β\| = g_max, and the shell arcs sum to exactly σ(n − P₃) |
| `vertex_wild`, `region_two_runs` | a corner of bead-degree ≥ 3 and a region with e ≥ 2 runs (i ≥ e) have κ ≤ 0 |
| `wild_corners_shells` | 6 = κ(p) + κ(q) + s + rest, κ(p), κ(q), rest ≤ 0 ⇒ s ≥ 6 |
| `geq_one_region_bead_impossible`, `…_five` | ≥ 6 shells in one bead contradicts σ ≤ 3 (and σ ≤ 5) |
| `np_equality`, `np_hanging_equality` | Lemma NP (i), (iii) need only 2 g_max ≤ n (with 2P₂ < n, m ≤ P₂) |
| `np_go` | Theorem G^O: Lemma NP (i), (iii) need only g_max < n − P₂ |
| `u3_geq_bead`, `u3_corner_disc`, `hanging_u_one_ushell` | T₃^U at equality (6 ≤ s(B) + τ(B) ≤ 4 impossible); (U2): a u-side disc cannot hold 2 + k ≥ 3; (U4): 6 ≤ 2 + 1 + τ impossible |
| `sigma_le_two_pocket` | Proposition G^{U,O}: a v-side pocket needs 2 + k ≥ 3 > σ v-shells |
| `p140_geq` | n = 18, n − P₃ = 6: g_max(27) = 9 = n/2; 2(N − 18) < 18 for 18 ≤ N ≤ 26 |

`lean/ACResearch/Round55/ExactSep.lean` (namespace `ACResearch.Round55.ExactSep`; `lake env lean ACResearch/Round55/ExactSep.lean`,
4 s; no `sorry`, no `native_decide`; `#print axioms`: `[propext, Classical.choice, Quot.sound]`, `lengths` only `[propext]`). The
arithmetic of the PSL(2, 11) certificate for the two words of §4 that Lemma 1L′ leaves OPEN, by `decide` on 2 × 2 matrices over
`ZMod 11`:

| theorem | content |
|---|---|
| `det_A`, `det_B`, `inv_A`, `inv_B`, `nonabelian` | A = [[0, 10], [1, 2]], B = [[1, 0], [3, 1]] ∈ SL(2, 11), the inverses used, AB ≠ BA |
| `rel_W` | W(A, B) = I for W = xxxxxxyxYYxyXXXXXy |
| `tr_u`, `tr_v₁`, `tr_v₂` | tr u(A, B) = 10, tr v₁(A, B) = 9, tr v₂(A, B) = 2 |
| `sep_v₁`, `sep_v₂` | the traces differ up to sign (so, by Lemma SL on paper, v₁, v₂ are no partners) |

## 8. Files and reproduction

All commands: `experiments/round55_exact_runs.sh SECTION` (sections `inputs build geq check p140 sep queue cert results lean`, in
the order run; working directory and Round 54's read-only inputs as set at the top of the script).

- `experiments/round55_exact_geq.py` — writes R49's engine with `applicable` relaxed to 2 g_max ≤ n (σ = 1–3, `GEQ=1`; §1).
- `experiments/round55_exact_tgen.cpp` — the pruning generator (§2): R49's engine included verbatim, relaxed-liveness memo +
  generation; options `GEQ=1`, `OTILE=1` (O tiles, §1.3 / §5.2), `U3TILE=1` (U3SITE build with `-DU3SRC`).
- `experiments/round55_exact_tgencheck.py` — near-miss words and the comparison with R49's `test` (§2.2).
- `experiments/round55_exact_surv.py` — TILE lines → SURV queues (resumable).
- `experiments/round55_exact_nfgeq.py` — R53's Lemma 1L′ / NF₄ program with `applicable` extended to 2 g_max = n; `geqcontrols`.
- `experiments/round55_exact_slsep.cpp` — PSL(2, p) separation (§3.1); `experiments/round55_exact_slcheck.py` — its checker.
- `experiments/round55_exact_cert.py` — per-pair verdicts and records for pairs whose σ = 3 part is done by the generator (§4, §6).
- `experiments/round55_exact_sepcert.py` — R53's s4cert and R51's pipetally with SLSEP (`s4`, `open`, `pipe`; §6).
- `experiments/round55_exact_runs.sh` — reproduction.
- `results/round55_exact_checks.txt` — §2.2 checks and the σ = 2 controls at the extended applicability.
- `results/round55_exact_p140.txt.gz` — the 140-line pair: TILE line (1,697 words), Lemma 1L′ verdicts, the OPEN-word checks.
- `results/round55_exact_sep.txt.gz` — every SLSEP / SLUNSEP line, the S_k (`permsep`) lines and Lemma 1L′ verdicts of the words
  PSL(2, p) left (§3.2, §5.3, §6), `slcheck` tallies and the `en` checker's verdict.
- `results/round55_exact_queue.txt.gz` — per-pair verdicts (S4C lines, pipetally rows) and the generator's TILE lines of §6.
- `certificates/round55_exact_s4max.txt.gz` — records of the newly certified pairs: `## CERT-S4MAX-TGEN` (σ = 3 by the generator:
  T4R, CAND + NF4-DEAD / SLSEP lines, TILE line, one NF-DEAD or SLSEP line per word) and `## CERT-S4MAX-SEP` (σ = 3 by weak C3: T4R,
  CERT3 line, one T₃-DROP / NF-DEAD / SLSEP line per candidate). Every SLSEP line can be re-checked with `round55_exact_slcheck.py`
  or, after the one-line conversion in `runs.sh sep`, with `round53_en_pslcheck.py`.
- `lean/ACResearch/Round55/ExactGeq.lean`, `lean/ACResearch/Round55/ExactSep.lean` — §7.

## 9. Leads for Round 56

1. **Certification is no longer the bottleneck; complete candidate lists are.** PSL(2, p) separation (§3) killed every word it
   was given except 23 words of E562 bwl 34, 8 V20b bwl 27 words (S_k and Lemma 1L′ killed those) and 241 U3SITE words (237 separated by S_k, k ≤ 8 (R48's `permsep`, checked), 3 T₃^U-DROP, the last one separated by S_10), in seconds per relator, including words that Lemma 1L′ cannot handle (r ≥ 4) and words never
   T₃-tested. So every pair whose weak C3 / weak C4 list or generator list is complete can be closed at once: run `slsep` on
   R49's 455 surviving V20b bwl 27 candidates and every other open candidate list of R48–R54 (σ_max = 3 files included; the
   T₄-kept words of every S4-OPEN pair were done this round, §3.2). What remains is generation: the 11 V22 bwl 24 and 1 E562 bwl 32 SKIP-BUDGET pairs
   (`tgen` needs ≈ 200 s per V22 pair: one 40-minute box), the 7 NO-DR2 / 6 U3SITE σ_max = 4 pairs of V20b bwl 27, F₃ bwl 21 and E562 bwl 34 at σ_max = 4 (4 + 43 pairs not reached; 14 F₃ pairs with g_max > n/2: Theorem G^O runs for 8 of them, a new Lemma NP (i) argument for 6), and the
   NO-DR2 pairs of V20b bwl 25 / 26 (R50's DR₂ step with a larger budget first). A faster generator would help most: the relaxed-
   liveness pass dominates (7.8·10⁶ states for the 140-line pair, 1.9·10⁷ for a V22 SKIP pair); a C++ port of the separation into
   the generator (separate each word as it is produced) costs nothing extra.
2. **U3SITE, σ ≤ 2 with one u-shell.** Proposition G^{U,O} (§5.2) makes route (i) a generation problem with budget 2σ + 2, O tiles,
   relaxed 3-site conditions and no g_max condition; then separation kills the words. Needed: σ = 0 anchors (B, C, DL, O) and a
   sharper generation state for large g_max (track the position along u: copy segments, O-tile complements and column u-arcs read
   u in order). With that, the 70 U3SITE pairs of V20b bwl 27 (and the U3SITE pairs of V22 bwl 24, V20b bwl 25 / 26) become
   computable. A second reader for Theorem G=, Theorem G^O and Proposition G^{U,O}.
3. **Why does PSL(2, p) separate so well, and can it be made uniform?** All but 272 of the 99,805 candidates tried were separated
   by some p ≤ 61, most by small p. A proof that, for these relator families, the trace functions of u and
   of a non-conjugate v of length ≤ L differ on the SL(2)-character curve (a polynomial identity test: tr u − ± tr v not identically
   zero on the curve, then a prime where it is non-zero) would replace the per-word search by an argument — and the words that are
   *not* separated (here 272 of 99,805; all of them died otherwise) are the natural place to look for genuine partners
   outside u's component. One obstruction is known (*proved*, Fricke): tr w(A, B) = tr w^R(A, B) on SL(2) for the reversed word
   w^R (tr w^R(A, B) = tr w(Aᵀ, Bᵀ), and (Aᵀ, Bᵀ) has the same tr A, tr B, tr AB), so a v conjugate in G_W to the reverse of u or
   of u⁻¹ is never separated by Lemma SL although it need not be a partner; such words need S_k or another invariant. The last U3SITE
   word of §5.3 (no separation by 207,376 representations to PSL(2, p), 67 ≤ p ≤ 113; separated by S₁₀) may be such a case
   (*heuristic*; not tested).
