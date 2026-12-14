# Round 35, track `scale`: chirality bridge tests past the Round 30–34 bounds, with the metabelian-cover test as a filter

2026-12-14. **No disproof is claimed.** No candidate was eliminated. Every statement below about "no chain" or "no
import" is a computed bound for an explicitly bounded search, not finiteness of Ŝ(U).

Notation as in research/round-30-bridgelemma.md (states, frames, Theorem T, Lemma D), research/round-32-bridge3.md
(family-length-2/3 candidates, halves), research/round-33-bridge4.md (FL1-open) and research/round-34-twisted.md
(Proposition 1, Lemmas 2–3). A *half* is a question "u ~ t^{±1} in G_W = ⟨x, y | W⟩". A family-length-2 or -3
candidate is refuted as soon as one of its halves is answered *no* (Lemma D(a)). An FL1-open half has R ∉ D, so a
*yes* would eliminate the candidate.

## 0. Summary

| # | Statement | Label |
|---|---|---|
| 1 | **Filter pipeline.** engine → distinct halves → transitive representations of index ≤ 9 (`round33_bridge4_lowindex`, once per frozen relator) → SL(2,p) → metabelian covers (Proposition 1, Round 34 searcher unchanged) on a *greedy cover* of the open candidates → ascending case (Lemma 3). The new driver `round35_scale_metadrv.py` routes each half to the fibred or ascending test. It also fixes one failure mode: ascending relators with singular Φ crashed the Round 34 searcher. The metabelian stage is cheap enough in Python (≈ 0.3 s per half) because it only sees the greedy cover. For V20b that is 851 + 29 + 2 halves, not 35,522. So the C++ port was not needed and was not written. | computed (pipeline); certificates checked as in rows 2–4 |
| 2 | **V20b = F₅ at partner WL ≤ 21, \|u\| ≤ 24 (decisive question 2). All candidates are refuted.** The engine reproduces Round 32's **93,704** candidates at p ≤ 31 exactly. With Round 32's own filter (S_n, n ≤ 6, and SL(2,p), p ≤ 61) there are **21,963** candidates: 35,522 distinct halves on 180 frozen relators. Refuted: **20,610** by index ≤ 9, **304** more by SL(2,p) with 67 ≤ p ≤ 113, and **1049** more by metabelian covers (1012 in the first cover pass, 36 in the second, and the last one by the ascending case). **0 survivors.** | candidate list **computed** (one engine, as in Round 32); each refutation a certificate checked by two independent checkers: 16,769 permutation lines and 229 SL(2,p) lines, all valid; 851 metabelian lines valid under both the Python and the GAP checker |
| 3 | **E(5), E(6), E(7), FL1-open (first run).** End words ≤ 30, every partner class of the closure seeds up to base+12 (WL ≤ 29, 28, 28; 521 / 111 / 24 classes). **413 / 11 / 3 OPEN1 halves (R ∉ D), all refuted**: 273 by index ≤ 9 and 154 by metabelian covers (153 fibred, 1 ascending with det Φ = 0). None was verified by the frozen search (\|s\| ≤ 26). | filter **computed**; refutations **proved** per half (273 permutation lines valid; 154 metabelian lines valid under both checkers) |
| 4 | **V22 = F₆, family length 3 (first run; Round 32 ran FL3 only for U₁₈ᵃ and V20a). All candidates are refuted.** λ = 21, ℓ = 24, middle relators reached inside frozen families with \|s\| ≤ 28 (budget 5000, never hit), λ_B = 21. That gives **14,267** FL2+FL3 candidates and 18,768 distinct halves on 78 frozen relators. Refuted: **12,033** by index ≤ 9, **2230** by metabelian covers (three passes), and the last **4** by degree-10 representations from Round 32's certificate file, re-checked. **0 survivors.** | candidate list **computed**; 8317 permutation lines valid; 850 metabelian lines valid under both checkers |
| 5 | No half passed every filter, so no positive decision (question 5) arose. No AC certificate was produced, and no candidate was eliminated. | — |

