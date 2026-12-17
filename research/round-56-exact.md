# Round 56 — track `exact`: separation on every open candidate list; R49's 455 V20b bwl 27 candidates, R50's pipeline lists and the words of the one-author lemmas separated; F₃ bwl 21 and the V22 bwl 24 SKIP pairs generated; SL(2)-blind words; a gap in Lemma NP (i) and its repair

**No disproof is claimed.** Everything below is about *exactness* of closure lines (every Dehn-reduced partner v of u with
|v| ≤ L lies in u's closure component). A certified pair proves that there is no partner outside u's component up to L. No
Dehn-reduced partner outside u's component was found: every candidate word met this round was separated from u (shown not
conjugate to u^{±1} in G_W); no candidate word of the lists below is left unseparated.

**What changed.** (1) Every candidate word on every open candidate list I know of from Rounds 48–55 is now separated from u, by
PSL(2, p) (p ≤ 151) or — for the 31 SL(2)-blind ones — by a permutation action of G_W of degree 6–11. This certifies R49's 175
V20b bwl 27 pairs, R50's 390 T₃-open pairs, the 11 V22 bwl 24 SKIP pairs, all 44 F₃ bwl 21 σ_max = 4 pairs (with R55) and 6 more E562 bwl 34 σ_max = 4 pairs, and it removes
the one-author lemmas 1L′ / S0 / NF / NF₄ from all 211 certificate records of Rounds 53–55. (2) R49's proof of Lemma NP (i) has a
gap (a length bound that fails on the 140-line pair); a descent argument proves the lemma at σ ≤ 3 with no length hypothesis, so
the T₃ verdicts of Rounds 49–55 stand, and it gives Theorem G^O′ (g_max < n − m). (3) The words PSL(2, p) does not separate are,
in every case decided, exactly SL(2)-blind on a 0-dimensional character variety — a property of G_W, not of the words.

## 0. Results

| # | result | label | § |
|---|---|---|---|
| 1 | R49's 455 V20b bwl 27 T₃ survivors: 453 separated by PSL(2, p) (p ≤ 107), the last 2 by an action of G_W of degree 11; **all 175 pairs (594 lines) that held them are certified exact at L = 27** (CERT-T3SEP56, no Lemma 1L′ / S0 / NF / ring verdict used) | computed; two checkers per line | 1.2 |
| 2 | R50's pipeline lists (V20b bwl 25 / 26 at λ₃ = 5, R49's V22 bwl 24 / E562 bwl 32 σ_max = 3 leftovers): all 3,236 T₃-kept words separated (3,232 by PSL(2, p), 4 by one action of degree 11); **390 pairs (1,011 lines) certified**, among them R50's 38 + 53 OPEN pairs (313 lines), its 25 Lemma-1L-conditional CERT-C pairs (31 lines) and its last open E562 / V22 pair | computed; two checkers | 1.3 |
| 3 | The 6,278 words closed by the one-author lemmas (1L′, S0, NF, NF₄) in Rounds 51–55: **all 6,278 separated** (6,255 PSL(2, p), p ≤ 151; 23 by actions of degree 8–11); **all 211 CERT-S4MAX records of Rounds 53–55 (1,277 lines) now need none of these lemmas** (supplement records) | computed; two checkers | 1.4 |
| 4 | `charsep`: PSL(2, p) separation by enumerating the absolutely irreducible F_p-characters (one representation per character, Lemma C); same separated sets and same first primes as R55's `slsep` on 3,495 words, 10–20× faster; separation built into the generator (`tgensep`) | proved (Lemma C) / computed | 1.1 |
| 5 | F₃ bwl 21 at σ_max = 4: the 4 pairs R55 did not reach, the 8 G^O pairs and the 6 pairs needing Theorem G^O′: **all 18 pairs (65 lines) certified; with R55 all 44 pairs / 92 lines** (750 words: 748 PSL(2, p), 2 by actions of degree 6, 8) | computed (rests on G, G=, G^O′) | 2.1 |
| 6 | V22 bwl 24, R55's 11 SKIP-BUDGET pairs: **all 11 pairs (11 lines) certified** (3,396 words: 3,394 PSL(2, p), 2 by actions of degree 9, 10) | computed | 2.2 |
| 7 | E562 bwl 32 SKIP pair, E562 bwl 34 at σ_max = 4: SKIP pair open (generator not finished in 12 min; its 86 words so far all SLSEP); E562 bwl 34: **6 more pairs (8 lines)**, 37 pairs not reached | computed | 2.3 |
| 8 | Words PSL(2, p) does not separate: none of 283 is the reversal of u^{±1} or trace-equivalent to u in F₂; all 35 tested (14 relators; every word met on a candidate list that PSL(2, p) did not separate) are **exactly SL(2)-blind on a 0-dimensional X^irr(G_W)** (Singular); all 31 met on candidate lists are separated by actions of degree 6–11; the family W_k = x^k y X^{k−1} Y X y² X Y keeps the same two blind words for k = 3, …, 12 | computed (Singular, GAP) | 3 |
| 9 | **A gap in R49's proof of Lemma NP (i)** (the flat neighbour's two pieces are not adjacent: n − 2m, not n − P₂; n − 2m ≤ g_max on the 140-line pair); **Lemma NP (i′)**: no region with two v-runs at σ ≤ 3, by a descent, with no length hypothesis; Theorem G, G= and all T₃ verdicts stand | proved (one author); arithmetic in Lean | 4.2 |
| 10 | **Theorem G^O′**: 1 ≤ σ ≤ 3 and g_max < n − m suffice for the T_σ tiling with O tiles (R55's G^O needed g_max < n − P₂) | proved (one author); Lean arithmetic | 4.3 |
| 11 | Second reading of R55's Theorem G= and Proposition G^{U,O}: correct | proved (second reader) | 4.1, 4.4 |
| 12 | Lean: `Round56/ExactDescent.lean` (descent and cell arithmetic of §4) and four permutation certificates (seven words: R49's last two, R50's last four, the F₃ word) checked by `decide` | Lean (no sorry, no native_decide; standard axioms) | 5 |

## 1. Separation on every open candidate list (Question 1)

### 1.1 Tools

*Lemma SL* (R55, proved): if ρ: G_W → PSL(2, p) and tr ρ(v) ≠ ±tr ρ(u) for SL(2, p)-lifts, v is conjugate to neither u nor u⁻¹ in
G_W. A **SLSEP** line `SLSEP W u v p A B tru trv` gives A, B ∈ SL(2, p) with W(A, B) = ±I; it is checked by
`round55_exact_slcheck.py` and by Round 53's independent `round53_en_pslcheck.py` (transposed right-to-left evaluation). A **SEP**
line (`round48_exact_permsep.cpp` format) gives an action of G_W on k points (X, Y permutations with W(X, Y) = 1) in which u and v
have different cycle types; it is checked by `round48_exact_sepcheck.py`.

**Lemma C (one representation per character; proved).** Let p be an odd prime and (a, b, c) ∈ F_p³ with
κ = a² + b² + c² − abc − 4 ≠ 0. Then there is a pair (A, B) ∈ SL(2, p)² with (tr A, tr B, tr AB) = (a, b, c), it is absolutely
irreducible, and any two such pairs are conjugate by GL(2, p); every absolutely irreducible pair arises so. *Proof.* κ = tr[A, B] − 2
is the classical Fricke polynomial: κ ≠ 0 iff ⟨A, B⟩ is absolutely irreducible. Over F̄_p an absolutely irreducible pair is determined
up to conjugacy by its character (Fricke / Procesi; the trace form on the 4-dimensional algebra F̄_p⟨A, B⟩ = M₂ is non-degenerate).
Existence over F_p: A = [[0, −1], [1, a]] and B = [[b − d, c − ad + e], [e, d]] with (d, e) a point of the conic
e² + (c − ad)e − (b − d)d + 1 = 0 (det B = 1, tr B = b, tr AB = c); a conic over F_p has F_p-points. Uniqueness over F_p: the
conjugating matrices form a torsor under the centraliser G_m, which is connected, so the torsor has an F_p-point (Lang). ∎
Traces of all words are invariant under GL(2, p)-conjugation, and reducible pairs have word traces λ^α μ^β + λ^{−α} μ^{−β} that depend
only on the image of the word in H₁(G_W), so they never separate words with the same H₁-image up to sign. Hence **for each p it
suffices to test one pair per absolutely irreducible character with W(A, B) = ±I** — `round56_exact_charsep.cpp` enumerates the
p³ triples (a, b, c), builds the pair above and tests W(A, B) = ±I. Lemma C is used only for negative statements ("no representation
at p separates"); every positive verdict is a certificate checked line by line. Comparison with R55's `slsep` (which enumerates
A in a normal form and all B): same separated set and same first prime on 40 test words (0.5 s against 8.5 s), on R49's 455 at
p ≤ 31 (404 / 404, first prime equal for all 404) and on a random sample of 3,000 of R55's SLSEP lines at p ≤ 61 (3,000
separated, the first prime equal in all 3,000). *computed*.

