# Round 32 — track `mech2`: what drives the E72 and E334 escapes, a substitution junction (Lean), a key test on the five candidates, and the type-set heuristic at lengths 25–28 (a certified escape without consecutive family: E977)

2026-12-13. Ordinary (rank-2) AC only. **No disproof is claimed.** No candidate is eliminated. Every closed search here is finite: "no escape up to cap c" is a computed bound. It is not a proof that Ŝ is finite.

**Labels**
- **Lean**: theorem name given; file compiles with no `sorry` and no `native_decide`; `#print axioms` shows standard axioms only.
- **proved**: paper proof in this report.
- **computed**: reproduction command in §7, plus the stated independent second check.
- **conjectured**, **heuristic**, **external**, **open**.

**Notation** (as in Rounds 28–31)
- Ŝ(U) = μ({σ ∈ Aut F₂ : σU ~AC U}) ⊆ GL₂(ℤ). Matrices have as columns the exponent vectors of the images of x and y.
- Hidden reflection of a T(2,n) relator t = ψ(xⁿy²): ρ_t = ψβ_nψ⁻¹, with β_n : x ↦ x, y ↦ y⁻¹x⁻ⁿ. It lies in the stabiliser of every state containing t (Lean `hidden_mem_stab`, Round 24).
- oN = a non-torus relator of Whitehead-minimal length N. A "run" is a maximal segment of a certificate in which one relator stays fixed (a walk in one frozen family Fam(w,[c])).
- D = the order-12 group Stab(𝔗₀) of the candidates U₁₈ᵃ, V20a, V20b, V20c, V22.

## 0. Summary

| # | Result | Label |
|---|---|---|
| 1 | **E72 is a pure reflection import.**<br>• The certified escape h = [[−37,−19],[72,37]] equals **−ρ_{t₁₉}**. Here t₁₉ is the T(2,3) relator (length 59) that first appears in state 19.<br>• Loop structure: a half-bridge P (states 3–21) runs from the base T(2,3) family through o11 → o9 → o14 to a second T(2,3) family Fam(t₁₉,[o14]). Then comes a 66-move walk inside that family, where ρ_{t₁₉} acts (Lemma D). Then h(P) is traversed in reverse.<br>• ρ_{t₁₉} and the base reflection ρ_{t₀} = [[1,1],[0,−1]] have the same (−1)-eigenvector ab(t₀) = (1,−2). Their product [[−35,−18],[72,37]] is parabolic (trace 2, ≠ I). So the two reflections generate an infinite dihedral group, already inside Ŝ(E72).<br>• The new family has a different coarse key from the base family (necklace length 38 vs 26). So it is not an Aut-translate of a base family. | computed (GAP re-check of ρ_{t₁₉} = −h) |
| 2 | **One of E72's three middle families is a "fake T(2,5)" family.**<br>• o9 = x³y²x²y² = x(x²y²)² presents ⟨u,y \| u⁵ = y²⟩, the T(2,5) knot group, through the non-basis pair (u,y) = (x²y², y). It has Whitehead length 9 > 7, so it is not Aut-equivalent to x⁵y².<br>• o11 has the Alexander polynomial of T(2,5), but its group is **not** the T(2,5) group: the profile of subgroups of index ≤ 6 (with abelian invariants) differs. o9's profile matches.<br>• o14 is not torus-like. | proved (o9); computed (o11, GAP) |
| 3 | **E334's three certified escapes come from two different mechanisms.**<br>• Escape 1: h₁ = [[6,5],[−7,−6]] = **+ρ_{t₈₇}**, where t₈₇ is a T(2,15) relator (length 30) in state 87. Its partner is in the Whitehead class of o8 = x³yx²y⁻².<br>• Escape 0: h₀ = −h₁, a visible swap symmetry σ: x ↦ x⁻¹, y ↦ x⁻⁷yx⁻⁴ of a state (o8, o19). Both relators of that state lie in the class o8.<br>• Escape 2: h₂ = [[−7,−6],[13,11]] is hyperbolic (trace 4), so on its own it proves Ŝ(E334) infinite. Its certificate has **no T(2,·) relator**: it is a cycle T(3,4) → 25 non-torus families (Whitehead length 7–32) → T(3,4). So reflection import is not needed for E334's infinitude. | computed (GAP re-check of ρ_{t₈₇} = +h₁; σ checked by free reduction) |
| 4 | **Lemma S (substitution junction).** Put H = x^A y x^B y^{−e} and t = x^a y⁻¹x^{−B}y⁻¹. Then t is of type T(2,a+B). One AC move (multiply t by a conjugate of H⁻¹) turns (H, t) into (H, t′), where t′ = x^{a+A}y^{−(e+1)} has type T(\|e+1\|, \|a+A\|). If (H,t) is unimodular (necessary for a trivial group), then e is even. So the junction joins a T(2,·) family to a T(odd ≥ 3, ·) family, and **never joins two T(2,·) families**. o8 is the case (A,B,e) = (3,2,2). Its unimodular partners give T(2,13) ↔ T(3,14) and T(2,15) ↔ T(3,16). The E334 state 87 has exactly the coarse key of the substitution state (3,2,2,13) (positive control). | **Lean** `subst_identity`, `middle_is_conj_Hinv`, `unimodular_even`; computed (control) |
| 5 | **Key test S on the candidates.** None of the 10 base families of U₁₈ᵃ, V20a, V20b, V20c, V22 contains a substitution state (H(A,B,e), x^aYX^BY), for **any** parameters.<br>• The test runs over all B mod m and \|e\| ≤ 24. The key depends only on residues, and its length grows like 2\|e\| (proved in §3.3), so the test is complete.<br>• So E334's import junction cannot attach directly to a candidate's base family. This is a second partial bridge lemma, restricted to this junction shape. | computed (positive control: E334 state 87); completeness proved |
| 6 | **For the five candidates, every escape would be a reflection import.** By R28 Theorem 1.1, Ŝ is infinite iff some T(2,n) relator t in the class has ρ_t ∉ D. Both observed reflection imports (E72, and E334 escape 1) **start at the consecutive base family** (T(2,3), resp. T(3,4)). This is consistent with the type-set heuristic. | proved (R28) + computed (anatomy) |
| 7 | **Census of lengths 25–28.** All det ±1 pairs of torus words of total length 25–28 (R27 enumerator, GAP triviality test): 1,100 Aut-classes, 739 merged classes, 187 with trivial group.<br>• New T(2,m)+T(2,m′) classes (m, m′ ≥ 5) with finite certified group and canonical length ≥ 25: **E562** (T(2,5)+T(2,7), length 25, **new, outside the D₆ family F**), E711 = F₈ (length 26), E1037 = F₉ (length 28).<br>• E562's group is trivial by an independent coset enumeration over ⟨x⟩ and over ⟨y⟩ (index 1), plus det ±1.<br>• Closed searches find **no escape** in E562 to cap 42 (base+17), E711 to cap 38 (base+12), E1037 to cap 40 (base+12), and in E901 = T(2,3)+T(2,17) (order 12) to cap 41 (base+14). E562 never meets a smaller canonical length, so it is not R107 or R137 within this cap.<br>• Other scans: §5.3–5.4. | computed |
| 8 | **The heuristic needs its hypothesis.** Nine trivial-group classes whose torus families are all of type T(2,m), m ≥ 5, already have infinite *local* group. Example: (x³yX²y, xy⁷xY²), where by R27 Prop. 1.9 the two hidden reflections multiply to [[4,−1],[5,−1]], trace 3. So "no consecutive family ⇒ Ŝ finite" is false as stated. The heuristic must be read as R30/R31 use it: "local group finite and no consecutive family ⇒ no escape". Row 12 shows that even this form fails at the computed level (E977). | proved (Prop. 1.9 arithmetic) + computed (list) |
| 9 | **Key test F: fake-torus neighbours, the first step of E72's chain.**<br>• Control: in E72's component the test finds o9 next to the base T(2,3) family at base+2.<br>• Candidates: partners whose group has the torus-like Alexander polynomial *and* the matching subgroup profile (index ≤ 5) occur only at base+8 (V20b, two classes of Whitehead length 19, profile of T(2,11)) and at base+12 (U₁₈ᵃ, two classes, T(3,7)). There are none for V20a, V20c and V22 within the R30 caps. | computed (finite caps) |
| 10 | **Generalised hubs in trivial-group classes.**<br>• Two-hub collapse bridges with \|β\| ≥ 2 do live in trivial-group classes: 896 of 960 unimodular middle states in a small box have trivial group (GAP).<br>• Among them are bridges with both ends non-consecutive, T(3,8)–T(4,9) and T(3,10)–T(5,9). Example: (x²y³x⁻¹y⁻⁶, x²y⁻⁶x⁻¹y²).<br>• Prop G: the two ends have the same type iff both hubs are genuine, so generalised bridges always change the type.<br>• R31's Prop A (collapse identity, for all k, β, c, b, n) and the arithmetic of Prop B are now Lean theorems.<br>• r25orb finds recovered matrices generating an infinite group (transvections) in the example's class. Up to length 26 that component has no consecutive family and no torus–torus state. This is not certified, and the class lies outside the heuristic's census population. | computed; **Lean** `same_type_imp_genuine` (Prop G, "only if"), `collapse_general` (Prop A), `propB_types` (Prop B) |
| 11 | **Five new classes of length 25–28 are AC-trivial.** E504 (T(2,5)+T(5,6)), E506 (T(3,7)+T(2,13)), E786 (T(5,7)+T(2,13)), E811 (T(2,9)+T(5,11)) and E961 (T(3,8)+T(2,15)) reach (x,y) in the closed search. Four of them have census types with no consecutive type: the census type set can miss a class's consecutive families. | computed (engine reaches canonical length 2) |
| 12 | **E977: a certified escape in a class with no consecutive torus family up to cap 41.** This is a counterexample, at the computed level, to the type-set heuristic of R30/R31 ("every escaping class has a consecutive torus family").<br>• E977 = (x⁶YX³Y, x¹⁰Y⁷), types T(2,9)+T(7,10), canonical length 28, local group of order 4. Its group is trivial: GAP gives index 1 over ⟨x⟩ and over ⟨y⟩.<br>• Certificate `certificates/round32_mech2_e977_escape_0.json`: 316 moves, accepted by the coordinator's AC verifier and by the chirality replay. It gives h = [[−13,−24],[7,13]], a reflection outside the local group. Together with the local group it generates an infinite group, so Ŝ(E977) is infinite.<br>• Its closed component up to canonical length 41 (full closure, 670,856 orbits) has least length 25, so it is not seen to be AC-trivial. Its torus types are T(2,9), T(2,11), T(7,10), T(2,21), T(2,23), T(3,22). **None is consecutive.**<br>• The loop has 41 runs: base T(2,9) → 39 non-torus runs (Whitehead length 9–31) → h(t₀). The only T(2,·) relators on it are t₀ and h(t₀), so it is a non-reflection cycle, like E334 escape 2.<br>• E657 (T(3,8)+T(5,7)) also escapes (3 certificates), but it joins a class with T(2,3) relators at length 21, consistent with the heuristic. | computed (certificate checked by two independent verifiers; GAP); "no consecutive family" holds only up to cap 41 |
| 13 | Not done:<br>• a parameter family for E72's chain;<br>• the family-level (key) collapse graph;<br>• the junction anatomy of E334 escape 2 and of E977;<br>• certificates for row 10. | open |

