# Round 37 — `stable` track: exact non-freeness tests, the cover criterion at higher twist, and T-class normal forms at caps 5–6

**No disproof is claimed.** Nothing here separates a candidate from B³ in the stable (3-deformation) sense, and
nothing eliminates a candidate.

Labels: **Lean**, **proved** (argument written here; "modulo" lists external theorems), **computed** (command +
independent second check), **conjectured**, **heuristic**, **external**, **open**. Scratch directory:
`S=/tmp/claude-0/s/481689775154/scratchpad/stable37` (everything there can be regenerated, §5).
Notation as in [round-35-stable](round-35-stable.md) §1 and [round-36-orbifold](round-36-orbifold.md): P special
polyhedron, `k = tw(P)`, `Γ = Γ(P)` the orbifold group (twisted relators squared), `∂f_1, …, ∂f_k` the boundary words of
the twisted cells (involutions of Γ), `φ_J` the homomorphism `Γ → ℤ/2` with `φ_J(∂f_i) = [i ∈ J]`, `P_J` the branched
double cover, `h_J(p) = dim H₂(P_J; F_p)`. "Free" means `Γ ≅ (ℤ/2)^{*k}`, which for a contractible P is the cover
criterion of Theorem 1.3′ / Corollary 1.4.

## Summary

1. **Exact non-freeness tests without node limits (Q1; proved + computed, §1).** Lemma 1.1 (proved, Kurosh):
   if `Γ ≅ (ℤ/2)^{*k}` and `ρ: Γ → S_n` is transitive with point stabiliser H, then
   `H₁(H; ℤ) ≅ ℤ^r ⊕ (ℤ/2)^a` with `a = Σ_i fix ρ(∂f_i)` and `r = 1 − n + Σ_i c₂(ρ(∂f_i))` (c₂ = number of 2-cycles);
   Proposition 5.2(4) is the case n = 2. The new engine `round37_stable_exact.cpp` decides a class by five complete
   stages, each a proof when it fails: (1) all `2^k − 1` double covers at all primes ≤ 97 and at 2³¹ − 1;
   (2) all of `Hom(Γ, S₃)` (count `4^k`) and Lemma 1.1 on every index-3 subgroup; (3) Lemma 1.1 on every normal
   subgroup with quotient `V₄`; (4) all of `Hom(Γ, S₄)` (count `10^k`) and Lemma 1.1 on every index-4 subgroup;
   (5) `|Hom(Γ, A₅)| = 16^k` and Lemma 1.1 at degree 5 (default limits k ≤ 7, 6, 4, 5, 3 for stages 2–5 and the
   degree-5 test). A class is CERTIFIED (with a
   line certificate: edge images of a transitive ρ, the prime and both dimensions) or FLAGGED; nothing aborts.
   `round37_stable_certcheck.py` re-checks every certificate from the code alone (own face tracing over the whole
   singular graph, own cover, own ranks). **Calibration (computed):** on B³'s component at cap 4 all 254 + 590 + 447
   classes that GAP proved FREE in Round 35 pass every stage, and all 66 GAP-NOTFREE `tw = 2` classes are certified
   (61 at index 2, the 5 with `A₅` quotients at degree 5). Round 36's 182 cascade passes are all certified (106 at
   index 2, 75 at index 3, 1 by the `A₅` count) in 1 s, and the 37 R137 classes that needed GAP are all certified at
   index 3 in 0.1 s.
   Proposition 1.4 (proved): for every P, every transitive ρ and every p, `dim H₁(H; F_p) ≥` the Lemma 1.1 prediction,
   so the index-n scores `S_n = Σ_ρ Σ_p h_ρ(p)` are non-negative and vanish on free classes (n = 2 is Prop 5.2(3)).
2. **Higher twist (Q2; computed bounds, §2). No member with `Γ ≅ (ℤ/2)^{*tw}` was found in any search: 0 flagged
   classes remain.** Complete components: every member of V22's T/N component with `V ≤ 15` (115,846 classes,
   `tw` 3–16) and of E562's with `V ≤ 21` (4,596, `tw` 7–19) fails the cover criterion; E562 at cap 22 (time limit,
   1.27 million classes generated): all 436,196 with `tw ≤ 12` certified, and the component reaches `tw = 4`.
   Anneals and descents on `S = Σ_J Σ_p h_J(p)`: V22 (T, N, L̃, cap 18): 105,594 classes, `tw` 2–10, **11,209 with
   `S = 0`**, all certified at index 2 or 3 (V22's class has `tw = 2` members; the score is blind on these 11,209 classes,
   which are non-free only at index 3); E562 (cap 25): 21,013 classes, min `S = 3`; descents (T, N) on V22 (72,571
   classes, min `S = 1`) and E562 (17,134, min `S = 6`). Other candidates, at every twist: exhaustive C4 cap 10
   (16,422 classes), R107small cap 12 (26,479), R137small cap 11 (24,325), U18asmall cap 12 (80,492), V20csmall cap 13
   (489,725); time-limited F8small cap 18 (304,111), V20asmall cap 15 (337,721), V20bsmall cap 16 (358,820); every
   class certified. All 17,558 line certificates of this round are accepted by the independent checker (0 under the
   negative control). Caveat (§2.5): B³'s own passing members
   thin out with the twist (cap 5: 100%, 91%, 69%, 41%, 18% at `tw` = 1–5, none of 601 at `tw = 6`), so absence at
   high twist is weak evidence; the informative
   classes are V22's 345 members with `tw ≤ 4` and E562's 100 with `tw = 4`, all certified non-free, whereas 62% of
   B³'s `tw = 3` and 24% of its `tw = 4` members pass at cap 4 (69% and 41% at cap 5).
