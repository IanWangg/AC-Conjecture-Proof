# Round 33, track `collins`: deciding the Lemma-D conjugacy questions of the 63 open family-length-2 candidates

2026-12-13. **No disproof is claimed.** No candidate was eliminated: no conjugacy u ~ t^{±1} was proved for any of the 118 questions. The new results refute candidates and explain the structure of the groups involved. **30 of the 63 candidates are refuted** by checked certificates, 33 stay open, and one refutation is a Lean theorem.

Notation follows research/round-32-bridge3.md (halves, candidates) and research/round-30-bridgelemma.md (Lemma D). A *half* is a triple (W, u, t) with the question "is u conjugate to t^{±1} in G_W = ⟨x, y | W⟩?". One half with the answer *no* refutes the candidate (Lemma D(a)). The candidate becomes a bridge, which eliminates its class, only if both halves have the answer *yes*. We write X = x⁻¹, Y = y⁻¹.

## 0. Summary

| family | candidates | refuted (checked certificates) | eliminated | open |
|---|---|---|---|---|
| V20b | 25 | 13 | 0 | 12 |
| V22 | 15 | 5 | 0 | 10 |
| F₃ | 23 | 12 | 0 | 11 |
| total | 63 | 30 | 0 | 33 |

- **Structure (proved + computed, §1).** The 29 frozen relators split as follows. 28 give free-by-cyclic groups F_r ⋊_φ ℤ with r = 4–28. One (XXXXYYXXXYxxyyxxY, V20b) gives an ascending HNN extension of F₄. These groups are residually finite and not Baumslag–Solitar-like. Each half is a twisted-conjugacy question h_t = k h_u φ(k)⁻¹ in a free group (Lemma 1.2, proved). That question is decidable (external: BMMV 2006), but the decision algorithm was not implemented.
- **Decision procedure (question 1).** What was built is a one-sided procedure in each direction, not a complete decision procedure. Collins' and Britton's lemmas in the HNN splitting reduce a fibred half to twisted conjugacy (Lemma 1.2). A *no* comes with a replayable certificate: an explicit permutation representation, §3. A *yes* would come from a search that outputs an explicit twisted conjugator k, re-checked in F (§5). A complete algorithm exists in principle (BMMV) but was not implemented.
- **Nilpotent quotients are blind (computed, §2).** All 115 fibred halves pass the F/γ₃ test.
- **Cyclic covers separate (proved + computed, §3–4).** Lemma 3.1 (proved) gives homomorphisms G_W → Q ≀ C_p ≤ S_{pn} from periodic orbits of a shift register over a small permutation group Q. They separate 32 of the 118 halves, with degrees from 98 to 14,998,192. That refutes 30 candidates (V20b 13, V22 5, F₃ 12). Every certificate passes two independent checkers. The 30 compact ones pass a Python/numpy checker and a GAP checker; the 8 explicit ones (6 of them also compact) pass the Round 31 checker and GAP.
- **Lean (§6).** `ACResearch.Round33.CollinsV20b.half_refuted` refutes half H2 of the V20b candidate on line 17 of `results/round33_coord_open_fl2.txt`. No sorry, no native_decide. Axioms: propext, Classical.choice, Quot.sound.
- **Calibration (computed).** On the 46 fibred true conjugacies of E59/E120/E209 the cyclic-cover search gives 0 separations, and it separates all 6 fibred SL₂-refuted controls. The heuristic positive search (§5) finds explicit twisted conjugators for 22 of the 46 fibred true conjugacies, at 4 s per question (heuristic; a failure there means nothing).
- **Open (§4, §7).** 33 candidates (V20b 12, V22 10, F₃ 11): neither half is decided. The heuristic positive search (§5) found no conjugator for any of the 61 fibred halves of the open candidates. 35 of these questions finished within the limit of 8 s each, and the other 26 were cut off by the overall time limit (heuristic).

## 1. Structure: the frozen groups are free-by-cyclic, not Baumslag–Solitar-like

The 63 candidates have 118 distinct halves on 29 distinct frozen relators W (V20b 11, V22 9, F₃ 9). Halves are counted up to cyclic permutation and inversion of W, u and t separately, which does not change the question.

