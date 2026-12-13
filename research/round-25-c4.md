# Round 25 — track `c4`: a closed, framed Aut-quotient search finds only D₆ for C4 through canonical length 32 (1.17·10⁷ orbits expanded, 2.4·10⁷ stored, 2.1·10⁹ edges, 6.1·10⁷ frame coincidences), also with long-conjugator frozen moves, and only G₃₂₅ for R325 through canonical length 30. A torus-family frame test (2.3·10⁷ comparisons through frozen moves with unbounded conjugators) is also all in D₆. Four new double-torus classes have Lean-proved order-12 stabiliser subgroups, and two of them persist to depth 16. No path from C4 to T_y(C4), none from R325 to its mirror image, and no invariant: no disproof

Date: 2026-12-13. Track `c4` (Round 25). Builds on [Round 24 chirality](round-24-chirality.md) (cited as R24) and the [Round 24 synthesis](round-24.md).

**No disproof is claimed.** Every search below is bounded; a failed search is not evidence of AC-inequivalence. The C4/R325 questions concern the ordinary (rank-2) conjecture only (§1, scope). Labels: **proved** (with proof here or a cited proof), **Lean** (machine-checked, no `sorry`, no `native_decide`), **computed** (with reproduction command), **conjectured**, **external** (cited).

## Summary

1. **New engine (computed; validated).** `experiments/round25_c4_orbit.cpp`, written from scratch: a framed Aut-quotient ("orbit-graph") search with a compact 42-byte orbit record, bigram-count Whitehead minimisation, complete state stabilisers (cycles of the level-set graph), **closed expansion** (orbits discovered late at a smaller canonical length are still expanded), checkpointing, multi-root seeding with known frames, and an optional new edge type, **long-conjugator frozen moves** (r, s) → (r, cyc(s·g r^{±1} g⁻¹)), |g| ≤ ℓ. In an emulation mode it reproduces Round 24's orbit-graph counts exactly (cap 22: 10,684 orbits, 76,601 edges, 5,048 coincidences; cap 24: 71,211 / 477,805 / 35,466), which cross-validates both engines.
2. **Round 24's orbit graphs were not closed (computed).** At cap 22 Round 24 expanded 568 of the 655 orbits of canonical length ≤ 22 it had stored (its four orbits of length 16 were never expanded); the closed component at the same parameters has 878 orbits of length ≤ 22. At cap 28 (prodcap 40) the closed component has 252,827 orbits of length ≤ 28 against at most 164,556 expanded by Round 24.
3. **C4 to canonical length 32 (computed).**
   - **Run A** (closed run, cap 31, store 33, prodcap 44): all **4,406,042** orbits of canonical length ≤ 31 in the component of C4 expanded, 23,209,493 stored, 7.42·10⁸ canonicalised edges, 38,328,461 frame coincidences, all in D (31.5 min, one core).
   - **Run B** resumed run A, after seeds and long-conjugator edges (item 4), and closed it at cap 32 (store 32, prodcap 44). All **11,712,568** orbits of canonical length ≤ 32 of the explored region are expanded and **24,144,543** are stored, with 2.06·10⁹ edges in total.
   - **Result:** **61,390,521 frame coincidences and 4,395 state-stabiliser elements, all in D** (41 min for run B). The monodromy group of the explored region is exactly D: the six matrices recovered at cap 22 generate D, and nothing outside D appears at any cap up to 32.
   - For comparison, Round 24's deepest C4 run stored 4.9·10⁶ orbits (cap 30, not closed).
4. **Frozen-move extensions (computed).** (a) 51,494 one-step frozen moves of C4 with conjugators of length ≤ 8 ("long-conjugator seeds"): 10,798 distinct orbits of canonical length ≤ 31, of which **234 lie outside** the cap-31 component; seeding all of them (8,552 new roots, 19,834 frame comparisons) gives no matrix outside D. (b) Long-conjugator edges (|g| ≤ 6, 1,456 conjugators) from **all 6,153 orbits of canonical length ≤ 24**: 3.6·10⁷ extra products, **234,223** orbits first reached by such an edge, 11,463 further orbits of length ≤ 31 expanded, 1.3·10⁶ further coincidences — **all in D**.
5. **R325 (computed).** Closed run, cap 30, store 32, prodcap 42: all **2,288,816** orbits of canonical length ≤ 30 in the component of R325 expanded, 17,323,289 stored, 3.2·10⁸ edges, **41,921,546 coincidences and 2,222 stabiliser elements, all in G₃₂₅** (24 min; Round 24: cap 28, 3.8·10⁶ orbits, not closed). Long-conjugator seeds (|g| ≤ 7; 3,704 frame comparisons, 1,140 new roots) and edges (|g| ≤ 6 from all 442 orbits of length ≤ 22; 33,166 new orbits) add nothing outside G₃₂₅. Since ε_x(R325) is the same orbit, this is the bidirectional search R325 ↔ mirror image (Remark 4.1): no path found.
6. **Certificate pipeline (computed; four checkers).** `experiments/round25_c4_chain2cert.py` (independent Python re-derivation of every engine claim) turns any frame coincidence into a strict move certificate. Validated on AK(3) (12/12 chains) and on C4's own D (6/6 chains, `certificates/round25_c4_ctrl_d6_*.json`, shorter than all earlier realizations: −I in 11 moves, M₁ in 26, M₂ in 23, −M₂ in 22), each accepted by the coordinator verifier and the coordinator chirality replay, two of them also by the Lean kernel checker (`lean/ACResearch/Round25/C4CtrlD6_{0,4}.lean`), long-conjugator edges included (AK(3) test).
7. **Survey (computed; Lean).** All double-T(2,·) pairs (both relators Aut-equivalent to some x^n y², n odd) of total length ≤ 18 whose two hidden reflections generate a finite group: 18 Aut-classes, 14 of them presentations of the trivial group (GAP coset enumeration). Four are new: (xxxyXYXy, xyyyyxYYY) (length 17), (xxxyXXy, xyyyyyyxYYY), (xxxyy, xyyyyyyxYYYYY), (xxyXy, xyyyyyyyxYYYY) (length 18). **For each of the four an order-12 (maximal finite) subgroup of Ŝ is proved in Lean** (`lean/ACResearch/Round25/C4Survey.lean`). Closed orbit-graph runs: two of the four become infinite at once (like C3), while **U₁₈ᵃ = (xxxyXXy, xyyyyyyxYYY)** (group G₁₂, as R48 and R137; nothing outside G₁₂ through canonical length 34, 2.1·10⁶ orbits) and **U₁₇ = (xxxyXYXy, xyyyyxYYY)** (group D, as C4; nothing outside D through canonical length 33, 5.0·10⁶ orbits) persist — two new candidates of the C4 type. Their orbits do not occur in C4's 2.3·10⁷-orbit component and their torus keys differ from those of all older candidates. U₁₇ also shows a blind spot of the method: at cap 25 its search recovers only an order-4 subgroup although D ⊆ Ŝ is proved; the full D appears at cap 28.
8. **Torus families (computed; Lemma 3.1 proved).** A second, independent frame test compares every torus relator of every stored orbit with the first relator met that has the same exact torus key. Each such comparison is one frozen move with an unbounded conjugator.
   - **C4, closed cap-28 component (1.34·10⁶ orbits):** 1.31·10⁶ torus relators, which meet exactly five families. These are C4's own two T(2,5) families, so no third T(2,5) family occurs, plus small T(3,4), T(5,8) and T(2,11) families. All 1,309,928 comparisons and all transported hidden reflections lie in D.
   - **C4, run L table (2.35·10⁷ orbits):** 2.31·10⁷ torus relators in six families (a single-relator T(5,17) family appears). All 22,693,384 T(2,5)-relators are again in C4's own two families, and all 23,066,421 comparisons lie in D.
   - **U₁₈ᵃ (closed to cap 34, 2.1·10⁶ orbits), U₁₇ (cap 30) and R325 (cap 26):** every torus relator lies in the class's own families, and every comparison lies in the certified group.
   - **C3 (positive control):** new families appear by cap 18, and 376 comparisons fall outside its order-12 group.