3. **T-class normal forms (Q3; computed + proved, §3).** B³'s `tw = 2` T-classes give 21, 51 and **117** normal
   forms at caps 4, 5, 6 (238,176 classes at cap 6), and 255 at `tw = 3` (cap 5); the candidates give 96 (`tw = 2`)
   and 116 (`tw = 3`). **None is shared**, so no T-path elimination attempt arises. The only functional of the normal
   form that is constant on B³'s classes (as an N-stable invariant must be) is one congruence mod 5, and
   Proposition 3.1 identifies it as the value at an `F₂₅`-point of the Biedenharn–Elliott variety, equal to 1 on every
   class met, B³ and candidates alike: a blind numerical state sum. So `tv~_{2,1}` mod BE has no N-stable refinement
   that separates anything (consistent with Round 25 Remark F).

---

## 1. Exact non-freeness tests (Q1)

### 1.1 The Kurosh prediction

**Lemma 1.1 (proved).** Let P be a contractible special polyhedron with `k = tw(P) ≥ 1` twisted cells and suppose
`Γ = Γ(P) ≅ (ℤ/2)^{*k}`. Let `ρ: Γ → S_n` be a transitive permutation representation (right action on
`X = {1, …, n}`) and `H = Stab_ρ(1)`, a subgroup of index n. For each twisted cell `f_i` let `fix_i` be the number of
fixed points and `c_i` the number of 2-cycles of the permutation `ρ(∂f_i)` (an involution or the identity, since
`(∂f_i)² = 1` in Γ). Then
`H₁(H; ℤ) ≅ ℤ^r ⊕ (ℤ/2)^a`, with `a = Σ_i fix_i` and `r = 1 − n + Σ_i c_i`;
in particular `dim_{F_p} H₁(H; F_p) = r` for odd p and `= r + a` for p = 2.

*Proof.* Write `Γ = ⟨t_1⟩ * … * ⟨t_k⟩`. (i) *The `∂f_i` represent the k factor classes.* Each `∂f_i` has order exactly
2 in Γ (round-35-stable Lemma 1.1(b)); an element of finite order in a free product is conjugate into a factor, so
`∂f_i` is conjugate to `t_{σ(i)}` for some σ(i). The classes of the `∂f_i` form a basis of `H₁(Γ; F₂) = F₂^k`
(they normally generate Γ, round-36-orbifold Prop 5.2(1)), and the class of `t_j` is the j-th basis vector, so σ is
a bijection; hence `ρ(∂f_i)` and `ρ(t_{σ(i)})` are conjugate in `S_n` and have the same cycle type.
(ii) *Kurosh subgroup theorem* [external: Kurosh; e.g. Serre, *Trees*, I.5.5]: `H = F * *_j *_{HgA_j} (H ∩ gA_jg^{-1})`
with `A_j = ⟨t_j⟩`, F free, the inner free product over the double cosets `H\Γ/A_j`, i.e. over the orbits of `A_j`
on `X = H\Γ`. An orbit of size 1 (a fixed point of `ρ(t_j)`) contributes `gA_jg^{-1} ≅ ℤ/2`, an orbit of size 2
contributes the trivial group. So `H ≅ (ℤ/2)^{*a} * F_r` with `a = Σ_j fix(ρ(t_j)) = Σ_i fix_i` by (i).
(iii) *Rank.* The rational Euler characteristic is multiplicative in finite index and `χ(A * B) = χ(A) + χ(B) − 1`
[external: Brown, *Cohomology of Groups*, IX.7], so `1 − r − a/2 = χ(H) = n·χ(Γ) = n(1 − k/2)`, i.e.
`r = 1 − n + (nk − a)/2 = 1 − n + Σ_i c_i` (`n − fix_i = 2c_i`). Abelianising gives the claim. ∎

For `n = 2` and `ρ = φ_J` (`ρ(∂f_i)` a transposition iff `i ∈ J`): `a = 2(k − |J|)`, `r = |J| − 1`, which is
round-36-orbifold Proposition 5.2(4). For `n = 1`: `H₁(Γ) = (ℤ/2)^k`.

**Lemma 1.2 (proved; the count test).** If `Γ ≅ (ℤ/2)^{*k}`, then `|Hom(Γ, G)| = I(G)^k` for every finite group G,
`I(G) = #{x ∈ G : x² = 1}`: `I(S₃) = 4`, `I(S₄) = 10`, `I(A₅) = 16`. ∎

**Lemma 1.3 (proved; how the dimensions are computed).** For a transitive ρ of degree n and any field F,
`dim_F H₁(H; F) = n·g − (n − 1) − rank_F ∂₂^ρ`, where g is the number of generators of the presentation of Γ
(non-tree edges) and `∂₂^ρ` is the `(n·#relators) × (n·g)` matrix of Fox derivatives of the relators (twisted ones
squared) evaluated in the permutation module `F[H\Γ]` (the cellular boundary of the n-sheeted cover of the
presentation complex; `ℤ^{ng}/im ∂₂^ρ ≅ H₁(H) ⊕ ℤ^{n−1}`, since `ℤ^{ng}/ker ∂₁` is free of rank n − 1). For n = 2 and p
odd, `F_p[Γ/ker φ] = F_p ⊕ F_p^φ` and `H₁(Γ; F_p) = 0` give the cheaper
`dim H₁(ker φ; F_p) = g − 1 − rank_p ∂₂^{(−1)^φ}` (Shapiro), with `∂₂^{(−1)^φ}` the g-column Fox matrix at
`x ↦ (−1)^{φ(x)}` (`round37_stable_exact selftest`: 334,550 comparisons of the two formulas on B³'s cap-4
component, 0 mismatches). ∎