## 1. The pipeline (decisive question 1)

Stages, cheapest first, applied to the *distinct halves* of a candidate file. Halves are keyed by the canonical
cyclic forms of (W, u, t), as in `round32_bridge3_halves.py`.

1. **Engine filters** (inside `round32_bridge3_fl2` / `round33_bridge4_fl2`): S_n with n ≤ 6, and SL(2,p) with
   p ≤ 61 and exact traces. A candidate removed here is removed by a necessary condition that is computed but not
   certified. This is Round 32's convention.
2. **Index ≤ 9.** `round33_bridge4_lowindex 9` runs once per frozen relator (Sims; every search complete on all
   relators used here), then `round33_bridge4_permsep.py`. Certificates: `SEP W u t n X Y`, checked by
   `round31_bridge2_check.py sep`.
3. **SL(2,p) at larger p** (`round32_conj_sl2sep`, grouped by relator), checked by `round32_conj_sl2check.py`.
   *Measured:* this was the slowest stage for the least gain on V20b (7 min for 88 relators, 304 candidates). Run it
   after stage 4 in future.
4. **Metabelian covers** (Proposition 1 of Round 34) on a greedy set of open halves that meets every open candidate
   (`round35_scale_status.py --cover`). `round35_scale_metadrv.py` calls the Round 34 searcher's `test_half`
   unchanged: fibred W gets the full system (q ≤ 13, |A| ≤ 64, ℓ ∈ {2,3,5,7}); for ascending W or W⁻¹ the system is
   run in the ascending orientation (Lemma 3). The only change is that Φ⁻¹ is formed only for negative heights,
   because ascending relators can have det Φ = 0. The certificate semantics are unchanged: checkers
   `round34_twisted_metacheck.py` (Python, mode `both`) and `round34_twisted_metacheck.g` (GAP).
5. A second cover pass on the halves of the still-open candidates that were not yet tested.

Calibration: the searcher and both checkers are Round 34's. They were calibrated there on 46 + 232 + 48 true
conjugacies (0 separations), 22 exact conjugacies over ℤ[ℤ^r] and 448 tampered certificates (0 accepted). The
driver adds no mathematics: it routes halves and catches exceptions. Its one numerical change, the lazy Φ⁻¹, is
only reached on ascending relators. The one certificate it produced on such a relator
(E(5), W = x⁵yx⁻⁴y⁻¹x⁻¹yxy³xyx⁻¹y⁻³x⁻¹y⁻¹, |A| = 13, q = 13, ℓ = 2) passes both independent checkers, and they do
not use the driver.

## 2. V20b at λ = 21, ℓ = 24 (decisive question 2)

Seeds `v20b_f0_c28`, `v20b_f1_c28` (Round 30), reference D "1,3,0,−1;−1,0,1,1;−1,0,0,−1", |D| = 12.

