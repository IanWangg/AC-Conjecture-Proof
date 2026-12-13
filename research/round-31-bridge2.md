# Round 31, track `bridge2`: family-length-2 bridges (exact test) for U₁₈ᵃ and V20a

2026-12-13. **No disproof is claimed.** Nothing below shows that Ŝ(U) is finite for any candidate; every "no bridge" statement is for an explicitly bounded set of chains.

Notation as in research/round-30-bridgelemma.md (Theorem T, Lemma D, frames, D = Stab(𝔗₀)) and research/round-28-finiteness.md. Frames are taken modulo ±I; a frame ratio h outside D proves Ŝ(U) infinite (D has order 12 for U₁₈ᵃ, V20a; order 4 for the G_k).

## 0. Summary

| # | Statement | Label |
|---|---|---|
| 1 | **A family-length-2 bridge test** (design of R30 §6.1, implemented): middle states M = (u, W_d) with W_d the canonical representative of a non-torus teleport-partner class d and u = α(W_c) in the Aut-orbit of a class c; chain (t₁, W_d) →[W_d frozen]→ M →[u frozen]→ α(t₂, W_c); h = F₁ μ(α) F₂⁻¹ ∈ Ŝ(U). Necessary filters: unimodularity; equal conjugacy invariants under all non-abelian transitive S_n-representations (n ≤ 6), all irreducible SL(2,p)-representations (p ≤ 19, trace triples) and all low-index representations of G_W (index ≤ 8–10, GAP) of the two one-relator groups involved. Exact decision: explicit frozen paths (positive) or a separating representation (negative). | method; code `experiments/round31_bridge2_fl2.cpp` |
| 2 | **Positive controls: the test finds and exactly verifies the bridges of G₃ = E59, G₄ = E120, G₅ = E209**, each of family length 2, with middle state = the pair of hubs (k,2), (k,3) and frozen paths of 2–5 moves per half. Frame ratios: E59 h = [[1,1],[−1,−2]] (4 chains), E120 h = [[1,1],[1,0]] (12 chains), E209 h = [[1,1],[−1,−2]] (12 chains) and their inverses; these are (up to ±I) exactly the certified escape matrices of R28 (E59, E120) and R30 (E209). | **computed** (fl2 with explicit paths) + **independent re-check** of every path, α and h (`round31_bridge2_check.py chains`: 4/4, 12/12, 12/12) |
| 2b | Hence E120's and E209's bridges have family length 2 (R30 §2.4 had described the escape found first by the teleport closure of E120 as family length 3). The G_k mechanism is uniform for k = 3, 4, 5: (T(3,4) relator, hub (k,3)) → (hub (k,2), hub (k,3)) → (hub (k,2), T(3,4) relator). | **computed** (k ≤ 5); uniformity for all k **conjectured** |
| 3 | **V20a: no family-length-2 bridge** among the chains with: end states A, B teleport states of the two 𝔗₀ families (f0 states of literal length ≤ 30, f1 ≤ 32), non-torus partners of Whitehead length ≤ 19 (69 classes), middle relator |u| ≤ 31 in the frame where the other middle relator is Whitehead-minimal. 82,154 unimodular (u, W_d) pairs; 188 pass all filters, and all 300 resulting chains have h ∈ D; **0 candidates**. Since the filters are necessary conditions, no chain in this set has h ∉ D. | **computed** (single implementation; finite, bounded) |
| 4 | **U₁₈ᵃ, partners of Whitehead length ≤ 16** (55 classes; f0 ≤ 30, f1 ≤ 32), |u| ≤ 16: 4 candidates survive the filters; **all 4 are refuted** by explicit transitive representations of G_{W_d} of degree 12–13 (u and t₁ of different cycle types; Lemma D(a)). | **proved** per candidate (certificates, independent re-check 4/4) |
| 5 | **U₁₈ᵃ, partners of Whitehead length ≤ 18** (313 classes), |u| ≤ 20 / 24: 563 / 1412 candidates (h ∉ D) survive the filters; the frozen search (|s| ≤ 24) connects **no** half of any candidate. Exact refutation by transitive representations of index ≤ 11 of the first halves was stopped (time) after 551 of the 1348 distinct first halves: 559 of the 1412 candidates are refuted (526 certificates, all re-checked), 26 have a first half that no representation of index ≤ 11 separates, 827 are untested. The 853 unrefuted candidates are **open** (not refuted, not verified). | **computed** / partially **proved** (certificates) / rest **open** |
| 6 | The B′ search (free moves inside frozen torus families, bounded non-torus height) was **not run** this round (time). | not done |
| 7 | (B) and finiteness of Ŝ(U) for U₁₈ᵃ, V20a, V20b, V20c, V22. | **open** |