**Proposition 1.4 (proved; the deviations have a sign).** For every contractible special polyhedron P (free or
not), every transitive `ρ: Γ → S_n` and every prime p,
`dim_{F_p} H₁(H; F_p) ≥ r + [p = 2]·a` (r, a as in Lemma 1.1),
so `h_ρ(p) := dim H₁(H; F_p) − r − [p = 2]a ≥ 0`, with `h_ρ(p) = 0` for all ρ, p when Γ is free (Lemma 1.1); for
n = 2 this is round-36-orbifold Prop 5.2(3) (`h_J ≥ 0`).
*Proof.* Let K be the presentation complex (one vertex, g = V + 1 edges, one 2-cell per face, attached along the
face word, squared for twisted faces; `#faces = V + 1` since `χ(P) = 1`) and `K_ρ` its n-sheeted cover with
`π₁ = H`. Then `χ(K_ρ) = n·χ(K) = n`, so `dim H₁(H; F) = 1 − n + dim H₂(K_ρ; F)` (Lemma 1.3 is the same count).
If `{x, y}` is a 2-cycle of `ρ(∂f_i)`, the lifts at x and at y of the 2-cell of the relator `(∂f_i)²` run around the
same closed path `x → y → x` of the 1-skeleton, so their difference is a 2-cycle of `K_ρ`; if x is a fixed point,
the lift at x has boundary `2·(loop ∂f_i at x)`, a cycle over `F₂`. These cycles involve pairwise disjoint sets of
2-cells, so they are independent, and `K_ρ` has no 3-cells: `dim H₂(K_ρ; F_p) ≥ Σ_i c_i + [p = 2] Σ_i fix_i`, i.e.
the claim. ∎

So every stage below is a *necessary condition* for `Γ ≅ (ℤ/2)^{*k}`, every failure is a proof of non-freeness,
hence (Theorem 1.3′) a proof that P does not meet the cover criterion, and by Proposition 1.4 every certificate has
`dim > prediction` (never `<`; the checker does not assume this; computed consistency check: all 17,558 certificates
of this round have `dim > prediction`). In particular the index-n scores
`S_n(P) = Σ_ρ Σ_p h_ρ(p)` (sum over transitive ρ of degree n up to conjugacy) are non-negative, depend only on the
orbifold (Γ with the classes of the cone points `∂f_i`, a T-invariant by round-36-orbifold §3.1) and vanish on free
classes, which makes `S_3` usable as a search energy (§7).

### 1.2 The battery (engine `experiments/round37_stable_exact.cpp`)

The presentation of Γ is rebuilt from the slot encoding (Round 35's engine is included verbatim for the moves and
the canonical form). Stages, in order; a class is **certified** at the first deviation and **flagged** if it passes
all stages that apply to its k:

| stage | test | applies to | cost |
|---|---|---|---|
| 0 (searches only) | some `h_J(p) > 0`, p ∈ {3, 5, 7} (Prop 5.2(3)), first deviation | all k | ≤ `3(2^k − 1)` ranks of g × g matrices |
| 1 | Lemma 1.1 for all `2^k − 1` index-2 subgroups at p = 2, 3, 5, …, 97 and 2³¹ − 1 | all k | `26(2^k − 1)` ranks |
| 2 | all of `Hom(Γ, S₃)`: count `= 4^k` (Lemma 1.2), Lemma 1.1 on each index-3 subgroup at p ∈ {2,3,5,7,11,13, 2³¹−1} | k ≤ 7 | `≤ 4^k + 1` leaves |
| 3 | Lemma 1.1 on each normal subgroup with quotient `V₄` (2-dimensional subspaces of `Hom(Γ, ℤ/2)`) | k ≤ 6 | `(2^k−1)(2^k−2)/6` subgroups |
| 4 | all of `Hom(Γ, S₄)`: count `= 10^k`, Lemma 1.1 on each index-4 subgroup (images `V₄`, `D₄`, `S₄`) | k ≤ 4 | `≤ 10^k + 1` leaves |
| 5 | all of `Hom(Γ, A₅)`: count `= 16^k`; Lemma 1.1 on its transitive degree-5 actions for k ≤ 3 | k ≤ 5 | `≤ 16^k + 1` leaves |

The limits in the third column are the defaults (`--k3 7 --kv4 6 --ks4 4 --ka5 5`; they can be raised per run, at
exponential cost). A stage either runs to completion or is skipped because k is above its limit; an enumeration stops
early only *above* the free count, which is itself a certificate (Lemma 1.2). There are no node limits (Round 36's
are gone), so "flagged" means exactly "passes every stage that applies at this k". Subgroups are taken up to conjugacy
(transitive homomorphisms up to conjugation in `S_n` or `A₅`), which does not change `H₁`. Certificates are written
as `CERT kind n p dim pred_r pred_a rho code`, with ρ given by the images of **all** edges of P (tree edges ↦
identity), so that they do not depend on the program's spanning tree.

**Independent checker (computed).** `experiments/round37_stable_certcheck.py` decodes the code with Round 34's Python
decoder, traces the faces and their twisting with Round 34's `faces`, checks that the edge images define a
homomorphism `Γ → S_n` (untwisted holonomies trivial, twisted holonomies involutions), builds the n-fold cover of the
2-complex (singular graph, untwisted cells, squared twisted cells; `V·n` vertices, `2V·n` edges), checks that it is
connected, computes `dim H₁(cover; F_p)` by its own elimination and the prediction (r, a) from the twisted
holonomies, and accepts iff both reproduce the claim and differ. With `--negctl` (claimed dimension + 1) it must
reject every line.