**Lemma 1.1 (Magnus–Moldavanskii fibration; proved, and checked per relator by computation).** Let W be cyclically reduced with ab(W) = (α, β) primitive, and put χ = (β, −α)/gcd. Then χ(W) = 0, and χ: G_W → ℤ is the abelianisation. Choose a basis (x′, y′) of F₂ with χ(x′) = 1 and χ(y′) = 0 (Euclidean algorithm on χ). Write W in this basis and rewrite it cyclically over a_i = x′^i y′ x′^{−i} as a word R(a_m, …, a_M).
- (a) Suppose a_m and a_M each occur exactly once in R, with exponent ±1. Then G_W = F ⋊_φ ⟨x′⟩, where F is free on a_m, …, a_{M−1} (rank r = M − m), φ(a_i) = a_{i+1} for i < M − 1, and φ(a_{M−1}) = a_M is solved from R. φ is an automorphism.
- (b) Suppose only a_m occurs once. Then G_W is an ascending HNN extension of F_r = F(a_{m+1}, …, a_M) along the injective endomorphism ψ = (conjugation by x′⁻¹).

*Proof.* G_W is the HNN extension of H = ⟨a_m, …, a_M | R⟩ with stable letter x′, associated subgroups A = ⟨a_m, …, a_{M−1}⟩ and B = ⟨a_{m+1}, …, a_M⟩, and x′ a_i x′⁻¹ = a_{i+1} (Lyndon–Schupp IV.5). A and B are free by the Freiheitssatz. If a_M occurs once with exponent ±1, R can be solved for a_M, so H is free on a_m, …, a_{M−1} and A = H. If a_m occurs once, H is free on a_{m+1}, …, a_M and B = H. If both occur once, A = B = H and G_W = H ⋊ ⟨x′⟩. ∎

**Computed** (`python3 experiments/round33_collins_fbc.py struct W`; table in `results/round33_collins_structure.txt`). 28 of the 29 relators are fibred, with fibre ranks 4–28. The 29th, XXXXYYXXXYxxyyxxY (V20b, 3 halves), is an ascending HNN extension of F₄: a_M occurs twice. This agrees with Brown's criterion. For the 28 fibred relators the χ-height of the cyclic word attains its maximum and its minimum exactly once. For the 29th the maximum is attained twice. Second check: the 16 Baumslag–Solitar-type controls of Round 32 (refuted by Britton's lemma in Round 30) come out *not* fibred, as they must, while the 6 SL₂-refuted controls are fibred (rank 6). For example x^{−k}y^{−m}x^{k}y^{n} has χ = ±(1, 0) or ±(0, 1) and a flat extreme height.

