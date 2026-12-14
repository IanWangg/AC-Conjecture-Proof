# Round 34 — track `e562`: E562 is one member of an infinite family E(n); torus layers, bridges and the stable side give no escape; the census to length 32 adds E(5), E(6), E(7)

2026-12-13. Track `e562` of the Round 34 plan. Conventions, the disproof standard and the labels (**Lean**, **proved**, **computed**, **conjectured**, **heuristic**, **external**, **open**) are those of the [Round 24 plan](round-24-plan.md). Notation as in Rounds 24–33: Ŝ(U) = μ({σ ∈ Aut F₂ : σU ~AC U}) ⊆ GL₂(ℤ); capitals are inverses; quadruples (a,b,c,d) = [[a,b],[c,d]].

**No disproof is claimed.** Nothing below shows that Ŝ(E562) is finite. Every statement about escapes is a computed bound (finite caps, finite word lengths), not finiteness.

## 0. Results at a glance

| # | statement | label |
|---|---|---|
| 1 | **E562 is E(4) in an infinite family** E(n) = (xⁿ y x^{1−n} y, W), W = x y x⁻¹ y⁻³ x⁻¹ y⁻³ x⁻¹ y x y³ (a fixed T(2,5) relator); the first relator is T(2,2n−1). E562's Aut-canonical form is (x⁴yx⁻³y, W). | canonical form **computed** (R27 canonicaliser); the instance n = 4 **Lean** `E562_words`, `E562_DE` |
| 2 | **Uniform order-12 group**: for every n ≥ 1, the 12 matrices of D = ⟨ρ_E, ρ_W, −I⟩, ρ_E = (1,−1,0,−1), ρ_W = (−2,1,−3,2), lie in Ŝ(E(n)); tr(ρ_Eρ_W) = −1. Both second T(2,·) junctions exist for every n (partner reflections (1,0,3,−1)). | **Lean** `DE_le_mu_stab`, `trace_rhoE_rhoW`, `second_junctions`, `rhoE_frozen`, `rhoW_frozen` |
| 3 | **Non-triviality for 5 ∣ 2n−1**: then F₂/⟨⟨E(n)⟩⟩ has a non-trivial homomorphism to A₆ (x ↦ (1 4 2 5 3), y ↦ (0 2 4 5 1)), so E(n) is not AC-trivial and not a candidate. | **Lean** `E_nontrivial`, `E3_nontrivial`, `E8_nontrivial` |
| 4 | **Reduction**: z = x^{2n−1} is central and G^ab = 1, so E(n) presents the trivial group iff P_n = ⟨b,a ∣ b^{2n−1}, a², W(b⁻², ba)⟩ = 1, a fixed one-relator product K = ⟨b,a ∣ a², W(b⁻²,ba)⟩ modulo b^{2n−1}. | **proved** (§7) |
| 5 | E(n) presents the trivial group for n = 2, 4–7, 9–12, 14–17, 19–22, 24 (all n ≤ 24 with 5 ∤ 2n−1). Conjecture: iff 5 ∤ 2n−1. | **computed** (GAP, P_n); **conjectured** in general |
| 6 | **Torus layers of E562**: exactly two T(2,·) partner slopes per base family, all in D; no T(m,·) junction (m ≥ 3); no primitive junction; two independent engines agree. The T(2,·)-skeleton is the Γ-orbit of the two base families, Γ = ⟨ρ_A, ρ_B⟩ ≅ S₃, with D = ⟨Γ, −I⟩ of order 12. | **computed** (exact by R28 Theorem A / R29 Theorem A_m); closure **proved** from these exact lists (R29 Theorem 3.3 argument) |
| 7 | **(E_n)** (the analogue of R29's (E_c)): for n = 4–7 and 9–12 both families of E(n) have exactly two T(2,·) junction partners at every length, with the same reflection pattern (all in D); no T(m,·) junction (m ≥ 3) for n = 5, 6 (and for E(7)'s T(2,13) family). | **computed** (exact) for these n; **conjectured** for all n ≥ 4 |
| 8 | **Bridges, FL1** (Lemma D): 8190 seeds (teleports + all closure orbits to length 37), 32,376 partners: 0 bridge candidates. | **computed** |
| 9 | **Bridges, open-end closure**: teleports (depth 4), ck37 seeds (depth 3), ck40 seeds (WL ≤ 32, L 32, depth 3, stopped at 200,000 nodes): 203,053 + 389 T(2,·) end states, every reflection in D, 0 coincidences outside D, 0 T(m,n) end states. | **computed** (bounds) |
| 10 | **FL1-open** (end words ≤ 30, partner WL ≤ 27, frozen runs of any length): 1690 partner classes, 206,709 det ±1 pairs, **570 OPEN1 halves; all 570 refuted** (540 permutation certificates of degree ≤ 12, 30 SL(2,p) certificates, p ≤ 199; checkers: 540 + 30 valid, 0 invalid). Two relators have very few permutation quotients up to degree 10 (one of them only the cyclic ones) and no SL(2,p) quotient; degree 11 and 12 representations separate their halves. So E562 has no family-length-1 import of this size, whatever the length of the frozen run. | filter **computed**; refutations **proved** per half (certificates) |
| 11 | **Stable side**: certified special spine of E562 (Round 31 construction and certifier): V = 29, F = 30, χ = 1, H = 0, tw = 10. Round 33's engine reduces it by 97 Matveev moves to a 20-vertex spine (tw 8); every move re-checked in both directions, both ends certified. Z_Fib5 = 2 and Z_Ver7 = 1 on it: the B³ values. | **computed** |
| 12 | **Census, total length 29–32**, plus a re-test of Round 32's 25–28 census (T(2,·) only, no T(p,p+1)): the new order-12 trivial-group classes outside the F family are exactly **E(5)** (27), **E(6)** (29), **E(7)** (31); E(5) was missed in Round 32's census by a failed coset enumeration. | **computed** |
| 13 | **Closed searches**: E(5) closed to cap 48 (base+21; 339,993 orbits), E(6) and E(7) to cap 52 (§6): no escape, nothing outside D, group finite (12). | **computed** (bounds, not finiteness) |
| 14 | **Bridges for E(5), E(6), E(7)**: open-end frozen closure (WL ≤ 30, L 32, depth 5, seeds = all closure orbits to base+12): 3909 / 841 / 179 T(2,·) end states, all in D, 0 T(m,n) end states, 0 coincidences outside D; FL1 double partners: 1342 seeds, 5254 partners, 0 bridge candidates. | **computed** (bounds) |