**Lean.** Lemma 1.2 is `ACResearch.Round37.StableCount.card_hom_free_prod_z2` in
`lean/ACResearch/Round37/StableCount.lean`: for every group G,
`Nat.card (Monoid.CoprodI (fun _ : Fin k => Multiplicative (ZMod 2)) →* G) = Nat.card {g : G // g ^ 2 = 1} ^ k`
(via `card_hom_coprodI`, the universal property of `Monoid.CoprodI`, and `card_hom_zmod_two`). No sorry, no
native_decide; `#print axioms`: propext, Classical.choice, Quot.sound for all three theorems. Lemma 1.1 (Kurosh) is
not formalised (the Kurosh subgroup theorem is not in Mathlib).

### 1.3 Calibration and re-certification (computed)

*B³'s component at cap 4* (`round35_stable_mm search b3.txt Bing 4 T,Tinv,N,Ninv --dumptw 5`, 2,207 classes;
`round37_stable_exact test`, 9 s):

| tw | classes | flagged (passed all stages) | certified | Round 35 GAP verdicts |
|---|---|---|---|---|
| 1 | 254 | 254 | 0 | 254 FREE |
| 2 | 656 | 590 | 66: index 2 61, degree 5 (A₅) 5 | 590 FREE, 66 NOTFREE (5 of them by A₅) |
| 3 | 750 | 466 | 284: index 2 257, index 3 27 | 447 FREE + 19 UNDECIDED among the 466 S₄ survivors |
| 4 | 394 | 95 | 299: index 2 246, index 3 46, index 4 7 | – |
| 5 | 103 | 0 | 103: index 2 84, index 3 19 | – |

Matching by canonical code: every one of the 254 + 590 + 447 classes that GAP proved FREE is flagged (no free class
is ever certified, as Lemmas 1.1–1.2 require), and every GAP-NOTFREE class is certified. The 19 `tw = 3` classes
that GAP left undecided pass every stage; they are either free or non-free in a way invisible at index ≤ 4 and to A₅
(open). All 752 certificates of this run are accepted by the checker, and all are rejected under `--negctl`.

*Round 36's hard cases.* The 182 entries (181 classes) that passed the S₃/D₅/S₄ cascade
(`results/round36_orbifold_passes.txt`): all certified, 106 at index 2 (the same 7-, 11-torsion as Round 36), 75 at
index 3, and the last one by `|Hom(Γ, A₅)| ≠ 16⁴` (it is the class Round 36 could only settle with an exact A₅ count);
1.1 s. The 37 classes of the complete R137 cap-12 search that Round 36 had to send to GAP: all 37 certified at
index 3, in 0.1 s. The three V22 classes that hit Round 36's node limit are covered by the V22 run below. All these
certificates pass the checker (182 + 37 lines; negative control: 0 accepted).

---

## 2. The criterion at higher twist (Q2)

Searches use `round37_stable_exact {bfs, anneal, descent}`. In `bfs`, a class is certified as soon as some
`h_J(p) > 0` (p ∈ {3, 5, 7}, first deviation, Prop 5.2(3)); the others go through the battery of §1.2. `anneal` is a
Metropolis walk on `E = S(P) + λ·max(0, V − V₀)` with the **non-freeness score** `S(P) = Σ_{J ≠ ∅} Σ_p h_J(p)`
(p ∈ {3, 5, 7, 11, 13}), `tw ≤ twmax`; `descent` is a best-first search on `(S(P), V)`. `S(P) = 0` is necessary for
freeness (Prop 5.2), and `S` depends only on the orbifold (Γ with its cone-point classes), a T-invariant
(round-36-orbifold §3.1), so only N and L̃ change it. In all searches every class
with `S(P) = 0` goes through the full battery, and any class passing it is written to a flag file. An untwisted
class would be reported separately (none was met).

### 2.1 Complete components at all twists (computed bounds)

| component, cap (moves T^{±1}, N^{±1}) | classes (status) | tw range | certified by `h_J(p) > 0` | certified by the battery | flagged |
|---|---|---|---|---|---|
| V22small, cap 15 | 115,846 (exhausted, = Round 33) | 3–16 | 115,771 | 75 (index 2 at other primes 54, index 3 21) | **0** |
| E562small, cap 21 | 4,596 (exhausted, = Round 35) | 7–19 | 4,596 | 0 | **0** |

So **every member of V22's component with ≤ 15 vertices and every member of E562's with ≤ 21 vertices fails the
cover criterion, at every twist** (Rounds 35–36 tested these components only at `tw ≤ 3` resp. `tw ≤ 4`; E562 has
no member with `tw ≤ 6` at cap 21, so it had not been tested there at all). By twist, V22 cap 15: `tw = 3`: 210, 4: 135, 5: 1,294, 6: 7,021, 7: 22,542,
8: 32,296, 9: 20,368, 10: 21,681, 11: 4,879, 12: 4,083, 13: 1,079, 14–16: 258. The 75 V22 classes with
`h_J(p) = 0` for p = 3, 5, 7 (54 with `tw = 4`, 12 with `tw = 5`, 9 with `tw = 7`) are certified by index-2
subgroups at other primes (13-torsion) or by index-3 subgroups, with line certificates
(`certificates/round37_stable_v22_c15.txt`, 75 / 75 accepted by the checker). Independent second check of the
`h_J(p) > 0` certificates: Round 36's `round36_orbifold_dncover.py` (Python, Reidemeister–Schreier) on 400 random
V22 classes with `tw ≤ 7`: all 400 have some `h_J(p) > 0` for p ∈ {3, 5, 7}, in agreement.

**Second check of the `h_J(p) > 0` verdicts by line certificates (computed).** 300 random E562 classes with
`tw ≤ 10` (150 from the cap-21 component, 150 from the first 80,000 classes of the cap-22 search) and the 400 V22
classes above were re-run in `test` mode with `--cert`: each gets an index-2 certificate (`φ_J`, p, `dim H₁(ker φ_J; F_p)`
and the Lemma 1.1 prediction `|J| − 1`); the checker accepts 300 / 300 and 400 / 400, and 0 under `--negctl`
(`certificates/round37_stable_e562_sample300.txt`, `certificates/round37_stable_v22_sample400.txt`).

