# Round 27, track `cokernel`: two new necessary conditions for a quotient that obstructs AK(3), and Baumslag-type coordinates that close towers no BS or torus coordinate reaches (including ⟨x,y | [x²,y²]ᵐ⟩ for all m)

2026-12-13. **No disproof is claimed.** Every result below is one of three things:
- a necessary condition on a hypothetical obstructing quotient;
- a closure of a specific quotient or family;
- a census.

Labels follow the Round 24 plan: *Lean* (theorem name given), *proved* (by hand here), *computed* (with command), *conjectured*, *external* (with citation).

## Summary

1. **Theorem V (Lean, `Cokernel.theoremV`).** Let φ: F₂ ↠ Q, and suppose some w with nonzero exponent-sum vector has φ(w) of finite order. Then φ(AK(3)) ~AC φ(x, y).
   - **Corollary V1 (Lean):** an obstructing quotient has ker φ ⊆ F₂′, i.e. Q^ab ≅ ℤ².
   - The three towers Round 26 left open — ⟨x,y | bᵐ⟩, ⟨x,y | cᵐ⟩, ⟨x,y | (x³y⁻⁴)ᵐ⟩ — are closed for every m (Lean).
   - The same theorem holds for P1 = C6 and P2 (Lean, `CokernelP.theoremV_P1/P2`). It uses BS(2,3) coordinates and a new elementary proof that P1 and P2 present the trivial group.
   - Ingredient: a "modulus lemma" for quotients of BS(p,q) (Lean).

2. **Theorem W (proved; ellipticity computed).** Finite order of φ(w), where some automorphic image of w is elliptic in a BS(3,4) cokernel, forces non-obstruction. This closes, for all m, the towers of [x²,y], [x,y²], [x³,y], [x,y³] (Lean for [x,y³]), [x²,y³] and others.

3. **Census of AK(3)'s coordinates (computed).** AK(3)'s cyclic-AC component at cap 24 has 197,870 orbits and 153,580 distinct relators up to symmetry. For each relator s:
   - 71.2% are fibered (G_s′ free of finite rank), and a further 22.2% are ascending HNN extensions of a finitely generated free group. Both kinds are residually finite, so barrier (b) below applies to 93.4% of the coordinates.
   - 1.0% (1,564 relators, in 774 distinct Aut(F₂)-orbits) have **Alexander polynomial 1**, i.e. G_s′ is perfect. Of these, 871 are ascending (residually finite) and 693, including BG, are not.