## 1. Anatomy of E72 (computed)

Certificate: `certificates/round30_conjb_e72_escape_0.json` (R30), 115 moves. Start (xxYXY, xyXy³XyxY³xY²xY³) = (T(2,3), T(3,4)).

### 1.1 Runs (frozen relator, its length in the certificate, Alexander polynomial)

| states | frozen relator | length | notes |
|---|---|---|---|
| 3–6 | T(2,3) = t₀ (base) | 5 | partner T(3,4) → o11 |
| 6–10 | o11 | 20 | Alexander polynomial of T(2,5) |
| 10–18 | o9 = x³y²x²y² | 21 | Alexander polynomial of T(2,5); G ≅ ⟨u,y \| u⁵=y²⟩ |
| 18–21 | o14 | 48 | not torus-like |
| 21–87 | **T(2,3) = t₁₉** | 59 | the reflection ρ_{t₁₉} is realised here (Lemma D) |
| 87–93 | o14 | 57 | |
| 93–105 | o9 | 56 | |
| 105–110 | o11 | 75 | |
| 110–115 | T(2,3) = h(t₀) | 113 | |

The run table is palindromic: the families of states 0–21 recur in reverse order in states 87–115. This is how the engine builds a certificate (path₁ followed by σ applied to path₂ reversed, with a common prefix). The half-bridge has family length 3 (o11, o9, o14). Its non-torus relators have Whitehead length 9–14.

### 1.2 The escape is the hidden reflection of t₁₉

`experiments/round32_mech2_anatomy.py` lists the hidden reflection of every T(2,n) relator on the path:
- t₀ (state 0): [[1,1],[0,−1]];
- t₁₉ (state 19, length 59): [[37,19],[−72,−37]] = **−h**;
- the T(2,3) relator of state 106 (length 113): [[73,37],[−144,−73]], which is h ρ_{t₀} h⁻¹.

Second check (`experiments/round32_mech2_reflverify.py`, GAP):
- Python proposes ψ and ψ⁻¹ as products of Whitehead generators.
- GAP checks, in the free group:
  - ψ∘ψ⁻¹ = ψ⁻¹∘ψ = id;
  - ψ(x³y²) is conjugate to t₁₉^{±1};
  - ρ(t₁₉) is conjugate to t₁₉^{±1}.
- GAP then computes the matrix of ρ = ψβ₃ψ⁻¹ itself. Output: `RESULT true true true [[37,19],[−72,−37]]`, i.e. −h (`results/round32_mech2_reflverify.txt`).

By `hidden_mem_stab`, ρ_{t₁₉} ∈ Ŝ(E72), because the first 19 moves are an AC path from the source. Hence −I = h·ρ_{t₁₉}⁻¹ ∈ Ŝ(E72) too.

**Why it is infinite.** ρ_{t₀} and ρ_{t₁₉} are reflections with the same (−1)-eigenvector (1,−2) = ab(t₀) (check: (1,−2) ↦ (−1,2) under both). Their (+1)-eigenvectors differ. So ρ_{t₀}ρ_{t₁₉} = [[−35,−18],[72,37]] is a unipotent parabolic (trace 2, det 1, ≠ I), and ⟨ρ_{t₀}, ρ_{t₁₉}⟩ is infinite dihedral. In words: t₁₉ has the same abelianisation as t₀, but its torus frame is sheared by a transvection. **proved** from the computed matrices.

