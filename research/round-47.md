# Research round 47

2026-12-16. This is the twenty-fourth disproof-directed round ([plan](round-47-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. The coordinator checked every hand-back independently before committing it.

**No disproof.** No candidate was eliminated, and no candidate was separated from the trivial presentation (ordinary AC) or from B³'s class (stable AC).

The round settled five things:
- **Both members of W_t now have only finitely many (i)-cosets, and c₅'s (i)-cosets are listed exactly** ([twfam](round-47-twfam.md)).
  - Lemma T and Lemma P (proved; letter-level steps in Lean `Round47.TwFamTriple`): an alternating triple needs at least seven consecutive pure sign runs in a fixed pattern, and the positive automorphisms L, R never lengthen pure runs. Proposition A (proved from an exact finite search of 84 resp. 80 abstract states): no funnel word Φ_{S′}(εw) of either member has an alternating triple, for any S′ and any k ≥ 1. So every {2, 5/2} slice k ≥ 1 of the members has length ≥ 512 resp. 864, far above 34.
  - The 504-member's slice-0 box (computed): 386,024 primitive u, 977 elliptic, 156 W₀-hit orbits, all non-constant. With Round 46 this gives Corollary C′, hence a bound on |t|, for both members (conditional on exact finite computations; non-effective).
  - Lemma G* (proved): an effective form of Theorem G, with an explicit threshold beyond which the length along a twist orbit is exactly affine. With it, c₅ has exactly four (i)-cosets, the four Round 45 found (computed certificates for all 13,748 loxodromic box orbits; the four automorphisms checked directly on c₅).
  - For the members, every (i)-coset found (581 box hits, the core, the spines and all elliptic orbits) lies in the same four core cosets. That these are all of them is a conjecture: the loxodromic box orbits whose base point is not a hit have no certificate yet.
- **Theorem S has a second reader, and a free-by-cyclic structure covers most non-exact non-C(7) classes** ([exact](round-47-exact.md)).
  - Theorem S (σ ≤ 2) was re-derived from the cell bookkeeping; no gap was found. The two steps Round 46 left as sketches (two runs on w, mixed levels) are written out, with the arithmetic in Lean `Round47.ExactCheck` (20 theorems).
  - 57 of the 323 pairs whose Dehn reduction has a 3-site are certified exact at L, through a strongly reduced conjugate. The other 266 have no strongly reduced word in complete balls.
  - Round 46's list of σ = 3 shapes is incomplete: mixed levels with one interior region, bubbles, pockets and degree-3 bead corners also fit budget 3. The 17,600 σ = 3 pairs of V20b bwl 27 stay uncertified; ball samples find nothing outside DR₂^full.
  - Lemma F (proved, standard): if the abelianisation path of W has a unique top and bottom, ker φ is free of explicit rank. 105 of the 113 non-exact non-C(7) classes of V20b bwl 27 satisfy it, so their groups are F_r ⋊ ℤ and their partner sets are twisted conjugacy classes of F_r.
- **The f₀ slice of E(n) is exactly affine for every n ≥ 9, and the "third torus family" was an engine artifact** ([en](round-47-en.md)).
  - |slice(n)| = 19,274 + 1,004(n − 9) for all n ≥ 9, and no member of length ≤ L has four or more splits (proved by a descent map down to n = 30 plus computation for n = 9–130; arithmetic in Lean `Round47.EnDescent`).
  - The Round 40 engine packs a start word into 128 bits, which holds at most 60 letters, without a length check. The re-entry start words of an exact torus family have hundreds of letters, so the stored word was a different word. The "third torus family" of Rounds 45–46 came from this overflow, at every n where it was seen.
  - With the packing fixed, the slice-seeded closure Cl^K(n, 0) is consistent and exactly affine for n = 9–12 and 14–17. n = 13 runs out of memory; n ≥ 18 is outside the engine's range.
- **A new obstruction to freeness: label-holonomy parity** ([stable](round-47-stable.md)).
  - Theorem C (proved modulo Round 36's Theorem 1.3′): if a contractible special polyhedron P has at least one twisted cell and every untwisted cell has even length, Γ(P) is not free. It gives a second proof of Conjecture 4.1 (all cells twisted) and proves Conjecture 3.4 (tw = V with |u| even).
  - The two inputs of Corollary A′ that were a citation and an outline are now proved: the normalisation in Theorem A (Proposition N) and Round 44's Lemma 2.2 (Proposition D). Theorem B's combinatorial core is in Lean `Round47.StableB`.
  - On the tw = V layer (194,847 rows, V ≤ 6), no row with a π-angle structure is certified free, but non-free rows without a structure exist at every V ≥ 4. π-angle structures alone cannot decide freeness there.
- **Genus-3 Heegaard diagrams of S³ need no length growth up to m = 18** ([thick](round-47-thick.md)).
  - Exhaustive enumeration of genus-3 diagrams with Whitehead-minimal, non-separable reading, m ≤ 18 (computed): 3,915 orbits; 3,451 descend by π-reductions, 140 have trivial group but no π-descent, 324 have certified non-trivial groups. All 140 have AC certificates within their own length.
  - The literal rank-3 analogue of Theorem M is false: (xY, xxZ, xyxyZZy), m = 12, is the first S³ orbit with no π-descent. Lemma W (proved, modulo Round 46's externals): every wave of a genus-g diagram of S³ gives a strictly shorter one, multiplying a relator by at most g − 1 conjugates. Every orbit with m ≤ 18 has a diagram with a wave, so all of them descend by steps with at most two conjugates.
  - Stabilised walks (bounded): complete for F₃_R107 and C4 at slack ≤ 4, AK3 at slack ≤ 3 and V20b at slack 2, with no thickenable state. No candidate is removed, even as a stable counterexample.

## Track reports

| Track | Result |
| --- | --- |
| [Alternating triples, the 504-member's slice 0, Lemma G*, c₅ effective](round-47-twfam.md) | **Lean** `Round47.TwFamTriple` (letter-level steps of Lemmas T and P). **Proved**: Lemmas T, P, G*; Proposition A (with an exact finite search); Corollary C′ for both members (from exact finite computations; non-effective). **Computed**: the 504-member's slice-0 box; Lemma G* certificates for c₅'s boxes (all orbits) and for the members' W₀-hit and elliptic orbits. **Conjectured**: the members' (i)-cosets are exactly the four core cosets. **Open**: certificates for the members' other loxodromic orbits (an explicit \|t\|); Questions 2–3. |
| [Theorem S second reading, 3-site pairs, σ = 3, free-by-cyclic classes](round-47-exact.md) | **Lean** `Round47.ExactCheck` (20 theorems). **Checked**: Theorem S (σ ≤ 2), both sketched steps written out; small corrections to Round 46's text. **Proved**: Lemma F, Lemma H. **Computed**: 57 of 323 3-site pairs certified; swap and random-descent tests (0 outside DR₂^full); σ = 3 ball samples; 105 of 113 non-exact non-C(7) classes free-by-cyclic. **Open**: σ = 3 certification, the 266 other 3-site pairs, a finite DR for C(6). |
| [The f₀ slice for every n, the packing overflow](round-47-en.md) | **Lean** `Round47.EnDescent` (24 theorems). **Proved**: the f₀ slice formula and the ≤ 3-split bound for all n ≥ 9 (Theorems 1.6, 1.7, with computation for n = 9–130). **Computed**: the packing overflow and its effect at n = 11, 14, 17; fixed closures Cl⁺ and Cl^K for n = 9–12, 14–17; height 2. **Open**: f₁'s slice, Theorem U⁺ symbolically, n = 13 and n ≥ 18. |
| [Theorem C, Corollary A′'s inputs, the tw = V layer](round-47-stable.md) | **Lean** `Round47.StableB` (Theorem B's combinatorics), `Round47.StableC`. **Proved**: Theorem C, Lemma 4.1, Corollaries 4.2–4.5 (Conjecture 3.4), Propositions N and D, Lemmas 3.1–3.2. **Computed**: 471 line-checked non-freeness certificates for the Theorem C rows (V ≤ 4); the tw = V layer for V ≤ 6. **Open**: Q3, Conjecture 1.8; the tw = V rows with neither a structure nor a certificate. |
| [Genus-3 diagrams of S³, Lemma W, stabilised walks](round-47-thick.md) | **External**: Ochiai 1985 (read), R46's externals. **Proved**: Lemmas 2′, 4′, R, A, W; W3 ⇒ M3. **Computed**: the m ≤ 18 enumeration with a brute-force census to 12; 324 non-triviality certificates; 140 AC certificates; two-conjugate descent for all S³ orbits (two programs); 94 wave-free minimal diagrams, none alone in its orbit; Ochiai's examples; stabilised walks. **Conjectured**: W3, M3. No Lean file. |

## Coordinator checks

Every check below was run by the coordinator; the full log is kept with the round's scratch notes.

- **twfam.** Lemma T, Lemma P (§2) and Lemma G* (§4.1) were read; no gap was found. Lean file compiled; `#print axioms` gives only propext, Classical.choice, Quot.sound; no sorry. The reproduction script was rerun in quick mode from scratch: the alternating-triple search, the c₅ certificates and their Python re-derivation, and the members' effective part are identical to the shipped files. The depth-9 brute force for the 504-member was rerun (0 alternating triples, identical). The whole 504-member slice-0 box was rerun with an own build of the Round 46 program in six segments: all six summaries (386,024 u, 977 elliptic, 156 W₀-hit orbits, none constant) and all 156 hit rows are identical to the shipped ones, and the independent C program re-checks the 156 rows with 0 mismatches. An own ℤ/5 ∗ ℤ/2 evaluator confirms that the four explicit automorphisms of §4.3 are automorphisms of F₂ and map c₅ to length 34 and to a conjugate of ρ̄(c₅)^{±1}.
- **exact.** The two sketched steps (§1.8) and Lemma F (§4.1) were read; no gap was found. Theorem S now has a second reader (the researcher), not a line-by-line coordinator audit. Lean file compiled (20 theorems, standard axioms). An own Fox-calculus program checks Lemma F's rank against the Alexander polynomial on all 113 qualifying relators of Round 45's non-C(7) list (0 mismatches; 105 free-by-cyclic classes). Reruns: the 3-site tally (57 pairs, 61 lines) is identical; the random-descent test reproduces the 402 comparison lines byte for byte, with 0 partners outside DR₂^full.
- **en.** The descent argument (§1.5–1.7) was read. The packing bug was confirmed in the engine source and reproduced on Round 46's own n = 14 data: the 293-letter start word unpacks to a different 247-letter word, whose class is Round 46's "third torus family" node. An own build of the slice enumerator gives 19,274 + 1,004(n − 9) exactly at n = 9–13, 20, 40, 70 (n = 9–12 also equal Round 46's Python counts). Fixed closures at n = 14 rerun: consistent, with the counts of the affine formulas. Lean file compiled (24 theorems, standard axioms). The same unguarded packing is in all eleven engines of Rounds 36–43; in the stored exact closure logs every start word has at most 53 letters, so those runs are unaffected (a full audit is a Round 48 lead).
- **stable.** Theorem C (§4) and Propositions N and D were read; Theorem C is correct given Theorem 1.3′ and Proposition D. An own FQW parser and GAP subgroup counts confirm the Theorem C rows (contractible, tw ≥ 1, all untwisted cells even: 3, 20 and 448 rows at V = 2, 3, 4) and that all 471 are non-free. The certificate checker accepts all 471 parity certificates and all 3,046 tw = V certificates. Both Lean files compiled (standard axioms).
- **thick.** Lemmas R, A and W (§4.3) were read and are sound modulo Round 46's externals. An own build reruns the m ≤ 18 enumeration with the same counts and the same orbit table (only the time-limited monotone-search column differs on 2 orbits); the brute-force census at length 12 gives the same 67 orbits as the enumeration. An own GAP-free evaluator accepts all 324 permutation certificates; `round24_coordinator_acverify.py` accepts all 140 + 4 AC certificates (basis target, no stabilisation). The two-conjugate descent was rerun with both programs (140/140), and the independent wave checker was rerun on all 13,100 diagrams (0 disagreements).

## Corrections

- The "third torus family" of Rounds 45 and 46 (a T(2,5) family of constant key weight 73, met at n = 11, 14, 17) is an artifact of the packing overflow in the Round 40 engine. It is not shown to meet E(n) for any n. Round 46's Cl⁺/Cl^K counts at n = 14 had an excess of +1/+2/+9 from it ([en](round-47-en.md) rows 6–7). Notes were added to [round-45-en.md](round-45-en.md) and [round-46-en.md](round-46-en.md).
- Round 46's list of σ = 3 shapes misses four kinds (mixed levels with one interior region, bubbles, pockets, degree-3 bead corners) ([exact](round-47-exact.md) row 7).
- Round 46's mixed-level step of Theorem S had a wrong parametrisation (the number of junctions is a + 1 and the bound is a + 2 ≥ 3); the conclusion is unchanged ([exact](round-47-exact.md) row 2).
- Round 45's normalisation in Theorem A ("a least-weight compressing disc is normal") is replaced by "a disc of least complexity (w, b, n) is normal"; the least-weight disc itself need not be normal ([stable](round-47-stable.md) §1.1).
- Round 46's plan question "look for trivial-group genus-3 systems that do not trivialise within their own length" has a negative answer up to m = 18 ([thick](round-47-thick.md) §3).

## What is ruled out, and what is left

Ruled out this round (within the stated hypotheses):
- infinitely many (i)-cosets, hence unbounded |t|, for both members of W_t (non-effective); any (i)-coset of c₅ besides Round 45's four;
- members of E(n)'s f₀ slice with four or more splits, for every n ≥ 9; frames outside D in Cl^K(n, 0) for n = 9–12 and 14–17;
- free Γ(P) for contractible special polyhedra with a twisted cell and all untwisted cells even (Theorem C);
- genus-3 S³ readings with m ≤ 18 that need length growth to trivialise; thickenable states in the complete stabilised walks of F₃_R107, C4, AK3 and V20b listed above.

Left open:
- an explicit list of the members' (i)-cosets and an explicit |t| (certificates for every loxodromic box orbit); Questions 2–3 (profinite, Conjecture MC);
- σ = 3 certification and the 266 other 3-site pairs; a finite DR for C(6) flat levels; the 8 non-exact non-C(7) classes outside Lemma F;
- f₁'s slice, Theorem U⁺ symbolically, n = 13 and n ≥ 18, and an audit of the packing overflow in the other engines;
- the tw = V rows with neither a π-angle structure nor a certificate; Q3 and Conjecture 1.8;
- W3 (hence M3) beyond m = 18, genus 4, and stabilised walks at slack 5–6.

## Leads for Round 48

1. **twfam.** Put a Lemma G* certificate on every loxodromic orbit of the members' {1, 2} and slice-0 boxes (segmented, about 15 h of C per box with the present code, so a faster certificate or a structural argument that every (i)-coset of a box is a base point is needed); that gives the explicit list of (i)-cosets and an explicit |t|. Then list the possible partners of E562 and test them, and start Question 2 (profinite).
2. **exact.** Add the four missing σ = 3 shapes to DR₂^full and certify the 17,600 σ = 3 pairs; shells on u for the 266 3-site pairs; decide the 8 non-exact classes outside Lemma F, and use the F_r ⋊ ℤ structure (twisted conjugacy in free groups is decidable) to certify partner sets of the 105.
3. **en.** Audit the packing overflow in every engine of Rounds 36–43 and rerun every stored closure that used a start word longer than 60 letters; extend the engine past n = 18 (wide packing) and fix n = 13's memory; f₁'s slice; Theorem U⁺ with the symbolic f₀ input.
4. **stable.** Extend Theorem C beyond S₄-holonomy (other finite actions, parity of other label systems) to decide the tw = V rows with neither a structure nor a certificate; formalise Lemma 4.1; Q3.
5. **thick.** Extend the enumeration to m = 20–22 and record wave types from the embedding; an exhaustive genus-4 enumeration at small m (W4); stabilised walks at slack 5–6 with integer orbit keys, replaying any thickenable state as a stable certificate.