No escape, no elimination, no disproof.

## 1. The family E(n)

E562 = (x⁴y⁻¹x⁻³y⁻¹, xyx⁻¹y³x⁻¹yxy⁻³xy⁻³) (Round 32/33 form) has the Aut-canonical form (xxxxyXXXy, xyXYYYXYYYXyxyyy) = (x⁴yx⁻³y, W). Its first relator is x⁴yx⁻³y = x⁷(x⁻³y)², a T(2,7) relator of the two-syllable shape of R28/R29. Replacing 4 by n gives

  **E(n) = (xⁿ y x^{1−n} y, W)**, xⁿyx^{1−n}y = x^{2n−1}(x^{1−n}y)² (type T(2,2n−1)), W fixed (type T(2,5)).

- Hidden reflections. For every n the hidden reflection of xⁿyx^{1−n}y is ρ_E with μ(ρ_E) = (1,−1,0,−1), independent of n (R27 `twist_hidden_mem_stab`). The hidden reflection of W is ρ_W = θβ₅θ⁻¹ with θ: x ↦ xy³, y ↦ y⁻³x⁻¹y⁻³x⁻¹y (θ(x⁵y²) = k W⁻¹ k⁻¹, k = yxy³); μ(ρ_W) = (−2,1,−3,2). The product has trace −1 (order 3 mod ±I). With ι = −I they generate D (12 elements), the same group for every n. **Lean** (§3).
- E(n) is the E562-analogue of R29's F family F_c = (x⁴yXy, y^{c+1}xY^cx): there the T(2,5) relator is fixed and the other relator varies; here the T(2,5) relator W is fixed and the two-syllable relator varies. E(n) is not in the F family (W is not a two-syllable word).
- Members of small length: E(2) (21; contains T(2,3) = T(p,p+1), excluded), E(3) (23; non-trivial group, Lean), **E(4) = E562 (25)**, E(5) (27), E(6) (29), E(7) (31), E(8) (33; non-trivial group, Lean), E(9) (35), …; |E(n)| = 2n + 17.

## 2. Torus layers

Families of E562 (results/round34_e562_families.fam, Round 33 frame): f0 = T(2,7) base family (L = 22, H₀ = 38), f1 = T(2,5) base family (L = 34, H₀ = 42). All outputs: `results/round34_e562_torus_layers.txt`.