### 1.3 The imported family is new

The coarse key of a T(2,3) family Fam(t,[s]) is the necklace of the image of s in ℤ/3 ∗ ℤ/2, up to rotation, inversion and factor automorphisms (as in R31). It is invariant under Aut acting on the state. Along the certificate (`results/round32_mech2_e72_keys.txt`):
- the base family (states 0, 3, 6) and its h-image (states 106, 110) have key length 26;
- Fam(t₁₉,[o14]) (states 19, 21, 50, 87) has key length 38.

So the half-bridge reaches a T(2,3) family that is not in the Aut-orbit of the base family. Its reflection is the escape.

### 1.4 Fake torus relators (o9 proved, o11 computed)

o9 = x³y²x²y² = x·u² with u = x²y². In G = ⟨x,y | o9⟩: x = u⁻², hence u = x²y² = u⁻⁴y², i.e. u⁵ = y². The Tietze moves (add u, eliminate x) give G ≅ ⟨u,y | u⁵y⁻²⟩, the T(2,5) knot group. But (u,y) is not a basis of F₂, and o9 is Whitehead-minimal of length 9 > 7 = |x⁵y²|, so o9 is not Aut-equivalent to a torus relator. **proved.**

o11 (minimal form XXXYXyyxYxy) has Alexander polynomial t⁴ − t³ + t² − t + 1 = Δ_{T(2,5)} (Fox calculus in `round32_mech2_anatomy.py`). But G_{o11} is not the T(2,5) group: GAP's `LowIndexSubgroupsFpGroup(G, 6)` gives a different list of (index, abelian invariants) than for ⟨a,b | a²b⁻⁵⟩. o9's list agrees, as it must (`results/round32_mech2_lowindex.txt`). **computed.** So o9 is the only genuinely fake-torus family on E72's path.

E334's middle relators (o13, o9′, o14′, o15, o7, o8) are not torus-like by this test. So "fake torus" is specific to E72.

## 2. Anatomy of E334 (computed)

Certificates: `certificates/round28_finiteness_e334_escape_{0,1,2}.json` (R28), with 188, 185 and 215 moves. Source (xxyXXyXXy, x⁵Y⁸) = (T(3,4), T(5,8)); reference group {±I}.

### 2.1 Escape 1: reflection import through the hub o8

| states | frozen | length |
|---|---|---|
| 4–12 | T(3,4) (base) | 9 |
| 12–20 | o13 | 13 |
| 20–29 | o9′ (XXXYXYxYY, not torus-like) | 13 |
| 29–33 | o14′ | 15 |
| 33–37 | o15 | 18 |
| 37–59 | o7 | 11 |
| 59–62 | o13 | 24 |
| 62–70 | o8 | 27 |
| 70–73 | o15 | 24 |
| 73–76 | o8 | 15 |
| 76–79 | o29 | 52 |
| 79–86 | o21 | 37 |
| **86–99** | **o8** | 15 (partner passes through the T(2,15) relator t₈₇ at state 87) |
| 99–185 | mirror of 4–59 (o7, o15, o14, o9, o13, T(3,4)) | |

`round32_mech2_anatomy.py` finds exactly one T(2,·) relator on the path, t₈₇ (T(2,15), length 30). Its hidden reflection is [[6,5],[−7,−6]] = **+h₁**. GAP re-check: `RESULT true true true [[6,5],[−7,−6]]`.

### 2.2 Escape 0: a visible swap symmetry of an (o8, o8′) state

- The engine's kind-1 hit is the state (o8, o19) = (x³yx²y⁻², x¹¹y⁻¹x⁻³yx⁻²y⁻¹). Both relators lie in the Whitehead class o8, and det = 1.
- σ: x ↦ x⁻¹, y ↦ x⁻⁷yx⁻⁴ (matrix [[−1,−11],[0,1]]) maps o8 to a conjugate of o19^{±1} and o19 to a conjugate of o8^{±1} (free reduction; command in §7).
- In certificate coordinates this element is h₀ = −h₁. So escapes 0 and 1 give only {±I, ±h₁}, which has order 4.

### 2.3 Escape 2: a non-torus cycle

h₂ = [[−7,−6],[13,11]] has det 1 and trace 4. It is hyperbolic, so it has infinite order alone. Its certificate (run table in `results/round32_mech2_anatomy.txt`) has **no T(2,·) relator and no torus relator besides T(3,4)**. It is the cycle

T(3,4) → o13 → o9′ → o14′ → o15 → o7 → o12 → o13 → o12 → o15 → o14 → o15 → o32 → o17 → o15 → o14 → o13 → o12 → o11 → o8 → o13 → o7 → o15 → o14 → o9′ → o13 → T(3,4)

(27 runs). h₂h₁ = [[0,1],[1,−1]].

So E334's infinitude rests on a third mechanism, a cycle of non-torus families. Neither collapse states (R31) nor reflection import explain it. **computed**; its junction anatomy is **open**.

### 2.4 Common features of the two classes

- Both escaping loops start and end at the **consecutive** base family: T(2,3) for E72, T(3,4) for E334.
- Both pass through o9 and o13/o14 relators of Whitehead length 9–15 within 2–4 families.
- In both, the reflection that is imported (t₁₉ and t₈₇) belongs to a T(2,·) family **outside the torus skeleton** found by R28/R30. R28's E334 skeleton has no T(2,·) family at all.

The *junctions* differ:
- E72 reaches t₁₉ from o14, after passing the fake-torus family o9;
- E334 reaches t₈₇ as the T(2,·) end of an o8 substitution junction (§3).

So we see **one mechanism (reflection import from a consecutive base) with two different junction types**, plus a separate non-reflection cycle (E334 escape 2). No uniform parameter family was found for the E72 junction chain (§6).

## 3. The substitution junction (Lean) and a restricted bridge lemma

### 3.1 Lemma S

**Lemma S.** Let H = x^A y x^B y^{−e} and t = x^a y⁻¹ x^{−B} y⁻¹, with a, A, B, e ∈ ℤ. Then:
1. In F₂, t = c·H′·c⁻¹·(x^a y^{−(e+1)} x^A), where c = x^a y⁻¹ and H′ = x^{−B}y⁻¹x^{−A}y^{e} is a cyclic conjugate of H⁻¹. So one AC move takes (H, t) to (H, t′), with t′ cyclically equal to x^{a+A}y^{−(e+1)}.
2. t = θ(x^{a+B}y²) for an automorphism θ (R27 Prop. 1.9, after y ↦ y⁻¹), so t has type T(2,a+B) when a+B is odd. t′ has type T(|e+1|, |a+A|).
3. The abelianised determinant of (H,t) is (e−1)(a−B) − 2(A+B). If it is ±1, then e is even.

*Proof.*
1. Free reduction: c H′ c⁻¹ x^a y^{−(e+1)} x^A = x^a y⁻¹ x^{−B} y⁻¹ x^{−A} y^{e} y x^{−a} x^a y^{−e−1} x^A = x^a y⁻¹ x^{−B} y⁻¹.
2. Cited (R27).
3. ab(H) = (A+B, 1−e) and ab(t) = (a−B, −2). If e is odd, e−1 is even and the determinant is even. ∎