| family | W (canonical) | ab(W) | χ | fibre rank r | structure | halves | halves separated (§4) |
|---|---|---|---|---|---|---|---|
| F₃ | XXXXYYXyxxY | (-3, -2) | (-2, 3) | 4 | fibred | 2 | 2 |
| F₃ | XXyxYYxxYYxxy | (3, -2) | (-2, -3) | 4 | fibred | 6 | 6 |
| F₃ | XXXXYYXXYxY | (-5, -4) | (-4, 5) | 8 | fibred | 6 | 4 |
| F₃ | XXXXYYXYxxY | (-3, -4) | (-4, 3) | 10 | fibred | 14 | 0 |
| F₃ | XXXXXYYYxxY | (-3, -4) | (-4, 3) | 14 | fibred | 1 | 0 |
| F₃ | XXXXXYxyxYYYXyXY | (-5, -3) | (-3, 5) | 14 | fibred | 1 | 0 |
| F₃ | XXXYYYxxYYYxxY | (1, -7) | (-7, -1) | 18 | fibred | 1 | 0 |
| F₃ | XXXYYXXXyyyxxyy | (-4, 3) | (3, 4) | 20 | fibred | 1 | 0 |
| F₃ | XXXXXXXXXYYYXXY | (-11, -4) | (-4, 11) | 22 | fibred | 6 | 0 |
| V20b | XXXXYYXXXYxxyyxxY | (-3, -2) | (-2, 3) | 4 | ascending (a_M twice) | 3 | 2 |
| V20b | XXXXXYYXXyxxxxY | (-3, -2) | (-2, 3) | 7 | fibred | 8 | 5 |
| V20b | XXXXXXYYXyxxxxY | (-3, -2) | (-2, 3) | 8 | fibred | 8 | 7 |
| V20b | XXXXYxxyyxyyxxyyxxY | (3, 4) | (4, -3) | 10 | fibred | 4 | 1 |
| V20b | XXXXXXyyXYxyyxxxY | (-3, 2) | (2, 3) | 11 | fibred | 5 | 0 |
| V20b | XXXXyxYYxxxYYxxxY | (3, -4) | (-4, -3) | 13 | fibred | 1 | 0 |
| V20b | XXXXyxxYYxxxYYxxY | (3, -4) | (-4, -3) | 13 | fibred | 1 | 0 |
| V20b | XXXXyyXyxxyXXXYxY | (-5, 2) | (2, 5) | 16 | fibred | 13 | 0 |
| V20b | XXXXYYXXXXYYXXXXyXY | (-13, -4) | (-4, 13) | 20 | fibred | 1 | 0 |
| V20b | XXXXXXXYYYxxxxY | (-3, -4) | (-4, 3) | 22 | fibred | 4 | 0 |
| V20b | XXXXXXXYYYYxxxxY | (-3, -5) | (-5, 3) | 28 | fibred | 2 | 0 |
| V22 | XXXXYYXXYxyyxxxxyXXYY | (-3, -2) | (-2, 3) | 5 | fibred | 2 | 2 |
| V22 | XXXXXXYYXXyxxxxxY | (-3, -2) | (-2, 3) | 9 | fibred | 2 | 0 |
| V22 | XXXXXyxxxYYxxxxxY | (3, -2) | (-2, -3) | 9 | fibred | 4 | 0 |
| V22 | XXXXXXXYYXyxxxxxY | (-3, -2) | (-2, 3) | 10 | fibred | 3 | 2 |
| V22 | XXXXXXyyXXYxxxxyyxY | (-3, 2) | (2, 3) | 12 | fibred | 1 | 1 |
| V22 | XXXXXyyXXXYxxxyyxxY | (-3, 2) | (2, 3) | 12 | fibred | 1 | 0 |
| V22 | XXXXXXXXyyXXXXXXyXY | (-15, 2) | (2, 15) | 17 | fibred | 10 | 0 |
| V22 | XXXXXXXXYYXXXYxxY | (-9, -4) | (-4, 9) | 20 | fibred | 1 | 0 |
| V22 | XXXXXXXXXYYXYxxxY | (-7, -4) | (-4, 7) | 26 | fibred | 6 | 0 |