**Separation inside the generator.** `round56_exact_tgensep.cpp` is R55's `round55_exact_tgen.cpp` (T₃ generator, Theorem G / G=,
O tiles, U3SITE tiles) with a lazy per-prime enumeration of R55's representations: every new canonical word is separated at once
and printed as an SLSEP line (or `SLUNSEP … homs N` after p ≤ SEPPMAX = 61); the TILE line gets `sep N unsep N reps N`. Control: on
the V22 pair (W = xxxxxxxxyXXXXyXyyxYXY, u = xyxyxyxyxY, L = 28) the same 9,994 nodes, 3,140,444 line nodes and the same 6 words as
R55's tgen, all 6 SLSEP. New flag `GOM=1`: applicability of Theorem G^O′ (§4.3).

**Permutation actions.** `round56_exact_lowidx.g` (GAP): for each relator one iterator over the subgroups of index ≤ MAXIDX of
G_W (`LowIndexSubgroupsFpGroupIterator`), the coset action, and a SEP line for every word whose cycle type differs from u's. Known
actions are reused on new words of the same relator (`round56_exact_gapreuse.py`).

### 1.2 R49's 455 V20b bwl 27 candidates (L = 27, λ₃ ∈ {3, 6})

The 455 words that R49's T₃ kept (KEEP lines of `results/round49_exact_s3_lam36_filter.txt.gz`; R49 found no S_k, k ≤ 8,
separation for them): R55's `slsep` at p ≤ 31 separates 404 (37 s), p ≤ 61 another 41; `charsep` at 67 ≤ p ≤ 113 another 8 (p = 71,
73 (six), 107); the last two (W = xxxxxyyxxyXXXYYXyyy, u = xyxyxyxyxyyy, v = XXXYYXyXXYxyyxxxYxxxyyxxyXy and
XXXYYXyXYxyyxxxYxxyyxxyXy) are SL(2)-blind (§3) and separated by actions of G_W of degree 11 (cycle types of u: 1,1,1,8 and
1,1,1,4,4; of v: 2,9 and 1,5,5; also checked in Lean, §5). Per pair (`round56_exact_cert.py r49`): a pair of R48's CERT3 list with
DR₂ ≤ L EXACT1 for σ ≤ 2, weak C3 complete (CAND3, no SKIP-BUDGET) and every R49 KEEP word separated is **CERT-T3SEP**:

**all 175 pairs (594 lines) with KEEP words** (453 SLSEP + 2 SEP lines) — *computed*; rests on R48's Theorem S′ / weak C3, R49's
Theorem G and T₃ (Lemma NP as repaired in §4.2) and Lemma SL. No ring, bead, Lemma 1L′ or NF verdict is used. Certificate:
`certificates/round56_exact_r49.txt.gz`.