**Lean** (`lean/ACResearch/Round32/Mech2Subst.lean`, 4 s; axioms `propext`, and `Classical.choice`, `Quot.sound` for the parity lemma):
- `subst_identity` (item 1, in any group, all integers a, A, B, e);
- `middle_is_conj_Hinv` (H′ = y^{−e}·H⁻¹·y^{e});
- `unimodular_even` (item 3).

**Corollary S.** In a trivial-group class, a substitution junction of this shape joins a T(2,·) family to a T(k,·) family with k = |e+1| odd. For k = 1, t′ is primitive. It never joins two T(2,·) families. This is the analogue of R31's Prop B corollary for collapse bridges. **Lean** + proved.

### 3.2 o8 is a substitution hub

o8 is cyclically (x²yx³y⁻²)^{−1}. Under −I = (x ↦ x⁻¹, y ↦ y⁻¹) it is also equivalent to x³yx²y⁻². With (A,B,e) = (3,2,2), unimodularity gives a − 12 = ±1:
- (o8, x¹¹YX²Y) [T(2,13)] —one move— (o8, x¹⁴Y³) [T(3,14)];
- (o8, x¹³YX²Y) [T(2,15)] —one move— (o8, x¹⁶Y³) [T(3,16)].

The reading (2,3,2) gives T(2,15) ↔ T(3,14) and T(2,17) ↔ T(3,16). The T(2,15) relator t₈₇ of E334 has coarse key ((15,2), necklace (0,1)(1,1)(0,1)(1,1)(0,9)(1,1)). The enumeration of all T(2,15) substitution states reproduces this key, for (A,B,e,a) = (3,2,2,13), (−29,2,−4,13), (12,−2,2,17) and (−46,−2,−4,17). **computed** (positive control in `round32_mech2_subst_keys.py`).

### 3.3 Key test S on the candidates (computed; complete for this shape)

For each base family Fam(f,[g]) of the candidates (f of type T(2,m)):
- enumerate all substitution states (H, t) with t = x^aYX^BY of type T(2,m), so a = m − B, with |B| ≤ 24, e even, 2 ≤ |e| ≤ 24, and A forced by unimodularity (2 choices);
- compare the coarse key of Fam(t,[H]) with the key of the base family.

| candidate | family (frozen, type, key length) | substitution states | matches |
|---|---|---|---|
| U₁₈ᵃ | x³YX²Y, T(2,5), 18 | 2,252 | 0 |
| U₁₈ᵃ | xy³xY⁶, T(2,9), 10 | 2,253 | 0 |
| V20a | x⁴YX³Y, T(2,7), 18 | 2,253 | 0 |
| V20a | xy³xY⁶, T(2,9), 14 | 2,253 | 0 |
| V20b | x⁴yXy, T(2,5), 22 | 2,252 | 0 |
| V20b | y⁶xY⁵x, T(2,11), 10 | 2,254 | 0 |
| V20c | x³YX²Y, T(2,5), 22 | 2,252 | 0 |
| V20c | xy⁴xY⁷, T(2,11), 10 | 2,254 | 0 |
| V22 | x⁴yXy, T(2,5), 26 | 2,252 | 0 |
| V22 | y⁷xY⁶x, T(2,13), 10 | 2,254 | 0 |

Cross-check of the base keys: the key lengths agree with R31's independent implementation (`round31_hubs_keys.py`): U₁₈ᵃ 18 and 10, V20a 18 and 14 (R31 hubs §3.3), and the F_c formulas 4c+2 and 10 for V20b = F₅ (22, 10) and V22 = F₆ (26, 10) (R31 family).

**Completeness (proved).** Write t = x^m v^{−2}, where v = y x^B is part of a basis (x, v). Then H = x^A v (x^B v⁻¹)^e. In G_t / centre = ℤ/m ∗ ℤ/2 = ⟨X, V⟩, H maps to X^A V (X^B V)^e.
- The image depends only on A, B mod m and on e. Since A is determined by (B mod m, e, sign), |B| ≤ 24 covers all residues for m ≤ 13. The computed keys indeed depend only on the residues.
- If B ≢ 0 (mod m), the alternating word X^A V X^B V ⋯ can cancel only at the cyclic seam. Since m is odd, 2B ≢ 0, so the cancellation stops after at most two steps. The syllable length is therefore ≥ 2|e| − 6, which exceeds 26, the largest candidate key length, once |e| ≥ 17.
- If B ≡ 0, then (X^B V)^e = V^e = 1 (e even) and the image is X^A V, of length ≤ 2. Every candidate key has length ≥ 10.

Hence |e| ≤ 24 suffices, and "no match" holds for all parameters. A coarse-key mismatch is a safe exclusion, because the key is a necessary condition for membership in the family.

**Conclusion (second partial bridge lemma, restricted):** no base family of U₁₈ᵃ, V20a, V20b, V20c or V22 contains a state that is one substitution junction (shape S) away from a torus family. By Corollary S, such a junction could not lead directly to a T(2,·) family anyway. This excludes the direct form of E334's import, not E334's actual route, which reaches o8 only after 11 non-torus families.

## 4. Reflection import is the only escape route for the candidates (proved, R28)

R28 Theorem 1.1: if R(U) contains an element of order 3 or 6, then Ŝ is finite iff R(U) ⊆ D. Here R(U) is the group generated by the hidden reflections of all T(2,·) relators in the class. The candidates' base families give an order-6 element. So every escape from D would be witnessed by a T(2,n) relator t in the class with ρ_t ∉ D, i.e. a reflection import.

E72 shows the shape of such an import:
- a half-bridge of non-torus families;
- ending at a T(2,·) relator with the same abelianisation as a base relator but a sheared frame (§1.2).

The candidates' censuses (R30: U₁₈ᵃ to cap 36, V20a to cap 42; R30 bridgelemma: V20b, V20c, V22 to cap 28 with teleports) meet only the two own T(2,·) families. All 2.3–2.4 million hidden reflections computed there lie in D. So no import occurs within those caps. **computed (R30)**.

### 4.1 Key test F: fake-torus neighbours of the base families (the first step of E72)

In E72 the first non-torus family after the base is entered at canonical length 19 = base+2, and the second one, o9, is a genuine fake T(2,5). Test F asks whether the candidates' base families have such neighbours. Method:
- For every orbit with exactly one torus relator in a closed component (r25orb checkpoint), take the non-torus partner's Aut-class.
- Keep the partners whose Alexander polynomial is that of a torus knot (`experiments/round32_mech2_fakeadj.py`).
- Compare the subgroup profile of each kept partner group (all subgroups of index ≤ 5 with abelian invariants) with the matching torus knot group (`experiments/round32_mech2_fakecheck.py`). A mismatch proves non-isomorphism. A match is only necessary for isomorphism.