- **p ≤ 31** (`round32_bridge3_fl2`, Round 32's exact command with λ = 21): 1681 classes, 56,860 orbit elements,
  13,417,433 unimodular pairs, 1,053,533 pass C1′, 117,567 pass C1′+C2′, 25,228 chains with h ∈ D, **93,704
  candidates** (27 s). This is identical to Round 32's count. Summary: `results/round35_scale_v20b_l21_p31_summary.txt`.
- **p ≤ 61** (`round33_bridge4_fl2`, exact traces after the Lemma 1.1 flip): the same orbit elements and pairs,
  417,299 pass C1′, 30,207 pass C1′+C2′, 8895 with h ∈ D, **21,963 candidates**. The other 71,741 of the 93,704
  fail the SL(2,p) test for some 37 ≤ p ≤ 61, which is a computed, uncertified removal. The 21,963 have 35,522
  distinct halves on 180 frozen relators. File: `results/round35_scale_v20b_l21_p61.txt.gz`.

| stage | halves separated | candidates refuted (cumulative) | open candidates / open halves |
|---|---|---|---|
| index ≤ 9 (180 relators, 2610 representations, all searches complete) | 26,692 of 35,522 | 20,610 | 1353 / 2160 |
| SL(2,p), 67 ≤ p ≤ 113 (88 relators) | 238 of 2160 | 20,914 (+304) | 1049 / 1702 |
| metabelian, greedy cover of 851 halves | 822 SEP, 13 NOSEP, 16 not fibred | 21,926 (+1012) | 37 / 58 |
| metabelian, the 29 untested open halves | 28 SEP, 1 not fibred | 21,962 (+36) | 1 / 2 |
| ascending case (Lemma 3), last candidate | 2 of 2 (q = 2) | **21,963** (+1) | **0** |

- The last candidate has frozen relators W_d = x⁴yx⁻⁴y⁻¹x³y⁻² and W_c = x³y²x²y²xy⁻¹x⁻²y⁻²x⁻²y⁻¹xy², h = (0,1,−1,−3).
  Neither relator is fibred, and both are descending, i.e. ascending after inversion. Both halves are refuted by
  Lemma 3 systems with q = 2.
- **Certificates** (a minimal set, one refuting half per candidate, preferring the cheapest checker):
  - `certificates/round35_scale_v20b_sep_perm.txt`, 16,769 lines: `round31_bridge2_check.py sep` gives 16,769 valid, 0 invalid;
  - `certificates/round35_scale_v20b_sep_sl2.txt`, 229 lines: `round32_conj_sl2check.py` gives 229 valid, 0 invalid;
  - `certificates/round35_scale_v20b_meta_sep.txt`, 851 lines: `round34_twisted_metacheck.py … both` gives 851 valid, 0 invalid
    (full and reduced systems agree); the GAP checker `round34_twisted_metacheck.g` gives 851 valid, 0 invalid.
  - `round35_scale_collect.py` confirms that these lines refute all 21,963 candidates.
- **What is exhausted** (computed bound): every family-length-2 chain of V20b whose end states are teleport states
  of the cap-28 seeds and whose frozen relators have WL ≤ 21 (all partner classes of the seeds), with middle relator
  |u| ≤ 24 in the frame where W_d is canonical, and which passes Round 32's S_n / SL(2,p ≤ 61) filter. Within this
  set no chain has h ∉ D. With Round 32 (λ ≤ 19, |u| ≤ 22), V20b's seed-to-seed FL2 test is now closed at the
  largest bounds the seeds allow (λ = 21).
- Not certified: the 71,741 candidates of the p ≤ 31 list that the p ≤ 61 engine filter removes. Certifying them
  would take the same pipeline with SL(2,p), 37 ≤ p ≤ 61, at stage 3. It was not run (time).

## 3. Family length 3 for V22 (decisive question 3)

Command: `fl4 --ref "1,3,0,-1;-1,0,1,1;-1,0,0,-1" --wl 21 --ulen 24 --nmax 6 --primes ≤61 --fl3 28 --fl3wl 21
--fl3budget 5000 v22_f0_c28.seeds v22_f1_c28.seeds` (161 s).
- 339 frozen-family searches (|s| ≤ 28, 0 budget hits), 28,287 states, 488 non-torus middle relators B with
  WL ≤ 21, 82 new classes (419 in total), 489 FL3 entries.
- 12,300 orbit elements, 640,995 unimodular pairs, 56,295 pass C1′, 7530 pass C1′+C2′, 5596 chains with h ∈ D.
- **14,267 candidates**, family lengths 2 and 3 together; the FL2 part is Round 32's 5910.
- 18,768 distinct halves on 78 frozen relators.

| stage | halves | candidates refuted (cumulative) | open candidates / open halves |
|---|---|---|---|
| index ≤ 9 (78 relators) | 11,104 of 18,768 | 12,033 | 2234 / 2848 |
| metabelian, greedy cover (686 halves) | 594 SEP, 21 NOSEP, 71 neither fibred nor ascending | 13,998 | 269 / 352 |
| metabelian, untested open halves (260) | see §3.1 | see §3.1 | see §3.1 |

### 3.1 Second pass and survivors

- Second cover pass: 237 SEP, 18 NOSEP, 5 not fibred. That leaves 23 candidates (31 halves on 4 relators).
- SL(2,p), 67 ≤ p ≤ 113, separates none of the 31.
- Metabelian with larger modules (q ≤ 31, |A| ≤ 256, ℓ ≤ 13): 19 SEP. 12 halves are on relators that are neither
  fibred nor ascending, so Proposition 1 does not apply to them.
- **4 candidates remained** (8 halves). All of them lie on W = x³yx⁻³y²x⁻²yx²y⁻²x³y⁻² with t = xyx⁻¹y⁻¹xy⁻¹xy⁻¹xy⁻¹,
  and W is neither fibred nor ascending. They are FL2 candidates (W_d = W_c) from Round 32's V22 list. Round 32
  already refuted them by degree-10 permutation representations (`certificates/round32_bridge3_sep_v22.txt`).
  Those 4 lines were copied into this track's certificate file and re-checked: 4 valid.
- **Final: 14,267 of 14,267 refuted.**
  - `certificates/round35_scale_v22fl3_sep_perm.txt`: 8317 lines, `round31_bridge2_check.py sep` 8317 valid, 0 invalid.
  - `certificates/round35_scale_v22fl3_meta_sep.txt`: 850 lines. The Python checker (`both`) gives 831 + 19 valid,
    0 invalid; the GAP checker gives 831 + 19 valid, 0 invalid.
  - Coverage was recomputed from the two certificate files alone (`round35_scale_status.py`).
- **What is exhausted** (computed bound): every chain of family length 2 or 3 for V22 between teleport states of the
  cap-28 seeds, with
  - first and last frozen relators of WL ≤ 21 (all partner classes),
  - middle relator B reached from the torus partner inside its frozen family through states of length ≤ 28, with
    WL(B) ≤ 21,
  - last frozen relator of length ≤ 24 in B's frame,
  - passing the engine's S_n / SL(2,p ≤ 61) filter.

  No such chain has h ∉ D. FL3 for V20b and F₃ was not run (time).

## 4. E(5), E(6), E(7): FL1-open (decisive question 4)

The seeds are every orbit of canonical length ≤ base+12 of Round 34's closures, read from its checkpoints
(`en5_ck39`, `en6_ck41`, `en7_ck43`; two orientations per orbit, from the e562 scratch, copied read-only). The
reference group is REFC, i.e. D in the canonical frame. D ⊆ Ŝ(E(n)) for every n (Lean `DE_le_mu_stab`).

Command: `fl4 --ref REFC --wl 29 --ulen 10 --nmax 6 --primes ≤61 --open 30 --openonly --decide 26 --budget 100000`.
`--dumpclasses` shows that the seeds have no partner class of WL > 29 (E(5)) or > 28 (E(6), E(7)), so these runs
cover *every* partner class of the seed sets.

| class | partner classes (WL range) | (class, t′) pairs det ±1 | pass C1′ | R ∈ D | OPEN1 (R ∉ D) | index ≤ 9 | metabelian | open | time |
|---|---|---|---|---|---|---|---|---|---|
| E(5) | 521 (21–29) | 65,939 | 1183 | 770 | **413** (22 relators) | 263 | 150 (1 ascending, det Φ = 0) | **0** | 280 s |
| E(6) | 111 (23–28) | 14,272 | 190 | 179 | **11** | 8 | 3 | **0** | 56 s |
| E(7) | 24 (25–28) | 2,748 | 59 | 56 | **3** (1 relator) | 2 | 1 | **0** | 10 s |

- The frozen search (|s| ≤ 26) verified none of the 427 OPEN1 halves.
- Certificates:
  - `certificates/round35_scale_en567_open1_sep_perm.txt`: 273 lines, 273 valid;
  - `certificates/round35_scale_en567_open1_meta_sep.txt`: 154 lines, valid under both the Python and the GAP checker.
  - Coverage: 427 of 427 halves.
- **What is exhausted** (computed bound). Take any seed state (t₁, W_d) of these seed sets (all partner classes) and
  any T(2,P) word t′ of length ≤ 30 with R_U(t′) ∉ D. Then t′ is not conjugate to t₁^{±1} in G_{W_d}, so
  (t′, W_d) ∉ Fam(W_d, [t₁]) whatever the length of the frozen run.
  - For the 427 OPEN1 halves this is proved by certificate.
  - For the pairs removed by the filter it is computed.
- Not run (time): Theorem-T teleports (famenum) for E(5)–E(7), and their seed-to-seed FL2. Round 34's FL1 double
  partner test (0 bridge candidates) and the open-end closure (all in D) stand.

## 5. Not done this round

- **FL1-open with end words 31–34.** It needs `--open 34` and was not run. The enumeration cost grows with the number
  of T(2,P) words: 2202 have length ≤ 30. The pipeline of §1 would handle the halves.
- **E562 at partner WL 28** (1841 classes) was not run.
- **FL3 for V20b and F₃** was not run. Only V22 was done (§3).
- The 71,741 V20b candidates that the engine's SL(2,p ≤ 61) filter removes were not certified (§2).
- A C++ metabelian filter was not written. With greedy covers it was not the bottleneck: the metabelian stage took
  about 5 min for V20b and about 4 min for V22-FL3.

## 6. Files

Programs (new):
- `experiments/round35_scale_status.py`: candidate and half bookkeeping over every certificate format (permutation,
  SL(2,p), METASEP); modes `status --open --cover` (greedy cover), `halves`, `survivors`.
- `experiments/round35_scale_collect.py`: minimal certificate sets (one refuting half per candidate), split by
  checker.
- `experiments/round35_scale_metadrv.py`: the Round 34 metabelian searcher (unchanged) applied to every half, routed
  to the fibred or ascending case (lazy Φ⁻¹).

Results:
- `results/round35_scale_v20b_l21_p31_summary.txt` (93,704 reproduction);
- `results/round35_scale_v20b_l21_p61.txt.gz` (21,963 CAND lines);
- `results/round35_scale_v20b_pipeline.txt`;
- `results/round35_scale_v22_fl3.txt.gz` (14,267 CAND lines);
- `results/round35_scale_v22_fl3_status.txt`;
- `results/round35_scale_en567_open1.txt` (summaries and OPEN1 lines).

Certificates:
- `certificates/round35_scale_v20b_sep_perm.txt` (16,769), `…_v20b_sep_sl2.txt` (229), `…_v20b_meta_sep.txt` (851);
- `certificates/round35_scale_v22fl3_sep_perm.txt` (8317), `…_v22fl3_meta_sep.txt` (850);
- `certificates/round35_scale_en567_open1_sep_perm.txt` (273), `…_en567_open1_meta_sep.txt` (154).

No Lean file was written.

## 7. Reproduction

```
E=experiments; C=certificates; R=results   # binaries: g++ -O2 -march=native -std=c++17 from the named .cpp files
P61=5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61
# V20b (seeds from results/round30_bridgelemma_seeds.tar.gz)
./fl3 --ref "1,3,0,-1;-1,0,1,1;-1,0,0,-1" --wl 21 --ulen 24 --nmax 6 --primes 5,7,11,13,17,19,23,29,31 --show 1000000 seeds/v20b_f0_c28.seeds seeds/v20b_f1_c28.seeds   # 93704
./fl4 --ref "1,3,0,-1;-1,0,1,1;-1,0,0,-1" --wl 21 --ulen 24 --nmax 6 --primes $P61 --show 1000000 seeds/v20b_f0_c28.seeds seeds/v20b_f1_c28.seeds > c.txt   # 21963
python3 $E/round32_bridge3_halves.py split c.txt h.txt; awk '{print $1}' h.txt | sort -u | ./lowindex 9 > w9.lis
python3 $E/round33_bridge4_permsep.py h.txt w9.lis > s9.txt
python3 $E/round35_scale_status.py status c.txt s9.txt --open o.txt; ./csep --pmin 67 --pmax 113 o.txt > cs.txt
python3 $E/round35_scale_status.py status c.txt s9.txt cs.txt --cover cov.txt
python3 $E/round35_scale_metadrv.py cov.txt 13 64 2,3,5,7 > m1.txt      # then again on untested open halves (status --open)
python3 $E/round35_scale_collect.py cand c.txt cert s9.txt cs.txt m*.txt
# V22 FL3: same pipeline on
./fl4 --ref "1,3,0,-1;-1,0,1,1;-1,0,0,-1" --wl 21 --ulen 24 --nmax 6 --primes $P61 --show 1000000 --fl3 28 --fl3wl 21 --fl3budget 5000 seeds/v22_f0_c28.seeds seeds/v22_f1_c28.seeds
#   (third metabelian pass: metadrv FILE 31 256 2,3,5,7,11,13; last 4 candidates: round32_bridge3_sep_v22.txt)
# E(n) FL1-open
REFC="-2,1,-3,1;-2,1,-3,2;-1,0,-3,1;-1,0,0,-1;-1,1,-3,2;-1,1,0,1;1,-1,0,-1;1,-1,3,-2;1,0,0,1;1,0,3,-1;2,-1,3,-2;2,-1,3,-1"
./fl4 --ref "$REFC" --wl 29 --ulen 10 --nmax 6 --primes $P61 --open 30 --openonly --decide 26 --budget 100000 en5_ck39.seeds   # en6_ck41, en7_ck43
grep ^OPEN1HALF ... | awk '{print $2,$3,$4}' > h.txt; (lowindex 9, permsep, metadrv as above)
# checks
python3 $E/round31_bridge2_check.py sep $C/round35_scale_v20b_sep_perm.txt      # 16769 valid
python3 $E/round32_conj_sl2check.py $C/round35_scale_v20b_sep_sl2.txt          # 229 valid
python3 $E/round34_twisted_metacheck.py $C/round35_scale_v20b_meta_sep.txt both # 851 valid
python3 $E/round34_twisted_metacheck_gapdata.py $C/round35_scale_v20b_meta_sep.txt d.g; gap -q -o 2g d.g $E/round34_twisted_metacheck.g < /dev/null   # 851 valid
#   (same for the v22fl3 and en567 files: 8317 / 850 and 273 / 154 valid)
python3 $E/round35_scale_status.py status c.txt $C/round35_scale_v20b_sep_perm.txt $C/round35_scale_v20b_sep_sl2.txt $C/round35_scale_v20b_meta_sep.txt   # 21963/21963
```

## 8. Leads for Round 36

1. **Proposition 1 for non-fibred, non-ascending relators.** The only halves that outlasted every filter here sit
   on such relators, e.g. x³yx⁻³y²x⁻²yx²y⁻²x³y⁻² in V22, which index ≤ 9 and SL(2,p ≤ 113) do not separate either.
   Round 34's Fox-free test (`round34_twisted_direct.g`, quotients G/N′N^ℓ with N = ker(G → A ⋊ C_M)) needs no
   fibration. Port it to the pipeline as stage 4b.
2. **Scale the open-end tests, not the seed-to-seed ones.**
   - FL1-open with `--open 34` on all candidates;
   - E562 at partner WL 28;
   - FL3 for V20b and F₃;
   - teleports and FL2 for E(5)–E(7).

   The pipeline now refutes about 22,000 candidates in about 15 min, which makes these runs feasible. Put the
   metabelian stage before large-p SL(2,p).
3. **Explain the uniform success.** Across Rounds 32–35, every one of more than 36,000 refuted candidates and more
   than 900 OPEN1 halves fails in a finite solvable or small permutation quotient. A structural reason, such as a
   chirality invariant from twisted Alexander or Reidemeister torsion over F_ℓ[A], would close whole families. It
   would still not show Ŝ(U) finite. For that, a bridge lemma (track `closure`) remains necessary.