4. **Baumslag–Gersten coordinate.** AK(3) ~AC (s, t) with s = yx⁻¹y⁻¹x²yxy⁻¹x⁻¹ (Lean certificate `CokernelBGCert.acEquiv_bg`, 70 moves; also accepted by the coordinator's independent verifier). F₂/⟨⟨s⟩⟩ is the Baumslag–Gersten group BG = ⟨a, b | [a, a^b] = a⟩. All finite quotients of BG are cyclic (Baumslag 1969).
   - **Theorem BG (Lean, `CokernelBG.not_obstructs_of_bg_torsion`).** If the image of x has finite order in Q/⟨⟨φ(s)⟩⟩, φ does not obstruct AK(3).
   - Lean corollaries:
     - finite quotients never obstruct (`not_obstructs_of_finite`, a re-proof);
     - **for an explicit R ∈ F₂″ (length 34), AK(3) is AC-trivial in ⟨x,y | Rᵐ⟩ for every m ≥ 1** (`ak3_acTrivial_RF`, with `RF_mem_second_derived`).
   - **Theorem BG′ (proved; ellipticity computed).** Finite order of an automorphic image of a BG-elliptic word forces non-obstruction. This closes, for all m, the towers of:
     - [x,[x,y]] and [y,[x,y]], which no BS(3,4) image reached;
     - 20 of the 30 classes of cyclic words in F₂″ of length ≤ 22, including all classes of length 14, 16 and 18.
   - **Six more Baumslag-type coordinates** (census relators (g xʲ g⁻¹)⁻¹ x (g xʲ g⁻¹) x⁻², e.g. g = y², j = 1) obey a generalized Baumslag lemma (Lean `CokernelBGGen.baumslag_gen`). One of them, sY2 (relation c⁻¹xc = x² with c = y⁻²xy²; own Lean certificate `CokernelY2Cert.acEquiv_Y2`, 44 moves), gives two more towers closed **for every m ≥ 1** (Lean):
     - **⟨x,y | [x²,y²]ᵐ⟩** (`CokernelL20.ak3_acTrivial_x2y2`). Modulo sY2, [x²,y²] = x⁻²c², and g = x⁻²c² satisfies g⁻¹xg = x⁴. So gᵐ = 1 forces x^{4ᵐ−1} = 1, then x = 1 by Lemma B′, and the cokernel is cyclic. [x²,y²] was elliptic in no BS(3,4) or BG frame searched; AC search had reached only m ≤ 4, and coset enumeration failed for m = 5–8.
     - the F₂″ tower of the length-20 class XXYYxxyXXyxxYYXXyxxy, which BG′ did not reach (`CokernelL20.ak3_acTrivial_RL`, for its image under x ↔ y).
   - Total: **22 of the 30 F₂″ classes of length ≤ 22 (13 of their 18 Aut(F₂)-orbits) are closed for all m.** The class L22_10 lies in the Aut-orbit of the length-20 class above (computed, `round27_cokernel_f2pp_orbits.py`), so the Aut-closure certificates transfer the Lean theorem to it. The 8 remaining classes form 5 Aut-orbits; every automorphic image searched (depth 5) is hyperbolic for both BG and sY2 (computed, `round27_cokernel_y2.py --general`).

5. **Barriers (proved).** They explain why the BG coordinate succeeds where the others fail.
   - **(a)** A coordinate whose cokernel has G_s″ free and nontrivial can never close a tower ⟨Rᵐ⟩ with R ∈ F₂″, m ≥ 2, by the metabelian-cokernel criterion. This covers BS(3,4), B₃, torus and all fibered coordinates.
   - **(b)** A coordinate with residually finite cokernel fails on such a tower for all m in some m₀ℤ. If also Δ_s = 1, this holds for every R ∈ F₂′ with R̄ ≠ 1.
   - The derived subgroup of BG is perfect, so BG″ is not free, and BG is not residually finite. So BG escapes both barriers; so does the sY2 cokernel, which contains BG-type subgroups (§5).

6. **Surviving class.** An obstructing quotient must satisfy (S1)–(S6) (§7). The two new conditions are:
   - (S1) Q^ab ≅ ℤ²;
   - (S5) for every α ∈ Aut(F₂), Q/⟨⟨φα(s)⟩⟩ is a non-cyclic quotient of BG. In particular it is infinite, not residually finite and not residually solvable, and in it every BG-elliptic element has infinite order. The same non-cyclicity holds for the six other Baumslag-type coordinates, and for sY2 every sY2-elliptic element has infinite order (Theorem Y2′, §5).

   Open test cases: the 8 F₂″ classes of length 20–22 (5 Aut-orbits, representatives XXYYxyyxYXXyxYYXyxxy, XXXYYxxyyxYXYXXyyxxYxy, XXXYYxyXyxxxYXXYXyxxxy, XXXYYxyxyxYXXYXyyxxYxy, XXXYYxyyxxYXXYXyyxYxxy) that no coordinate of this report is known to reach. The earlier test case [x²,y²]ᵐ is now closed for all m (Lean, item 4).

7. **C4 (proved, from the Round 26 Lean family and TH10).** If φ(x) or φ(xy) has finite order, φ does not obstruct C4. This removes the divisibility condition in TH10 Corollary C1. No BS-type or BG-type coordinate of C4 is known.

## 0. Conventions, files, reproduction

- Words: x, y, X = x⁻¹, Y = y⁻¹.
- In the text, [a,b] = a⁻¹b⁻¹ab and a^b = b⁻¹ab. Mathlib's ⁅a,b⁆ = aba⁻¹b⁻¹ is used inside Lean only.
- ev(w) = (e_x, e_y). AC moves are the Round 24 `ACEquiv` moves. φ obstructs U iff φ(U) ≁AC φ(x,y).
- AK(3) = (x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹). C′ = c³x⁻¹y² with c = x⁻¹y⁻¹xy (Round 26). r₂ = x⁻¹y³xy⁻⁴, s₂ = x⁻¹y⁻¹x²y⁻¹.

| File | Content |
|---|---|
| `lean/ACResearch/Round27/Cokernel.lean` | modulus lemma, Theorem V, Corollary V1, towers b, c, x³y⁻⁴, [x,y³] |
| `lean/ACResearch/Round27/CokernelCert.lean`, `CokernelAutCert.lean` | generated certificates: AK(3) ~ M₃; AK(3) ~ σ(AK(3)) for 7 Nielsen generators σ |
| `lean/ACResearch/Round27/CokernelP.lean`, `CokernelPCert.lean` | P1, P2: triviality, BS(2,3) lemma, Theorem V |
| `lean/ACResearch/Round27/CokernelBGCert.lean` | generated: AK(3) ~ (sBG, tBG), 70 moves |
| `lean/ACResearch/Round27/CokernelBG.lean` | n ∣ 2ⁿ−1 ⇒ n = 1; Baumslag's lemma; Theorem BG; finite corollary; F₂″ tower `ak3_acTrivial_RF` |
| `lean/ACResearch/Round27/CokernelBGGen.lean` | generalized Baumslag lemma (Lemma B′) |
| `lean/ACResearch/Round27/CokernelY2Cert.lean` | generated: AK(3) ~ (sY2, tY2), 44 moves |
| `lean/ACResearch/Round27/CokernelL20.lean` | coordinate sY2: no-go theorem `not_obstructs_of_y2_torsion`; RL ∈ F₂″; towers ⟨RLᵐ⟩ (`ak3_acTrivial_RL`) and ⟨[x²,y²]ᵐ⟩ (`ak3_acTrivial_x2y2`) closed for all m |
| `experiments/round27_cokernel_leangen.py`, `_leangen_p.py`, `_bg_cert.py` | certificate generators; each replays its move lists in Python first |
| `experiments/round27_cokernel_britton.py` | exact Britton reduction in BS(3,4); Theorem W search |
| `experiments/round27_cokernel_bg.py` | exact Britton reduction in BG (HNN of BS(1,2)); Theorem BG′ search |
| `experiments/round27_cokernel_coord_census.py`, `_census_path.py` | decoding of the engine queue; Alexander polynomial; Brown test (vertex form, see §4); path extraction and independent re-verification |
| `experiments/round27_cokernel_whitehead.py` | Whitehead classification of census relators up to Aut(F₂) |
| `experiments/round27_cokernel_sigma.py` | one-sided Magnus/Brown test: fibered / ascending HNN / neither |
| `experiments/round27_cokernel_bglike.py`, `_bglike_cert.py` | Baumslag-type census coordinates; their coordinator certificates |
| `experiments/round27_cokernel_y2.py` | sY2-ellipticity: window-2 test, and the general test in the free product E * O of two chain groups (§5) |
| `experiments/round27_cokernel_f2pp_orbits.py` | Aut(F₂)-orbits of the 30 F₂″ classes of length ≤ 22 |
| `experiments/round27_cokernel_autimg_gap.py` | GAP batch: Baumslag-type coordinates against automorphic images of a tower relator |
| `experiments/round27_cokernel_unit_gap.py` | GAP batch: is ⟨x,y \| s, Rᵐ⟩ cyclic, for census coordinates s with Δ_s = 1 |
| `experiments/round27_cokernel_f2pp_enum.py`, `_f2pp_batch.py` | enumeration of F₂″ words; tower searches |
| `experiments/round27_cokernel_gap_checks.g`, `_bg_checks.g` | GAP checks |
| `results/round27_cokernel_*.txt` | outputs (listed in the sections below) |
| `certificates/round27_cokernel_*.json` | the BG-pair and (y², 1)-pair certificates, and 9 quotient certificates |

Reproduction (Lean takes seconds per file; every other step is under 5 minutes unless stated):
```
python3 -B experiments/round27_cokernel_leangen.py; python3 -B experiments/round27_cokernel_leangen_p.py
cd lean && export PATH=$HOME/.elan/bin:$PATH
nice -n 10 lake build ACResearch.Round27.CokernelL20 ACResearch.Round27.CokernelP ACResearch.Round27.CokernelAutCert
cd ..
g++ -O2 -std=c++17 -o QN experiments/round26_qn_bfs.cpp
./QN --R xyXY --m 12 --cap 24 --symm D8 --dir D24 --time 240 --expect 2          # free run, 3 s
python3 -B experiments/round27_cokernel_coord_census.py D24/queue.bin 24          # census, 26 s
python3 -B experiments/round27_cokernel_whitehead.py D24/queue.bin 24 unit          # 774 Aut-orbits, 25 s (deg1: 1,094)
python3 -B experiments/round27_cokernel_sigma.py D24/queue.bin 24                  # fibered/ascending/neither, 30 s
python3 -B experiments/round27_cokernel_bglike.py D24/queue.bin 24 8 4             # 7 Baumslag-type coordinates, 20 s
python3 -B experiments/round27_cokernel_census_path.py D24/queue.bin 24 XXYYXyyxYYxyy > P2.txt
python3 -B experiments/round27_cokernel_bglike_cert.py P2.txt XXYYXyyxYYxyy y2_1 --lean Y2   # (y^2,1) certificate
python3 -B experiments/round24_coordinator_acverify.py certificates/round27_cokernel_ak3_bglike_y2_1.json
python3 -B experiments/round27_cokernel_census_path.py D24/queue.bin 24 XXYXyxYxy > P.txt
python3 -B experiments/round27_cokernel_bg_cert.py P.txt                            # BG certificate
python3 -B experiments/round24_coordinator_acverify.py certificates/round27_cokernel_ak3_bg_pair.json
python3 -B experiments/round27_cokernel_bg.py --depth 4 --maxlen 50 --f2pp 14,16,18,20
python3 -B experiments/round27_cokernel_f2pp_orbits.py 22                          # 30 classes, 18 Aut-orbits, 2 s
python3 -B experiments/round27_cokernel_y2.py --general --depth 5 --maxlen 56 XXYYxxyy XXYYxyyxYXXyxYYXyxxy   # 1 s
python3 -B experiments/round27_cokernel_britton.py --depth 7 --maxlen 70
nice -n 10 gap -q -o 2g experiments/round27_cokernel_bg_checks.g < /dev/null
nice -n 10 gap -q -o 2g experiments/round27_cokernel_gap_checks.g < /dev/null
python3 -B experiments/round24_coordinator_quotient_replay.py certificates/round27_cokernel_ak3_x*.json \
    certificates/round27_cokernel_ak3_f2pp_2.json certificates/round27_cokernel_f2pp_*.json   # 9 of 9 OK
```
Every Lean theorem named here depends only on `[propext, Classical.choice, Quot.sound]` (the `#print axioms` lines are at the end of each file). There is no `sorry` and no `native_decide`. Certificates are checked by kernel `decide` on the Round 24 checker `Cert.check`.

## 1. The modulus lemma (Lean)

**Lemma 1 (Lean: `HasMod`, `.stable`, `.mul`, `.inv`, `.pow`, `hasMod_word`).** Let t⁻¹aᵖt = a^q in a group, p, q ≥ 1. Say g has *modulus* (P, Q) if g⁻¹a^{Pj}g = a^{Qj} for all j ∈ ℤ.
- t has modulus (p, q).
- a and 1 have modulus (1, 1).
- Moduli multiply under products, swap under inverses, and are raised to powers under powers.

So the image of a word with t-exponent k has a modulus with Q = P·(q/p)^k.

**Corollary 2 (Lean: `torsion_of_hasMod`).** If p ≠ q, k ≠ 0 and gⁿ = 1, then a has finite order.

The bound is sharp (computed, `results/round27_cokernel_gap_checks.txt`; all of these groups are metabelian):
- ⟨C′, b²⟩ has order 14 = 2(4² − 3²);
- ⟨C′, b³⟩ has order 111 = 3(4³ − 3³);
- ⟨x⁻¹y²xy⁻³, x²⟩ has order 10;
- ⟨x⁻¹y²xy⁻³, x³⟩ has order 57.

## 2. Theorem V (Lean)

**Theorem V.** Let φ: F₂ ↠ Q, w ∈ F₂ with ev(w) ≠ 0, and φ(w)ⁿ = 1 for some n ≥ 1. Then φ(AK(3)) ~AC φ(x, y).

*Proof.*

*Case e_x ≠ 0 (`theoremV_caseB`).*
- AK(3) ~AC M₃ = (r₂, s₂) (Lean `acEquiv_m3`).
- In Q/⟨⟨φr₂⟩⟩ put t = x̄ and a = ȳ. Then t⁻¹a³t = a⁴, and w̄ has t-exponent e_x ≠ 0.
- Corollary 2 makes a of finite order. Round 26's `bs34_descent` then makes the quotient metabelian (`metabelian_of_bs34'`).
- TH05 Theorem 1⁺ (Lean `pair_metabelian_cokernel`) applies with the basis (y⁻¹, xy⁻²) (`acEquiv_pq2`).

*Case 2e_x + e_y ≠ 0 (`theoremV_caseA`).*
- Use (C′, A) ~ AK(3) (Round 26). In the cokernel put t = ȳ and a = c̄, so x̄ = t²a³.
- Then w̄ has t-exponent 2e_x + e_y, c̄ has finite order, and Round 26's `not_obstructs_of_cokernel_torsion` finishes.

If ev(w) ≠ 0, then e_x ≠ 0 or 2e_x + e_y ≠ 0. ∎

**Corollary V1 (Lean `ker_le_commutator_of_obstructs`).** If φ obstructs AK(3), then ker φ ≤ [F₂, F₂], so φ induces Q^ab ≅ ℤ².

Hence an obstructing Q has no nontrivial normal subgroup N with N ∩ [Q,Q] = 1. *Proof:* such an N lifts to K′ ⊄ F′ with K′ ∩ F′ = ker φ. Combine V1 with TH05 Cor. 2.1. ∎

**Corollary V2 (Lean `ak3_acTrivial_tower`, `_b`, `_c`, `_a`).** AK(3) is AC-trivial in ⟨x,y | Rᵐ⟩ for every m ≥ 1 and every R with ev(R) ≠ 0. This includes b, c = y⁻¹x³yx⁻⁴ and x³y⁻⁴, the towers Round 26 left open.

GAP agrees (computed):
- ⟨r₂, b²⟩ has order 14, ⟨r₂, b³⟩ order 111, ⟨r₂, (x³y⁻⁴)²⟩ order 546, ⟨C′, c⟩ order 14.
- Round 26's "coset enumeration gives up for bᵐ, m ≥ 3" was a table-size limit.

*Novelty (honest).* Theorem V is new relative to the repository and the lineage notes. TH10 B2(i) covered only primitive elements, and Round 26 only [x,y]. The literature search was not exhaustive.

## 3. Theorem W: elliptic images in BS(3,4) (proved; ellipticity computed)

The class of AK(3) is Aut(F₂)-closed (Lean: `CokernelAutCert.acEquiv_swap`, `_invx`, `_invy`, `_xxy`, `_xxY`, `_yyx`, `_yyX`). These 7 automorphisms generate Aut(F₂) (Nielsen 1924; external).

A consequence used throughout (proved): for every α ∈ Aut(F₂), the tower ⟨x,y | Rᵐ⟩ obstructs AK(3) iff ⟨x,y | α(R)ᵐ⟩ does. *Proof:* α induces an isomorphism of the two quotients carrying the image of α(AK(3)) ~ AK(3) and of α(x,y) ~ (x,y). ∎

**Theorem W.** Suppose φ(w) has finite order and, for some α, α(w) is conjugate modulo C′ (resp. r₂) to cᵏ (resp. yᵏ) with k ≠ 0. Then φ does not obstruct AK(3).
*Proof:* apply Theorem U (resp. `not_obstructs_M3_of_cokernel_torsion`) to ψ = φα⁻¹, and use the Aut-closure. ∎

Instances:
- **[x,y³] (Lean `ak3_acTrivial_dF`).** Modulo r₂, [x,y³] = y⁻¹.
- **[x²,y] (proved).** With α: x ↦ xy⁻², α([x²,y]) ≡ y²c²y⁻² modulo C′.
- **Bounded search** (`round27_cokernel_britton.py`: exact cyclic Britton reduction, Collins' lemma, depth 7, image length ≤ 70; `results/round27_cokernel_britton.txt`):
  - elliptic images found for [x²,y], [x,y²], [x³,y], [x,y³], [x²,y³], [x,y][x,y]ˣ, [x,y⁻¹][x⁻¹,y] and [x,y]²[x²,y];
  - none found for [x²,y²], [x,[x,y]] or [y,[x,y]];
  - none, provably, for any word in F₂″ (Proposition 4 below).

## 4. Census of AK(3)'s coordinates (computed)

**Method.**
- The Round 26 engine `round26_qn_bfs.cpp` is run from AK(3) with a dummy D8-symmetric relator (xyXY)¹². Its Dehn threshold is 25. Every product of two coordinates has length ≤ cap ≤ 24, so the Dehn rule never fires: this is the plain cyclic-product AC search in F₂, up to signed letter permutations.
- Component sizes (orbits; each run exhausted, NOHIT, so no primitive coordinate appears):

| cap | 16 | 17 | 18 | 19 | 20 | 22 | 24 |
|---|---|---|---|---|---|---|---|
| orbits | 11 | 257 | 542 | 2,530 | 5,020 | 32,295 | 197,870 |

- `round27_cokernel_coord_census.py` decodes the engine's queue. For each relator s it computes the Alexander polynomial Δ_s of G_s = ⟨x,y | s⟩ (abelianized Fox derivatives; H₁(G_s) = ℤ because ev(s) is primitive).
- `round27_cokernel_sigma.py` applies the one-sided Magnus test to each relator. The sufficiency direction used here is proved; the test is also Brown's criterion (external: K. S. Brown, Invent. Math. 90 (1987) 479–504).
  - Map ev(s) to (±1, 0) or (0, ±1) by Euclid's algorithm with the automorphisms x ↦ xyᵏ and y ↦ yxᵏ. The generator of exponent sum 0 then rewrites as letters a_i, m ≤ i ≤ M (Magnus–Moldavanskii).
  - If a_M occurs exactly once, it can be eliminated. Then G_s is an ascending HNN extension of the free group F(a_m, …, a_{M−1}), injective by the Freiheitssatz, hence residually finite (Borisov–Sapir; external). The same holds for a_m.
  - If both a_m and a_M occur once, G_s′ is free of rank M − m = deg Δ_s ("fibered").
  - Cross-check: on the 120,089 relators with no letter of exponent sum 0, this test agrees exactly with the vertex-height form of Brown's criterion.
  - Correction: the census script's own "fibered" column uses the vertex form, which can never hold when some letter has exponent sum 0. It therefore misses 8,168 fibered relators. The counts below are corrected.

**Results at cap 24** (`results/round27_cokernel_coord_census_c24.txt`, `results/round27_cokernel_sigma_c24.txt`): 153,580 distinct relators up to rotation, inversion and signed letter permutations.

| structure of G_s | count | consequence |
|---|---|---|
| fibered (G_s′ free of finite rank ≥ 2) | 109,328 (71.2%) | barriers (a) and (b) apply (§6) |
| ascending HNN extension of a f.g. free group, not fibered | 34,092 (22.2%) | residually finite, so barrier (b) applies |
| neither | 10,160 (6.6%) | no barrier known; includes BG |

| Alexander polynomial | count |
|---|---|
| any, fibered | 109,328 |
| Δ_s = 1 (G_s′ perfect) | 1,564 (1.0%) in 774 Aut(F₂)-orbits: 871 ascending, 693 neither. Shortest XXYXyxYxy (length 9, the BG relator) |
| Δ_s not monic (never fibered) | 34,878 (22.7%), including all 2,004 of degree 1 (1,094 Aut-orbits; BS(3,4)-type 3t − 4 or 4t − 3: 197) |
| other non-fibered, monic Δ_s ≠ 1 | 7,810 (5.1%) |

- The Alexander polynomials of the known coordinate types all occur: T(3,4) (61 relators), T(2,7) (56), T(2,5) (207), trefoil (735). Equal polynomials do not imply isomorphic cokernels.
- Δ_s = 2t − 1 occurs 720 times (and t − 2, its image under t ↦ t⁻¹, 509 times). This is not BS(1,2): for XXYxyxYxy, G_s is an HNN extension of B₃, so it is non-metabelian. A metabelian cokernel would make AK(3) AC-trivial by TH05 with Q = F₂.
- Examples of ascending Δ = 1 coordinates (proved by the rewriting above): XXXYYxyyxY gives G_s = F(a₁, a₂)*_ψ with ψ(a₂) = a₁, ψ(a₁) = a₁⁻¹a₂a₁a₂⁻¹; XXYxYXyyxY is similar. These cokernels are residually finite, unlike BG.

**Whitehead classification (computed; `round27_cokernel_whitehead.py`, 25 s per type).**
- Method: each relator is reduced to minimal length in its Aut(F₂)-orbit by type-2 Whitehead moves (peak reduction; external: Whitehead 1936, Lyndon–Schupp I.4). Then the level set of minimal words is enumerated, and its least word is the orbit's canonical representative.
- The 1,564 relators with Δ_s = 1 fall into **774 Aut(F₂)-orbits**. The BG relator XXYXyxYxy (= s₀⁻¹, §5) is the unique shortest; its orbit contains only 3 census relators. Minimal lengths of the others: 10 (2 orbits), 11 (2), 12 (6), 13 (16), 14 (29), and longer.
- The 2,004 relators of degree-1 Δ_s fall into 1,094 orbits. The shortest is XXXXYxxxy (BS(3,4)-type, r₂'s orbit).
- So BG is the shortest member of a large family of coordinates with perfect G_s′, and the other members have not been analysed. Distinct orbits may still have isomorphic cokernels.

## 5. The Baumslag–Gersten coordinate

**Certificate (Lean + coordinator).**
- AK(3) ~AC (sBG, tBG) with sBG = yXYxxyxYX and tBG = yXYxyxYXYYxy.
- Provenance: the cyclic path of 17 moves found by the engine (`results/round27_cokernel_bg_pair.txt`) was re-verified move by move in Python (`round27_cokernel_census_path.py`). It was compiled into 70 primitive moves (peak total length 46): `certificates/round27_cokernel_ak3_bg_pair.json`.
- Accepted by `round24_coordinator_acverify.py`, and by Lean `CokernelBGCert.acEquiv_bg`.

**Structure (proved).**
- sBG = D⁻¹x²Dx⁻¹ with D = yxy⁻¹. So in G = F₂/⟨⟨sBG⟩⟩, c := D⁻¹ = yx⁻¹y⁻¹ satisfies c⁻¹xc = x².
- G = ⟨x, y | c⁻¹xc = x², c = yx⁻¹y⁻¹⟩ ≅ BG = ⟨a, b | (a^b)⁻¹ a a^b = a²⟩ = ⟨a, b | [a, a^b] = a⟩, via a ↦ x⁻¹, b ↦ y⁻¹ (so a^b ↦ c).
- In the census frame the relator is s₀ = YXyXYxyxx = (x^y)⁻¹x⁻¹(x^y)x², with a = x, b = y.
- BG is the HNN extension of BS(1,2) = ⟨a, c | c⁻¹ac = a²⟩ with stable letter b and b⁻¹ab = c (external, standard; G. Baumslag, J. Austral. Math. Soc. 10 (1969) 497–498; its Dehn function is not elementary recursive: A. N. Platonov, Moscow Univ. Math. Bull. 59 (2004)).
- Δ = 1 here: BG′ = ⟨⟨a⟩⟩, and a = [a, a^b] ∈ BG″, so BG′ is perfect.

**Lemma B (Baumslag; Lean `baumslag`, with `eq_one_of_dvd_two_pow_sub_one`).** In any group, suppose c⁻¹ac = a², c is conjugate to a^{±1}, and a has finite order. Then a = 1.

*Proof.*
- Let N be the order of a. Then c^N = 1, and (c^N)⁻¹ac^N = a^{2^N}, so N ∣ 2^N − 1.
- Suppose N > 1 and let p be its least prime factor. Then p is odd and the order of 2 mod p divides both N and p − 1.
- Every prime factor of N is ≥ p, so that order is 1, i.e. p ∣ 1. Contradiction. ∎

**Theorem BG (Lean `CokernelBG.not_obstructs_of_bg_torsion`).** Let φ: F₂ ↠ Q. If the image of x in M = Q/⟨⟨φ(sBG)⟩⟩ has finite order, then φ(AK(3)) ~AC φ(x,y).

*Proof.*
- By Lemma B, x̄ = 1, so M = ⟨ȳ⟩ is cyclic.
- Apply TH05 Theorem 1⁺ (`pair_metabelian_cokernel`) with (s,t) = φ(sBG, tBG) and the basis (p,q) = φ(x, xy⁻¹). Here ev(sBG) = (1,0) and ev(tBG) = (1,−1).
- (x, xy⁻¹) ~ (x, y) by a 2-move certificate (`acEquiv_pqBG`). ∎

**Corollary BG1 (proved; finite case Lean `not_obstructs_of_finite`).** φ does not obstruct AK(3) if M = Q/⟨⟨φ(sBG)⟩⟩ is any of:
- finite;
- residually finite: every finite quotient of M is a finite quotient of BG, hence cyclic, so M′ = 1 and x̄ ∈ M′;
- residually solvable: M′ is the image of the perfect group BG′.

The finite case re-proves a known fact (Round 24 restricts to infinite quotients) by a new route.

**Theorem BG′ (proved; Lean for the instance RF).**
- Call w *BG-elliptic* if its image in BG (in the census frame a = x, b = y, c = y⁻¹xy) is nontrivial and conjugate into BS(1,2) = ⟨a, c⟩.
- If φ(w) has finite order and α(w) is BG-elliptic for some α ∈ Aut(F₂), then φ does not obstruct AK(3).

*Proof.*
- Transfer by Aut-closure, as in Theorem W.
- Let g ∈ BS(1,2) = ℤ[1/2] ⋊ ℤ be nontrivial, with finite order in a quotient.
  - If its c-exponent is nonzero, the modulus lemma (p = 1, q = 2) makes a of finite order.
  - Otherwise g = cⁱaᵏc⁻ⁱ with k ≠ 0.
- In both cases Theorem BG applies. ∎

**Lean instance (`ak3_acTrivial_RF`, `RF_mem_second_derived`).**
- Define cF = yx⁻¹y⁻¹, x₁ = [x, cF], c₁ = y x₁⁻¹ y⁻¹ and R = [x₁, c₁] = yxYXyXYxyXyxYxyXYYXyxYxyXyxYXyXYxY.
- Then R ∈ F₂″, and R ≡ x modulo sBG (`RF_eq_X_mod`).
- Hence **AK(3) is AC-trivial in ⟨x, y | Rᵐ⟩ for every m ≥ 1** (Lean).

**Lemma B′ (generalized Baumslag lemma; Lean `CokernelBGGen.baumslag_gen`).** In any group, suppose c⁻¹ac = a², c = g aʲ g⁻¹ for some g and some j ∈ ℤ, and a has finite order N. Then a = 1.
*Proof.* c^N = g a^{jN} g⁻¹ = 1, so a = (c^N)⁻¹ a c^N = a^{2^N}; hence N ∣ 2^N − 1 and N = 1, as in Lemma B. ∎

**Six more Baumslag-type census coordinates (computed; consequence proved).**
- `round27_cokernel_bglike.py` lists the census relators of the form (g xʲ g⁻¹)⁻¹ x (g xʲ g⁻¹) x⁻² (|g| ≤ 8, 1 ≤ |j| ≤ 4; `results/round27_cokernel_bglike_c24.txt`). There are 7:

| (g, j) | census word | length |
|---|---|---|
| (y, 1) | XXYXyxYxy (BG) | 9 |
| (y, 2) | XXYXXyxYxxy | 11 |
| (y, 3) | XXXYXXyxxxYxy | 13 |
| (y², 1) | XXYYXyyxYYxyy | 13 |
| (y², 2) | XXYYXXyyxYYxxyy | 15 |
| (y², 3) | XXXYYXXyyxxxYYxyy | 17 |
| (yxy, 1) | XXYXYxyxyxYXYXyxy | 17 |

- All 7 have Δ = 1 and are non-ascending. They lie in 6 Aut(F₂)-orbits of relators: the (y², 1) and (yxy, 1) words are Aut-equivalent (computed with `round27_cokernel_whitehead.orbit_rep`).
- For each such coordinate s (with a partner t, AK(3) ~AC (s, t)): if the image of x has finite order in Q/⟨⟨φ(s)⟩⟩, then by Lemma B′ that image is 1. The cokernel is then cyclic, and TH05 applies with a basis (p, q) such that ev(p) = ev(s) and ev(q) = ev(t). So φ does not obstruct AK(3).
- This is proved given the census path AK(3) → (s, t), which is computed. BG and (y², 1) also have Lean AC certificates (Lean instance 2 below).
- These coordinates add five new Aut-orbits of frames to condition (S5) (§7).

**Lean instance 2: the (y², 1) coordinate closes a length-20 F₂″ tower that BG′ did not reach (Lean).**
- Certificate: AK(3) ~AC (sY2, tY2) with sY2 = YXyyXYYxyyxxY (a cyclic conjugate of the inverse of the census word XXYYXyyxYYxyy) and tY2 = yxxYXXYX. 44 moves, peak total length 29: `certificates/round27_cokernel_ak3_bglike_y2_1.json` (accepted by `round24_coordinator_acverify.py`) and Lean `CokernelY2Cert.acEquiv_Y2` (kernel `decide`).
- Modulo sY2, c = y⁻²xy² satisfies c⁻¹xc = x² (`CokernelL20.y2_relation`). With Lemma B′ (g = y⁻², j = 1) this gives Lean `not_obstructs_of_y2_torsion`: if the image of x has finite order in Q/⟨⟨φ(sY2)⟩⟩, φ does not obstruct AK(3).
- Let RL = YYXXyyxYYxyyXXYYxyyx, the image under x ↔ y of the length-20 class XXYYxxyXXyxxYYXXyxxy. In F₂, RL = [k, x⁻¹kx] with k = [x, y²], so RL ∈ F₂″ (Lean `RL_mem_second_derived`).
- Also RL = c⁻²xcx⁻²cx = c⁻¹(c⁻¹xc)x⁻²cx, which equals x modulo sY2 (Lean `RL_eq_X_mod`).
- Hence **AK(3) is AC-trivial in ⟨x, y | RLᵐ⟩ for every m ≥ 1** (Lean `ak3_acTrivial_RL`). By Aut-closure (proved) the same holds for ⟨x, y | (XXYYxxyXXyxxYYXXyxxy)ᵐ⟩.
- How it was found (computed): GAP coset enumeration (`round27_cokernel_unit_gap.py --frames`) gave index 1 for ⟨y⟩ in ⟨x, y | s, R′ᵐ⟩, m = 2, 3, for this coordinate and 4 of the 8 signed-permutation frames R′ of the class. The identity above was then found by hand.

**Lean instance 3: ⟨x, y | [x², y²]ᵐ⟩ for every m ≥ 1 (Lean `CokernelL20.ak3_acTrivial_x2y2`).**
- Let RX2 = XXYYxxyy = [x², y²]. In any group, RX2 = x⁻²·(y⁻²xy²)² (`RX2_eq`), so modulo sY2, RX2 = x⁻²c² with c = y⁻²xy².
- Put g = x⁻²c². Since c⁻¹xc = x², we get c⁻²xc² = x⁴, and so g⁻¹xg = c⁻²(x²·x·x⁻²)c² = x⁴.
- If gᵐ = 1, then x = g⁻ᵐxgᵐ = x^{4ᵐ} (`conj_pow_pow`), so x^{4ᵐ−1} = 1 (`torsion_of_conj_four`).
- Lemma B′ (g = y⁻², j = 1) then gives x = 1. So ⟨x, y | sY2, RX2ᵐ⟩ is cyclic, and TH05 applies with the basis (p, q) = (x, x⁻¹y⁻¹) of `CokernelL20` (ev(sY2) = ev(p) = (1, 0) and ev(tY2) = ev(q) = (−1, −1): `ev_sY2`, `ev_tY2`).
- This subsumes the certificates for m = 2, 3, 4 (§8). It also explains, presumably, why coset enumeration failed for m = 5–8 (Addendum): the proof passes through the relation x^{4ᵐ−1} = 1, of length 1,023 already for m = 5 (conjectured explanation).
- [x²,y²] is elliptic in no BS(3,4) frame (depth 7) and in no BG frame (325 images, depth 7) searched. It is elliptic in the sY2 frame without any automorphism (next paragraph).

**Theorem Y2′ (proved; ellipticity computed with `round27_cokernel_y2.py`).** Write x_i = y⁻ⁱxyⁱ. In G = F₂/⟨⟨sY2⟩⟩ the relation reads x₂⁻¹x₀x₂ = x₀². So the kernel of the y-exponent map is generated by the x_i, and it is the free product E * O, where E (even indices) and O (odd indices) are each the chain group ⟨u_k (k ∈ ℤ) | u_{k+1}⁻¹u_ku_{k+1} = u_k²⟩ (Magnus–Moldavanskii; standard). Moreover a ↦ x, b ↦ y² defines a homomorphism BG → G with image E ⋊ ⟨y²⟩.
- Test: rewrite R (with y-exponent 0) in the letters x_i, split the cyclic word into maximal runs of even and of odd letters, delete runs trivial in BG and merge, cyclically, until stable. Call R *sY2-elliptic* if exactly one run remains and that run is BG-elliptic with nontrivial base element.
- Claim: if some automorphic image of R is sY2-elliptic, and φ(R) has finite order in Q, then φ does not obstruct AK(3).
- Proof: every step of the test is an equality or a conjugation in G (no injectivity is needed). So R is conjugate in G to a nontrivial h ∈ BS(1,2)⟨x₀, x₂⟩, written as z ↦ 2ᵉz + β.
  - If e ≠ 0, then h⁻¹x₀h = x₀^{2ᵉ} (or the inverse relation), and finite order of h forces x to have finite order.
  - If e = 0, then β ≠ 0 and h is conjugate in BS(1,2) to a nonzero power of x₀.
  - In both cases Lemma B′ gives x = 1 in Q/⟨⟨φ(sY2)⟩⟩, which is therefore cyclic, and TH05 applies. Aut-closure handles the automorphism.
- Results (computed; `results/round27_cokernel_y2.txt`):
  - [x²,y²]: sY2-elliptic as written, base element with c-exponent 2.
  - XXYYxxyXXyxxYYXXyxxy (L20_3): elliptic after x ↔ y, base element conjugate to a power of x₀ (matches RL ≡ x).
  - L22_10 = XXXYxxyxyXXYxYXXyxyxxY: elliptic after two automorphisms. It lies in the Aut-orbit of L20_3 (`round27_cokernel_f2pp_orbits.py`).
  - The 8 remaining F₂″ classes (5 Aut-orbits): every image at Aut-depth 5 (200–309 images per orbit) has at least two runs, i.e. is hyperbolic in E * O.

**Computed ellipticity** (`round27_cokernel_bg.py`: exact Britton reduction in the HNN extension, with BS(1,2) as affine maps z ↦ 2ʲz + β; Collins' lemma; `results/round27_cokernel_bg_elliptic.txt`).
- Elliptic images found for:
  - [x,y], [x,[x,y]], [y,[x,y]], [x²,y], [x,y²], [x³,y], [x,y³], w₂ = [[x,x^y],[x^y,x^{y²}]];
  - **20 of the 30 F₂″ classes of length ≤ 22**: lengths 14 (1/1), 16 (1/1), 18 (2/2), 20 (5/7), 22 (11/19). Classes are taken up to rotation, inversion and signed letter permutations; `round27_cokernel_f2pp_enum.py` gives counts 1, 1, 2, 7, 19 for lengths 14 to 22, and none shorter.
- None found for:
  - [x²,y²] (325 images, depth 7);
  - two classes of length 20, XXYYxxyXXyxxYYXXyxxy and XXYYxyyxYXXyxYYXyxxy (depth 7);
  - eight classes of length 22 (depth 5).
- Hand checks:
  - [x,[x,y]] ↦ a⁻¹c⁻¹ac = a.
  - The length-14 class XXYxyxYXXyxYxy ↦ a⁻²cac⁻²ac = cac⁻¹, using c⁻²ac² = a⁴ and ca⁴c⁻¹ = a².

So **AK(3) is AC-trivial in every tower ⟨x,y | Rᵐ⟩ (m ≥ 1) with R one of these words, or any automorphic image of one.**

**GAP cross-check** (independent; `experiments/round27_cokernel_bg_checks.g`, `results/round27_cokernel_bg_checks.txt`). Coset enumeration gives index 1 for ⟨y⟩, i.e. a cyclic quotient as predicted, in each of:
- ⟨x,y | s₀, xᵐ⟩, m = 2, 3, 5, 7, 9, 15;
- ⟨x,y | s₀, Rᵐ⟩, m = 1–4, for R = [x,[x,y]], [x²,y] and the F₂″ classes of length 14, 18 and 20 tested;
- ⟨x,y | sBG, x³⟩.

BG has no epimorphism onto A₅, S₅ or PSL(2,7).

## 6. Barriers: what a coordinate can and cannot do on F₂″ towers

**Proposition 4 (proved).** Let G_r ≅ BS(p,q) with base a (|p|, |q| ≥ 2, coprime), and K ⊆ F₂″. Then a has infinite order in F₂/⟨⟨r⟩⟩K, because G_r/G_r″ ≅ ℤ[1/pq] ⋊_{q/p} ℤ. So no BS-elliptic word lies in F₂″.

**Theorem 5 (barrier (a); proved).** Let (s,t) ~AC AK(3) with G_s″ free and nontrivial, let R ∈ F₂″ and m ≥ 2. Then G_s/⟨⟨R̄ᵐ⟩⟩ is not metabelian.

*Proof.* ⟨⟨R̄ᵐ⟩⟩ ⊆ ⟨uᵐ : u ∈ G_s″⟩, which maps into m·H₁(G_s″). If the quotient were metabelian, then G_s″ ⊆ ⟨⟨R̄ᵐ⟩⟩, so H₁(G_s″) = m·H₁(G_s″). But H₁(G_s″) is free abelian and nonzero. ∎

More generally the same proof works whenever H₁(G_s″) ⊗ ℤ/m ≠ 0. The hypothesis holds for:
- BS(3,4): BS″ acts freely on the Bass–Serre tree, by Proposition 4 (Serre; external);
- B₃: B₃′ = F(yx⁻¹, xyx⁻²);
- torus coordinates;
- all fibered coordinates (71% of the census).

For m = 1 and BS coordinates the barrier persists for normally finitely generated K ⊆ F₂″, because ℤ[1/pq] ⋊ ℤ is not finitely presented (Bieri–Strebel, Comment. Math. Helv. 53 (1978); external). The braid coordinate does close the m = 1 tower of [yyxYXY, xyXyxYXY] (proved: cokernel B₃/B₃″).

**Theorem 6 (barrier (b); proved).** Let (s,t) ~AC AK(3) with G_s residually finite, and let R ∈ F₂″.
- If R̄ ≠ 1 in G_s, there is m₀ such that G_s/⟨⟨R̄ᵐ⟩⟩ is not metabelian for every m ∈ m₀ℤ.
- If Δ_s = 1, the same conclusion holds for every R ∈ F₂′ with R̄ ≠ 1.
- (If R̄ = 1, the cokernel is G_s itself for every m. It is metabelian only if s alone already makes AK(3) AC-trivial in F₂ by TH05; for every coordinate type in this report G_s″ ≠ 1.)

*Proof.*
- Take a finite quotient P of G_s in which R̄ survives, and let m₀ be the order of R̄ there. For m ∈ m₀ℤ, P is a quotient of G_s/⟨⟨R̄ᵐ⟩⟩.
- If R ∈ F₂″, then R̄ ∈ G_s″, so P″ ≠ 1.
- If Δ_s = 1 and R ∈ F₂′, then P′ ≠ 1. But the derived subgroup of G_s/⟨⟨R̄ᵐ⟩⟩ is perfect (an image of G_s′), so that quotient is metabelian only if it is abelian. ∎

This applies to fibered cokernels (f.g. free-by-cyclic groups are residually finite: G. Baumslag, Bull. Austral. Math. Soc. 5 (1971) 87–94; external) and to ascending HNN extensions of f.g. free groups (Borisov–Sapir, Invent. Math. 160 (2005); external). Together these are 93.4% of the census, including 871 of the 1,564 Δ = 1 coordinates. Only the 10,160 "neither" coordinates (6.6%), BG among them, can possibly close a whole tower.

**Why BG works.** BG″ = BG′ is perfect and nontrivial, so it is not free and Theorem 5 does not apply. BG is not residually finite, so Theorem 6 does not apply. Every earlier coordinate of AK(3) falls under (a) or (b). This corrects draft 1 of this report, which conjectured the F₂″ towers to be the natural home of an obstruction.

## 7. The class of quotients that could still obstruct AK(3)

If φ: F₂ ↠ Q = F₂/K obstructs AK(3), then:
- **(S1)** K ⊆ F₂′, i.e. Q^ab ≅ ℤ² (Lean, V1). In particular no element of nonzero exponent sum has finite order.
- **(S2)** For every α ∈ Aut(F₂), the base element has infinite order in both BS(3,4) cokernels modulo α(K) (Theorem U, M₃, Aut-closure). So no BS-elliptic word has finite-order image (Theorem W). Round 24 F6 already noted that these cokernels are non-metabelian and non-residually-finite.
- **(S3)** Q/⟨⟨φ(b)⟩⟩ is not metabelian (braid coordinate). The same holds for every coordinate (s,t) ~ AK(3).
- **(S4)** WLOG Q is just-obstructing: ICC, trivial centre, no nontrivial abelian, solvable, finite or minimal normal subgroup (Round 24 F4, Lean `LeanJust`).
- **(S5)** For every α ∈ Aut(F₂), M_α = Q/⟨⟨φα(sBG)⟩⟩ is a non-cyclic quotient of BG (Theorem BG, Corollary BG1, Theorem BG′, all proved). Equivalently, the image of α(x) in M_α has infinite order. Then:
  - M_α is infinite, not residually finite and not residually solvable;
  - M_α′ is a nontrivial perfect group;
  - every BG-elliptic element in the α-frame has infinite order in M_α.
  - The same holds for the six other Baumslag-type coordinates s of §5 (proved given their census paths, which are computed): the image of α(x) in Q/⟨⟨φα(s)⟩⟩ has infinite order, by Lemma B′. For sY2 this is Lean (`not_obstructs_of_y2_torsion`), and every sY2-elliptic element in the α-frame has infinite order (Theorem Y2′).
- **(S6)** For each of the 1,564 census coordinates s with Δ_s = 1, Q/⟨⟨φ(s)⟩⟩ is not solvable, since its derived subgroup is a nontrivial perfect group. This is proved for each s given its census path, which is computed.

**Remaining natural test cases** (towers that none of V, W, BG′, Y2′ and the Baumslag-type coordinates reaches within the bounded searches): the F₂″ towers (m ≥ 2) of 8 classes in 5 Aut-orbits (`results/round27_cokernel_f2pp_orbits.txt`):
- XXYYxyyxYXXyxYYXyxxy (L20_5), with L22_16 in its orbit;
- XXXYYxxyyxYXYXXyyxxYxy (L22_2);
- XXXYYxyXyxxxYXXYXyxxxy (L22_3), with L22_6;
- XXXYYxyxyxYXXYXyyxxYxy (L22_4), with L22_7;
- XXXYYxyyxxYXXYXyyxYxxy (L22_5).

No longer open: [x²,y²]ᵐ (Lean instance 3, §5), XXYYxxyXXyxxYYXXyxxy (Lean instance 2) and L22_10 (in the Aut-orbit of the latter).

These are one-relator groups with torsion, so they are hyperbolic (B. B. Newman's spelling theorem; external). A quotient obstruction for AK(3) inside this class would have to defeat (S5) for every automorphic frame.

## 8. Searches for AC-trivializations (computed, replayed)

Relator-targeted BFS (`experiments/round26_qn_bfs.cpp` via `round26_qn_drive.py`). Each hit was compiled by `round24_quotients_cert_gen.py` and replayed OK by all three of `round24_coordinator_quotient_replay.py`, `round24_quotients_verify.py` and `round24_quotients_replay3.py`.

| Quotient | Class of R | Covered by theory? | Search | Certificate (moves) |
|---|---|---|---|---|
| ⟨[x²,y²]²⟩ | F₂′ | yes, Lean instance 3 (found afterwards) | HIT cap 18 | `round27_cokernel_ak3_x2y2_sq.json` (125) |
| ⟨[x²,y²]³⟩ | F₂′ | yes, Lean instance 3 | NOHIT cap 18 (exhausted); HIT cap 20 | `..._x2y2_3.json` (162) |
| ⟨[x²,y²]⁴⟩ | F₂′ | yes, Lean instance 3 | HIT cap 22, 20 steps, 3.5 s | `..._x2y2_4.json` (216) |
| ⟨[x,[x,y]]²⟩, ⟨[x,[x,y]]³⟩ | γ₃ | yes, BG′ (all m) | HIT | `..._x_xy_2.json` (72), `..._x_xy_3.json` (240) |
| ⟨R₁₄²⟩, R₁₄ = YXyyxYXYxyyXYx | F₂″, length 14 | yes, BG′ | HIT cap 20, 9 steps | `..._ak3_f2pp_2.json` (113) |
| ⟨R₁₆²⟩, ⟨R₁₈²⟩ (both classes) | F₂″ | yes, BG′ | HIT caps 22–24 | `round27_cokernel_f2pp_L16_0_m2.json`, `_L18_0_m2`, `_L18_1_m2` (128, 172, 131) |
| ⟨R₁₄³⟩ | F₂″ | yes, BG′ | INCOMPLETE (4 × 180 s); moot | — |
| ⟨[x²,y²]⁵⟩ | F₂′ | yes, Lean instance 3 | NOHIT cap 26 (exhausted, 63 s); INCOMPLETE cap 28 and (26, Δ 8) at 240 s | — |
| ⟨(XXYYxxyXXyxxYYXXyxxy)²⟩ | F₂″, length 20 | yes, Lean instance 2 (found afterwards) | INCOMPLETE caps 26, 28, (26, Δ 8), 240 s each | — |
| ⟨(XXYYxyyxYXXyxYYXyxxy)²⟩ | F₂″, length 20 | no | INCOMPLETE caps 26, 28, (26, Δ 8), 240 s each | — |

Logs of the last four rows: `results/round27_cokernel_resist_search.txt` (see the addendum). Other logs:
- `results/round27_cokernel_f2pp_2_search.txt`, `results/round27_cokernel_f2pp_batch.txt`;
- `results/round27_cokernel_x2y2_*`, `results/round27_cokernel_x_xy_*`.

## 9. P1 = C6 and P2 (Lean)

The two presentations:
- P1 = (x⁻¹y²xy⁻³, y⁻¹x²yx⁻³), Johnson/Solitar C6;
- P2 = (x⁻¹y²xy⁻³, x⁻³y⁻¹x²y⁻¹).

**Triviality (Lean `p1_normalClosure`, `p2_normalClosure`).**
- From a⁻¹b²a = b³ we get a⁻²b⁸a² = b¹⁸ and a⁻³b⁸a³ = b²⁷.
- The second relator gives a² = ba³b^{∓1}, hence a⁻²b⁸a² = b²⁷.
- So b⁹ = 1, then b = 1, then a = 1.

**Theorem V for P1, P2 (Lean `theoremV_P1`, `theoremV_P2`, `ker_le_commutator_of_obstructs_P1/P2`).**
- Proof: the BS(2,3) analogue of §2 (`bs23_descent`, `metabelian_of_bs23`, `not_obstructs_bs23`, `torsion_bs23`).
- The coordinates are x⁻¹y²xy⁻³ (if e_x ≠ 0) and y⁻¹x²yx⁻³ (if e_x = 0).
- For P1 the second coordinate is its own second relator. For P2 it comes from the lineage certificate P2 ~ swap(P2) (366 moves, Lean-checked).
- Barrier Theorem 5 applies to these coordinates verbatim. I did not look for a BG-type coordinate of P1 or P2 (Lead 2).

## 10. C4 (proved; relies on Round 26 Lean and TH10 Theorem C)

C4 = (x⁴yx⁻¹y, xy³xy⁻²). Both relators are T(2,5) relators:
- x⁴yx⁻¹y = x⁵(x⁻¹y)²;
- xy³xy⁻² = (xy³)²y⁻⁵.

Round 26 (Lean, `FamiliesC4.c4_equiv_P4`) gives C4 ~AC (x⁸y⁵, P₄(k)) with P₄(k) = x^{4+8k}yx^{−(1+8k)}y = x^{5+16k}(x^{−(1+8k)}y)², for every k ≥ 0.

**Proposition 7.** If φ(x) has finite order N, φ does not obstruct C4. The same holds if φ(xy) has finite order.

*Proof.*
- Choose k with gcd(N, 5+16k) = 1 (CRT).
- In Q/⟨⟨φP₄(k)⟩⟩, x̄^{5+16k} is central. x̄ lies in the subgroup it generates, so x̄ is central and the quotient is abelian (TH10 Theorem C).
- Apply TH05 with a basis of exponent vectors (3,2), (8,5) (det −1; Nielsen, external).
- For xy, use C4 ~ h(C4) with h: x ↦ x⁻¹y⁻¹ (`certificates/round24_chirality_c4_orbit_M1.json`). ∎

This removes TH10 C1's condition "order prime to 5 or odd" for the element x. No BS-type or BG-type coordinate of C4 is known, so no analogue of Theorem V or BG is available for C4.

## 11. Honest limits

- Nothing here shows that any quotient obstructs AK(3), P1, P2 or C4.
- "None found" in Theorems W and BG′ refers to bounded searches, except for Proposition 4.
- The census is one cyclic-AC component at cap 24, up to signed letter permutations. The Alexander polynomial, the Brown test and the Whitehead classification are exact for each listed relator, but distinct Aut-orbits of relators may still have isomorphic cokernels.
- Theorems BG′ and Y2′ for the census words rest on two things: the Lean Theorems BG and `not_obstructs_of_y2_torsion`, and a hand proof of the vertex-group step plus computed ellipticity. Only the instances RF, RL and [x²,y²] are fully in Lean; transfers along automorphisms use the Aut-closure argument (proved; Lean certificates `CokernelAutCert` for the 7 Nielsen generators), not a per-instance Lean proof.
- The no-go theorems for the five Baumslag-type coordinates other than BG and (y², 1) are proved by hand from Lemma B′ (Lean), given census paths that are computed but not compiled into certificates.
- The searches in §8 are positive results with certificates. A NOHIT or INCOMPLETE is not evidence of obstruction.

## 12. Open problems

1. The 5 Aut-orbits of F₂″ classes of length ≤ 22 listed in §7 are hyperbolic for BG and sY2 in every image searched. Does any of them have an elliptic image in one of the other Baumslag-type coordinates (y, 2), (y, 3), (y², 2), (y², 3)? Their cokernels are generalized Baumslag–Gersten groups ⟨a, b | (b⁻¹aʲb)⁻¹a(b⁻¹aʲb) = a²⟩ (for g = y) and their y²-analogues; the vertex groups are amalgams BS(1,2) *_{tʲ} ⟨t⟩ rather than BS(1,2), so the test of `round27_cokernel_y2.py` needs a new normal form. ([x²,y²]ᵐ, open in draft 2, is now closed for all m: Lean instance 3.)
2. Among the 693 non-ascending Δ = 1 coordinates (BG is the shortest), which cokernels are not residually finite, or have only cyclic finite quotients? Each such coordinate, with a Baumslag-type lemma, gives a further condition like (S5). The 871 ascending ones cannot close a whole tower (Theorem 6).
3. Which words are elliptic in some frame of some coordinate of AK(3)? Is every tower ⟨Rᵐ⟩ with R ≠ 1 closed by some coordinate?
4. Do C4, P1 and P2 have BG-type coordinates (cokernel with all finite quotients cyclic)?

## Leads for Round 28

1. **Coordinate mining beyond BS and torus types.** Only the 10,160 "neither" coordinates (6.6% of the census) can close whole towers; 693 of them have Δ = 1 (BG is the shortest). This round's yield shows the method works: the BG coordinate closed 20 of the 30 F₂″ classes of length ≤ 22 for all m, and the second Baumslag-type coordinate sY2 closed two more and the tower [x²,y²]ᵐ, all in Lean or by Aut-closure. The 1,564 Δ = 1 coordinates fall into 774 Aut(F₂)-orbits of relators (computed, `round27_cokernel_whitehead.py`, `round27_cokernel_sigma.py`). Identify the non-ascending cokernels (HNN structure over the exponent-sum-zero generator, as for BG, sY2 and the B₃-HNN of §4). For each new non-residually-finite type, prove a Baumslag-type lemma ("finite order of a ⇒ a = 1") and test it against the 5 open Aut-orbits of §7, starting with the four remaining Baumslag-type coordinates (open problem 1).
   - It also gives (S5)-type conditions that any obstruction must defeat.
2. **BG-type coordinates for C4, P1, P2.** Run the same census (free run plus Alexander/Brown test) on their components and look for Δ = 1 cokernels.
3. **Hunting inside (S1)–(S6).** The remaining candidates are hyperbolic one-relator towers whose relator is elliptic in no known frame: the 5 Aut-orbits of F₂″ classes of §7 (m ≥ 2), led by XXYYxyyxYXXyxYYXyxxy (length 20). Searches for AC-trivializations, as in §8, would tell whether those candidates trivialize too. The m = 2 search for XXYYxyyxYXXyxYYXyxxy was inconclusive at caps 26–28 (addendum); it needs longer runs or the Round 26 128-bit engine at caps ≥ 30. Lesson from [x²,y²]: three resistant signals (no BS/BG ellipticity, no AC hit at m = 5 up to cap 28, GAP failure for m = 5–8) all turned out to be artefacts. Resistance at bounded effort is weak evidence.

## References

- TH05 (lineage `research-th05.md`): Theorem 1⁺ (Lean `pair_metabelian_cokernel`), Cor. 2.1, 2.2. TH10 (lineage `research-th10.md`): Theorem C, Cor. C1.
- Round 24 (`research/round-24-quotients.md`, `round-24-lean.md`); Round 26 (`research/round-26-qn.md`, `round-26-families.md`).
- G. Baumslag, *A non-cyclic one-relator group all of whose finite quotients are cyclic*, J. Austral. Math. Soc. 10 (1969) 497–498.
- A. N. Platonov, *An isoparametric function of the Baumslag–Gersten group*, Vestnik Moskov. Univ. Ser. I Mat. Mekh. 2004, no. 3, 12–17.
- K. S. Brown, *Trees, valuations, and the Bieri–Neumann–Strebel invariant*, Invent. Math. 90 (1987) 479–504.
- A. Borisov, M. Sapir, *Polynomial maps over finite fields and residual finiteness of mapping tori of group endomorphisms*, Invent. Math. 160 (2005) 341–356.
- R. Bieri, R. Strebel, *Almost finitely presented soluble groups*, Comment. Math. Helv. 53 (1978) 258–278.
- G. Baumslag, *Finitely generated cyclic extensions of free groups are residually finite*, Bull. Austral. Math. Soc. 5 (1971) 87–94.
- J. Nielsen, Math. Ann. 91 (1924) (generators of Aut(F₂)). J. H. C. Whitehead, Ann. of Math. 37 (1936) (peak reduction). J.-P. Serre, *Trees*.
- B. B. Newman, Bull. AMS 74 (1968) (spelling theorem). R. H. Crowell, R. H. Fox, *Introduction to Knot Theory* (Alexander module). Lyndon–Schupp, *Combinatorial Group Theory*, IV.2 (Collins' lemma).

## Addendum: targeted searches and GAP batches on towers not reached by BG′

All computed. A NOHIT, an INCOMPLETE or a failed enumeration is inconclusive.

**AC searches** (`results/round27_cokernel_resist_search.txt`; 240 s per configuration):
- XXYYxxyXXyxxYYXXyxxy, m = 2: INCOMPLETE at caps 26, 28 and (26, Δ 8). This tower is closed for every m by Lean instance 2 (§5), found afterwards.
- XXYYxyyxYXXyxYYXyxxy, m = 2: INCOMPLETE at the same configurations.
- [x²,y²]⁴: HIT at cap 22 in 3.5 s. Certificate `certificates/round27_cokernel_ak3_x2y2_4.json` (216 moves) is replayed OK by all three checkers.
- [x²,y²]⁵: NOHIT at cap 26 (component exhausted, 63 s); INCOMPLETE at cap 28 and at (26, Δ 8). The tower is closed for every m by Lean instance 3 (§5), found afterwards; so in the m = 5 quotient the trivialization needs peak length above 26 in this search space (or moves the engine does not use).

**GAP batches** (`round27_cokernel_unit_gap.py`; coset limit 20,000 or 50,000; `results/round27_cokernel_unit_gap.txt`; coordinate lists in `results/round27_cokernel_unit_list_c24.txt`, `_unit_neither_c24.txt`, `_bglike_list_c24.txt`):
- All 1,564 Δ = 1 coordinates against [x²,y²]⁵: no index 1.
- The 7 Baumslag-type coordinates, each against all 8 signed-permutation frames of R:
  - R = [x²,y²], m = 5–8: no index 1, although ⟨x,y | sY2, [x²,y²]ᵐ⟩ is cyclic for every m (proved, Lean instance 3). The enumeration fails, presumably because the proof needs x^{4ᵐ−1} = 1;
  - R = XXYYxxyXXyxxYYXXyxxy, m = 2, 3: index 1 for the (y², 1) coordinate in 4 frames, which led to Lean instance 2;
  - R = XXYYxyyxYXXyxYYXyxxy (m = 2, 3) and the 8 unreached length-22 classes (m = 2): no index 1.
- The 693 non-ascending Δ = 1 coordinates against all 8 frames of XXYYxyyxYXXyxYYXyxxy, m = 2: no index 1 (5,544 enumerations, about 10 minutes).
- The 7 Baumslag-type coordinates against automorphic images (not just signed permutations) of the 5 open Aut-orbit representatives of §7, m = 2, coset limit 20,000 (`round27_cokernel_autimg_gap.py`; `results/round27_cokernel_autimg_gap.txt`): no index 1 at Aut-depth 2 (1,148 enumerations) or 3 (2,940 enumerations, 58 s). Calibration: the same test at depth 1 finds the sY2 hit for XXYYxxyXXyxxYYXXyxxy (via x ↔ y).