### 2.2 E562 at cap 22 (time-limited, computed bound)

`round37_stable_exact bfs e562.txt E562small 22 T,Tinv,N,Ninv --timelimit 600 --testtw 12`: 1,266,234 classes
generated, 1,083,904 expanded in 600 s (not exhausted). Every class with `tw ≤ 12` was tested (436,196 classes) and
**every one is certified at index 2** (some `h_J(p) > 0`, p ∈ {3, 5, 7}); 0 flagged. Classes with `tw > 12` were
generated but not tested (the cost of stage 1 is `2^k − 1` ranks). New compared with cap 21: the component reaches
**tw = 4** (1 class with V = 21, 99 with V = 22) and **tw = 6** (5 with V = 21, 797 with V = 22); by twist the tested
classes are `tw = 4`: 100, 6: 802, 7: 9,975, 8: 35,470, 9: 47,070, 10: 67,075, 11: 109,264, 12: 166,440, and the
minimum of the first-deviation score is 1 throughout. No member of E562's component with `tw ≤ 3` was met.

### 2.3 Anneals and descents on the non-freeness score (computed bounds)

Every class visited by an anneal or a descent is scored; every class with `S(P) = 0` goes through the battery; every
flagged class (in practice: `k > 7`, where stage 2 is skipped by default) is re-tested offline with
`--k3 10 --kv4 9`. All certificates were re-checked by `round37_stable_certcheck.py`.

| run (moves, cap, tw window, time) | steps / expansions | distinct classes scored | tw reached | `S = 0` classes | certified by the battery | flagged → offline |
|---|---|---|---|---|---|---|
| V22small anneal (T, N, L̃; cap 18; tw ≤ 10; 480 s; λ = 0.5, T = 1, seed 3701) | 355,840 steps | 105,594 | 2, 4–10 | 11,209 (tw 4–10) | 11,073 (index 2: 77, index 3: 10,996) | 136 (tw 8–10) → all index 3 |
| E562small anneal (T, N, L̃; cap 25; tw ≤ 11; 480 s; seed 3702) | 75,328 steps | 21,013 | 6–11 | 0 (min S = 3, at tw 6 and 8) | – | 0 |
| V22small descent (best-first on (S, V); T, N; cap 18; tw ≤ 10; 360 s) | 2,613 expansions | 72,571 | 5–10 | 0 (min S = 1, at tw 6) | – | 0 |
| E562small descent (T, N; cap 25; tw ≤ 11; 360 s) | 3,364 expansions | 17,134 | 7–11 | 0 (min S = 6, at tw 8) | – | 0 |

Findings. (i) **V22's 3-deformation class has members with `tw = 2`**: the anneal (T, N, L̃, `V ≤ 18`) met 23
distinct `tw = 2` classes; all have `S = 2` and are certified at index 2 (the T/N component at cap 15 has no member
below `tw = 3`). (ii) The score does reach 0 in V22's component at every twist from 4 to 10, on 11,209 classes:
for these, every branched double cover has `H₂(P_J; F_p) = 0` for p = 3, 5, 7, 11, 13, and they are certified only by
index-3 subgroups (`H₁(H; F_p)` larger than the Lemma 1.1 prediction at p = 5: 5,882 classes, p = 11: 4,668,
p = 7: 365, p = 2: 216, p = 13: 1) or by index-2 subgroups at p = 19 (77). So the Round 36 score (`Σ h_J`) is not a
good proxy for "close to free": a search guided by it can sit at `S = 0` far from freeness. (iii) Nothing passed the full battery: 0 flagged classes remain.
(iv) The descents (moves T, N only) never reached `S = 0`; the anneal (which also uses L̃) reached it in V22 at
`V = 17, 18`. In E562's class no run met a class with `S = 0` (minimum 3 in the anneal, 6 in the descent; the BFS runs
use the first-deviation test and found some `h_J(p) > 0` in every class).

### 2.4 The other candidates (computed bounds)

`round37_stable_runs.sh … B`: BFS with T^{±1}, N^{±1}, the battery at **every** twist (Rounds 35–36 tested these
components only at `tw ≤ 3` resp. 4).

| candidate, cap | classes (status) | tw range | certified by `h_J(p) > 0` | certified by the battery | flagged |
|---|---|---|---|---|---|
| C4, cap 10 | 16,422 (exhausted, 2.7 s) | 2–11 | 16,373 | 49 (index 3; 43 of them `tw = 2`) | 0 |
| R107small, cap 12 | 26,479 (exhausted, 28 s) | 2–12 | 25,418 | 1,061: all 941 `tw = 2` classes by `A₅` (864 degree-5 line certificates, 77 by `\|Hom(Γ, A₅)\| ≠ 256`), 120 index 3 | 0 |
| R137small, cap 11 | 24,325 (exhausted, 5 s) | 2–12 | 24,274 | 51 (index 2 at other primes 3, index 3 48) | 0 |
| U18asmall, cap 12 | 80,492 (exhausted, 17 s) | 3–13 | 80,489 | 3 (index 3) | 0 |
| V20csmall, cap 13 | 489,725 (exhausted, 152 s) | 3–14 | 489,701 | 24 (index 3) | 0 |
| F8small, cap 18 | 304,111 (time limit 180 s; 291,840 expanded) | 3–17 | 304,111 | 0 | 0 |
| V20asmall, cap 15 | 337,721 (time limit 180 s; 269,312 expanded) | 2, 4–16 | 335,401 | 2,320 (index 2 at p = 11; among them all 2,122 `tw = 2` classes) | 0 |
| V20bsmall, cap 16 | 358,820 (time limit 180 s; 256,000 expanded) | 3–16 | 358,670 | 150 (index 2 at other primes, `tw = 4`) | 0 |