| component (cap) | family | partner classes | torus-like Alexander polynomial | profile matches torus group | first at |
|---|---|---|---|---|---|
| E72 control (26; base 17) | T(2,3) | 3,744 | 71 | **3** (o9 = XXXYYXXYY; two of WL 13 and 17, Alexander T(2,7)) | 19 = base+2 |
| E72 control | T(3,4) | 1,162 | 19 | 1 | 26 |
| U₁₈ᵃ (30, teleports; base 18) | T(2,5) | 10,221 | 30 | 2 (WL 23, Alexander T(3,7)) | 30 = base+12 |
| U₁₈ᵃ | T(2,9) | 326 | 16 | 0 | – |
| V20a (32, teleports; base 20) | T(2,7) / T(2,9) | 855 / 211 | 2 / 3 | 0 / 0 | – |
| V20b (28, teleports; base 20) | T(2,5) | 1,680 | 22 | 2 (WL 19, Alexander T(2,11)) | 28 = base+8 |
| V20b | T(2,11) | 1 | 0 | 0 | – |
| V20c (28, teleports) | T(2,5) / T(2,11) | 367 / 1 | 0 / 0 | – | – |
| V22 (28, teleports) | T(2,5) | 337 | 1 | 0 | – |

Positive control: in E72's component the test recovers o9 at base+2, the family that E72's bridge actually uses.

In the candidates' components, fake-torus neighbours satisfying the necessary profile condition appear only at base+8 (V20b) and base+12 (U₁₈ᵃ). There are none for V20a, V20c and V22 within the caps. Torus-like Alexander polynomials alone are common (1–2 % of partner classes) and mostly not torus groups; o11 is an example. **computed** (finite caps; not a proof that an E72-type step cannot start at the candidates).

## 5. The type-set heuristic beyond length 24 (computed)

### 5.1 Census

`experiments/round27_newcand_enum.py --lmin 25 --ltot 28 --lmax 23` (r25orb canonical keys, GAP coset enumeration with ≤ 300,000 cosets):
- 64 torus types; 2,678 torus words of length ≤ 23;
- 11,180 det ±1 pairs; 1,100 Aut-classes; 739 merged (frozen-move) classes; 187 with trivial group.
- Breakdown of the trivial-group merged classes (`results/round32_mech2_census_25_28.txt`):

| torus types in the merged class | local/merged group infinite | finite (order 12 / 4 / 2) |
|---|---|---|
| contains a consecutive type T(p,p+1) | 46 | 3 / 56 / 16 |
| only T(2,m), m ≥ 5 | **9** | 10 / 0 / 0 |
| other, no consecutive type | 1 | 1 / 24 / 21 |

The 9 classes in the second row have infinite Ŝ for a trivial reason: two T(2,·) relators whose hidden reflections already generate an infinite group. For the F-family form (x^a y X^b y, y^c x Y^d x), R27 Prop. 1.9 gives trace (a−b)(c−d) − 2, and a trivial group needs (a−b)(c−d) ∈ {3, 5}. The value 5 gives trace 3: hyperbolic. So the heuristic cannot be "no consecutive family ⇒ Ŝ finite". It concerns escapes beyond a finite local group, as in R30/R31 (summary row 8).

### 5.2 New T(2,·)-only classes with a finite group

The 10 classes with finite group (order 12) are:
- R107, R137, U₁₈ᵃ, V20a, V20b, V20c, V22 (lengths 16–22, known);
- **E562** = (x⁴YX³Y, xyXy³XyxY³xY³), types T(2,7)+T(2,5), canonical length 25;
- E711 = F₈ = (x⁴yXy, y⁹xY⁸x), length 26;
- E1037 = F₉ = (x⁴yXy, y¹⁰xY⁹x), length 28.

E562 is not in the D₆ family F(a,b,c,d). The F members of types T(2,5)+T(2,7) are R107 and R137, of length 16, and E562's closed component never goes below length 25. Its certified group has order 12. Its group is trivial:
- R27 pipeline: index 1 over the trivial subgroup;
- independent check: GAP coset enumeration gives [G : ⟨x⟩] = [G : ⟨y⟩] = 1, so G is cyclic, hence G = G^{ab} = 1 because det = ±1 (`results/round32_mech2_e562_gap.txt`).

**E562 is a new T(2,·)-only order-12 class.** It is a chirality candidate in R27's sense, pending the R30 battery.

### 5.3 Closed searches (r25orb via `experiments/round30_conjb_scan.py`; store c+2, prodcap c+12)

| class | types | base | closed to cap (no escape) | orbits at the last cap |
|---|---|---|---|---|
| E562 | T(2,5)+T(2,7) | 25 | 42 (base+17; separate single run, 190 s) | 1,787,584 stored, 319,905 of length ≤ 42 |
| E711 = F₈ | T(2,5)+T(2,17) | 26 | 38 (base+12) | 1,260,608 |
| E1037 = F₉ | T(2,5)+T(2,19) | 28 | 40 (base+12) | 1,810,157 |
| E901 (order 12, consecutive via T(2,3)) | T(2,3)+T(2,17) | 27 | 41 (base+14) | 114,038 |

E711 at cap 39 and E1037 at cap 41 hit the orbit budget (3·10⁶). Raw output: `results/round32_mech2_scans.jsonl.gz`.

### 5.4 Order-4 and order-2 classes of length ≥ 25

Settings: scan driver with caps L … L+10 (order 4, first pass) or L … L+8 (second pass); time limit 200 s resp. 60 s per run; orbit budget 2·10⁶ resp. 1.5·10⁶.

First pass, order-4 classes in census order. Only the first 9 of 37 were run before the pass was stopped for time:

| class | types (census) | L | least canonical length met | result |
|---|---|---|---|---|
| E504 | T(2,5)+T(5,6) | 25 | **2** at cap 34 | **AC-trivial** (reaches (x,y)); the "escape" is GL₂(ℤ) |
| E506 | T(3,7)+T(2,13) \| T(3,7)+T(2,15) | 25 | **2** at cap 25 | **AC-trivial** |
| E548 | T(2,3)+T(3,10) | 25 | 17 | joins a shorter class; cap 31 not closed |
| E585 | T(2,3)+T(3,11) | 25 | 17 | joins a shorter class; cap 31 not closed |
| E629 | T(2,3)+T(4,15) … | 25 | 19 | closed to cap 28 |
| E631 | T(2,3)+T(3,14) | 25 | 21 | closed to cap 30 |
| E567 | T(2,3)+T(5,11) | 25 | 23 | closed to cap 35, no escape |
| E550 | T(3,4)+T(2,13) | 25 | 25 | closed to cap 35 (base+10), no escape |
| E563 | T(2,7)+T(5,6) | 25 | 25 | closed to cap 35 (base+10), no escape |

**A caution for the heuristic.** E506 is a trivial-group class whose census types contain **no** consecutive type, and it is AC-trivial, so its Ŝ is all of GL₂(ℤ). This does not refute the heuristic as a statement about the full type set of a class: the trivial class contains consecutive families, for example Fam(x²y⁻³, [xy]). But it shows that the census type set (torus pairs up to length 28 merged by frozen moves) can miss the consecutive families of a class. A census-based test of "no consecutive family ⇒ no escape" must therefore exclude classes that turn out to be AC-trivial or that join shorter classes.

**Second pass** (`scan_nc`): all 31 order-4 and order-2 classes of length ≥ 25 whose census types contain no consecutive type. Caps L … L+8, at most 60 s and 1.5·10⁶ orbits per run (per-class lines in `results/round32_mech2_scan_summary.txt`):