### 1.3 R50's pipeline lists

`results/round50_exact_b25lam5.txt.gz`, `…b26lam5.txt.gz` and `results/round50_exact_others.txt` list every T₃-kept word of the
T₃-open pairs (RING-* lines). All 3,236 are separated: `charsep` p ≤ 61 separates 3,218, 67 ≤ p ≤ 151 another 14 (`r50/unsep18`),
and the 4 words of W = xxxxxxxyXXXYYXXYxYY, u = xYxYxYxYxYYY (exactly SL(2)-blind, §3) are separated by one action of degree 11.
A T₃-open pair whose kept words are all separated is certified (`round56_exact_cert.py r50`; R50's PAIR verdict not U3SITE):

| file (L) | T₃-open pairs (lines) | certified now | of which R50 OPEN | of which R50 CERT-C (Lemma 1L) |
|---|---|---|---|---|
| V20b bwl 25, λ₃ = 5 (26) | 143 (236) | **143 (236)** | 38 (60) | 6 (6) |
| V20b bwl 26, λ₃ = 5 (26) | 167 (639) | **167 (639)** | 53 (253) | 6 (10) |
| V22 bwl 24 σ_max = 3 (28) | 46 (47) | **46 (47)** | 0 | 7 (7) |
| E562 bwl 32 σ_max = 3 (32) | 34 (89) | **34 (89)** | 1 (1) | 6 (8) |

So V20b bwl 25 at λ₃ = 5 is exact at 26 on all pairs except its 21 U3SITE pairs (360 of 381 pairs, 716 of 740 lines); V20b bwl 26 on
403 of 424 pairs (2,090 of 2,115 lines; again only the 21 U3SITE pairs open); V22 bwl 24 σ_max = 3 on all 1,169 pairs and E562 bwl
32 σ_max = 3 on all 557 (R50's counts plus these). *computed*; rests on R48's Theorem S′ / weak C3, R49's Theorem G and T₃, Lemma SL
(R50's ring check, Lemma R and Lemma 1L are no longer used for these pairs). Certificate: `certificates/round56_exact_r50.txt.gz`.

### 1.4 The words of the one-author lemmas (Rounds 51–55)

Rounds 51–55 closed many T₃- or T₄-kept words with programs whose correctness rests on lemmas proved by one author only: Lemma 1L′
(OL-DEAD), Lemma S0 / NF (NF-DEAD), NF₄ (NF4-DEAD). Collected from the earlier tracks' results and certificates (exact51–exact55):
**6,272 distinct triples (W, u, v) on 1,089 relators** (2,397 OL-DEAD, 3,680 NF-DEAD, 195 NF4-DEAD), plus 6 NF-DEAD words of R55's
certificate that were SLUNSEP at p ≤ 61 in R55 — 6,278 words. Separation (`charsep`): p ≤ 61 separates 6,220 (74 s); 67 ≤ p ≤ 151
another 35 (29 of the list and all 6 extra ones; p = 67, 73, …); two more by the degree-11 action of §1.2 (same relator
W = xxxxxyyxxyXXXYYXyyy, the same two words); the last 21 (7 relators: W = xxxxxxyXXXXXYXyyXY 2, xxxxxyXYYXXXXyxxxYY 1, xxxyxYxyXYYYXy 14, xxxyxxYXXXYXyxYYY 1,
xxxyyXYxyXyXYxYXyy 1, xxxyyXyxYXyXYxYXyy 1, xxyxYxYXYxYxyxyXYY 1) by `round56_exact_lowidx.g` with MAXIDX 10:
actions of degree 8, 9 or 10, a few seconds per relator. **All 6,278 words are separated** (6,255 SLSEP, 23 SEP).

Per record (`round56_exact_cert.py upg` over `certificates/round5{3,4,5}_exact_s4max.txt.gz`; a record is LEMMA-FREE when every
NF-DEAD / NF4-DEAD / OL-DEAD line of it has an SLSEP or SEP line): **all 211 records (1,277 lines) of R53 (111), R54 (30) and R55 (70) are LEMMA-FREE** (145 of them used these lemmas, with 4,842 lemma lines: 4,835 replaced by SLSEP, 7 by SEP lines). The 145
supplement records (`## UPG56` + the original header + one SLSEP / SEP line per replaced lemma line) are in
`certificates/round56_exact_upgrade.txt.gz`; with them these pairs rest only on the tiling theorems (G, G=, T₃, T₄ of R53), DR₂ and
Lemma SL. The Lemma-1L′ words of Rounds 51–52 (OL-DEAD, results files, no certificate records) are separated word by word as above;
their per-pair bookkeeping was not redone. *computed*.

### 1.5 Checks

* Every distinct SLSEP line of the round (12,810 lines: R49, R50, the lemma words, all generator runs) passes
  `round55_exact_slcheck.py` **and** Round 53's independent `round53_en_pslcheck.py` (12,810 verified, 0 failed); every SLSEP line in
  the four certificate files (12,978 lines, with repetitions across records) passes both.
* Every SEP line (31 distinct; 17 in the certificate files) passes `round48_exact_sepcheck.py`; four of the actions (seven
  words) are also checked in Lean (§5).
* `charsep` against R55's `slsep` (§1.1): 40 test words, R49's 455 at p ≤ 31, 3,000 random R55 SLSEP lines — identical verdicts and
  first primes. `tgensep` against R55's `tgen` on the V22 control pair: identical nodes, line nodes and words.
* Other open lists checked against this round's separations: R51's OL-OPEN (19 + 41) and BEAD-OPEN (28) words, R52's no-fold SURV
  words (44) and R49's S_k-UNSEP words (147 V22 bwl 24 + 49 E562 bwl 32) are all separated; the 33 NF-TIMEOUT words of R53 / R54 were
  already separated in R55. No other open candidate list of Rounds 48–54 is known to me.

## 2. Generation where lists were missing (Question 2)

All runs: `round56_exact_tgensep` (R55's T₃ generator with separation inside), σ = 3, `GEQ=1` (Theorem G= at 2 g_max = n), one job at
a time; per pair the σ ≤ 2 part (DR₂ EXACT1) and the σ = 4 part (R53's T₄: S4-NONE, or every T₄-kept word separated — preferred — or
NF4-DEAD) come from R55's tallies (`exact55/t4/tally_*.txt`, `cand4r_*.out`); verdicts and records by `round56_exact_cert.py s4`
(CERT-S4MAX-TGEN56; a σ = 3 word is closed by SLSEP, then SEP, then NF-DEAD — no NF-DEAD was needed this round).

### 2.1 F₃ bwl 21 at σ_max = 4 (L = 26; R55: 44 pairs / 92 lines with DR₂ EXACT1 and σ = 4 closed, 26 / 27 certified)

* The 4 pairs R55 did not reach (2 g_max ≤ n; Theorem G / G=): 30 + 6 + 0 + 21 T₃-tileable words, all SLSEP: **4 pairs / 4 lines**.
* The 8 pairs with n/2 < g_max < n − P₂ (Theorem G^O, now G^O′ of §4.3; `OTILE=1`): 13, 235, 6, 8, 24, 6, 1, 246 words; all SLSEP except
  one (W = xxxxyXXXYXyyXY, u = xyxYYYY, v = XXYXyxYYxyyxYYxyXyxYYxy: SL(2)-blind, §3; separated by an action of degree 6, Lean
  certificate (c) of §5); the one T₄-kept σ = 4 word of these pairs (NF4-DEAD in R55) is SLSEP: **8 pairs / 32 lines**.
* The 6 pairs with n − P₂ ≤ g_max = 8 < n − m (Theorem G^O′ only; `GOM=1`; all six have odd n = 13 or 15, so there are no O tiles
  and only Lemma NP (i′) and (iii) at g_max < n − m are used): 1, 0, 36, 16, 30, 71 words (5–67 s per pair), all SLSEP except one
  (W = xxxyxxxYxyxYY, u = x¹¹Yx⁴Y, v = XXXYYxyxYYYYxxxyyyXYXyyxy: not separated by PSL(2, p), p ≤ 151; separated by an action of
  degree 8); two of the pairs have one T₄-kept σ = 4 word each, both SLSEP: **6 pairs / 29 lines** (among them the 15- and 8-line pairs).

So, with R55's 26 pairs / 27 lines, **all 44 pairs / 92 lines of F₃ bwl 21 at σ_max = 4 (DR₂ EXACT1, σ = 4 closed) are
certified exact at L = 26** (750 T₃-tileable words this round: 748 SLSEP, 2 SEP). *computed*; rests on Theorems G, G= (R49, R55)
and G^O′ with Lemma NP (i′) (§4, one author), R53's T₄, DR₂ and Lemma SL.

### 2.2 V22 bwl 24: R55's 11 SKIP-BUDGET pairs (L = 28)

`GEQ=1 tgensep q/skip_v22_rest11.txt 28 3` (one 50-minute run, 61–449 s per pair): all 11 pairs complete, **3,396 T₃-tileable words**
(244, 222, 15, 6, 42, 102, 2,605, 40, 40, 40, 40), 3,394 SLSEP at p ≤ 61 inside the generator; the 2 others are the k = 7 words of
the family of §3.4 (W = xxxxxxxyXXXXXXYXyyXY, u = xyxYYYY), separated by actions of degree 9 and 10. σ = 4: 9 pairs S4-NONE, 2 with
T₄-kept words, all SLSEP. **11 pairs / 11 lines CERT-S4MAX** (Theorem G; Theorem G= for the 3 pairs with |W| = 20 = 2 g_max).
So the SKIP-BUDGET pairs of V22 bwl 24 that R55 left are all closed. *computed*.

### 2.3 E562 bwl 32 (the SKIP pair) and E562 bwl 34 at σ_max = 4

* **E562 bwl 32, R55's SKIP-BUDGET pair** (W = xxxxyxxyyXXYxyxyxxYYXXYXXXyXyxYY, u = xyyyxYY, L = 32; σ = 4: three T₄-kept words, all
  SLSEP): the generator did not finish in 12 minutes (86 T₃-tileable words found, all SLSEP); **open**.
* **E562 bwl 34 at σ_max = 4** (L = 34; R55: 46 pairs / 196 lines with DR₂ EXACT1 and σ = 4 closed, 3 / 151 certified, 43 pairs /
  45 lines not reached). σ = 4 for the 43: 30 S4-NONE, 13 with 1–20 T₄-kept words, all SLSEP (none needs NF₄). σ = 3: three
  generator runs (10, 22 and 15 minutes; the last two with the pairs ordered by g_max): 6 pairs complete (290 T₃-tileable words, all SLSEP; 208–566 s per pair) — **6 pairs / 8 lines CERT-S4MAX**; with R55, 9 of the
  46 pairs (159 of 196 lines) of E562 bwl 34 at σ_max = 4 are certified, 37 pairs (37 lines) remain (not reached). *computed*.

### 2.4 Not done

The 7 NO-DR2 and 6 U3SITE σ_max = 4 pairs of V20b bwl 27, the NO-DR2 pairs of V20b bwl 25 / 26, the U3SITE pairs of V20b bwl 25 / 26
at λ₃ = 5 (21 + 21) and the V20b bwl 27 λ₃ = 6 SKIP-BUDGET pair (W = xxxyxYXXYYXXYYXXyyyxxyyxxyy, n = 27, m = 10, P₃ = 20) need DR₂ runs
or σ = 0 anchors for Proposition G^{U,O} (route (i) of R55), which were not implemented this round; the time went to the separation
sweep of §1 (which, unlike the anchors, closes pairs immediately).

## 3. Words PSL(2, p) does not separate (Question 3)

Test set: R55's 272 words that PSL(2, p), p ≤ 61, did not separate (R55 closed them by S_k actions or NF), R49's 10 words that
p ≤ 61 did not separate, and the F₃ word of §2.1 — 283 triples (W, u, v); later the hard words of §1.2–§2 (`gap/hw/all.txt`).

**3.1 No identity in F₂ (computed).** `round56_exact_q3.py`: REV if canon(v) = canon of the reversal of u or u⁻¹ (the Fricke
obstruction tr w = tr w^R, R55), F2EQ if tr v = ±tr u at 12 random points of SL(2, F_q)², q = 2⁶¹ − 1, else DIFF.
**REV 0, F2EQ 0, DIFF 283.** So none of these words is invisible to SL(2) for a reason in the free group: the blindness is a
property of G_W.

**3.2 Exact blindness on the character variety (computed, Singular).** Every absolutely irreducible ρ: G_W → SL(2, C) with
ρ(x), ρ(y) ≠ ±I is conjugate to A = [[s, 1], [0, 1/s]], B = [[t, 0], [r, 1/t]], r ≠ 0 (an eigenvector of A and one of B form a basis;
r = 0 or A₁₂ = 0 would give a common eigenvector). `round56_exact_charvar.py` writes a Singular script: for ε = ±1 the ideal of
W(A, B) = εI (with s·s′ = t·t′ = 1) saturated by r, its dimension, and the Rabinowitsch test whether (tr u)² − (tr v)² vanishes on its
zero set. **BLIND** = vanishes on every irreducible representation over C (no SL(2, C) representation separates; reducing a certificate
f^N ∈ I modulo p, for all but finitely many p no irreducible representation into SL(2, F̄_p) separates either); **SEPARABLE** = some point where it does not vanish (then infinitely many p separate). Results:

| W (u; words) | X^irr(G_W) | verdict |
|---|---|---|
| xxxxxyyxxyXXXYYXyyy (xyxyxyxyxyyy; R49's last 2) | 0-dimensional (both ε) | BLIND (2 / 2) |
| xxxxyXXXYXyyXY (xyxYYYY; F₃) | 0-dimensional | BLIND (1 / 1) |
| xxxxxxxyXXXYYXXYxYY (xYxYxYxYxYYY; R50's last 4) | 0-dimensional | BLIND (4 / 4) |
| xxxyxYxyXYYYXy (xxxxxxYxY; lemma words) | 0-dimensional | BLIND (14 / 14) |
| xxxyxxYXXXYXyxYYY, xxxyyXYxyXyXYxYXyy, xxxyyXyxYXyXYxYXyy, xxyxYxYXYxYxyxyXYY, xxxxxyXYYXXXXyxxxYY (lemma words) | 0-dimensional (each) | BLIND (1 / 1 each) |
| W_k, k = 3, 5, 6, 7 (xyxYYYY; v₁, v₂ of §3.4) | 0-dimensional (each) | BLIND (2 / 2 each) |
| xxxyxxxYxyxYY (x¹¹Yx⁴Y; the F₃ word of §2.1 under G^O′) | 0-dimensional | BLIND (1 / 1) |

14 relators, 35 words, both signs ε: **every word that PSL(2, p) did not separate is exactly SL(2)-blind, and every X^irr(G_W) is
0-dimensional and non-empty** (Singular 4.3, ≤ 2 s per relator; `results/round56_exact_q3.txt`).

So the words that PSL(2, p) does not separate are (in every case decided) exactly SL(2)-blind, and G_W has only finitely many
irreducible SL(2)-characters. Their images are small: for W = xxxxxyyxxyXXXYYXyyy the irreducible F_p-representations
(p ≤ 41) have image A₅ (p = 5, 11, 19, 29, 31, 41) or D₁₁ (p = 23) — finite-image representations, so the traces only see A₅;
for W = xxxxyXXXYXyyXY the images are PSL(2, 13) and PSL(2, 29); for R55's 232-word relator W = xxxyXXyyXyyXXYXYXyXYxxYYxYY
p = 13 is the only prime ≤ 31 with an irreducible representation (`round56_exact_images.py`). *computed*. A uniform statement
("some PSL(2, p) separates every non-conjugate v of length ≤ L") therefore fails for these relators at every prime tested (p ≤ 61 up to
p ≤ 151, depending on the word) and, by blindness over C, at all but finitely many p; and no argument on the character curve can replace the per-word search there:
X^irr is a finite set of points, not a curve.

**3.3 Separation by permutation actions (computed; SEP lines checked by `round48_exact_sepcheck.py`, seven words also in Lean).**
R49's 2 words: degree 11; R50's 4 words: one action of degree 11; the two F₃ words of §2.1: degree 6 and 8. The 21 remaining words of §1.4 (7 relators) and the 2 k = 7 words of §2.2: one
iterator per relator, MAXIDX 10, 2–5 s each — **all 23 separated** (degrees 8, 9, 10; `sepcheck` 23 OK). Every candidate-list word that PSL(2, p)
did not separate this round was separated by a permutation action of degree ≤ 11 (beyond the lists, see §3.4).

**3.4 A family.** The relators W_k = x^k y x^{−(k−1)} y^{−1} x^{−1} y² x^{−1} y^{−1} with u = xyxy^{−4} carry the *same* PSL(2, p)-blind
words v₁ = XXYXyxYYxyyxYYxyXyxYYxy, v₂ = XXyxYYxyXyxYYxyyxYYxyXY for k = 4 (v₁; F₃ bwl 21), k = 6 (both; R54 / R55 NF-DEAD, among the
last words of §1.4) and k = 7 (both; the V22 bwl 24 SKIP pair of §2.2). In H₁(G_k) = Z (x ≡ y) u maps to −1 and v₁, v₂ to +1, as they must
for v ~ u⁻¹, so abelian invariants cannot separate them. For k = 4, v₁ is BLIND and separated
by a degree-6 action. For k = 6 both words are separated by actions of degree 8 and 9, for k = 7 by degree 9 and 10 (index ≤ 7 has only 7 subgroups for
k = 6 and does not separate). Beyond the candidate lists, for **k = 3, …, 12 both v₁ and v₂ are unseparated by PSL(2, p), p ≤ 61**
(8–248 irreducible F_p-characters with W_k(A, B) = ±I in total), and actions of G_k of index ≤ 10 separate 19 of the 20 words
(degrees 6–10; k = 11, v₁ not at index ≤ 10; `fam/wk.out` in `results/round56_exact_q3.txt`). The degree-6 actions separate
v₂ for k ≡ 3 and v₁ for k ≡ 4 (mod 6) (x has order 6 there). So the PSL(2)-blindness of (u, v₁, v₂) is uniform in k while no
single finite action separates all k: a family where Lemma SL provably cannot be the tool (if the blindness is exact for all k)
and where a genuine partner, if any, would be expected. *computed* (k ≤ 12); *conjectured*: exact SL(2)-blindness for all k ≥ 3.

**3.5 Partners outside u's component.** None found: every word above is separated from u, so none is a partner at all.

## 4. Second reading of Theorem G=, Theorem G^O and Proposition G^{U,O}; a gap in Lemma NP (i) and its repair (proofs first)

I read R55 §1.2, §1.3 and §5.2 against R49 §1.1–1.4 (Theorem G, Lemma NP), R46 §1 (Lemma 0) and R53 §1.1 / R54 §1.1 (Lemma T),
without using any program. Conventions as in R49 §1.1: κ(D) = 6 − i(D) − 2e(D), κ(x) = 6 − 2d(x), boundary runs counted as single
edges, Σκ = 6χ (I re-derived this normalisation: with every boundary run one edge between vertices of degree ≥ 3,
Σ_D(6 − i − 2e) + Σ_x(6 − 2d) = 6F − 2E_int − 2E_bd + 6V − 4E = 6χ).

### 4.1 Theorem G= (R55 §1.2): correct

Every step holds as written: a one-region bead B₀ forces |α| = |β| = n/2 (both boundary words Dehn-reduced); at 2 g_max = n the
non-shell length g satisfies |β| ≤ g ≤ g_max = |β|, so every other letter of v lies on a shell arc (and there are no copy-segment
letters); a bead B holding a shell has both corners wild (a bead-degree-2 corner would put a u-letter and a shell-arc letter on one
region); then no region of B has a run through a corner, every non-shell region of B has κ ≤ 0 (interior i ≥ 7; one v-run i ≥ 4;
one u-run i ≥ 4 by strong reducedness; e ≥ 2 runs i ≥ e), all vertices have κ ≤ 0, and 6 = Σ_B κ ≤ #shells(B) contradicts σ ≤ 3.
Lemma NP (iii) at equality: n − m > n/2 ≥ g_max (m ≤ P₂ < n/2). **Verdict: correct** — but it inherits Lemma NP (i) from R49,
whose proof has the gap of §4.2.

### 4.2 A gap in Round 49's proof of Lemma NP (i), and a proof without length hypothesis (proved; arithmetic in Lean)

R49's Lemma NP (i) ("no region has two v-edges") ends: the region Y across the pocket edge π is flat with e = 2, i = 2, "its
relator is two v-arcs and two pieces, so it has ≥ n − P₂ > n/2 > g_max non-shell letters". The boundary of Y is
π · run₁ · e′ · run₂ (runs and interior edges alternate), so its two pieces π and e′ are **not adjacent** in the relator; what
follows is only |run₁| + |run₂| ≥ n − 2m (R49's own `pocket_region_cost` uses n − 2m; Lean `flat_neighbour_bound`). And n − 2m ≤
g_max does occur: for V20b bwl 27's 140-line pair (W = xxxxxxyxYYxyXXXXXy: n = 18, m = 5, P₂ = 7) n − 2m = 8 while g_max = 9 at
|v| = 27 and 8 at |v| = 26 (Lean `p140_np_needs_descent`); R55's Theorem G= and Theorem G^O and R54's (U2) cite the same bound.
So as written the length argument does not prove NP (i). The statement is nevertheless true, with no condition on g_max:

**Lemma NP (i′).** Let σ(M) ≤ 3 (and τ = 0, or τ ≤ 1 u-shells on a U3SITE pair). Then no region of M has two v-runs, and no
bead region holding both corners runs v–u–v.

*Proof.* Let D have two v-runs and let Z be the pocket cut off by the path π (k interior edges, ends a, b ∈ v) on the side away
from u. By Lemma T, cl(Z) misses u, so Z contains no u-shell and no bead corner. R49's pocket identity Σ_Z κ_M = 2 + k (re-derived:
the π-edges are boundary in Z, the ends a, b lose one edge each, the inner vertices of π keep their degree because D fills the
outer angles) and the cell bounds (interior regions i ≥ 7; one v-run: i ≤ 2 is a 2-site of the Dehn-reduced v, i = 3 a shell;
e ≥ 2 runs: i ≥ e; vertices of degree ≥ 3) give k = 1, exactly three shells in Z and every other cell of Z flat (Lean
`pocket_k_one`). So a, b have degree 3 and, at each of them, the edge after π is the first (last) edge of γ = Z ∩ v; the region Y
across π has a v-run starting at a and one ending at b.
* If these are the same run, then ∂Y = π ∪ γ and Z = {Y}; Y has i = e = 1, κ = 3 (Lean `one_run_one_edge`): neither flat nor a
  shell — contradiction (it is also a 1-site of v).
* Otherwise Y has two runs, is not a shell, hence flat: e = 2, i = 2 (Lean `flat_two_runs`), ∂Y = π · run₁ · e′ · run₂ with e′ ≠ π
  (else Y = D, but D lies outside Z). The edge e′ cuts off Z′ = Z ∖ Y, a disc bounded by e′ and the part of γ between the ends
  a′, b′ of e′; at a′ and b′ (degree 3) the only edge outside Z′ is a v-edge of Y. So Z′ is again a pocket cut off by one edge,
  with Σ_{Z′} κ_M = 3, the three shells, and every other cell flat; the region across e′ is again not a shell.

Each step removes one region, so the pockets Z ⊋ Z′ ⊋ … cannot continue for ever (Lean `no_infinite_descent`), but each step
leads to the next or to the contradiction of the first case. Contradiction. A bead region holding both corners with arc v–u–v cuts
off such a pocket with its interior edge (R49 (ii)); the same descent applies. ∎

So Lemma NP (i), (ii) hold at σ ≤ 3 **without any length hypothesis**; R49's Theorem G, R55's Theorem G= and every T₃ verdict of
Rounds 49–55 stand (the tile list and the costs are unchanged; only the proof of (i) changes). *proved* (this round, one author:
me); arithmetic in Lean (`Round56.ExactDescent`).

### 4.3 Theorem G^O (R55 §1.3) and the sharper Theorem G^O′ (proved)

R55's proof of Theorem G^O needs Lemma NP (i) and (iii) under g_max < n − P₂; its (i) step has the gap of §4.2; its (iii) step is
right (the corner region of a disc hanging off v has e = 2, i = 1; its two v-arcs meet at the attaching vertex, so they are
adjacent in its relator and carry ≥ n − m non-shell letters). With Lemma NP (i′):

**Theorem G^O′.** Let 1 ≤ σ ≤ 3 and g_max < n − m. Then every reduced annular diagram with σ shells gives a T_σ-tiling of v with
R49's tiles and O tiles (one-region beads: a v-arc r[0, n/2), n even, whose complement r[n/2, n) is a cyclic subword of u^{±1};
doubled cost 0; between two corners). *Proof.* R49's proof of Theorem G with (a) one-region beads listed as O tiles, (i), (ii) by
Lemma NP (i′), (iii) by g_max < n − m (Lean `go_prime`); costs, budget and lengths do not involve g_max. ∎ Since m < P₂, G^O′
covers strictly more than G^O. For odd n there are no O tiles at all. *proved (one author)*; `GOM=1` in `round56_exact_tgensep.cpp`
(applicability g_max < n − m, with `OTILE=1`). It makes all 14 F₃ bwl 21 pairs that R55 left with g_max > n/2 computable: the 8 with
g_max < n − P₂ (G^O) and the 6 with n − P₂ ≤ g_max = 8 < n − m (Lean `f3_six`).

### 4.4 Proposition G^{U,O} (R55 §5.2): correct

At σ ≤ 2 every pocket step only needs "≥ 3 v-shells > σ", with no length bound, so the gap of §4.2 does not arise: (a) regions with
≥ 2 v-runs and bead regions running v–u–v cut off a v-side pocket without u-shells (Lemma T) holding ≥ 3 v-shells; discs hanging
off v hold ≥ 3 v-shells (R46 Lemma 0), off u the count 6 ≤ 2 + 1 + τ fails (U4); regions with two u-runs are excluded by the u-side
form of Lemma T (U3) with τ ≤ 1 < 3; (b) one-region beads have κ = 2 with two corners of κ = 2 and are O tiles; (c) the u-shells add
τ to the defect available (U1), so the doubled budget is 2σ + 2τ; (d) no length bound is used. The relaxed 3-site conditions of
R54's T₃^U are needed exactly at the 3-site occurrences of u (the column / corner conditions use strong reducedness of u only there).
**Verdict: correct, no gap.** σ = 0 (τ = 1) needs anchors at non-shell tiles, still not implemented (§2.4).

So after this round Theorem G= and Proposition G^{U,O} have a second reader, Theorem G^O is superseded by G^O′, and Lemma NP (i)
has a proof that does not depend on g_max.

## 5. Lean

`lean/ACResearch/Round56/ExactDescent.lean` (`export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean
ACResearch/Round56/ExactDescent.lean`, ≈ 12 s; no `sorry`, no `native_decide`; 24 `#print axioms` lines, every theorem uses only
`propext`, `Classical.choice`, `Quot.sound` or a subset):
* namespace `ACResearch.Round56.ExactDescent` — the cell arithmetic of §4.2–4.3: `pocket_k_one` (2 + k = s + r, k ≥ 1, s ≤ 3, r ≤ 0
  ⇒ k = 1, s = 3, r = 0), `flat_two_runs` (κ = 0, e ≥ 2, i ≥ e ⇒ e = i = 2), `one_run_one_edge` (κ = 3), `shell_and_flat` (κ = 1
  and 0), `no_infinite_descent` (no strictly decreasing ℕ-sequence), `flat_neighbour_bound` (b₁ + s + b₂ + s′ = n with s, s′ ≤ m ⇒
  n ≤ b₁ + b₂ + 2m), `p140_np_needs_descent` (n − 2m ≤ g_max at |v| = 27 and 26 on the 140-line pair, while g_max < n − P₂),
  `go_prime` (g_max < n − m and a corner region needing ≥ n − m non-shell letters ⇒ False), `f3_six` (the (n, m, P₂) shapes of the six
  F₃ pairs: n − P₂ ≤ 8 < n − m);
* namespace `ACResearch.Round56.ExactPerm` — four permutation certificates as `Fin k` vectors (X, X⁻¹, Y, Y⁻¹; a word acts letter by
  letter, a right action), each with `inv_*` (the inverse vectors are inverse), `relW_*` (W fixes every point, so this is an action of
  G_W) and `fix_*` (numbers of fixed points), all by `decide`: (a), (b) W = xxxxxyyxxyXXXYYXyyy, k = 11, R49's last two words (u fixes
  3 points, the v's 0 and 1); (c) W = xxxxyXXXYXyyXY, u = xyxYYYY, v = XXYXyxYYxyyxYYxyXyxYYxy, k = 6 (0 against 1); (d)
  W = xxxxxxxyXXXYYXXYxYY, u = xYxYxYxYxYYY, k = 11, R50's four last words (u fixes 1 point, v₁, v₂, v₃ fix 2, 0, 0; for v₄ the
  fourth powers: u⁴ fixes 5, v₄⁴ fixes 1).
Conjugate permutations (and a permutation and its inverse) have the same number of fixed points, also for powers, so these are Lean
proofs that the seven v's are conjugate to neither u nor u⁻¹ in G_W — Lean-checked closure of R49's two hardest words, of R50's last
open pair and of the F₃ word.

## 6. Files and reproduction

Written this round (all under the track's patterns; the coordinator commits):
- `research/round-56-exact.md` — this report.
- `experiments/round56_exact_charsep.cpp` — PSL(2, p) separation by enumeration of absolutely irreducible characters (Lemma C);
  `charsep [-s] PMAX FILE [PMIN]`, input lines `W u v`, output SLSEP / SLUNSEP lines in R55's `slsep` format.
- `experiments/round56_exact_tgensep.cpp` — R55's T₃ generator with separation inside (SLSEP / SLUNSEP lines, `sep / unsep / reps`
  on the TILE line; env `SEPPMAX`, default 61, 0 = off) and the flag `GOM=1` (Theorem G^O′).
- `experiments/round56_exact_lowidx.g` — GAP: actions on the cosets of the subgroups of index ≤ MAXIDX, one iterator per relator,
  SEP lines; `experiments/round56_exact_gapreuse.py` — known actions on further words of the same relator.
- `experiments/round56_exact_cert.py` — per-pair verdicts and certificate records: modes `r49` (R48 CERT3 + R49 KEEP words),
  `r50` (R50 pipeline files), `upg` (lemma-free supplements for R53–R55 records), `s4` (CERT-S4MAX with the generator).
- `experiments/round56_exact_q3.py` (REV / F2EQ / DIFF), `round56_exact_charvar.py` (Singular script: exact SL(2)-blindness on
  X^irr(G_W)), `round56_exact_images.py` (images of the irreducible F_p-representations), `round56_exact_pieces.py` (piece data,
  applicability of G / G= / G^O / G^O′).
- `experiments/round56_exact_runs.sh` — reproduction (`inputs build sep gen gap q3 cert check results lean`).
- `results/round56_exact_inputs.txt.gz` — the input lists (R49's 455, R50's RING words, the 6,278 words of the one-author lemmas,
  the pair lists of §2, the Q3 words, the hard words).
- `results/round56_exact_sep.txt.gz` — every SLSEP / SLUNSEP / SEP / UNSEP line of the round, with the outputs of both SLSEP
  checkers and of `sepcheck`, and the `charsep` / `slsep` comparisons.
- `results/round56_exact_verdicts.txt.gz` — per-pair verdicts (R49C, R50C, UPG, S4C lines) and the TILE lines of all generator runs.
- `results/round56_exact_q3.txt` — Q3: classification, Singular outputs, images, GAP results.
- `certificates/round56_exact_r49.txt.gz` (175 records), `certificates/round56_exact_r50.txt.gz` (390), `certificates/round56_exact_upgrade.txt.gz`
  (145 supplements), `certificates/round56_exact_s4max.txt.gz` (35 CERT-S4MAX-TGEN56 records).
- `lean/ACResearch/Round56/ExactDescent.lean` — §5.

Scratch (not in the repository): `/tmp/claude-0/s/481689775154/scratchpad/exact56`.

## 7. Leads for Round 57

1. **The U3SITE and NO-DR2 pairs are now the only open σ_max ≤ 3 lines of V20b bwl 25 / 26 / 27** (21 + 21 + 70 U3SITE pairs, the
   NO-DR2 pairs, V20b bwl 27's SKIP-BUDGET pair): implement the σ = 0 anchors of Proposition G^{U,O} (second-read correct here) with
   separation inside the generator (`tgensep` + `U3SRC`); every word it produces this round was separated, so generation is the only
   missing step. Also E562 bwl 34 at σ_max = 4 (37 pairs / 37 lines not reached, 3–9 minutes per pair; and the E562 bwl 32 SKIP pair) and the 7 NO-DR2 / 6 U3SITE σ_max = 4 pairs of V20b bwl 27.
2. **A second reader for Lemma NP (i′) (the descent of §4.2) and Theorem G^O′ (§4.3).** Every T₃ verdict since R49 uses Lemma NP (i),
   whose original proof has the gap of §4.2; the descent is one author's. Also: check R54's (U2) and R55's G^O / G= text, which cite
   the n − P₂ bound, against §4.2.
3. **SL(2)-blind relators.** In every case tested (14 relators, 35 words) the words PSL(2, p) failed on are exactly SL(2)-blind and
   X^irr(G_W) is a finite set of points (Singular); small permutation actions (degree 6–11) separated every such word on a candidate list. Lead: (a) prove a criterion — if X^irr(G_W) has
   a curve component, are tr u and ±tr v distinct on it for every non-conjugate v of length ≤ L? — and replace the per-word search
   there by the polynomial identity test of R55's lead 3; (b) on the 0-dimensional relators search systematically for genuine
   partners (v conjugate to u^{±1} but outside u's component): the family W_k = x^k y x^{−(k−1)} y^{−1} x^{−1} y² x^{−1} y^{−1},
   u = xyxy^{−4}, with the same blind words for k = 4, 6, 7, is the natural test family (coset enumeration of ⟨u, v⟩-conjugacy for
   larger k).
