# Round 24 — literature: AK(3) is **not publicly established** to be stably AC-trivial (the only claim rested on MMS02 Theorem 1.4, which is false as printed — explicit A5 witness given here); public frontier to 2026-12-12 surveyed; no disproof is claimed

Date: 2026-12-12. Track: `literature` (Round 24, researcher 1 of 5). Status: complete for this round.

**Labels.** Every statement carries one of: **proved** (proof given here), **computed** (exact finite computation, reproduction command in §5), **external** (published or posted by others, with citation; "verified here" is added when I re-checked it), **conjectured**, **open**. "Self-reported" marks external material that has not been peer reviewed. Nothing in this note is a disproof of the AC conjecture, ordinary or stable, and nothing proves that any presentation is not AC-trivial.

---

## Summary

1. **Task A verdict: "not publicly established".** The only public claim that AK(3) = ⟨x,y | x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹⟩ is stably AC-trivial is Theorem 1 of Shehper et al. arXiv:2408.15332**v1** (2024-08-27), repeated by Lisitsa arXiv:2501.18601v1 (2025-01-17). Both rest on one theoretical input: that the length-25 presentation P = (x⁻¹y⁻¹xy⁻¹x⁻¹yxy⁻²xyx⁻¹y, y⁻¹x⁻¹y²x⁻¹y⁻¹xyxy⁻²x) is stably AC-trivial because it comes from Theorem 1.4 of Myasnikov–Myasnikov–Shpilrain (MMS02, Contemp. Math. 296, 2002). The 14-relator "Wirtinger presentation" printed in the proof of that theorem has a misprinted relator (x₁₃ = x₅x₁₂x₅⁻¹ instead of x₄x₁₂x₄⁻¹). Shehper et al. **v2** (2025-02-11, Remark 14 and Appendix F) and the published version of Lisitsa's paper (J. Comput. Algebra 16 (2025) 100041; abstract) withdraw the claim (external, verified here against the primary texts). I found no explicit stable trivialization of AK(3), or of any presentation stably equivalent to it, in any paper, appendix, Zenodo record, GitHub repository, the SAIR challenge data or the SAIR proof-track submissions.
2. **New computed facts supporting the verdict.**
   - (a) Theorem 1.4 of MMS02 is **false as printed**. Its two-relator group G = ⟨x,y,z | x = z[[y⁻¹,x⁻¹],z], y = x[[y⁻¹,x⁻¹],z⁻¹][z⁻¹,x]⟩ maps **onto A₅**, so it is not ℤ. For the explicit word w = xyxy⁻² (exponent sum +1), the presentation ⟨x,y,z | r₁, r₂, w⟩, which the theorem says presents the trivial group, maps onto A₅ via x ↦ (2 3 4), y ↦ (1 2 3), z ↦ (0 2 1). This is computed by two independent scripts and **proved in Lean 4** (kernel `decide`, standard axioms only, no `sorry`, no `native_decide`): `lean/ACResearch/Round24/LiteratureMMS.lean`, theorem `mms02_theorem_1_4_false`. The printed 14-relator presentation W′ is not a Wirtinger presentation of an unknot diagram: W′∖r₇ has a homomorphism onto S₃ with non-constant image. The corrected W passes the same test for all 14 deletions. (computed/proved; §1.4)
   - (b) The member w = x⁻¹yz of the family gives exactly P after eliminating z = y⁻¹x (computed). With Lemma 4 (proved: AC moves plus one stabilization suffice), AK(3) is stably trivial iff P is iff the 3-generator presentation Q₃ = ⟨x,y,z | r₁, r₂, x⁻¹yz⟩ is. The stable status of Q₃ is unknown.
   - (c) All four public P → AK(3) sequences replay exactly, every recorded state checked, with two independent verifiers: Shehper's 53 h-moves, and Lisitsa's S1 (252 moves), S2 (160) and S5 (109). So **P ~AC AK(3) holds in the ordinary sense** (computed). One source typo was found in Lisitsa's S2 (move 81), with a unique correction.
   - (d) SAIR Andrews–Curtis challenge, snapshot of 2026-12-12T21:40Z. The three pool copies of AK(3) (ac-/sac-00399, 06279, 06945) and AK(4) (00472) are unsolved in both the AC and the stable track, with 0 teams. The stable-solved and AC-solved sets coincide (7,443 each). All 62 public proof-track submissions are labelled "partial". None claims a disproof, and none claims a stable trivialization of AK(3) (computed from public API data; §1.7).
3. **Barmak / Gilman–Myasnikov (Task C).**
   - Barmak's counterexample to the strong (Q*) generalized AC conjecture uses the relation-module ("winding") vector modulo GE₂(ℤ[ℤ²]) and Evans' matrix. **Proved here:** no invariant of this kind can separate Q∗P from Q∗P_std for a balanced presentation P of the trivial group, for any presentation Q of any group (Proposition 2).
   - Fernández (Trans. AMS 2024) showed that Barmak's own pair is Q**-equivalent, so his mechanism does not survive stabilization even in its home case (external).
   - Gilman–Myasnikov prove faithfulness of the full AC-group action on nontrivial orbits for torsion-free non-elementary hyperbolic groups. This is a statement about the acting group, not about orbits, and gives no computable orbit invariant (§3.5).
4. **No-go table (Task D2).** BLM's finitary theorem **does cover rank k = 2** (Theorem 1.1 needs k ≥ max{d_G(G), 2}; Corollary 1.3 is stated for every k ≥ 2). It is consistent with the parallel lineage's B/E/H/TH05/TH08/TH10 results, which strengthen it on the solvable/finite/abelian side. Other no-gos:
   - Bobtcheva–Quinn: reduced quantum invariants of 2-complexes with χ ≥ 1 depend only on homology.
   - Hog-Angeloni–Metzler: solvable test groups cannot distinguish Q**.
   - Lackenby/Guo: thickenable ⇒ AC-trivial, so a counterexample must be non-thickenable.
   - Proposition 2 here.
5. **Ranked routes (Task D3).** The credible routes are all of the same kind: a *basis-sensitive* invariant from an infinite, non-virtually-solvable quotient with no solvable or finite normal subgroups (ordinary AC), or the C4 chirality question. Every complex-level route to a **stable** disproof is closed by known theorems except an invariant of 3-deformation type finer than simple homotopy type, and none is known. The cheapest informative experiments are listed in §4.3 and §7. None of them can by itself prove non-triviality.

---

## 1. Task A — the stable status of AK(3)

### 1.1 Verdict

**AK(3) stable status: not publicly established.**

Precise reason:
- (i) The only published claim (Shehper et al. 2408.15332v1, Theorem 1; Lisitsa 2501.18601v1) derives it from the stable triviality of P, which was taken from MMS02 Theorem 1.4.
- (ii) That theorem is false as printed (computed below, §1.4). The family it describes was built from a misprinted 14-relator presentation that is not a Wirtinger presentation.
- (iii) Shehper et al. 2408.15332v2 (Remark 14, Appendix F) and the published Lisitsa paper (JCA 16 (2025) 100041, abstract) explicitly withdraw the conclusion.
- (iv) No explicit sequence of AC moves and stabilizations from AK(3), or from any presentation known to be stably equivalent to it, to the trivial presentation exists in any source I could find (§1.7).
- (v) Independent public evidence agrees:
  - the 2026 ProofAtlas page ("stable status remains unresolved");
  - Lackenby 2026 (lists AK(k), k ≥ 3, among potential counterexamples to the stable conjecture);
  - Fagan–McCammond 2026 ("Our 7-vertex fake surface for AK3 is the simplest fake surface whose Andrews–Curtis status is unknown");
  - Fernández 2024 (AK_n stable status "remains open" for n > 2);
  - the SAIR stable instances of AK(3), unsolved by every team after the 2026-11-30 close.

The README of this repository says that "Lisitsa's corrected published paper reports that the stable AK(3) claim depended on an incorrect theorem". **Verified:** the published abstract (recovered via OpenAlex; the ScienceDirect page returned HTTP 403 here) reads, with the MathML symbol AK(3) dropped by the index:

> "Subsequent to our initial submission, it has emerged that the earlier theoretical claim about the stable AC-trivializability of P — on which the Shehper et al. result relied — was based on an incorrect theorem, and thus the status of [AK(3)] remains unresolved. While this paper does not establish the stable AC-triviality of [AK(3)], it contributes a reproducible and verifiable case study …"

The published abstract does not name the theorem. Shehper v2 identifies it as [MMS02, Theorem 1.4] (Remark 14: "affecting the validity of one of their main theorems ([MMS02, Theorem 1.4])"). Bibliographic data: Crossref gives issue date 2025-12; OpenAlex gives online date 2025-10-15; Elsevier metadata says open access. Only arXiv v1 of 2501.18601 exists (checked 2026-12-12), and the Zenodo data record 10.5281/zenodo.14567743 is at v1.0 (2024-12-29, CC-BY-4.0).

### 1.2 Source-by-source record