| outcome | classes |
|---|---|
| closed to cap L+7 or L+8, no escape | 26: E514, E516, E590, E654, E659, E691, E697, E712, E713, E725, E771, E782, E784, E787, E788, E804, E806, E818, E860, E871, E879, E884, E913, E959, E989, E1082. 22 of them contain states of canonical length < L (non-torus–torus states, or other torus pairs); E590, E806, E884, E959 do not. |
| AC-trivial (canonical length 2 reached) | 3: E786 (seen in a separate run at cap 27 without `--stop-infinite`), E811, E961 |
| escape, but the class has a consecutive family | 1: E657 |
| escape, no consecutive family in the closed component | **1: E977** |

**E657** = (x³Y⁸, x⁶YXYXYXYXY), census types T(3,8)+T(5,7), local group {±I}.
- At cap 29 its component drops from length 26 to **21**. The 5 states of length 21 all contain a T(2,3) relator, e.g. (x⁵yXYXy, x²y²xYxy²xY).
- Torus–torus states T(2,3)+T(7,15), T(2,3)+T(5,16) at length 27 and T(2,3)+T(4,17) at length 28 occur. They belong to the census's "consecutive" merged classes, which the census did not merge with E657 because the joining moves are not frozen moves.
- Three certificates (`certificates/round32_mech2_e657_escape_{0,1,2}.json`, 163–173 moves, all accepted by both verifiers) give [[4,1],[−15,−4]], [[−4,−1],[15,4]] and [[2,1],[−1,−1]]. The last has det −1 and trace 1, so it has infinite order. The certificate paths pass through T(2,3) relators.
- So E657 escapes, and its class has a consecutive family. **Consistent with the heuristic.**

**E977** = (x⁶YX³Y, x¹⁰Y⁷), census types T(2,9)+T(7,10), local group {±I, ±ρ₀} with ρ₀ = [[1,3],[0,−1]], the hidden reflection of x⁶YX³Y.
- Closed to cap 35. At cap 36 the engine finds the reflection h = [[−13,−24],[7,13]] (det −1, trace 0, h² = I). ρ₀h = [[8,15],[−7,−13]] has trace −5, so ⟨ρ₀, h⟩ is infinite.
- Certificate `certificates/round32_mech2_e977_escape_0.json`: 316 moves, accepted by `round24_coordinator_acverify.py` and `round24_coordinator_chirality_replay.py` (via `round30_conjb_certify.py`). **Ŝ(E977) is infinite (computed, certified).**
- The group is trivial. R27 pipeline, plus an independent GAP check: [G : ⟨x⟩] = [G : ⟨y⟩] = 1 and G^{ab} = 1.
- Torus families in the full closure at cap 36 (17,843 orbits, least canonical length 25; `experiments/round32_mech2_esccomp.py`): T(2,9) from length 25, T(2,11) from 27, T(7,10) from 28, T(2,21) from 32, T(2,23) and T(3,22) from 35. **No consecutive type.** Torus–torus states: T(2,9)+T(7,10) (28) and T(2,11)+T(7,10) (30).
- Anatomy (`round32_mech2_anatomy.py`, run table in `results/round32_mech2_escapes_nc.txt`):
  - 41 runs: T(2,9) → o14 → o15 → o13 → o16 → o15 → o17 → o13 → o16 → o15 → o15 → o18 → o17 → o15 → o15 → o14 → [middle: o13 → o10 → o31 → o17 → o10 → o15 → o9 → o17 → o10] → the first 16 runs in reverse order, ending with T(2,9) (16 + 9 + 16 runs).
  - The final T(2,9) relator (state 305, length 144) has hidden reflection [[64,117],[−35,−64]] = hρ₀h⁻¹, i.e. it is h(t₀).
  - No other T(2,·) relator lies on the path.
  - So the escape is not a reflection import along this certificate. It is a cycle of non-torus families, the same kind of mechanism as E334 escape 2.
  - **The essential cycle contains no torus relator at all.** Merge consecutive states with the same Aut-canonical key: this leaves 66 states c0–c65. h maps c_a to c_{65−a} for a ≤ 23 and a ≥ 42; this is the prefix P and its h-image. The middle states c24–c41 are not h-images of path states. Since h(c23) = c42 (checked by free reduction), c23 → c24 → ⋯ → c42 is a closed cycle of 19 steps in the orbit graph whose monodromy is h.
  - Its states (states 90–176 of the certificate) pair the non-torus classes o9, o10, o13–o18 and o31. The sums of the Whitehead-minimal lengths of the two relators lie between 24 and 48. The values above 36 occur only at the intermediate product states of the o31 run (the product cap is 48). The lowest states are (o9, o15) at 24.
  - The base T(2,9) family is joined to this cycle only by the prefix P. (Cycle listing: `results/round32_mech2_escapes_nc.txt`.)
- AC-triviality probe: the full closure at cap 41 (store 43, 670,856 orbits, 186,286 of length ≤ 41, 113 s) still has least canonical length **25**. So E977 is not seen to be AC-trivial up to cap 41 (base + 16). The torus families up to cap 41 are listed in §5.4.1.

**What this does to the heuristic.**
- R31 sharpened R30's census observation to "every escaping class has a consecutive torus family T(p,p+1)" and offered it as the reason why the candidates show no escape.
- E977 is a trivial-group class with a finite local group and a **certified** escape. Up to canonical length 36, the cap at which the escape appears and which contains every state of the certificate (up to Aut), it has **no consecutive family**, and the same holds up to cap 41 (§5.4.1).
- A consecutive family at larger length, or AC-triviality beyond cap 41, cannot be excluded by a finite search. So the heuristic is not refuted as an unbounded statement. In the bounded form a census can test ("an escape found at cap c is accompanied by a consecutive family within cap c"), it fails at length 28.
- E977 shares two features with the candidates: a T(2,·) base family, and no consecutive family. Its escape mechanism, a non-torus cycle, is the third mechanism of §2.3, not reflection import. For the candidates, R28 Theorem 1.1 still forces every escape to show up as a reflection import, because their local group contains an element of order 3, while E977's (order 4) does not. So E977 does not transfer directly to the candidates. It does remove the heuristic as a reason to expect no escape.

#### 5.4.1 E977 up to cap 41

Full closure at cap 41 (store 43, prodcap 53, reference group as above): 670,856 orbits stored, 186,286 of canonical length ≤ 41, all expanded (no budget or time limit hit), 113 s. The listing `round32_mech2_esccomp.py e977_c41.ckpt 41` gives (`results/round32_mech2_escapes_nc.txt`):
- least canonical length **25** (the same 4 states as at cap 36, each (x⁶yX³y, ·) with a non-torus partner of Whitehead length 14). So the class is not seen to be AC-trivial up to cap 41;
- torus types: T(2,9) (from 25; 115,077 relator occurrences), T(2,11) (27; 5,119), T(7,10) (28; 134), T(2,21) (32; 4), T(2,23) (35; 2), T(3,22) (35; 1). **No consecutive type up to cap 41**, and no new torus type between caps 36 and 41;
- torus–torus states: only (x⁶yX³y, x¹⁰y⁷) at 28 and (x⁷yX⁴y, x¹⁰y⁷) at 30.

So the statement "E977 has a certified escape and no consecutive torus family" holds up to canonical length 41 = base + 16. **computed**.