The 77 R107 classes certified by the `A₅` count have no line certificate; Round 35's independent count
(round-35-stable §2.3: all 941 `tw = 2` classes of R107small cap 12 have `|Hom(Γ, A₅)| ≠ 16²`) agrees. All line
certificates of these runs pass the checker (results file).

### 2.5 How much do these bounds say? (computed calibration + heuristic)

The battery is only as informative as B³'s own component allows. At cap 4 (§1.3) the fraction of B³'s classes that
pass every stage (the only classes that can be free) is 254/254 at `tw = 1`, 590/656 at `tw = 2`, 466/750 at
`tw = 3`, 95/394 at `tw = 4` and **0/103 at `tw = 5`**. At cap 5
(`round37_stable_exact bfs b3.txt Bing 5 T,Tinv,N,Ninv --ka5 3 --timelimit 240`: 31,976 of the 60,399 classes of the
component, 31,521 twisted ones tested) the passing fractions are 2,474/2,474 (`tw = 1`), 6,571/7,182 (2),
6,856/9,979 (3), 3,197/7,791 (4), 632/3,494 (5; these pass stages 1–3, and a random 20 of them also pass the full
stages 4–5 with `--ks4 5 --ka5 5`) and **0/601 at `tw = 6`**; the 1,022 certificates of this run pass the checker
(`certificates/round37_stable_b3cap5.txt`). So the members of the 3-ball's class that can be free thin out quickly
with the twist and, at these caps, stop at `tw = 5`. Hence the absence of flagged classes at `tw ≥ 6` in V22's and
E562's components is *not* evidence against the candidates. The informative comparison is at
low twist: V22's 345 members with `tw ≤ 4` (cap 15) and E562's 100 members with `tw = 4` (cap 22) are all certified
non-free, whereas 62% of B³'s `tw = 3` and 24% of its `tw = 4` members pass (cap 4); likewise every `tw = 2` member met
of C4 (168), R107 (941), R137 (21), V20a (2,122) and V22 (23) is certified, against 590 of B³'s 656 that pass. That is a difference between the
components at the explored caps, not an invariant (heuristic).

---

## 3. T-class normal forms at caps 5–6 (Q3)

Invariant: King's `tv~_{2,1}` reduced modulo the Biedenharn–Elliott ideal (round-36-orbifold Theorem 3.1), the same
Round 25 core and variable table as `round36_orbifold_tvtclass.py`; `experiments/round37_stable_nfscan.py`
computes the state sums, reduces each distinct state sum once in one Singular job, and compares with the
candidates' normal forms. At `tw = 2` every normal form met has the shape
`D²w₂³t₂² + t₁² + Σ_{i ≤ j} (a_{ij} C² + b_{ij} CD) t_i t_j`, so it is a vector `(a₁₁, a₁₂, a₂₂, b₁₁, b₁₂, b₂₂) ∈ ℤ⁶`.

### 3.1 B³'s classes at caps 4–6 against the candidates (computed)

`tw = 2`. Candidates: Round 36's 64 normal forms (R107 `tw = 2`, `V ≤ 12`; R137; C4 `V ≤ 11`) plus, new here, all
4,780 `tw = 2` classes dumped by Round 36's time-limited C4 cap-12 search (39 normal forms), the exhaustive components C4 cap 10 (168 classes,
14 normal forms), R107small cap 12 (941, 18) and R137small cap 11 (21, 7): **96 distinct candidate normal forms**.

| B³ sample (`tw = 2`, complete component at the cap) | classes | distinct state sums | distinct normal forms | shared with the 96 candidate normal forms |
|---|---|---|---|---|
| cap 4 (control: Round 36 found 21) | 656 | 243 | 21 | 0 |
| cap 5 | 12,669 | 3,284 | 51 | 0 |
| cap 6 (1,795,452 classes in all, exhausted in 129 s) | 238,176 | 47,785 | 117 | 0 |

`tw = 3` (first comparison at this twist): B³ cap 5, 19,307 classes, 4,676 state sums, **255** normal forms, against the
`tw = 3` classes of C4 cap 10 (564 classes, 57 normal forms), R107small cap 12 (54, 38), R137small cap 11 (21, 9),
U18asmall cap 12 (3, 3) and V22small cap 15 (210, 9): **116** candidate normal forms, **0 shared**.

So no T-path elimination attempt is triggered (that needs a shared normal form), and none was run. The B³ normal forms
keep multiplying with the cap (21 → 51 → 117 at `tw = 2`), so "not shared at cap c" says little: the counts are
bounds, not separations. Second check: the cap-4 numbers reproduce Round 36's independent run (21 normal forms; the
state sums use Round 25's core, the reduction is Singular's `reduce` against the reduced Gröbner basis).

### 3.2 What is N-stable in these normal forms (computed + proved)

All the B³ classes above are 3-deformation equivalent (one component), so anything that a 3-deformation invariant
could see in the normal form must be constant on B³'s classes. At `tw = 2` every normal form is
`D²w₂³t₂² + t₁² + Σ_{i ≤ j}(a_{ij} C² + b_{ij} CD) t_i t_j`, i.e. a vector `v ∈ ℤ⁶` (at `tw = 3`, `v ∈ ℤ⁸`, same
shape with cubic t-monomials). `experiments/round37_stable_nflattice.py` computes the affine lattice spanned by B³'s
vectors:

* `tw = 2`, caps 4–6 (117 vectors): rank 6 over ℚ, elementary divisors `1, 1, 1, 1, 1, 5`. So the **only** affine
  functionals constant on B³'s sample are, up to the lattice, one congruence mod 5:
  `a₁₁ − a₁₂ + a₂₂ + 3(b₁₁ − b₁₂ + b₂₂) ≡ 2 (mod 5)`; no congruence mod any other prime, no rational relation.
* `tw = 3`, cap 5 (255 vectors): rank 8, elementary divisors `1, …, 1, 5`; again one congruence mod 5.
* **Every** candidate normal form satisfies the same congruence (96 / 96 at `tw = 2`, 116 / 116 at `tw = 3`) and lies in
  the affine ℚ-span of B³'s.

**Proposition 3.1 (proved + computed).** The congruence is the evaluation of the normal form at an `F₂₅`-point of the
Biedenharn–Elliott variety: `(A, B, C, D, w₂, t₁, t₂) = (√2, 2, 2, 1, 3, 1, −1)`, at which every normal form met (B³
and candidates, `tw = 2` and 3, 117 + 96 + 255 + 116 normal forms) takes the value 1. Moreover the value of King's
state sum `tv~_{2,1}(P)` itself at this point equals that of its normal form.
*Proof.* `experiments/round37_stable_nfpoint.py`: the reduced Gröbner basis `G₀` of the BE ideal over ℚ (the one
`nfscan` reduces against) has 22 elements, all with integer coefficients and leading coefficient 1 (computed), so
reducing the integral polynomial `tv~(P)` by `G₀` never divides: `tv~(P) − NF(P) ∈ Σ ℤ[x]·g`, `g ∈ G₀`. Singular
(char 5) gives `std(G₀ + (C − 2, D − 1, B − 2, w₂ − 3, t₁ + t₂, t₁v − 1)) = (t₁ + t₂, w₂ + 2, D − 1, C − 2, B − 2, t₂v + 1, A² − 2)`,
so these points lie on `V(G₀ mod 5)` (with `A ∈ F₂₅`); there `tv~(P) = NF(P)`. The values are a direct evaluation. ∎

So the one N-stable feature the data show is the value of a **numerical** state sum (a single solution of the BE
equations over `F₂₅`), and it is blind: it takes the same value on B³ and on every candidate class met (at
`t₁ = 1`, the value 1 at `tw = 2` and 3). This is the expected outcome: Round 25 Remark F showed that for colour sets
with at most two colours King's ideal invariant reduces to numerical state sums, which are blind on these
contractible complexes, and Round 33 found the p = 5 solution blind. **Answer to the second half of Q3 (computed +
heuristic):** within `tv~_{2,1}` modulo BE, no N-stable refinement that distinguishes anything exists in the
data: every functional of the normal form that is constant on B³'s T-classes (as an N-stable invariant must be) is
also constant on all candidate classes. How N acts on the normal form beyond this is visible in the data: B³'s
`tw = 2` T-classes at cap 6 lie in one T^{±1}/N^{±1} component, and the differences of their 117 normal forms generate
the whole index-5 sublattice, so N-moves (through classes of other twists) change `v` in every direction the
congruence allows. (Heuristic:) a refinement that could become a 3-deformation invariant would have to come from a
larger colour set (King's `tv~_{r,s}` with `r ≥ 3`), not from this one.

---

## 4. Discussion

* **Q1 is answered (proved + computed).** Every stage of the battery is a necessary condition for
  `Γ ≅ (ℤ/2)^{*tw}` (Lemmas 1.1–1.3; Lemma 1.2 in Lean), every failure comes with a line certificate that an
  independent program re-checks, the free classes of B³'s component pass, and the classes that needed GAP or hit node
  limits in Rounds 35–36 are decided in seconds. What remains open is exactly the set of flagged classes: those that
  pass every stage. Among B³'s classes at cap 4 these are the GAP-FREE ones plus 19 `tw = 3` classes GAP could not
  decide.
* **Q2: no candidate member with free Γ was found, at any twist, in any search (computed bounds, §2).** V22's
  component is now settled at every twist up to cap 15 and E562's up to cap 21 (and for `tw ≤ 12` through 1.27 million
  classes at cap 22), and so are C4 (cap 10), R107small (12), R137small (11), U18asmall (12) and V20csmall (13), with
  time-limited searches of F8small, V20asmall, V20bsmall and anneals/descents of V22 and E562 on top. This is a bound, not an obstruction: by §2.5 the members of B³'s own class that can be free have `tw ≤ 5`
  at caps 4–5 (none of 601 at `tw = 6`), so high-twist searches can only find a free member if the candidate's class
  has free members at high twist, which B³'s does not show at these caps.
* **Q3: no shared normal form, and no non-trivial N-stable part (computed + proved, §3).** The `tv~_{2,1}` normal
  forms of B³'s T-classes multiply with the cap (21, 51, 117 at `tw = 2`), never meet the candidates', and their only
  N-stable linear feature is a blind numerical state sum (Proposition 3.1).
* Nothing here is a 3-deformation invariant that separates a candidate from B³, and nothing eliminates a candidate.

---

## 5. Reproduction

