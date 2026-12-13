# Round 32, track `bridge3`: bridges of family length 2 and 3 for U₁₈ᵃ, V20a, V20b, V20c, V22, F₃

2026-12-13. **No disproof is claimed.** Nothing below shows that Ŝ(U) is finite for any candidate. Every "no bridge" statement is for an explicitly bounded set of chains, and says what was exhausted.

Notation as in research/round-31-bridge2.md (chains, filters, frames) and research/round-30-bridgelemma.md (Theorem T, Lemma D). A *half* of a family-length-2 candidate is a triple (W, u, t) with the question "u ~ t^{±1} in G_W = ⟨x, y | W⟩": half 1 = (W_d, u, t₁), half 2 = (W_c, α⁻¹(W_d), t₂). A candidate is refuted as soon as one half is separated (Lemma D(a)).

## 0. Summary

| # | Statement | Label |
|---|---|---|
| 1 | **U₁₈ᵃ, partner WL ≤ 18, \|u\| ≤ 24: all 1412 Round 31 candidates are refuted.** 563 by the Round 31 certificates as first halves, 175 more by the same certificates matched as second halves, 647 more by SL(2,p) characters with the central sign (p ≤ 101; 627 certificate lines), the last 27 by transitive representations of index 9–12 (25 lines). No candidate is left, so no family-length-2 chain in the Round 31 set (teleport caps f0 30 / f1 32, frozen relators WL ≤ 18, \|u\| ≤ 24) has frame ratio outside D. (This supersedes the interim count "589 of 1412 refuted" of the coordinator note, which counted first halves only; the file `results/round31_bridge2_u18a.txt` also holds Run B's 4 candidates, refuted too: 1416 of 1416.) | **proved** per candidate (certificates `certificates/round31_bridge2_sep_u18a.txt` + `certificates/round32_bridge3_sep_u18a.txt`, both checked by independent checkers); the candidate list itself is **computed** (Round 31 engine, necessary filters) |
| 2 | **Side result (F₃, family length 1).** The open F₃ question of Round 31 ("is x⁴yX³y ~ (x⁴YX³Y)^{±1} in ⟨x,y \| XXXYxxxYXyyxYXXXYxxxy⟩?") has a **negative** answer: x ↦ [[0,1],[−1,0]], y ↦ [[−1,0],[1,−1]] is a homomorphism onto SL(2,5) (binary icosahedral group, order 120) under which the two elements have traces 2 and −2 (orders 5 and 10). The same holds for the two other equivalent open orbits. So all 144 family-length-1 candidate orbits of F₃ (seeds A₃ c28 + B₃ c32) are refuted. The image in PSL(2,5) = A₅ does not separate them: the difference is the central sign, as for the E120 candidates of Round 31. The conj track found the same SL(2,5) separation independently and in parallel (`results/round32_conj_f3.txt`, `certificates/round32_conj_sep_f3.txt`); the two computations used different programs, so each is a second check of the other. | **proved** (certificate `certificates/round32_bridge3_sep_f3_lemmaD.txt`; checked by `round32_bridge3_sl2check.py` and by GAP: image SL(2,5), `IsConjugate` false for t and t⁻¹) |
| 3 | **V20c**, family length 2, all partner classes of the cap-28 seeds (WL ≤ 21), \|u\| ≤ 24: 23 candidates, **all refuted** (§2.2). | **computed** (enumeration, one implementation) + **proved** per candidate (checked certificates) |
| 4 | **V22 = F₆**, same bounds: 5910 candidates, **5895 refuted, 15 open** (§2.3). | computed / proved per candidate / **open** (15) |
| 5 | **V20b = F₅**, partner WL ≤ 19, \|u\| ≤ 22: 11,576 candidates, **11,551 refuted, 25 open** (§2.4). At WL ≤ 21, \|u\| ≤ 24 the engine gives 93,704 candidates (p ≤ 31 filter), not processed. | computed / proved per candidate / **open** (25) |
| 6 | **V20a**, family length 2 at partner WL ≤ 21 (all classes of f0 c30 / f1 c32), \|u\| ≤ 25: 32 candidates, all refuted; family length 3 (WL ≤ 19, \|u\| ≤ 22, L 28): 6 candidates, all refuted (§2.5, §3.4). | computed + proved per candidate |
| 7 | **Family length 3** implemented (§3.1). Calibration: E117, E301, E363 are found at family length 2 with their certified matrices (18 verified chains, re-checked); E72 and F(10,7,2,1) are not found at the caps used; E72's bridge is FL3 but needs teleport cap ≥ 26–27; E334 not run (§3.2). | computed (verified chains re-checked by `round31_bridge2_check.py chains`) |
| 8 | **U₁₈ᵃ, family length 3** (first/last frozen WL ≤ 16, middle WL ≤ 18 reached inside frozen families of length ≤ 26, \|u\| ≤ 18): 1824 candidates, **all refuted** (§3.3). | computed + proved per candidate |
| 9 | **F₃ = R107, family length 2** (seeds A₃ c28 + B₃ c32, D₆ reference), partner WL ≤ 16, \|u\| ≤ 20: 20,208 candidates, **20,185 refuted, 23 open**; no verified chain (§2.7). | computed / proved per candidate / **open** (23) |

## 1. U₁₈ᵃ at partner Whitehead length ≤ 18, |u| ≤ 24 (decisive question 1)

### 1.1 Method

- Candidates: the 1412 lines of Run D of research/round-31-bridge2.md §4 (`results/round31_bridge2_u18a.txt`), with their α. `experiments/round32_bridge3_halves.py` recomputes α(W_c) = u for every line (assertion), forms half 1 = (W_d, u, t₁) and half 2 = (W_c, α⁻¹(W_d), t₂), and keys halves by canonical cyclic words of (W, u, t) (rotation and inversion of each word do not change the question). 1814 distinct halves.
- **New separator** `experiments/round32_bridge3_sl2sep.cpp`: for each prime 3 ≤ p ≤ P and each trace triple (a, b, c) ∈ F_p³ with a² + b² + c² − abc − 2 ≠ 2 (absolutely irreducible characters), a pair X = [[0,1],[−1,a]], Y ∈ SL(2,p) with tr Y = b, tr XY = c. If W(X,Y) = +I, ρ: G_W → SL(2,p) is a homomorphism, and tr ρ(u) ≠ tr ρ(t) separates (tr is a class function and tr g⁻¹ = tr g in SL(2)). If W(X,Y) = −I, ρ is a homomorphism to PSL(2,p) and tr² is used. The Round 31 engine used only ±tr also when W ↦ +I, so it missed the central sign.
- Independent checker `experiments/round32_bridge3_sl2check.py` (pure Python, written separately): recomputes det X = det Y = 1, W(X,Y) = ±I and both traces.
- Low index: GAP `round31_bridge2_sepgroup.g` (Round 31), index ≤ 11, then index 12 on the last frozen relator (an index-13 run was stopped once index 12 had sufficed); checked by `round31_bridge2_check.py sep`.
- Positive control for the separator: the 4 E120 family-length-1 candidates of Round 31 (hubs track) are separated by SL(2,7), as there.

### 1.2 Results (computed; every refutation has a checked certificate)

| step | candidates refuted (cumulative) | open candidates / open distinct halves |
|---|---|---|
| Round 31 certificates, first halves only (as reported in Round 31) | 563 | 849 |
| Round 31 certificates, matched against both halves (a certificate for (W,u,t) also refutes every candidate with that triple as half 2) | 738 | 674 / 915 |
| SL(2,p), p ≤ 31 (541 halves separated, 1 s) | 1294 | 118 / 163 |
| SL(2,p), 37 ≤ p ≤ 101 (86 halves, 17 s) | 1385 | 27 / 35 |
| SL(2,p), 103 ≤ p ≤ 199 | (none) | 27 / 35 |
| transitive representations of index ≤ 11 (23 halves; degrees 9–11) | 1410 | 2 / 3 |
| index 12 (2 halves, frozen relator x³yx³y⁻¹xyx⁻³y⁻², degree 12) | **1412** | **0** |

- The last two candidates were: (W_d, W_c) = (x³yx³y⁻¹xyx⁻³y⁻², x³yxy⁻¹x⁻³yxy⁻²), h = [[2,−1],[−7,3]]; and W_d = W_c = x³yx³y⁻¹xyx⁻³y⁻², t₁ = t₂ = x⁸y⁻¹x⁻¹y⁻¹, α = (x ↦ x⁻¹, y ↦ yx⁻⁹), h = [[1,0],[5,−1]] — the "hidden symmetry" shape, where both halves are the same question. Both are refuted by one representation of degree 12 of G_{W_d}.
- Certificates: `certificates/round32_bridge3_sep_u18a.txt` (627 SL(2,p) lines, 25 permutation lines; `round32_bridge3_sl2check.py`: 627 valid, `round31_bridge2_check.py sep`: 25 valid). Together with Round 31's `certificates/round31_bridge2_sep_u18a.txt` (530 lines, all valid) they refute all 1412 candidates (`round32_bridge3_halves.py status`).
- **What is exhausted** (Round 31 §1.2): all family-length-2 chains whose end states are U₁₈ᵃ teleport states in the seed caps (f0 ≤ 30, f1 ≤ 32), whose two frozen relators have Whitehead length ≤ 18, and whose middle relator u has length ≤ 24 in the frame where W_d is canonical. Within this set no chain has h ∉ D. The candidate list rests on the Round 31 engine and its filters (necessary conditions); the refutations are proofs.

## 2. V20b, V20c, V22 and F₃ (decisive question 2)

### 2.1 Engine changes

`experiments/round32_bridge3_fl2.cpp` is a copy of the Round 31 engine with (1) the SL(2,p) filter using the exact trace when ρ(W) = +I (ρ(W) = −I: trace up to sign, as before), and (2) the family-length-3 option of §3. With SL(2,p), p ≤ 61, in the filter, the bulk filter needs no GAP low-index lists. Control: the E59 run of Round 31 (λ = 12, ℓ = 12) gives the same 4 verified chains (re-checked 4/4 by `round31_bridge2_check.py chains`) and 238 instead of 302 undecided candidates.

Seeds: Round 30 teleport files at cap 28 for both families (`v20b/v20c/v22_f0_c28`, `_f1_c28`, results/round30_bridgelemma_seeds.tar.gz), references "1,3,0,−1;−1,0,1,1;−1,0,0,−1" (V20b, V22) and "1,1,0,−1;−1,0,3,1;−1,0,0,−1" (V20c), |D| = 12. At cap 28 the partners have WL ≤ 21, so λ = 21 is every partner class in the seeds.

### 2.2 V20c (computed; all candidates refuted)

- λ = 21 (all 368 classes), ℓ = 24, S_n (n ≤ 6) and SL(2,p) (p ≤ 61): 8192 orbit elements, 431,317 unimodular pairs, 2522 pass both filters, 2499 consistent chains (h ∈ D), **23 candidates** (h ∉ D). With p ≤ 31 only, 1056 candidates: the extra primes matter.
- Separation: SL(2,p), 67 ≤ p ≤ 131: 6 candidates; transitive representations of index ≤ 11 (degrees ≤ 11): the other 17. **All 23 refuted** (certificates `certificates/round32_bridge3_sep_v20c.txt`: 10 SL(2,p) lines and 24 permutation lines, all valid under both checkers).
- So: no family-length-2 chain of V20c with end states in the cap-28 teleport seeds, frozen relators of WL ≤ 21 and |u| ≤ 24 has h ∉ D (**computed**: one engine for the enumeration and filters; every candidate refuted by a checked certificate).

### 2.3 V22 = F₆ (computed; 15 candidates open)

- λ = 21 (all 337 classes), ℓ = 24, same filters: 12,300 orbit elements, 513,000 unimodular pairs, 6768 pass, 1089 consistent chains, **5910 candidates**.
- Separation: SL(2,p), 67 ≤ p ≤ 131: 1595 refuted; index ≤ 9: 3875 more; index ≤ 11: 425 more. **5895 of 5910 refuted** (`certificates/round32_bridge3_sep_v22.txt`: 1421 SL(2,p) lines, 5719 permutation lines, all valid).
- **15 candidates open** (30 halves, 9 frozen relators). Their frozen relators are Baumslag–Solitar-like words, e.g. x⁶yx⁻⁵y⁻¹x²y², x⁸yxy⁻¹x⁶y⁻², x⁹yx⁻³yxy², x⁵yx⁻⁵y²x⁻³y⁻¹, where finite quotients are weak (Round 30 §4.4). Open candidates by h: (0,1,1,1) ×4, (1,1,0,1) ×4, (1,−1,0,1) ×2, (1,3,1,2) ×2, (2,3,1,2) ×2, (2,5,1,2) ×1. They are neither refuted nor verified (**open**); a Britton argument in the corresponding HNN/amalgam splittings is the natural next tool.

### 2.4 V20b = F₅ (computed; 25 candidates open)

- λ = 21 (all 1681 classes), ℓ = 24, S_n (n ≤ 6) and SL(2,p) (p ≤ 31): 56,860 orbit elements, 13.4 M unimodular pairs, **93,704 candidates**. Too many to separate in the time; not processed further.
- **λ = 19** (634 classes: WL 13:1, 14:1, 15:17, 16:4, 17:125, 18:83, 19:403), **ℓ = 22**, SL(2,p) p ≤ 61: 20,388 orbit elements, 1,304,258 unimodular pairs, 12,594 pass, 1461 consistent chains, **11,576 candidates**.
- Separation: index ≤ 9: 10,794; index ≤ 11: 757 more. **11,551 of 11,576 refuted** (`certificates/round32_bridge3_sep_v20b.txt`, 15,616 permutation lines, all valid). SL(2,p), 67 ≤ p ≤ 113, separates none of the remaining 50 halves.
- **25 candidates open** (50 halves, 11 frozen relators), again Baumslag–Solitar-like words: x⁷yx⁻⁴y³, x⁷yx⁻⁴y⁴, x⁶yx⁻⁴y⁻¹xy², x⁵yx⁻⁴y⁻¹x²y², x⁴yx⁻¹yx³y⁻¹x⁻²y⁻¹xy⁻², … Open by h: (0,1,1,1) ×4, (0,1,1,2) ×5, (1,1,0,1) ×5, (1,−1,0,1) ×3, (2,1,−1,0) ×4, (1,−1,−1,0) ×2, (1,1,1,2) ×1, (3,1,−1,0) ×1 (**open**).

### 2.5 V20a beyond Round 31 (computed; all candidates refuted)

- Family length 2, **λ = 21** (all 337 classes of the seeds f0 c30 / f1 c32; Round 31 had λ = 19), **ℓ = 25**, SL(2,p) p ≤ 61: 10,204 orbit elements, 601,816 unimodular pairs, 1626 pass, 2670 consistent chains, **32 candidates**, all refuted by SL(2,p), 67 ≤ p ≤ 101 (`certificates/round32_bridge3_sep_v20a.txt`).
- Family length 3: §3.4.

### 2.6 F₃ = R107, family length 1

Side result in §0, item 2: with the SL(2,5) separation, **family length 1 is refuted for all 144 candidate orbits of F₃** at seeds A₃ c28 + B₃ c32 (the conj track reached the same conclusion independently).

### 2.7 F₃ = R107, family length 2 (computed; 23 candidates open)

- Seeds: A₃ = T(2,5) family `5,2,xyxyxyxyxYXYXY,1,−1,0,1` at cap 28 (`famenum`, run here: 190,630 states, byte-identical to Round 31's file, md5 98ce2843…) and B₃ = T(2,7) family `7,2,xxxyxxxyxxxyxxxyxYXX,0,1,1,−3` at **cap 32** (the Round 31 family track's `famenum` output, 243,468 states as logged in `results/round31_family_f3_teleport.txt`; read-only copy, md5 da552fe6…). Cap 32 costs 18 min of `famenum`, so it was not recomputed; as a partial reproduction, `famenum` at cap 30 was run here: 39,892 states, identical to Round 31's cap-30 file, and every one of them is in the cap-32 file. Reference group D₆ "1,−3,0,−1; −1,0,−1,1; −1,0,0,−1".
- Partner classes of the seeds by WL: 11:12, 12:6, 13:57, 14:66, 15:378, 16:343, 17:2180, 18:1700, 19:8404, … (80,461 classes up to WL 23). F₃ has far more partner classes than U₁₈ᵃ or the V's, so only **λ = 16** (862 classes) was run, with **ℓ = 20**, S_n (n ≤ 6) and SL(2,p) (p ≤ 61): 48,204 orbit elements, 4,048,983 unimodular pairs, 25,129 pass both filters, 6689 consistent chains (h ∈ D), **20,208 candidates** (h ∉ D), 29,802 distinct halves with 191 distinct frozen relators.
- Separation: SL(2,p), 67 ≤ p ≤ 113: 523 halves (739 candidates); index ≤ 9: 23,137 halves (19,460 candidates refuted in total); index ≤ 11: 844 halves (20,171); index 12: 12 halves (**20,185 of 20,208 refuted**). Certificates `certificates/round32_bridge3_sep_f3.txt` (523 SL(2,p) lines, valid under `round32_bridge3_sl2check.py` and the conj checker; 23,993 permutation lines, valid under `round31_bridge2_check.py sep`). SL(2,p) for 127 ≤ p ≤ 199 on the last 38 halves: none separated.
- **23 candidates open** (38 halves, 9 frozen relators, all short: x⁴yx⁻²yxy² (14 halves), x²yx⁻²yxy⁻²x²y⁻², x⁴yx⁻¹yx²y², x⁹yx²y³ (6 each), x⁴yx⁻²y⁻¹xy² (2), x⁵yx⁻²y³, x³yx⁻²y³x⁻²y³, x³y²x³y⁻²x⁻²y⁻³, x⁵yxy⁻¹xy³x⁻¹y⁻¹x⁻¹y (1 each)). Open by h: (1,1,0,1) ×6, (1,−1,0,1) ×4, (2,−3,−1,2) ×4, (2,−5,−1,2) ×3, (0,1,1,−1) ×2, (1,−2,−6,11), (1,−3,−1,2), (1,1,1,0), (2,3,1,2) ×1 each. A frozen-path search (`round32_bridge3_frozen.cpp`, states of length ≤ 34, 2·10⁶ states per half) connects none of the 60 halves of the 37 candidates open after index 11, so no open candidate is verified either (**open**).
- **What is exhausted**: family-length-2 chains of F₃ between teleport states of A₃ (cap 28) and B₃ (cap 32), frozen relators of WL ≤ 16, middle relator of length ≤ 20 in the frame where W_d is canonical: 20,208 candidates pass the necessary filters, 20,185 are refuted by checked certificates, 23 are open. No chain with h ∉ D was verified.

## 3. Family length 3 (decisive question 3)

### 3.1 The extension (method)

A chain of family length 3 is

(t₁, A) →[A frozen]→ (B, A) →[B frozen]→ (B, C) →[C frozen]→ (t₂, C),

with A, B, C non-torus, (t₁, A) and (t₂, C) teleport states of 𝔗₀ families (Theorem T). Only A and C are partners of torus relators; the middle relator B need not be, so B cannot be taken from the seed classes. But B ~ t₁^{±1} in G_A (Lemma D(a)), i.e. B lies in the frozen family Fam(A, [t₁]). So `--fl3 L` does the following (code in `experiments/round32_bridge3_fl2.cpp`):

1. For every seed class a (WL ≤ λ) and every torus partner t̂ ∈ P_a (frame W_a canonical), a breadth-first search of Fam(W_a, [t̂]) with the frozen moves of Round 31 (s → cyc(rot(s)·rot(W_a^{±1}))), states |s| ≤ L, at most `--fl3budget` states. Every state found is conjugate to t̂^{±1} in G_{W_a}, so (s, W_a) ~AC (t̂, W_a) by an explicit frozen path.
2. Every non-torus state B with WL(B) ≤ λ_B is normalised by an automorphism δ with δ(B) = W_b canonical; the state (δ(W_a), W_b) = δ(B, W_a) has frame F μ(δ)⁻¹ (F = frame of (t̂, W_a)). It is added to P_b with flag `nt` (new classes b are created when needed) and closed under Stab(W_b).
3. The family-length-2 machinery is then run unchanged, with `nt` entries allowed only in the role d (first frozen relator), never as end states. A family-length-2 chain from (δ(W_a), W_b) through the middle state (u, W_b), u = α(W_c), to the teleport state α(t₂, W_c) is exactly a family-length-3 chain with A = W_a, B, C = δ⁻¹(u). Its frame ratio is h = F_a μ(δ)⁻¹ μ(α) F_c⁻¹, and the filters (C1′), (C2′) are the necessary conditions for the second and third frozen halves; the first half is exact by construction.

**What is exhausted** by an FL3 run with parameters (λ, ℓ, L, λ_B): every chain of family length 3 whose end states are teleport states inside the seed caps with first and last frozen relators of WL ≤ λ, whose middle relator B is reached from t̂ inside Fam(W_a) through states of length ≤ L (the searches below never hit the budget, so the bounded families were exhausted) and has WL ≤ λ_B, and whose third frozen relator has length ≤ ℓ in the frame where B is canonical.

### 3.2 Calibration on the certified escapes (computed)

Reference group for E72, E117, E301, E363: the order-4 group "−1,−1,0,1; −1,0,0,−1; 1,0,0,1; 1,1,0,−1" of Round 30; F(10,7,2,1): D₆. Family specs from `round31_bridge2_famspec.py` on the certificate source pairs. Verified chains are re-checked by `round31_bridge2_check.py chains` (paths, α, μ(α), h).

| class | families (teleport caps) | bounds | candidates | **verified chains** (h) | found at FL2? |
|---|---|---|---|---|---|
| E117 = H₃ | T(2,5) c26, T(4,5) c28 | λ 15, ℓ 16 | 298 | **6**: [[1,1],[−1,−2]] ×3, [[2,1],[−1,−1]] ×3; 6/6 re-checked | **yes** (certified matrix [[−2,−1],[1,1]] up to ±I) |
| E301 = H₄ | T(2,7) c28, T(4,5) c30 | λ 17, ℓ 18 | 144 | **2**: same two matrices; 2/2 | **yes** |
| E363 = G₆ | T(3,4) c28, T(2,11) c28 | λ 17, ℓ 18 | 114 | **10**: same two matrices; 10/10 | **yes** |
| E72 | T(2,3) c23 / c25, T(3,4) c23 / c25 | λ 14, ℓ 15 (FL3: L 18, λ_B 14) | 1492 (FL2), 4763 (FL2+FL3) | 0 | **no** (neither at FL2 nor at FL3 within these caps) |
| F(10,7,2,1) | T(2,17) c24, T(2,3) c23 | λ 14, ℓ 18, FL3 L 22 | 40 | 0 | no (expected: a skeleton escape, Round 30/31) |
| E334 | — | not run (time) | | | |

- The E72 bridge of Round 30 is T(2,3) → o11 → o9 → o14 → T(2,3), with frozen relators o11 = XXXYXyyxYxy, o9 = XXXYYXXYY = x⁻³y⁻²x⁻²y⁻², o14 = XXXXXXYXyXYYxy, i.e. **family length 3**, the last half being a long frozen run. Its canonical class words are xxxyxYYXyXY, xxxyyxxyy and xxxxxxyxYxyyXY. At teleport caps 23 and 25, o11 and o9 are partner classes of torus relators but **o14 is not** (its teleport state with a T(2,3) relator has canonical length > 25). So the FL3 test cannot see E72's bridge below cap 26–27, and the T(2,3) teleport costs ×11 per two letters (cap 23: 12 s, cap 25: 137 s, cap 27 ≈ 25 min). E72 remains the calibration target for FL3 at cap ≥ 27 (not run).
- Positive control of the FL3 code path: on E59 (λ = 12, ℓ = 12, FL3 L = 16, λ_B = 12) the FL3 option verifies 20 chains of family length 3 (with explicit PATH0/PATH1/PATH2), with the same two matrices [[1,1],[−1,−2]], [[2,1],[−1,−1]] as the family-length-2 bridges (E59 has both). So the FL3 enumeration does produce verified family-length-3 chains where they exist at small bounds.

### 3.3 U₁₈ᵃ at family length 3 (computed; all candidates refuted)

Run: λ = 16 (first and last frozen relators), ℓ = 18, FL3 L = 26, λ_B = 18, budget 5000 (never reached), S_n (n ≤ 6) and SL(2,p) (p ≤ 61) filters, seeds f0 c30 / f1 c32.
- 67 frozen-family searches, 13,645 states, 336 non-torus middle relators B with WL ≤ 18 (105 new classes, WL 15–18), 266 FL3 entries after deduplication and stabiliser closure.
- 1824 candidates (h ∉ D): 1622 of family length 3, 202 of family length 2 (the λ = 16 family-length-2 set at ℓ = 18).
- Separation: index ≤ 9: 1402; index ≤ 11: 370 more; index 12: 4 more; the three degree-13 representations of G_{xxxyxYXXXyxYY} from Round 31's certificate file: the last 48. **All 1824 refuted** (`certificates/round32_bridge3_sep_u18a_fl3.txt`, 1544 permutation lines, all valid). SL(2,p) for 67 ≤ p ≤ 151 separated none of the last 53 halves.
- So no family-length-3 chain of U₁₈ᵃ in this set has h ∉ D (**computed**; the refutations are proofs, the enumeration is one implementation).

### 3.4 V20a at family length 3 (computed; all candidates refuted)

Run: λ = 19, ℓ = 22, FL3 L = 28, λ_B = 19, budget 5000 (never reached), S_n (n ≤ 6) and SL(2,p) (p ≤ 61), seeds f0 c30 / f1 c32. 83 frozen-family searches, 14,819 states, 249 middle relators B with WL ≤ 19, 195 FL3 entries. **6 candidates** (2 of family length 3, 4 of family length 2), all refuted by SL(2,p), 67 ≤ p ≤ 101 (`certificates/round32_bridge3_sep_v20a.txt`, Part B). So no family-length-3 chain of V20a in this set has h ∉ D (**computed**, same caveats as §3.3).

## 4. Files

Programs (all new, this track):
- `experiments/round32_bridge3_fl2.cpp` — chain enumerator: Round 31 engine + exact SL(2,p) traces when ρ(W) = +I + family-length-3 option (`--fl3 L --fl3wl λ_B --fl3budget N`). Output lines `CAND …` (as Round 31; FL3 lines add `FL3 Wa … th … B …`), verified chains with `PATH0/1/2`.
- `experiments/round32_bridge3_sl2sep.cpp` — SL(2,p) separator for halves (W, u, t); output `SL2SEP W u t p sign X Y tr_u tr_t` or `NOSL2`.
- `experiments/round32_bridge3_sl2check.py` — independent checker of `SL2SEP` lines (pure Python).
- `experiments/round32_bridge3_toconj.py` — converts `SL2SEP` lines to the conj track's `SEP … p= X= Y= tru= trt=` format (normalising W ↦ −I to W ↦ I by a sign change of X or Y), so that `experiments/round32_conj_sl2check.py` re-checks them as a third check.
- `experiments/round32_bridge3_halves.py` — splits candidate files into halves (`split`) and reports which candidates are refuted by a set of certificate files (`status … --open FILE`); recomputes α(W_c) = u for every line.
- `experiments/round32_bridge3_frozen.cpp` — stand-alone frozen-path search (bidirectional, `frozen L BUDGET < "W a b"`); built and tested on the E59 move; used only for the (unsuccessful) positive search on the open F₃ halves in §2.7.

Certificates (every line valid under the stated checkers):
- `certificates/round32_bridge3_sep_u18a.txt` — 627 SL(2,p) + 25 permutation lines (U₁₈ᵃ FL2, with Round 31's file: all 1412).
- `certificates/round32_bridge3_sep_u18a_fl3.txt` — 1544 permutation lines (U₁₈ᵃ FL3 run, all 1824).
- `certificates/round32_bridge3_sep_v20a.txt` — 24 SL(2,p) lines (V20a FL2 WL ≤ 21 and FL3).
- `certificates/round32_bridge3_sep_v20b.txt` — 15,616 permutation lines (V20b, 11,551 of 11,576).
- `certificates/round32_bridge3_sep_v20c.txt` — 10 SL(2,p) + 24 permutation lines (V20c, all 23).
- `certificates/round32_bridge3_sep_v22.txt` — 1421 SL(2,p) + 5719 permutation lines (V22, 5895 of 5910).
- `certificates/round32_bridge3_sep_f3_lemmaD.txt` — 6 SL(2,p) lines (F₃ family length 1).
- `certificates/round32_bridge3_sep_f3.txt` — 523 SL(2,p) + 23,993 permutation lines (F₃ family length 2, 20,185 of 20,208).

Results (candidate lists, full engine output):
- `results/round32_bridge3_v20a.txt`, `results/round32_bridge3_v20b.txt.gz` (λ = 19 run), `results/round32_bridge3_v20c.txt`, `results/round32_bridge3_v22.txt.gz`, `results/round32_bridge3_u18a_fl3.txt.gz`, `results/round32_bridge3_f3.txt.gz` (§2.7).

No Lean file was written this round.


## 5. Reproduction

Checks of the proof part (light, seconds; re-run at the end of the session, all outputs as stated):

```
E=experiments; C=certificates; R=results
python3 $E/round32_bridge3_sl2check.py $C/round32_bridge3_sep_u18a.txt      # 627 valid, 0 invalid
python3 $E/round31_bridge2_check.py sep $C/round32_bridge3_sep_u18a.txt     # 25 valid
python3 $E/round31_bridge2_check.py sep $C/round32_bridge3_sep_u18a_fl3.txt # 1544 valid
python3 $E/round32_bridge3_sl2check.py $C/round32_bridge3_sep_v20a.txt      # 24 valid
python3 $E/round31_bridge2_check.py sep $C/round32_bridge3_sep_v20b.txt     # 15616 valid
python3 $E/round32_bridge3_sl2check.py $C/round32_bridge3_sep_v20c.txt      # 10 valid  (+ check.py sep: 24 valid)
python3 $E/round32_bridge3_sl2check.py $C/round32_bridge3_sep_v22.txt       # 1421 valid (+ check.py sep: 5719 valid)
python3 $E/round32_bridge3_sl2check.py $C/round32_bridge3_sep_f3_lemmaD.txt # 6 valid
python3 $E/round32_bridge3_sl2check.py $C/round32_bridge3_sep_f3.txt        # 523 valid
python3 $E/round31_bridge2_check.py sep $C/round32_bridge3_sep_f3.txt       # 23993 valid
# third check of every SL2SEP line with the conj track's checker:
python3 $E/round32_bridge3_toconj.py $C/round32_bridge3_sep_u18a.txt > /tmp/c.txt; python3 $E/round32_conj_sl2check.py /tmp/c.txt
# coverage (which candidates are refuted):
python3 $E/round32_bridge3_halves.py status $R/round31_bridge2_u18a.txt $C/round31_bridge2_sep_u18a.txt $C/round32_bridge3_sep_u18a.txt
#   -> candidates 1416: refuted 1416 (the file holds Run B's 4 and Run D's 1412 candidates)
zcat $R/round32_bridge3_u18a_fl3.txt.gz > u.txt; python3 $E/round32_bridge3_halves.py status u.txt $C/round32_bridge3_sep_u18a_fl3.txt  # 1824/1824
python3 $E/round32_bridge3_halves.py status $R/round32_bridge3_v20a.txt $C/round32_bridge3_sep_v20a.txt   # 38/38 (32 FL2 + 6 FL3)
zcat $R/round32_bridge3_v20b.txt.gz > b.txt; python3 $E/round32_bridge3_halves.py status b.txt $C/round32_bridge3_sep_v20b.txt  # 11551/11576
python3 $E/round32_bridge3_halves.py status $R/round32_bridge3_v20c.txt $C/round32_bridge3_sep_v20c.txt   # 23/23
zcat $R/round32_bridge3_v22.txt.gz > v.txt; python3 $E/round32_bridge3_halves.py status v.txt $C/round32_bridge3_sep_v22.txt    # 5895/5910
zcat $R/round32_bridge3_f3.txt.gz > f.txt; python3 $E/round32_bridge3_halves.py status f.txt $C/round32_bridge3_sep_f3.txt     # 20185/20208
```

Enumeration (computed part; one implementation; minutes each):

```
g++ -O2 -march=native -std=c++17 -o fl3 $E/round32_bridge3_fl2.cpp
g++ -O2 -march=native -std=c++17 -o sl2sep $E/round32_bridge3_sl2sep.cpp
g++ -O2 -march=native -std=c++17 -o famenum $E/round30_bridgelemma_famenum.cpp
mkdir seeds; tar xzf $R/round30_bridgelemma_seeds.tar.gz -C seeds
P61=5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61
./fl3 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --wl 21 --ulen 24 --nmax 6 --primes $P61 --show 1000000 seeds/v20c_f0_c28.seeds seeds/v20c_f1_c28.seeds   # V20c
./fl3 --ref "1,3,0,-1;-1,0,1,1;-1,0,0,-1" --wl 21 --ulen 24 --nmax 6 --primes $P61 --show 1000000 seeds/v22_f0_c28.seeds seeds/v22_f1_c28.seeds     # V22
./fl3 --ref "1,3,0,-1;-1,0,1,1;-1,0,0,-1" --wl 19 --ulen 22 --nmax 6 --primes $P61 --show 1000000 seeds/v20b_f0_c28.seeds seeds/v20b_f1_c28.seeds   # V20b
./fl3 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --wl 21 --ulen 25 --nmax 6 --primes $P61 --show 1000000 seeds/v20a_f0_c30.seeds seeds/v20a_f1_c32.seeds   # V20a FL2
./fl3 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --wl 19 --ulen 22 --nmax 6 --primes $P61 --show 1000000 --fl3 28 --fl3wl 19 --fl3budget 5000 seeds/v20a_f0_c30.seeds seeds/v20a_f1_c32.seeds  # V20a FL3
./fl3 --ref "1,-1,0,-1;-1,0,-3,1" --wl 16 --ulen 18 --nmax 6 --primes $P61 --show 1000000 --fl3 26 --fl3wl 18 --fl3budget 5000 seeds/u18a_f0_c30.seeds seeds/u18a_f1_c32.seeds    # U18a FL3
./famenum --fam 5,2,xyxyxyxyxYXYXY,1,-1,0,1 --cap 28 --out f3_A_c28.seeds; ./famenum --fam 7,2,xxxyxxxyxxxyxxxyxYXX,0,1,1,-3 --cap 32 --out f3_B_c32.seeds  # 4 min + 18 min
./fl3 --ref "1,-3,0,-1;-1,0,-1,1;-1,0,0,-1" --wl 16 --ulen 20 --nmax 6 --primes $P61 --show 1000000 f3_A_c28.seeds f3_B_c32.seeds   # F3 FL2 (4 min)
# halves, SL(2,p) and low index:
python3 $E/round32_bridge3_halves.py split CANDFILE halves.txt
./sl2sep --pmin 67 --pmax 131 halves.txt > h.sl2
echo 'INFILE:="halves.txt";; OUTFILE:="h.sep";; NMAX:=11;; Read("experiments/round31_bridge2_sepgroup.g");' | gap -q -o 2g
python3 $E/round32_bridge3_halves.py status CANDFILE h.sl2 h.sep --open open.txt
```

(U₁₈ᵃ, V20a, V20b, V20c, V22 seeds come from `results/round30_bridgelemma_seeds.tar.gz`. Calibration seeds: `famenum --fam SPEC --cap C` with the specs, from `round31_bridge2_famspec.py`, E72 `3,2,XyxxyxyxyxxyXYXYXYXXYXYXXYXYXY,-1,1,0,1` and `4,3,yxxyxxyXYXYX,-1,2,3,-5`; E117 `5,2,XXXYXXXYXXXYXXXYXXYXXYXXYXXYXXY,-1,2,0,1` and `5,4,yXyXyxYxYx,0,1,-1,-1`; E301 `7,2,XXXXYXXXXYXXXXYXXXXYXXXYXXXYXXXYXXXYXXXY,-1,3,0,1` and `5,4,yXyXyXyxYxYxYx,0,1,-1,-1`; E363 `4,3,yXyXyXyXyXyxYxYxYxYxYx,0,1,-1,-1` and `11,2,XXXXXXYXXXXXXYXXXXXXYXXXXXYXXXXXYXXXXXYXXXXXY,-1,5,0,1`; F(10,7,2,1) `17,2,yxxxxxxxyxYx,1,-7,0,1` and `3,2,yxyxyxyxyxyxyxyxyxyxYXYXYXYXYXYXYx,0,1,1,-1`; caps as in the table of §3.2. Calibration runs: `--ref "-1,-1,0,1;-1,0,0,-1;1,0,0,1;1,1,0,-1"` (F(10,7,2,1): the D₆ reference of F₃) `--nmax 6 --primes 5,...,19 --decide 22..24 --budget 20000`, FL3 runs add `--fl3 18 --fl3wl 14 --fl3budget 3000` (E72) or `--fl3 22 --fl3wl 16 --fl3budget 3000` (F(10,7,2,1)); then `round31_bridge2_check.py chains` on the output.)

## 6. Leads for Round 33

1. **Decide the 63 open candidates**: 25 of V20b (λ = 19) and 15 of V22 (λ = 21), with Baumslag–Solitar-like frozen relators, and 23 of F₃ (λ = 16), with 9 short frozen relators such as x⁴yx⁻²yxy² (lists via `round32_bridge3_halves.py status … --open`). Finite quotients (S_n ≤ 6, SL(2,p) up to 113–199, transitive index ≤ 11, for F₃ ≤ 12) do not separate them. Two directions: a positive decision (both halves conjugate, by a frozen-path search such as `round32_bridge3_frozen.cpp` at larger L) would give a verified chain with h ∉ D, i.e. Ŝ infinite for that class; a negative decision needs Britton's lemma in the HNN splitting of G_W (the relators have the shape x^a y x^{−b} y^{±k} …), or index 12–16 / other quotient families.
2. **Validate the family-length-3 enumerator on E72**: its known bridge (o11 → o9 → o14) is of family length 3, but o14 is not a partner class at teleport caps ≤ 25. Teleport T(2,3) and T(3,4) at cap 27–28 (≈ 25 min each with `famenum`), then `--fl3` at λ = 14, ℓ = 15. Until a known FL3 bridge is re-found, FL3 "no candidate survives" statements rest on the E59 positive control only. E334 was not run.
3. **Scale family length 2**: U₁₈ᵃ at λ = 20 (22,485 candidates at ℓ = 22 with p ≤ 31 only; the p ≤ 61 exact-trace filter will cut this), V20b at λ = 21 (93,704 candidates at p ≤ 31), F₃ beyond §2.7. The bottleneck is GAP low index on many halves; doing transitive permutation representations of index ≤ 9 inside the C++ filter (precomputed by GAP once per frozen relator, as `--lis` in Round 31) would remove it.