### 5.5 Generalised-hub collapse states: trivial-group realisations exist (computed) and always change the torus type (proved)

R31 (Prop B, remark) asked whether generalised hubs (|β| ≥ 2) can occur in a trivial-group class at all. Recall the setup: a two-hub collapse bridge has middle state (W(β₁,c₁), W(n₁β₁,e)), with c₁ = n₂e, W(a,b) = x^k y^a x^{1−k} y^b, p_i = |n_i − 1| ≥ 2, and torus ends of types T(p₁, |e|p₂) and T(p₂, |β₁|p₁).

**Prop G.** The two ends have the same torus type iff both hubs are genuine (|β₁| = |e| = 1). So every bridge with a generalised hub joins two torus families of *different* types.

*Proof.* Put q₁ = |e|p₂ and q₂ = |β₁|p₁, so |q₁ − q₂| = 1 by Prop B. Suppose {p₁, q₁} = {p₂, q₂}.
- p₁ = p₂ and q₁ = q₂ contradicts |q₁ − q₂| = 1.
- Otherwise p₁ = q₂ = |β₁|p₁ and q₁ = p₂, i.e. |e|p₂ = p₂. Hence |β₁| = |e| = 1. ∎

The "only if" direction is **Lean** `same_type_imp_genuine` (in `Mech2Subst.lean`). The "if" direction is R31 Cor. B1.

**R31 Prop A and Prop B in Lean** (`lean/ACResearch/Round32/Mech2Collapse.lean`; R31 had only the case β = 1, Lean `collapse`):
- `collapse_general`: in any group with x^k y^β x^{1−k} y^c = 1, we have x^k y^{nβ} x^{1−k} y^b = (y^{−c}x⁻¹)^{n−1} y^{b−c}, for all integers k, β, c, b, n. Applied in F₂/⟨⟨W(β,c)⟩⟩, this is Prop A: W(nβ,b) and the torus relator u^{n−1}y^{b−c} differ by a product of conjugates of W(β,c)^{±1}, so the two states are AC-equivalent.
- `collapse_det`: the abelianised determinant of (W(β,c), u^N y^M) is M + βN.
- `propB_arith`, `propB_types`: if e(1−n₂) + β₁(n₁−1) = ±1 and both products have absolute value ≥ 2, then |e|p₂ − |β₁|p₁ = ±1 with p_i = |n_i − 1|.
- Axioms: `propext` for `collapse_general`; `propext`, `Quot.sound` for `collapse_det`; `propext`, `Classical.choice`, `Quot.sound` for the other two (`results/round32_mech2_lean_compile.log`).

**Computation** (`experiments/round32_mech2_genhub.py 3 5 4 20000`). Box: |β₁|, |e| ≤ 3, not both 1; n₁, n₂ ∈ [−5, 6]; k ∈ [−4, 5]. GAP coset enumeration over ⟨x⟩ (at most 20,000 cosets):
- of 960 unimodular middle states, **896 present the trivial group** (index 1, so G is cyclic, and det = ±1); 64 are undecided;
- k ∈ {0, 1} makes W primitive. Excluding those, the realised type pairs are T(2,3)–T(3,4), T(2,5)–T(4,5), T(2,5)–T(5,6), T(3,5)–T(5,6), and the two pairs with **both ends non-consecutive: T(3,8)–T(4,9) and T(3,10)–T(5,9)**.
- Example: (W(3,−6), W(−6,2)) with k = 2, i.e. (x²y³x⁻¹y⁻⁶, x²y⁻⁶x⁻¹y²). Its group is trivial, and its collapse ends have types T(3,8) and T(4,9).
- At this type level the graph has no cycle. Two different bridges along the same type edge could still close a loop with a frame change, so the family-level (key) graph that R31 asked for is still **open**.

**An escape outside the heuristic's population (computed, not certified).** r25orb from that example state, with reference {I}:
- at cap 26 it reports recovered matrices that generate an infinite group, among them the transvection [[1,0],[1,1]];
- the component has least canonical length 20, so the class is not seen to be AC-trivial within this cap;
- up to length 26 its only torus family is T(3,8) (24 orbits); the other 230 orbits are non-torus.

This class has no torus–torus state in that range, so it is not in the census population on which the type-set heuristic was formed, and nothing is contradicted. It does show that "escape ⇒ consecutive torus family" cannot be extended to classes without torus–torus states. Infinite Ŝ is also what an AC-trivial class would show. No certificate was produced.

## 6. What was tried and did not work, and what remains open

- **A parameter family for E72's chain.** The only uniform piece found is Lemma S (E334's junction). For E72 the chain o11 → o9 → o14 uses the fake T(2,5) relator o9 = x(x²y²)². The obvious generalisation x(x^a y^b)^c presents T(ac+1, b) groups, and a parametrised version of E72 would have to go through such relators. Not attempted beyond this observation. **open**
- **Fake-torus key test.** Done only inside finite closed components (§4.1). A complete version, like key test S, would need a classification of fake-torus relators (one-relator presentations of torus knot groups by non-standard generating pairs). **open**
- **Collapse graph of generalised hubs** (R31 lead 1). Built only at the level of torus types and in a small box (§5.5). The family-level graph with keys is **open**.
- **E334 escape 2.** Run table only. Its 25 non-torus families include o8, o11, o12 and o13 hubs. Whether the cycle decomposes into substitution and collapse junctions is **open**.
- **E977.** Not yet known (**open**):
  - which steps of the h-cycle c23 → ⋯ → c42 (non-torus orbits only; §5.4) carry the frame change, and why;
  - whether h is the hidden reflection of one of the class's other T(2,·) relators (T(2,21), T(2,23), or T(2,11) relators in other families), i.e. whether the escape is also witnessed by a reflection import off the certificate path. One case is settled: the T(2,11) relator x⁷yX⁴y lies in the frozen family Fam(x¹⁰y⁷, [x⁶yX³y]) with the identity frame. (Proof: with z = x¹⁰ central in G_{x¹⁰y⁷}, x⁷yx⁻⁴y = z⁻¹x⁷yx⁶y, which is conjugate to x⁶yx⁻³y = z⁻¹·x⁶yx⁷y.) Its hidden reflection is again ρ₀ (computed with `refl_matrix` from `round32_mech2_anatomy.py`), so it gives nothing new;
  - whether the class has a consecutive family, or is AC-trivial, beyond cap 41.

## 7. Files and reproduction

Experiments:
- `experiments/round32_mech2_anatomy.py`: runs, classes, Alexander polynomials, hidden reflections vs ±h.
  `python3 experiments/round32_mech2_anatomy.py certificates/round30_conjb_e72_escape_0.json certificates/round28_finiteness_e334_escape_{0,1,2}.json` → `results/round32_mech2_anatomy.txt` (about 1 min).
- `experiments/round32_mech2_reflverify.py`: GAP re-check.
  `python3 experiments/round32_mech2_reflverify.py certificates/round30_conjb_e72_escape_0.json 19 0` and `... certificates/round28_finiteness_e334_escape_1.json 87 1` → `results/round32_mech2_reflverify.txt`.