```
R=/home/user/ac-conjecture-proof; S=<scratch>; cd $S
for f in b3 spines small r107s e562; do cp $R/results/round37_stable_input_$f.txt $f.txt; done   # Round 35 slot encodings
g++ -O2 -march=native -std=c++17 -I $R/experiments -o exact37 $R/experiments/round37_stable_exact.cpp
g++ -O2 -march=native -std=c++17 -o mm35 $R/experiments/round35_stable_mm.cpp
# Section 1.3: calibration and re-certification
./mm35 search b3.txt Bing 4 T,Tinv,N,Ninv --dumptw 5 --dumpfile b3cap4.lt
./exact37 selftest b3cap4.lt                                    # 334,550 comparisons, 0 mismatches
./exact37 test b3cap4.lt --cert b3cap4_cert.txt > b3cap4_exact.txt
grep -v '^#' $R/results/round36_orbifold_passes.txt | awk -F' [|] ' '{print $NF}' > r36pass.lt
./exact37 test r36pass.lt --cert r36pass_cert.txt
python3 -B $R/experiments/round37_stable_certcheck.py b3cap4_cert.txt            # and --negctl; same for every CERT file
# Section 2: higher twist
./exact37 bfs small.txt V22small 15 T,Tinv,N,Ninv --timelimit 900 --cert v22_c15_cert.txt --flag v22_c15_flag.lt
./mm35 search small.txt V22small 15 T,Tinv,N,Ninv --dumptw 7 --dumpfile v22_c15_tw7.lt
awk '$1==4||$1==5||$1==7' v22_c15_tw7.lt > v22_c15_tw457.lt; ./exact37 test v22_c15_tw457.lt --only0 1 --cert v22_c15_cert2.txt
nice -n 10 bash $R/experiments/round37_stable_runs.sh ./exact37 . runsA A     # E562 caps 21, 22; anneals; descents
nice -n 10 bash $R/experiments/round37_stable_runs.sh ./exact37 . runsB B     # the other candidates
./exact37 test runsA/v22_ann18_flag.lt --k3 10 --kv4 9 --cert flag_cert.txt   # flagged classes with k above the defaults
./exact37 bfs b3.txt Bing 5 T,Tinv,N,Ninv --ka5 3 --timelimit 240 --cert b3_c5_cert.txt --flag b3_c5_flag.lt   # §2.5
python3 -B $R/experiments/round36_orbifold_dncover.py ...                      # second check, as in round-36-orbifold §6
# Section 3: normal forms
./mm35 search b3.txt Bing 6 T,Tinv,N,Ninv --dumptw 2 --dumpfile b3cap6_tw2.lt      # nfscan keeps tw = 2 (--tw)
python3 -B $R/experiments/round37_stable_nfscan.py b3cap6_tw2.lt --cand $R/results/round36_orbifold_tvtclass.txt --out b3_c6_tw2.txt
python3 -B $R/experiments/round37_stable_nflattice.py b3_c*_tw2.txt --cand <candidate NF files>
python3 -B $R/experiments/round37_stable_nfpoint.py <NF files>
```
The candidate dumps are `./mm35 search spines.txt C4 10 ...`, `r107s.txt R107small 12`, `small.txt R137small 11`,
`small.txt U18asmall 12` with `--dumptw 4`, filtered by twist; the complete list of commands and outputs is in
`results/round37_stable_searches.txt` and `results/round37_stable_nf.txt`. Lean:
`export PATH=$HOME/.elan/bin:$PATH; cd $R/lean; lake env lean ACResearch/Round37/StableCount.lean`.

## 6. Files

* `experiments/round37_stable_exact.cpp` — the battery (§1.2), searches (`bfs`, `anneal`, `descent`), certificates.
* `experiments/round37_stable_certcheck.py` — independent certificate checker (`--negctl`).
* `experiments/round37_stable_runs.sh` — run sequence of §2 (parts A, A2, B).
* `experiments/round37_stable_nfscan.py`, `round37_stable_nflattice.py`, `round37_stable_nfpoint.py` — §3.
* `lean/ACResearch/Round37/StableCount.lean` — Lemma 1.2 (`card_hom_free_prod_z2`, `card_hom_coprodI`,
  `card_hom_zmod_two`).
* `results/round37_stable_calibration.txt` (§1.3), `results/round37_stable_searches.txt` (§2),
  `results/round37_stable_nf.txt` (§3), `results/round37_stable_input_{b3,spines,small,r107s,e562}.txt` (inputs).
* `certificates/round37_stable_{b3cap4,b3cap5,r36pass,r36undec,v22_c15,e562_sample300,v22_sample400}.txt` and the search
  certificates `certificates/round37_stable_runs_{v22_ann18,partB}.txt.gz` (gunzip before checking),
  `certificates/round37_stable_runs_v22_ann18_flagged.txt` (one `CERT` line per certified class; checker output in the
  results files).

## 7. Leads for Round 38

1. **Index-3 score as the search energy, at low twist.** In V22's class the index-2 score is 0 on 11,209 classes that
   are non-free only at index 3, so `S` is a poor guide; Proposition 1.4 makes `S₃` (and `S₂ + S₃`) a valid
   non-negative energy. Since B³'s possibly free members sit at `tw ≤ 5`, anneal on `μ·tw + S₂ + S₃` starting from V22's
   `tw = 2` members (cap 18) and E562's `tw = 4` members (cap 22), with the battery on every `S₂ = S₃ = 0` class.
2. **Close the calibration gap.** The 19 `tw = 3` classes of B³'s cap-4 component that GAP could not decide pass the
   whole battery. Decide them (counts in `S₅`, `PSL(2,7)`; Lemma 1.1 at degrees 5–8; or an explicit Tietze proof of
   freeness). Then finish the B³ calibration at cap 5 (§2.5: exhaust the component, decide the flagged `tw = 4, 5`
   classes with GAP) so that a flagged candidate class could be read against B³'s own statistics.
3. **Three colours.** Proposition 3.1 shows that `tv~_{2,1}` mod BE has only a blind N-stable part. Compute King's
   `tv~_{3,1}` normal forms mod BE on B³'s `tw = 1, 2` T-classes (caps 4–5) and on the candidates, and determine the
   sublattice that is constant on B³ (the N-stable part). A non-blind N-stable functional would be the first
   candidate 3-deformation invariant from this family.