9. **Theory (proved).** (i) Ŝ(C4) = D ⇔ every T(2,n)-type relator occurring anywhere in the AC class of C4 has its hidden reflection in D (Prop. 4.3; uses N(D) = D, Lemma 4.2). (ii) The "torus triangle" Tri(P, r) — the Farey triangle fixed by the hidden reflection of a torus relator r, on the side selected by its torus key — is constant on the AC class of C4 **iff** Ŝ(C4) = D, and Tri(T_y C4) ≠ Tri(C4) (Prop. 4.4); so "Tri is an AC invariant" is exactly the kind of statement that would disprove AC, and it is **false in general**: it fails on the certified classes of C3 and AK(3) (Cor. 4.5). (iii) In the Aut-quotient the bidirectional search C4 ↔ T_y(C4) coincides with the framed one-sided search (Remark 4.1). No invariant separating C4 from T_y(C4) was found.

## 1. Setting (proved in R24; recalled)

F = F(x,y), X = x⁻¹, Y = y⁻¹. μ: Aut(F) → GL₂(ℤ) is abelianization (columns are the exponent vectors of σ(x), σ(y)); ker μ = Inn(F) (Nielsen; external, classical). S(U) = {σ : σ(U) ~AC U}, Ŝ(U) = μ(S(U)); Ŝ is an invariant of the AC class and Ŝ(φU) = μ(φ)Ŝ(U)μ(φ)⁻¹ (R24 Lemmas 1.2–1.3, Lean). If U is AC-trivial then Ŝ(U) = GL₂(ℤ) (R24 Lemma 1.4, Lean modulo Nielsen's theorem).

C4 = (A, w) = (xxxxyXy, xyyyxYY). Both relators are of torus type T(2,5): A and w are Aut-equivalent to x⁵y² up to conjugacy and inversion. Their hidden reflections are ρ_A = [[1,−3],[0,−1]] = −M₂ and ρ_w = M₁ = [[−1,0],[−1,1]], and D = ⟨ρ_A, ρ_w⟩ = ⟨−I, M₁, M₂⟩ is a dihedral group of order 12, the stabiliser of the Farey triangle Δ₀ = {(1,0),(1,1),(2,1)} (R24 §5, Lean `D6_le_mu_stab_C4`). An order-12 subgroup of GL₂(ℤ) is maximal finite (R24 Lemma 1.5). **R24 Corollary 3.2:** Ŝ(C4) = GL₂(ℤ) ⇔ T_y ∈ Ŝ(C4) ⇔ T_y(C4) = (xxxxxyy, xyxyxyxYXY) ~AC C4, with T_y: x ↦ x, y ↦ xy. So C4 is a counterexample to the AC conjecture if T_y(C4) is not AC-equivalent to C4. For R325 = (xxyXYXy, xyXyyXYYY) the certified group G₃₂₅ (order 12, stabiliser of {(1,0),(0,1),(1,1)}) gives Ŝ(R325) = GL₂(ℤ) ⇔ R325 ~AC ε_x(R325) = (XXyxYxy, XyxyyxYYY), its mirror image (R24 §5.5).

**Scope: ordinary AC only.** Everything in this report concerns ordinary (rank-2) AC equivalence. One stabilization makes this kind of chirality disappear. By research-th14 Theorem A (parallel lineage, proved there), for every balanced presentation U of the trivial group, the AC class of (U, z) in F₃ is invariant under all of Aut(F₃). In particular (C4, z) ~AC (T_y(C4), z), and (C4, z) ~AC (ε_y(C4), z) even has a 695-move rank-3 certificate (th14_c4_invy_stable1.json, replayed in R24 §2.1). A negative answer to the C4 or R325 question would therefore disprove the ordinary AC conjecture, but would say nothing about the stable one.

## 2. The engine

### 2.1 States, keys, frames

A *state* is an unordered pair of nonempty cyclically reduced words modulo Σ (rotation and inversion of each word, interchange); Σ-moves are composites of AC moves. The *canonical key* K of a state is computed by (1) Whitehead minimisation with the four maps x→xy, x→xY, y→yx, y→yX (length changes from cyclic bigram counts; e.g. for x→xy, Δ = n_x + n_X − 2(c[xY] + c[yX]); all four formulas were checked against explicit substitution on 2·10⁵ random words), (2) breadth-first search of the whole minimal level set, closed under the four maps (only length-preserving ones) and the three generators swap, ε_x, ε_y of the signed permutations, (3) the least Σ-normal form in the level set (shorter word first, then lexicographic). By peak reduction for tuples of cyclic words (Whitehead, Higgins–Lyndon; external) and because in rank 2 every Whitehead automorphism acts on cyclic words like one of the four maps or a signed permutation, K is a complete invariant of the Aut(F)-orbit of the state. The automorphism α with α(state) =_Σ K is recorded together with μ(α). Every non-tree edge of the level-set search gives an automorphism fixing K up to Σ; these generate the state stabiliser (the first version, which used only the BFS tree, missed stabilisers coming from cycles; the self-test now checks closure under them).

Every stored orbit O carries a *frame* G_O = μ(γ_O) with γ_O(K_O) ~AC U. For a level-set representative R = ρ(K_O) and a cyclic product S′ = (cyc(rot_i(a)·rot_j(b)^{±1}), b) of R with |S′| ≤ prodcap, canonicalised by α′(S′) =_Σ K′, the new frame is G′ = G_O μ(ρ)⁻¹ μ(α′)⁻¹. If K′ is already stored with frame G_old then **h = G′G_old⁻¹ ∈ Ŝ(U)**; for every s fixing K′, G′ s G′⁻¹ ∈ Ŝ(U). Soundness (R24 Lemma 4.1; Lean `frame_step`, `frame_coincidence`, `frame_stabiliser`): γ′ = γ_O ρ⁻¹ α′⁻¹ satisfies γ′(K′) =_Σ γ_O ρ⁻¹(S′) ~AC γ_O ρ⁻¹(R) = γ_O(K_O) ~AC U, since automorphisms map AC paths to AC paths. Coincidences can be missed, never invented; every reported matrix outside the reference group is turned into an explicit certificate (§2.4).

### 2.2 Closure and coverage

Pending orbits are processed by increasing canonical length, and an orbit found later at a smaller length is still expanded. When a run ends without budget or time limit, **the expanded set is exactly the connected component of the source orbit in the graph whose vertices are the orbits of canonical length ≤ cap and whose edges are the cyclic products of Whitehead-minimal representatives of total length ≤ prodcap**; orbits of canonical length ≤ store reached from it are stored for coincidence detection. (Caveats, all reported per run: level sets larger than 20,000 states and frames that do not fit in int32 are skipped; within one expansion duplicate products are recognised by a 64-bit hash, so a hash collision could drop a product. All three counters were 0 or irrelevant in every run reported here: "level overflow 0, frame overflow 0".) The emulation flag `--noclosure` processes lengths once, in increasing order, as Round 24's engine did.

### 2.3 Seeds and long-conjugator edges (new)

The orbit graph uses only rotation conjugators: a frozen move (r, s) → (r, s·g r^{±1} g⁻¹) with a long conjugator g is invisible to it unless a short detour exists. Two additions address this. `--seeds FILE` adds roots S with known frames (each line asserts γ_S(S) ~AC U; for the one-step frozen moves of `experiments/round25_c4_seeds.py` γ_S = id, since (r, s) → (g r g⁻¹, s) → (g r g⁻¹, s·g r g⁻¹) → (r, s·g r g⁻¹) are three AC moves; a seed whose orbit is already stored is a frame comparison). `--lc ℓ --lcmax L` adds, for every orbit of canonical length ≤ L, the edges (r, s) → (r, cyc(s·g r^{±1} g⁻¹)) and (cyc(r·g s^{±1} g⁻¹), s) for all reduced g with 1 ≤ |g| ≤ ℓ, from every level-set representative, with the same frame rule (they are AC moves followed by an automorphism, exactly like cyclic products).

### 2.4 Certificates

`experiments/round25_c4_chain2cert.py` reads the engine's `--explain` output (source canonicalisation, the two tree paths of a coincidence, and the edge records `EDGE`/`LCEDGE` with the representative, its level-set trace, the move and the canonicalisation traces of the product), re-derives every step with its own word and automorphism arithmetic (Σ-equality, Whitehead traces, matrices, products, frames), builds the AC path U → (path 1) → K′ ← (path 2, mapped by h and reversed) ← h(U), and writes it in the coordinator format (`experiments/round24_coordinator_acverify.py`: start, moves, target, automorphism) and in `ordinary-ac-elementary-v1` (conjugations split into single letters). It replays the certificate in-process with the coordinator verifier and asserts target = h(start) letter for letter.

### 2.5 Validation (computed)

```
g++ -O2 -march=native -std=c++17 -Wno-unused-result -o r25orb experiments/round25_c4_orbit.cpp
./r25orb --selftest            # Whitehead length formulas on 2e5 random words; keys invariant under 3000 random
                               # automorphisms for C4, AK(3), C3, R325 (minimal lengths 14, 13, 14, 16)
./r25orb --source xxxxyXy,xyyyxYY --cap 22 --store 26 --prodcap 34 --ref d6 --noclosure
    # 10,684 orbits, 76,601 edges, 5,048 coincidences; histogram 14:1 16:4 17:10 18:5 19:47 20:56 21:211 22:321
    # 23:788 24:1495 25:3019 26:4727 -- identical to results/round24_chirality_c4_orbitgraph.txt (c4_c22_none)
./r25orb --source xxxxyXy,xyyyxYY --cap 24 --store 28 --prodcap 36 --ref d6 --noclosure
    # 71,211 orbits, 477,805 edges, 35,466 coincidences -- identical to Round 24 (c4_c24)
```

The emulation also exhibits Round 24's coverage gap: with `--noclosure` at cap 22 the histogram of *expanded* orbits is 14:1 16:0 17:8 18:3 19:32 20:46 21:157 22:321 (568 of 655 stored orbits of length ≤ 22); the closed run expands 878.

AK(3) pipeline test (cap 18, store 22, prodcap 30, `--ref none --nostatestab --explain 12`): 12/12 chains certified (−I, swap-type elements, the transvections [[1,0],[±1,1]], hyperbolic elements), all accepted by `round24_coordinator_chirality_replay.py` (0 failures of 12), chains 3, 6, 11 also by the parallel lineage's `elementary_verify.py`, chain 6 (123 moves) by the Lean kernel checker (`round24_lean_cert_to_lean.py --core-only`, axioms propext, Classical.choice, Quot.sound). Long-conjugator edges: AK(3) cap 15, store 18, prodcap 18, `--lc 5 --lcmax 15`: 5/5 chains certified, two of them through `LCEDGE` steps.

## 3. Computations

All runs: one core, `nice -n 10`, ≤ 2 GB RSS. Binary built as in §2.5.

### 3.1 C4: closed runs

| run | cap / store / prodcap | stored | expanded (= component ≤ cap) | edges | coincidences | outside D | time |
|---|---|---:|---:|---:|---:|---:|---:|
| ref none | 22 / 26 / 34 | 17,006 | 878 | 123,086 | 8,244 | (6 matrices, generating D) | 0.5 s |
| | 24 / 28 / 36 | 117,000 | 5,764 | 789,576 | 59,411 | 0 | 3.6 s |
| | 26 / 28 / 38 | 197,112 | 37,898 | 5,333,788 | 244,363 | 0 | 13 s |
| | 28 / 30 / 40 | 1,343,182 | 252,827 | 37,497,105 | 1,826,692 | 0 | 75 s |
| **run A** | **31 / 33 / 44** | **23,209,493** | **4,406,042** | **741,762,050** | **38,328,461** | **0** | **1,891 s** |
| **run B** (= A + S + L, §3.2, resumed) | **32 / 32 / 44** | **24,144,543** | **11,712,568** | **2,058,085,070** (cumulative) | **61,390,521** (cumulative) | **0** | **2,470 s** (B alone) |

Run A: 1,513,228,753 products, 680,224,097 edges beyond store, 4,143 state-stabiliser elements (0 outside D), level overflow 0, frame overflow 0, budget and time limits not hit. Orbits by canonical length (stored/expanded): 14:1/1 16:4/4 17:10/10 18:5/5 19:55/55 20:67/67 21:304/304 22:515/515 23:1,749/1,749 24:3,443/3,443 25:10,558/10,558 26:23,553/23,553 27:68,045/68,045 28:158,597/158,597 29:443,333/443,333 30:1,076,990/1,076,990 31:2,618,813/2,618,813 32:6,571,279/0 33:12,232,172/0. The six matrices of the cap-22 run with `--ref none` are −I, M₁, M₂, [[1,0],[1,−1]], −M₂, [[2,−3],[1,−1]]; they generate D.

Run B starts from run L's checkpoint, so it includes run A, the seeds of run S and the long-conjugator edges of run L, all from §3.2. It raises the cap to 32 with store 32: no new orbits of length 33 are stored, but the 12.2·10⁶ that run A stored remain in the table, so coincidences with them are still detected. It ended without budget or time limit, with pending 0, level overflow 0, frame overflow 0, and 0 matrices outside D among coincidences and stabilisers; the hits file is empty. The expanded set is therefore the union of the components, in the graph of orbits of canonical length ≤ 32 with cyclic-product edges of length ≤ 44 and long-conjugator edges at orbits of length ≤ 24, of C4 and of the seed orbits of §3.2. All of these lie in the AC class of C4. Orbits by canonical length (stored/expanded): 14:1/1 16:4/4 17:10/10 18:5/5 19:55/55 20:67/67 21:304/304 22:515/515 23:1,749/1,749 24:3,443/3,443 25:10,558/10,558 26:23,556/23,556 27:68,066/68,066 28:158,683/158,683 29:444,863/444,863 30:1,079,812/1,079,812 31:2,969,106/2,969,106 32:6,951,771/6,951,771 33:12,431,975/0. The number of orbits of length 31 grows from run A's 2,618,813 to 2,969,106. Seeds and long-conjugator edges account for at most 11,463 orbits of lengths 29–31 (run L). The rest comes from raising the cap: paths through orbits of length 32 connect further orbits of length ≤ 31.

```
./r25orb --source xxxxyXy,xyyyxYY --cap 22 --store 26 --prodcap 34 --ref none
nice -n 10 ./r25orb --source xxxxyXy,xyyyxYY --cap 31 --store 33 --prodcap 44 --ref d6 --maxorbits 40000000 \
    --timelimit 5100 --save c4_runA.ckpt --hits c4_runA.hits --explain 20      # run A, 31.5 min, 1.5 GB
nice -n 10 ./r25orb --source xxxxyXy,xyyyxYY --load c4_runL.ckpt --lc 6 --lcmax 24 --cap 32 --store 32 --prodcap 44 \
    --ref d6 --maxorbits 45000000 --timelimit 5100 --save c4_runB.ckpt --hits c4_runB.hits --explain 20   # run B, 41 min, 1.5 GB
```

Output: `results/round25_c4_runs.txt`.

### 3.2 C4: long-conjugator seeds and edges

```
python3 experiments/round25_c4_seeds.py xxxxyXy,xyyyxYY 8 > seeds_c4_l8.txt                # 51,494 seeds
./r25orb --canon-stdin < seeds_c4_l8.txt > seeds_c4_l8.canon                               # 10,798 orbits <= 31
./r25orb --source xxxxyXy,xyyyxYY --load c4_runA.ckpt --maxorbits 45000000 --lookup LIST  # 10,564 stored, 234 new
nice -n 10 ./r25orb --source xxxxyXy,xyyyxYY --load c4_runA.ckpt --seeds seeds_c4_l8.txt --cap 31 --store 33 \
    --prodcap 44 --ref d6 --maxorbits 45000000 --save c4_runS.ckpt                         # run S
nice -n 10 ./r25orb --source xxxxyXy,xyyyxYY --load c4_runS.ckpt --lc 6 --lcmax 24 --cap 31 --store 33 \
    --prodcap 44 --ref d6 --maxorbits 45000000 --save c4_runL.ckpt                         # run L
```

- Seeds: of the 10,798 distinct seed orbits of canonical length ≤ 31, 10,564 were already in run A's component (all expanded) and **234 were not** (canonical lengths 30 and 31). Run S: 8,552 new roots (canonical length ≤ 33), 19,834 seeds already stored — 19,834 frame comparisons, **0 outside D**; closure then expanded 289 further orbits; 21,081 further coincidences, 0 outside D.
- Run L (all 6,153 orbits of canonical length ≤ 24, |g| ≤ 6): 36,236,928 long-conjugator products, **234,223 orbits first reached by a long-conjugator edge**, expanded set 4,417,794 (+11,463 at lengths 29–31), 23,479,544 stored, 39,672,230 coincidences, **0 outside D**, 4,191 stabiliser elements (0 outside D); 67 s.

### 3.3 R325

```
nice -n 10 ./r25orb --source xxyXYXy,xyXyyXYYY --cap 30 --store 32 --prodcap 42 \
    --ref "-1,0,-1,1;-1,0,0,-1;1,0,1,-1;-1,1,0,1" --maxorbits 45000000 --timelimit 3600 --save r325_run.ckpt
python3 experiments/round25_c4_seeds.py xxyXYXy,xyXyyXYYY 7 > seeds_r325_l7.txt                 # 17,274 seeds
nice -n 10 ./r25orb --source xxyXYXy,xyXyyXYYY --load r325_run.ckpt --seeds seeds_r325_l7.txt --lc 6 --lcmax 22 \
    --cap 30 --store 32 --prodcap 42 --ref "-1,0,-1,1;-1,0,0,-1;1,0,1,-1;-1,1,0,1" --maxorbits 45000000
```

The reference group is G₃₂₅ = ⟨[[−1,0],[−1,1]], −I, [[1,0],[1,−1]], [[−1,1],[0,1]]⟩ (order 12, R24's four certificates). Closed run: 636,829,340 products, 319,550,271 edges, 260,305,437 beyond store, 41,921,546 coincidences (0 outside G₃₂₅), 2,222 stabiliser elements (0 outside), overflows 0, 1,424 s, 1.4 GB. Orbits by canonical length (stored/expanded): 16:1/1 17:5/5 18:6/6 19:21/21 20:30/30 21:170/170 22:209/209 23:1,203/1,203 24:1,778/1,778 25:9,840/9,840 26:17,318/17,318 27:83,214/83,214 28:148,562/148,562 29:700,678/700,678 30:1,325,781/1,325,781 31:5,737,547/0 32:9,296,926/0. Continuation: 17,274 seeds → 1,140 new roots and 3,704 seeds already stored (0 outside G₃₂₅); 3,045,952 long-conjugator products from the 442 orbits of length ≤ 22, 33,166 orbits first reached by them, expanded set 2,291,900 (+3,084), 42,141,935 coincidences, 0 outside G₃₂₅ (11 s). R325's orbit graph grows faster than C4's at small lengths but more slowly beyond 28 (2.3·10⁶ versus 3.7·10⁶ orbits of length ≤ 30).

### 3.4 Control certificates for C4

`python3 experiments/round25_c4_chain2cert.py c4_c22_explain.out c4ctrl` on the output of `./r25orb --source xxxxyXy,xyyyxYY --cap 22 --store 26 --prodcap 34 --ref none --nostatestab --explain 12`:

| certificate | automorphism | matrix | moves (coordinator) | moves (elementary) | peak |
|---|---|---|---:|---:|---:|
| `certificates/round25_c4_ctrl_d6_0.json` | x ↦ X, y ↦ Y | −I | 11 | 25 | 21 |
| `…_1.json` | x ↦ XY, y ↦ y | M₁ | 26 | 68 | 27 |
| `…_2.json` | x ↦ X, y ↦ xxxy | M₂ | 23 | 79 | 36 |
| `…_3.json` | x ↦ yx, y ↦ Y | [[1,0],[1,−1]] | 34 | 88 | 26 |
| `…_4.json` | x ↦ x, y ↦ YXXX | −M₂ | 22 | 84 | 31 |
| `…_5.json` | x ↦ xxy, y ↦ XYXX | [[2,−3],[1,−1]] | 58 | 287 | 60 |

Checks: `round24_coordinator_acverify.verify` (ok for all six), `python3 experiments/round24_coordinator_chirality_replay.py certificates/round25_c4_ctrl_d6_*_elem.json` ("failures: 0 of 6"), and the Lean kernel checker for −I and −M₂ (`lean/ACResearch/Round25/C4CtrlD6_0.lean`, `C4CtrlD6_4.lean`, generated by `round24_lean_cert_to_lean.py --core-only`; each compiles in ≈ 2–5 s; axioms propext, Classical.choice, Quot.sound). Round 24's shortest realizations of M₁, M₂, −M₂ had 71, 90, 104 moves.

### 3.5 Torus families of the explored class: frame comparisons through frozen moves with unbounded conjugators

The orbit graph only compares frames of states that are reachable by short cyclic products. Equal torus keys give a second, independent kind of comparison, through one frozen move with an arbitrarily long conjugator. `--torus-check` runs this test, after the search, on every stored orbit (stored orbits that were not expanded included: their frames are valid too).

**Lemma 3.1 (torus coincidences; proved).** For a stored orbit O with key K_O and frame G = μ(γ), γ(K_O) ~AC U, and a relator r of K_O with partner s, suppose r is of torus type: θ_r(r) is conjugate to (x^P y^Q)^{±1} for some θ_r ∈ Aut(F) with T_r = μ(θ_r), where P > Q ≥ 2. Let key(r; s) be the type (P, Q) together with the conjugacy class of θ_r(s) in G_{P,Q} = ⟨x,y | x^P y^Q⟩, normalised over s ↦ s⁻¹ and ι = (x ↦ X, y ↦ Y).

(a) If two relators r₁ ∈ K_{O₁} and r₂ ∈ K_{O₂} have equal keys, then h = G₂T₂⁻¹T₁G₁⁻¹ ∈ ±Ŝ(U).

(b) For type T(2,n), G ρ_r G⁻¹ ∈ Ŝ(U), where ρ_r = T_r⁻¹ β̄_n T_r.

*Proof.* (a) The pair (necklace of the image in ℤ/P ∗ ℤ/Q, χ = Q e_x − P e_y) is a complete conjugacy invariant in G_{P,Q}: x^P is central with χ = PQ ≠ 0 (R24 §4.1). Equal keys therefore give v ∈ {id, ι} such that θ₁(K_{O₁}) and vθ₂(K_{O₂}) have first relators conjugate to (x^P y^Q)^{±1} and partners conjugate in G_{P,Q} up to inversion. Here ι maps the class of x^P y^Q to that of its inverse. By research-g Lemma G0 (Lean `frozen_partner`), θ₁(K_{O₁}) ~AC vθ₂(K_{O₂}). Put ψ = γ₂θ₂⁻¹v⁻¹θ₁γ₁⁻¹. Automorphisms map AC paths to AC paths, so ψ(U) ~AC γ₂θ₂⁻¹v⁻¹θ₁(K_{O₁}) ~AC γ₂(K_{O₂}) ~AC U. Hence μ(ψ) = G₂T₂⁻¹(±I)T₁G₁⁻¹ ∈ Ŝ(U).

(b) This is the hidden-reflection lemma (R24 Prop. 5.3; Lean `hidden_mem_stab`), transported by the frame: Ŝ(U) = GŜ(K_O)G⁻¹. ∎

The sign is irrelevant here, because −I lies in every reference group used (D, G₁₂, G₃₂₅).

The key does not depend on the choice of θ_r. θ_r is unique up to {id, ι, β_n, ιβ_n} and inner automorphisms (R24 §3 for T(2,n)). In G_{n,2}, β_n induces the identity: y² = x⁻ⁿ there, so β_n(y) = y⁻¹x⁻ⁿ = y (Lean `betaN_frozen`). Hence for T(2,n) the key is Aut-invariant, as used in Prop. 4.4. For general T(P,Q), possible further ambiguity could only hide coincidences, never create false ones.

The engine compares every torus relator with the first relator met that has the same key; the source relators are entered first, with frame I. It also checks every transported hidden reflection. A matrix outside the reference group would prove Ŝ(U) infinite, by Lemma 3.1 and R24 Lemma 1.5.

**Positive control C3 (computed).** C3 = (xxyXy, xyyyyyxYY) with its certified order-12 group G₁₂ as reference (`./r25orb --source xxyXy,xyyyyyxYY --cap 18 --store 20 --prodcap 30 --ref "1,-1,0,-1;-1,0,-3,1" --torus-check`):
- 1,351 stored orbits; 1,032 torus relators in 11 families (T(2,3), T(2,7), T(2,9), T(3,4), T(3,5), T(3,8), T(4,7), T(5,9)).
- 384 transported hidden reflections lie outside G₁₂. They take 2 distinct values, among them [[1,0],[5,−1]], first met at orbit (xxyxYXY, xyXyxYY).
- 376 of the 1,023 within-family comparisons lie outside G₁₂.

This agrees with Ŝ(C3) = GL₂(ℤ), and shows that the test detects departures from a finite reference group. At cap 16 (171 orbits) the test already flags 40 hidden reflections outside G₁₂.

**C4 (computed).** `./r25orb --source xxxxyXy,xyyyxYY --cap 28 --store 30 --prodcap 40 --ref d6 --maxorbits 3000000 --torus-check` (149 s), and on the run L table `./r25orb --source xxxxyXy,xyyyxYY --load c4_runL.ckpt --cap 31 --store 33 --prodcap 44 --ref d6 --maxorbits 45000000 --torus-check` (12 min, 1.5 GB):

| table | stored orbits | torus relators | families met | within-family comparisons | outside D | T(2,n) hidden reflections outside D |
|---|---:|---:|---|---:|---:|---:|
| cap 22 / store 26 | 17,006 | 15,557 | 3 | 15,556 | 0 | 0 of 15,553 |
| cap 28 / store 30 | 1,343,182 | 1,309,931 | **5** | 1,309,928 | **0** | 0 of 1,288,406 |
| run L table (closed cap 31 + seeds + long-conjugator edges) | **23,479,544** | **23,066,425** | **6** | **23,066,421** | **0** | 0 of 22,693,457 |

The five families met at cap 28 are:
- T(2,5) with key k_A: 892,106 relators;
- T(2,5) with key k_w: 396,287 relators;
- one T(3,4) family: 21,502 relators;
- one T(5,8) family: 23 relators;
- one T(2,11) family: 13 relators.

On the run L table (2.35·10⁷ orbits) the same families occur:
- k_A: 15,461,119 relators;
- k_w: 7,232,265 relators;
- T(3,4): 372,795 relators;
- T(5,8): 172 relators;
- T(2,11): 73 relators;
- plus a sixth family, T(5,17), with a single relator.
Again **every one of the 22,693,384 T(2,5)-relators lies in one of C4's own two families**, and all 23,066,421 comparisons lie in D. (Run B's final table has 0.67·10⁶ more orbits; it was not re-scanned.)

*Bridge orbits*, those with no relator in the two source families, are few but appear early:
- they make up 54,790 of the 1,343,182 stored orbits and 12,761 of the 252,827 expanded ones (5.0%);
- by canonical length (expanded), 18:1, 19:11, 20:4, 21:43, 22:54, 23:246, 24:214, 25:977, 26:1,205, 27:4,294, 28:5,712;
- the shortest is (xxxyxYXYY, xyxYYxyXY), at canonical length 18, and neither of its relators is of torus type;
- many bridge orbits contain the non-torus relator xxxxyxYYYY.

So **every one of the 1,288,393 T(2,5)-relators met lies in one of the two frozen families of C4 itself**: no third T(2,5) family occurs. By contrast, C3 meets a new T(2,3) family already at cap 18. In the language of Prop. 4.4, Tri(P, r) = Δ₀ for every one of these 1.29·10⁶ torus points. Each of the five families has a single torus frame modulo D.

This confirms, on the closed cap-28 component (2.9 times as many orbits), what Round 24 found on its non-closed cap-26 orbit graph: the same five keys, 449,555 torus coincidences, all in D (R24 §4). Round 24 also ran a fixed-frame run, Fwd(C4, 34), with 4.2·10⁷ torus coincidences, all in D. Three things are new here. First, the T(3,4) family is much more prominent in the closed components (21,502 relators at cap 28 and 372,795 in the run L table, against 2 in R24). Second, the comparisons run over frames of closed Aut-quotient components rather than a state-level forward set. Third, on the run L table there are 2.3·10⁷ comparisons over 2.35·10⁷ distinct Aut-orbits, whereas R24's 4.2·10⁷ were over the states of a forward set, with many states per orbit.

**The two new candidates (computed;** `results/round25_c4_classify.txt`**).**

| class (reference) | table | stored orbits | torus relators | families met | comparisons | outside ref |
|---|---|---:|---:|---|---:|---:|
| U₁₇ (D) | cap 30 / store 32 / prodcap 42 | 105,119 | 104,040 | 2: T(2,3) 80,712, T(2,7) 23,328 | 104,040 | 0 |
| U₁₈ᵃ (G₁₂) | cap 30 / store 32 / prodcap 42 | 56,206 | 56,121 | 2: T(2,5) 55,431, T(2,9) 690 | 56,121 | 0 |
| U₁₈ᵃ (G₁₂) | cap 34 / store 36 / prodcap 46 | 2,109,410 | 2,108,112 | 2: T(2,5) 2,079,769, T(2,9) 28,343 | 2,108,112 | 0 |
| R325 (G₃₂₅) | cap 26 / store 28 / prodcap 38 | 205,108 | 188,900 | 1: T(2,3) 188,900 (R325's second relator is not of torus type) | 188,900 | 0 |

The tables are closed components (R325's run is in `results/round25_c4_runs.txt`). In all three classes **every torus relator met belongs to one of the class's own frozen families**; C4 has three further, small families. In all four candidate classes C4, R325, U₁₇ and U₁₈ᵃ the explored class looks like a union of Aut-translates of a few torus frozen families, glued by short bridges, with every frame comparison inside the certified group. C3 is the opposite: new families from cap 16–18 on, and frames outside its group.

This is an observation about bounded regions (**computed**), not a theorem. Note that the key, and hence the list of families met, is Aut-invariant. So "only the own families occur" is equally consistent with Ŝ = D and with Ŝ = GL₂(ℤ), since σ(U) carries the same keys. Only the frames (Lemma 3.1) can tell the two apart.

## 4. Theory

### 4.1 What the search can and cannot see

**Remark 4.1 (bidirectional = framed one-sided search in the Aut-quotient; proved).** C4 and T_y(C4) are the same vertex of the orbit graph. If an orbit O is reached from C4 with frame G (γ(K_O) ~ C4), it is reached from T_y(C4) by the same edges with frame μ(T_y)G. A meeting of the two search trees at O, with frames G₁ from the C4 side and μ(T_y)G₂ from the T_y side, certifies T_y⁻¹(T_y γ₂)γ₁⁻¹ = γ₂γ₁⁻¹ ∈ S(C4), i.e. a coincidence between two C4-side frames. So a bidirectional search between C4 and T_y(C4) carrying Aut-canonical forms and frames is literally the framed search from C4, and "an orbit coincidence between the two sides certifying T_y" is the event "the monodromy group of the explored component contains T_y". It is decided by the D-coset structure of the frames: the decisive event is a coincidence h ∈ D T_y D (equivalently h ∉ D generating GL₂(ℤ) with D). Genuinely new information comes only from enlarging the explored component (higher caps, seeds, new edge types), which is what §3.1–3.2 do.

**Remark 4.1′ (the monodromy at a finite cap can be smaller than Ŝ; computed).** For U₁₇ = (xxxyXYXy, xyyyyxYYY) (§5) the Lean file proves D ⊆ Ŝ(U₁₇), but the closed search at cap 25 (all 197 orbits of canonical length ≤ 25 expanded) recovers only {±I, ±M₁}, also with long-conjugator edges (|g| ≤ 6 from all orbits of length ≤ 21); the hidden reflection [[2,−3],[1,−2]] of its T(2,3)-relator first appears at cap 28 (2,529 orbits expanded). So an element of Ŝ that is known to exist can be invisible to the search 8 letters above the presentation's length. "Monodromy = D through cap 32" for C4 is evidence of a weaker kind than it looks.

### 4.2 Torus relators control Ŝ(C4)

For a cyclic word r of type T(2,n) (n odd ≥ 3; r^{±1} conjugate to θ(xⁿy²) for some θ ∈ Aut(F)) let ρ_r = μ(θβ_nθ⁻¹), β_n: x ↦ x, y ↦ y⁻¹x⁻ⁿ. By R24 (§3, §5) ρ_r is a well-defined reflection depending only on the conjugacy class of r^{±1}, with ρ_{σ(r)} = μ(σ)ρ_rμ(σ)⁻¹, and for every pair P = (r, s) the hidden reflection lies in Ŝ(P) (R24 Prop. 5.3; Lean `hidden_mem_stab`, `hidden_mem_stab₂`).

**Lemma 4.2 (proved).** N_{GL₂(ℤ)}(D) = D.

*Proof.* c = ρ_Aρ_w = [[2,−3],[1,−1]] ∈ D has trace 1 and determinant 1, hence order 6 and eigenvalues e^{±iπ/3}. Its centraliser in M₂(ℚ) is the field ℚ[c] ≅ ℚ(ζ₆), so its centraliser in GL₂(ℤ) is the unit group of the order ℚ[c] ∩ M₂(ℤ) of the imaginary quadratic field ℚ(ζ₆), which is finite (roots of unity); so C(D) ⊆ C(c) is finite. N(D)/C(D) embeds in Aut(D), which is finite. Hence N(D) is finite and contains D; D is maximal finite (R24 Lemma 1.5), so N(D) = D. ∎

**Proposition 4.3 (proved).** The following are equivalent: (a) Ŝ(C4) = D; (b) for every state P ~AC C4 and every relator r of P of type T(2,n) (any odd n ≥ 3), ρ_r ∈ D. In particular, a single state of the class of C4 with a T(2,n)-relator whose hidden reflection lies outside D proves that Ŝ(C4) is infinite.

*Proof.* (a) ⇒ (b): ρ_r ∈ Ŝ(P) = Ŝ(C4) = D (Lemma 1.3 of R24 and the hidden-reflection lemma). (b) ⇒ (a): let g ∈ Ŝ(C4) \ D and σ ∈ S(C4) with μ(σ) = g. Then P = σ(C4) ~AC C4, and its relators σ(A), σ(w) are of type T(2,5) with hidden reflections gρ_Ag⁻¹ and gρ_wg⁻¹. If both were in D, then gDg⁻¹ = ⟨gρ_Ag⁻¹, gρ_wg⁻¹⟩ ⊆ D, so g ∈ N(D) = D (Lemma 4.2), a contradiction. ∎

Every hidden reflection lies in the index-2 subgroup Γ_τ = ker(det · sgn(M mod 2)) ⊇ D, while T_y ∉ Γ_τ (research-th02 Cor. 8, R24 Remark 3.5). So condition (b) can only ever detect Ŝ(C4) ≠ D, never decide Corollary 3.2 of R24.

### 4.3 The torus triangle as a candidate invariant, and why it fails in general

For a T(2,n)-relator r write u_r = μ(θ)(1,0) and v_r = μ(θ)(n,2) = ±(exponent vector of r) for its (+1)- and (−1)-eigenvectors (well defined up to sign, because the automorphisms preserving the conjugacy class of (xⁿy²)^{±1} have matrices ±I, ±μ(β_n), which fix ±(1,0) and ±(n,2)). Since det(u_r, v_r) = ±2, ρ_r fixes exactly two Farey triangles, T_u(r) ∋ u_r and T_v(r) ∋ v_r, on the two sides of the edge {(v_r ± u_r)/2} (R24 Prop. 5.2). For C4: u_A = (1,0), v_A = (3,2), so Δ₀ = T_u(A); u_w = (0,1), v_w = (2,1), so Δ₀ = T_v(w) (computed by hand and by `round25_c4_leangen.py`).

The *torus key* of (r; s) (type of r and the exact conjugacy class of θ⁻¹(s)^{±1} in ⟨x,y | xⁿy²⟩, normalised over ι) is Aut-invariant: it does not depend on the choice of θ, because β_n induces the identity on ⟨x,y | xⁿy²⟩ (§3.5). Equal keys mean Aut-equivalence up to one frozen move (R24 §4.1, §5; Lean `frozen_partner`; Lemma 3.1). Let k_A = key(A; w), k_w = key(w; A) (distinct: R24 §4.2) and put ε(k_A) = u, ε(k_w) = v. For a state P and a T(2,5)-relator r ∈ P with partner s and key(r; s) ∈ {k_A, k_w} define the **torus triangle** Tri(P, r) = T_{ε(key(r;s))}(r).

**Proposition 4.4 (proved).** (a) Tri(σP, σr) = μ(σ)Tri(P, r) for σ ∈ Aut(F). (b) Tri(C4, A) = Tri(C4, w) = Δ₀ and Tri(T_y(C4), xyxyxyxYXY) = T_yΔ₀ = {(1,0),(2,1),(3,1)} ≠ Δ₀. (c) Ŝ(C4) = D if and only if Tri(P, r) = Δ₀ for every state P ~AC C4 and every relator r of P where Tri is defined. Consequently, **if Tri is constant along AC paths (where defined) in the class of C4, then T_y(C4) is not AC-equivalent to C4 and the AC conjecture is false.**

*Proof.* (a) Keys are Aut-invariant and u_{σr} = μ(σ)u_r, v_{σr} = μ(σ)v_r (use σθ as frame for σr). (b) The values for C4 were computed above; T_y(C4) = (T_y(A), T_y(w)) with T_y(w) = xyxyxyxYXY, so (a) gives Tri = T_yΔ₀. (c) "⇒": let P ~ C4 and key(r; s) = k_A (the case k_w is identical). By the key property there is τ ∈ Aut(F) such that τ(P) lies in the frozen family of C4 attached to k_A, i.e. τ(r) is conjugate to A^{±1} and τ(s) is conjugate to w^{±1} modulo the normal closure of τ(r); hence τ(P) ~AC C4 (research-g Lemma G0, Lean `frozen_partner`). Then τ(C4) ~ τ(P) ~ C4, so μ(τ) ∈ Ŝ(C4) = D. By (a), Tri(P, r) = μ(τ)⁻¹Tri(τP, τr) = μ(τ)⁻¹T_u(A) = μ(τ)⁻¹Δ₀ = Δ₀, as D = Stab(Δ₀). "⇐": if g = μ(σ) ∈ Ŝ(C4) \ D, then σ(C4) ~ C4 and Tri(σ(C4), σ(A)) = gΔ₀ ≠ Δ₀. The final sentence follows from (b) and (c). ∎

So the decisive question is equivalent to the AC-invariance of an explicit, locally computable, basis-sensitive function on the "torus points" of the class — this is the precise content of the Round 24 heuristic "the class of C4 consists of its two frozen families glued along bridges contributing only D".

**Corollary 4.5 (tests against the controls; proved, using R24's certificates).** The analogous torus triangle of C3 = (xxyXy, xyyyyyxYY) (types T(2,3), T(2,7), hidden group of order 12) is *not* constant on the AC class of C3, and the triangle of the T(2,3)-relator xyxYXY of AK(3) = (xxxYYYY, xyxYXY) is not constant on the class of AK(3). Here the triangle of C3 is defined exactly as for C4 (keys of C3's two relators, sides chosen so that both give the triangle Δ_{C3} fixed by C3's hidden group), and for AK(3), whose only T(2,n)-relator is xyxYXY (type T(2,3); xxxYYYY is of type T(3,4)), with either choice of side. *Proof.* The proof of 4.4(c) "⇐" applies verbatim: Ŝ(C3) = GL₂(ℤ) and Ŝ(AK(3)) = GL₂(ℤ) are certified (R24 §2.2 and §4.3: certificates for ε_x, swap and x ↦ xy, whose matrices generate GL₂(ℤ)). A Farey triangle T has finite stabiliser, so one of these three certified matrices, g = μ(σ), moves T = Tri(U, r); then σ(U) ~AC U and Tri(σU, σr) = gT ≠ T. ∎ (For P1, P2, R279, also certified to have Ŝ = GL₂(ℤ), the same argument applies to each of their torus relators; for relators of no torus type Tri is undefined.) Hence **"the torus triangle is an AC invariant" is false as a general principle**: any proof for C4 must use something that distinguishes the class of C4 from that of C3 — in the data, the absence of new torus families (in C3 the group becomes infinite after expanding four orbits of canonical length 14–15, §5; R24 §4.4 found new torus families and a third hidden reflection at canonical length 16).

### 4.4 Why every coincidence lies in D (what is understood)

Every cycle of the explored component contributes monodromy in D. The mechanisms that are understood are local: (1) state stabilisers (the source state has stabiliser {±I} modulo Inn and Σ, and every one of the 4,191 stabiliser elements met, transported by the frames, lies in D); (2) frozen-family cycles, whose monodromy is a hidden reflection, and these lie in D as long as only the six allowed T(2,5)-words (and T(2,n)-words with reflections in D) occur (Prop. 4.3); (3) commuting squares of moves on different relators (trivial monodromy). Section 3.5 adds (4): frozen moves with unbounded conjugators inside each torus family met (five families for C4, all with torus frames constant modulo D). The data are consistent with the hypothesis that the cycle space of the class is generated by such local cycles, and Prop. 4.4 shows that this hypothesis, made precise as the invariance of Tri, is equivalent to Ŝ(C4) = D. Nothing here proves it, and Remark 4.1′ shows that even proved elements of Ŝ can be invisible at moderate caps. No invariant separating C4 from T_y(C4) was found; by R24 Lemma 5.1 (Lean) it cannot factor through a quotient that does not already obstruct C4, by R24 Lemma 1.3 it cannot be Aut-invariant, and by Corollary 4.5 it cannot be a class-independent property of torus relators.

**External caveat.** AC-trivial balanced presentations can need extremely long AC paths. Lishak (2017) constructs two-generator, two-relator balanced presentations of the trivial group for which the number of relator applications needed to prove a generator trivial, and with it the length of any AC-trivialisation, grows faster than any tower of exponentials of fixed height in the presentation length. Bridson (2015) proves large lower bounds for AC-trivialisations from rank 4 on, via Dehn functions. (External; abstracts checked at arxiv.org/abs/1504.00418 and arxiv.org/abs/1504.04187.) So the absence of a path through canonical length 32 says little about AC-equivalence.

## 5. Survey: double-torus classes with maximal finite certified subgroups

**Method (computed).** `experiments/round25_c4_survey.py --engine ./r25orb --lmax 13 --lmin 10 --ltot 18`: all cyclic words of T(2,n)-type (n = 3, 5, 7, 9, 11) up to length 13 by upward Whitehead search from x²yⁿ with frames (158, 58, 24, 24, 24 words), all pairs (r, s) of total length 10–18 with det(ab r, ab s) = ±1 whose hidden reflections satisfy tr(ρ_rρ_s) = ±1 (so ⟨ρ_r, ρ_s⟩ is dihedral of order 12 or 6, R24 Prop. 5.3): 358 pairs in **18 Aut-classes**; triviality of the group by GAP coset enumeration over the trivial subgroup (index 1): **14 trivial**, 4 nontrivial (index 120, 120, 120, 2184). Output `results/round25_c4_survey.jsonl`.

The 14 trivial classes: C4, C3, R48, R107, R137 (Round 24's candidates and control), six members of the families (xxxyy, xy^{k+1}xY^k) and (xxyXy, xy^{k+3}xY^k) of length 10–16, and **four new classes**: U₁₇ = (xxxyXYXy, xyyyyxYYY) (types T(2,3), T(2,7); tr = −1, hidden group of order 6, order 12 with −I), U₁₈ᵃ = (xxxyXXy, xyyyyyyxYYY) (T(2,5), T(2,9)), U₁₈ᵇ = (xxxyy, xyyyyyyxYYYYY) (T(2,3), T(2,11)), U₁₈ᶜ = (xxyXy, xyyyyyyyxYYYY) (T(2,3), T(2,11)).

**Lean (proved).** `lean/ACResearch/Round25/C4Survey.lean` (generated by `python3 experiments/round25_c4_leangen.py N17=xxxyXYXy,xyyyyxYYY:iota N18a=xxxyXXy,xyyyyyyxYYY N18b=xxxyy,xyyyyyyxYYYYY N18c=xxyXy,xyyyyyyyxYYYY`; reuses the Round 24 framework `hidden_mem_stab`, `hidden_mem_stab₂`, `mem_stab_of_inv_both`, `le_mu_of_words`, `matOf`) proves `GN17_le_mu_stab`, `GN18a_le_mu_stab`, `GN18b_le_mu_stab`, `GN18c_le_mu_stab`: every matrix of an explicit 12-element group (closure, length and no-duplicates checked by `decide`) is μ of an element of S(U). The groups: D for U₁₇ (with ι) and U₁₈ᵇ, G₁₂ (R24's group of R48 and R137) for U₁₈ᵃ and U₁₈ᶜ. Compiles in ≈ 14 s after `lake build ACResearch.Round24.Chirality`; `#print axioms`: propext, Classical.choice, Quot.sound; no `sorry`, no `native_decide`. Hence for each of the four, Ŝ(U) is either that group of order 12 or infinite, and in the first case U is a counterexample (R24 Lemma 1.4).

**Closed orbit-graph classification (computed;** `./r25orb --source P --cap L+8 --store L+10 --prodcap L+20 --ref none --maxorbits 2500000 --timelimit 150 --stop-infinite`, cap ≥ 22):

| class | length | result |
|---|---:|---|
| (xxxyy, xyyxY) | 10 | infinite after 1 expansion (reaches length 10 → shorter orbits) |
| (xxxyy, xyyyxYY) | 12 | infinite; reaches an orbit of canonical length 6 |
| C4 | 14 | order 12 (= D), component at cap 22 closed (878 orbits) |
| (xxxyy, xyyyyxYYY) | 14 | infinite; reaches canonical length 10 |
| C3 (xxyXy, xyyyyyxYY) | 14 | **infinite after 4 expansions** (canonical lengths 14, 15) |
| R48 | 15 | order 12, closed at cap 23 (1,979 expanded) |
| R107 | 16 | order 12, closed at cap 24 (689 expanded) |
| R137 | 16 | order 12, closed at cap 24 (276 expanded) |
| (xxxyy, xyyyyyxYYYY) | 16 | infinite; reaches canonical length 6 |
| (xxyXy, xyyyyyyxYYY) | 16 | infinite after 41 expansions |
| **U₁₇** | 17 | **finite**, closed at cap 25 (197 expanded; recovered group only of order 4, Remark 4.1′) |
| **U₁₈ᵃ** | 18 | **order 12 (G₁₂), closed at cap 26 (307 expanded)** |
| U₁₈ᵇ | 18 | infinite; reaches canonical length 10 |
| U₁₈ᶜ | 18 | infinite after 56 expansions |

**Deep runs for the two persistent new classes (computed).** U₁₈ᵃ, reference G₁₂ (generated by [[1,−1],[0,−1]] and [[−1,0],[−3,1]]): closed at **cap 34** (store 36, prodcap 46): all 377,668 orbits of canonical length ≤ 34 expanded, 2,109,410 stored, 3,910,623 coincidences, **0 outside G₁₂** (3.4 min). U₁₇, reference D: closed at **cap 33** (store 35, prodcap 45): all 689,738 orbits of length ≤ 33 expanded, 5,028,301 stored, 10,286,959 coincidences, **0 outside D** (9 min). With `--ref none` the recovered matrices generate G₁₂ (U₁₈ᵃ, from cap 26 on) and D (U₁₇, from cap 28 on; at cap 25 only {±I, ±M₁}, Remark 4.1′). Both classes thus behave like C4, R48, R107, R137 (persistent to 16 above their own length) and unlike C3. Their torus keys (exact conjugacy invariants of the transported partners, `results/round25_c4_classify.txt`) are different from each other and from those of C4, R48, R107, R137, C3; so none of these classes is Aut-equivalent to another by a single frozen move. Whether they are AC-equivalent up to Aut to one of the older candidates is open.

None of the orbits of U₁₇, U₁₈ᵃ, R48, R107, R137, R325, C3, AK(3) occurs in C4's 2.3·10⁷-orbit component (`--lookup`); the only hit is T_y(C4), which is the source orbit itself (as it must be). The parallel lineage's `experiments/i_autreal_sweep_cap25.txt` seeds were surveyed in R24; no residual list of length 17–18 classes is available locally (the published nahomar lists are not in either repository), so the new classes come from the exhaustive double-torus enumeration above.

## 6. What remains open

1. **The decisive questions, unchanged:** is T_y(C4) = (xxxxxyy, xyxyxyxYXY) ~AC C4? Is R325 ~AC (XXyxYxy, XyxyyxYYY)? Equivalently (Prop. 4.4), is the torus triangle constant on the class of C4?
2. Whether Ŝ(C4) is contained in Γ_τ, in a congruence subgroup such as Γ⁰(3)^±, or equals D: any of these disproves AC; none is accessible to the methods here.
3. The two new persistent classes U₁₇ and U₁₈ᵃ: are they AC-equivalent (up to Aut) to C4, R48, R107 or R137? (Their torus keys differ from all of these; U₁₈ᵃ has the group G₁₂ of R48 and R137, U₁₇ the group D of C4 and R107.) Their decisive presentations (R24 Theorem 3.1 transported; computed with `python3 experiments/round24_chirality_decisive.py --group U17 xxxyXYXy,xyyyyxYYY "-1,0,0,-1;-1,0,-1,1;-1,3,0,1"` and `--group U18a xxxyXXy,xyyyyyyxYYY "1,-1,0,-1;-1,0,-3,1"`): **U₁₇ is a counterexample iff (yxyxyxYXXYx, yxxxxxyXX) (length 20, the image under [[1,1],[1,0]]) is not AC-equivalent to U₁₇; U₁₈ᵃ is a counterexample iff (xYxYxyXyXy, xyyyyyxYYYY) (length 21, image under [[1,0],[−1,1]]) is not AC-equivalent to U₁₈ᵃ.** (Fixed triangles: Δ₀ for U₁₇, {(0,1),(1,1),(1,2)} for U₁₈ᵃ; neither decisive double coset contains a signed permutation matrix.)
4. How far the search's blind spot (Remark 4.1′) extends: a search that also uses multi-factor frozen moves (products of several long conjugates, i.e. general elements of the normal closure in the torus-knot group) would see all hidden reflections at once.
5. **Torus families of the class (§3.5).** Does the AC class of C4 meet only finitely many torus families up to Aut? Does every T(2,5)-relator of the class lie, up to Aut, in one of C4's own two frozen families? Both hold in every region explored so far, including U₁₇, U₁₈ᵃ and R325 with their own families, and both fail for C3 by cap 18. Neither statement alone decides Ŝ, because keys are Aut-invariant. They would, however, reduce Prop. 4.4 to finitely many families, each with a well-defined torus frame modulo Ŝ.

## 7. Leads for Round 26

1. **Frozen-family–level search instead of state-level search.** The AC class is the connected component of the bipartite incidence graph between states and frozen families F(r, [s]_r) = {(r, s′) : s′ conjugate to s^{±1} in ⟨x,y | r⟩}. For torus relators r the family is described exactly by conjugacy classes in the torus-knot group (normal forms in ℤ/2 ∗ ℤ/n plus the central exponent). A search whose vertices are (Aut-orbits of) frozen families — moving along a family costs nothing — would remove the blind spot of Remark 4.1′ and make the bridges of C4's class explicit. The engine's `--seeds`/`--lc` options are a first step (they found 234 orbits outside the cap-31 component from one frozen move with |g| ≤ 8 and 2.3·10⁵ from |g| ≤ 6 edges, all with frames in D).
2. **Bridge classification and a proof attempt for Tri-invariance (Prop. 4.4).** `--torus-check` (§3.5) now computes exact torus keys and torus frames for every stored orbit: 40 s per 10⁶ orbits. C4's closed cap-28 component has 0.96 relators of the two T(2,5) families per orbit.
   - The engine now lists bridge orbits, those with no relator of key k_A or k_w: 5% of the expanded orbits at cap 28, the shortest being (xxxyxYXYY, xyxYYxyXY) at canonical length 18. Classify their non-torus relators; xxxxyxYYYY recurs. Trace how paths through bridges and through the T(3,4), T(5,8) and T(2,11) families re-enter the T(2,5) families.
   - Look for a combinatorial reason why every bridge path re-enters the T(2,5) families with frame in D, for instance syllable length in the torus-knot groups G_A and G_w.
   - For U₁₈ᵃ, U₁₇ and R325 there are no foreign families at all in the explored region, so these may be the cleanest test cases.
   - Test every rule on C3, where it must fail by canonical length 16–18.
3. **Deeper runs and the new candidates.**
   - C4 is now closed through canonical length 32 (run B, checkpoint `c4_runB.ckpt`, 1.0 GB; regenerable from scratch in about 2 h on one core).
   - Cap 33 with store 33 is feasible in memory: roughly 1.6·10⁷ further expansions, extrapolating a growth factor of 2.3 per letter, and about 2.8·10⁷ stored orbits (≈ 1.8 GB). That is about 1.5–2 h on one core, split into checkpointed jobs within the 90-minute limit. Keeping store ≥ cap + 2, as in runs A and L, would need disk-backed tables.
   - Long-conjugator edges should be extended from orbits of length ≤ 24 to ≤ 28.
   - U₁₈ᵃ and U₁₇ (decisive presentations of length 21 and 20, §6) should be pushed to the same depth as C4.
   - U₁₇'s late hidden reflection (Remark 4.1′) should be used as a benchmark for any improved search.

## Files

- `experiments/round25_c4_orbit.cpp` — framed, closed Aut-quotient search (new engine). Options: `--seeds`, `--lookup`, long-conjugator edges (`--lc`, `--lcmax`), checkpoints (`--save`, `--load`), `--canon-stdin`, `--selftest`, `--noclosure` emulation, `--stop-infinite`, and the torus-family frame test `--torus-check` (§3.5).
- `experiments/round25_c4_chain2cert.py` — certificate builder and independent re-derivation (coordinator format and `ordinary-ac-elementary-v1`).
- `experiments/round25_c4_seeds.py` — one-step long-conjugator frozen-move seeds.
- `experiments/round25_c4_survey.py` — double-T(2,·) survey with GAP triviality test.
- `experiments/round25_c4_leangen.py` — generator of `C4Survey.lean`.
- `lean/ACResearch/Round25/C4Survey.lean` — order-12 subgroups of Ŝ for the four new classes (Lean).
- `lean/ACResearch/Round25/C4CtrlD6_0.lean`, `C4CtrlD6_4.lean` — kernel-checked control certificates (−I and −M₂ for C4).
- `certificates/round25_c4_ctrl_d6_{0..5}.json`, `…_elem.json` — six certificates realizing generators of D for C4.
- `results/round25_c4_runs.txt` — engine reports for C4 (runs A, S, L, B, lookups, torus checks including the C3 control) and R325; `results/round25_c4_survey.jsonl` — survey pairs and classes; `results/round25_c4_classify.txt` — classification runs, torus keys, and deep and torus runs of U₁₇ and U₁₈ᵃ.
- Not committed, because they are large and regenerable: the checkpoints `c4_runA.ckpt`, `c4_runS.ckpt`, `c4_runL.ckpt`, `c4_runB.ckpt` (0.97–1.01 GB each), `r325_run.ckpt` and `r325_runSL.ckpt` (0.73 GB each) in the scratch directory `/tmp/claude-0/s/481689775154/scratchpad/c4/`. They can be rebuilt with the commands of §3.1–3.3.

## References

- R24: `research/round-24-chirality.md` (Lemmas 1.1–1.5, Cor. 3.2, Cor. 3.4, Prop. 5.2, Prop. 5.3, Lemma 5.1; Lean `lean/ACResearch/Round24/Chirality.lean`), and `research/round-24.md`.
- research-g Lemma G0, research-th02 (Thm. 1, Cor. 8, Prop. 9), research-n, research-th14 (Theorem A: one stabilization makes the AC class Aut(F₃)-invariant; certificate th14_c4_invy_stable1.json): parallel lineage `/home/user/ac-lineage-hopeful` (read-only), as cited in R24.
- J. H. C. Whitehead, On equivalent sets of elements in a free group, Ann. of Math. 37 (1936) 782–800; P. J. Higgins, R. C. Lyndon, Equivalence of elements under automorphisms of a free group, J. London Math. Soc. (2) 8 (1974) 254–258 (peak reduction for tuples of cyclic words; external, classical).
- J. Nielsen, Die Isomorphismengruppe der freien Gruppen, Math. Ann. 91 (1924) 169–209 (ker μ = Inn; external).
- M. R. Bridson, The complexity of balanced presentations and the Andrews–Curtis conjecture, arXiv:1504.04187 (2015), https://arxiv.org/abs/1504.04187 (external).
- B. Lishak, Balanced finite presentations of the trivial group, J. Topol. Anal. 9(2) (2017) 363–378, doi:10.1142/S1793525317500182, arXiv:1504.00418, https://arxiv.org/abs/1504.00418 (external; bibliographic data checked with Crossref).
- D. S. Silver, W. Whitten, S. G. Williams, Knot groups with many killers, Bull. Aust. Math. Soc. 81(3) (2010) 507–513, doi:10.1017/S0004972709001051, arXiv:0909.3275 (external; bibliographic data checked with Crossref and the arXiv API; the content summary, that torus-knot groups have infinitely many Aut-inequivalent weight elements, is from memory).