## 1. The test

### 1.1 Chains of family length 2

Let A = (t₁, w₁) and B = (t₂, v) be states of the Aut-orbits of 𝔗₀ families with non-torus partners and teleport frames F_A, F_B (Theorem T). Normalise w₁ to the canonical representative W_d of its Aut-class (Whitehead-minimal, least cyclic word over the minimal level set with signed permutations) by β, and v to W_c by β′. In these frames A = (t̂₁, W_d) with frame F₁ = F_A μ(β)⁻¹ and B = (t̂₂, W_c) with frame F₂ = F_B μ(β′)⁻¹.

A *middle state* is M = (u, W_d) with u = α(W_c). The chain

(t̂₁, W_d) →[W_d frozen]→ M = (u, W_d) →[u frozen]→ (u, α(t̂₂)) = α(B)

exists iff (Lemma D(a), twice)
- (C1) u ~ t̂₁^{±1} in G_{W_d} = ⟨x, y | W_d⟩, and
- (C2) W_d ~ α(t̂₂)^{±1} in G_u, equivalently α⁻¹(W_d) ~ t̂₂^{±1} in G_{W_c}.

Then M has the frames F₁ and F₂ μ(α)⁻¹, so h = F₁ μ(α) F₂⁻¹ ∈ Ŝ(U) (**proved**: frames of one state differ by left multiplication by Ŝ(U); R30 conventions). If h ∉ D, Ŝ(U) is infinite.

Every family-length-2 chain has this form up to an automorphism (choose the frame in which the frozen relator of the first family is canonical); different choices of β, β′, α differ by the stabilisers Stab(W_c), Stab(W_d), and the lists P_c of torus partners are closed under Stab(W_c) (level-set cycles), so one α per u suffices (**proved**, §1 of the code header).

### 1.2 Enumeration (what is exhausted)