| Source | Version / date | What it says about stable AK(3) | Basis | Status |
|---|---|---|---|---|
| MMS02 (Myasnikov–Myasnikov–Shpilrain), Contemp. Math. 296 (2002) 183–198, arXiv:math/0302080 | 2002/2003 | Nothing about AK(3)'s stable triviality. Prop. 1.2: AK(3) is **stably AC-equivalent** to ⟨x,y \| x⁴ = yx²y⁻¹x⁻¹yx²y⁻¹, y = [x²,y]³⟩, which is not a trivialization. Theorem 1.4 + remark: the 3-generator family "determines the trivial group" and "these are not counterexamples to the weak Andrews–Curtis conjecture". The member w = x⁻¹yz reduces to a length-25 presentation, which their program shortens to length 14 | Wirtinger presentation of an unknot diagram (p. 10) + Reidemeister moves | Theorem 1.4 **false as printed** (§1.4). The p. 10 relator x₁₃ = x₅x₁₂x₅⁻¹ is a misprint for x₄x₁₂x₄⁻¹ |
| MMS02 p. 4 | — | Gersten (unpublished): AK(2) stably AC-trivial | unpublished | superseded: AK(2) is ordinarily AC-trivial (MMS02 Prop. 1.1(a); Miasnikov 1999/2003 genetic algorithm, arXiv:math/0304306) |
| Shehper et al., arXiv:2408.15332v1 | 2024-08-27 | Theorem 1: AK(3) is stably AC-trivial | P stably trivial "by MMS02 Thm 1.4" (w = x⁻¹yz) + 53 h-moves P → AK(3) found by greedy search | withdrawn in v2 |
| Shehper et al., arXiv:2408.15332v2 | 2025-02-11 | Introduction: "after closer inspection, we discovered a subtle misprint in [MMS02, p.10] that had gone unnoticed for more than 20 years. This misprint undermines the claim that (1) is stably AC-trivial." Appendix F: W′ is not Wirtinger (deleting r₇ gives the braid group B₃, deleting r₁₄ gives ℤ); W′∖r₁₂ is not ℤ; the presentations are "not necessarily stably AC-trivial". The 53-move path P → AK(3) is kept "for completeness" | — | current. External, verified here (§1.4, §1.5) |
| Lisitsa, arXiv:2501.18601v1 (only version) + Zenodo 10.5281/zenodo.14567743 v1.0 | 2025-01-17 / 2024-12-29 | Title "Stable Andrews–Curtis trivialization of AK(3) revisited". Prover9-derived AC sequences P → AK(3): S1 (252), S2 (160), S3 (70), S4 (57, uses an automorphism move, justified by Panteleev–Ushakov) and S5 (110). Stable triviality of P taken from MMS02/Shehper v1 | as Shehper v1 | stable claim withdrawn in the published version |
| Lisitsa, J. Comput. Algebra 16 (2025) 100041, doi:10.1016/j.jaca.2025.100041 | online 2025-10-15, issue 2025-12 | "the status of [AK(3)] remains unresolved"; "does not establish the stable AC-triviality" | — | current (abstract; full text not accessible here) |
| Carreras, arXiv:2607.23611 | 2026-07-26 | Certificates MS(3,yx²y) ~AC AK(3), MS(3,y⁻¹x²y⁻¹) ~AC AK(3); AK(3) open | ordinary AC certificates | external (not replayed here) |
| Lackenby, arXiv:2606.06122 | 2026-06-04 | Lists AK(k), k ≥ 3, as potential counterexamples to the **stable** conjecture | — | external |
| Fagan–McCammond, arXiv:2611.31420 | 2026-11-23 | The 7-vertex fake surface for AK₃ is "the simplest fake surface whose Andrews–Curtis status is unknown" | — | external |
| Fernández, Trans. AMS 377 (2024) 2495–2523, arXiv:1912.00115 | 2019/2024 | AK₂ satisfies AC (Q**); "For n > 2, the question remains open" | discrete Morse theory | external |
| ProofAtlas page (checked by its authors 2026-08-09) | 2026 | "does not establish stable AC-triviality of AK(3), whose stable status remains unresolved" | survey | external |
| SAIR ACC challenge (Caltech + SAIR; Fagan, Gukov, Tao) | snapshot 2026-12-12T21:40Z | sac-00399, sac-06279, sac-06945 (= AK(3)) unsolved, 0 teams | public API | computed from public data (§1.7) |

### 1.3 The chain and where it breaks

The v1 argument is the chain

  Q₃ := ⟨x,y,z | r₁, r₂, x⁻¹yz⟩  →(eliminate z = y⁻¹x; a Tietze move, hence a 3-deformation)→  P  →(53 ordinary AC moves)→  AK(3),

where r₁ = x⁻¹z[[y⁻¹,x⁻¹],z] and r₂ = y⁻¹x[[y⁻¹,x⁻¹],z⁻¹][z⁻¹,x], with [a,b] = aba⁻¹b⁻¹.

- The second arrow is correct (computed, §1.5).
- The first arrow is correct (computed, §1.4 check 3).
- The missing link is "Q₃ is stably AC-trivial". This was to follow from MMS02's construction: a correct unknot Wirtinger presentation W, minus one relator, plus a relator w of exponent sum ±1, is stably AC-trivial. This is Shehper v2 Proposition 12, proved there via Reidemeister moves; external. But Q₃ does **not** come from a correct Wirtinger presentation. It comes from the misprinted W′.
- Consequence (proved below, given the computations): AK(3) is stably AC-trivial **iff** P is **iff** Q₃ is. So the withdrawal leaves AK(3)'s stable status exactly where it was before 2024.

**Lemma 4 (proved).** Q₃ and P are stably AC-equivalent using only AC moves and one (de)stabilization. No automorphism moves are needed.

*Proof.* Write s = x⁻¹yz, so that z = y⁻¹x·s.
1. **Substitute z.** For each occurrence of z in rᵢ, write rᵢ = A z B. Then A y⁻¹x B = rᵢ·(B⁻¹ s⁻¹ B). This is rᵢ multiplied by a conjugate of s⁻¹, which is a composite of AC moves (conjugate s, multiply, conjugate back). Repeating this for every occurrence replaces rᵢ by rᵢ(x, y, y⁻¹x).
2. **Normalize to P.** After free reduction, these are the two relators of P up to cyclic permutation and inversion (§1.4 check 3). Cyclic permutation is conjugation and inversion is an AC move, so Q₃ ~AC ⟨x,y,z | p₁, p₂, s⟩, where (p₁, p₂) = P.
3. **Reduce s to z.** P presents the trivial group, so ⟨⟨p₁,p₂⟩⟩ = F(x,y). In particular y⁻¹x is a product of conjugates of p₁^{±1}, p₂^{±1}. Conjugate s to z·x⁻¹y. Right-multiplying it by those factors (each one an AC composite) turns it into z.
4. **Destabilize.** z occurs in no other relator, so destabilization gives P.

Every step is reversible, which gives the converse. ∎

The same argument shows, more generally, that for balanced presentations of the trivial group, any Tietze elimination of a generator through a relator z⁻¹u (u free of z), and any automorphism of the free group, can be realized by AC moves plus one spare generator. This agrees with Lackenby 2606.06122 Thm 6.4 and Haugg's SAIR construction (self-reported). Combined with the ordinary equivalence P ~AC AK(3) (§1.5), AK(3) is stably trivial iff Q₃ is.

### 1.4 MMS02 Theorem 1.4 is false as printed (computed)

Script: `experiments/round24_literature_mms_check.py`. Output: `results/round24_literature_mms_check.json`. Run time 11 s.

Data typed from the PDFs:
- W (corrected, Shehper v2 p. 44) and W′ (MMS02 p. 10) are both of the form xᵢ = xⱼ^{e} x_{i−1} xⱼ^{−e} (x₀ = x₁₄). The overarc/exponent pairs (j,e) for i = 1..14 are:
  (10,+), (10,−), (1,−), (6,−), (12,+), (7,−), (4,−), (1,+), (11,−), (14,+), (2,−), (1,−), (**4**,+), (1,+).
- W′ is identical except relator 13 has (**5**,+).
- I checked both transcriptions against page images of the two PDFs.

Results, all computed exactly:

1. **Check 1 (Wirtinger test).** For the corrected W, each of the 14 deletions W∖rᵢ admits exactly the 6 constant homomorphisms to S₃. This is consistent with W∖rᵢ ≅ ℤ for all i, as it must be for an unknot diagram. For the printed W′, W′∖r₇ admits **6 non-constant homomorphisms to S₃**. In a presentation of ℤ in which all generators are conjugate, every homomorphism sends all generators to one element. So W′∖r₇ ≇ ℤ, and W′ is not a Wirtinger presentation of any unknot diagram. This agrees with Shehper v2 ("removing r₇ gives the braid group B₃", which maps onto S₃).
2. **Check 2 (the theorem's group).** Homomorphisms of G = ⟨x,y,z | r₁, r₂⟩ into S₄, A₅, S₅ and PSL(2,7) were enumerated exhaustively by multiplication tables:
   - S₄: 24 homomorphisms, all constant;
   - A₅: 180 homomorphisms, of which **120 are onto A₅**;
   - S₅: 240 homomorphisms, none onto;
   - PSL(2,7): 840 homomorphisms, none onto.

   For one onto map, x ↦ (2 3 4), y ↦ (1 2 3), z ↦ (0 2 1) on {0,…,4} with composition (fg)(i) = f(g(i)), a shortest word with exponent sum +1 and image 1 is **w = xyxy⁻²**, found by BFS over words of length ≤ 11. Hence ⟨x,y,z | r₁, r₂, xyxy⁻²⟩ maps onto A₅ and is not the trivial group, while Theorem 1.4 asserts that it presents the trivial group. The same holds for the cyclically permuted relators printed on p. 10.
3. **Check 3 (the member w = x⁻¹yz).** Substituting z = y⁻¹x into r₁ and r₂ and freely reducing gives XYxYXyxYYxyXy (length 13) and YxYXyyXYxyxY (length 12). Each equals a relator of P up to cyclic permutation and inversion. So P is exactly the w = x⁻¹yz member, as Shehper v2 Appendix F states.

**Proposition 1 (proved from the computations above).** MMS02 Theorem 1.4 is false as stated: there is a word w of exponent sum 1 (w = xyxy⁻²) for which ⟨x,y,z | x = z[y⁻¹,x⁻¹,z], y = x[y⁻¹,x⁻¹,z⁻¹][z⁻¹,x], w⟩ is a nontrivial group.

*Proof.* The images X = (2 3 4), Y = (1 2 3), Z = (0 2 1) satisfy r₁, r₂ and w, and generate a group of order 60 of even permutations, i.e. A₅. A group with a surjection onto A₅ is nontrivial. ∎

Checks of the proof (three independent ones):
- `experiments/round24_literature_mms_check.py` (search, field `verified_r1_r2_w_map_to_1`);
- `experiments/round24_literature_a5_witness_check.py` (standard library only, no shared code, hard-coded cycles; asserts r₁, r₂, w ↦ 1, order 60, all even);
- **Lean 4 kernel proof** `lean/ACResearch/Round24/LiteratureMMS.lean`. It proves `lift_r1`, `lift_r2`, `lift_w`, `X_ne_one`, `expSum_w` and `presented_nontrivial : Nontrivial (PresentedGroup {r1, r2, w})`, and the packaged statement
  `mms02_theorem_1_4_false : ∃ v, expSum v = ofAdd 1 ∧ Nontrivial (PresentedGroup {r1, r2, v})`.
  `#print axioms` reports only `propext, Classical.choice, Quot.sound`. All finite checks are kernel `decide`; there is no `sorry` and no `native_decide`. The Lean proof only needs x ↦ X ≠ 1, not surjectivity.

Remark: G ≇ ℤ alone would not suffice. For example, every member built on a BS(1,2)-type group is trivial. What is needed is a nontrivial perfect quotient H of G. Given one, any word of exponent sum ±1 (say x) can be multiplied by a product of commutators of preimages so that it maps to 1 in H, because H = [H,H]. A₅ is such an H here, and the explicit short w is given for definiteness. This independently confirms Shehper v2's statement that "W′ with the 12th relator eliminated is not a presentation of ℤ". The confirmation assumes MMS02's elimination from W′∖r₁₂ to G is correct, but Proposition 1 is about G itself and needs no such assumption.

### 1.5 Replays of all public P → AK(3) sequences (computed; two implementations)

- Implementation A, `experiments/round24_literature_verify.py`: integer words, stack free reduction, explicit single-relator moves, strict stabilization rules. It has a self-test of 7 cases, including rejections of a bad destabilization, a self-multiplication and a wrong end state.
- Implementation B, `experiments/round24_literature_verify_b.py`: string words, repeated-scan reduction, regex parser, h-moves re-encoded from the paper. It shares only the input data with A.

| Sequence (source) | Moves | Peak total length | End state | A | B |
|---|---|---|---|---|---|
| Shehper et al. v2 App. F (identical list in v1 §3.5, "Proof of Theorem 1"), h-moves | 53 | 25 | exactly (x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹) | pass | pass |
| Lisitsa S1 (`AK3-stable.proof-1-S1.txt`) | 252 | 29 | exactly AK(3) | pass | pass |
| Lisitsa S2 (`AK3-stable.proof-1-S2.txt`) | 160 | 29 | exactly AK(3) | pass | pass |
| Lisitsa S5 (`AK3-stable.proof-2-S5.txt`) | 109 transitions (110 states; the paper's "110") | 25 | exactly AK(3) | pass | pass |
| `certificates/round24_literature_P_to_AK3_ordinary.json` (Shehper path in explicit JSON) | 53 | 25 | exactly AK(3) | pass | — |

Every intermediate state recorded in Lisitsa's files is compared with the replayed state. Source irregularities found:
- S1 and S2 each contain one conjugation pattern with a lowercase placeholder "x" instead of "X" (S1 line 26, S2 line 17). These are accepted as a placeholder.
- S1 contains one state line annotated "??". Its first token is used, and it matches the replay.
- **S2 move 81** is recorded as `CONJ ABAbAXaBabA`, whose two halves are not mutually inverse. Exactly one of the two candidate conjugators (aBAbA, from the right half) reproduces the recorded next state, and both implementations resolve it identically.

S3 and S4 are not separate files (S3 is defined from S2 in the paper; S4 uses an automorphism move, which is not an AC move), so they were not replayed. The trace SHA-256 of A's Shehper replay is 37d8893e12241ec8577d94937ecb69479eadda76d0daeaa9054850d34c63c280.

Conclusion (computed): **P ~AC AK(3) (ordinary, rank 2) is certified twice.** This concerns ordinary AC equivalence only. It moves the stable question from AK(3) to P (and Q₃); it does not answer it.

### 1.6 Other "earlier claims"

- **Gersten (unpublished, reported in MMS02 p. 4):** AK(2) is stably AC-trivial. Superseded by ordinary AC-triviality of AK(2) (external: MMS02 Prop. 1.1, citing [23]; Miasnikov's genetic algorithm, arXiv:math/0304306; also SAIR ac-04359/08327/09594 solved).
- **MMS02 Prop. 1.2:** a *stable equivalence* between AK(3) and a longer presentation. MMS02 call it "the first example of two stably AC-equivalent sets in a free group, that are not known to be AC-equivalent". It is not a trivialization.
- **MMS02 Theorem 1.4 remark** ("these are not counterexamples to the weak Andrews–Curtis conjecture"): this is the "earlier claim" behind Shehper v1. It rests on the misprinted Wirtinger presentation (§1.4). It is valid for correct Wirtinger presentations (Shehper v2 Prop. 12). Shehper v2 §9.3 further proves that the correctly derived presentations are even *ordinarily* AC-trivial (external).
- I found no claim of stable triviality of AK(3) by Myasnikov or anyone else before 2024. MMS02 explicitly say they "were not able to crack this example".

### 1.7 Public data searched for a stable certificate (computed / external)

- **Zenodo 10.5281/zenodo.14567743** (Lisitsa): the files contain only ordinary P → AK(3) sequences. "stable" in the file names refers to the intended conclusion. A copy (CC-BY-4.0, with README) is in `certificates/round24_literature_lisitsa_zenodo14567743.tar.gz`; the md5 checksums match the Zenodo record.
- **SAIR discovery snapshots** (`https://api.sair.foundation/api/acc/discoveries/snapshot?problem=ac|stable_ac`, generated 2026-12-12T21:40Z; gzipped copies in `results/`).
  - Pool members equal to AK(3) up to relator order, inversion, cyclic permutation and the 8 signed letter permutations: ac-00399, ac-06279, ac-06945.
  - AK(4): ac-00472. AK(2): ac-04359, ac-08327, ac-09594.
  - P (length 25) is not in the pool.
  - Status: all AK(3) and AK(4) instances are **unsolved, kTeams 0, in both the AC and the stable track**. The AK(2) instances are solved.
  - Global: 7,443 solved / 2,672 unsolved in each track, and the solved sets coincide exactly. Among problems solved in both tracks, the best stable path is strictly shorter than the best AC path in 1,974 cases, and equals AC best + 2 in 4,615 cases.
  - So no team found a stable trivialization of any problem not also solved ordinarily. This is evidence about search behaviour only.
- **SAIR proof track** (`https://api.sair.foundation/api/acc/proof/submissions`, all pages, retrieved 2026-12-12; reduced copy without contact data in `results/round24_literature_sair_proof_submissions.json.gz`).
  - 62 submissions (2026-09-12 to 2026-12-01): ac/proof 43, ac/disproof 4, stable_ac/proof 15. **All are labelled "partial".** None claims a disproof; the four "disproof"-direction entries say explicitly that no disproof is claimed. None gives a stable trivialization of AK(3).
  - Relevant self-reported items (external, not verified here):
    - ACC-P000012 (Keur & Claude, 2026-09-30): P1 ~AC C6 (1,066 moves, peak 41); capped enumerations of P1, P2 to total length 32 meet neither AK(3), the trivial presentation, nor each other.
    - Keur & Claude (2026-11-15): the 2,672 unsolved problems fall into 1,092 certified AC-groups; the largest contains AK(3); P1 and P2 are in groups of 13 and 41.
    - Haugg (2026-11-29, several submissions):
      - conjugation-count lower bounds: any ordinary or stable trivialization of AK(n) with k relator conjugations has 2ᵏ ≥ 2n−1 (so ≥ 3 for AK(3));
      - all 214 Carreras "mirror pairs" are stably AC-equivalent with one spare generator;
      - every ⟨a,t | S, t⁻¹ata⁻²⟩ with t-exponent ±1 is stably trivial in O(L³) moves;
      - every free-group automorphism of a balanced trivial-group presentation is realizable with one spare generator.
    - Iitsuka (2026-11-26): MS(n, y^{-m}xy^{m}x⁻¹) ~AC AK(n) for m ≡ −(2n+1) mod n(n+1).
    - TABTI (2026-12-01): conjugation cost of AK(m) grows like log₂ m.
- **GitHub:**
  - SAIRcompetition/Andrews-Curtis (official; HEAD a0fd6e6, 2026-09-11; no solutions released).
  - Amey-Thakur/SAIR-ANDREWS-CURTIS-CHALLENGE (participant repository; HEAD f657414, 2026-11-11).
  - lunarjg/SAIR-ACC (c58da3b, 2026-12-01): self-reports 159 unsolved pool problems AC-equivalent to AK(3)–AK(10).
  - QuiqueB/Andrews-Curtis-Toolkit (c5ca94b, 2026-12-01): self-reports 26 pool problems in AK(3)'s class.
  - None contains a stable trivialization of AK(3). Clones were inspected in scratch space only.
- **Not found anywhere:** any stable path for AK(3), P, Q₃, MMS02's Prop. 1.2 partner, or the length-14 MMS02 reduction ⟨x,y | xyx⁻²y⁻¹xy⁻¹, x⁻¹y⁻¹xy²xy⁻¹⟩.
- **Official results:** no SAIR announcement of challenge results was found (web search 2026-12-12). Tao's launch post (2026-09-11) has no update notes. The official repository has had no commits since launch (a0fd6e6).

---

## 2. Task B — public frontier survey (to 2026-12-12)

Notation follows the parallel lineage:
- P1 = MS(2,x⁻²y⁻¹x²y) = C6, the classical Johnson/Solitar candidate ⟨x,y | x⁻¹y²x = y³, y⁻¹x²y = x³⟩;
- P2 = MS(2,x⁻²y⁻¹x²y⁻¹);
- C3 = the class of T(2;4,7) = (x⁴y⁷, x²yx⁻¹y);
- C4 = the class of (x⁴yx⁻¹y, xy³xy⁻²);
- MS(n,w) = ⟨x,y | x⁻¹yⁿx = yⁿ⁺¹, x = w⟩.

| # | Item | Exact relevant result | Hypotheses / scope | Effect on AK(3), C3, C4, P1, P2, MS, AK(n) |
|---|---|---|---|---|
| 1 | Shehper et al., *What makes math problems hard for RL*, arXiv:2408.15332 v1 (2024-08-27), v2 (2025-02-11) | v2: AK(3) stable claim withdrawn (§1). MS(1,w) AC-trivial (§3.4). AK(n) ~AC MS(n,w_k) ~AC P(n,k) for all k (Thms 4, 6, 7). Greedy search solves all MS(n,w), n ≤ 7, \|w\| ≤ 7, of length < 14. Of the six length-14 unsolved: "We verified that four … MS(2, x⁻²y⁻¹x²y^{±1}) and MS(3, y^{±1}x²y^{±1}) … are AC-equivalent to AK(3)" (**no ledger published**); MS(2, yx²y^{±1}x⁻²) unresolved within relator length < 20 | ordinary AC, rank 2 | AK(3): stable status reverted to open. P1, P2 ~ AK(3): **claimed without certificate, never reproduced** (see items 2, 3 and §1.7) |
| 2 | Carreras, arXiv:2607.23611 (2026-07-26), certificates at github.com/joe-carr-data/ac-certificates, doi:10.5281/zenodo.21499081 | Thm 1: P1 ~AC MS(2,yx²y⁻¹x⁻²). Thm 2: MS(2,yx²yx⁻²) ~AC P2. Thms 3–4: MS(3,yx²y), MS(3,y⁻¹x²y⁻¹) ~AC AK(3). GS-bottleneck: d(MS(3,yx²y),AK(3)) = 19; any GS path joining P1 or P2 to AK(3) or to each other reaches length ≥ 27 (engine-relative). 214 σ-merge candidates | ordinary AC; bottleneck results are relative to his substitution-move graph | Length-14 benchmark is three certified blocks {AK(3), MS(3)×2}, {P1, MS(2,yx²y⁻¹x⁻²)}, {P2, MS(2,yx²yx⁻²)}. "The full collapse to AK(3) now depends on exactly the two remaining uncertified MS(2) claims of Shehper et al." Not replayed here |
| 3 | Fagan et al., *The Two-Hump Problem*, arXiv:2606.21611 (ICML 2026), code/data github.com/Math-AI-Caltech/ACSolverX | New solver; datasets AC-19 (125,192), AC-1M; classification table of 550 unsolved MS presentations into 261 classes (no paths published) | ordinary AC | In their classification table (rows w, columns n = 1..7; labels read as length+index), the n = 2 column gives **P1 = MS(2,x⁻²y⁻¹x²y) and MS(2,yx²y⁻¹x⁻²) label 142**, and **P2 = MS(2,x⁻²y⁻¹x²y⁻¹) and MS(2,yx²yx⁻²) label 141**. The MS(3) members of AK(3)'s class carry label 131 (row lookup in the extracted text of arXiv:2606.21611, lines 1096–1105; external, checked here). So the same group lists P1 and P2 as two length-14 classes **distinct** from AK(3)'s, agreeing exactly with Carreras' certified blocks |
| 4 | Lackenby, arXiv:2606.06122 (2026-06-04) | Thm 1.2: thickenable (2-complex embeds in a 3-manifold) balanced presentation of the trivial group of length ℓ ⇒ SAC(P) ≤ 2^{2^{cℓ²}}, c = 2·10⁶. Thm 1.3 (Guo 2016, completed): thickenable ⇒ ordinary AC-trivial. Thm 6.4: Q*-related to standard ⇒ AC-related (automorphisms are unnecessary for trivial-group presentations). Thm 1.1 (Bridson/Lishak): AC-trivial presentations needing tower-many stable moves | Thm 1.2 uses Perelman; Thm 1.3 uses Waldhausen's theorem on Heegaard splittings of S³ (via Guo) | **A counterexample, ordinary or stable, must be non-thickenable.** Consistent with the lineage's finding that all 6,741 complex classes of length ≤ 20 in AK(3)'s cap-29 set are non-thickenable. Lists AK(k), k ≥ 3, as potential stable counterexamples |
| 5 | Fagan–McCammond, *Fake surfaces for some potential AC counterexamples*, arXiv:2611.31420 (2026-11-23) | Builds a (2n+1)-vertex closed fake surface 3-deformation-equivalent to AK_n (cyclically symmetric 1-skeleton). "Our 7-vertex fake surface for AK3 is the simplest fake surface whose Andrews–Curtis status is unknown." "The conjecture is wide open, likely to be false" (their opinion) | topological (stable) AC | AK(3) stable status: open, minimal fake-surface form. AK(n): fake surfaces of complexity 2n+1 |
| 6 | Fagan–Qiu–Wang, arXiv:2412.12293 (v1 2024-12-16, rev. 2026-01-08) | Every contractible fake surface of complexity < 6 3-deforms to a point (induction scheme towards the stable conjecture); stable AC ⇔ every contractible fake surface 3-deforms to a point | stable | The AK₃ surface (complexity 7) lies beyond; the companion FQW data (GitHub lucasfagan/Fake-Surfaces, extending to complexity 6 per item 5's citation) not checked here |
| 7 | Fernández, *Morse theory for group presentations*, Trans. AMS 377 (2024) 2495–2523, arXiv:1912.00115 | Q**-trivializations via discrete Morse theory: AK₂; MS₃(y⁻¹xyx⁻¹) **stably trivial**; Barmak's B₁ ~Q** B₂; Gordon's G_q stably trivial for all q; AK_n, n > 2: open | stable (Q**) | Removes MS(3,w*) and Gordon's G_q from the stable list; **Barmak's pair is not a counterexample to the generalized AC conjecture** |
| 8 | Gilman–Myasnikov, *Andrews–Curtis groups*, J. Groups Complex. Cryptol. 16(1) (2024) 7:1–7:7 (published 2025-07-02), arXiv:2506.23031 | Thm 2.1: for G torsion-free non-elementary hyperbolic (e.g. F_k), the full AC group FAC_k(G) acts faithfully on every nontrivial orbit of G^k, so λ: FAC_k(G) → AC_k(G) is an isomorphism. Problems: finite presentability, property (T), quasi-geodesic normal forms | any k ≥ 2 | No orbit information (§3.5); no effect on any candidate |
| 9 | Roman'kov, *On the Andrews–Curtis groups: non-finite presentability*, arXiv:2305.11838 (2023) | AC(F₂) ≅ A_{2,2} is not finitely presented (answers Kourovka 18.89 for r = 2) | — | Structural; no effect on candidates |
| 10 | Barmak, *A counterexample to a strong version of the AC conjecture*, mate.dm.uba.ar/~jbarmak/andrewscurtisa.pdf | ⟨x,y \| [x,y], 1⟩ and ⟨x,y \| [x,[x,y⁻¹]]²y[y⁻¹,x]y⁻¹, [x,[[y⁻¹,x],x]]⟩ have simple-homotopy-equivalent complexes but are not Q*-equivalent (winding invariant + Evans matrix ∉ GE₂(ℤ[X^±,Y^±])) | π₁ = ℤ², Q* only | Q**-equivalent by item 7. Mechanism cannot reach trivial-group presentations (Prop. 2, §3) |
| 11 | Borovik–Lubotzky–Myasnikov, *The finitary AC conjecture*, Progr. Math. 248 (2005) 15–30, arXiv:1103.1295 | Thm 1.1: G finite, k ≥ max{d_G(G), 2}: U, V ∈ N_k(G) are AC-equivalent iff their images in G^{ab} are. Cor. 1.3: for every k ≥ 2 and every epimorphism F_k → G onto a finite group, the image of Δ_k(F_k) in Δ_k(G) is connected. Explicitly shows (u^φ, v_n^φ) ~ (x^φ, y^φ) for AK(n) in every finite quotient. Cites Myasnikov 1984: G cannot be solvable | **covers k = 2** | No finite quotient obstructs AK(3), C3, C4, P1, P2, any MS or AK(n), in any rank |
| 12 | Borovik–Khukhro–Myasnikov, *The AC conjecture and black box groups*, IJAC 13(4) (2003) 415–436, arXiv:math/0110246 | AC graphs of finite groups; the program, later closed by item 11, of separating candidates by finite AC graphs | — | Superseded by 11 |
| 13 | Bridson, arXiv:1504.04187; Lishak, J. Topol. Anal. 9(2) (2017) 363–378, arXiv:1504.00418 | AC-trivial balanced presentations whose trivializations need tower-of-exponentials many moves (Bridson: rank ≥ 4, also stably; Lishak: rank 2, superexponential) | — | Bounded searches cannot distinguish "hard" from "counterexample" |
| 14 | Panteleev–Ushakov, *Conjugacy search problem and the AC conjecture*, GCC 11(1) (2019) 43–60, arXiv:1609.00325 | Generalized (ACM) moves; Aut(F₂) is AC-realized on AK(n); AK(3) not trivialized with relator lengths up to 20 | ordinary | Search negative; justifies Lisitsa's S4 automorphism step |
| 15 | Miasnikov–Myasnikov 2003 (arXiv:math/0304305) and Havas–Ramsay, IJAC 13(1) (2003) | Rank 2: total length ≤ 12 AC-trivial; length 13: trivial or ~AC AK(3) (as reported by MMS02, Carreras, ProofAtlas) | ordinary, rank 2 | AK(3) is the unique length-13 frontier class |
| 16 | Ivanov, *On conjectures of Andrews and Curtis*, PAMS 146 (2018) 2283–2298, arXiv:1606.08196 | AC ⇔ its cyclic version; a "cancellative cyclic" variant is false without stabilizations but equivalent with them | variants | Not a counterexample to AC (ProofAtlas agrees) |
| 17 | Hog-Angeloni–Metzler, Ch. XII of *Two-dimensional homotopy and combinatorial group theory*, LMS LN 197 (1993); *Further results …*, LMS LN 446 (2018) 27–35 | Thms 2.3/2.4 (as cited by Barmak): solvable test groups cannot distinguish Q**-classes; generalized AC conjecture (simple homotopy equivalent ⇒ Q**-equivalent) open; thickenable ⇒ stably trivial via Poincaré conjecture (as cited by Lackenby, p. 27) | — | No-go for solvable invariants of stable classes. Book chapters not re-read here; statements as cited by Barmak and Lackenby |
| 18 | Bobtcheva–Quinn, *The reduction of quantum invariants of 4-thickenings*, Fund. Math. 188 (2005) 21–43, doi:10.4064/fm188-0-2 (also arXiv:math/0012212) | Abstract: the reduced invariant of 2-complexes "depends only on homology" when χ ≥ 1; for χ < 1 the so(3) invariant at a 5th root of unity can distinguish complexes with equal homology | 2-complex invariants from modular categories | **Useless for contractible complexes (χ = 1)**, i.e. for every balanced trivial-group presentation. Quinn's LNM 1167 (1985) not re-read here |
| 19 | Lisitsa, *New AC trivializations for Miller–Schupp presentations*, Examples and Counterexamples (Dec. 2024) | new MS trivializations | ordinary | shrinks MS list (not re-checked) |
| 20 | Fairbank–Vernitski, J. Automated Reasoning 70:11 (2026) | ML classifier on AC-related examples; treats AC as open | — | none |
| 21 | SAIR ACC challenge: Tao, blog post 2026-09-11 (terrytao.wordpress.com/2026/09/11/sair-competition-andrew-curtis-challenge/); github.com/SAIRcompetition/Andrews-Curtis; closed 2026-11-30 | 10,115-presentation pool, AC and stable tracks (≤ 8 generators); proof track for ideas/partial results | — | §1.7: AK(3), AK(4) unsolved in both tracks; 2,672 unsolved; no complete proof-track claims |
| 22 | ProofAtlas, proofatlas.ai/collaboration/andrews-curtis-conjecture/ (checked by them 2026-08-09) | "the classical, unstabilized Andrews–Curtis conjecture remains open: no proof or accepted counterexample is known"; AK(3) stable status unresolved; lists Formal Conjectures PR 4625 (open, unreviewed) | survey | consistent with this note |
| 23 | Any 2026 counterexample claims | None found (web searches 2026-12-12; arXiv listing searches rate-limited, see §6) | — | — |

---

## 3. Task C — mechanisms of Barmak and Gilman–Myasnikov, and transfer to the trivial group

### 3.1 Barmak's mechanism (external, checked against the PDF)

For a presentation P = ⟨x,y | r₁, …, r_m⟩ with all rᵢ ∈ [F₂,F₂] ("cocommutative"), the relators have images P_{rᵢ} in the relation module N/N′ of ⟨x,y | [x,y]⟩. This module is free of rank 1 over R = ℤ[X^±,Y^±] = ℤ[ℤ²] (the torus is aspherical). Barmak's "winding invariant" is the explicit form of this map: winding numbers of the lifted loop around lattice-square centres.

Q-transformations change Λ(P) = (P_{r₁}, …, P_{r_m}) by GE_m(R). This is Lemma 3 / Remark 4 of the paper: multiplication adds, inversion negates, conjugation by u multiplies by the unit X^{k}Y^{l}. Evans' matrix M ∈ GL₂(R) ∖ GE₂(R) has first column Λ(Q) for his Q, while Λ(⟨x,y | [x,y], 1⟩) = (1,0). Hence the two presentations are not Q-equivalent. They are not Q*-equivalent either, because automorphisms map [x,y] to a conjugate of [x,y]^{±1} (Magnus).

The obstruction is an element of GL₂(R)/GE₂(R) with R = ℤ[π₁]. It disappears after stabilization: Whitehead group Wh(ℤ²) = 0, and K₁-stability gives that the stabilized matrix lies in GE. Fernández (item 7) indeed exhibits a Q**-equivalence between Barmak's two presentations.

### 3.2 Proposition 2 (proved): relation-module invariants cannot see trivial-group factors

Setting. Let Q = ⟨X | R_Q⟩ be any finite presentation of any group G, and let P = ⟨Y | R_P⟩ be a balanced presentation of the trivial group on n letters disjoint from X. Let P_std = ⟨Y | y₁, …, y_n⟩. Write Q∗P = ⟨X ∪ Y | R_Q ∪ R_P⟩ (the free-product presentation; its complex is the wedge K_Q ∨ K_P).

**Proposition 2.**
- (a) N := ⟨⟨R_Q ∪ R_P⟩⟩ = ⟨⟨R_Q ∪ Y⟩⟩ in F(X ∪ Y), so Q∗P and Q∗P_std have the same relation module M = N/N′, a ℤ[G]-module.
- (b) Let Λ(·) be the column of images in M of the relators (in order). Then Λ(Q∗P) = diag(I, A_P)·Λ(Q∗P_std), where A_P ∈ GL_n(ℤ) is the exponent-sum matrix of P. Hence the two columns lie in the same GE_{m+n}(ℤ[G])-orbit. In fact they are related by a product of elementary and diagonal matrices with **integer** entries.
- (c) Consequently, no invariant of presentations that factors through the GE(ℤ[G])-orbit of Λ (Barmak's winding invariant, the relation-module vectors of MMS02 §5, and any Fox-calculus/Alexander-type construction that only sees N/N′) can distinguish Q∗P from Q∗P_std, nor P from P_std (the case X = ∅, G = 1).

*Proof.*
- (a) Since F(Y)/⟨⟨R_P⟩⟩ = 1, each yⱼ is a product of conjugates of elements of R_P^{±1} in F(Y). So ⟨⟨R_P⟩⟩_{F(X∪Y)} ⊇ Y, and conversely R_P ⊂ F(Y) ⊆ ⟨⟨Y⟩⟩.
- (b) All letters yⱼ lie in N. For s = y_{j₁}^{ε₁}⋯y_{j_t}^{ε_t} ∈ F(Y), the image of s in the abelian group M is therefore Σ_i ε_i·[y_{j_i}] = Σ_j a_{sj}·[yⱼ], where a_{sj} is the exponent sum of yⱼ in s. No conjugation action occurs, because each factor is itself in N. So the Y-block of Λ(Q∗P) is A_P·([y₁], …, [y_n])ᵀ, which is A_P times the Y-block of Λ(Q∗P_std). The X-blocks (the relators R_Q) are identical.
- A_P is invertible over ℤ because the abelianization of the trivial group is 0, so coker A_P = 0 and det A_P = ±1. ℤ is Euclidean, so GL_n(ℤ) = GE_n(ℤ) ⊆ GE_n(ℤ[G]).
- (c) This is immediate from (b): an invariant constant on GE-orbits takes equal values. ∎

Remarks.
- (i) Q-transformations act on Λ through GE, so (b) defeats every invariant of Q-classes that is computed from the GE-orbit of Λ. Invariants of Q*- or Q**-classes are coarser still.
- (ii) The proposition is the algebraic shadow of the fact that K_Q ∨ K_P and K_Q are simple-homotopy equivalent: K_P is contractible and Wh(1) = 0. Any separating invariant must be an invariant of 3-deformation type that is **not** an invariant of simple homotopy type. No such invariant is known. Barmak's paper and Hog-Angeloni–Metzler record the generalized AC conjecture as open; Fernández's computation removes Barmak's candidate pair.
- (iii) The free-product route itself is sound as a *reduction* (Lemma 3 below). It fails only for lack of invariants.

**Lemma 3 (proved).** If P is stably AC-trivial, then Q∗P is stably AC-equivalent (Q**) to Q, for every presentation Q.

*Proof.* Apply the stable trivialization of P inside F(X ∪ Y ∪ new letters):
- AC moves on R_P-relators, with conjugators from the free group on the current Y-letters, are AC moves of the large presentation;
- stabilizations add fresh letters;
- destabilizations are allowed because the removed letter occurs only in its own relator: the R_Q relators contain no Y-letters.

At the end the Y-part is the standard presentation, and each yⱼ can be destabilized. ∎

Hence a disproof of the stable conjecture through AK(3) could be obtained by finding *some* Q with Q∗AK(3) ≁_{Q**} Q. By Remark (ii), this requires a 3-deformation invariant beyond simple homotopy type. The same applies to every complex-level invariant of the parallel lineage's N1 kind.

### 3.3 Other invariants of 3-deformations and why they do not reach AK(3) (external + proved)

| Invariant family | Reason it cannot separate a contractible complex from a point | Status |
|---|---|---|
| Finite test groups (BLM) | BLM Thm 1.1 / Cor. 1.3, every rank k ≥ 2 | external |
| Solvable test groups | Myasnikov 1984 (ordinary, as cited by BLM); Hog-Angeloni–Metzler Thms 2.3/2.4 (Q**) | external |
| Relation-module / winding / Fox-matrix modulo GE | Prop. 2 | proved here |
| Reduced quantum invariants (modular categories) | Bobtcheva–Quinn: depend only on homology when χ ≥ 1 | external |
| Wedge with a test complex K_Q, then any of the above | Prop. 2 (module invariants). Multiplicativity under wedge of state-sum invariants (not checked here for the Bobtcheva–Quinn invariants; conjectured) | partly proved, partly conjectured |
| Any homotopy or simple-homotopy invariant | K_P ≃ point; Wh(1) = 0 | classical |

### 3.4 What remains alive at the complex level

Only invariants of 3-deformation type that are not simple-homotopy invariants. Their existence is equivalent to the failure of the generalized AC conjecture for some group, and none is known. Rounds of this project should not invest in complex-level stable invariants without a new idea for such an invariant (conjectured judgement).

### 3.5 Gilman–Myasnikov: mechanism and transfer (external + proved)

Mechanism. FAC_k(G) is the group generated by AC transformations acting on all of G^k. Theorem 2.1: for G torsion-free non-elementary hyperbolic, FAC_k(G) acts faithfully on every nontrivial orbit. The proof uses equations over G ∗ ⟨X⟩ and big powers (Theorem 3.3: an equation with a solution of "big power" type has a generic solution).

Transfer. The theorem concerns **which group acts**, not **how many orbits** there are. For the AC conjecture one needs to know whether the AC orbit of (r₁, r₂) for AK(3) equals the orbit of (x,y).

Orbits of a faithful action are distinguished by the conjugacy classes of their point stabilizers, but in general only as a necessary condition. Two points in one orbit have conjugate stabilizers, so non-conjugate stabilizers would separate orbits. Stab((x,y)) and Stab(AK(3)) in FAC₂(F₂) are infinitely generated objects with no known computable description. Roman'kov shows AC(F₂) is not even finitely presented. I see no computable invariant here (conjectured judgement).

Faithfulness on nontrivial orbits also implies that any relation among AC moves visible on one tuple holds on all tuples. This is a rigidity statement that cannot by itself separate orbits. No transfer to a disproof (assessment).

---

## 4. Deliverables

### 4.1 D1 — verified status table of candidate counterexamples (as of 2026-12-12)

"Ordinary" = fixed-rank AC; "stable" = with stabilizations (Q**). "Open" means no public trivialization and no proof of non-triviality.

| Candidate | Ordinary AC status | Stable status | Strongest relevant public facts (labels) |
|---|---|---|---|
| AK(2) | **trivial** | trivial | MMS02 Prop. 1.1; Miasnikov 1999/2003; SAIR solved (external) |
| **AK(3)** = (x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹) | **open** | **open — not publicly established (§1)** | ~AC P (length 25; computed here, two implementations); ~AC P₃ (length 14, lineage K); ~AC MS(3,y⁻¹x²y⁻¹), MS(3,yx²y) (Carreras, external); MMS02 Prop. 1.2 stable equivalence to a longer presentation (external); SAIR unsolved, 0 teams, both tracks (computed); non-thickenable states only (lineage M); lower bounds on conjugation counts (lineage; Haugg self-reported) |
| AK(n), n ≥ 4 | open | open | AK(n) ~AC MS(n,w_k), P(n,k) (Shehper v2, external); MS(n,y^{-m}xy^{m}x⁻¹) ~ AK(n) for m ≡ −(2n+1) mod n(n+1) (Iitsuka, self-reported); AK(4) SAIR unsolved (computed) |
| P1 = MS(2,x⁻²y⁻¹x²y) = C6 = Johnson/Solitar ⟨x,y \| x⁻¹y²x = y³, y⁻¹x²y = x³⟩ | open | open | ~AC C6 (ACC-P000012 ledger; re-verified by the lineage's I); ~AC MS(2,yx²y⁻¹x⁻²) (Carreras Thm 1); "~AC AK(3)" **claimed by Shehper et al. without ledger, never reproduced**; GS-bottleneck ≥ 27 to AK(3) (Carreras); cap-32 enumeration meets neither AK(3) nor trivial (ACC-P000012, independently reproduced by another submission; self-reported); Aut(F₂) AC-realized on its class (lineage I) |
| P2 = MS(2,x⁻²y⁻¹x²y⁻¹) | open | open | ~AC MS(2,yx²yx⁻²) (Carreras Thm 2); ~AC AK₂(4) = (x⁴y⁻⁵, xy⁻²xy²x⁻¹y⁻¹) (lineage TH18); Shehper "~ AK(3)" claim unreproduced; separate SAIR group of 41 (self-reported) |
| C3 (class of T(2;4,7)) | open | open | Aut(F₂) realized on class (lineage I); R327 merged (lineage I) |
| C4 = (x⁴yx⁻¹y, xy³xy⁻²) | open | open | Ŝ(C4) ⊇ D₆, and **Ŝ(C4) = D₆ ⇒ AC false (ordinary)** (lineage N); no complex-level invariant can decide it (lineage N1); every complex-level/stable invariant is Aut-invariant (§3) |
| MS(3, y⁻¹xyx⁻¹) (w* family) | trivial per Iitsuka's SAIR submission (c(n) ≤ 2ⁿ+1 conjugations for all n; self-reported, not verified); open at the time of Fernández's paper | **trivial** (Fernández, Example 3.3) | external |
| Gordon G_q = ⟨x,y \| x = [x⁻¹,y⁻¹], y = [y⁻¹,x⁻q]⟩ | open in general (rank-2 instances of length ≤ 14 trivial, as cited by Fernández) | **trivial for all q** (Fernández Thm 3.5) | external |
| Miller–Schupp unsolved (Two-Hump: 550 presentations, 261 classes; SAIR: 2,672 unsolved in 1,092 certified groups) | open | open; except ⟨a,t \| S, t⁻¹ata⁻²⟩ type, which is stably trivial (Haugg, self-reported) and ordinarily trivial by one generalized move (lineage TH09) | external, mostly self-reported |
| Carreras' 214 σ-mirror pairs | 14 pairs ordinarily equivalent (Haugg, self-reported) | **all 214 stably equivalent** (Haugg, self-reported) | consistent with lineage N1 (no complex-level chirality) |
| MMS02 Thm 1.4 family (misprinted W′) | the w = x⁻¹yz member ~ AK(3) (after Tietze); others vary; some members are not even trivial groups (Prop. 1) | open (no longer "stably trivial by construction") | §1.4 |
| Correct unknot-Wirtinger-derived presentations | trivial (Shehper v2 §9.3) | trivial (Shehper v2 Prop. 12) | external |
| Barmak's (B₁, B₂) (π₁ = ℤ², not a trivial-group pair) | not Q*-equivalent (Barmak) | Q**-equivalent (Fernández) | external |
| Lishak/Bridson families | trivial (hard) | trivial (hard) | external |

### 4.2 D2 — no-go theorems for invariant classes

| No-go | Exact hypotheses | Covers | Source / label |
|---|---|---|---|
| Finite quotients | G finite, k ≥ max{d_G(G), 2}: AC classes of N_k(G) = preimages of AC classes of G^{ab}. For images of F_k: connected for every k ≥ 2 | ordinary and stable, **including k = 2** | BLM Thm 1.1, Cor. 1.3 (external). Consistent with the lineage's B/E/H (which reprove the k = 2 consequences for the specific pairs) |
| Solvable quotients | G solvable | ordinary | Myasnikov 1984 (as cited by BLM); lineage E/H/TH05 T2 (proved there) |
| Solvable test groups for Q** | — | stable | Hog-Angeloni–Metzler Thms 2.3/2.4 (as cited by Barmak; not re-read) |
| Lifting through normal subgroups | N ⊴ Q central, abelian, solvable or finite (or directed unions/series): Q obstructs U iff Q/N does; just-obstructing quotients have no such N, trivial centre, ICC | ordinary, rank 2 | lineage TH05 T2, C3; TH08-C (abelian, no derived-subgroup restriction) (proved there, coordinator-checked) |
| Metabelian cokernel filter | some coordinate c of some pair in the class has Q/⟨⟨π(c)⟩⟩ metabelian ⇒ Q does not obstruct | ordinary | lineage TH05 T1/T1⁺ = TH10 A (proved there) |
| Torsion / Burnside / just-infinite homes | B(2,N) any N cannot obstruct any AK(n) or MS presentation; just-non-solvable groups excluded; SL_n(ℤ) (n ≥ 3) obstruct nothing | ordinary | lineage TH10 B, TH05 T4–T6 (proved there; T5/T6 modulo Mennicke etc.) |
| Complex-level "chirality" | any invariant of the presentation complex, its 3-deformation type, its Q**-class or generalized-move class is Aut(F₂)-invariant on these classes | ordinary chirality route | lineage N1 (proved there) |
| Relation-module / winding vectors modulo GE | any presentation Q, any trivial-group P: Λ(Q∗P) ~_{GE} Λ(Q∗P_std) | ordinary, Q*, stable | **Prop. 2 (proved here)** |
| Quantum invariants of 4-thickenings reduced to 2-complexes | χ ≥ 1 ⇒ depends only on homology | stable/topological | Bobtcheva–Quinn 2005 (external) |
| Thickenable presentations | 2-complex embeds in a 3-manifold ⇒ ordinary AC-trivial and SAC ≤ 2^{2^{cℓ²}} | ordinary and stable | Lackenby 2026 Thms 1.2, 1.3; Guo 2016 (external) |
| Simple-homotopy invariants | contractible ⇒ simple-homotopy trivial (Wh(1) = 0) | stable | classical |
| Monotone quantities | no monotone function certifies non-triviality within the AK(3) class | ordinary | lineage K (proved there) |
| Bounded search | AC-trivial presentations need tower-length paths (Bridson rank ≥ 4; Lishak rank 2) | both | external — search failure is never evidence of non-triviality |
| Automorphisms | Q*-equivalent to standard ⇒ AC-equivalent to standard (trivial group) | ordinary | Lackenby Thm 6.4 (external); Haugg's one-spare-generator construction for the stable case (self-reported) |

**Consistency check with BLM (Task D2 question).** BLM Theorem 1.1 assumes k ≥ max{d_G(G), 2}, where d_G(G) is the minimal number of normal generators. Corollary 1.3 is stated "for any k ≥ 2". The introduction shows explicitly that the AK pairs (u^φ, v_n^φ) and (x^φ, y^φ) lie in the same component of Δ₂(G) for every finite G. **So the finitary theorem covers rank 2.**

The lineage's "no finite quotient obstructs" (B/E/H) is therefore a special case of BLM. The lineage's solvable/abelian/central lifting theorems (TH05/TH08) are independent and stronger in the infinite direction: they cover infinite solvable normal subgroups. I found no inconsistency. One caveat on the word "obstruct": BLM use conjugation by arbitrary elements of G and work with tuples that *normally* generate G. This matches the lineage's definition of an obstructing quotient (pairs coming from F, AC moves pushed forward).

### 4.3 D3 — ranked routes to a disproof (credibility, reasons, cheapest first experiment)

Ranking criterion: a route ranks higher when it is (a) not excluded by §4.2, (b) able in principle to give a *proved* invariant at unbounded length, and (c) testable by a cheap experiment whose negative outcome kills the route or a large sub-route.

1. **Basis-sensitive invariants from infinite "just-obstructing" quotients (ordinary AC, rank 2; target AK(3) or C4).**
   - Why alive: BLM, TH05 and TH10 leave exactly the infinite groups with no solvable or finite normal subgroups, trivial centre and ICC. Examples: subdirect products of infinitely many JNA groups with perfect monolith, residually finite hyperbolic or branch groups. BLM explicitly suggest the Grigorchuk group as a testing ground for the "generalised AC conjecture" problem.
   - Cheapest informative first experiment: exact AC distances in finite quotients. For a tower of finite quotients (lineage E's explicit 2-groups, or a congruence tower Q/K_j of a candidate home Q such as a residually finite hyperbolic or branch group), compute the exact distance from the image of AK(3) to the image of (x,y). Use only moves induced from F₂: inversions, multiplications, conjugation by x^{±1}, y^{±1}. Compare with AC-trivial control pairs of the same length.
     - BLM guarantee that every such graph is *connected*; they say nothing about *distance*.
     - Lineage E proved that AK(3) is non-AC-trivial iff its distances along E's explicit 2-group family are unbounded.
   - So the first experiment is cheap and quantitative: distances in 2-group quotients of increasing class, plotted against class. Neither outcome is a proof. Unboundedness cannot be established by finite computation, and a bounded trend proves nothing either. Growth for AK(3) clearly separated from comparison pairs of the same length would be the first real signal, and would say which invariant to look for. Equal growth would argue against investing further in that tower.
2. **C4 chirality (ordinary).** Lineage N: if the stabilizer Ŝ(C4) ⊆ GL₂(ℤ) of C4's class is exactly D₆, AC is false.
   - Why alive: it needs only *one* AC class to be shown non-Aut-invariant, and N1 shows no complex-level invariant can do it, so the invariant must be basis-sensitive (route 1 type).
   - Cheapest decisive experiment: search C4's class for a Baumslag–Solitar-type relator or a T(2,n)-type relator with eigenlines outside the three D₆ pairs (lineage R64). Finding one makes Ŝ(C4) infinite and **kills** the route (C4 is then not a counterexample by this mechanism). This is a bounded search with a definite positive outcome and is decisive in the negative direction. Also test Haugg's mirror-pair technique (one spare generator) on C4 and its seven Nielsen images. This decides *stable* equivalence, which N1 predicts. It is a consistency check, not a disproof.
3. **Stable disproof via 3-deformation invariants finer than simple homotopy type.** Alive only in principle (§3.4). No candidate invariant exists. Cheapest first step: none computational. Read Quinn's TQFT-for-2-complexes framework and check whether any non-semisimple (e.g. Hennings/Kuperberg-type, Beliakova–De Renzi refined) invariant of 2-handlebodies descends to 3-deformations with χ = 1 while not being a homotopy invariant. Bobtcheva–Quinn already kill the modular-category reductions at χ ≥ 1. Low credibility.
4. **Distance-growth certificates in ordinary AC (finite but unbounded families).** E.g. show that AK(n) needs at least f(n) conjugations with f unbounded (Haugg/TABTI self-reported, ~log n). This never disproves AC by itself: unbounded cost in n is compatible with each AK(n) being trivial (Bridson/Lishak). Credibility for a disproof: none. Useful only as calibration.
5. **Search-based "disproof".** Excluded by the rules (finite search failures are not disproofs); Bridson/Lishak show why.

---

## 5. Computations and reproduction

All commands are run from the repository root. Python 3 with the standard library is enough, except the MMS check, which uses numpy. Inputs that are public downloads are named by URL and hash. Untrusted inputs should be extracted into their own directory and read with `python3 -I`.

```bash
# 0. inputs (Lisitsa's Zenodo files are archived in the repository)
mkdir -p /tmp/lisitsa && tar -xzf certificates/round24_literature_lisitsa_zenodo14567743.tar.gz -C /tmp/lisitsa
#    sha256: S1 5f4c4429…3eb0, S2 93d3d964…a6b5, S5 91f2cbe9…93ab (full hashes in results/round24_literature_replay.json)

# 1. implementation A: self-test, Shehper's 53 h-moves, Lisitsa S1/S2/S5, and the JSON certificate
python3 -I experiments/round24_literature_verify.py --selftest --shehper \
  --lisitsa /tmp/lisitsa/AK3-stable.proof-1-S1.txt /tmp/lisitsa/AK3-stable.proof-1-S2.txt /tmp/lisitsa/AK3-stable.proof-2-S5.txt \
  --expect-end 'aaaBBBB,abaBAB' --json certificates/round24_literature_P_to_AK3_ordinary.json --output /tmp/replay_A.json
# 2. implementation B (independent)
python3 -I experiments/round24_literature_verify_b.py /tmp/lisitsa > /tmp/replay_B.json
#    combined record: results/round24_literature_replay.json (both agree on all four sequences)

# 3. regenerate the ordinary certificate P -> AK(3) (53 explicit moves)
python3 -I experiments/round24_literature_make_cert.py certificates/round24_literature_P_to_AK3_ordinary.json

# 4. MMS02 Theorem 1.4 checks (11 s): Wirtinger deletions in S3, quotients of G onto S4/A5/S5/PSL(2,7),
#    killing word w, and the w = x^-1 y z member
python3 -I experiments/round24_literature_mms_check.py --json results/round24_literature_mms_check.json
#    independent check of Proposition 1 (standard library only) and the Lean kernel proof
python3 -I experiments/round24_literature_a5_witness_check.py
export PATH=$HOME/.elan/bin:$PATH; (cd lean && lake env lean ACResearch/Round24/LiteratureMMS.lean)   # no output = success (~2 s)

# 5. SAIR summary (pool from github.com/SAIRcompetition/Andrews-Curtis at a0fd6e6; snapshots in results/)
python3 -I experiments/round24_literature_sair_summary.py --pool <clone>/competition/problems/ac.jsonl \
  --snap-ac results/round24_literature_sair_snapshot_ac.json.gz \
  --snap-stable results/round24_literature_sair_snapshot_stable_ac.json.gz \
  --proof <items.json extracted from results/round24_literature_sair_proof_submissions.json.gz>
#    output: results/round24_literature_sair_summary.json
```

Raw snapshot hashes (uncompressed, as downloaded 2026-12-12T21:40Z generation):
- ac: b465cb03c3139081b8e7df87974889071c226b57458d5e7418936dd5750026ff
- stable_ac: 6137ea9c2e2dac781b639b2adb54308b7d43e4b0588a0b6a3780528fe64594bd

The snapshots are live data; a later download will differ.

Files created this round (all new):
- `research/round-24-literature.md` (this note)
- `experiments/round24_literature_verify.py`, `experiments/round24_literature_verify_b.py`, `experiments/round24_literature_make_cert.py`, `experiments/round24_literature_mms_check.py`, `experiments/round24_literature_sair_summary.py`
- `results/round24_literature_replay.json`, `results/round24_literature_mms_check.json`, `results/round24_literature_sair_summary.json`, `results/round24_literature_sair_snapshot_ac.json.gz`, `results/round24_literature_sair_snapshot_stable_ac.json.gz`, `results/round24_literature_sair_proof_submissions.json.gz`
- `certificates/round24_literature_P_to_AK3_ordinary.json` (ordinary AC only), `certificates/round24_literature_lisitsa_zenodo14567743.tar.gz` (third-party data, CC-BY-4.0, A. Lisitsa)

- `lean/ACResearch/Round24/LiteratureMMS.lean` (Proposition 1; compiles with `lake env lean`, standard axioms only)
- `experiments/round24_literature_a5_witness_check.py` (independent check of Proposition 1)

---

## 6. What remains open (and the limits of this survey)

- The stable status of AK(3), of P and of Q₃ (equivalent questions, §1.3). Also the ordinary status of every frontier class (AK(3), C3, C4, P1 = C6, P2).
- Whether Shehper et al.'s unpublished "verification" that P1, P2 ~AC AK(3) exists. Their v1/v2 text states it; no ledger has appeared; their later Two-Hump table separates the classes. A direct question to the authors would settle whether a ledger exists (not done: no contact with outside parties in this round).
- Literature not read in full here:
  - Hog-Angeloni–Metzler 1993/2018 chapters (statements taken from Barmak's and Lackenby's citations);
  - Quinn, LNM 1167;
  - Ivanov 2018 beyond abstract;
  - Guo 2016;
  - Myasnikov 1984;
  - Myropolska's work on generalized AC for branch groups (relevant to route 1, not reached);
  - Fagan–Qiu–Wang's complexity-6 data.
- The arXiv search API was rate-limited (HTTP 429) for keyword searches. arXiv listings after 2026-11-23 were checked only via web search and the SAIR proof-track data, so a very recent preprint could have been missed.
- The SAIR proof-track items are self-reported. The ones cited above were not re-verified, except where marked.
- The Two-Hump labels 141/142 were read from the extracted PDF text by row lookup (§2 item 3), not from a machine-readable table.

---

## 7. Leads for Round 25 (prioritized)

1. **Quantitative 2-group distance growth for AK(3) versus controls (route 1, cheapest decisive test).**
   - For the lineage E family of finite 2-group quotients (and their natural extension by class), compute the exact AC distance of the image of AK(3) to the image of (x,y), using only moves induced from F₂ (inversions, multiplications, conjugation by x^{±1}, y^{±1}).
   - Do the same for AC-trivial control pairs of comparable length (e.g. MS(3,y⁻¹x²y⁻¹)'s trivial siblings and AK(2)).
   - Plot distance against nilpotency class. Lineage E's theorem says that unboundedness for AK(3) is *equivalent* to non-triviality, so this is the only finite-quotient experiment that is not excluded by BLM: BLM speak about connectivity, not distance.
   - A clear bounded/unbounded separation from the controls would be the first quantitative signal. Cost: BFS on graphs of size |G|² for |G| up to ~2¹⁶, on one core.
2. **Decide C4's stabilizer in the negative direction (route 2).**
   - Search C4's class (bounded, from the stored cap-34 set) for any relator of Baumslag–Solitar type or torus type with eigenlines outside D₆ (R64's criterion), or any other element of Ŝ(C4) ∖ D₆. One hit makes Ŝ(C4) infinite and retires C4 as a chirality counterexample.
   - In parallel, replay Haugg's one-spare-generator construction on (C4, σ(C4)) to certify their stable equivalence, as N1 predicts. This is a consistency check of the theory.
3. **Ask for, or reconstruct, Shehper et al.'s P1/P2 → AK(3) "verification".**
   - Their claim "four of these … are AC-equivalent to AK(3)" (v1 and v2) used paths with relator lengths < 20, i.e. total length < 40. This is beyond the cap-32 enumerations of ACC-P000012 and Carreras' GS bound of 27, so it is *not* contradicted by any published search.
   - A directed meet-in-the-middle restricted to states with each relator of length < 20 (total ≤ 38) between P1 and AK(3) could confirm it. Two of the five frontier classes would then merge with AK(3), and AK(3) would become the frontier together with C3 and C4. Cost: large, but the exact bound Shehper et al. state makes it well defined.
4. **Record the MMS02 correction in the repository's status tables (done formally here).** Proposition 1 is now a Lean theorem (`LiteratureMMS.lean`). The README's "corrections" section could cite it, and the parallel lineage's notes that mention MMS02's family should be read with it in mind. Optional extension: Lean proof of surjectivity onto `alternatingGroup (Fin 5)` (not needed for nontriviality).
5. **Formal certificate of P ~AC AK(3).**
   - Port `certificates/round24_literature_P_to_AK3_ordinary.json` (53 moves) to the repository's Lean checker, if one exists. This makes "AK(3) stably trivial ⇔ P stably trivial ⇔ Q₃ stably trivial" machine-checked on the AC side.
   - The Tietze step Q₃ → P would need Lackenby's Theorem 6.4, or Haugg's explicit construction, which is not yet in the repository.
6. **Do not invest in complex-level or stable invariants** (Prop. 2, Bobtcheva–Quinn, BLM, Hog-Angeloni–Metzler) unless a candidate invariant of 3-deformations that is not a simple-homotopy invariant is proposed. Record this as a standing no-go in the README.

---

## References (URLs checked 2026-12-12 unless stated)

- A. Shehper et al., *What makes math problems hard for reinforcement learning: a case study*, arXiv:2408.15332 v1 (2024-08-27), v2 (2025-02-11). https://arxiv.org/abs/2408.15332 — Remark 14, Appendix F, Prop. 12, §9.3, Thms 4–7.
- A. Lisitsa, *Stable Andrews–Curtis trivialization of AK(3) revisited. A case study using automated deduction*, arXiv:2501.18601v1; J. Comput. Algebra 16 (2025) 100041, https://doi.org/10.1016/j.jaca.2025.100041; data https://doi.org/10.5281/zenodo.14567743 (v1.0, CC-BY-4.0).
- A. D. Myasnikov, A. G. Myasnikov, V. Shpilrain, *On the Andrews–Curtis equivalence*, Contemp. Math. 296 (2002) 183–198; arXiv:math/0302080 — Props 1.1–1.3, Thm 1.4, p. 10.
- A. D. Miasnikov, *Genetic algorithms and the Andrews–Curtis conjecture*, arXiv:math/0304306; A. D. Miasnikov, A. G. Myasnikov, arXiv:math/0304305.
- G. Havas, C. Ramsay, *Breadth-first search and the Andrews–Curtis conjecture*, IJAC 13(1) (2003) 61–68.
- M. Lackenby, *The stable Andrews–Curtis conjecture and thickenable presentations of the trivial group*, arXiv:2606.06122 (2026-06-04).
- J. Carreras, *Machine-checkable equivalence certificates at the length-14 Andrews–Curtis frontier*, arXiv:2607.23611 (2026-07-26); https://github.com/joe-carr-data/ac-certificates; https://doi.org/10.5281/zenodo.21499081.
- L. Fagan, J. McCammond, *Fake surfaces for some potential Andrews–Curtis counterexamples*, arXiv:2611.31420 (2026-11-23).
- L. Fagan et al., *The Two-Hump Problem: Bridging the Difficulty Gap in Mathematical Reinforcement Learning*, arXiv:2606.21611 (ICML 2026); https://github.com/Math-AI-Caltech/ACSolverX.
- L. Fagan, Y. Qiu, Z. Wang, *Stable Andrews–Curtis Conjecture via Fake Surfaces and Zeeman Conjecture*, arXiv:2412.12293.
- X. Fernández, *Morse theory for group presentations*, Trans. Amer. Math. Soc. 377 (2024) 2495–2523; arXiv:1912.00115.
- R. H. Gilman, A. G. Myasnikov, *Andrews–Curtis groups*, J. Groups Complex. Cryptol. 16(1) (2024) 7:1–7:7; arXiv:2506.23031.
- V. Roman'kov, *On the Andrews–Curtis groups: non-finite presentability*, arXiv:2305.11838.
- J. A. Barmak, *A counterexample to a strong version of the Andrews–Curtis conjecture*, http://mate.dm.uba.ar/~jbarmak/andrewscurtisa.pdf.
- A. V. Borovik, A. Lubotzky, A. G. Myasnikov, *The finitary Andrews–Curtis conjecture*, in: Infinite Groups: Geometric, Combinatorial and Dynamical Aspects, Progr. Math. 248 (2005) 15–30; arXiv:1103.1295.
- A. V. Borovik, E. I. Khukhro, A. G. Myasnikov, *The Andrews–Curtis conjecture and black box groups*, IJAC 13(4) (2003) 415–436; arXiv:math/0110246.
- A. G. Myasnikov, *Extended Nielsen transformations and the trivial group*, Math. Notes 35 (1984) 258–261 (as cited by BLM).
- M. R. Bridson, *The complexity of balanced presentations and the Andrews–Curtis conjecture*, arXiv:1504.04187.
- B. Lishak, *Balanced finite presentations of the trivial group*, J. Topol. Anal. 9(2) (2017) 363–378; arXiv:1504.00418.
- D. Panteleev, A. Ushakov, *Conjugacy search problem and the Andrews–Curtis conjecture*, Groups Complex. Cryptol. 11(1) (2019) 43–60; arXiv:1609.00325.
- S. V. Ivanov, *On conjectures of Andrews and Curtis*, Proc. Amer. Math. Soc. 146 (2018) 2283–2298; arXiv:1606.08196.
- C. Hog-Angeloni, W. Metzler, *The Andrews–Curtis conjecture and its generalizations*, Ch. XII in: Two-dimensional Homotopy and Combinatorial Group Theory, LMS Lecture Note Ser. 197 (1993); *Further results concerning the Andrews–Curtis-conjecture and its generalizations*, LMS Lecture Note Ser. 446 (2018) 27–35.
- I. Bobtcheva, F. Quinn, *The reduction of quantum invariants of 4-thickenings*, Fund. Math. 188 (2005) 21–43, https://doi.org/10.4064/fm188-0-2; *Relation between quantum invariants of 3-manifolds and 2-dimensional CW-complexes*, arXiv:math/0012212.
- F. Quinn, *Handlebodies and 2-complexes*, LNM 1167 (1985) (not re-read).
- P. Wright, *Group presentations and formal deformations*, Trans. Amer. Math. Soc. 208 (1975) 161–169.
- A. Lisitsa, *New Andrews–Curtis trivializations for Miller–Schupp group presentations*, Examples and Counterexamples (2024).
- M. Fairbank, A. Vernitski, *Probabilistic automaton classifier applied to examples related to the Andrews–Curtis conjecture*, J. Automated Reasoning 70:11 (2026), https://repository.essex.ac.uk/43445/.
- T. Tao, *SAIR competition: Andrews–Curtis challenge*, blog post 2026-09-11, https://terrytao.wordpress.com/2026/09/11/sair-competition-andrew-curtis-challenge/.
- SAIR ACC challenge: https://github.com/SAIRcompetition/Andrews-Curtis (commit a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e); public API https://api.sair.foundation/api/acc/discoveries/snapshot?problem=ac|stable_ac and https://api.sair.foundation/api/acc/proof/submissions (retrieved 2026-12-12).
- Participant repositories (inspected, unreviewed): https://github.com/Amey-Thakur/SAIR-ANDREWS-CURTIS-CHALLENGE (f657414), github.com/lunarjg/SAIR-ACC (c58da3b), github.com/QuiqueB/Andrews-Curtis-Toolkit (c5ca94b), github.com/alejandrozarco/andrews-curtis-ms14 (ACC-P000012).
- ProofAtlas, *Andrews–Curtis Conjecture*, https://www.proofatlas.ai/collaboration/andrews-curtis-conjecture/.
- Parallel lineage (read-only): /home/user/ac-lineage-hopeful — README.md, research/research-{b,e,h,i,n,th02,th05,th08,th10}.md.