- **T(2,·) junctions** (R28 Theorem A, exact at every length; `round28_finiteness_gsol.py`): f0 has Ḡ-solutions at (10, ±3) only, with partner slopes (10,3) (reflection (−2,−1,3,2) = ρ_B) and (11,3) ((1,0,−3,−1) = ρ_Aρ_Bρ_A); f1 has (7, ±3) only, partners (7,3) ((1,0,−3,−1)) and (8,3) ((1,1,0,−1) = ρ_A). All four in D; 0 cusp classes. **computed** (exact).
- **T(m,·) junctions, m ≥ 3** (R29 Theorem A_m; `round29_bridges_tmsol.py`): 0 Ḡ-solutions (f0: m = 3–13, f1: m = 3–19). Primitive / proper-power junctions (`round29_bridges_primcheck.py`): none. **computed** (exact).
- **Second engine** (`round29_bridges_mslopes.cpp`, H ≥ H₀, depth 2, 8 partner words verified to length 2000): 12 partner slopes, 0 outside D, 0 primitive, 0 new families, ESCAPES 0; every T(2,·) partner family is the other base family, with frame ratio in D. **computed**.
- **Skeleton closure.** As in R29 Theorem 3.3 (whose proof uses only the two-partner structure): the T(2,·)-skeleton of E562 is Γ·{f0, f1}, Γ = ⟨ρ_A, ρ_B⟩ ≅ S₃ (ρ_Aρ_Bρ_A = ρ_Bρ_Aρ_B = (1,0,−3,−1)), and all its hidden reflections and frame comparisons lie in D = ⟨Γ, −I⟩ (order 12, equal to Round 33's REF). **proved** given the exact junction lists above.
- **(E_n), n = 4–7 and 9–12** (canonical frame, D the same for all n; family data from small closures and `r26junc`): the T(2,2n−1) family (L = 22) has partner slopes (3n−2, 3) with reflection (−2,1,−3,2) = ρ_W and (3n−1, 3) with reflection (1,0,3,−1); the T(2,5) family (L = 12n−14) has partner slopes (7,3) and (8,3) with reflections ρ_E = (1,−1,0,−1) and (1,0,3,−1) (which slope carries which depends on the frame representative of the family). 0 cusp classes. H₀ = (38,42), (49,57), (60,72), (71,87) for n = 4,…,7. No T(m,·) junction, m ≥ 3, and no primitive junction for n = 5, 6 (for n = 7 the T(m,·) run on the T(2,5) family, L = 70, did not finish in 900 s). **computed** (exact); the uniform statement for all n is **conjectured** (it is the analogue of R29's (E_c)). The existence half is **Lean** for all n (`second_junctions`).

## 3. Lean

`lean/ACResearch/Round34/E562Family.lean` (imports `Round24/Chirality.lean` and Mathlib; local copies of R27 `TwistedSlopes` lemmas as in `Round29/FamilyF.lean`). Compiled with `lake env lean` (14 s); no `sorry`, no `native_decide`; `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for every theorem (`E562_words`: `[propext, Quot.sound]`). Log: `results/round34_e562_lean.txt`.

| theorem | statement |
|---|---|
| `rhoE_mem`, `matOf_rhoE` | ρ_E ∈ stab(relE k, relW), μ = (1,−1,0,−1), every k (E(n), n = k+1) |
| `rhoW_mem`, `matOf_rhoW` | ρ_W ∈ stab(r, relW) for every r, μ = (−2,1,−3,2) |
| `iota_mem`, `matOf_iota` | ι ∈ stab(relE k, relW), μ = −I |
| `trace_rhoE_rhoW` | tr μ(ρ_Eρ_W) = −1 |
| `DE_closed`, `DE_le_mu_stab` | the 12-element list DE is closed under products, and DE ⊆ Ŝ(E(n)) for every n |
| `rhoE_frozen`, `rhoW_frozen`, `second_junctions` | (relE k, ρ_E(W)) and (ρ_W(relE k), W) are one frozen move from E(n); partner reflections (1,0,3,−1) |
| `E_nontrivial` (+ `E3_nontrivial`, `E8_nontrivial`) | k % 5 = 2 (i.e. 5 ∣ 2n−1) ⟹ ⟨⟨E(n)⟩⟩ ≠ F₂ |
| `E562_words`, `E562_DE` | the instance n = 4 |

By maximality of D (R24/R28), DE ⊆ Ŝ(E(n)) means Ŝ(E(n)) is D or infinite; R28 Theorem 1.1 applies (D contains elements of order 3 and 6).

## 4. Bridge tests on E562

All runs in the Round 33 frame with REF = D; outputs and commands in `results/round34_e562_bridges.txt`. Seeds: the 68 Theorem-T teleports of Round 33 (famenum caps 30/29), and every orbit of canonical length ≤ 37 (4061 orbits, "ck37") or ≤ 40 (54,796 orbits, "ck40") of Round 33's closed cap-44 closure, read from its checkpoint by `experiments/round34_e562_ckptseeds.py` (two orientations per orbit; the seed reflections re-checked by the engines: 4130 resp. 54,864 checked, 0 outside D, which validates the frame convention).

- **FL1 (Lemma D, double partners; `round30_bridgelemma_doublepartner.py`).** Teleports: 68 seeds, 120 partners, 8 with two torus relators, all torus. Teleports + ck37: 8190 seeds, 32,376 partners, 12 with two torus relators, 0 non-torus. **0 bridge candidates.** **computed**.
- **Open-end frozen closure (`round33_bridge4_open.cpp`).** Teleports, WL ≤ 22, L 28, depth 4: 35 nodes, 1591 states, 39 T(2,·) end states, all in D. ck37, WL ≤ 24, depth 3: 310 nodes, 350 end states in D. ck40, WL ≤ 32, L 32, budget 50,000, depth 3: stopped at 200,000 nodes (all 44,335 depth-1 nodes and 155,665 depth-2 nodes), 1,561,582 states, 203,053 T(2,·) end states (T(2,5) 20,253, T(2,7) 182,800), **every reflection in D, 0 coincidences outside D, 0 T(m,n) end states**, no budget hits (694 s). **computed** (bounds). Only the two base torus types are ever met.
- **FL1-open (`round33_bridge4_fl2.cpp --open 30 --openonly --decide 26`, WL ≤ 24, primes ≤ 61, S_n n ≤ 6).** 131 partner classes (WL 19–24), 2202 T(2,P) words of length ≤ 30, 15,329 (class, word) pairs with det ±1, 600 (seed, word) pairs pass (C1′), 290 of them have R ∈ D, and **310 OPEN1 halves** remain (R ∉ D) on 7 frozen relators W_d (one of them, xxxyxYXXXyxYYYxyyXXXYxy, carries 270). No half was verified by the frozen search (|s| ≤ 26).
- **Exact separation of the 310 halves** (`round33_bridge4_lowindex.cpp`, `round33_bridge4_permsep.py`, `round32_conj_sl2sep.cpp`): index ≤ 9 representations separate 266; index-10 representations 20 more; SL(2,p) with p ≤ 199 the last 24 (checkers on this first version of the certificate files: 286 + 24 valid, 0 invalid). **No survivor.** The certificate files were then replaced by the later versions below, which contain all 310 halves.
- **FL1-open at partner WL ≤ 26** (same command with `--wl 26`; a superset of the WL ≤ 24 run). 744 partner classes (WL 19–26: 1, 3, 8, 13, 52, 54, 227, 386), 90,800 (class, word) pairs with det ±1, 1527 pass (C1′), 1079 have R ∈ D, **448 OPEN1 halves** on 20 frozen relators W_d; none verified by the frozen search (|s| ≤ 26). Separation: index ≤ 9 representations (395 representations, all searches complete) separate 302; index 10, 45 more; SL(2,p), p ≤ 199, 30 more. The remaining 71 halves all lie on **W_d = xxxxyXXXyxyyyxyyyxYXYYYXY** (G^ab = ℤ), which has exactly one transitive permutation representation of each degree 1–10 (the cyclic ones), no irreducible SL(2,p) representation for p ≤ 199, and no epimorphism onto A₅–A₈, S₇, PSL(2,q) (7 ≤ q ≤ 32), M₁₁, PSL(3,3), PSU(3,3), PSL(3,4) (GAP). Its 3 transitive representations of degree 11 (complete search) separate 70 of the 71; a degree-12 representation (search budget-limited, 5 representations found) separates the last one, (t′, t₁) = (xyXYYYXYYYXyxyy, xxxxyXXXy), R = (7,3,−16,−7). Frozen searches on that half (L = 44 and 50, budget 3·10⁶) found nothing, as expected. Certificates at this stage: `certificates/round34_e562_open1_sep_perm.txt` (418 lines; `round31_bridge2_check.py sep`: 418 valid, 0 invalid) and `certificates/round34_e562_open1_sep_sl2.txt` (30 lines; `round32_conj_sl2check.py`: 30 valid, 0 invalid); together they cover all 448 halves (and the 310 halves of the WL ≤ 24 run). **No survivor.**
- **FL1-open at partner WL ≤ 27** (`--wl 27`, 10 min): 1690 partner classes (946 at WL 27), 206,709 pairs with det ±1, 2817 pass (C1′), 2247 have R ∈ D, **570 OPEN1 halves** on 35 relators, containing the 448 above; none verified by the frozen search. The 122 new halves: index ≤ 9 representations separate 78, index 10 40 more; the last 4 lie on W_d = xxxxyXXXyyxyyyxyyyxYXYYYXYY, which has no irreducible SL(2,p) representation (p ≤ 199) and a single transitive representation of degree 11; degree-12 representations (budget-limited search, 6 found) separate all 4. Certificate files now: 540 permutation lines (checker: 540 valid, 0 invalid) and 30 SL(2,p) lines (30 valid, 0 invalid), covering all 570 halves. **No survivor.**
  So, as for V20a and V20c in Round 33: for every seed state (t₁, W_d) of these seed sets with WL(W_d) ≤ 27 and every T(2,P) word t′ of length ≤ 30 with R_U(t′) ∉ D, t′ is not conjugate to t₁^{±1} in G_{W_d}, so (t′, W_d) is not in Fam(W_d, [t₁]) (Lemma D(a)), whatever the length of the frozen run. **proved** for the 570 OPEN1 halves (certificates), **computed** for the pairs removed by the filter. These are refutations of potential escapes, not an elimination and not finiteness.
- Size of the remaining search space: the non-torus partner classes of the seeds (fl4 `--dumpclasses`, WL ≤ 28) number 3531 (WL 19:1, 20:3, 21:8, 22:13, 23:52, 24:54, 25:227, 26:386, 27:946, 28:1841), and 491 seeds have only partners of WL > 28. E562's non-torus neighbours are long; after WL ≤ 27, FL1-open at WL 28 (1841 classes) is the next step (§9): a WL-28 run was stopped after 20 minutes, still enumerating partner classes. The WL 26–27 runs show that the separation cost grows: two relators needed representations of degree 11–12.

## 5. Stable side

- **Spine** (`experiments/round34_e562_spine.py`, Round 31 builder and certifier; φ: x ↦ v, y ↦ uv⁻³ as for V20a, φ(r₁) = v⁷u⁻², |φ(r₂)| = 43): strips 02101061012, fan vertex 4, **V = 29, F = 30, χ = 1, H = 0, tw = 10, verified = True** (1 attempt; cellular presentation, Tietze and amalgam checks as in Round 31), 561 s. `results/round34_e562_spine.json`. **computed**.
- **Fib5**: Z = 2 on the 29-vertex spine (both evaluators), the B³ value. **computed**.
- **Descent** (Round 33 engine `round33_stable_mm.cpp`, `MM descend … 2 T,Tinv,N,Ninv --order Vtw --tw0 1 --timelimit 100`): 97 Matveev moves take the spine from **V = 29 (tw 10) to V = 20 (tw 8)**; the slack-2 search at V = 20 stopped at its time limit (299,801 states; a second run with 240 s: 639,769 states, still nothing below V = 20; least tw met 4, at V = 21–22). Path: `certificates/round34_e562_stable_path.txt`.
- **Independent check of the path** (`experiments/round34_e562_pathverify.py`, which runs Round 33's verifier with the E562 spine JSON): every one of the 97 steps confirmed in both directions by Round 32's Python; the end polyhedron is acyclic (V = 20, E = 40, F = 21, tw = 8), and Round 31's certifier verifies both the 29-vertex start and the 20-vertex end against E562's presentation. **computed** (two implementations).
- **Ver₇⁺ and Fib5 on the 20-vertex spine**: Z_Fib5 = 2, Z_Ver7 = 1 (both evaluators agree; 9 s), equal to the B³ values (V2_2_thick, Bing, abalone all give 2 and 1). As expected, neither state sum separates E562's 3-deformation class from B³. **computed**.
- No untwisted polyhedron was met (least tw 4 among the states visited). Outputs: `results/round34_e562_stable.txt`.

## 6. Census to total length 32 and the new candidates

Pipeline: `round27_newcand_enum.py --only-t2 --finite-only` (R27 enumerator: T(2,·) words, det ±1 pairs, Aut-classes, local groups, frozen-move merging) followed by `experiments/round34_e562_censustriv.py`, which re-tests every T(2,·)-only class by coset enumeration over ⟨x⟩ and ⟨y⟩ (2,000,000 cosets). The R27 enumerator's own test (trivial subgroup, 300,000 cosets) fails on most classes; that is why Round 32's census (25–28) missed E(5). Full lists: `results/round34_e562_census.txt`.

| run | torus types / words / det ±1 pairs | Aut-classes / merged / finite local group | (trivial, \|D\|) |
|---|---|---|---|
| 29–30 (`--lmax 25`) | 76 / 3386 / 6672 | 943 / 664 / 479 | (T,12) 13, (T,4) 89, (F,4) 356, (F,12) 21 (R27 test) |
| 31–32 (`--lmax 27`) | 89 / 4168 / 8520 | 1185 / 849 / 626 | (T,12) 14, (T,4) 90, (F,4) 495, (F,12) 27 (R27 test) |

T(2,·)-only order-12 classes with trivial group up to total length 32: R107 = F₃, R137, U₁₈ᵃ, the three length-20 classes, F₆ (22), **E562 = E(4)** (25), F₈ (26), **E(5)** (27), F₉ (28), **E(6)** (29), **E(7)** (31), F₁₁ (32). Outside the F family and the known classes, every new order-12 candidate is an E(n). No T(2,·)-only class in these runs has a local group of order 4 (the order-4 classes all involve other torus types). Group triviality of the remaining classes. The 56 T(2,·)-only classes left undecided by coset enumeration were re-tested (`experiments/round34_e562_quotgen.py` writes the GAP script: transitive quotients of degree ≤ 10, then enumeration over ⟨x⟩ with 3,000,000 cosets): 6 have a non-trivial quotient (degree 5, 6, 9 or 10), and for 6 more the enumeration over ⟨x⟩ (or ⟨y⟩) completes with index > 1, which is a non-trivial transitive action (the first census pass mislabelled these as undecided; `round34_e562_censustriv.py` is corrected). **44 remain undecided, 32 of them with an order-12 local group**, all of the four-parameter two-syllable shape (x^a y x^{−b} y, x y^c x y^{−d}) with types T(2,p)+T(2,q), p, q ≥ 7 (list in `results/round34_e562_census.txt`). For these, z₁ = x^p and z₂ = y^q are central, so G = 1 iff H = ⟨x, y ∣ x^p, y^q, (x^{−b}y)², (y^{−d}x)²⟩ = 1, which for gcd(b,p) = 1 is a one-relator quotient of the hyperbolic triangle group Δ(2,p,q) (generators x′ = x^b, u = x^{−b}y: x′^p = u² = (x′u)^q = 1, plus ((x′u)^{−d}x)² = 1); coset enumeration of H also fails. **open**. "Order 0" classes (infinite local group) are not candidates.

**Closed searches for the new candidates** (`r25orb --source <E(n)> --ref D --stop-infinite`, canonical frame; outputs in `results/round34_e562_closures.txt`):

| class | base | cap / store / prodcap | orbits ≤ cap (all expanded) | stored | coincidences / stabiliser elements | outside D | group | time |
|---|---|---|---|---|---|---|---|---|
| E(5) | 27 | 48 / 50 / 58 (base+21) | 339,993 | 1,502,263 | 2,199,722 / 496 | 0 | finite (12) | 389 s |
| E(6) | 29 | 52 / 54 / 58 (base+23) | 184,604 | 670,152 | 807,654 / 187 | 0 | finite (12) | 101 s |
| E(7) | 31 | 52 / 54 / 58 (base+21) | 13,899 | 44,237 | 43,445 / 13 | 0 | finite (12) | 5 s |

**Bridge tests for E(5), E(6), E(7)** (canonical frame, REF = REFC; seeds = every orbit of canonical length ≤ base+12 of the closures above, two orientations, by `round34_e562_ckptseeds.py`; outputs at the end of `results/round34_e562_closures.txt`). Open-end frozen closure (`round33_bridge4_open.cpp --wl 30 --bwl 30 --L 32 --budget 50000 --depth 5`): E(5) 1052 seeds, 3721 nodes (depth ≤ 5), 33,436 states, **3909 T(2,·) end states, all in D**; E(6) 770 nodes, 841 end states in D; E(7) 161 nodes, 179 end states in D; in all three 0 T(m,n) end states, 0 frame coincidences outside D, no budget hits, and only the two base torus types met. FL1 double partners (`round30_bridgelemma_doublepartner.py --ref REFC`): 1342 seeds, 5254 partners; 110 partners occur with two or more torus relators, 88 of them non-torus, and all 88 have frame ratio in D: **0 bridge candidates**. **computed** (bounds). FL1-open and teleports (famenum) for E(5)–E(7) were not run.

(r25orb clamps store and prodcap at its key limit of 58 letters, so caps beyond 52 need a wider key.) Junction census (`r26junc`) of the three checkpoints: **only the two base torus families occur** (E(5): T(2,9) and T(2,5) in 339,948 orbits, 44 orbits of kind (other, other); E(6): T(2,11), T(2,5); E(7): T(2,13), T(2,5)); 339,950 / 184,562 / 13,899 hidden reflections and all frame comparisons in D. **computed**: no escape up to these caps (bounds, not finiteness). Together with the exact torus layers of §2 ((E_n) for n = 5–7; for E(7) the T(m,·) run on the T(2,5) family did not finish in 900 s), **E(5), E(6) and E(7) are recorded as new candidates** with these bounds.

## 7. Group structure of E(n)

- **Reduction (proved).** In G_n = F₂/⟨⟨E(n)⟩⟩, xⁿyx^{1−n}y = x^{2n−1}(x^{1−n}y)², so z = x^{2n−1} commutes with x and with x^{1−n}y, hence is central. The abelianisation is trivial for every n (exponent matrix [[1,2],[−1,−1]], det 1). If P_n = G_n/⟨z⟩ is trivial, G_n = ⟨z⟩ is abelian, hence trivial; the converse is clear. In P_n put b = x^{n−1}, a = x^{1−n}y; since gcd(n−1, 2n−1) = 1 and b² = x^{−1}, the inverse substitution is x = b⁻², y = ba, and P_n = ⟨b, a ∣ b^{2n−1}, a², W(b⁻², ba)⟩ with W(b⁻², ba) = b⁻¹ab²ab⁻¹ab⁻¹abab⁻¹ab⁻¹ab²ab⁻¹ababa, a word that does not depend on n.
- **Computed.** P_n = 1 (coset enumeration, GAP) for every n ≤ 24 with 5 ∤ 2n−1; for 5 ∣ 2n−1 the enumeration fails, and the group is non-trivial (**Lean** `E_nontrivial`). Earlier GAP runs: E(3) and E(8) map onto PSL(2,q) for q = 9, 11, 16, 19, 25, 29, 41. In K = ⟨b, a ∣ a², W(b⁻²,ba)⟩ the quotients K/⟨⟨b^k⟩⟩ have order 1 (k = 1, 3, 7, 9) and 2 (k = 2, 4, 6, 8); every transitive quotient of K of degree ≤ 16 has b of order 1, 2, 5 or 10.
- **Conjecture.** E(n) presents the trivial group iff 5 ∤ 2n−1 (the analogue of R28/R29's Theorem F, 3 ∤ 2c+1). A uniform proof would follow from "b^{10} is central in K" (then for odd m prime to 5, b is central in K/⟨⟨b^m⟩⟩, which is therefore abelian with trivial abelianisation). **open**.

## 8. Files and reproduction

Written by this track:
- `research/round-34-e562.md` (this report)
- `experiments/round34_e562_ckptseeds.py`, `experiments/round34_e562_censustriv.py`, `experiments/round34_e562_refgroup.py`, `experiments/round34_e562_spine.py`, `experiments/round34_e562_leangen.py`, `experiments/round34_e562_pathverify.py`, `experiments/round34_e562_quotgen.py`, `experiments/round34_e562_groups.g`
- `results/round34_e562_families.fam`, `results/round34_e562_torus_layers.txt`, `results/round34_e562_bridges.txt`, `results/round34_e562_census.txt`, `results/round34_e562_closures.txt`, `results/round34_e562_spine.json`, `results/round34_e562_stable.txt`, `results/round34_e562_lean.txt`
- `certificates/round34_e562_open1_sep_perm.txt`, `certificates/round34_e562_open1_sep_sl2.txt`
- `lean/ACResearch/Round34/E562Family.lean`

Reproduction (binaries built from the named experiments/*.cpp with `g++ -O2 -march=native -std=c++17`; heavy runs under `nice -n 10 bash -c 'ulimit -v 3000000; ...'`):

```
E=experiments; REF="-2,-1,3,1;-2,-1,3,2;-1,-1,0,1;-1,-1,3,2;-1,0,0,-1;-1,0,3,1;1,0,-3,-1;1,0,0,1;1,1,-3,-2;1,1,0,-1;2,1,-3,-2;2,1,-3,-1"
REFC="-2,1,-3,1;-2,1,-3,2;-1,0,-3,1;-1,0,0,-1;-1,1,-3,2;-1,1,0,1;1,-1,0,-1;1,-1,3,-2;1,0,0,1;1,0,3,-1;2,-1,3,-2;2,-1,3,-1"
# torus layers (section 2)
python3 -B $E/round28_finiteness_gsol.py results/round34_e562_families.fam --ref "$REF"
python3 -B $E/round29_bridges_tmsol.py results/round34_e562_families.fam; python3 -B $E/round29_bridges_primcheck.py results/round34_e562_families.fam
./mslopes --H 3:200,...,19:200,2:500 --depth 2 --verify 2000 --ref "$REF" results/round34_e562_families.fam
python3 -B $E/round34_e562_refgroup.py xxxxyXXXy xyXYYYXYYYXyxyyy            # D in the canonical frame (= REFC)
# Lean (section 3)
cd lean && lake env lean ACResearch/Round34/E562Family.lean
# seeds from the Round 33 cap-44 checkpoint (section 4)
python3 -B $E/round34_e562_ckptseeds.py e562_c44.ckpt 25 37 ck37.seeds; python3 -B $E/round34_e562_ckptseeds.py e562_c44.ckpt 25 40 ck40.seeds
python3 -B $E/round30_bridgelemma_doublepartner.py --ref "$REF" e562_f0_c30.seeds e562_f1_c29.seeds ck37.seeds
./open --ref "$REF" --wl 32 --bwl 32 --L 32 --budget 50000 --depth 3 e562_f0_c30.seeds e562_f1_c29.seeds ck40.seeds
P61=5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61
./fl4 --ref "$REF" --wl 26 --ulen 10 --nmax 6 --primes $P61 --open 30 --openonly --decide 26 --budget 100000 e562_f0_c30.seeds e562_f1_c29.seeds ck37.seeds > fl1open_wl26.txt
grep ^OPEN1HALF fl1open_wl26.txt > h26.txt; awk '{print $2}' h26.txt | sort -u > wd26.txt; ./lowindex 9 < wd26.txt > wd26_9.lis
python3 -B $E/round33_bridge4_permsep.py h26.txt wd26_9.lis > sep26_9.txt; grep ^NOSEP sep26_9.txt > ns26_9.txt
awk '{print $2}' ns26_9.txt | sort -u | ./lowindex 10 > wd26_10.lis; python3 -B $E/round33_bridge4_permsep.py ns26_9.txt wd26_10.lis > sep26_10.txt
grep ^NOSEP sep26_10.txt > ns26_10.txt; ./csep --pmin 3 --pmax 199 ns26_10.txt > csep26.txt      # 71 halves left (NOSEP2), all on one relator
echo xxxxyXXXyxyyyxyyyxYXYYYXY > wdX.txt; ./lowindex 11 < wdX.txt > wdX_11.lis; ./lowindex 12 < wdX.txt > wdX_12.lis   # 12: budget-limited
grep ^NOSEP2 csep26.txt > ns26_c.txt; python3 -B $E/round33_bridge4_permsep.py ns26_c.txt wdX_11.lis > sep26_11.txt     # 70 separated
grep ^NOSEP sep26_11.txt > last.txt; python3 -B $E/round33_bridge4_permsep.py last.txt wdX_12.lis > lastsep12.out      # the last one
# (the WL <= 24 run is the same pipeline with --wl 24; the WL <= 27 run, --wl 27, is the same pipeline on the halves not yet certified;
#  its last 4 halves need ./lowindex 12 on xxxxyXXXyyxyyyxyyyxYXYYYXYY; commands and counts in results/round34_e562_bridges.txt, section 3d)
python3 -B $E/round31_bridge2_check.py sep certificates/round34_e562_open1_sep_perm.txt; python3 -B $E/round32_conj_sl2check.py certificates/round34_e562_open1_sep_sl2.txt
# stable (section 5)
python3 -B $E/round34_e562_spine.py e562_spine.json E562
python3 -B $E/round31_spines_run.py eval --inp e562_spine.json --only E562 --points Fib5
# census (section 6)
python3 -B $E/round27_newcand_enum.py --engine ./r25orb --lmax 27 --lmin 31 --ltot 32 --only-t2 --finite-only --out enum_31_32.jsonl
python3 -B $E/round34_e562_censustriv.py enum_31_32.jsonl
gap -q -o 2g $E/round34_e562_groups.g < /dev/null        # P_n for n <= 40, quotients of K, degree-6 images of E(3) (section 7)
./r25orb --source xxxxxyXXXXy,xyXYYYXYYYXyxyyy --cap 48 --store 50 --prodcap 58 --ref "$REFC" --stop-infinite --maxorbits 20000000
```

## 9. Leads for Round 35

1. **Make the E family uniform, as R29 did for F_c.** (a) Prove (E_n) for all n ≥ 4: the keys of the two families are explicit in n (the T(2,2n−1) family has L = 22 for every n, the T(2,5) family L = 12n−14), and R28 Theorem A turns the junction question into a finite Ḡ-computation whose shape should be uniform; with `second_junctions` (Lean) this would give the T(2,·)-closure theorem for every E(n). (b) Prove Theorem E: E(n) presents the trivial group iff 5 ∤ 2n−1. The proved reduction (§7) leaves one question about the fixed group K = ⟨b, a ∣ a², W(b⁻², ba)⟩: is K/⟨⟨b^m⟩⟩ trivial for every odd m prime to 5? It suffices that b^{10} is central in K. Every finite quotient of K found has b of order 1, 2, 5 or 10. Then "E(n) for all n ≢ 3 (mod 5): a balanced presentation of the trivial group with D ⊆ Ŝ" becomes a Lean theorem (`DE_le_mu_stab` is already uniform).
2. **Push the bridge battery past the present bounds, for E562 and the new E(5), E(6), E(7).** For E562: FL1-open at partner WL 28 (1841 classes; WL ≤ 27 is done: 570 halves, all refuted, but two relators, xxxxyXXXyxyyyxyyyxYXYYYXY and xxxxyXXXyyxyyyxyyyxYXYYYXYY, have almost no permutation quotients up to degree 10 and no SL(2,p) quotient, and needed degree 11–12 representations, so higher-degree low-index searches, or SL(3,p) and PSL(2,p^k) representations, should be added to the pipeline), the ck40 open-end closure beyond 200,000 nodes and to depth ≥ 4, and seeds from the whole cap-44 checkpoint. For E(5)–E(7): Theorem-T teleports (famenum), the open-end closure and FL1-open with certificates, and closures beyond r25orb's 58-letter key limit (cap > 52 needs a wider key).
3. **Decide the 32 undecided order-12 census classes** (x^a y x^{−b} y, x y^c x y^{−d}), T(2,p)+T(2,q), p, q ≥ 7. Their groups are trivial iff the one-relator quotients H of the triangle groups Δ(2,p,q) in §6 are trivial. A small-cancellation or Magnus-type argument over Δ(2,p,q) would show H infinite, which removes them. A trivial one would be a new candidate outside both families. The stable side of E562 is also open: the slack-2 descent stopped at V = 20 (tw ≥ 4 everywhere visited); longer descents and the untwisted target tw = 0 of Round 33 are the next step.