- Classes: every non-torus partner occurring in the teleport seed files (R30 famenum output: all states of the family's Aut-orbit with literal length ≤ cap, up to signed permutations), with Whitehead length ≤ λ (`--wl`).
- P_c: the torus partners of W_c from those seeds, transported to W_c's frame and closed under Stab(W_c); deduplicated modulo D·F.
- u: all elements of the Aut-orbit of each class with |u| ≤ ℓ (`--ulen`), by a length-bounded Whitehead breadth-first search from W_c. By Whitehead peak reduction (rank 2: the four maps x→xy^{±1}, y→yx^{±1} and the signed permutations) this reaches every orbit element of length ≤ ℓ.
- W_d: every class representative with WL ≤ λ.

So the exhausted set is: all family-length-2 chains whose end states are teleport states inside the seed caps, whose two frozen relators have Whitehead length ≤ λ, and whose middle relator u has length ≤ ℓ in the frame where W_d is canonical. Chains with longer frozen relators, longer u, or end states outside the teleport caps are not covered.

### 1.3 Filters (necessary conditions) and exact decision

- (C0) det(ab(u), ab(W_d)) = ±1.
- (C1′) For every non-abelian representation ρ of G_{W_d} in the list, ρ(u) and ρ(t̂₁) have the same conjugacy invariant: cycle type (permutation representations) or ±trace (SL(2,p), with ±I distinguished from unipotents). Conjugate or inverse elements have equal invariants. Abelian representations are skipped: they factor through G^{ab} ≅ ℤ, where both elements map to ±1 (R30 §6.1(b)).
- (C2′) The same for G_{W_c}, applied to α⁻¹(W_d) and t̂₂, implemented with the representations ρ∘α⁻¹ of G_u, carried along the Whitehead search.
- Representation lists: transitive non-abelian pairs in S_n (n = 3..6, up to simultaneous conjugacy), irreducible trace triples in SL(2,p), p ∈ {5, 7, 11, 13, 17, 19} (one pair per triple with tr[X,Y] ≠ 2), and the low-index subgroups of each G_W (GAP `LowIndexSubgroupsFpGroup`, index ≤ 10 for U₁₈ᵃ classes of WL ≤ 16, E120 and V20a; ≤ 8 for U₁₈ᵃ classes of WL 17–18). The low-index representations are essential: S_n (n ≤ 7) and SL(2,p) alone left 352 U₁₈ᵃ candidates at λ = ℓ = 16; with index ≤ 10 four remain.
- Exact positive decision: bidirectional search in the frozen family (moves s → cyc(rot(s)·rot(w^{±1})), |s| ≤ L) for each half. A path is a proof of the half.
- Exact negative decision: a transitive representation of G_W (GAP, `round31_bridge2_sep.g` / `round31_bridge2_sepgroup.g`) separating the two elements.

## 2. Positive controls (computed; independent re-check)

Output: `results/round31_bridge2_calibration.txt`.

| class | seeds (R30 / new) | bounds | unimodular pairs / pass filters | chains with h ∈ D | candidates | **verified** (explicit paths) | h of verified chains |
|---|---|---|---|---|---|---|---|
| G₃ = E59 | f0, f1 cap 20 | λ = 12, ℓ = 12 | 744 / 224 | 44 | 306 | **4** | [[1,1],[−1,−2]] ×2, inverse ×2 |
| G₄ = E120 | f0, f1 cap 25 | λ = 14, ℓ = 16 | 4468 / 47 | 35 | 34 | **12** | [[0,1],[1,−1]] ×6, [[1,1],[1,0]] ×6 |
| G₅ = E209 | new: f0 (T(3,4)), f1 (T(2,9)) cap 27 (322 + 28 lines) | λ = 16, ℓ = 17 | 4965 / 254 | 84 | 276 | **12** | [[1,1],[−1,−2]] ×6, [[2,1],[−1,−1]] ×6 |

- E59's chain: (xyxYYYxYYY, W_d = xxxyXXYYY) → M = (XXXYxxyy, xxxyXXYYY) → (XXXYxxyy, α(t₂)), 2 + 3 moves; W_d is the hub (3,3) and u = ι(hub (3,2)). h = [[1,1],[−1,−2]] = −[[−1,−1],[1,2]], R28's certified escape matrix.
- E120: e.g. W_d = xxxxyXXXYY (hub (4,2)), u = XXXXYxxxyyy (ι of hub (4,3)), 3 + 2 moves, h = [[1,1],[1,0]] = −R28's [[−1,−1],[−1,0]].
- E209: e.g. W_d = xxxxxyXXXXYY (hub (5,2)), u = XXXXXYxxxxyyy (ι of hub (5,3)), 3 + 2 moves, h = [[2,1],[−1,−1]] = R30's [[−1,−1],[1,2]]⁻¹ up to sign.
- Re-check: `python3 experiments/round31_bridge2_check.py chains FILE` (written separately) recomputes α(W_c), α(t₂), μ(α), h and checks every path step as an elementary move: 4/4, 12/12, 12/12 OK.
- Together with Theorem T (teleport frames of the end states) each verified chain proves h ∈ Ŝ. For these classes this only re-proves known eliminations; the point is that the test sees the known bridges at small bounds (λ ≤ 16, |u| ≤ 17, teleport caps ≤ 27).
- Most candidates of the controls stay undecided by the frozen search (302, 22, 264); finite quotients are weak in their BS-like groups (R30 §4.4). They do not matter for the controls.

## 3. V20a (computed)

Output: `results/round31_bridge2_v20a.txt`. Seeds: R30 `v20a_f0_c30`, `v20a_f1_c32`. Classes: WL 15:3, 16:2, 17:6, 18:19, 19:39 (69); low-index representations of index ≤ 10 (2018 non-abelian).

| ℓ = max \|u\| | orbit elements | unimodular (u, W_d) | pass C1′ | pass C1′+C2′ | chains, h ∈ D | candidates h ∉ D |
|---|---|---|---|---|---|---|
| 21 | 1336 | 18,568 | 252 | 181 | 293 | **0** |
| 23 | 2232 | 31,338 | 275 | 186 | 298 | **0** |
| 25 | 3368 | 46,598 | 297 | 187 | 299 | **0** |
| 29 | 5472 | 69,670 | 318 | 188 | 300 | **0** |
| 31 | 6648 | 82,154 | 328 | 188 | 300 | **0** |

So no family-length-2 chain of V20a in the set of §1.2 with λ = 19, ℓ = 31, teleport caps 30/32 has a frame ratio outside D (**computed**; it rests on one implementation, and "no candidate" has no certificate to re-check). In the controls the corresponding bounds were λ ≤ 16, ℓ ≤ 17. The 300 surviving consistent chains are not decided (they are irrelevant for Ŝ).

## 4. U₁₈ᵃ

Output: `results/round31_bridge2_u18a.txt`; certificates `certificates/round31_bridge2_sep_u18a.txt`.

- λ = 16 (55 classes: WL 13:3, 14:6, 15:22, 16:24), ℓ = 16, low-index ≤ 10: 3144 unimodular pairs, 191 pass C1′, 82 pass both, 102 consistent chains, **4 candidates**; three have c = d and t₁ = t₂ (u = α(W_c) with α one Whitehead move, up to the swap), the R30 "hidden symmetry" shape; the fourth joins two different classes (WL 13 and 15). All 4 are refuted by transitive representations of G_W of degree 12 and 13 (**proved** per candidate; re-check 4/4).
- λ = 18 (313 classes, adding WL 17:87, 18:171; low-index ≤ 8 for these): ℓ = 20: 214,169 unimodular pairs, 1281 pass, 956 consistent, **563 candidates**; ℓ = 24: 523,789 / 2182 / 1143 / **1412 candidates**. The frozen search (|s| ≤ 24, 20,000 states per side) connects no half of any candidate. The 1412 candidates have 1348 distinct first halves (86 frozen relators W_d) and 1334 distinct second halves.
- Separation of the first halves (W_d frozen: u against t̂₁^{±1} in G_{W_d}) by all transitive representations of index ≤ 11 (GAP `round31_bridge2_sepgroup.g`), stopped by the time budget after 551 of the 1348 first halves (31 of the 86 frozen relators): 526 separated (degrees 9: 299, 10: 94, 11: 133; `round31_bridge2_check.py sep`: 526 valid, 0 invalid), 25 not separated at index ≤ 11. Effect on the candidates: ℓ = 24: **559 of 1412 refuted** (proved), 26 with an unseparated first half (their second halves are untested), 827 untested; ℓ = 20: 200 of 563 refuted, 5 unseparated, 358 untested. A candidate is refuted as soon as one half is separated. The unseparated first halves, with the h of their candidates, are listed in `results/round31_bridge2_u18a.txt`; their frozen relators are 7 words, among them x⁷yx⁻³y⁻¹xy³ (8 lines) and x⁶yxy⁻³x⁻²y⁻¹ (10 lines); larger index, SL(2,p) for larger p, or a Britton argument is needed for them.
  - *Coordinator note.* The 4 candidates of the ℓ = 16 run also occur among the 1412 candidates of the ℓ = 24 run, and part 1 of the certificate file refutes them. Counting both parts, 563 of the 1412 candidates have a certified refutation (559 + 4); a coordinator script reproduces both counts from the certificate file and the candidate list.

## 5. What this does and does not show

- The test is exact in what it reports: verified chains are proofs (with Theorem T for the end states), separations are proofs, and zero candidates within the bounds means no chain with h ∉ D exists within the bounds.
- In all three G_k controls the family-length-2 bridge is visible at small bounds; for V20a no chain with h ∉ D exists at much larger bounds (λ = 19, |u| ≤ 31). For U₁₈ᵃ at λ ≤ 16 all candidates are refuted; at λ = 18 many candidates remain open.
- This is **not** evidence of finiteness in any proved sense: bridges of family length ≥ 3, frozen relators of WL > 19, middle relators longer than ℓ, and end states outside the teleport caps are not covered. In the G_k the two bridge relators are hubs that are partners of T(3,4) relators at base + 2. In U₁₈ᵃ the only hub family known to touch a 𝔗₀ family is that of x⁸y⁻²x⁻¹y³, next to T(2,9) at state length 31 = base + 13 (R30 §3), so its partner appears only in the f1 seeds (cap 32); a second hub family, as the G_k template needs, has not been seen up to the caps.

## 6. Leads for Round 32

1. **Finish U₁₈ᵃ at λ = 18 and push both candidates to λ = 20–22** with teleport caps f0 32 / f1 34, and run V20b, V20c, V22 (seeds at cap 28 exist). Use low-index representations of index 12–14 and SL(2,p) for p ≤ 31 only on candidates (the bulk filter at index 8 is enough to cut 10⁵ pairs to 10³). Any verified chain with h ∉ D must then be turned into a full certificate (explicit frozen paths in the torus families from U to the end states).
2. **Family length 3 and the B′ search.** Extend fl2 to two middle states (chains through three non-torus families, as in the R30 anatomy of E120), and run the B′ search (teleport seeds, expansion only of non-torus states up to base + K′, exact key test at every re-entry) calibrated on G₃–G₆ and H₃–H₅.
3. **Uniform G_k bridge.** For k = 3, 4, 5 the bridge is exactly (T(3,4) relator, hub (k,3)) → (hub (k,2), hub (k,3)) → (hub (k,2), T(3,4) relator) with 2–5 moves per half. Writing these paths uniformly in k would prove Ŝ(G_k) infinite for every k (hubs track). For U₁₈ᵃ/V20a the analogue would be a pair of hub families both adjacent to the T(2,9) family; the hub x⁸y⁻²x⁻¹y³ (R30 §3, state length 31) and its neighbours x⁸y^{−b}x⁻¹y^{b+1} should be tested directly as middle states, with teleport caps 34–36 (Ḡ-guided enumerator).

## 7. Files

- `experiments/round31_bridge2_fl2.cpp`: the family-length-2 test (classes, stabiliser closure, S_n / SL(2,p) / low-index filters, Whitehead orbit search with transported representations, frozen-path decision, path output).
- `experiments/round31_bridge2_lis.g`: low-index (transitive) representations of G_W for a list of class words.
- `experiments/round31_bridge2_sep.g`, `experiments/round31_bridge2_sepgroup.g`: separation of u from t^{±1} in G_W by low-index representations (per line / grouped by W).
- `experiments/round31_bridge2_check.py`: independent re-check of separation certificates and of verified chains.
- `experiments/round31_bridge2_famspec.py`: torus-family specifications of a source pair (for famenum).
- `results/round31_bridge2_calibration.txt`, `results/round31_bridge2_v20a.txt`, `results/round31_bridge2_u18a.txt`, `results/round31_bridge2_g5_seeds_c27.txt`.
- `certificates/round31_bridge2_sep_u18a.txt`: separating representations for U₁₈ᵃ candidates.

## 8. Reproduction

```
S=scratch; E=experiments
g++ -O2 -march=native -std=c++17 -o $S/fl2 $E/round31_bridge2_fl2.cpp
g++ -O2 -march=native -std=c++17 -o $S/famenum $E/round30_bridgelemma_famenum.cpp
tar xzf results/round30_bridgelemma_seeds.tar.gz -C $S/seeds
# controls
$S/fl2 --ref "1,1,0,-1;-1,0,0,-1" --wl 12 --ulen 12 --nmax 6 --primes 5,7,11,13 --show 0 --decide 20 --budget 100000 seeds/e59_f0_c20.seeds seeds/e59_f1_c20.seeds > e59.txt
python3 $E/round31_bridge2_check.py chains e59.txt
python3 $E/round31_bridge2_famspec.py xYxYxYYYYY xxxxxYXXXXY      # prints the two G5 family specs used below
$S/famenum --fam "4,3,yXyXyXyXyxYxYxYxYx,0,1,-1,-1" --cap 27 --out g5_f0_c27.seeds
$S/famenum --fam "9,2,XXXXXYXXXXXYXXXXXYXXXXYXXXXYXXXXYXXXXY,-1,4,0,1" --cap 27 --out g5_f1_c27.seeds
$S/fl2 --ref "-1,-1,0,1;-1,0,0,-1;1,0,0,1;1,1,0,-1" --wl 16 --ulen 17 --nmax 6 --primes 5,7,11,13,17,19 --show 0 --decide 24 --budget 50000 g5_f0_c27.seeds g5_f1_c27.seeds
# low-index representations, then a run (V20a shown; U18a: ref "1,-1,0,-1;-1,0,-3,1", seeds u18a_f0_c30 u18a_f1_c32)
$S/fl2 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --wl 19 --ulen 31 --dumpclasses v20a.cls seeds/v20a_f0_c30.seeds seeds/v20a_f1_c32.seeds
echo 'INFILE:="v20a.cls";; OUTFILE:="v20a.lis";; NMAX:=10;; Read("experiments/round31_bridge2_lis.g");' | gap -q -o 2g
$S/fl2 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --wl 19 --ulen 31 --nmax 6 --primes 5,7,11,13,17,19 --lis v20a.lis --show 100000 --decide 24 --budget 20000 seeds/v20a_f0_c30.seeds seeds/v20a_f1_c32.seeds
# separation of candidate halves ("W u t" per line), then the independent check
echo 'INFILE:="h1.txt";; OUTFILE:="h1.sep";; NMAX:=11;; Read("experiments/round31_bridge2_sepgroup.g");' | gap -q -o 2g
python3 $E/round31_bridge2_check.py sep h1.sep
```
Every heavy step was run under `nice -n 10` and `ulimit -v 3000000`.