Consequences.
- The "Baumslag–Solitar-like" shape x^a y x^{−b} y^{±k}… is misleading. Here χ(x) and χ(y) are both non-zero, and the groups are free-by-cyclic (one is an ascending HNN extension). Hence they are residually finite (external: Mal'cev/Baumslag for F_r ⋊ ℤ; Borisov–Sapir 2005 for ascending HNN extensions of free groups). Unlike BS(m, n), they have many finite quotients. The earlier searches looked at the wrong ones (§3).
- **Lemma 1.2 (reduction to twisted conjugacy; proved).** In G = F ⋊_φ ⟨x′⟩ write u = h_u x′^{ε_u} and t = h_t x′^{ε_t}, where ε = χ(·) = ±1. Replace an element of exponent −1 by its inverse, using (h x′⁻¹)⁻¹ = x′h⁻¹ ~ h⁻¹x′. Then u ~ t^{±1} iff h_t = k h_u φ(k)⁻¹ for some k ∈ F, with the normalised h's.
  *Proof.* k x′^j · h x′ · x′^{−j} k⁻¹ = k φ^j(h) φ(k)⁻¹ x′. Also φ(h) = k h φ(k)⁻¹ for k = h⁻¹, so the power of x′ can be dropped. Only one sign of t is possible, since χ(u) = χ(t^{±1}). ∎
  In the ascending case an analogous reduction holds after applying powers of ψ. It is not proved here and not used: the three ascending halves are handled by self-checking certificates only.
- So deciding a fibred half means deciding twisted conjugacy for an explicit automorphism of F_r with r ≤ 28. This is decidable in general (external: Bogopolski–Martino–Maslakova–Ventura 2006, "Free-by-cyclic groups have solvable conjugacy problem"), but that algorithm (fixed subgroups via train tracks) was not implemented. The tools below give one-sided answers: a certified *no* (§3), a heuristic explicit *yes* (§5), or *unknown*.

## 2. Nilpotent-by-cyclic quotients are blind here

The level-2 test (`level2()` in `round33_collins_fbc.py`) solves the twisted-conjugacy equation k h φ(k)⁻¹ = h′ in F/γ₃(F), using the Magnus embedding modulo degree 3. Degree 1 gives (1 − Φ)κ = v_{h′} − v_h with det(1 − Φ) = ±Δ(1) = ±1, where Δ is the Alexander polynomial. So κ = ab(k) is unique and integral. Degree 2 gives (1 − Λ²Φ)A = D on antisymmetric matrices.

- **Computed** (`python3 experiments/round33_collins_fbc.py level2 FILE`; output in `results/round33_collins_level2.txt`). All 115 fibred halves pass, i.e. an integral solution exists, so F/γ₃ never separates. Take F₃'s main relator XXXXYYXYxxY (= x⁴yx⁻²yxy², rank 10). There Φ has characteristic polynomial t¹⁰ − t⁹ + t⁶ − t⁵ + t² − t + 1 and det(1 − Λ²Φ) = 1, so level 2 has a single twisted class. The situation is like that of Proposition N of research/round-32-levels.md, where nilpotent quotients carry no information either. Here it is only an observation for these halves, not a general proposition.
- Calibration on the 48 true conjugacies of round-32-conj §4.3 (A): 40 pass with a unique integral solution, 6 have det(1 − Λ²Φ) = 0 and are not decided at level 2, 2 are not fibred, and 0 are obstructed. So the test never gives a false "no" (computed; `results/round33_collins_level2.txt` §B).

## 3. Cyclic-cover representations: a new family of finite quotients

**Lemma 3.1 (proved).** Let G = F ⋊_φ ⟨x′⟩ be as in Lemma 1.1(a), let Q ≤ Sym(Ω) with |Ω| = n, and let ρ: F → Q be a homomorphism with ρ ∘ φ^p = ρ. On the pn points (j, ω), j ∈ ℤ/p, define
  x′·(j, ω) = (j + 1, ω),   k·(j, ω) = (j, ρ(φ^{−j}(k))·ω)  (k ∈ F).
This is an action of G, because it respects x′ k x′⁻¹ = φ(k). So it is a homomorphism G → Q ≀ C_p ≤ S_{pn}. The element h x′ maps to a permutation whose cycles all have length p·ℓ, where ℓ runs over the cycle lengths of the cycle product P(h) = ρ(h) ρ(φh) ⋯ ρ(φ^{p−1}h) ∈ Q. Hence, if P(h_u) and P(h_t) have different cycle types, u is conjugate neither to t nor to t⁻¹.

*Proof.* φ(k)·(j+1, ω) = (j+1, ρ(φ^{−j}k)ω) = x′ k x′⁻¹·(j+1, ω). For every j, k ↦ ρ ∘ φ^{−j}(k) is a homomorphism, and periodicity in j is ρ ∘ φ^{−p} = ρ. One step of h x′ sends (j, ω) to (j+1, ρ(φ^{−j−1}h)ω). So p steps from (0, ω) give (0, ρ(φ^{−p}h)⋯ρ(φ^{−1}h)ω) = (0, P(h)ω), using ρ ∘ φ^{−p} = ρ. Every cycle meets fibre 0. Conjugate elements, and inverse elements, have equal cycle types. ∎

**Finding ρ.** Put s_k = ρ(a_{m+k}). The values s_0, …, s_{r−1} on the basis are arbitrary, and R gives the recurrence s_{k+r} = f(s_k, …, s_{k+r−1}). Since φ is an automorphism, this nonlinear shift register over Q is invertible, so the sequence is purely periodic, and its period p satisfies ρ ∘ φ^p = ρ. The search (`experiments/round33_collins_ccsearch.cpp`) draws random initial values in Q ∈ {S₃, A₄, S₄, A₅, S₅, PSL(2,7)}, with PSL(2,7) acting on the 8 points of P¹(F₇). It runs the register until the initial state returns (cap 2·10⁶ or 4·10⁶ steps) and compares the cycle types of the two cycle products. In the ascending case the register can only run downwards and is only eventually periodic. The periodic part is used; it satisfies every shifted relation, which is checked (`experiments/round33_collins_asc.py`).

**Why the earlier filters missed these.** The representations have degree p·n with p from 14 to millions, far above the transitive index ≤ 11–12 used in Round 32, and they are not SL₂-representations. They are not exotic, though. The action of Lemma 3.1 is the permutation action induced from the index-p subgroup H = χ⁻¹(pℤ) = F ⋊ ⟨x′^p⟩, which acts on Ω by k x′^{pq} ↦ ρ(k). This is a homomorphism because ρ ∘ φ^p = ρ.

**Certificates.** Each separation is written in the compact form `CCCERT W u t Sx= Sy= m= top= Q= init= p=`. The fields are the basis change x ↦ Sx(x′, y′), y ↦ Sy(x′, y′), the recurrence word, the initial permutations and the period. There are two independent checkers. Neither trusts any part of the derivation, and they share no code with the search:
- `experiments/round33_collins_cccheck.py` (Python/numpy) rebuilds the permutations X = Sx(X′, Y′) and Y = Sy(X′, Y′) of degree pn from the data alone. It verifies (1) W(X, Y) = 1, so x ↦ X, y ↦ Y is a homomorphism G_W → S_{pn}, and (2) u(X, Y) and t(X, Y) have different cycle types. (1) and (2) are the whole proof.
- `experiments/round33_collins_cccheck.g` (GAP, right actions) does the same independently.
Both checkers were tamper-tested: changing u or W makes them reject. Separations of small degree are also written out as explicit permutations in the Round 31 `SEP` format. They are re-checked by `round31_bridge2_check.py sep` (written in Round 31) and by GAP (`round33_collins_sepcheck.g`).

**Calibration (computed; raw outputs in `results/round33_collins_cc_runs.txt` §A–B).**
- Soundness: on the 46 fibred true conjugacies of round-32-conj §4.3 (A), i.e. both halves of the verified chains of E59, E120 and E209, there are 0 separations. The run used `./ccsearch 2000000 10 7`: 10 random ρ per group and question, 6 groups, period cap 2·10⁶. The Python prototype (`round33_collins_fbc.py cc`, 3 trials) also gave 0 separations.
- Power: all 6 fibred negative controls of round-32-conj §4.3 (B), refuted there by SL(2,5) or SL(2,7), are separated (`./ccsearch 2000000 40 1`), by S₃ or S₄ with p = 14–504 (degree 42–2016). All 6 certificates (`certificates/round33_collins_controls.txt`) pass both compact checkers, and two of them also pass the Round 31 checker and GAP in explicit form. The 16 Baumslag–Solitar-type controls (refuted by Britton's lemma in Round 30) are not fibred and were not used.

## 4. Results on the 63 candidates

**Computed.** Each certificate passed two independent checkers, and `round33_collins_status.py` re-verifies every certificate before counting it. Of the 118 halves, 32 have the answer *no*. They refute 30 of the 63 candidates; for 4 of these, both halves are refuted.

| family | candidates | refuted | eliminated | open |
|---|---|---|---|---|
| V20b | 25 | 13 | 0 | 12 |
| V22 | 15 | 5 | 0 | 10 |
| F₃ | 23 | 12 | 0 | 11 |
| total | 63 | 30 | 0 | 33 |

- **Certificates.**
  - `certificates/round33_collins_sep_compact.txt`: 30 CCCERT lines, with Q = S₃ (10), A₅ (9), A₄ (8), S₄ (3), periods 403–3,749,548 and degrees 1,209–14,998,192.
  - `certificates/round33_collins_sep_explicit.txt`: 8 explicit SEP lines. These are the 2 ascending-relator certificates (degrees 98 and 1180) and 6 cyclic-cover certificates of degree ≤ 21,800.
- **Checks.**
  - `round33_collins_cccheck.py`: 30 valid, 0 invalid.
  - `round33_collins_cccheck.g` (GAP): 30 valid, 0 invalid.
  - Explicit file: `round31_bridge2_check.py sep` 8/8 valid; GAP `round33_collins_sepcheck.g` 8/8 valid.
  - One half in Lean (§6).
  - Reproduce the tally with `python3 experiments/round33_collins_status.py results/round33_coord_open_fl2.txt certificates/round33_collins_sep_explicit.txt certificates/round33_collins_sep_compact.txt` (about 1–2 min). Output: `results/round33_collins_status.txt`, one line per candidate with the line number in the open-candidate file.
- **Search effort** (raw outputs in `results/round33_collins_cc_runs.txt`).
  - Pass 1 covered the 68 fibred halves of rank ≤ 13: 40 random ρ per group, period cap 2·10⁶. It was stopped after 52 halves. Of the 16 not reached, 7 belonged to already refuted candidates; the other 9 went to pass 2.
  - Pass 2 covered the 46 halves of still-open candidates with no previous attempt: 6 random ρ per group, cap 4·10⁶.
  - The ascending relator got 20 random ρ per group.
  - CCNOSEP means only that no separating ρ was found.
- **Separated / tried / all halves per frozen relator:** V20b: XXXXXXXYYYxxxxY 0/4/4, XXXXXXYYXyxxxxY 7/8/8, XXXXXYYXXyxxxxY 5/8/8, XXXXXXXYYYYxxxxY 0/2/2, XXXXXXyyXYxyyxxxY 0/1/5, XXXXYYXXXYxxyyxxY 2/3/3, XXXXyxYYxxxYYxxxY 0/0/1, XXXXyxxYYxxxYYxxY 0/1/1, XXXXyyXyxxyXXXYxY 0/12/13, XXXXYYXXXXYYXXXXyXY 0/0/1, XXXXYxxyyxyyxxyyxxY 1/3/4; V22: XXXXXXXXXYYXYxxxY 0/5/6, XXXXXXXXYYXXXYxxY 0/1/1, XXXXXXXYYXyxxxxxY 2/3/3, XXXXXXYYXXyxxxxxY 0/2/2, XXXXXyxxxYYxxxxxY 0/4/4, XXXXXXXXyyXXXXXXyXY 0/8/10, XXXXXXyyXXYxxxxyyxY 1/1/1, XXXXXyyXXXYxxxyyxxY 0/1/1, XXXXYYXXYxyyxxxxyXXYY 2/2/2; F₃: XXXXXYYYxxY 0/1/1, XXXXYYXXYxY 4/6/6, XXXXYYXYxxY 0/12/14, XXXXYYXyxxY 2/2/2, XXyxYYxxYYxxy 6/6/6, XXXYYYxxYYYxxY 0/0/1, XXXXXXXXXYYYXXY 0/4/6, XXXYYXXXyyyxxyy 0/1/1, XXXXXYxyxYYYXyXY 0/0/1.
- **Open candidates** (line numbers in `results/round33_coord_open_fl2.txt`): V20b: 7 (h = (1,1,0,1)), 11 (h = (1,1,0,1)), 16 (h = (1,1,1,2)), 19 (h = (1,-1,-1,0)), 20 (h = (0,1,1,2)), 21 (h = (1,1,0,1)), 22 (h = (1,-1,-1,0)), 23 (h = (0,1,1,2)), 24 (h = (1,-1,0,1)), 25 (h = (1,-1,0,1)), 26 (h = (0,1,1,1)), 28 (h = (0,1,1,1)); V22: 31 (h = (0,1,1,1)), 32 (h = (0,1,1,1)), 33 (h = (1,3,1,2)), 34 (h = (2,3,1,2)), 35 (h = (2,5,1,2)), 37 (h = (2,3,1,2)), 38 (h = (1,1,0,1)), 40 (h = (1,1,0,1)), 42 (h = (1,3,1,2)), 43 (h = (1,-1,0,1)); F₃: 47 (h = (2,-3,-1,2)), 48 (h = (1,1,0,1)), 49 (h = (1,-1,0,1)), 51 (h = (2,-3,-1,2)), 53 (h = (1,-1,0,1)), 54 (h = (1,1,0,1)), 55 (h = (1,1,0,1)), 61 (h = (1,-1,0,1)), 62 (h = (1,-1,0,1)), 66 (h = (1,1,0,1)), 67 (h = (1,1,0,1)).
- **Interpretation (heuristic).** The random search works when the shift register has short orbits, i.e. for small rank and a small group. Every failure at rank ≥ 14 is consistent with periods beyond the cap. The failures at low rank concentrate on three relators. F₃'s main relator x⁴yx⁻²yxy² (XXXXYYXYxxY, r = 10) had none of the 12 halves tried separated, and for it det(1 − Λ²Φ) = 1 as well (§2). The two V22 relators XXXXXyxxxYYxxxxxY and XXXXXXYYXXyxxxxxY (r = 9) had none of their 6 tried halves separated. Other relators of rank ≤ 10 had most of their halves separated. The halves on these three relators are the best candidates for a genuine conjugacy, or for a separation that needs other quotients. This is **open**.

## 5. The positive direction

No half was shown to be conjugate, i.e. no "yes" was proved.
- **Heuristic search** (`experiments/round33_collins_tcs.py`). It runs a bidirectional breadth-first search over the two φ-twisted classes, with moves h → a^{±1} h φ(a)^{∓1}, h → φ^{±1}(h), and a length cap. A meeting point gives an explicit k, which is re-checked in F. Calibration: on the true conjugacies of the controls it finds an explicit k for 22 of 46 fibred questions within 4 s each (`results/round33_collins_positive.txt` §B). On the 61 fibred halves of the still-open candidates it found nothing (35 of them finished within the time limit, 8 s each, length cap +4). That is consistent with both "not conjugate" and "conjugate by a long k" (heuristic).
- (Sketch, not used for any result.) In the fibred case the twisted-conjugacy equation has a unique solution over the Mal'cev completion of F whenever det(1 − L_cΦ) ≠ 0 at every level c (level by level, as in §2). Levels 1 and 2 are integral for every half (§2), and the abelianisation κ of a would-be conjugator k ∈ F is known exactly. For the true conjugacies among the controls, ‖κ‖₁ ranges from 1 to 133 (computed in a scratch run with the level-1 solver of `level2()`; indicative only). So short exhaustive searches for k are hopeless, consistent with Round 32's failed frozen searches (length ≤ 34).
- A complete decision of the remaining halves needs either the twisted-conjugacy algorithm for free-group automorphisms (BMMV 2006, i.e. fixed subgroups of i_h ∘ φ), or a positive certificate: an explicit k, then a frozen path via Theorem T / Lemma D. Neither was reached.

## 6. Lean

**Lean** — `ACResearch.Round33.CollinsV20b.half_refuted` in `lean/ACResearch/Round33/CollinsV20b.lean`:

```lean
theorem half_refuted :
    ¬ IsConj (PresentedGroup.mk ({wW} : Set F2) wt) (PresentedGroup.mk ({wW} : Set F2) wu) ∧
    ¬ IsConj (PresentedGroup.mk ({wW} : Set F2) wt) (PresentedGroup.mk ({wW} : Set F2) wu)⁻¹
```

with wW = xxxxyXXYYXXyxxxyy, wu = YXYXYXYXYXyxyxyxyxYXYXXYXXYX, wt = xyxyxyxyxY. These are the words of half H2 of the V20b candidate on line 17 of `results/round33_coord_open_fl2.txt` (CAND c 28 d 4, h = (0,1,1,2)), as written there, so no normalisation step is needed. The relator is the ascending one (Lemma 1.1(b)). Proof: `PresentedGroup.toGroup` into `Equiv.Perm (Fin 98)` with the permutations of the degree-98 certificate (Q = S₇, p = 14; `certificates/round33_collins_sep_explicit.txt`, first line). ρ(u)¹⁴ = 1 and ρ(t)¹⁴ ≠ 1, and every finite check is a kernel `decide`. `#print axioms` gives [propext, Classical.choice, Quot.sound]. No sorry, no native_decide. It compiles in about 1 min (`nice -n 5 lake env lean ACResearch/Round33/CollinsV20b.lean`). The file was generated by `experiments/round33_collins_lean.py`. Together with Lemma D(a) (Round 30, a paper proof), it refutes that candidate. The other certificates have degree ≥ 1180 and were not formalised: the same template works, but the `decide` cost grows with the degree.

## 7. What is now ruled out, and which bounds still apply

- **Refuted candidates.** These are refuted outright (computed, two independent checkers each; one also in Lean, §6). A refutation does not depend on any bound: it removes one specific candidate chain from Round 32's lists.
- **Round 32's exhaustion statements, updated (computed).**
  - **V20b = F₅.** Consider family-length-2 chains between teleport states of the cap-28 seeds (f0/f1 c28), with frozen relators of WL ≤ 19, |u| ≤ 22 in the frame where W_d is canonical, and h ∉ D. Every such chain is one of the 12 open V20b candidates listed in `results/round33_collins_status.txt` (Round 32: 25).
  - **V22 = F₆.** The same with WL ≤ 21 and ℓ ≤ 24: 10 open candidates (Round 32: 15).
  - **F₃ = R107.** Seeds A₃ c28 + B₃ c32, WL ≤ 16, ℓ ≤ 20: 11 open candidates (Round 32: 23).
- **Not covered.** V20b at λ = 21, ℓ = 24 (93,704 candidates after the S_n and SL(2,p ≤ 31) filters; not processed in any round). F₃ beyond λ = 16. Family length ≥ 3 for V20b, V22 and F₃. Larger seed caps. **No class is eliminated**, and the classes keep the status of Round 32.
- **The filter.** The cyclic-cover filter is cheap: O(r·p) group multiplications per test, no GAP. Unlike SL(2,p) and low-index quotients, it does separate the Baumslag–Solitar-like frozen relators. It should go into the enumerator before the bounds are raised (§9, lead 2).

## 8. Files

Experiments (all new, track collins):
- `experiments/round33_collins_fbc.py`: the core module. Magnus–Moldavanskii structure (`struct`), level-2 test (`level2`), Python cyclic-cover prototype (`cc`), input for the C++ search (`ccdata`), and certificate writers (`compact` → CCCERT lines, `cert` → explicit SEP lines).
- `experiments/round33_collins_ccsearch.cpp`: fast random cyclic-cover search. Build with `g++ -O2 -o ccsearch experiments/round33_collins_ccsearch.cpp`, run as `./ccsearch NMAX TRIALS SEED < q.in`, where q.in comes from `round33_collins_fbc.py ccdata QUESTIONS q.in`.
- `experiments/round33_collins_asc.py`: cyclic-cover search for the ascending relator, writing explicit SEP lines.
- `experiments/round33_collins_cccheck.py`: independent checker for compact certificates (Python/numpy).
- `experiments/round33_collins_cccheck.g`: independent checker for compact certificates (GAP).
- `experiments/round33_collins_sepcheck.g`: GAP checker for explicit SEP lines.
- `experiments/round33_collins_status.py`: per-candidate status, counting only re-verified certificates.
- `experiments/round33_collins_tcs.py`: heuristic positive twisted-conjugacy search.
- `experiments/round33_collins_lean.py`: Lean generator for one SEP line.
- `experiments/round33_collins_gq.g`: GAP small-period quotient search. It was too slow and was not used for any result.

Results:
- `results/round33_collins_structure.txt`: structure of the 29 relators.
- `results/round33_collins_level2.txt`: level-2 test on the 118 halves and on the 48 controls.
- `results/round33_collins_cc_runs.txt`: raw outputs of all cyclic-cover runs (controls, candidates, ascending case).
- `results/round33_collins_status.txt`: per-candidate status with tallies.
- `results/round33_collins_positive.txt`: heuristic positive-search outputs.

Certificates:
- `certificates/round33_collins_sep_compact.txt`: 30 CCCERT lines.
- `certificates/round33_collins_sep_explicit.txt`: 8 SEP lines.
- `certificates/round33_collins_controls.txt`: 6 CCCERT lines for the negative controls.

Lean:
- `lean/ACResearch/Round33/CollinsV20b.lean`.

## 9. Leads for Round 34

1. **Decide the surviving halves with a real twisted-conjugacy algorithm.** Every surviving half is the question "is h_t in the φ-twisted class of h_u?" for an explicit automorphism φ of F_r (r = 7–28; `round33_collins_fbc.py struct`), so it is decidable (BMMV 2006, external). One further open half is on the ascending relator. An implementation could use Bogopolski–Maslakova's fixed-subgroup algorithm or the Feighn–Handel / Dahmani route for free-by-cyclic groups. It would answer both directions, and a *yes* gives an explicit conjugator k, which then has to be turned into a frozen path. Two cheaper steps come first. The heuristic searches in `round33_collins_tcs.py` could be guided by the exactly known abelianisation κ = ab(k) (§2). And the F₃ halves on x⁴yx⁻²yxy² should get special attention: this relator separated none of its halves, and for it det(1 − Λ²Φ) = 1, so nilpotent quotients are blind.
2. **Use structured cyclic covers and move the filter into the enumerator.** Heuristically, random initial values give periods that grow like |Q|^r, which is hopeless for r ≥ 16. Small periods come from initial states in Φ-invariant subspaces of the Alexander module modulo q, i.e. metabelian Q = (ℤ/q)^k ⋊ C_d with p = ord(Φ on the subspace), and from lifting such ρ through non-abelian extensions. Lemma 3.1 costs O(r·p) per (half, ρ) with no GAP calls. Built into the family-length-2 C++ engine, it could process V20b at λ = 21 (93,704 candidates, not processed in Round 32) and family length 3 for V20b, V22 and F₃.
3. **Formalise the method once, not each certificate.** A Lean proof of Lemma 3.1 for a general recurrence would let a compact certificate be checked in Lean by its data alone, without permutations of degree pn. The lemma needed is that a periodic sequence over Q satisfying the shifted relations defines a homomorphism F₂ → Q ≀ C_p, together with the cycle-type formula. The kernel work would then be the recurrence and two cycle products (O(r·p) multiplications in Q), so certificates with p up to about 10⁴–10⁵ come within reach. That would put more of the refutation list on Lean level; today only one half is formalised (§6).