- `experiments/round32_mech2_subst_keys.py 24`: Lemma S identity check (200 random parameter sets), positive controls, key test S → `results/round32_mech2_subst_keys.txt` (about 4 min).
- `experiments/round32_mech2_census_filter.py ENUM.jsonl`: heuristic categories → `results/round32_mech2_census_25_28.txt`.
- `experiments/round32_mech2_fakeadj.py CKPT LMAX LABEL --all FILE` and `experiments/round32_mech2_fakecheck.py FILE 5`: key test F → `results/round32_mech2_fakeadj.txt`. The checkpoints are R30's teleport closures (scratch, not in the repository); the E72 control checkpoint is rebuilt by `r25orb --source xxYXY,xyXyyyXyxYYYxYYxYYY --cap 26 --store 28 --prodcap 38 --save e72_c26.ckpt` (seconds).
- `experiments/round32_mech2_genhub.py 3 5 4 20000`: generalised-hub middle states with GAP → `results/round32_mech2_genhub.txt` (about 10 s). Engine run on the example → `results/round32_mech2_genhub_engine.txt`.
- Low-index profiles of o9, o11 and a U₁₈ᵃ partner: GAP script and output in `results/round32_mech2_lowindex.txt`.

E72 keys (`results/round32_mech2_e72_keys.txt`): generated with `key` from `round32_mech2_subst_keys.py` on the states listed there.

E334 σ check:
```
python3 -c "import sys; sys.path.insert(0,'experiments'); from round28_finiteness_bridgecheck import *; s=mk('X','XXXXXXXyXXXX'); o8='xxxyxxYY'; o19='x'*11+'YXXXyXXY'; print(canon(cycred(subst(o8,s)))==canon(cycred(o19)), canon(cycred(subst(o19,s)))==canon(cycred(o8)))"
```
prints `True True`.

Census:
```
python3 experiments/round27_newcand_enum.py --engine r25orb --lmax 23 --lmin 25 --ltot 28 --out enum_25_28.jsonl
```
(568 s with GAP) → `results/round32_mech2_census_25_28.jsonl.gz`.

Scans:
```
nice -n 10 bash -c 'ulimit -v 3000000; python3 experiments/round30_conjb_scan.py --engine r25orb --classes CLASSES --out OUT --lo 0 --hi 14 --maxorbits 3000000 --timelimit 600'
```
with the class lines in `results/round32_mech2_scan_classes.txt` (built by `experiments/round30_conjb_classes.py` from the finite merged classes). Order-12 scan: `--hi 14 --timelimit 600 --maxorbits 3000000`; first order-4 pass: `--hi 10 --timelimit 200 --maxorbits 2000000`; second pass (`scan_nc`, the 31 order-4/order-2 lines whose types contain no consecutive type): `--hi 8 --timelimit 60 --maxorbits 1500000`. All raw records: `results/round32_mech2_scans.jsonl.gz`; one line per class: `python3 experiments/round32_mech2_scansumm.py SCAN.jsonl` → `results/round32_mech2_scan_summary.txt`. The extra E562 run to cap 42 (one engine call, 190 s) and its output are at the end of that file.

Escapes of the second pass (`results/round32_mech2_escapes_nc.txt`, which also lists the commands):
- `r25orb --source xxxxxxYXXXY,xxxxxxxxxxYYYYYYY --cap 36 --store 38 --prodcap 48 --ref "-1,-3,0,1;-1,0,0,-1;1,0,0,1;1,3,0,-1" --save e977_c36.ckpt` (3 s), then `python3 experiments/round32_mech2_esccomp.py e977_c36.ckpt 36 E977` (torus families of the component; same for E657 at cap 29 with ref "-1,0,0,-1;1,0,0,1").
- `python3 experiments/round30_conjb_certify.py --engine r25orb --name E977 --source xxxxxxYXXXY,xxxxxxxxxxYYYYYYY --ref=-1,-3,0,1\;-1,0,0,-1\;1,0,0,1\;1,3,0,-1 --cap 36 --prefix certificates/round32_mech2_e977_escape --workdir DIR` (a few seconds) → `certificates/round32_mech2_e977_escape_0.json` and `_0_elem.json`, checked by `round24_coordinator_acverify.py` and `round24_coordinator_chirality_replay.py`. Likewise E657 at cap 29 → `certificates/round32_mech2_e657_escape_{0,1,2}.json`.
- AC-triviality probe: the same engine command at `--cap 41 --store 43 --prodcap 53 --maxorbits 3000000` (113 s).

Lean:
- `lean/ACResearch/Round32/Mech2Subst.lean`: `subst_identity`, `middle_is_conj_Hinv`, `unimodular_even`, `same_type_imp_genuine`.
- `lean/ACResearch/Round32/Mech2Collapse.lean`: `collapse_general`, `collapse_det`, `propB_arith`, `propB_types`.
- All theorems are in the namespace `Round32Mech2` (full names `Round32Mech2.subst_identity` etc.). Each file is compiled with `nice -n 5 lake env lean ACResearch/Round32/<file>.lean` (no `sorry`, no `native_decide`; `#print axioms` output in `results/round32_mech2_lean_compile.log`). Neither file imports another new file.

## 8. Leads for Round 33

1. **E977 and non-reflection escapes.** E977 = (x⁶YX³Y, x¹⁰Y⁷) (T(2,9)+T(7,10), length 28) has a certified escape and no consecutive family up to cap 41 (§5.4). It is the first known computed counterexample to the type-set heuristic.
   - Dissect the h-cycle: 19 steps through non-torus orbits only (c23–c42, states 90–176 of the certificate, §5.4). Find which steps carry the frame change, and whether the cycle comes from a symmetry of one of the short one-relator groups on it (o9, o10), as E72's walk realises a hidden reflection.
   - Test whether h is a hidden reflection of a T(2,11)/T(2,21)/T(2,23) relator of the class.
   - Search the class for a consecutive family beyond cap 41.
   - If the cycle or its entrance from the base family is uniform in a parameter (as Lemma S is), write its key test and run it on the five candidates' base families. A hit, once turned into a certified loop with frame outside D, would eliminate that candidate (and by R28 Theorem 1.1 the class would then also contain a T(2,·) relator with hidden reflection outside D).
   - E334 escape 2 and the generalised-hub class of (x²y³x⁻¹y⁻⁶, x²y⁻⁶x⁻¹y²) (§5.5) are further non-reflection cases to dissect.
2. **E562.** New T(2,5)+T(2,7) trivial-group class, order 12, length 25, outside F, no escape to cap 42 (base+17; E977's escape appeared at base+11). Run the rest of the R30/R31 battery on it: teleports, junction census, key tests, spine and state sums. If it survives, it is a ninth stable candidate.
3. **Fake-torus neighbours of V20b and U₁₈ᵃ.** E72's import passes the fake T(2,5) family o9 = x(x²y²)², whose group is the T(2,5) knot group via a non-basis generating pair. Test F (§4.1) finds partners with the torus profile next to V20b's T(2,5) family (two classes of Whitehead length 19, profile T(2,11), base+8; listed in `results/round32_mech2_fakeadj.txt`) and next to U₁₈ᵃ's T(2,5) family (two classes, T(3,7), base+12).
   - Decide whether these groups really are torus knot groups (find the generating pair, as for o9).
   - Enumerate their frozen families for T(2,·) relators.
   - Compute those relators' hidden reflections against D. Any reflection outside D, once certified, eliminates the candidate.
